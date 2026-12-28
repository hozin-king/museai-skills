# Tool Transkrip

Ambil transkrip video YouTube jadi teks penuh yang rapi: tanpa penanda
menit seperti `[5:12]`, tanpa spasi berlebihan, tanpa baris duplikat
khas subtitle otomatis, ditata jadi paragraf di batas kalimat.
Sekalian mode bedah struktur untuk trik Isaac (struktur sama, topik
berbeda, isi riset sendiri).

## Cara pakai

```bash
cd ~/workspace/tools/transkrip

# teks bersih + bedah struktur sekaligus (bawaan)
python3 transkrip.py "https://www.youtube.com/watch?v=QXfugR3ZIAs"

# pilih bahasa subtitle (urutan = prioritas)
python3 transkrip.py URL --bahasa id,en

# teks bersih saja / bedah struktur saja
python3 transkrip.py URL --mode bersih
python3 transkrip.py URL --mode struktur

# atur panjang paragraf (target kata per paragraf)
python3 transkrip.py URL --paragraf 60

# dari berkas subtitle lokal (.vtt/.srt/.json3/.txt)
python3 transkrip.py --dari-file subtitle.vtt

# folder keluaran lain
python3 transkrip.py URL --keluar ~/workspace/contoh
```

## Keluaran

Di `hasil/` (atau folder `--keluar`):

- `<judul>-bersih.txt` — teks penuh paragraf rapi, siap dibaca/dipakai.
- `<judul>-struktur.md` — peta beat hook, taruhan, eskalasi, payoff,
  loop (perkiraan dari posisi teks) plus cara memakainya dengan aman:
  simpan kerangka, buang isi, jangan menyalin kalimat, uji
  anti-templat sebelum render.

## Catatan

- Hanya library bawaan Python + `yt-dlp`. Subtitle asli diutamakan,
  subtitle otomatis jadi cadangan.
- Bila bahasa yang diminta tidak ada, tool berhenti dengan pesan
  jelas; coba bahasa lain yang tersedia di video itu.
- Transkrip adalah bahan bedah struktur, bukan naskah untuk dipakai
  ulang. Isi video Kings selalu riset dan tulisan sendiri.
