# Pipeline Konten Otomatis — Channel Hozin Wate

Skill orkestrator ini dipakai saat Kings minta konten full auto: otomatis mencari topik tren sendiri, ide konten sendiri, lalu dari ide langsung ke konten jadi. Skill ini menyambungkan skill-skill yang sudah ada menjadi satu alur utuh, bukan menggantikannya.

## Aturan Kings yang selalu berlaku

- **Target tetap menonton minimal 60%** baru dianggap lumayan. Semua keputusan topik, naskah, dan bedah hasil diukur dari angka ini.
- **Semua hook, daging semua**: judul, deskripsi, tag, thumbnail, dan detik pertama video semuanya hook, tanpa basa-basi. Hook **jujur sesuai isi**, angka di judul wajib fakta yang dibahas, bukan clickbait menyesatkan.
- **Tidak daur ulang konten**: konten yang sudah tayang di channel tidak dipakai lagi. Aset dan tipenya boleh dipakai ulang dengan topik dan sudut baru, sama seperti YouTuber gaming main game yang sama bertahun-tahun dengan isi tiap video berbeda.
- **Penanda AI YouTube diurus Kings sendiri**, jangan disentuh atau diubah. Atribusi satelit/sumber hanya di deskripsi, tidak tampil di frame.
- **Publikasi hanya atas persetujuan Kings**, kecuali jadwal yang sudah ia setujui. Upload pertama selalu **private dulu** untuk dicek Kings.
- **Riset mulai minimal 5 jam sebelum upload publik (aturan Kings 30 Des 2026)**: produksi slot pagi tayang 07.00 WIB mulai riset **02.00 WIB**, slot sore tayang 18.50 WIB mulai riset **13.50 WIB**. Tujuannya tidak buru-buru dan banyak waktu untuk audit, riset, naskah, storyboard, render, QC, dan paket hook. Jangan memulai produksi mepet jam tayang; bila mulai terlambat dari batas 5 jam, jangan mengorbankan gerbang mutu/QC demi mengejar slot — laporkan ke Kings dan geser/lewaati slot bila perlu.
- Suara patokan: Gadis ekspresif, cepat-semangat, daging sejak detik pertama, seperti "20 Keanehan Peta Indonesia yang Jarang Disadari"; tidak berganti suara tanpa diminta Kings.
- Bahasa Indonesia yang baik dan benar, jelas, tidak kaku. Teks layar bahasa Indonesia.
- Layanan berbayar wajib izin Kings, sampaikan harga dan alternatif gratis dulu.
- Jangan pernah menghentikan live Kings.
- Konten asli bernilai tambah, bukan templat massal: format boleh diulang, isi pokok tiap video beda nyata hasil riset sendiri. Jejak riset disimpan siap audit.
- **Kerangka Kisah Investor + storytelling berlaku semua tipe konten** (termasuk tipe baru): penonton jadi tokoh sejak detik pertama, angka spesifik terverifikasi, detail ditanam-dibayar, eskalasi bertangga, payoff, dilema biner penutup. Rinciannya di tahap 4 dan bagian storytelling di bawah; gerbang ganda minimum 85/100 sebelum render. Channel utama etalase kualitas Kings; eksperimen jalan pintas tidak masuk sini.

## Alur pipeline, tahap demi tahap

### 1. Riset tren sendiri
Jalankan alat riset yang sudah ada, jangan riset dari nol:

```bash
python3 ~/workspace/custom-skills/riset_topik_tren/tools/riset_tren.py --json
```

Alat mengambil sinyal publik sah (Google Trends RSS Indonesia, saran pencarian YouTube) tanpa login/scraping ilegal/bypass captcha, skor kandidat 0–100: minat tren 30, persaingan rendah 25, hook angka/kontras 25, retensi/format 20. Niche: geografi/tempat aneh (utama terbukti), horor Nusantara, cerita animasi, fakta mengejutkan, gaming santai pendamping.

### 2. Skor, saring, pilih topik
- Saring kandidat dari daftar topik yang sudah pernah dipakai (`~/workspace/pipeline-konten/topik-terpakai.json`): topik yang sudah tayang dibuang, anti daur ulang.
- Nilai manual di atas skor alat dengan lima kriteria 1–5: **Penasaran, Dicari, Visual, Bukti, Baru**; total tertinggi yang lulus anti daur ulang + anti-repetitive dipilih, alasannya dicatat. Baca juga `~/workspace/pipeline-konten/catatan-produser.md` (topik/rangka/hook/skor/hasil sebelumnya).
- Pilih satu kandidat teratas. Bila Kings sedang aktif dan belum memberi lampu hijau full auto untuk putaran ini, sajikan tabel kandidat dan berhenti menunggu ia memilih. Bila ia sudah menyetujui putaran otomatisnya, lanjutkan dan laporkan topik terpilih beserta alasannya.
- Setiap topik yang selesai diproduksi dicatat ke daftar topik terpakai dan `catatan-produser.md` (topik/rangka/hook/skor/hasil/satu variabel berikutnya).

### 3. Verifikasi fakta
Sebelum naskah ditulis, verifikasi fakta dan setiap angka hook: angka/nama/lokasi/tahun minimal **2 sumber tidak saling menyalin**, koordinat dicocokkan di peta, legenda disebut legenda. Jangan mengarang angka. Semua tautan disimpan di `sumber.md` folder produksi.

### 4. Naskah hook — trik struktur viral Isaac, diterapkan langsung oleh Dosis

Ambil struktur naskah video yang sudah viral, tulis topik baru dengan struktur yang sama, isi tetap riset sendiri agar tidak kena konten templat/inauthentic. Transkrip pembanding diambil dengan `python3 ~/workspace/tools/transkrip/transkrip.py "URL" --bahasa id,en` (salinan skill: `tools/transkrip.py`; `--mode struktur` untuk peta beat; keluaran di `~/workspace/tools/transkrip/hasil/`). Prosedurnya:

1. **Pilih pembanding terbukti** di niche berdekatan dari riset tren/feed; catat tautan dan alasan memilihnya di folder produksi.
2. **Bedah struktur, bukan kalimat**: petakan transkripnya ke lima fungsi — hook (janji/angka detik 0–2), taruhan (penonton tokoh, alasan peduli), eskalasi (fakta/langkah bertahap, pertanyaan baru), payoff (janji hook dibayar di akhir), loop (akhir menyambung ke awal). Tulis peta ini kata sendiri, satu baris per bagian plus durasinya.
3. **Buang isi, simpan rangka**: tidak ada kalimat, frasa khas, urutan fakta, atau lelucon pembanding yang ikut; yang berpindah hanya fungsi dan ritme tiap bagian.
4. **Isi riset sendiri**: topik tahap 2, angka hook terverifikasi tahap 3, sudut unik beda nyata dari pembanding dan video yang sudah tayang.
5. **Tulis dari peta struktur** mengikuti struktur wajib di bawah, gaya suara patokan Kings, Gadis ekspresif.
6. **Uji anti-templat sebelum render**: bila kalimat naskah masih bisa ditukar kata topiknya dengan pembanding, tulis ulang; tiga video berturut-turut tidak memakai peta yang sama persis; visual wajib khas Kings karena struktur bisa ditiru, visual pengunci mata tidak.

Struktur wajib hasil peta itu (Kerangka Kisah Investor, semua tipe, bentuk disesuaikan format):

1. **Detik 0–2, hook payoff POV**: pratinjau adegan payoff + angka spesifik, taruhan pribadi penonton, langsung daging. Frame pertama menarik dan lulus tes mute.
2. **Detik 2–8, taruhan**: penonton jadi tokoh, kenapa ini aneh/berbahaya buat penonton, pertanyaan bagaimana yang terbuka, benda/detail pertama ditanam.
3. **Detik 8–25, daging**: fakta terverifikasi bertahap dengan angka spesifik, eskalasi bertangga, tiap kalimat menambah, tanpa jeda kosong, benda yang ditanam diingatkan.
4. **Akhir, payoff + dilema biner + loop**: benda/detail dibayar lunas, jawab pertanyaan hook dengan payoff berkelas, tutup dilema biner dua pilihan untuk komentar, kalimat terakhir menyambung ke awal agar ditonton ulang.

Durasi Shorts padat sekitar 30–40 detik. Topik dipilih yang memberi dopamine cepat dengan payoff memuaskan, bukan yang membuat penonton suram. Sebelum render wajib `storyboard.md` tabel (Waktu | Narasi | Visual | Gerak | Teks layar | Suara), satu gaya penataan per video.

### 5. Render sesuai tipe
Pasangkan topik ke satu format dan kerjakan lewat skill-nya, membaca SKILL.md skill itu dulu:

| Format | Skill | Untuk |
|---|---|---|
| Geography | `geography_videos` | fakta tempat dan peta, satelit asli, overlay warna berlawanan latar |
| Horor Geografi | `horor_geografi` | tempat nyata di peta yang dipercaya horor/pesugihan/pemujaan Indonesia, utamanya video panjang, kata kunci minimal 40 |
| Horor Malam | `horor_malam` | pamali dan kisah horor Nusantara, siluet lampu minyak |
| Konten Horor | `konten_horor` | horor sinematik dalam, enam cue |
| Sen Yapardın | `sen_yapardin_blender_shorts` | cerita kartun 2.5D garis tinta cokelat |
| Mi Short | `mi_short` | fakta cepat Canvas 2D mapa/bloques/comic/pizarra |
| Bloques 3D | `historias_bloques_3d` | cerita balok 3D, aturan mustahil + giro + callback |
| Kampung Kompas | `vriziurus_skil` | animasi 3D kampung, pemeran orisinal Hozin Wate |
| Paperwork | `paperwork` | cara kerja mesin/mekanisme 3D dari kode |
| Explainer | `explainer_video` | video penjelasan 30–90 detik |

- Pakai ulang `~/workspace/aset-bersama/` (karakter, renderer Geography, aset Nerru MIT berkredit, suara, musik, font, templat hook); aset baru produksi ini disimpan kembali ke sana. Render hanya yang masuk kamera; Shorts vertikal 720×1280, video panjang 1280×720 (naikkan hanya bila render tetap bersih dan cepat). Buat preview 10 detik pertama dan cek hook-nya sebelum render penuh.
- Narasi Gadis ekspresif `narator_tts_id`, takarir satu baris, musik sintetis sendiri, audio ±-14 LUFS. QC: frame pertama, takarir terbaca, tanpa frame hitam/beku, loop mulus, tidak AI slop.

### 6. Paket hook lengkap
Setiap video wajib paket hook utuh, disimpan di folder produksi:

- **Judul**: buat 5, pilih 1; hook berangka/kontras, jujur, sekitar 50 karakter sebelum `#shorts` untuk Shorts.
- **Deskripsi** hook pembuka, ajakan komentar, ajakan subscribe, baris Saweria `https://saweria.co/hozinking`, hashtag relevan.
- **Tag/kata kunci**: **Kata kunci/tag minimal 40** (aturan Kings 1 Jan 2027, naik dari minimal 20): setiap video — video panjang maupun Shorts, yang masih terjadwal/private maupun semua konten selanjutnya — wajib minimal 40 kata kunci/tag, sedetail dan sespesifik mungkin sesuai konteks isi videonya (nama tempat/subjek, lokasi, angka/fakta kunci, istilah yang benar-benar dibahas, variasi kata pencarian penonton yang nyambung, lalu niche channel). Tag lama yang sudah ada ditambah, jangan diubah/dihapus. Tanpa tag menyesatkan atau tidak nyambung isi; kata kunci channel besar tidak disalin apa adanya. Total karakter tag YouTube maks 500, jadi pilih frasa pendek spesifik agar minimal 40 muat; hitung karakter sebelum upload. **Tags di deskripsi (aturan Kings 1 Jan 2027):** semua video berikutnya — video panjang DAN Shorts, termasuk horor-geografi — deskripsinya wajib ditutup blok `Tags:` di akhir berisi minimal 40 hashtag spesifik sesuai konteks (tanpa spasi, relevan, bukan spam generik), di luar kolom tag minimal 40 frasa pendek maks 500 karakter di atas; deskripsi muat jauh lebih banyak jadi tags deskripsi jangan dikurangi.
- **Thumbnail full hook buatan sendiri** (bukan frame bawaan YouTube): buat 3, pilih 1, sisanya untuk uji A/B resmi video panjang publik (maks 3) atau pengganti bila Kings menolak; satu fokus besar, teks sedikit kontras, terbaca di ukuran kecil, subjek sesuai judul/isi.
- **Gaya thumbnail paten Semeru (aturan Kings 30 Des 2026, untuk semua video seterusnya, bukan cuma satu video)**: font besar tebal di kiri dengan outline hitam, baris pertama putih lalu kata kunci kuning, chip kecil berbingkai kuning di bawah kiri berisi nama subjek + angka kunci (mis. "SEMERU • 3.676 M"), subjek raksasa memenuhi sisi kanan, garis merah kecil di atas kiri, cincin merah penanda subjek bila cocok, tanpa kotak hitam besar di belakang teks. Teks tetap maksimal 3–4 kata, tidak mengulang judul kata demi kata, terbaca di ukuran kecil HP.
- **Komentar tersemat** pertanyaan pemancing komentar, dipasang begitu video publik.

### 7. Upload private, gerbang persetujuan
- Upload **private dulu**, kirim hasilnya ke Kings untuk dicek.
- Publik atau jadwal publik hanya atas persetujuan Kings per video, kecuali jadwal yang sudah ia setujui sebelumnya.
- Penanda AI tidak disentuh.
- Begitu publik sesuai jadwal yang disetujui, pasang komentar tersemat dari paket hook.

### 8. Cek angka jam pertama
Sekitar 65 menit setelah publik, baca Analytics: penayangan, tetap menonton vs 60%, rata-rata tonton, sumber trafik, dibandingkan video sebelumnya. Laporkan ringkas ke Kings.

### 9. Bedah kegagalan dan umpan balik
Bila penayangan berhenti, bedah: **topik** (dopamine cepat/payoff atau suram?), **intro** (taruhan sejak detik pertama?), **akhir** (payoff + loop?), **visual** (khas mengunci mata atau AI slop?), lalu pisahkan gagal berhenti scroll / gagal menahan / berhenti distribusi / subscribe rendah sesuai tabel `shorts_berhenti_scroll`. Hasilnya jadi bobot putaran berikutnya: tipe/topik menang diulang dengan topik baru, yang kalah ditinggal, satu variabel diubah. Komentar dibalas sesuai konteks Kings; haters tegas berkelas, berlebihan disembunyikan/diblokir.

## Alat orkestrator (alur kering)

`tools/pipeline.py` menjalankan tahap 1–2 dan menyusun rencana tahap 3–9 secara nyata tanpa merender atau upload:

```bash
python3 tools/pipeline.py --offline        # alur kering tanpa jaringan
python3 tools/pipeline.py                  # riset tren nyata lalu pilih topik
python3 tools/pipeline.py --niche horor    # fokus satu niche
python3 tools/pipeline.py --topik "Danau Kelimutu" --format Geography
```

Keluaran `~/workspace/pipeline-konten/<slug-topik>/rencana.md` + `rencana.json`: topik, skor, kerangka naskah, paket hook draf, catatan render, gerbang persetujuan, cek jam pertama, templat bedah. Alat menolak topik terpakai. Render/upload tetap lewat skill format dan browser, melewati gerbang persetujuan Kings.

## Ritme otomatis

- Satu putaran pipeline menghasilkan satu video. Jadwal tayang yang disetujui Kings: pagi ±07.00 dan sore ±18.50 WIB, masing-masing video panjang + Shorts topik berbeda. **Riset/produksi mulai minimal 5 jam sebelum tayang: pagi mulai 02.00 WIB, sore mulai 13.50 WIB** (aturan Kings 30 Des 2026, jangan buru-buru); di luar jadwal itu publikasi menunggu persetujuan Kings.
- Topik tren dikerjakan sebelum basi, tanpa mengorbankan verifikasi dan hook. Jangan membanjiri channel video mirip (pola tidak autentik, risiko demonetisasi).

## Kerja paralel dan QC visual

- **Peran paralel**: riset topik, verifikasi fakta, naskah, render/visual, suara+takarir, paket hook, dan satu **pemeriksa akhir** yang menonton hasil jadi dan menolak/menyuruh perbaiki sebelum sampai ke Kings. Pakai subagent yang ada; layanan berbayar sejenis tidak dipasang tanpa izin eksplisit Kings.
- **QC penataan teks wajib (teguran Kings 31 Des 2026)**: semua video mengikuti sistem tipografi & penataan teks tetap di skill `geography_videos` (zona papan atas tetap, label tempat satu gaya, chip angka satu gaya, takarir satu baris zona bawah tetap, satu keluarga font, jarak aman tepi, larangan teks menabrak subjek/rute/label dan kotak template asal, uji "kenapa di situ" tiap elemen). Montase frame wajib diperiksa mata khusus teks sebelum render dinyatakan selesai; teks nabrak/melayang/ukuran beda-beda/takarir dua baris = gagal, render ulang. Patokan RedBionic ID https://youtu.be/MphViLig3v8.
- **QC visual sinkron narasi**: tiap kalimat narasi baru, layar harus sudah menunjukkan hal yang disebut; layar tidak berubah lebih dari sekitar 2 detik saat narasi pindah topik = gagal, perbaiki dulu.
- **Tes mute**: cerita utuh dipahami tanpa suara (takarir besar, hook visual detik pertama). Twist/payoff ditahan di akhir agar penonton bertahan.
- **Yang menang diulang tipenya, bukan videonya**: dilarang membuat ulang video yang sama dengan variasi kecil dan memakai klip viral orang lain sebagai bahan utama.

## Audit menyeluruh pra-produksi dan cek monetisasi mandiri

**Setiap mau membuat konten, audit menyeluruh dulu**, semua tipe konten, tanpa menunggu disuruh atau dikirimi tangkapan layar. Tidak ada render putaran baru sebelum audit selesai dan kesimpulannya dicatat. Rincian kelayakan dan riwayat angka ada di skill `yt_channel_growth` bagian "Kelayakan monetisasi Hozin Wate + cek mandiri Studio".

**Angka dasar terakhir yang tercatat:** subscriber **701/1.000** (malam 28 Des 2026); jam tonton memenuhi syarat **57/4.000** dan penayangan Shorts **358/10 juta** (data Studio 23 Des 2026, tertinggal beberapa hari); tingkat awal 3 upload/90 hari terpenuhi, jalur 3.000 jam atau 3 juta Shorts. Syarat naik **1 Februari 2027**: 1.000 subscriber + 8.000 jam atau 20 juta Shorts 90 hari, jadi ambang yang dikejar sebelumnya 4.000 jam atau 10 juta Shorts. Jalur tercepat Shorts format terbukti (Geography utama, tipe lain diuji satu-satu); live/video panjang pendamping jam tonton.

**Yang diaudit, berurutan, baca saja di Studio yang sudah login sebagai Hozin Wate:**

1. **Video terakhir/baru publik**: penayangan per jam, tetap menonton vs ≥60%, rata-rata tonton, suka/komentar/subscriber baru, sumber trafik, masih naik atau melandai — dibandingkan video sebelumnya pada umur yang sama.
2. **Video viral/terbaik** (patokan awal Danau Nyos): hook, angka, judul, frame pertama, beat, jam publik yang membuatnya naik, dan apakah polanya masih bekerja. Ulang tipenya dengan topik baru, jangan kloning videonya.
3. **Channel keseluruhan**: penayangan/waktu tonton 28 hari, laju subscriber harian, audiens, sumber trafik, video terjadwal agar tidak tabrakan topik/jam.
4. **Kelayakan monetisasi** (Penghasilan/Earn → Kelayakan: tanggal data, subscriber, jam, Shorts, tingkat awal) dan **Notifikasi Studio** tab Semua, Pencapaian, Ide, Berita, Info terbaru. Sampaikan ke Kings hanya yang berdampak; notifikasi tidak ditandai/dihapus tanpa perintah.
5. **Komentar terakhir** di video terakhir/viral: balas sesuai konteks (haters tegas berkelas, sembunyikan/blokir bila berlebihan), pertanyaan penonton yang bisa jadi topik, komentar tersemat masih relevan.
6. **Uji grid anti-templat**: judul, frame pertama, dan struktur video terakhir tidak boleh terbaca satu templat massal; bila seragam, putaran ini gilir kalimat judul, komposisi frame, atau urutan beat, dan selingi tipe lain.
7. **Kesehatan channel**: teguran/pembatasan, klaim hak cipta, live terjadwal/berjalan. Jangan menghentikan live, jangan mengubah penanda AI atau pengaturan, jangan menekan daftar/terapkan monetisasi tanpa perintah eksplisit Kings.

**Keluaran wajib:** kesimpulan tertulis — format/topik berikutnya dan alasannya, hook dan angka andalan, jam publik, yang diulang dari yang menang, yang dihindari dari yang datar, sisa menuju ambang dan perkiraan kebutuhan produksi dari laju nyata per video (asumsi disebut terang, bukan janji tanggal). Potret bertanggal ditambah (jangan ditimpa) ke `~/workspace/youtube-analisis/kelayakan-monetisasi.md`; catatan audit disimpan bersama paket hook video berikutnya. Bila Studio minta verifikasi login atau data tidak terbaca: laporkan apa adanya, pakai potret terakhir beserta tanggalnya, jangan mengarang angka terkini.

## Gerbang mutu berhenti scroll

Fokus: orang **berhenti scroll** dan **tetap menonton**; subscribe bonus yang menyatu cerita. Skill intinya `shorts_berhenti_scroll`, wajib dibaca di tahap naskah untuk semua tipe Shorts.

- **Tahap 4.5 — gerbang mutu sebelum render:** sesudah naskah tahap 4, buat tiga varian hook dari
  rumus yang digilir, rancang frame pertama tes mute (sudah bergerak, subjek aneh 40–60% frame,
  teks 3–5 kata), peta re-hook 5–7 detik, perubahan visual 1,5–3 detik, payoff + loop tanpa
  outro. Nilai dengan rubrik `shorts_berhenti_scroll`; **minimum 85/100 dan tidak ada kategori
  nol**, di bawah itu perbaiki naskah/visual dulu, jangan render.
- Target berurutan: tetap menonton ≥60% (70% kuat), APV ≥85% durasi dan loop, komentar/bagikan,
  lalu subscribe per 1.000 penayangan sebagai bonus. Ajakan subscribe satu kali menyatu cerita
  di titik puas, tidak sebelum daging pertama, tidak mengarang jadwal seri.
- Paket hook tahap 6 ditambah: rumus hook terpilih, komposisi frame pertama, skor gerbang mutu,
  dan log eksperimen kosong yang diisi sesudah tayang (tetap menonton, APV, penayangan jam
  pertama, subscriber/1.000, satu variabel diubah berikutnya).

## Storytelling wajib di tahap naskah

Skill intinya `storytelling`; tahap 4 berjalan dengan urutan ini untuk semua tipe konten dan tipe baru:

1. **Satu kalimat cerita dulu:** siapa menghadapi taruhan/keanehan apa, pertanyaan apa
   yang hanya terjawab di akhir, pemahaman penonton berubah jadi apa. Bila kalimat ini
   tidak bisa ditulis, sudut topik diperbaiki sebelum naskah, bukan sesudah render.
2. **Pilih rangka dari perpustakaan `storytelling`** (taruhan POV Kisah Investor,
   mekanisme tersembunyi + tugas hitung, versi terkecil 1 menit, peringkat/countdown,
   investigasi misteri, menyeberangi garis, aturan mustahil, pamali dan akibat;
   tambahan Misteri/Perjalanan/Perbandingan/Ranking/Bagaimana-jika berlabel skenario),
   digilir anti-templat; rangka, tokoh, pertanyaan utama, detail yang ditanam, dan
   payoff dicatat di paket hook.
3. **Tulis naskah dengan mesin cerita universal:** tokoh, taruhan sebagai akibat,
   pertanyaan utama terbuka, halangan melawan intuisi, eskalasi bertangga, detail
   ditanam-diingatkan-dibayar, payoff + perubahan. Satu kalimat satu tugas; kalimat
   tanpa tugas dipotong. Baca keras-keras sebelum render; suara pencerita Gadis
   ekspresif, cepat-semangat, jeda dramatis sebelum payoff, tanpa atempo paksa.
4. **Gerbang ganda sebelum render:** gerbang storytelling minimum 85/100 dan tidak ada
   kategori nol (tokoh+taruhan 20, pertanyaan utama 20, eskalasi 20, tanam–bayar 15,
   emosi+kejelasan 15, akhir 10), lalu untuk Shorts gerbang `shorts_berhenti_scroll`
   minimum 85/100 di tahap 4.5. Salah satu gagal = perbaiki naskah/visual, jangan render.
5. **Akhir sesuai format:** Shorts payoff + dilema biner + loop tanpa outro; video
   panjang tiap bab mini-cerita utuh, titik tengah pembalikan, payoff terbesar ditahan,
   outro betah ±20–40 detik (pilihan komentar, subscribe menyatu seri, end screen).
6. **Bedah hasil dari sisi cerita:** titik penonton pergi dicocokkan dengan beat naskah
   (awal tanpa taruhan, tengah fakta sejajar/payoff bocor, akhir tanpa callback),
   satu variabel diubah putaran berikutnya, dicatat di log eksperimen paket hook.

Sambungan per tipe: `geography_videos` tempat jadi tokoh dan garis batas jadi ambang cerita; skill horor/kartun/bloques/Kampung Kompas/Paperwork menjalankan mesin yang sama dengan pemeran dan visual masing-masing.

## Detail Files

- `tools/README-transkrip.md` — cara pakai tool transkrip pembanding viral untuk tahap 4. Buka dengan `muse.read` saat mengambil transkrip atau peta struktur pembanding.
- `~/workspace/custom-skills/yt_produser/references/animasi-mulus.md` — trik render/live mulus dan diagnosa ngelag. Buka dengan `muse.read` saat animasi atau live game ngelag, patah, kedip, atau audio geser.

## Motor vs suku cadang (audit Lobianco Dark, 30 Des 2026)

Sumber audit: https://youtu.be/zpDWrmq5agI (Lobianco Dark, turunan studi
Ethan + jualan alat; yang diambil mekanismenya saja, alat berbayarnya
tidak). Bedah lengkap di
`~/workspace/youtube-analisis/audit-lobianco-motor-video-2026-12-30.md`.

- **Tulis motor dan suku cadang sebelum memilih topik** (tahap 2): motor =
  ketegangan/pertanyaan yang membuat orang klik dan bertahan (paradoks
  tempat, dikurung satu negara, angka melawan tubuh, batas masuk rumah,
  meletus terus tapi tetap ditinggali); suku cadang = tempat/subjek
  konkret yang mengisi motor itu. Kandidat yang hanya daftar fakta tanpa
  motor ditolak walau faktanya menarik — itu pola Bir Tawil/Point Nemo
  tetap menonton rendah, berbanding Tamborasi/Diomede yang motornya
  terasa di badan.
- **Bank motor**: motor terbukti dari video sendiri dan outlier orang
  lain dicatat di `catatan-produser.md`/bank referensi dan dipakai ulang
  dengan suku cadang baru yang beda nyata. Ini bentuk terukur aturan
  Kings: pola menang di-upgrade, bukan diulang; yang diulang motornya,
  yang selalu baru suku cadang dan isinya.
- **Uji cat ulang** (tambahan gerbang anti-templat tahap 4): tanya
  tertulis — penonton video pembanding/terakhir akan merasa sudah pernah
  menonton ini? Mengganti nama tempat/angka yang mirip tanpa mengganti
  pengalaman cerita = cat ulang, tolak dan ganti suku cadangnya.
- **Berburu outlier di riset tahap 1**: saring video Geography/tempat
  aneh sekitar seminggu terakhir, bandingkan penayangan vs subscriber;
  channel kecil dengan video jauh di atas subscriber/median channelnya
  adalah sinyal motor bekerja. Catat motornya, bukan judulnya.
  Persaingan ramai bukan alasan menghindari topik; topik tanpa pesaing
  sama sekali justru dipertanyakan permintaannya.
- **Tiga cek probabilitas sebelum render**: (1) permintaan terbukti ada
  outlier berangka, (2) channel kecil bisa masuk, (3) motor yang sama
  bekerja di minimal dua tempat/channel. Ini probabilitas, bukan
  jaminan; gagal satu menurunkan skor kandidat.
- **Kemasan**: judul menjual bukti/taruhan, thumbnail menjual kesimpulan
  sekitar 3 kata, keduanya tidak mengulang kata yang sama; tetap satu
  subjek raksasa faceless khas Hozin Wate.
- **Alatnya buatan sendiri, gratis** (30 Desember 2026, pertanyaan Kings soal alat
  berbayar Lobianco): `python3 ~/workspace/tools/outlier/outlier.py --simpan ~/workspace/tools/outlier/hasil/`
  — data publik yt-dlp tanpa login/API berbayar, skor outlier dari rasio
  penayangan/subscriber + kecepatan + kecilnya channel, motor terbaca dari
  pola judul, keluaran tabel Markdown. Dokumentasi `~/workspace/tools/outlier/README.md`.


## Patokan INVOICE INDONESIA (ditetapkan Kings 30 Desember 2026)

Kings: "nah ini sekarang bisa ini di jadikan patokan" untuk
https://youtube.com/@invoiceindonesia. Bedah lengkap:
`~/workspace/youtube-analisis/bedah-invoice-indonesia-patokan-2026-12-30.md`.
Data 30 Des 2026: 1,77 jt subs, 630 long + 27 Shorts, sejak ±Mar 2020,
total ±235 jt tayang long, median 173 rb/video (40 terbaru median
86,5 rb), durasi median 15 menit, upload tiap 2–3 hari.

Yang ditiru (struktur/motor, bukan isi/judul/kalimat):

1. **Motor pertanyaan paradoks tempat**, utamanya sudut Indonesia:
   "Mengapa [tempat Indonesia] aneh?", kekosongan di peta, tetangga
   terlupakan, bencana jadi kekayaan, dulu raksasa sekarang apa.
   Sudut Indonesia median-nya mengalahkan topik dunia umum di data
   mereka sendiri (100 rb vs 67 rb, 40 video terbaru).
2. **Angka pembanding terasa di badan** di judul (Krakatau 8,81 jt:
   "30.000 kali bom Hiroshima"), bukan angka mentah.
3. **Thumbnail peta satelit subjek raksasa + chip 2–4 kata pertanyaan**,
   panah/garis rute, label lokasi kecil, tidak mengulang judul —
   menyatu dengan gaya Semeru Hozin Wate.
4. **Long satu topik dalam**: pertanyaan dibuka di awal, jawaban dibayar
   bertahap; durasi naik bertahap 6 → 8–10 menit bila retensi menahan.
5. **Topik evergreen + ritme konsisten**; katalog lama terus bekerja.
6. **Median = patokan normal** yang dinaikkan bertahap, bukan viral.

Tidak ditiru: durasi 15 menit langsung, mengabaikan Shorts (Shorts
Hozin Wate mesin penemuan), topik dunia tanpa sudut Indonesia,
clickbait orang, footage stok pihak lain.

**Auto-apply teknik INVOICE (perintah Kings 30 Des 2026):** semua
tekniknya yang bisa diterapkan sudah dibedah mendalam (transkrip 4
video + frame + metadata; `~/workspace/youtube-analisis/teknik-invoice-indonesia-2026-12-30.md`)
dan dijadikan skill **`invoice_indonesia_teknik`**
(`~/workspace/custom-skills/invoice_indonesia_teknik/SKILL.md`).
Setiap produksi Shorts maupun long **wajib** membaca dan melewati
checklist skill itu sebelum render (ide paradoks peta, hook kontras,
storytelling multi-faktor, storyboard peta berlabel, edit/thumbnail,
pembawaan), di samping gerbang ganda 85. Teknik yang tidak cocok
untuk topik itu alasannya ditulis di paket hook, bukan dilewati
diam-diam.
