"""Keep the picture byte-identical on a music-only revision."""
import hashlib
import shutil

from storyboard import load, require


def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024*1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def sources(episode, plan):
    names = [b["id"] for b in plan["blocks"]]
    paths = [f"clips/{n}.mp4" for n in names]
    if (episode/"voice/narration.wav").is_file():
        paths.append("voice/narration.wav")
    else:
        paths.extend(f"voice/{n}.wav" for n in names)
    return {path: checksum(episode/path) for path in paths}


def outputs(root, plan):
    shots = [f"picture/shot{i+1:03d}.mp4" for i in range(len(plan["shots"]))]
    paths = ["picture.mp4", "plan.json", "words.json", "timeline.json", *shots]
    for name in paths:
        require((root/name).resolve().is_relative_to(root.resolve()), f"External path: {name}")
    return {name: checksum(root/name) for name in paths}


def restore(previous, plan, words, inputs, out):
    old = load(previous/"plan.json")
    def locked(p):
        return {k: v for k, v in p.items() if k not in ("boom_at", "music_ducks")}
    require(locked(plan) == locked(old) and words == load(previous/"words.json"),
            "Timing, direction or captions changed. Render without --reuse-picture")
    require(load(previous/"qa/report.json")["status"] == "pass", "Previous technical QA did not pass")
    hashes = load(previous/"media-hashes.json")
    require(inputs == hashes["sources"], "Clips or narration changed. Recheck alignment and render again")
    media = outputs(previous, plan)
    require(media == hashes["outputs"], "Previous edit changed. Rebuild from source")
    edit = load(previous/"timeline.json")
    require([s["path"] for s in edit["video"]] ==
            [n for n in media if n.startswith("picture/")], "Unexpected shot paths")
    out.mkdir(parents=True)
    (out/"picture").mkdir()
    for path in media:
        if path.endswith(".mp4"):
            shutil.copyfile(previous/path, out/path)
    return edit
