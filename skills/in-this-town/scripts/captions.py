"""Keep spelling, measured word times and display timing as separate data."""
from bisect import bisect_right
import math
import re
import unicodedata

from storyboard import FPS, finite, load, require, write


def tokens(plan):
    return [word for block in plan["blocks"] for word in block["text"].split()]


def key(word):
    # Only ignore surrounding punctuation. Losing a sign, decimal or percentage
    # changes the plot in a counter-based story.
    word = unicodedata.normalize("NFC", word).casefold().replace("’", "'").replace("−", "-")
    return word.strip('.,!?;:…“”"«»()[]{}‘\'') or word


def validate(plan, stamps):
    source = tokens(plan)
    require(isinstance(stamps, list), "Expected a list of word timestamps")
    require(len(stamps) == len(source),
            f"Expected {len(source)} timestamps, got {len(stamps)}. Check the transcript")
    last = 0
    for i, (spelling, cue) in enumerate(zip(source, stamps)):
        require(isinstance(cue, dict) and isinstance(cue.get("w"), str), f"Invalid word {i+1}")
        require(key(spelling) == key(cue["w"].strip()),
                f"Word {i+1}: expected {spelling!r}, received {cue['w']!r}")
        a, z = cue.get("s"), cue.get("e")
        require(finite(a) and finite(z) and last <= a < z <= plan["duration_frames"]/FPS + .000001,
                f"Word {i+1} overlaps, has no duration or lies outside the episode")
        last = z
    return stamps


def import_whisper(episode, plan, transcript):
    """Rejoin split contractions and hyphenated words only on exact reconstruction."""
    path = episode / "words.json"
    require(not path.exists(), f"Preserve the existing {path} before importing again")
    data = load(transcript)
    rows = [w for segment in data["segments"] for w in segment["words"]]
    stamps = []
    pos = 0
    for i, spelling in enumerate(tokens(plan)):
        first, combined = pos, ""
        while pos < len(rows):
            r = rows[pos]
            part = r["word"].strip()
            require(part and finite(r["start"]) and finite(r["end"]) and 0 <= r["start"] < r["end"]
                    and (pos == 0 or rows[pos-1]["end"] <= r["start"]),
                    f"Check source timestamp {pos+1}")
            if pos != first:
                require(r["start"] - rows[pos-1]["end"] <= .15,
                        f"Review pause inside word {i+1}")
            combined += part
            pos += 1
            if key(combined) == key(spelling):
                stamps.append(dict(w=spelling, s=rows[first]["start"], e=r["end"]))
                break
            require(key(spelling).startswith(key(combined)) and pos - first < 6,
                    f"Word {i+1}: expected {spelling!r}, received {combined!r}. Review the recording")
    require(pos == len(rows), "Transcript contains extra words")
    validate(plan, stamps)
    display_frames(stamps, plan["duration_frames"])
    write(path, stamps)


def display_frames(stamps, count):
    """Fit readable one-word labels within ±150 ms using a bounded dynamic program.

    At most 19 candidates per onset at 60 fps. Minimize shortfalls below eight
    frames first, then squared timing error. Never alter the source timestamps.
    """
    costs = {}
    back = []
    previous = -1
    for i, cue in enumerate(stamps):
        target = FPS * cue["s"]
        nearest = round(target)
        require(previous < nearest < count, f"Word {i+1} needs a visible frame. Review its onset")
        previous = nearest
        lo = max(0, math.ceil(target - FPS*.15))
        hi = min(count-1, math.floor(target + FPS*.15))
        current, pointers = {}, {}
        for f in range(lo, hi+1):
            if i == 0:
                current[f] = (0, (target-f)**2)
                pointers[f] = None
                continue
            best = min(((penalty + max(0, 8-(f-last))**2, err, last)
                        for last, (penalty, err) in costs.items() if last < f), default=None)
            if best is not None:
                penalty, err, last = best
                current[f] = (penalty, err+(target-f)**2)
                pointers[f] = last
        costs = current
        back.append(pointers)
    f = min(costs, key=lambda t: (costs[t][0]+max(0, 8-(count-t))**2, costs[t][1]))
    result = []
    for pointers in reversed(back):
        result.append(f)
        f = pointers[f]
    return result[::-1]


def captions(plan, stamps=None):
    source = tokens(plan)
    count = plan["duration_frames"]
    if stamps is None:
        # Synthetic timing is reserved for the explicitly labelled preview.
        stamps = []
        for b in plan["blocks"]:
            n = len(b["text"].split())
            step = (b["end_frame"] - b["start_frame"]) / n
            start = b["start_frame"]
            stamps.extend(dict(s=(start+i*step)/FPS, e=(start+(i+1)*step)/FPS) for i in range(n))
    else:
        validate(plan, stamps)
    shots = plan["shots"]
    boundaries = [s["start_frame"] for s in shots]
    starts = display_frames(stamps, count)
    result = []
    for i, word in enumerate(source):
        first = starts[i]
        following = starts[i+1] if i+1 < len(source) else count
        end = min(following, max(first+8, round(stamps[i]["e"]*FPS)))
        # Avoid blank flashes between words, but keep deliberate pauses visible.
        if following - end <= 6:
            end = following
        # The measured word onset selects the shot even if the label starts a few frames earlier.
        shot = shots[bisect_right(boundaries, round(stamps[i]["s"]*FPS))-1]
        result.append(dict(start=round(first/FPS, 6), end=round(end/FPS, 6),
                           text=word.lower(), x=shot.get("caption_x", .5), y=shot.get("caption_y", .68),
                           color="#FFFFFF", font_size=shot.get("caption_size", 84),
                           outline_px=8, outline="#101320", language=plan.get("language", "")))
    return result


def srt(cues):
    def clock(t):
        h, rem = divmod(round(t*1000), 3600000)
        m, rem = divmod(rem, 60000)
        s, ms = divmod(rem, 1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"

    return "".join(f"{i}\n{clock(c['start'])} --> {clock(c['end'])}\n{c['text']}\n\n"
                   for i, c in enumerate(cues, 1))
