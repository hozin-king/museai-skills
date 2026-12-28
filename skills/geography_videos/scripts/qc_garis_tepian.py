#!/usr/bin/env python3
"""QC garis rusak di tepian frame (pelajaran Danau Hillier, 29 Des 2026).

Penyebab kerusakan: crop peta lebih besar dari mosaik tile, lalu renderer
menambalnya dengan np.pad(mode="edge") sehingga piksel tepian ditarik
mendatar/menurun jadi garis-garis rusak. Detektor ini mengambil frame
tiap 0,5 detik dan memeriksa strip 40 piksel di empat tepian: tambalan
edge membuat hampir tiap baris/kolom di strip nyaris konstan (std < 2)
padahal strip-nya sendiri beragam (std keseluruhan tinggi).

Ambang dikalibrasi di video Hillier rusak vs panel blur-fill yang sah:
garis rusak frac_flat 0,78-0,98 & std 28-39; blur-fill frac 0,78 tapi
std cuma ~19; danau datar Kawah Ijen frac 0,67 std 29 (cek mata bersih); Jadi gagal bila
frac_flat > 0,70 DAN std keseluruhan > 25 di tepian mana pun.

Pakai: python3 qc_garis_tepian.py video.mp4 [--fps 2]
Keluar 0 = bersih, 1 = ada garis rusak, 2 = gagal menjalankan QC.
Detektor ini pelengkap, bukan pengganti: montase QC tetap wajib dilihat
mata, termasuk frame awal & akhir tiap adegan (momen kamera terlebar).
"""
import argparse, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

STRIP = 40
FRAC_MAX = 0.70
STD_MIN = 25.0


def strip_score(a, side):
    s = {"left": a[:, :STRIP], "right": a[:, -STRIP:],
         "top": a[:STRIP, :], "bottom": a[-STRIP:, :]}[side]
    if side in ("left", "right"):
        per_line = s.std(axis=1).mean(axis=1)   # std tiap baris
    else:
        per_line = s.std(axis=0).mean(axis=1)   # std tiap kolom
    frac_flat = float((per_line < 2.0).mean())
    overall = float(s.reshape(-1, 3).std(axis=0).mean())
    return frac_flat, overall


def check(video, fps=2.0):
    video = Path(video)
    if not video.exists():
        print(f"QC garis tepian: berkas tidak ada: {video}")
        return 2
    with tempfile.TemporaryDirectory(prefix="qc-tepian-") as td:
        r = subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(video),
             "-vf", f"fps={fps}", str(Path(td) / "f%05d.png")],
            capture_output=True, text=True)
        frames = sorted(Path(td).glob("*.png"))
        if r.returncode != 0 or not frames:
            print("QC garis tepian: gagal mengambil frame\n", r.stderr[-800:])
            return 2
        bad = []
        for p in frames:
            t = (int(p.stem[1:]) - 1) / fps
            a = np.asarray(Image.open(p).convert("RGB"), dtype=float)
            for side in ("left", "right", "top", "bottom"):
                frac, overall = strip_score(a, side)
                if frac > FRAC_MAX and overall > STD_MIN:
                    bad.append((t, side, frac, overall))
        if bad:
            print(f"QC garis tepian GAGAL: {video.name} — garis rusak di tepian:")
            for t, side, frac, overall in bad:
                print(f"  t~{t:.1f}s tepian {side}: frac_flat={frac:.2f} std={overall:.1f}")
            print("  Perbaiki renderer (mosaik tile harus menutup crop; "
                  "dilarang np.pad mode=edge), lalu render ulang.")
            return 1
        print(f"QC garis tepian LULUS: {video.name} "
              f"({len(frames)} frame diperiksa tiap {1/fps:.1f} detik, "
              "tidak ada garis rusak di empat tepian)")
        return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--fps", type=float, default=2.0)
    args = ap.parse_args()
    sys.exit(check(args.video, args.fps))
