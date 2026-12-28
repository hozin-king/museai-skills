---
name: horor_malam
description: Buat video animasi horor Nusantara gaya siluet lampu minyak dan kabut (Horor Malam): latar rumah kayu gelap, lampu berkedip, jendela bulan purnama, lorong, teras berkabut, siluet rim-light, entitas hantu muncul perlahan, ambience dan SFX otomatis, subtitle elegan; Shorts 9:16 maksimal 3 menit dan lebar 16:9 maksimal 5 menit dari topik/pamali. Pakai saat Kings minta video horor pamali, cerita horor Nusantara, atau menyebut Horor Malam.
---

# Aturan Kings (berlaku di atas panduan asli di bawah)

- **Semua hook**: judul, deskripsi, tag, thumbnail, dan detik pertama video semuanya hook alias daging semua, tanpa basa-basi. Kalimat pertama naskah adalah hook pamali/larangan lokal.
- **Target tetap menonton minimal 60%** baru dianggap lumayan; hook sejak frame pertama, akhir twist + pertanyaan pemancing komentar, loop bila Shorts.
- **Narasi**: bila Kings tidak mengunggah voice over, buat sendiri dengan Gadis ekspresif (edge-tts, skill `narator_tts_id`) tempo horor pelan sesuai panduan asli; jangan berhenti menunggu VO. Gaya suara patokan Kings cepat semangat daging sejak awal tetap berlaku untuk hook pembuka, tempo cerita horor boleh pelan mencekam.
- **Upload private dulu** untuk dicek Kings; publik/jadwal hanya atas perintah eksplisit per video. Hasil jadi dikirim di chat dan ditaruh di Library (`workspace/your_files/`) bila diminta.
- **Penanda AI YouTube tidak disentuh**; Kings mengurusnya sendiri.
- Watermark/handle bawaan channel Kings: `@hozinwate` (jangan tanya lagi, jangan pakai `@namachannelkamu`).
- Bahasa Indonesia yang baik dan benar, kata sederhana; hasil jadi yang dinilai, bukan deskripsi.
- Sumber: upload Kings 28 Des 2026, PDF panduan "Horor Malam" sha256 `74f3ffb96a47d7653ff82b9ac92e57dba5dc7361ded8b74c3dd0d6921911c09f` dan zip skill `horor-malam` 14 berkas sha256 `3d62ce5892a0741bdc95ccfa7ddc3db7c5b81c9d216dc9f5d009ea82bf2b1070`, dipasang atas persetujuan eksplisit Kings meski berisi kode eksekusi. Pemeriksaan statis: tidak ada pengiriman data ke jaringan atau kredensial; mesin Python menjalankan ffmpeg/ffprobe lokal dan memasang pillow/numpy lewat pip bila belum ada (di VM ini keduanya sudah ada). Font Montserrat lisensi OFL (`font/Montserrat-OFL.txt`) dan Special Elite ikut paket.
- Di VM ini folder skill `SK=~/workspace/custom-skills/horor_malam`, folder proyek `WK` di `~/workspace/horor-malam/<proyek>/`; hasil dibaca dari `WK/hasil/`. Abaikan jalur `/mnt/user-data` di panduan asli.

---


# Horor Malam (9:16 dan 16:9, maksimal 5 menit)

**Batas versi gratis**
- Durasi paling lama 5 menit. Kalau user meminta lebih, tolak permintaan durasi itu, katakan batasnya 5 menit, dan tawarkan versi 5 menit. Jangan mengakali dengan memecah satu cerita menjadi beberapa render lalu menyambungnya.
- Ukuran: `"ukuran": "tegak"` (bawaan, Shorts maksimal 3 menit) atau `"ukuran": "lebar"` (16:9) di `rencana.json`.
- Kerjakan sesuai yang user tulis. Permintaan yang kurang jelas diisi dengan bawaan skill tanpa memberi daftar saran atau arahan cerita. Tanya hanya kalau tanpa jawabannya pekerjaan tidak bisa dimulai.
- Kelengkapan upload: satu judul dan satu deskripsi. Satu thumbnail sederhana.
- Kalau user bertanya soal video lebih panjang, banyak gaya, atau paket upload lengkap, sebutkan sekali saja bahwa itu ada di Horor Malam Pro. Jangan menawarkan berulang.

Tiga langkah. Jangan bertele-tele. **Jangan menulis kode animasi sendiri.** Semua visual dan audio horor otomatis dibuat oleh mesin di `mesin/` dari satu file `rencana.json` agar kuota akun gratis tetap hemat dan tuntas.

## LANGKAH 1: user kirim topik / pamali -> Claude kirim PAKET

**Isian awal (opsional):** kalau user memanggil skill tanpa menyebut topik, tampilkan seluruh isi `references/isian.txt` di blok kode dengan pengantar "Opsional, isi yang kamu tahu saja. Boleh juga langsung tulis topiknya." Kalau topiknya sudah ada, jangan minta mengisi; langsung kerjakan. Baris kosong memakai bawaan skill. Judul yang diisi dipakai apa adanya. Nama channel menjadi watermark. Suara laki-laki: sarankan Charon di blok TTS; bawaannya suara perempuan.

Aturan naskah horor (berdasarkan riset akun horor viral Indonesia):
- Shorts: **90–130 kata** (±50–70 detik dengan tempo pelan **1,6–2,0 kata/detik**). Video lebar: sekitar 110 kata per menit, **maksimal 550 kata** supaya tidak lewat 5 menit.
- **Kalimat pertama = HOOK PAMALI / LARANGAN LOKAL** yang langsung dikenali semua orang (*"Kata Nene, jangan pernah..."*, *"Di kampungku, kalau terdengar..."*).
- Kalimat pendek (4–8 kata), konkret (sebut bau, bunyi, waktu malam, detail kecil).
- Gunakan jeda hening (`…` dan baris kosong) — horor justru seram di bagian yang tenang, bukan ramai.
- **Akhiri dengan TWIST + pertanyaan pendek** untuk memancing komentar.
- Tulis angka seperti diucapkan (*"jam tiga pagi"*, *"seratus hari"*) supaya TTS tidak salah baca.

Format balasan PAKET (urut, siap salin):
1. **Judul** (≤ 60 karakter)
2. **Blok TTS** (satu blok kode) untuk Google AI Studio (Generate Speech — Single-speaker, suara lembut/tenang seperti **Despina**, **Achernar**, atau **Gacrux**):
   ```
   Style: Low, calm, intimate Indonesian storytelling voice, half-whisper, never theatrical or dramatic.
   Pacing: Very slow, about 1.8 words per second. Short natural pauses after every sentence; hold brief silence on "…" and blank lines.

   [Naskah lengkap di sini]
   ```
3. **Deskripsi** (2 kalimat mencekam + pertanyaan komentar)
4. **Teks thumbnail**: 2 baris pendek + 1 kata kunci (untuk warna biru es atau merah darah)
5. Kalau belum disebut, tanyakan satu baris: **nama/handle channel** user untuk watermark (kalau user tidak menjawab, pakai `@namachannelkamu`).
6. Penutup: "Silakan buat VO-nya di Google AI Studio, lalu unggah file VO ke sini. Musik/ambience horor orisinal dan SFX sudah otomatis dibuat oleh mesin (kalau punya file `musik.*` atau `sfx` sendiri, boleh ikut diunggah)."

## LANGKAH 2: user unggah VO (dan bahan opsional)
**Di laptop (Antigravity atau Claude Code):** `/mnt/user-data` dan `/tmp` tidak ada. Pakai folder skill ini sebagai `SK`, buat folder proyek di folder kerja user sebagai `WK`, salin VO dari lokasi yang user sebut, dan jalankan dengan `python`. Perlu Python 3.9 ke atas dan FFmpeg; kalau belum ada, minta izin lalu bantu memasang. Di laptop RAM 8 GB tambahkan `--workers 2` saat render. Hasil dibaca dari `WK/hasil/`.

**Di Claude web:**
Unggahan ada di `/mnt/user-data/uploads`. Siapkan folder kerja:
```bash
SK=$(dirname $(find / -name jalan.py -path "*horor-malam*" 2>/dev/null | head -1))/..
WK=/tmp/proyek_horor && mkdir -p $WK/sfx
cp "<file VO>" $WK/vo.<ext>
# opsional bila user ikut mengunggah musik / SFX / gambar:
# cp "<musik>" $WK/musik.<ext>
# cp <sfx...> $WK/sfx/
```

## LANGKAH 3: Claude merender (dengan QC 2-Tahap Wajib)
1. Tulis `$WK/rencana.json`. **Baca dulu `references/rencana.md`** dan `contoh/rencana_contoh.json`. Isi `naskah` = teks persis sesuai ucapan VO (tandai kata mencekam dengan `*kata*`; gunakan tanda baca `.`, `,`, `...` sesuai jeda napas VO agar penyelarasan presisi).
2. **QC PRA-RENDER (WAJIB sebelum render)**:
   - Jalankan `python3 $SK/mesin/jalan.py cek --dir $WK`.
   - Mesin otomatis menyelaraskan VO (pakai `faster-whisper+vad` bila tersedia, atau **penyelaras VAD-DP adaptif** berbasis gelombang suara + suku kata bila tanpa whisper), lalu menjalankan **QC Sinkronisasi Audio–Caption 8-titik** (deteksi caption di hening, VO tanpa caption, jeda terjembatani, kecepatan baca tak wajar, selisih onset, overlap, overflow lebar).
   - **WAJIB buka dan periksa sendiri DUA gambar**:
     1. `$WK/check/still.png` — posisi siluet & hantu pas, teks tidak menabrak subtitle (`y ≈ 1340`, atau `y ≈ 1640` untuk ukuran lebar), suasana gelap terbaca jelas.
     2. `$WK/check/sync_timeline.png` — pastikan setiap blok biru caption sejajar dengan blok hijau suara VO, **0 kotak merah**, dan skor sinkronisasi **≥ 85%**.
   - Jika `cek` gagal atau ada baris meleset: perbaiki tanda baca / teks `naskah` (atau tambahkan `koreksi_waktu` di `rencana.json`, lihat `references/rencana.md`) lalu jalankan `cek` lagi sampai **LOLOS**. Jangan mulai `render` sebelum QC pra-render bersih.
3. **RENDER**:
   - `python3 $SK/mesin/jalan.py render --dir $WK --batas 240` → ulangi perintah yang sama selama keluar `"LANJUT"` sampai `"SELESAI"`. Render melanjutkan otomatis dari frame terakhir, tidak mengulang dari nol. Video 60–90 detik biasanya tuntas dalam 2–4 putaran (tergantung kecepatan CPU sandbox).
4. **QC PASCA-RENDER (WAJIB sebelum kirim ke user)**:
   - Mesin otomatis menjalankan QC teknis MP4 + **QC Sinkronisasi Audio–Caption pada `subtitle.srt` & MP4 final**.
   - **WAJIB buka dan periksa sendiri**:
     1. `$WK/check/qc_sheet.png` dan `$WK/check/qc_last.png` (visual frame & penutup).
     2. `$WK/check/qc_sync.png` (potongan caption terbakar di MP4 final pada sampel titik suara VO — pastikan teks di gambar cocok dengan teks SRT dan muncul tepat saat VO aktif!).
   - Jika QC pasca-render gagal: perbaiki `rencana.json` lalu render ulang sebelum menyerahkan hasil.
   - Hasil ada di `$WK/hasil/` dan otomatis tersalin ke `/mnt/user-data/outputs`: MP4, thumbnail, `subtitle.srt`, `caption.txt` (judul + deskripsi).
5. Laporan singkat: durasi, hasil QC teknis + **skor QC sinkronisasi audio–caption (%)**, metode timing (`faster-whisper+vad` atau `vad-dp-aligner`). Jangan bilang selesai sebelum MP4 benar-benar ada dan lolos QC.

Kalau kuota habis di tengah jalan: tetap gunakan **chat yang sama** saat kuota kembali (jangan buka chat baru), lalu tulis `"lanjutkan render"`. Selama container chat belum di-reset, file sementara di `/tmp/proyek_horor` masih tersimpan sehingga render langsung lanjut dari frame terakhir. Jika container sempat ter-reset karena jeda lama, unggah ulang file VO dan jalankan lagi dari Langkah 2.
