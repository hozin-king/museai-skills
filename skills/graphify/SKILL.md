# Graphify — Peta Pengetahuan Folder Kode

Graphify mengubah folder kode menjadi peta hubungan yang bisa ditanya: berkas, fungsi, dan konsep mana terhubung ke mana, tanpa membaca ulang semua berkas. Pakai saat Kings minta memetakan repo (ytplayer, hozin-panel, skill), audit hubungan antarberkas, atau persiapan refactor seperti memecah MainActivity.

## Terpasang

- Paket `graphifyy` 0.9.139, commit `5e47ba7`, dari https://github.com/Graphify-Labs/graphify, lisensi Apache-2.0.
- CLI lokal: `~/workspace/tools/graphify-venv/bin/graphify`
- Kings menyetujui pemasangan meski gagal pemeriksaan risiko pada 30 Desember 2026.

## Batas wajib

- Hanya pemetaan kode lokal: `graphify update <folder>` (tanpa LLM, tanpa data keluar mesin).
- Jangan jalankan `graphify install` (menulis hook/konfigurasi asisten lain) tanpa perintah eksplisit Kings.
- Jangan tahap semantik dokumen/PDF/gambar/video yang memakai API/cloud tanpa izin Kings; berkas pribadi tidak dikirim keluar.
- Hasil di `<folder>/graphify-out/`: `graph.json`, `graph.html`, `GRAPH_REPORT.md`.

## Cara pakai

```bash
~/workspace/tools/graphify-venv/bin/graphify update <folder-kode>
cd <folder-kode>
~/workspace/tools/graphify-venv/bin/graphify explain "<nama-node>"
~/workspace/tools/graphify-venv/bin/graphify path "<A>" "<B>"
```

Tes terbukti 30 Desember 2026 pada salinan folder skill cli_anything: 351 node, 457 edge, 26 komunitas, token cost 0.
