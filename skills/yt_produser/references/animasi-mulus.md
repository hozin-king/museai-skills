# Animasi mulus & diagnosa ngelag (dari yt-produser, diterapkan 29 Des 2026)

Dipakai saat animasi/render/live game Kings ngelag, patah-patah, kedip, atau
audio geser. Prinsip Kings tetap: render hanya yang masuk kamera, uji
preview 10 detik dulu, jangan bilang mulus kalau belum dites.

## Trik video (render)

| Trik | Alasannya |
|---|---|
| Animasi dihitung dari nomor frame, bukan jam/timer | Hasil tiap render sama, tidak loncat walau komputer lambat |
| Render per frame, jangan rekam layar | Tidak ada frame hilang |
| FPS sumber dan hasil sama (30) | Mencegah gerak tersendat |
| Pakai easing (ease-in-out) | Mulai dan berhenti terasa halus |
| Zoom peta pakai skala eksponensial | Kecepatan zoom terasa rata |
| Peta disiapkan beberapa tingkat zoom, lalu cross-fade | Tidak pecah dan tidak meloncat |
| Muat semua aset sebelum render | Tidak ada tile kosong atau font berubah |
| Gerakkan transform (posisi, skala), bukan ukuran layout | Lebih ringan, teks tidak bergetar |
| Preflight kamera terlebar tertutup tile; crop keluar mosaik = berhenti keras | Mencegah garis rusak tepian (pelajaran Danau Hillier/Tamborasi) |
| QC tepian montase awal+tengah+akhir + `qc_garis_tepian.py` | Rusak tepian sering di ujung adegan, bukan tengahnya |

Remotion: `useCurrentFrame`, `interpolate` (dengan clamp), `spring`,
`delayRender` untuk menunggu aset. Hindari CSS transition/animation dan
`Math.random()` (pakai `random()` bawaan Remotion). Gerak terasa hidup
(antisipasi, timing/spacing, follow-through, jeda) dari `animation_principles`.

## Trik live game

| Trik | Alasannya |
|---|---|
| `requestAnimationFrame` + delta time | Kecepatan tetap walau FPS turun |
| Object pooling (objek dipakai ulang) | Mengurangi sendatan pembersihan memori |
| Batasi partikel dan teks di layar | Beban tetap terkendali saat chat ramai |
| Antrean komentar | Lonjakan chat tidak membekukan layar |
| Gambar digabung jadi sprite sheet | Lebih cepat digambar |
| Latar statis di layer terpisah | Tidak digambar ulang terus |

Jangan pernah menghentikan live Kings saat memperbaiki/mengubah apa pun.

## Diagnosa

| Gejala | Cek |
|---|---|
| Patah-patah | FPS tidak sama, gerak pakai timer |
| Kedip atau kosong | Aset belum termuat |
| Makin lama makin berat | Objek/listener tidak dihapus (bocor memori) |
| Game lancar, live patah | Upload internet atau encoder; turunkan ke 720p30 |
| Audio geser | FPS atau durasi klip tidak cocok |
| Garis rusak di tepian frame | Crop keluar mosaik tile / tambalan piksel tepian; perbesar mosaik, hapus tambalan, QC tepian |

## Alur perbaikan

1. Ulangi bug dan catat kapan muncul.
2. Cari penyebab, ubah satu hal.
3. Render preview 10 detik atau tes live 30 menit.
4. Laporkan jujur apa yang lolos dan belum.
