"""Join the rendered shots and lay the voice and sound effects over them as one track.

edit.json:
  {"shots": ["out/shot01.mp4", "out/shot02.mp4"],          # silent renders, in order, same size and fps
   "voice": "voice/voice.wav",
   "sfx": [{"t": 3.4, "file": "sfx/door_slam.wav", "gain_db": -6},
           {"t": 9.1, "file": "sfx/gull.wav", "gain_db": -12}],
   "ambience": {"file": "sfx/harbor_ambience.wav", "gain_db": -24},   # optional, loops under everything
   "tail": 1.0}                                               # seconds after the voice ends

Rules baked in: effects duck to about 45% while the voice speaks, the master is loudness-normalised to -15 LUFS
with peaks under -1 dBTP, 48 kHz stereo AAC 192k, H.264 yuv420p video copied without re-encoding.
usage: python tools/assemble.py edit.json final.mp4      needs ffmpeg on PATH
Where to get effects for free: freesound.org with the licence filter "Creative Commons 0", kenney.nl audio packs (CC0).
"""
import json, os, subprocess, sys, tempfile


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:]); sys.exit(1)
    return r


def dur(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path])
    return float(r.stdout.strip())


def main():
    edit, out = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]
    tmp = tempfile.mkdtemp()
    lst = os.path.join(tmp, "list.txt")
    with open(lst, "w", encoding="utf-8") as f:
        for s in edit["shots"]:
            f.write(f"file '{os.path.abspath(s)}'\n")
    video = os.path.join(tmp, "video.mp4")
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video])
    length = min(dur(video), dur(edit["voice"]) + edit.get("tail", 1.0))

    inputs, filt, mix = ["-i", edit["voice"]], [], []
    filt.append("[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[v][vkey]")
    n = 1
    for e in edit.get("sfx", []):
        inputs += ["-i", e["file"]]
        ms = int(e["t"] * 1000)
        filt.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,afade=t=in:d=0.015,"
                    f"volume={e.get('gain_db', -8)}dB,adelay={ms}|{ms}[s{n}]")
        mix.append(f"[s{n}]"); n += 1
    amb = edit.get("ambience")
    if amb:
        inputs += ["-stream_loop", "-1", "-i", amb["file"]]
        filt.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={amb.get('gain_db', -24)}dB[s{n}]")
        mix.append(f"[s{n}]"); n += 1
    if mix:
        filt.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0[fx]")
        filt.append("[fx][vkey]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=250:makeup=1[fxd]")
        filt.append("[v][fxd]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1:LRA=11[a]")
    else:
        filt.append("[v]loudnorm=I=-15:TP=-1:LRA=11[a]")
    audio = os.path.join(tmp, "mix.wav")
    run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[a]",
         "-t", f"{length:.3f}", "-ar", "48000", "-ac", "2", audio])
    run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
         "-c:a", "aac", "-b:a", "192k", "-t", f"{length:.3f}", "-movflags", "+faststart", out])
    print(f"{out}: {length:.2f} s")


if __name__ == "__main__":
    main()
