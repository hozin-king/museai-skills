#!/usr/bin/env python3
"""Berburu outlier Geography — versi gratis buatan sendiri untuk Hozin Wate.

Mencari video Geography publik lewat yt-dlp (data publik, tanpa login,
tanpa API berbayar, tanpa kredensial), membandingkan penayangan lawan
subscriber channel, memberi skor outlier, menebak "motor" judulnya
(ketegangan yang menggerakkan klik, pelajaran audit Lobianco/Ethan),
dan mengeluarkan tabel Markdown siap dibaca sebelum memilih topik.

Contoh:
  python3 outlier.py                          # kueri Geography bawaan
  python3 outlier.py --kueri "danau aneh" --kueri "pulau terpencil"
  python3 outlier.py --jenis shorts --maks-subs 100000
  python3 outlier.py --json                   # keluaran JSON
  python3 outlier.py --simpan hasil/          # simpan .md + .json bertanggal
"""
import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import date, datetime
from pathlib import Path

KUERI_BAWAAN = [
    "fakta geografi tempat aneh",
    "tempat paling aneh di bumi",
    "keanehan peta indonesia",
    "pulau paling terpencil",
    "perbatasan negara aneh",
    "danau paling aneh di dunia",
    "strange places on earth geography",
    "weird borders geography facts",
]

# Motor = ketegangan penggerak klik. Urut dari paling spesifik.
MOTOR = [
    ("dikurung/dikelilingi", r"dikurung|dikelilingi|terkunci|di dalam negara|negara di dalam"),
    ("berlapis di-dalam-di-dalam", r"di dalam .+ di dalam|pulau di dalam|danau di dalam"),
    ("meletus/berbahaya tapi ditinggali", r"meletus|gunung api|berbahaya|mematikan|membunuh"),
    ("batas masuk rumah/wilayah", r"perbatasan|batas negara|dua negara|beda hari|besok di seberang"),
    ("angka melawan tubuh/jarak mustahil", r"cuma \d|hanya \d|sejauh|terpencil|tidak ada yang|tanpa (manusia|listrik|tetangga)|satu keluarga|remote"),
    ("paradoks tempat", r"aneh|mustahil|tidak masuk akal|kok bisa|kenapa .+ (ada|bisa)"),
    ("rekor paling ekstrem", r"paling|terbesar|terkecil|tertinggi|terdalam|terpanjang|terluas"),
    ("ternyata/bukan yang dikira", r"ternyata|bukan|sebenarnya|rahasia|tersembunyi|jarang (diketahui|disadari)|hiding|nobody talks|secret|hidden"),
    ("hilang/berubah", r"hilang|lenyap|berubah|dulu .+ sekarang|sempat"),
    ("larangan/ancaman", r"jangan|dilarang|tidak boleh|awas|berani"),
]
POLA_JUDUL = [
    ("angka konkret", r"\d"),
    ("pertanyaan", r"\?|kenapa|kok bisa|bagaimana"),
    ("seruan", r"!"),
    ("daftar/ranking", r"^\d+ |nomor \d|top \d"),
    ("kata superlatif", r"paling|ter\w+"),
]


def cari_yt_dlp():
    kandidat = [
        os.environ.get("YT_DLP", ""),
        str(Path.home() / "workspace/tools/yt-dlp-venv/bin/yt-dlp"),
        shutil.which("yt-dlp") or "",
    ]
    for k in kandidat:
        if k and Path(k).exists():
            return k
    sys.exit("yt-dlp tidak ditemukan. Pasang: python3 -m venv venv && venv/bin/pip install yt-dlp")


def jalankan(yt, args, timeout=120):
    r = subprocess.run([yt, "--no-warnings", *args],
                       capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0 or not r.stdout.strip():
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None


def cari_video(yt, kueri, jumlah):
    d = jalankan(yt, ["--flat-playlist", "-J", f"ytsearch{jumlah}:{kueri}"])
    if not d:
        print(f"  ! kueri gagal: {kueri}", file=sys.stderr)
        return []
    hasil = []
    for e in d.get("entries") or []:
        if e.get("id") and e.get("view_count"):
            hasil.append({
                "id": e["id"], "judul": e.get("title") or "",
                "channel": e.get("channel") or e.get("uploader") or "",
                "channel_id": e.get("channel_id") or "",
                "penayangan": e["view_count"],
                "durasi": e.get("duration") or 0,
                "kueri": kueri,
            })
    return hasil


def lengkapi(yt, video, cache):
    """Ambil subscriber, tanggal, suka, thumbnail dari metadata video publik."""
    if video["id"] in cache:
        video.update(cache[video["id"]])
        return video
    d = jalankan(yt, ["--skip-download", "-J",
                      f"https://www.youtube.com/watch?v={video['id']}"])
    if d:
        info = {
            "subscriber": d.get("channel_follower_count"),
            "suka": d.get("like_count"),
            "tanggal": d.get("upload_date"),
            "thumbnail": d.get("thumbnail"),
            "judul": d.get("title") or video["judul"],
            "channel": d.get("channel") or video["channel"],
        }
        cache[video["id"]] = info
        video.update(info)
    return video


def tebak_motor(judul):
    j = judul.lower()
    motor = [nama for nama, pola in MOTOR if re.search(pola, j)]
    pola = [nama for nama, p in POLA_JUDUL if re.search(p, j)]
    return motor or ["belum terbaca — bedah manual"], pola


def skor(v):
    """Skor outlier 0-100: rasio tayang/subs dominan, lalu kecepatan & ukuran."""
    subs = v.get("subscriber") or 0
    tayang = v["penayangan"]
    rasio = tayang / subs if subs else 0
    v["rasio"] = round(rasio, 2)
    # rasio 1x=~35, 3x=~55, 10x=~75, 30x=~90, 100x=100
    s_rasio = min(100, 35 + 30 * math.log10(max(rasio, 0.01) / 1.0 + 1) * 2) if rasio else 0
    if rasio < 1:
        s_rasio = rasio * 35
    hari = v.get("umur_hari") or 365
    v["tayang_per_hari"] = round(tayang / max(hari, 1))
    s_cepat = min(100, 20 * math.log10(v["tayang_per_hari"] + 1))
    s_kecil = 100 if 0 < subs <= 50_000 else 70 if subs <= 200_000 else 40 if subs <= 1_000_000 else 15
    total = 0.55 * s_rasio + 0.25 * s_cepat + 0.20 * s_kecil
    v["skor"] = round(total, 1)
    v["kelas"] = ("OUTLIER KUAT" if rasio >= 5 and tayang >= 50_000 else
                  "outlier" if rasio >= 2 else
                  "channel kecil bisa masuk" if 0 < subs <= 100_000 and rasio >= 0.5 else
                  "biasa/besar")
    return v


def fmt(n):
    return f"{n:,}".replace(",", ".") if isinstance(n, int) else "—"


def tabel_md(videos, kueri):
    baris = [
        f"# Berburu Outlier Geography — {date.today().isoformat()}",
        "",
        f"Kueri: {'; '.join(kueri)}",
        "Skor = 55% rasio penayangan/subscriber + 25% kecepatan tayang + 20% kecilnya channel.",
        "Motor = ketegangan penggerak klik (tebakan pola judul, wajib dibedah manual sebelum dipakai).",
        "",
        "| No | Skor | Kelas | Judul | Channel | Subs | Tayang | Rasio | Tayang/hari | Motor |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for i, v in enumerate(videos, 1):
        judul = v["judul"].replace("|", "/")[:70]
        baris.append(
            f"| {i} | {v['skor']} | {v['kelas']} | [{judul}](https://youtu.be/{v['id']}) "
            f"| {v['channel'][:24]} | {fmt(v.get('subscriber'))} | {fmt(v['penayangan'])} "
            f"| {v['rasio']}x | {fmt(v['tayang_per_hari'])} | {v['motor'][0]} |")
    baris += ["", "## Rincian pola (untuk bank motor, bukan untuk menyalin isi)", ""]
    for i, v in enumerate(videos, 1):
        baris += [
            f"### {i}. {v['judul']}",
            f"- Tautan: https://youtu.be/{v['id']} · {v['channel']} · subs {fmt(v.get('subscriber'))} "
            f"· tayang {fmt(v['penayangan'])} ({v['rasio']}x) · umur {v.get('umur_hari', '?')} hari "
            f"· durasi {v['durasi']} dtk · suka {fmt(v.get('suka'))}",
            f"- Motor terbaca: {', '.join(v['motor'])}",
            f"- Pola judul: {', '.join(v['pola']) or '—'}",
            f"- Thumbnail: {v.get('thumbnail') or '—'}",
            "- Terapkan: ambil motornya, ganti suku cadangnya (tempat/angka/pengalaman cerita baru), "
            "lolos uji cat ulang, riset fakta sendiri minimal 2 sumber.",
            "",
        ]
    return "\n".join(baris)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kueri", action="append", help="kueri pencarian, boleh berulang")
    ap.add_argument("--per-kueri", type=int, default=15)
    ap.add_argument("--lengkapi", type=int, default=25, help="video teratas yang diambil subscribernya")
    ap.add_argument("--jenis", choices=["semua", "shorts", "panjang"], default="semua")
    ap.add_argument("--maks-subs", type=int, default=0, help="saring channel di atas subscriber ini (0=semua)")
    ap.add_argument("--min-tayang", type=int, default=5000)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--simpan", help="folder menyimpan laporan .md dan .json bertanggal")
    a = ap.parse_args()

    yt = cari_yt_dlp()
    kueri = a.kueri or KUERI_BAWAAN
    semua = {}
    for k in kueri:
        print(f"mencari: {k}", file=sys.stderr)
        for v in cari_video(yt, k, a.per_kueri):
            if v["penayangan"] >= a.min_tayang:
                if a.jenis == "shorts" and v["durasi"] > 65:
                    continue
                if a.jenis == "panjang" and v["durasi"] <= 65:
                    continue
                semua.setdefault(v["id"], v)
        time.sleep(1)  # jeda sopan

    kandidat = sorted(semua.values(), key=lambda v: -v["penayangan"])[:a.lengkapi]
    cache_path = Path(__file__).parent / "cache-subscriber.json"
    cache = json.loads(cache_path.read_text()) if cache_path.exists() else {}
    for v in kandidat:
        lengkapi(yt, v, cache)
        time.sleep(0.5)
    cache_path.write_text(json.dumps(cache))

    hasil = []
    for v in kandidat:
        if not v.get("subscriber"):
            continue
        if a.maks_subs and v["subscriber"] > a.maks_subs:
            continue
        if v.get("tanggal"):
            try:
                v["umur_hari"] = max(1, (date.today() -
                    datetime.strptime(v["tanggal"], "%Y%m%d").date()).days)
            except ValueError:
                pass
        v["motor"], v["pola"] = tebak_motor(v["judul"])
        hasil.append(skor(v))
    hasil.sort(key=lambda v: -v["skor"])

    if a.json:
        print(json.dumps(hasil, ensure_ascii=False, indent=1))
    else:
        print(tabel_md(hasil, kueri))
    if a.simpan:
        folder = Path(a.simpan)
        folder.mkdir(parents=True, exist_ok=True)
        nama = f"outlier-{date.today().isoformat()}"
        (folder / f"{nama}.md").write_text(tabel_md(hasil, kueri))
        (folder / f"{nama}.json").write_text(json.dumps(hasil, ensure_ascii=False, indent=1))
        print(f"tersimpan: {folder / nama}.md", file=sys.stderr)


if __name__ == "__main__":
    main()
