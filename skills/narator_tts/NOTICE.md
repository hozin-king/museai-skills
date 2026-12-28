# NOTICE

- Sumber inspirasi fitur: https://github.com/RaprisXD/Narator_TTS
  commit `ddeea4612bedc178af9180cf90d633500922cf1d` (20 Desember 2026).
- Repo itu tidak memiliki berkas lisensi; tidak ada lisensi yang diklaim.
- Repo aslinya hanya berisi README, `run.py` kecil, dan modul biner
  `narator_tts.cpython-314-aarch64-linux-android.so` untuk Termux Android.
  Modul biner itu tidak bisa dan tidak dijalankan di VM x86_64 ini, dan
  isinya tidak terverifikasi. Fungsi yang sama ditulis ulang bersih di
  `scripts/narator.py` memakai edge-tts dan ffmpeg langsung; tidak ada kode
  atau biner dari repo yang disalin.
- Pemasangan dilanjutkan atas persetujuan eksplisit Kings pada
  27 Desember 2026: "Tetap lanjutkan instalasi Narator_TTS meski gagal
  pemeriksaan risiko eksekusi".
- Adaptasi lokal: output `~/workspace/narator-tts/`, komunikasi bahasa
  Indonesia, API TTS/voice cloning berbayar wajib izin Kings.
