---
name: narator_tts
description: Narator TTS bahasa Indonesia gaya Narator_TTS (RaprisXD): edge-tts suara Gadis/Ardi, preset energik/ceria/dramatis, tag [JEDA] dan [SFX], auto-ducking BGM; pakai saat Kings minta narasi MP3 dengan efek, jeda, musik latar, atau filter karakter suara.
---

# Narator TTS

Adaptasi lokal untuk Kings: komunikasi bahasa Indonesia, output ke
`~/workspace/narator-tts/`, layanan API TTS/voice cloning berbayar wajib izin
Kings dan tidak dipakai di skrip ini. Fungsi ditulis ulang bersih memakai
edge-tts langsung; modul biner Android repo aslinya tidak dijalankan.

## Cara pakai

```bash
~/workspace/tools/narator-tts-venv/bin/python \
  ~/workspace/custom-skills/narator_tts/scripts/narator.py \
  --text "Di kota ini semua orang pergi pesta. [JEDA:0.5] Kecuali aku." \
  --voice ardi --preset dramatis --out ~/workspace/narator-tts/narasi.mp3
```

- `--voice`: `gadis` (id-ID-GadisNeural), `ardi` (id-ID-ArdiNeural), atau ID
  suara edge-tts lain (mis. suara Jawa/Sunda/Inggris).
- `--preset`: `normal`, `energik` (pitch 1.08, tempo 1.06), `ceria` kartun
  (pitch 1.16, tempo 1.08), `dramatis` berat (pitch 0.90, tempo 0.98).
- Tag naskah: `[JEDA:detik]` jeda hening 0.05–30 detik; `[SFX]` menyisipkan
  file dari `--sfx` (satu file yang sama untuk semua tag).
- `--bgm file.mp3` musik latar di-loop dengan auto-ducking (mengecil saat
  narator bicara), `--bgm-volume` default 0.18, `--bgm-tail` ekor fade-out
  default 2 detik.
- `--compressor` kompresor + limiter agar vokal padat dan jelas.
- Teks panjang otomatis dipecah maksimal 900 karakter per segmen.
- Output MP3 192 kbps 44.1 kHz.

## Catatan

- edge-tts butuh internet dan memakai layanan Read Aloud Microsoft Edge;
  bukan API resmi, bisa berubah. Status lisensi komersial tidak jelas,
  sampaikan ke Kings bila hasil akan dimonetisasi.
- Ekspresi menyesuaikan cerita lewat preset + penulisan naskah (kalimat
  pendek, tanda baca, jeda). Untuk narator genre lengkap lihat skill
  narator_tts_id bila tersedia.
