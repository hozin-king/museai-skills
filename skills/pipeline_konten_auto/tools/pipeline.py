#!/usr/bin/env python3
"""Orkestrator pipeline konten otomatis channel Hozin Wate (alur kering).

Menjalankan tahap awal pipeline secara nyata dan aman:
  1. Riset tren memakai alat riset_topik_tren (tools/riset_tren.py --json).
  2. Skor kandidat sudah dari alat riset; di sini kandidat disaring dari
     daftar topik yang sudah pernah dipakai (anti daur ulang konten).
  3. Pilih kandidat skor tertinggi yang lolos saringan.
  4. Susun rencana produksi lengkap: kerangka naskah hook, paket hook
     (judul, deskripsi, tag, thumbnail, komentar tersemat), perintah render
     sesuai tipe, gerbang upload private, jadwal cek jam pertama, dan
     templat bedah kegagalan tiga titik.
  5. Tulis rencana.json + rencana.md ke folder keluaran.

Alat ini TIDAK merender, TIDAK upload, dan TIDAK mengubah apa pun di
channel. Render dan upload dikerjakan agen lewat skill format masing-masing
setelah gerbang persetujuan Kings. Penanda AI diurus Kings sendiri.

Contoh pakai:
  python3 pipeline.py --offline            # alur kering tanpa jaringan
  python3 pipeline.py                      # riset tren nyata
  python3 pipeline.py --niche horor        # fokus satu niche
  python3 pipeline.py --topik "Danau Kelimutu" --format Geography
  python3 pipeline.py --offline --out /tmp/uji-pipeline

Hanya library bawaan Python 3. Tidak perlu pip install.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
RISET_TOOL = SKILL_DIR.parent / "riset_topik_tren" / "tools" / "riset_tren.py"
DEFAULT_OUT_ROOT = Path.home() / "workspace" / "pipeline-konten"
REGISTRY = DEFAULT_OUT_ROOT / "topik-terpakai.json"

# Peta format -> skill render + catatan produksi.
FORMAT_SKILL = {
    "Geography": ("geography_videos",
                  "peta satelit asli Esri, overlay warna berlawanan latar, "
                  "renderer aset-bersama/geography, 720x1280"),
    "Horor Malam": ("horor_malam",
                    "siluet lampu minyak dan kabut, narasi Gadis tempo horor "
                    "pelan, render per bab dengan --batas"),
    "Konten Horor": ("konten_horor",
                     "animasi sinematik enam cue, still disetujui sebelum "
                     "animasi"),
    "Sen Yapardın": ("sen_yapardin_blender_shorts",
                     "kartun 2.5D garis tinta cokelat, mode cepat three.js "
                     "headless, kamera tidak pernah diam"),
    "Mi Short": ("mi_short",
                 "Canvas 2D gaya mapa/bloques/comic/pizarra, edge-tts, "
                 "FFmpeg"),
    "Bloques 3D": ("historias_bloques_3d",
                   "karakter balok 3D Blender aset-bersama/bloques-3d, "
                   "render hanya yang masuk kamera, uji gerak 5 detik "
                   "disetujui Kings sebelum video penuh"),
}

TAG_DASAR = ["fakta geografi", "tempat aneh di dunia", "peta dunia",
             "fakta mengejutkan", "shorts indonesia"]


def slugify(text):
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:60] or "topik"


def muat_registry():
    """Daftar topik yang sudah pernah dipakai, agar tidak daur ulang."""
    if REGISTRY.exists():
        try:
            data = json.loads(REGISTRY.read_text(encoding="utf-8"))
            return [str(t).lower() for t in data.get("topik_terpakai", [])]
        except (ValueError, OSError):
            return []
    return []


def riset(niche, offline):
    """Jalankan alat riset_topik_tren dan ambil kandidat JSON-nya."""
    if not RISET_TOOL.exists():
        raise SystemExit(f"Alat riset tidak ditemukan: {RISET_TOOL}")
    cmd = [sys.executable, str(RISET_TOOL), "--json"]
    if niche:
        cmd += ["--niche", niche]
    if offline:
        cmd.append("--offline")
    hasil = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if hasil.returncode != 0:
        raise SystemExit(f"Alat riset gagal: {hasil.stderr.strip()[:400]}")
    return json.loads(hasil.stdout).get("kandidat", [])


def pilih(kandidat, terpakai):
    """Kandidat skor tertinggi yang topiknya belum pernah dipakai."""
    for k in sorted(kandidat, key=lambda x: x.get("skor", 0), reverse=True):
        topik = str(k.get("topik", "")).lower()
        if any(topik in t or t in topik for t in terpakai if t):
            continue
        return k
    return None


def susun_rencana(kandidat):
    topik = kandidat["topik"]
    hook = kandidat.get("hook") or topik
    fmt = kandidat.get("format", "Geography")
    skill, catatan_render = FORMAT_SKILL.get(
        fmt, ("geography_videos", "sesuai skill format"))
    judul = hook if "#shorts" in hook.lower() else f"{hook} #shorts"
    sekarang = datetime.now()
    return {
        "dibuat": sekarang.isoformat(timespec="seconds"),
        "status": "rencana-alur-kering",
        "topik": topik,
        "niche": kandidat.get("niche", ""),
        "format": fmt,
        "skill_render": skill,
        "skor": kandidat.get("skor"),
        "rincian_skor": kandidat.get("rincian", {}),
        "alasan_tren": kandidat.get("alasan", ""),
        "aturan_kings": {
            "target_tetap_menonton_persen": 60,
            "hook_jujur_sesuai_isi": True,
            "tidak_daur_ulang_konten": True,
            "aset_dan_tipe_boleh_dipakai_ulang_topik_baru": True,
            "penanda_ai_diurus_kings": True,
            "upload_private_dulu": True,
            "publikasi_hanya_persetujuan_kings_atau_jadwal_disetujui": True,
        },
        "naskah_kerangka": [
            f"Detik 0-2 HOOK: penonton dijadikan tokoh. \"{hook}\" "
            "langsung daging, tanpa basa-basi, frame pertama menarik "
            "dan lulus tes mute.",
            "Detik 2-8 TARUHAN: kenapa ini berbahaya/aneh buat penonton, "
            "pertanyaan terbuka yang baru terjawab di akhir.",
            "Detik 8-25 DAGING: fakta terverifikasi bertahap, tiap kalimat "
            "menambah, tanpa jeda kosong. Angka wajib dicek sumbernya, "
            "jangan mengarang.",
            "Detik 25-akhir PAYOFF + LOOP: jawab pertanyaan hook, kalimat "
            "terakhir menyambung ke kalimat pertama agar ditonton ulang.",
            "Narasi Gadis ekspresif cepat dan semangat (patokan gaya suara "
            "Kings), takarir Indonesia satu baris, audio sekitar -14 LUFS.",
        ],
        "paket_hook": {
            "judul": judul,
            "deskripsi": (
                f"{hook}. Fakta tempat paling aneh di Bumi, diceritakan "
                "cepat dan padat. Menurutmu bagian mana yang paling aneh? "
                "Tulis di komentar, dan subscribe untuk tempat aneh "
                "berikutnya tiap hari.\n"
                "Dukung channel ini lewat Saweria: "
                "https://saweria.co/hozinking\n"
                "#shorts #fakta #geografi #tempataneh"),
            "tag": TAG_DASAR + [topik.lower()],
            "thumbnail": (
                f"Teks hook besar dari judul: \"{hook.upper()}\" di frame "
                "paling kontras video, terbaca di ukuran kecil, jujur "
                "sesuai isi."),
            "komentar_tersemat": (
                f"Yang paling aneh menurutku soal {topik}: [isi sudut "
                "paling mengejutkan setelah riset fakta]. Kalau kamu di "
                "sana, berani?"),
        },
        "render": {
            "skill": skill,
            "catatan": catatan_render,
            "resolusi": "720x1280 vertikal",
            "aset": "pakai ulang aset-bersama, tambah yang perlu saja; "
                    "aset baru dari produksi ini disimpan kembali ke "
                    "perpustakaan aset bersama",
        },
        "gerbang": [
            "1. Verifikasi fakta dan setiap angka hook dari sumber nyata.",
            "2. Render selesai, QC: hook frame pertama, takarir terbaca, "
            "audio sekitar -14 LUFS, tanpa frame hitam/beku.",
            "3. Upload PRIVATE dulu, kirim ke Kings untuk dicek.",
            "4. Publik/jadwal publik hanya atas persetujuan Kings, kecuali "
            "jadwal yang sudah ia setujui. Penanda AI tidak disentuh, "
            "diurus Kings sendiri.",
            "5. Begitu publik: pasang komentar tersemat dari paket hook.",
        ],
        "cek_jam_pertama": {
            "jadwal": "sekitar 65 menit setelah publik",
            "yang_dibaca": ["penayangan", "tetap menonton %",
                            "rata-rata tonton", "sumber trafik"],
            "patokan": "tetap menonton >= 60% baru lumayan; bandingkan "
                       "dengan video sebelumnya dan penjara penayangan "
                       "berikutnya (0/1k/10k/30k)",
            "contoh_waktu_bila_publik_sekarang":
                (sekarang + timedelta(minutes=65)).isoformat(
                    timespec="minutes"),
        },
        "bedah_kegagalan_tiga_titik": [
            "Topik: membuat penonton suram atau memberi dopamine cepat "
            "dengan payoff memuaskan?",
            "Intro: ada taruhan dan alasan peduli sejak detik pertama?",
            "Akhir: ada payoff sebenarnya dan loop ke awal?",
            "Visual: khas dan mengunci mata, atau generik/AI slop?",
            "Hasil bedah menentukan topik/format berikutnya: yang menang "
            "diulang tipenya dengan topik baru, yang kalah ditinggal.",
        ],
    }


def tulis_rencana(rencana, out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "rencana.json").write_text(
        json.dumps(rencana, ensure_ascii=False, indent=2), encoding="utf-8")
    p = rencana["paket_hook"]
    md = [
        f"# Rencana Pipeline: {rencana['topik']}",
        "",
        f"- Format: {rencana['format']} (skill `{rencana['skill_render']}`)",
        f"- Skor kandidat: {rencana['skor']} {rencana['rincian_skor']}",
        f"- Alasan tren: {rencana['alasan_tren']}",
        "- Target tetap menonton: minimal 60%",
        "",
        "## Kerangka naskah",
        *[f"- {b}" for b in rencana["naskah_kerangka"]],
        "",
        "## Paket hook",
        f"- Judul: {p['judul']}",
        f"- Deskripsi: {p['deskripsi']}",
        f"- Tag: {', '.join(p['tag'])}",
        f"- Thumbnail: {p['thumbnail']}",
        f"- Komentar tersemat: {p['komentar_tersemat']}",
        "",
        "## Render",
        f"- {rencana['render']['catatan']}",
        f"- {rencana['render']['resolusi']}; {rencana['render']['aset']}",
        "",
        "## Gerbang sebelum publik",
        *[f"- {g}" for g in rencana["gerbang"]],
        "",
        "## Cek jam pertama",
        f"- {rencana['cek_jam_pertama']['jadwal']}: "
        f"{', '.join(rencana['cek_jam_pertama']['yang_dibaca'])}",
        f"- Patokan: {rencana['cek_jam_pertama']['patokan']}",
        "",
        "## Bedah kegagalan tiga titik",
        *[f"- {b}" for b in rencana["bedah_kegagalan_tiga_titik"]],
        "",
    ]
    (out_dir / "rencana.md").write_text("\n".join(md), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(
        description="Pipeline konten otomatis Hozin Wate (alur kering).")
    ap.add_argument("--niche",
                    choices=["geografi", "horor", "animasi", "fakta",
                             "gaming"],
                    help="fokus satu niche")
    ap.add_argument("--topik", help="topik manual, lewati riset tren")
    ap.add_argument("--format", dest="format",
                    choices=list(FORMAT_SKILL),
                    help="format untuk topik manual")
    ap.add_argument("--offline", action="store_true",
                    help="tanpa jaringan, data contoh alat riset")
    ap.add_argument("--out", help="folder keluaran rencana")
    args = ap.parse_args()

    terpakai = muat_registry()
    if args.topik:
        kandidat = {"topik": args.topik, "hook": args.topik,
                    "niche": args.niche or "", "format": args.format
                    or "Geography", "skor": None, "rincian": {},
                    "alasan": "topik manual dari Kings"}
        if any(args.topik.lower() in t for t in terpakai):
            raise SystemExit(
                "Topik ini sudah pernah dipakai. Konten yang sudah tayang "
                "tidak didaur ulang; pilih topik baru, tipenya boleh sama.")
    else:
        semua = riset(args.niche, args.offline)
        kandidat = pilih(semua, terpakai)
        if kandidat is None:
            raise SystemExit(
                "Tidak ada kandidat lolos saringan anti daur ulang.")
        print(f"Kandidat riset: {len(semua)}, "
              f"topik terpakai disaring: {len(terpakai)}")

    rencana = susun_rencana(kandidat)
    out_dir = Path(args.out) if args.out else (
        DEFAULT_OUT_ROOT / slugify(rencana["topik"]))
    tulis_rencana(rencana, out_dir)
    print(f"Topik terpilih : {rencana['topik']} "
          f"(skor {rencana['skor']}, format {rencana['format']})")
    print(f"Judul hook     : {rencana['paket_hook']['judul']}")
    print(f"Rencana ditulis: {out_dir / 'rencana.md'}")
    print("Alur kering selesai. Belum render, belum upload. "
          "Langkah berikutnya: verifikasi fakta, render lewat skill "
          f"{rencana['skill_render']}, upload private, tunggu persetujuan "
          "Kings untuk publik.")


if __name__ == "__main__":
    main()
