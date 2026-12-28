# Pratinjau 3D lokal

Pakai untuk memeriksa urutan aksi, perubahan fokus, penempatan angka dan tempo sebelum memakai kredit. Setelah mengisi `plan.json` dan menjalankan `prepare`, jalankan dari direktori kerja dengan tujuan baru. Arahkan `SKILL` ke folder yang memuat `SKILL.md`.

```sh
python3 "$SKILL/scripts/town.py" preview episode --out preview-v1
```

Buka `preview-v1/preview.mp4` berukuran 540 × 960. Tambahkan `--mute` untuk melewati suara lokal. Jika suara tidak tersedia, video tetap dibuat tanpa suara. Waktu caption merupakan perkiraan. Semua klip pratinjau berada di `preview-v1/sources/clips/`, terpisah dari klip produksi. Gunakan folder baru untuk revisi.

## Arahkan pemeran

Mesin lokal menghitung bentuk 3D, bayangan, sendi bahu dan panggul di CPU menggunakan NumPy. Ia membuat klip H.264 270 × 480 pada 12 fps di satu latar kota. Gerak kamera dan teks ditambahkan saat penyuntingan. Tidak perlu Blender, GPU atau layanan daring.

- Urutkan `blocks[].character_ids` dengan tokoh aktif di depan. ID kedua tampil di kanan. ID berikutnya hanya dipakai dalam arahan produksi. Daftar kosong memperlihatkan kota tanpa tokoh.
- Tentukan `cast[].color` dengan warna baju seperti `"#EA6237"`. Urutan pemeran dalam `cast` menentukan tampilan rambut, warna kulit dan warna baju bawaan. Pertahankan urutannya.
- Isi `pose` dan `prop` pada **setiap shot** sesuai naskah. Aksi berlaku bagi tokoh pertama selama shot itu saja. Pertahankan `prop` yang sama pada shot berikutnya selama benda masih ada.

| Kolom | Nilai | Tampilan |
| --- | --- | --- |
| `pose` | `idle` (bawaan), `walk`, `jump` | Berdiri sambil bernapas, melangkah, melompat |
| `pose` | `wave`, `point`, `shock` | Melambai, menunjuk ke kanan layar, terkejut sambil mengangkat dua lengan |
| `prop` | `none` (bawaan), `coin`, `ball`, `box` | Tanpa benda, koin emas berputar, bola merah, kotak ungu |

Untuk kalimat “Koin terakhirku hilang!”, gunakan fragmen berikut pada dua shot berurutan. Pertahankan kolom waktu, blok dan gerak kamera yang sudah ada.

```json
[
  {"pose":"point","prop":"coin","action":"Ari menunjukkan satu koin emas."},
  {"pose":"shock","prop":"none","action":"Koin lenyap. Ari mengangkat kedua tangan."}
]
```

Benda berfungsi sebagai penanda di atas tokoh. Periksa tabrakan dengan angka dan teks. Deskripsi bebas di `action`, `scene` dan `description` dipakai untuk prompt produksi. Mesin pratinjau hanya menjalankan pilihan gerak dan benda di tabel. Jika ceritanya membutuhkan lokasi khusus, interaksi tangan atau kerumunan, jelaskan batas simulasi tersebut saat menunjukkan draf. Periksa lagi semua posisi pada klip produksi yang sesungguhnya.
