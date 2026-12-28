"""Mouth shapes for every frame from the voice, for lip-sync of the 2D hero.

Input: the voice WAV and word timings (words.json: [{"word": "hello", "start": 0.42, "end": 0.71}, ...], from any
transcriber: Whisper, AssemblyAI, ElevenLabs alignment). Output: one character per frame
  _ closed   A open (a)   O round (o, u, w)   E half open (e, i, y and most consonants)   M lips shut (b, p, m)
  S teeth (s, z, f, v, sh, ch, j)
plus loudness per frame, so the mouth closes in pauses and opens wider on loud syllables.

usage: python tools/visemes.py voice.wav words.json engine/public/voice/visemes.json [--fps 25] [--offset 0]
In a world: import { visemeAt } from "../kit/voice" -> visemeAt(t) gives { vis, amp } for drawWorldHero({ vis }).
needs: numpy, ffmpeg on PATH
"""
import argparse, json, subprocess, sys
import numpy as np

GROUPS = [("M", "bpm"), ("S", "szfvcjxh"), ("O", "ouw"), ("A", "a"), ("E", "eiydtnlrgkq")]


def shape(ch):
    for s, letters in GROUPS:
        if ch in letters: return s
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("wav"); ap.add_argument("words"); ap.add_argument("out")
    ap.add_argument("--fps", type=int, default=25); ap.add_argument("--offset", type=float, default=0.0)
    a = ap.parse_args()
    sr = 48000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", a.wav, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    hop = sr // a.fps
    n = int(np.ceil(len(x) / hop))
    amp = np.array([min(1.0, float(np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12)) / 0.24) for i in range(n)])
    vis = ["_"] * n
    words = json.load(open(a.words, encoding="utf-8"))
    if isinstance(words, dict): words = words.get("words", [])
    for w in words:
        text = "".join(c for c in w.get("word", w.get("text", "")).lower() if c.isalpha())
        s, e = float(w["start"]) + a.offset, float(w["end"]) + a.offset
        if not text or e <= s: continue
        step = (e - s) / len(text)
        for k, ch in enumerate(text):
            sh = shape(ch)
            if not sh: continue
            f0, f1 = int((s + k * step) * a.fps), max(int((s + (k + 1) * step) * a.fps), int((s + k * step) * a.fps) + 1)
            for f in range(max(0, f0), min(n, f1)):
                if vis[f] in ("A", "O") and sh not in ("A", "O"): continue  # open vowels win a shared frame
                vis[f] = sh
    for f in range(n):
        if amp[f] < 0.08: vis[f] = "_"
        elif vis[f] == "_": vis[f] = "E"
    json.dump({"fps": a.fps, "vis": "".join(vis), "amp": [round(float(v), 3) for v in amp]},
              open(a.out, "w", encoding="utf-8"))
    print(f"{a.out}: {n} frames, open {sum(v != '_' for v in vis)}")


if __name__ == "__main__":
    sys.exit(main())
