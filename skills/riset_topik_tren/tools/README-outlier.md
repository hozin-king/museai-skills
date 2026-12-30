# Berburu Outlier Geography — buatan sendiri, gratis

Versi sendiri dari alat berbayar di video Lobianco Dark ("motor vs suku
cadang"), dibuat 30 Desember 2026 atas pertanyaan Kings. Tanpa API
berbayar, tanpa login, tanpa kredensial: hanya data publik YouTube lewat
`yt-dlp` yang sudah terpasang di `~/workspace/tools/yt-dlp-venv/`.

## Gunanya

Sebelum memilih topik, buktikan dulu permintaannya: cari video Geography
yang penayangannya jauh melampaui subscriber channel-nya (outlier),
catat motor judulnya, lalu isi motor yang sama dengan suku cadang baru
(tempat, angka, pengalaman cerita) riset sendiri. Bukan menyalin isi,
judul, atau thumbnail orang.

## Cara pakai

```bash
cd ~/workspace/tools/outlier
python3 outlier.py                                   # 8 kueri Geography bawaan
python3 outlier.py --kueri "danau aneh" --kueri "gunung meletus desa"
python3 outlier.py --jenis shorts                    # hanya Shorts (<=65 dtk)
python3 outlier.py --jenis panjang --maks-subs 200000
python3 outlier.py --simpan hasil/                   # laporan .md + .json bertanggal
python3 outlier.py --json                            # untuk diolah alat lain
```

## Skor outlier (0–100)

- 55% rasio penayangan/subscriber (1x≈35, 3x≈55, 10x≈75, 30x≈90).
- 25% kecepatan: penayangan per hari sejak tayang.
- 20% kecilnya channel: ≤50 ribu subs nilai penuh, bukti channel kecil bisa masuk.

Kelas: `OUTLIER KUAT` rasio ≥5x dan tayang ≥50 ribu; `outlier` rasio ≥2x;
`channel kecil bisa masuk` subs ≤100 ribu dan rasio ≥0,5x; sisanya biasa/besar.

## Motor yang ditebak dari pola judul

Dikurung/dikelilingi, berlapis di-dalam-di-dalam, berbahaya tapi
ditinggali, batas masuk wilayah, angka melawan tubuh/jarak mustahil,
paradoks tempat, rekor paling ekstrem, ternyata/bukan yang dikira,
hilang/berubah, larangan/ancaman. Ini tebakan pola, bukan vonis:
motor teratas wajib dibedah manual (tonton/transkrip) sebelum dipakai,
dan lolos tiga cek skill pipeline: permintaan terbukti ada outliernya,
channel kecil bisa masuk, motor sama bekerja di minimal dua tempat.

## Batas jujur

- Pencarian YouTube publik, hasilnya berubah-ubah dan condong video lama
  yang sudah besar; pakai `--jenis` dan kueri spesifik minggu ini.
- Subscriber adalah angka hari ini, bukan saat video tayang, jadi rasio
  channel yang tumbuh besar sesudahnya terlihat lebih kecil dari aslinya.
- Jeda sopan antarpermintaan sudah dipasang; jangan dinaikkan volumenya.
- Cache subscriber di `cache-subscriber.json` agar tidak meminta berulang.

## Contoh hasil nyata (30 Desember 2026)

Tes 3 kueri menemukan, antara lain: channel "geography" 22.500 subs,
video 990.461 tayang (44,0x, skor 94,8); Mundare Indonesia 43.200 subs,
1.481.649 tayang (34,3x, skor 92,1). Laporan lengkap di
`hasil/outlier-2026-12-30.md`.
