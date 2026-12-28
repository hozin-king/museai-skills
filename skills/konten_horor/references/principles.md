# Dua belas prinsip animasi, sebagai angka dan kode

Dua belas prinsip ini berasal dari animasi gambar tangan klasik. Itulah beda antara benda yang berpindah posisi dan benda yang hidup. Semua jumlah frame di bawah ini pada 30 fps.

Isi: alat bantu · dua belas prinsip · tabel timing · kamera · teks dan grafis · daftar periksa

## Alat bantu

Setiap rute butuh tiga alat yang sama: fungsi easing, nilai ber-key, dan pegas untuk settle.

```js
// easing: t berjalan 0..1
const ease = {
  linear: t => t,                                         // hampir tidak pernah dipakai
  inOut:  t => t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t + 2, 3) / 2,   // gerakan kamera, luncuran tenang
  out:    t => 1 - Math.pow(1 - t, 3),                    // benda yang datang: cepat lalu lembut
  in:     t => t * t * t,                                 // benda yang pergi atau jatuh: pelan lalu cepat
  outBack: t => { const c = 1.70158; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2) },  // overshoot sekali
  inBack:  t => { const c = 1.70158; return (c + 1) * t * t * t - c * t * t },                             // antisipasi sudah termasuk
};
// nilai ber-key: key(frame, [[f0, v0], [f1, v1, 'out'], [f2, v2, 'inOut']])  ease-nya milik segmen yang BERAKHIR di key itu
function key(n, ks) {
  if (n <= ks[0][0]) return ks[0][1];
  for (let i = 1; i < ks.length; i++) if (n <= ks[i][0]) {
    const [f0, v0] = ks[i - 1], [f1, v1, e = 'inOut'] = ks[i];
    return v0 + (v1 - v0) * ease[e]((n - f0) / (f1 - f0));
  }
  return ks[ks.length - 1][1];
}
// pegas teredam dari 1 ke 0, untuk overshoot dan settle: kalikan sebuah offset dengannya
const settle = (t, freq = 3, damp = 5) => Math.exp(-damp * t) * Math.cos(2 * Math.PI * freq * t);   // t dalam detik sejak mendarat
```

Di Blender, ide yang sama berupa keyframe dengan interpolasi Bezier, jenis easing di tiap keyframe (`BACK`, `ELASTIC`, `BOUNCE`, `CUBIC` dengan `EASE_IN`, `EASE_OUT`, `EASE_IN_OUT`), atau nilai yang dihitung per frame di skrip dan di-key di setiap frame kalau geraknya prosedural.

Karena setiap frame dihitung dari nomornya, pegas dan follow-through ditulis sebagai rumus tertutup dari waktu sejak suatu kejadian (seperti `settle` di atas), tidak pernah sebagai state yang menumpuk.

## Dua belas prinsip

**1. Squash and stretch.** Tubuh berubah bentuk karena gaya dan volumenya tetap: lebih lebar saat lebih pendek. Saat mendarat: skala Y ke 0,75 dan X ke 1,15 selama 2 sampai 3 frame, lalu memegas kembali lewat 1,05 ke 1. Saat jatuh atau melompat cepat: regangkan searah gerak, sampai 1,2. Benda kaku (kotak logam) squash paling banyak 3 sampai 5%, benda lunak 20 sampai 30%. `sy = 1 - a; sx = 1 / Math.sqrt(sy)` menjaga volume di 3D; `sx = 1 / sy` di 2D.

**2. Antisipasi.** Sebelum setiap aksi penting, ada gerakan kecil ke arah sebaliknya: jongkok sebelum melompat, menarik ke belakang sebelum melempar, sedikit mengecil sebelum muncul. Besarnya 10 sampai 20% dari gerakan utama, panjangnya 4 sampai 8 frame, dengan ease in. Makin besar dan cepat aksinya, makin panjang persiapannya. Tanpanya aksi terlihat seperti glitch; dengannya mata penonton sudah ada di sana saat aksi terjadi.

**3. Staging.** Satu ide dalam satu waktu, ditunjukkan sejelas mungkin. Subjek adalah yang paling terang, paling tajam, paling kontras, dan satu-satunya yang bergerak besar. Saat aksi utama berjalan, yang lain melambat. Periksa siluetnya. Staging adalah titik temu penyutradaraan dan animasi: gerakan sempurna yang tidak terbaca itu sia-sia.

**4. Straight ahead dan pose to pose.** Rencanakan pose kuncinya dulu (awal, antisipasi, titik ekstrem, settle) dengan nomor frame-nya, lalu isi di antaranya. Itu pose to pose, dan begitulah cara menulis animasi ber-key dengan kode. Pakai straight ahead (simulasi frame demi frame) hanya untuk hal seperti partikel, dan itu pun buat sebagai fungsi dari nomor frame.

**5. Follow-through dan aksi yang tumpang tindih.** Bagian-bagian tidak berhenti bersamaan. Saat tubuh berhenti, bagian yang longgar (rambut, telinga, syal, antena, kabel, bendera) terus bergerak, melewati pose diam lalu berayun balik. Beri tiap bagian sekunder gerakan utama yang **ditunda 2 sampai 5 frame** dan ayunan teredam saat tubuh berhenti (`settle`, 2 sampai 3 Hz, selama 10 sampai 20 frame). Geser juga bagian-bagian satu tubuh: pinggul memimpin, dada menyusul 2 frame kemudian, kepala 2 frame setelahnya.

**6. Slow in dan slow out.** Benda butuh waktu untuk menambah dan kehilangan kecepatan. Pakai `inOut` untuk gerakan yang mulai dan berakhir diam, `out` untuk yang datang, `in` untuk yang pergi. Benda mekanis boleh lebih tajam, makhluk hidup lebih lembut. Pemakaian gerak linear yang jujur hanya ini: hanyutan tetap (awan, ban berjalan, partikel ambien) dan putaran benda yang berputar.

**7. Arc (lengkungan).** Makhluk hidup bergerak pada lengkungan. Tangan, tolehan kepala, lompatan, bola yang dilempar: tidak ada yang bergerak lurus. Gerakkan X dengan satu ease dan Y dengan ease lain, atau tambahkan tonjolan sinus ke lintasannya: `y -= arcHeight * Math.sin(Math.PI * t)`. Kepala yang menoleh sedikit turun di tengah tolehan. Lintasan lurus milik mesin.

**8. Aksi sekunder.** Aksi lebih kecil yang mendukung aksi utama: kedipan saat melirik, debu saat melangkah, kibasan ekor, lampu berkedip saat sakelar ditekan. Ia tidak boleh bersaing: lebih kecil, dan biasanya beberapa frame setelah aksi utama.

**9. Timing.** Jumlah frame menentukan bobot dan suasana. Frame lebih sedikit: ringan, cepat, menghentak. Frame lebih banyak: berat, tenang, serius. Gerakan 200 piksel yang sama dalam 6 frame adalah sentakan, dalam 18 luncuran, dalam 40 hanyutan. Variasikan timing di dalam satu karya: aksi cepat di antara hold yang tenang. Ritme yang rata itu membosankan.

**10. Exaggeration (melebih-lebihkan).** Dorong setiap pose, squash dan reaksi lebih jauh dari yang terasa benar di kode: yang terlihat pas sebagai angka terlihat malu-malu di layar. Dorong sampai berlebihan, lalu tarik kembali sepertiganya. Pertahankan desainnya, lebih-lebihkan geraknya.

**11. Solid drawing.** Bentuk punya volume dan bobot serta tetap konsisten saat berputar. Di 3D ini gratis; pastikan cahayanya memperlihatkan bentuk. Di 2D artinya bayangan yang mengikuti bentuk, sisi terang yang konsisten, bagian yang saling menutupi, dan pose yang tidak simetris cermin (hindari "kembar": kedua lengan melakukan hal yang persis sama di waktu yang sama).

**12. Appeal (daya tarik).** Subjek enak dilihat: bentuk sederhana yang jelas, siluet yang terbaca, satu atau dua detail khas, proporsi yang kontras (besar melawan kecil). Untuk tokoh: mata yang melihat ke sesuatu, dan kedipan (2 frame tertutup, setiap 2 sampai 4 detik, tidak teratur).

## Tabel timing (frame pada 30 fps)

| Aksi | Persiapan | Aksi | Settle |
|---|---|---|---|
| muncul kecil (ikon, kata) | 0 sampai 2 | 6 sampai 8, `outBack` | 6 sampai 10 |
| objek meluncur masuk | 0 | 12 sampai 18, `out` | 6 |
| lompatan | 6 sampai 8 jongkok | 12 sampai 16 di udara pada lengkungan | 3 squash + 8 sampai 12 pegas |
| mendarat berat | | 2 sampai 3 squash | 12 sampai 20, pelan |
| kepala menoleh | 2 sampai 3 arah sebaliknya | 6 sampai 10 | 4 |
| kedipan | | 2 tertutup | |
| pukulan atau benturan | 4 sampai 6 ancang-ancang | 1 sampai 2 | tahan 2 sampai 4, lalu recoil 8 |
| push-in kamera | | sepanjang shot, `inOut` | |
| hold setelah aksi | | 12 sampai 24 sebelum hal berikutnya | |
| teks di layar | | minimal 12 frame per kata, paling sedikit 30 | |

**Berselang (stagger):** kalau beberapa hal masuk, beri jarak 2 sampai 4 frame masing-masing. Lebih dari 6 terlihat lambat.

**On twos:** untuk kesan buatan tangan (tanah liat, kertas potong), ganti pose subjek hanya setiap dua frame (`n2 = Math.floor(n / 2) * 2`) sementara kamera tetap bergerak di setiap frame.

## Kamera

- Satu gerakan per shot, dengan ease `inOut` sepanjang shot, tidak pernah berbalik arah. Ukuran umum: push-in 5 sampai 12% selama 3 detik; orbit 8 sampai 20 derajat; follow menjaga subjek sedikit di belakang tengah pada arah geraknya.
- Kamera sungguhan punya massa: memulai gerakan 4 sampai 6 frame setelah potongan itu wajar, dan biarkan masih melayang saat dipotong. Kamera yang sampai di pose akhir lalu berhenti di dalam shot terasa mati; sisakan hanyutan 1 sampai 2%.
- Goyangan handheld kecil (noise halus ber-seed, di bawah 0,3% frame, di bawah 1 Hz) membantu adegan realistis. Lewati untuk yang grafis.
- Hentakan kamera saat benturan: 2 sampai 3 frame, 0,5 sampai 1,5% frame, lalu `settle`.
- Melewati teks atau detail kecil: cukup pelan untuk dibaca. Sebagai patokan, di bawah sekitar 16 piksel per frame pada video selebar 1080.
- Untuk sudut baru, potong. Jangan pernah mundur lewat jalan yang sama.

## Teks dan grafis

Elemen grafis mengikuti prinsip yang sama: angka menghitung naik dengan `out` dan overshoot, garis tergambar dengan `inOut`, kartu mendarat dengan squash 3% dan bayangan yang merapat saat mendarat. Kata masuk dengan `outBack` kecil atau luncuran pendek (8 sampai 12 piksel, 8 frame). Hindari efek berputar, huruf memantul dan mesin tik kecuali referensinya memakainya.

## Daftar periksa sebelum render

- Adakah gerakan linear yang seharusnya tidak linear?
- Apakah setiap aksi kunci punya persiapan, aksi dan settle?
- Apakah bagian longgar menyusul belakangan dan tumpang tindih?
- Apakah bagian-bagian mulai dan berhenti di frame yang berbeda?
- Ada lengkungan, atau garis lurus?
- Apakah ada yang cukup dilebih-lebihkan untuk terbaca di ukuran HP?
- Ada bagian yang tidak ada geraknya? Beri kehidupan atau potong.
- Apakah kamera berbalik arah atau berhenti mati? Perbaiki.
