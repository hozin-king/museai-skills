# Review

Melihat adalah bagian dari membuat. Animasi yang tidak pernah dilihat frame demi frame biasanya punya satu hal yang jelas salah, dan user menemukannya di detik pertama.

## Pemeriksaan still (setelah langkah 4, untuk setiap key frame)

Buka setiap still dalam ukuran penuh, lalu jawab dengan jujur. Nilai 0 (tidak ada), 1 (lemah), 2 (disutradarai).

| Cue | Pertanyaan | Nilai 2 terlihat seperti |
|---|---|---|
| LIGHT | Bisakah saya menunjuk sumber cahayanya? Ada tiga tingkat terang yang jelas? | sisi terang, sisi bayangan dan bayangan jatuh cocok di semua benda; subjek memegang kontras terkuat |
| TEXTURE | Adakah yang cuma satu warna polos di zoom 100%? | saya bisa menyebut material setiap permukaan |
| DEPTH | Ada berapa lapisan, dan apakah saling menutupi? | latar depan, subjek, latar belakang; yang jauh lebih pucat; fokus di subjek |
| EFFECTS | Apakah udaranya hidup, dan tetap tenang? | ada sesuatu di udara, tampilan lensa lembut, tidak ada yang menarik mata dari subjek |
| CLARITY (kejelasan) | Kecilkan still jadi seperempat. Apakah subjeknya masih terbaca dalam satu detik? | ya, dan mata langsung jatuh ke sana |

Periksa juga ini, karena angka tidak pernah menangkapnya: teks terpotong atau tidak terbaca, subjek terpotong tepi frame, benda saling menembus, sesuatu melayang di atas tanah, wajah atau tangan yang terlihat salah, elemen yang sama berulang dengan pola yang kentara, hal penting tertutup tombol aplikasi HP (12% atas, 20% bawah).

Apa pun yang di bawah 2 untuk LIGHT atau CLARITY diperbaiki sebelum user melihatnya. Tunjukkan still dengan satu baris keterangan masing-masing tentang apa yang sedang dilihat user.

## Pemeriksaan akhir (langkah 7)

```
python scripts/check_animation.py renders/final.mp4 --out renders/check [--hits src/hits.json]
```

Skrip ini melapor dan menulis `report.txt`, `report.json` dan `sheet.jpg`:

| Temuan | Artinya | Yang dilakukan |
|---|---|---|
| frame hitam, putih atau kosong | render gagal atau ada lapisan yang hilang | cari frame-nya, perbaiki, render ulang rentang itu |
| kedipan (satu frame berbeda dari tetangganya) | loncatan, glitch satu frame, lapisan yang salah selama satu frame | lihat frame itu dan tetangganya |
| bagian beku | tidak ada yang berubah sama sekali | waktu mati: beri kehidupan atau potong |
| bagian minim gerak | hampir tidak ada yang berubah | wajar untuk hold di bawah satu detik; lebih lama dari itu butuh kamera yang melayang pelan atau partikel |
| titik potong | tempat shot berganti | bandingkan dengan daftar shot; potongan yang tidak direncanakan berarti loncatan atau glitch |
| rentang nada, detail | petunjuk untuk LIGHT dan TEXTURE | rentang sempit atau detail sangat rendah di semua frame layak dilihat lagi; ini petunjuk, bukan vonis |
| audio: tidak ada, awal sunyi, clipping, loudness | cue suara | lihat `sound.md` |
| hits | setiap aksi dibandingkan puncak suara terdekat | selisih lebih dari satu frame: geser salah satunya |

Skrip keluar dengan kode 1 untuk kegagalan berat (frame kosong, video beku, ukuran salah). Laporan bersih tidak berarti animasinya bagus. Artinya hanya tidak ada yang rusak.

Lalu lihat:

1. **Contact sheet,** untuk melihat keseluruhan sekilas: apakah look-nya konsisten dari awal sampai akhir?
2. **Frame di sekitar setiap aksi** dalam ukuran penuh: telusuri persiapan, aksi, settle. Ambil dengan `ffmpeg -i final.mp4 -vf "select='between(n,40,60)'" -vsync 0 check/f_%03d.png`.
3. **Frame di kedua sisi setiap potongan.**
4. **Frame pertama dan terakhir.** Yang pertama adalah thumbnail; yang terakhir adalah yang tertinggal di layar.
5. **Tepi dan sudut** di 100%: bentuk setengah jadi, sambungan, ujung latar belakang.
6. Jalankan daftar periksa di akhir `principles.md`.

Nilai keenam cue sekali lagi pada karya yang sudah jadi. Cue gerak dan suara baru bisa dinilai sekarang.

## Memperbaiki

Perbaiki penyebabnya di adegan, render ulang hanya rentang yang terdampak kalau rutenya memungkinkan, lalu jalankan pemeriksaan lagi. Simpan render sebelumnya; beri nama baru untuk setiap render baru (`draft_02.mp4`) supaya user bisa kembali.

Saat user memberi catatan, perbaiki yang mereka sebut dan tidak lebih, lalu tunjukkan frame yang sama sebelum dan sesudah.

## Yang disampaikan ke user

Tiga bagian pendek:

1. **Apa ini:** filenya, durasi dan ukurannya.
2. **Pilihan yang kamu ambilkan untuk mereka:** look, kamera, suara. Satu baris masing-masing, supaya bisa diubah.
3. **Apa yang tidak kamu periksa.** Harus persis. Contoh umum: "Saya sudah melihat setiap key frame dan frame di sekitar setiap aksi, tapi saya tidak bisa menontonnya secara real time atau mendengar suaranya. Tolong putar sekali dan kabari kalau ada gerakan yang terlalu cepat atau suara yang terlalu keras."

Jangan pernah menulis "selesai" untuk sesuatu yang belum kamu lihat.
