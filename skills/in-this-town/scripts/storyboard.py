"""Make a paced first pass. The skill supplies the direction before preparation."""
import hashlib
import json
import math
from pathlib import Path
import re
import tempfile

FPS = 60
VIDEO = ("muse-video-2", "higgsfield-auto", "local", "existing", "blender")
STYLE = ("Original six-part block people with short cylindrical heads, square 2x2 torsos "
         "and four rigid 1x2 limbs rotating at shoulders and hips. Flat hand bands, no "
         "fingers. Simple expressive faces, tactile toy surfaces. Bright stylized 3D, clean shapes, "
         "soft key light, readable silhouettes. Vertical 9:16. Keep headroom and lower "
         "third clear. No logos, letters, captions, counters, game UI, speech or music.")
MOVES = ("hold", "push", "pull", "left", "right")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def load(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def write(path, data):
    """Only derived files use this helper. Reject links and replace atomically."""
    require(not path.is_symlink(), f"Refusing to replace symlink {path}")
    if not isinstance(data, str):
        data = json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as f:
        f.write(data)
    Path(f.name).replace(path)


def chunks(words, target, limit):
    """Prefer a full stop or a clause, penalize very short tails."""
    i = 0
    while i < len(words):
        remaining = len(words) - i
        if remaining <= min(limit, target * 1.22):
            yield i, len(words)
            return
        def cost(n):
            tail = remaining - n
            word = words[i + n - 1].rstrip('”’"\')')
            penalty = 0 if word.endswith((".", "?", "!")) else (
                .14 if word.endswith((",", ":", ";")) else .30)
            return abs(n / target - 1) + penalty + (1 if 0 < tail < target * .48 else 0)
        n = min(range(max(1, round(target * .56)), min(limit, remaining) + 1), key=cost)
        yield i, i + n
        i += n


def create(script, episode, wpm=223, language="auto", video="muse-video-2"):
    raw = script.read_text(encoding="utf-8-sig")
    words = raw.split()
    require(words and "\x00" not in raw, "Supply non-empty plain narration in UTF-8")
    require(100 <= wpm <= 260, "Use 100–260 words per minute")
    length = max(30, round(len(words) * FPS * 60 / wpm))
    def frame(i):
        return round(i * length / len(words))

    blocks, shots = [], []
    for num, (i, j) in enumerate(chunks(words, min(15, wpm / 12), min(25, wpm // 6)), 1):
        key = f"{num:02d}"
        blocks.append(dict(id=key, text=" ".join(words[i:j]), start_frame=frame(i),
                           end_frame=frame(j), source_seconds=max(5, min(10, math.ceil((j-i)/3))),
                           character_ids=[], scene="", role=""))
        for a, b in chunks(words[i:j], max(2, wpm * 1.44 / 60), max(4, round(wpm * 2.2 / 60))):
            shots.append(dict(block=key, start_frame=frame(i+a), end_frame=frame(i+b),
                              trigger=i+a, move="hold", action="", caption_y=.68))
    plan = dict(version=1, video=video, title=script.stem, language=language, fps=FPS, width=1080, height=1920,
                wpm=wpm, duration_frames=length, style_key=STYLE, cast=[], blocks=blocks,
                shots=shots, graphics=[], boom_at=None, music_ducks=[])
    episode.mkdir(parents=True)
    for d in ("clips", "voice"):
        (episode / d).mkdir()
    write(episode / "source.txt", raw)
    write(episode / "plan.json", plan)
    write(episode / "jobs.json", [])
    write(episode / "notes.md", "# Catatan episode\n\nRencana awal. Belum ada generasi atau biaya.\n")
    return plan


def finite(x):
    return type(x) in (float, int) and math.isfinite(x)


def filled(text):
    return isinstance(text, str) and bool(text.strip())


def media_ids(item):
    refs = item.get("image_ids", [])
    require(isinstance(refs, list) and all(isinstance(x, str) and
            re.fullmatch(r"[A-Za-z0-9_:.\-]{1,256}", x) for x in refs),
            "Use a list of confirmed image IDs, never URLs, tokens or paths")
    return refs


def block_refs(b, cast):
    refs = [image for key in b["character_ids"] for image in media_ids(cast[key])]
    refs = list(dict.fromkeys(refs + media_ids(b)))
    require(len(refs) <= 20, f"Too many reference images for block {b['id']}")
    return refs


def validate(episode):
    p = load(episode / "plan.json")
    words = (episode / "source.txt").read_text(encoding="utf-8").split()
    require((p["version"], p["fps"], p["width"], p["height"]) == (1, FPS, 1080, 1920),
            "Expected plan v1, 1080x1920 at 60fps")
    require(filled(p["style_key"]) and filled(p["title"]) and filled(p["language"])
            and p["language"] != "auto", "Set title, style_key and language (id, en, ...)")
    require(type(p["duration_frames"]) is int and p["duration_frames"] >= 30, "Invalid duration")
    require(type(p["wpm"]) is int and 100 <= p["wpm"] <= 260, "Invalid wpm")
    require(p.get("video") in VIDEO, f"Select video from {VIDEO}")
    if "world_key" in p:
        require(filled(p["world_key"]), "Describe the fixed world or remove world_key")
    cast = {}
    for c in p["cast"]:
        key = c["id"]
        require(re.fullmatch("[A-Za-z0-9_-]+", key) and key not in cast and filled(c["description"]),
                f"Invalid or duplicate character {key}")
        media_ids(c)
        if "color" in c:
            require(re.fullmatch("#[0-9a-fA-F]{6}", c["color"]), f"Invalid shirt color in {key}")
        cast[key] = c
    require(cast, "Design the cast in plan.json")
    indices = {}
    for field in ("blocks", "shots"):
        cursor = 0
        for b in p[field]:
            a, z = b["start_frame"], b["end_frame"]
            require(type(a) is int and type(z) is int and cursor == a < z,
                    f"Check {field} at frame {cursor} for overlaps or gaps")
            cursor = z
        require(cursor == p["duration_frames"], f"{field} must span the full episode")
    offset = 0
    for b in p["blocks"]:
        k = b["id"]
        require(re.fullmatch("[0-9]{2,}", k) and k not in indices, f"Check block id {k}")
        require(filled(b["text"]) and filled(b["scene"]) and filled(b["role"]),
                f"Complete text, scene and role in block {k}")
        require(type(b["source_seconds"]) is int and 5 <= b["source_seconds"] <= 10,
                f"Use 5–10 source seconds in {k}")
        require(isinstance(b["character_ids"], list) and all(c in cast for c in b["character_ids"]),
                f"Unknown character in {k}")
        require(len(set(b["character_ids"])) == len(b["character_ids"]), f"Repeated actor in {k}")
        block_refs(b, cast)
        tokens = b["text"].split()
        require(words[offset:offset+len(tokens)] == tokens, f"Narration changed in {k}")
        indices[k] = b, offset, offset + len(tokens)
        offset += len(tokens)
    require(offset == len(words), "Missing ending of narration")
    last = -1
    for s in p["shots"]:
        b, lo, hi = indices[s["block"]]
        require(b["start_frame"] <= s["start_frame"] < s["end_frame"] <= b["end_frame"],
                f"Shot crosses block {b['id']}")
        t = s["trigger"]
        require(type(t) is int and lo <= t < hi and t > last and
                (s["start_frame"] != b["start_frame"] or t == lo), "Check zero-based word triggers")
        last = t
        require(s["move"] in MOVES and filled(s["action"]), f"Direct shot at frame {s['start_frame']}")
        require(finite(s.get("caption_y", .68)) and .10 <= s.get("caption_y", .68) <= .78,
                "Keep captions within safe bounds")
        require(finite(s.get("caption_x", .5)) and .08 <= s.get("caption_x", .5) <= .92,
                "Check caption_x")
        require(type(s.get("caption_size", 84)) is int and 24 <= s.get("caption_size", 84) <= 180,
                "Use caption_size between 24 and 180 px")
        require(s.get("pose", "idle") in ("idle", "walk", "jump", "wave", "point", "shock")
                and s.get("prop", "none") in ("none", "ball", "coin", "box"),
                f"Check local pose and prop in {b['id']}. Use action for free-form direction")
        if "view0" in s or "view1" in s:
            for name in ("view0", "view1"):
                v = s.get(name)
                require(isinstance(v, list) and len(v) == 3 and all(finite(x) for x in v)
                        and 1 <= v[0] <= 4 and 0 <= v[1] <= 1 and 0 <= v[2] <= 1,
                        "Set view0 and view1 as [zoom 1..4, x 0..1, y 0..1]")
        if "source_start" in s or "source_end" in s:
            require(finite(s.get("source_start")) and finite(s.get("source_end"))
                    and 0 <= s["source_start"] < s["source_end"], "Check source seconds")
    duration = p["duration_frames"] / FPS
    boom = p.get("boom_at")
    require(boom is None or (finite(boom) and 0 <= boom <= duration - .05), "Check boom_at")
    require(isinstance(p.get("music_ducks", []), list), "Use a list of music_ducks")
    for dip in p.get("music_ducks", []):
        require(all(finite(dip[k]) for k in ("start", "end", "db")) and
                0 <= dip["start"] < dip["end"] <= duration + 1e-6 and -24 <= dip["db"] < 0,
                "Invalid music duck. Use start, end and db in [-24,0)")
    for g in p["graphics"]:
        if "owner" in g:
            require(g["owner"] in cast or g["owner"] == "world", "Unknown graphic owner")
        if "reason" in g:
            require(filled(g["reason"]), "Describe what causes the graphic to appear or change")
        for name in ("color", "outline", "outline_color"):
            if name in g:
                require(re.fullmatch("#[0-9a-fA-F]{6}", g[name]), f"Use #RRGGBB for {name}")
        require(filled(g["text"]) and finite(g["start"]) and finite(g["end"])
                and 0 <= round(g["start"]*FPS) < round(g["end"]*FPS) <= p["duration_frames"]
                and 0 <= g["start"] < g["end"] <= duration + .000001, "Check graphic span")
        previous = -1
        for point in [g, *g.get("keyframes", [])]:
            require(all(finite(point[d]) and 0 <= point[d] <= 1 for d in ("x", "y")),
                    "Use normalized x, y for overlays")
            if point is not g:
                t = point["t"]
                require(finite(t) and 0 <= t <= g["end"] - g["start"] + 1e-6 and t > previous,
                        "Check relative keyframe times")
                previous = t
    return p


def prepare(episode):
    p = validate(episode)
    lines = [f"# {p['title']}", "", f"{p['video']} · {p['duration_frames']/FPS:.2f} detik · "
             f"{len(p['blocks'])} klip · {len(p['shots'])} shot · {p['language']}", "",
             "## Tokoh", ""]
    actors = {c["id"]: c for c in p["cast"]}
    cast = {k: c["description"] for k, c in actors.items()}
    if p.get("world_key"):
        lines += [p["world_key"], ""]
    lines += [f"- **{key}** — {desc}" for key, desc in cast.items()]
    words = (episode / "source.txt").read_text(encoding="utf-8").split()
    plan_hash = hashlib.sha256(json.dumps(p, sort_keys=True, ensure_ascii=False,
                                         allow_nan=False).encode()).hexdigest()
    prompts = []
    for b in p["blocks"]:
        k, a, z = b["id"], b["start_frame"], b["end_frame"]
        lines += ["", f"## {k} · {b['role']} · {a/FPS:.2f}–{z/FPS:.2f} s", "",
                  "> " + b["text"], "", b["scene"], ""]
        directions = [p["style_key"]]
        if "world_key" in p:
            directions.append(p["world_key"])
        directions.extend(f"{key} — {cast[key]}" for key in b["character_ids"])
        directions.append(b["scene"])
        for shot in p["shots"]:
            if shot["block"] != k:
                continue
            left, right = shot["start_frame"], shot["end_frame"]
            lines.append(f"- {left/FPS:.2f}–{right/FPS:.2f} s · {shot['move']} · "
                         f"“{words[shot['trigger']]}” → {shot['action']}")
            ratio = b["source_seconds"] / (z-a)
            directions.append(f"{(left-a)*ratio:.2f}–{(right-a)*ratio:.2f}s {shot['action']}")
        prompt = "\n".join(directions)
        request = None
        if p["video"] in ("muse-video-2", "higgsfield-auto"):
            params = dict(model="auto", prompt=prompt, aspect_ratio="9:16",
                          duration=b["source_seconds"], count=1)
            if p["video"] == "muse-video-2":
                params.update(model="muse_video_2_0", mode="generate")
            refs = block_refs(b, actors)
            if refs:
                params["medias"] = [dict(role="image", value=x) for x in refs]
            request = dict(connector="Higgsfield MCP", operation="estimate_video_cost", params=params)
        prompts.append(dict(block=k, seconds=b["source_seconds"], prompt=prompt,
                            estimate=request, plan_sha256=plan_hash,
                            prompt_sha256=hashlib.sha256(prompt.encode()).hexdigest(),
                            voice_line=b["text"], clip=f"clips/{k}.mp4", voice=f"voice/{k}.wav"))
    lines.extend(["", "## Grafik di tahap edit", ""])
    values = {}
    for g in sorted(p["graphics"], key=lambda g: g["start"]):
        owner = g.get("owner")
        before = values.get(owner, "…") if owner else ""
        change = f"{owner} · {before} → " if owner else ""
        reason = " · " + g["reason"] if g.get("reason") else ""
        lines.append(f"- {g['start']}–{g['end']} s · {change}{g['text']} · ({g['x']}, {g['y']}){reason}")
        values[owner] = g["text"]
    if not p["graphics"]:
        lines.append("Tanpa grafik tambahan.")
    write(episode / "storyboard.md", "\n".join(lines) + "\n")
    write(episode / "prompts.json", prompts)
    return p
