---
name: mi_short
description: Buat Shorts vertikal 1080x1920 dari kode Canvas 2D empat gaya (mapa/peta, bloques/balok, comic/komik, pizarra/papan tulis) dengan suara edge-tts dan perakitan FFmpeg; pakai saat Kings minta Short gaya Mi Short, mapa, bloques, comic, atau pizarra.
---

# Mi Short (Ismael Murillo IA, diadaptasi Linux)

Shorts vertikal 1080×1920 digambar dari kode Canvas 2D, gratis, tanpa generator video.
Sumber: zip Drive Kings, sha256 ebe7afc4b6c9fbcc91fe8cc664e792040299ad7a76eb5e3f72ba6beb2ff0f265.
Aslinya Windows/OpenCode/DeepSeek; di sini diadaptasi Linux: INSTALAR.bat dibuang,
motor/grabar.mjs memakai chrome-headless-shell lokal + --no-sandbox --use-angle=swiftshader-webgl.

## Empat gaya (baca estilos/<gaya>.md sebelum membuat scene)
- mapa: peta, foto udara PNOA (CC BY 4.0, atribusi wajib bila dipakai).
- bloques: balok.
- comic: komik.
- pizarra: papan tulis.

## Alur
1. Tulis naskah, jalankan `python3 motor/voz.py` untuk suara edge-tts + waktu frasa
   (teks naskah dikirim ke layanan Microsoft Edge; jangan tulis data pribadi).
2. Buat escenas-1.js dst sesuai gaya, waktu persis dari voz/frases.txt, satu scene per frasa.
   Scene mengekspor daftar {ini, fin, entra, golpes, dibuja(ctx,u,dur,t)}; semua bergantung t saja.
3. `python3 motor/ver.py` untuk tangkapan frame dan cek error.
4. Isi sonidos.json, `python3 motor/montar.py` untuk video final salida/short.mp4.
Jangan mengubah folder motor kecuali adaptasi Linux di atas. Panduan asli: LEEME.txt, AGENTS.md, textos/.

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
Untuk Canvas 2D: jangan lerp linear posisi tokoh/benda; pakai easing per fase (naik ease-out, turun ease-in), antisipasi kecil sebelum aksi, bagian tubuh/benda berhenti tidak serentak, dan jeda sesudah fakta/payoff agar penonton sempat membaca.
