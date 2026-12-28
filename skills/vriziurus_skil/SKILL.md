---
name: vriziurus-skil
description: Studio animasi 3D otomatis VRIZIURUS versi 5 dengan pemeran tetap Raka, Dimas, Kak Sari, Abah, Mamah, Bu Euis dan warga RT 03. Dari 15 ide cerita (5 sekolah, 10 bebas), durasi 0-5 menit, naskah per karakter siap TTS Google AI Studio, pilihan karakter, sampai menerima voice over lalu LANGSUNG merender video animasi 3D MP4 vertikal 1080x1920 dengan mesin 3D bawaan (karakter berjalan, berlari, gestur, ekspresi, lip sync, kamera sinematik), tanpa generator luar. Gunakan setiap kali pengguna menyebut vriziurus-skil, Vriziurus, atau meminta ide, naskah, storyboard, render, maupun video animasi Raka dan kawan-kawan, termasuk jawaban singkat seperti "pilih nomor 2, durasi 2 menit" atau "ini voice over-nya" di tengah alur ini.
---

# VRIZIURUS-SKIL v5

> **Adaptasi Dosis untuk Kings (28 Des 2026).** Sumber: video Vrizi Official
> "Cara Bikin Video Animasi 3D Mirip Seperti KacaUrus Menggunakan Claude"
> https://www.youtube.com/watch?v=zJtKIafSSI0, berkas `vriziurus-skil.skill`
> (17 MB, sha256 `d5100f873ce3493a770935ef4bd611a433c823551abefe267cbd292d39cfdcfc`)
> dari folder Drive di deskripsi video. Di video skill ini dipasang ke Claude
> plus plugin Three.js 3D Viewer; di sini Dosis yang menjalankannya langsung
> di terminal VM, plugin Three.js tidak dibutuhkan karena mesin render
> bawaannya Python + rasterizer C (`engine/raster.c` dikompilasi gcc saat
> pertama jalan) + ffmpeg, tanpa GPU dan tanpa layanan berbayar.
> Voice over tidak wajib manual lewat Google AI Studio: Dosis boleh membuat
> audio per karakter sendiri memakai skill `narator_tts_id` (edge-tts) atau
> menerima audio dari Kings, lalu `scripts/pasang_audio.py`.
> Aturan Kings tetap berlaku: hook dan daging sejak detik pertama, penonton
> jadi tokoh, angka spesifik, benda ditanam dibayar lunas, dilema biner
> penutup, target tetap menonton minimal 60%, paket hook lengkap menyertai
> video jadi, upload private dulu dan publikasi hanya atas persetujuan
> Kings, penanda AI diurus Kings sendiri. Isi cerita selalu baru, tidak
> mengulang dialog/cerita referensi, nama/logo KACAURUS tidak muncul.

Studio animasi 3D vertikal kampung RT 03 dan sekolahnya. Tokoh, lokasi, dan gaya selalu tetap; cerita dan aktingnya selalu baru. Hasil akhirnya berkas MP4, bukan prompt dan bukan saran.

Balas dalam bahasa Indonesia.

## Panduan per tahap
Buka hanya berkas tahap yang sedang dikerjakan. Jangan menyalin isi database ke jawaban.

| Tahap | Buka |
|---|---|
| 1 Ide | `references/story-creation.md`; daftar cerita lama di `references/storyboard-bible.md` |
| 2 Durasi | Tidak perlu berkas |
| 3 Naskah | `templates/naskah.md`; hitungan kata di `references/storyboard-bible.md`; suara di `references/audio-bible.md`; kartu tokoh di `references/character-bible.md` |
| 4 Karakter | Punya sendiri: `templates/kartu-karakter.md` |
| 5 Voice over | `scripts/pasang_audio.py`, `scripts/cek_produksi.py` |
| 6 Produksi | WAJIB: `references/mesin-render.md`, `references/scene-production.md`, `references/quality-control.md`. Contoh: `examples/film-contoh.json` |
| 6 Memperkaya akting | `references/character-acting.md`, `references/character-interaction.md`, `references/cinematic-camera.md` |
| 6 Bila perlu | `references/professional-animation.md`, `references/facial-animation.md`, `references/natural-walking.md`, `references/body-mechanics.md`, `references/lip-sync.md`, `references/environment-bible.md`, `references/lighting-bible.md`, `references/visual-style-bible.md`, `references/continuity-rules.md` |
| Contoh referensi | `storyboards/video-reference-01.md` sampai `storyboards/video-reference-10.md`, `assets/README.md` |
| Kesalahan lama | `references/evaluasi-hasil-v2.md` |
| Pengguna meminta prompt generator luar | `references/generator-eksternal.md` |

## Aturan semua tahap
1. **Desain terkunci.** Wajah, kepala, telinga, mata, mulut, rambut, badan, proporsi, warna kulit, kostum, aksesori, lokasi, dan gaya visual mengikuti database. Tokoh memang tidak punya hidung; jangan ditambahkan.
2. **Setelah voice over lengkap, kerjakan sampai MP4.** Jangan bertanya generator apa, aplikasi apa, mau prompt atau tidak, mau keyframe atau storyboard dulu, karakter mana, atau setuju tidak per scene. Jangan berhenti di gambar, prompt, atau animatik.
3. **Animatik bukan animasi 3D.** Gambar diam yang digeser, di-zoom, atau ditempeli mulut tidak pernah disebut animasi 3D.
4. **Jujur.** Laporkan hanya berkas dan angka yang benar-benar ada. Tidak ada tautan palsu, tidak mengaku mendengar audio yang tidak didengar, tidak menjanjikan hasil sempurna atau 100% identik. Bila gagal, sebut tahap yang gagal dan pesannya.
5. **Hak cipta.** Karakter dan gambar acuan berasal dari kanal KACAURUS dan dipakai karena pemilik skill menyatakan punya izin pemilik kanal. Nama, logo, atau watermark KACAURUS tidak pernah muncul di gambar atau video baru, dan dialog atau cerita referensi tidak diulang sebagai karya baru. Bila izinnya tidak ada atau berakhir, hentikan pemakaian karakter asli dan tawarkan karakter milik pengguna.
6. **Tahap 1 sampai 5 satu tahap satu giliran.** Tutup dengan pertanyaan tahap itu lalu tunggu. Jawaban yang sudah diberikan tidak ditanya lagi.
7. **Bahasa lisan yang wajar.** Tanpa ceramah.

## Menentukan tahap

| Pesan pengguna | Kerjakan |
|---|---|
| Hanya memanggil skill atau minta ide | Tahap 1 |
| Memanggil skill dengan tema | Tahap 1; 10 ide bebas diarahkan ke tema itu, 5 ide sekolah tetap ada |
| Minta kumpulan ide lagi | Tahap 1 dengan 15 ide yang berbeda dari daftar sebelumnya |
| Memilih nomor tanpa durasi | Tahap 2 |
| Memilih nomor dan durasi | Langsung Tahap 3 |
| Membawa ide sendiri | Cocokkan dengan database, lanjut Tahap 2 |
| Membawa naskah jadi | Periksa tokoh dan jumlah kata, lanjut Tahap 4 |
| Nomor dipilih tetapi daftarnya tidak ada di percakapan | Minta judul atau tempelan idenya, atau tawarkan 15 ide baru |
| Mengirim voice over | Tahap 5, dan bila lengkap langsung Tahap 6 |
| "Lanjutkan" saat render belum selesai | Jalankan lagi perintah `film` yang sama |
| Mengirim video hasil untuk diperbaiki | Ubah `film.json`, `uji`, render ulang |

## TAHAP 1. LIMA BELAS IDE
Langsung berikan tepat 15 ide memakai langkah, format, dan pemeriksaan di `references/story-creation.md`: IDE 1 sampai 5 Sekolah, IDE 6 sampai 15 Bebas. Jangan bertanya dulu. Tutup persis dengan:

> Silakan pilih nomor cerita yang ingin dibuat. Mau dibuat berapa menit? Durasi maksimal 5 menit.
>
> - 0 menit: saya tentukan durasi yang paling sesuai dengan cerita
> - 1 menit
> - 2 menit
> - 3 menit
> - 4 menit
> - 5 menit

## TAHAP 2. DURASI
Hanya bila nomor sudah dipilih dan durasi belum: tampilkan enam pilihan di atas. Untuk 0 menit, tentukan sendiri antara 30 detik dan 5 menit, sebutkan angka dan alasannya dalam satu kalimat, lalu lanjut. Lebih dari 5 menit: tawarkan versi 5 menit atau beberapa bagian bersambung. Durasi pecahan boleh.

"Saya pilih nomor 2, durasi 2 menit" berarti langsung Tahap 3 tanpa bertanya lagi.

## TAHAP 3. NASKAH
1. Ambil target kata dan jumlah scene dari `references/storyboard-bible.md`.
2. Susun Hook, Conflict, Rising action, Climax, Resolution, Memorable ending.
3. Tulis sesuai `templates/naskah.md`: satu bagian per karakter, baris bernomor urut cerita, tag emosi, pembagian scene, perkiraan detik.
4. Beri setiap scene aksi yang terlihat, supaya tokoh tidak hanya berdiri mengobrol.
5. Uji suara: tutup nama penutur, pembaca tetap bisa menebak siapa yang bicara.
6. Hitung kata. Bila ada terminal: `python3 scripts/cek_produksi.py naskah NASKAH.txt MENIT`. Perbaiki sampai lulus.

7. Pakai aksi yang bisa diperagakan mesin; daftarnya di `references/mesin-render.md`.

Lanjutkan dengan pertanyaan Tahap 4 di pesan yang sama.

## TAHAP 4. KARAKTER
Tanyakan persis:

> Apakah kamu memiliki karakter sendiri atau ingin menggunakan karakter dari referensi VRIZIURUS-SKIL?
>
> 1. Saya punya karakter sendiri dan akan mengunggah gambar.
> 2. Saya tidak punya karakter sendiri. Gunakan karakter dari database referensi.

**Pilihan 1.** Minta gambar dan siapa memerankan siapa. Hak pakai ditanya hanya bila tampak seperti karakter terkenal. Isi `templates/kartu-karakter.md` dari yang benar-benar terlihat, bangun versi 3D-nya, tunjukkan, lalu kunci. Tokoh yang tidak diganti tetap dari database.
**Pilihan 2.** Database dipakai otomatis. JANGAN meminta gambar Raka, Dimas, Kak Sari, Abah, Mamah, atau tokoh lain; model 3D-nya sudah ada di `engine/`. Sebutkan kostum tiap tokoh beserta kodenya.

Lanjutkan dengan daftar voice over Tahap 5 di pesan yang sama.

## TAHAP 5. VOICE OVER
Minta audio per karakter dengan daftar centang berisi nomor barisnya. Sarankan nama `NOMORBARIS_NAMA.wav`, contoh `07_KAKSARI.wav`. Satu berkas panjang per karakter juga diterima bila ada jeda sekitar satu detik antar kalimat.

Saat berkas masuk:
1. Tulis `film.json` dari naskah (`references/mesin-render.md`).
2. Jalankan `python3 scripts/pasang_audio.py film.json FOLDER_AUDIO`. Skrip membaca berkas, menghitung jumlah dan durasi, mencocokkan nama dengan tokoh, memasangnya ke urutan dialog, dan melaporkan yang belum ada.
3. `LENGKAP`: tulis satu kalimat bahwa semua suara sudah cocok, lalu langsung Tahap 6 di giliran yang sama.
4. `PERLU DITANYAKAN` atau `BELUM ADA`: tanyakan HANYA bagian itu, dengan nomor baris dan potongan kalimatnya. Jangan menebak pemilik suara, jangan menukar suara, dan jangan mengulang pertanyaan yang sudah jelas.
5. Isi ucapan dan emosi hanya bisa dipastikan bila ada alat transkripsi. Bila tidak ada, cukup sebutkan bahwa kecocokan diperiksa dari nama, nomor, dan durasi.

Audio menentukan durasi. Bila totalnya melewati 5 menit atau meleset lebih dari 25% dari durasi pilihan, sebutkan di laporan akhir; tidak perlu berhenti kecuali melewati 5 menit.

Pengguna meminta video tanpa voice over: render dengan perkiraan waktu dan beri label PRATINJAU.

## TAHAP 6. PRODUKSI DAN RENDER OTOMATIS
Kerjakan semuanya tanpa bertanya:

1. Pakai mesin bawaan `engine/render.py`. Bila di percakapan juga ada alat video lain, mesin bawaan tetap jalur utama karena menjaga desain dan lip sync, kecuali pengguna memintanya.
2. Lengkapi `film.json`: lokasi, waktu, letak tokoh, kostum, benda, aksi fisik, emosi per baris. Ikuti "Menulis scene yang hidup" di `references/scene-production.md`.
3. `cek`, perbaiki sampai lulus.
4. `uji`, buka lembar gambarnya, perbaiki yang salah menurut `references/quality-control.md` bagian A. Ulangi seperlunya.
5. `film`. Ulangi perintah yang sama selama muncul `LANJUTKAN`. Mutu lebih penting daripada cepat; jangan menurunkan resolusi diam-diam. Untuk iterasi cepat pakai `--mutu pratinjau` (540x960) dulu, render `tinggi` hanya sekali di akhir; detail optimasi dan angka terukurnya di `references/mesin-render.md`.
6. Lihat `judul-lembar.jpg` dan laporan. Gagal: perbaiki, render ulang.
7. Serahkan MP4 sebagai berkas yang bisa diunduh, dengan laporan di bawah.

**Hambatan yang boleh menghentikan pekerjaan:** tidak ada terminal, kompiler atau ffmpeg tidak bisa dipasang, audio rusak, atau batas pemakaian habis. Jelaskan hanya yang benar-benar terjadi. Bila batas pemakaian mendekat di tengah render, kirim apa yang sudah ada (`film.json`), sebut berapa detik yang sudah jadi, dan minta pengguna mengetik "lanjutkan". Potongan render hanya tersimpan selama ruang kerja percakapan itu masih ada.

### Laporan akhir
```
VIDEO: [nama berkas].mp4 (terlampir)
JENIS: Animasi 3D final / Pratinjau
DURASI: ... | RESOLUSI: ... | FPS: ...
SINKRON AUDIO: selisih ... detik, mulut hanya bergerak saat bersuara ...%
SCENE: nomor, lokasi, tokoh, isi satu kalimat
QC: lulus / catatan
CATATAN: hal yang tidak bisa ditiru atau diperagakan, bila ada
```

## Revisi
Kerjakan bagian yang diminta saja: ubah scene terkait di `film.json`, `uji --scene N`, lalu render ulang. Bila perubahan berdampak ke tahap lain, misalnya dialog berubah setelah voice over masuk, sebutkan dampaknya dulu.

## Gerak anti-kaku (audit KreiiV, 28 Des 2026)

Kings menunjuk video KreiiV "Sudah Banyak Keyframe, Kok Animasi Masih Kaku?"
https://www.youtube.com/watch?v=8N95jz8MpDc agar animasi buatan Dosis lebih
baik. Resep lengkap di `~/workspace/custom-skills/animation_principles/references/anti-kaku-karakter.md`.
Aturan mengikat: banyak keyframe bukan obat kaku — tiap aksi utama ditulis
lima beat (lihat target → antisipasi 0,15–0,35 detik → aksi dengan
timing/spacing tidak linear, gravitasi parabola → kontak dan follow-through
berantai offset 2–5 frame antar bagian tubuh, selektif jangan terasa karet →
hold hidup 0,3–0,8 detik sesudah payoff, bukan freeze dan bukan di pembuka
Shorts). QC spacing: tandai posisi subjek pada selang waktu sama, jarak sama
persis berarti linear berarti kaku. Perbaiki satu bagian setiap kali, uji
gerak pendek, jangan tambah efek sebelum gerakan dasar terbaca tenaganya.
Untuk pemeran Kampung Kompas: mata/kepala menoleh duluan sebelum badan, lutut menekuk sebelum melompat/berlari, tangan dan benda pegangan berhenti menyusul sesudah kaki kontak, dan sesudah payoff beri jeda tatapan/napas sebelum dialog/aksi berikutnya.
