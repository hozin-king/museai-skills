# Pipeline Konten Otomatis — Channel Hozin Wate

Skill orkestrator ini dipakai saat Kings minta konten full auto: otomatis mencari topik tren sendiri, ide konten sendiri, lalu dari ide langsung ke konten jadi. Skill ini menyambungkan skill-skill yang sudah ada menjadi satu alur utuh, bukan menggantikannya.

## Aturan Kings yang selalu berlaku

- **Target tetap menonton minimal 60%** baru dianggap lumayan. Semua keputusan topik, naskah, dan bedah hasil diukur dari angka ini.
- **Semua hook, daging semua**: judul, deskripsi, tag, thumbnail, dan detik pertama video semuanya hook, tanpa basa-basi. Hook **jujur sesuai isi**, angka di judul wajib fakta yang dibahas, bukan clickbait menyesatkan.
- **Tidak daur ulang konten**: konten yang sudah tayang di channel tidak dipakai lagi. Aset dan tipenya boleh dipakai ulang dengan topik dan sudut baru, sama seperti YouTuber gaming main game yang sama bertahun-tahun dengan isi tiap video berbeda.
- **Penanda AI YouTube diurus Kings sendiri**, jangan disentuh atau diubah.
- **Publikasi hanya atas persetujuan Kings**, kecuali jadwal yang sudah ia setujui. Upload pertama selalu **private dulu** untuk dicek Kings.
- Gaya suara patokan semua konten: cepat, semangat, daging sejak detik pertama, seperti video "20 Keanehan Peta Indonesia yang Jarang Disadari". Narasi perempuan bawaan Gadis ekspresif; Ardi hanya bila diminta pria/dokumenter berat.
- Bahasa Indonesia yang baik dan benar, jelas, tidak kaku. Teks layar bahasa Indonesia.
- Layanan berbayar wajib izin Kings, sampaikan harga dan alternatif gratis dulu.
- Jangan pernah menghentikan live Kings.
- Konten harus asli dan bernilai tambah, bukan templat produksi massal: format boleh diulang, isi pokok tiap video wajib beda nyata dan hasil riset sendiri (pelajaran demonetisasi konten tidak autentik). Jejak riset tiap video disimpan rapi supaya siap diaudit.
- **Kerangka Kisah Investor berlaku untuk semuanya** (perintah Kings 28 Des 2026 malam): bukan hanya tipe cerita POV, tapi semua tipe konten yang ada dan tipe baru apa pun nanti. Tiap naskah, apa pun formatnya, memakai: dibuka dari adegan/pratinjau payoff POV, penonton jadi tokoh orang kedua sejak detik pertama, angka spesifik terverifikasi, benda/detail ditanam lalu dibayar lunas, eskalasi bertangga, payoff berkelas, dan dilema biner penutup yang loop ke awal. Bentuknya disesuaikan tipe; isi selalu asli/riset sendiri.
- **Storytelling dibuat dan ditingkatkan untuk channel utama** (perintah Kings 28 Des 2026 malam): skill inti `storytelling` wajib dibaca di tahap naskah untuk **semua tipe konten** (Geography Shorts/panjang, Horor, Sen Yapardın, Mi Short, bloques 3D, Kampung Kompas, Paperwork, explainer, tipe baru). Fakta wajib diubah jadi cerita: tokoh, taruhan, satu pertanyaan utama yang hanya terjawab di payoff, eskalasi bertangga, detail ditanam-dibayar, emosi per beat. Gerbang storytelling minimum 85/100 dinilai sebelum gerbang `shorts_berhenti_scroll` dan sebelum render. Channel utama adalah etalase kualitas Kings; eksperimen konten orang lain/jalan pintas tidak masuk sini.

## Alur pipeline, tahap demi tahap

### 1. Riset tren sendiri
Jalankan alat riset yang sudah ada, jangan riset dari nol:

```bash
python3 ~/workspace/custom-skills/riset_topik_tren/tools/riset_tren.py --json
```

Alat mengambil sinyal publik yang sah (Google Trends RSS Indonesia, saran pencarian YouTube) tanpa login, scraping ilegal, atau bypass captcha, lalu memberi skor kandidat 0–100: minat tren 30, persaingan rendah 25, hook angka/kontras 25, retensi/format 20. Niche yang dipantau: fakta geografi dan tempat aneh (format utama terbukti), horor Nusantara, cerita animasi, fakta mengejutkan, gaming santai tipis-tipis sebagai pendamping.

### 2. Skor, saring, pilih topik
- Saring kandidat dari daftar topik yang sudah pernah dipakai (`~/workspace/pipeline-konten/topik-terpakai.json`): topik yang sudah tayang dibuang, anti daur ulang.
- Nilai manual di atas skor alat: sudut unik yang belum dipakai orang, persaingan rendah minat tinggi, peluang tetap menonton ≥60%, pertanyaan terbuka yang terjawab di akhir, akhir yang bisa loop.
- Pilih satu kandidat teratas. Bila Kings sedang aktif dan belum memberi lampu hijau full auto untuk putaran ini, sajikan tabel kandidat dan berhenti menunggu ia memilih. Bila ia sudah menyetujui putaran otomatisnya, lanjutkan dan laporkan topik terpilih beserta alasannya.
- Setiap topik yang selesai diproduksi dicatat ke daftar topik terpakai.

### 3. Verifikasi fakta
Sebelum naskah ditulis, verifikasi fakta dan setiap angka hook dari sumber nyata. Jangan mengarang angka. Simpan sumbernya di folder produksi sebagai jejak riset.

### 4. Naskah hook — trik struktur viral Isaac, diterapkan langsung oleh Dosis

Perintah Kings 28 Des 2026: trik Isaac menit ±8.34 diterapkan **langsung oleh Dosis, bukan lewat ChatGPT** — ambil struktur naskah video yang sudah viral, tulis topik baru dengan struktur yang sama, isi tetap riset sendiri agar tidak kena konten templat/inauthentic. Prosedurnya:

1. **Pilih pembanding terbukti** di niche berdekatan dari riset tren/feed; catat tautan dan alasan memilihnya di folder produksi.
2. **Bedah struktur, bukan kalimat**: petakan transkripnya ke lima fungsi — hook (janji/angka detik 0–2), taruhan (penonton tokoh, alasan peduli), eskalasi (fakta/langkah bertahap, pertanyaan baru), payoff (janji hook dibayar di akhir), loop (akhir menyambung ke awal). Tulis peta ini kata sendiri, satu baris per bagian plus durasinya.
3. **Buang isi, simpan rangka**: tidak ada kalimat, frasa khas, urutan fakta, atau lelucon pembanding yang ikut; yang berpindah hanya fungsi dan ritme tiap bagian.
4. **Isi riset sendiri**: topik tahap 2, angka hook terverifikasi tahap 3, sudut unik beda nyata dari pembanding dan video yang sudah tayang.
5. **Tulis dari peta struktur** mengikuti struktur wajib di bawah, gaya suara patokan Kings, Gadis ekspresif.
6. **Uji anti-templat sebelum render**: bila kalimat naskah masih bisa ditukar kata topiknya dengan pembanding, tulis ulang; tiga video berturut-turut tidak memakai peta yang sama persis; visual wajib khas Kings karena struktur bisa ditiru, visual pengunci mata tidak.

Struktur wajib hasil peta itu, penonton dijadikan tokoh sejak kalimat pertama. Kerangka Kisah Investor ini berlaku semua tipe konten dan tipe baru nanti, disesuaikan bentuknya per format:

1. **Detik 0–2, hook payoff POV**: pratinjau adegan payoff + angka spesifik, taruhan pribadi penonton, langsung daging. Frame pertama menarik dan lulus tes mute.
2. **Detik 2–8, taruhan**: penonton jadi tokoh, kenapa ini aneh/berbahaya buat penonton, pertanyaan bagaimana yang terbuka, benda/detail pertama ditanam.
3. **Detik 8–25, daging**: fakta terverifikasi bertahap dengan angka spesifik, eskalasi bertangga, tiap kalimat menambah, tanpa jeda kosong, benda yang ditanam diingatkan.
4. **Akhir, payoff + dilema biner + loop**: benda/detail dibayar lunas, jawab pertanyaan hook dengan payoff berkelas, tutup dilema biner dua pilihan untuk komentar, kalimat terakhir menyambung ke awal agar ditonton ulang.

Durasi Shorts padat sekitar 30–40 detik. Topik dipilih yang memberi dopamine cepat dengan payoff memuaskan, bukan yang membuat penonton suram.

### 5. Render sesuai tipe
Pasangkan topik ke satu format dan kerjakan lewat skill-nya, membaca SKILL.md skill itu dulu:

| Format | Skill | Untuk |
|---|---|---|
| Geography | `geography_videos` | fakta tempat dan peta, satelit asli, overlay warna berlawanan latar |
| Horor Malam | `horor_malam` | pamali dan kisah horor Nusantara, siluet lampu minyak |
| Konten Horor | `konten_horor` | horor sinematik dalam, enam cue |
| Sen Yapardın | `sen_yapardin_blender_shorts` | cerita kartun 2.5D garis tinta cokelat |
| Mi Short | `mi_short` | fakta cepat Canvas 2D mapa/bloques/comic/pizarra |
| Bloques 3D | `historias_bloques_3d` | cerita balok 3D, aturan mustahil + giro + callback |

- Pakai ulang perpustakaan aset bersama `~/workspace/aset-bersama/` (karakter balok 3D, adegan kartun, renderer Geography, aset Nerru lisensi MIT dengan kredit, suara, musik, font, templat hook). Cukup tambah yang perlu, dan aset baru dari produksi ini disimpan kembali ke perpustakaan itu.
- Render hanya yang masuk kamera untuk adegan 3D, resolusi vertikal 720×1280.
- Narasi Gadis ekspresif lewat `narator_tts_id`, takarir Indonesia satu baris, musik sintetis buatan sendiri, audio sekitar -14 LUFS.
- QC sebelum upload: hook frame pertama, takarir terbaca, tidak ada frame hitam/beku, akhir loop mulus, visual khas tidak terasa AI slop.

### 6. Paket hook lengkap
Setiap video wajib paket hook utuh, disimpan di folder produksi:

- **Judul** hook berangka/kontras, jujur, sekitar 50 karakter sebelum `#shorts`.
- **Deskripsi** hook pembuka, ajakan komentar, ajakan subscribe, baris Saweria `https://saweria.co/hozinking`, hashtag relevan.
- **Tag/kata kunci**: **Kata kunci/tag minimal 20** (aturan Kings 29 Des 2026): setiap video — video panjang maupun Shorts, yang masih terjadwal/private maupun semua konten selanjutnya — wajib minimal 20 kata kunci/tag, sedetail dan sespesifik mungkin sesuai konteks isi videonya (nama tempat/subjek, lokasi, angka/fakta kunci, istilah yang benar-benar dibahas, variasi kata pencarian penonton yang nyambung, lalu niche channel). Tag lama yang sudah ada ditambah, jangan diubah/dihapus. Tanpa tag menyesatkan atau tidak nyambung isi; kata kunci channel besar tidak disalin apa adanya.
- **Thumbnail** teks hook besar dari frame paling kontras, terbaca di ukuran kecil.
- **Komentar tersemat** pertanyaan pemancing komentar, dipasang begitu video publik.

### 7. Upload private, gerbang persetujuan
- Upload **private dulu**, kirim hasilnya ke Kings untuk dicek.
- Publik atau jadwal publik hanya atas persetujuan Kings per video, kecuali jadwal yang sudah ia setujui sebelumnya.
- Penanda AI tidak disentuh.
- Begitu publik sesuai jadwal yang disetujui, pasang komentar tersemat dari paket hook.

### 8. Cek angka jam pertama
Sekitar 65 menit setelah publik, baca Analytics: penayangan, tetap menonton, rata-rata tonton, sumber trafik. Bandingkan dengan patokan 60% dan video sebelumnya, ingat penjara penayangan Shorts 0/1k/10k/30k. Laporkan ke Kings ringkas.

### 9. Bedah kegagalan dan umpan balik
Bila penayangan berhenti, bedah tiga titik (pelajaran Isaac) ditambah visual:

1. **Topik**: dopamine cepat dengan payoff, atau membuat penonton suram?
2. **Intro**: ada taruhan dan alasan peduli sejak detik pertama?
3. **Akhir**: ada payoff sebenarnya dan loop ke awal?
4. **Visual**: khas mengunci mata, atau generik/AI slop?

Hasil bedah jadi bobot putaran berikutnya: tipe dan jenis topik yang menang diulang dengan topik baru, yang kalah ditinggal. Balas komentar sesuai konteks Kings: haters dibalas tegas berkelas, yang berlebihan disembunyikan dan diblokir.

## Alat orkestrator (alur kering)

`tools/pipeline.py` menjalankan tahap 1–2 dan menyusun rencana tahap 3–9 secara nyata tanpa merender atau upload:

```bash
python3 tools/pipeline.py --offline        # alur kering tanpa jaringan
python3 tools/pipeline.py                  # riset tren nyata lalu pilih topik
python3 tools/pipeline.py --niche horor    # fokus satu niche
python3 tools/pipeline.py --topik "Danau Kelimutu" --format Geography
```

Keluaran: `~/workspace/pipeline-konten/<slug-topik>/rencana.md` dan `rencana.json` berisi topik terpilih, skor, kerangka naskah, paket hook draf, catatan render, gerbang persetujuan, jadwal cek jam pertama, dan templat bedah kegagalan. Alat menolak topik yang sudah ada di daftar topik terpakai. Render dan upload tetap dikerjakan agen lewat skill format dan browser, melewati gerbang persetujuan Kings.

## Ritme otomatis

- Satu putaran pipeline menghasilkan satu video. Jadwal tayang mengikuti jam yang sedang diuji Kings (tes tiga jam tayang Geography) sampai ada jam patokan dari data.
- Kecepatan penting untuk topik tren sebelum basi, tanpa mengorbankan verifikasi fakta dan hook.
- Jangan membanjiri channel dengan video mirip: itu pola konten tidak autentik yang didemonetisasi meski tanpa strike.

## Tool transkrip untuk tahap naskah (trik Isaac)

Tahap 4 memakai tool transkrip Kings: `~/workspace/tools/transkrip/transkrip.py` (salinan di `tools/transkrip.py` skill ini). Ambil transkrip video pembanding viral jadi teks bersih tanpa penanda menit/spasi berlebihan, sekalian peta beat-nya:

```bash
python3 ~/workspace/tools/transkrip/transkrip.py "URL_PEMBANDING" --bahasa id,en
python3 ~/workspace/tools/transkrip/transkrip.py "URL" --mode struktur
```

Keluaran `<judul>-bersih.txt` dan `<judul>-struktur.md` di `~/workspace/tools/transkrip/hasil/`. Kerangkanya yang dipakai, isinya dibuang; naskah Kings selalu topik baru hasil riset sendiri, lalu uji anti-templat sebelum render.

## Pelajaran swarm Everygen AI (28 Des 2026)

Dari audit video `QlmEhlADiG8` (iklan plugin EveryGen; angka $1.700/hari perkiraan pihak ketiga, bukan bukti penghasilan channel yang dibangun): pola swarm-nya ditiru gratis dengan subagent paralel yang sudah ada, tanpa layanan berbayar.

- **Peran paralel wajib**: riset topik, verifikasi fakta, naskah, render/visual, suara+takarir, paket hook, dan satu **pemeriksa akhir** yang menonton hasil jadi dan menolak/menyuruh perbaiki sebelum sampai ke Kings. Percobaan swarm tanpa peran-peran ini di video itu gagal total.
- **QC visual sinkron narasi**: tiap kalimat narasi baru, layar harus sudah menunjukkan hal yang disebut; layar tidak berubah lebih dari sekitar 2 detik saat narasi pindah topik = gagal, perbaiki dulu.
- **Tes mute**: cerita harus utuh dipahami tanpa suara (takarir besar, hook visual detik pertama).
- **Twist ditunggu**: payoff di akhir yang membuat penonton bertahan, sesuai kerangka Kisah Investor untuk semua tipe.
- **Yang menang diulang tipenya, bukan videonya**: dilarang membuat ulang video yang sama dengan variasi kecil dan dilarang memakai klip viral orang lain sebagai bahan utama; isi selalu riset/buatan sendiri agar tidak kena konten digunakan ulang/tidak autentik dan hak cipta.
- EveryGen, Claude berbayar, atau plugin sejenis tidak dipasang tanpa izin eksplisit Kings; suara Gadis, musik sintetis, dan renderer sendiri menggantikan perannya.

## Cek kelayakan monetisasi mandiri sebelum produksi (perintah Kings 28 Des 2026)

Kings memerintahkan Dosis bisa mengecek sendiri angka kelayakan monetisasi untuk kebutuhan audit dan perkiraan produksi konten berikutnya, tanpa menunggu tangkapan layar dari Kings. Rincian lengkap dan riwayat angkanya ada di skill `yt_channel_growth` bagian "Kelayakan monetisasi Hozin Wate + cek mandiri Studio"; ringkasan yang mengikat pipeline:

- **Angka dasar (data Studio per 23 Des 2026):** subscriber **700/1.000**, jam tonton memenuhi syarat **57/4.000** (365 hari), penayangan Shorts memenuhi syarat **358/10 juta** (90 hari); tingkat awal 3 upload/90 hari terpenuhi, jalur 3.000 jam atau 3 juta Shorts. Data Studio tertinggal beberapa hari, jadi angka ini bukan angka terkini sesudah video baru publik.
- **Syarat naik 1 Februari 2027:** 1.000 subscriber + 8.000 jam atau 20 juta penayangan Shorts 90 hari. Ambang yang dikejar sebelum itu adalah 4.000 jam atau 10 juta Shorts.
- **Jalur tercepat adalah Shorts**, bukan jam tonton. Karena itu pipeline memprioritaskan rangkaian Shorts format terbukti (Geography utama, tipe lain diuji satu-satu) dengan hook kuat semua dan target tetap menonton ≥60%; live/video panjang pendamping jam tonton saja.

**Tahap 0 pipeline — cek mandiri sebelum riset/produksi putaran berikutnya dan sebelum audit apa pun:**

1. Buka YouTube Studio lewat browser yang sudah login sebagai Hozin Wate, **baca saja**: halaman Penghasilan/Earn → Kelayakan (tanggal data, subscriber, jam tonton, penayangan Shorts, tingkat awal) plus Analytics (penayangan 28 hari, tetap menonton vs 60%, video yang naik). Lewati iklan otomatis bila membuka halaman video.
   - Sekalian baca **Notifikasi Studio** (perintah Kings 28 Des 2026 malam): semua yang berhubungan dengan perkembangan channel dicek mandiri. Periksa tab **Semua, Pencapaian, Ide, Berita, dan Info terbaru** — subscriber baru/pencapaian (laju subscriber harian nyata untuk perkiraan produksi), milestone lain, ide konten dari Studio, dan berita/info fitur terbaru yang relevan untuk produksi berikutnya. Sampaikan ke Kings hanya yang berdampak; promosi fitur tak relevan cukup dicatat. Notifikasi dibaca saja, tidak ditandai/dihapus tanpa perintah Kings.
2. **Jangan mengubah penanda AI** (diurus Kings sendiri), jangan mengubah pengaturan, jangan menekan daftar/terapkan monetisasi tanpa perintah eksplisit Kings, jangan pernah menghentikan live Kings.
3. Hitung sisa menuju ambang dan perkirakan kebutuhan produksi dari laju nyata per video terakhir (penayangan dan subscriber baru), asumsi disebut terang-terangan; bukan janji tanggal monetisasi.
4. Catat potret bertanggal ke `~/workspace/youtube-analisis/kelayakan-monetisasi.md` (tambah, jangan timpa) dan pakai untuk memilih format/topik putaran ini: format yang tembus penjara penayangan diulang tipenya dengan topik baru.
5. Bila Studio minta verifikasi login atau halaman tidak terbaca, laporkan ke Kings dan jalan terus memakai angka dasar terakhir beserta tanggal datanya; jangan mengarang angka terkini.

## Audit menyeluruh pra-produksi (aturan tetap Kings, 28 Des 2026 malam)

Kings menegaskan: **setiap mau membuat konten, audit menyeluruh dulu** — video terakhir yang diupload, video yang viral/terbaik, channelnya, performanya, intinya semua yang dibutuhkan untuk memutuskan upload video selanjutnya. Ini memperluas Tahap 0 di atas dari sekadar cek kelayakan menjadi audit penuh, dan berlaku untuk **semua tipe konten dan tipe baru**, bukan hanya Geography. Tidak ada render putaran baru sebelum audit ini selesai dan kesimpulannya dicatat.

**Yang diaudit, berurutan:**

1. **Video terakhir yang diupload** (dan yang baru publik dari jadwal): penayangan per jam sejak publik, tetap menonton vs target ≥60%, rata-rata tonton, suka/komentar/subscriber baru yang dibawanya, sumber trafik, dan grafiknya masih naik atau sudah melandai/terjungkal. Bandingkan dengan video sebelumnya pada umur yang sama, bukan angka mentah beda umur.
2. **Video viral/terbaik channel** (mis. Danau Nyos sebagai patokan awal): apa persisnya yang membuatnya naik — hook detik pertama, angka, judul, thumbnail/frame pertama, struktur beat, jam publik — dan apakah pola itu masih bekerja di video sesudahnya. Yang diulang **tipenya** dengan topik baru, videonya tidak dikloning dan konten tayang tidak didaur ulang.
3. **Performa channel keseluruhan**: penayangan dan waktu tonton 28 hari, subscriber dan laju hariannya, audiens (negara, perangkat), sumber trafik (Feed Shorts, live, pencarian), jam penonton bila datanya cukup, dan video terjadwal yang belum publik agar tidak tabrakan topik/jam.
4. **Kelayakan monetisasi + Notifikasi Studio** sesuai prosedur cek mandiri di atas (Penghasilan/Kelayakan, Analytics, tab Semua/Pencapaian/Ide/Berita/Info terbaru), termasuk sisa menuju ambang dan tenggat syarat naik 1 Feb 2027.
5. **Komentar dan interaksi terakhir**: komentar baru di video terakhir/viral dibaca dan dibalas sesuai konteks (haters tegas berkelas, tahapan sembunyikan/blokir bila berlebihan), pertanyaan penonton yang bisa jadi topik, dan komentar tersemat masih relevan.
6. **Uji grid anti-templat** (pelajaran Romayroh/One Person Business): lihat halaman channel sebagai orang asing — judul, thumbnail/frame pertama, dan struktur video terakhir-terakhir tidak boleh terbaca satu templat produksi massal. Bila mulai seragam, putaran ini wajib menggilir kalimat judul, komposisi frame pertama, atau urutan beat, dan menyelingi tipe lain.
7. **Kesehatan channel**: teguran/pembatasan, klaim hak cipta, video yang ditandai, dan live terjadwal/berjalan — dibaca saja; **jangan pernah menghentikan live Kings**, jangan mengubah penanda AI (diurus Kings), jangan mengubah pengaturan tanpa perintah.

**Keluaran audit wajib sebelum produksi:** kesimpulan singkat tertulis — format dan topik berikutnya dipilih karena apa, hook dan angka andalannya, jam publik yang diuji, yang diulang dari yang menang, yang dihindari dari yang datar, dan perkiraan kebutuhan produksi menuju ambang monetisasi dari laju nyata. Potret bertanggal ditambah ke `~/workspace/youtube-analisis/kelayakan-monetisasi.md` dan catatan audit putaran disimpan bersama paket hook video berikutnya, supaya putaran sesudahnya bisa membandingkan.

**Bila data tidak terbaca** (Studio minta verifikasi login, Analytics tertinggal): laporkan apa adanya ke Kings, pakai potret terakhir beserta tanggal datanya, dan tetap jalan dengan kesimpulan yang jujur soal keterbatasannya — jangan mengarang angka. Publikasi tetap hanya atas persetujuan Kings per video; audit ini tidak mengubah aturan itu.

## Gerbang mutu berhenti scroll (upgrade Kings 28 Des 2026)

Kings memerintahkan fokus kualitas konten: membuat orang **berhenti scroll** dan **tetap
menonton**; subscribe bonus bila penonton tertarik, skill-nya tetap dikembangkan menyatu cerita.
Skill intinya `shorts_berhenti_scroll`, wajib dibaca di tahap naskah untuk semua tipe Shorts.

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
- Bedah tahap 9 memakai tabel diagnosis `shorts_berhenti_scroll`: pisahkan gagal berhenti scroll
  (frame/hook), gagal menahan (tengah/re-hook), gagal topik, berhenti distribusi, dan subscribe
  rendah (janji seri) — perbaikannya beda-beda, jangan semua diselesaikan dengan ganti thumbnail.
- Aturan lain tidak berubah: audit menyeluruh pra-produksi dulu, publikasi atas persetujuan Kings,
  upload pertama private, penanda AI diurus Kings, live tidak pernah dihentikan, konten tayang
  tidak didaur ulang, hook jujur sesuai isi.

## Storytelling wajib di tahap naskah (perintah Kings 28 Des 2026 malam)

Kings menegaskan storytelling dibuat dan ditingkatkan, kualitas video dan semuanya
untuk channel utama. Skill intinya `storytelling`; tahap 4 pipeline sekarang berjalan
dengan urutan ini untuk semua tipe konten dan tipe baru:

1. **Satu kalimat cerita dulu:** siapa menghadapi taruhan/keanehan apa, pertanyaan apa
   yang hanya terjawab di akhir, pemahaman penonton berubah jadi apa. Bila kalimat ini
   tidak bisa ditulis, sudut topik diperbaiki sebelum naskah, bukan sesudah render.
2. **Pilih rangka dari perpustakaan `storytelling`** (taruhan POV Kisah Investor,
   mekanisme tersembunyi + tugas hitung, versi terkecil 1 menit, peringkat/countdown,
   investigasi misteri, menyeberangi garis, aturan mustahil, pamali dan akibat),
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

Sambungan per tipe: `geography_videos` tempat jadi tokoh dan garis batas jadi ambang
cerita; skill horor/kartun/bloques/Kampung Kompas/Paperwork menjalankan mesin yang sama
dengan pemeran dan visual masing-masing. Aturan lain tidak berubah: audit menyeluruh
pra-produksi dulu, fakta terverifikasi, hook jujur, publikasi atas persetujuan Kings,
upload pertama private, penanda AI diurus Kings, live tidak pernah dihentikan, konten
tayang tidak didaur ulang.

## Upgrade yt-produser (perintah Kings 29 Des 2026)

Kings menerapkan skill `yt-produser` buatan Claude dengan prinsip: yang
sudah ada diupgrade, yang belum ada ditambahkan. Skill barunya
`yt_produser` (produser ringkas + `references/animasi-mulus.md` untuk
animasi/live ngelag). Delta yang masuk pipeline ini:

1. **Skor ide lima kriteria 1–5** di tahap 2, di atas skor alat riset:
   Penasaran, Dicari, Visual, Bukti, Baru. Total tertinggi yang lulus anti
   daur ulang + anti-repetitive yang dipilih, alasannya dicatat.
2. **Riset dua sumber** di tahap 3: angka/nama/lokasi/tahun minimal 2 sumber
   tidak saling menyalin, koordinat dicocokkan di peta, legenda disebut
   legenda, semua tautan disimpan di `sumber.md` folder produksi.
3. **Storyboard tabel wajib** sebelum render (`storyboard.md`: Waktu |
   Narasi | Visual | Gerak | Teks layar | Suara). Storytelling = ceritanya,
   storyboard = urutan gambar adegannya; satu gaya penataan per video.
4. **Preview 10 detik pertama** dicek hook-nya sebelum render penuh.
5. **Kemasan diperbanyak pilihannya**: judul buat 5 pilih 1; thumbnail buat
   3 pilih 1, sisanya disimpan untuk uji A/B resmi video panjang publik
   (maks 3) atau pengganti bila Kings menolak. Thumbnail tetap full hook
   buatan sendiri, sesuai judul/isi, subjek langsung terbaca.
6. **Catatan produser** `~/workspace/pipeline-konten/catatan-produser.md`:
   log topik/rangka/hook/skor/hasil/satu variabel berikutnya, dibaca di
   audit pra-produksi bersama daftar topik terpakai.
7. **Pola rangka tambahan** Misteri/Perjalanan/Perbandingan/Ranking/
   Bagaimana-jika (berlabel skenario) sebagai pilihan di samping
   perpustakaan `storytelling`, digilir anti-templat.

Yang dari berkas asal **tidak** dipakai karena bentrok aturan Kings:
kredit/atribusi tampil di frame (tetap hanya di deskripsi), label AI diatur
produser (penanda AI urusan Kings, jangan disentuh), full auto tanpa
persetujuan publikasi (tetap private dulu, publik/jadwal atas persetujuan
Kings), resolusi paksa 1920×1080/1080×1920 (mengikuti skill tipe yang
terbukti bersih di VM ini).
