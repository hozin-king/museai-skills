# Notice

- Dipasang: 2026-12-27 (Asia/Jakarta) atas permintaan Kings: skill suara
  TTS/narator yang bagus, full bahasa Indonesia dengan logat dan ekspresi
  menyesuaikan cerita, gratis, tanpa API key berbayar.
- Mesin utama: edge-tts 7.4.3 (https://github.com/rany2/edge-tts, lisensi
  GPL-3.0) memakai layanan suara neural Microsoft Edge tanpa akun.
  Suara Indonesia terverifikasi dari daftar suara layanan:
  id-ID-ArdiNeural (pria) dan id-ID-GadisNeural (wanita).
- Mesin cadangan offline: piper-tts 1.9.2 dengan model
  id_ID-news_tts-medium dari rhasspy/piper-voices di Hugging Face
  (https://huggingface.co/rhasspy/piper-voices/tree/main/id/id_ID/news_tts/medium).
  Model sekitar 61 MB di ~/workspace/tools/narator-tts-models/.
- Venv: ~/workspace/tools/narator-tts-venv/.
- Perbaikan lokal di scripts/narator.py: konteks SSL dari CA bundle sistem
  (edge-tts bawaan memakai certifi dan gagal verifikasi di VM ini karena
  proxy egress menanda tangan ulang TLS), penerusan proxy dari environment,
  percobaan ulang saat layanan menutup koneksi sesaat (close code 1006),
  preset ekspresi per genre, jeda antar kalimat, dan peralihan otomatis ke
  Piper bila edge-tts tidak terjangkau.
- Bukti jalan: ~/workspace/narator-tts/contoh-dokumenter.mp3 (Ardi preset
  dokumenter), contoh-ceria.mp3 (Gadis preset ceria), contoh-piper.mp3
  (Piper offline), semuanya terverifikasi durasi dan volume tidak senyap.
- Layanan berbayar seperti ElevenLabs sengaja tidak dipakai.
