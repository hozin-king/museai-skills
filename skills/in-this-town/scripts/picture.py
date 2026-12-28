"""Cut clean vertical plates, animate the camera, then burn one timed RGBA layer."""

from bisect import bisect_left, bisect_right
import json
import math
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw, ImageFont


_ENCODE = ["-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "15",
           "-pix_fmt", "yuv420p", "-movie_timescale", "48000", "-movflags", "+faststart"]
_FFMPEG = ["ffmpeg", "-nostdin", "-v", "error", "-n", "-xerror"]


def _probe(path, frames=False):
    if not path.is_file():
        raise FileNotFoundError(f"Missing video: {path}")
    fields = "stream=width,height,duration,nb_frames,sample_aspect_ratio:stream_side_data=rotation"
    if frames:
        fields += ":frame=best_effort_timestamp_time"
    data = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-protocol_whitelist", "file", "-select_streams", "v:0", "-show_entries", fields,
        "-of", "json", str(path.resolve())]))
    if not data.get("streams"):
        raise ValueError(f"No video stream in {path}")
    return data["streams"][0], data.get("frames", [])


def _source(path):
    stream, frames = _probe(path, frames=True)
    if (stream["width"] >= stream["height"]
            or stream.get("sample_aspect_ratio", "1:1") not in ("1:1", "N/A", "0:1")
            or any(item.get("rotation") for item in stream.get("side_data_list", []))):
        raise ValueError(f"Export an upright portrait clip with square pixels: {path}")
    duration = float(stream.get("duration", 0))
    if duration <= 0 or len(frames) < 2 or len(frames) != int(stream.get("nb_frames", len(frames))):
        raise ValueError(f"Empty, incomplete or untimed clip: {path}")
    pts = [float(frame["best_effort_timestamp_time"]) for frame in frames]
    if any(a >= b for a, b in zip(pts, pts[1:])):
        raise ValueError(f"Non-increasing frame timestamps: {path}")
    return duration, [t - pts[0] for t in pts]


def _cuts(episode, plan):
    blocks = {b["id"]: b for b in plan["blocks"]}
    sources = {}
    cursor = 0
    for shot in plan["shots"]:
        key = shot["block"]
        if key not in blocks or not str(key).isdecimal():
            raise ValueError(f"Unknown clip number: {key!r}")
        block = blocks[key]
        left, right = block["start_frame"], block["end_frame"]
        start, end = shot["start_frame"], shot["end_frame"]
        if start != cursor or not left <= start < end <= right:
            raise ValueError(f"Shot at frame {cursor} must tile the timeline inside block {key}")
        cursor = end
        path = episode / "clips" / f"{key}.mp4"
        if key not in sources:
            sources[key] = _source(path)
        duration, pts = sources[key]

        # A held frame can straddle the start of a cut, especially on VFR plates.
        # Include it for the remaining part of its display interval only.
        a, b = shot.get("source_start"), shot.get("source_end")
        if a is None:
            a = duration * (start - left) / (right - left)
        if b is None:
            b = duration * (end - left) / (right - left)
        if not 0 <= a < b <= duration + 1e-6:
            raise ValueError(f"Source interval {a}..{b} outside {duration}s in {path}")
        first = bisect_right(pts, a + 1e-6) - 1
        last = bisect_left(pts, b - 1e-6)
        if first >= last:
            raise ValueError(f"No frames in source interval {a}..{b} in {path}")
        camera = _camera(shot, end - start)
        yield path, first, last, max(0, a - pts[first]), b - a, camera, shot
    if not cursor or cursor != plan["duration_frames"]:
        raise ValueError("Shots must cover the complete episode")


def _viewport(view):
    if (not isinstance(view, (list, tuple)) or len(view) != 3
            or not all(type(v) in (int, float) and math.isfinite(v) for v in view)
            or not (1 <= view[0] <= 4 and 0 <= view[1] <= 1 and 0 <= view[2] <= 1)):
        raise ValueError("Supply both view0 and view1 as [zoom 1..4, x 0..1, y 0..1]")
    zoom, x, y = view
    size = 1 / zoom
    left, top = (1 - size) * x, (1 - size) * y
    return left, top, left + size, top + size


def _camera(shot, count):
    # Anchor coordinates measure the remaining space after zooming. Interpolate
    # the four resulting crop corners to avoid stretching or integer pan jitter.
    if "view0" in shot or "view1" in shot:
        start, end = (_viewport(shot.get(k)) for k in ("view0", "view1"))
    else:
        full = (0, 0, 1, 1)
        close = (.065, .052, .935, .922)
        left, right = (0, .06, .88, .94), (.12, .06, 1, .94)
        moves = {"hold": (full, full), "push": (full, close), "pull": (close, full),
                 "left": (right, left), "right": (left, right)}
        if shot.get("move") not in moves:
            raise ValueError(f"Invalid camera move for block {shot['block']}")
        start, end = moves[shot["move"]]
    if start == end == (0, 0, 1, 1):
        return ""
    # FFmpeg perspective counts output frames from 1. Start at exactly the
    # first view and land on the last one without a backward step at the cut.
    t = f"((on-1)/{max(1, count - 1)})"
    ease = f"({t}*{t}*(3-2*{t}))"
    corner = [f"({a:.10f}+({b-a:.10f})*{ease})" for a, b in zip(start, end)]
    points = ":".join(f"x{i}='W*{corner[2*(i%2)]}':y{i}='H*{corner[1+2*(i//2)]}'"
                      for i in range(4))
    return f",perspective={points}:eval=frame:interpolation=cubic"


def _verify_count(path, count, fps):
    stream, _ = _probe(path)
    # A 1 kHz MP4 movie clock can truncate the edit list by a fraction of
    # a millisecond even with the right frame count. CapCut consumes microseconds.
    if abs(float(stream.get("duration", 0)) - count/fps) > .000002:
        raise ValueError(f"Unexpected video duration in {path}, expected {count}/{fps} s")
    if int(stream.get("nb_frames", 0)) != count:
        raise ValueError(f"Expected {count} frames in {path}, got {stream.get('nb_frames')}")


def _shot(path, first, last, offset, duration, camera, count, target, width, height, fps):
    # Retime by display timestamps, not by frame number. AVTB is in microseconds.
    # The cloned sentinel marks the exact output end, even after a long held frame.
    speed = count / (fps * duration)
    timing = (f"if(eq(N,{last-first}),{count*1000000}/{fps},"
              f"max(0,PTS-STARTPTS-{round(offset*1000000)})*{speed:.14f})")
    filters = (
        f"trim=start_frame={first}:end_frame={last},tpad=stop=1:stop_mode=clone,"
        f"settb=AVTB,setpts='round({timing})',"
        f"fps={fps}:round=near,trim=end_frame={count},"
        f"scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={width}:{height},setsar=1,format=yuv420p{camera}")
    subprocess.run([*_FFMPEG, "-protocol_whitelist", "file", "-i", str(path.resolve()),
                    "-map", "0:v:0", "-vf", filters,
                    *_ENCODE, str(target.resolve())], check=True)
    _verify_count(target, count, fps)


def _font(font):
    if font:
        return str(font)
    for name in ["/System/Library/Fonts/Supplemental/Arial Black.ttf",
                 "C:/Windows/Fonts/ariblk.ttf", "C:/Windows/Fonts/arialbd.ttf",
                 "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"]:
        try:
            return ImageFont.truetype(name, 32).path
        except OSError:
            pass
    raise FileNotFoundError("Supply a bold .ttf or .otf font with --font")


def _label(cue, font, width, height):
    text = cue["text"].strip()
    size, stroke = int(cue.get("font_size", 84)), int(cue.get("outline_px", 8))
    if not text or len(text) > 300 or not 1 <= size <= 512 or not 0 <= stroke <= 48:
        raise ValueError(f"Check label length, size and outline: {text[:40]!r}")
    measure = ImageDraw.Draw(Image.new("L", (1, 1)))
    # Typeset at 2x and shrink long lines to fit without clipping.
    while True:
        style = dict(font=ImageFont.truetype(font, size * 2), stroke_width=stroke * 2,
                     align="center", spacing=stroke * 4)
        x, y, r, b = measure.multiline_textbbox((0, 0), text, **style)
        w, h = math.ceil(r - x), math.ceil(b - y)
        if min(w, h) <= 0:
            raise ValueError(f"Unrenderable label: {text[:40]!r}")
        factor = min(1.68 * width / w, .40 * height / h)
        if factor >= 1:
            break
        size, stroke = int(size * factor), round(stroke * factor)
        if size < 1:
            raise ValueError(f"Label too long to fit: {text[:40]!r}")
    cue.update(font_size=size, outline_px=stroke)
    image = Image.new("RGBA", (w, h))
    ImageDraw.Draw(image).multiline_text(
        (-x, -y), text, fill=cue.get("color", "#FFFFFF"),
        stroke_fill=cue.get("outline", cue.get("outline_color", "#101320")), **style)
    return image.resize((max(1, w // 2), max(1, h // 2)), Image.Resampling.LANCZOS)


def _positions(cue, image, width, height, fps, count):
    start, end = cue["start"], cue["end"]
    first, last = round(start * fps), round(end * fps)
    if not 0 <= first < last <= count:
        raise ValueError(f"Invalid cue interval {start}..{end}")
    keys = cue.get("keyframes") or []
    prev = -1
    for k in keys:
        if not (0 <= k["t"] <= end - start + 1e-6 and k["t"] > prev):
            raise ValueError(f"Check keyframe times for {cue['text']!r}")
        prev = k["t"]
    # Keep placement in sync with the editable timeline, including moving counters.
    mx = .08 + image.width / (2 * width)
    half_height = image.height / (2 * height)
    for p in [cue, *keys]:
        if not (0 <= p["x"] <= 1 and 0 <= p["y"] <= 1):
            raise ValueError(f"Unnormalized placement for {cue['text']!r}")
        p["x"] = min(1 - mx, max(mx, p["x"]))
        p["y"] = min(.80 - half_height, max(.055 + half_height, p["y"]))
    if not keys or keys[0]["t"] > 0:
        keys = [dict(t=0, x=cue["x"], y=cue["y"]), *keys]
        if cue.get("keyframes"):
            cue["keyframes"] = keys
    i = 0
    for frame in range(first, last):
        t = max(0, frame / fps - start)
        while i + 1 < len(keys) and t >= keys[i + 1]["t"]:
            i += 1
        a, b = keys[i], keys[min(i + 1, len(keys) - 1)]
        weight = (t - a["t"]) / (b["t"] - a["t"]) if a is not b else 0
        x = a["x"] + weight * (b["x"] - a["x"])
        y = a["y"] + weight * (b["y"] - a["y"])
        yield frame, round(width * x - image.width / 2), round(height * y - image.height / 2)


def _overlay(timeline, width, height, fps, count, font):
    cues = timeline.get("graphics", []) + timeline.get("captions", [])
    if not cues:
        return None
    face = _font(font)
    sprites = []
    frames = [[] for _ in range(count)]
    for i, cue in enumerate(cues):
        cue.setdefault("x", .5)
        cue.setdefault("y", .68)
        image = _label(cue, face, width, height)
        sprites.append(image)
        for frame, x, y in _positions(cue, image, width, height, fps, count):
            frames[frame].append((i, x, y))

    def pixels():
        previous = None
        for layers in frames:
            if layers != previous:
                plane = Image.new("RGBA", (width, height))
                for index, x, y in layers:
                    plane.alpha_composite(sprites[index], (x, y))
                rgba = plane.tobytes()
                previous = layers
            yield rgba

    return pixels()


def render_picture(episode: Path, plan: dict, timeline: dict, out: Path, font=None) -> Path:
    """Render silent shot media and picture.mp4. Update timeline in place."""
    w, h, fps, count = (plan[k] for k in ("width", "height", "fps", "duration_frames"))
    cuts = list(_cuts(episode, plan))
    overlay = _overlay(timeline, w, h, fps, count, font)
    folder = out / "picture"
    folder.mkdir(parents=True)
    video = []
    for index, (path, first, last, offset, duration, camera, shot) in enumerate(cuts, 1):
        target = folder / f"shot{index:03d}.mp4"
        length = shot["end_frame"] - shot["start_frame"]
        _shot(path, first, last, offset, duration, camera, length, target, w, h, fps)
        start, end = (round(shot[k] / fps, 6) for k in ("start_frame", "end_frame"))
        video.append(dict(path=target.relative_to(out).as_posix(), track="V1 · Picture",
                          start=start, end=end, duration=round(end - start, 6),
                          source_start=0, volume=0, scale=1))

    # Relative names here are generated by us. Avoid interpolating user paths or
    # caption text into either a filter graph or the concat file.
    concat = folder / "cut.ffconcat"
    concat.write_text("".join(f"file shot{i:03d}.mp4\n" for i in range(1, len(cuts) + 1)))
    output = out / "picture.mp4"
    cmd = [*_FFMPEG, "-f", "concat", "-i", str(concat.resolve())]
    clock = f"settb=1/{fps},setpts=N"
    if overlay is None:
        subprocess.run([*cmd, "-vf", clock, *_ENCODE, str(output.resolve())], check=True)
    else:
        cmd += ["-f", "rawvideo", "-pixel_format", "rgba", "-video_size", f"{w}x{h}",
                "-framerate", str(fps), "-i", "pipe:0", "-filter_complex",
                f"[0:v]{clock}[cut];[cut][1:v]overlay=shortest=1", *_ENCODE, str(output.resolve())]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
            with proc.stdin:
                for pixels in overlay:
                    proc.stdin.write(pixels)
            if proc.wait():
                raise subprocess.CalledProcessError(proc.returncode, cmd)
    _verify_count(output, count, fps)
    timeline["video"] = video
    return output
