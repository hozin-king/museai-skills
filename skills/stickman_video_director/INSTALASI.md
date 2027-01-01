# Instalasi stickman-video-director

- Sumber: https://github.com/doorlessai/stickman-video-director
- Commit terpin: a2c66da7f8865c0f1463d2f465c48581a0039683 (31 Desember 2026)
- Lisensi: MIT (berkas LICENSE di folder ini)
- Dipasang: 1 Januari 2027 atas persetujuan eksplisit Kings meski gagal pemeriksaan risiko eksekusi.
- Sparse: hanya `skills/directing-stickman-videos/` bagian SKILL.md, agents, references, scripts, tests, package.json, assets/fonts. Aset contoh besar (assets gaya, examples, assets/readme) TIDAK diambil, jadi rujukan berkas contoh di SKILL.md/references (mis. assets/b1/approved-*.mp4) tidak ada lokal; ambil dari repo bila dibutuhkan.
- Runtime: Node >=20 (ada v24.22.1), FFmpeg 9.1, dependensi npm @napi-rs/canvas + sharp (package.json).
- Aset kode/konfigurasi kecil (json/md/txt/svg/py/cjs/html) ikut diambil; aset media besar (ogg/wav/png/jpg/mp4/mp3 contoh & audio library) TIDAK diambil. Akibat jujur: sebagian test bawaan dan gaya yang mewajibkan video contoh terpasang (mis. B4 showcase, B1 Ryan V4) akan berhenti minta aset itu; ambil per berkas dari repo bila gaya itu dipilih.
- Verifikasi 1 Jan 2027: `node scripts/autopilot.mjs doctor` semua true (node/ffmpeg/ffprobe/canvas/sharp/fonts); `simulate --style B3` membuat scaffold proyek; smoke render canvas+FFmpeg 2 detik jadi (smoke-test.mp4). Render preview penuh butuh adegan yang ditulis + narasi, belum diuji end-to-end.
