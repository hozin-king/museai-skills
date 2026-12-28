#!/usr/bin/env python3
"""Narator TTS bahasa Indonesia untuk Kings.

Mesin utama: edge-tts (suara neural Microsoft Edge, gratis, tanpa API key).
Mesin cadangan offline: Piper TTS model id_ID-news_tts-medium.

Contoh:
  narator.py --preset dokumenter --text "Danau itu tampak tenang." --out hasil.mp3
  narator.py --preset ceria --file naskah.txt --out hasil.mp3
  narator.py --engine piper --text "Halo Kings." --out hasil.wav
"""
import argparse
import asyncio
import os
import re
import ssl
import subprocess
import sys
import tempfile

VENV_PY = os.path.expanduser("~/workspace/tools/narator-tts-venv/bin/python")
PIPER_MODEL = os.path.expanduser(
    "~/workspace/tools/narator-tts-models/id_ID-news_tts-medium.onnx")

# Preset ekspresi: suara, rate, pitch, jeda antar kalimat (ms)
PRESETS = {
    "dokumenter": dict(voice="id-ID-ArdiNeural", rate="-8%", pitch="-6Hz", jeda=450),
    "horor":      dict(voice="id-ID-ArdiNeural", rate="-18%", pitch="-12Hz", jeda=700),
    "berita":     dict(voice="id-ID-ArdiNeural", rate="+2%", pitch="+0Hz", jeda=300),
    "ceria":      dict(voice="id-ID-GadisNeural", rate="+8%", pitch="+12Hz", jeda=280),
    "anak":       dict(voice="id-ID-GadisNeural", rate="+12%", pitch="+20Hz", jeda=250),
    "santai":     dict(voice="id-ID-GadisNeural", rate="-4%", pitch="+4Hz", jeda=400),
    "netral":     dict(voice="id-ID-ArdiNeural", rate="+0%", pitch="+0Hz", jeda=350),
}


def patch_tls():
    """edge-tts memakai bundle certifi dan mengabaikan SSL_CERT_FILE.

    Di VM ini egress lewat proxy penanda tangan ulang TLS, jadi konteks SSL
    harus memakai CA bundle sistem agar verifikasi sertifikat lulus.
    """
    cafile = os.environ.get("SSL_CERT_FILE") or "/etc/ssl/certs/ca-certificates.crt"
    ctx = ssl.create_default_context(cafile=cafile)
    import edge_tts.network as net
    net.SSL_CTX = ctx
    import edge_tts.voices as voices_mod
    voices_mod.SSL_CTX = ctx
    import edge_tts.communicate as comm_mod
    comm_mod.SSL_CTX = ctx


def split_sentences(text):
    parts = re.split(r"(?<=[.!?…])\s+", text.strip())
    return [p.strip() for p in parts if p.strip()]


async def edge_synth(text, voice, rate, pitch, out_path):
    from edge_tts import Communicate
    proxy = (os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
             or os.environ.get("all_proxy") or os.environ.get("ALL_PROXY"))
    comm = Communicate(text, voice, rate=rate, pitch=pitch, proxy=proxy)
    await comm.save(out_path)


def concat_with_silence(parts, jeda_ms, out_path):
    """Gabung potongan MP3 dengan jeda hening di antaranya via ffmpeg."""
    if len(parts) == 1:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", parts[0],
                        "-codec:a", "libmp3lame", "-q:a", "2", out_path], check=True)
        return
    inputs, filters = [], []
    for i, p in enumerate(parts):
        inputs += ["-i", p]
        filters.append(f"[{i}:a]aresample=24000[a{i}]")
    seq = []
    for i in range(len(parts)):
        seq.append(f"[a{i}]")
        if i < len(parts) - 1:
            filters.append(
                f"anullsrc=r=24000:cl=mono,atrim=0:{jeda_ms/1000:.3f}[s{i}]")
            seq.append(f"[s{i}]")
    filters.append("".join(seq) + f"concat=n={len(seq)}:v=0:a=1[out]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                    "-filter_complex", ";".join(filters), "-map", "[out]",
                    "-codec:a", "libmp3lame", "-q:a", "2", out_path], check=True)


def run_edge(text, preset, voice, rate, pitch, jeda, out_path):
    patch_tls()
    sentences = split_sentences(text)
    with tempfile.TemporaryDirectory() as tmp:
        parts = []
        for i, s in enumerate(sentences):
            p = os.path.join(tmp, f"part{i}.mp3")
            last = None
            for attempt in range(5):  # layanan kadang menutup koneksi sesaat
                try:
                    asyncio.run(edge_synth(s, voice, rate, pitch, p))
                    last = None
                    break
                except Exception as e:  # noqa: BLE001
                    last = e
                    import time
                    time.sleep(5 * (attempt + 1))
            if last is not None:
                raise last
            if not os.path.exists(p) or os.path.getsize(p) == 0:
                raise RuntimeError(f"edge-tts gagal membuat audio kalimat {i+1}")
            parts.append(p)
        concat_with_silence(parts, jeda, out_path)


def run_piper(text, out_path, length_scale=1.0):
    if not os.path.exists(PIPER_MODEL):
        raise RuntimeError(f"Model Piper tidak ditemukan: {PIPER_MODEL}")
    wav = out_path if out_path.endswith(".wav") else out_path + ".tmp.wav"
    proc = subprocess.run(
        [VENV_PY, "-m", "piper", "-m", PIPER_MODEL, "-f", wav,
         "--length-scale", str(length_scale)],
        input=text.encode(), capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError("Piper gagal: " + proc.stderr.decode(errors="replace")[-500:])
    if wav != out_path:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav,
                        "-codec:a", "libmp3lame", "-q:a", "2", out_path], check=True)
        os.remove(wav)


def main():
    ap = argparse.ArgumentParser(description="Narator TTS bahasa Indonesia")
    ap.add_argument("--text", help="Teks narasi")
    ap.add_argument("--file", help="Berkas teks narasi")
    ap.add_argument("--out", required=True, help="Berkas keluaran .mp3/.wav")
    ap.add_argument("--preset", default="netral", choices=sorted(PRESETS))
    ap.add_argument("--voice", help="Timpa suara, mis. id-ID-GadisNeural")
    ap.add_argument("--rate", help="Timpa rate, mis. -10%%")
    ap.add_argument("--pitch", help="Timpa pitch, mis. +8Hz")
    ap.add_argument("--jeda", type=int, help="Jeda antar kalimat (ms)")
    ap.add_argument("--engine", default="auto", choices=["auto", "edge", "piper"])
    args = ap.parse_args()

    text = args.text
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    if not text or not text.strip():
        ap.error("isi --text atau --file")

    cfg = PRESETS[args.preset]
    voice = args.voice or cfg["voice"]
    rate = args.rate or cfg["rate"]
    pitch = args.pitch or cfg["pitch"]
    jeda = args.jeda if args.jeda is not None else cfg["jeda"]

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    if args.engine in ("auto", "edge"):
        try:
            run_edge(text, args.preset, voice, rate, pitch, jeda, args.out)
            print(f"OK edge-tts preset={args.preset} voice={voice} "
                  f"rate={rate} pitch={pitch} -> {args.out}")
            return
        except Exception as e:
            if args.engine == "edge":
                print(f"GAGAL edge-tts: {e}", file=sys.stderr)
                sys.exit(1)
            print(f"edge-tts gagal ({e}); beralih ke Piper offline.",
                  file=sys.stderr)
    # Piper: rate negatif = lebih lambat = length-scale lebih besar
    m = re.match(r"([+-]?\d+)%", rate)
    pct = int(m.group(1)) if m else 0
    run_piper(text, args.out, length_scale=max(0.6, 1.0 - pct / 100.0))
    print(f"OK piper (offline) preset={args.preset} -> {args.out}")


if __name__ == "__main__":
    main()
