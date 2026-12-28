# Rute web: canvas 2D dan three.js

Pakai ini kalau user tidak meminta 3D (canvas 2D), atau meminta 3D tapi tidak punya Blender (three.js). Animasinya adalah halaman web yang menggambar frame mana pun saat diminta; `scripts/render_page.mjs` mengubahnya menjadi still atau MP4.

## Yang mana

| Pilih | Kapan |
|---|---|
| **canvas 2D** (`assets/template_2d.html`) | ilustrasi, kertas potong, gaya datar atau lukisan, grafis dan teks, apa pun yang di referensinya terlihat 2D. Paling cepat di-render (sekitar 0,3 detik per frame). Tanpa library, tanpa jaringan. |
| **three.js** (`assets/template_3d.html`) | benda sungguhan yang berputar, bayangan jatuh sungguhan, kamera yang bergerak menembus ruang. Sekitar 1,2 detik per frame di Chromium headless. Butuh three.js (salinan lokal atau CDN). |

Adegan 2D berlapis dengan parallax, kabut dan blur sudah memberi banyak kedalaman. Jangan pindah ke three.js hanya demi kedalaman.

## Kontrak frame

Kedua template dan renderer memakainya bersama:

```js
window.SCENE = { width: 1080, height: 1920, fps: 30, frames: 150 };
window.renderFrame = n => { /* gambar frame n sepenuhnya, hanya dari n */ return Promise.resolve(); };
window.HITS = [{ frame: 84, name: 'rocket lands (impact)' }];
```

- **Sebuah frame hanya bergantung pada nomornya.** Tidak ada `Date.now()`, tidak ada `performance.now()` di dalam gambar, tidak ada `Math.random()` (pakai generator ber-seed di template), tidak ada state yang dibawa dari frame sebelumnya. Pegas dan follow-through adalah rumus dari "jumlah frame sejak kejadian". Inilah yang membuatmu bisa me-render frame 84 sendirian, me-render ulang satu rentang setelah perbaikan, dan mendapat gambar yang sama dua kali.
- Dibuka di browser, halaman ini memutar dirinya berulang dengan bilah geser: beri user file itu untuk ditonton sebelum render apa pun.
- Dengan `?frame=N` ia hanya menggambar frame itu dalam ukuran penuh. Renderer membukanya dengan cara itu.

## Bekerja dari template

1. Salin template ke `<proyek>/src/scene.html`. Untuk three.js tanpa jaringan, salin juga `three.module.js` **dan** `three.core.js` ke `src/lib/`.
2. Pertahankan kontraknya, alat bantunya (`seeded`, `ease`, `key`, `settle`) dan enam fungsi cue. Tulis ulang apa yang digambar tiap cue untuk subjek baru, satu cue setiap kali, dengan urutan cahaya, tekstur, kedalaman, efek, lalu gerak.
3. Still dulu:
   ```
   node scripts/render_page.mjs src/scene.html --stills 0,45,90 --dir stills/
   ```
   Lihat hasilnya, jalankan pemeriksaan still di `review.md`, tunjukkan ke user.
4. Lalu klipnya, yang kecil dulu:
   ```
   node scripts/render_page.mjs src/scene.html --out renders/draft_01.mp4 --scale 0.5
   node scripts/render_page.mjs src/scene.html --out renders/final_silent.mp4
   node scripts/render_page.mjs src/scene.html --out renders/patch.mp4 --start 60 --end 95     # satu rentang lagi
   ```
   Di samping MP4 ia menulis `<nama>.hits.json` dari `window.HITS`: berikan itu ke `sound_kit.py`.
5. Beberapa shot: satu halaman per shot, atau satu halaman yang `renderFrame`-nya berganti menurut nomor frame. Gabungkan klip dengan `ffmpeg -f concat`.

Renderer butuh Node, Playwright dengan Chromium, dan ffmpeg. Ia mencari Playwright di dekat halaman, di dekat skrip, di folder kerja dan di `NODE_PATH`. Kalau tidak ada, ia memberi tahu dan keluar dengan kode 2: `npm i playwright && npx playwright install chromium` (tanya user sebelum memasang). Setiap error halaman atau error console menghentikan render dengan pesannya, jadi frame rusak tidak pernah masuk ke video diam-diam. Ia menolak menimpa output kecuali dengan `--force`.

## Resep per cue

| Cue | canvas 2D | three.js |
|---|---|---|
| LIGHT | `cueLight` mengembalikan arah dan warna cahaya; setiap bentuk diberi bayangan dengannya (sisi terang, sisi bayangan, bayangan jatuh), dan gradasi langit paling terang ke arah sumbernya | `DirectionalLight` rendah hangat dengan shadow map lembut sebagai key, `HemisphereLight` sebagai fill dingin, directional light kedua dari belakang sebagai rim, latar gradasi yang selaras; tone mapping ACES |
| TEXTURE | noise, grain dan arsiran dilukis sekali di canvas offscreen, lalu ditaruh di atas bentuk dengan `multiply` atau `overlay` | `cueTexture` melukis peta warna, bump dan roughness di canvas dari noise ber-seed untuk `MeshStandardMaterial`; pasang `colorSpace = SRGBColorSpace` hanya pada peta warna |
| DEPTH | setiap lapisan punya angka kedalaman yang mengatur parallax, kabut (lebih pucat dan biru kalau jauh) dan blur-nya; lukis lapisan blur sekali saja, bukan per frame | `Fog` dengan warna langit, bentuk jauh, subjek, bentuk gelap dekat lensa; field of view sempit (30 sampai 40 derajat) |
| MOTION | `cueMotion(n)` mengembalikan kamera dan pose subjek dari key; kamera adalah satu gerakan ber-ease sepanjang shot | fungsi yang sama; squash pada group yang titik asalnya di kaki, bagian longgar pada pivot masing-masing |
| EFFECTS | partikel ber-seed per lapisan, gradasi aditif untuk glow dan berkas cahaya, vignette dan grain terakhir | `Points` dan sprite aditif ditempatkan dari nomor frame; vignette dan grain di canvas 2D yang ditaruh di atas canvas WebGL |
| SOUND | `cueSound` mengembalikan daftar hit dari tabel beat yang sama dengan yang dipakai gerak | sama |

## Jebakan yang ditemui saat membuat template, dan solusinya

- **Blur itu lambat.** `ctx.filter = 'blur()'` di setiap frame melipatgandakan waktu render. Lukis lapisan blur sekali ke canvas offscreen lalu geser itu.
- **Tepi terlihat saat kamera bergerak.** Lukis setiap lapisan lebih lebar dari frame (template 2D melebihkan 160 px di tiap sisi) dan periksa sudut frame pertama dan terakhir.
- **Angka acak baru di tiap frame membuat tekstur mendidih.** Beri seed pada partikel dan noise sekali saja; hanya grain yang boleh berubah per frame, dan itu pun ber-seed nomor frame.
- **three.js butuh dua file kalau lokal.** `three.module.js` mengimpor `three.core.js`; kalau hanya yang pertama, halamannya gagal dimuat.
- **Canvas WebGL harus dibuat dengan `preserveDrawingBuffer: true`,** kalau tidak screenshot bisa keluar hitam.
- **Pasang `renderer.setPixelRatio(1)`** dan ukur canvas dari `SCENE`, kalau tidak ukuran output mengikuti layar mesinnya.
- **Subjek keluar frame di puncak lompatannya.** Setelah perubahan gerak apa pun, render frame ekstrem dari setiap aksi, bukan hanya frame pertama dan terakhir.
- **Cakram datar yang ditempel di badan melengkung berkedip bergaris** (dua permukaan berebut). Jauhkan sedikit dari permukaannya.
- **Glow cepat menumpuk:** jendela emissive ditambah sprite aditif meledak jadi putih. Jaga intensitas emissive di sekitar 1 dan opacity sprite di bawah 0,4, lalu periksa frame paling terang.
- **Tidak ada depth of field di three.js tanpa pass post-processing.** Kabut, tumpang tindih, skala dan latar depan gelap yang memikul kedalamannya; kalau blur fokus sungguhan penting, itu alasan untuk menawarkan Blender.
- **Teks:** gambar di canvas 2D (atau canvas overlay di three.js) supaya tetap tajam, dan jaga di dalam area aman HP.
