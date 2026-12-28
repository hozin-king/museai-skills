# Notice

- Sumber: folder Google Drive "SKILL File" milik Kings, berkas `cartoon-short-kit (2).zip` (444.936 byte) yang diunduh 2026-12-27; salinan arsip di `~/workspace/tools/cartoon-short-kit-src/cartoon-short-kit.zip`.
- SHA-256 arsip: 784c07e36df5e91ddf93c78a1dde6b98b3aa3e3c37cadff03c5603d3971ce788
- Isi paket: README.md, engine/ (main.js, paint.js, roman.js, motion.js, index.html), example/soldier/ (story.js, audio.py, stills.jpg), tools/ (setup.sh, timing.py, render.mjs, sheet.py, finish.sh). Tidak ada SKILL.md di dalam zip; folder Drive juga berisi SKILL.md 15 KB terpisah yang tidak ikut terunduh dalam pekerjaan ini.
- Dipasang: 2026-12-27 (Asia/Jakarta) sebagai skill khusus `cartoon_short_kit` di `~/workspace/custom-skills/cartoon_short_kit/`.
- Lisensi: tidak ada berkas lisensi di paket; tidak ada lisensi yang diklaim. README paket menyebut dibangun di atas github.com/mromidev/claude-animated-shorts (MIT) dan three.js yang diunduh saat setup.
- Pemeriksaan keamanan 2026-12-27: tidak ada path traversal, symlink, atau executable selain tools/setup.sh dan tools/finish.sh (755, wajar). Tidak ada kredensial/API key/token. Jaringan hanya di tools/setup.sh: mengunduh three@0.160.0 dari npm (cadangan clone three.js r160 dari GitHub) dan toon.ts dari mromidev/claude-animated-shorts. Subprocess hanya ffmpeg/ffprobe lokal. render.mjs melayani folder web proyek lewat server localhost sesaat untuk Chromium headless. setup.sh menulis ke folder proyek yang ditunjuk pemanggil dan /tmp; jalankan hanya dengan target di dalam workspace.
- Adaptasi: README asli dipertahankan setia di SKILL.md, ditambah catatan lokal bahasa Indonesia, output ke `~/workspace/cartoon-short-kit/`, persetujuan naskah/frame sebelum render penuh, dan layanan berbayar wajib izin Kings.
