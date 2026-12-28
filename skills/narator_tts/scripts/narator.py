#!/usr/bin/env python3
"""Narator TTS bersih untuk Kings: edge-tts + ffmpeg.

Tulis ulang bersih dari fitur Narator_TTS (RaprisXD) tanpa modul binernya.
Fitur: suara Indonesia Gadis/Ardi, preset energik/ceria/dramatis/normal,
tag [JEDA:detik] dan [SFX], auto-ducking BGM, output MP3 192 kbps 44.1 kHz.
"""
import argparse, asyncio, os, re, subprocess, sys, tempfile
from pathlib import Path

VOICES = {"gadis": "id-ID-GadisNeural", "ardi": "id-ID-ArdiNeural"}
PRESETS = {  # rate edge-tts, pitch ffmpeg, tempo ffmpeg
    "normal":   ("+0%", 1.00, 1.00),
    "energik":  ("+6%", 1.08, 1.06),
    "ceria":    ("+8%", 1.16, 1.08),
    "dramatis": ("-4%", 0.90, 0.98),
}
OUT_DIR = Path.home() / "workspace" / "narator-tts"

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg gagal:\n{r.stderr[-1500:]}")

def split_text(text, limit=900):
    parts, cur = [], ""
    for sent in re.split(r"(?<=[.!?…])\s+", text.strip()):
        if len(cur) + len(sent) + 1 > limit and cur:
            parts.append(cur); cur = sent
        else:
            cur = f"{cur} {sent}".strip()
    if cur: parts.append(cur)
    return parts or [text]

async def synth(text, voice, rate, dest):
    import edge_tts, ssl
    proxy = os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
    ca = os.environ.get("SSL_CERT_FILE")
    if ca and os.path.exists(ca):
        # VM ini egress lewat proxy penanda-tangan ulang TLS; edge-tts memakai
        # SSL_CTX bawaan, jadi tambahkan CA egress ke konteks itu.
        import edge_tts.communicate as _c
        ctx = ssl.create_default_context(); ctx.load_verify_locations(cafile=ca)
        _c.SSL_CTX = ctx
    await edge_tts.Communicate(text, voice, rate=rate, proxy=proxy).save(str(dest))

def to_wav(src, dest):
    run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-ar", "44100", "-ac", "2", str(dest)])

def silence(sec, dest):
    run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
         "anullsrc=r=44100:cl=stereo", "-t", str(sec), str(dest)])

def main():
    ap = argparse.ArgumentParser(description="Narator TTS Indonesia (edge-tts + ffmpeg)")
    ap.add_argument("--text"); ap.add_argument("--file")
    ap.add_argument("--voice", default="ardi", help="gadis | ardi | ID suara edge-tts")
    ap.add_argument("--preset", default="normal", choices=list(PRESETS))
    ap.add_argument("--sfx", help="file efek suara untuk tag [SFX]")
    ap.add_argument("--bgm", help="file musik latar (di-loop, auto-ducking)")
    ap.add_argument("--bgm-volume", type=float, default=0.18)
    ap.add_argument("--bgm-tail", type=float, default=2.0)
    ap.add_argument("--compressor", action="store_true")
    ap.add_argument("--out", default=str(OUT_DIR / "narasi.mp3"))
    a = ap.parse_args()
    text = a.text or (Path(a.file).read_text(encoding="utf-8") if a.file else None)
    if not text: sys.exit("Isi --text atau --file")
    voice = VOICES.get(a.voice.lower(), a.voice)
    rate, pitch, tempo = PRESETS[a.preset]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)

    tokens = re.split(r"(\[JEDA:[\d.]+\]|\[SFX\])", text)
    with tempfile.TemporaryDirectory(dir=OUT_DIR) as td:
        td = Path(td); segs = []
        for i, tok in enumerate(tokens):
            tok = tok.strip()
            if not tok: continue
            seg = td / f"seg{i:03d}.wav"
            m = re.fullmatch(r"\[JEDA:([\d.]+)\]", tok)
            if m:
                silence(min(30.0, max(0.05, float(m.group(1)))), seg)
            elif tok == "[SFX]":
                if not a.sfx: sys.exit("Tag [SFX] ada tapi --sfx belum diisi")
                to_wav(a.sfx, seg)
            else:
                wavs = []
                for j, chunk in enumerate(split_text(tok)):
                    mp3 = td / f"t{i}_{j}.mp3"; wav = td / f"t{i}_{j}.wav"
                    asyncio.run(synth(chunk, voice, rate, mp3)); to_wav(mp3, wav); wavs.append(wav)
                if len(wavs) == 1: seg = wavs[0]
                else:
                    lst = td / f"l{i}.txt"
                    lst.write_text("".join(f"file '{w}'\n" for w in wavs))
                    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
                         "-i", str(lst), "-c", "copy", str(seg)])
            segs.append(seg)
        lst = td / "all.txt"; lst.write_text("".join(f"file '{s}'\n" for s in segs))
        voice_wav = td / "voice.wav"
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
             "-i", str(lst), "-c", "copy", str(voice_wav)])

        filt = []
        if pitch != 1.0 or tempo != 1.0:
            filt.append(f"rubberband=pitch={pitch}:tempo={tempo}")
        if a.compressor:
            filt.append("acompressor=threshold=-18dB:ratio=3:attack=5:release=120,alimiter=limit=0.95")
        proc = td / "proc.wav"
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(voice_wav)]
        if filt: cmd += ["-af", ",".join(filt)]
        run(cmd + [str(proc)])

        if a.bgm:
            dur = float(subprocess.check_output(
                ["ffprobe", "-v", "error", "-show_entries", "format=duration",
                 "-of", "csv=p=0", str(proc)]))
            total = dur + a.bgm_tail
            fc = (f"[1:a]aloop=loop=-1:size=2e9,atrim=0:{total},"
                  f"volume={a.bgm_volume},afade=t=out:st={max(0,total-1.5)}:d=1.5[bg];"
                  f"[bg][0:a]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[duck];"
                  f"[0:a][duck]amix=inputs=2:duration=longest:dropout_transition=0:normalize=0[out]")
            run(["ffmpeg", "-y", "-v", "error", "-i", str(proc), "-i", a.bgm,
                 "-filter_complex", fc, "-map", "[out]", "-t", str(total),
                 "-ar", "44100", "-b:a", "192k", a.out])
        else:
            run(["ffmpeg", "-y", "-v", "error", "-i", str(proc),
                 "-ar", "44100", "-b:a", "192k", a.out])
    print(a.out)

if __name__ == "__main__":
    main()
