# Rute Blender (3D)

Pakai ini kalau user meminta 3D. Mulai dari `assets/blender_directed_scene.py`: salin ke proyek user,
ganti subjeknya, lalu setel satu cue setiap kali. Template ini membangun adegannya sendiri dari kode
(tanpa aset, tanpa add-on, tanpa unduhan) dan sudah menunjukkan keenam cue, jadi setiap perubahan
adalah perubahan pada sesuatu yang sudah jalan.

## 1. Cari Blender

Coba dengan urutan ini dan berhenti di yang pertama ketemu:

1. `blender --version` (PATH), atau `which blender` / `where blender`.
2. Windows: `C:/Program Files/Blender Foundation/Blender */blender.exe` (ambil versi tertinggi).
3. macOS: `/Applications/Blender.app/Contents/MacOS/Blender`.
4. Linux: `/usr/bin/blender`, `/snap/bin/blender`, atau folder hasil ekstrak yang disebut user.

Butuh 4.2 atau lebih baru. Kalau tidak ketemu, katakan begitu dan tanyakan path-nya. Jangan mengunduh atau memasangnya.

## 2. Konektor atau headless

- **Headless (bawaan).** Jalankan skrip dengan `blender -b -P`. Bisa diulang, tidak menyentuh apa pun yang
  sedang dibuka user, dan jalan tanpa layar. Semua render di panduan ini dibuat dengan cara ini.
- **Ada konektor Blender** (alat yang menjalankan Python di dalam Blender user yang sedang terbuka, membaca
  adegan, mengambil screenshot viewport). Pakai untuk pengembangan look yang ingin ditonton user:
  jalankan build dan fungsi cue di sesi langsung, screenshot, setel satu cue, ulangi.
  Sebelum itu: `new_scene()` di template **menghapus semua scene lain dan semua objek di sesi itu**.
  Itu benar untuk headless dan merusak di sesi langsung yang berisi pekerjaan user.
  Di sesi langsung tanya dulu, atau bekerja di file baru yang kosong, atau ubah `new_scene()` agar membuat
  scene baru dan membiarkan yang lain. Final tetap di-render headless supaya Blender user tidak terkunci.
  (Rute konektor tidak dicoba saat menguji template ini.)

## 3. Jalankan template

```
blender -b -P blender_directed_scene.py -- --out <dir> [--stills 1,60,120] [--anim]
    [--res 1080x1920] [--scale 50] [--frames 120] [--fps 30] [--engine eevee|cycles] [--samples N]
```

- Cukup `-b -P` saja. **Jangan pernah menambahkan `--factory-startup`**: di beberapa mesin itu menghapus
  wheel Python dari extension yang terpasang. Template tidak membutuhkannya, karena ia membuat scene baru
  dan membersihkan yang dimuat file startup.
- Semua yang setelah `--` milik skrip. Beri tanda kutip pada path yang mengandung spasi.
- Ia mencetak `WROTE <path>` untuk tiap file: `still_0001.png` ..., `anim.mp4`, `hits.json`.
- Tanpa `--stills` maupun `--anim`, ia me-render frame pertama, tengah dan terakhir.
- Render ke folder sementara atau folder output proyek, jangan pernah ke folder skill.

## 4. Still dulu, baru animasinya

1. Tiga still pada `--scale 50`: frame pertama, aksi utama, frame terakhir. Ambil frame aksinya
   dari `hits.json`, jangan menebak (shot bawaan: 33 jongkok, 40 lepas landas, 64 mendarat).
2. **Buka setiap still dan lihat.** Periksa: subjek terbaca di ukuran HP dan tidak terpotong,
   tidak ada yang menghalanginya, arah cahaya jelas, tidak ada highlight yang terbakar, fokus di subjek,
   tidak ada abu-abu bawaan, sudut tidak hitam pekat.
3. Perbaiki satu cue, render lagi. Baru setelah still-nya benar, render `--anim`.
4. Setelah `--anim`, hitung frame dengan `ffprobe` dan ambil dua atau tiga frame dari videonya untuk dilihat
   (`ffmpeg -i anim.mp4 -vf "select=eq(n\,32)" -frames:v 1 f32.png`).
5. Kalau still terlihat bagus dalam ukuran kecil, lihat juga potongan 100 % dari subjeknya sekali. Masalah tekstur
   dan bump hanya terlihat di sana.

## 5. Satu resep per cue

Setiap cue adalah satu fungsi. Ubah fungsi itu dan jangan yang lain.

| Cue | Fungsi | Yang diubah |
|---|---|---|
| LIGHT | `cue_light()` | Posisi sun = arah key (jaga rendah dan di satu sisi; key dekat kamera itu datar). `angle` = kelembutan bayangan. Energi sun melawan energi fill dan kekuatan world = kontras: jaga fill dan world tetap rendah. Rim ada di belakang subjek, berseberangan dengan key. Kotak jendela di luar layar membentuk bercak cahaya; geser atau hapus untuk motivasi lain (pintu, lampu, langit terbuka). Warna ramp world harus selaras dengan warna key. |
| TEXTURE | `cue_texture()` + `proc_mat()` | Satu `proc_mat` per permukaan, dipetakan lewat awalan nama objek (awalan terpanjang menang). `scale` = ukuran grain, `stretch` = arah (kayu), `bump` = relief, `rough` = kilap, `hue_var` = tiap objek punya hue sendiri, `emit` = glow. Mesh tanpa awalan yang cocok mencetak WARNING dan akan ter-render abu-abu. |
| DEPTH | `cue_depth()` | Posisi kamera dan lensa, `Camera.Aim` (pusat frame), objek fokus, `aperture_fstop` (lebih rendah = lebih blur), objek latar depan, `Density` kabut. Jaga tiga lapisan: sesuatu yang lembut di depan, subjek tajam, latar yang memudar. |
| MOTION | `cue_motion()` | Kamera: dua key saja, jadi push-in tidak bisa berbalik. Subjek: waktu `T_*` (pecahan dari shot) dan daftar key: scale = squash and stretch, location = arc, rotation = condong, menoleh, follow-through. `key(..., interp, ease)` mengatur kurva setelah key itu. |
| EFFECTS | `cue_effects()` | Jumlah, ukuran dan glow partikel; ambang dan kekuatan bloom; kekuatan vignette; look warna. Jaga semuanya halus. |
| SOUND | `cue_sound()` | Tidak ada yang perlu disetel. `cue_motion()` mengembalikan daftar hit; jaga selaras dengan animasinya. `hits.json` berisi `fps` dan, per hit, `name`, `frame`, `time_s`. Taruh hit suara di waktu-waktu itu. |

Mengganti subjek: tulis ulang `build_subject()` (dan `build_set()` kalau tempatnya berubah). Pertahankan satu
empty induk di tanah yang membawa geraknya, dan pivot terpisah untuk bagian sekunder, supaya
squash, arc dan follow-through masih punya sesuatu untuk digerakkan. Lalu perbarui nama yang dicari di
`cue_depth()` (fokus), `cue_motion()` dan awalan di `cue_texture()`.

## 6. Draft dan final

| Tujuan | Flag |
|---|---|
| Still untuk look | `--scale 50` (540x960, EEVEE, 64 sampel) |
| Cek gerak | `--anim --scale 50`, atau `--scale 25` kalau buru-buru |
| Final | `--anim --scale 100 --samples 128` |
| Cycles (final opsional) | `--engine cycles --scale 100 --samples 128` atau lebih |

Draft 60 frame makan sekitar 2 detik per frame di GPU desktop dengan Blender 5.2 (EEVEE). Final ukuran penuh tidak
diukur waktunya: render sepuluh frame dulu lalu kalikan.

Frame pertama setiap kali jalan lebih lambat (shader dikompilasi); jangan menilai kecepatan darinya. `--frames`
menskala ulang seluruh shot, karena semua timing ditulis sebagai pecahan dan dipetakan oleh `fr()`.

## 7. Jebakan yang ditemui saat pengujian (Blender 5.2), dan solusinya

API:

- Id engine EEVEE adalah `BLENDER_EEVEE` di 5.x dan `BLENDER_EEVEE_NEXT` di 4.2-4.5. Yang salah
  memunculkan `TypeError`. Coba yang satu, mundur ke yang lain.
- `scene.node_tree` tidak ada di 5.x. Compositor adalah node group:
  `bpy.data.node_groups.new(name, "CompositorNodeTree")`, socket output ditambahkan dengan
  `interface.new_socket(...)`, node `NodeGroupOutput`, lalu `scene.compositing_node_group = group`.
  `CompositorNodeComposite` dan `CompositorNodeMixRGB` tidak terdefinisi; pakai `NodeGroupOutput` dan `ShaderNodeMix`.
- Di 5.x node compositor menyimpan opsinya di socket input, dan socket menu menerima label UI:
  `glare.inputs["Type"].default_value = "Bloom"` jalan, `"BLOOM"` gagal.
- `Size` pada Ellipse Mask memakai satuan **lebar** gambar di kedua sumbu. `(0.95, 0.95)` pada
  frame vertikal adalah lingkaran yang menggelapkan seluruh bagian atas dan bawah. Pakai `(s, s * height / width)`.
- `Action.fcurves` sudah hilang di 5.x. Ambil kurvanya dari channelbag:
  `bpy_extras.anim_utils.action_get_channelbag_for_slot(action, animation_data.action_slot).fcurves`.
- `image_settings.file_format = "FFMPEG"` gagal di 5.x sampai `image_settings.media_type = "VIDEO"` dipasang.
  Dengan `filepath` berakhiran `anim.mp4`, filenya ditulis persis dengan nama itu.
- `use_nodes` pada material, world dan scene mencetak peringatan deprecation di 5.2 (penghapusan diumumkan
  untuk 6.0). Material atau world baru sudah punya node tree di 5.x; pasang hanya kalau `node_tree` kosong.
- Nilai bawaan `Distance` pada node Bump adalah 0.001 di 5.2. Pasang `Distance` secara eksplisit, dalam satuan scene.
- Membaca daftar enum `view_transform` atau `look` dari Python hanya mengembalikan `NONE`. Pasang nilainya
  di dalam try/except saja (`AgX` + `AgX - Medium High Contrast` valid di 5.2).
- Scene baru tidak punya world, dan menghapus objek startup meninggalkan material dan world startup.
  Bersihkan juga data block itu dan pasang world milikmu sendiri.
- Cabang 4.2-4.5 di template (id engine, compositor, `action.fcurves`) ditulis dari
  API versi-versi itu dan **belum dijalankan**; hanya 5.2 yang diuji. Kalau ada yang gagal, bagian
  compositor mencetak WARNING dan render berlanjut tanpa bloom dan vignette.

Tampilan:

- Key dekat sumbu kamera, fill kuat, world terang dan kabut tebal bersama-sama menghasilkan frame datar
  dan pudar. Solusi: sun ke samping, fill 9 W melawan sun 9, kekuatan world 0.2, kepadatan kabut 0.05.
- Area light di dalam volume kabut menyala di udara dan memudarkan sudut itu. Beri fill light
  `volume_factor = 0`.
- Objek latar depan yang dekat lensa ter-blur jadi olesan sangat lebar dan meluncur keluar dengan cepat
  saat push-in: ia menutupi subjek di frame pertama dan melintasinya di tengah gerakan. Taruh lebih
  jauh dari lensa, di tepi frame pada sisi yang tidak ada subjeknya, dan periksa frame pertama, tengah
  dan terakhir.
- Noise halus berdetail tinggi yang menggerakkan bump muncul sebagai pola kisi di setengah resolusi. Turunkan
  detail dan skala noise-nya dan jaga kekuatan bump tetap kecil di permukaan bercat.
- Sembilan puluh partikel terang terbaca sebagai salju. Sekitar empat puluh lima yang mungil dengan glow lemah terbaca sebagai debu.
- Subjek yang warnanya hampir sama dengan permukaan tempatnya berdiri tidak terpisah. Gelapkan
  permukaannya atau geser hue subjeknya.
- Subjek yang berhenti bergerak jauh sebelum akhir meninggalkan ekor beku. Tambahkan gerakan kecil terakhir
  (di sini kepala yang miring) atau pendekkan shot-nya.
