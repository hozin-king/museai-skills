#!/usr/bin/env python3
"""
transkrip.py — ambil transkrip video YouTube jadi teks bersih rapi.

Hasil utama: teks penuh paragraf rapi, TANPA penanda menit seperti [5:12],
tanpa spasi berlebihan, tanpa baris duplikat khas subtitle otomatis.
Mode struktur: bedah kerangka retensi (hook, taruhan, eskalasi, payoff,
loop) untuk trik Isaac — struktur yang sama, topik berbeda, isi riset
sendiri. Alat ini hanya membedah kerangka, tidak menyalin naskah untuk
dipakai ulang apa adanya.

Contoh:
    python3 transkrip.py "https://www.youtube.com/watch?v=QXfugR3ZIAs"
    python3 transkrip.py URL --bahasa id,en --mode semua
    python3 transkrip.py URL --mode struktur
    python3 transkrip.py --dari-file subtitle.vtt
    python3 transkrip.py URL --keluar ~/workspace/tools/transkrip/hasil

Hanya library bawaan Python + yt-dlp (bila mengambil dari YouTube).
"""

import argparse
import html
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from pathlib import Path

# ---------------------------------------------------------------- util teks

ANNOTATION = re.compile(
    r"\[(music|musik|applause|tepuk tangan|laughter|tertawa|silence|hening|"
    r"inaudible|tidak terdengar)[^\]]*\]",
    re.IGNORECASE,
)
TAG = re.compile(r"<[^>]+>")
TIMESTAMP = re.compile(r"\[?\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d+)?\]?")
MULTISPACE = re.compile(r"[ \t ]+")
SPACE_BEFORE_PUNCT = re.compile(r"\s+([,.!?;:%])")
MISSING_SPACE = re.compile(r"([,.!?;:])([A-Za-zÀ-ÿ])")


def bersihkan_potongan(teks: str) -> str:
    teks = html.unescape(teks)
    teks = TAG.sub(" ", teks)
    teks = ANNOTATION.sub(" ", teks)
    teks = TIMESTAMP.sub(" ", teks)
    teks = teks.replace(">>", " ").replace("♪", " ")
    teks = MULTISPACE.sub(" ", teks)
    return teks.strip()


def gabung_dedup(potongan: list[str]) -> str:
    """Gabung potongan subtitle, buang pengulangan khas subtitle otomatis
    (baris bergulir yang mengulang kata-kata sebelumnya)."""
    kata: list[str] = []
    for p in potongan:
        p = bersihkan_potongan(p)
        if not p:
            continue
        baru = p.split()
        if not kata:
            kata = baru
            continue
        # cari tumpang tindih terpanjang: akhir teks lama == awal potongan baru
        maks = min(len(kata), len(baru), 40)
        tumpang = 0
        for n in range(maks, 0, -1):
            if [k.lower().strip(".,!?") for k in kata[-n:]] == [
                k.lower().strip(".,!?") for k in baru[:n]
            ]:
                tumpang = n
                break
        kata.extend(baru[tumpang:])
    teks = " ".join(kata)
    teks = SPACE_BEFORE_PUNCT.sub(r"\1", teks)
    teks = MISSING_SPACE.sub(r"\1 \2", teks)
    teks = MULTISPACE.sub(" ", teks)
    return teks.strip()


def pisah_kalimat(teks: str) -> list[str]:
    # lindungi singkatan umum dan angka desimal dari pemisahan kalimat
    teks = re.sub(r"(\d)\.(\d)", r"\1<titik>\2", teks)
    bagian = re.split(r"(?<=[.!?])\s+(?=[A-ZÀ-Þ\"“'(])", teks)
    kalimat = []
    for b in bagian:
        b = b.replace("<titik>", ".").strip()
        if b:
            kalimat.append(b[0].upper() + b[1:] if b[0].islower() else b)
    return kalimat


def buat_paragraf(teks: str, target_kata: int = 90) -> str:
    """Tata teks jadi paragraf rapi: potong di batas kalimat terdekat
    dengan target jumlah kata, tidak memotong di tengah kalimat."""
    kalimat = pisah_kalimat(teks)
    if not kalimat:
        return teks
    paragraf, kini, jumlah = [], [], 0
    for k in kalimat:
        kini.append(k)
        jumlah += len(k.split())
        if jumlah >= target_kata:
            paragraf.append(" ".join(kini))
            kini, jumlah = [], 0
    if kini:
        # sisa pendek digabung ke paragraf terakhir agar tidak menggantung
        if paragraf and jumlah < target_kata // 3:
            paragraf[-1] += " " + " ".join(kini)
        else:
            paragraf.append(" ".join(kini))
    return "\n\n".join(paragraf)


# ------------------------------------------------------------- parser berkas

def parse_json3(data: dict) -> list[str]:
    potongan = []
    for ev in data.get("events", []):
        segs = ev.get("segs") or []
        teks = "".join(s.get("utf8", "") for s in segs)
        if teks.strip():
            potongan.append(teks)
    return potongan


def parse_vtt_srt(isi: str) -> list[str]:
    potongan = []
    for baris in isi.splitlines():
        b = baris.strip()
        if not b or b == "WEBVTT" or b.startswith(("NOTE", "Kind:", "Language:")):
            continue
        if "-->" in b or re.fullmatch(r"\d+", b):
            continue
        potongan.append(b)
    return potongan


def baca_berkas(path: Path) -> list[str]:
    isi = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix.lower() in {".json3", ".json"}:
        return parse_json3(json.loads(isi))
    if path.suffix.lower() in {".vtt", ".srt"}:
        return parse_vtt_srt(isi)
    return [isi]


# ------------------------------------------------------------------ yt-dlp

def ambil_dari_youtube(url: str, bahasa: list[str]) -> tuple[str, str, list[str]]:
    """Kembalikan (judul, bahasa_terpakai, potongan). Subtitle asli
    diutamakan, subtitle otomatis jadi cadangan."""
    with tempfile.TemporaryDirectory() as tmp:
        pola = str(Path(tmp) / "%(id)s.%(ext)s")
        dasar = [
            "yt-dlp", "--skip-download", "--no-warnings",
            "--sub-format", "json3/vtt/best",
            "--sub-langs", ",".join(bahasa),
            "-o", pola, url,
        ]
        judul = ""
        for mode in (["--write-subs"], ["--write-auto-subs"]):
            r = subprocess.run(dasar[:3] + mode + dasar[3:],
                               capture_output=True, text=True, timeout=300)
            berkas = sorted(
                (p for p in Path(tmp).glob("*.*")
                 if p.suffix.lower() in {".json3", ".vtt", ".srt"}),
                key=lambda p: (0 if p.suffix.lower() == ".json3" else 1),
            )
            if berkas:
                # pilih bahasa sesuai urutan permintaan
                terpilih = berkas[0]
                for b in bahasa:
                    cocok = [p for p in berkas if f".{b}." in p.name]
                    if cocok:
                        terpilih = cocok[0]
                        break
                bahasa_terpakai = terpilih.name.split(".")[-2]
                rj = subprocess.run(
                    ["yt-dlp", "--skip-download", "--no-warnings",
                     "--print", "%(title)s", url],
                    capture_output=True, text=True, timeout=120)
                judul = rj.stdout.strip()
                return judul, bahasa_terpakai, baca_berkas(terpilih)
    raise SystemExit(
        "Transkrip tidak ditemukan untuk bahasa "
        + ",".join(bahasa)
        + ". Coba --bahasa en atau bahasa lain yang tersedia di video itu."
    )


# ------------------------------------------------------------ bedah struktur

BEAT = [
    ("HOOK", 0.00, 0.10,
     "Detik pertama: janji/angka/kontras yang membuat penonton berhenti "
     "scroll. Penonton dijadikan tokoh atau diberi alasan peduli."),
    ("TARUHAN", 0.10, 0.25,
     "Kenapa ini penting/berbahaya/mustahil; apa yang dipertaruhkan "
     "bila gagal. Rasa penasaran dibuka, belum ditutup."),
    ("ESKALASI", 0.25, 0.75,
     "Fakta/langkah makin aneh atau makin sulit, satu per satu, tanpa "
     "jeda kosong. Tiap beat membuka pertanyaan baru."),
    ("PAYOFF", 0.75, 0.92,
     "Jawaban/akhir sebenarnya yang dijanjikan hook. Bukan antiklimaks."),
    ("LOOP", 0.92, 1.00,
     "Kalimat terakhir menyambung ke awal sehingga enak ditonton ulang; "
     "atau pertanyaan pemancing komentar."),
]

CUE = {
    "TARUHAN": r"\b(but|however|problem|risk|fail|tapi|namun|masalah|gagal|bahaya)\b",
    "PAYOFF": r"\b(finally|result|turns out|in the end|akhirnya|ternyata|hasilnya)\b",
}


def bedah_struktur(teks_bersih: str, judul: str) -> str:
    kalimat = pisah_kalimat(teks_bersih)
    total_kata = len(teks_bersih.split())
    # posisi kata kumulatif tiap kalimat
    posisi, jalan = [], 0
    for k in kalimat:
        posisi.append(jalan)
        jalan += len(k.split())

    baris = [
        f"# Bedah struktur: {judul or 'tanpa judul'}",
        "",
        f"Total {total_kata} kata, {len(kalimat)} kalimat. "
        "Pembagian beat di bawah perkiraan dari posisi teks; "
        "periksa batasnya sambil membaca transkrip bersihnya.",
        "",
    ]
    for nama, awal, akhir, fungsi in BEAT:
        k_awal, k_akhir = int(total_kata * awal), int(total_kata * akhir)
        dalam = [k for k, p in zip(kalimat, posisi) if k_awal <= p < k_akhir]
        cue = ""
        if nama in CUE:
            n = len(re.findall(CUE[nama], " ".join(dalam), re.IGNORECASE))
            cue = f" Kata penanda transisi terdeteksi: {n}."
        contoh = dalam[0][:110] + ("…" if dalam and len(dalam[0]) > 110 else "") if dalam else "-"
        baris += [
            f"## {nama} ({awal:.0%}–{akhir:.0%}, kata {k_awal}–{k_akhir})",
            fungsi + cue,
            f"Kalimat pembuka beat ini: \"{contoh}\"",
            "",
        ]
    baris += [
        "## Cara memakai (trik Isaac, diterapkan Dosis sendiri)",
        "1. Simpan kerangka beat di atas, buang isinya. Jangan menyalin "
        "satu kalimat pun dari transkrip ini.",
        "2. Isi tiap beat dengan topik baru hasil riset sendiri, angka "
        "hook terverifikasi sumbernya.",
        "3. Uji anti-templat sebelum render: bila kalimat naskah baru "
        "masih bisa ditukar kata topiknya dengan video pembanding, "
        "tulis ulang.",
        "4. Visual khas yang mengunci mata tetap pembeda; struktur "
        "bagus dengan visual generik tetap kalah.",
        "",
    ]
    return "\n".join(baris)


# ---------------------------------------------------------------------- main

def slug(teks: str) -> str:
    teks = unicodedata.normalize("NFKD", teks).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-zA-Z0-9]+", "-", teks).strip("-").lower()[:60] or "transkrip"


def main() -> int:
    ap = argparse.ArgumentParser(description="Transkrip YouTube jadi teks bersih rapi.")
    ap.add_argument("url", nargs="?", help="URL video YouTube")
    ap.add_argument("--dari-file", help="berkas subtitle lokal .vtt/.srt/.json3/.txt")
    ap.add_argument("--bahasa", default="id,en",
                    help="urutan bahasa subtitle, pisah koma (bawaan id,en)")
    ap.add_argument("--mode", choices=["bersih", "struktur", "semua"],
                    default="semua",
                    help="bersih=teks rapi saja, struktur=bedah beat saja, "
                         "semua=keduanya (bawaan)")
    ap.add_argument("--paragraf", type=int, default=90,
                    help="target kata per paragraf (bawaan 90)")
    ap.add_argument("--keluar", default=str(Path(__file__).parent / "hasil"),
                    help="folder keluaran")
    args = ap.parse_args()

    if args.dari_file:
        path = Path(args.dari_file).expanduser()
        judul, bahasa_terpakai = path.stem, "-"
        potongan = baca_berkas(path)
    elif args.url:
        judul, bahasa_terpakai, potongan = ambil_dari_youtube(
            args.url, [b.strip() for b in args.bahasa.split(",") if b.strip()])
    else:
        ap.error("beri URL YouTube atau --dari-file")

    teks = gabung_dedup(potongan)
    if not teks:
        raise SystemExit("Transkrip kosong setelah dibersihkan.")
    rapi = buat_paragraf(teks, args.paragraf)

    keluar = Path(args.keluar).expanduser()
    keluar.mkdir(parents=True, exist_ok=True)
    dasar = slug(judul)
    tertulis = []
    if args.mode in ("bersih", "semua"):
        p = keluar / f"{dasar}-bersih.txt"
        p.write_text(rapi + "\n", encoding="utf-8")
        tertulis.append(p)
    if args.mode in ("struktur", "semua"):
        p = keluar / f"{dasar}-struktur.md"
        p.write_text(bedah_struktur(teks, judul), encoding="utf-8")
        tertulis.append(p)

    print(f"Judul    : {judul}")
    print(f"Bahasa   : {bahasa_terpakai}")
    print(f"Kata     : {len(teks.split())} | paragraf: {rapi.count(chr(10)+chr(10))+1}")
    for p in tertulis:
        print(f"Tertulis : {p}")
    print("\n--- cuplikan awal teks bersih ---")
    print(rapi[:600])
    return 0


if __name__ == "__main__":
    sys.exit(main())
