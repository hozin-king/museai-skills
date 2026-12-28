# Draf CapCut Desktop

Pakai langkah ini bila pengguna ingin menyunting hasil render di CapCut. Format draf mengikuti struktur lokal **CapCut Desktop 9.9.0 di macOS**. Ini format internal yang dapat berubah. Kompatibilitas dengan versi lain belum diuji.

## Buat dan periksa draf offline

Siapkan Python 3.10+, `ffmpeg` dan `ffprobe` di PATH, serta satu font TTF atau OTF untuk teks. Gunakan font yang sama dengan render. Jika `--font` dihilangkan, skrip mencari Arial Black di macOS, DejaVu Sans Bold di Linux atau Arial Black di Windows.

Jalankan dari direktori kerja dengan `SKILL` yang menunjuk folder absolut berisi `SKILL.md`. Contoh ini memakai hasil render `v1/timeline.json` di samping folder sumber `episode/`. Video jadi tetap tersedia di `v1/final.mp4`. Folder induk tujuan harus sudah ada dan nama draf harus baru.

```bash
ADAPTER="$SKILL/scripts/capcut.py"
TIMELINE="v1/timeline.json"
DRAFT="CapCut-v1"
python3 "$ADAPTER" "$TIMELINE" --out "$DRAFT" --copy-media
python3 "$ADAPTER" "$TIMELINE" --out "$DRAFT" --copy-media --verify-only
```

Opsi `--copy-media` menyimpan salinan timeline, potongan video dan audio yang dipakai di `Resources/InThisTown` dalam draf. Siapkan ruang sebesar total media terkait. Setiap jalur yang digunakan lebih dari sekali hanya disalin sekali. Media asli tetap utuh. Font tetap harus tersedia di komputer tujuan. Bila memilih font sendiri, tambahkan `--font "/lokasi/font.ttf"` saat membuat dan memeriksa draf.

Tanpa `--copy-media`, draf hanya merujuk media di direktori render. Pertahankan berkas itu di lokasi semula. Kedua mode memakai alamat absolut di data internal CapCut. Untuk pindah komputer atau lokasi, buat ulang draf dari timeline beserta medianya. Jangan membagikan draf yang memuat alamat lokal atau cadangan indeks ke repositori publik.

Jika hanya salinan di dalam draf yang tersedia, gunakan kedua perintah berikut untuk memeriksa draf dan membuat versi baru di lokasi lain pada komputer yang sama. Jika sudah pindah komputer, jalankan perintah pembuatan versi baru dengan jalur salinan yang dibawa.

```bash
BUNDLED="$DRAFT/Resources/InThisTown/timeline.json"
python3 "$ADAPTER" "$BUNDLED" --out "$DRAFT" --copy-media --verify-only
python3 "$ADAPTER" "$BUNDLED" --out "CapCut-v2" --copy-media
```

Timeline salinan menyimpan keputusan saat ekspor awal. Jika draf sudah diubah di CapCut, simpan juga versi hasil edit langsung dari aplikasi.

## Isi timeline

- `canvas` berisi `[1080, 1920]`, `fps` bernilai `60`, dan `duration` memakai detik.
- `video` berisi potongan 9:16 tanpa caption atau status yang sudah menyatu dengan gambar. Trek pertama harus menutup seluruh durasi tanpa celah. Volume bawaan video nol agar narasi tidak terdengar ganda.
- `audio` memisahkan narasi, musik dan efek lewat `track`. Pakai berkas WAV hasil mixing tiap trek bila ada fade atau ducking. `volume` merupakan pengali linear, dengan 1 untuk volume asli.
- Setiap media memakai `path` relatif terhadap direktori timeline, `start`, `duration` atau `end`, dan opsional `source_start`. Semua waktu dalam detik. Gunakan file lokal di dalam direktori tersebut.
- `captions` berisi subtitle yang dapat diedit, satu cue pada satu waktu. `graphics` berisi teks status atau penghitung. Status yang muncul bersamaan mendapat trek terpisah. Setiap cue memerlukan `text`, `start`, dan `end`. Warna memakai `#RRGGBB`. Atur ukuran dengan `font_size` dan `outline_px`.
- Teks memakai putih 84 px dengan garis tepi gelap 8 px bila gaya tidak ditentukan. Posisi pusat teks `x` dan `y` berada di rentang 0–1 dari kiri atas. Gerak mengikuti `keyframes`, misalnya `[{"t":0,"x":0.3,"y":0.26},{"t":0.4,"x":0.3,"y":0.18}]`. Nilai `t` dihitung dari awal cue dan harus menaik dalam durasi cue.

## Tampilkan di daftar proyek Mac

Hanya jalankan saat pengguna meminta pemasangan ke aplikasi. Tutup CapCut sepenuhnya. Pastikan aplikasi sudah pernah membuat indeks lokal. Pakai lokasi standar berikut dan nama baru. Buat ulang dari timeline agar alamat internal sesuai.

```bash
ROOT="$HOME/Movies/CapCut/User Data/Projects/com.lveditor.draft"
NATIVE="$ROOT/In-this-town-v1"
python3 "$ADAPTER" "$TIMELINE" --out "$NATIVE" --copy-media --register
python3 "$ADAPTER" "$TIMELINE" --out "$NATIVE" --copy-media --register --verify-only
```

`--register` memeriksa proses aplikasi, struktur indeks, dan benturan nama. Sebelum mengganti indeks, skrip mengunci berkas, membuat cadangan privat di lokasi `index_backup`, serta memastikan indeks belum berubah. `--register --verify-only` hanya membaca. Jika pendaftaran gagal, draf yang lolos pemeriksaan bisa tertinggal di folder tujuan. Simpan draf tersebut, periksa penyebab kegagalan dan gunakan nama baru saat mengulang. Pemulihan dari cadangan dapat menghilangkan entri proyek yang dibuat kemudian. Periksa perbedaan indeks lebih dahulu dengan aplikasi tertutup.

## Pemeriksaan akhir

`files_verified` memeriksa referensi media, durasi, urutan trek, gerak, teks, ukuran, warna, garis tepi, dua salinan timeline dan sampul. `media_copied` menunjukkan penggunaan media di dalam draf. Pemeriksaan ini tidak membandingkan isi setiap frame media atau bentuk huruf hasil render aplikasi. Toleransi waktu 1 mikrodetik mengakomodasi pembulatan CapCut. `index_verified` menunjukkan pemeriksaan daftar proyek. Skrip selalu mengembalikan `playback_verified: false` karena tidak memutar draf. Buka draf di aplikasi dan cek awal, pergantian adegan, posisi status, ukuran subtitle, keseimbangan suara, dan frame terakhir. Simpan versi edit terpisah karena verifikasi membandingkan draf dengan timeline awal.
