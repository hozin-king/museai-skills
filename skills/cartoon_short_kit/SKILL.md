---
name: cartoon_short_kit
description: "Buat Short kartun vertikal selesai dari audio/narasi: karakter kartu 2D kepala kacang (bean-head) di dunia 3D bergaya lukisan tinta (three.js di Chromium headless, tanpa Remotion dan tanpa GPU), lengkap musik dan SFX sintetis. Pakai saat Kings minta video kartun vertikal/Short cerita gaya cartoon-short-kit, episode baru dari kit ini, atau menyebut cartoon short kit."
---

> **Catatan lokal (Muse workspace, ditambahkan 2026-12-27):** Skill root `~/workspace/custom-skills/cartoon_short_kit/`; sumber paket dari folder Drive Kings (lihat NOTICE.md). Berkomunikasi dengan Kings dalam bahasa Indonesia. Output episode di `~/workspace/cartoon-short-kit/<nama-episode>/`, di luar folder skill. Tampilkan naskah, pembagian adegan, dan frame contoh untuk persetujuan Kings sebelum render penuh. Layanan suara berbayar wajib izin Kings dulu; TTS lokal adalah bawaan. Dependensi: Node >= 22.6 (ada v24), Python 3 + numpy, ffmpeg, git, dan Playwright Chromium. `tools/setup.sh` mengunduh three.js r160 (npm/GitHub) dan pustaka toon dari mromidev/claude-animated-shorts saat membuat proyek baru; jalankan hanya untuk proyek di dalam workspace. Render memakai Chromium headless dengan SwiftShader (`--use-angle=swiftshader`), diklaim tanpa GPU; bila WebGL tetap gagal di VM ini, laporkan jujur dan tawarkan jalur cadangan CPU atau mesin GPU.

# cartoon-short-kit

Audio in, finished vertical cartoon short out. 2D bean-head cards in an inked, painted 3D world
(three.js in headless Chromium, no Remotion and no GPU needed), with a synthesized music bed and SFX.

- `engine/` renderer: world helpers, cards, ink pass, lens blur, grade (`main.js`), painted textures (`paint.js`),
  cast drawing (`roman.js` on top of the Pen library from mromidev/claude-animated-shorts, fetched by setup),
  motion helpers (`motion.js`).
- `example/soldier/` the worked example "The Soldier Who Never Left" (story.js shot plan + audio.py cue table).
- `tools/` setup.sh (new project), timing.py (word timings), render.mjs (frames), sheet.py (contact sheets), finish.sh (encode + QA).

Quick start: `bash tools/setup.sh ~/shorts/my-short && cd ~/shorts/my-short && python3 timing.py voice.mp3 script.txt --out work`
Built on github.com/mromidev/claude-animated-shorts (MIT): toon.ts, look values and readability rules.

## Alur kerja lokal

1. Sepakati cerita dan naskah dengan Kings, tampilkan pembagian adegan untuk persetujuan.
2. Buat proyek: `bash ~/workspace/custom-skills/cartoon_short_kit/tools/setup.sh ~/workspace/cartoon-short-kit/<episode>`
3. Siapkan narasi (`voice.mp3`) dan naskah (`script.txt`), lalu timing kata: `python3 timing.py voice.mp3 script.txt --out work`
4. Tulis ulang `web/story.js` (rencana shot) dan `audio.py` (tabel cue musik/SFX) untuk cerita baru, mencontoh `example/soldier/`.
5. Render frame contoh dulu dan tunjukkan ke Kings; setelah disetujui, render penuh: `node render.mjs frames 1-<total>`
6. Selesaikan dan QA: `bash tools/finish.sh "Judul Short"` menghasilkan MP4 di `out/` dengan loudnorm -14 LUFS dan pemeriksaan black/freeze frame.

## Gerak anti-kaku (audit KreiiV, 28 Des 2026)

Kings menunjuk video KreiiV "Sudah Banyak Keyframe, Kok Animasi Masih Kaku?"
https://www.youtube.com/watch?v=8N95jz8MpDc agar animasi buatan Dosis lebih
baik. Resep lengkap di `~/workspace/custom-skills/animation_principles/references/anti-kaku-karakter.md`.
Aturan mengikat: banyak keyframe bukan obat kaku — tiap aksi utama ditulis
lima beat (lihat target → antisipasi 0,15–0,35 detik → aksi dengan
timing/spacing tidak linear, gravitasi parabola → kontak dan follow-through
berantai offset 2–5 frame antar bagian tubuh, selektif jangan terasa karet →
hold hidup 0,3–0,8 detik sesudah payoff, bukan freeze dan bukan di pembuka
Shorts). QC spacing: tandai posisi subjek pada selang waktu sama, jarak sama
persis berarti linear berarti kaku. Perbaiki satu bagian setiap kali, uji
gerak pendek, jangan tambah efek sebelum gerakan dasar terbaca tenaganya.
Untuk karakter bean-head: kepala/mata mendahului badan, tangan dan properti menyusul saat berhenti, spacing aksi kena gravitasi berbentuk parabola, dan hold ekspresi 0,3–0,5 detik sesudah punchline/payoff.
