# Format `rencana.json` (gaya Horor Malam v2 — Siluet Organik, Lampu Teplok, Parallax 3D & Shot Sinematik)

Semua waktu ditulis sebagai **frasa dari naskah** (2–4 kata berurutan yang persis ada di `naskah`; tanda baca & huruf besar diabaikan). Pastikan frasa unik.

**handle** = watermark nama channel di video & thumbnail. Isi dengan handle channel milik user bila user menyebutkannya; bila tidak, tulis persis `@namachannelkamu`. Jangan mengarang handle dan jangan memakai handle channel lain.

```json
{
  "ukuran": "tegak",
  "judul": "Kata Nene 01 - Jangan Foto Bertiga v2",
  "seri": "KATA NENE #1",
  "handle": "@namachannelkamu",
  "warna_kunci": "biru",
  "naskah": "Teks persis VO. *Kata mencekam* menyala sesuai warna_kunci.",
  "bab": [ BAB, ... ],
  "penutup": {
    "saat": "frasa kalimat pertanyaan terakhir",
    "teks": "Menurutmu... Nene menjaga, atau menjemput?",
    "sub": "Tulis pendapatmu di komentar"
  },
  "thumbnail": {"detik": 46.8, "teks": "JANGAN FOTO|BERTIGA", "kunci": "DIAMBIL DULUAN", "y": 1360},
  "unggah": {"judul": "...", "deskripsi": "..."},
  "sfx": [["frasa", "synth:detak", -14]],
  "koreksi_waktu": {"frasa opsional": [12.4, 13.8]}
}
```
- `warna_kunci`: `"biru"` (biru hantu pucat, default) | `"merah"` (merah darah) | `"amber"` (kuning lampu minyak).
- `koreksi_waktu` *(opsional)*: hanya diisi jika di `check/sync_timeline.png` ada frasa tertentu yang perlu digeser manual — format `{"frasa": [mulai_dtk, akhir_dtk]}` (waktu absolut di video) atau `{"frasa": +0.25}` (geser relatif detik).

## Ukuran layar
`"ukuran": "tegak"` (bawaan) atau `"ukuran": "lebar"` di tingkat paling atas. Titik tengah tetap `x` 540, `y` 960 di kedua ukuran.
Khusus `lebar`: layar membentang dari `x` -1160 sampai 2240, jadi jangan menumpuk semua tokoh di tengah. Beri jarak antar tokoh 450-600, `skala` 1.2-1.4, dan `x` antara -300 dan 1400. `teks_pamali` pakai `y` sekitar 330 supaya tidak menutupi wajah. Kecuali `layar_hp` dan `intip_pintu`, yang tetap memakai ukuran tegak di tengah.

## BAB (1 bab = 1 adegan, ±5–10 dtk; total 6–8 bab per video 60 dtk)
```json
{
  "mulai": "frasa awal ('' untuk bab pertama)",
  "latar": "rumah_kayu",
  "transisi": "fade",
  "depan": "pintu",
  "hujan": true,
  "kilat_jendela": true,
  "jam_dinding": true,
  "kursi_goyang": false,
  "kedip_lampu": true,
  "kamera": {"dari": [540, 960, 1.0], "ke": [540, 900, 1.12]},
  "isi": [ ITEM, ... ]
}
```
Pilihan `latar` (9 latar & shot sinematik):
- `rumah_kayu` — papan kayu gelap, lampu gantung berkedip + lampu teplok api goyang, jam dinding berayun, jendela hujan + kilat bayangan, kursi goyang opsional (`kursi_goyang: true`).
- `kamar_gelap` — kamar tidur malam biru gelap, jendela hujan & bulan purnama + tirai bergoyang, lemari terbuka sedikit.
- `lorong` — lorong perspektif 1-titik gelap menuju celah pintu bercahaya di ujung + kabut lantai.
- `intip_pintu` — **SHOT POV BARU**: mengintip dari balik celah pintu kayu yang perlahan berderit terbuka lebar (otomatis bunyi derit pintu!).
- `close_up` — **SHOT SINEMATIK BARU**: close-up wajah siluet besar tersorot cahaya HP/lampu (`cahaya: "cold"`/`"amber"`, `mata_buka: true` → mata perlahan terbuka kaget!).
- `teras_kabut` — teras desa malam, pilar kayu, daun pisang, bulan purnama, kabut tebal.
- `jalan_desa` — jalan desa malam diapit pohon tua, hujan, lampu jalan berkedip, kabut.
- `hutan_malam` — 3 lapis siluet pepohonan berkabut + cahaya bulan menembus kanopi.
- `layar_hp` — gelap dengan cahaya biru layar HP (`kamera_hp: true` → viewfinder `REC` + `hitung` + bunyi shutter otomatis saat `kilat`).
- `gambar:namafile.jpg` — foto unggahan user + efek gelap, kabut, & slow zoom.

Pilihan `depan` (lapisan *foreground blur* parallax 3D): `"pintu"` | `"tirai"` | `"daun"` | `"none"`.
Pilihan `transisi`: `"fade"` atau `"kedip"`.

## ITEM (`saat` & `sampai` opsional = frasa dari naskah)
| jenis | parameter utama | kegunaan |
|---|---|---|
| `sosok` | `tipe` (`pria`/`wanita`/`hijab`/`anak`/`nenek`/`peci`/`rambut_panjang`), `pose` (`berdiri`/`pegang_hp`/`menoleh`/`menunduk`), `x`, `y`, `skala`, `mata` (`none`/`pucat`/`merah`), `muncul` (`fade`/`geser`) | siluet organik berpose dengan rim-light arah cahaya |
| `hantu` | `bentuk` (`bayangan`/`tangan`/`pocong`/`kuntilanak`/`sosok_tinggi`), `x`, `y`, `skala`, `efek` (`merayap`/`kedip`/`berpendar`), `opasitas` | entitas horor Nusantara asap berlapis + *head tilt* tak wajar; otomatis memicu SFX `synth:impact` |
| `foto_bingkai` | `x`, `y`, `lebar`, `tinggi`, `hantu_muncul` (frasa), `bentuk_hantu`, `teks` | pigura foto keluarga yang bisa memunculkan sosok tambahan + SFX detak |
| `teks_pamali` | `atas`, `teks`, `y` (500) | kartu judul horor font mesin ketik |
| `jam` | `teks` ("03:00"), `sub`, `x`, `y` | penunjuk jam malam berpendar merah + SFX detak jam |
| `kilat` | `saat` (wajib), `getar` (`true`/`false`) | kilatan singkat + getaran kamera (+ shutter otomatis di `kamera_hp`) |
| `foto` | `file`, `x`, `y`, `lebar`, `tinggi`, `miring` | foto unggahan user berbingkai gelap |

## Audio Horor Bawaan (dibuat mesin sendiri, aktif otomatis)
Tanpa mengunggah musik/SFX apa pun, mesin otomatis mensintesis **dark sub-bass drone + angin malam + nada piano horor minor** serta SFX prosedural (`synth:impact`, `synth:detak`, `synth:derit`, `synth:whoosh`, `synth:jam`, `synth:shutter`) secara real-time, jadi tidak memakai musik atau rekaman milik orang lain. Jika user mengunggah file `musik.*` atau `sfx/*.mp3` sendiri, file unggahan user otomatis diprioritaskan.
