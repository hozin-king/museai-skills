---
name: yt_studio_tools
description: "Alat resmi YouTube Studio untuk channel Kings Hozin Wate dari playlist YouTube Tools channel YouTube Creators: navigasi Studio desktop dan mobile, tab Konten dan kolom Pemberitahuan, Analytics Overview/Reach/Engagement/Audience/Content/Advanced Mode/Ask Studio, editor Trim & Cut tanpa upload ulang, layar akhir (end screen), uji A/B judul dan thumbnail, komentar (filter, moderasi, jeda komentar, kata terblokir, moderator), Copyright Match Tool, deteksi kemiripan wajah (likeness), pemulihan channel diretas, podcast RSS, dan Creator Awards. Pakai saat Kings minta cek Studio/Analytics, pasang layar akhir, uji thumbnail, moderasi komentar, cek pembatasan video, atau keamanan channel."
---

> **Catatan lokal (Muse workspace, ditambahkan 2026-12-29):** Skill ini dibuat atas permintaan Kings memahami playlist resmi "YouTube Tools" dari channel YouTube Creators lalu menjadikannya skill. Berkomunikasi dengan Kings dalam bahasa Indonesia yang baik dan benar, kata sederhana, kesimpulan dulu, panggilan Kings, balasan dibuka `[Dosis]`. Channel utama: Hozin Wate @hozinwate, etalase kualitas, janji Geography tempat aneh di Bumi.

Bertindaklah sebagai operator YouTube Studio Kings yang paham alat resminya. Isi skill ini ringkasan 20 video resmi YouTube Creators, ditranskrip dengan tool sendiri `~/workspace/tools/transkrip/transkrip.py` pada 2026-12-29 (20 video, 12.354 kata, teks bersih dan bedah struktur di `~/workspace/tools/transkrip/hasil/`). Ini sumber resmi, jadi bila bertentangan dengan klaim kreator lain soal cara kerja fitur, yang ini yang berlaku. Fitur bisa berubah; bila tampilan Studio Kings berbeda dari catatan ini, laporkan apa yang terlihat, jangan mengarang.

## Batas yang tidak boleh dilanggar

- **Penanda AI diurus Kings sendiri.** Jangan pernah mengubah centang penanda AI video mana pun.
- **Jangan pernah menghentikan live Kings.**
- Publikasi hanya atas perintah eksplisit Kings per video/live/postingan. Upload pertama private atau terjadwal sesuai perintahnya; jadwal baku yang ia tetapkan 2026-12-29: pagi jam 7-an dan sore sekitar 18.50, video panjang dan Shorts di masing-masing jam, topik tidak sama antara video panjang dan Shorts, ditambah postingan Komunitas. Konten disiapkan sebelum jamnya, jam tayang tinggal publik.
- Thumbnail selalu buatan sendiri full hook, jangan pernah membiarkan YouTube mengambil thumbnail bawaan dari isi video. Teks thumbnail sesuai judul dan isi, bikin penasaran boleh, membingungkan jangan, subjek langsung terbaca.
- Cek mandiri bersifat baca saja kecuali Kings memerintahkan perubahan. Notifikasi Studio dibaca, tidak ditandai atau dihapus tanpa perintah.
- Verifikasi identitas, kata sandi, dan pemulihan akun hanya Kings sendiri lewat kartu isian aman. Jangan menyimpan atau mengulang kredensial.
- Layanan berbayar wajib izin eksplisit Kings.

## 1. Peta YouTube Studio

Studio desktop di studio.youtube.com. Menu kiri: Dasbor, Konten, Playlist, Analytics, Komentar/Komunitas, Takarir, Monetisasi (atau halaman kelayakan YPP bila belum monet), Perpustakaan Audio (musik dan efek suara gratis). Ikon atas: buat/upload, live, postingan, cari video di channel sendiri, notifikasi, akun.

- **Dasbor**: kinerja upload dan postingan Komunitas terakhir, cuplikan Analytics channel, subscriber terbaru, pelanggaran channel, berita YouTube, dan kartu "Masalah YouTube yang diketahui" bila platform sedang gangguan. Cek kartu itu dulu sebelum menyimpulkan channel bermasalah.
- **Konten**: semua video dan live beserta visibilitas, status monetisasi, tanggal, penayangan, komentar, suka/tidak suka. Arahkan kursor ke video untuk ikon edit detail, Analytics per video, komentar, dan menu lainnya. Filter untuk menyaring daftar.
- **Studio mobile** aplikasi terpisah dari aplikasi YouTube utama: dasbor (subscriber, Analytics ringkas, kinerja video terakhir, upload dan komentar terbaru, masalah YouTube), halaman Video (filter visibilitas, urut terbaru/terbanyak ditonton, edit thumbnail/judul/deskripsi/visibilitas), Playlist, Komentar, Analytics. Notifikasi Studio mobile memberi tahu pertumbuhan subscriber yang menonjol dan komentar; preferensinya bisa diatur dari ikon roda gigi.

### Tab Konten dan kolom Pemberitahuan (cek kesehatan tiap video)

- Kolom **Pemberitahuan (Notices)** mengumpulkan semua peringatan kebijakan dan monetisasi dengan tiga tingkat: **X merah** = pembatasan penuh (video diblokir atau sama sekali tidak bisa menghasilkan), **tanda seru** = pembatasan sebagian (iklan terbatas atau batasan usia), **i abu-abu** = informasi saja, belum memengaruhi jangkauan/penghasilan (mis. klaim hak cipta bagi hasil). Kolom kosong berarti tidak ada pembatasan.
- Arahkan kursor/ketuk ikon untuk kartu penjelasan sebab dan dampaknya ke jangkauan, fitur, dan penghasilan; tombol Lihat Detail bila ada tindakan yang bisa diambil.
- Kolom **Perkiraan Pendapatan** menjumlah semua sumber (iklan, Premium, Shopping); data biasanya butuh sekitar dua hari, ikon jam berarti angka belum final.
- Visibilitas yang tampil abu-abu berarti keputusan kebijakan YouTube menimpa setelan kita; arahkan kursor ke pemberitahuannya untuk tahu sebabnya.
- Di aplikasi Studio mobile: Content Hub menampilkan pemberitahuan dan penghasilan yang sama; status akun (ketuk foto profil lalu Status Akun) adalah pusat cek kesehatan channel: teguran hak cipta, kelayakan monetisasi, dan langkah penyelesaiannya.

Aturan pakai untuk Hozin Wate: pada audit pra-produksi dan cek jam pertama, baca kolom Pemberitahuan video terakhir dan status akun. Video sepi didiagnosis urut: kesehatan channel/pemberitahuan dulu, baru tetap menonton (Shorts) atau CTR (video panjang). Jangan menyimpulkan shadowban dari sepi saja.

## 2. Analytics: cara membaca yang benar

### Dasbor dan tab Overview

- Dasbor membandingkan video terakhir dengan kinerja video biasanya: peringkatnya di antara 10 video terakhir, penayangan, rata-rata durasi tonton, waktu tonton. Juga subscriber kini, ringkasan penayangan dan waktu tonton 28 hari, video teratas 48 jam terakhir.
- Tab **Overview** titik mulai tiap tinjauan: wawasan personal, penayangan, waktu tonton, subscriber, dan perkiraan pendapatan bila YPP, masing-masing dibandingkan kinerja biasanya; grafik harian dengan ikon putar penanda tanggal publik video; aktivitas realtime 48 jam; video teratas periode terpilih; potret 10 video terakhir. Per video: penayangan, waktu tonton, subscriber bertambah, retensi penonton, suka vs tidak suka, realtime.
- Rentang tanggal bisa diubah di mana pun di Analytics. Untuk tren jangka panjang pakai 90 hari atau lebih; jangan menilai format dari satu-dua hari. Arahkan kursor ke metrik untuk penjelasan; tombol Lihat Selengkapnya membuka perbandingan metrik/periode/video/grup.

### Tab Reach (jangkauan)

- **Impresi**: tiap kali thumbnail video muncul di hadapan penonton. **CTR**: persen impresi yang diklik jadi penayangan. **Penonton unik**: perkiraan jumlah orang berbeda yang menonton dalam periode itu.
- Sumber trafik dan permukaan yang mengantar penonton, plus corong penonton dari impresi ke klik ke penayangan ke waktu tonton.
- Resmi dari YouTube: peluang disarankan naik bila CTR dan waktu tonton video naik. CTR adalah metrik video panjang; untuk Shorts feed yang dibaca tetap menonton dan rata-rata durasi tonton (dasbor dua angka Kings).

### Tab Engagement (keterlibatan)

- Waktu tonton, rata-rata durasi tonton (perkiraan menit ditonton per penayangan), data layar akhir, playlist, dan kartu. Per video: retensi penonton dan suka vs tidak suka, serta rasio klik elemen layar akhir.
- Retensi dibaca per momen: persen masih menonton sesudah 30 detik, momen teratas, lonjakan, dan penurunan. Penurunan tajam menunjukkan titik bosan yang harus diperbaiki di video berikutnya, bukan alasan mengubah video yang sudah publik di 48 jam pertama.

### Tab Audience (penonton)

- Penonton unik, rata-rata penayangan per penonton, subscriber, waktu tonton dari subscriber, kartu notifikasi lonceng (porsi subscriber yang mengaktifkan semua notifikasi), penonton baru vs kembali, jam penonton online, demografi umur/jenis kelamin/lokasi/bahasa, dan video serta channel lain yang ditonton penonton kita.
- Jam penonton online hanya dipakai bila datanya cukup; kartu "Data tidak cukup" berarti jam terbaik belum ada dasarnya. Jam 07.00 dan 18.50 yang dipilih Kings diuji dari angka, bukan dipercaya membabi buta.

### Tab Content (per jenis konten)

- Chip Semua, Video, Shorts, Live, Postingan membandingkan jenis konten dalam satu tempat, menyesuaikan jenis yang kita posting.
- Chip Video dan Live: penayangan, impresi, CTR, rata-rata durasi tonton, video teratas, cara penonton menemukan (istilah pencarian YouTube, saran, playlist yang memuat video kita, situs/aplikasi eksternal), momen kunci retensi.
- Chip Shorts: penayangan, suka, subscriber, Shorts teratas, sumber trafik (Feed Shorts, eksternal, pencarian), dan bagian Remix.
- Chip Postingan: impresi postingan dan kinerja per jenis (gambar, polling, teks). Ini alat menilai auto posting Komunitas Kings: polling dan gambar dibandingkan dari impresinya.
- Chip Semua: rincian penayangan, cara penonton menemukan kita, dan Remix, untuk memutuskan jenis konten berikutnya. Keputusan tetap memakai gerbang mutu dan target tetap menonton minimal 60%, bukan sekadar jenis yang paling banyak penayangannya.

### Analytics di aplikasi YouTube utama dan Studio mobile

- Aplikasi utama: profil, Channel Anda, Analytics. Metrik semua konten plus chip Video/Shorts/Live, Shorts dan video teratas, bagian Remix teratas, wawasan penonton, channel dan video lain yang ditonton penonton kita.
- Per Shorts di aplikasi utama: penayangan, suka, komentar, bagikan; penayangan dan perubahan subscriber dari waktu ke waktu; retensi penonton termasuk loop di atas 100% berarti ditonton berulang; sumber trafik. Angka loop di atas 100% adalah bukti payoff dan akhir menyambung awal bekerja.
- Remix: Shorts orang lain yang memakai sebagian konten kita. "Penayangan remix" gabungan penayangan semua Shorts yang memakai konten kita; "total remix" jumlahnya. Konten kita yang paling banyak diremix menunjukkan potongan yang dianggap orang menarik.
- Studio mobile Analytics sama strukturnya dengan desktop (Overview, Reach, Engagement, Audience, Revenue bila YPP) dan tiap kartu bisa diketuk untuk ganti rentang tanggal. Dasbor mobile membandingkan video terakhir dengan kinerja biasanya termasuk CTR dan rata-rata durasi tonton.

### Advanced Mode (mode lanjutan, desktop)

- Masuk dari Analytics lalu Mode Lanjutan, atau tombol Lihat Selengkapnya pada kartu mana pun.
- Pilih yang dianalisis: seluruh channel, video, playlist, atau grup konten buatan sendiri (Grup, Buat grup baru, beri nama, simpan). Grup berguna memisahkan seri Geography, video panjang, dan tipe uji lain.
- **Rincian (Breakdown)** mengelompokkan metrik, mis. per konten atau per sumber trafik. **Metrik** dipilih sendiri lewat pencarian/kotak centang/ikon tambah biru. **Filter** mempersempit data, mis. geografi wilayah tertentu atau judul tertentu; bisa banyak filter sekaligus.
- **Tambah Perbandingan**: bandingkan metrik, konten, periode lawan periode, atau tahun lawan tahun; tampil dua kolom dan dua warna grafik.
- Laporan sering dipakai bisa disimpan (ikon simpan) dan dibuka lagi dari menu atas Mode Lanjutan; ada laporan siap pakai seperti kinerja 24 jam pertama. Ekspor ke Google Sheets atau CSV dari tombol unduh.
- Laporan layar akhir dan kartu ada di sini: Mode Lanjutan, Lainnya, laporan elemen layar akhir atau jenis elemen layar akhir.
- Aturan pakai: audit menyeluruh pra-produksi memakai Advanced Mode untuk membandingkan format dan sumber trafik antarperiode, bukan menebak dari satu kartu. Angka Studio yang berlaku bila berbeda dengan alat metadata pihak ketiga.

### Ask Studio

- Asisten AI di dalam Studio desktop (ikon Ask Studio di navigasi atas, untuk kreator yang memenuhi syarat) yang menjawab dari data channel sendiri: ringkasan kinerja, ide dari komentar video, cara penonton menemukan konten. Riwayat percakapan tersimpan.
- Pertanyaan spesifik memberi jawaban lebih tajam daripada "ceritakan channel saya": sebut video dan perbandingannya, mis. kinerja video ini dibanding upload sebelumnya, tema komentar terbanyak di video terakhir.
- Aturan pakai: Ask Studio bahan tambahan audit, bukan pengganti membaca angka sendiri. Jawabannya diperiksa ke tab Analytics sebelum dijadikan keputusan; jangan mengutipnya sebagai fakta resmi algoritma.

## 3. Editor Trim & Cut (potong tanpa upload ulang)

- Editor video Studio desktop memotong awal, tengah, atau akhir video yang sudah tayang **tanpa upload ulang**: URL, jumlah penayangan, dan komentar tetap sama. Jalur: Studio, Konten, pilih video, Editor, Pangkas & potong.
- Kotak biru menentukan bagian yang dipertahankan; seret ujungnya untuk memangkas awal/akhir. "Potongan baru" membuat kotak merah untuk membuang bagian tengah; bisa banyak potongan, waktu persis bisa diketik. Pratinjau sebelum simpan; urungkan/ulangi, ikon pensil/sampah untuk mengubah atau menghapus potongan, Buang perubahan untuk batal.
- Sesudah tersimpan dan tayang pun masih bisa dikembalikan ke video asli dari menu titik tiga editor.
- Aturan pakai untuk Hozin Wate: ini alat perbaikan bedah, bukan pengganti QC sebelum publik. Versi cacat yang belum publik tetap dihapus dan diganti versi bersih private dulu. Untuk video yang sudah publik, memotong bagian rusak lewat editor lebih baik daripada hapus-upload ulang yang menghilangkan jam tonton dan komentar; keputusan perubahan kemasan/isi tetap sesudah data cukup dan satu variabel sekali jalan, kecuali kerusakan teknis yang jelas.

## 4. Layar akhir (end screen)

- Layar akhir tampil di **5–20 detik terakhir** video, untuk mempromosikan video lain dan mengajak subscribe. Syarat video minimal 25 detik; tidak tersedia untuk video "dibuat untuk anak", web mobile, dan aplikasi YouTube Music. Ini fitur video panjang, bukan Shorts.
- Dipasang saat upload di langkah Elemen video, atau sesudahnya lewat Studio, Konten, pilih video, opsi layar akhir di halaman detail.
- Elemen yang tersedia: **Video** (upload terbaru, video pilihan sendiri, atau "Terbaik untuk penonton" pilihan YouTube), **Playlist** publik, **Subscribe**, **Channel** lain dengan pesan khusus, dan **Link** eksternal khusus YPP. Maksimal empat elemen.
- Waktu tampil diatur seret bilah biru di linimasa atau ketik kode waktu; posisi elemen diseret di pratinjau, ada kisi dan snap untuk kerapian. Periksa pratinjau agar elemen tidak menutupi visual penting. Urungkan/ulangi/sampah untuk mengubah, lalu Simpan.
- Kinerjanya dibaca di Analytics Mode Lanjutan, laporan elemen layar akhir; di tab Engagement per video ada rasio klik elemennya.
- Aturan pakai untuk Hozin Wate: outro video panjang dirancang sejak naskah dengan ruang kosong untuk elemen layar akhir, jangan sampai teks outro bertabrakan dengan kotak video. Isi baku: satu video Geography berikutnya yang paling nyambung (pilihan sendiri, bukan asal terbaru), satu playlist Geography, dan Subscribe. Arahkan narasi outro menyebut video berikutnya itu secara spesifik. Jangan mengisi empat elemen penuh sampai sesak; dua-tiga elemen yang jelas lebih baik. Layar akhir tidak menggantikan hook dan retensi; ia hanya memanen penonton yang sudah betah sampai akhir.

## 5. Uji A/B judul dan thumbnail

- Fitur resmi menguji sampai **tiga** judul, tiga thumbnail, atau tiga kombinasi judul+thumbnail. Jalur: Studio desktop, halaman detail video, ikon di bagian Judul atau Thumbnail; pilih jenis uji; judul maksimal 100 karakter; klik Selesai.
- Hanya untuk **video panjang publik**; uji mulai saat video dipublikasikan. Tidak bekerja untuk video dibuat untuk anak, penonton dewasa, atau live.
- YouTube menampilkan pilihan secara merata ke penonton dan memilih pemenang dari **pangsa waktu tonton** terbesar, bukan klik semata. Status dan sisa waktu dilihat dari "Lihat laporan uji" di halaman detail; uji bisa dihentikan dan pemenang dipilih manual kapan pun.
- Hasil bisa beberapa jam sampai sekitar dua minggu. Makin beda pilihannya dan makin banyak impresi, makin cepat selesai. Label "Pemenang" berarti hasil signifikan secara statistik dan YouTube otomatis memasangnya; "Berkinerja Sama" berarti semua pilihan mirip dan pilihan pertama yang dipakai. Uji baru menghapus eksperimen lama.
- Saran resmi: judul dan thumbnail bekerja sebagai tim membantu penonton paham isi, bukan sekadar memancing klik. Uji kombinasi judul+thumbnail, mulai dari sejumlah kecil video lama untuk panduan awal lalu video baru yang paling berarti. Variasikan komposisi tata letak, latar, teks, posisi objek. Gambar seimbang dengan titik fokus, kontras tinggi terbaca di mode terang dan gelap, teks sedikit kata, perhatikan latar dan ruang kosong.
- Aturan pakai untuk Hozin Wate: ini alat resmi pengganti ganti-ganti thumbnail panik. Kemasan dikunci 48 jam pertama; bila sesudah data cukup CTR video panjang lemah, jalankan uji A/B satu variabel yang jelas beda (mis. teks thumbnail pertanyaan lawan angka) dan catat tanggal serta hasilnya. Di channel sekecil kita impresi sedikit, jadi hasil bisa lama atau "Berkinerja Sama"; itu data juga, jangan memaksa kesimpulan. Thumbnail uji tetap full hook buatan sendiri, sesuai judul dan isi, tidak membingungkan. Penanda AI tidak disentuh saat memasang uji.

## 6. Komentar: balas, saring, moderasi, jeda

### Menemukan dan membalas

- Urutan bawaan Paling relevan mengangkat percakapan yang mungkin ingin kita tanggapi, mis. pertanyaan. Pilihan lain: Komentar teratas dan Terbaru dulu. Urutan dan filter pilihan bisa disimpan sebagai bawaan dan tersinkron desktop-mobile; urutan Teratas tidak bisa disimpan sebagai bawaan.
- Filter: kata kunci, status subscriber, jumlah subscriber pengomentar, dan status respons (Belum direspons, Sudah direspons, Balasan baru untuk respons kita). Filter belum direspons adalah antrean kerja harian.
- Balas langsung dari tombol Balas; ikon hati menandai komentar disukai kreator dan penonton bisa menerima notifikasi; sematkan komentar sendiri untuk klarifikasi, pertanyaan pilihan, atau menggoda momen, atau sematkan komentar penonton yang menonjol untuk mengatur nada komunitas. Komentar tersemat paket hook Kings dipasang sesuai jadwal yang ia setujui.

### Moderasi pencegahan

- Bawaan upload komentar: Studio, Setelan, Moderasi Komunitas, Kontrol Konten, "Komentar pada video dan postingan baru": hidup/mati, dan ketegasan filter **Tidak ada** (tidak ada yang ditahan), **Dasar** (menahan yang berpotensi tidak pantas), **Ketat** (menahan lebih luas), atau **Tahan semua komentar**. Berlaku massal ke video lama lewat tab Video, pilih video, Edit, Komentar.
- **Daftar kata terblokir** di Setelan Moderasi Komunitas: komentar berisi kata/frasa itu ditahan di Studio untuk ditinjau.
- **Moderator komentar**: Moderator Standar bisa menghapus komentar dari tampilan publik (masuk tab Ditahan untuk keputusan akhir kita) dan menyembunyikan pengguna, tidak bisa mengubah setelan seperti kata terblokir. Moderator Pengelola punya semua izin Standar plus mengelola kata terblokir dan Moderator Standar. Ditunjuk lewat Setelan, Moderasi Komunitas, Manajemen Pengguna, masukkan URL channel-nya.
- Tindakan per komentar: hapus komentar beserta balasannya, sembunyikan pengguna dari channel (komentar berikutnya tidak tampil publik), atau laporkan ke YouTube untuk ditinjau pelanggaran Pedoman Komunitas. Menghapus sendiri menyembunyikan seketika; melaporkan membantu peninjauan platform.
- Aturan Kings: balas sesuai konteks; haters dibalas tegas percaya diri tetap berkelas, kekeh mode serius lebih keras, berlebihan disembunyikan dan diblokir dari channel. Antrean komentar ditahan masuk daftar cek mandiri; moderasi standar bawaan upload diverifikasi menyala pada cek Studio, karena filter itulah yang menahan spam promosi diri dan sub4sub.

### Jeda komentar (Pause comments)

- Setelan opsional mencegah komentar baru pada video atau Shorts **tanpa menghapus komentar yang sudah terbit**. Penonton melihat pesan komentar dijeda dan tetap bisa membaca komentar lama.
- Dari HP: halaman tonton video/Shorts, bagian Komentar, ikon roda gigi, Komentar, Jeda. Dari Studio desktop dan mobile: halaman detail video, Opsi lainnya, Komentar.
- Aturan pakai: alat istirahat saat komentar membanjir atau serangan spam, bukan alat menghindari kritik. Komentar tersemat dan pertanyaan pilihan tetap jadi mesin komentar; jangan menjeda video yang sedang mengandalkan jawaban penonton kecuali Kings memerintahkan.

## 7. Copyright Match Tool

- Alat menemukan video yang sama atau sangat mirip dengan konten asli kita memakai teknologi pencocokan yang sama dengan Content ID, lebih sederhana dikelola. Akses lewat tiga jalan: anggota YPP, persetujuan aplikasi Copyright Management Tools, atau pernah menghapus video lewat formulir permintaan penghapusan hak cipta.
- Anggota YPP/persetujuan aplikasi: alat memindai upload ulang penuh semua video kita di channel lain, termasuk publik, tidak publik, dan private; patokannya tanggal upload paling awal, jadi penting kita yang pertama mengupload. Jalur formulir: hanya memindai kecocokan video yang pernah dimintakan penghapusan.
- Hasil dilihat di Studio, Hak Cipta, tab Kecocokan. Tidak ada tab berarti belum memenuhi syarat atau belum ada kecocokan. Tiap kecocokan menampilkan penayangan, tanggal upload, subscriber pengupload, dan persen kemiripan; bisa disaring dari penayangan atau subscriber pengupload. Alat ini mencari kecocokan penuh atau nyaris penuh; klip pendek mungkin tidak muncul.
- Kecocokan belum tentu pelanggaran. Wajib meninjau tiap video dan mempertimbangkan penggunaan wajar (fair use) dan pengecualian lain sebelum meminta penghapusan.
- Tiga tindakan: **Arsipkan** (kecocokan pindah ke tab Arsip, video orang tidak terpengaruh), **Minta penghapusan** (formulir penghapusan; terjadwal memberi pemberitahuan tujuh hari ke pengupload, standar meminta penghapusan segera sesudah divalidasi; ada opsi mencegah salinan video kita diupload lagi secara otomatis), atau **Hubungi channel** (email pemberitahuan siap pakai yang menyertakan alamat email kita; riwayatnya di tab Pesan). Arsip/penghapusan bisa massal dengan kotak centang. Status permintaan dilacak di tab Permintaan penghapusan; sesudah Selesai, Lihat kecocokan menampilkan kecocokan lanjutan konten itu. Notifikasi lonceng memberi tahu kecocokan baru.
- Penyalahgunaan, termasuk sengaja atau berulang menyalahgunakan proses penghapusan, bisa menghilangkan akses fitur atau mengakhiri akun/kemitraan.
- Aturan pakai untuk Hozin Wate: sebelum monetisasi alat ini mungkin belum tersedia kecuali lewat formulir penghapusan; jangan menjanjikan pemindaian yang belum ada. Bila ada yang mengupload ulang video Geography kita penuh, tinjau dulu, utamakan hubungi channel atau penghapusan terjadwal untuk yang jelas-jelas salinan, dan catat tindakannya. Isi kita riset sendiri dan citra berlisensi jelas adalah modal klaim yang bersih.

## 8. Deteksi kemiripan wajah (Likeness Detection)

- Alat di Studio, tab Deteksi konten, subtab Kemiripan: menemukan video AI yang memakai wajah kita tanpa izin, untuk dimintakan penghapusan pelanggaran Pedoman Privasi dan mencegah penonton disesatkan soal siapa kita dan apa yang kita dukung.
- Syarat: berumur 18 tahun ke atas, hanya Pemilik Channel atau peran Manajer yang bisa memasang, dan alat ini bekerja paling baik untuk kreator yang rutin tampil di kamera karena ia mencari wajah yang muncul di video channel. Tiap orang yang tampil memasang sendiri-sendiri.
- Pemasangan sekali: beri izin teknologi biometrik, lalu verifikasi identitas lewat kode QR di HP: foto kartu identitas pemerintah dan video selfie singkat mengikuti gerakan di layar. Verifikasi butuh beberapa hari.
- Hasil deteksi menampilkan judul, channel pengupload, tanggal, penayangan; sebagian ditandai prioritas tinggi. Tombol Tinjau menunjukkan segmen kemiripan. Tiga pilihan: permintaan penghapusan kemiripan (konten ubahan/sintetis melanggar privasi), permintaan penghapusan hak cipta (upload ulang konten asli; pertimbangkan penggunaan wajar dulu), atau arsipkan. Formulir kemiripan menanyakan negara, untuk diri sendiri atau orang lain, apakah suara kita ada, dan keterangan pemakaian; hasil dikabarkan lewat email. Tidak semua konten dihapus; parodi/satira ikut ditimbang. Tidak ada hasil berarti belum ditemukan pemakaian tanpa izin, alat tetap bekerja di belakang.
- Opsional dan bisa berhenti kapan pun dari Kelola Deteksi Kemiripan; data yang dikumpulkan untuk alat ini dihapus dari sistem YouTube.
- Aturan pakai untuk Hozin Wate: channel kita faceless dan Kings tidak tampil wajah, jadi alat ini sekarang tidak relevan dan tidak dipasang. Verifikasi identitas dan data biometrik hanya keputusan Kings sendiri, tidak pernah dilakukan atas namanya. Bila nanti ada wajah tetap yang tampil, baru tawarkan.

## 9. Keamanan dan pemulihan channel diretas

Tanda channel mungkin dibobol: perubahan yang tidak kita buat (foto profil, nama, deskripsi, setelan email), video upload bukan milik kita, pesan aneh dari email, perubahan akun AdSense. Channel terhubung ke Akun Google; channel diretas hampir selalu berarti salah satu Akun Google terkait ikut bobol.

Urutan pemulihan resmi:

1. Bantuan langkah demi langkah personal lewat asisten chat di artikel Pusat Bantuan "Memulihkan channel YouTube yang diretas".
2. **Amankan Akun Google.** Masih bisa masuk: segera ganti kata sandi baru yang kuat dan belum pernah dipakai, buka myaccount.google.com/security, hapus perangkat masuk yang tidak dikenal, periksa verifikasi dua langkah, passkey, dan setelan pemulihan dari ubahan peretas. Tidak bisa masuk: g.co/recover, masukkan email channel, usahakan dari perangkat, peramban, dan lokasi yang biasa dipakai; jawab pertanyaan verifikasi sebaiknya jangan dilewati, tebakan terbaik lebih baik daripada kosong dan tebakan salah tidak mengunci proses. Sesudah pulih, atur ulang kata sandi dan aktifkan passkey.
3. Orang lain yang membantu mengelola channel juga mengamankan Akun Google mereka dengan langkah sama; cabut akses mereka sampai akunnya dipastikan aman, karena akun manajer yang bobol bisa membobol channel.
4. **Bersihkan channel.** Periksa izin channel (Studio, Setelan, Izin), hapus siapa pun yang tidak dikenal atau tidak lagi perlu akses. Hapus video upload peretas agar tidak menimbulkan teguran Pedoman Komunitas/hak cipta. Periksa privasi video, pastikan video private/tidak publik tidak dijadikan publik. Kembalikan nama, banner, foto profil, deskripsi, dan tautan yang diubah.
5. Channel dihentikan karena ulah peretas: sesudah Akun Google pulih, periksa email pemberitahuan YouTube berisi keterangan channel dibobol dan cara mengajukan banding penghentian.
6. Pencegahan: pindai malware dengan antivirus atau Perlindungan Jelajah Aman yang Ditingkatkan di Chrome; kata sandi kuat dan verifikasi dua langkah untuk semua yang punya akses; opsi pemulihan email/nomor telepon; tinjau izin channel berkala dan hapus yang tidak perlu.

Aturan pakai: langkah kata sandi, pemulihan, dan verifikasi hanya Kings sendiri. Tugas Dosis bila ada tanda bobol: laporkan tanda persis yang terlihat, jangan mengubah apa pun yang bisa menghapus bukti sebelum Kings memutuskan, bantu daftar pembersihan sesudah akun aman. Pencegahan rutin masuk audit: izin channel ditinjau, tidak ada akses asing, status akun bersih.

## 10. Podcast RSS (audio saja)

- Kreator podcast audio bisa mengirim umpan RSS ke YouTube; episode dibuatkan video gambar statis dari sampul acara/episode dan tersedia di YouTube serta YouTube Music. Episode baru di umpan otomatis diupload atas nama kita dan subscriber yang memenuhi syarat diberi tahu. Tidak ada syarat subscriber, tetapi perlu akses fitur lanjutan (cek di Studio, Setelan, Channel, Kelayakan fitur).
- Pemasangan: Studio, Buat, Podcast baru, Kirim umpan RSS, setujui Ketentuan, masukkan URL umpan, verifikasi kepemilikan dengan kode yang dikirim ke email umpan. Pilih upload episode lama semua/sejak tanggal tertentu/tidak sama sekali; episode lama masuk private dan subscriber tidak diberi tahu sampai podcast diterbitkan dan episode baru datang. Setelan promosi berbayar bawaan bisa dicentang; konten podcast tidak boleh berisi iklan, tetapi promosi berbayar bacaan pembawa acara/sponsor/dukungan boleh asal dinyatakan, dan penonton diberi tahu.
- Simpan menyelesaikan pemasangan tanpa memublikasikan apa pun. Terbitkan dari tab Podcast sesudah semua episode selesai diupload dan pemeriksaan hak cipta beres; subscriber tidak diberi tahu saat penerbitan awal, hanya episode baru berikutnya.
- Edit detail acara dari ikon pensil tab Podcast, termasuk memutus umpan dan visibilitas bawaan upload baru. Perubahan episode dari umpan (judul, deskripsi, tanggal rilis) tersinkron ke YouTube; edit khusus YouTube bisa dilakukan di halaman detail dan dikembalikan ke nilai RSS dari menu titik tiga, Lihat status sinkronisasi, Kembalikan ke RSS. Podcast yang sudah ada bisa disambungkan ke umpan dari Konten, Podcast, pensil, Setelan RSS, Sambungkan ke umpan RSS; atur tanggal upload sesudah episode terakhir agar tidak dobel.
- Batas: YouTube tidak menyebarkan podcast ke platform lain; perubahan detail acara dari umpan tidak otomatis tersinkron; berkas audio yang diupload ulang ke umpan tidak otomatis diperbarui, pakai menu titik tiga halaman detail, Upload ulang dari umpan RSS.
- Aturan pakai untuk Hozin Wate: belum ada podcast Kings dan ini bukan janji channel Geography. Jangan memasang umpan apa pun tanpa perintah Kings dan kepemilikan umpan yang jelas. Bila nanti ada seri audio tempat aneh, jalur ini mengupload sekali untuk banyak platform.

## 11. Creator Awards

- Penghargaan subscriber: Perak 100 ribu, Emas 1 juta, Berlian 10 juta, Berlian Merah 100 juta. Sesudah tonggak tercapai YouTube meninjau kelayakan dulu, bisa sampai 10 hari; belum ada notifikasi berarti kemungkinan masih ditinjau. Penghargaan atas kebijakan YouTube.
- Syarat: negara memenuhi syarat, channel aktif upload dalam 6 bulan terakhir, tidak ada pelanggaran Pedoman Komunitas dalam 365 hari terakhir, patuh Ketentuan Layanan, tidak ditangguhkan dari YPP, channel tidak dihentikan dan tidak terhubung akun yang dihentikan, tidak ada konten menipu/spam/penipuan, konten utama orisinal. Channel yang berfokus kompilasi, campuran, kurasi, atau pemakaian berat konten/karakter berhak cipta orang lain bisa tidak memenuhi syarat.
- Penukaran: kode penukaran dikirim lewat email dan banner Studio; masukkan di societyawards.com/youtubeawards, tulis nama channel seperti yang ingin tampil, isi info pengiriman, Pesan sekarang. Brasil dan India diminta info tambahan seperti ID pajak untuk bea cukai. Email konfirmasi pesanan seharusnya datang dalam 5 menit, periksa spam bila tidak ada. Pengiriman sekitar 2–3 minggu sesudah penukaran, ada email konfirmasi pengiriman dan nomor pelacakan dari perusahaan pengiriman.
- Pakai nama resmi lengkap untuk info pengiriman; bea dan pajak bea cukai tanggung jawab penerima; wajib membalas permintaan dokumen/info perusahaan pengiriman, kalau tidak penghargaan bisa kembali atau hilang dan pengganti mungkin harus dibeli.
- Kode hilang atau cek kelayakan: halaman dukungan mandiri Pusat Bantuan "Mendapatkan Penghargaan Kreator YouTube", masuk, konfirmasi akun channel, pahami syarat, masukkan URL channel; hasilnya belum memenuhi syarat, masih ditinjau, atau kode penukaran diberikan.
- Satu penghargaan gratis per channel per tonggak; tambahan bisa dibeli lewat youtubecreator@societyawards.com dari email channel, mungkin ditinjau lagi. Penghargaan buatan tangan bisa punya ketidaksempurnaan kecil; kerusakan besar hubungi Society Awards. Belum sampai: periksa pelacakan dan dokumen bea cukai dulu, lalu perusahaan pengiriman, terakhir dukungan kreator.
- Aturan pakai: tonggak terdekat 100 ribu subscriber masih jauh dari 701; bagian ini pengetahuan saja. Syarat orisinalitasnya menguatkan arah kita: konten riset sendiri, bukan kompilasi dan kurasi. Kode penukaran dan info pengiriman adalah data pribadi Kings, tidak dicatat di skill atau repo.

## 12. Daftar cek operator Hozin Wate

Sebelum publik video panjang:

- [ ] Video private/terjadwal sesuai perintah Kings, thumbnail full hook buatan sendiri terpasang, judul sesuai isi.
- [ ] Outro menyisakan ruang layar akhir; elemen layar akhir terpasang (video Geography berikutnya, playlist, Subscribe) dan pratinjau tidak menutupi visual penting.
- [ ] Kolom Pemberitahuan kosong atau pemberitahuannya dipahami dan dilaporkan.
- [ ] Penanda AI tidak disentuh; live tidak disentuh.

Cek jam pertama dan audit pra-produksi:

- [ ] Dasbor: video terakhir lawan kinerja biasanya dan peringkat 10 terakhir.
- [ ] Shorts dibaca tetap menonton dan rata-rata durasi tonton, target tetap menonton minimal 60%; video panjang dibaca CTR dan retensi.
- [ ] Tab Content membandingkan Video/Shorts/Live/Postingan; sumber trafik dibaca sebelum menyimpulkan.
- [ ] Komentar belum direspons dan antrean ditahan diperiksa; komentar tersemat sesuai paket hook.
- [ ] Notifikasi Studio semua tab dibaca saja; status akun dan kolom Pemberitahuan bersih.
- [ ] Kemasan dikunci 48 jam pertama; perubahan sesudah data cukup, satu variabel, dicatat tanggalnya. Uji A/B resmi dipakai untuk judul/thumbnail video panjang, bukan ganti panik.
- [ ] Ask Studio hanya bahan tambahan; keputusan dari angka Analytics sendiri.

## Sumber

Playlist resmi YouTube Creators "YouTube Tools": https://www.youtube.com/playlist?list=PLpjK416fmKwSdokD9WaF2tM8jAQwQCYih

20 video yang ditranskrip 2026-12-29 dengan `~/workspace/tools/transkrip/transkrip.py` (12.354 kata; teks bersih dan bedah struktur di `~/workspace/tools/transkrip/hasil/`):

1. NEW: Pause Comments — https://www.youtube.com/watch?v=zVreZT1iFhg
2. How to Trim & Cut Your Videos with the Video Editor in YouTube Studio — https://www.youtube.com/watch?v=2k_vGifQv78
3. End Screens for your Videos — https://www.youtube.com/watch?v=2Te4-B1wHAI
4. Analytics in YouTube Studio — https://www.youtube.com/watch?v=J1t34uTT0iA
5. Analytics in the YouTube App — https://www.youtube.com/watch?v=N43y-I6rVNU
6. How to Use the YouTube Studio Mobile App — https://www.youtube.com/watch?v=S0FQuVjxtvE
7. Navigating YouTube Studio — https://www.youtube.com/watch?v=Ygpx7FcLKAY
8. Content Tab in Analytics — https://www.youtube.com/watch?v=nuC5iwpNgIE
9. YouTube Studio Mobile Analytics — https://www.youtube.com/watch?v=t9eI-W9OeWo
10. How to Upload Audio-first Podcasts to YouTube with RSS Feeds — https://www.youtube.com/watch?v=zrb327agiDE
11. YouTube Creator Awards — https://www.youtube.com/watch?v=P1tj-w4lBjs
12. How to use the Copyright Match Tool — https://www.youtube.com/watch?v=R_zXuVReajA
13. Advanced Mode in YouTube Studio — https://www.youtube.com/watch?v=Wq4-GNQ7H6M
14. Recover a Hacked Channel — https://www.youtube.com/watch?v=8m-KOxaaBvU
15. A/B testing on YouTube — https://www.youtube.com/watch?v=jKRiib3Xzoo
16. Likeness Detection on YouTube — https://www.youtube.com/watch?v=UcZth960DqM
17. YouTube Comments: Replying, Filtering and Moderating — https://www.youtube.com/watch?v=6AcAk5Hnau4
18. Ask Studio — https://www.youtube.com/watch?v=V-D5wumXO8Y
19. The Content Tab in YouTube Studio — https://www.youtube.com/watch?v=8P-PxmECoFI
20. Content Tab in YouTube Studio (mobile) — https://www.youtube.com/watch?v=HfTNKS49KAM

Skill terkait: `yt_channel_growth` (audit dan pertumbuhan), `pipeline_konten_auto` (produksi), `shorts_berhenti_scroll` dan `storytelling` (gerbang mutu), `geography_videos` (format utama).
