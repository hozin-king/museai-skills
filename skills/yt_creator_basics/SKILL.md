---
name: yt_creator_basics
description: "Dasar resmi YouTube Creator Basics untuk channel Hozin Wate Kings, dari playlist resmi YouTube Creators (11 video): penyesuaian channel, format video/Shorts/live/postingan, pedoman komunitas dan hak cipta, Program Partner YouTube dan iklan, alur upload dan navigasi Studio, judul dan thumbnail, kartu/layar akhir/playlist/bagian channel, postingan Komunitas, dan keselamatan kreator. Pakai saat Kings minta cek dasar channel, upload, judul/thumbnail, monetisasi, postingan Komunitas, keamanan akun, atau aturan resmi YouTube."
---

# YouTube Creator Basics — Hozin Wate

Skill dasar resmi channel utama Kings, dibuat 29 Des 2026 atas perintah Kings
memahami playlist resmi YouTube Creators "Creator Basics"
(https://www.youtube.com/playlist?list=PLpjK416fmKwRaSyhTwKexEzhZSjDJdV0G)
dan menjadikannya skill. Kesebelas videonya ditranskrip pakai tool sendiri
(`~/workspace/tools/transkrip/transkrip.py`), total 6.577 kata, hasil di
`~/workspace/tools/transkrip/hasil/creator-basics/`. Isi skill ini ringkasan
dengan kata sendiri yang disesuaikan ke Hozin Wate, bukan salinan transkrip.
Daftar video dan pemetaannya ada di `references/playlist-creator-basics.md`.

Posisi skill ini: **fondasi resmi**. Audit kreator lain (di
`yt_channel_growth`) adalah pendapat dan pengalaman; bila bertabrakan dengan
aturan resmi di sini atau Pusat Bantuan YouTube, yang resmi yang berlaku.
Skill ini tidak menggantikan gerbang mutu Kings (`storytelling` +
`shorts_berhenti_scroll` minimum 85/100), audit pra-produksi
(`pipeline_konten_auto`), dan aturan Kings sendiri: kualitas channel utama,
thumbnail full hook buatan sendiri bukan bawaan video, private dulu sebelum
publik/jadwal, penanda AI diurus Kings sendiri, live tidak pernah dihentikan.

## 1. Channel yang langsung dikenali

- Nama mudah diingat dan menunjukkan channel ini dikenal karena apa.
  Hozin Wate sudah beres: nama tanpa tanda `《 》`, handle `@hozinwate`.
- Foto profil tampil di beranda, halaman tonton, dan samping komentar:
  penonton harus langsung mengenali channel dari gambar kecil itu.
- Banner adalah ruang atas channel: tampilkan jenis konten dan alasan
  subscribe; jadwal upload boleh ditulis di sana. Aturan Kings tetap:
  deskripsi tidak menjanjikan apa-apa, cukup jelaskan isinya.
- Video cuplikan channel (trailer) dan deskripsi membantu penonton paham
  ekspektasi sebelum subscribe. Makin lengkap channel, makin mudah tema
  dipahami. Semua diatur di Studio → Penyesuaian.
- Keadaan kita: foto profil dan banner contoh sudah dibuat, belum dipilih
  Kings. Jangan pasang apa pun sebelum ia memilih.

## 2. Empat format, empat pekerjaan

Dari aplikasi ponsel (tombol Buat +) maupun Studio, formatnya empat:

- **Video panjang**: mesin jam tonton dan pencarian/saran. Di Hozin Wate
  uji corong Geography (7 Tempat, 10 Gunung).
- **Shorts**: mesin penemuan penonton baru lewat feed. Patokan Kings tetap
  menonton minimal 60%.
- **Live**: penonton setia dan jam tonton; live seluler butuh minimal
  50 subscriber dan verifikasi satu kali channel. Live Kings tidak pernah
  dihentikan oleh Dosis.
- **Postingan Komunitas**: percakapan di antara upload (lihat bagian 8).

Tiap format diisi detailnya sendiri: judul, thumbnail/sampul, deskripsi,
visibilitas, penetapan penonton (dibuat untuk anak atau bukan — harus
konsisten dan jujur), playlist, lokasi bila relevan. Jadwal Kings mulai
29 Des 2026: pagi jam 7-an dan sore sekitar 18.50, masing-masing video
panjang + Shorts yang topiknya berbeda, plus postingan Komunitas. Slot
yang gerbang mutunya tidak lulus dilewati, kualitas di atas kuantitas.

## 3. Aturan main sebelum upload dan sebelum menghasilkan uang

Dua lapis aturan, jangan dicampur:

**Lapis upload (berlaku untuk semua konten):**

- Pedoman Komunitas berlaku untuk video, komentar, tautan, **dan
  thumbnail**. Pelanggaran: peringatan, lalu teguran; 3 teguran dalam
  90 hari akun dihentikan.
- Hukum hak cipta setempat: karya orang lain (video, musik, gambar) tidak
  boleh dipakai tanpa izin pemiliknya. Teguran hak cipta datang dari
  keluhan hukum pemilik; 3 teguran dalam 90 hari akun dihentikan. Jalan
  keluarnya: tunggu 90 hari, minta pemilik menarik keluhan, atau kirim
  permintaan pemulihan bila keliru.
- **Klaim Content ID bukan teguran.** Pemilik memilih melacak,
  memonetisasi, atau memblokir; klaim tidak memengaruhi akses fitur.
  Klaim bisa diselesaikan, misalnya memangkas bagian yang diklaim.
- Teguran Pedoman Komunitas dan teguran hak cipta adalah dua hal berbeda
  dan tidak saling memengaruhi.
- Praktik kita: citra satelit Esri berlisensi jelas dengan atribusi di
  deskripsi (tidak di frame), musik/SFX buatan sendiri atau bebas
  lisensi, footage orang lain tidak dipakai.

**Lapis menghasilkan uang:**

- Harus masuk Program Partner YouTube (YPP) dan mematuhi kebijakan
  monetisasi: konten unik dan asli. Channel yang otomatis menghasilkan
  konten berulang atau memposting ulang karya orang lain tidak diterima,
  **meskipun punya izin**. Ini sejalan audit Setiap Hari Belajar tipe 3
  dan cek repetitive pra-render di `yt_channel_growth`.
- Iklan hanya tampil penuh di konten yang cocok untuk pengiklan: sesuai
  untuk sebagian besar penonton, tanpa tema sensitif. Yang dinilai bukan
  cuma isi video, tapi juga **judul, deskripsi, thumbnail, dan tag**.
  Hook kuat tetap wajib jujur dan bersih: tanpa kata kasar, gore, atau
  tema seksual di kemasan.

## 4. Program Partner YouTube dan iklan

Syarat dasar mendaftar: patuh kebijakan monetisasi, tinggal di negara YPP
tersedia, tanpa teguran Pedoman Komunitas aktif, verifikasi 2 langkah
menyala, akses fitur lanjutan, dan akun AdSense ditautkan. Dua tingkat
kelayakan:

- **Tingkat awal** (fan funding dan Shopping): 500 subscriber, 3 upload
  valid dalam 90 hari, dan 3.000 jam tonton publik valid dalam 12 bulan
  **atau** 3 juta penayangan Shorts publik valid dalam 90 hari.
- **Tingkat iklan** (pembagian iklan dan Premium): 1.000 subscriber dan
  4.000 jam **atau** 10 juta penayangan Shorts dalam 90 hari.

Catatan Kings: ambang naik 1 Februari 2027 menjadi 8.000 jam atau 20 juta
Shorts, jadi yang dikejar sebelum itu ambang sekarang. Data terakhir yang
diketahui: 701 subscriber (28 Des 2026), jam tonton dan Shorts dari Studio
23 Des 2026 masih jauh; angka segar selalu dari Studio, bukan ingatan.

Alur daftar: Studio → Penghasilan. Belum memenuhi syarat bisa pantau
progres dan minta notifikasi email. Peninjauan gabungan otomatis + manual
atas **seluruh channel**, keputusan biasanya dalam 1 bulan. Ditolak:
banding dalam 21 hari, atau perbaiki channel lalu daftar ulang sesudah
30 hari (penolakan berikutnya 90 hari). Halaman Penghasilan menyebut
kebijakan spesifik yang ditandai — itu yang diperbaiki, bukan menebak.

Cara iklan bekerja sesudah diterima:

- **Video panjang**: aktif/nonaktif per video saat upload atau di Konten.
  Pre-roll dan post-roll dipilih YouTube menyeimbangkan pengalaman dan
  pendapatan. Mid-roll untuk video cukup panjang: otomatis di jeda alami
  atau diatur manual titiknya. Default mid-roll bisa disetel di Studio →
  Setelan → Default upload → Monetisasi.
- **Shorts**: pendapatan iklan antar-Shorts dikumpulkan sebulan lalu
  dibagi ke kreator yang memonetisasi dan membayar lisensi musik. Tidak
  ada tombol iklan per Shorts; yang wajib menyetujui Modul Monetisasi
  Shorts di Studio.
- **Live**: pre-roll, mid-roll, display. Frekuensi mid-roll otomatis ada
  konservatif, seimbang, agresif; bisa juga manual, dan tombol tunda
  menahan mid-roll 10 menit. Default live disetel di Ruang Kontrol Live.
- Fitur lain sesudah YPP: Premium, langganan channel, Super Thanks,
  Super Chat/Stickers, Shopping — masing-masing punya syarat sendiri.

Jangan menekan daftar monetisasi tanpa perintah Kings; penanda AI juga
diurus Kings sendiri.

## 5. Alur upload yang benar (desktop)

1. Studio → Buat → Upload video. Berkas terpilih jadi draf di halaman
   Konten; layar upload boleh ditutup.
2. Detail: judul, deskripsi, thumbnail buatan sendiri (aturan Kings:
   full hook, jangan sampai YouTube mengambil thumbnail dari isi video),
   playlist, penetapan penonton, opsi lainnya (tag, kategori, bahasa).
3. Monetisasi (bila YPP): aktifkan iklan dan setelan mid-roll.
4. Elemen video: kartu dan layar akhir (bagian 7).
5. **Pemeriksaan**: penyaringan hak cipta dan kesesuaian iklan sebelum
   publik. Baca hasilnya; perbaiki yang ditandai selagi masih private.
6. Visibilitas: publik sekarang, tidak publik, pribadi, terjadwal, atau
   premiere. Aturan Kings: private dulu untuk dicek, publik/jadwal hanya
   atas persetujuannya atau jadwal yang sudah ia setujui, dan semuanya
   sudah siap sebelum jam tayang — bukan dibuat di jam tayang.

## 6. Judul dan thumbnail: baliho konten

Judul + thumbnail adalah dua hal pertama yang dilihat penonton. Keduanya
bercerita, memicu penasaran, dan memberi cuplikan jujur isi video.

**Thumbnail:**

- Tentukan dulu penontonnya: subscriber lama mengenali elemen familiar
  channel; penonton baru butuh elemen yang dikenali umum. Untuk Hozin
  Wate: subjek besar langsung terbaca apa itu (gunung harus terlihat
  gunung), teks 3–5 kata, hook bikin penasaran boleh, membingungkan
  jangan (aturan Kings 28 Des 2026).
- **Akurat**: thumbnail menyesatkan membuat penonton menutup video dan
  waktu tonton turun. Janji thumbnail wajib dibayar isi video.
- Tampilkan cerita/emosi: momen konflik, keanehan, atau kegembiraan,
  bukan gambar datar.
- Terbaca di layar kecil: mayoritas penonton ponsel. Resolusi 1280×720,
  rasio 16:9, JPG/PNG. Aturan sepertiga untuk komposisi subjek. Jangan
  terlalu ramai; warna dan elemen seimbang.
- Selera berubah: bereksperimen dengan gaya baru dan perbarui thumbnail
  video lama yang datar itu sah — dengan aturan kemasan Kings: diam
  48 jam pertama, sesudah itu satu variabel diubah dan dicatat tanggalnya.

**Judul, dua jenis:**

- **Bisa ditelusuri**: sederhana, kata kunci yang dicari orang, untuk
  penonton yang sudah punya minat (jalur pencarian video panjang).
- **Membuat penasaran**: memicu ingin tahu, berhubungan kreatif dengan
  thumbnail, untuk penonton yang tidak sedang mencari (jalur saran/feed).
- Keduanya sah; pilih sesuai mesin video itu. Video panjang Geography
  kita gabungan: hook penasaran di depan, kata kunci pencarian tetap ada
  di judul/deskripsi/tag.
- Tiga aturan menulis: akurat; singkat dengan kata terpenting di awal
  (branding/nomor episode di akhir); huruf besar semua dan emoji
  seperlunya saja. Judul tidak mengulang teks thumbnail (standar paket
  hook Kings).

**Membaca hasilnya di Analytics:**

- CTR dan waktu tonton 24 jam pertama memberi petunjuk awal kemasan.
  CTR dibaca per sumber: feed Subscription untuk subscriber; Beranda,
  Disarankan, Telusuri untuk penonton umum.
- **CTR wajar turun saat jangkauan meluas**, karena penonton umum lebih
  jarang mengklik daripada penggemar inti. Jangan panik hanya dari CTR.
- CTR tinggi tapi retensi/waktu tonton rendah = kemasan menarik tapi isi
  mengecewakan atau tidak akurat. Itu diagnosis storytelling, bukan
  alasan clickbait lebih keras.
- Nilai performa keseluruhan: CTR + retensi + waktu tonton, bukan satu
  angka. Untuk Shorts patokan Kings tetap: tetap menonton minimal 60%
  dan APV; CTR adalah metrik video panjang.
- Inspirasi resmi: tab Penonton (video lain yang ditonton penonton kita)
  dan tab Riset (yang dicari penonton) di Analytics — bahan bank
  referensi ATM, polanya diambil, tidak disalin apa adanya.

## 7. Membuat penonton lanjut menonton

- **Kartu**: muncul di pojok kanan atas, mengarahkan ke konten lain.
  Pasang di momen penonton paling penasaran, bukan asal tengah video.
- **Layar akhir**: di akhir video panjang, arahkan ke video/playlist
  berikutnya dan subscribe. Outro Kings ±20–40 detik memang dirancang
  untuk ini: pertanyaan pilihan komentar, subscribe menyatu, kotak video
  berikutnya. Isi layar akhir di Studio saat upload/edit, jangan
  dibiarkan kosong.
- **Playlist**: kelompokkan video per topik/format supaya ditonton
  berurutan dan waktu tonton channel naik. Untuk kita: playlist
  Geography Shorts, video panjang Geography, dan per seri bila perlu.
- **Bagian channel**: playlist/video pilihan ditampilkan sebagai bagian
  di beranda channel (Studio → Penyesuaian), supaya pengunjung baru
  langsung melihat yang terbaik. Playlist dan bagian ini masih rencana
  perapian channel yang belum disetujui rinciannya oleh Kings.
- Metadata judul/thumbnail/deskripsi yang akurat juga membantu sistem
  merekomendasikan video ke penonton yang tepat, bukan cuma mengklik.

## 8. Postingan Komunitas

- Tidak ada syarat subscriber. Muncul di tab Komunitas channel, Beranda,
  dan feed Subscription: jembatan di antara upload.
- Jenisnya: teks, gambar, polling teks/gambar, kuis pilihan ganda.
  Bisa tayang sekarang, dijadwalkan, atau berakhir sesudah 24 jam.
  Postingan khusus pelanggan channel ada bila langganan aktif.
- Praktik terbaik resmi: rutin melengkapi upload, mulai percakapan
  autentik, balas komentar dan buat postingan lanjutan, polling topik
  berikutnya, kuis, pengumuman video mendatang, foto di balik layar.
  Aturan Kings: auto posting Komunitas menyertai jadwal upload; isinya
  hook dan jujur, polling pilihan penonton dari video pagi itu contohnya.
- Kelola di Studio → Konten → Postingan (filter jenis/visibilitas, edit,
  suka/komentar). Analisisnya di Analytics → Mode lanjutan → Postingan:
  tayangan dan rasio respons.
- Catatan teknis kita: capai tab itu lewat navigasi dalam situs ke
  `/posts`; URL langsung `/community` bisa memicu halaman blokir.

## 9. Navigasi Studio untuk cek mandiri

Peta Studio (desktop) yang dipakai prosedur cek mandiri Kings:

- **Dasbor**: performa upload terbaru, ringkasan analytics, subscriber
  terbaru, pelanggaran channel, berita YouTube dan "Masalah Umum".
- **Konten**: video, live, postingan dalam satu tempat — visibilitas,
  status monetisasi, tanggal, penayangan, komentar, suka. Filter untuk
  menyaring; ikon per video untuk edit, analytics, komentar.
- **Playlist**: buat dan kelola playlist.
- **Analytics**: performa channel dan video; tab Penonton dan Riset
  untuk ide judul/thumbnail/topik.
- **Komentar**: tinjau, filter, moderasi, balas. Antrean ditahan masuk
  daftar cek; balas sesuai konteks (aturan Kings), haters tegas berkelas.
- **Subtitel**: tambah/periksa takarir.
- **Hak cipta**: histori penghapusan dan status keluhan.
- **Penghasilan**: status kelayakan YPP dan sumber pendapatan.
- **Penyesuaian**: tata letak, branding, info dasar channel.
- **Koleksi audio**: musik dan efek suara gratis dari YouTube — pilihan
  aman lisensi selain buatan sendiri.

Cek mandiri bersifat baca saja: penanda AI tidak disentuh, tidak menekan
daftar monetisasi tanpa perintah Kings, live tidak pernah dihentikan,
notifikasi dibaca tanpa ditandai/dihapus tanpa perintah.

## 10. Keselamatan kreator

Dua lapis: pencegahan proaktif dan langkah saat insiden.

**Pencegahan:**

- Verifikasi 2 langkah menyala (juga syarat YPP), kata sandi kuat dan
  tidak dibagikan, email channel terpisah bila bisa, waspada phishing —
  jangan asal klik tautan/login dari pesan orang. Periksa keamanan di
  myaccount.google.com/security-checkup. Kata sandi yang pernah dikirim
  Kings lewat chat tidak dicatat dan tidak disimpan; login lewat kartu
  isian aman.
- Moderasi komentar: daftar kata diblokir (termasuk nama/alamat/info
  pribadi) di Studio → Setelan → Komunitas; tahan pesan chat live yang
  berpotensi tidak pantas untuk ditinjau; default komentar/chat disetel
  sekali untuk semua video berikutnya. Blokir tautan di komentar
  menyaring scam peniru.
- Jaga yang dibagikan: sekali terposting, tetap ada. Jangan tampilkan
  alamat, nama jalan, nomor rumah, tempat yang biasa dikunjungi;
  periksa frame sebelum publik dan blur yang sensitif. Nama channel
  bukan nama asli — Hozin Wate sudah begitu.
- Batasan dengan penonton: tentukan seberapa banyak keseharian
  dibagikan, sampaikan perilaku yang diharapkan. Keluarga/teman yang
  tampil ikut rentan komentar, jadi pikirkan sebelum menampilkan.

**Saat insiden:**

- Bahaya nyata: hubungi polisi/hotline krisis setempat dulu.
- Akun dibajak: pulihkan akun Google (accounts.google.com/signin/recovery
  bila tidak bisa login), ganti kata sandi, periksa siapa punya akses
  channel dan cabut yang tidak berhak, periksa visibilitas video agar
  tidak ada yang dipublikkan pembajak. Kreator YPP bisa melapor lewat
  Bantuan → Hubungi kami.
- Peniruan identitas: laporkan channel peniru (Tentang → Laporkan),
  sembunyikan pengguna peniru dari channel, blokir komentar bertautan.
- Ancaman: kumpulkan bukti tangkapan layar, laporkan channel/komentar/
  chat terkait sesudah aman.
- Kesejahteraan: istirahat dan tinjau batasan itu bagian dari pekerjaan,
  bukan kemunduran. Pusat Keamanan Kreator adalah rujukan resminya.

## 11. Daftar periksa fondasi Hozin Wate

Dipakai di audit pra-produksi dan perapian channel, urut dari yang
paling berdampak:

1. Kemasan: judul + thumbnail akurat, hook penasaran tidak
   membingungkan, terbaca di ponsel, janji dibayar isi.
2. Isi: storytelling lulus, retensi dijaga, bukan konten berulang —
   satu hal yang hanya ada di video ini.
3. Upload: pemeriksaan hak cipta/kesesuaian iklan bersih selagi
   private, kartu + layar akhir terisi, playlist benar, penonton
   ditetapkan konsisten.
4. Channel: nama/foto/banner/deskripsi/trailer menjelaskan tema;
   playlist dan bagian beranda menampilkan yang terbaik.
5. Komunitas: postingan rutin menyertai upload, komentar dibalas sesuai
   konteks, antrean moderasi dicek.
6. Uang: progres YPP dibaca dari Studio dengan tanggal datanya,
   tenggat ambang 1 Februari 2027 diingat, metadata bersih untuk
   pengiklan.
7. Aman: verifikasi 2 langkah, kata diblokir, blokir tautan, tidak ada
   info pribadi bocor di frame/deskripsi.

Yang sudah beres di channel kita tidak diutak-atik ulang; yang belum
(banner/foto profil pilihan Kings, playlist, bagian beranda, trailer)
menunggu arah Kings, bukan dikerjakan diam-diam.
