# Dari naskah ke MP4 dan draf edit

Gunakan direktori kerja baru di luar instalasi. Setel `SKILL` ke direktori absolut yang berisi `SKILL.md`. Contoh berikut dimulai dari root repositori.
Simpan naskah asli secara terpisah. Siapkan `narasi.txt` UTF-8 berisi seluruh ucapan sesuai urutan, termasuk dialog. Pindahkan judul, nama penutur dan arahan yang tidak dibaca ke catatan.

```bash
SKILL="$(cd skills/in-this-town && pwd -P)"
mkdir ../produksi-01 && cd ../produksi-01 &&
python3 "$SKILL/scripts/town.py" doctor
```

Siapkan Python 3.10+, NumPy dan Pillow sesuai `requirements.txt`, FFmpeg dengan libx264 dan AAC, ffprobe, serta font tebal TTF atau OTF.
`doctor` memeriksa program, modul, font, filter dan encoder FFmpeg. Tambahkan `--strict` untuk mengembalikan status gagal jika komponen media belum siap. Perencanaan tetap dapat dilakukan hanya dengan Python. Uji kemampuan sebenarnya lewat pratinjau. Gunakan nama baru untuk setiap `--out`, termasuk jika proses sebelumnya terhenti.

Untuk uji lokal langsung dari satu naskah lisan ada perintah `python3 "$SKILL/scripts/town.py" draft narasi.txt --out tes-01`. Hasilnya ada di `tes-01/preview/preview.mp4`, dan rencana awal di `tes-01/episode/`. Gerak berasal dari kata kunci sederhana dengan satu pemeran pengganti. Pilih `--language id` atau `--language en` bila diperlukan. Gunakan alur berikut untuk produksi yang disutradarai agen.

## 1. Buat dan arahkan episode

Letakkan `narasi.txt` di direktori kerja. Pilih bahasa dan tempo sesuai pembacaan. Contoh ini memakai bahasa Indonesia dan 180 kata per menit.

```bash
python3 "$SKILL/scripts/town.py" plan narasi.txt --language id --wpm 180 --video muse-video-2 --out episode
```

`plan` membuat `episode/source.txt`, `plan.json`, `notes.md`, `jobs.json`, serta folder kosong `clips/` dan `voice/`.
Catat keputusan, perubahan naskah yang diizinkan dan pengecualian di `notes.md`. Kelola `jobs.json` sebagai daftar pekerjaan lokal.
Sebelum mengirim pekerjaan, cocokkan blok, versi, hash prompt dan parameter, status, biaya, ID pekerjaan dan berkas yang sudah ada. Ikuti [panduan produksi](higgsfield.md) untuk layanan berbayar.

Isi sendiri arahan di `episode/plan.json` sesuai [panduan cerita](story.md). Lihat [contoh lengkap](../examples/koin/plan.json).
Pertahankan urutan dan ejaan token. Validasi membandingkan hasil pemisahan teks pada spasi atau baris baru dengan seluruh `blocks[].text`, termasuk kapitalisasi dan tanda baca.

| Bagian | Kontrak |
|---|---|
| Episode | `version: 1`, `width: 1080`, `height: 1920`, `fps: 60`, `duration_frames` bulat minimal 30. Isi `title`, `style_key` dan `language` seperti `id` atau `en`. Ganti `auto` sebelum validasi. `wpm` bulat 100–260, bawaan 223. |
| `video` | Pilih `muse-video-2` (bawaan paket), `higgsfield-auto`, `existing`, `local`, atau `blender` lewat `--video` atau langsung pada rencana. |
| `cast[]` | Minimal satu tokoh. Setiap `id` unik memakai huruf ASCII, angka, garis bawah atau tanda hubung. Isi `description` dan opsional `color` seperti `#00AEB5`. |
| `blocks[]` | `id` berupa string angka unik minimal dua digit. Isi `text`, `role`, `scene`, `character_ids` yang merujuk pemeran, serta `source_seconds` bulat 5–10 untuk klip sumber. |
| `shots[]` | Isi `block`, `action`, `move` dari `hold`, `push`, `pull`, `left`, `right`, serta `caption_y` antara 0,10 dan 0,78. Tambahkan `pose` dan `prop` untuk [pratinjau](animatic.md). |
| `shots[].trigger` | Indeks kata global mulai nol, selalu naik dan berada di blok terkait. Shot pertama setiap blok harus menunjuk kata pertama blok. Pemicu menandai rencana. Gunakan `--sync-cuts` atau sesuaikan potongan sendiri setelah mengukur audio. |

Gunakan `world_key` untuk ciri tetap lokasi, properti dan cahaya. Blok yang berdiri sendiri tetap harus menjelaskan keadaan awalnya. Opsional, pasang daftar `image_ids` di tokoh atau blok yang memakai gambar acuan terkonfirmasi dan diizinkan pengguna. Misalnya `["ID_TAMPAK_DEPAN","ID_TIGA_PEREMPAT"]`. Agen hanya memakai ID tokoh yang hadir di blok itu dan ID blok tersebut. `prepare` menghapus ID duplikat dan menyusun `params.medias` dengan peran `image` untuk permintaan estimasi. Periksa dukungan peran dan batas pada layanan aktif.

Blok dan shot masing-masing menutup seluruh episode tanpa celah. `start_frame` termasuk dalam interval dan `end_frame` adalah bingkai pertama sesudahnya.
Satu shot harus berada di dalam satu blok. Gunakan bilangan bulat dari 0 hingga batas akhir `duration_frames`. Bingkai 60–119 ditulis dengan awal 60 dan akhir 120. Durasi edit dalam detik sama dengan jumlah bingkai dibagi 60.
Untuk memilih rentang tertentu di klip, isi pasangan `source_start` dan `source_end` dalam detik lokal klip. Tanpa keduanya, pembagian mengikuti proporsi durasi shot dalam blok.
Pastikan rentang berada di dalam klip nyata dan memuat setidaknya satu bingkai. Sesuaikan pilihan rentang setelah menilai pratinjau.

### Penempatan kamera dan teks

Untuk mengontrol crop, isi **keduanya** pada shot yang sama, misalnya `"view0":[1.25,0.4,0.32]` dan `"view1":[1.05,0.5,0.42]`. Tiga angka mewakili zoom 1–4× dan fraksi ruang crop yang tersisa di sumbu x dan y dari kiri atas. Gerak mulus antarposisi ini didahulukan dari `move`. Pada zoom 1× tidak ada ruang untuk bergeser. Periksa area teks setelah gerakan.

Selain `caption_y`, shot menerima `caption_x` 0,08–0,92 dan `caption_size` 24–180 piksel. Mulai di tengah, ukuran 84–96 px. Perender mengurangi ukuran atau menggeser label bila tepian teks keluar dari area aman.

### Grafik dan suara pemicu

Biarkan `graphics` berupa daftar kosong bila tidak ada status. Contoh satu entri untuk angka yang mengikuti kepala selama 0,8 detik pada layar.

```json
{"text":"+1","start":1.2,"end":2.0,"x":0.42,"y":0.28,"color":"#60FF99","font_size":90,"outline_px":7,
 "keyframes":[{"t":0,"x":0.42,"y":0.28},{"t":0.8,"x":0.48,"y":0.21}]}
```

`start` dan `end` memakai detik sejak awal episode. `t` naik dalam detik sejak grafik muncul. Pusat `x` dan `y` bernilai 0–1 dari kiri atas.
Buat entri baru setiap kali nilai berubah. Tambahkan `owner` memakai ID tokoh atau `world` dan `reason` berisi alasan tampil, berubah, atau tetap. Periksa riwayat angka di storyboard. Untuk satu efek bas, isi `boom_at` dalam detik sejak awal episode dan sisakan minimal 0,05 detik sebelum akhir. Gunakan `null` untuk melewatinya.

Untuk menurunkan musik di bawah satu kalimat, tambahkan `"music_ducks":[{"start":4,"end":5.28,"db":-3}]` pada tingkat episode. Nilai dapat turun hingga −24 dB. Penurunan mulai 120 ms sebelum awal dan pulih selama 250 ms setelah akhir. Pada rentang yang tumpang tindih digunakan penurunan terdalam. Selisih kenyaringan terukur bisa melebihi 12 LU setelah penurunan.

## 2. Validasi dan pratinjau

```bash
python3 "$SKILL/scripts/town.py" prepare episode
python3 "$SKILL/scripts/town.py" preview episode --out preview-v1
```

`prepare` menulis ulang `episode/storyboard.md` dan `episode/prompts.json`. Edit rencana dan ulangi `prepare` setiap kali arahan berubah.
Periksa `prompt`, `prompt_sha256`, `seconds`, `voice_line`, `clip` dan `voice` per blok. Objek `estimate` hanya menyimpan templat parameter estimasi untuk Higgsfield MCP. Nilainya `null` pada pilihan lain. Perintah ini tidak mengirim permintaan produksi.
`preview-v1/preview.mp4` berukuran 540 × 960 dengan waktu kata perkiraan. Pilih `--voice` untuk nama suara lokal atau `--mute` untuk versi senyap.
Jika suara lokal gagal, periksa peringatan. Pratinjau dapat tetap selesai tanpa suara. Opsi `--font` berlaku untuk `preview` dan `render`.

## 3. Siapkan bahan dan ukur audio

- Tempatkan klip produksi di `episode/clips/01.mp4` dan seterusnya sesuai ID. Gunakan gambar vertikal tegak, piksel persegi, tanpa rotasi metadata. Audio klip diabaikan.
- Gunakan `episode/voice/01.wav` per blok. Perender memangkas tepi dan menyesuaikan tempo tiap blok pada rentang 0,70–1,65×. Jika gagal, perbaiki durasi slot atau rekaman.
- Bila rekaman lengkap terlalu panjang, ikuti [panduan tempo per frasa](pace.md).
- Alternatifnya, `episode/voice/narration.wav` mengambil prioritas atas semua WAV per blok. Siapkan rekaman kontinu yang sudah mengikuti timeline, dengan ucapan di tiap blok.
- Dahulukan pilihan musik bersih terakhir dari pengguna. Pertahankan berkas sumber, salin satu instrumental berizin di `episode/music.m4a`. Ekstensi lain yang didukung ialah WAV, MP3, AAC, FLAC, OGG dan Opus. Tanpa berkas ini musik dilewati.
  Perender memotong atau mengulang musik dengan transisi halus, memudarkan tepi dan menargetkan selisih sekitar 12 LU di bawah narasi.

```bash
python3 "$SKILL/scripts/town.py" audio episode --out audio-v1
```

Periksa `audio-v1/audio-report.json` untuk pemangkasan, tempo, durasi, awal dan akhir ucapan. Dengarkan `mix.wav` di folder yang sama.
Trek stereo 48 kHz di `audio/` berisi `voice.wav` serta `music.wav` dan `boom.wav` bila aktif. Jumlah semua trek yang aktif pada volume satu menghasilkan master PCM.

## 4. Selaraskan kata dengan narasi hasil edit

Ukur **`audio-v1/audio/voice.wav`**. Pilih salah satu cara berikut. Hindari unduhan model, unggahan dan biaya untuk tahap ini.

- Bila OpenAI Whisper dan berkas model lokal kompatibel sudah tersedia, setel `MODEL` ke jalur absolut berkas model `.pt`. Periksa dukungan waktu kata dan sesuaikan bahasa.
- Bila tidak tersedia, dengarkan narasi dan tandai batas kata secara manual. Tulis langsung `episode/words.json` dengan format di bawah dan lewati kedua perintah berikut.

```bash
test -f "$MODEL" && whisper audio-v1/audio/voice.wav --model "$MODEL" --language id \
  --word_timestamps True --output_format json --output_dir transkrip-v1 &&
python3 "$SKILL/scripts/town.py" align episode transkrip-v1/voice.json
```

`align` membaca `segments[].words[]` dengan `word`, `start`, `end` dan hanya membuat `words.json` bila belum ada.
Contoh format manual untuk dua kata pertama, dilanjutkan sampai seluruh naskah tercakup.

```json
[{"w":"Di","s":0.02,"e":0.18},{"w":"kota","s":0.20,"e":0.47}]
```

Satu entri per token, waktu mutlak dalam detik, durasi positif, tidak tumpang tindih dan seluruhnya di dalam episode.
Pencocokan menormalkan Unicode NFC, kapitalisasi dan tanda baca di tepi kata. Tanda angka, desimal dan persen dipertahankan. `align` dapat menyatukan potongan seperti `It` dan `’s` bila gabungannya memulihkan ejaan dan jeda tidak melebihi 0,15 detik. Periksa angka, tanda plus, persen dan kata berhubung.
Jika Whisper memecah satu token, gabungkan rentang yang benar setelah mendengarkan. Pertahankan ejaan sumber. Jika ucapan memang salah, perbaiki audio dan ukur ulang.
Caption memakai kata sumber dalam huruf kecil. Setiap kata perlu memiliki bingkai awal yang berbeda. Perender menyesuaikan awal caption dalam batas ±0,15 detik agar setiap kata dapat tampil setidaknya delapan bingkai bila memungkinkan. Data waktu ucapan asli tetap utuh. Jeda kosong hingga enam bingkai diisi agar teks tidak berkedip.

## 5. Render, periksa dan siapkan draf

```bash
python3 "$SKILL/scripts/town.py" render episode --out v1
```

Tambahkan `--sync-cuts` untuk menggeser awal shot di dalam setiap blok ke bingkai kata pemicunya pada `words.json`. Batas blok, posisi grafik dan rekaman suara tetap. Periksa hubungan aksi dan grafik pada hasilnya. Abaikan opsi ini bila potongan sudah ditempatkan secara manual. Salinan rencana hasil edit menyimpan keputusan akhir.

Render mencampur ulang bahan episode. Jika waktu suara berubah, ulangi pengukuran dan penyelarasan sebelum render.
Periksa `v1/final.mp4`, `timeline.json`, `captions.srt`, salinan rencana dan waktu kata, media per shot di `picture/`, serta audio terpisah.
Baca `v1/qa/report.json` dan kerjakan daftar di `v1/qa/checks.md`. Target ekspor H.264, AAC 48 kHz, 1080 × 1920 pada 60 fps tetap, −14 ±1 LUFS dan puncak maksimal −1 dBTP.
Tinjau peringatan layar hitam 0,3 detik, gambar beku 1 detik atau hening 1,2 detik. Status teknis lulus masih memerlukan pemeriksaan gambar dan suara.
Putar penuh dengan dan tanpa suara. Cek pemicu, batas shot, keterbacaan dan selisih awal setiap kata terhadap audio dalam ±0,15 detik. Catat hasil serta batas pemeriksaan.

Untuk revisi, salin direktori episode ke nama baru, pertahankan riwayat pekerjaan dan gunakan tujuan baru untuk seluruh keluaran yang berubah.
Jika perlu menyelaraskan ulang, arsipkan `words.json` lama di salinan kerja sebelum `align`. Hindari mengulang generasi untuk perubahan musik atau teks grafis saja.
Untuk draf yang dapat diedit, ikuti [petunjuk CapCut](capcut.md) dengan `v1/timeline.json` dan adaptor `$SKILL/scripts/capcut.py`. Pertahankan lokasi media setelah membuat draf.


## 6. Ganti musik tanpa mengubah video

Ubah hanya `music.*`, `boom_at` atau `music_ducks` pada salinan episode. Pakai versi keluaran terdahulu yang lolos QA teknis. Contoh berikut menggunakan direktori `v1` dari langkah render di atas.

```bash
python3 "$SKILL/scripts/town.py" render episode --reuse-picture v1 --out v2
```

Gunakan lagi `--sync-cuts` bila versi sebelumnya memakai opsi itu. Perintah ini memeriksa `media-hashes.json`, naskah, rencana, video, suara dan waktu kata. Bila sesuai, video bersih dan gambar bercaption disalin tanpa encoding ulang. Audio dicampur dari sumber dan QA diulang. Gunakan render biasa untuk versi lama tanpa berkas hash, perubahan gambar, suara narator, font, atau waktu kata. Buat draf CapCut baru dari `v2/timeline.json`.
