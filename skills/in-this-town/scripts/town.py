#!/usr/bin/env python3
"""Plan, preview and assemble a vertical episode. No accounts or network calls."""
import argparse
from copy import deepcopy
import importlib
from pathlib import Path
import shutil
import subprocess
import sys

import captions
from storyboard import FPS, VIDEO, create, load, prepare, require, validate, write


def doctor(strict=False, font=None):
    missing = []
    print("Python", sys.version.split()[0], sys.executable)
    if sys.version_info < (3, 10):
        missing.append("Python 3.10+")
    for name in ("ffmpeg", "ffprobe", "say", "espeak-ng", "espeak", "whisper"):
        path = shutil.which(name)
        print(name, path or "—")
        if not path and name in ("ffmpeg", "ffprobe"):
            missing.append(name)
    for name in ("numpy", "PIL"):
        try:
            print(name, importlib.import_module(name).__version__)
        except (ImportError, OSError):
            missing.append(name if name != "PIL" else "Pillow")
    if "Pillow" not in missing:
        try:
            from PIL import ImageFont
            from picture import _font
            print("Font", ImageFont.truetype(_font(font), 30).path)
        except OSError:
            missing.append("a readable bold font (--font)")
    if "ffmpeg" not in missing:
        for option, names in [
            ("-encoders", "libx264 aac"),
            ("-filters", "perspective overlay tpad scale fps atempo loudnorm silencedetect "
                         "blackdetect freezedetect vfrdet")]:
            raw = subprocess.check_output(["ffmpeg", "-hide_banner", option], text=True)
            found = {row.split()[1] for row in raw.splitlines() if len(row.split()) >= 2}
            missing.extend(name for name in names.split() if name not in found)
    if missing:
        message = "Missing for media processing: " + ", ".join(missing)
        if strict:
            raise RuntimeError(message)
        print(message)
    else:
        print("Local media checks passed. Voice engines, models and connectors need separate tests.")


def timeline(p):
    return dict(duration=round(p["duration_frames"]/FPS, 6), canvas=[p["width"], p["height"]],
                fps=FPS, video=[], audio=[], graphics=deepcopy(p["graphics"]), captions=[])


def mux(picture, audio, movie):
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", "-i", str(picture), "-i",
                    str(audio), "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy",
                    "-c:a", "aac", "-ar", "48000", "-b:a", "256k", "-movie_timescale",
                    "48000", "-movflags", "+faststart", str(movie)], check=True)


def save_edit(out, edit, plan):
    write(out / "plan.json", plan)
    write(out / "timeline.json", edit)
    write(out / "captions.srt", captions.srt(edit["captions"]))


def sync_cuts(plan, stamps):
    """Match within-clip cuts to trigger words. Block edges keep the mixed VO intact."""
    p = deepcopy(plan)
    captions.validate(p, stamps)
    shots = p["shots"]
    for previous, shot in zip(shots, shots[1:]):
        if previous["block"] != shot["block"]:
            continue
        frame = round(stamps[shot["trigger"]]["s"] * FPS)
        previous["end_frame"] = shot["start_frame"] = frame
    for shot in shots:
        require(shot["start_frame"] < shot["end_frame"],
                f"Trigger outside its block in {shot['block']}. Review the plan")
    return p


def render(episode, p, out, font, sync=False, previous=None):
    import reuse
    from check import run_checks
    from picture import render_picture
    from sound import mix_audio
    stamps = load(episode / "words.json")
    if sync:
        p = sync_cuts(p, stamps)
    inputs = reuse.sources(episode, p)
    if previous is not None:
        require(not font, "A font change requires a new render")
        edit = reuse.restore(previous, p, stamps, inputs, out)
        picture = out / "picture.mp4"
    else:
        edit = timeline(p)
        edit["captions"] = captions.captions(p, stamps)
        out.mkdir(parents=True)
    audio = mix_audio(episode, p, edit, out)
    if previous is None:
        picture = render_picture(episode, p, edit, out, font)
    save_edit(out, edit, p)
    write(out / "words.json", stamps)
    write(out / "media-hashes.json", dict(sources=inputs, outputs=reuse.outputs(out, p)))
    movie = out / "final.mp4"
    mux(picture, audio, movie)
    result = run_checks(movie, p, edit, out)
    print(movie, "·", out / "qa/checks.md")
    require(result["status"] == "pass", "DRAFT · technical QA failed, inspect qa/report.json")
    print("Technical checks passed. Draft pending visual and listening review.")


def preview(episode, p, out, font, voice, mute):
    from animatic import render_clips
    from picture import render_picture
    from sound import mix_audio
    from speech import synthesize
    out.mkdir(parents=True)
    work = out / "sources"
    for d in ("clips", "voice"):
        (work / d).mkdir(parents=True)
    edit = timeline(p)
    edit["preview"] = True
    edit["captions"] = captions.captions(p)
    edit["timing"] = "estimated"
    audio = None
    if not mute:
        try:
            synthesize(work, p, voice)
            audio = mix_audio(work, p, edit, out)
        except (ValueError, RuntimeError, OSError, subprocess.CalledProcessError) as exc:
            print(f"Voice unavailable, making silent preview. {exc}", file=sys.stderr)
    render_clips(work, p)
    small = deepcopy(p)
    small.update(width=540, height=960)
    # These in/out points refer to actual production plates, not the generated poses.
    for shot in small["shots"]:
        shot.pop("source_start", None)
        shot.pop("source_end", None)
    edit["canvas"] = [540, 960]
    for cue in edit["graphics"] + edit["captions"]:
        cue["font_size"] = max(1, round(cue.get("font_size", 84) / 2))
        cue["outline_px"] = round(cue.get("outline_px", 8) / 2)
    picture = render_picture(work, small, edit, out, font)
    save_edit(out, edit, p)
    movie = out / "preview.mp4"
    if audio:
        mux(picture, audio, movie)
    else:
        picture.rename(movie)
    print(movie, "· DRAFT · estimated captions ·", "local voice" if audio else "silent")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("doctor", help="check local dependencies")
    check.add_argument("--strict", action="store_true")
    check.add_argument("--font", type=Path)
    quick = commands.add_parser("draft", help="one-step offline rehearsal from plain spoken text")
    quick.add_argument("script", type=Path)
    quick.add_argument("--out", type=Path, required=True)
    quick.add_argument("--language", choices=("auto", "id", "en"), default="auto")
    quick.add_argument("--wpm", type=int)
    quick.add_argument("--voice")
    quick.add_argument("--mute", action="store_true")
    quick.add_argument("--font", type=Path)
    start = commands.add_parser("plan", help="create an editable episode from narration")
    start.add_argument("script", type=Path)
    start.add_argument("--video", choices=VIDEO, default="muse-video-2")
    start.add_argument("--language", default="auto")
    start.add_argument("--wpm", type=int, default=223)
    start.add_argument("--out", required=True, type=Path)
    for name, goal in [
        ("prepare", "validate direction and compile prompts and storyboard"),
        ("preview", "make an offline 3D animatic with estimated word timing"),
        ("audio", "mix sources for word alignment"),
        ("align", "import Whisper JSON with word timestamps for the voice stem"),
        ("render", "assemble final sources and run technical QA"),
    ]:
        sub = commands.add_parser(name, help=goal)
        sub.add_argument("episode", type=Path)
        if name in ("audio", "render", "preview"):
            sub.add_argument("--out", required=True, type=Path)
        if name in ("render", "preview"):
            sub.add_argument("--font", type=Path)
        if name == "preview":
            sub.add_argument("--mute", action="store_true")
            sub.add_argument("--voice")
        if name == "render":
            sub.add_argument("--reuse-picture", type=Path, metavar="PREVIOUS",
                             help="reuse a verified cut when changing music or boom only")
            sub.add_argument("--sync-cuts", action="store_true",
                             help="set within-block cuts on measured trigger words")
        if name == "align":
            sub.add_argument("transcript", type=Path)
    args = parser.parse_args()
    cmd = args.command
    if cmd == "doctor":
        return doctor(args.strict, args.font)
    if hasattr(args, "out"):
        out = args.out.absolute()
        require(not out.exists(), f"Choose a fresh output folder, found {out}")
    if cmd == "draft":
        from draft import draft
        episode = out / "episode"
        plan = draft(args.script, episode, args.language, args.wpm)
        print(f"Draft · {plan['language']} · {plan['wpm']} wpm · keyword-based poses, one stand-in")
        preview(episode, plan, out / "preview", args.font, args.voice, args.mute)
        return
    if cmd == "plan":
        plan = create(args.script, out, args.wpm, args.language, args.video)
        print(out / "plan.json", f"· {len(plan['blocks'])} clips · {len(plan['shots'])} shots"
              f" · {plan['duration_frames']/FPS:.2f}s · fill in direction before prepare")
        return
    episode = args.episode.resolve(strict=True)
    if cmd == "prepare":
        prepare(episode)
        print(episode / "storyboard.md", "·", episode / "prompts.json")
        return
    p = validate(episode)
    if cmd == "preview":
        preview(episode, p, out, args.font, args.voice, args.mute)
    elif cmd == "audio":
        from sound import mix_audio
        out.mkdir(parents=True)
        mix_audio(episode, p, timeline(p), out)
        print(out / "audio/voice.wav", "·", out / "audio-report.json")
    elif cmd == "align":
        captions.import_whisper(episode, p, args.transcript)
        print(episode / "words.json")
    else:
        render(episode, p, out, args.font, args.sync_cuts, args.reuse_picture)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, RuntimeError, OSError, ImportError, KeyError, TypeError,
            subprocess.CalledProcessError) as error:
        sys.exit(f"town: {error}")
