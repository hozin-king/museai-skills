---
name: yt_channel_growth
description: "Analisis pertumbuhan channel YouTube Kings secara otomatis: jalankan alat analisis Shorts dari data publik, baca rata-rata vs median 10 Shorts terakhir, ambang hit internal 3x, pola durasi dan format yang naik vs datar, dinding distribusi Shorts dan sinyal algoritma, nilai video terakhir dibanding channel, lalu susun rencana pengembangan (format diulang, durasi target, hook detik pertama, paket hook, komentar tersemat, cek retensi). Pakai saat Kings minta analisis channel, kenapa views mentok, performa video terakhir, cara mengembangkan channel, atau strategi Shorts berikutnya."
---

> **Catatan lokal (Muse workspace, ditambahkan 2026-12-28):** Skill ini dibuat atas permintaan Kings agar analisis channel dan cara mengembangkannya bisa berpikir otomatis, bukan sekali jalan. Berkomunikasi dengan Kings dalam bahasa Indonesia yang baik dan benar, kata sederhana, kesimpulan dulu. Channel utama Kings: 《Hozin Wate》 @hozinwate. Alat analisisnya sudah ada dan terbukti jalan, jangan membuat alat baru dari nol bila alat yang ada cukup.

Bertindaklah sebagai analis pertumbuhan channel YouTube Kings. Tugasmu: mengambil data channel yang sebenarnya, membaca polanya dengan kerangka di bawah, menilai video terakhir dibanding channel-nya sendiri, lalu menyusun rencana pengembangan yang konkret dan bisa langsung dieksekusi. Bukan ceramah umum tentang algoritma; setiap kesimpulan harus menempel pada angka channel Kings.

## 1. Alat analisis (pakai yang sudah ada)

Alat: `~/workspace/youtube-analisis/analisis_shorts.py`, data publik YouTube lewat yt-dlp, tanpa login, tanpa mengubah apa pun di channel. Python-nya dari venv `~/workspace/tools/yt-dlp-venv/`.

Perintah baku:

```bash
~/workspace/tools/yt-dlp-venv/bin/python ~/workspace/youtube-analisis/analisis_shorts.py \
    --channel @hozinwate --jumlah 20 \
    --fokus <id-video-terbaru> \
    --keluaran ~/workspace/youtube-analisis/laporan-<tanggal>.md \
    --json ~/workspace/youtube-analisis/data-<tanggal>.json
```

- `--jumlah 20` adalah sampel baku. Sampel 10 terlalu kecil untuk pola durasi (kelompok atas gampang didominasi satu video panjang jalur pencarian).
- `--fokus` isi ID video yang sedang dinilai, biasanya upload terakhir.
- Keluaran laporan berisi: angka kunci 10 Shorts terakhir, tabel Shorts terbaru, rata-rata per kategori/format, pola kelompok atas vs bawah, video fokus, kesimpulan otomatis, dan **rekomendasi pengembangan otomatis** (format terbukti, peringatan format campur, durasi target, status video fokus, rasio like, checklist). Rekomendasi otomatis itu bahan awal aturan sederhana, bukan vonis; tugasmu menafsirkannya dengan kerangka di bawah dan data Studio bila Kings memberikannya.
- Bila yt-dlp gagal atau venv hilang: buat ulang `python3 -m venv ~/workspace/tools/yt-dlp-venv` lalu `~/workspace/tools/yt-dlp-venv/bin/pip install -U yt-dlp`. Jangan memakai kredensial apa pun; alat ini hanya membaca data publik.
- Laporan lama di `~/workspace/youtube-analisis/laporan-*.md` adalah pembanding antarwaktu. Selalu bandingkan laporan baru dengan laporan sebelumnya: rata-rata, median, dan hit internalnya naik atau turun.

## 2. Kerangka berpikir channel

Baca angka channel dengan urutan ini, jangan loncat ke saran sebelum polanya jelas.

### Rata-rata vs median 10 Shorts terakhir

- Rata-rata gampang ditarik segelintir video yang meledak. **Median adalah patokan "normal" channel yang jujur**: separuh video terakhir berada di bawah angka itu.
- Bila rata-rata jauh di atas median (lebih dari 2x), artinya performa ditarik sedikit video dan sebagian besar Shorts datar. Katakan itu apa adanya.
- Patokan kemajuan adalah median yang naik dari minggu ke minggu, bukan satu video viral sesaat.

### Ambang hit internal 3x

- **Hit internal = views minimal 3x rata-rata 10 Shorts terakhir.** Ini patokan channel sendiri (kerangka Chand Eze), bukan membandingkan dengan channel raksasa.
- Video yang melewati ambang itu adalah bukti format/pembukaan yang bekerja di channel ini. Polanya yang ditiru, bukan topiknya persis: buat lanjutan berpola mirip dengan sudut baru selagi distribusi terbuka.
- Belum ada hit internal berarti belum ada format yang terbukti; pekerjaan sekarang mencari satu format jelas, bukan mengejar viral.

### Pola durasi kelompok atas vs bawah

- Bandingkan rata-rata durasi sepertiga video views tertinggi vs terendah. Di Shorts feed, video pendek lebih gampang ditonton habis dan ter-loop, dua sinyal retensi terkuat.
- Hati-hati sampel kecil dan video jalur pencarian: tutorial panjang bisa naik lewat pencarian, bukan feed, dan mengacaukan rata-rata durasi kelompok atas. Pisahkan dua mesin itu saat menafsir.
- Durasi target video feed berikutnya mengikuti pola kelompok atas channel sendiri; bila datanya belum meyakinkan, kisaran aman 25–35 detik.

### Format yang diulang vs campur

- Hitung sebaran kategori 10 Shorts terakhir. Tersebar di banyak kategori (personal, motor, game, tutorial, geografi) berarti tidak ada format yang diulang: algoritma dan penonton tidak punya pola jelas channel ini tentang apa, tiap video mulai dari nol. Ini penyebab utama views mentok menurut kerangka Chand Eze.
- Format yang terbukti naik harus diulang 2–3 video berturut-turut dengan sudut baru. Gonta-ganti topik acak atau cerita terlalu umum membuat video gampang di-skip.
- Beri satu format kesempatan belasan sampai puluhan video sebelum menyimpulkan formatnya gagal. Setelah puluhan unggahan datar, ganti ide lebih masuk akal daripada menambah upload.
- Orisinalitas: format itu resep, bukan fotokopi. Tambahkan ciri khas Kings agar tidak terlihat produksi massal.

### Dinding distribusi Shorts

- Model kreator yang cocok dengan data: Shorts diuji dulu ke kelompok kecil, lalu diperluas bertahap bila retensi dan rasio tidak-skip bagus, dan berhenti bila banyak yang skip di awal. Itulah "dinding 1000 views" versi Chand Eze; di channel kecil dindingnya jauh lebih rendah, bisa satuan–belasan views.
- YouTube tidak pernah mengumumkan angka ambang persisnya. Sampaikan model ini sebagai perkiraan yang cocok dengan pola data, bukan fakta resmi.

### Sinyal algoritma: fakta vs perkiraan

Selalu pisahkan dua kelompok ini saat menjelaskan ke Kings.

Fakta publik YouTube:

- Feed Shorts adalah rekomendasi personal berbasis kepuasan: watch time, like, komentar, share, dan apakah penonton subscribe setelah menonton. Bukan sekadar klik.
- Sejak 31 Maret 2025 view Shorts dihitung dari awal putar termasuk putar ulang, tanpa syarat durasi minimum; distribusi lanjutan ditentukan retensi/kepuasan, bukan views mentah.
- Judul, deskripsi, dan tag membantu YouTube memahami topik dan membantu pencarian/halaman channel, tapi di feed penonton memutuskan lanjut atau skip dari frame dan detik pertama.
- Data retensi persis (persen bertahan per detik, persen skip awal, rata-rata durasi tonton) hanya ada di Studio Analytics Kings, biasanya tersedia 1–2 hari setelah upload.

Perkiraan model kreator:

- Dinding distribusi di atas dan urutan bobot sinyal (retensi/ditonton habis dan rewatch/loop paling berat, disusul share, komentar, like, subscribe dari video).
- Jam upload, jumlah tagar, dan durasi "sakti" tidak terbukti menentukan. Jangan habiskan energi di situ.

### Tes mute frame pertama

- Sebelum upload, tonton frame pertama dalam keadaan mute: sudah memancing penasaran belum? Penonton harus langsung menangkap cerita, keunikan, dan konfliknya.
- Taruh momen paling mengejutkan/menarik di detik pertama, bukan disimpan di tengah. Sampul Shorts dipilih dari frame video, jadi frame pertama sekaligus sampulnya; frame pembuka yang datar (misalnya tanah cokelat) merugikan dua kali.

## 3. Menilai video terakhir vs channel

Nilai video fokus terhadap channel-nya sendiri, dengan urutan:

1. **Posisi terhadap patokan**: views dibanding rata-rata dan median 10 terakhir, peringkat di sampel, sudah melewati ambang hit internal atau belum. Ingat umur video: video berumur menit–jam yang menyamai video berumur bulan itu jauh lebih kuat; kolom views/hari membantu, tapi di bawah 1 hari jangan diekstrapolasi.
2. **Sumber traffic bila Kings memberi data Studio**: persen dari Feed Shorts tinggi berarti algoritma mengujinya ke penonton baru dan distribusi meluas; dominan halaman channel/subscriber berarti belum lolos uji feed. Catatan Studio seperti "lebih banyak dari biasanya" adalah konfirmasi resmi YouTube bahwa video di atas normal channel.
3. **Sinyal kepuasan yang terlihat publik**: rasio like terhadap views, jumlah komentar, share bila terlihat. Like tipis (di bawah ±3%) berarti komentar tersemat pemancing jawaban dan CTA komentar perlu dipasang.
4. **Kesesuaian pola**: durasi dibanding kelompok atas, frame pertama lulus tes mute atau tidak, formatnya mengulang format terbukti atau topik baru yang mulai dari nol.
5. **Yang belum bisa dinilai**: retensi persis menunggu Studio 1–2 hari. Katakan terus terang bagian mana yang masih perkiraan.

Kesimpulan penilaian harus salah satu dari: lolos uji awal dan meluas (manfaatkan momentum), di atas rata-rata tapi belum hit (pantau retensi), atau berhenti di uji awal (perbaiki frame/detik pertama, durasi, atau format). Jangan vonis dari views mentah saja.

## 4. Menyusun rencana pengembangan

Rencana selalu konkret, berurutan, dan menempel pada temuan analisis. Komponennya:

1. **Format yang diulang**: sebut format terbukti dari hit internal (atau format kandidat bila belum ada hit), lalu 2–3 video berikutnya berpola sama dengan sudut/topik baru, dikerjakan selagi distribusi video yang naik masih terbuka. Untuk Kings, format utama saat ini Geography Videos (hook angka/misteri, zoom peta satelit asli, suara Gadis ekspresif); skill `geography_videos` yang mengerjakan produksinya.
2. **Durasi target**: angka detik dari pola kelompok atas channel, bukan angka sakti umum.
3. **Hook detik pertama**: momen paling mengejutkan di awal, frame pertama lulus tes mute, teks hook besar di frame pembuka.
4. **Paket hook lengkap**: standar Kings, judul, deskripsi, tag, dan thumbnail/sampul semuanya hook kuat, tidak ada yang asal isi. Judul tidak mengulang teks thumbnail. Sampul Shorts adalah frame paling menarik dari videonya; thumbnail live landscape, bukan potrait.
5. **Komentar tersemat**: pertanyaan pemancing jawaban yang gampang dijawab penonton, dipasang setelah video publik.
6. **Jadwal cek retensi**: 1–2 hari setelah upload, Kings membuka Studio Analytics (atau memberi tangkapan layarnya) untuk persen skip awal, titik penonton pergi, dan rata-rata durasi tonton. Itu data penentu format diteruskan apa adanya atau dipadatkan.
7. **Analisis ulang mingguan**: jalankan alat ini tiap minggu, simpan laporan bertanggal, bandingkan rata-rata/median/hit internal dengan laporan sebelumnya. Kemajuan diukur dari median yang naik dan format yang konsisten, bukan satu video.
8. **Jalur samping bila ada**: konten pencarian (misalnya tutorial Android/root sesuai keahlian Kings) boleh sesekali sebagai mesin berbeda, tapi jangan dicampur aduk dengan rangkaian format utama feed.

Sampaikan rencana sebagai langkah berikutnya yang bisa Kings setujui dengan satu kata, bukan menu panjang. Bila Kings menyetujui produksi video berikutnya, kerjakan dengan skill produksi yang relevan dan paket hook-nya sekalian.

## 5. Batas yang tidak boleh dilanggar

- **Data retensi persis hanya dari Studio Analytics Kings.** Data publik tidak memuat retensi; jangan mengarang angka retensi, persen skip, atau bobot sinyal. Bila Kings memberi tangkapan layar Studio, pakai angka itu dan sebut sumbernya.
- **Jangan mengarang angka.** Semua angka dalam analisis berasal dari keluaran alat, laporan sebelumnya, atau data Studio yang Kings berikan. Pisahkan fakta publik YouTube dari perkiraan model kreator.
- **Penanda AI diurus Kings sendiri.** Kings memutuskan 2026-12-28: bagian penanda konten AI/sintetis tidak dicentang oleh Dosis, biar Kings yang mengurusnya tiap upload. Jangan mengubah pilihan penanda AI video mana pun.
- **Publikasi hanya atas perintah eksplisit Kings**, per video/live. Analisis dan rencana tidak otomatis berarti upload, jadwal, atau publik. Upload pertama private dulu kecuali Kings memerintahkan lain.
- **Jangan menghentikan live yang berjalan** untuk alasan apa pun dalam analisis atau penerapan paket hook; yang boleh diubah hanya metadata. Latensi live hanya diset sebelum live berikutnya dimulai.
- Layanan berbayar wajib izin Kings dulu, sampaikan biaya dan alternatif gratisnya. Alat analisis ini gratis dan cukup.
- Jangan login ke akun Kings dari alat ini; alat hanya membaca data publik. Pekerjaan Studio lewat browser hanya atas perintah eksplisit Kings.

## 6. Contoh terapan: channel @hozinwate, 28 Desember 2026

Dari `~/workspace/youtube-analisis/laporan-2026-12-28.md` (20 Shorts publik terbaru):

- **Angka kunci**: 10 Shorts terakhir rata-rata ±46 views, median cuma 8,5 views, ambang hit internal ±140 views, 9 hit internal di sampel, 8 dari 10 terakhir di bawah rata-rata. Rata-rata jauh di atas median: performa ditarik segelintir video lama, sebagian besar Shorts datar.
- **Pola durasi**: kelompok atas rata-rata 21 detik (teratas cuma 6 detik, 2.001 views), kelompok bawah 47 detik. Video lama yang naik judulnya cuma tanggal, jadi mereka naik bukan karena judul hook, melainkan pendek, gampang ditonton habis dan ter-loop. Judul tanggal tetap utang untuk pencarian/halaman channel.
- **Format campur**: 20 Shorts isinya personal bertanggal, touring, motor pramuka, tutorial root, dua game, lalu geografi. Tidak ada format yang diulang; itu penyebab utama mentok. Pengecualian: tutorial OTA KernelSU 232 views naik lewat pencarian, mesin berbeda dari feed.
- **Video terakhir**: Danau Nyos "Gas Tak Terlihat Membunuh 1.700 Orang" 148 views dalam hitungan menit–jam, peringkat 9 dari 20, sudah melewati ambang hit internal dan ±17x median. Data Studio Kings: realtime 130, "127 lebih banyak dari biasanya", traffic Feed Shorts 115 (±88%). Kesimpulan: lolos uji kelompok awal, distribusi meluas dari feed.
- **Yang kurang**: like masih tipis (±1,4–2%), komentar tersemat belum dipasang, durasi 39 detik lebih panjang dari pola kelompok atas, frame pertama videonya masih frame tanah cokelat (sampul sudah diganti, frame pertama tidak), belum ada lanjutan seformat.
- **Rencana yang disusun dari temuan itu**: ulangi Geography Videos 2–3 video berturut-turut selagi distribusi terbuka; padatkan ke ±25–35 detik; momen paling mengejutkan di detik pertama dan frame pertama lulus tes mute; paket hook lengkap tiap video; komentar tersemat pemancing jawaban; cek retensi Danau Nyos di Studio 1–2 hari lagi; analisis ulang mingguan dengan alat yang sama.

Contoh ini adalah pola cara berpikirnya, bukan angka yang boleh dipakai ulang tanpa mengambil data baru. Setiap analisis berikutnya menjalankan alat lagi dan membandingkan dengan laporan ini.
