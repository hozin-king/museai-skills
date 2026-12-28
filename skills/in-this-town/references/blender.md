# Adegan Blender opsional

Gunakan hanya jika pengguna meminta adegan 3D lokal yang bisa disunting. Jalur Muse tidak perlu Blender. Prosedur ini menghasilkan satu adegan animasi dari arahan terstruktur dengan properti dan pose yang sama seperti [pratinjau lokal](animatic.md). Deskripsi bebas di prompt ditujukan ke model video. Susunan kota, maksimal dua pemeran per blok dan tiga jenis benda membatasi versi prosedural.

## Buat berkas baru

Validasi dahulu dengan `python3 "$SKILL/scripts/town.py" prepare episode`. Pakai nama keluaran baru. Skrip membangun mesh, kamera, panggung dan pencahayaan sendiri. Nomor bingkai Blender dimulai dari 1. Marker menunjukkan awal shot. Keyframe pada panggul, bahu, kepala, akar tokoh, properti dan kamera dapat disunting. Grafik dan caption tetap untuk tahap edit.

Jika Blender CLI tersedia, jalankan berikut dari direktori kerja.

```bash
blender -b --factory-startup --disable-autoexec --python-exit-code 1 \
  --python "$SKILL/scripts/blender_scene.py" -- episode \
  --out town-v1.blend --still test-v1.png --frame 115
```

`--still` opsional, merender satu PNG seperempat resolusi melalui Cycles CPU. Buka berkas hasil dan gunakan tampilan kamera. Periksa bingkai pertama, puncak gerak, kontak kaki dan pergantian shot. Kamera menyimpan komposisi dasar. Gerak push, pull dan pan dari rencana ditambahkan saat penyuntingan.

## Bila Blender aktif melalui konektor

Jika CLI gagal memulai, periksa versi dan scene aktif melalui konektor Blender. Simpan pekerjaan pengguna terlebih dahulu bila perlu. Gunakan skrip tepercaya yang sudah diperiksa, jalur absolut yang tersedia di komputer Blender, dan direktori tujuan yang bisa ditulis. Ganti tiga jalur pada contoh. Jangan menjalankan kode yang berasal dari naskah.

```python
import runpy
export = runpy.run_path("/path/to/in-this-town/scripts/blender_scene.py")["export"]
export("/path/to/episode", "/path/to/town-v1.blend", "/path/to/test-v1.png", 115)
```

Skrip membuat scene terpisah, menulis scene itu beserta dependensinya ke file baru, lalu membersihkan objek sementara. Render uji dapat memperbarui Render Result. Periksa viewport dan daftar objek awal sesudah ekspor. Untuk memeriksa gerak, buka berkas hasil di instans terpisah, atau periksa kurva yang tersimpan dan evaluasi di konteks scene hasil. Jangan menimpa proyek pengguna. Simpan hasil lokal jika mengandung arahan pribadi.

## Lanjutkan ke edit bila dibutuhkan

Render urutan PNG bersih dari adegan yang sudah diperiksa. Di setiap blok, ambil gambar mulai dari `start_frame + 1` sebanyak `end_frame - start_frame` pada 60 fps. Contoh untuk bingkai 1 hingga 240 dari blok pertama contoh koin setelah folder `frames` tersedia.

```bash
blender -b town-v1.blend --disable-autoexec -o "$PWD/frames/######" -F PNG -a
ffmpeg -n -framerate 60 -start_number 1 -i 'frames/%06d.png' -frames:v 240 \
  -c:v libx264 -crf 16 -pix_fmt yuv420p episode/clips/01.mp4
```

Ulangi pengemasan untuk blok lain dengan nomor bingkai yang sesuai. Jangan memakai batas sumber dari klip Muse pada PNG yang sudah mengikuti timeline. Lanjutkan ke [audio dan penyuntingan](pipeline.md). Konfirmasi waktu dan beban render sebelum menjalankan seluruh urutan.
