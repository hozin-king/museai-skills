---
name: narator_tts_id
description: "Suara narator TTS bahasa Indonesia yang natural dengan logat Indonesia dan preset ekspresi per genre cerita (dokumenter misterius, horor, berita, ceria, anak, santai), memakai edge-tts suara neural id-ID-ArdiNeural dan id-ID-GadisNeural, cadangan offline Piper id_ID-news_tts-medium. Pakai saat Kings minta narasi, voiceover, suara TTS, atau narator bahasa Indonesia untuk video apa pun, atau mengeluh suara narasi kaku."
---

# Narator TTS Bahasa Indonesia

Berkomunikasi dengan Kings dalam bahasa Indonesia. Skill ini menghasilkan
narasi bahasa Indonesia yang natural, bukan TTS kaku: suara neural Microsoft
Edge (edge-tts, gratis, tanpa API key) sebagai mesin utama, Piper TTS lokal
sebagai cadangan offline.

## Mesin dan suara

- Venv: `~/workspace/tools/narator-tts-venv/` (edge-tts 7.4.3, piper-tts 1.9.2)
- Skrip pembantu: `scripts/narator.py` di folder skill ini
- Model Piper: `~/workspace/tools/narator-tts-models/id_ID-news_tts-medium.onnx`
- Suara Indonesia edge-tts (terverifikasi dari daftar suara layanan):
  - `id-ID-ArdiNeural` — pria, hangat dan berwibawa; cocok dokumenter, berita, horor
  - `id-ID-GadisNeural` — wanita, cerah dan ramah; cocok ceria, anak, santai
- Piper `id_ID-news_tts-medium` — pria gaya pembaca berita, offline penuh,
  ekspresinya datar; hanya untuk cadangan bila edge-tts tidak terjangkau.

## Cara pakai

```bash
PY=~/workspace/tools/narator-tts-venv/bin/python
S=~/workspace/custom-skills/narator_tts_id/scripts/narator.py
$PY $S --preset dokumenter --text "Naskah narasi di sini." --out hasil.mp3
$PY $S --preset ceria --file naskah.txt --out hasil.mp3
$PY $S --engine piper --text "Mode offline." --out hasil.wav
```

Opsi: `--voice`, `--rate` (mis. `-10%`), `--pitch` (mis. `+8Hz`),
`--jeda` (ms antar kalimat), `--engine auto|edge|piper`.
Mode `auto` mencoba edge-tts dengan percobaan ulang, lalu beralih ke Piper
bila layanan tidak terjangkau.

## Preset ekspresi

| Preset | Suara | Rate | Pitch | Jeda | Untuk |
|---|---|---|---|---|---|
| dokumenter | Ardi | -8% | -6Hz | 450ms | fakta misterius, geografi, sejarah |
| horor | Ardi | -18% | -12Hz | 700ms | cerita seram, thriller |
| berita | Ardi | +2% | 0Hz | 300ms | informasi, pengumuman |
| ceria | Gadis | +8% | +12Hz | 280ms | hiburan, vlog, promo ringan |
| anak | Gadis | +12% | +20Hz | 250ms | cerita anak, animasi balok |
| santai | Gadis | -4% | +4Hz | 400ms | tutorial, obrolan |
| netral | Ardi | 0% | 0Hz | 350ms | umum |

Ekspresi dibentuk dari gabungan suara, tempo, nada, jeda, dan penulisan
naskah. Tidak ada tag emosi SSML yang didukung layanan ini untuk suara
Indonesia; jangan mengarang tag `<mstts:express-as>` karena akan diabaikan
atau dibaca sebagai teks.

## Menulis naskah yang enak diucapkan

- Tulis seperti diucapkan, bukan bahasa chat: hindari singkatan "yg", "gak"
  boleh bila memang gaya santai yang diminta, tetapi konsisten.
- Kalimat pendek, satu gagasan per kalimat. Kalimat panjang membuat napas
  narator terdengar salah.
- Angka ditulis sebagai kata untuk tahun dan jumlah penting
  ("seribu tujuh ratus orang", "tahun seribu sembilan ratus delapan puluh enam"),
  singkatan dieja ("O T P", "C O dua" untuk CO2 bila perlu jelas).
- Tanda baca adalah arahan napas: koma jeda pendek, titik jeda penuh,
  elipsis "..." jeda dramatis, tanda seru menaikkan energi.
- Ulangi kata kunci untuk penekanan, bukan huruf kapital; kapital tidak
  mengubah intonasi.
- Per scene video 8 detik, targetkan sekitar 18-22 kata agar tempo preset
  tidak perlu dipercepat paksa. Jangan mempercepat audio jadi di atas
  sekitar 10% demi mengejar durasi; potong naskahnya.
- Nama asing tulis fonetis bila perlu ("Nyos" dibaca apa adanya sudah benar).

## Catatan teknis VM ini

- edge-tts bawaan gagal verifikasi sertifikat di VM ini karena memakai
  bundle certifi dan mengabaikan `SSL_CERT_FILE`, padahal egress lewat proxy
  penanda tangan ulang TLS. Skrip `narator.py` sudah memperbaikinya dengan
  konteks SSL dari CA bundle sistem dan meneruskan proxy dari environment.
  Jangan memanggil CLI `edge-tts` langsung; selalu lewat skrip ini.
- Layanan kadang menutup koneksi sesaat (close code 1006). Skrip mencoba
  ulang sampai 5 kali per kalimat dengan jeda naik; bila tetap gagal, mode
  auto beralih ke Piper dan mengatakannya di stderr.
- edge-tts adalah layanan online gratis tanpa akun; ia butuh internet.
  Untuk pekerjaan yang harus offline penuh, pakai `--engine piper`.
- Layanan berbayar seperti ElevenLabs tidak dipakai skill ini; bila Kings
  memintanya, sampaikan biaya dan minta izin dulu.
