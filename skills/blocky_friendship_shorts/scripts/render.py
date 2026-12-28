"""Render a scene without captions.

    python render.py check                  is everything here?
    python render.py preview <scene>        quick low-res render + overview pictures
    python render.py final <scene>          1080x1920 with sound -> <engine>/<scene>.mp4

Options: --wide (16:9), --engine <folder>, --out <file.mp4>, --keep (keep the temporary frames).
<scene> is a file name in bounce/scenes, without .py.
"""
import argparse
import glob
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

FPS, CHUNK = 24, 60


def find_engine(given):
    if given:
        places = [given]
    else:
        places = []
        for start in (os.getcwd(), os.path.dirname(os.path.abspath(__file__))):
            while True:
                places += [start, os.path.join(start, "town-engine")]
                up = os.path.dirname(start)
                if up == start:
                    break
                start = up
    for p in places:
        if os.path.isfile(os.path.join(p, "bounce", "run.py")):
            return os.path.abspath(p)
    sys.exit("Can't find the engine (the folder with bounce/run.py). Pass it with --engine.")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, errors="replace")
    if r.returncode:
        sys.exit("FAILED: %s\n%s\n%s" % (" ".join(map(str, cmd)), r.stdout[-3000:], r.stderr[-3000:]))
    return r.stdout


def pngs(folder):
    return sorted(glob.glob(os.path.join(folder, "*.png")))


def overview(files, out_dir, step=8, cols=8, rows=3):
    """Pages of small pictures, one every `step` frames, with the time printed above each."""
    from PIL import Image, ImageDraw
    os.makedirs(out_dir, exist_ok=True)
    for old in glob.glob(os.path.join(out_dir, "overview_*.jpg")):
        os.remove(old)
    picks = list(range(0, len(files), step))
    w, h = Image.open(files[0]).size
    tw = 240 if h > w else 480
    cols = cols if h > w else 4
    th = round(tw * h / w)
    pages = []
    for p in range(0, len(picks), cols * rows):
        page = Image.new("RGB", (cols * tw, rows * (th + 16)), "black")
        draw = ImageDraw.Draw(page)
        for i, f in enumerate(picks[p:p + cols * rows]):
            x, y = (i % cols) * tw, (i // cols) * (th + 16)
            page.paste(Image.open(files[f]).convert("RGB").resize((tw, th)), (x, y + 16))
            draw.text((x + 4, y + 2), "%.2f s" % (f / FPS), fill="yellow")
        pages.append(os.path.join(out_dir, "overview_%02d.jpg" % (len(pages) + 1)))
        page.save(pages[-1], quality=88)
    return pages


def check(engine):
    blender = load(os.path.join(engine, "settings.py"), "engine_settings").blender_exe()
    rows = [("engine", engine), ("Blender", shutil.which(str(blender)) or (blender if os.path.exists(str(blender)) else None)),
            ("FFmpeg", shutil.which("ffmpeg")), ("ffprobe", shutil.which("ffprobe"))]
    rows += [(m, "ok" if importlib.util.find_spec(m) else None) for m in ("numpy", "scipy", "soundfile", "PIL")]
    for name, found in rows:
        print("%-10s %s" % (name, found or "MISSING"))
    if not all(f for _, f in rows):
        sys.exit("Something is missing: run python setup_check.py in the engine folder.")
    with open(os.path.join(engine, "bounce", "run.py"), encoding="utf-8") as fh:
        if "--no-captions" not in fh.read():
            sys.exit("The Blocky Friendship add-on is not in this engine yet: run python engine-addon/install.py <engine folder>.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=("check", "preview", "final"))
    ap.add_argument("scene", nargs="?")
    ap.add_argument("--wide", action="store_true")
    ap.add_argument("--engine")
    ap.add_argument("--out")
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    engine = find_engine(a.engine)
    check(engine)
    if a.what == "check":
        return
    if not a.scene:
        ap.error("which scene?")
    name = os.path.splitext(os.path.basename(a.scene))[0]
    scene = os.path.join(engine, "bounce", "scenes", name + ".py")
    if not os.path.isfile(scene):
        sys.exit("No such scene: " + scene)
    base = [sys.executable, os.path.join("bounce", "run.py"), scene, "--fps", str(FPS), "--sheet-only", "--no-captions"]
    pages_dir = os.path.join(engine, "bounce", "out", name + "_" + a.what)

    if a.what == "preview":
        t0 = time.time()
        run(base + ["--res", "640x360" if a.wide else "360x640", "--out", pages_dir], engine)
        for p in overview(pngs(os.path.join(pages_dir, "frames")), pages_dir):
            print("look at", p)
        print("preview took %d s" % (time.time() - t0))
        return

    # the work folder is named after the baked motion and the drawing code, so old frames are never mixed in
    data = load(scene, "scene_mod").build().bake(FPS)
    total = len(data["frames"])
    res = "1920x1080" if a.wide else "1080x1920"
    h = hashlib.sha1((res + json.dumps(data, sort_keys=True, default=str)).encode())
    for f in sorted(glob.glob(os.path.join(engine, "bounce", "render", "**", "*.*"), recursive=True)):
        if f.endswith((".py", ".json")):
            with open(f, "rb") as fh:
                h.update(fh.read())
    work = os.path.join(tempfile.gettempdir(), "blocky_shorts", "%s_%s" % (name, h.hexdigest()[:10]))
    frames = os.path.join(work, "all")
    os.makedirs(frames, exist_ok=True)
    t0 = time.time()
    for first in range(1, total + 1, CHUNK):
        last = min(total, first + CHUNK - 1)
        want = [os.path.join(frames, "%04d.png" % i) for i in range(first, last + 1)]
        if all(os.path.exists(f) for f in want):
            continue
        part = os.path.join(work, "part")
        shutil.rmtree(part, ignore_errors=True)
        run(base + ["--res", res, "--quality", "final", "--frames", "%d-%d" % (first, last), "--out", part], engine)
        for f in pngs(os.path.join(part, "frames")):
            os.replace(f, os.path.join(frames, os.path.basename(f)))
        missing = [f for f in want if not os.path.exists(f)]
        if missing:
            sys.exit("Frames missing after rendering %d-%d: %s" % (first, last, missing[:3]))
        print("frames %d-%d of %d, %d s so far" % (first, last, total, time.time() - t0), flush=True)

    wav = os.path.join(work, "audio.wav")
    print(run([sys.executable, os.path.join("bounce", "tools", "kd_sound.py"), wav, name], engine).strip())
    out = os.path.abspath(a.out or os.path.join(engine, name + ".mp4"))
    run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-start_number", "1", "-i",
         os.path.join(frames, "%04d.png"), "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
         "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], engine)
    length = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], engine))
    if abs(length - total / FPS) > 0.25:
        sys.exit("The video is %.2f s but should be %.2f s; frames kept in %s" % (length, total / FPS, work))
    for p in overview(pngs(frames), pages_dir):
        print("look at", p)
    if not a.keep:
        shutil.rmtree(work, ignore_errors=True)
        print("temporary frames deleted" if not os.path.exists(work) else "could not delete " + work)
    print("done: %s  %.2f s of video, rendered in %d s" % (out, length, time.time() - t0))


if __name__ == "__main__":
    main()
