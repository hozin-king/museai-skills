# Riset Topik Tren Otomatis — Channel Hozin Wate

Skill ini dipakai saat Kings meminta riset topik, ide video berikutnya, topik yang sedang tren, atau kandidat konten untuk channel YouTube Hozin Wate (@hozinwate). Hasilnya bukan video jadi, melainkan tabel kandidat topik yang siap dipilih Kings.

## Aturan Kings yang selalu berlaku

- Semua hook: judul, deskripsi, tag, thumbnail, dan detik pertama video semuanya hook alias daging semua, tanpa basa-basi.
- Gaya suara patokan semua konten: cepat, semangat, daging sejak detik pertama, seperti video "20 Keanehan Peta Indonesia yang Jarang Disadari". Suara narasi perempuan bawaan Gadis ekspresif; Ardi hanya bila diminta pria/dokumenter berat.
- Target tetap menonton minimal 60% baru dianggap lumayan. Setiap kandidat topik dinilai dari peluang menahan penonton sampai akhir dan akhir yang loop.
- Upload private dulu untuk dicek Kings; publik atau jadwal publik hanya atas perintah eksplisit Kings per video.
- Penanda AI YouTube diurus Kings sendiri, jangan disentuh atau diubah.
- Bahasa Indonesia yang baik dan benar, jelas, tidak kaku. Teks layar bahasa Indonesia.
- Konten tidak boleh templat berulang tanpa nilai tambah: tiap video sudut unik dan riset sendiri, format divariasikan (pelajaran monetisasi channel AI faceless).
- Jangan pernah menghentikan live Kings.

## Niche yang dipantau

Pantau tren di Indonesia untuk lima wilayah ini, urut dari yang sudah terbukti di channel:

1. **Fakta geografi dan tempat aneh** — tempat paling terpencil, perbatasan aneh, danau/gunung/pulau berbahaya, keanehan peta Indonesia dan dunia. Format utama yang sudah terbukti (Danau Nyos tembus 1.000+ penayangan dalam 1 jam).
2. **Horor Nusantara** — pamali, mitos daerah, tempat angker, kisah nyata menyeramkan Indonesia.
3. **Cerita animasi** — cerita pendek dengan giro identitas dan callback.
4. **Fakta mengejutkan umum** — angka ekstrem, rekor dunia, fenomena alam langka.
5. **Gaming santai** — live game interaktif (live bakso) dan gameplay video panjang, sebagai pendamping tipis-tipis, bukan format utama Shorts.

## Cara riset

1. **Kumpulkan sinyal tren.** Cari topik yang sedang naik di Indonesia: berita dan peristiwa terbaru yang nyambung niche, topik yang ramai dibahas, video Shorts sejenis yang sedang meledak, dan kata kunci yang banyak dicari. Utamakan sumber yang bisa diverifikasi faktanya; jangan mengarang angka.
2. **Saring persaingan rendah, minat tinggi.** Pelajaran Danny Why: topik menang adalah yang minat penontonnya tinggi tapi pesaingnya sedikit, atau sudutnya belum dipakai orang. Topik yang sudah dibuat ratusan channel dengan sudut sama dibuang, kecuali ada sudut baru yang jelas lebih kuat.
3. **Nilai potensi hook angka.** Kandidat kuat punya angka konkret di judul: jarak, jumlah, ukuran, tahun, peringkat ("2.688 Km dari Darat Terdekat", "Cuma 3,8 Km, Tapi Beda Hari"). Tanpa angka atau kontras tajam, skor hook rendah.
4. **Cocokkan format.** Tiap kandidat dipasangkan ke satu format yang paling cocok:
   - **Geography** (`geography_videos`): peta satelit asli, overlay warna berlawanan/kontras terhadap latar, untuk fakta tempat dan peta.
   - **Konten Horor** (`konten_horor`): animasi sinematik dalam, enam cue LIGHT/TEXTURE/DEPTH/MOTION/EFFECTS/SOUND, untuk horor visual.
   - **Horor Malam**: animasi siluet lampu minyak dan kabut, untuk pamali dan kisah horor Nusantara tempo lambat.
   - **Sen Yapardın** (`sen_yapardin_blender_shorts`): kartun 2.5D garis tinta cokelat, outline cokelat tua hangat, akting halus terus-menerus, kamera tidak pernah diam, untuk cerita kartun.
   - **Mi Short** (`mi_short`): Canvas 2D gaya mapa/bloques/comic/pizarra, untuk fakta cepat dan penjelasan ringan.
   - **Bloques 3D** (`historias_bloques_3d`): cerita karakter balok 3D, aturan mustahil + tiga bukti + giro identitas + callback, untuk cerita viral.
5. **Nilai peluang retensi.** Tanya: apakah hook detik pertama cukup kuat menahan 60% penonton? Apakah ada pertanyaan terbuka yang baru terjawab di akhir? Apakah akhir bisa loop ke awal? Kandidat yang jawabannya lemah turun skornya.

## Skor kandidat

Nilai tiap kandidat 0–100 dari empat unsur:

- **Minat tren (0–30):** seberapa ramai topik ini dicari/dibahas sekarang di Indonesia.
- **Persaingan rendah (0–25):** seberapa sedikit channel yang sudah membuat sudut yang sama.
- **Hook angka/kontras (0–25):** seberapa tajam angka atau kontras di judulnya.
- **Retensi dan format (0–20):** peluang tetap menonton ≥60% dan kecocokan dengan format yang ada.

## Keluaran wajib

Sajikan **tabel 10 kandidat topik**, urut skor tertinggi, dengan kolom:

| No | Topik | Skor | Hook judul | Format | Alasan singkat |
|---|---|---|---|---|---|

- Hook judul ditulis siap pakai, berangka bila bisa, maksimal sekitar 50 karakter sebelum `#shorts`.
- Alasan singkat satu kalimat: kenapa topik ini berpeluang sekarang.
- Sebutkan sumber sinyal trennya secara ringkas bila ada (peristiwa/berita/topik ramai), jangan mengarang.
- Setelah tabel, **berhenti dan tunggu Kings memilih nomor**. Jangan langsung membuat video, jangan upload apa pun sebelum Kings memilih.
- Bila Kings memilih, lanjutkan ke skill format yang cocok dengan aturan Kings di atas: paket hook lengkap (judul, deskripsi, tag, thumbnail, komentar tersemat), render, upload private dulu.

## Alat riset (Python)

Skill ini dilengkapi alat Python di `tools/riset_tren.py`, hanya memakai library bawaan Python 3, tidak perlu `pip install`. Python dipilih karena ringan di VM ini dan gampang dirawat.

Alat mengambil sinyal tren publik yang sah, tanpa login, tanpa scraping ilegal, tanpa bypass captcha:

- Google Trends RSS Indonesia (`trends.google.com/trending/rss?geo=ID`).
- Saran pencarian YouTube publik (`suggestqueries.google.com`, `ds=yt`, bahasa dan wilayah Indonesia), dengan jeda sopan antarpermintaan.

Lalu alat menggabungkan sinyal itu dengan bank topik evergreen per niche, memberi skor sesuai rumus di atas (minat 30, persaingan rendah 25, hook angka 25, retensi/format 20), dan mengeluarkan tabel 10 kandidat teratas beserta rincian skornya.

Cara pakai, dari folder skill ini:

```bash
python3 tools/riset_tren.py                  # riset nyata, tabel 10 kandidat
python3 tools/riset_tren.py --niche horor    # fokus satu niche: geografi/horor/animasi/fakta/gaming
python3 tools/riset_tren.py --seed "danau"   # tambah kata kunci benih sendiri, boleh berulang
python3 tools/riset_tren.py --json           # keluaran JSON untuk diolah lagi
python3 tools/riset_tren.py --offline        # tanpa jaringan, data contoh
```

Catatan pemakaian:

- Skor alat adalah saringan awal, bukan keputusan akhir. Tetap nilai manual: sudut unik, anti-templat, dan peluang tetap menonton ≥60%.
- Hook dari saran pencarian masih generik; tajamkan dengan angka/kontras nyata sebelum disajikan ke Kings.
- Verifikasi fakta dan setiap angka di hook sebelum produksi, jangan mengarang.
- Setelah tabel disajikan, berhenti dan tunggu Kings memilih nomor, sama seperti aturan keluaran wajib di atas.

## Ritme pemakaian

- Jalankan riset ini sebelum membuat video baru, dan setiap kali Kings meminta ide atau topik tren.
- Bandingkan hasil video sebelumnya (tetap menonton jam pertama) dengan kandidat berikutnya: format dan jenis topik yang menang diberi bobot lebih, yang kalah ditinggal.
- Ingat penjara penayangan Shorts (0 / 1k / 10k / 30k): kandidat dipilih untuk menembus penjara berikutnya, bukan sekadar mengisi jadwal.
- Kecepatan penting: topik tren yang relevan dikerjakan cepat sebelum basi, tanpa mengorbankan hook dan riset fakta.

## Alat berburu outlier buatan sendiri (30 Desember 2026)

Kings bertanya alat berbayar di video Lobianco bisa dibuat sendiri atau
tidak; jawabannya alat ini, gratis, di `~/workspace/tools/outlier/`
(`outlier.py` + `README.md`). Data publik YouTube lewat yt-dlp, tanpa
login/API berbayar/kredensial.

Wajib dijalankan pada riset Geography sebelum menyajikan kandidat,
untuk membuktikan permintaan, bukan menebak:

```bash
python3 ~/workspace/tools/outlier/outlier.py --simpan ~/workspace/tools/outlier/hasil/
python3 ~/workspace/tools/outlier/outlier.py --jenis shorts --maks-subs 200000
```

Keluaran tabel Markdown: skor outlier (55% rasio penayangan/subscriber,
25% kecepatan tayang, 20% kecilnya channel), kelas OUTLIER KUAT/outlier/
channel kecil bisa masuk, motor terbaca dari pola judul, pola judul,
thumbnail. Ambil motornya ke bank motor, ganti suku cadangnya, bedah
manual motor teratas, jangan menyalin isi/judul/thumbnail orang.
Subscriber adalah angka hari ini, bukan saat tayang; hasil pencarian
condong video lama besar, jadi saring dengan kueri spesifik.
