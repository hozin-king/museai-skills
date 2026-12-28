# Pelajaran dari revisi satu episode

Gunakan angka di sini sebagai pembanding ketika mengarahkan cerita baru. Semua kata, karakter, peristiwa dan musik berasal dari proyek yang sedang dikerjakan. Jangan menjadikan jumlah klip lama sebagai kuota.

## Saat cerita terasa lambat

Pada satu produksi Inggris, naskah yang sama berisi 192 kata dan 15 klip. Revisi tercepat mempertahankan semua kata. Perbedaan kecepatan datang dari pemilihan bagian rekaman, jeda dan potongan gambar.

| Keputusan | Suntingan awal | Revisi cepat |
|---|---|---|
| Lama dan laju | 80 detik, 144 kata/menit | 51,67 detik, sekitar 223 kata/menit |
| Suara | 15 blok narasi | 48 potongan frasa dari rekaman yang sama |
| Gambar | 15 klip sumber | 36 shot dari 15 klip, rata-rata 1,44 detik |
| Teks | 78 kelompok caption | 192 caption satu kata |
| Ekspor | 30 fps | 60 fps |

1. Dengarkan setiap take dan cocokkan dengan teks. Periksa kata kecil, nama, bentuk lampau, kontraksi serta pengulangan. Jika satu take melewatkan frasa, gunakan bagian dari take lain yang benar. Periksa sambungan di headphone. Untuk kalimat yang sengaja diulang persis, pertimbangkan memakai ulang pembacaan terbaik.
2. Tandai satuan napas. Jeda terpanjang dalam jadwal revisi cepat sekitar 0,148 detik. Pertahankan jeda lebih panjang bila itu yang membuat lelucon atau emosi terbaca. Jangan memangkas bunyi awal atau akhir demi angka target.
3. Untuk merapatkan satu narasi panjang dengan waktu kata terukur, ikuti [langkah per frasa](pace.md). Untuk satu rekaman per blok, perender menyesuaikan tempo otomatis. Untuk beberapa frasa dari take berbeda, buat daftar sumber, waktu masuk dan keluar, target awal dan akhir, serta alasan pemilihan. Hitung faktor `atempo` dengan membagi durasi bagian sumber dengan durasi target ucapan. Sisakan jeda di luar pembagi. Uji dan ukur hasil setiap frasa. Gabungkan pada waktu mutlak ke WAV 48 kHz dan simpan sebagai `voice/narration.wav`. File ini mengambil prioritas atas take per blok.
4. Bila gerak sudah baik, potong kembali pada perubahan fokus. Sisipkan reaksi, bukti atau gerak kamera sederhana hanya ketika narasi memicunya. Wajah dengan ekspresi yang terbaca sering cukup sebagai satu shot. Periksa kontak sebelum mempercepat gambar.
5. Ukur ulang waktu seluruh kata dari hasil jadi. Ubah `start_frame` dan `end_frame` kedua shot yang berbatasan bersama-sama. Setelah mengubah durasi blok, periksa lagi audio. Jika satu kata muncul sebelum bukti visual, majukan aksi atau sesuaikan potongan sumber.

## Ketika angka, wajah dan caption bertabrakan

- Mulai dengan huruf putih tebal 84 px dan garis luar gelap. Pada 1080 × 1920, `caption_y: 0.68` sering aman. Pindahkan ke 0,20–0,23 saat wajah atau benda mengisi bawah. Coba 0,72–0,74 bila area atas berisi penghitung. Jaga margin samping sekitar 8% dan 20% bawah untuk antarmuka ponsel.
- Periksa setiap kemunculan, terutama ketika ukuran tokoh berubah. Kalimat berikutnya dapat membutuhkan posisi berbeda. Perender mengambil posisi shot pada awal kata. Sisipkan batas di antara kata bila perlu.
- Untuk angka di kepala atau dada, catat nilai **sebelum, saat dan setelah** tindakan. Nilai yang sengaja tetap adalah informasi penting. Biarkan penonton melihatnya. Gerakkan label dengan keyframe pada hasil crop akhir. Hentikan cue jika pemiliknya tertutup. Gunakan dua entri bersamaan untuk dua pemilik.
- Hindari membakar angka pada sumber video. Dengan memisahkan penghitung, narasi dan caption, perubahan nilai tidak perlu membuat ulang klip.

## Ketika musik mengganggu narator

1. Dahulukan berkas instrumental bersih terbaru yang dipilih pengguna, termasuk M4A. Jangan mengambil suara dari video referensi secara otomatis. Dengarkan apakah ada suara narator lama, gema vokal, efek asing atau gangguan pemisahan stem.
2. Salin musik yang diizinkan sebagai satu `music.*` di salinan episode baru. Mulai dengan tempo dan nada asli. Materi panjang dipotong sesuai durasi. Materi pendek diulang dengan transisi. Perender menargetkan musik sekitar 12 LU di bawah narator dan memudarkan bagian akhir hingga 0,87 detik.
3. Untuk pertanyaan atau momen emosional, gunakan [music_ducks](pipeline.md) di sekitar kata pemicu. Pilih durasi lewat pendengaran. Jika efek diperlukan, gunakan satu dentuman rendah pada saat aturan bekerja. Periksa apakah awal konsonan tetap jelas di speaker ponsel.
4. Perubahan musik saja tidak memerlukan generasi baru. Pakai ulang klip, ucapan, waktu kata, grafik dan shot yang telah disetujui. Render versi baru dan periksa ulang campuran serta puncak AAC. Bandingkan timing narasi dan gambar dengan versi sebelumnya.

## Pemeriksaan sebelum diserahkan

Baca angka hasil pengukuran pada ekspor yang sudah dikodekan. Buka lembar cuplikan 1 fps dan pembuka 4 fps. Lihat batas shot dan perubahan status dalam resolusi penuh. Uji akhir ke awal saat video berulang. Putar dari awal tanpa suara untuk memeriksa apakah penonton dapat membaca sebab dan akibat. Putar kembali dengan suara untuk memeriksa narator, sinkronisasi kata dan musik.

Simpan catatan singkat berisi versi, masalah, waktu terjadinya, bukti, perbaikan, pemeriksaan ulang dan bagian yang belum bisa dipastikan. Pemeriksaan struktur draf CapCut, pendaftaran di aplikasi, dan pemutaran aktual mempunyai status terpisah.
