# Produksi video dan narasi melalui Higgsfield MCP

Gunakan panduan ini saat membuat bahan lewat Higgsfield. Naskah saja cukup untuk menyusun rencana dan prompt.
Jika bahan yang sesuai sudah tersedia, periksa dan pakai ulang. Jika akses belum tersedia, lanjutkan persiapan lokal dan laporkan apa yang belum dirender.
Jangan menjalankan alat berbayar untuk sekadar menguji koneksi.

## Hubungkan sekali di aplikasi agen

Jika ada integrasi Higgsfield resmi, aktifkan dan masuk melalui aplikasi. Untuk klien MCP yang menerima server jarak jauh, pilih nama `Higgsfield` dan alamat `https://mcp.higgsfield.ai/mcp`. Selesaikan otorisasi OAuth di akun pemilik. Jangan meminta API key, kata sandi atau token di chat. Lihat [panduan resmi Higgsfield MCP](https://higgsfield.ai/creator-hub/help-center/integrations/what-is-higgsfield-mcp).

Agen memanggil alat MCP di aplikasi yang sudah terhubung. Skrip lokal hanya menyusun data. Pada `plan.json`, pilihan `video` mengubah isi `prompts.json` setelah `prepare`.

| Pilihan | Templat untuk `estimate_video_cost` |
|---|---|
| `muse-video-2` | `model` bernilai `muse_video_2_0`, `mode` bernilai `generate`. Cocokkan ID dengan katalog aktif. |
| `higgsfield-auto` | `model` bernilai `auto`. Periksa model yang dipilih dan penyesuaian parameter. |
| `existing`, `local`, `blender` | `estimate` kosong. Jangan mengajukan generasi otomatis. |

Untuk tiap blok, baca `estimate.params`. Setelah memeriksa model dan izin penggunaan materi, kirim objek itu sebagai argumen `params` ke alat estimasi. Tambahkan `context` singkat sesuai kontrak alat. Jangan mengirim seluruh isi `prompts.json`. Gunakan `voice_line` hanya untuk narasi. Contoh parameter uji teks tanpa media acuan terdapat di bawah. Ganti prompt dengan arahan lengkap blok terkait.

```json
{"params":{"model":"muse_video_2_0","mode":"generate","aspect_ratio":"9:16","duration":5,"count":1,"prompt":"Original 3D block animation. One continuous shot of a child in a teal shirt jumping in a sunlit plaza. One coin lands by their shoe. No words, music or logos."}}
```

## Periksa layanan sebelum menghitung biaya

1. Temukan alat pada server MCP yang terhubung. Nama di bawah mengacu pada operasi di server, termasuk bila klien menambahkan awalan.
2. Baca petunjuk operasi, `get_preferences` bila tersedia, serta ruang kerja yang aktif. Pastikan kredit dibebankan ke ruang kerja yang dimaksud.
3. Bila pengguna memilih Muse, cari dengan `models_search` bertipe `video` untuk “Muse Video 2” dan periksa ID hasil melalui `models_get`.
   Bila layanan mensyaratkan `auto` untuk permintaan tanpa model tertentu, periksa `models_get` bertipe `video` dengan `model_id` bernilai `auto`.
   Catat model yang benar-benar dipilih saat estimasi. Jangan menjanjikan Muse bila layanan memilih model lain.
4. Verifikasi mode, durasi, rasio, batas prompt, audio, jenis acuan, peran setiap media, dan parameter yang boleh dikirim.
   Jika model pilihan pengguna tak tersedia, laporkan kendalanya dan minta keputusan sebelum mengganti model.
5. Cocokkan dengan `episode/plan.json`. Siapkan satu permintaan per blok dari prompt hasil kompilasi, dengan durasi `source_seconds` dan rasio 9:16.

Pada produksi terdahulu, Muse Video 2.0 menerima durasi bulat 4–30 detik, mode `generate`, `video_edit`, dan `video_extend`.
Ekstensi saat itu hanya mengembalikan bagian tambahan. Klip vertikal terukur 720 × 1280 pada 24 fps walau target edit 1080 × 1920 pada 60 fps.
Jadikan skema sesi ini acuan. Hindari mengirim pengaturan fps, resolusi, atau sakelar audio yang tidak didukung. Ukur hasil unduhan.

## Acuan untuk menjaga keseragaman

- Mulai dari deskripsi tokoh, tempat dan properti yang sama di setiap blok terkait. Lihat [panduan cerita](story.md) untuk proporsi dan contoh.
- Utamakan media milik pengguna atau yang boleh dipakai. Pastikan izin mengirim media ke layanan. Gunakan catatan pengamatan lokal untuk acuan lain.
- Jika gambar tersedia, pilih tampak depan dan tiga perempat, serta dua sisi benda penting. Pakai ulang ID media dan peran yang sama.
- Jika hanya ada teks, uji satu klip dahulu. Bila dibutuhkan gambar acuan baru, periksa model gambar dan `estimate_image_cost`, lalu cakup biaya itu secara terpisah.
- Untuk lampiran yang didukung, gunakan `media_upload_and_confirm` sekali per lampiran. Simpan ID terkonfirmasi. Hindari konfirmasi ganda.
- Untuk keluaran sandbox yang didukung, minta slot melalui `media_upload` sebelum membuat file. PUT berkas dengan MIME yang benar dari lingkungan yang menghasilkan berkas.
  Pastikan respons HTTP 200 lalu gunakan `media_confirm`. Jangan menganggap jalur lokal dapat dibaca oleh server MCP.
- Periksa batas jumlah, ukuran, durasi individual dan total acuan. Hindari mengunggah seluruh video contoh bila catatan atau gambar milik pengguna sudah memadai.
- Cocokkan nama kelompok di katalog dengan `role` yang diterima dalam `params.medias`. Bedakan gambar identitas dari gambar awal yang harus tampil persis.
  Periksa `input_check`, `prepared_params`, dan `adjustments` bila ada. Peran yang diabaikan atau diganti dapat mengubah hasil maupun harga.
- URL dalam permintaan estimasi bisa memicu unggahan. Pakai ID terkonfirmasi untuk permintaan berikutnya. Jangan menaruh token, URL bertanda tangan, atau data akun di repositori.

## Tinjau prompt yang akan dikirim

Pertahankan identitas dan deskripsi gaya secara harfiah antarblok. Sebut teknik animasi, jumlah potongan, pemain, latar, sumber cahaya, posisi kamera, urutan aksi, dan keadaan akhir.
Tuliskan satu aksi tuntas per empat hingga lima detik bahan. Bila perlu beberapa sudut, tentukan letak potongannya. Beri pembagian waktu untuk klip panjang.
Untuk narasi terpisah, sisakan suasana lokasi saja. Hapus dialog, instruksi edit, teks narator, angka grafis, merek, dan klaim mutu dari prompt adegan.

Contoh arahan Muse untuk tekanan pertama Ika di gerbang, sebelum identitas penjemput terungkap.

```text
Original 3D block animation, one continuous five-second vertical shot.
Each character has a short cylindrical head, a square torso, two broad rigid arms and two straight block legs.
The arms swing only at the shoulders. Flat skin-colored bands at the ends serve as hands. No fingers.
Ika has a black bob, an orange shirt with one white stripe, navy pants and a simple printed face with dot eyes.
She stands on the left inside a school gate. Daylight comes from the left across the paving stones.
A round blue button with one unlit ring sits on the near face of the fixed right post. The sliding glass is frosted.
The camera stays at Ika's shoulder height and at a fixed distance, showing her face, right arm and the button.
Leave clear wall space above the post. Only Ika is visible. The glass hides everything outside.
Her right arm is already swinging forward. Its flat end touches the button, pushes it inward and stays there.
The ring lights up on contact. Ika looks at the closed gate. The glass stays still as her smile fades.
Audio: one mechanical click and distant birds. Nobody speaks. No music, logos, numbers, subtitles or written text.
```

Siapkan perubahan adegan berikutnya dengan menjelaskan keadaan terakhir. Tombol dalam tetap tertekan ketika tombol luar mulai bergerak.
Jika contoh pertama memotong ujung lengan, perluas bidang pandang dan sebut dua titik yang harus tetap tampak. Jika identitas bocor, hilangkan sosok dan pantulannya.

## Pisahkan biaya dari keputusan kreatif

1. Periksa `episode/jobs.json` dan media lokal. Keluarkan hasil yang sudah sesuai dan pekerjaan yang masih berjalan dari daftar pengajuan baru.
2. Hitung `estimate_video_cost` per blok dengan parameter final, termasuk prompt, model, mode, durasi, rasio, media dan satu hasil.
   Gunakan `estimate_audio_cost` per ucapan dengan konteks, suara, dan parameter sebenarnya. Tandai estimasi sementara bila input belum lengkap.
3. Tampilkan rincian cakupan beserta jumlah kredit masing-masing dan total tanpa menghitung contoh dua kali.

| Cakupan | Yang masuk hitungan |
|---|---|
| Gambar acuan opsional | Hanya gambar baru yang diperlukan dan disetujui |
| Klip uji | Satu hasil untuk blok 01 |
| Sisa video | Semua blok yang masih diperlukan setelah 01 |
| Sampel suara | Satu pembacaan pertama |
| Sisa suara | Baris lainnya dengan suara terpilih |
| Tambahan | Musik, presenter, atau pengulangan yang diminta, masing-masing dengan harga terpisah |

4. Sebutkan model, durasi bahan, rasio, acuan, audio dan revisi rencana yang dihitung. Tunjukkan prompt uji dan sediakan rincian blok lain.
5. Cocokkan izin pengguna dengan pekerjaan dan batas kredit. Minta hanya izin yang belum ada. Saldo tersedia dan persetujuan gaya tidak memberi izin belanja.
   Pengguna dapat memberi satu izin untuk beberapa tahap dan mendelegasikan penilaian contoh. Catat cakupan biaya dan siapa penilainya secara terpisah.
6. Jika tersedia `quote_ref`, gunakan `params: {"ref":"<quote_ref>"}` pada operasi yang menerima referensi penawaran untuk permintaan identik.
   Hitung ulang setelah perubahan input atau kedaluwarsa. Hentikan pengajuan di luar cakupan atau batas yang diizinkan.
7. Sebelum setiap kiriman, hitung biaya terpakai, estimasi pekerjaan yang belum selesai, dan kiriman berikutnya. Cadangkan estimasi untuk biaya yang belum pasti.
   Jangan menandai kegagalan sebagai pengembalian kredit tanpa bukti.

### Contoh menghitung batas satu episode

Misalnya, dua klip masing-masing ditaksir 5 kredit dan dua pembacaan masing-masing 0,4 kredit. Uji satu klip dan satu pembacaan membutuhkan 5,4 kredit. Sisanya 5,4 kredit. Total seluruh episode 10,8 kredit. Jika pengguna menyetujui batas 11 kredit untuk episode ini, tersisa 0,2 kredit untuk kebutuhan tambahan yang termasuk cakupan izin. Angka ini ilustrasi. Gunakan harga sesi aktif dan `cost.credits_exact` bila tersedia.

### Catatan lokal untuk mencegah biaya ganda

Gunakan `jobs.py` sebelum memakai kredit melalui MCP. Ia tidak mengirim permintaan, membaca saldo atau memberi izin belanja. Untuk pratinjau lokal dan bahan yang sudah ada, lewati langkah ini. Simpan bukti izin, penilaian sampel dan batas kredit di `episode/notes.md`. Jalankan contoh dari direktori kerja dengan `SKILL` menunjuk folder yang memuat `SKILL.md`.

```bash
JOBS="$SKILL/scripts/jobs.py"
python3 "$JOBS" status episode
python3 "$JOBS" reserve episode video 01 --estimate 5 --limit 11
```

- `reserve` menyimpan satu permintaan sebelum pengiriman. Gunakan batas kumulatif episode yang disetujui, bukan saldo akun. Salin nilai kuotasi sebenarnya. `confirmed` menghitung biaya aktual terverifikasi, `unconfirmed` menahan estimasi lainnya, dan `committed` menjumlahkan keduanya. Jangan kirim pekerjaan bila pencatatan gagal.
- Video memakai `estimate.params` dari `prompts.json`. Bila ada tambahan seperti acuan tokoh, gunakan `--params video-01.json` berisi objek `params` lengkap yang sudah ditaksir. Contoh tambahan untuk gambar identitas ialah `"medias":[{"role":"image","value":"ID_MEDIA_TERKONFIRMASI"}]`. Pakai ID yang dikonfirmasi layanan. Gunakan `start_image` hanya ketika gambar tersebut memang harus menjadi bingkai pertama.
- Untuk suara, gambar dan musik, gunakan `voice`, `image` atau `music` serta `--params`. Simpan seluruh parameter lokal dalam berkas privat. Sertakan prompt teks lengkap, satu hasil dan ID model. Gunakan ID blok untuk video dan suara, serta label tetap seperti `cast-nara` untuk gambar. Kirim hanya parameter yang diterima MCP, atau referensi kuotasi yang identik. Jangan menaruh kunci, URL unduhan atau token di berkas permintaan.
- Hasil `reserve` memuat `job.id`, nomor lokal yang harus dipakai pada `record`. Kirim sekali melalui konektor sesudah reservasi berhasil. Untuk batch, reservasi tiap item terlebih dahulu. Tahan ID dan indeks asli setiap pekerjaan.

Contoh berikut memakai nomor lokal 1. Ganti ID dan indeks dengan respons layanan. Jalankan setiap baris hanya setelah tahap yang sesuai benar-benar tercapai.

```bash
python3 "$JOBS" record episode 1 --job-id ID_DARI_LAYANAN --index 0
python3 "$JOBS" status episode
python3 "$JOBS" record episode 1 --status done
python3 "$JOBS" record episode 1 --status saved --file clips/01.mp4
```

`status` mengembalikan daftar argumen `jobs_wait`, hingga delapan pekerjaan tiap panggilan. `reconcile` menandai reservasi tanpa ID. Cari respons asli dan riwayat layanan terlebih dahulu. Bila ada bukti permintaan sama sekali belum dikirim, tandai `--status unsent`. Jika masih ragu, pertahankan reservasi. `download` menandai hasil selesai yang perlu diunduh atau dipulihkan. `available` berarti file ada dan berisi data. Periksa kualitas sebelum memakainya.

Untuk kegagalan **terkonfirmasi** setelah memperoleh ID, catat `--status failed`. Gunakan `--actual` sekali pada status akhir jika biaya sebenarnya diketahui. Nilai 0 hanya bila bebas biaya atau pengembalian dana sudah terverifikasi. Pengulangan memerlukan izin dan `--retry`. Jangan mengulang pekerjaan yang statusnya masih belum jelas. Simpan semua take lama. Jika ada `.jobs.lock`, periksa proses penulis sebelum membersihkan kunci yang tertinggal.

## Dari satu klip ke satu rangkaian

- Setelah rencana siap dan biaya uji diizinkan, kirim hanya blok `01` lewat `generate_video`. Catat ID segera. Pulihkan hasil sesuai petunjuk di bawah.
- Simpan bahan asli dan tempatkan salinan terpilih di `episode/clips/01.mp4`. Periksa metadata dengan `ffprobe`, buat lembar cuplikan, lalu tonton seluruh klip.
- Periksa gerak awal, identitas, siluet, tangan, pijakan, arah pandang, bentuk benda, kontak, akhir aksi, ruang grafik, suara dan tulisan tak diinginkan.
- Tunjukkan klip dengan catatan tentang apa yang akan ditambahkan saat edit. Jika penilaian didelegasikan, catat keputusan beserta alasannya.
  Jika tidak, tunggu penilaian pengguna. Lanjutkan hanya ketika contoh lolos dan biaya sisa tercakup.
- Kerjakan blok yang berbagi tokoh atau tempat berdekatan. Setelah setiap kelompok, bandingkan gambar akhir dan awal antarblok dalam urutan cerita.
  Bila blok berikut membutuhkan keadaan akhir blok sebelumnya sebagai acuan, tunggu hasilnya dan hitung ulang masukan terkait.
- Untuk beberapa permintaan independen, gunakan `generate_video_batch` bila tersedia. Satu hasil per permintaan dan indeks unik sepanjang rangkaian.
  Ikuti batas aktif. Pada antarmuka yang diperiksa, satu batch memuat hingga enam permintaan. Jangan mengirim ulang blok uji yang lolos.
- Jika ada cacat, cek dulu apakah potongan sumber yang berbeda dapat mengatasinya. Untuk masalah berulang, hentikan batch berikut dan perbaiki penyebab bersama.
  Ulangi hanya klip bermasalah dengan biaya yang diizinkan. Batasi dua perbaikan per blok, simpan versi lama dan pilih hasil terbaik.

## Catat dan pulihkan pekerjaan

- Sebelum pengiriman, simpan revisi rencana, jenis pekerjaan, blok, nomor percobaan, model, sidik parameter dan prompt, ID media, estimasi dan status lokal.
  Setelah respons masuk, tambahkan `index`, `job_id`, status layanan, biaya aktual bila diketahui, serta lokasi hasil ke catatan lokal `episode/jobs.json`.
- Bila respons hanya berisi harga, pilihan paket, atau validasi, periksa apakah ada ID pekerjaan. Jangan menganggap hasil sudah dibuat.
- Pantau ID yang diterima lewat `jobs_wait` sesuai skema. Pada antarmuka yang diperiksa, satu panggilan menerima hingga delapan pasangan indeks dan ID,
  dengan `timeout_seconds` maksimal 15. Tunggu `poll_after_seconds` sebelum pemeriksaan berikutnya. Waktu tunggu habis belum berarti gagal.
- Bila sambungan putus, lanjutkan pengecekan ID yang sama. Jika ID hilang setelah pengiriman, cocokkan dengan catatan layanan yang dapat diakses sesuai izin.
  Jika status masih tidak pasti, tahan pengiriman ulang dan lanjutkan pekerjaan independen yang aman. Laporkan risiko biaya ganda.
- Jika sebagian batch gagal, pulihkan semua yang berhasil. Catat alasan gagal per indeks. Hormati penolakan layanan dan benahi penyebab sebelum mempertimbangkan revisi.
- Untuk hasil selesai, unduh dan verifikasi file sebelum menandai siap. Bila unduhan gagal, ambil kembali hasil pekerjaan yang sama. Pertahankan nama sumber bila layanan memintanya.
- Di klien yang menampilkan hasil tunggal otomatis, hindari membuka tampilan duplikat. Untuk batch, kumpulkan indeks dan ID sampai seluruh kelompok berstatus akhir.
  Gunakan `show_generation_by_ids` bila tersedia untuk menampilkan kumpulan dalam urutan yang benar, hingga 24 pekerjaan per tampilan sesuai batas aktif.

## Rekam narator

1. Periksa model TTS dengan `models_search` bertipe `audio`. Periksa `models_get` bila didukung. Produksi acuan memakai Seed Audio 1.0 (`seed_audio`), satu narator untuk semua tokoh. Cek lagi ketersediaannya. Verifikasi bahasa, batas teks, pilihan suara, format, serta laju sampel.
2. Untuk model yang memerlukannya, gunakan pasangan tepat `voice_id` dan `voice_type` dari pilihan pengguna atau aset sah yang sudah ditetapkan.
   Jika belum ada dan klien menggunakan pemilih suara, panggil `list_voices` sebagai satu-satunya alat pada giliran pemilihan. Tunggu pasangan yang dikembalikan.
3. Masukkan hanya `blocks[].text` untuk blok terkait. Pilih WAV 48 kHz bila didukung. Mulai dengan tempo alami.
   Arahkan narator seperti bercerita kepada teman. Bacakan aturan dengan yakin, rapatkan daftar keberhasilan, beri jeda sebelum akibat, lalu turunkan energi untuk akhir emosional.
4. Sesudah estimasi dan izin, gunakan `generate_audio` untuk satu sampel. Catat dan pantau seperti video. Dengarkan nama, angka, aksen, tekanan, kata terakhir, pengulangan, dan distorsi.
   Tunjukkan durasi asli, durasi yang tersedia pada timeline dan sampelnya. Lanjutkan setelah penilaian pengguna atau penilai yang diberi mandat serta izin biaya sisa.
5. Simpan rekaman terpilih sebagai `episode/voice/01.wav` dan seterusnya. Jika format berbeda, konversi audio dengan benar. Pertahankan sumber asli.
   Ukur durasi dan tepi ucapan. Untuk gaya santai dengan slot S detik, coba sisakan 0,2–2 detik untuk jeda dan reaksi bila panjang kalimat memungkinkan.
6. Sesuaikan jeda dan tempo terhadap durasi edit blok. Dengarkan ulang pada kecepatan akhir. Jika ucapan terpotong, perpanjang slot atau usulkan revisi teks.
   Batasi tiga rekaman per baris termasuk sampel awal, dengan izin untuk biaya setiap pengulangan. Selaraskan kata setelah audio final.
7. Pilih musik instrumental berizin tanpa sisa narator. Jika hanya musik yang berubah, perbarui `episode/music.m4a`, campur ulang dan periksa suara tanpa menagih generasi klip atau narasi baru. Pertahankan berkas asli.

### Contoh permintaan TTS

Siapkan `tts-01.json` hanya sesudah suara dipilih. Gunakan pasangan `voice_id` dan `voice_type` yang benar dari pemilih suara. Ganti isi `prompt` dengan teks lisan blok 01 persis seperti `voice_line`. Periksa kembali dukungan format, model dan sample rate sebelum mengirim objek ini ke `estimate_audio_cost`.

```json
{
  "context": "Estimate narration for the first block of an original short.",
  "params": {
    "model": "seed_audio",
    "voice_id": "ID_SUARA_TERPILIH",
    "voice_type": "preset",
    "prompt": "TEKS_LISAN_PERSIS",
    "format": "wav",
    "sample_rate": 48000
  }
}
```

Gunakan estimasi dari respons aktual. Contoh memakai angka ilustrasi di atas.

```bash
python3 "$JOBS" reserve episode voice 01 --params tts-01.json --estimate 0.4 --limit 11
```

Setelah pengiriman, catat ID dengan `record`, pantau dan unduh ke `voice/01.wav`. Simpan riwayat take, pasangan suara, durasi, teks, pelafalan dan take terpilih secara privat di `episode/voice-takes.json`.

## Mode lain di luar perender bawaan

Rangkaian bawaan memakai gambar bersih dan narasi terpisah. Mode berikut membutuhkan penanganan audio dan penyuntingan tersendiri.

- Untuk narasi bawaan model, sebut kalimat persis sekali dan arahkan penutur di luar kamera. Pertahankan trek asli dan periksa setiap kata.
- Untuk tokoh yang bicara di kamera, tandai pembicara dan batasi satu atau dua kalimat singkat per delapan detik. Periksa sinkronisasi bibir.
- Untuk versi tanpa ucapan, lewati TTS. Uji apakah tindakan dan bukti visual cukup jelas tanpa suara.
- Untuk presenter tambahan, gunakan identitas orisinal atau aset dengan izin yang sesuai. Periksa biaya, sampel, sinkronisasi dan ruang layar secara terpisah.
