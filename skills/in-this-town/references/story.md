# Menyutradarai cerita dari naskah

Mulai dari naskah pengguna. Gambar tokoh, contoh video, lembar adegan, dan daftar properti bersifat opsional.
Bila pengguna hanya memberi teks, tentukan sendiri pemeran, tempat, arah gerak, tempo awal, dan bukti visual untuk akhir cerita.

## Baca dua kali

1. Simpan naskah asli terpisah. Simpan seluruh bagian lisan di `episode/source.txt`. Pertahankan bahasa, urutan, nama, angka, kutipan, sudut pandang, dan kalimat akhir.
2. Pada bacaan pertama, catat apa yang diinginkan tokoh, apa yang menghalangi, dan fakta apa yang baru boleh diketahui penonton di akhir.
3. Pada bacaan kedua, bedakan ucapan dari petunjuk panggung. Jangan ikut membacakan nama penutur, arahan kamera, atau penanda waktu.
4. Garisbawahi kata yang mengubah keadaan. Pasangkan masing-masing dengan gerakan atau benda yang membuktikan perubahan itu.
5. Baca kembali semua `blocks[].text` secara berurutan. Cocokkan dengan bagian lisan sumber, termasuk pengulangan yang disengaja.
6. Bila durasi permintaan terlalu pendek, hitung durasi yang menjaga teks dan tawarkan suntingan secara terpisah. Tunggu izin sebelum mengubah kata.

Untuk cerita tanpa aturan ajaib, cari hubungan sebab dan akibat yang memang ada. Dialog bisa bertumpu pada siapa yang mengetahui rahasia.
Cerita tanpa angka cukup memakai benda yang berpindah, bangku yang kosong, atau perubahan sikap.
Hindari menambahkan pembuka baku, promosi, lelucon, atau kejutan yang mengubah maksud penulis.

## Pilih cara mengungkapkan aturan

Lima pola berikut berasal dari pengamatan atas lima video vertikal berdurasi sekitar 40–66 detik.
Waktu menunjukkan letak peristiwa pada contoh. Tidak tersedia data retensi untuk menentukan pola terbaik.

| Kebutuhan naskah | Yang terlihat pada contoh | Cara menerapkannya |
|---|---|---|
| Kemenangan semu | Sekitar detik 24–27 tokoh lewat pintu, nilainya jatuh, lalu wajahnya berubah. Nilai berpindah ke orang lain. | Tunjukkan kedua pemilik sebelum dan sesudah. Kembalikan benda dari awal sebagai lelucon yang kini masuk akal. |
| Misteri | Dua orang makin serasi sampai gerakan kecil menumpahkan gelas sekitar detik 29–33. | Ulangi kebiasaan dua kali, rusak pola lewat benda yang sudah terlihat, lalu potong pada petunjuk yang bisa ditafsirkan. |
| Putaran ke pembuka | Kerumunan menyusut menjadi satu orang yang datang atas kemauan sendiri. Menjelang akhir peran bertukar. | Mulai lebar, mendekat saat pilihan terungkap, lalu cocokkan arah gerak terakhir dengan bingkai pertama. |
| Harga sebuah keuntungan | Nilai positif berganti tanda dan warna sekitar detik 24–26. Akibatnya justru menimpa orang terdekat. | Tunjukkan manfaat dahulu, sisipkan tanda bahaya, lalu beri waktu untuk melihat siapa yang terkena dampaknya. |
| Perdebatan | Dua wajah bergantian hampir tiap detik. Penambahan tepat satu angka menjawab pertanyaan di akhir. | Bedakan posisi penutur, tahan angka lama selama debat, perbarui sekali pada kata pemicu dan hentikan penjelasan. |

Jika ada acuan pengguna, catat waktu, tindakan, ukuran gambar, perubahan suara, dan alasan memilihnya.
Adaptasi ritme atau hubungan antarperistiwa dengan pemain dan latar orisinal. Hindari menyalin adegan, musik, suara, atau identitas visual.
Bila hanya ada deskripsi acuan, tandai pengamatan yang belum dapat diverifikasi. Analisis lokal sudah cukup untuk memulai.

## Bangun rasa ingin tahu

- Mulai dalam gerak pada bingkai pertama. Usahakan suara masuk sebelum 0,5 detik dan keanehan bisa dikenali dalam 1,5 detik.
- Beri satu contoh normal supaya penonton bisa meramalkan hasil berikutnya. Jika naskah memungkinkan, hadirkan tokoh utama pada seperlima awal.
- Setiap pengulangan harus mengubah sesuatu, misalnya jarak, jumlah, pihak yang dirugikan, atau peluang tokoh berhasil.
- Tanam satu petunjuk yang terlihat biasa. Periksa pantulan, bayangan, warna pakaian, nama, penghitung, dan efek suara agar rahasia tidak bocor.
- Urutkan penyebab, perubahan, lalu reaksi. Gambar lebar menjelaskan skala, gambar sedang menjelaskan hubungan, gambar dekat memperlihatkan bukti.
- Bedakan keberhasilan fisik dari syarat aturan. Bila angka menghitung janji, menyelamatkan sepuluh orang belum tentu menghasilkan sepuluh janji.
- Kembalikan satu benda, kalimat, atau gerakan dengan arti baru. Pertahankan bukti hingga kata terakhir, termasuk ketika narator tidak menjelaskannya.
- Jika naskah meminta ajakan bertindak, sediakan ruang dan waktu baca untuk kalimat aslinya setelah bukti terlihat.

## Pindahkan ke rencana produksi

Gunakan `episode/plan.json`. Satu blok mewakili satu klip sumber. Satu klip dapat menyediakan beberapa potongan di layar.

| Bagian | Isi yang perlu dipastikan |
|---|---|
| `blocks[].id`, `text` | Nomor stabil seperti `01` dan ucapan persis untuk bagian itu. Potong di batas frasa. |
| `source_seconds` | Lama bahan yang dibutuhkan agar gerakan selesai. Sisakan ruang potong di kedua sisi kontak penting. |
| `scene`, `character_ids` | Lokasi, cahaya, sisi masuk, posisi benda, aksi awal dan akhir, serta hanya tokoh yang hadir di gambar. |
| `shots[].block`, `action`, `move` | Hubungkan potongan ke ID blok. Sebut tindakan yang terlihat dan pilih gerak kamera yang menjaga bukti dalam bingkai. |
| `start_frame`, `end_frame` | Gunakan waktu pada hasil edit. Sambungkan batas antarpotongan tanpa celah atau pengulangan bingkai. |

Catat di arahan adegan siapa memiliki benda atau angka, keadaan awal dan akhir, kata pemicu, serta ruang kosong yang dibutuhkan.
Untuk tiap sambungan, cocokkan arah tatapan, tangan yang memegang benda, posisi kaki, dan sisi layar tempat tokoh keluar dan masuk.
Setelah bahan tiba, ukur kapan gerakan benar-benar terjadi. Isi `source_start` dan `source_end` dalam detik dari awal klip untuk memilih rentang yang memperlihatkan kontak hingga akibatnya.
Misalnya, detik 1,2–2,7 dari klip `03` dapat mengisi bingkai 240 sampai sebelum 330 pada hasil 60 fps, selama kedua batas ada dalam blok itu.
Pilih `hold` saat membuktikan ukuran, `push` untuk mendekati reaksi, `pull` untuk mengungkap skala, atau `left` dan `right` untuk mengikuti arah gerak.
Gerakan edit memangkas sebagian tepi gambar. Pastikan objek bukti tetap terlihat dan gerakan kamera sumber tidak saling melawan dengan gerakan edit.

### Dua pilihan tempo

- **Cepat.** Untuk bahasa Inggris, coba `jumlah kata tertulis × 60 / 223` detik. Hitung kontraksi dan kata berhubung sebagai satu.
  Pada satu produksi, 192 kata menjadi sekitar 51,7 detik, dengan 15 klip sumber dan 36 potongan atau rata-rata 1,44 detik per potongan.
  Angka itu berguna untuk menyusun draf. Pada bahasa lain atau teks penuh bilangan, ukur sampel ucapan terlebih dahulu.
- **Santai.** Coba 2,2–2,6 kata lisan per detik, sekitar 11–13 kata dalam lima detik. Beri jeda kecil setelah frasa penting.
  Hitung angka dan singkatan sesuai cara membacanya. Ukur kembali hasil rekaman sebelum menetapkan titik potong.

Untuk kedua tempo, rapatkan jeda antarfrasa lebih dahulu. Pertahankan napas yang mengubah makna dan konsonan terakhir.
Jika perlu, atur tempo per frasa sambil menjaga nada, lalu hitung ulang waktu kata. Hindari mempercepat seluruh video sekaligus.
Durasi bahan sumber dapat jauh melebihi durasi akhir. Pakai lama ucapan terukur untuk menentukan kapan penonton melihat akibatnya.

## Kunci siluet dan ruang

Gunakan tokoh balok 3D orisinal dengan enam bagian tubuh. Uji pose netral dari depan dan tiga perempat.

- Tanpa rambut, lebar sekitar empat satuan dan tinggi lima. Torso persegi 2 × 2, dua lengan 1 × 2, dua kaki 1 × 2 sejajar.
- Kepala silinder pendek lebih sempit daripada torso. Pakai mata titik, mulut sederhana, rambut geometris, dan warna pakaian yang mudah dibedakan.
- Putar balok utuh dari bahu atau panggul. Tangan berupa pita warna kulit di ujung lengan, sol berupa garis tipis. Periksa juga figuran.
- Saat berjalan, tahan kaki penopang di lantai. Saat menekan benda, ujung lengan menyentuh permukaan sebelum benda bergerak. Hindari jari, sendi tambahan, dan tembus benda.
- Jika ukuran berubah, pertahankan rasio dan gunakan tiang, ubin, atau kusen tetap sebagai pembanding. Jaga jarak kamera selama perubahan.
- Gunakan deskripsi fisik yang sama setiap kali ID tokoh muncul. Bedakan identitas tetap dari ekspresi, pose, dan keadaan pakaian yang memang berubah.
- Untuk benda penting, catat bentuk dari dua sisi, jumlah lubang atau gigi, arah engsel, pola kisi, dan siapa yang memegangnya. Cocokkan kembali setelah tiap potongan.

## Contoh orisinal untuk latihan

> Gerbang sekolah kami baru terbuka kalau dua orang menekan tombol bersama. Satu di dalam, satu di luar.
> Hari ini Ibu harus lembur di toko roti. Aku menekan tombolku sendirian. Lalu tombol satunya menyala.
> Di balik kaca buram ada bekas tepung. Ibu bahkan belum sempat melepas celemek.

Ika berambut bob hitam, berbaju jingga dengan satu garis putih, bercelana biru tua. Ibu memakai celemek nila dengan satu saku persegi dan rambut bersanggul.
Kaca buram bergeser ke kiri. Dua tombol bulat biru terpasang pada dua sisi tiang kanan yang tetap. Setiap tombol punya satu cincin lampu.

| Saat | Gambar yang dicari | Bukti pada hasil edit |
|---|---|---|
| Aturan | Sepasang murid dan penjemput menekan dari dua sisi, lalu kaca bergeser. | Tampilkan dua cincin menyala sebelum gerbang bergerak. |
| Hambatan | Gerbang sudah tertutup lagi. Dari sisi dalam, Ika sendirian di kiri. | Sisakan ruang di atas tiang. Jangan tampilkan sosok Ibu. |
| Tekanan pertama | Lengan kanan Ika menyentuh tombol dan bertahan. Kaca diam. | Bila memakai penghitung, ubah `0/2` menjadi `1/2` saat kontak. |
| Kejutan | Dari samping, tombol luar tertekan. Hanya ujung lengan terlihat. | Munculkan `2/2` setelah kontak kedua, kemudian gerakkan kaca. |
| Jawaban | Bekas tepung berbentuk persegi lewat bersama kaca. Ibu terlihat di baliknya. | Tahan saku celemek dan wajah lega Ika hingga kata terakhir. |

## Tiga lapisan untuk layar kecil

1. Simpan animasi bersih. Sediakan ruang kosong yang tetap aman ketika kamera atau kepala bergerak.
2. Tambahkan grafik cerita pada tahap edit. Kaitkan posisi dengan pemiliknya, lacak sepanjang gerak, dan matikan saat pemilik keluar.
   Gunakan tanda, bentuk, atau angka bersama warna. Periksa nilai tepat sebelum, saat, dan sesudah setiap pemicu.
   Untuk posisi bergerak, gunakan `keyframes` dengan `t` dalam detik sejak grafik muncul dan koordinat pusat `x`, `y` dari 0 hingga 1 relatif terhadap layar.
   Mulai grafik baru apabila nilai berubah atau kamera berpindah sudut. Hindari meluncurkan angka melintasi layar saat berganti potongan.
3. Cocokkan caption dengan ucapan final melalui `episode/words.json`. Untuk tempo cepat, coba satu kata per giliran dengan huruf kecil putih tebal bertepi hitam.
   Mulai di sekitar 68% tinggi dari atas. Geser bila menutup mulut, angka, atau titik kontak. Jaga margin samping sekitar 8% dan kosongkan 20% terbawah.

Pada 60 fps, upayakan setidaknya delapan bingkai per kata bila suara memungkinkan. Periksa selisih awal terhadap ucapan dalam toleransi 0,15 detik.
Kata “dua” mengikuti audio. Angka `2/2` mengikuti tindakan kedua dan boleh bertahan melewati banyak kata.
Putar sekali tanpa suara untuk memeriksa sebab dan akibat, kemudian dengarkan tanpa gambar untuk memeriksa keutuhan naskah.
