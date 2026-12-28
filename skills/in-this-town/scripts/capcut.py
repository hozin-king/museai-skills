#!/usr/bin/env python3
"""Build a new editable draft from a local 1080×1920, 60 fps timeline.

Targets the CapCut Desktop 9.9.0 macOS layout. Media paths in the input are
relative to its directory. The draft references files in place unless --copy-media is set.
The default operation never updates the app index. See references/capcut.md
for optional registration, limitations and recovery.
"""
import argparse
from collections import Counter
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from uuid import uuid4

ROOT = Path.home() / "Movies/CapCut/User Data/Projects/com.lveditor.draft"
FONTS = (
    Path("/System/Library/Fonts/Supplemental/Arial Black.ttf"),
    Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    Path("C:/Windows/Fonts/ariblk.ttf"),
)
BUNDLE = Path("Resources/InThisTown")
US = 1_000_000
FORMAT_VERSION = 360000
MATERIALS = """flowers videos tail_leaders audios images texts effects stickers canvases
 transitions audio_effects audio_fades beats material_animations placeholders
 placeholder_infos speeds common_mask chromas text_templates realtime_denoises
 audio_pannings audio_pitch_shifts video_trackings hsl drafts color_curves hsl_curves
 primary_color_wheels log_color_wheels video_effects ai_text_effects ai_generate_holders
 audio_balances handwrites manual_deformations manual_beautys plugin_effects
 sound_channel_mappings green_screens shapes material_colors digital_humans
 digital_human_model_dressing smart_crops ai_translates audio_track_indexes loudnesses
 vocal_beautifys vocal_separations smart_relights time_marks multi_language_refs
 video_shadows video_strokes video_radius""".split()


def check(condition, message):
    if not condition:
        raise ValueError(message)


def uid():
    return str(uuid4()).upper()


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def save(path, obj):
    path.write_text(dump(obj), encoding="utf-8")


def read(path):
    return json.loads(path.read_bytes())


def number(v, label, lo=0, hi=math.inf):
    check(type(v) in (float, int) and math.isfinite(v) and lo <= v <= hi,
          f"Out of range {label} = {v!r}")
    return v


def micro(t):
    return round(US * number(t, "seconds"))


def span(start, length):
    return dict(start=start, duration=length)


def near(actual, expected):
    """CapCut may truncate a frame time one microsecond below its rounded value."""
    return type(actual) is int and abs(actual - expected) <= 1


def same_span(actual, start, length):
    return near(actual["start"], start) and near(actual["duration"], length)


def media_file(base, path):
    check(isinstance(path, str) and path and not Path(path).is_absolute()
          and ".." not in Path(path).parts, f"Use a relative media path inside the timeline folder: {path}")
    full = (base / path).resolve(strict=True)
    check(full.is_relative_to(base) and full.is_file(), f"File outside timeline folder or missing: {path}")
    return full


def copy_media(stage, base, spec):
    """Build a standalone source bundle from the precise files in the timeline."""
    dest = stage / BUNDLE
    dest.mkdir(parents=True)
    save(dest / "timeline.json", spec)
    copied = set()
    for item in [*spec["video"], *spec.get("audio", [])]:
        src = media_file(base, item["path"])
        target = dest / item["path"]
        if target in copied:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with src.open("rb") as source, target.open("xb") as output:
            shutil.copyfileobj(source, output)
        copied.add(target)
    return dest


def draft_path(path, folder, out):
    """Publish final paths while still probing the temporary build."""
    return str(out / path.relative_to(folder) if path.is_relative_to(folder) else path)


def probe(path):
    args = ["ffprobe", "-v", "error", "-protocol_whitelist", "file", "-show_entries",
            "stream=codec_type,width,height,duration:format=duration", "-of", "json", str(path)]
    result = json.loads(subprocess.check_output(args, timeout=30))
    streams = {}
    for s in result["streams"]:
        typ = s["codec_type"]
        if typ not in ("audio", "video") or typ in streams:
            continue
        dur = s.get("duration")
        if dur in ("N/A", None):
            dur = result["format"]["duration"]
        streams[typ] = dict(duration=micro(float(dur)), width=s.get("width", 0), height=s.get("height", 0))
    return streams


def position(x, y):
    return {"x": round(2 * number(x, "x", 0, 1) - 1, 9),
            "y": round(1 - 2 * number(y, "y", 0, 1), 9)}


def path_points(cue, duration, default_y):
    origin = position(cue.get("x", 0.5), cue.get("y", default_y))
    points = []
    for k in cue.get("keyframes", []):
        t = micro(k["t"])
        # Rounding absolute endpoints separately can shorten a cue by one microsecond.
        if t == duration + 1:
            t = duration
        check(t <= duration and (not points or t > points[-1][0]),
              "Keyframes must increase within the duration of their cue")
        points.append((t, position(k["x"], k["y"])))
    if not points or points[0][0] > 0:
        points.insert(0, (0, origin))
    return points


def curves(points):
    if len(points) == 1:
        return []
    return [dict(id=uid(), material_id="", property_type="KFTypePosition" + axis.upper(),
                 keyframe_list=[dict(id=uid(), curveType="Line", graphID="", time_offset=t,
                                     left_control={"x": 0.0, "y": 0.0}, right_control={"x": 0.0, "y": 0.0},
                                     values=[v[axis]], string_value="") for t, v in points])
            for axis in ("x", "y")]


def color(hexcode):
    check(isinstance(hexcode, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", hexcode),
          "Use #RRGGBB for colors")
    return {"render_type": "solid", "solid": {
        "color": [int(hexcode[i:i+2], 16) / 255 for i in (1, 3, 5)]}}


def text_runs(cue, caption):
    string = cue["text"]
    check(isinstance(string, str) and string.strip() and "\0" not in string, "Empty or invalid text")
    default = cue.get("color", "#FFFFFF")
    selected = cue.get("highlight")
    parts = [(0, len(string), default)]
    if selected:
        check(isinstance(selected, str) and selected.strip(), "Expected a highlight word")
        match = re.search(r"(?<!\w)" + re.escape(selected) + r"(?!\w)", string, flags=re.I)
        check(match, f"Highlight {selected!r} does not occur in {string!r}")
        a, b = match.span()
        parts = [(0, a, default), (a, b, cue.get("highlight_color", "#FFD447")), (b, len(string), default)]
    return [(a, b, col) for a, b, col in parts if a < b]


def text_material(cue, caption, group_id, font):
    runs = text_runs(cue, caption)
    pixels = number(cue.get("font_size", 84), "font_size", 1, 512)
    size = round(pixels / 5.333333, 3)
    border = round(number(cue.get("outline_px", 8), "outline_px", 0, 50) / pixels, 6)
    outline = cue.get("outline", cue.get("outline_color", "#101320"))
    styles = []
    for a, b, col in runs:
        styles.append({"fill": {"content": color(col)}, "range": [a, b],
                       "strokes": [{"width": border, "mode": 0, "content": color(outline)}] if border else [],
                       "useLetterColor": True, "size": size, "font": {"path": str(font), "id": ""}})
    content = dump({"styles": styles, "text": cue["text"]})
    word_list = dict(start_time=[], end_time=[], text=[])
    return dict(id=uid(), type="subtitle" if caption else "text", name="", content=content,
                base_content=content if caption else "", recognize_task_id="", recognize_model="",
                recognize_text=cue["text"] if caption else "", punc_model="", words=word_list,
                current_words=word_list, global_alpha=1.0, layer_weight=1, letter_spacing=0.0,
                combo_info=dict(text_templates=[]), line_spacing=0.02, has_shadow=False,
                shadow_color="#000000", shadow_alpha=0.9, shadow_angle=-45.0,
                border_alpha=1.0, border_mode=0, border_width=border, border_color=outline,
                style_name="", text_color=runs[0][2], text_alpha=1.0, font_name=font.stem,
                font_title="none", font_size=size, font_path=str(font), font_id="",
                font_resource_id="", font_url="", initial_scale=1.0, typesetting=0, alignment=1,
                line_feed=1, use_effect_default_color=False, is_rich_text=len(styles) > 1,
                shape_clip_x=False, shape_clip_y=False, ktv_color="", text_to_audio_ids=[],
                bold_width=0.0, italic_degree=0, underline=False, underline_width=0.05,
                underline_offset=0.22, sub_type=0, check_flag=47, text_size=30,
                font_category_name="", font_source_platform=0, font_third_resource_id="",
                font_category_id="", add_type=int(caption), operation_type=2 if caption else 0,
                recognize_type=0, fonts=[], background_color="#000000", background_alpha=1.0,
                background_style=0, background_round_radius=0.0, background_width=0.14,
                background_height=0.14, background_vertical_offset=0.0, background_horizontal_offset=0.0,
                background_fill="", tts_auto_update=False, group_id=group_id if caption else "",
                force_apply_line_max_width=False, language=cue.get("language", "") if caption else "",
                relevance_segment=[], original_size=[], fixed_width=-1.0, fixed_height=-1.0,
                autoAdaptCanvasEnabled=False, line_max_width=0.84, oneline_cutoff=False,
                subtitle_keywords={"range": []} if caption else None, inner_padding=-1.0,
                multi_language_current="none", is_lyric_effect=False, is_batch_replace=False,
                is_words_linear=False, ssml_content="", sub_template_id=-1, adjust_params=[])


def lanes(spec):
    """Build a deterministic list of native tracks, independently splitting simultaneous overlays."""
    total = micro(spec["duration"])
    fps = number(spec["fps"], "fps", 60, 60)
    check(spec.get("canvas") == [1080, 1920], "Expected canvas [1080, 1920]")
    check(total > 0 and spec.get("video"), "A positive duration and video are required")
    tracks = []
    for section, kind, base in (("video", "video", "V1 · Picture"),
                                ("graphics", "text", "T1 · Counters"),
                                ("captions", "text", "T2 · Captions"),
                                ("audio", "audio", "Narration")):
        groups = {}
        for item in spec.get(section, []):
            s = micro(item["start"])
            e = micro(item["end"]) if "end" in item else micro(item["start"] + number(item["duration"], "duration"))
            if "end" in item and "duration" in item:
                check(near(micro(item["duration"]), e - s), f"Inconsistent duration in {section}")
            check(0 <= s < e <= total, f"{section} cue outside timeline at {s/US:g}s")
            name = base if section == "captions" else item.get("track", base)
            check(isinstance(name, str) and name.strip(), f"Missing {section} track name")
            groups.setdefault(name, []).append((s, e, item))
        for name, entries in groups.items():
            slots = []
            for start, end, item in sorted(entries, key=lambda pt: pt[0]):
                for lane in slots:
                    if lane[-1][1] <= start:
                        break
                else:
                    check(not slots or section in ("audio", "graphics"), f"Overlapping {section} in {name}")
                    lane = []
                    slots.append(lane)
                lane.append((start, end, item))
            for i, lane in enumerate(slots):
                label = name if not i else f"{name} · {i+1}"
                tracks.append((kind, section, label, lane))
    prev = 0
    for start, end, _ in tracks[0][3]:
        check(prev == start, f"Gap in main video at {prev/US:g}s")
        prev = end
    check(prev == total, "Main video does not cover the full duration")
    return total, fps, tracks


def document(timeline_id, duration, fps):
    platform = dict(os="mac", app_id=359289, app_version="9.9.0", app_source="cc",
                    os_version="", device_id="", hard_disk_id="", mac_address="")
    config = dict(video_mute=False, record_audio_last_index=1, extract_audio_last_index=1,
                  original_sound_last_index=1, subtitle_recognition_id="", subtitle_taskinfo=[],
                  lyrics_recognition_id="", lyrics_taskinfo=[], subtitle_sync=True, lyrics_sync=True,
                  voice_change_sync=False, sticker_max_index=1, adjust_max_index=1, material_save_mode=0,
                  export_range=None, maintrack_adsorb=True, combination_max_index=1,
                  attachment_info=[], zoom_info_params=None, system_font_list=[],
                  multi_language_mode="none", multi_language_main="none", multi_language_current="none",
                  multi_language_list=[], subtitle_keywords_config=None, use_float_render=False, hdr_vivid=False)
    return dict(id=timeline_id, version=FORMAT_VERSION, new_version="195.0.0", name="", duration=duration,
                create_time=0, update_time=0, fps=float(fps), is_drop_frame_timecode=False, color_space=0,
                config=config, canvas_config=dict(ratio="9:16", width=1080, height=1920, background=None),
                group_container=None, keyframes={k: [] for k in "videos audios texts stickers filters adjusts handwrites effects".split()},
                keyframe_graph_list=[], platform=platform, last_modified_platform=platform,
                mutable_config=None, cover=None, retouch_cover=None, extra_info=None, relationships=[],
                mixed_track_mode_on=False, render_index_track_mode_on=True, free_render_index_mode_on=False,
                static_cover_image_path="", source="default", time_marks=None, path="", lyrics_effects=[],
                draft_type="video", materials={k: [] for k in MATERIALS}, tracks=[])


def asset(path, kind, info, stamp):
    s = info[kind]
    return dict(id=uid(), file_Path=str(path), extra_info=path.name, duration=s["duration"],
                metetype="video" if kind == "video" else "music", width=s["width"], height=s["height"],
                import_time=stamp//US, import_time_ms=stamp, create_time=stamp//US,
                ai_group_type="", enter_from=0, type=0, item_source=1, md5="", material_color_tag="",
                roughcut_time_range=span(0, s["duration"]), sub_time_range=span(-1, -1))


def local_material(path, kind, info, record):
    m = dict(id=uid(), unique_id=uuid4().hex, local_material_id=record["id"], category_name="local",
             path=str(path), duration=record["duration"], category_id="", source_platform=0,
             intensifies_path="", team_id="", request_id="", formula_id="", is_text_edit_overdub=False,
             is_ai_generate_content=False, aigc_history_id="", aigc_item_id="")
    if kind == "audio":
        m.update(type="extract_music", name=path.name, music_id=uid(), check_flag=1, wave_points=[],
                 app_id=0, text_id="", tone_type="", video_id="", effect_id="", resource_id="",
                 third_resource_id="", is_ugc=False, source_from="", copyright_limit_type="none",
                 music_source="", ai_music_type=0, lyric_type=0, tts_task_id="", aigc_audio_type="none")
        return m
    m.update(type="video", width=record["width"], height=record["height"], media_path="", local_id="",
             has_audio="audio" in info, reverse_path="", reverse_intensifies_path="", intensifies_audio_path="",
             cartoon_path="", material_id="", material_name=path.name, material_url="", crop_ratio="free",
             crop_scale=1.0, crop=dict(upper_left_x=0.0, upper_left_y=0.0, upper_right_x=1.0, upper_right_y=0.0,
                                       lower_left_x=0.0, lower_left_y=1.0, lower_right_x=1.0, lower_right_y=1.0),
             extra_type_option=0, stable=dict(stable_level=0, matrix_path="", time_range=span(0, 0)),
             matting=dict(flag=0, path="", interactiveTime=[], strokes=[], reverse=False, feather=0, expansion=0),
             source=0, check_flag=62978047, video_algorithm=dict(algorithms=[], time_range=None, path="",
                                                               gameplay_configs=[], ai_in_painting_config=[]),
             is_unified_beauty_mode=False, is_set_beauty_mode=False, object_locked=None, smart_motion=None,
             multi_camera_info=None, freeze=None, picture_from="none", audio_fade=None, has_sound_separated=False,
             is_video_copilot_aigc_content=False, aigc_type="none", local_material_from="",
             origin_material_id="", smart_match_info=None, beauty_face_preset_infos=[], live_photo_timestamp=-1,
             live_photo_cover_path="", surface_trackings=[], pre_applied_vip_materials=[], workflow_node_id="")
    return m


def extras(materials, kind):
    refs = []

    def add(category, **data):
        key = uid()
        materials[category].append(dict(id=key, **data))
        refs.append(key)

    if kind != "text":
        add("speeds", type="speed", mode=0, speed=1.0, curve_speed=None)
        add("placeholder_infos", type="placeholder_info", meta_type="none", res_path="", res_text="", error_path="", error_text="")
    if kind == "video":
        add("canvases", type="canvas_color", color="", blur=0.0, image="", album_image="", image_id="", image_name="", source_platform=0, team_id="")
    if kind in ("text", "video"):
        add("material_animations", type="sticker_animation", animations=[], multi_language_current="none")
    if kind == "audio":
        add("beats", type="beats", enable_ai_beats=False, gear=404, gear_count=0, mode=404, user_beats=[],
            user_delete_ai_beats=None, ai_beats=dict(melody_url="", melody_path="", beats_url="", beats_path="",
                                                    melody_percents=[0., 0., 0., 0., 0.], beat_speed_infos=[]))
    if kind != "text":
        add("sound_channel_mappings", type="", audio_channel_mapping=0, is_config_open=False)
        if kind == "video":
            add("material_colors", is_color_clip=False, is_gradient=False, solid_color="", gradient_colors=[],
                gradient_percents=[], gradient_angle=90.0, width=0.0, height=0.0)
        add("vocal_separations", type="vocal_separation", choice=0, removed_sounds=[], time_range=None,
            production_path="", final_algorithm="", enter_from="")
    return refs


def segment(kind, section, layer, item, start, length, material_id, refs):
    source = None if kind == "text" else span(micro(item.get("source_start", 0)), length)
    scale = number(item.get("scale", 1.0), "scale", 0.01, 100)
    volume = number(item.get("volume", 0.0 if kind == "video" else 1.0), "volume", 0, 100)
    points = path_points(item, length, {"graphics": .20, "captions": .68}.get(section, .5))
    clip = None if kind == "audio" else dict(scale={"x": scale, "y": scale}, transform=points[0][1],
                                            rotation=0.0, rotation3d=[], flip=dict(vertical=False, horizontal=False),
                                            alpha=number(item.get("opacity", 1.0), "opacity", 0, 1))
    video = kind == "video"
    return dict(id=uid(), source_timerange=source, target_timerange=span(start, length), render_timerange=span(0, 0),
                desc="", state=0, speed=1.0, is_loop=False, is_tone_modify=False, reverse=False,
                intensifies_audio=False, cartoon=False, volume=volume, last_nonzero_volume=1.0, clip=clip,
                uniform_scale=None if kind == "audio" else dict(on=True, value=1.0), material_id=material_id,
                extra_material_refs=refs, render_index=14000 + layer if kind == "text" else 0,
                keyframe_refs=[], enable_lut=video, enable_adjust=video, enable_hsl=False, visible=True,
                group_id="", enable_color_curves=True, enable_hsl_curves=True, track_render_index=layer,
                hdr_settings=dict(mode=1, intensity=1.0, nits=1000) if video else None, hdr_vivid_settings=None,
                enable_color_wheels=True, track_attribute=0, is_placeholder=False, template_id="",
                enable_smart_color_adjust=False, template_scene="default", common_keyframes=curves(points),
                caption_info=None, responsive_layout=dict(enable=False, target_follow="", size_layout=0,
                                                        horizontal_pos_layout=0, vertical_pos_layout=0),
                enable_color_match_adjust=False, enable_color_correct_adjust=False, enable_adjust_mask=False,
                raw_segment_id="", lyric_keyframes=None, enable_video_mask=True, digital_human_template_group_id="",
                color_correct_alg_result="", source="segmentsourcenormal", enable_mask_stroke=False,
                enable_mask_shadow=False, enable_color_adjust_pro=False, segment_color_tag="", lumi_occlusion=None)


def compose(spec, stamp, base, font):
    cache = {}
    duration, fps, tracks = lanes(spec)
    result = document(uid(), duration, fps)
    materials = result["materials"]
    group_id = uid()
    sources = {}
    for i, (kind, section, name, lane) in enumerate(tracks):
        caption = section == "captions"
        track = dict(id=uid(), type=kind, segments=[], flag=int(caption), attribute=0, name=name, is_default_name=False)
        result["tracks"].append(track)
        for start, end, datum in lane:
            if kind == "text":
                check(font and font.is_file(), "Use --font to select a local TTF or OTF file")
                m = text_material(datum, caption, group_id, font)
            else:
                path = media_file(base, datum["path"])
                if path not in cache:
                    cache[path] = probe(path)
                info = cache[path]
                check(kind in info, f"Missing {kind} stream in {path.name}")
                if kind == "video":
                    v = info[kind]
                    check(v["height"] and abs(v["width"]/v["height"] - 9/16) < .01,
                          f"Expected 9:16 video. Check {path.name}")
                key = (path, kind)
                if key not in sources:
                    sources[key] = asset(path, kind, info, stamp)
                record = sources[key]
                source_end = micro(datum.get("source_start", 0)) + end - start
                check(source_end <= record["duration"] + 2,
                      f"Cut exceeds {path.name} by {(source_end - record['duration']) / US:g}s")
                m = local_material(path, kind, info, record)
            materials[kind+"s"].append(m)
            track["segments"].append(segment(kind, section, i, datum, start, end - start, m["id"],
                                             extras(materials, kind)))
    return result, list(sources.values())


def metadata(out, stamp, doc, assets):
    return dict(draft_id=uid(), draft_name=out.name, draft_fold_path=str(out), draft_root_path=str(out.parent),
                draft_cover="draft_cover.jpg", draft_new_version="", draft_type="", draft_need_rename_folder=False,
                draft_materials=[dict(type=k, value=assets if k == 0 else []) for k in [0, 1, 2, 3, 6, 7]],
                draft_materials_copied_info=[], draft_segment_extra_info=[],
                draft_timeline_materials_size_=sum(Path(k["file_Path"]).stat().st_size for k in assets),
                draft_removable_storage_device="", tm_draft_create=stamp, tm_draft_modified=stamp,
                tm_duration=doc["duration"], tm_draft_removed=0, tm_draft_cloud_entry_id=-1,
                tm_draft_cloud_parent_entry_id=-1, tm_draft_cloud_space_id=-1, tm_draft_cloud_user_id=-1,
                tm_draft_cloud_modified=0, tm_draft_cloud_completed="", cloud_draft_cover=False,
                cloud_draft_sync=False, draft_cloud_last_action_download=False, draft_cloud_purchase_info="",
                draft_cloud_template_id="", draft_cloud_tutorial_info="", draft_cloud_videocut_purchase_info="",
                draft_is_ai_shorts=False, draft_is_cloud_temp_draft=False, draft_is_infinite_canvas_draft=False,
                draft_is_invisible=False, draft_is_pippit_draft=False, draft_is_web_article_video=False,
                draft_web_article_video_enter_from="", pippit_avatar_url="", pippit_extra_info="",
                pippit_id="", pippit_user_name="")


def write_project(stage, out, stamp, doc, assets):
    tid = doc["id"]
    sub = stage / "Timelines" / tid
    sub.mkdir(parents=True)
    for name in ("Resources", "common_attachment", "subdraft"):
        (stage / name).mkdir(exist_ok=True)
    meta = metadata(out, stamp, doc, assets)
    first_path = doc["materials"]["videos"][0]["path"]
    for a in assets:
        a["file_Path"] = draft_path(Path(a["file_Path"]), stage, out)
    for kind in ("videos", "audios"):
        for mat in doc["materials"][kind]:
            mat["path"] = draft_path(Path(mat["path"]), stage, out)
    project = dict(id=uid(), create_time=stamp, update_time=stamp, main_timeline_id=tid, version=0,
                   config=dict(color_space=-1, hdr_vivid=False, mixed_track_mode_on=False,
                               render_index_track_mode_on=False, use_float_render=False),
                   timelines=[dict(id=tid, create_time=stamp, update_time=stamp, name="Timeline 01",
                                   is_marked_delete=False)])
    save(stage/"Timelines/project.json", project)
    for folder in (stage, sub):
        save(folder/"draft_info.json", doc)
        save(folder/"attachment_pc_common.json",
             dict(ai_packaging_infos=[], commercial_music_category_ids=[], pc_feature_flag=0,
                  recognize_tasks=[], template_item_infos=[], unlock_template_ids=[], safe_area_type=0,
                  reference_lines_config=dict(horizontal_lines=[], vertical_lines=[], is_lock=False, is_visible=False)))
    save(stage/"draft_meta_info.json", meta)
    save(stage/"draft_agency_config.json",
         dict(is_auto_agency_enabled=False, is_auto_agency_popup=False, is_single_agency_mode=False,
              marterials=None, use_converter=False, video_resolution=720))
    save(stage/"draft_biz_config.json", {"timeline_settings": {tid: {"linkage_enabled": False}}})
    top = dict(creation_time=0, display_name="", filter_type=0, id="", import_time=0, import_time_us=0,
               material_color_tag="", sort_sub_type=0, sort_type=0, subdraft_filter_type=0)
    save(stage/"draft_virtual_store.json",
         dict(draft_materials=[], draft_virtual_store=[
             dict(type=0, value=[top]), dict(type=1, value=[dict(child_id=a["id"], parent_id="") for a in assets]),
             dict(type=2, value=[])]))
    (stage/"draft_settings").write_text(
        "[General]\ncolorspace_tips_do_not_remind=false\ncolorspace_tips_is_last_choose_confirm=true\n"
        f"draft_create_time={stamp//US}\ndraft_last_edit_time={stamp//US}\nreal_edit_keys=0\nreal_edit_seconds=0\n",
        encoding="utf-8")
    first = doc["tracks"][0]["segments"][0]
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-n",
                    "-ss", str(first["source_timerange"]["start"]/US), "-protocol_whitelist", "file", "-i", first_path,
                    "-map", "0:v:0", "-frames:v", "1", "-vf", "scale=360:640", "-q:v", "3",
                    "-update", "1", str(stage/"draft_cover.jpg")], check=True, timeout=45)
    return meta


def verify(folder, out, spec, base, font, copy_required=False):
    duration, fps, tracks = lanes(spec)
    bundle = folder / BUNDLE
    copied = (bundle / "timeline.json").is_file()
    check(copied or not copy_required, "Missing bundled timeline")
    if copied:
        check(bundle.resolve(strict=True) == bundle and not (bundle / "timeline.json").is_symlink(),
              "Linked media bundle")
        check(read(bundle / "timeline.json") == spec, "Different bundled timeline")
        base = bundle
    doc = read(folder/"draft_info.json")
    meta = read(folder/"draft_meta_info.json")
    index = read(folder/"Timelines/project.json")
    tid = doc["id"]
    check(re.fullmatch(r"[A-F0-9-]{36}", tid), "Invalid timeline ID")
    check(index["main_timeline_id"] == tid and [t["id"] for t in index["timelines"]] == [tid],
          "Wrong timeline index")
    check((folder/"draft_info.json").read_bytes() ==
          (folder/"Timelines"/tid/"draft_info.json").read_bytes(), "Mismatched draft_info mirrors")
    check((folder/"draft_cover.jpg").read_bytes()[:2] == b"\xff\xd8", "Missing JPEG cover")
    check(meta["draft_fold_path"] == str(out) and meta["draft_root_path"] == str(out.parent)
          and meta["draft_name"] == out.name, "Draft paths disagree")
    check(near(meta["tm_duration"], duration) and near(doc["duration"], duration) and doc["fps"] == fps,
          "Duration or frame rate mismatch")
    check((doc["canvas_config"]["width"], doc["canvas_config"]["height"]) == (1080, 1920),
          "Canvas is not 1080×1920")
    assets = {a["id"]: a for b in meta["draft_materials"] if b["type"] == 0 for a in b["value"]}
    store = read(folder/"draft_virtual_store.json")["draft_virtual_store"]
    check(set(assets) == {child["child_id"] for g in store if g["type"] == 1 for child in g["value"]},
          "Asset list does not match virtual bin")
    all_ids = set()

    def unique(key):
        check(key and key not in all_ids, "Duplicate or missing ID")
        all_ids.add(key)

    for value in [tid, meta["draft_id"], index["id"], *assets]:
        unique(value)
    mats = {}
    for group, items in doc["materials"].items():
        for mat in items:
            unique(mat["id"])
            mats[mat["id"]] = (group, mat)
    check(len(tracks) == len(doc["tracks"]), "Track count mismatch")
    used, links, seen, counts = set(), set(), {}, Counter()
    for layer, (track, (kind, section, name, lane)) in enumerate(zip(doc["tracks"], tracks)):
        unique(track["id"])
        check(track["type"] == kind and track["name"] == name and len(track["segments"]) == len(lane),
              f"Track mismatch for {name}")
        check(track["flag"] == int(section == "captions"), "Caption track flag mismatch")
        prev = 0
        for seg, (s, e, cue) in zip(track["segments"], lane):
            counts[section] += 1
            unique(seg["id"])
            length = e - s
            check(same_span(seg["target_timerange"], s, length) and s >= prev and e <= duration,
                  f"Bad target range in {name}")
            check(seg["track_render_index"] == layer, "Render order mismatch")
            prev = e
            check(seg["visible"] and seg["state"] == 0 and track["attribute"] == 0,
                  f"Disabled segment or track in {name}")
            check(seg["material_id"] not in used, "Shared material prevents independent editing")
            for key in [seg["material_id"], *seg["extra_material_refs"]]:
                check(key in mats, f"Broken reference {key}")
                used.add(key)
            category, mat = mats[seg["material_id"]]
            check(category == kind+"s", f"Material type mismatch in {name}")
            if kind == "text":
                check(seg["source_timerange"] is None and mat["type"] == ("subtitle" if section == "captions" else "text"),
                      "Text is not on an editable native track")
                payload = json.loads(mat["content"])
                check(payload["text"] == cue["text"], "Text differs from original cue")
                check(font and font.is_file(), "Missing font")
                expected = text_material(cue, section == "captions", mat["group_id"], font)
                check(payload["styles"] == json.loads(expected["content"])["styles"]
                      and all(mat[k] == expected[k] for k in (
                          "text_color", "font_path", "font_size", "border_color", "border_width",
                          "is_rich_text", "base_content", "language")), "Text styling mismatch")
            else:
                path = media_file(base, cue["path"])
                if path not in seen:
                    seen[path] = probe(path)
                info = seen[path][kind]
                record = assets[mat["local_material_id"]]
                links.add(record["id"])
                check(draft_path(path, folder, out) == mat["path"] == record["file_Path"], "Media path mismatch")
                src = micro(cue.get("source_start", 0))
                check(same_span(seg["source_timerange"], src, length) and seg["speed"] == 1.0,
                      "Source edit mismatch")
                check(near(mat["duration"], info["duration"]) and near(record["duration"], info["duration"])
                      and src + length <= info["duration"] + 2, f"Source overrun: {path.name}")
                check(seg["volume"] == cue.get("volume", 0.0 if kind == "video" else 1.0), "Mix mismatch")
                if kind == "video":
                    check((mat["width"], mat["height"]) == (info["width"], info["height"]), "Resolution mismatch")
            if kind != "audio":
                points = path_points(cue, length, {"graphics": .2, "captions": .68}.get(section, .5))
                check(seg["clip"]["transform"] == points[0][1], "Transform mismatch")
                scale = cue.get("scale", 1.0)
                check(seg["clip"]["scale"] == {"x": scale, "y": scale}
                      and seg["clip"]["alpha"] == cue.get("opacity", 1.0), "Scale or opacity mismatch")
                anim = seg["common_keyframes"]
                check(len(anim) == (2 if len(points) > 1 else 0), "Missing motion curves")
                for axis, group in zip("xy", anim):
                    counts["curves"] += 1
                    unique(group["id"])
                    check(group["property_type"] == "KFTypePosition" + axis.upper(), "Keyframe axis error")
                    values = []
                    for p in group["keyframe_list"]:
                        unique(p["id"])
                        values.append((p["time_offset"], p["values"]))
                    check(len(values) == len(points) and all(
                        near(actual, t) and val == [v[axis]] for (actual, val), (t, v) in zip(values, points)
                    ), "Keyframe timing or value mismatch")
    check(set(mats) == used and set(assets) == links, "Dangling media or unused materials")
    return dict(files_verified=True, playback_verified=False, media_copied=copied,
                draft=str(out), seconds=duration/US, fps=fps,
                tracks=len(tracks), assets=len(assets), segments=dict(counts)), meta


def root_record(meta, out):
    exclude = {"draft_materials", "draft_materials_copied_info", "draft_segment_extra_info",
               "draft_need_rename_folder", "draft_removable_storage_device", "draft_timeline_materials_size_"}
    record = {k: v for k, v in meta.items() if k not in exclude}
    record.update(draft_json_file=str(out/"draft_info.json"), draft_cover=str(out/"draft_cover.jpg"),
                  draft_timeline_materials_size=meta["draft_timeline_materials_size_"],
                  streaming_edit_draft_ready=True)
    return record


def require_closed():
    # Called only on macOS and only for an explicit write to the native index.
    result = subprocess.run(["/usr/bin/pgrep", "-x", "CapCut"], capture_output=True, timeout=10)
    check(not result.stderr and result.returncode in (0, 1), "Cannot confirm whether CapCut is running")
    check(result.returncode == 1, "Close CapCut completely before registration")


def index_snapshot(out):
    check(out.parent == ROOT.resolve(strict=True), "Register only a direct child of the native project root")
    path = out.parent/"root_meta_info.json"
    check(path.is_file() and not path.is_symlink(), "Missing or linked CapCut index")
    data = path.read_bytes()
    state = json.loads(data)
    check(state.get("root_path") == str(out.parent) and type(state.get("draft_ids")) is int
          and isinstance(state.get("all_draft_store"), list), "Unrecognized index. Refusing to update it")
    fields = ("draft_id", "draft_name", "draft_fold_path")
    check(state["draft_ids"] >= 0 and all(
        isinstance(item, dict) and all(isinstance(item.get(k), str) and item[k] for k in fields)
        for item in state["all_draft_store"]
    ), "Invalid project entries. Refusing to update the index")
    return path, data, state


def no_collision(state, out, meta):
    for draft in state["all_draft_store"]:
        check(draft.get("draft_id") != meta["draft_id"] and draft["draft_fold_path"].casefold() != str(out).casefold()
              and draft["draft_name"].casefold() != out.name.casefold(), "Project already in index")


def private_write(path, data):
    with open(path, "xb", opener=lambda name, flags: os.open(name, flags, 0o600)) as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())


def register(out, meta, snapshot):
    import fcntl

    path, original, state = snapshot
    no_collision(state, out, meta)
    backup = path.with_name(".root_meta_info." + meta["draft_id"] + ".bak")
    pending = path.with_name(".root_meta_info." + meta["draft_id"] + ".tmp")
    state["all_draft_store"].insert(0, root_record(meta, out))
    state["draft_ids"] += 1
    with path.open("rb") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
        check(path.read_bytes() == original, "Index changed before installation. No registration made")
        private_write(backup, original)
        check(backup.read_bytes() == original, "Index backup failed")
        private_write(pending, dump(state).encode("utf-8"))
        try:
            check(read(pending) == state, "Invalid temporary index")
            check(os.path.samestat(path.stat(), os.fstat(fh.fileno())) and path.read_bytes() == original,
                  "Index changed during installation. No registration made")
            os.replace(pending, path)
            check(read(path) == state, f"Index changed after installation. Backup at {backup}")
        finally:
            pending.unlink(missing_ok=True)
    return str(backup)


def verify_index(out, meta):
    _, _, state = index_snapshot(out)
    matches = [r for r in state["all_draft_store"] if r["draft_id"] == meta["draft_id"]]
    check(len(matches) == 1, "Registration missing or duplicated")
    wanted = root_record(meta, out)
    check(near(matches[0]["tm_duration"], wanted["tm_duration"]), "Wrong index duration")
    for field in ("draft_fold_path", "draft_json_file", "draft_cover", "draft_name"):
        check(matches[0][field] == wanted[field], f"Wrong index field {field}")


def run():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("timeline", type=Path, help="JSON file with media paths relative to its parent")
    parser.add_argument("--font", type=Path, help="Local TTF or OTF file for captions and graphics")
    parser.add_argument("--out", required=True, type=Path, help="New draft directory, not the drafts root")
    parser.add_argument("--copy-media", action="store_true",
                        help="Copy timeline media into the draft so it survives source cleanup")
    parser.add_argument("--verify-only", action="store_true", help="Read back the project, make no changes")
    parser.add_argument("--register", action="store_true", help="Include the native root index in this operation")
    args = parser.parse_args()
    timeline = args.timeline.expanduser().resolve(strict=True)
    base = timeline.parent
    spec = read(timeline)
    font = next((p for p in FONTS if p.is_file()), None)
    if args.font:
        font = args.font.expanduser().resolve(strict=True)
        check(font.is_file() and font.suffix.lower() in (".ttf", ".otf"), "Expected a local .ttf or .otf file")
    target = args.out.expanduser()
    check(not target.is_symlink(), "Project directory must not be a symlink")
    out = target.resolve()
    check(out.name.strip() and not out.name.startswith("."), "Supply a visible project directory")
    if args.register:
        check(sys.platform == "darwin", "Registration requires macOS")
    elif not args.verify_only:
        check(not out.is_relative_to(ROOT.resolve()), "Use --register to write a new native draft or select an offline location")
    if args.verify_only:
        result, meta = verify(out, out, spec, base, font, args.copy_media)
        if args.register:
            verify_index(out, meta)
    else:
        check(not out.exists(), f"Draft already exists: {out}. Use --verify-only or a new version")
        check(out.parent.is_dir(), f"Output parent does not exist: {out.parent}")
        snapshot = None
        if args.register:
            require_closed()
            snapshot = index_snapshot(out)
        stamp = time.time_ns() // 1000
        stage = Path(tempfile.mkdtemp(prefix=".capcut-build-", dir=out.parent))
        try:
            if args.copy_media:
                lanes(spec)
                base = copy_media(stage, base, spec)
            doc, sources = compose(spec, stamp, base, font)
            meta = write_project(stage, out, stamp, doc, sources)
            result, _ = verify(stage, out, spec, base, font, args.copy_media)
            if snapshot:
                no_collision(snapshot[2], out, meta)
                check(snapshot[0].read_bytes() == snapshot[1], "Index changed during build")
            check(not out.exists() and not out.is_symlink(), "Destination appeared during build")
            stage.rename(out)
        finally:
            if stage.exists():
                shutil.rmtree(stage)
        if args.register:
            require_closed()
            result["index_backup"] = register(out, meta, snapshot)
            verify_index(out, meta)
    result["index_verified"] = args.register
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        run()
    except (OSError, ValueError, KeyError, TypeError, AttributeError, OverflowError, subprocess.SubprocessError) as error:
        sys.exit(f"CapCut draft error: {error}")
