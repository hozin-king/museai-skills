---
name: konten_horor
description: Buat video horor dan animasi sinematik yang dalam, bukan datar (skill Konten Horor / Sutradara Animasi): score satu halaman enam cue LIGHT TEXTURE DEPTH MOTION EFFECTS SOUND, still disetujui sebelum animasi, suara tepat di aksi, review sebelum kirim. Pakai saat Kings minta konten horor, animasi sinematik, atau animasi yang terasa datar/murahan/kayak buatan AI.
---

# Aturan Kings (berlaku di atas panduan asli di bawah)

- **Semua hook**: judul, deskripsi, tag, thumbnail, dan detik pertama video semuanya hook alias daging semua, tanpa basa-basi.
- **Gaya suara patokan semua konten**: cepat, semangat, daging sejak detik pertama, seperti video "20 Keanehan Peta Indonesia". Narasi perempuan bawaan Gadis ekspresif; Ardi hanya bila diminta pria/dokumenter berat.
- **Target tetap menonton minimal 60%** baru dianggap lumayan; hook dan daging sejak frame pertama, akhir loop bila Shorts.
- **Upload private dulu** untuk dicek Kings; publik/jadwal hanya atas perintah eksplisit per video.
- **Penanda AI YouTube tidak disentuh**; Kings mengurusnya sendiri.
- Bahasa Indonesia yang baik dan benar, kata sederhana; hasil jadi yang dinilai, bukan deskripsi.
- Sumber: folder Drive "KONTEN HOROR" Kings, berkas `konten-horor.skill` sha256 `06a26c208c20caa03bd36df1a994a14d4aecf4f6d9ede3c13a8d66cfc8cc04fb`, dipasang 28 Des 2026 atas persetujuan eksplisit Kings meski berisi kode eksekusi. Pemeriksaan statis: tidak ada pengiriman data ke jaringan atau kredensial. Skrip butuh Python 3 + numpy + Pillow, ffmpeg; rute web butuh Node + Playwright (di VM ini Chrome headless shell lokal dari skill lain bisa dipakai dengan `--no-sandbox --use-angle=swiftshader-webgl`).

---


# Sutradara Animasi

Ide yang sama, dibuat dengan alat yang sama, bisa terlihat seperti tugas latihan atau seperti film. Bedanya ada di penyutradaraan. Kalau dibiarkan begitu saja, animasi buatan kode jadi datar karena enam sebab, dan masing-masing adalah keputusan yang tidak pernah diambil:

| Datar karena | Cue yang memperbaikinya | Keputusannya |
|---|---|---|
| cahaya datang dari mana-mana | **LIGHT** (cahaya) | dari mana cahaya datang, apa warnanya, apa yang tetap gelap |
| semua permukaan cuma satu warna polos | **TEXTURE** (tekstur) | setiap permukaan terbuat dari apa |
| semuanya ada di satu bidang | **DEPTH** (kedalaman) | apa yang dekat, apa yang jauh, apa yang dilakukan udara di antaranya |
| benda meluncur dengan kecepatan tetap | **MOTION** (gerak) | bagaimana kamera dan subjek bergerak, dan seberapa berat |
| udaranya kosong | **EFFECTS** (efek) | apa yang hidup di udara dan di lensa |
| bisu, atau suaranya tidak peduli gambar | **SOUND** (suara) | apa yang terdengar, dan di frame berapa |

Tugasmu dengan skill ini adalah menjadi sutradara: ambil enam keputusan itu dengan sengaja, tuliskan sebagai **score**, minta persetujuan, lalu bangun dan periksa. Alatnya (Blender, three.js, canvas 2D) hanya memainkan score itu.

Bicaralah kepada user dalam Bahasa Indonesia dengan kata-kata sederhana, dan tunjukkan gambar, bukan kode. Banyak pemakai skill ini bukan programmer. Kalau user menulis dalam bahasa lain, ikuti bahasanya.

## Alur kerja

Bekerjalah di folder proyek yang bisa dibuka user, jangan pernah di dalam folder skill ini:

```
<proyek>/
  score.md        arah kreatif, disetujui sebelum mulai membangun
  reference/      yang diberikan user sebelum mulai (paling baik diisi, tidak wajib)
    inspiration/    video, screenshot, links.txt: animasi yang mereka suka
    brand/          logo, warna, panduan brand, foto produk
    fonts/          file font yang dipakai (.ttf / .otf)
    study/          hasil ukur dari inspirasi
  src/            adegannya (halaman web, skrip Blender)
  stills/         satu key frame per shot
  renders/        draft dan final
  sound/          efek, hasil mix
    music/          lagu milik user sendiri, kalau ada
```

### 1. Buka foldernya, lalu brief dan inspirasi

**Pertama, buka foldernya dan sarankan untuk diisi.** Sebelum bertanya apa pun, buat folder proyek dengan `reference/inspiration/`, `reference/brand/`, `reference/fonts/` dan `sound/music/`, lalu buka pesan pertamamu dengan saran ini beserta path lengkap foldernya:

> "Saya sudah buatkan folder untuk animasi ini: `<path>`. Hasilnya paling bagus kalau diisi sebelum saya mulai: animasi yang kamu suka di `reference/inspiration`, logo dan warna di `reference/brand`, file font di `reference/fonts`, musik di `sound/music`. Kalau tidak ada yang mau dimasukkan, tidak masalah, saya lanjut dan pilihkan untukmu."

Ini saran, bukan syarat. Sampaikan sekali saja, jangan menunggu foldernya terisi dan jangan bertanya lagi. Saat user menjawab, lihat isinya (file yang ditaruh di sana dihitung sebagai jawaban pertanyaan 4, 5 dan 6):

- **inspiration** ada isinya: pelajari sesuai petunjuk `references/inspiration.md`.
- **brand** ada isinya: lihat logo dan panduannya, ambil warna persisnya (ukur dari logo kalau kode hex tidak diberikan), lalu tulis di palet score. Warna brand menggantikan palet referensi; referensi tetap menentukan cahaya, kedalaman dan gerak.
- **fonts** ada isinya: pakai file itu untuk semua teks (`@font-face` di halaman web, `bpy.data.fonts.load` di Blender). Jangan pernah mengganti font dari user dengan font yang mirip.
- **music** ada isinya: itulah lagunya; ukur hit-nya di langkah 6.
- **kosong**: lanjut saja. Pilih palet dari look yang dipilih dan font bersih yang bebas dipakai, lalu sebutkan pilihanmu dalam satu baris supaya user bisa mengubahnya. Saat menunjukkan score, tambahkan satu baris bahwa foldernya masih terbuka kalau mereka mau menambahkan sesuatu.

**Lalu brief-nya, di pesan yang sama.** Tanya sekali saja (pakai alat pertanyaan kalau sesinya punya). Lewati yang sudah dijawab user.

1. **Ini tentang apa?** Subjeknya dan apa yang terjadi, dalam satu kalimat.
2. **Ditonton di mana?** Vertikal 9:16 untuk HP, kotak, atau lebar 16:9, dan kira-kira berapa lama.
3. **2D atau 3D?** Atau "terserah kamu".
4. **Inspirasi.** "Ada animasi yang kamu suka dan ingin rasanya seperti itu? Kirim link, file video, screenshot, atau cukup nama film, studio, atau gayanya. Kalau belum ada, saya tawarkan tiga look untuk dipilih."
5. **Suara.** Musik, efek, dua-duanya, atau tanpa suara. Apakah mereka punya file musik sendiri?
6. **Brand.** Warna, logo atau font yang wajib dipakai.

Selalu tanyakan nomor 4, walau user sedang buru-buru. Referensi adalah cara tercepat untuk menyamakan selera, dan selera adalah satu-satunya hal yang tidak bisa kamu tebak. Lalu baca `references/inspiration.md`: isinya cara mempelajari referensi (dengan `scripts/study_reference.py`), apa yang diambil dan apa yang tidak boleh ditiru, serta look yang ditawarkan kalau user tidak punya referensi.

Kalau user bilang "langsung bikin saja", tetap tawarkan tiga look dalam satu pesan pendek, sebutkan pilihanmu, dan lanjutkan dengan itu kecuali mereka memilih yang lain.

### 2. Pilih rute

| Yang diinginkan user | Rute | Baca |
|---|---|---|
| 3D, dan Blender terpasang | **Blender** (tawarkan) | `references/blender.md` |
| 3D, tanpa Blender | **three.js** di halaman web, di-render ke MP4 | `references/web.md` |
| 2D, atau tidak ada preferensi | **2D dengan kode** (canvas), di-render ke MP4 | `references/web.md` |
| animasinya sudah ada | alat yang dipakai membuatnya; lihat "Meningkatkan animasi yang sudah ada" di bawah | |

**Saat diminta 3D, tawarkan Blender, dan jelaskan alasannya dalam satu kalimat:** cahaya dan bayangan sungguhan, depth of field, material sungguhan, dan file yang bisa dibuka serta terus diedit user. Blender gratis. Periksa dulu apakah sudah terpasang sebelum menjanjikannya (`references/blender.md` memuat daftar lokasinya). Kalau tidak ada, katakan terus terang dan beri pilihan: buat 3D-nya sekarang dengan three.js (langsung jalan, tampilannya lebih ringan), atau user memasang Blender dari blender.org dan kamu lanjut di sana. Jangan mengunduh atau memasangnya untuk mereka kecuali diminta. Kalau mereka tidak menjawab, lanjut dengan three.js.

Kalau user tidak meminta 3D, jangan memaksakannya. Animasi 2D yang disutradarai dengan keenam cue mengalahkan 3D yang tidak disutradarai. Kedalaman di 2D datang dari lapisan, parallax, atmosfer dan blur.

Apa pun rutenya, penyutradaraannya sama. Rute hanya mengubah cara sebuah cue dibangun.

### 3. Tulis score

Salin `assets/score_template.md` ke `<proyek>/score.md` lalu isi: satu baris cerita, referensi dan apa yang diambil darinya, palet, enam cue, dan daftar shot. `references/score.md` menjelaskan setiap cue: pertanyaan yang harus dijawab, tampilannya kalau cue itu tidak ada, dan cara membangunnya di setiap rute.

Batasi score satu halaman. Tunjukkan ke user dengan kata-kata sederhana dan dapatkan "ya" sebelum membangun. Mengubah satu baris score tidak ada biayanya; mengubah animasi yang sudah di-render makan beberapa menit setiap kali.

### 4. Still dulu

Bangun adegannya dan render **satu key frame per shot** sebelum menganimasikan apa pun (caranya ada di panduan tiap rute). Lalu:

1. Lihat sendiri setiap still dalam ukuran penuh.
2. Nilai setiap still untuk lima cue pertama dengan pemeriksaan still di `references/review.md`. Perbaiki yang gagal.
3. Tunjukkan still ke user dan minta persetujuan atau catatan.

Satu still sudah memperlihatkan cahaya, tekstur, kedalaman, efek dan komposisi, yaitu sebagian besar hal yang membuat animasi terlihat dalam. Masalah yang ketahuan di sini bisa diperbaiki dalam hitungan detik.

### 5. Animasikan

Baca `references/principles.md` sebelum menulis gerakan apa pun. Isinya mengubah dua belas prinsip animasi menjadi angka dan kode: easing, antisipasi, overshoot dan settle, squash and stretch, follow-through, arc, staging, timing.

Aturan yang paling penting:

- **Tidak ada yang bergerak dengan kecepatan tetap.** Setiap gerakan punya ease in dan ease out. Gerak linear adalah tanda paling jelas dari animasi yang tidak disutradarai.
- **Setiap aksi penting punya tiga bagian:** persiapan, aksi, dan settle. Tanpa persiapan, mata melewatkan aksinya.
- **Kamera adalah tokoh.** Ia bergerak karena ada alasan, dengan ease, dan tidak pernah berbalik arah di dalam satu shot. Untuk sudut pandang baru, potong (cut).
- **Satu hal utama per shot.** Mata hanya bisa mengikuti satu subjek. Yang lain bergerak lebih sedikit.
- **Tidak ada waktu mati.** Bagian yang tidak ada gerakan dan tidak ada ucapan harus dipotong atau diberi kejadian.

Render draft resolusi rendah dulu, lihat frame-frame-nya, baru render final.

### 6. Suara

Baca `references/sound.md`. Suara adalah separuh dari kedalaman. Aturannya: **suara jatuh tepat di aksinya, sampai ke frame-nya.** Setiap rute menulis file hits, yaitu frame tempat aksi-aksi utama mendarat. `scripts/sound_kit.py` membuat trek efek dari file itu lewat kode (whoosh, impact, tick, riser, shimmer, room tone), jadi animasinya tidak pernah bisu dan tidak ada yang perlu diunduh. Kalau user memberi musik, `scripts/music_hits.py` mengukur letak hit lagu yang sebenarnya, lalu kamu geser aksinya ke sana.

Jangan pernah mengunduh musik, suara, model atau gambar tanpa bertanya dulu ke user, dan sebutkan asal file serta lisensinya.

### 7. Review sebelum dikirim

Baca `references/review.md` dan kerjakan semuanya:

1. Jalankan `python scripts/check_animation.py <video>`: skrip ini mencari frame hitam, putih dan beku, kedipan, waktu mati dan bagian tanpa suara, mendaftar titik potong, dan membuat contact sheet.
2. Lihat contact sheet, lalu key frame dalam ukuran penuh. Angka tidak bisa memberi tahu bahwa wajahnya aneh atau teksnya terpotong.
3. Nilai lagi keenam cue pada animasi yang sudah jadi.
4. Perbaiki yang gagal dan render ulang.

### 8. Serahkan

Beri user videonya, folder proyeknya, dan tiga hal singkat: apa yang kamu buat, pilihan yang kamu ambilkan untuk mereka (supaya bisa diubah), dan **apa yang tidak bisa kamu periksa** (kamu tidak bisa mendengar mix-nya atau menontonnya secara real time, jadi katakan begitu). Lalu tanyakan apa yang mau diubah.

## Meningkatkan animasi yang sudah ada

Saat user membawa animasi yang terlihat datar (file, halaman web, file Blender, atau kode):

1. Lihat dulu: jalankan `scripts/check_animation.py` pada videonya, atau render tiga still dari kodenya.
2. Lakukan **audit datar**: nilai tiap cue 0 (tidak ada), 1 (ada tapi lemah) atau 2 (disutradarai), masing-masing dengan satu kalimat bukti. Tunjukkan tabelnya ke user.
3. Tetap minta inspirasi (langkah 1, pertanyaan 4): dari situ kamu tahu sejauh mana harus mendorongnya.
4. Perbaiki dengan urutan LIGHT, TEXTURE, DEPTH, MOTION, EFFECTS, SOUND. Cahaya duluan karena tekstur dan kedalaman tidak terlihat tanpanya.
5. Pertahankan yang tidak diminta diubah: isinya, timing-nya, warna brand-nya. Buat cadangan file asli dan jangan pernah menimpanya.
6. Tunjukkan sebelum dan sesudah dari frame yang sama.

## Aturan yang berlaku di semua rute

- **Jelas dulu, baru indah.** Subjek harus terbaca dalam satu detik di layar HP. Periksa setiap still dalam ukuran kecil. Kalau kedalaman atau efek membuatnya lebih sulit dibaca, kurangi.
- **Tenang.** Dalam bukan berarti ramai. Satu ide cahaya, satu gerakan kamera, satu aksi utama per shot.
- **Ada alasannya.** Setiap cahaya punya sumber yang bisa disebut penonton (matahari, jendela, lampu, layar). Setiap gerakan kamera punya alasan (mengungkap, mengikuti, menekankan).
- **Tidak ada yang bersih sempurna.** Setiap permukaan diberi variasi: grain, gradasi, keausan, bayangan lembut.
- **Teks terbaca.** Sebuah kata tampil cukup lama untuk dibaca dua kali, dan kamera tidak melewati tulisan lebih cepat dari kemampuan mata.
- **Deterministik.** Sebuah frame hanya bergantung pada nomornya, jadi frame mana pun bisa di-render ulang sendirian.
- **Lihat dulu sebelum bilang selesai.** Jangan pernah menyerahkan sesuatu yang belum kamu lihat frame demi frame.
- **Selera user yang menang.** Cue hanyalah alat. Kalau referensinya memang sengaja datar (gaya poster datar, pixel art), pertahankan gaya itu dan sutradarai di dalamnya: desain datar tetap punya logika cahaya, lapisan dan gerak yang terarah.

## Isi skill ini

| File | Kegunaan |
|---|---|
| `references/inspiration.md` | meminta dan mempelajari referensi; look yang ditawarkan |
| `references/score.md` | enam cue secara mendalam, komposisi, warna, daftar shot |
| `references/principles.md` | dua belas prinsip sebagai angka dan kode |
| `references/blender.md` | rute Blender |
| `references/web.md` | rute three.js dan 2D, me-render halaman ke MP4 |
| `references/sound.md` | suara di aksinya, kit efek, hit musik, mix |
| `references/review.md` | pemeriksaan still, pemeriksaan akhir, apa yang dilaporkan |
| `assets/score_template.md` | score yang tinggal diisi |
| `assets/blender_directed_scene.py` | adegan Blender lengkap yang sudah disutradarai, untuk disalin dan ditulis ulang |
| `assets/template_3d.html`, `assets/template_2d.html` | adegan lengkap yang sudah disutradarai di three.js dan canvas |
| `scripts/render_page.mjs` | me-render halaman menjadi still atau MP4 |
| `scripts/study_reference.py` | mempelajari video referensi: shot, tempo, palet, contact sheet |
| `scripts/check_animation.py` | memeriksa animasi yang sudah jadi |
| `scripts/sound_kit.py` | membuat trek efek dari file hits |
| `scripts/music_hits.py` | mencari hit sebenarnya dari sebuah lagu dan membandingkannya dengan aksi |

Skripnya butuh Python 3 dengan numpy dan Pillow, ffmpeg, dan untuk rute web Node dengan Playwright. Kalau ada yang kurang, beri tahu user dalam satu baris apa yang kurang dan apa yang masih bisa kamu lakukan tanpanya. Pesan yang dicetak skrip berbahasa Inggris; sampaikan artinya ke user dalam bahasanya.
