# Notice

- Sumber: https://github.com/iart-ai/motion-skills (`skills/talking-head-b-roll/`)
- Commit terpin: `eaa73411fc299ef205c89ada88f0d74f018378d1`
- Lisensi: MIT, Copyright (c) 2026 iart.ai (berkas LICENSE disertakan di folder ini).
- Dipasang: 2026-12-27 (Asia/Jakarta) sebagai skill khusus `talking_head_b_roll` di `~/workspace/custom-skills/talking_head_b_roll/`, atas persetujuan eksplisit Kings untuk melanjutkan instalasi motion-skills meski gagal pemeriksaan risiko eksekusi.
- Adaptasi: nama skill diubah ke snake_case, deskripsi pemicu diterjemahkan ke bahasa Indonesia, ditambah catatan lokal (komunikasi bahasa Indonesia, output `~/workspace/motion-skills-output/talking_head_b_roll/`, layanan online iArt/MCP dan berbayar wajib izin Kings, API key lewat environment variable). Isi instruksi, references, scripts, dan templates asli dipertahankan utuh.
- Pemeriksaan keamanan saat pasang: skrip render memakai child_process hanya untuk ffmpeg lokal; transkripsi talking-head dapat memakai ElevenLabs bila `ELEVENLABS_API_KEY` tersedia (berbayar, wajib izin Kings) atau whisper lokal. Tidak ditemukan kredensial tertanam. Skrip install/sinkronisasi repo tidak dijalankan.
