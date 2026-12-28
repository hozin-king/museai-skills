# Merapatkan satu rekaman panjang

Gunakan langkah opsional ini ketika semua ucapan sudah benar tetapi durasinya melebihi rencana. Siapkan narasi bersih tanpa musik. Jika perlu menyambung beberapa take, pilih bagian yang tepat, dengarkan sambungannya dan ukur ulang **rekaman gabungan** terlebih dahulu. Untuk WAV terpisah per blok, gunakan [alur audio biasa](pipeline.md).

## Siapkan dan jalankan

1. Pastikan `episode/plan.json` telah lolos `prepare` dan waktu setiap blok sudah ditetapkan. Pertahankan rekaman asli di luar folder hasil.
2. Buat `source-words.json` berisi waktu kata hasil pengukuran pada rekaman asli. Gunakan satu entri per kata sesuai urutan naskah, termasuk pengulangan. Nilai `s` dan `e` adalah detik sejak awal rekaman. Akhir ucapan harus mencakup konsonan terakhir. Hindari memanjangkan penanda kata hingga menutupi jeda.
3. Gunakan Python dengan NumPy, FFmpeg dan direktori hasil baru. Arahkan `SKILL` ke direktori absolut yang memuat `SKILL.md`.

Contoh bentuk data untuk dua kata pertama.

```json
[{"w":"Di","s":0.14,"e":0.28},{"w":"kota","s":0.29,"e":0.61}]
```

```bash
python3 "$SKILL/scripts/pace.py" episode rekaman.wav source-words.json --out tempo-v1
```

Skrip mencari bagian hening setidaknya 80 ms di antara penanda kata. Ia merapatkan jeda sebelum menaikkan tempo dengan FFmpeg `atempo`. Nada dasar dipertahankan. Setiap blok mengikuti batas bingkai rencana. Bila audio terlalu singkat, sisa waktu diisi hening. Periksa peringatan untuk hening di akhir blok yang melebihi 0,25 detik. Bila perlu percepatan di atas 1,65× atau ucapan berisiko terpotong, perpanjang blok atau perbaiki penanda sumber lalu ulangi ke direktori baru.

## Periksa sebelum mengedit gambar

- `narration.wav` memuat narasi hasil pemotongan, stereo PCM 16 bit pada 48 kHz. Dengarkan di kecepatan normal. Periksa suku kata pertama dan terakhir, pergantian penutur, napas dan jeda sebelum kejutan.
- `report.json` mencatat rentang frasa. `first` dan `last` ialah indeks kata berbasis nol, termasuk kedua ujung. `src_a`, `src_b`, `dst_a`, `dst_b` dan `pause` memakai satuan sampel per kanal pada 48 kHz. Batas akhir audio eksklusif. `tempo` menunjukkan faktor kecepatan.
- `provisional-words.json` berisi perkiraan awal untuk pemeriksaan. Pemrosesan tempo dapat menggeser suku kata dalam frasa. Konfirmasi setiap waktu pada trek narasi hasil edit sebelum menetapkan caption.

Setelah lolos, salin `narration.wav` ke `episode/voice/` pada versi episode baru. Pertahankan versi lama. Berkas ini mengambil prioritas atas semua rekaman per blok. Jalankan `town.py audio` dan ikuti [langkah penyelarasan](pipeline.md) pada `audio/voice.wav`. Jangan memakai ulang penanda rekaman awal atau menyalin perkiraan langsung ke `episode/words.json`.
