---
name: machine_reel_skills
description: "Empat teknik reel mesin 3D cara kerja (Machine Reel Skills): contact-frame hentakan terasa, tracked-marker satu tanda diikuti penonton, explode-reassemble bongkar-pasang berurutan, one-take kamera satu gerakan masuk; pakai bersama paperwork saat Kings minta konten cara kerja animasi 3D, hentakan kurang terasa, penonton kehilangan bagian utama, atau menyebut Machine Reel."
---

# Machine Reel Skills — teknik reel mesin 3D

> **Adaptasi Dosis untuk Kings (28 Des 2026).** Sumber:
> https://github.com/machines-next-door/machine-reel-skills commit
> `a9113fd89fa1ef3b105a9d78d87d373874094eec` (24 Des 2026, MIT, kredit
> @machinesnextdoor). Empat skill aslinya disimpan utuh di `references/`
> (GIF contoh upstream tidak disalin). Ini teknik saja, bukan mesin render:
> pasangannya skill `paperwork` (mesin render 3D dari kode), dan gerbang mutu
> `shorts_berhenti_scroll` tetap wajib sebelum render. "Starter Kit" berbayar
> yang dipromosikan repo upstream tidak dibeli dan tidak dibutuhkan.
>
> Aturan Kings tetap berlaku: hook dan daging sejak detik pertama, target
> tetap menonton minimal 60%, subscribe bonus menyatu cerita, paket hook
> lengkap, upload private dulu, publikasi hanya atas persetujuan Kings,
> penanda AI diurus Kings sendiri. Isi selalu baru; teknik ditiru, adegan
> dan kalimat kreator lain tidak disalin.

Balas dalam bahasa Indonesia.

## Empat teknik, kapan dipakai

| Teknik | Berkas | Pakai saat |
|---|---|---|
| Contact frame | `references/contact-frame.md` | Ada tumbukan, hentakan palu, kait mengunci, kopling masuk, bagian duduk di tempatnya; atau hentakan terasa lunak/melayang/tidak sinkron suara |
| Tracked marker | `references/tracked-marker.md` | Penonton bisa kehilangan bagian utama; rotasi/orientasi sulit dibaca; cutaway/teardown cara kerja direncanakan |
| Explode & reassemble | `references/explode-reassemble.md` | Mesin dibuka berlapis lalu dipasang lagi; pemasangan ulang terlalu cepat diikuti atau semua bagian kembali sekaligus |
| One take | `references/one-take.md` | Kamera mengikuti satu subjek masuk ke mesin/pipa/bangunan; hasil anehnya muncul terlalu lambat; transisi kehilangan subjek |

Baca berkas teknik yang relevan sebelum menulis scene, dan jalankan daftar
periksa serta bagian Verify-nya pada frame hasil render, bukan hanya percaya
render selesai. Tulis "belum dicek" untuk yang tidak benar-benar ditonton
atau didengar.

## Cara menggabungkan dengan Paperwork

1. **Hook (0–2 detik):** tracked-marker — satu tanda yang sama membuka dan
   menutup video; atau one-take yang hasil anehnya dimajukan ke detik
   pertama. Subjek besar 40–60% frame, sudah bergerak sejak frame pertama.
2. **Mekanisme:** contact-frame untuk setiap hentakan/kuncian — celah, sentuhan
   pertama, reaksi, dengan highlight, guncangan kecil, dan suara pada frame
   yang sama. Di Paperwork suara diambil dari fungsi gerak yang sama
   (`a.crossings(...)`), jadi sinkronnya terkunci.
3. **Struktur:** explode-reassemble untuk membuka mesin berlapis, memasang
   lagi menurut urutan ketergantungan (penopang dulu, penerus gerak, pengunci
   terakhir), lalu menjalankan satu siklus kerja normal sebagai payoff.
4. **Kamera:** one-take bila subjek harus diikuti masuk; cepat di lorong
   kosong, berhenti menunggu di tiap peristiwa, keluar lewat sambungan yang
   sama dengan jalan masuknya.
5. **Loop:** kembali ke tanda/tempat awal dan tunjukkan perubahannya di sana,
   atau pertanyaan menghitung kedua ala bedah ekskavator Dramapendek di
   `shorts_berhenti_scroll`.

## Verifikasi sebelum menyerahkan

- Tes mute di lebar HP: detik pertama objek dan aksinya bisa disebut, dalam
  tiga detik satu perubahan bisa ditunjuk.
- Tiga frame tiap kontak: celah terakhir, sentuhan pertama, sesudahnya —
  di kecepatan normal dan setengah.
- Sesudah bongkar-pasang, pose akhir sama persis keadaan terpasang awal,
  lalu mesin jalan satu siklus normal.
- Tidak ada kamera menembus permukaan padat, tanda tidak berpindah sisi
  tiba-tiba, takarir dan subjek utama tidak tertutup flash/guncangan.
