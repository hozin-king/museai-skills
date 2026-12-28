# Score: enam cue secara mendalam

Isi: 1 LIGHT · 2 TEXTURE · 3 DEPTH · 4 MOTION · 5 EFFECTS · 6 SOUND · 7 Warna · 8 Komposisi · 9 Daftar shot · 10 Urutan kerja

Untuk setiap cue: pertanyaan yang dijawab di score, tampilan frame kalau cue itu tidak ada, cara membangunnya di setiap rute, dan cara memeriksanya di still.

## 1. LIGHT (cahaya)

Cahaya memberi tahu penonton mereka ada di mana, jam berapa, dan harus melihat ke mana. Ia yang pertama karena tekstur dan kedalaman tidak terlihat tanpanya.

**Putuskan:** Apa sumbernya (matahari, jendela, lampu, layar, api)? Di mana letaknya: sisi mana, setinggi apa? Apa warnanya, dan apa warna bayangannya? Apa yang tetap gelap?

**Kalau tidak ada, terlihat seperti:** semua sisi benda sama terang, tidak ada bayangan jatuh, latar satu warna, subjek tidak lebih terang dari yang lain.

**Bangun:**
- Tiga peran, satu ide. Cahaya **key** dari satu sisi (30 sampai 60 derajat dari kamera, jangan pernah dari arah kamera). Cahaya **fill** yang jauh lebih lemah (seperempat key atau kurang) supaya bayangan tetap punya detail tapi tetap bayangan. Cahaya **rim** dari belakang yang menggambar tepi terang dan memisahkan subjek dari latar.
- **Hangat melawan dingin.** Cahaya hangat memberi bayangan dingin, cahaya dingin memberi bayangan hangat. Satu pilihan ini membuat frame terlihat dilukis, bukan sekadar di-render.
- **Langit atau latar selaras** dengan cahaya: lebih terang dan hangat ke arah sumbernya.
- **Bayangan di tanah.** Bayangan jatuh merekatkan subjek ke dunianya. Bayangan kontak (gelap dan rapat di titik sentuh) lebih merekatkan lagi.
- Taruh **area paling terang dan paling kontras di subjek**. Gelapkan sudut-sudutnya.

| Rute | Caranya |
|---|---|
| Blender | sun atau area light sebagai key dengan bayangan lembut, area fill yang lemah, rim di belakang; warna world atau langit yang cocok; exposure lewat view di color management |
| three.js | `DirectionalLight` dengan shadow map sebagai key, `HemisphereLight` sebagai fill dengan warna langit dan warna tanah, directional light kedua dari belakang sebagai rim; tone mapping menyala |
| 2D | pilih satu vektor cahaya dan pakai di mana-mana: sisi terang dan sisi bayangan di setiap bentuk (dua nada atau gradasi sepanjang vektor), bayangan jatuh digambar sebagai bentuk gelap miring menjauhi cahaya, gradasi langit, glow lembut di sisi cahaya |

**Periksa di still:** Bisakah kamu menunjuk letak cahayanya? Apakah semua benda sepakat? Apakah subjek yang paling kontras? Sipitkan mata: ada tiga tingkat jelas (terang, sedang, gelap) atau bubur abu-abu?

## 2. TEXTURE (tekstur)

Tekstur mengatakan benda terbuat dari apa. Mata membaca warna yang bersih sempurna sebagai "komputer".

**Putuskan:** Untuk tiap permukaan utama, materialnya: kertas, tanah liat, logam bercat, kulit, kain, batu, air. Seberapa kasar? Seberapa tua?

**Kalau tidak ada, terlihat seperti:** warna polos, gradasi sempurna, tepi seperti penggaris, kehalusan yang sama di mana-mana.

**Bangun:**
- **Variasi di tiga ukuran:** besar (perubahan nada pelan di seluruh permukaan), sedang (noda, goresan, keausan, panel), halus (grain).
- **Patahkan tepinya** kalau gayanya mengizinkan: garis yang sedikit bergoyang, sudut gompal, tepi lembut pada benda jauh.
- **Kekasaran juga bervariasi.** Permukaan yang kilapnya berubah dari satu titik ke titik lain terlihat nyata; kilap seragam terlihat plastik.
- Tekstur tetap **di bawah cahaya**: ia memodulasi nada terang dan bayangan, bukan menggantikannya. Kalau tekstur mengganggu keterbacaan, turunkan kontrasnya dulu sebelum menghapusnya.
- Satu **grain halus di seluruh frame** di akhir menyatukan semuanya.

| Rute | Caranya |
|---|---|
| Blender | node prosedural: noise ke variasi warna, ke roughness dan ke bump; skala berbeda untuk masing-masing; tidak ada objek yang dibiarkan dengan material bawaan |
| three.js | gambar peta warna, roughness dan bump di canvas lewat kode (noise ber-seed) dan pakai `MeshStandardMaterial`; jangan pernah material basic tanpa cahaya untuk adegan bercahaya |
| 2D | noise ber-seed dan grain kertas digambar sekali ke canvas offscreen lalu di-multiply di atas bentuk; arsiran atau gradasi lembut; garis tepi yang sedikit bergoyang |

**Periksa di still:** Zoom ke 100%. Ada area yang cuma satu warna polos? Bisakah kamu menyebut material tiap permukaan?

## 3. DEPTH (kedalaman)

Kedalaman mengubah gambar menjadi tempat.

**Putuskan:** Apa yang ada di latar depan, dekat lensa? Apa bidang subjeknya? Apa yang jauh? Di mana fokusnya? Apa yang dilakukan udara seiring jarak?

**Kalau tidak ada, terlihat seperti:** semuanya sama tajam dan sama jenuh, tidak ada yang menutupi subjek, latar belakang yang seperti tembok.

**Bangun:**
- **Minimal tiga lapisan:** latar depan, subjek, latar belakang. Biarkan **saling menutupi**: tumpang tindih adalah petunjuk kedalaman terkuat.
- **Atmosfer.** Benda jauh lebih pucat, kontrasnya lebih rendah dan bergeser ke warna langit. Benda dekat lebih gelap dan lebih jenuh.
- **Fokus.** Subjek tajam; latar depan dan latar jauh lembut. Bentuk blur di dekat lensa (daun, pagar, bahu) membingkai subjek dan menambah kedalaman hampir tanpa usaha.
- **Skala dan parallax.** Benda mengecil seiring jarak, dan saat kamera bergerak, lapisan dekat bergeser lebih banyak daripada yang jauh.
- **Bidang tanah** berperspektif, supaya subjek berdiri di suatu tempat.

| Rute | Caranya |
|---|---|
| Blender | depth of field kamera dengan fokus di subjek, mist pass atau volume untuk kabut, satu objek dekat lensa, latar yang jauh |
| three.js | `Fog` dengan warna langit, lapisan ditempatkan di jarak sungguhan, mesh latar depan dekat kamera, field of view sempit (30 sampai 45 derajat) supaya kedalaman memampat dengan indah |
| 2D | setiap lapisan punya nilai kedalaman: skala, parallax, blur, kepucatan dan geseran biru semuanya mengikutinya; gambar latar depan blur dan lebih gelap |

**Periksa di still:** Hitung lapisannya. Adakah yang menutupi subjek atau berada di depannya? Apakah latar yang jauh lebih pucat daripada yang dekat?

## 4. MOTION (gerak)

Dua hal bergerak: kamera dan subjek. Keduanya butuh bobot. Detailnya ada di `principles.md`.

**Putuskan:** Per shot, satu gerakan kamera dan alasannya. Aksi kunci subjek dan tiga bagiannya (persiapan, aksi, settle). Berat atau ringan? Cepat atau tenang? Bagian sekunder mana yang ikut?

**Kalau tidak ada, terlihat seperti:** kecepatan tetap, semuanya mulai dan berhenti di frame yang sama, kamera terkunci pada adegan diam atau kamera yang mondar-mandir, gerakan tanpa persiapan.

**Bangun:**
- **Beri ease pada semuanya.** Gerakan kamera memakai ease in dan out yang halus sepanjang shot.
- **Paling banyak satu gerakan kamera per shot**, satu arah: push-in (fokus, tegang), pull-out (mengungkap), orbit pelan (menunjukkan bentuk), follow (energi), crane naik (pembuka). Tidak pernah berbalik arah; untuk sudut lain, potong.
- **Berselang (stagger).** Bagian-bagian mulai terpaut beberapa frame dan selesai terpaut beberapa frame.
- **Tahan (hold).** Setelah aksi mendarat, tahan posenya sejenak dengan sesuatu yang kecil tetap hidup (napas, partikel melayang, dorongan kamera pelan).
- **Motion blur** pada gerakan cepat kalau rutenya mendukung.

**Periksa:** di draft, telusuri frame di sekitar setiap aksi. Ada persiapannya? Ada yang overshoot lalu settle? Ada gerakan yang linear?

## 5. EFFECTS (efek)

Efek adalah udara dan lensa. Efek membuat tempat terasa dihuni. Buat halus: kalau penonton menyadari efeknya sebelum subjeknya, itu berlebihan.

**Putuskan:** Apa yang ada di udara (debu, kabut, hujan, salju, percikan api, serbuk sari, gelembung)? Apa yang ditambahkan lensa (glow di bagian terang, vignette, grain, sedikit pergeseran warna)? Aksi mana yang mendapat letupan (kepulan saat mendarat, percikan, riak)?

**Kalau tidak ada, terlihat seperti:** ruang hampa. Bersih, steril, mati.

**Bangun:**
- **Partikel ambien** di beberapa kedalaman, pelan, menangkap cahaya key. Sedikit tapi terbaca lebih baik daripada banyak tapi berisik.
- **Efek cahaya:** glow lembut di sekitar area paling terang, berkas cahaya yang terlihat kalau ada kabut dan sumber kuat.
- **Efek reaksi** yang terikat pada aksi: debu saat sesuatu mendarat, riak saat sesuatu menyentuh air. Ini jatuh di frame hit dan mendapat suara.
- **Lapisan lensa,** selalu terakhir dan selalu tipis: vignette, kurva kontras filmic, grain halus.

| Rute | Caranya |
|---|---|
| Blender | partikel kecil emissive atau terkena cahaya yang ditempatkan skrip ber-seed, volume untuk kabut, glare dan vignette di compositor, view transform filmic atau AgX |
| three.js | `Points` atau quad instanced dengan posisi ber-seed yang dianimasikan lewat nomor frame; glow sebagai sprite aditif; vignette dan grain di canvas 2D di atas canvas WebGL |
| 2D | partikel ber-seed per lapisan, gradasi radial aditif untuk glow, gradasi baji untuk berkas cahaya, vignette dan lapisan grain di atasnya |

**Periksa di still:** Sembunyikan efeknya dalam pikiran: apakah frame-nya jadi mati? Bagus. Sekarang lihat efeknya saja: apakah menarik mata dari subjek? Kurangi.

## 6. SOUND (suara)

Lihat `sound.md`. Di score, putuskan: room tone (suara tempatnya), efek untuk tiap aksi utama dan frame-nya, musik atau tidak, dan di mana momen paling keras. Tulis frame hit di daftar shot: itulah yang mengikat suara ke gambar.

## 7. Warna

- **Palet kecil:** satu warna dominan untuk sebagian besar frame, versi bayangannya, versi terangnya, dan **satu aksen** untuk hal yang harus ditemukan mata. Taruh aksen hanya di situ.
- **Terang-gelap dulu.** Ubah still jadi abu-abu: kalau subjeknya hilang, perbaiki kecerahannya sebelum menyentuh warnanya.
- **Saturasi adalah anggaran.** Belanjakan untuk subjek dan aksen; buat latar lebih tenang.
- Kalau ada brand, warna brand mengambil peran dominan dan aksen; warna terang dan bayangan dibangun di sekitarnya.

## 8. Komposisi

- **Satu subjek per frame,** ditempatkan di garis sepertiga atau tepat di tengah dengan sengaja, dengan ruang di arah hadap atau arah geraknya.
- **Siluet jelas:** hitamkan subjek dalam pikiranmu. Apakah posenya masih terbaca?
- **Tuntun matanya:** garis, cahaya dan bingkai latar depan semuanya menunjuk ke subjek.
- **Aman untuk HP:** pada video vertikal, taruh subjek dan semua teks di dalam 80% lebar bagian tengah dan jauh dari 12% atas serta 20% bawah, tempat aplikasi menaruh tombolnya.
- **Ukuran shot:** wide (kita di mana), medium (apa yang terjadi), close (apa yang penting). Ganti ukuran saat memotong; memotong di antara dua ukuran yang mirip terlihat seperti kesalahan.

## 9. Daftar shot

- **Satu ide per shot.** Kalau sebuah shot butuh "lalu kemudian", itu dua shot.
- **Panjang:** 1,5 sampai 4 detik untuk kebanyakan shot. Karya pendek (di bawah 8 detik) boleh satu shot dengan satu gerakan kamera.
- **Potong di aksi atau di hit,** bukan di jeda.
- **Mulai terlambat, selesai lebih awal:** mulai shot saat aksinya hampir terjadi, tinggalkan setelah mendarat dan ditahan satu ketukan.
- **Detik pertama harus terbaca.** Buka dengan subjek, sudah terkena cahaya, sudah hidup. Jangan fade pelan dari hitam.
- Untuk tiap shot, tulis key frame-nya (still yang di-render) dan frame hit-nya.

## 10. Urutan kerja

Score, lalu still (cahaya, tekstur, kedalaman, efek), lalu gerak, lalu suara, lalu review. Jangan memoles gerak pada adegan yang cahayanya belum disetujui: perubahan cahaya mengubah semua yang lain.
