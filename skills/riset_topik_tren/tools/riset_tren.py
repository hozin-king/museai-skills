#!/usr/bin/env python3
"""Alat riset topik tren untuk channel Hozin Wate.

Mengambil sinyal tren publik yang sah, tanpa login, tanpa scraping ilegal,
tanpa bypass captcha:
  1. Google Trends RSS Indonesia (https://trends.google.com/trending/rss?geo=ID)
  2. Saran pencarian YouTube publik (suggestqueries.google.com, ds=yt)

Lalu memberi skor kandidat sesuai rumus skill riset_topik_tren:
  minat tren 0-30, persaingan rendah 0-25, hook angka/kontras 0-25,
  retensi/format 0-20. Total 0-100.

Keluaran: tabel Markdown 10 kandidat teratas, siap dipilih Kings.
Alat ini hanya memberi kandidat; ia tidak membuat video dan tidak upload.

Contoh pakai:
  python3 riset_tren.py                  # riset nyata, tabel 10 kandidat
  python3 riset_tren.py --niche horor    # fokus satu niche
  python3 riset_tren.py --seed "danau"   # tambah kata kunci sendiri
  python3 riset_tren.py --json           # keluaran JSON
  python3 riset_tren.py --offline        # tanpa jaringan, data contoh

Hanya memakai library bawaan Python 3. Tidak perlu pip install.
"""

import argparse
import json
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "Mozilla/5.0 (X11; Linux x86_64) riset-tren-hozinwate/1.0"
TRENDS_RSS = "https://trends.google.com/trending/rss?geo=ID"
SUGGEST = ("https://suggestqueries.google.com/complete/search"
           "?client=youtube&ds=yt&hl=id&gl=id&q={q}")

# Kata kunci benih per niche untuk saran pencarian YouTube.
BENIH = {
    "geografi": ["tempat paling aneh", "tempat misterius di indonesia",
                 "keanehan peta", "pulau paling terpencil",
                 "danau paling aneh", "perbatasan negara aneh"],
    "horor": ["pamali", "mitos horor indonesia", "tempat angker",
              "kisah horor nyata", "makhluk mitologi indonesia"],
    "animasi": ["cerita animasi pendek", "cerita balok 3d",
                "animasi cerita viral"],
    "fakta": ["fakta mengejutkan", "fakta unik dunia",
              "rekor dunia paling", "fenomena alam langka"],
    "gaming": ["live game interaktif", "gameplay santai"],
}

# Kata penanda niche untuk menyaring Google Trends RSS.
PENANDA = {
    "geografi": ["pulau", "danau", "gunung", "peta", "perbatasan", "desa",
                 "kota", "goa", "gua", "kawah", "laut", "sungai", "hutan"],
    "horor": ["horor", "angker", "hantu", "mitos", "pamali", "kuyang",
              "kuntilanak", "misterius", "menyeramkan"],
    "animasi": ["animasi", "kartun", "cerita"],
    "fakta": ["fakta", "rekor", "fenomena", "langka", "unik", "aneh"],
    "gaming": ["game", "gaming", "live", "gameplay"],
}

FORMAT_NICHE = {
    "geografi": "Geography",
    "horor": "Horor Malam",
    "animasi": "Bloques 3D",
    "fakta": "Mi Short",
    "gaming": "Live interaktif",
}

# Bank topik evergreen dengan hook siap pakai. Angka di hook hanya yang
# sudah umum diketahui; tetap wajib diverifikasi faktanya sebelum produksi.
BANK = [
    # topik, hook judul, niche, format
    ("Kawah Darvaza Turkmenistan", "Api Ini Menyala Sejak 1971, Tak Pernah Padam", "geografi", "Geography"),
    ("Kota bawah tanah Derinkuyu", "Kota 18 Lantai Ini Terkubur di Bawah Tanah", "geografi", "Geography"),
    ("Danau Kelimutu tiga warna", "1 Danau, 3 Warna Berbeda, Berubah Sendiri", "geografi", "Geography"),
    ("Kawah Ijen api biru", "Api Biru Ini Cuma Ada di 2 Tempat di Dunia", "geografi", "Geography"),
    ("Pulau Socotra pohon darah naga", "Pulau Ini Pohonnya Berdarah Merah", "geografi", "Geography"),
    ("Danau Hillier Australia pink", "Danau Ini Warnanya Pink Alami, Bukan Edit", "geografi", "Geography"),
    ("Goa Jomblang cahaya surga", "Cahaya Surga Masuk ke Goa Sedalam 60 Meter", "geografi", "Geography"),
    ("Desa Wae Rebo di atas awan", "Desa Ini Berada di Atas Awan Flores", "geografi", "Geography"),
    ("Api abadi Mrapen", "Api Ini Menyala Terus Sejak Zaman Majapahit", "geografi", "Geography"),
    ("Pulau Hashima kota hantu", "Pulau Ini Dulu Paling Padat, Sekarang Kosong", "geografi", "Geography"),
    ("Pamali duduk di depan pintu", "Duduk di Depan Pintu, Kenapa Dilarang?", "horor", "Horor Malam"),
    ("Kuyang Kalimantan", "Kepala Terbang Ini Mengincar Ibu Melahirkan", "horor", "Konten Horor"),
    ("Wewe gombel", "Anak Hilang di Magrib, Siapa yang Mengambil?", "horor", "Horor Malam"),
    ("Leak Bali", "Siang Manusia Biasa, Malam Jadi Leak", "horor", "Konten Horor"),
    ("Pamali bersiul malam hari", "Bersiul Malam Hari, Siapa yang Datang?", "horor", "Horor Malam"),
    ("Jembatan angker mitos daerah", "Jembatan Ini Tak Berani Dilewati Sendirian", "horor", "Horor Malam"),
    ("Cerita balok: aturan mustahil kota", "Di Kota Ini, Siapa Berbohong Langsung Membatu", "animasi", "Bloques 3D"),
    ("Cerita kartun: penjaga mercusuar", "Mercusuar Ini Menyala Sendiri Tiap Tengah Malam", "animasi", "Sen Yapardın"),
    ("Gurita tiga jantung", "Hewan Ini Punya 3 Jantung dan Darah Biru", "fakta", "Mi Short"),
    ("Madu tidak pernah basi", "Makanan Ini Tak Basi Meski 3.000 Tahun", "fakta", "Mi Short"),
    ("Hujan ikan fenomena langka", "Di Tempat Ini, yang Turun dari Langit Ikan", "fakta", "Mi Short"),
    ("Live bakso interaktif", "Penonton yang Menentukan Isi Mangkuk Bakso Ini", "gaming", "Live interaktif"),
]

KATA_SUPERLATIF = ["paling", "teraneh", "termisterius", "terpencil",
                   "terbesar", "terkecil", "terdalam", "tertinggi",
                   "satu-satunya", "cuma", "tak pernah", "tidak pernah",
                   "berani", "dilarang", "mustahil", "rahasia", "misteri"]
KATA_RETENSI = ["kenapa", "siapa", "bagaimana", "?", "ternyata",
                "padahal", "tapi", "sendiri", "tengah malam", "magrib"]

# Saran pencarian yang bukan kandidat konten channel ini.
SAMPAH = ["reaction", "simulator", "download", "mp3", "lagu", "film",
          "full movie", "trailer", "gameplay orang", "cheat", "mod apk"]
KATA_UMUM = {"di", "dan", "yang", "ini", "itu", "ke", "dari", "untuk",
             "dengan", "paling", "tempat", "fakta", "kisah", "cerita"}
AWAL_GENERIK = ("tempat ", "fakta ", "kisah ", "cerita ", "mengunjungi ")


def kata_isi(teks):
    return {k for k in re.findall(r"[a-z]+", teks.lower())
            if len(k) > 3 and k not in KATA_UMUM}


def ambil_url(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def sinyal_trends():
    """Google Trends RSS Indonesia -> daftar (judul, trafik perkiraan)."""
    try:
        teks = ambil_url(TRENDS_RSS)
    except Exception as e:  # jaringan gagal: lanjut tanpa sinyal ini
        print(f"[peringatan] Google Trends RSS gagal: {e}", file=sys.stderr)
        return []
    hasil = []
    try:
        akar = ET.fromstring(teks)
    except ET.ParseError:
        return []
    ns = {"ht": "https://trends.google.com/trending/rss"}
    for item in akar.iter("item"):
        judul = (item.findtext("title") or "").strip()
        trafik = (item.findtext("ht:approx_traffic", default="", namespaces=ns)
                  or "").strip()
        if judul:
            hasil.append((judul, trafik))
    return hasil


def sinyal_saran(benih_list):
    """Saran pencarian YouTube publik -> {frasa: peringkat terbaik}."""
    hasil = {}
    for benih in benih_list:
        url = SUGGEST.format(q=urllib.parse.quote(benih))
        try:
            teks = ambil_url(url)
        except Exception as e:
            print(f"[peringatan] saran '{benih}' gagal: {e}", file=sys.stderr)
            continue
        m = re.search(r"\((\[.*\])\)\s*$", teks.strip(), re.S)
        if not m:
            continue
        try:
            data = json.loads(m.group(1))
            saran = [s[0] for s in data[1] if isinstance(s, list) and s]
        except (ValueError, IndexError, TypeError):
            continue
        for peringkat, frasa in enumerate(saran):
            frasa = frasa.strip().lower()
            if frasa and (frasa not in hasil or peringkat < hasil[frasa]):
                hasil[frasa] = peringkat
        time.sleep(0.3)  # sopan ke layanan publik, jangan membanjiri
    return hasil


def niche_dari_teks(teks):
    teks = teks.lower()
    skor = {n: sum(1 for k in kata if k in teks)
            for n, kata in PENANDA.items()}
    terbaik = max(skor, key=skor.get)
    return terbaik if skor[terbaik] > 0 else None


def nilai(kandidat, trends, saran):
    """Skor 0-100 sesuai rumus skill. Mengembalikan (total, rincian, alasan)."""
    topik = kandidat["topik"].lower()
    hook = kandidat["hook"].lower()
    kata_topik = kata_isi(topik)

    # Minat tren 0-30: kecocokan dengan sinyal nyata.
    minat = 8  # dasar evergreen
    sumber = []
    for judul, trafik in trends:
        if kata_topik & kata_isi(judul):
            minat = max(minat, 26)
            sumber.append(f"Google Trends: {judul} ({trafik})")
            break
    peringkat = [p for frasa, p in saran.items()
                 if kata_topik & kata_isi(frasa)]
    if peringkat:
        # Peringkat saran 0 = paling banyak dicari.
        minat = max(minat, 30 - min(peringkat) * 2)
        sumber.append("saran pencarian YouTube")
    minat = min(30, minat)

    # Persaingan rendah 0-25: frasa spesifik/panjang = pesaing sudut sama
    # lebih sedikit; frasa generik pendek = sudah dibuat banyak channel.
    jumlah_kata = len(topik.split())
    persaingan = 8 + min(12, jumlah_kata * 2)
    if any(k in topik for k in ("indonesia", "nusantara", "jawa", "bali",
                                "kalimantan", "flores", "majapahit")):
        persaingan += 5  # sudut lokal Indonesia, pesaing global sedikit
    if topik.startswith(AWAL_GENERIK):
        persaingan -= 8  # frasa generik: sudah dibuat ratusan channel
    persaingan = max(0, min(25, persaingan))

    # Hook angka/kontras 0-25.
    hook_skor = 5
    if re.search(r"\d", hook):
        hook_skor += 12
    hook_skor += min(8, 4 * sum(1 for k in KATA_SUPERLATIF if k in hook))
    hook_skor = min(25, hook_skor)

    # Retensi/format 0-20: pertanyaan terbuka + format cocok.
    retensi = 10
    retensi += min(6, 3 * sum(1 for k in KATA_RETENSI if k in hook))
    if kandidat["format"] in ("Geography", "Horor Malam", "Bloques 3D"):
        retensi += 4  # format yang sudah/akan terbukti di channel
    retensi = min(20, retensi)

    rincian = {"minat": minat, "persaingan_rendah": persaingan,
               "hook": hook_skor, "retensi": retensi}
    alasan = "; ".join(sumber) if sumber else "evergreen niche channel"
    return sum(rincian.values()), rincian, alasan


def buat_kandidat(niche_filter, benih_tambahan, offline):
    if offline:
        trends = [("danau kelimutu", "10K+"), ("kuyang", "5K+")]
        saran = {"tempat paling aneh di indonesia": 0,
                 "pamali duduk di depan pintu": 1,
                 "fakta mengejutkan dunia": 2}
    else:
        trends = sinyal_trends()
        benih = []
        for niche, daftar in BENIH.items():
            if not niche_filter or niche == niche_filter:
                benih += daftar
        benih += benih_tambahan
        saran = sinyal_saran(benih)

    kandidat = []
    for topik, hook, niche, format_ in BANK:
        if niche_filter and niche != niche_filter:
            continue
        kandidat.append({"topik": topik, "hook": hook,
                         "niche": niche, "format": format_})

    # Kandidat dari saran pencarian yang nyambung niche.
    ada = {k["topik"].lower() for k in kandidat}
    for frasa, peringkat in sorted(saran.items(), key=lambda x: x[1]):
        if peringkat > 4 or frasa in ada:
            continue
        if any(s in frasa for s in SAMPAH):
            continue
        # Buang duplikat nyaris sama, mis. "mitos horor di indonesia"
        # vs "mitos horor indonesia".
        if any(kata_isi(frasa) <= kata_isi(lain) or
               kata_isi(lain) <= kata_isi(frasa) for lain in ada):
            continue
        niche = niche_dari_teks(frasa)
        if not niche or (niche_filter and niche != niche_filter):
            continue
        kandidat.append({
            "topik": frasa.capitalize(),
            "hook": frasa.capitalize() + ", Berani Lihat?",
            "niche": niche,
            "format": FORMAT_NICHE[niche],
        })
        ada.add(frasa)

    hasil = []
    for k in kandidat:
        total, rincian, alasan = nilai(k, trends, saran)
        hasil.append({**k, "skor": total, "rincian": rincian,
                      "alasan": alasan})
    hasil.sort(key=lambda x: -x["skor"])
    return hasil[:10], trends, saran


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--niche", choices=list(BENIH),
                    help="fokus satu niche saja")
    ap.add_argument("--seed", action="append", default=[],
                    help="kata kunci benih tambahan (boleh berulang)")
    ap.add_argument("--json", action="store_true", help="keluaran JSON")
    ap.add_argument("--offline", action="store_true",
                    help="tanpa jaringan, pakai data contoh")
    args = ap.parse_args()

    sepuluh, trends, saran = buat_kandidat(args.niche, args.seed,
                                           args.offline)

    if args.json:
        print(json.dumps({"kandidat": sepuluh,
                          "sinyal_trends": len(trends),
                          "sinyal_saran": len(saran)},
                         ensure_ascii=False, indent=2))
        return

    print(f"Sinyal: {len(trends)} tren Google Trends ID, "
          f"{len(saran)} saran pencarian YouTube"
          f"{' (data contoh offline)' if args.offline else ''}\n")
    print("| No | Topik | Skor | Hook judul | Format | Alasan singkat |")
    print("|---|---|---|---|---|---|")
    for i, k in enumerate(sepuluh, 1):
        r = k["rincian"]
        print(f"| {i} | {k['topik']} | {k['skor']} "
              f"(minat {r['minat']}, saing {r['persaingan_rendah']}, "
              f"hook {r['hook']}, retensi {r['retensi']}) "
              f"| {k['hook']} #shorts | {k['format']} | {k['alasan']} |")
    print("\nBerhenti di sini: tunggu Kings memilih nomor. "
          "Verifikasi fakta dan angka hook sebelum produksi.")


if __name__ == "__main__":
    main()
