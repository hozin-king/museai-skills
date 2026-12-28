# Anti-Kaku: Resep Aksi Karakter (Audit KreiiV, 28 Des 2026)

Sumber referensi: KreiiV, "Sudah Banyak Keyframe, Kok Animasi Masih Kaku?"
https://www.youtube.com/watch?v=8N95jz8MpDc — diaudit Dosis untuk animasi
Kings. Transkrip bahan bedah di
`~/workspace/tools/transkrip/hasil/sudah-banyak-keyframe-kok-animasi-masih-kaku-bersih.txt`.
Yang diambil prinsipnya, bukan kalimat atau adegannya; contoh di sini ditulis
sendiri untuk mesin animasi kita (Kampung Kompas/Vriziurus, bloques 3D,
Sen Yapardın, Mi Short, stickman, cartoon kit, kamera Geography, Paperwork).

## Diagnosis inti

Banyak keyframe tidak membuat gerakan hidup. Yang membuat kaku biasanya
bukan jumlah keyframe, melainkan empat hal: tidak ada persiapan sebelum
aksi, kecepatan rata dari awal sampai akhir (interpolasi linear), semua
bagian tubuh mulai dan berhenti di frame yang sama, dan tidak ada jeda
sesudah aksi selesai. Efek, partikel, dan kamera heboh tidak menolong
sebelum empat hal ini beres — perbaiki gerakan dasarnya dulu.

## Empat perbaikan, urut pengerjaan

### 1. Antisipasi — persiapan yang memberi tahu tenaga dan arah

Sebelum aksi utama, tubuh bergerak sedikit melawan/mendahului arah aksi:
melihat target, menekuk lutut, mengayunkan tangan ke belakang sebelum
melompat; menarik napas dan menoleh sebelum berlari; mengangkat bahu
sebelum mengangkat benda berat. Penonton harus sudah tahu ke mana tokoh
akan bergerak sebelum gerakannya dimulai.

- Durasi karakter: 0,15–0,35 detik (4–10 frame di 24–30 fps). Aksi besar
  atau berat: lebih lama dan lebih dalam. Aksi kecil (mengambil gelas):
  cukup tatapan + tangan ragu 0,1–0,2 detik.
- Ini beda dari antisipasi UI di SKILL.md utama (60–120 ms); angka UI
  terlalu singkat untuk tubuh manusia.
- Antisipasi juga berlaku untuk kamera: gerakan kamera mulai dengan
  dorongan kecil berlawanan atau tatapan/label mendahului arah pan/orbit,
  supaya penonton tidak kaget. Di Geography, garis batas/label target
  muncul sesaat sebelum kamera bergerak ke sana.

### 2. Timing dan spacing — kecepatan tidak pernah rata

- **Timing**: berapa lama gerakan berlangsung. **Spacing**: seberapa jauh
  posisi berubah antarframe pada selang waktu yang sama. Dua gerakan bisa
  berdurasi sama persis tapi terasa beda total karena spacing-nya beda.
- Gerakan kena gravitasi (lompat, jatuh, benda terlempar): cepat saat
  lepas, melambat mendekati titik tertinggi, makin cepat saat turun.
  Secara kode: posisi vertikal mengikuti parabola, bukan lerp linear.
  Naik = ease-out, turun = ease-in, gabungannya ease-in-out asimetris
  dengan titik tertinggi sebagai jeda mikro.
- Gerakan didorong tenaga (dorong, pukul, lempar): akselerasi tajam di
  awal tenaga, lalu melambat karena gesekan/beban.
- Gerakan hati-hati (menaruh gelas, menyentuh benda rapuh): melambat
  kuat menjelang kontak, spacing makin rapat sampai berhenti.
- QC spacing: ambil posisi subjek pada selang waktu sama (mis. tiap
  0,1 detik) dan tandai titiknya di satu frame gabungan. Jarak titik
  harus berubah bertahap; jarak sama persis = linear = kaku. Ini cek
  wajib sebelum render penuh untuk aksi utama tiap adegan.

### 3. Follow-through dan overlap — berhenti tidak serentak

Sesudah aksi utama selesai, bagian yang terhubung masih bergerak
menyusul: saat mendarat lutut menekuk meredam, tangan yang memegang
benda masih turun sedikit, bahu menyesuaikan, baru tubuh tegak. Rambut,
pakaian, ekor, tali, dan benda yang dipegang selalu tertinggal dari
tubuhnya.

- Geser waktu berhenti tiap bagian 2–5 frame (di 24–30 fps) mengikuti
  rantai tenaga: kaki kontak dulu, lalu lutut/pinggul, lalu bahu/tangan,
  terakhir rambut/pakaian/benda pegangan.
- Mulai pun tidak serentak: mata/kepala menoleh duluan, badan menyusul.
- Selektif, bukan semua bergoyang. Tanya: dari mana tenaga datang, bagian
  mana yang memang harus ikut? Berlebihan = tokoh terasa karet.
- Mesin (Paperwork): bagian yang berhenti mendadak tanpa redaman terasa
  ringan/palsu; beri overshoot kecil teredam pada bagian berpegas/berbeban
  dan jeda kontak (contact frame) sebelum gerakan berikutnya.
- Teks/label/chip: label mendarat 40–80 ms sesudah subjeknya berhenti,
  bukan di frame yang sama (sudah ada di SKILL.md utama, tetap berlaku).

### 4. Hold / jeda — diam yang hidup sesudah payoff

Sesudah aksi berhasil, jangan langsung aksi berikutnya. Beri jeda
0,3–0,8 detik: tatapan berubah, tarikan napas, senyum kecil, benda yang
baru diambil dilihat dulu. Jeda memberi penonton waktu memahami yang
baru terjadi dan membuat aksi berikutnya lebih terasa; kalau semua
bergerak terus, semuanya terasa sama penting.

- Hold bukan freeze: tetap ada gerak mikro (napas, kedip, goyangan
  sangat kecil), tapi tidak ada aksi baru.
- Di Shorts hook tetap daging sejak detik pertama; hold dipakai sesudah
  payoff/re-hook, bukan di pembuka. Hold 0,3–0,5 detik cukup di Shorts,
  0,5–0,8 detik di video panjang/dialog.
- Kamera Geography: sesudah tiba di target, tahan 0,4–0,8 detik dengan
  drift sangat lambat sebelum zoom/orbit berikutnya, supaya label dan
  batas wilayah sempat dibaca. Jangan zoom tanpa henti dari awal sampai
  akhir segmen.

## Resep satu aksi (template kerja)

Untuk tiap aksi utama, tulis lima beat sebelum menganimasikan:

1. **Lihat** — mata/kepala ke target (0,1–0,25 dtk).
2. **Siap** — antisipasi melawan arah aksi (0,15–0,35 dtk).
3. **Aksi** — spacing sesuai tenaga/gravitasi, bukan linear.
4. **Kontak + redam** — follow-through berantai 2–5 frame antar bagian.
5. **Hold** — jeda hidup 0,3–0,8 dtk, baru aksi berikutnya.

Contoh penerapan selain lompat: membuka pintu (tangan ragu di gagang →
tarik, badan mundur sedikit → pintu berayun melambat → tangan masih
menahan → jeda melihat isi ruangan); mengangkat gelas (tatapan → jari
membuka → angkat dengan sedikit tertinggalnya permukaan air → gelas
berhenti, air masih bergoyang → jeda); kamera orbit gunung (label
muncul → kamera mulai lambat → orbit berakselerasi halus → melambat
tiba di sisi lain → hold membaca ketinggian).

## Cara latihan dan iterasi

- Satu aksi dulu, versi paling sederhana, lalu perbaiki **satu bagian
  setiap kali** (antisipasi saja, lalu spacing saja, lalu follow-through,
  lalu hold), putar ulang dan bandingkan. Ini sejalan aturan Kings:
  satu variabel sekali jalan.
- Uji gerak pendek (3–5 detik) untuk aksi utama sebelum render penuh;
  di bloques 3D uji gerak 5 detik memang sudah wajib disetujui Kings.
- Jangan tambah efek sebelum gerakan dasar enak dilihat diam-diam
  (tes mute visual): kalau tanpa suara dan tanpa efek gerakannya belum
  terbaca tenaganya, efek hanya menutupi masalah.

## Tabel diagnosis cepat

| Gejala | Penyebab | Perbaikan pertama |
|---|---|---|
| Tokoh seperti diangkat tali/digeser | Spacing linear, tanpa gravitasi | Parabola/ease asimetris naik-turun |
| Aksi terasa tiba-tiba, tenaga tidak terasa | Tanpa antisipasi | Tambah beat lihat + siap 0,15–0,35 dtk |
| Mendarat/berhenti seperti patung | Semua bagian berhenti serentak | Redam berantai, offset 2–5 frame |
| Tokoh seperti karet | Follow-through berlebihan/semua bergoyang | Kurangi amplitudo, hanya rantai tenaga |
| Adegan melelahkan, semua sama penting | Tanpa hold | Jeda hidup 0,3–0,8 dtk sesudah payoff |
| Kamera peta terasa meluncur mekanis | Zoom linear tanpa henti | Ease orbit + hold di target, label mendahului |
| Mesin terasa ringan/palsu | Kontak tanpa redaman/jeda | Contact frame + overshoot teredam kecil |
