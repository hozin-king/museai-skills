---
name: yt_effect_maker
description: "Buat efek Shorts YouTube sendiri dengan Effect Maker (effects.youtube.com) untuk Hozin Wate Kings, dari playlist resmi Effect Maker Tutorials (21 video): dasar editor, Make with AI, templat kuis/randomizer/slider/timeline/transformasi AI, visual scripting node-variabel-animasi, gaming skor dan tangkap benda, drawing, makeup dan face paint, 3D safari, lalu uji di HP dan submit peninjauan. Pakai saat Kings minta efek Shorts, filter wajah, kuis angguk kepala, randomizer tempat, gim mini di kamera, atau menyebut Effect Maker."
---

# YouTube Effect Maker — Hozin Wate

Skill ini dibuat 29 Des 2026 atas perintah Kings memahami playlist resmi
YouTube Creators "Effect Maker Tutorials"
(https://www.youtube.com/playlist?list=PLpjK416fmKwQPeJLVxfiWPDpDIZaDn6Du)
dan menjadikannya skill. Ke-21 videonya ditranskrip pakai tool sendiri
(`~/workspace/tools/transkrip/transkrip.py`), total 46.215 kata. Hasil
transkrip tersebar di `~/workspace/tools/transkrip/hasil/` dan
`hasil/effect-maker/` (tiga video terakhir). Isi skill ini ringkasan dengan
kata sendiri yang disesuaikan ke Hozin Wate, bukan salinan transkrip.
Daftar video dan pemetaannya ada di `references/playlist-effect-maker.md`.

## 1. Effect Maker itu apa, dan gunanya untuk Kings

Effect Maker adalah editor desktop YouTube di **effects.youtube.com** untuk
membuat efek/filter Shorts sendiri lalu menerbitkannya supaya kreator lain
bisa memakainya dari ikon efek di kamera Shorts. Efeknya bisa sederhana
(filter warna, stiker wajah, ganti latar) sampai interaktif (kuis, gim mini,
randomizer, transformasi AI).

Nilai untuk Hozin Wate, urut dari yang paling masuk akal:

1. **Efek kuis/randomizer geografi yang dipakai penonton** — misalnya
   "Kamu jadi gunung apa?", "Tempat anehmu hari ini", kuis angguk kepala
   kiri/kanan. Penonton yang memakai efek itu membuat Shorts sendiri, dan
   efeknya menempel nama channel kita. Ini corong penonton baru tanpa Kings
   tampil wajah: yang tampil wajah penontonnya sendiri.
2. **Bahan Shorts interaktif di channel sendiri** — hasil efek direkam jadi
   Shorts hook ("hasilku Puncak Jaya, hasilmu apa?") yang memancing komentar
   dan tonton ulang, menyambung gerbang `shorts_berhenti_scroll`.
3. **Aset brand yang dipakai ulang** — bingkai navy `#0B0F19` + neon
   `#00F5A0`, pin peta, chip fakta. Sekali buat, dipakai berkali-kali,
   sesuai aturan aset Kings dipakai ulang, kontennya yang tidak didaur ulang.

Batasan jujur: efek yang diterbitkan **publik untuk semua orang** dan harus
lulus peninjauan YouTube (beberapa hari kerja). Submit/publik efek hanya atas
persetujuan Kings untuk efek itu. Penanda AI tetap diurus Kings sendiri.
Login Effect Maker memakai akun Google Kings lewat jalur aman; jangan pernah
meminta atau menyimpan kata sandinya.

## 2. Peta editor (video dasar)

- Mulai: effects.youtube.com dari komputer → tombol **+** di "Start a
  project", atau pilih **templat** dari galeri (jalan tercepat, lihat §4).
- Bilah atas: nama proyek (klik untuk ganti), undo/redo, status simpan
  otomatis, **effect performance** (ukuran berkas + pemakaian memori — jaga
  tetap ringan), ganti layout dengan/tanpa panel visual scripting,
  **preview on device** (kode QR dipindai HP), dan **Submit**.
- Alat transform: move, rotate, scale; saklar tampilan 2D/3D.
- Panel kiri: **Objects** (benda di adegan, urutannya bisa digeser, bisa
  disembunyikan) dan **Assets** (berkas yang diunggah; satu aset bisa dipakai
  banyak objek, dan visual scripting bisa mengganti aset yang dipakai objek).
- Panel kanan: **Properties** objek terpilih (posisi, skala, rotasi, blend
  mode, dan seterusnya).
- Bawah: pratinjau (play, pause, reset, view camera pakai kamera sendiri,
  view video ganti model pratinjau) dan panel visual scripting.
- Elemen yang bisa ditambah dari sidebar:
  - **Color filter** — buat di editor atau unggah berkas LUT.
  - **Image / image sequence** — gambar diam, GIF, atau rangkaian gambar
    jadi animasi.
  - **Face effects** — *face paint* (gambar dipetakan ke wajah; unduh face
    reference supaya pas), *face accessories* (gambar/model 3D menempel dan
    ikut gerak kepala), *stretch* (geser titik untuk mengubah proporsi wajah).
  - **Camera & segmentation** — *body segmentation* memotong orang dari latar
    (bisa diganti latar unggahan), *camera feed* untuk picture-in-picture
    atau blur.
  - **Text** — teks di efek, diatur di properties.
  - **3D** — model 3D + lampu untuk highlight, pantulan, bayangan.
- Contoh dasar di playlist (efek alien): filter warna hijau → face paint
  kotak hijau blend mode multiply → stretch wajah → antena face accessory
  latar transparan → body segmentation + latar planet. Polanya selalu sama:
  **lapisan-lapisan sederhana ditumpuk**, bukan satu alat ajaib.

## 3. Make with AI (jalan tercepat untuk draf pertama)

Fitur chat di Effect Maker: jelaskan efeknya dengan kata-kata, AI yang
membangunnya. Bisa membuat topi/kacamata wajah, potong latar, filter warna,
partikel confetti, randomizer, sampai gim mini sederhana. Ada saran prompt
siap pakai; ubah prompt saran itu jadi versi sendiri sebelum dikirim.

Tiga tips prompt resmi:

1. **Sebut yang terlihat dan di mana** — "topi pesta emas di kepalaku,
   kembang api di latar".
2. **Kalau bisa dimainkan, sebut aksinya dan akibatnya** — "saat aku
   mengangguk, kacamata pesta jatuh ke wajahku".
3. **Sesudah jadi, ubah satu hal tiap kali** — kalau rusak, ketahuan
   penyebabnya.

Sesudah efek jadi: uji di HP dulu, lalu pilih **export to editor** (jadi
proyek penuh yang bisa diutak-atik manual) atau **submit** langsung.
Untuk Hozin Wate: Make with AI untuk draf kasar, lalu export ke editor untuk
dirapikan brand-nya (warna, teks Indonesia, aset sendiri) supaya tidak
terasa templat generik.

## 4. Templat resmi dan cara mengkustomnya

Hampir semua tutorial playlist memakai pola yang sama: **pilih templat →
ganti aset, teks, ikon, dan prompt jadi tema sendiri → uji → submit**.
Yang diganti harus cukup banyak sampai efeknya terasa milik kita, bukan
templat yang hanya ganti judul.

| Templat | Cara kerja | Contoh tutorial | Ide Hozin Wate |
|---|---|---|---|
| Makeup switcher | Tombol + slider ganti tampilan makeup seketika | Makeup 101 | Ganti "kulit peta": satelit, kontur, neon |
| Glossy makeup (3D PBR) | Material fisik bereaksi cahaya, warna bergeser saat kepala miring; aset wajah 3D dari face reference, diolah di Blender | Makeup 102 | Topeng gunung berapi menyala mengikuti cahaya |
| Fairy look / face paint | Ketuk tombol ganti face paint; tombol sembunyi saat merekam | Face Paint | Coretan peta provinsi di wajah, ganti-ganti |
| Future reveal (randomizer kategori) | Berputar melewati pilihan beberapa kategori, berhenti di ramalan | Randomized Prediction | "Liburan anehmu": tempat + kegiatan + tantangan |
| Old soul vs new gen (slider) | Geser pilihan favorit di 5 baris dua pilihan | Slider | "Pilih kubumu": gunung vs pantai, kota vs desa, dst |
| AI randomizer | Berputar, berhenti acak, AI membuat potret dari selfie sesuai hasil | AI Randomizer (spirit animal) | "Kamu jadi gunung apa?" potret gaya Puncak Jaya/Semeru |
| AI transformation (gambar) | Selfie jadi potret bergaya; atur deskripsi karakter, kontrol pose, gaya seni | AI Transformation (vaporwave) | Potret penjelajah tempat aneh |
| AI video transformation | Selfie jadi video AI pendek, bukan gambar diam; prompt video yang menentukan | Time Traveler (Romawi kuno) | "Kamu di Danau Nyos 1986" — hati-hati topik bencana, pilih yang aman |
| AI video switcher | Tombol pilihan, tiap tombol prompt video AI berbeda | Elemental Aura (5 elemen) | 5 elemen diganti 5 pulau besar Indonesia |
| AI timeline | Satu foto jadi rangkaian transformasi bertahap; ketuk untuk berhenti di titik tertentu, ada tombol restart | Timeline (tahap hidup → suhu) | "Naik gunung": basecamp sampai puncak bersalju |
| AI head gesture quiz | Jawab kuis miringkan kepala kiri/kanan, hasil AI di akhir; prompt terhubung pilihan | Head Gesture Quiz (Star Maker) | Kuis geografi 3 soal → gelar penjelajah |
| Drawing | Gambar di layar menghubungkan titik bernomor, membuka karakter tersembunyi; atur variabel kuas | Drawing 101 (connect the dots) | Hubungkan titik membentuk peta Indonesia |
| Drawing gamified | Tarik garis menghubungkan pasangan yang cocok | Drawing 102 (Clock Connect) | Pasangkan ibu kota dengan pulaunya |
| Safari 3D | Model 3D (topi) + latar; unduh head reference untuk posisi pas | Safari 3D | Topi pendaki + latar Puncak Jaya 3D |

Catatan prompt AI (dari tutorial transformasi): hasil ditentukan tiga hal —
**deskripsi karakter**, **kontrol pose**, dan **gaya seni**. Tulis ketiganya
eksplisit, uji beberapa kali, dan jangan pakai wajah/nama orang terkenal,
logo, atau karya orang lain sebagai bahan prompt maupun aset.

## 5. Visual scripting (logika interaktif)

Pemrograman tanpa teks: sambungkan blok **node** untuk membuat efek bereaksi.

- **Port kiri** menerima masukan, **port kanan** mengirim keluaran. Garis
  hijau = urutan eksekusi (kapan node jalan), garis lain = data (angka,
  teks, objek). Ikon mata di node menjelaskan fungsi dan tipe datanya.
- Kategori node: **Triggers** (mulai urutan saat kejadian, misalnya layar
  diketuk), **Logic** (keputusan benar/salah), **Control flow** (urutan,
  loop, tunggu), **Objects & properties** (ubah posisi/rotasi/opacity),
  **Math**, **Time & utility**.
- **Variabel** menyimpan nilai untuk dipakai lagi nanti (VS 102): contohnya
  ketuk layar memutar warna spotlight; untuk kuis, variabel menyimpan
  pilihan/jawaban pemain sebelum hasil dihitung.
- **Animasi** (VS 103): gerak dibangun dari nilai yang berubah terhadap
  waktu, seperti detak jam; node **map** mengubah rentang nilai jadi gerak
  (bola memantul, pesawat mengelilingi kepala). Gerak inilah yang membuat
  efek terasa hidup — sambungkan dengan prinsip `animation_principles`:
  jangan gerak linear rata, beri antisipasi dan jeda.
- **Subgraph** (Gaming 102): logika yang dipakai ulang dibungkus jadi satu
  blok dengan input/output, supaya satu logika gerak bisa dipakai banyak
  gambar. Beri nama subgraph yang jelas.

Urutan belajar resmi: VS 101 (node dasar) → VS 102 (variabel) → VS 103
(animasi), baru Gaming 101/102. Jangan loncat ke gim sebelum variabel paham.

## 6. Gaming: dua pola gim mini yang terbukti

**Kuis skor (Gaming 101)** — dibangun dari nol, tanpa templat. Tiga soal,
satu variabel skor: pilihan kiri +1, kanan −1, hasil akhir dicek tanda
skornya (di bawah nol hasil A, di atas nol hasil B; tiga soal membuat skor
tidak pernah nol). Pelajarannya: **rancang logika skor di kertas dulu**
sebelum menyentuh node, dan jumlah soal ganjil menghindari hasil seri.

**Gim tangkap (Gaming 102)** — tangkap es krim dengan mulut sebelum waktu
habis; brokoli yang termakan mengurangi nyawa, tiga nyawa habis = game
over. Urutan bangunnya: spawn benda jatuh di posisi horizontal acak (logika
di subgraph) → collision dengan mulut → skor → UI, reset, layar start/menang/
kalah. Pola ini bisa diganti tema apa saja: tangkap koin, hindari lava,
kumpulkan pin peta.

Untuk Hozin Wate pola kuis skor paling cocok duluan: ringan, nyambung
Geography, dan hasilnya memancing komentar ("aku tim Semeru!").

## 7. Alur kerja baku membuat satu efek

1. **Satu kalimat efek**: siapa memakai, melakukan apa, hasil apa yang
   dibagikan. Kalau tidak bisa satu kalimat, efeknya terlalu rumit.
2. **Pilih jalan**: Make with AI untuk draf, templat untuk pola yang sudah
   ada, atau dari nol hanya kalau polanya belum ada (kuis skor, gim tangkap).
3. **Siapkan aset sendiri** sebelum membuka editor: gambar latar transparan
   untuk aksesori, face/head reference untuk posisi wajah, teks Indonesia,
   palet navy-neon. Aset dari internet hanya yang lisensinya jelas.
4. **Bangun berlapis**: latar/filter dulu, lalu wajah/aksesori, lalu teks/UI,
   terakhir logika visual scripting. Ubah satu hal tiap kali.
5. **Uji pratinjau** dengan model berbeda dan kamera sendiri; cek tombol
   tidak menutupi wajah, teks terbaca, hasil akhir muncul jelas.
6. **Uji di HP** lewat preview on device (kode QR): gerak kepala, ketukan,
   dan pencahayaan ruangan nyata. Efek yang bagus di pratinjau desktop bisa
   gagal di HP.
7. **Cek performance**: ukuran berkas dan memori di bilah atas tetap ringan;
   aset besar dikecilkan sebelum submit.
8. **Siapkan paket submit**: thumbnail efek (dibuat sendiri, subjek besar,
   terbaca kecil — aturan thumbnail Kings berlaku), nama efek yang
   menjelaskan isinya, deskripsi berisi kata kunci yang dicari orang, dan
   instruksi pemakaian sesuai trigger yang dipakai (ketuk, miringkan kepala,
   gambar, dan sebagainya).
9. **Submit hanya atas persetujuan Kings.** Status di tab Manage: in review,
   active, atau needs revision. Peninjauan bisa beberapa hari kerja; efek
   aktif pun butuh waktu muncul di pemilih efek.
10. **Sesudah aktif**: buat Shorts perkenalan efeknya (hook detik pertama,
    hasil akhir ditunjukkan, ajakan mencoba di komentar tersemat), lalu nilai
    dari komentar dan pemakaian, bukan dari rasa.

## 8. Aturan dan risiko

- Efek, nama, dan thumbnail ditinjau terhadap kebijakan efek YouTube:
  teknis, konten melanggar/berbahaya, nama, dan thumbnail bisa jadi alasan
  ditolak. Baca artikel Pusat Bantuan yang ditautkan video dasar sebelum
  submit pertama.
- Jangan memakai wajah orang terkenal, karakter berhak cipta, logo merek,
  atau aset unduhan tanpa lisensi jelas — di aset maupun prompt AI.
- Efek transformasi AI mengubah wajah pemakai; hindari tema yang
  mempermalukan, mengubah jadi orang lain yang nyata, atau topik bencana
  yang menyinggung korban.
- Nama dan thumbnail efek adalah kemasan: bikin penasaran boleh,
  membingungkan jangan — sama seperti thumbnail video Kings.
- Efek publik tidak bisa ditarik diam-diam jadi private; pikirkan sebelum
  submit, dan jangan submit draf setengah jadi atas nama channel utama.

## 9. Antrean ide efek pertama Hozin Wate (belum dipilih Kings)

1. **Kamu Jadi Gunung Apa?** — AI randomizer, lima hasil gunung Indonesia,
   potret bergaya. Paling nyambung video 10 gunung.
2. **Kuis Angguk Geografi** — head gesture quiz 3 soal, hasil gelar
   penjelajah. Interaksi kepala membuat orang menonton sampai hasil.
3. **Tempat Anehmu Hari Ini** — future reveal tiga kategori: tempat,
   kegiatan, tantangan. Hasilnya bahan komentar.
4. **Hubungkan Titik Peta Indonesia** — drawing connect-the-dots membentuk
   kepulauan. Edukatif dan aman.
5. **Tangkap Pin Peta** — pola gim tangkap: pin jatuh, hindari awan badai,
   tiga nyawa. Paling berat dibangun, kerjakan terakhir.

Satu efek dulu, diuji penonton, baru efek berikutnya — sama seperti aturan
uji satu video untuk tipe konten baru.
