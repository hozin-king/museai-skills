# Inspirasi

Referensi menyamakan selera dalam satu langkah. Tanpanya kamu membuat look bawaanmu sendiri, dan user baru sadar di akhir bahwa bukan itu yang mereka bayangkan. Jadi tanyakan setiap kali, dan pelajari yang kamu terima sebelum menulis score.

## Cara bertanya

"Ada animasi yang kamu suka dan ingin rasanya seperti itu? Kirim link, file video, screenshot, atau cukup sebuah nama: film, studio, seniman, gaya. Kalau belum ada, saya tawarkan tiga look untuk dipilih."

Buat dulu `reference/inspiration/`, `reference/brand/` dan `reference/fonts/` di proyek, dan sarankan di pesan yang sama agar user mengisinya (video dan screenshot, logo dan warna, file font): hasilnya paling bagus begitu. Ini hanya saran. Kalau mereka tidak punya apa-apa, lanjut saja dan jangan bertanya dua kali.

Terima apa pun:

| Yang diberikan user | Yang kamu lakukan |
|---|---|
| file video | jalankan `scripts/study_reference.py`, lalu lihat contact sheet-nya |
| screenshot atau gambar | lihat gambarnya; jalankan skrip pada foldernya untuk paletnya |
| link | buka halamannya dengan alat penjelajah yang ada di sesi, dan tonton atau baca yang bisa. Menyimpan video dari link adalah unduhan: tanya user dulu, atau minta mereka menaruh filenya atau beberapa screenshot di `reference/inspiration/` |
| nama ("kayak pemandangan Ghibli", "kayak film produk Apple") | uraikan gaya itu dalam enam cue lalu tanya "maksudnya begini?" |
| beberapa referensi | tanya apa yang mereka suka dari masing-masing: satu untuk cahaya, satu untuk gerak, itu jawaban yang wajar |
| tidak ada | tawarkan tiga look dari daftar di bawah, dengan pilihanmu di urutan pertama |

Lalu ajukan satu pertanyaan lanjutan yang penting: **"Apa persisnya yang kamu suka dari situ?"** Orang sering jatuh cinta pada satu hal di sebuah referensi (cahayanya, temponya, kameranya) dan tidak peduli sisanya.

## Mempelajari referensi

```
python scripts/study_reference.py reference/inspiration/clip.mp4 --out reference/study
python scripts/study_reference.py reference/inspiration --out reference/study
```

Skrip ini menulis `study.json` (ukuran, fps, titik potong, panjang tiap shot, seberapa banyak geraknya, kecerahan, kontras, saturasi dan warna utamanya, serta hit di audio kalau ada audio) dan `sheet.jpg` (satu frame per shot dengan nomor dan warnanya). Baca angkanya, lalu **lihat sheet-nya**: angka menggambarkan, gambarlah yang memutuskan.

Baca referensi cue demi cue dan tulis ini di `score.md` pada bagian "Inspirasi":

| Cue | Yang dicari |
|---|---|
| LIGHT | Di mana cahaya utamanya, tinggi atau rendah, kiri atau kanan? Hangat atau dingin? Seberapa gelap bayangannya (angka kontras)? Ada garis cahaya di tepi subjek? |
| TEXTURE | Vektor bersih, kertas, tanah liat, grain film, lukisan? Tepinya seperti apa: tajam, lembut, bergoyang? |
| DEPTH | Ada berapa lapisan? Latar belakangnya blur atau pucat? Ada sesuatu di depan subjek, dekat lensa? |
| MOTION | Panjang shot (temponya). Apakah kamera bergerak, dan seberapa cepat? Menghentak atau melayang? Apakah subjek squash, overshoot, hold? |
| EFFECTS | Debu, hujan, glow, berkas cahaya, lens flare, vignette, grain? Seberapa kuat? |
| SOUND | Ada musik atau tidak, seberapa rapat efeknya, apakah potongan dan aksi jatuh di hit musiknya |

Angka berguna dari hasil studi:

- **Rata-rata panjang shot.** Di bawah 1,5 detik berarti editing cepat, 2 sampai 4 detik normal, di atas 5 detik tenang dan butuh kamera bergerak atau adegan yang hidup untuk menahannya.
- **Gerak per shot.** Gerak sedikit dengan shot panjang berarti referensinya mengandalkan cahaya dan tekstur, jadi punyamu juga harus begitu.
- **Kontras.** Rentang nada yang lebar berarti cahaya terarah; yang sempit berarti cahaya lembut atau datar yang disengaja.
- **Saturasi dan warna utama.** Ambil logikanya (satu dominan, satu aksen, cahaya hangat melawan bayangan dingin), lalu bangun paletnya dari warna milik user sendiri.

## Yang diambil dan yang tidak boleh ditiru

Ambil **tekniknya**: arah cahaya, tempo, jenis gerakan kamera, ide teksturnya, seberapa banyak isi udaranya. Ini teknik, dan bebas dipakai.

Jangan meniru **karyanya**: tokohnya, logo atau brand-nya, komposisi persisnya shot demi shot, musiknya. Kalau user meminta reka ulang karya tertentu yang sudah ada, buat karya orisinal dengan teknik yang sama, dan katakan begitu.

Kalau user bilang "kayak referensinya", ikuti strukturnya dengan ketat (tata letak, ukuran, tempo, cara elemen masuk) dan ganti isi serta warnanya dengan milik mereka. Versi yang cuma "terinspirasi" secara longgar mengecewakan orang yang sudah punya gambaran persis.

## Look yang ditawarkan kalau tidak ada referensi

Tawarkan tiga, masing-masing satu baris yang bisa dibayangkan user, dan sebutkan pilihanmu. Pilih tiga yang cocok dengan subjeknya. Setiap look adalah satu set lengkap keputusan cue:

| Look | LIGHT | TEXTURE | DEPTH | MOTION | EFFECTS |
|---|---|---|---|---|---|
| **Buku cerita golden hour** | matahari rendah hangat dari satu sisi, bayangan panjang lembut, sisi teduh biru dingin | grain kertas lukis, tepi lembut | bukit jauh berkabut, daun dekat lensa | push-in pelan, squash dan settle lembut | debu melayang, glow lembut di sisi matahari |
| **Neon malam** | adegan gelap, dua cahaya berwarna (magenta dan cyan), rim light kuat | tanah basah memantul, permukaan mengilap | kabut di antara lapisan, papan nama blur di belakang | meluncur stabil, aksen menghentak | hujan, lingkaran cahaya, bloom |
| **Teater kertas** | satu lampu dari kiri atas, bayangan antarlapisan terlihat | kertas potong berserat dengan tepi agak kasar | lapisan datar di jarak berbeda dengan parallax | lapisan meluncur dan memantul, sedikit goyang | serpihan kertas, vignette lembut |
| **Stop-motion tanah liat** | key studio lembut dengan pantulan hangat | sidik jari, penyok kecil, tanah liat matte | fokus sempit, set di atas meja | dianimasikan "on twos" (12 langkah per detik), squash kuat | tidak ada atau sedikit debu; grain tipis |
| **Studio produk bersih** | key besar lembut, rim light tipis, lantai gradasi gelap | noise halus pada plastik atau logam, pantulan lembut | fokus sempit, latar menggelap | orbit pelan atau push-in, ease presisi | kabut tipis, sapuan cahaya kecil |
| **Tinta dan sapuan air** | cahaya dari putih kertas, bayangan dari sapuan | goresan kuas, tepi merembes, serat kertas | sapuan jauh pucat, goresan dekat gelap | goresan yang tergambar, melayang tenang | tinta mekar, bintik melayang |
| **Diorama mainan** | siang terang dengan arah matahari jelas | plastik dan flanel bercat, goresan kecil | blur tilt-shift kuat di depan dan belakang | memantul seperti mainan, settle cepat | kilau kecil, bloom lembut |
| **Sinematik muram** | satu sumber keras lewat jendela, bayangan pekat | debu, kayu atau beton usang, grain film | kabut dengan berkas cahaya, bingkai gelap di latar depan | push-in sangat pelan, ada bobot di setiap gerak | debu melayang, vignette, grain |

Kalau user tidak bisa memilih dari kata-kata, render satu still kecil untuk masing-masing dari dua look terbaik dan biarkan mereka menunjuk.
