---
name: whisper_transkrip
description: "Transkrip audio/video jadi teks dan takarir memakai Whisper resmi OpenAI lokal CPU; pakai saat Kings minta transkrip suara, subtitle/takarir per kata, atau video tanpa subtitle."
---

# whisper_transkrip

Transkrip suara jadi teks memakai **Whisper resmi OpenAI** (https://github.com/openai/whisper, lisensi MIT), terpasang lokal CPU, tanpa API berbayar dan tanpa data keluar mesin. Dipasang atas persetujuan Kings 31 Desember 2026 sesuai URL, bukan faster-whisper.

## Instalasi terpin

- Sumber: `~/workspace/tools/whisper-src/` commit `86098128c0b4f24f0e2aa2994de830614b474227`, versi paket `openai-whisper 20250625`.
- Venv: `~/workspace/tools/whisper-venv/`, CLI `~/workspace/tools/whisper-venv/bin/whisper`.
- torch `2.16.0+cpu` (CPU saja, tanpa CUDA), numba, numpy, tiktoken, tqdm, more-itertools.
- Catatan: dependensi `triton` tidak terpasang karena unduhannya gagal berulang di jaringan dan triton hanya dipakai jalur CUDA (`whisper/triton_ops.py`); transkrip CPU dan word timestamps CPU tidak membutuhkannya. Bila suatu saat GPU dipakai, pasang triton dulu.
- Model tersimpan di `~/.cache/whisper/`; yang sudah terunduh: `tiny.pt` 73 MB.

## Cara pakai

```bash
~/workspace/tools/whisper-venv/bin/whisper BERKAS.mp4 \
  --model tiny --language id --device cpu --fp16 False \
  --output_dir FOLDER_KELUAR --output_format all
```

- `--output_format`: `txt`, `srt`, `vtt`, `tsv`, `json`, atau `all`.
- Takarir per kata: tambah `--word_timestamps True` (keluaran json/srt memuat waktu per kata).
- Bahasa: `--language id` untuk Indonesia; kosongkan untuk deteksi otomatis.
- Berkas video diterima langsung (memakai ffmpeg sistem). Untuk audio panjang, ekstrak dulu 16 kHz mono bila perlu cepat:
  `ffmpeg -i masuk.mp4 -vn -ar 16000 -ac 1 keluar.wav`

## Pilihan model

- `tiny` (73 MB): tercepat, akurasi Indonesia kasar, cocok cek cepat. Tes 31 Des 2026: 30 detik narasi Alas Purwo selesai sekitar 1 menit proses CPU sesudah model terunduh, teks keluar tapi beberapa kata meleset ("Banyuwangi" jadi "banyuan", "44 gua" jadi "4-4-4").
- `base`/`small`: lebih akurat untuk naskah/takarir produksi, unduhan dan waktu proses lebih besar. Unduh hanya bila dibutuhkan, sampaikan ukurannya.
- Jangan menjanjikan akurasi model tiny untuk teks final; periksa nama tempat dan angka terhadap naskah/sumber.

## Batas

- Lokal saja, tidak mengirim audio ke layanan mana pun.
- Hasil transkrip adalah bahan kerja: betulkan ejaan nama/angka dari sumber asli sebelum dipakai di video.
- Untuk transkrip video YouTube yang sudah ada subtitlenya, alat `~/workspace/tools/transkrip/transkrip.py` lebih cepat; Whisper untuk yang tidak ada subtitle atau audio sendiri.
