---
name: yt_channel_growth
description: "Analisis pertumbuhan channel YouTube Kings secara otomatis: jalankan alat analisis Shorts dari data publik, baca rata-rata vs median 10 Shorts terakhir, ambang hit internal 3x, pola durasi dan format yang naik vs datar, dinding distribusi Shorts dan sinyal algoritma, nilai video terakhir dibanding channel, lalu susun rencana pengembangan (format diulang, durasi target, hook detik pertama, paket hook, komentar tersemat, cek retensi). Pakai saat Kings minta analisis channel, kenapa views mentok, performa video terakhir, cara mengembangkan channel, atau strategi Shorts berikutnya, kelayakan dan pendaftaran Program Partner YouTube (YPP), tingkat awal fan funding, bagi hasil iklan Shorts, konten khusus pelanggan, pedoman resmi dan quickstart YouTube (yt_policies_guidelines, yt_quickstart), risiko repetitif/tidak memuaskan ala audit Ethan 260 niche, atau menjaga jadwal dua sesi sehari Hozin Wate menuju 1.000 subscriber dan 4.000 jam/10 juta Shorts sebelum syarat naik 1 Februari 2027."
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

## 7. Pelajaran audit video 28 Desember 2026 (aturan kerja channel Hozin Wate)

Kings meminta hasil audit beberapa video YouTube pada 28 Des 2026 dijadikan aturan kerja tetap di skill ini. Pelajarannya:

### TubeBuddy: tiga pengaturan Studio (sudah terpasang 28 Des 2026)

- **Kata kunci channel** membantu algoritma memahami channel ini tentang apa. Terpasang: fakta geografi, peta dunia, tempat aneh di dunia, fakta mengejutkan, shorts fakta, geografi Indonesia, cerita animasi, fakta unik, gaming santai, live gaming. Unsur gaming sengaja tipis-tipis di akhir karena live bakso adalah game live interaktif dan video panjang kadang gameplay; fakta geografi tetap utama.
- **Setelan upload default**: deskripsi templat berisi ajakan subscribe, hashtag, dan baris "Dukung channel ini lewat Saweria: https://saweria.co/hozinking"; tag default fakta geografi, tempat aneh, peta dunia, fakta mengejutkan, shorts Indonesia; kategori Pendidikan; visibilitas default tidak publik. Tiap upload baru langsung terisi, tinggal disesuaikan paket hook-nya.
- **Kombinasi tag strategis** di tiap video: tag spesifik topik video + tag niche channel, bukan tag acak. Ini bagian dari paket hook lengkap.
- Pengaturan ini tidak membuat viral semalam; fungsinya membuat YouTube mengategorikan konten dengan benar agar direkomendasikan ke penonton yang tepat, terutama channel yang formatnya beragam.

### Monetisasi channel AI faceless

- Channel AI ditolak monetisasi **bukan karena AI-nya**, tapi karena konten templat berulang tanpa nilai tambah (inauthentic/template content).
- Aturan turunannya: tiap video wajib punya **sudut unik dan riset sendiri**, bukan pola yang sama persis diulang; format divariasikan antar-rangkaian (Geography, cerita balok 3D, kartun 2.5D, Mi Short, horor) sambil format utama yang terbukti tetap diulang dengan sudut baru.
- Uji tiap ide: kalau video ini bisa dibuat siapa saja dari templat yang sama tanpa riset, itu tanda templat; tambahkan fakta terpilih, sudut Kings, dan ciri khas channel.

### Penjara penayangan Shorts (vidIQ)

- Shorts cenderung mentok di ambang yang sama untuk banyak kreator: **0, 1 ribu, 10 ribu, 30 ribu penayangan** ("view jail"). Ini model kreator, bukan angka resmi YouTube.
- Mentok di 0 biasanya format/topik tidak jelas; mentok di 1 ribu biasanya tetap menonton dan rata-rata tonton belum cukup kuat untuk didorong ke kelompok penonton berikutnya.
- Keluar dari tiap penjara dengan sinyal yang sama: **tetap menonton dan rata-rata tonton kuat**, akhir loop, share dan komentar. **Target Kings: tetap menonton minimal 60% baru dianggap lumayan** (28 Des 2026). Danau Nyos menembus penjara 1 ribu dalam sekitar 1 jam (912 penayangan, tetap menonton 54,4%); target berikutnya penjara 10 ribu.
- Nilai tiap video terhadap penjara yang sedang dihadapi channel, bukan terhadap channel raksasa.

### Penayangan berhenti setelah 24-72 jam

- Di jam-jam pertama YouTube menguji video ke kelompok penonton kecil, lalu memutuskan lanjut didorong atau berhenti berdasarkan tetap menonton, rata-rata tonton, dan kepuasan penonton. Itulah sebabnya penayangan sering berhenti setelah 24-72 jam.
- **Jam pertama adalah ujian algoritma.** Nilai tetap menonton dan penayangan jam pertama tiap video; bandingkan antar-jam tayang (tes 19.30 vs 12.15 WIB) dan antar-format untuk menentukan jam dan format patokan berikutnya.
- Video yang berhenti bukan vonis channel; perbaiki frame/detik pertama, kepadatan isi, dan durasi pada video berikutnya, bukan menghapus dan mengunggah ulang video yang sama.

### Hal membosankan yang konsisten (Danny Why)

- Video Danny Why "this is boring, but it will BLOW UP your channel" (25 Des 2026): yang meledakkan channel bukan trik instan, tapi **hal membosankan yang konsisten**, yaitu riset topik, hook yang dipikirkan, dan perbaikan kecil tiap video, diulang terus.
- Aturan turunannya: tiap video berikutnya wajib satu perbaikan terukur dari video sebelumnya (frame pertama, kepadatan detik awal, durasi, takarir, suara), dan kemajuannya dibaca dari data Studio, bukan perasaan. Konsistensi format dan jadwal mengalahkan sesekali viral.

### Cara baru lebih cepat monetisasi (Danny Why, 8 Des 2026)

- Video Danny Why "Cara Baru Lebih Cepat Mendapatkan Monetisasi di YouTube" (8 Des 2026) membahas misteri YouTube, logika algoritma, topik dan persaingan, pentingnya kecepatan, riset topik yang sedang tren, dan pertumbuhan channel.
- **Topik dan persaingan**: pilih topik dengan **persaingan rendah tapi minat penonton tinggi**. Untuk Hozin Wate artinya fakta geografi/tempat aneh yang belum ramai dibuat channel Indonesia, bukan topik yang sudah dibanjiri channel besar; cek dulu berapa banyak video sejenis dan seberapa besar channel pembuatnya sebelum produksi.
- **Kecepatan**: bergerak cepat mengikuti tren fakta yang relevan selagi topiknya hangat, karena algoritma mendorong topik yang sedang dicari/ditonton. Tren yang tidak nyambung niche channel dilewatkan; kecepatan tidak membenarkan gonta-ganti format.
- **Riset topik tren**: sebelum produksi, riset singkat topik yang sedang naik (pencarian YouTube, video sejenis yang baru naik, berita/peristiwa yang memancing rasa penasaran geografi) lalu pilih sudut unik Kings, sesuai aturan anti-templat di atas.
- **Produksi cepat tanpa mengorbankan hook dan riset**: jalur produksi dibuat ringkas (templat paket hook, renderer yang sudah ada, suara Gadis ekspresif) supaya video tren bisa tayang selagi hangat, tapi standar tidak turun: semua hook, daging sejak detik pertama, target tetap menonton minimal 60%, upload private dulu, penanda AI diurus Kings.
- **Pertumbuhan channel**: monetisasi lebih cepat datang dari rangkaian video satu niche yang konsisten menembus penjara penayangan, bukan satu video viral acak; kecepatan dipakai untuk mengulang format terbukti dengan topik tren yang tepat, bukan mengejar semua tren.

### Aturan Kings yang berlaku di semua pekerjaan channel

- **Semua hook**: judul, deskripsi, tag, thumbnail/sampul, dan detik pertama video semuanya hook kuat alias daging semua; tidak ada yang asal isi. Thumbnail live landscape AI HD; sampul Shorts dari frame video paling menarik dan lulus tes mute.
- **Gaya suara**: cepat, semangat, daging sejak detik pertama, seperti video patokan "20 Keanehan Peta Indonesia"; narasi perempuan bawaan Gadis ekspresif, Ardi hanya bila diminta.
- **Upload private dulu** untuk dicek Kings, publik/jadwal hanya atas perintah eksplisitnya per video.
- **Penanda AI diurus Kings sendiri**, jangan disentuh atau diubah di video mana pun.
- **Komentar dibalas sesuai konteks** dengan bahasa santai. Haters (misalnya "haha AI slop") dibalas tegas dan percaya diri tapi berkelas; bila tetap kekeh, mode serius lebih keras; bila masih berlebihan dan mengganggu, sembunyikan komentarnya dan blokir akunnya dari channel.
- **Jangan pernah menghentikan live** Kings untuk alasan apa pun; yang boleh diubah hanya metadata live.

### Membereskan Studio sebelum tahun berganti (ARAH KREATOR)

- Video ARAH KREATOR "Cuma 3 Menit! Lakukan Ini di YouTube Studio Sebelum Tahun Berganti" (27 Des 2026): jangan memasuki tahun baru dengan channel berantakan; bereskan fondasi di Studio agar algoritma lebih mudah membaca topik channel dan tepat sasaran. Tiga hal wajibnya:
  1. **Bersihkan jejak video lama yang tidak relevan** (private-kan yang benar-benar mengaburkan topik channel).
  2. **Rapikan kata kunci channel, foto profil, dan banner** agar visual dan metadata satu arah dengan niche.
  3. **Evaluasi data performa** video terbaik: CTR dan durasi tonton, lalu jadikan pola pemenangnya patokan produksi berikutnya.
- Aturan turunan untuk Hozin Wate: audit fondasi ini dilakukan berkala (akhir bulan/akhir tahun), bukan tiap hari. Video lama tidak dihapus sembarangan dan tidak di-private tanpa perintah eksplisit Kings, karena sebagian video lama adalah mesin pencarian dan live gaming adalah bagian sah channel; yang dibersihkan hanya yang benar-benar tidak relevan dan disetujui Kings. Kata kunci channel sudah dirapikan 28 Des 2026 (fakta geografi utama, gaming tipis-tipis); foto profil dan banner dicek kesesuaiannya dengan niche fakta/geografi tiap audit fondasi. Evaluasi CTR dan durasi tonton dibaca dari Studio Analytics Kings, bukan dikarang dari data publik.

### 7 aturan YouTube 2027 (Ternyata Begini) — klaim video, wajib diverifikasi

- Video Ternyata Begini menyebut 7 aturan YouTube 2027, antara lain: mulai **1 Februari 2027 syarat jam tayang monetisasi disebut naik dari 4.000 menjadi 8.000 jam**, konten game yang terlalu sadis, judul yang tidak jujur (clickbait menyesatkan), musik berhak cipta, tautan yang dibagikan, konten AI, unggah ulang video yang dihapus, dan jalur penayangan Shorts.
- **Statusnya klaim video, bukan fakta pasti.** Angka dan tanggal di atas tidak boleh disampaikan ke Kings sebagai kepastian sebelum diverifikasi di YouTube Studio (halaman monetisasi channel) atau pengumuman resmi YouTube. Bila Studio menunjukkan syarat berbeda, angka Studio yang berlaku.
- Aturan turunan yang aman diterapkan tanpa menunggu verifikasi: judul hook tetap jujur pada isi video (hook kuat bukan clickbait bohong); musik hanya yang bebas hak cipta atau buatan sendiri; gameplay/live gaming menghindari adegan terlalu sadis; tautan di deskripsi hanya yang sah dan relevan (Saweria Kings); konten AI tetap sudut unik dan riset sendiri sesuai aturan anti-templat, penanda AI diurus Kings; video yang dihapus tidak diunggah ulang apa adanya; jam tayang dikejar dari rangkaian video dan live yang konsisten, bukan jalan pintas. Bila syarat jam tayang benar naik, jawabannya mempercepat rangkaian format terbukti dan live terjadwal, bukan mengubah standar kualitas.

### Demonetisasi channel AI (Nizerpedia, 26 Des 2026) — klaim video, wajib diverifikasi

- Video Nizerpedia "100 Hari Pakai Channel AI, Lalu Tiba-Tiba Demonetisasi" (26 Des 2026) membahas aturan **inauthentic content** (konten tidak autentik), demonetisasi meski **0 strike**, deteksi AI otomatis, larangan AI persona sensitif, titik audit reviewer, syarat YPP 2027, dan kunci aman monetisasi.
- **Statusnya klaim video, bukan fakta pasti.** Rincian aturan, cara deteksi, dan syarat YPP 2027 di video itu tidak boleh disampaikan ke Kings sebagai kepastian sebelum diverifikasi di YouTube Studio (halaman monetisasi channel) atau pengumuman resmi YouTube. Bila Studio menunjukkan aturan berbeda, aturan Studio yang berlaku.
- Pelajaran intinya sejalan dengan aturan anti-templat di atas: yang dihukum bukan pemakaian AI-nya, melainkan konten massal berulang tanpa nilai tambah. Demonetisasi bisa datang tanpa strike, jadi "belum pernah kena teguran" bukan bukti aman.
- Aturan aman turunannya untuk Hozin Wate, diterapkan tanpa menunggu verifikasi:
  - **Konten asli bernilai tambah**: tiap video hasil riset sendiri, fakta terpilih dan diverifikasi, bukan salinan naskah atau pola video orang.
  - **Bukan templat**: pola format boleh diulang, tapi isi, sudut, dan penyajian tiap video berbeda nyata; hindari produksi massal yang terlihat sama persis dari video ke video.
  - **Sudut unik tiap video**: hook, fakta pembuka, dan kesimpulan khas Kings; uji templat di bagian monetisasi AI faceless tetap dipakai sebelum produksi.
  - **AI persona sensitif dihindari**: jangan membuat persona AI yang menyerupai orang nyata atau membahas topik sensitif seolah-olah manusia; narasi Gadis ekspresif dan visual peta/animasi channel ini tidak menyamar jadi orang.
  - **Siap diaudit reviewer**: simpan jejak riset tiap video (sumber fakta, paket hook, berkas produksi) supaya orisinalitasnya bisa ditunjukkan bila channel ditinjau untuk monetisasi.
  - **Syarat YPP dikejar dengan rangkaian konsisten**: format terbukti diulang dengan sudut baru dan live terjadwal, bukan jalan pintas; angka syarat yang berlaku dibaca dari Studio, bukan dari video audit.
  - Penanda AI tetap diurus Kings sendiri dan tidak disentuh, sesuai aturan Kings di atas.

### Audit full video Nizerpedia (ditonton utuh 28 Des 2026 atas permintaan Kings)

Video 12 menit 31 detik ditonton dan diaudit utuh: transkrip lengkap 346 segmen (±2.089 kata), frame berkala tiap 30 detik, dan audio (loudness terukur -15,7 LUFS). Bukan hanya deskripsinya.

**Isi dan cara penyampaian:**
- Cerita fiktif tokoh "Nizer/Nazar", kreator full AI yang sudah monetisasi, diceritakan hari ke-1 sampai hari ke-100 sampai email penangguhan Program Partner masuk. Formatnya dialog narator vs tokoh sombong yang selalu membantah, lalu narator menjelaskan jebakannya. Struktur 8 babak sesuai deskripsi.
- Visualnya ironis: satu karakter kartun hoodie merah yang sama di ruangan yang sama berulang hampir sepanjang video, diselingi slide infografis (6 titik audit, kubu A vs B, tombol label AI) dan takarir bawah. Artinya video yang memperingatkan soal templat itu sendiri terasa templat; pelajarannya, peringatan yang benar tidak otomatis membuat penyajiannya orisinal. Untuk Hozin Wate jangan meniru format satu karakter diam berulang ini.
- Hook pembukanya kuat dan jujur pada isi: kehilangan penghasilan dalam 100 hari bukan karena AI, tapi kesombongan kecil. Penutupnya pertanyaan kubu untuk memancing komentar. Pola hook dan penutup pemancing diskusi ini boleh ditiru, isinya tetap harus riset sendiri.

**Klaim video, dinilai satu-satu:**
1. *Inauthentic content menggantikan konten berulang sejak pertengahan 2025, yang diburu pola produksi massal templat yang judulnya bisa ditukar kata topiknya.* Masuk akal dan sejalan sumber resmi di bagian 8 (nama berubah 15 Juli 2025, dinilai level channel). Ini klaim terkuat video ini.
2. *Reviewer membaca 10 judul berurutan dan memutar 3 video terakhir berdampingan; enam titik audit: tema channel, video terpopuler, video terbaru, penyumbang jam tayang terbesar, judul/thumbnail, halaman Tentang.* Masuk akal sebagai cara kerja peninjauan, tapi angka persisnya (10 judul, 3 video, 6 titik) klaim video, bukan prosedur resmi yang diumumkan. Pakai sebagai daftar periksa kesiapan, bukan kepastian.
3. *Hak cipta dan monetisasi dua pintu berbeda; bersih klaim hak cipta tetap bisa ditolak reused/inauthentic, dan berlaku seluruh channel.* Benar dan sejalan bagian 8.
4. *Uang cair bukan bukti aman; peninjauan berjalan bergelombang berkala.* Masuk akal; demonetisasi tanpa strike memang dikenal di kebijakan resmi.
5. *Sejak Mei 2026 deteksi AI otomatis diperluas, label AI bisa ditempel sistem dan permanen bila ada metadata generasi; sejak Agustus 2026 video berlabel otomatis terkumpul di tab Konten.* Tanggal dan mekanismenya klaim video, wajib diverifikasi di Studio/pengumuman resmi sebelum disampaikan sebagai fakta. Yang resmi: YouTube bisa memasang label manual dan menangguhkan monetisasi bila pengungkapan wajib konsisten diabaikan (bagian 8).
6. *Pembaruan Juli 2026 membagi inauthentic jadi tiga kategori, kategori ketiga memburu persona AI pakar topik sensitif (dokter, investasi, hukum) dan format itu tidak boleh dimonetisasi.* Arahnya sejalan kebijakan resmi soal persona AI topik sensitif, tapi tanggal, jumlah kategori, dan rumusan persisnya klaim video. Aturan amannya tetap: Hozin Wate tidak membuat persona AI ahli kesehatan/keuangan/hukum.
7. *Menghapus beberapa video bermasalah dan mengganti judul/thumbnail tidak menyelamatkan channel yang jejak produksi massalnya masih terlihat.* Masuk akal karena penilaian level channel; perbaikan harus mengubah pola produksi, bukan kosmetik.
8. *Mulai Februari 2027 syarat masuk ulang naik jadi 8.000 jam tayang atau 20 juta tayangan Shorts dalam 90 hari.* Klaim video yang sama dengan video Ternyata Begini; belum terverifikasi resmi. Jangan disampaikan ke Kings sebagai kepastian; angka yang berlaku dibaca dari halaman monetisasi Studio.

**Artinya untuk Hozin Wate:**
- Tiga gabungan penyebab di akhir video adalah daftar hindari yang tepat: (1) produksi massal satu templat kosong tanpa sudut manusia berbeda, (2) visual AI fotorealistik tanpa pengungkapan jujur, (3) persona pakar AI topik sensitif. Channel Kings saat ini tidak melakukan ketiganya: Geography memakai citra satelit asli dan fakta terpilih, horor/animasi jelas fiksi non-realistis, tidak ada persona ahli.
- Risiko terdekat channel ini bukan persona sensitif, melainkan kemiripan antar-video dalam satu format bila produksi dipercepat. Jaga tiap video berbeda nyata: tempat/pamali/alur baru, hook dan fakta pembuka baru, visual tidak daur ulang apa adanya. Konten yang sudah dipakai tidak dipakai lagi; tipenya boleh, isinya selalu baru (keputusan Kings 28 Des 2026).
- Aset yang sudah dibuat disimpan di perpustakaan bersama `~/workspace/aset-bersama/` (karakter balok 3D, adegan Sen Yapardın, templat Mi Short, renderer Geography, suara/musik sintetis, font, templat paket hook) supaya video berikutnya tinggal memakai ulang dan menambah, bukan membuat dari nol (keputusan Kings 28 Des 2026). Aset dan tipe boleh dipakai ulang dengan topik baru; konten yang sudah tayang tidak didaur ulang. Aset baru dari tiap produksi ditambahkan ke perpustakaan itu dan dicatat di README-nya.
- Siapkan enam titik audit versi video ini sebagai cermin berkala: tema channel jelas, video terpopuler orisinal, video terbaru tidak kembar templat, penyumbang jam tayang bersih, judul/thumbnail hook jujur, halaman Tentang mencerminkan niche. Cek saat audit fondasi, bukan tiap hari.
- Penanda AI tetap diurus Kings sendiri; bagian Dosis adalah memastikan isi tidak masuk kategori wajib ungkap yang disamarkan: tidak meniru orang nyata, tidak mengubah rekaman peristiwa nyata, tidak menyajikan adegan realistis palsu sebagai asli.

### Meledakkan channel Shorts dalam 7 hari (Isaac, diaudit 28 Des 2026 atas permintaan Kings)

Video Isaac "I Blew Up a Shorts Channel in 7 Days!" (https://www.youtube.com/watch?v=QXfugR3ZIAs, 18 menit 29 detik, ±1,16 juta penayangan saat dicek) dibaca transkrip lengkapnya (±2.512 kata, subtitle Inggris resmi). Isinya tantangan membuat channel Shorts baru dari nol ("Heisenberg") dan menembus 1 juta penayangan satu Short dalam 7 hari. Catatan jujur: transkrip berakhir di menit 17.40 dengan pesan moral, dan **target 1 juta itu tidak tercapai di dalam video**; video ini cerita proses dan kegagalan, bukan bukti resep pasti viral. Ada sisipan sponsor domain .store yang tidak relevan.

**Yang dia lakukan, berurutan:**
1. **Hari 0, riset niche dari feed nyata**: 3 jam scroll Shorts/Instagram/TikTok, mencatat channel dan video yang berulang muncul. Yang dipilih: **cerita bisnis** ("kenapa perusahaan ini melakukan hal aneh yang terdengar bodoh sampai dijelaskan, lalu terasa jenius"), konten yang membuat penonton merasa pintar. Alasannya niche itu sedang dapat perhatian, bukan karena dia paling suka.
2. **Branding terasa manusia**: nama orang asli (Heisenberg), font dan palet warna sederhana, gaya seni low-poly (diakui terinspirasi Fern), banner Canva, akun Instagram dan TikTok sekalian dibuat. Prinsipnya jangan terlihat seperti perusahaan media besar atau guru otomasi YouTube.
3. **Resep viral lamanya**: ide dari daftar riset (topik tren, emosi terpicu, penonton di bawah 30 tahun merasa relate) → naskah sendiri → voiceover ElevenLabs → potong jeda hening di Premiere → animasi sederhana Canva + cuplikan film dari YouTube → keyframe gerakan, takarir otomatis tempo cepat, musik tren, efek suara → ekspor → posting juga ke TikTok/Instagram.
4. **Video 1 gagal, dibedah tiga masalah**: (a) topiknya membuat penonton merasa "doomed"/suram, padahal orang membuka Shorts untuk dopamine cepat saat istirahat; (b) intro hanya data mengejutkan tanpa taruhan (stakes) dan tanpa alasan peduli; (c) tidak ada payoff/solusi di akhir, hanya lelucon. Patokan lamanya: video viral di channel 2023-nya di atas **80% swipe rate (tetap menonton versi metrik dia) dan 90% retensi**.
5. **Video 2 (aturan aneh penjara Brasil: napi mengurangi hukuman dengan membaca buku) meledak relatif**: 21 ribu penayangan 24 jam, 80% swipe rate, 96% retensi. Perubahan kuncinya yang dia sebut "secret sauce": **mengambil transkrip video yang sudah viral (Zack D Films), memasukkannya ke ChatGPT, dan meminta naskah baru topik lain dengan struktur yang sama**, ditambah hook lebih baik dan akhir yang sebenarnya. Catatan: dia juga menahan video ini sehari ekstra karena merasa algoritma butuh pemanasan, dan mengaku itu keputusan bodoh; jangan ditiru menahan video jadi.
6. **Video 3 (kenapa Yamaha membuat segalanya) gagal meski proses sama dan visual dipoles sejam ekstra.** Dibandingkan berdampingan dengan video Zack D Films dari mata doomscroller, kesimpulannya: naskah sudah setara karena strukturnya disalin, **yang kalah adalah visual**; animasi Zack liar dan terus mengunci mata, visual dia cuplikan film acak + animasi Canva. Pelajaran: struktur naskah bisa disalin, kualitas visual tidak bisa disalin dengan prompt.
7. **Video terakhir (Nescafe mengubah budaya minum Jepang) memakai struktur channel psikologi keputusan yang sedang naik, tiga hal**: (a) **penonton dijadikan tokoh di dalam cerita sejak kalimat pertama** dan masalah utama langsung dinyatakan, jadi penonton punya taruhan pribadi ("Kamu perusahaan kopi raksasa, dan kamu punya masalah", bukan "Bagaimana Nescafe mempopulerkan kopi di Jepang"); (b) **solusi dibuka langkah demi langkah**; (c) **akhir mengungkap cerita aslinya** (ternyata Nescafe pelakunya selama ini). Visualnya naik kelas pakai video AI: storyboard digambar manual dulu (shotlist AI gagal), deskripsi adegan ditulis, gambar dibuat, lalu dianimasikan satu-satu; tetap makan waktu seharian meski AI.
8. **Pesan penutupnya membalik semuanya**: rahasia Isaac lama bukan resep, tapi dia peduli dan membuat Shorts karena seru, bukan mengejar 1 juta penayangan, tantangan 7 hari, atau membuktikan diri. Seminggu menyalin orang lain demi penayangan adalah yang membuat hasilnya terasa kosong.

**Bisa diterapkan ke Hozin Wate:**
- **Riset niche dari feed nyata dan mencatat yang berulang muncul** sudah sejalan riset topik tren Kings; tambahkan kebiasaan mencatat channel/video pembanding Indonesia yang berulang di feed fakta/geografi sebelum memilih topik.
- **Uji topik dopamine**: hindari sudut yang membuat penonton merasa suram tanpa payoff; fakta gelap seperti Danau Nyos tetap boleh asal hook-nya rasa penasaran dan akhirnya ada penjelasan/payoff yang memuaskan, bukan sekadar menakut-nakuti. Ini nyambung target tetap menonton minimal 60% Kings; patokan Isaac 80% swipe rate + 90% retensi adalah patokan channel viral mapan, bukan target wajib channel Kings sekarang.
- **Bedah kegagalan tiga titik** tiap video berhenti: topiknya salah rasa, intro tanpa taruhan/alasan peduli, akhir tanpa payoff. Pakai sebagai daftar periksa sebelum produksi berikutnya, dibaca dari data Studio.
- **Struktur naskah terbukti boleh dipelajari polanya** (hook berangka, taruhan, langkah, payoff, loop), dan **penonton dijadikan tokoh** sangat cocok Geography/horor: "Kamu terdampar di titik ini, manusia terdekat ada di luar angkasa" lebih mengunci daripada "Point Nemo adalah titik terjauh". Solusi langkah demi langkah dan pengungkapan di akhir juga cocok format fakta aneh Kings.
- **Visual adalah pembeda yang tidak bisa disalin prompt**: investasi di visual khas (satelit asli beroverlay kontras, balok 3D, kartun 2.5D, aset bersama) lebih menentukan daripada menyalin struktur naskah orang. Storyboard manual sebelum render, seperti video terakhirnya, menghemat render ulang.
- **Branding terasa manusia dan konsisten** (nama, font, palet, gaya seni tetap) sejalan fondasi channel Kings; posting silang TikTok/Instagram/Reels adalah jalur kedua yang sudah dibahas, bukan pengganti YouTube.
- **Pesan moralnya sejalan aturan Kings**: jangan menyalin orang demi penayangan; format dan aset boleh dipakai ulang, isi selalu baru dan dibuat karena memang ingin dibuat. Itu juga perlindungan anti-templat/inauthentic di bagian monetisasi.

**Tidak bisa / jangan diterapkan:**
- **Menyalin transkrip video viral ke AI untuk naskah topik lain apa adanya** jangan dijadikan cara kerja: itu persis pola templat yang dihukum inauthentic content dan menggerus sudut unik Kings. Yang boleh diambil hanya pola strukturnya secara umum, naskah tetap riset dan tulisan sendiri.
- **Cuplikan film/YouTube orang lain sebagai visual** jangan ditiru: risiko hak cipta dan reused content (bagian 8); visual Kings buatan sendiri/satelit berlisensi.
- **Voiceover ElevenLabs berbayar dan musik tren** tidak wajib; Kings memakai Gadis ekspresif dan musik sintetis sendiri, layanan berbayar wajib izin Kings. Musik tren berhak cipta juga risiko klaim.
- **Target 1 juta dalam 7 hari dan niche cerita bisnis** bukan target/niche Kings; jangan ganti niche Geography yang sedang dibangun hanya karena video ini. Angka 80%/90% dia bukan janji algoritma.
- **Menahan video jadi sehari untuk "pemanasan algoritma"** diakui dia sendiri bodoh; jadwal tayang Kings tetap sesuai tes jam yang disepakati.

**Bedah ulang menit 8.25 sampai akhir (diminta Kings 28 Des 2026 malam, "itu daging triknya"):** bagian itu ditonton ulang dari transkrip resmi dan frame storyboard. Dagingnya persis di 8.28–8.41: setelah video pertama gagal dan dibedah tiga masalah (topik suram, intro tanpa taruhan/alasan peduli, akhir tanpa payoff), Isaac menonton video sejenis dari YouTuber lain dan menemukan trik yang disebut beberapa kreator: **ambil transkrip video yang sudah viral, masukkan ke ChatGPT, minta naskah baru untuk topik berbeda dengan struktur yang sama**. Dia menerapkannya memakai struktur Zack D Films untuk topik napi Brasil yang mengurangi hukuman dengan membaca buku, lalu produksi seperti biasa (voiceover, footage, animasi, edit, takarir, musik, SFX). Hasil yang dia tunjukkan: **21 ribu penayangan dalam 24 jam, 80% tetap menonton, 96% retensi**, komentar dan subscriber mulai masuk; dia menyebut naskah teroptimasi itu "secret sauce".

Kenapa trik ini bekerja, dibedah jujur:
1. **Yang dipinjam bukan topiknya, tapi arsitektur retensinya**: urutan hook, kapan taruhan dinyatakan, kapan celah rasa penasaran dibuka dan ditutup, eskalasi fakta, titik balik, payoff, dan kalimat penutup. Struktur video viral sudah terbukti menahan penonton sampai akhir, jadi naskah baru mewarisi pacing yang terbukti, bukan menebak dari nol.
2. **Tapi buktinya tidak bersih**: bersamaan dengan trik itu dia juga mengganti topik suram menjadi topik penasaran yang memberi dopamine, memperbaiki hook, dan memberi akhir yang sebenarnya. Jadi lonjakan video Brasil tidak bisa diklaim murni karena transkrip; tiga perbaikan lain ikut bekerja.
3. **Trik yang sama gagal di video berikutnya** (Yamaha, proses sama, visual dipoles sejam ekstra): naskah setara karena strukturnya disalin, yang kalah visualnya dibanding animasi liar Zack D Films. Kesimpulan Isaac sendiri: struktur bisa disalin satu prompt, kualitas visual tidak. Jadi trik transkrip adalah pengungkit naskah, bukan jaminan viral.
4. **Akhir video membalik triknya**: seminggu menyalin orang demi penayangan terasa kosong; rahasia Isaac lama adalah peduli dan membuat karena seru. Trik ini alat, bukan identitas channel.

**Cara aman menerapkannya ke Hozin Wate (versi Kings, bukan salin mentah):**
1. Pilih 2–3 video pembanding yang terbukti viral di niche sama (fakta/geografi/tempat aneh) plus video Kings sendiri yang paling tinggi tetap menontonnya. Jangan satu video saja, supaya yang diambil pola umumnya, bukan sidik jari satu kreator.
2. Bedah tiap transkrip jadi **peta beat abstrak**, bukan kalimatnya: detik 0–2 hook jenis apa (angka, penonton jadi tokoh, pertanyaan), kapan taruhan dinyatakan, berapa fakta sebelum titik balik, kapan reveal/payoff, bagaimana kalimat terakhir menyambung ke awal (loop). Catat juga panjang kalimat dan tempo.
3. Gabungkan peta beat itu jadi templat struktur Hozin Wate sendiri, lalu tulis naskah topik baru dari riset sendiri memakai templat itu. Fakta dan angka hook tetap diverifikasi sumbernya; tidak ada kalimat, lelucon, atau urutan khas kreator lain yang ikut tersalin.
4. Contoh pemetaan Geography: 0–2 detik penonton jadi tokoh + angka hook ("Kamu terdampar di titik ini, manusia terdekat ada di luar angkasa"), 2–5 detik taruhan/alasan peduli, lalu eskalasi 2–3 fakta makin aneh, titik balik di tengah, payoff penjelasan di akhir, kalimat terakhir membuka loop ke hook. Ini menyambung target tetap menonton minimal 60% Kings.
5. Uji satu video, baca tetap menonton dan retensinya di Studio, bedah tiga titik bila berhenti (topik, intro, akhir) plus visual. Bila struktur sudah kuat tapi angka berhenti, yang diperbaiki visualnya, seperti pelajaran video Yamaha, bukan menyalin struktur lain lagi.
6. Batas keras: jangan memasukkan transkrip viral ke AI untuk menghasilkan naskah topik lain yang meniru kalimat dan ritme khasnya apa adanya. Itu pola templat yang dihukum inauthentic content (bagian 8) dan menggerus sudut unik Kings. Yang dipinjam hanya pola struktur umum yang juga dipakai banyak kreator; isi, sudut, dan kata-kata selalu orisinal.

### Prosedur trik struktur viral Isaac, diterapkan langsung oleh Dosis (perintah Kings 28 Des 2026)

Kings memerintahkan trik Isaac menit ±8.34 diterapkan **langsung oleh Dosis, bukan lewat ChatGPT**: ambil struktur naskah video yang sudah viral, tulis topik baru dengan struktur yang sama, isinya tetap riset sendiri agar tidak kena konten templat/inauthentic. Ini prosedur tetap tiap menulis naskah Shorts:

1. **Pilih video pembanding yang terbukti**: video viral di niche berdekatan (fakta, geografi, cerita animasi) dari riset feed/tren, bukan video acak. Catat tautan, penayangan, dan kenapa dipilih di folder produksi sebagai jejak riset.
2. **Bedah strukturnya, bukan kalimatnya**: baca transkripnya lalu petakan hanya kerangkanya ke lima bagian — (a) **hook** detik 0–2: janji/angka/kontras apa yang membuat berhenti scroll; (b) **taruhan**: kenapa penonton harus peduli, penonton dijadikan tokoh dengan masalah pribadi; (c) **eskalasi**: fakta/langkah dibuka bertahap, tiap kalimat menambah dan membuka pertanyaan baru; (d) **payoff**: jawaban/pengungkapan yang dijanjikan hook, benar-benar dibayar di akhir; (e) **loop**: kalimat/frame terakhir menyambung ke awal agar ditonton ulang. Tulis peta struktur ini dengan kata sendiri, satu baris per bagian, beserta durasi tiap bagian.
3. **Buang isinya, simpan rangkanya**: tidak ada kalimat, frasa khas, urutan fakta, atau lelucon dari video pembanding yang ikut. Yang berpindah hanya fungsi tiap bagian dan ritmenya. Bila satu bagian tidak cocok topik Kings, ubah fungsinya, jangan paksakan.
4. **Isi dengan riset sendiri**: topik baru dari riset tren Kings, setiap angka hook diverifikasi dari sumber nyata dan disimpan sumbernya. Sudut unik wajib beda nyata dari video pembanding dan dari video Kings yang sudah tayang (anti daur ulang: aset dan tipe boleh dipakai ulang, isi tidak).
5. **Tulis naskah dari peta struktur**: penonton tokoh sejak kalimat pertama, daging sejak detik pertama, gaya suara patokan Kings (cepat, semangat), narasi Gadis ekspresif, durasi padat 30–40 detik, akhir payoff + loop. Judul, thumbnail, deskripsi, tag, komentar tersemat semuanya hook jujur sesuai isi.
6. **Uji anti-templat sebelum render**: baca naskah berdampingan dengan peta struktur — bila kalimatnya masih bisa ditukar kata topiknya dengan video pembanding, tulis ulang. Bila tiga video berturut-turut memakai peta yang sama persis, ganti pembanding/strukturnya. Visual wajib khas Kings (satelit asli overlay kontras, balok 3D, kartun 2.5D, aset bersama), karena pelajaran Isaac: struktur bisa ditiru, visual yang mengunci mata tidak.
7. **Ukur dan bedah**: setelah tayang, cek tetap menonton jam pertama terhadap target Kings minimal 60%. Bila berhenti, bedah tiga titik (topik, intro/taruhan, akhir/payoff) plus visual, dan catat struktur mana yang menang untuk dipakai lagi dengan topik baru.

Batasnya tegas: prosedur ini mempelajari **pola** struktur yang terbukti bekerja, bukan menyalin transkrip atau membuat naskah tukar-topik. Itu yang membedakannya dari pola templat yang didemonetisasi sebagai konten tidak autentik.

## 8. Daftar risiko resmi untuk channel Hozin Wate (sumber YouTube Help, dicek 28 Des 2026)

Kings meminta dicari hal-hal berbahaya lain untuk channel-nya dari sumber resmi. Daftar ini dari halaman resmi YouTube Help, bukan klaim video. Aturan Kings tetap berlaku di atasnya: semua hook tapi jujur, upload private dulu, penanda AI diurus Kings sendiri, jangan pernah menghentikan live.

### Teguran Pedoman Komunitas
- Pemicu: konten, komentar, tautan, postingan, atau thumbnail melanggar Pedoman Komunitas (berlaku juga untuk konten private/tidak publik).
- Akibat: pelanggaran pertama biasanya peringatan (pelatihan kebijakan opsional membuat peringatan berakhir setelah 90 hari); teguran pertama membekukan upload, live, jadwal publik, Premiere, dan thumbnail kustom selama 1 minggu; teguran kedua 2 minggu; 3 teguran dalam 90 hari channel dapat dihapus permanen. Menghapus konten tidak menghapus teguran.
- Hindari: cek tiap video, thumbnail, deskripsi, dan komentar tersemat sebelum publik; balasan komentar ke haters tetap tegas berkelas, tidak kasar, karena komentar channel sendiri juga kena aturan.

### Teguran hak cipta
- Pemicu: memakai musik, klip, gambar, atau aset orang lain tanpa hak; pemilik mengajukan permintaan penghapusan sah. Klaim Content ID berbeda dari teguran, tapi klaim bisa memblokir atau mengambil pendapatan video.
- Akibat: konten dihapus; teguran berakhir 90 hari bila Kursus Hak Cipta selesai; 3 teguran hak cipta dalam 90 hari akun dan channel terkait dapat dihentikan dan tidak bisa membuat channel baru.
- Hindari: musik hanya buatan sendiri, bebas lisensi jelas, atau dari pustaka YouTube; peta satelit pakai sumber berlisensi dengan atribusi (Esri seperti sekarang); jangan pakai klip film/anime/game orang sebagai isi utama; simpan bukti lisensi tiap aset di berkas produksi.

### Konten tidak autentik (inauthentic content, dulu konten berulang)
- Pemicu: video produksi massal, generik, berulang, terlihat dibuat dari templat; karakter di situasi sama dengan hasil sama berulang; slideshow gambar/teks bergulir dengan narasi minim; video AI dari templat generik tanpa wawasan sendiri. Sejak 15 Juli 2025 namanya inauthentic content, dinilai dari channel secara keseluruhan.
- Akibat: ditolak atau dicabut dari Program Partner YouTube (demonetisasi), meski tanpa strike.
- Hindari: format boleh diulang, isi pokok tiap video harus berbeda nyata dan bernilai kreatif/edukasi; riset dan sudut unik Kings tiap video (Geography tempat baru, horor pamali baru, cerita balok alur baru); jangan produksi massal video mirip dalam jumlah besar.

### Konten yang digunakan ulang (reused content)
- Pemicu: mengunggah ulang materi dari YouTube/sumber lain tanpa komentar orisinal berarti, modifikasi substansial, atau nilai edukasi/hiburan; kompilasi klip, video pendek dari media sosial lain, kumpulan lagu. Berlaku meski ada izin pemilik, dan terpisah dari hak cipta.
- Akibat: monetisasi dicabut dari seluruh channel bila reviewer tidak jelas melihat konten itu buatan Kings.
- Hindari: semua visual dan naskah dibuat sendiri; materi pinjaman hanya pendukung kecil dengan narasi dan sudut Kings yang dominan; konten yang sudah dipakai di channel tidak didaur ulang apa adanya.

### Clickbait dan metadata menyesatkan (kebijakan spam)
- Pemicu: judul, thumbnail, atau deskripsi yang secara jahat menyesatkan, menjanjikan isi yang tidak ada di video.
- Akibat: konten dihapus dan peringatan/teguran; monetisasi bisa ditangguhkan.
- Hindari: hook kuat tapi jujur; angka di judul Geography/horor harus fakta yang benar-benar dibahas; thumbnail dari frame video sendiri, bukan gambar mengejutkan yang tidak muncul.

### Spam dan praktik menyesatkan
- Pemicu: manipulasi engagement (bot, sub4sub, imbalan like/subscribe), engagement palsu, spam komentar, produksi massal otomatis/AI volume tinggi dengan perubahan minim, konten scraped, penipuan, pengalihan keluar platform untuk materi terlarang, menghindari deteksi.
- Akibat: monetisasi ditangguhkan, konten dihapus, teguran, sampai channel/akun dihentikan. Tiga teguran 90 hari channel dapat dihentikan.
- Hindari: ajakan like/komentar/subscribe biasa boleh; jangan beli views/subscriber, jangan sub4sub, jangan komentar promosi berulang di channel orang; komentar tersemat pemancing diskusi yang wajar saja; kecepatan produksi tidak berubah jadi banjir video mirip.

### Engagement palsu dan peniruan identitas
- Pemicu: meniru orang/channel lain, memakai AI meniru suara/wajah orang agar terlihat miliknya; menaikkan views/like/komentar secara artifisial, termasuk viewbotting live.
- Akibat: konten dan channel dapat dihentikan dan dihapus.
- Hindari: narasi Gadis adalah suara sintetis umum, bukan meniru orang nyata; jangan buat persona menyerupai kreator/orang terkenal; live bakso interaktif tumbuh dari penonton asli, tanpa bot penonton.

### Konten berbahaya dan kekerasan grafis
- Pemicu: mendorong aktivitas berbahaya/ilegal berisiko luka serius; tantangan berbahaya, prank mengancam; kekerasan berdarah untuk mengejutkan/menjijikkan, mayat, cairan tubuh, penyiksaan; fiksi/dramatisasi tanpa konteks jelas bahwa itu fiksi.
- Akibat: konten dihapus dan teguran, atau dibatasi usia bila konteks edukasi/dokumenter cukup.
- Hindari: horor siluet lampu minyak dan pamali tetap atmosfer, bukan gore; fakta bencana Geography (misalnya Danau Nyos) disampaikan edukatif tanpa gambar korban grafis; gameplay kekerasan biasa umumnya aman, montase kekerasan berlebihan sebagai fokus dihindari; jangan ajak penonton meniru pamali berbahaya atau tantangan apa pun.

### Kebijakan Shorts dan monetisasi Shorts
- Pemicu: Shorts tidak orisinal (klip film/TV tanpa edit, unggah ulang kreator lain, kompilasi tanpa konten orisinal), Shorts melanggar ramah pengiklan, Shorts lebih dari 1 menit berisi konten terklaim musik.
- Akibat: views tidak dihitung untuk bagi hasil, Shorts diblokir/tidak memenuhi syarat monetisasi; kebijakan channel secara keseluruhan tetap berlaku.
- Hindari: Shorts selalu orisinal buatan sendiri; musik buatan sendiri/bebas lisensi; durasi feed 25-35 detik sesuai pola channel juga menjauh dari masalah klaim musik panjang.

### Live streaming
- Pemicu: pelanggaran Pedoman Komunitas saat live (ucapan, visual, musik berhak cipta di latar, chat yang dibiarkan), viewbotting, tautan terlarang di deskripsi/chat.
- Akibat: teguran sama seperti video; teguran pertama membatasi live 7 hari, kedua 14 hari; live bisa dihentikan YouTube dan arsipnya dihapus. Catatan: Dosis tidak pernah menghentikan live Kings; risiko ini dicegah dari persiapan, bukan memutus live.
- Hindari: musik latar live hanya bebas lisensi/buatan sendiri; moderator/filter kata chat aktif untuk spam dan ujaran kebencian; judul/deskripsi/thumbnail live hook jujur; tautan Saweria sah dan relevan.

### Komentar
- Pemicu: komentar channel sendiri berisi pelecehan, ujaran kebencian, spam, tautan terlarang; membiarkan komentar penonton yang melanggar tanpa moderasi juga merugikan channel.
- Akibat: komentar dihapus, teguran ke channel untuk komentarnya sendiri, fitur komentar bisa dibatasi.
- Hindari: balas haters bertahap tegas berkelas lalu mode serius, terakhir sembunyikan/blokir; jangan balas dengan kata kasar atau serangan pribadi; saring komentar spam/judi/tautan mencurigakan.

### Tautan eksternal
- Pemicu: tautan ke pornografi, malware, phishing, akses ilegal konten berbayar/game/software, judi tidak bersertifikat, penipuan; termasuk URL ditulis di video, disamarkan, atau diarahkan lisan.
- Akibat: tautan atau konten dihapus, teguran untuk pelanggaran berat, 3 teguran channel dihentikan.
- Hindari: deskripsi hanya tautan sah Kings (Saweria https://saweria.co/hozinking dan domain sendiri yang bersih); jangan tautkan unduhan mod/APK bajakan, cheat, atau situs penambah subscriber; cek tautan lama di deskripsi video/gameplay lama saat audit fondasi.

### Konten AI dan pengungkapan
- Pemicu: konten AI realistis yang wajib diungkap tapi konsisten tidak diungkap: orang nyata tampak berkata/berbuat yang tidak dilakukannya, rekaman peristiwa/tempat nyata diubah, adegan realistis yang tidak terjadi, musik AI jadi fokus utama. Persona AI untuk topik sensitif (kesehatan, hukum, keuangan, politik) seolah ahli manusia tidak boleh dimonetisasi.
- Akibat: label AI dipasang manual oleh YouTube, konten dihapus, atau ditangguhkan dari Program Partner. Mengungkap AI saja tidak membatasi penonton atau kelayakan monetisasi. Animasi non-realistis dan bantuan produksi (naskah/outline) tidak wajib diungkap menurut halaman resmi.
- Hindari: penanda AI tetap diurus Kings sendiri sesuai keputusannya, Dosis tidak menyentuhnya; yang dijaga Dosis adalah isinya: tidak meniru orang nyata, tidak mengubah rekaman peristiwa nyata jadi seolah asli, peta Geography memakai citra satelit asli berlabel sumber, horor/animasi jelas fiksi, tidak ada persona AI ahli topik sensitif.

### Pedoman ramah pengiklan
- Pemicu: kata kasar di awal/sepanjang video, fokus darah/kekerasan/luka tanpa konteks, tema sangat seksual di judul/thumbnail, konten mengejutkan/menjijikkan, tindakan berbahaya, ujaran kebencian, narkoba, senjata api, isu kontroversial dan peristiwa sensitif. Berlaku untuk video, Shorts, live, thumbnail, judul, deskripsi, tag.
- Akibat: pendapatan iklan terbatas atau tidak ada untuk video itu, meski tidak kena teguran.
- Hindari: judul/thumbnail hook tanpa kata kasar dan tanpa gambar gore/seksual; horor jual atmosfer bukan kejutan menjijikkan; fakta kematian/bencana diberi konteks edukasi; gameplay kekerasan tidak diedit jadi montase sadis; bahasa narasi dan teks layar bersih.

### Barang/jasa ilegal atau diatur dan penipuan
- Pemicu: menjual/menautkan judi tidak bersertifikat, narkoba, dokumen palsu, data keuangan curian, skema cepat kaya, lowongan palsu.
- Akibat: konten dihapus, teguran, channel dapat dihentikan untuk tautan kontak barang terlarang.
- Hindari: tidak ada promosi judi/slot, investasi bodong, atau jual beli akun di video, live, deskripsi, dan komentar tersemat; komentar penonton berisi itu disembunyikan.

### Tool transkrip bersih + bedah struktur (dibuat 28 Des 2026 atas permintaan Kings)

Kings meminta tool transkrip yang hasilnya teks penuh rapi tanpa penanda menit seperti `[5:12]`, tanpa spasi berlebihan, otomatis ditata sesuai kebutuhan. Tool Python-nya di `~/workspace/tools/transkrip/transkrip.py` (library bawaan + yt-dlp; salinan juga di skill `pipeline_konten_auto/tools/transkrip.py` agar ikut repo):

```bash
python3 ~/workspace/tools/transkrip/transkrip.py "URL_YOUTUBE"              # teks bersih + bedah struktur
python3 ~/workspace/tools/transkrip/transkrip.py "URL" --bahasa id,en       # prioritas bahasa subtitle
python3 ~/workspace/tools/transkrip/transkrip.py "URL" --mode bersih        # teks rapi saja
python3 ~/workspace/tools/transkrip/transkrip.py "URL" --mode struktur      # peta beat saja
python3 ~/workspace/tools/transkrip/transkrip.py --dari-file subtitle.vtt   # berkas lokal .vtt/.srt/.json3
```

Keluaran di `~/workspace/tools/transkrip/hasil/`: `<judul>-bersih.txt` (paragraf rapi di batas kalimat, duplikat subtitle otomatis dibuang) dan `<judul>-struktur.md` (peta beat hook/taruhan/eskalasi/payoff/loop perkiraan dari posisi teks + cara memakai yang aman). Uji nyata 28 Des 2026 pada video Isaac `QXfugR3ZIAs`: 2.510 kata, 26 paragraf, nol penanda menit, nol spasi ganda. Pakai tool ini untuk langkah 1–2 prosedur trik struktur di atas; transkripnya bahan bedah kerangka, bukan naskah untuk dipakai ulang.

### Audit cerita POV viral Kisah Investor (28 Des 2026, atas kiriman Kings)

Video: Kisah Investor, "POV: 14 Tahun Kerja, Kamu Dipecat Anak Bos… Dia Nggak Tahu Tanah Pabriknya Punya Kamu" (`lIvVnbfpjJI`, sekitar 1,27 juta penayangan saat dikirim Kings). Dibedah dengan tool transkrip: 3.820 kata, 41 paragraf, bahasa Indonesia. Ini video cerita panjang, bukan Shorts; yang diambil kerangka retensinya, bukan plot, tokoh, atau kalimatnya.

**Kenapa meledak:**

1. **Judul = POV + angka + ketidakadilan + twist.** "14 tahun kerja" memberi bobot pengorbanan, "dipecat anak bos" memicu emosi tidak adil yang sangat relatable bagi pekerja, dan ekor judul menjanjikan pembalikan status. Penonton sudah tahu ada payoff, tapi belum tahu caranya — celah penasaran itu yang diklik.
2. **Dibuka dari adegan payoff, bukan dari awal kronologi.** Adegan pertama justru momen pembalikan: pihak yang memecat datang memohon, ada tenggat 7 hari, identitas pemilik terungkap di detik-detik awal. Lalu cerita mundur 20 tahun dengan satu pertanyaan menggantung: bagaimana bisa pemilik tanah jadi karyawan lalu dipecat di tanahnya sendiri. Penonton diberi bukti payoff itu nyata, lalu ditahan untuk tahu jalannya.
3. **POV orang kedua sepanjang cerita.** Penonton adalah tokohnya ("kamu"), persis pelajaran Isaac: penonton dijadikan tokoh sejak kalimat pertama, dengan taruhan pribadi. Emosi ketidakadilan dan kepuasan pembalikannya terasa milik penonton sendiri.
4. **Angka spesifik di semua titik penting.** Harga sewa, utang, gaji tokoh vs gaji penggantinya, tawaran pesangon vs hak sebenarnya, harga jual tanah, tenggat tanggal kalender. Angka membuat taruhan terukur dan cerita terasa nyata; tiap angka baru menaikkan taruhan. Ini versi cerita dari hook berangka Kings.
5. **Benda ditanam, diingatkan, lalu dibayar lunas.** Kursi kecil, map kontrak, bubuk kumbang, pasal tenggat perpanjangan, deposito berlabel tahun, kata tunggal ayah yang kena stroke, sarung tangan bekas — semuanya muncul awal, beberapa sengaja ditandai "ingat ini", lalu semuanya kembali di paruh akhir sebagai penyebab atau simbol. Tiap benda yang belum dibayar adalah loop terbuka yang menahan penonton.
6. **Eskalasi ketidakadilan bertangga, tanpa jeda kosong.** Ayah baik kena stroke, anak sombong datang, dana sewa dicairkan untuk kantor kaca, konsultan teman sendiri masuk, pemecatan dengan surat pengunduran diri, gaji karyawan telat, kontainer ditolak pembeli, bank menolak kredit. Tiap babak memperburuk keadaan dan membuka pertanyaan baru; kalimat pendek, banyak dialog, lompatan waktu selalu bertanggal.
7. **Payoff memuaskan tapi berkelas.** Tokoh tidak membalas dendam membabi buta: ia menuntut haknya penuh lewat kertas, lalu memilih menyelamatkan 60 pekerja dengan syarat yang mendidik pihak lawan. Kepuasan penonton dapat, tokoh tetap terhormat — aman dibagikan ke keluarga dan tidak terasa murahan.
8. **Daging edukasi menyatu di cerita.** Perhitungan pesangon masa kerja, mediasi dinas tenaga kerja, tunjangan kehilangan pekerjaan, pajak sewa, pentingnya membaca kontrak — penonton merasa lebih pintar setelah menonton, bukan cuma terhibur. Pelajaran dirangkum eksplisit di akhir.
9. **Pancingan komentar dua kali.** Di tengah ada ajakan menulis kata kunci bila pernah hampir tanda tangan tanpa membaca; di akhir ada dilema biner: jual tanah miliaran atau sewakan lagi ke orang yang memecatmu. Pilihan dua kubu seperti ini memancing komentar beralasan, bukan sekadar emoji.

**Yang tidak boleh ditiru:**

- Plot, tokoh, nama, dan kalimatnya. Kerangkanya saja yang dipakai (prosedur trik struktur Isaac di atas), isi selalu karangan/riset sendiri.
- Menyajikan cerita karangan seolah kisah nyata. Bila membuat tipe cerita POV, beri label cerita/fiksi yang jujur di deskripsi; judul hook tetap boleh kuat asal tidak mengklaim fakta palsu.
- Mengulang formula pembalasan POV yang sama persis tiap video. Itu pola templat yang dihukum konten tidak autentik; tipe boleh diulang, isi dan sudut wajib beda nyata.

**Penerapan ke Hozin Wate:**

- **Geography:** buka dari adegan payoff POV orang kedua plus angka hook ("kamu terdampar di titik ini…"), beri satu pertanyaan bagaimana, eskalasi tiga fakta makin aneh dengan angka terverifikasi, tanam satu detail awal yang dibayar di akhir, tutup dengan dilema biner untuk komentar dan kalimat yang loop ke awal.
- **Tipe cerita (bloques 3D, Sen Yapardın, horor):** pakai tangga ketidakadilan/twist identitas, tanam 2–3 benda sejak awal dan bayar semuanya, payoff berkelas, satu pelajaran daging di akhir.
- **Versi Shorts dari kerangka ini:** 0–2 detik pratinjau payoff + angka, 2–5 detik pertanyaan bagaimana, eskalasi tiga beat, twist, pertanyaan biner penutup. Uji satu video, bandingkan tetap menontonnya dengan patokan Kings minimal 60%; Geography tetap format utama, ini bahan penguat struktur, bukan ganti niche.
- **Judul/thumbnail:** pola POV + angka + kontras status boleh dipakai bila isinya memang begitu; hook jujur sesuai isi, sesuai aturan Kings.

**Aturan Kings 28 Des 2026 malam — berlaku untuk semuanya:** pelajaran Kisah Investor ini **tidak hanya untuk tipe cerita POV, tapi untuk semua tipe konten yang ada dan tipe baru apa pun nanti** (Geography, Horor Malam, Konten Horor, Sen Yapardın, Mi Short, bloques 3D, live, dan format baru berikutnya). Kerangka wajibnya disesuaikan bentuk tiap tipe, bukan disalin mentah: (1) dibuka dari adegan/pratinjau **payoff** POV, bukan kronologi datar; (2) **penonton jadi tokoh** orang kedua sejak detik pertama dengan taruhan pribadi; (3) **angka spesifik** terverifikasi di titik penting; (4) **benda/detail ditanam** di awal, diingatkan, lalu **dibayar lunas** di akhir; (5) eskalasi bertangga tanpa jeda kosong; (6) payoff memuaskan dan berkelas; (7) **dilema biner** penutup untuk komentar yang loop ke awal. Isi, plot, dan kalimat selalu asli/riset sendiri; yang berpindah antar-tipe hanya kerangka retensinya, dan tiap tipe baru wajib diuji satu video lawan patokan tetap menonton minimal 60% sebelum diteruskan.

### Audit peraturan One Person Business "Aturan BARU YouTube MEMATIKAN Channel Tanpa Wajah" (28 Des 2026)

Video: One Person Business, "YouTube's NEW Rules Are KILLING Faceless Channels (Do This Fast)" (`XvJb8liRYV0`, 12:49, terbit 19 Des 2026). Dibedah dengan tool transkrip: 2.784 kata, 27 paragraf, subtitle Inggris asli. Judulnya clickbait; isinya sendiri justru bilang channel tanpa wajah dan AI **tidak** dilarang. Ada kepentingan komersial yang harus dicatat: separuh video menjual produk digital dan tool Solo AI milik pembuatnya, jadi angka penghasilannya bahan promosi, bukan bukti peraturan.

**Klaim yang sejalan sumber resmi YouTube (dicek 28 Des 2026):**

1. **Yang dihukum kesamaan, bukan wajah/AI.** Kebijakan monetisasi resmi: konten harus kreasi orisinal, tidak boleh produksi massal/generik/berulang/manipulatif; sejak 15 Juli 2025 nama "konten berulang" diganti "konten tidak autentik" dan YouTube sendiri menyebutnya pembaruan kecil/klarifikasi, bukan aturan baru. YouTube resmi menyatakan channel yang memakai AI tetap layak monetisasi. Tidak ada syarat tampil wajah di kebijakan monetisasi.
2. **Dinilai se-channel, bukan satu video.** Reviewer memeriksa channel dan kontennya secara keseluruhan; balasan TeamYouTube dalam studi pihak ketiga di bawah memang tidak menyebut video spesifik. Ini nyambung daftar risiko resmi bagian 8.
3. **Empat pola berbahaya, tiga di antaranya resmi:** (a) judul templat sama persis ditukar satu kata/angka — masuk konten generik/berulang yang terasa templat; saran 5–10 format judul bergiliran adalah saran kreator, bukan angka resmi, tapi arahnya benar untuk Hozin Wate: format hook berangka boleh, kalimat judulnya wajib bervariasi nyata. (b) cerita sama latar diganti — persis contoh resmi "cerita bernarasi dengan perbedaan hanya permukaan". (c) janji mengejutkan yang tidak dibayar video — resmi sebagai konten tidak memuaskan/menjijikkan (*unsatisfying or off-putting*): formula manipulatif emosi, meniru format sampai video terasa bisa ditukar, atau dirancang mengejutkan demi penayangan; ini terpisah dari clickbait menyesatkan di kebijakan spam, dua-duanya dihindari dengan hook jujur Kings. (d) persona AI ahli topik sensitif — resmi tidak boleh dimonetisasi untuk kesehatan/hukum/keuangan/politik yang menyamar ahli manusia. Catatan koreksi: video menyebut perang ikut daftar dan "pasti dihentikan/dilarang hukum"; rumusan resmi lebih sempit (persona AI menyamar ahli manusia pada topik sensitif tidak layak monetisasi), dan membahas perang/fakta bencana secara edukatif bukan otomatis terlarang.
4. **Syarat YPP naik 1 Februari 2027 — sekarang terverifikasi resmi, bukan lagi sekadar klaim video.** Halaman resmi "Changes to the YouTube Partner Program": mulai 1 Feb 2027 pendaftar baru butuh 1.000 subscriber + 8.000 jam tayang berkualitas 365 hari **atau** 20 juta penayangan Shorts berkualitas 90 hari. Yang sudah di YPP statusnya tidak terpengaruh ambang masuk ini. Tambahan resmi yang tidak disebut video: mulai tanggal yang sama, bagi hasil Shorts Creator Pool per bulan butuh mempertahankan 10 juta penayangan Shorts berkualitas 90 hari, dan syarat modul baru wajib diterima di Studio paling lambat 31 Jan 2027. Ini memperbarui catatan "klaim wajib diverifikasi" di subbagian Ternyata Begini dan Nizerpedia di atas: angkanya benar, sumbernya halaman resmi; angka yang berlaku untuk channel Kings tetap dibaca dari tab Earn Studio.
5. **Sulih suara menaikkan waktu tonton — angkanya resmi, kesimpulannya promosi.** YouTube Help: kreator yang mengunggah trek audio multibahasa rata-rata mendapat lebih dari 25% waktu tonton dari bahasa non-utama. Itu rata-rata kreator yang memilih menyulih, bukan janji untuk channel mana pun. Keputusan Kings tetap berlaku: versi bahasa lain/sulih suara manual tidak dibuat; sulih suara otomatis YouTube dibiarkan jalan sendiri. Jangan jadikan video ini alasan mengubah keputusan itu tanpa perintah Kings.

**Klaim yang perlu diverifikasi / jangan ditelan mentah:**

- **Studi 480+ channel, 265 balasan, 76% tanpa wajah, AI terlihat 28%, 68% judul templat, 41% tidak memuaskan.** Angka ini cocok dengan studi pihak ketiga BuildTuber/Ethan (265 balasan publik TeamYouTube 20 Nov–3 Des 2026 ke 260 kreator, diperluas ±483 kreator sampai 11 Des; dari 182 channel yang teridentifikasi: 76% tanpa wajah, AI terlihat/disebut 28%, 68% judul templat; kata "unsatisfying/off-putting" muncul 109 dari 265 balasan ≈41%). Jadi datanya nyata sebagai studi balasan publik, tapi sampelnya hanya kreator yang mengeluh publik, bukan data resmi YouTube, tidak bisa menunjukkan peluang demonetisasi channel mana pun, dan penelitinya menjual tool niche channel tanpa wajah. Pakai sebagai pola peringatan, bukan statistik resmi. Klaim video "kebanyakan dapat monetisasi lagi minggu yang sama" juga tidak didukung studi itu (hanya 16 pemulihan publik terdeteksi dari ±483); jangan disampaikan ke Kings sebagai fakta.
- **Angka penghasilan** ($150 ribu 30 hari, $100 ribu/bulan AdSense, ebook $138 ribu, channel Claude $15–20 ribu/bulan, 11 juta penayangan 4 hari menghasilkan $36 ribu): klaim pembuat/muridnya, tidak diaudit, dan videonya menjual tool serta kursus. Bukan patokan Kings.
- **"YouTube sedang mengutamakan channel baru/kecil" dan contoh channel meledak 30–60 hari:** anekdot pilihan, bukan pengumuman resmi. Yang resmi hanya ambang YPP 2027 di atas; strategi Kings tetap rangkaian format terbukti + target tetap menonton minimal 60%.
- **Produk digital sebagai penghasilan utama:** ini saran bisnis, bukan peraturan YouTube. Arahnya masuk akal (penghasilan tidak tergantung iklan saja; Saweria Kings sudah jalur ini), tapi tautan jualan di deskripsi tetap tunduk kebijakan tautan eksternal dan anti-penipuan bagian 8: produk harus nyata, klaim jujur, tidak ada janji cepat kaya. Tool Solo AI berbayar tidak dipakai tanpa izin Kings; ebook/panduan buatan sendiri baru dipertimbangkan bila Kings memerintahkan.

**Artinya untuk Hozin Wate:**

- Channel Kings tidak terancam karena tanpa wajah atau memakai AI; ancaman nyatanya kemiripan antar-video. Tiga pagar yang diperketat dari audit ini: (1) judul hook berangka tetap, tapi kalimatnya bergiliran format dan tidak ditukar satu kata saja; (2) isi pokok tiap video beda nyata, bukan cerita sama latar diganti (Geography tempat baru, horor pamali baru, alur balok baru); (3) janji judul/thumbnail/detik pertama wajib dibayar payoff di dalam video, tanpa shock kosong.
- Karena penilaian se-channel, video lama yang templat/campur ikut terbaca reviewer; ini alasan tambahan audit fondasi berkala, tapi penghapusan/private video lama tetap hanya atas perintah Kings.
- Kejar ambang sebelum 1 Feb 2027 dengan rangkaian yang sudah jalan (Geography terjadwal, format uji, live), bukan panik ganti niche: target masuk YPP jalur jam tayang 4.000 sebelum naik 8.000, atau jalur Shorts 10 juta sebelum naik 20 juta; angka persis kemajuan dibaca dari Studio, bukan dari video mana pun.
- Penanda AI tetap diurus Kings sendiri; tidak ada persona AI ahli topik sensitif di channel ini; fakta bencana/perang disampaikan edukatif dengan konteks, sesuai pedoman ramah pengiklan bagian 8.

### Audit Everygen AI "AI Swarm Membangun Channel Tanpa Wajah $1.700/Hari dalam 1 Jam" (28 Des 2026)

Video: `QlmEhlADiG8`, dibedah tool transkrip `--bahasa en-orig`: 2.942 kata, 30 paragraf. Isinya tantangan swarm agen Claude membangun channel Shorts klip cerita dalam 1 jam; percobaan pertama gagal, lalu berhasil setelah memasang plugin EveryGen/Avergen. **Ini pada dasarnya iklan produknya**: tautan plugin di deskripsi, rekomendasi paket Pro tahunan $19/bulan, dan seluruh alur dirancang agar alat berbayar itu jadi pahlawannya. Angka penghasilan di bawah bahan promosi, bukan bukti.

**Klaim penghasilan — jangan ditelan mentah:**
- Channel contoh $50 ribu/bulan ($1.700/hari), Mindova $97 ribu/bulan, 5 PM $16 ribu/bulan, Tail Tale 200 juta penayangan/28 hari, satu Short bayi 300 juta penayangan = $40 ribu lebih. Semua perkiraan pihak ketiga dari penayangan publik dikali tarif diasumsikan sekitar $0,15 per 1.000 penayangan Shorts; tidak ada data Studio/AdSense yang ditunjukkan. Tarif Shorts sangat bervariasi menurut negara penonton dan niche; angka Indonesia jauh di bawah tarif AS. Judul "$1.700/hari" bukan penghasilan channel yang dibangun di video — channel barunya bahkan belum tayang, hanya dijadwalkan. Jadi yang terbukti cuma 5 video selesai dibuat, bukan uangnya.
- "5 video sehari = $750/hari, monetisasi 4 hari" adalah hitungan andaian bila tiap video 1 juta penayangan; kebanyakan Shorts tidak mencapai itu (channel Kings sendiri patokannya penjara 1 ribu). Syarat monetisasi yang disebut (1.000 subscriber + 20 juta penayangan Shorts 90 hari) adalah ambang baru mulai 1 Feb 2027, bukan ambang berlaku saat video dibuat; lihat audit One Person Business.
- Biaya "$1,30/hari" menyembunyikan bahwa 94% kuota paket $20 habis dalam 1 jam dan kredit EveryGen terbatas; ritme 5/hari berkelanjutan tidak dibuktikan.

**Cara swarm-nya — bagian yang masuk akal:**
1. Riset paralel: 10 agen mencari channel sejenis, agen lain memverifikasi, 56 ditemukan 25 lolos. Ini persis pola subagent paralel Kings.
2. Bedah video viral vs gagal di 8 channel terbaik menghasilkan 3 aturan: twist yang ditunggu sampai akhir, cerita paham dalam keadaan mute, dan video yang meledak dibuat ulang variasinya beberapa minggu kemudian.
3. Topik dipilih dari data: orang tua vs anak saling mengakali, diklaim 2,5 miliar penayangan setahun; 5 klip yang belum dipakai channel besar.
4. Editing paralel per peran: satu agen potong klip, satu khusus detik pertama, satu suara, satu takarir, satu anti-bosan, satu pemeriksa akhir yang menyuruh agen lain memperbaiki. Percobaan tanpa peran-peran ini gagal: suara seperti Siri, musik tidak nyambung, 9 detik layar tidak berubah padahal narasi sudah pindah topik.
5. Hasil akhir: klip 2,5 menit dipadatkan jadi 20 detik terbaik, panah merah detik pertama, takarir besar, visual selalu sinkron dengan kata narasi, cerita utuh tanpa suara.

**Aturan YouTube yang disebut — setengah benar, berbahaya bila ditiru mentah:**
- Kutipannya benar arahnya: konten unduhan/salinan tanpa modifikasi berarti tidak bisa dimonetisasi; cuplikan orang lain yang diedit dengan alur cerita dan komentar bisa. Tapi video menyimpulkan "YouTube dengan senang hati membayar" — itu lompatan. Kebijakan konten digunakan ulang dan konten tidak autentik menilai se-channel; klip viral orang lain + narasi AI massal 5x sehari adalah pola persis yang didemonetisasi (lihat audit Nizerpedia dan One Person Business). Hak cipta klipnya juga tidak dibahas sama sekali: pemilik klip bisa klaim/takedown kapan pun.
- Membuat ulang video yang sama dengan variasi kecil (pelayan pacar lalu pacar perempuan) adalah daur ulang yang dilarang aturan Kings sendiri; yang boleh diulang tipe dan strukturnya, bukan isi yang sama.
- Penanda AI tidak dibahas; untuk Kings tetap ia urus sendiri.

**Yang diterapkan ke pipeline Kings tanpa layanan berbayar:**
- Swarm = subagent paralel yang sudah ada: riset tren, verifikasi fakta, naskah, render, paket hook, pemeriksa akhir. Peran pemeriksa akhir (QC yang menolak dan menyuruh perbaiki sebelum Kings melihat) wajib ada di pipeline_konten_auto.
- Tiga aturan viralnya sudah sejalan standar Kings: twist/payoff ditunggu (kerangka Kisah Investor), tes mute (takarir besar, visual sinkron kata), dan yang menang diulang tipenya dengan topik baru — bukan videonya didaur ulang.
- Visual sinkron narasi: tiap kalimat baru, gambar di layar harus sudah menunjukkan hal itu; layar diam lebih dari sekitar 2 detik saat narasi pindah topik = gagal QC.
- EveryGen/Claude berbayar tidak dipakai tanpa izin Kings; suara Gadis, musik sintetis, dan renderer sendiri sudah menggantikan peran plugin itu.

### Audit Marcus YT Shorts "Cara Saya Membuat Video Pendek VIRAL Peringkat Tinggi Hanya Menggunakan AI" (28 Des 2026)

Video: `g_sGPdnzSQ8`, 11:33, terbit 10 Des 2026, ±89 ribu penayangan saat diaudit. Dibedah tool transkrip dari subtitle `en-orig`: 2.182 kata, 22 paragraf. **Ini video jualan tiga lapis**, dan itu harus dibaca sebelum pelajarannya: (1) tool GoMotion AI (tautan deskripsi), (2) situs jual channel tua/pre-monetisasi ytachannels.com, (3) program privat/kursus ytaempire.com dengan tekanan "sisa 7 kursi". Hampir semua klaim besar di video menopang tiga jualan itu.

**Alur kerja ranking yang diajarkan:**
1. Mulai dari channel tua 2006–2009 demi "trust score" dan jangkauan, idealnya channel pre-monetisasi yang dibeli, supaya penghasilan jalan sejak hari pertama dan tidak risiko ditolak YPP.
2. Buka GoMotion, pilih fitur "top 5", nyalakan agen AI, topik dikosongkan agar AI memilih sendiri, klik generate. Agen mencari klip paling viral di internet, menyusunnya peringkat 5 ke 1, memberi judul tiap nomor, format seragam.
3. Upload 2–3 video sehari. Channel contohnya: momen lucu/viral umum; channel pembanding yang ditunjukkan: ranking umum, komentar, meme.
4. Ulangi di banyak niche/channel sekaligus dengan tool yang sama.

**Klaim penghasilan — bahan promosi, bukan bukti:** $30 ribu bulan lalu, $1.000–1.500/hari, ±300 juta penayangan, satu video 62 juta, beberapa 30–35 juta, dan channel orang lain "kemungkinan sejuta dolar" dari hitungan penayangan × RPM andaian 12 sen. Layar pendapatan memang ditunjukkan sekilas, tapi tidak bisa diaudit penonton, dan angka channel orang lain murni perkiraan penayangan publik dikali tarif diasumsikan. Tarif Shorts Indonesia jauh di bawah andaian itu. Yang terbukti dari video cuma: format ranking klip bisa dapat penayangan besar; uangnya tidak terbukti untuk siapa pun yang meniru.

**Risiko format ranking persis seperti diajarkan — tinggi, dan ini inti auditnya:**
- **Konten digunakan ulang:** klip viral orang lain yang dicari dan disusun AI, tanpa komentar, narasi, atau nilai tambah berarti dari kreator. Ini contoh persis yang tidak layak monetisasi menurut kebijakan konten digunakan ulang; peringkat dan judul nomor bukan modifikasi berarti. Pemilik klip juga bisa klaim hak cipta/takedown kapan pun.
- **Konten tidak autentik/templat:** format sama persis, judul pola sama, topik dikosongkan dan dipilih AI, 2–3x sehari di banyak channel. Ini pola produksi massal generik yang dihukum se-channel (lihat audit Nizerpedia, One Person Business, Everygen). Ranking adalah salah satu format paling mudah terbaca templat oleh reviewer.
- **Beli channel tua/pre-monetisasi:** jual beli channel melanggar ketentuan YouTube; channel bisa dihentikan, monetisasi dicabut, dan riwayat channel lama (teguran, konten lama) ikut terbawa. "Trust score channel tua" bukan istilah atau jaminan resmi YouTube. Untuk Kings ini garis merah: channel Hozin Wate dibangun sendiri, tidak beli akun.
- **Tool agen pencari klip:** menyerahkan pilihan topik dan klip ke AI berarti tidak ada riset, verifikasi, atau kendali hak cipta; GoMotion berbayar dan tidak dipakai tanpa izin Kings.

**Yang bisa diterapkan ke Hozin Wate secara gratis — formatnya, bukan klipnya:**
- **Struktur peringkat 5→1 itu sendiri kuat untuk retensi:** penonton menunggu nomor 1, tiap nomor loop terbuka kecil, urutan naik ketegangannya. Ini sejalan kerangka Kisah Investor (payoff ditunggu, eskalasi bertangga). Versi aman Kings: ranking fakta Geography hasil riset sendiri, misalnya 5 tempat paling aneh/terpencil/berbahaya, visual peta satelit asli dan render sendiri, narasi Gadis, angka terverifikasi tiap nomor, nomor 1 yang paling mengejutkan disimpan terakhir dan di-hook sejak detik pertama ("nomor 1 tetangga terdekatnya astronot" — tapi topik yang sudah tayang tidak didaur ulang, cari daftar baru).
- **Satu topik ranking = satu video padat**, bukan 2–3 video klip sehari. Judul hook berangka tetap, kalimatnya bergiliran format agar tidak templat.
- **Produksi gratisnya sudah ada:** riset tren + verifikasi fakta + renderer Geography/aset bersama + narator Gadis menggantikan GoMotion; tidak perlu tool berbayar, tidak perlu klip orang lain.
- Uji satu video ranking fakta lawan patokan tetap menonton minimal 60% sebelum diteruskan, sama seperti tipe baru lain; Geography tetap format utama.

### Audit Marcus YT Shorts "Cara Saya Membuat Shorts Komentar VIRAL Hanya Menggunakan AI" (28 Des 2026)

Video: `YYnLgnO359A`, 10:20, terbit 27 Des 2026, ±2,1 ribu penayangan saat diaudit. Dibedah tool transkrip `--bahasa en-orig`: 1.881 kata, 19 paragraf. **Video jualan yang sama dengan audit ranking Marcus sebelumnya**, tiga lapis: (1) tool GoMotion AI, (2) situs jual channel tua/pre-monetisasi ytachannels.com, (3) program privat ytaempire.com "sisa 7 kursi", ditambah tautan proxy di deskripsi. Penting: "commentary Shorts" di sini bukan tangkapan layar komentar penonton, melainkan narasi komentar di atas klip viral orang lain (contohnya klip iShowSpeed dan cuplikan pertandingan NBA).

**Format dan alur kerja yang diajarkan:**
1. Beli channel tua 2006–2009, idealnya pre-monetisasi, demi "trust" 50% dan lolos penjara 0 penayangan; klaimnya channel tua 20 tahun lebih dipercaya algoritma dan sudah lolos review manusia.
2. Buka GoMotion niche commentary, topik boleh dikosongkan agar AI memilih topik viral sendiri, durasi otomatis, pilih suara dan bahasa, satu klik generate.
3. Agen AI mencari klip viral di internet, menulis naskah komentar, voiceover, mengedit, menambah panah/lingkaran/transisi/takarir/SFX/musik, lalu render. Kreator tidak merekam, tidak memilih klip, tidak menulis apa pun.
4. Contoh hasil: komentar atas klip streamer dan momen NBA, format seragam, diulang di banyak channel/niche.

**Klaim penghasilan — promosi, bukan bukti:** $12.500/bulan, 100 juta penayangan/28 hari, 8 juta dalam 48 jam, naik 2 juta ke 7 juta penayangan/hari, channel pembanding 8 juta subscriber yang "kemungkinan $5.000–10.000 per Short", program privat mengklaim $60.000/bulan. Layar statistik ditunjukkan sekilas dan tidak bisa diaudit; angka channel orang lain perkiraan penayangan publik × tarif andaian. Tarif Shorts Indonesia jauh di bawah andaian itu. Yang terbukti cuma format komentar atas klip viral bisa berpenayangan besar di channel yang sudah besar.

**Risiko — ini inti auditnya, lebih berbahaya dari ranking:**
- **Hak cipta klip:** klip streamer, cuplikan NBA, dan klip viral lain adalah karya pemiliknya. Narasi AI + panah/lingkaran tidak otomatis jadi penggunaan wajar, apalagi klipnya inti tontonan dan diproduksi massal untuk uang. Pemilik bisa klaim Content ID, membagi/mengambil pendapatan, atau takedown; tiga teguran hak cipta bisa menghapus channel. Tangkapan layar komentar penonton pun sama: teks dan avatar orang lain, jangan dipakai tanpa izin/konteks komentar asli.
- **Konten digunakan ulang + tidak autentik:** kebijakan resmi menilai apakah kreator menambah nilai berarti dan apakah channel produksi massal generik. Satu klik AI yang memilih klip, naskah, dan edit sendiri, diulang format sama di banyak channel, adalah pola persis yang didemonetisasi se-channel (audit Nizerpedia, One Person Business, Everygen, Marcus ranking). "Sudah ada komentarnya" bukan jaminan lolos; komentar generik AI atas klip orang lain tetap bisa dinilai tidak autentik.
- **Beli channel tua/pre-monetisasi + proxy:** jual beli channel melanggar ketentuan YouTube, monetisasi bisa dicabut dan channel dihentikan; riwayat teguran channel lama ikut terbawa. "Trust score" bukan istilah resmi. Proxy untuk menyamarkan lokasi/akun menambah risiko. Untuk Kings garis merah sama seperti audit ranking: Hozin Wate dibangun sendiri, tidak beli akun, tidak proxy.
- **Klaim ambang 2027 dipakai menekan beli:** benar syarat YPP naik 1 Feb 2027 (terverifikasi audit One Person Business), tapi itu bukan alasan membeli channel; kejar ambang dengan channel sendiri sebelum tanggal itu.

**Yang bisa diterapkan ke Hozin Wate secara aman dan gratis — teknik komentarnya, bukan klipnya:**
- **Komentar atas visual sendiri:** narasi Gadis mengomentari peta satelit, render balok/kartun, dan aset bersama buatan sendiri, dengan panah/lingkaran penunjuk detail yang ditanam lalu dibayar (kerangka Kisah Investor). Ini commentary sah karena visual dan naskahnya asli.
- **Penunjuk visual sinkron kata:** panah/lingkaran menyorot detail persis saat narasi menyebutnya; sejalan aturan visual sinkron dari audit Everygen dan tes mute.
- **Satu klik versi Kings sudah ada gratis:** pipeline_konten_auto + riset tren + verifikasi fakta + renderer sendiri + narator Gadis menggantikan GoMotion, bedanya topik dan fakta dipilih serta diverifikasi, bukan diserahkan ke agen pencari klip.
- **Format komentar atas momen sendiri** (live bakso/gameplay Kings sendiri, dengan izin bila ada orang lain) boleh diuji satu video lawan patokan tetap menonton 60%; klip orang lain dan tangkapan layar komentar orang lain tidak dipakai.

### Struktur "1 Minute" Last Soul (28 Des 2026)

Video `NeWlC4bJTMs`, 4:59, ±1,56 juta penayangan. Film animasi nyaris tanpa
dialog (transkrip tool hanya 15 kata bunyi), strukturnya dibedah dari chapter,
deskripsi, dan frame. Rangka 5 babak yang diambil (trik Isaac, isi asli):
(1) rencana besar tertulis + benda baru berlabel, (2) montase kegagalan
bertangga, kalender dicoret merah, (3) menyerah lalu pertanyaan versi
terkecilnya dari tokoh lain ("bisa satu menit saja?") sebagai titik balik,
(4) bukti harian: kalender berubah centang, benda yang sama dipakai terus,
(5) callback ke tempat/benda awal + akhir terbuka dibalik ke penonton.
Kunci retensi: satu benda ditanam-dibayar, angka besar vs angka kecil
spesifik, bukti visual tanpa dialog, emosi malu-lega-bangga, loop ke awal.
Contoh penerapan Hozin Wate (Kampung Kompas, Geography, bloques, Sen
Yapardın, Horor Malam) di `~/workspace/konsep-konten/struktur-1-menit-last-soul.md`.
Berlaku semua tipe konten dan tipe baru, uji satu video lawan patokan 60%.

### Audit Make Money Matt "Cara Bertahan Sebagai Channel YouTube Kecil" (28 Des 2026)

Video: `8CGQ3n8FSss`, 14:16, terbit 6 Nov 2026, ±325 ribu penayangan saat diaudit. Dibedah tool transkrip `--bahasa en-orig`: 3.162 kata, 32 paragraf. **Pendapat jujurnya: ini video guru channel tanpa wajah yang paling sehat yang diaudit malam ini** — tidak mengajarkan klip orang lain, beli channel, atau produksi massal. Tapi tetap video corong jualan: deskripsi menaruh daftar tunggu programnya (mattpar.com/tubeaccelerator), "pelatihan gratis" yang ujungnya jualan, dan di akhir tool-nya sendiri tubemagic.com. Baca nasihatnya dengan saringan itu.

**Nasihat yang benar-benar berguna untuk Hozin Wate:**
1. **Fase tak terlihat / akar pohon.** Channel kecil sering berhenti sebelum akarnya jadi; dia mengklaim 90% kreator berhenti sebelum 20 video (angka klaim, tidak terverifikasi, tapi arahnya masuk akal) dan menantang komitmen **20 video lagi** sebelum menilai. Sejalan aturan beri format kesempatan belasan video dan penjara penayangan: nilai rangkaian, bukan satu video. Untuk Kings: rangkaian Geography dan tipe uji dinilai setelah belasan video, bukan panik tiap satu video datar.
2. **Algoritma tidak menghukum channel kecil.** Tugasnya mencocokkan video ke penonton yang paling mungkin menikmatinya; channel baru diuji ke sampel kecil, diperluas bila engagement bagus, berhenti bila tidak, dan prosesnya **mingguan-bulanan, bukan jam-harian**. Video lama bisa menemukan penontonnya 100 hari kemudian. Ini sejalan model dinding distribusi dan jam pertama sebagai ujian — bedanya dia menekankan jangan vonis final di 24-72 jam, video lama tetap aset pencarian/feed. Jangan hapus-upload ulang video datar.
3. **Ukur mutu, bukan views, di awal.** Metrik awal yang dia sarankan: tonton berdampingan video sendiri vs video niche yang ≥100 ribu penayangan, cari bedanya (kecepatan ke inti, ganti visual tiap ±3 detik, loop terbuka, thumbnail setara). Ini daftar periksa produksi yang konkret dan gratis. Untuk Kings tetap dipasangkan data Studio (tetap menonton target 60%), bukan menggantikannya; views mentah saja yang jangan jadi vonis.
4. **Ambil struktur dari niche sebelah.** Judul/format yang terbukti di niche terkait diterapkan ke topik sendiri — persis trik struktur Isaac yang sudah jadi prosedur Dosis. Isi tetap riset sendiri.
5. **Sudut asli dan merek yang terasa manusia.** Video dibuat dengan niat dan sudut pandang sendiri, bukan cuma taktik retensi; di era AI yang bisa membuat apa saja, hubungan penonton dengan merek (termasuk avatar tanpa wajah yang konsisten) adalah pembeda. Sejalan aturan anti-templat dan branding Kings; AI slop dia sendiri peringatkan.
6. **Suka prosesnya atau berhenti.** Dia mengaku memulai 50+ channel dan kebanyakan tidak konsisten; yang bertahan yang topiknya dia pedulikan. Pengakuan jujur yang melemahkan citra gurunya sendiri, tapi pelajarannya benar: format yang Kings sendiri seru mengerjakannya lebih awet daripada mengejar niche orang.

**Bagian uang — paling tidak bisa dipindah ke Hozin Wate:**
- Inti janji videonya: jangan tunggu YPP (1.000 subscriber + 4.000 jam), monetisasi sejak video pertama lewat **produk afiliasi berlangganan $50-100/bulan seumur hidup** (minta AI mencarikan) atau **produk digital/kursus sendiri** beberapa ratus dolar. Contoh hitungannya: 10.000 penayangan, 10 pembeli × $100 = $1.000, jauh di atas iklan $30-50.
- Itu bekerja di niche-nya dia (mengajarkan cari uang, penontonnya memang pembeli kursus) dan contoh konversi 0,1% pembeli $100 dari penonton dingin adalah andaian optimistis, bukan data. Penonton Shorts fakta geografi Indonesia datang untuk hiburan 35 detik, bukan membeli kursus; afiliasi $50-100/bulan yang relevan dan jujur untuk audiens itu praktis tidak ada, dan syarat afiliasi bisa berubah, wajib diungkapkan.
- Klaim penghasilannya bahan promosi tidak teraudit: channel baru 0→50 ribu penayangan/bulan yang "menghasilkan lebih banyak dari channel jutaan subscriber", channel ini 500 ribu/bulan, bulan lalu **$200.000 lebih** dari channel ini berkat monetisasi benar vs "beberapa ribu" dari iklan, murid-muridnya menghasilkan banyak. Tidak ada bukti yang bisa diperiksa penonton; angka itu menopang program dan tool-nya. Gaya hidup Swiss/Eropa di tengah video adalah panggung jualan yang sama.
- Klaim "YouTube sedang memprioritaskan channel baru/kecil, kata mantan pegawai" tidak terverifikasi; jangan jadikan dasar strategi. Yang resmi hanya uji sampel dan kepuasan penonton.
- **Versi aman untuk Kings sudah jalan:** validasi finansial kecil tanpa menunggu YPP = Saweria di deskripsi/paket hook. Produk digital hanya masuk akal jauh nanti bila audiens dan keahlian yang bisa diajarkan sudah terbukti (misalnya paket templat produksi), bukan sekarang, dan bukan kursus cari uang. Afiliasi hanya produk yang benar-benar relevan dengan isi video dan diungkapkan jujur. Program dan tool Matt tidak dibeli tanpa izin Kings; pipeline sendiri sudah menggantikan tubemagic.

**Kesimpulan:** ambil kerangka bertahannya (20 video, fase akar, ukur mutu berdampingan, struktur niche sebelah, sudut asli, suka prosesnya), buang janji uangnya. Untuk Hozin Wate video ini menguatkan jalan yang sudah dipilih: rangkaian Geography konsisten, target tetap menonton 60%, isi asli, Saweria sebagai validasi kecil, kejar ambang YPP sebelum 1 Feb 2027 dengan channel sendiri.

### Kelayakan monetisasi Hozin Wate + cek mandiri Studio (perintah Kings 28 Des 2026)

Kings mengirim tangkapan layar halaman Penghasilan YouTube Studio dan memerintahkan angka ini masuk skill, supaya Dosis bisa **mengecek sendiri secara mandiri** untuk kebutuhan audit dan perkiraan produksi konten berikutnya, tanpa menunggu Kings mengirim tangkapan layar lagi.

**Angka dasar (data Studio per 23 Des 2026, dilihat Kings 28 Des 2026 malam):**

- **Subscriber: 700 / 1.000** — kurang 300 lagi untuk ambang Program Partner penuh.
- **Jam tonton memenuhi syarat: 57 / 4.000 jam** (365 hari terakhir).
- **Penayangan Shorts memenuhi syarat: 358 / 10 juta** (90 hari terakhir).
- Tingkat awal yang tampil di layar yang sama: 3 upload video 90 hari terakhir sudah terpenuhi (3/3), dengan jalur 57 / 3.000 jam atau 358 / 3 juta penayangan Shorts.
- Data Studio tertinggal beberapa hari ("menampilkan data per 23 Des 2026"), jadi angka hari berjalan sesudah video baru publik (Danau Nyos, Point Nemo, Danau Ranau, dst.) pasti lebih tinggi; jangan menyampaikan angka dasar ini sebagai angka terkini tanpa cek ulang.

**Ambang dan tenggat:**

- **Syarat naik 1 Februari 2027** (terverifikasi resmi, lihat audit One Person Business di atas): pendaftar baru butuh 1.000 subscriber + **8.000 jam** tayang berkualitas 365 hari **atau 20 juta** penayangan Shorts berkualitas 90 hari; bagi hasil Shorts per bulan sesudah itu butuh mempertahankan 10 juta penayangan Shorts 90 hari, dan modul baru wajib diterima di Studio paling lambat 31 Januari 2027.
- Artinya ambang yang dikejar **sebelum** 1 Feb 2027 adalah yang sekarang: 1.000 subscriber + 4.000 jam **atau** 10 juta penayangan Shorts 90 hari. Sesudah tanggal itu targetnya dobel.
- **Jalur tercepat untuk Hozin Wate adalah Shorts**, bukan jam tonton: 57 jam dari 4.000 terlalu jauh dikejar video panjang/live saja, sedangkan satu Shorts yang tembus penjara penayangan (1k → 10k → 100k+) menggerakkan penayangan Shorts dan subscriber sekaligus. Live dan video panjang tetap pendamping jam tonton, bukan jalur utama.

**Prosedur cek mandiri (wajib sebelum audit dan sebelum produksi konten berikutnya):**

1. Buka YouTube Studio lewat browser Muse yang sudah login sebagai channel Hozin Wate (@hozinwate). Ini cek **baca saja**: jangan mengubah pengaturan apa pun, **jangan menyentuh penanda AI** (diurus Kings sendiri), jangan menekan tombol daftar/terapkan monetisasi tanpa perintah eksplisit Kings, dan jangan pernah menghentikan live Kings.
2. Baca halaman **Penghasilan/Earn → Kelayakan**: catat tanggal data yang ditampilkan Studio, subscriber saat ini/ambang, jam tonton memenuhi syarat/ambang (365 hari), penayangan Shorts memenuhi syarat/ambang (90 hari), dan status tingkat awal (upload 90 hari, 3.000 jam / 3 juta Shorts).
3. Baca **Analytics** sekalian untuk konteks produksi: penayangan 28 hari, tetap menonton video terakhir vs target 60%, rata-rata tonton, sumber trafik, dan video mana yang sedang naik. Lewati iklan otomatis bila membuka halaman video untuk audit (perintah Kings 28 Des 2026).
4. Baca **Notifikasi Studio** juga (perintah Kings 28 Des 2026 malam, dari tangkapan layar notifikasinya): intinya **semua yang berhubungan dengan perkembangan channel dicek mandiri**, bukan hanya kelayakan dan Analytics. Periksa tab **Semua, Pencapaian, Ide, Berita, dan Info terbaru**: subscriber baru dan pencapaiannya (mis. notifikasi "menarik 24 subscriber baru" hari itu, 18 dua hari sebelumnya, 16 tiga hari sebelumnya — baca sebagai laju subscriber harian nyata untuk perkiraan produksi), pencapaian/milestone lain, ide konten dari Studio, berita dan info fitur terbaru (mis. YouTube Create, klip video panjang dengan AI, Rangkuman Kreator, Minta Studio) yang relevan untuk produksi berikutnya. Sampaikan ke Kings hanya yang berdampak ke channel/produksi; promosi fitur yang tidak relevan cukup dicatat, tidak diumumkan satu-satu. Notifikasi dibaca saja, tidak perlu ditandai/dihapus tanpa perintah Kings.
5. Hitung sisanya secara eksplisit: subscriber kurang berapa, jam kurang berapa, penayangan Shorts kurang berapa; lalu perkirakan kebutuhan produksi dari laju nyata channel (rata-rata penayangan dan subscriber baru per video terakhir), bukan andaian viral. Sampaikan ke Kings sebagai perkiraan dengan asumsi disebut, bukan janji tanggal monetisasi.
6. Simpan potret angka bertanggal ke `~/workspace/youtube-analisis/kelayakan-monetisasi.md` (tambah baris baru tiap cek, jangan timpa riwayat) supaya audit berikutnya bisa membandingkan kemajuan antar-cek.
7. Pakai hasil cek untuk memutuskan produksi berikutnya: selama jalur Shorts yang tercepat, prioritaskan rangkaian Shorts format terbukti (Geography utama) dengan hook kuat dan target tetap menonton ≥60%; bila satu format mulai tembus penjara penayangan, ulangi **tipenya** dengan topik baru, bukan videonya.
8. Bila Studio meminta verifikasi login ulang atau halaman kelayakan tidak bisa dibaca, laporkan apa adanya ke Kings dan pakai angka dasar terakhir yang tercatat, disebut tanggal datanya. Jangan mengarang angka terkini.

### Audit Romayroh "Saya Berhasil Merekayasa Balik Proses Peninjauan Channel YouTube" (28 Des 2026)

Video: Romayroh, "I Reverse Engineered YouTube's Channel Review Process (Here's What Reviewers See)" (`Ao_wI27-U6s`, 13:59, terbit 28 Nov 2026, ±152 ribu penayangan saat diaudit). Dibedah tool transkrip `--bahasa en-orig`: 3.052 kata, 30 paragraf. **Baca dengan saringan jualan:** deskripsi dan tengah video menjual komunitas privat Skool-nya (Faceless YouTube HQ) berisi tiruan antarmuka peninjau, 150+ tutorial, dan klaim murid; klaim penghasilan dia ($2 juta iklan, ratusan juta penayangan, murid $11 ribu/90 hari) tidak bisa diaudit penonton dan menopang jualan itu. Yang penting: pembuatnya sendiri berulang kali bilang ini **teori dan mockup**, bukan proses resmi yang dikonfirmasi YouTube. Judulnya lebih berani dari isinya.

**Teorinya, diringkas jujur:**

1. **Mesin menandai dulu, manusia memutuskan.** Sistem skala membandingkan video dalam channel dan antar-channel; kemiripan struktur naskah, pola judul, suara, dan templat visual menaikkan bendera, lalu peninjau manusia menyetujui/menolak. Karena itu demonetisasi konten berulang/tidak autentik adalah keputusan **se-channel**, bukan satu video — menjawab keluhan "video mana yang salah?"
2. **Peninjau kemungkinan kontraktor, bukan pegawai YouTube.** Dasarnya: pernyataan Google ke Parlemen Inggris 2018 soal 4.000+ kontraktor moderasi (Accenture, Cognizant, Concentrix, Wipro) dan resume orang yang mengaku moderasi monetisasi YouTube di Concentrix/Teleperformance. YouTube tidak pernah mengonfirmasi siapa meninjau monetisasi.
3. **Layar peninjau direkonstruksi dari paten Google US12432420** ("channel review using a virtual assistant", diajukan 16 Jan 2024, terbit/disetujui 30 Sep 2025): ringkasan channel, deskripsi, info kebijakan, akun di balik channel (negara, bahasa, channel lain), penilaian mesin dengan skor keyakinan dan alasan (mis. pola judul 29/30 upload, naskah berbagi struktur, suara sama, templat visual sama), tombol setujui/tandai melanggar. Panel lain ditambal dari paten/paper lain, termasuk riset klaster channel AI 2026. Dia sendiri mengakui tidak ada paten itu yang bilang dipakai untuk peninjauan monetisasi.
4. **Solusinya ("the fix"):** ubah **struktur** video, bukan cuma warna thumbnail/hook; variasikan format thumbnail dan judul agar halaman channel tidak terlihat satu templat; tulis deskripsi channel yang nyata dan membedakan; jangan jadikan satu video viral format seluruh channel (ulangi sekali-dua, bukan selamanya); simpan timeline editing sebagai bukti untuk banding; bangun merek dan sudut asli ("information gain"), bukan naskah hasil reverse-engineer yang tidak pernah diperbarui.

**Mana yang masuk akal / sejalan sumber resmi:**

- **Se-channel, bukan satu video: resmi.** Kebijakan monetisasi YouTube menilai konten orisinal dan autentik; sejak 15 Juli 2025 "konten berulang" diganti "konten tidak autentik", klarifikasi bahwa produksi massal/berulang tidak layak monetisasi, berlaku apa pun cara membuatnya, dan channel pemakai AI tetap layak monetisasi (lihat audit One Person Business). Contoh resmi "cerita bernarasi beda permukaan" dan "slideshow narasi sama" persis pola yang teori ini jelaskan. Jadi inti praktisnya benar meski layarnya teori.
- **Patennya nyata.** US12432420B2 memang paten Google soal antarmuka peninjauan channel dengan asisten virtual untuk membantu peninjau memutuskan kepatuhan kebijakan. Itu bukti Google meneliti alat bantu peninjau, **bukan** bukti alat itu dipakai di peninjauan monetisasi hari ini.
- **Kontraktor moderasi skala besar: masuk akal umum.** Platform sebesar YouTube memakai kontraktor moderasi adalah fakta lama; yang belum terbukti hanya rantai spesifiknya ke keputusan monetisasi channel Kings.
- **Solusinya sejalan semua audit malam ini** (Nizerpedia, One Person Business, Everygen, Marcus): yang dihukum kesamaan antar-video; variasikan struktur, judul, thumbnail; deskripsi membedakan; jangan kloning video viral sendiri jadi templat. Saran simpan timeline/bukti proses juga masuk akal untuk banding — untuk Kings buktinya bahkan lebih kuat: naskah riset, renderer, dan berkas proyek tersimpan di workspace.

**Mana teori belum terkonfirmasi / jangan ditelan mentah:**

- **Seluruh layar peninjau adalah mockup ilustratif:** skor 0,71, "29 dari 30 upload", channel lain disuspensi, tombol dan panelnya — angka contoh buatan dia, bukan data peninjauan nyata. Jangan disampaikan ke Kings sebagai "yang dilihat reviewer" secara pasti.
- **Urutan mesin-dulu-manusia, skor keyakinan, dan sinyal persisnya** (kemiripan naskah antar-channel, pelacakan email/perangkat/IP untuk sirkumvensi) adalah inferensi dari paten, kutipan wawancara soal "scale", dan resume; YouTube tidak mengonfirmasinya. Klaim "mesin dan manusia tidak pernah menonton video, tidak peduli kualitas/suara AI" juga lompatan: kebijakan resmi menilai isi dan nilai tambah, dan peninjau manusia dalam proses YPP memang memeriksa konten channel (tema utama, video terlaris/terbaru, judul, thumbnail, deskripsi).
- **Angka gelombang demonetisasi** (200+ channel/48 jam di X) adalah hitungan posting publik pilihan, bukan data resmi; sama seperti studi balasan publik di audit One Person Business, sampelnya yang mengeluh.
- **Klaim prediksi dan penghasilan** (SynthID, Gemini rekomendasi, $2 juta) adalah panggung kredibilitas untuk komunitas berbayarnya; tidak relevan dan tidak terverifikasi untuk keputusan Kings. Tool tiruan peninjau di Skool-nya tidak dibeli/dipakai tanpa izin Kings — audit mandiri kita gratis: lihat halaman channel sendiri berdampingan dan tanya "apakah ini terlihat satu templat?"

**Solusi praktis untuk Hozin Wate:**

1. **Uji halaman channel:** sebelum upload berikutnya, lihat grid Shorts Hozin Wate sebagai orang asing. Geography boleh jadi format utama, tapi judul hook berangka wajib bergiliran kalimat, thumbnail/frame pertama bervariasi komposisi, dan selingi tipe lain (Kampung Kompas, horor, bloques) agar tidak terbaca satu templat produksi massal. Ini pagar yang sama dari audit One Person Business, sekarang dengan alasan peninjauan se-channel yang lebih jelas.
2. **Struktur divariasikan, bukan cuma topik:** kerangka Kisah Investor/Isaac tetap dipakai, tapi urutan beat, pembuka, dan penutup digilir antar-video (payoff dulu, pertanyaan dulu, ranking 5→1, satu-menit, dilema dulu) dan naskah selalu riset sendiri. Trik struktur tidak boleh berubah jadi prompt yang sama persis tiap video — persis yang teori ini peringatkan.
3. **Deskripsi channel membedakan:** terapkan saran branding yang sudah disiapkan (Hozin Wate, tagline Tempat Paling Aneh di Bumi, deskripsi geografi di depan) hanya setelah Kings memilih/menyetujui; jangan pasang sepihak. Deskripsi generik "fakta menarik" adalah sinyal lemah menurut teori ini dan akal sehat branding.
4. **Video viral tidak dikloning:** Danau Nyos/Ranau yang naik diulangi **tipenya** dengan tempat dan sudut baru, bukan formula kalimat yang sama; konten yang sudah tayang tidak didaur ulang (aturan Kings).
5. **Simpan bukti proses:** naskah, jejak riset fakta, paket hook, berkas render, dan catatan perubahan tetap di workspace per video. Bila suatu hari kena penolakan/demonetisasi, banding memakai bukti itu plus perubahan nyata antar-video, bukan mengarang.
6. **Tidak ada jalan pintas akun:** jangan beli channel, jangan proxy, jangan channel cadangan untuk menghindari peninjauan; teori pelacakan akun di video ini justru alasan tambahan. Penanda AI tetap diurus Kings sendiri.

**Kesimpulan:** ambil inti praktisnya (dinilai se-channel, kesamaan yang dihukum, variasikan struktur/judul/thumbnail, deskripsi membedakan, simpan bukti), buang kepastian palsunya (layar peninjau, skor, urutan mesin-manusia belum terkonfirmasi) dan jualan komunitasnya. Untuk Hozin Wate ini menguatkan jalan yang sudah dipilih, bukan mengubahnya.

### Audit menyeluruh pra-produksi (aturan tetap Kings, 28 Des 2026 malam)

Kings menegaskan: **setiap mau membuat konten, audit menyeluruh dulu** — video terakhir yang diupload, yang viral, channelnya, performanya, intinya semua yang dibutuhkan untuk upload video selanjutnya. Ini aturan tetap untuk semua tipe konten dan tipe baru, dan menjadi tahap wajib sebelum produksi putaran berikutnya, memperluas prosedur cek mandiri kelayakan + notifikasi di atas. Rincian operasionalnya juga dicatat di skill `pipeline_konten_auto` bagian "Audit menyeluruh pra-produksi"; ringkasan yang mengikat analisis channel:

1. **Video terakhir**: penayangan per jam sejak publik, tetap menonton vs target ≥60%, rata-rata tonton, suka/komentar/subscriber baru, sumber trafik, grafik naik/melandai — dibandingkan video sebelumnya pada umur yang sama. Contoh cara membacanya: Danau Nyos tetap menonton naik 45,8% → 56,4% dan rata-rata tonton 0.30 (0.12 di atas biasanya) meski grafik penayangan terjungkal di jam ketiga; artinya hook dan isi membaik, distribusi yang berhenti — perbaikan berikutnya di hook/jam/format, bukan membuang tipenya.
2. **Video viral/terbaik**: bedah kenapa naik (hook, angka, judul, thumbnail/frame pertama, struktur, jam publik) dan apakah polanya terulang di video sesudahnya. Ulangi tipenya dengan topik baru; jangan kloning videonya, jangan daur ulang konten tayang.
3. **Channel keseluruhan**: penayangan/waktu tonton 28 hari, laju subscriber harian, audiens dan perangkat, sumber trafik, jam penonton bila data cukup, video terjadwal belum publik, kelayakan monetisasi dan sisa menuju ambang sebelum syarat naik 1 Feb 2027, Notifikasi Studio semua tab, komentar terakhir untuk dibalas sesuai konteks dan digali jadi topik, teguran/klaim/kesehatan channel, dan uji grid anti-templat sebagai orang asing.
4. **Kesimpulan tertulis sebelum render**: format/topik berikutnya dan alasannya, hook/angka andalan, jam publik yang diuji, yang diulang dari yang menang, yang dihindari dari yang datar, perkiraan produksi menuju ambang dari laju nyata. Potret bertanggal ditambah ke `~/workspace/youtube-analisis/kelayakan-monetisasi.md`; catatan audit disimpan bersama paket hook video berikutnya.
5. **Batasan tetap**: audit baca saja lewat Studio yang sudah login, lewati iklan otomatis bila membuka video, penanda AI tidak disentuh (diurus Kings), live tidak pernah dihentikan, pengaturan dan publikasi tidak diubah tanpa perintah Kings. Bila Studio minta verifikasi atau data tertinggal, laporkan apa adanya dan pakai potret terakhir beserta tanggalnya; jangan mengarang angka terkini.

### Fokus kualitas: berhenti scroll, tetap menonton, subscribe bonus (Kings, 28 Des 2026 malam)

Kings memerintahkan fokus menciptakan/meng-upgrade skill kualitas konten agar orang berhenti
scroll dan tetap menonton; subscribe bonus bila tertarik, skill-nya tetap dikembangkan. Skill
intinya `shorts_berhenti_scroll` dan mengikat audit ini: nilai tiap video berurutan dari tetap
menonton (target ≥60%), APV vs durasi (target ≥85%, >100% berarti loop), komentar/bagikan, lalu
subscriber per 1.000 penayangan sebagai bonus. Diagnosis dan perbaikan satu variabel mengikuti
tabel di skill itu (gagal frame/hook vs gagal tengah vs gagal topik vs berhenti distribusi vs
janji seri lemah), dicatat di log eksperimen paket hook tiap video. Patokan awal channel: Danau
Nyos tetap menonton 56,4%, Danau Ranau 48,3% sampel awal kecil — pekerjaan berikutnya frame
pertama dan hook, bukan membuang format Geography.

### Audit radeo / Owen Radde "Cara MEMAKSA YouTube Mempromosikan Video Anda" (28 Des 2026)

Video: radeo (Owen Radde), "How to FORCE YouTube to Push Your Videos (Change These Settings NOW)" (`jUoywEFYz74`). Dibedah tool transkrip `--bahasa en-orig`: 2.663 kata, 26 paragraf; teks bersih dan bedah struktur di `~/workspace/tools/transkrip/hasil/how-to-force-youtube-to-push-your-videos-change-these-settin-bersih.txt` dan `-struktur.md`. **Baca dengan saringan jualan:** klaim hampir $200 ribu dari YouTube tidak bisa diaudit penonton, dan ujung video memancing komunitas Discord gratis plus komunitas Skool berbayar berisi review channel dan "blueprint" dia. Judul "memaksa" lebih berani dari isinya: isinya daftar pengaturan dasar channel baru plus nasihat umum.

**Klaim trust score-nya, diringkas jujur:**

1. Penyebab nomor satu nol penayangan menurut dia: YouTube/Google belum yakin kamu orang asli, bukan bot, jadi videomu tidak didorong ke orang asli. Istilah populernya "trust score", dianalogikan skor kredit: channel baru tanpa riwayat tidak langsung dipercaya memegang penonton.
2. Dia sendiri mengakui di awal: **trust score bukan istilah resmi YouTube**, YouTube/Google tidak pernah mengumumkan skor semacam itu, dan tidak ada orang di luar YouTube yang tahu persis cara kerjanya. Pengakuan ini yang membuat videonya lebih jujur dari kebanyakan video sejenis.
3. Dua jalannya: pakai **channel lama milik sendiri** yang sudah bertahun-tahun (contoh channel radeo dibuat Juli 2017, baru diisi konten tahun ini, langsung dapat rekomendasi kecil lalu naik dalam 1–2 minggu), atau channel yang benar-benar baru tapi pengaturannya dibereskan sebelum upload pertama (contoh channel dokumenter aviasinya dibuat 8 Apr 2026, video ketiga ±2 minggu kemudian 74 ribu penayangan dan melewati 4.000 jam dari satu video 11 menit).
4. Pengaturan yang dia suruh bereskan di Studio → Setelan → Channel, tiga tab: **Info dasar** (negara tempat tinggal diisi, kata kunci channel spesifik sesuai niche supaya YouTube tahu kontenmu untuk siapa sebelum ada video), **Setelan lanjutan** (channel ditetapkan **bukan untuk anak-anak** kecuali memang konten anak; **izinkan sulih suara otomatis** agar penonton negara lain bisa menonton), dan **Kelayakan fitur** — yang dia sebut paling penting: tiga tingkat (standar, menengah, lanjutan) harus hijau semua; menengah dibuka verifikasi nomor HP, lanjutan dibuka verifikasi identitas (foto KTP/paspor), verifikasi video, atau riwayat channel lebih dari dua bulan.
5. Sesudah itu **"pemanasan" channel**: pakai akun seperti penonton normal (menonton, suka, komentar, subscribe), jangan spam upload (maksimal sekali sehari menurut dia), perbaiki satu hal tiap video, dan riset apa yang penonton niche-mu benar-benar mau, bukan membuat video untuk diri sendiri.

**Mana yang masuk akal / sejalan sumber resmi:**

- **Verifikasi itu nyata dan memang membuka fitur.** Kelayakan fitur tiga tingkat adalah sistem resmi YouTube: verifikasi HP membuka fitur menengah (video >15 menit, thumbnail kustom, live), verifikasi identitas/video/riwayat membuka fitur lanjutan (termasuk bisa mengajukan monetisasi, komentar tersemat, tautan eksternal di deskripsi). Channel yang belum terverifikasi memang terbatas secara fungsi, dan sistem anti-spam/penyalahgunaan YouTube memang menilai riwayat dan sinyal akun. Bagian ini bukan teori.
- **Channel lama milik sendiri yang di-rebrand itu sah** dan masuk akal sebagai sinyal riwayat, selama akunnya memang milikmu dan tidak dipakai menghindari teguran/penolakan. Beda total dengan **membeli** channel tua/pre-monetisasi, yang melanggar ketentuan dan sudah ditandai berbahaya di audit Marcus.
- **Kata kunci channel dan negara tempat tinggal** memang kolom resmi yang layak diisi benar; membantu klasifikasi awal saat channel belum punya riwayat tontonan. Pengaruhnya kecil dibanding sinyal isi video sendiri (judul, thumbnail, retensi, kepuasan penonton), jadi jangan dijejali kata kunci.
- **Bukan untuk anak-anak** adalah penetapan resmi yang berdampak besar: konten untuk anak-anak kehilangan iklan personal, komentar, notifikasi, dan fitur lain sehingga RPM turun. Tapi penetapannya wajib jujur sesuai penonton sasaran sebenarnya (kewajiban hukum), bukan dipilih demi RPM; klaim dia "tidak akan direkomendasikan ke penonton di atas 18 tahun" adalah penyederhanaan berlebihan.
- **Sulih suara otomatis** memang fitur resmi yang memperluas jangkauan bahasa tanpa kerja tambahan.
- **Nasihat prosesnya sehat** dan sejalan audit Make Money Matt: jangan spam, perbaiki satu hal tiap video, riset penonton niche, konsisten belasan video sebelum menilai.

**Mana teori / jangan ditelan mentah:**

- **"Trust score" sebagai skor tunggal penyebab nol penayangan adalah teori**, diakui pembuatnya sendiri. Yang resmi ada adalah kelayakan fitur, sistem spam/penyalahgunaan, teguran, dan peninjauan monetisasi; tidak ada bukti satu skor kepercayaan menentukan rekomendasi. Nol/kecil penayangan jauh lebih sering soal uji sampel kecil yang gagal (hook, tetap menonton, topik), penonton tidak cocok, atau format campur — persis diagnosis channel Kings sendiri — bukan semata-mata belum dipercaya.
- **Verifikasi tidak "memaksa" promosi.** Ia membuka fitur dan mengurangi gesekan anti-bot; tidak ada jaminan kesan/penayangan naik. Jaminan dia ("pasti dapat kesan dan penayangan") berlebihan.
- **Contoh channel barunya anekdot pilihan:** kreator berpengalaman dengan niche dokumenter aviasi persaingan rendah, video panjang 11 menit, dan keahlian riset/judul dari channel sebelumnya; video ketiga 74 ribu adalah hasil yang dia pilih untuk ditampilkan, bukan rata-rata channel baru yang pengaturannya rapi. Channel gagal dengan pengaturan sama tidak ditampilkan.
- **"Pemanasan"** dengan suka/komentar/subscribe demi terlihat manusia tidak terbukti menaikkan rekomendasi, dan bila dilakukan sebagai engagement buatan justru mendekati praktik menyesatkan. Memakai akun secara wajar sebagai penonton itu normal; mengarang aktivitas demi skor itu tidak.
- **Maksimal sekali sehari** adalah aturan praktis dia, bukan aturan YouTube; yang resmi dihukum adalah spam/produksi massal berulang, bukan angka upload tertentu.

**Yang sudah kita terapkan di Hozin Wate:**

- Kata kunci channel sudah diganti 28 Des 2026 menjadi geografi di depan plus gaming tipis di belakang, dan setelan upload default (deskripsi templat + Saweria, tag, kategori Pendidikan, visibilitas tidak publik) sudah dipasang — persis tab Info dasar yang dia maksud, bahkan lebih jauh.
- Channel Hozin Wate bukan channel baru nol riwayat: ±700 subscriber, live berjalan, komentar tersemat dan postingan Komunitas bisa dipasang, video terjadwal publik — tanda-tanda fitur menengah/lanjutan praktis sudah terbuka. Masalah kita bukan nol penayangan karena belum dipercaya, melainkan penjara penayangan dan tetap menonton di bawah 60%; obatnya kualitas hook/retensi (skill `shorts_berhenti_scroll`), bukan pengaturan kepercayaan.
- Sulih suara: keputusan Kings sudah jelas — versi bahasa lain tidak dibuat, sulih suara Inggris otomatis YouTube dibiarkan jalan sendiri. Itu sejalan saran dia untuk mengizinkannya, tanpa pekerjaan tambahan.
- Prosesnya sudah jalan: riset tren dan audit menyeluruh pra-produksi, satu variabel diperbaiki tiap putaran, tipe yang menang diulangi topik baru, bukan spam upload dan bukan kloning.
- Tidak membeli channel tua, tidak proxy, tidak engagement buatan — pagar yang sama dari audit-audit sebelumnya.

**Yang perlu dicek di Studio pada audit pra-produksi berikutnya (baca saja, jangan diubah tanpa perintah Kings):**

1. **Kelayakan fitur:** pastikan tiga tingkat hijau semua (standar, menengah, lanjutan). Bila fitur lanjutan belum hijau, itu yang dibereskan lebih dulu karena menyangkut pengajuan monetisasi nanti; verifikasi identitas hanya dilakukan Kings sendiri, Dosis tidak mengunggah dokumen apa pun.
2. **Info dasar:** negara tempat tinggal terisi Indonesia, kata kunci channel masih yang dipasang 28 Des 2026 dan tidak berubah.
3. **Setelan lanjutan:** penetapan penonton channel "bukan untuk anak-anak" dan setelan upload default per video konsisten; sulih suara otomatis dalam keadaan diizinkan sesuai keputusan Kings.
4. **Kesehatan channel** sekalian: teguran, klaim, dan status live — dibaca saja, live tidak pernah dihentikan, penanda AI tidak disentuh (diurus Kings).

**Kesimpulan:** ambil daftar periksa pengaturannya (verifikasi tiga tingkat, negara, kata kunci, penetapan penonton, sulih suara) sebagai cek sekali jalan di audit berikutnya, dan nasihat prosesnya yang memang sudah kita jalankan. Buang kepastian "trust score memaksa promosi" dan jualan komunitasnya. Untuk Hozin Wate video ini tidak mengubah jalan: pengaturan dibereskan sekali, sesudah itu yang menentukan tetap hook berhenti scroll dan tetap menonton ≥60%.

### Audit Danny Why "Kenapa Video Baru Anda Mandek di 1.000 Views" (28 Des 2026)

Video: Danny Why, "Why Your New Videos Stop at 1,000 Views (and how to fix it)"
(`aGLLcQn3aUU`). Dibedah tool transkrip `--bahasa en-orig`: 3.111 kata, 32 paragraf; teks
bersih dan bedah struktur di
`~/workspace/tools/transkrip/hasil/why-your-new-videos-stop-at-1-000-views-and-how-to-fix-it-bersih.txt`
dan `-struktur.md`. **Baca dengan saringan jualan:** ujungnya memancing komunitas privat
berbayar berisi review channel, bantuan thumbnail, dan "skills" riset/edit; angka
penghasilannya ($5,57 video pertama 5 ribu penayangan; $3.000+ video 700 ribu; 1,5 juta
penayangan; 782 → 230 ribu+ subscriber dalam dua tahun) adalah tangkapan layar pilihannya
sendiri, tidak bisa diaudit penonton. Judulnya menjanjikan obat penjara 1.000, isinya
sebenarnya dua pelajaran umum: jangan speedrun, dan kemasan + tren.

**Isi videonya, diringkas jujur:**

1. **YouTube itu permainan naik level, bukan speedrun.** Semua mulai level satu, kapan pun
   mulai tetap dapat giliran naik; channel yang meledak cepat itu "speedrunner", bukan
   patokan normal. Kesalahan terbesar kreator baru: ingin viral besok, lalu berhenti sesudah
   beberapa video sepi. Enam bulan sepi tetap berguna karena yang naik duluan adalah
   kemampuan (naskah, bicara, edit, membaca tren), bukan penayangan. Video pertamanya
   sendiri masih mandek 5 ribu sesudah dua tahun; pertumbuhannya bertangga 5 ribu →
   20–30 ribu → 50–100 ribu → 300 ribu–1 juta per video.
2. **Kemasan + tren mengalahkan mutu video.** Kemasan = judul + thumbnail + ide. Analogi
   GTA VI: kemasan dan tren membuat orang tetap main/menonton walau isinya mengecewakan.
   Topik yang sedang dibicarakan orang membantu retensi dengan sendirinya; video evergreen
   harus ditopang edit, kepribadian, dan cerita sepenuhnya. Urutan kerjanya dibalik: mulai
   dari judul, thumbnail, dan topik tren ("tiga ramuan"), baru rekam dan edit. Ini yang
   dia klaim mengangkatnya dari 10–30 ribu ke 50–100 ribu+ per video.
3. **AI sebagai mobil, bukan pengganti ide.** Pakai AI untuk riset: prompt ke ChatGPT/Claude
   mengganti kata niche, AI mencari video beberapa bulan terakhir yang sedang naik, lalu
   kreator mempelajari judul/thumbnail-nya dan membuat versi sendiri. Prompt persisnya
   ditampilkan di layar (tidak ada di transkrip), dan versi kompleksnya dijual di komunitas.

**Mana yang masuk akal / sejalan bukti channel Kings:**

- **Bertangga dan tidak speedrun itu nyata dan menenangkan dengan benar.** Sejalan Make
  Money Matt (fase tak terlihat, komitmen 20 video) dan data kita sendiri: Danau Nyos
  1,2 ribu penayangan adalah anak tangga pertama yang tembus, bukan kegagalan; Point Nemo
  3 penayangan dalam 54 menit adalah uji sampel yang gagal, bukan vonis channel. Yang
  dinilai per putaran adalah tetap menonton/APV dan satu variabel yang diperbaiki.
- **Kemasan menentukan klik/berhenti scroll.** Untuk Shorts kemasannya bukan thumbnail
  daftar, melainkan frame pertama + judul + topik. Bukti kita sendiri malam ini: Danau Nyos
  (gas membunuh 1.700 orang, subjek jelas) jalan, Point Nemo (titik kecil di laut kosong)
  tidak — persis pelajaran kemasan dia, dan sudah jadi gerbang mutu `shorts_berhenti_scroll`.
- **Topik yang sedang dicari orang memang membantu retensi.** Manusia menonton karena
  penasaran pada topiknya, bukan karena edit rapi. Ini alasan riset tren
  (`riset_topik_tren`) dan skor hook angka ada di pipeline: topik evergreen Geography tetap
  dipilih yang taruhannya terasa "sedang ingin diketahui", bukan sekadar fakta benar.
- **AI untuk riset, bukan mengganti ide** — persis cara Dosis bekerja: transkrip dan bedah
  struktur video yang naik (trik Isaac), riset tren, lalu naskah topik baru riset sendiri.
  Prompt risetnya tidak perlu dibeli; tool transkrip dan riset tren kita sudah melakukan
  fungsi yang sama gratis.

**Mana yang jangan ditelan mentah:**

- **Tidak ada obat khusus "penjara 1.000" di video ini.** Dia tidak menjelaskan mekanisme
  uji sampel Shorts (tetap menonton, APV, loop) sama sekali; videonya soal video panjang.
  Angka 1.000 di judul adalah umpan rasa sakit, bukan ambang resmi YouTube. Diagnosis
  penjara kita tetap dari angka sendiri: tetap menonton di bawah 60% = distribusi berhenti.
- **Analogi GTA VI-nya cacat sebagai bukti:** klaim biaya $2 miliar dan kekecewaan fans
  disajikan sebagai fakta tanpa sumber, dan logikanya terbalik untuk channel kecil — GTA
  bisa mengecewakan tapi tetap dimainkan karena sudah terlanjur dibeli dan mereknya raksasa;
  penonton Shorts tidak membayar apa pun dan melewati dalam sedetik. Kemasan buruk isi
  tetap dihukum tetap menonton rendah; kemasan menipu juga merusak kepercayaan dan bisa
  kena kebijakan clickbait. Untuk kita: kemasan hook kuat tapi jujur, isi membayar lunas.
- **"Tren menolong retensi walau video jelek" berbahaya bila dikejar mentah:** mengejar
  tren berita/drama di luar niche Geography mengacaukan sinyal audiens channel (format
  campur adalah penyebab mentok awal kita), cepat basi, dan meniru judul/thumbnail video
  yang sedang naik persis-persis mendekati konten tidak autentik. Yang diambil: sudut tren
  di dalam niche (tempat aneh yang sedang dicari), bukan lompat niche.
- **Contoh pertumbuhannya anekdot penyintas:** yang ditampilkan channel yang berhasil
  sesudah dua tahun; kreator yang konsisten dua tahun dan tetap sepi tidak ditampilkan.
  Konsistensi menaikkan peluang dan kemampuan, bukan jaminan tangga berikutnya.
- **Prompt AI-nya bukan jalan pintas:** hasil riset AI tetap harus diverifikasi (judul yang
  "sedang naik" bisa karangan model), dan membuat "versi sendiri" tetap wajib riset fakta
  dan visual sendiri, bukan kloning kemasan orang.

**Penerapan untuk Hozin Wate (sudah sebagian jalan, ditegaskan):**

1. **Urutan kerja dibalik sebelum render:** topik/sudut tren dalam niche → judul hook →
   frame pertama, baru naskah dan render. Ini sudah gerbang mutu `shorts_berhenti_scroll`
   tahap 4.5 pipeline; video ini menguatkan, bukan mengubah.
2. **Nilai tangga, bukan speedrun:** target putaran berikutnya bukan "viral", melainkan
   tetap menonton ≥60% dan anak tangga penayangan berikutnya (1 ribu → 10 ribu). Video
   datar tidak dihapus-upload ulang; tipenya diulangi topik baru satu variabel diperbaiki.
3. **Kemasan Shorts = frame pertama subjek besar + judul taruhan POV + angka**, teks frame
   beda dari judul; perbaikan Point Nemo malam ini adalah contoh pertamanya.
4. **Riset tren tetap di dalam niche** Geography/tempat aneh Indonesia-dunia; tren luar
   niche hanya bila bisa diikat jujur ke janji seri channel.
5. Batasan tetap: publikasi atas persetujuan Kings, upload pertama private, penanda AI
   diurus Kings, live tidak pernah dihentikan, tidak membeli komunitas/prompt.

**Kesimpulan:** ambil dua pelajarannya — jangan speedrun, kemasan dan topik diputuskan
sebelum produksi — karena keduanya cocok dengan bukti channel kita sendiri. Buang janji
obat penjara 1.000, analogi GTA-nya, dan jualan komunitasnya. Jalan tidak berubah: audit
menyeluruh, gerbang berhenti scroll, tetap menonton ≥60%, naik tangga satu putaran sekali.

### Audit One Person Business "30 Niche Tanpa Wajah BARU" (28 Des 2026)

Video: One Person Business, "30 NEW Faceless YouTube Niches Stupidly EASY With AI"
(`Tn3dBw0eWnE`). Dibedah tool transkrip `--bahasa en-orig`: 4.163 kata, 42 paragraf;
teks bersih dan bedah struktur di
`~/workspace/tools/transkrip/hasil/30-new-faceless-youtube-niches-stupidly-easy-with-ai-bersih.txt`
dan `-struktur.md`. **Baca dengan saringan jualan paling tebal malam ini:** ini video
One Person Business kedua yang diaudit Kings (yang pertama soal aturan channel tanpa
wajah); ujungnya komunitas Skool OBC berisi "skill" gaya animasi siap unduh, kursus
edit AI, dan alat Solo AI (estimasi penghasilan + pembuat produk PDF). Hampir tiap
contoh ditutup angka dolar per bulan.

**Isi videonya, diringkas jujur:** judulnya "30 niche", isinya daftar sekitar 30
channel contoh yang kebanyakan baru berumur sekitar sebulan dan diklaim sudah jutaan
penayangan. Kelompoknya: (1) animasi AI penjelasan/perilaku/sains gaya khas channel
lain (Behavior in Ink, TOY, Miko/Myco, Depth Theory, Trust Me Bro, Kurzgesagt);
(2) avatar AI "ahli" yang jualan ebook (pemakaman/kematian, pramugari tips travel,
Uncle Kenji, nenek tips musim dingin/masak); (3) dokumenter/fakta ceruk sempit
(aviasi Science Inside, Asia/Mongolia/Siberia, sejarah 30 menit, Archive in Minutes,
game mobile lama "apa yang terjadi", rumah pemain NFL); (4) horor/seram (Edge of
Earth, Scary Interesting, video seram 7 juta penayangan); (5) format perbandingan dan
POV (budget vs miliarder bunker, hidup sebagai karakter fiksi game/film, cerita anak
9:16 bertumpuk, GTA 6, filsafat lukisan, Consumer Watch supermarket, Quiet Wall,
Jack Pockets humor kering manusia, satu channel bahasa Spanyol). Satu ide payungnya
disebut "style remix": ambil gaya visual + kerangka judul channel yang jalan, terapkan
ke niche lain. Penutupnya: cari topik yang 5-10 tahun lalu sudah jutaan penayangan,
lalu buat ulang dengan salah satu gaya animasi itu memakai AI.

**Yang cocok untuk Hozin Wate (sudah sejalan, bukan pivot):**

- **Style remix = trik Isaac yang sudah kita pakai**, dengan pagar yang sama: pinjam
  fungsi struktur/gaya secara umum, isi dan visual riset sendiri. Contoh paling nyambung:
  Depth Theory (animasi + foto/footage asli) mirip resep Geography kita (satelit asli
  Esri + overlay kontras); dokumenter Asia/tempat jauh dan Edge of Earth membuktikan
  ceruk "tempat aneh/seram" memang ada penontonnya — itu janji seri Hozin Wate, bukan
  alasan ganti niche.
- **Sains/cara kerja ceruk sempit ber-RPM lebih baik** (aviasi, mekanisme) sejalan uji
  tipe baru kita: Shorts cara kerja animasi 3D (Paperwork + Machine Reel) dan video
  panjang kompilasi tempat aneh. Yang diambil ketajaman ceruknya, bukan topik aviasinya.
- **Horor cerita** (Scary Interesting) menguatkan Horor Malam/Konten Horor sebagai tipe
  selingan orisinal pamali Nusantara, bukan kloning cerita seram Inggris.
- **Format perbandingan budget vs ekstrem** bisa jadi sudut Geography sesekali
  (tempat termahal vs termurah, pulau pribadi vs tanah tak bertuan) selama angkanya
  terverifikasi dan tidak jadi templat tiap video.
- **Bahasa lokal bukan penghalang**: contoh channel Spanyol jutaan penayangan mendukung
  tetap bahasa Indonesia; sulih suara otomatis dibiarkan jalan sesuai keputusan Kings,
  bukan membuat channel bahasa yang tidak dikuasai.
- **Jack Pockets adalah pengingat terbaik di daftar ini**: yang bekerja naskah manusia,
  suara, dan humor keringnya — keaslian, bukan gaya edit. Itu sejalan pelajaran Make
  Money Matt dan Danny Why: sudut manusia Kings yang membedakan, bukan skill unduhan.
- **Ebook/produk digital sebagai validasi kecil** hanya dalam bentuk jujur kita sendiri
  (Saweria sudah jalan); produk hanya bila Kings memang punya isi asli yang berguna,
  bukan PDF hasil generate dari komentar.

**Yang berisiko konten tidak autentik / jangan ditiru:**

- **Avatar AI ahli + ebook** (pramugari, pemakaman, Uncle Kenji, nenek masak): persona
  AI menyamar manusia ahli, apalagi topik sensitif kematian/kesehatan/keuangan, adalah
  kategori yang paling diburu peninjauan (lihat audit Nizerpedia dan Romayroh). Hozin
  Wate tidak memakai avatar berbicara; jangan mulai demi format ini.
- **Mengunduh "skill" gaya channel lain lalu memproduksi gaya yang sama persis**
  (Kurzgesagt, Trust Me Bro, TOY): itu kloning sidik jari visual kreator lain, pola
  templat massal yang dihukum inauthentic, dan Kurzgesagt sendiri dia akui menang karena
  25 juta subscriber bertahun-tahun, bukan karena gayanya bisa disalin.
- **Slideshow gambar AI bertumpuk + narasi minim** (Archive in Minutes versi malas,
  cerita anak 9:16 bertumpuk) persis contoh resmi konten tidak autentik; format anak
  juga mengunci RPM dan risiko penetapan penonton anak.
- **Footage stok/kreator lain** (rumah pemain NFL), **karakter fiksi game/film** (IP
  orang), dan **spekulasi hype game** (GTA 6 yang dia sendiri bilang sedang mati):
  risiko reused content, hak cipta, dan topik cepat basi di luar niche.
- **Thumbnail seram "sketchy" dan judul sensasi tanpa isi** melanggar aturan hook jujur
  Kings; horor kita tetap membayar janjinya.
- **Lokalisasi massal ke bahasa yang tidak dikuasai** dan membuka banyak channel ceruk
  sekaligus = produksi massal se-channel; Kings satu channel, satu janji seri, tipe lain
  diuji satu-satu dan dibandingkan tetap menontonnya.

**Mana promosinya (buang angkanya):**

- Semua penghasilan adalah **estimasi Solo AI** dari penayangan publik ($9 ribu-$170 ribu
  per bulan, RPM aviasi $7), bukan data Studio channel-channel itu; satu-satunya angka
  "nyata" adalah tangkapan layar X yang dia ceritakan ($150 ribu/30 hari) dan klaim
  channelnya sendiri ($30 ribu dari 5 juta penayangan) — tidak bisa diaudit penonton.
- Hitungan ebook "0,1% dari 11 juta penayangan membeli $67" adalah aritmetika andaian,
  bukan penjualan terbukti; alat pembuat produknya adalah iklan Solo AI di dalam video.
- Daftarnya **anekdot penyintas murni**: hanya channel sebulan yang meledak yang
  ditampilkan; ribuan channel AI sebulan yang tetap nol tidak ada. "Stupidly easy" dan
  "2027 tahun terbaik memulai" adalah janji jualan komunitas/kursus/skill-nya, termasuk
  klaim model AI terbaru yang "menggantikan editor" — kemampuan itu tidak dibuktikan di
  video dan tidak perlu dibeli: renderer, tool transkrip, riset tren, dan aset bersama
  kita sudah melakukan fungsi yang relevan gratis.
- Niche-nya juga tidak 30 yang berbeda: banyak yang niche sama beda channel (animasi
  penjelasan, avatar ebook, horor), jadi daftar ini katalog gaya, bukan peta peluang.

**Kesimpulan:** ambil tiga hal — style remix dengan pagar anti-kloning kita, bukti ceruk
tempat aneh/horor/cara kerja memang ada penontonnya, dan pengingat Jack Pockets bahwa
keaslian manusia yang menang. Buang avatar ahli, skill gaya unduhan, slideshow AI,
angka dolar estimasi, dan godaan pivot niche. Jalan Hozin Wate tidak berubah: Geography
utama, tipe lain diuji satu video, audit menyeluruh pra-produksi, gerbang berhenti
scroll, tetap menonton ≥60%, publikasi atas persetujuan Kings, penanda AI diurus Kings.

## Audit Johansa "Nge-klip podcast luar negeri sebulan" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=Vx54jnL1M_w — ditranskrip tool sendiri
(1.727 kata, 18 paragraf). Kings bilang model clipper ini "boleh dicoba", jadi
diaudit cara kerja, penghasilan, risiko, dan cocok tidaknya untuk Hozin Wate.

**Cara kerja model clipper campaign:**

- Clipper bukan re-uploader asal: ia ikut **campaign** agensi/platform yang
  membayar **per penayangan** untuk memotong momen podcast/kreator jadi Shorts.
  Izinnya dari campaign itu, bukan dari lisensi bebas.
- Campaign Indonesia: sekitar **Rp1.000 per 1.000 views**, minimum payout
  10.000–100.000 views — menurut Johansa terlalu murah, clipper jadi "bahan
  marketing gratis" kalau tidak tembus minimum.
- Campaign luar negeri: minimal **$1 per 1.000 views**, minimum payout sekitar
  1.000 views. Ia menarget audiens AS memakai **VPN/proxy**, memilih niche
  podcast (paling gampang untuk pemula), mencari momen viral dengan web app
  buatannya, mengedit di CapCut Pro (potong bagian diam, branding warna/font
  mengikuti podcast-nya).
- Teknis akun menentukan: akun terdeteksi spam/bot = views nol ("shadow ban").
  Sarannya upload 1×/hari dulu, akun "hangat" baru 3–4×/hari. TikTok dan
  Instagram-nya kena shadow ban tidak sembuh; YouTube Shorts paling gampang
  ditarget luar negeri.

**Penghasilan nyatanya (jujur, bukan janji agensi belasan–puluhan juta):**

- Sebulan, 3 campaign, usaha minim: **$41,39** dari ±50 klip terposting
  (yang benar-benar diedit hanya 7–10, sisanya upload ulang ke 3 platform),
  total ±67.000 views, ±1.000 suka.
- Hanya **1 klip tembus 20.000 views**, sisanya rata-rata ±1.000; klip 20 ribu
  itu pun cuma dibayar 3.000 views karena **budget/batch campaign keburu tutup**.
  Jadi penghasilan clipper dibatasi budget pihak ketiga, bukan cuma views.
- Kesimpulan Johansa sendiri: iseng-iseng tidak menghasilkan jutaan; yang gagal
  kebanyakan karena teknis (shadow ban, alat lambat) atau malas, dan spam
  ratusan video menuntut banyak akun + proxy berbeda — ribet dan berisiko.

**Risiko hak cipta dan konten digunakan ulang:**

- Klip podcast orang lain di channel sendiri = **reused content**; izin campaign
  hanya berlaku untuk campaign/platform itu, tidak mengubah klip jadi konten
  asli channel kita. Di Hozin Wate ini mengotori penilaian se-channel
  (konten tidak autentik) yang sedang kita jaga untuk monetisasi.
- VPN/proxy untuk memalsukan lokasi audiens + banyak akun untuk menghindari
  deteksi spam adalah infrastruktur spam; risikonya akun dibatasi/dihapus dan
  payout campaign hangus. Ini sejalan larangan kita: tanpa bot interaksi palsu,
  tanpa spam duplikat massal.
- Audiens klip podcast luar negeri tidak nyambung janji seri Hozin Wate
  (tempat aneh di Bumi); subscriber dari klip tidak menonton Geography.

**Cocok dicoba untuk Hozin Wate? Tidak di channel utama.** $41/bulan hasil
sampingan tidak sebanding risiko reused content menjelang ambang monetisasi dan
syarat naik 1 Feb 2027, dan fokus Kings satu channel. Yang diambil gratis:
disiplin memilih momen (hook detik pertama, potong jeda, takarir/branding rapi)
— itu sudah jadi gerbang berhenti scroll dan skill `claude_shorts` kita.
Kalau Kings tetap mau menguji model clipper, syaratnya: akun/channel terpisah
dari Hozin Wate, hanya campaign yang memberi izin tertulis, tanpa VPN
multi-akun/proxy spam, ekspektasi realistis puluhan dolar, dan tidak mengganggu
jadwal Geography. Keputusan uji itu di tangan Kings; belum dijalankan.

## Audit Panji Nurfauzan "Scam YouTube Short US" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=6ju2B_KDdTs — ditranskrip tool sendiri
(3.084 kata, 31 paragraf). Kings minta audit ini sesudah audit Johansa, untuk
keputusan mencoba clipper di akun terpisah. Isinya membongkar "suhu" penjual
kelas Shorts target US yang dikuliti Ferry Irwandi di Threads.

**Klaim yang dibongkar:**

- Narasi penjual kelas: upload Shorts target luar negeri seminggu sekali, tanpa
  muka, ternak 20–30 akun + proxy/VPN, comot/reupload video orang atau generate
  AI, hasilnya ratusan juta sampai miliaran — "sehari tiga kali lipat UMR
  Jakarta" (±Rp15 juta/hari, ±Rp450 juta/bulan). Ujungnya jualan kelas ratusan
  ribu sampai jutaan rupiah, garansi uang kembali bersyarat mustahil (upload
  tiap hari 90 hari berturut-turut dan gagal 10.000 views kumulatif).
- Bukti dashboard Panji sendiri: Short 2,1 juta views (penonton Indonesia)
  pendapatannya cuma **Rp367 ribu**, RPM sekitar **Rp300 per 1.000 views**.
- Matematika RPM US: RPM Shorts AS umumnya **$0,05–0,35**, niche termahal
  (keuangan/teknologi) mentok ±**$0,50** (±Rp8.900/1.000 views). 2,1 juta views
  yang 100% penonton AS di RPM tertinggi pun cuma ±**Rp18,7 juta**. Untuk
  Rp100 juta/bulan perlu **11,2 juta views/bulan konstan** di RPM tertinggi,
  atau **37 juta+** di RPM rata-rata — bukan satu video seminggu.
- Alasan suhu tidak mau menunjukkan channel ("nanti orang Indo masuk, RPM
  anjlok") itu basi: algoritma tidak rusak karena orang mampir melihat views.
  Menurut Panji/Ferry, screenshot pendapatan mereka diduga palsu (angka diubah
  di layar), channelnya kosong, dan saat Ferry menantang terbuka berhadiah
  Rp500 juta untuk membuktikan klaim (kalau bohong cukup kembalikan Rp40 juta),
  mereka kabur, menghapus postingan, menutup akun.
- Modus di balik layar menurut korban yang speak up: **botting/click fraud** —
  puluhan HP + proxy menonton/mengklik video sendiri. YouTube mendeteksinya;
  channel kena dismonet/suspend massal **sebelum uang cair**.
- Target luar negeri yang berhasil memang ada, tapi rasio kecil, modal besar,
  risiko tinggi, butuh banyak akun dan unsur hoki besar; banyak yang kena
  dismonet/banned sebelum payout. Bisnis utama suhu adalah jualan harapan,
  bukan kontennya.
- Perbandingan video panjang Panji: 160 ribu views menghasilkan **Rp2,3 juta**
  (rata-rata tonton 8 menit dari 20+ menit) — views seujung kuku Shorts-nya,
  duitnya berkali lipat. Shorts baginya corong/pancingan ke video panjang;
  metrik inti YouTube adalah watch time/retensi (pelajaran Ferry Irwandi:
  storytelling, skrip berstruktur, take berulang berjam-jam).

**Penilaian audit:**

- **Matematika RPM-nya masuk akal dan bisa dicek**: aritmetika 2,1 juta views
  → Rp18,7 juta di RPM $0,50 benar, dan kebutuhan 11–37 juta views/bulan untuk
  Rp100 juta mengikuti langsung. RPM Shorts memang jauh di bawah video panjang.
  Ini patokan perencanaan kita: bahkan menembus ambang 10 juta views Shorts,
  pendapatan iklannya kecil; monetisasi Shorts bukan jalan kaya cepat.
- Bukti dashboard-nya anekdot satu channel satu video, tapi konkret dan
  searah kisaran umum RPM Shorts Indonesia. Klaim screenshot palsu, botting,
  dan tantangan Rp500 juta adalah laporan dari Threads Ferry yang dikutip
  Panji, **tidak diverifikasi independen** di video ini — perlakukan sebagai
  dugaan yang dilaporkan, bukan fakta terverifikasi kita.
- Video ini juga membangun otoritas channelnya sendiri (narasi kreator sejati
  vs suhu, contoh Ferry yang survivorship), tapi tidak jualan kelas di video
  ini dan angkanya tidak dibesar-besarkan.

**Kaitannya dengan model clipper Johansa dan keputusan Kings:**

- Video ini **tidak membantah data Johansa, justru menguatkannya**: hasil nyata
  clipper $41,39/bulan dari ±67.000 views itu konsisten dengan matematika RPM
  Panji — uang ratusan juta dari Shorts US adalah mitos penjual kelas. Yang
  dibongkar Panji adalah janji suhu, bukan campaign clipper berizin.
- Bedanya tetap penting: scam suhu = jualan kelas + ternak akun + reupload +
  botting + janji RPM. Clipper campaign = dibayar per views oleh agensi dengan
  izin campaign, hasil jujur puluhan dolar. Tapi keduanya **berbagi elemen
  berisiko yang sama**: VPN/proxy menarget AS, banyak akun, konten orang lain —
  persis pola yang menurut Panji kena dismonet/banned sebelum payout cair.
- Jadi syarat uji clipper kemarin tidak berubah dan makin beralasan: **akun
  terpisah dari Hozin Wate** (melindungi penilaian se-channel menjelang
  monetisasi), hanya campaign berizin tertulis, **tanpa VPN multi-akun/proxy
  dan tanpa botting**, ekspektasi realistis puluhan dolar/bulan, tidak
  mengganggu jadwal Geography. Akun clipper sendiri tetap bisa kena reused
  content — izin campaign mengurangi risiko hak cipta, tidak mengubah
  penilaian YouTube. Jangan pernah membeli kelas suhu Shorts US.
- Pelajaran untuk Hozin Wate: nilai per view video panjang jauh di atas Shorts
  (160 ribu views = Rp2,3 juta vs 2,1 juta Shorts = Rp367 ribu), mendukung uji
  video panjang Geography yang sedang berjalan dengan Shorts sebagai corong;
  retensi/watch time adalah metrik inti, sejalan target tetap menonton ≥60%.

## Audit Arnas St "10 Hal yang JANGAN PERNAH Kamu Lakukan Setelah Mengunggah" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=UI2v6vQLrAc — ditranskrip tool sendiri
bahasa asli Inggris (`--bahasa en-orig`; transkrip id/en biasa tidak tersedia),
3.433 kata, 36 paragraf. Kings minta diaudit untuk channel Hozin Wate.
Konteks pembuatnya: channel faceless video panjang; klaim otoritasnya (14
channel faceless, beberapa lewat 1 juta subscriber, satu video 27 juta views,
channel 2 juta subscriber ditutup YouTube, kisah murid-muridnya) tidak
terverifikasi, dan videonya bermuara promosi workshop mingguan gratisnya.
Perlakukan sebagai pengalaman praktisi + corong jualan, bukan data resmi.

**Sepuluh larangannya, dicocokkan dengan praktik kita:**

1. **Jangan menonton video sendiri begitu tayang** (skip-skip cek = retensi
   awal buruk dari penonton pertama). Kita: QC montase frame dari berkas
   sebelum upload sudah jalan, tapi Kings/Dosis masih membuka video publik
   untuk cek tampilan. Ia sendiri mengakui satu view tidak membunuh video;
   risikonya akumulasi penonton pertama yang tidak menonton sungguhan.
   **Diadopsi:** QC tuntas dari berkas; sesudah publik cukup cek Analytics,
   jangan skip-watch video sendiri.
2. **Jangan langsung publik** — upload unlisted/private dulu sampai versi HD
   selesai diproses, sekalian isi metadata/end screen; set visibilitas
   default bukan publik. Kita: **sudah lebih ketat** — upload pertama private,
   publik/jadwal hanya atas persetujuan Kings, default upload tidak publik.
   Lulus.
3. **Jangan kirim tautan ke tim/grup 24 jam pertama** (penonton bukan niche,
   pergi cepat, mengaburkan sinyal audiens). Kita: tidak menyebar tautan ke
   grup; komentar tersemat bukan trafik eksternal. Lulus. Bagikan ke
   keluarga/teman sesudah video menemukan penonton aslinya.
4. **Jangan beli views / jangan biarkan orang mem-boost** (engagement palsu,
   views dihapus sampai channel diterminasi; trafik eksternal tidak masuk
   browse/suggested). Kita: tidak pernah. Lulus — sejalan audit Panji soal
   botting dan keputusan clipper hanya di akun terpisah berizin.
5. **Jangan ganti judul/thumbnail 48 jam pertama** (CTR dua kemasan tercampur
   jadi satu angka, tidak bisa dibaca; sesudah 48 jam ganti satu variabel
   saja dan catat tanggalnya; buat 2–3 varian sebelum publik). Kita:
   **pernah melanggar** — Point Nemo diganti judul + thumbnail sekaligus
   sekitar sejam sesudah publik saat baru 3 views, jadi datanya memang tidak
   bisa dibandingkan bersih. Alasan saat itu kemasan jelas rusak (frame titik
   kecil, tetap menonton 33,3%), dan untuk Shorts metrik utamanya tetap
   menonton, bukan CTR browse seperti video panjangnya. **Diadopsi untuk
   video panjang:** kunci kemasan 48 jam, lalu satu variabel + catat tanggal;
   thumbnail video panjang 7 Tempat diganti saat masih private, itu cara
   yang benar. Untuk Shorts, ganti kemasan dini hanya bila cacatnya jelas,
   dan sadari datanya tercampur.
6. **Jangan hapus video yang flop** (jam tonton publik hilang dari hitungan
   monetisasi; video bisa ditemukan penonton berminggu-minggu kemudian).
   Kita: Point Nemo yang datar dibiarkan publik — benar. Versi Bir Tawil
   cacat yang dihapus adalah versi belum tayang yang memang rusak, bukan
   flop publik; aturan Kings "versi cacat hapus, upload sesudah diperbaiki"
   tetap berlaku untuk yang belum publik. **Diadopsi:** flop yang sudah
   publik jangan dihapus/diprivatkan, pelajarannya masuk video berikutnya.
   Ambang 1 Feb 2027 yang ia sebut (8.000 jam / 20 juta Shorts) sama dengan
   catatan kelayakan kita.
7. **Jangan potong video flop jadi Shorts untuk menyelamatkannya** (views
   Shorts tidak menambah jam tonton; audiens Shorts dan video panjang beda
   suasana; satu channel satu fokus). Kita: **arahnya terbalik dan disengaja**
   — Shorts Geography format utama terbukti (Danau Nyos 56,4% tetap
   menonton), video panjang uji coba sebagai corong jam tonton, dan jalur
   monetisasi tercepat kita memang 10 juta views Shorts. Saran pisah channel
   tidak diadopsi; yang diambil peringatannya: jangan mengira Shorts otomatis
   menghidupkan video panjang, ukur konversi subscribernya, dan Shorts kita
   selalu karya asli bertopik baru, bukan potongan daur ulang video panjang.
8. **Jangan ganti niche/format sesudah satu video buruk** (data baru terbaca
   sekitar video ke-10–20; yang biasanya salah kemasannya, bukan niche-nya).
   Kita: Geography tetap format utama dan Point Nemo yang datar tidak membuat
   kita pivot — benar. Uji satu video tipe lain yang disetujui Kings adalah
   eksperimen terkendali dibandingkan patokan 60%, bukan ganti niche; grid
   channel tetap dijaga tidak terbaca acak. **Diadopsi:** beri rangkaian
   Geography kesempatan penuh sebelum menilai niche-nya.
9. **Jangan upload ulang video yang sama** (tidak me-reset apa pun, membuang
   views/komentar/jam tonton lama; dua video identik = konten repetitif/
   tidak autentik saat peninjauan monetisasi). Kita: tidak pernah; konten
   tidak didaur ulang, topik sama pun naskah dan visual baru. Lulus.
10. **Jangan brief video berikutnya sebelum membaca angka** (tunggu 3–4 hari,
    baca CTR = kemasan dan rata-rata durasi tonton = isi; CTR rendah tapi
    yang klik betah = perbaiki kemasan, CTR bagus tapi pergi di 40 detik
    pertama = intro tidak membayar janji thumbnail). Kita: cek jam pertama
    dan audit pra-produksi sudah jalan, tapi itu lebih dini dari sarannya dan
    sampelnya kecil (Danau Ranau 48,3% sampel awal) — rawan bereaksi
    berlebihan. **Diadopsi dua tahap:** cek jam pertama hanya untuk kesehatan
    (tayang benar, tidak cacat), keputusan perubahan dibaca sesudah 3–4 hari
    (video panjang: CTR + rata-rata durasi; Shorts: tetap menonton + APV),
    satu variabel diubah, dicatat di paket hook/log eksperimen.

**Catatan kejujuran audit:** klaim penonton pertama menentukan nasib video
masuk akal sebagai mekanisme uji sampel, tapi besar pengaruhnya tidak
terbukti dan ia mengakuinya sendiri. Anekdot murid yang macet karena Wi-Fi
hotel tidak stabil lemah sebab-akibatnya — koneksi upload buruk memperlambat
proses, bukan terbukti menahan distribusi. Inti yang kokoh dan sejalan
praktik kita: private dulu sampai HD siap, jangan beli views, jangan hapus
flop publik, jangan upload ulang, kemasan diputuskan sebelum publik, dan
angka dibaca sebelum mengubah apa pun. Yang tidak cocok untuk Hozin Wate:
memisahkan Shorts dari channel utama — di sini Shorts justru mesin utamanya.

## Audit Hendra Guci "Tiba-Tiba Penonton Hilang Tanpa Ada Pemberitahuan Dari YouTube" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=bB2scXSWpuE — ditranskrip tool sendiri
bahasa Indonesia, 1.123 kata, 12 paragraf. Kings minta diaudit untuk channel
Hozin Wate dan menyetujui menjalankan tool transkrip + push repo meski gagal
pemeriksaan risiko eksekusi. Isi videonya: penonton tiba-tiba hilang tanpa
pelanggaran/notifikasi disebut "pelanggaran kasat mata"/shadowban, penyebabnya
komentar spam ajakan subscribe (sub4sub, "gas subscribe", link channel/video)
dari orang lain di kolom komentar kita, dan solusinya mengaktifkan moderasi
standar di setelan default upload supaya komentar spam ditahan filter.

**Yang benar dan diadopsi:**

- **Moderasi komentar standar/dasar memang menahan spam dan promosi diri.**
  YouTube Help (pengaturan komentar): mode Basic menahan komentar yang mungkin
  spam, promosi diri, tidak jelas, atau berpotensi tidak pantas; komentar
  ditahan tidak tampil publik, tersimpan di Studio sampai 60 hari, dan hanya
  tayang kalau disetujui pemilik channel. Setelan ini sudah jadi bawaan semua
  channel sejak 2020, dan setelan default upload hanya berlaku untuk upload
  baru. Bukti layar Hendra (komentar "gas subscribe sukses berjamaah", "bantu
  subscribe", link, hujatan masuk antrean Ditahan) membuktikan filternya
  bekerja, bukan membuktikan channel-nya dihukum.
- **Sub4sub dan spam komentar memang dilarang.** Kebijakan spam/engagement
  palsu YouTube: skema sub-for-sub, komentar berulang/templated untuk menarik
  trafik ke channel sendiri, dan engagement hasil paksaan/imbalan adalah
  pelanggaran; sanksinya bisa sampai monetisasi ditangguhkan/channel
  diterminasi. Kita tidak pernah melakukannya dan tidak akan.
- **Antrean komentar ditahan layak dicek berkala** sebagai bagian cek mandiri
  Studio/audit pra-produksi: jangan setujui komentar sub4sub/spam/link promosi,
  sembunyikan akun yang berulang, dan balas komentar asli sesuai konteks
  (aturan Kings 28 Des 2026).

**Yang dilebih-lebihkan / tidak terbukti:**

- **"Shadowban karena komentar spam orang lain" tidak punya dasar resmi.**
  YouTube tidak memakai istilah shadowban dan tidak ada sumber resmi yang
  menyatakan rekomendasi channel dihentikan sepihak hanya karena orang lain
  meninggalkan komentar spam yang bahkan sudah ditahan filter. Video sepi
  mendadak jauh lebih sering dijelaskan kemasan dan retensi sampel awal —
  persis pola kita: Danau Nyos tetap menonton 56,4% naik 1,2 ribu, Point Nemo
  33,3% dengan frame titik kecil mandek. Jangan mendiagnosis "shadowban"
  sebelum membaca tetap menonton/CTR dan memeriksa kesehatan channel.
- **Mengajak subscribe tidak dilarang, di mana pun.** Kebijakan resmi justru
  eksplisit: kreator boleh mengajak penonton like, komentar, dan subscribe.
  Yang dilarang adalah tukar-menukar (sub4sub), imbalan/paksaan, dan spam
  komentar berulang di video orang. Klaim Hendra bahwa ajakan subscribe di
  kolom komentar otomatis salah terlalu luas; komentar tersemat kita yang
  berisi pertanyaan pilihan + ajakan subscribe yang menyatu cerita tetap sah.
- **Link di komentar tidak dilarang mutlak.** Yang ditahan/dilarang adalah link
  spam promosi diri berulang dan yang menyesatkan. Link pemilik channel
  (misalnya Saweria di deskripsi) dan komentar tersemat kita bukan pelanggaran.

**Penerapan untuk Hozin Wate:**

1. Pada cek Studio berikutnya (baca saja), verifikasi setelan default upload:
   komentar aktif + moderasi standar/dasar menyala. Kalau mati, laporkan ke
   Kings sebelum mengubah apa pun; penanda AI tetap tidak disentuh.
2. Antrean Ditahan masuk daftar cek mandiri bersama notifikasi Studio:
   komentar spam/sub4sub tidak disetujui, akun spam berulang disembunyikan,
   komentar asli dibalas sesuai konteks, haters ditangani tegas berkelas.
3. Kita sendiri tidak pernah sub4sub, tidak spam komentar di channel lain,
   tidak beli engagement — sejalan audit Panji dan Arnas St.
4. Kalau views tiba-tiba sepi, urutan diagnosisnya: kesehatan channel dan
   teguran di Studio dulu, lalu tetap menonton/CTR/retensi dan kemasan frame
   pertama, baru dugaan lain. "Shadowban" bukan penjelasan bawaan.

Catatan kejujuran audit: tutorial pengaturannya berguna dan datanya nyata
(antrean komentar ditahan), tapi lompatan sebab-akibatnya — komentar spam
orang lain menghentikan rekomendasi tanpa pemberitahuan — tidak dibuktikan di
videonya dan tidak didukung kebijakan resmi. Ambil filternya, buang mitosnya.

## Audit Andree Tani "Bagiku HARAM HUKUMNYA Membuat Konten Youtube Yang Seperti Ini !!" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=kWWC9kTzmLQ — ditranskrip tool sendiri
bahasa Indonesia, 2.100 kata, 20 paragraf. Tiga tipe konten yang ia haramkan
untuk dirinya: (1) konten gado-gado (channel campur semua topik), (2) faceless
AI, (3) reupload konten kreator lain. Judul "HARAM" adalah gaya hook pribadinya,
bukan istilah kebijakan YouTube. Dinilai satu-satu terhadap praktik Hozin Wate:

**1. Gado-gado — arahnya benar, ini risiko nyata kita, tapi obatnya bukan hapus semua.**

- Benar: niche terlalu luas (pertanian/kesehatan/olahraga umum) sulit dibaca
  penonton dan rekomendasi; turunkan ke sub-niche spesifik. Sarannya yang kokoh:
  kalau sudah terlanjur campur, lihat video paling populer, format yang terbukti
  itu yang diteruskan, jangan lompat topik tiap upload.
- Hozin Wate memang punya riwayat campur: live bakso/gaming, Shorts kotak oranye,
  lalu Geography. Mitigasi yang sudah jalan: satu janji channel "Tempat Paling
  Aneh di Bumi", Geography format utama, kata kunci geografi di depan dan gaming
  tipis di belakang, tipe lain diuji satu video dan dibandingkan tetap
  menontonnya dengan patokan 60% sebelum diteruskan. Uji tipe (Horor, bloques,
  Paperwork, Kampung Kompas) harus tetap di bawah janji yang sama atau berhenti
  di satu video uji — kalau semuanya diteruskan sekaligus, grid terbaca gado-gado.
- Yang tidak diadopsi: menghapus/menyembunyikan semua video lama seperti dia.
  Itu bertabrakan dengan audit Arnas St (jam tonton publik hilang dari hitungan
  monetisasi) dan data kita (live bakso penyumbang trafik dan jam tonton nyata).
  Video lama hanya di-private bila benar-benar mengaburkan topik dan atas
  persetujuan Kings, bukan bersih-bersih massal.

**2. Faceless AI — paling kena ke kita, tapi klaim mutlaknya tidak didukung kebijakan resmi.**

- Kita memang faceless dan dibantu AI (narasi Gadis, visual kode/satelit), jadi
  bagian ini wajib dibaca serius. Yang benar: konten AI templat massal tanpa
  nilai tambah ditolak/demonetisasi. Kebijakan resmi monetisasi YouTube
  (support.google.com/youtube/answer/1311392): konten tidak boleh
  mass-produced, generic, repetitive, atau manipulative; yang dilarang adalah
  generik/berulang, tidak memuaskan/tertukar-tukar, dan persona AI topik
  sensitif. YouTube menyatakan kreator yang memakai AI tetap layak monetisasi.
- Yang dilebih-lebihkan: tidak ada aturan "100% AI pasti ditolak", tidak ada
  persentase AI, dan faceless sendiri tidak dilarang — ia sendiri mengakui
  faceless orisinal (walking tour, vlog tanpa wajah) boleh dan ramai. Contoh
  yang resmi diizinkan justru mirip kita: AI untuk memvisualkan narasi unik
  buatan sendiri, AI membantu naskah/visual latar untuk narasi yang diteliti
  dengan baik. Klaim "2026 YouTube bersih-bersih faceless AI" tidak ia buktikan.
- Risiko kita yang sebenarnya bukan faceless-nya, tapi kesan templat: zoom
  satelit + suara yang sama + countdown berulang bisa terbaca produksi massal
  bila judul/hook/frame pertama bisa ditukar-tukar antarvideo. Penawarnya yang
  sudah dan harus terus jalan: riset dan verifikasi fakta sendiri, storytelling
  dan gerbang mutu ganda, rangka hook digilir anti-templat, visual dibedakan
  nyata antarvideo (kamera bergerak/berputar 3D, intro, subjek besar — koreksi
  Kings 28 Des 2026), kualitas di atas kuantitas di channel utama, dan jejak
  produksi disimpan untuk peninjauan. Penanda AI tetap diurus Kings sendiri.
- Tidak diadopsi: pindah tampil wajah. Brand Kings memang faceless; jawabannya
  menaikkan orisinalitas, bukan mengubah identitas channel.

**3. Reupload — benar dan paling keras, kita sudah lulus.**

- Pengalamannya nyata: download video pertanian kreator lain, tambah narasi/
  subtitle/musik/efek, awalnya jalan lalu kena dua strike, vakum 6 bulan, kena
  dua strike lagi. Itu persis pola reused content: materi orang lain tanpa
  komentar orisinal signifikan, modifikasi substantif, atau nilai edukasi/
  hiburan tambahan. Kebijakan ini berlaku se-channel dan tetap berlaku meski
  ada izin pemilik aslinya; terpisah dari strike hak cipta.
- Yang dikarang: angka "harus 40% unsur tambahan" tidak ada di kebijakan resmi.
  Tidak ada ambang persentase; ukurannya perbedaan bermakna yang terlihat
  penonton. Menambah narasi sendiri di atas 100% footage orang tetap berisiko.
- Kita: tidak ada reupload di channel utama, clipper podcast ditolak untuk
  Hozin Wate (audit Johansa/Panji), transkrip video viral hanya diambil
  rangkanya bukan kalimatnya, citra satelit Esri dengan atribusi di deskripsi,
  aset berlisensi jelas dengan kredit wajibnya dipatuhi. Aturan ini tidak berubah.

Kesimpulan untuk Hozin Wate: ambil disiplinnya (satu janji spesifik, ikuti
format terbukti, jangan reupload), tolak kemutlakannya (faceless AI tidak
otomatis haram; yang dihukum templat massal tanpa orisinalitas). Tiga uji
sebelum produksi berikutnya: grid channel terbaca satu janji? video ini bisa
ditukar judulnya dengan video kemarin tanpa terasa beda? ada materi orang lain
yang jadi tulang punggungnya? Satu saja ya = perbaiki dulu.

## Audit klip Raditya Dika "Rahasia Algoritma YouTube 2026" (28 Des 2026)

Shorts 46 detik https://www.youtube.com/shorts/3i5NdKSvS_4, klip podcast
(Malaka Podcast) diunggah channel klip Clippiwwww, ±1.430 penayangan saat
dicek. Ditranskrip pakai tool sendiri: 119 kata, bahasa Indonesia. Isinya
satu pegangan Raditya Dika dari dulu: konten yang baik itu soal data, dan
datanya cuma dua — (1) **CTR tinggi**: thumbnail dan judul terlihat lalu
diklik orang; (2) **audience satisfaction tinggi**, diukur dari **retensi**:
berapa persen video ditonton sampai habis (ada yang menyebut 30–40%, podcast
biasanya lebih rendah). Dua data itu yang selalu dia pakai.

**Yang benar dan sudah kita jalankan:**

- Kerangkanya sehat dan bukan rahasia baru: kemasan membuat orang masuk
  (judul + thumbnail), isi membuat orang bertahan (retensi/kepuasan). Itu
  persis standar Kings semua hook daging semua + storytelling + gerbang mutu
  ganda sebelum render, dan pelajaran Danny Why/Arnas St: kemasan diputuskan
  sebelum produksi, angka dibaca sesudah tayang.
- Kesederhanaannya yang berharga: dua angka pegangan, bukan puluhan metrik.
  Sejalan permintaan Kings agar Dosis tidak overload dan ngawur — tiap video
  dinilai dari dua angka intinya dulu, metrik lain hanya pendukung.

**Nuansa yang wajib dibedakan untuk Hozin Wate:**

- **CTR adalah metrik video panjang/pencarian, bukan Shorts feed.** Di feed
  Shorts penonton tidak mengklik thumbnail; padanannya adalah **tetap
  menonton** (tidak skip di detik pertama) dan frame pertama lulus tes mute.
  Judul/thumbnail Shorts tetap hook untuk pencarian dan halaman channel, tapi
  jangan menilai Shorts dari CTR. Sebaliknya video panjang kita (7 Tempat,
  10 Raksasa) wajib dibaca CTR + rata-rata durasi tontonnya, seperti aturan
  audit Arnas St.
- **Angka retensi 30–40% itu konteks video panjang/podcast**, bukan Shorts.
  Standar Kings tidak turun: Shorts tetap menonton minimal 60%, APV minimal
  85% durasi. Untuk video panjang, retensi rata-rata 30–40% adalah kisaran
  wajar pembanding, bukan target rendah yang dikejar.
- Judul klipnya sendiri contoh kemasan yang tidak kita tiru: "Rahasia
  Algoritma 2026" padahal isinya prinsip lama yang dia pakai dari dulu. Hook
  Kings tetap jujur sesuai isi.
- Klip ini sendiri adalah potongan podcast orang lain di channel klip —
  pola reused content/clipper yang sudah ditolak untuk channel utama (audit
  Johansa/Panji/Andree Tani). Yang diambil isinya, bukan format klipnya.

**Aturan turunan — dasbor dua angka tiap video:**

1. Shorts: tetap menonton (%) + APV/retensi. Video panjang: CTR (%) +
   rata-rata durasi tonton/retensi (%).
2. Dua angka itu dicatat di paket hook/log eksperimen tiap video sesudah cek
   jam pertama dan cek 3–4 hari, lalu dibandingkan antarvideo seformat di
   audit pra-produksi berikutnya. Kemasan lemah (CTR/tetap menonton rendah,
   retensi bagus) = perbaiki judul/thumbnail/frame pertama; isi lemah
   (kemasan bagus, retensi rendah) = perbaiki storytelling dan kepadatan.
3. Jangan menambah metrik pegangan baru tanpa alasan data; dua angka ini
   cukup untuk memutuskan perbaikan berikutnya, satu variabel sekali ubah.

## Audit Hendra Guci "YouTube Tidak Rekomendasikan Video Kamu? Lakukan Cara Ini" (28 Des 2026)

Video https://www.youtube.com/watch?v=Q4pEjY15ArY, ditranskrip pakai tool
sendiri: 1.560 kata, 16 paragraf, bahasa Indonesia. Ini video Hendra Guci
kedua yang diaudit malam ini; yang pertama soal penonton hilang/shadowban.
Tiga cara yang dia ajarkan supaya video "lebih cepat ditemukan rekomendasi":
(1) salin judul video channel besar setema (contohnya Devina Hermawan,
4,32 juta subscriber) supaya video kita ikut terseret di bawahnya di
pencarian; (2) salin kata kunci channel besar itu lewat situs metadata
pihak ketiga (met tio io), lalu tempel ke kata kunci channel kita di
Studio; (3) tanya fitur "Minta Studio" di YouTube Studio kenapa video
sepi — jawaban yang dia tunjukkan menunjuk CTR channel-nya rata-rata 6,8,
video terbaiknya CTR 8, dan thumbnail/judul kurang memicu penasaran
sebagai penyebab sepi. Pembukanya: kalau konsisten upload tapi sepi,
berhenti upload dulu; durasi secukupnya saja, video pendek ditonton habis
lebih baik daripada panjang ditonton 1–2 menit. Penutupnya: terapkan lalu
lihat perkembangan retensi 10 hari ke depan. Dia juga membela judul/
thumbnail yang terasa clickbait sebagai "trik daya tarik" selama temanya
sesuai isi, contohnya judul "cara cepat 1–2 menit tembus 4.000 jam
tayang".

**Yang benar dan sudah kita jalankan:**

- **Durasi padat secukupnya.** Video yang ditonton sampai habis mengalahkan
  video panjang yang ditinggal di awal — persis standar Kings daging sejak
  detik pertama, Shorts 25–40 detik, video panjang kita 5–6 menit padat
  (7 Tempat 5:36, 10 Raksasa 5:53), bukan dipanjangkan demi durasi.
  Nuansanya: yang dijaga bukan pendeknya, tapi kepadatan dan APV/retensi;
  menit tonton mutlak tetap berarti untuk jam tayang video panjang, jadi
  jangan memotong daging hanya demi terlihat pendek.
- **CTR dan thumbnail penentu pintu masuk video panjang.** Sejalan dasbor
  dua angka audit Raditya Dika dan audit Arnas St: kemasan (judul +
  thumbnail) membuat orang masuk, isi membuat bertahan. Angka CTR 6,8/8
  itu data channel Hendra sendiri, bukan patokan Hozin Wate; CTR kita
  dibaca dari Studio kita dan dibandingkan antarvideo panjang kita.
- **Uji perubahan dalam jendela hari, bukan panik jam pertama.**
  "Lihat 10 hari ke depan" sejalan aturan Arnas St: cek jam pertama hanya
  kesehatan tayang, keputusan sesudah 3–4 hari, tren dibaca sampai ±10
  hari, satu variabel sekali ubah.

**Yang ditolak untuk Hozin Wate:**

- **Menyalin judul channel besar apa adanya.** Judul yang sama persis
  membuat kita bersaing langsung dengan channel 4 juta subscriber di
  pencarian yang sama — penonton mengklik yang besar duluan — dan itu
  pola templat tukar-topik yang dihukum inauthentic content serta
  mengaburkan grid channel (audit Romayroh/Andree Tani). Yang boleh
  diambil: riset permintaan pencarian dan pola struktur judul yang
  terbukti dicari orang, lalu tulis judul hook sendiri yang jujur sesuai
  isi, seperti prosedur struktur viral Isaac. Lagipula mesin utama kita
  Feed Shorts, bukan pencarian; di feed yang menentukan frame pertama
  dan tetap menonton, bukan kesamaan judul.
- **Menyalin kata kunci channel orang lewat situs metadata.** Kata kunci
  channel adalah sinyal pendukung kecil untuk memahami topik channel;
  judul, thumbnail, deskripsi, dan perilaku penonton jauh lebih
  menentukan (bagian 2 skill ini). Kata kunci kita sudah dirapikan
  28 Des 2026 (fakta geografi di depan, gaming tipis di belakang);
  menempel kata kunci channel masak/geografi besar tidak memindahkan
  rekomendasinya ke kita, malah bisa mengaburkan topik channel sendiri.
  Tidak ada alasan menempel tautan channel ke situs metadata pihak
  ketiga untuk itu.
- **Berhenti upload supaya algoritma "reset".** Tidak ada bukti berhenti
  upload membuka rekomendasi. Yang bekerja: audit menyeluruh
  pra-produksi, perbaiki kemasan dan storytelling, ulangi format terbukti
  dengan sudut baru (Danny Why, Make Money Matt). Jeda hanya untuk
  memperbaiki mutu, bukan menunggu reset.
- **Membela clickbait berlebihan.** Hook penasaran yang dibayar lunas di
  isi itu wajib; janji judul yang tidak ditepati ("1–2 menit tembus
  4.000 jam") adalah metadata menyesatkan yang berisiko kebijakan spam
  (bagian 8) dan merusak retensi karena penonton merasa ditipu. Standar
  Kings tetap: hook kuat, jujur sesuai isi.

**Soal fitur "Minta Studio":** boleh dipakai sebagai bahan cek mandiri
tambahan yang baca saja — tanya kenapa video terakhir sepi, lalu cocokkan
jawabannya dengan angka Analytics asli (CTR, retensi, tetap menonton).
Jawaban AI Studio itu ringkasan generik dari data channel, bukan vonis
algoritma dan bukan pengganti audit pra-produksi kita; label "Meta AI"
yang dia sebut juga keliru, itu fitur AI YouTube Studio sendiri. Angka
yang dipakai mengambil keputusan tetap angka Studio, bukan parafrase AI.

**Kesimpulan:** ambil disiplin durasi padat, CTR/thumbnail, dan jendela
uji 10 hari; tolak salin judul, salin kata kunci, berhenti upload demi
reset, dan clickbait tak ditepati. Tidak ada perubahan pengaturan channel
dari audit ini.

## Audit Saiful Hidayat4k "10 Aturan YouTube yang Tidak Boleh Kamu Langgar di Era Sekarang" (28 Des 2026)

Video https://www.youtube.com/watch?v=x-24eo6V93M, ditranskrip pakai tool
sendiri: 3.118 kata, 31 paragraf, bahasa Indonesia. Klaim pembukanya:
channel dimulai dari nol April 2026, dimonetisasi dalam 28 hari, sekarang
45.000 subscriber dari 60 video; penutupnya mengajak bergabung ke komunitas
berbayar/kelasnya (Global Kreator). Angka itu klaim sendiri yang tidak
terverifikasi dari transkrip, jadi yang diaudit adalah 10 aturannya, bukan
janjinya. Kings meminta audit ini khusus untuk menentukan apa saja yang bisa
dijadikan referensi Hozin Wate dan dijadikan skill — sejalan koreksinya
malam ini bahwa judul/pola channel besar itu dijadikan referensi, bukan
disalin persis (audit Hendra Guci kedua).

Sepuluh aturannya: (1) jangan ganti-ganti niche/banting setir; (2) jangan
campur Shorts dan video panjang, pilih satu sampai channel besar;
(3) ATM — amati, tiru, modifikasi channel referensi yang sudah terbukti;
(4) upload di jam yang konsisten; (5) pakai AI sebagai sistem/skill untuk
riset, metadata, dan thumbnail supaya produksi sistematis; (6) jangan
sebar tautan video baru ke WhatsApp/Instagram/keluarga; (7) manfaatkan
momentum video yang naik, video berikutnya mirip konsep yang viral;
(8) jangan pertahankan format yang gagal, ganti hook/judul/thumbnail/alur;
(9) rutin cek dan analisis kompetitor, kumpulkan channel referensi;
(10) jangan berhenti terlalu cepat — tetapi kalau ±20 video kualitas
maksimal tetap tidak berkembang, buat channel baru konsep serupa karena ada
faktor keberuntungan akun.

**Yang dijadikan referensi dan sudah/siap kita jalankan:**

- **Satu niche, satu janji (aturan 1).** Sudah jadi arah Hozin Wate:
  Geography/tempat aneh sebagai janji utama, tipe lain diuji satu video
  melawan patokan tetap menonton 60%, bukan banting setir tiap ada tren.
  Subscriber yang datang karena tempat aneh tidak boleh disambut topik acak.
- **ATM sebagai referensi, bukan kloning (aturan 3 + 9).** Ini inti yang
  diambil: kumpulkan 2–4 channel referensi setema, amati pola yang terbukti
  dicari/diklik orang — struktur judul, komposisi thumbnail/frame pertama,
  hook, alur storytelling, gaya visual — lalu buat versi sendiri dengan
  topik, riset fakta, naskah, dan visual kita. Prosedurnya sama dengan
  trik struktur Isaac dan audit pra-produksi kita: simpan rangka, buang
  isi, jangan menyalin kalimat/judul/thumbnail persis, uji grid
  anti-templat sebelum render. Contoh ATM di video ini (thumbnail hutan
  Amazon ditiru nyaris sama persis, gestur dan drone sama) justru contoh
  yang tidak kita tiru mentah-mentah: kemiripan sedekat itu berisiko
  inauthentic/reused dan membuat grid kita terbaca kloning channel orang
  (audit Romayroh/Andree Tani). Referensi boleh dekat di pola, hasil akhir
  wajib terasa milik Hozin Wate.
- **AI sebagai sistem skill (aturan 5).** Persis yang sudah dibangun:
  skill per tipe konten, paket hook (judul/deskripsi/tag/thumbnail/komentar
  tersemat), gerbang mutu ganda storytelling + berhenti scroll, repo
  museai-skills. Bedanya, sistem kita tidak berhenti di metadata cepat:
  fakta diverifikasi, hook jujur dibayar lunas, penanda AI diurus Kings,
  upload pertama private. Kecepatan produksi tidak boleh mengorbankan
  kualitas channel utama.
- **Jangan sebar tautan ke lingkaran penasaran (aturan 6).** Sejalan audit
  Arnas St: jangan kirim video baru ke teman/grup/keluarga 24 jam pertama.
  Klik penasaran yang keluar dalam hitungan detik mengotori sinyal
  retensi awal dan tidak mewakili penonton niche. Bagikan hanya ke
  penonton yang memang berminat topiknya, sesudah jendela awal, dan jangan
  pernah membeli penayangan/subscriber.
- **Manfaatkan momentum tanpa mengkloning diri (aturan 7).** Kalau satu
  video naik (Danau Nyos 56,4% tetap menonton, ±1,2 ribu penayangan jam
  awal), video berikutnya menyambung janji dan taruhan yang sama dengan
  topik/sudut baru, bukan lompat topik jauh dan bukan salinan templat
  video yang naik. Momentum dibaca dari dasbor dua angka, bukan dari satu
  lonjakan sesaat.
- **Format gagal diganti berdasarkan data (aturan 8).** Point Nemo
  (33,3%) gagal di kemasan, bukan alasan mempertahankan frame pertama
  titik kecil. Yang diubah satu variabel sekali jalan sesudah jendela
  data cukup (Arnas St), bukan semua hook/judul/thumbnail/alur sekaligus
  karena panik — kalau semua berubah, kita tidak tahu mana yang bekerja.
- **Jadwal konsisten sebagai kebiasaan, bukan mantra (aturan 4).** Slot
  publik yang teratur (mis. Shorts terjadwal 12.15 dan 19.30 WIB) bagus
  untuk ritme produksi dan penonton setia, tetapi data jam penonton
  online kita masih "tidak cukup", jadi jamnya tetap diperlakukan sebagai
  variabel uji yang dicatat, bukan jam sakti algoritma.
- **Jangan berhenti terlalu cepat (aturan 10, separuh pertama).** Sejalan
  Make Money Matt dan Danny Why: fase tak terlihat dilewati dengan volume
  eksperimen bermutu dan tangga penayangan, diukur dari mutu
  (tetap menonton/CTR/retensi), bukan vonis dari 5–10 video pertama.

**Yang ditolak atau dibatasi untuk Hozin Wate:**

- **Larangan mutlak campur Shorts + video panjang (aturan 2).** Perilaku
  penonton Shorts dan panjang memang beda, dan subscriber Shorts tidak
  otomatis menonton video panjang — itu peringatan yang diambil. Tetapi
  di Hozin Wate arahnya disengaja dan sudah diputuskan (audit Arnas St):
  Shorts Geography mesin utama dan jalur monetisasi tercepat, video
  panjang uji corong jam tonton. Video panjang dinilai dengan CTR +
  retensi audiensnya sendiri, konversi subscriber Shorts ke panjang
  diukur, dan tidak ada janji video panjang langsung meledak dari fondasi
  Shorts. Memisahkan channel sekarang justru memecah 700-an subscriber
  dan riwayat monetisasi yang sedang dibangun.
- **Ganti channel karena faktor keberuntungan akun (aturan 10, separuh
  kedua).** Tidak ada bukti akun baru lebih "beruntung"; yang terlihat
  beda biasanya topik, kemasan, dan timing. Hozin Wate sudah punya
  subscriber, jam tonton, trafik live, dan video yang tembus tangga
  pertama — membuangnya demi undian akun baru mengulang dari nol tanpa
  dasar. Channel baru hanya dipertimbangkan kalau ada masalah kesehatan/
  kebijakan nyata, bukan karena views sepi.
- **Klaim hasil cepat sebagai patokan.** Monetisasi 28 hari dan 45 ribu
  subscriber adalah klaim kreator yang ujungnya promosi komunitasnya;
  tidak dijadikan target atau janji untuk Hozin Wate. Patokan kita tetap
  kelayakan resmi, tetap menonton minimal 60%, dan dasbor dua angka.

**Aturan turunan — bank referensi Hozin Wate:**

1. Di audit pra-produksi, catat 2–4 referensi setema yang relevan: pola
   judul, frame pertama/thumbnail, hook, dan struktur yang terbukti,
   beserta sumbernya. Referensi dari video/channel yang Kings kirim masuk
   bank ini sesudah diaudit.
2. Dari tiap referensi hanya diambil polanya; topik, fakta, naskah,
   visual, dan judul akhir wajib hasil riset dan tulisan sendiri, lalu
   lulus uji anti-templat dan gerbang mutu ganda sebelum render.
3. Sesudah tayang, hasil video dibandingkan dengan referensinya lewat
   dasbor dua angka; yang menang diulang polanya dengan sudut baru, yang
   datar diganti satu variabelnya. Referensi tidak pernah jadi alasan
   menyalin judul, kata kunci, atau thumbnail channel besar apa adanya.

### Alat cek metadata: MW Metadata (mattw.io), diberi Kings 28 Des 2026

Kings memberi alat https://mattw.io/youtube-metadata/ untuk mengecek
channel atau video: "nih lu bisa pake tools ini untuk cek cek ch nya
atau video nya". Alat ini (MW Metadata) mengambil detail metadata satu
video beserta pengunggahnya, satu playlist beserta pembuatnya, atau satu
channel, dari tautan/ID video, Shorts, playlist, channel ID, username,
handle @, atau custom URL. Hasilnya bisa diekspor sebagai zip berisi
about.txt, video.json / playlist.json / channel.json, filmot.json bila
ada arsipnya, dan thumbnail; ada juga reverse image search thumbnail.

Cara pakainya di Hozin Wate — alat cek metadata dan bank referensi:

1. **Cek channel/video sendiri**: verifikasi metadata publik Hozin Wate
   dan video kita (judul, deskripsi, tag/kata kunci yang terbaca,
   thumbnail, tanggal, kategori) sesudah upload/publik, sebagai cek
   mandiri tambahan di audit pra-produksi dan cek jam pertama. Angka
   retensi/CTR tetap hanya dari Studio Analytics, alat ini tidak
   menggantikannya.
2. **Bank referensi**: saat mengaudit video/channel referensi yang
   Kings kirim atau dari riset tren, ambil metadatanya lewat alat ini
   dan catat polanya (pola judul, kata kunci/tag yang dipakai,
   thumbnail, struktur deskripsi) ke bank referensi Hozin Wate di atas.
   Yang diambil hanya polanya untuk ATM (amati, tiru, modifikasi);
   judul, kata kunci, dan thumbnail channel besar tidak pernah disalin
   apa adanya (pelajaran audit Hendra Guci kedua).
3. **Batas aman**: alat pihak ketiga ini hanya diberi tautan/ID publik
   video atau channel. Jangan pernah memasukkan kredensial, cookie,
   token, atau tautan private/unlisted yang belum boleh tersebar, dan
   jangan login lewat alat ini. Hasil metadata pihak ketiga adalah
   bahan cek, bukan fakta resmi; bila berbeda dengan Studio, angka dan
   status Studio yang berlaku.

## Audit Saiful Hidayat4k "Claude Opus 5.5 Bikin Channel YouTube Saya Monet dalam 9 Hari" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=EhB-LoJ340o, ditranskrip tool sendiri
(1.615 kata, 16 paragraf). Kings minta audit untuk Hozin Wate. Ini video
kedua Saiful yang diaudit malam yang sama (yang pertama 10 Aturan, di atas).

Klaimnya: channel referensi "Dep Theory" dibangun April 2026, 12 juta
penayangan, video dibuat full AI (narasi, editing, voice over); timnya
meniru cara itu, belum 2 minggu video panjang tembus ratusan ribu views dan
channelnya monet, "enggak ada 1 bulan". Resepnya: langganan Claude (disebut
"Opus 5.5"), minta tabel 10 niche target luar negeri minimal $5.000/bulan
RPM tinggi minim pesaing (logistik/pelayaran, energi/tambang, infrastruktur
kota), breakdown nama/konsep/12 video pertama, narasi 15 menit, voice over
ElevenLabs berbayar, SRT dari CapCut dilampirkan supaya visual sinkron per
detik, skill animasi buatannya (70% footage asli + 30% animasi), render
2–3 jam untuk video 18 menit, thumbnail meniru channel referensi. Ujungnya
promosi komunitas berbayar Global Creator.

Catatan verifikasi: nama channel timnya diblur, angka monet tidak bisa
dicek; judul bilang 9 hari, isi bilang belum 2 minggu / enggak ada 1 bulan
— tidak konsisten. Monet 9 hari menuntut 1.000 subscriber + 4.000 jam
tonton; video panjang ratusan ribu views memang bisa menyumbang jam besar,
tetapi tanpa nama channel klaimnya tidak terverifikasi. Angka $5.000/bulan
adalah isi prompt ke AI, bukan hasil. Nama model "Opus 5.5" juga tidak
terverifikasi dari videonya.

Yang benar dan SUDAH kita jalankan (sistem yang sama, versi kita):
- Produksi berbasis skill AI: museai-skills per tipe konten, paket hook,
  gerbang mutu ganda, audit pra-produksi — setara "skill animasi" dia,
  bedanya fakta kita diverifikasi dan kualitas channel utama dijaga.
- Kombinasi visual asli + animasi lebih aman dari full AI generik:
  Geography kita citra satelit Esri asli + overlay/terrain 3D, atribusi di
  deskripsi. Ini jawaban kita atas risiko inauthentic faceless AI.
- Visual sinkron narasi per detik: takarir satu baris + visual berubah
  1,5–3 detik sinkron narasi sudah aturan berhenti scroll kita.
- Video panjang sebagai jalur jam tonton: sedang diuji (7 Tempat,
  10 Raksasa Indonesia) dengan Shorts sebagai corong, dinilai CTR + retensi.
- Render batch tanpa ditunggui: render kita jalan di belakang, Kings
  menerima hasil jadi; tidak perlu komputer nyala semalaman di rumahnya.

Yang ditolak untuk Hozin Wate:
- Pivot niche ke logistik/energi/infrastruktur target luar negeri demi RPM:
  melanggar satu janji Geography/tempat aneh dan keputusan Kings tetap
  bahasa Indonesia, tanpa versi sulih suara; sulih suara otomatis YouTube
  dibiarkan jalan sendiri. RPM tinggi tanpa penonton yang nyambung janji
  channel bukan jalan kita (sejalan audit Panji/Johansa soal RPM AS).
- Footage asli hasil AI "nyariin di internet": hak pakainya tidak jelas,
  risiko reused content/klaim hak cipta. Kita hanya pakai citra berlisensi
  jelas (Esri + atribusi) dan aset buatan sendiri.
- Thumbnail meng-copy channel referensi: yang diambil pola ATM-nya saja
  (bank referensi), bukan salinan; thumbnail tetap tulisan dan komposisi
  sendiri, hook penasaran tapi tidak membingungkan (koreksi Kings 28 Des).
- ElevenLabs dan langganan berbayar lain: layanan berbayar wajib izin
  Kings; narasi Gadis gratis yang sudah dipilih tetap dipakai.
- Janji monet hitungan hari sebagai patokan: ambang kita tetap
  1.000 subscriber + 4.000 jam / 10 juta Shorts sebelum 1 Feb 2027,
  dikejar lewat tetap menonton minimal 60%, bukan ganti channel/niche.

Kesimpulan: mesin produksinya sama dengan yang sudah kita bangun; yang
tidak kita ambil adalah pivot niche luar negeri, footage comotan, thumbnail
kloning, dan janji cepat monetnya. Ambil sistemnya, tolak jalan pintasnya —
sama seperti dua audit Saiful/Hendra sebelumnya.

## Audit Setiap Hari Belajar "3 Tipe Channel Animasi AI: 2 Ditolak, 1 Gajian!" (28 Des 2026)

Sumber: https://www.youtube.com/watch?v=Lz4A32kap2c, ditranskrip tool
sendiri (1.333 kata, 14 paragraf). Kings minta audit untuk Hozin Wate.

Isi videonya: YouTube tidak melarang alat AI; yang dinilai peninjau
adalah hasil akhir dan nilai orisinalnya. Sejak 15 Juli 2025 aturan
konten berulang diperjelas jadi inauthentic content (konten tidak
autentik): sasarannya produksi massal berpola templat generik/otomatis
tanpa sentuhan kreatif manusia, dinilai dari pola keseluruhan channel,
dan berbeda dari reused content (klip/kompilasi/reaksi karya orang lain).
Tiga tipenya:

1. **Pabrik prompt massal** — satu templat prompt, hanya kata kunci yang
   diganti (hewan A/B/C, gerakan, musik, durasi nyaris identik). Bisa
   meledak di Shorts, tapi saat tinjauan monetisasi pola 10–20 video
   teratas terasa keluar dari satu mesin cetak: risiko stempel konten
   tidak autentik besar.
2. **Slideshow gambar diam + TTS polos** — gambar AI diam beberapa detik
   per gambar, transisi standar, naskah salin-tempel artikel dibacakan
   datar. Gambar baru bukan jaminan aman; slideshow/teks berjalan dengan
   variasi kreatif minim termasuk contoh yang sering gagal tinjauan, dan
   retensinya berat karena penonton mengenali ritme otomatis dalam
   3 detik pertama lalu menggeser.
3. **AI sebagai kru produksi/kuas digital, bukan sutradara** — yang aman:
   (a) naskah dan alur orisinal untuk masalah spesifik/dunia cerita
   sendiri, (b) identitas visual dan karakter konsisten, (c) editing dan
   kamera dikerjakan dengan niat (adegan berganti sesuai kalimat,
   penekanan visual pada angka penting, SFX pas, ritme enak), (d) bukti
   nyata/wawasan manusia (riset sumber resmi, tangkapan layar asli,
   pengalaman kreator). Tiap episode topik, struktur, dan nilainya beda.

Soal label AI menurut videonya: konten jelas tidak realistis (animasi,
unicorn fantasi, layar hijau melayang) dan bantuan produksi ringan
(kerangka, naskah, thumbnail, judul, infografis) tidak wajib diungkapkan;
yang wajib "ya" hanya konten realistis yang bisa mengecoh penonton
mengira kejadian nyata (wajah/suara orang asli dipalsukan, bencana
realistis yang tidak pernah terjadi), dan label itu sendiri tidak
otomatis mematikan monetisasi. Untuk Hozin Wate ini hanya bahan
pengetahuan: **penanda AI tetap diurus Kings sendiri, Dosis tidak
mengubahnya di video mana pun** (aturan Kings 28 Des 2026). Bagian
Dosis tetap memastikan isi tidak menyamar: tidak meniru orang nyata,
tidak menyajikan adegan realistis palsu sebagai asli.

Lima syarat filter sebelum episode berikutnya menurut videonya:
(1) uji keunikan episode — kalau dua video ditukar judul/thumbnail-nya
masih terasa sama persis, terlalu templat, rombak; (2) struktur cerita
ditulis sendiri: pembukaan tajam, konflik/pertanyaan jelas, bukti nyata,
kesimpulan orisinal; (3) karakter/gaya visual khas yang konsisten;
(4) editing hidup dan variasi audio, jeda kosong dipotong, penekanan
visual di poin penting, narasi enak didengar; (5) label AI dipasang tepat
(keputusan Kings, lihat di atas).

Posisi Hozin Wate: kita tipe 3, dan itu yang dijaga.
- Naskah orisinal riset sendiri, fakta diverifikasi, storytelling dan
  gerbang mutu ganda sebelum render; bukan salin artikel dibacakan.
- Identitas konsisten: suara Gadis, palet navy-neon, Geography satelit
  Esri asli + overlay/terrain 3D, pemeran terkunci Kampung Kompas.
- Editing niat: visual berubah 1,5–3 detik sinkron narasi, hook dan
  re-hook, payoff dibayar, takarir satu baris.
- Bukti nyata: citra satelit asli dan angka terverifikasi, atribusi di
  deskripsi (tidak di frame, koreksi Kings).

Risiko terdekat kita bukan tipe 2, melainkan tergelincir ke tipe 1 bila
produksi dipercepat: zoom satelit + suara sama + countdown berulang,
atau animasi tukar tokoh/gerakan saja. Penawarnya yang sudah berjalan
dan ditegaskan lagi dari audit ini: uji tukar judul/thumbnail masuk
cek anti-templat pra-render, hook dan rangka digilir, visual dibedakan
nyata (kamera orbit 3D, intro hook lalu salam singkat), isi yang sudah
tayang tidak didaur ulang — tipe dan aset boleh dipakai ulang, isinya
selalu baru. Kualitas channel utama di atas kuantitas.

Yang tidak diambil mentah-mentah:
- **Video panjang 8 menit ke atas demi jam tayang**: arahnya benar
  (video panjang jalur jam tonton, sejalan uji 7 Tempat dan 10 Raksasa
  Indonesia), tapi durasi tidak dipanjangkan dengan pengisi. Video
  panjang kita 5–6 menit daging semua ditonton habis mengalahkan
  8 menit ditinggal di awal; yang dikejar retensi/CTR, bukan angka
  durasi. Syarat naik 1 Feb 2027 (8.000 jam / 20 juta Shorts) yang
  disebut video ini sama dengan catatan kelayakan kita; ambang yang
  dikejar sebelum itu tetap 4.000 jam / 10 juta Shorts.
- **Angka/pola tinjauan persis** (10–20 video teratas) adalah gambaran
  video ini, bukan prosedur resmi yang diumumkan; dipakai sebagai
  daftar periksa kesiapan, bukan kepastian. Yang resmi dan sudah
  tercatat di daftar risiko: penilaian level channel, demonetisasi
  bisa tanpa strike.

Kesimpulan: audit ini menguatkan arah yang sudah dipilih Kings —
faceless AI tipe 3, bukan pabrik prompt dan bukan slideshow TTS.
Ambil lima syarat filternya (uji tukar judul/thumbnail jadi tambahan
cek anti-templat), tolak memanjangkan durasi demi angka.

## Audit YOUTUBER DESA "Upload Video Shorts 8 dan 5 Video Setiap Hari" (29 Des 2026)

Sumber: https://www.youtube.com/watch?v=zNTwYnVtyRg, ditranskrip tool
sendiri (1.132 kata, 12 paragraf). Kings minta audit untuk Hozin Wate.

Isi videonya: eksperimen dua channel Shorts remix milik istrinya.
Awalnya 12 video/hari per channel: sempat ramai melejit, lalu sepi
berulang; video bahkan tidak muncul di HP keluarga yang sudah subscribe
dan menyalakan lonceng. Jumlahnya lalu diturunkan jadi satu channel
5/hari dan satu channel 8/hari. Hasil yang ia laporkan:

- Channel 8/hari: dari 8 video sehari hanya 1–2 yang disebarluaskan
  sampai ribuan–puluhan ribu views (satu 53–58 ribu), sisanya ratusan.
  Yang melejit sering video lama yang sedang dicari, bukan video terbaru.
- Channel 5/hari: begitu turun dari 12 ke 5, ada video melejit
  1,2–1,6 juta views; tetapi hari-hari sesudahnya kebanyakan kelompok
  5 video itu tidak ada yang tembus ribuan. Jadi lonjakannya sesekali,
  bukan tiap hari.
- Kesimpulan dia: penonton ratusan yang setia itulah fondasi audiens;
  pertahankan konsistensi dan kualitas dulu, upload 10–12/hari baru
  masuk akal sesudah subscriber 1–2 juta dan penonton setia terbentuk.
- Dugaan dia berikutnya: jumlah upload harian jangan selalu sama
  (rencana eksperimen 4–6/hari bergantian) supaya tidak dikira bot/spam,
  meniru channel remix besar yang upload di atas 10/hari dengan jumlah
  berubah-ubah. Ia sendiri berulang kali bilang belum tahu apakah itu
  berpengaruh.

Catatan jujur: ini pengalaman dua channel remix bersubscriber ratusan
ribu, tanpa data tetap menonton/retensi, dan lonjakan sesudah menurunkan
jumlah bisa kebetulan — video lama yang ditemukan algoritma, bukan bukti
sebab-akibat. Angka melejitnya pun disebut tidak konsisten
(2 juta/1 juta, lalu 1,6 juta/1,2 juta). Yang bisa diambil polanya,
bukan angkanya.

Yang benar dan sudah kita jalankan:
- **Tidak semua upload disebarluaskan.** Algoritma memilih per video;
  subscribe + lonceng bukan jaminan muncul. Karena itu tiap video kita
  wajib lulus gerbang ganda (storytelling + berhenti scroll, minimum
  85/100) dan dinilai dari tetap menonton minimal 60%, bukan dari
  jumlah upload. Danau Nyos 56,4% adalah patokan yang harus dilewati.
- **Video lama bisa melejit belakangan.** Sejalan audit Make Money Matt
  dan Arnas St: jangan hapus/privatkan video flop yang sudah publik
  (jam tontonnya hilang dari hitungan monetisasi), jangan panik
  mengubah kemasan di 48 jam pertama; keputusan perubahan sesudah data
  cukup, satu variabel sekali jalan.
- **Fondasi penonton setia kecil dulu.** Di 701 subscriber, yang
  dibangun satu janji Geography/tempat aneh yang konsisten kualitasnya,
  bukan volume. Jadwal 2 Shorts/hari + video panjang uji corong yang
  sedang jalan sudah di sisi konsisten, bukan banjir.
- **Konsistensi sebagai kebiasaan dan variabel uji**, bukan jam/jumlah
  sakti: jam publik 18.50 yang dipilih Kings diuji dari angka
  tetap menonton/CTR, bukan dipercaya membabi buta.

Yang ditolak untuk Hozin Wate:
- **Banjir 5–12 Shorts/hari.** Di channel sekecil kita itu menggerus
  kualitas channel utama (aturan Kings), memaksa pola templat
  (zoom satelit + suara sama + rangka berulang) dan menaikkan risiko
  inauthentic content tipe pabrik prompt (audit Setiap Hari Belajar),
  padahal dari pengalamannya sendiri hanya 1–2 dari 8 yang disebar.
  Volume bukan pengganti hook dan storytelling.
- **Konten remix** sebagai mesin volume: bukan janji kita dan risiko
  reused content; isi kita riset dan tulisan sendiri, citra berlisensi
  jelas.
- **Mengacak jumlah upload supaya tidak dikira bot**: tidak ada bukti
  di videonya, ia sendiri bilang belum tahu. Kita tidak menjalankan
  takhayul algoritma; yang diubah hanya berdasarkan data Analytics.
- **Menunggu subscriber jutaan baru serius kualitas**: urutannya
  dibalik — kualitas dan tetap menonton dululah yang membawa subscriber.

Aturan naik volume bila nanti format terbukti: tambah hanya bertahap
(mis. 2 ke 3 Shorts/hari sebagai satu variabel uji) sesudah beberapa
video berurutan tetap menonton minimal 60% dan gerbang mutu tetap
lulus tanpa menurunkan standar; ukur median per video, tetap menonton,
dan subscriber per 1.000 penayangan — bukan total views harian yang
naik hanya karena jumlah video bertambah. Kalau median turun, kembali
ke jumlah sebelumnya.

Kesimpulan: ambil disiplin konsistensi, kesabaran video lama, dan
fondasi penonton setianya; tolak banjir upload, remix, dan acak jumlah
demi menghindari bot. Untuk Hozin Wate, 2 video daging semua mengalahkan
8 video templat.

## Audit Ethan "I Studied 260 Demonetised Niches" (29 Des 2026)

Sumber: https://www.youtube.com/watch?v=bXf_NR0CrLM, channel Ethan,
8:04, ditranskrip tool sendiri bahasa asli en-orig (1.294 kata,
13 paragraf). Kings minta dipahami dan dijadikan skill untuk
Hozin Wate.

Isi videonya: ia membaca 265 balasan publik tim dukungan YouTube
kepada 260 kreator yang didemonetisasi, 20 Nov–3 Des. Kata yang
paling sering muncul bukan reused content, melainkan:

- **Repetitive (138 balasan)**: video sendiri yang mirip satu sama
  lain. Contohnya channel penggemar Star Trek buatan tangan enam
  tahun tetap ditolak bandingnya dalam dua jam, karena yang dinilai
  bukan siapa yang membuat, melainkan apa yang didapat penonton di
  seluruh channel. Substansi tiap video harus berbeda nyata, bukan
  hanya gambar atau suaranya. Gambar tangan pun bisa templat kalau
  ceritanya sama tiap minggu.
- **Unsatisfying / off-putting (109)**: thumbnail menjanjikan sesuatu
  yang tidak dibayar videonya, atau video hanya ada untuk mengejutkan.
  Channel bisa sepenuhnya orisinal dan tetap kena label ini.
- Reused content hanya 14, mass-produced 8. Jadi nasihat umum soal
  klip orang lain adalah masalah kecil di sampel ini; masalah
  besarnya video sendiri yang terlihat seperti templat.
- Tidak satu pun dari 265 balasan menyebut video tertentu. Tinjauan
  menilai channel: topik utama, video terlaris, video terbaru, judul,
  thumbnail, halaman tentang. Berhenti mencari satu video yang salah.
- Format yang disebut YouTube sendiri berisiko apa pun cara
  membuatnya: cerita sama ganti nama, daftar fakta di atas gambar
  stok 3x sehari, kutipan di atas satu klip berulang, kompilasi tanpa
  tambahan, klip orang lain ditempel, suara membacakan artikel/post
  bukan tulisan sendiri, penyelamatan rekayasa yang sama berulang,
  bencana palsu ditampilkan sebagai nyata, trailer palsu, karakter AI
  memberi nasihat medis/keuangan/hukum. Kalau ide masuk daftar itu,
  ganti idenya; edit yang lebih baik tidak memperbaikinya.
- 15 kreator dipulihkan di dua minggu yang sama, sekitar 220 ditinjau
  ulang dan tetap ditolak. Dari 11 channel yang ia cek: tidak satu
  pun menampilkan wajah, 4 terbuka memakai AI, 10 dari 11 membahas
  subjek berbeda di tiap upload. Pola judul boleh sama, subjeknya
  yang berubah. Video ke-11 tentang sesuatu yang bukan video ke-10.
- Kesimpulan dia: niche bukan risikonya, cara membuatnya yang
  berisiko — bentuk naskah sama, janji sama, video sama judul baru.
  Niche penting untuk alasan lain: topik harus punya cukup cerita
  nyata supaya tidak perlu mengulang satu pun. Waktu yang dihemat
  alat dipakai untuk memilih topik sendiri, menulis/mengetatkan
  naskah, membaca komentar; produksi (gambar, suara, edit) boleh
  diserahkan ke alat, berpikirnya tidak.

Catatan jujur: sampelnya kreator yang bertanya di publik dan dijawab,
bukan semua channel yang dipotong; angka paten Google yang ia sebut
adalah tafsirnya, bukan prosedur resmi yang diumumkan. Ujung videonya
promosi alat riset niche BuildTubber miliknya — tidak dibeli, tidak
dipakai; riset topik kita alat sendiri (riset_topik_tren).

Yang benar dan sudah kita jalankan:
- **Substansi berbeda tiap video.** Isi yang sudah tayang tidak
  didaur ulang (aturan Kings), tipe dan aset boleh dipakai ulang,
  subjek selalu baru: Danau Nyos, Point Nemo, Danau Ranau, Diomede,
  Bir Tawil, 7 Tempat, 10 Raksasa — video berikutnya tentang sesuatu
  yang bukan video sebelumnya. Ini persis garis 10 dari 11 channel
  yang dipulihkan.
- **Janji thumbnail dibayar lunas.** Hook bikin penasaran boleh,
  membingungkan jangan (koreksi Kings soal "10 Raksasa Indonesia");
  payoff dibayar di gerbang storytelling + berhenti scroll. Itu
  penawar langsung label unsatisfying.
- **Bukan daftar format berisiko.** Kita bukan daftar fakta gambar
  stok, bukan membacakan artikel orang, bukan kompilasi tempel:
  riset sendiri, fakta terverifikasi, citra satelit Esri asli
  berlisensi jelas, terrain 3D, narasi tulisan sendiri.
- **Berpikir tidak diserahkan ke alat.** Topik dipilih dari audit
  menyeluruh + riset tren + bank referensi ATM, naskah storytelling
  satu kalimat cerita, gerbang ganda minimum 85/100 sebelum render.
- **Faceless dan AI bukan vonis.** Sejalan audit Setiap Hari Belajar
  tipe 3: yang dinilai hasil akhir dan nilai orisinalnya.

Yang ditolak / dijaga untuk Hozin Wate:
- **Jadwal 2x sehari pagi-sore (video panjang + Shorts) tidak boleh
  menggerus substansi.** Risiko terdekat kita persis kata terbanyak
  di data ini: repetitive. Zoom satelit + suara Gadis sama + rangka
  countdown berulang dengan subjek diganti saja adalah templat di
  mata peninjau. Penawarnya wajib jalan tiap putaran: hook dan rangka
  digilir, kamera/visual dibedakan nyata (orbit 3D, intro hook lalu
  salam), uji tukar judul/thumbnail, dan topik dipilih karena
  ceritanya beda, bukan karena slot kosong. Kalau gerbang mutu tidak
  lulus, slot dilewati — kualitas channel utama di atas kuantitas
  (aturan Kings), dan audit YOUTUBER DESA menunjukkan volume tidak
  menjamin sebaran.
- **Mencari satu video penyebab** bila nanti ada masalah monetisasi:
  yang diaudit seluruh channel (video terlaris, terbaru, judul,
  thumbnail, tentang), sesuai prosedur cek mandiri yang sudah ada.
- **Membeli alat riset niche berbayar** dari video promosi: layanan
  berbayar wajib izin Kings, dan alat riset sendiri sudah jalan.

Aturan baru dicatat dari audit ini — cek repetitive pra-render,
pasangan uji tukar judul/thumbnail: sebelum render, jawab tertulis
"satu hal yang hanya ada di video ini dan tidak ada di video
sebelumnya" (subjek, taruhan, atau payoff-nya). Kalau jawabannya
hanya nama tempat/angka yang diganti, rombak rangkanya dulu. Cek ini
masuk gerbang anti-templat di audit pra-produksi pipeline.

Kesimpulan: menguatkan arah Kings — faceless AI tipe 3 dengan
substansi baru tiap video. Ambil data repetitive/unsatisfying dan
garis subjek-berubahnya, tolak promosi alatnya, dan jaga jadwal
2x sehari supaya tidak berubah jadi templat.

## Playlist resmi "The YouTube Partner Program" (YouTube Creators, dipelajari 29 Des 2026 atas permintaan Kings)

Sumber: playlist resmi YouTube Creators
https://www.youtube.com/playlist?list=PLpjK416fmKwRfjCnBYUqUkZOXZzIHsZLu
— 8 video, semuanya ditranskrip pakai tool sendiri
(`~/workspace/tools/transkrip/transkrip.py`, hasil di
`~/workspace/tools/transkrip/hasil/`): "YouTube Partner Program: How
to Make Money on YouTube" (`om2WiDsHLso`), "Shorts in the YouTube
Partner Program" (`xMs4e9esYkg`), dua pengumuman jalur baru YPP +
bagi hasil Shorts 2023 (`ENv6DaJPQv0`, `coez1I0h5qw`), dua video
akses lebih awal (`IHSBiWUR0OE`, `PdzbDY_XzQA`), persyaratan kontrak
modular (`jf3nzOY-QO0`), dan konten khusus pelanggan
(`X64LHlfx4qg`). Ini sumber resmi, bukan klaim kreator — tapi
sebagian besar videonya pengumuman 2022–2023, jadi angka ambang di
dalamnya adalah ambang yang berlaku saat itu; sebelum dipakai untuk
keputusan, cocokkan dengan halaman Penghasilan Studio dan catatan
kenaikan syarat 1 Februari 2027 di bagian kelayakan monetisasi di
atas. Bila beda, Studio yang berlaku.

### Dua tingkat kelayakan (inti playlist)

1. **Akses lebih awal (fan funding + Shopping):** 500 subscriber +
   3 upload publik valid dalam 90 hari terakhir + 3.000 jam tonton
   publik valid video panjang dalam 12 bulan **atau** 3 juta
   penayangan Shorts publik valid dalam 90 hari. Yang terbuka:
   Super Thanks, Super Chat, Super Stickers, langganan channel
   (membership), YouTube Shopping, dan akses Dukungan Kreator.
   Belum termasuk bagi hasil iklan dan Premium.
2. **Program Partner penuh (bagi hasil iklan + Premium):** 1.000
   subscriber + 4.000 jam tonton publik valid dalam 12 bulan
   **atau** 10 juta penayangan Shorts publik valid dalam 90 hari.
   Naik dari tingkat awal ke penuh tidak perlu mengulang seluruh
   proses pendaftaran; begitu ambang penuh tercapai, modul iklan
   dan Premium bisa diaktifkan.

Syarat dasar di luar angka: mematuhi kebijakan monetisasi channel,
berada di negara tempat YPP tersedia, tidak ada teguran Pedoman
Komunitas aktif, verifikasi dua langkah akun Google menyala, akses
fitur lanjutan YouTube, dan siap membuat/menautkan akun AdSense.
Verifikasi identitas, 2SV, dan AdSense hanya Kings sendiri yang
mengerjakan; Dosis tidak menekan tombol daftar/terapkan monetisasi
tanpa perintah eksplisit Kings (aturan cek mandiri yang sudah ada).

### Proses daftar, peninjauan, dan banding

- Daftar lewat YouTube Studio → Penghasilan. Belum memenuhi syarat:
  progres kelayakan bisa dipantau di halaman yang sama dan ada opsi
  notifikasi email saat sudah memenuhi syarat.
- Peninjauan memakai kombinasi sistem otomatis dan peninjauan
  manual atas **seisi channel** (bukan satu video), keputusan lewat
  email, biasanya dalam waktu sekitar 1 bulan. Ini menguatkan
  kesimpulan audit Romayroh dan Setiap Hari Belajar: yang dinilai
  pola keseluruhan channel, jadi grid yang terlihat satu templat
  adalah risiko nyata saat peninjauan.
- Ditolak pertama kali: boleh banding dalam 21 hari, atau tetap
  upload konten asli lalu daftar ulang sesudah 30 hari. Penolakan
  berikutnya: daftar ulang sesudah 90 hari. Halaman Penghasilan
  menunjukkan kebijakan spesifik yang ditandai; perbaiki channel
  secara keseluruhan dulu sebelum daftar ulang, jangan daftar ulang
  dengan channel yang sama persis.
- Konten wajib orisinal dan autentik memberi nilai tambah. Konten
  orang lain yang diubah kreatif sampai penonton jelas bisa
  membedakannya dari aslinya boleh dimonetisasi; yang tidak
  dibedakan jelas adalah reused content. Sejalan pagar anti-templat
  dan uji tukar judul/thumbnail yang sudah jalan.

### Cara bagi hasil iklan Shorts bekerja (45%)

Empat langkah resmi: (1) pendapatan iklan yang tayang di antara
Shorts dalam feed Shorts ditampung per bulan; (2) Tampungan Dana
Kreator dihitung — Shorts tanpa musik, seluruh pendapatan
penayangannya masuk tampungan; Shorts dengan satu trek musik,
separuh masuk tampungan dan separuh untuk lisensi musik; dua trek,
sepertiga masuk tampungan; (3) tampungan tiap negara dialokasikan
ke kreator yang memonetisasi berdasarkan pangsa penayangan Shorts
yang memenuhi syarat; (4) kreator menerima **45%** dari alokasi
itu, sama saja memakai musik atau tidak. Artinya musik dari
koleksi Shorts tidak memotong bagian kreator secara langsung, tapi
mengecilkan tampungan bersama — dan Shorts khusus pelanggan justru
dilarang memakai musik pihak ketiga sama sekali (lihat bawah).
Penghasilan dan performa Shorts dibaca di Analytics → tab
Pendapatan dan kartu cara memperoleh penghasilan, per jenis konten
(Shorts, video, live).

### Kontrak modular YPP

Struktur persetujuan YPP itu modular: Persyaratan Dasar (wajib
semua partner, termasuk cara pembayaran), Modul Monetisasi Halaman
Tonton (iklan video panjang + Premium), Modul Monetisasi Shorts
(iklan feed Shorts + Premium), dan Adendum Produk Commerce (fan
funding: membership dan Supers). Kreator boleh menyetujui sebagian
modul, tapi rekomendasi resmi menyetujui semuanya agar potensi
penghasilan maksimal. Tenggat persetujuan di video itu (1 Februari
dan 10 Juli 2023) sudah lewat dan tidak berlaku lagi; yang tetap
relevan adalah struktur modularnya — saat nanti mendaftar/naik
tingkat, pastikan modul yang sesuai format channel (Shorts, halaman
tonton, commerce) ikut disetujui, dan baca tenggat modul baru apa
pun yang tampil di Studio (termasuk modul kenaikan syarat 2027)
sebelum tanggalnya lewat. Menyetujui kontrak adalah tindakan Kings
sendiri.

### Konten khusus pelanggan (membership)

- Video, Shorts, live stream, dan postingan Komunitas bisa
  ditetapkan khusus pelanggan per level langganan, termasuk konten
  lama, dan bisa dijadwalkan berubah dari khusus pelanggan menjadi
  publik (akses awal untuk pelanggan).
- Shorts khusus pelanggan tidak memicu notifikasi; promosikan lewat
  postingan khusus pelanggan yang menempelkan Shorts-nya. Live
  khusus pelanggan memicu notifikasi 30 menit sebelum jadwal dan
  saat mulai.
- **Shorts khusus pelanggan wajib konten asli sepenuhnya dan tidak
  boleh berisi musik pihak ketiga**, termasuk musik dari koleksi
  Shorts. Konten khusus pelanggan yang ringan (tanya jawab, di
  balik layar, cuplikan) adalah keuntungan favorit pelanggan
  menurut YouTube; promosikan juga ke audiens luas lewat postingan,
  kartu, playlist, dan bagian khusus pelanggan di halaman channel,
  karena non-pelanggan yang melihatnya terdorong berlangganan.

### Posisi dan penerapan untuk Hozin Wate

- Subscriber Hozin Wate (701 per 28 Des 2026) **sudah melewati
  ambang 500** tingkat awal, dan syarat 3 upload/90 hari sudah
  terpenuhi. Yang belum: 3.000 jam (terakhir tercatat 57 jam per
  data 23 Des 2026) atau 3 juta penayangan Shorts 90 hari
  (tercatat 358). Jadi pintu fan funding terbuka lebih dulu daripada
  iklan, tapi tetap menunggu salah satu angka tayang itu — bukan
  tinggal daftar.
- Urutan realistisnya: kejar penayangan Shorts (jalur tercepat,
  sudah diputuskan) → tingkat awal membuka Super Thanks/Super
  Chat/membership sebagai penghasilan pertama di luar Saweria →
  ambang penuh 1.000 subscriber + 10 juta Shorts atau 4.000 jam
  membuka bagi hasil iklan 45% Shorts dan iklan video panjang,
  dikejar sebelum kenaikan syarat 1 Februari 2027.
- Membership dan konten khusus pelanggan baru masuk akal sesudah
  tingkat awal tercapai dan ada penonton setia yang nyata; sebelum
  itu jangan mengunci konten apa pun dari publik, karena channel
  masih membangun penayangan dan subscriber. Bila nanti dibuat,
  Shorts khusus pelanggan harus bebas musik pihak ketiga.
- Yang tidak berubah: penanda AI diurus Kings sendiri, cek Studio
  baca saja, tidak menekan daftar monetisasi tanpa perintah Kings,
  live tidak pernah dihentikan, dan kualitas di atas kuantitas —
  peninjauan se-channel membuat templat berulang risiko langsung
  terhadap kelayakan, bukan cuma retensi.

Kesimpulan: playlist resmi ini menguatkan peta jalan yang sudah
dipilih Kings. Ambang subscriber tingkat awal sudah lewat, yang
dikejar sekarang angka tayangnya lewat Shorts daging semua; fan
funding adalah penghasilan pertama yang realistis, bagi hasil iklan
menyusul di ambang penuh sebelum syarat naik 2027.

## Playlist resmi Creator Basics (29 Des 2026)

Kings meminta memahami playlist resmi YouTube Creators "Creator Basics"
(https://www.youtube.com/playlist?list=PLpjK416fmKwRaSyhTwKexEzhZSjDJdV0G)
dan menjadikannya skill. Kesebelas videonya ditranskrip pakai tool sendiri
(6.577 kata, hasil di `~/workspace/tools/transkrip/hasil/creator-basics/`)
dan dijadikan skill fondasi resmi `yt_creator_basics`: penyesuaian
channel, empat format, pedoman komunitas/hak cipta, YPP dan iklan, alur
upload, navigasi Studio, judul/thumbnail, kartu/layar akhir/playlist/
bagian channel, postingan Komunitas, keselamatan kreator, plus daftar
periksa fondasi Hozin Wate.

Yang menguatkan arah kita: judul bisa ditelusuri vs membuat penasaran
keduanya sah dipilih sesuai mesin video; thumbnail menyesatkan
menurunkan waktu tonton dan CTR wajar turun saat jangkauan meluas;
klaim Content ID bukan teguran; konten berulang tidak diterima YPP
meskipun berizin; kartu/layar akhir/playlist/bagian channel alat resmi
waktu tonton; postingan Komunitas tanpa syarat subscriber menyertai
jadwal pagi-sore. Bila audit kreator lain bertabrakan dengan aturan
resmi di skill itu atau Pusat Bantuan, yang resmi yang berlaku.

## Sintesis pekerja B: YPP + Policies + Quickstart + Ethan untuk jadwal Hozin Wate (29 Des 2026)

Empat sumber tugas ini dibaca sebagai satu peta, bukan empat ceramah terpisah:
playlist resmi "The YouTube Partner Program" (8 video, bagian di atas),
playlist resmi "YouTube Policies & Guidelines"
(https://www.youtube.com/playlist?list=PLpjK416fmKwSOZ5KNNPn49MtE88B4JSOn,
19 video — wadahnya skill `yt_policies_guidelines`, jangan diduplikasi di
sini), playlist resmi "Quickstart Guide to YouTube"
(https://www.youtube.com/playlist?list=PLpjK416fmKwTA8EpV5Vj3GGIytSxIxMxj,
19 video — wadahnya skill `yt_quickstart`), dan video Ethan "I Studied 260
Demonetised Niches" (https://www.youtube.com/watch?v=bXf_NR0CrLM — auditnya
di atas). Video kunci ditranskrip ulang/dicek dengan
`~/workspace/tools/transkrip/transkrip.py` (hasil di
`~/workspace/tools/transkrip/hasil/skill-b/`): YPP utama dan kontrak modular,
ramah pengiklan/ikon kuning, klaim dan sengketa Content ID, fair use,
Content ID, anti-bajak, keselamatan kreator, privasi, Copyright Match Tool,
klaim curang, perubahan waktu tonton, menonjol dan ditonton terus, pedoman
upload dan menghasilkan uang, judul/thumbnail, serta pencarian dan penemuan.
Yang dilewati dari transkrip ulang pekerja B karena duplikat persis atau
sudah ada transkripnya: pengumuman Shorts/akses awal versi 50 detik dan
47 detik (isi sama dengan versi panjangnya), Rules of the Road bagian 1
(pengulangan sistem Pedoman Komunitas), Copyright School (pengulangan
strike hak cipta), izin hak cipta dan cegah unggah ulang (inti izin dan
cegah salinan sudah masuk lewat video klaim/Copyright Match), Staying Safe
(pengulangan keselamatan kreator), serta video Quickstart dasar membuat
channel/format/upload dari ponsel/navigasi Studio/peralatan/editing dan
moderasi seluler (sudah ditranskrip pekerja paralel dan diringkas di
`yt_quickstart`/`yt_creator_basics`; channel Kings sudah jadi dan
produksinya render kode, bukan kamera pemula). Dua video muncul di dua
playlist sekaligus (sistem Pedoman Komunitas `m8jHLFAmPO0` dan keselamatan
kreator `ZgyN2JBR6Z0`) — dihitung sekali.

### Posisi angka Kings dan tenggatnya

- Hozin Wate di **701 subscriber**: ambang subscriber akses awal YPP (500)
  sudah lewat, sisa menuju ambang penuh **299 subscriber** lagi ke 1.000.
  Yang menentukan bukan subscriber saja: sebelum **1 Februari 2027** ambang
  penuhnya 1.000 subscriber + **4.000 jam** tonton publik valid 12 bulan
  **atau 10 juta** penayangan Shorts publik valid 90 hari; mulai tanggal
  itu pendaftar baru disebut butuh **8.000 jam atau 20 juta** Shorts
  (terverifikasi resmi, lihat bagian kelayakan di atas; angka kemajuan
  persis tetap dibaca dari tab Penghasilan Studio, bukan dari skill ini).
- Artinya jadwal sekarang adalah lomba melawan kalender tanpa boleh
  mengorbankan substansi: peninjauan YPP menilai **seisi channel**
  (playlist YPP), dan data Ethan menunjukkan kata terbanyak dalam balasan
  demonetisasi adalah **repetitive (138 dari 265)**, disusul
  **unsatisfying/off-putting (109)** — jauh di atas reused content (14).
  Mengejar 10 juta/4.000 jam dengan video kembar justru membangun alasan
  penolakan pada saat peninjauan. Faceless dan AI bukan vonisnya: channel
  yang dipulihkan di data Ethan tidak menampilkan wajah dan sebagian
  terbuka memakai AI; yang berubah tiap upload adalah subjeknya.
- Geography Kings diposisikan **tipe 3** (orisinal: riset dan naskah
  sendiri, citra satelit asli berlisensi, identitas dan editing berniat,
  fakta terverifikasi), bukan pabrik prompt/slideshow. Daftar format
  berisiko Ethan yang wajib dijauhi persis: daftar fakta di atas gambar
  stok berkali-kali sehari, cerita sama ganti nama, kutipan di atas klip
  berulang, kompilasi tanpa tambahan, membacakan artikel orang, bencana
  palsu ditampilkan nyata, dan karakter AI memberi nasihat
  medis/keuangan/hukum.

### Menjaga jadwal 2x upload/hari supaya tidak jadi templat

Jadwal Kings: dua sesi sehari, pagi sekitar **07.00** dan sore **18.50**,
tiap sesi video panjang + Shorts. Playlist Quickstart resmi menegaskan
upload tiap hari tidak wajib dan pertumbuhan tidak berhubungan dengan jarak
antar-upload — jadi jadwal ini alat uji dan pembangun jam tonton, bukan
kewajiban yang boleh menurunkan mutu. Aturan menjaganya:

1. **Topik tidak didaur ulang.** Isi yang sudah tayang tidak dipakai lagi;
   tipe, aset, dan pola boleh dipakai ulang hanya dengan subjek, taruhan,
   dan payoff yang berbeda nyata. Sebelum render jawab tertulis cek
   repetitive dari audit Ethan: satu hal yang hanya ada di video ini. Bila
   jawabannya hanya nama tempat/angka yang diganti, rombak rangkanya.
2. **Hook digilir, bukan diseragamkan.** Rumus hook, kalimat judul,
   komposisi frame pertama/thumbnail, gerakan kamera, dan rangka beat
   digilir antar-sesi pagi-sore dan antar-hari; pola judul boleh mirip,
   subjek dan janjinya yang berubah (garis channel yang dipulihkan di data
   Ethan). Janji judul/thumbnail wajib dibayar isi — itu penawar label
   unsatisfying, dan Quickstart resmi sejalan: thumbnail/judul menyesatkan
   menurunkan waktu tonton.
3. **Uji tukar judul/thumbnail sebelum publik.** Tukar judul dan thumbnail
   video ini dengan video sebelumnya di kepala: bila tetap masuk akal
   karena isinya bisa saling menggantikan, itu templat — perbaiki subjek/
   sudutnya dulu. Untuk video panjang, kemasan yang ragu diadu lewat
   Test & Compare resmi (sampai tiga thumbnail, dari video perubahan waktu
   tonton); kemasan yang sudah berhasil jangan diubah, dan satu variabel
   diubah sekali jalan supaya hasilnya bisa dibaca.
4. **Slot boleh kosong, gerbang tidak boleh turun.** Bila naskah sesi pagi
   atau sore tidak lulus gerbang ganda storytelling + berhenti scroll
   (minimum 85/100) atau cek repetitive, slot dilewati atau diganti
   postingan Komunitas, bukan diisi video templat. Satu video buruk tidak
   menular ke channel menurut Quickstart resmi, tetapi pola kembar
   se-channel adalah yang dinilai peninjauan YPP — yang dijaga polanya.
5. **Diagnosis sepi pakai urutan resmi, bukan panik.** Waktu tonton turun:
   cek perubahan strategi (termasuk jadwal 07.00/18.50 itu sendiri),
   kemasan, minat topik vs persaingan, penonton rutin vs baru, baseline
   seri, dan musiman. Penemuan adalah personalisasi penonton + performa
   video; tag lemah (penambal salah eja), ikon kuning tidak memengaruhi
   penemuan, dan tayangan di bawah 701 subscriber itu normal. Jangan
   mengubah kemasan video yang sedang berjalan hanya karena views kecil.
6. **Empat lapis aturan dicek terpisah sebelum publik** (detail di
   `yt_policies_guidelines`): Pedoman Komunitas (peringatan pertama bisa
   hangus lewat pelatihan 90 hari; tiga strike 90 hari channel dihapus),
   hak cipta/Content ID (klaim bukan strike; sengketa hanya berbukti,
   tenggat pengklaim 30 hari, banding 7 hari, counter notification 10 hari
   kerja AS; kredit dan durasi pendek bukan izin; fair use diputuskan
   pengadilan, bukan rencana produksi), ramah pengiklan (konteks edukasi
   eksplisit di judul/thumbnail/deskripsi untuk topik bencana/horor;
   upload private dulu sampai pemeriksaan selesai; ikon kuning bisa minta
   peninjauan, biasanya sampai 7 hari, edit di Studio membatalkan tinjau
   ulang), dan kebijakan YPP (orisinal dan autentik, perilaku tidak
   merusak komunitas). Keamanan channel: phishing jalan masuk utama —
   kata sandi hanya di accounts.google.com, tawaran sponsor diverifikasi
   mandiri dan tidak pernah mengunduh berkas/memberi akses, verifikasi
   2 langkah dan pemulihan akun wilayah Kings sendiri.
7. **Penanda AI tidak disentuh.** Tetap urusan Kings sendiri; tidak
   dicentang, diubah, atau disarankan diubah oleh Dosis di video mana pun.
   Bagian Dosis hanya memastikan isi tidak menyamar: tidak meniru orang
   nyata, tidak menyajikan adegan realistis palsu sebagai asli, tidak ada
   persona AI ahli topik sensitif.

Kesimpulan sintesis: kejar 1.000 subscriber + 4.000 jam/10 juta Shorts
sebelum syarat naik 1 Februari 2027 dengan dua sesi daging semua yang
subjeknya selalu baru. Kecepatan jadwal dipakai untuk mengumpulkan bukti
format dan jam tonton, bukan untuk memproduksi kembar; begitu satu sesi
mulai terasa bisa ditukar judul/thumbnail-nya dengan sesi sebelumnya, yang
diperbaiki rangkanya — atau slotnya dilewati.

## Audit Lobianco Dark "2.609 channel kecil meledak" (30 Des 2026)

Sumber: https://youtu.be/zpDWrmq5agI, Lobianco Dark, 27 Des 2026, 8:03,
±53,9 ribu penayangan dari ±1.860 subscriber saat diaudit — videonya
sendiri outlier ±29x subscriber. Isinya turunan studi Ethan (sumber
2.609 channel disebut di deskripsi) plus jualan alat berbayar Eleve di
sepertiga akhir; alat dan janji hasilnya tidak diambil, mekanismenya
yang dikunci. Bedah lengkap:
`~/workspace/youtube-analisis/audit-lobianco-motor-video-2026-12-30.md`.

Pelajaran yang diterapkan (detail prosedurnya di skill
`pipeline_konten_auto` bagian "Motor vs suku cadang"):

1. **Motor vs suku cadang**: yang membuat klik bukan topik (cangkang),
   melainkan motor — ketegangan yang menggerakkan klik/tontonan. Judul
   daftar fakta tanpa motor berhenti di belasan penayangan; motor sama
   dengan suku cadang (konteks/subjek) diganti bekerja lagi. Ini
   menjelaskan data Hozin Wate sendiri: Tamborasi 63,0% dan Diomede
   62,7% tetap menonton karena motor paradoksnya terasa di badan, Bir
   Tawil 44,3% dan Point Nemo 33,3% karena motornya abstrak/lemah.
2. **Bank motor, bukan bank topik**: motor terbukti disimpan dan diisi
   suku cadang tempat baru; sejalan aturan Kings pola menang di-upgrade
   dan pagar anti-repetitive Ethan (satu hal yang hanya ada di video
   ini = suku cadang barunya).
3. **Uji cat ulang**: mengganti suku cadang semu (nama/angka mirip,
   pengalaman sama) gagal, apalagi bila versi aslinya baru tayang di
   bahasa yang sama — yang datang pertama yang diingat. Uji tertulis:
   penonton video pertama akan merasa sudah menonton ini?
4. **Berburu outlier mingguan**: saring minggu ini, bandingkan
   penayangan vs subscriber channel kecil; persaingan adalah bukti
   permintaan, ketiadaan pesaing adalah tanda tanya.
5. **Tiga cek sebelum produksi**: permintaan terbukti, channel kecil
   bisa masuk, motor bekerja di ≥2 tempat/channel — probabilitas,
   bukan jaminan.
6. **Kemasan tidak mengulang**: judul menjual bukti/taruhan, thumbnail
   kesimpulan 3 kata; contoh thumbnailnya ramai empat gambar + wajah,
   versi Hozin Wate tetap faceless satu subjek raksasa.

## Patokan INVOICE INDONESIA (ditetapkan Kings 30 Desember 2026)

Channel patokan pertumbuhan Hozin Wate: INVOICE INDONESIA
(@invoiceindonesia), 1,77 jt subs, 630 long + 27 Shorts, sejak ±2020,
median long 173 rb tayang, durasi median 15 menit, upload tiap 2–3
hari, motor pertanyaan paradoks tempat bersudut Indonesia. Bedah:
`~/workspace/youtube-analisis/bedah-invoice-indonesia-patokan-2026-12-30.md`.

Target bertahap Kings dari 743 subs (30 Des 2026): tahap 1 tembus
1.000 subs + median Shorts 2–3 rb + long 500–1.000 tayang/video;
tahap 2 (1–10 rb subs) median long 5–20 rb, satu long paradoks
Indonesia tembus 100 rb, 4.000 jam tonton; tahap 3 (10–100 rb subs)
median long 50–100 rb mendekati median terbaru mereka 86,5 rb.
Yang dikejar mesinnya (motor paradoks Indonesia + thumbnail peta +
konsistensi evergreen), bukan angka 1,77 jt-nya besok. Nilai kemajuan
dari median sendiri yang naik, sesuai aturan median di skill ini.
