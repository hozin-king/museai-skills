"""Fit a measured narration to existing block boundaries without changing pitch."""
import argparse
import math
from pathlib import Path
import sys

import numpy as np

import captions
from sound import PCM, RATE, _fade, _pcm, _write
from storyboard import FPS, load, require, validate, write

TICK = RATE // FPS
MS = RATE // 1000


def _spans(plan, words, src):
    """Make phrase cuts in measured quiet regions, never inside word intervals."""
    signal = np.max(np.abs(src), axis=1)
    threshold = max(.0001, signal.max() * .002)
    active = signal >= threshold
    hits = np.flatnonzero(active)
    require(len(hits) > 0, "Silent source")
    bounds = [(round(w["s"] * RATE), round(w["e"] * RATE)) for w in words]
    require(bounds[-1][1] <= len(src), "Last word exceeds the recording")
    require(hits[0] >= bounds[0][0] - 100*MS and hits[-1] < bounds[-1][1] + 100*MS,
            "Unmarked audio at the beginning or end. Check the source word times")
    ends = set()
    n = 0
    for b in plan["blocks"]:
        n += len(b["text"].split())
        ends.add(n)
    start = max(0, min(hits[0], bounds[0][0]) - 15*MS)
    first = 0
    for i, (a, b) in enumerate(bounds):
        require(active[a:b].any(), f"No speech detected at word {i+1}. Check its timing")
        if i == len(bounds)-1:
            yield first, i, int(start), int(min(len(src), max(b, hits[-1]+1) + 25*MS))
            break
        edge = i+1 in ends
        right = bounds[i+1][0]
        # Suppress only a continuous stretch of silence. Keep consonant tails
        # and breaths that extend into a nominal gap.
        z = start_next = (b + right)//2
        if right-b >= 80*MS:
            loud = np.flatnonzero(active[b:right])
            quiet = np.diff(np.r_[-1, loud, right-b]) - 1
            k = int(quiet.argmax())
            if quiet[k] >= 80*MS:
                left = int(b + (loud[k-1]+1 if k else 0))
                z, start_next = left + 25*MS, int(left + quiet[k] - 15*MS)
            elif not edge:
                continue
            else:
                raise ValueError(f"Block boundary after word {i+1} is not quiet. Review timing")
        elif not edge:
            continue
        yield first, i, int(start), z
        first, start = i+1, start_next


def _fit(phrase, length, label):
    """Flush atempo, leaving a real release. Never truncate active audio."""
    tempo = max(1., len(phrase) / length)
    for _ in range(3):
        require(tempo <= 1.65, f"{label} needs {tempo:.2f}x. Increase the block duration")
        if tempo == 1:
            return phrase.copy(), tempo
        padded = np.pad(phrase, ((0, 120*MS), (0, 0)))
        data = _pcm([*PCM, "-i", "pipe:0", "-af", f"atempo={tempo:.10f}"], padded)
        peak = np.max(np.abs(data), axis=1)
        hits = np.flatnonzero(peak >= max(.0001, peak.max() * .002))
        require(len(hits) > 0, f"Empty result for {label}")
        end = int(hits[-1]) + 1
        if end <= length:
            return data[:length].copy(), tempo
        tempo *= (end + 3*MS)/length
    raise ValueError(f"Active audio outside {label}. Check word times and block length")


def _layout(spans, target):
    """Shorten gaps first. Assign integral sample ranges with no accumulated drift."""
    lengths = np.array([b-a for _, _, a, b in spans], dtype=int)
    gaps = np.array([y[2]-x[3] for x, y in zip(spans, spans[1:])], dtype=int)
    minimum = np.minimum(gaps, 30*MS)
    keep = max(0, min(int((gaps-minimum).sum()), target-int(lengths.sum()+minimum.sum())))
    if keep:
        retained = np.rint(np.cumsum(gaps-minimum) * keep / (gaps-minimum).sum())
        minimum += np.diff(np.r_[0, retained]).astype(int)
    available = min(target-int(minimum.sum()), int(lengths.sum()))
    require(available > 0, "Insufficient time for narration. Extend the block")
    cuts = np.rint(np.cumsum(lengths)*available/lengths.sum()).astype(int)
    for span, n, pause in zip(spans, np.diff(np.r_[0, cuts]), np.r_[minimum, 0]):
        require(n >= 30*MS, f"Phrase at word {span[0]+1} too short. Extend the block")
        yield span, int(n), int(pause)


def pace(plan, source, stamps, out):
    require(not out.exists(), f"Choose a new directory. Found {out}")
    require(source.is_file(), f"Missing recording {source}")
    data = _pcm(["-protocol_whitelist", "file", "-i", str(source.resolve()), "-map", "0:a:0"])
    require(len(data) and np.isfinite(data).all(), "Empty or invalid recording")
    words = captions.validate(dict(plan, duration_frames=math.ceil(len(data)/TICK)), stamps)
    text = captions.tokens(plan)
    spans = iter(_spans(plan, words, data))
    result = np.zeros((plan["duration_frames"]*TICK, 2), dtype=np.float32)
    report = dict(rate=RATE, samples=len(result), timing="provisional", phrases=[], warnings=[])
    mapped = []
    for block in plan["blocks"]:
        first = block["start_frame"]*TICK
        stop = block["end_frame"]*TICK
        last_word = len(mapped)+len(block["text"].split())-1
        group = [next(spans)]
        while group[-1][1] < last_word:
            group.append(next(spans))
        pos = first
        for (i, j, a, b), size, pause in _layout(group, stop-first):
            label = f"block {block['id']}, words {i+1}–{j+1}"
            phrase, tempo = _fit(data[a:b], size, label)
            _fade(phrase, .003, .004)
            result[pos:pos+len(phrase)] = phrase
            report["phrases"].append(dict(block=block["id"], first=i, last=j,
                src_a=a, src_b=b, dst_a=pos, dst_b=pos+size, pause=pause, tempo=float(tempo)))
            def remap(t):
                return round((pos + (round(t*RATE)-a)/tempo)/RATE, 6)
            for index in range(i, j+1):
                w = words[index]
                mapped.append(dict(w=text[index], s=remap(w["s"]), e=remap(w["e"])))
            pos += size + pause
        if stop-pos > .25*RATE:
            report["warnings"].append(f"Block {block['id']} has {(stop-pos)/RATE:.3f}s trailing silence")
    captions.validate(plan, mapped)
    for i, word in enumerate(mapped):
        interval = result[round(word["s"]*RATE):round(word["e"]*RATE)]
        require(len(interval) and np.max(np.abs(interval)) > .00005,
                f"Review word {i+1}. No audible output in its estimated interval")
    require(np.max(np.abs(result)) < 1, "Clipping. Lower the source gain")
    out.mkdir(parents=True)
    _write(out/"narration.wav", np.rint(result*32767).astype("<i2"))
    write(out/"report.json", report)
    write(out/"provisional-words.json", mapped)
    return report


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("episode", type=Path)
    ap.add_argument("recording", type=Path)
    ap.add_argument("source_words", type=Path)
    ap.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    report = pace(validate(args.episode), args.recording, load(args.source_words), args.out)
    print(args.out/"narration.wav", f"· {len(report['phrases'])} phrases · verify provisional timing")
    for warning in report["warnings"]:
        print(warning, file=sys.stderr)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, TypeError, KeyError, AttributeError) as error:
        sys.exit(f"pace: {error}")
