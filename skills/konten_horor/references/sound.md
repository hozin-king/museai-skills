# Suara

Animasi bisu terlihat belum selesai sebagus apa pun gambarnya, dan suara yang jatuh dua frame terlambat membuat gambarnya terasa salah. Seluruh cue ini satu aturan: **suara jatuh tepat di aksinya, sampai ke frame-nya.**

## Putuskan di score

1. **Room tone.** Suara tempatnya: angin, dengung ruangan, laut, malam. Sangat pelan, dari awal sampai akhir. Ini menghilangkan kesunyian digital.
2. **Satu efek untuk tiap aksi utama,** di frame hit-nya: whoosh untuk gerakan cepat, impact untuk mendarat, tick untuk kemunculan kecil, shimmer untuk pengungkapan, riser menuju momen terbesar.
3. **Musik atau tidak.** Dengan lagu milik user sendiri, aksinya digeser ke hit musiknya. Tanpa musik, efek dan room tone sudah cukup untuk karya pendek.
4. **Momen paling keras.** Satu saja. Semua yang sebelumnya memberi ruang untuknya.

## File hits

Setiap rute menulis frame tempat aksi mendarat:

```json
{"fps": 30, "frames": 150, "hits": [{"frame": 42, "name": "land"}, {"frame": 96, "name": "whoosh pass"}]}
```

(template web menyediakan `window.HITS`; template Blender menulis `hits.json`). Jaga file ini tetap benar: kalau sebuah keyframe bergeser, hit-nya ikut bergeser.

**Tulis nama hit dalam bahasa Inggris** (`land`, `whoosh`, `pop`), walau score-nya berbahasa Indonesia: `sound_kit.py` memilih suara dari kata kunci Inggris dan tidak mengenali "mendarat" atau "muncul".

## Efek buatan kode

`scripts/sound_kit.py` membuat seluruh trek efek dari file hits, tanpa mengunduh apa pun:

```
python scripts/sound_kit.py --hits src/hits.json --out sound/sfx.wav [--tone wind|room|night|none] [--seed 7]
python scripts/sound_kit.py --list            # daftar suara dan kata yang memilihnya
python scripts/sound_kit.py --one impact --out sound/impact.wav
```

Nama tiap hit memilih suaranya lewat kata kunci (`land`, `hit`, `impact`, `drop` memberi impact; `whoosh`, `pass`, `move`, `swing` memberi whoosh; `pop`, `tick`, `tap`, `click` memberi tick; `reveal`, `shine`, `sparkle` memberi shimmer; `rise`, `build` memberi riser, yang berakhir di frame-nya; `splash`, `water` memberi splash). Sebuah hit juga boleh membawa `"sound": "impact"` dan `"gain": -6` (dB) untuk memilih langsung. Whoosh ditempatkan supaya puncaknya, bukan awalnya, ada di frame itu; riser supaya akhirnya di sana.

Suara sintetis ini sederhana dan bersih. Cukup untuk memikul karya pendek. Untuk mix yang lebih kaya, user bisa menambahkan rekaman sendiri atau library yang mereka punya lisensinya.

## Musik milik user

Kalau user memberi lagu, ukur dulu sebelum menempatkan apa pun:

```
python scripts/music_hits.py sound/music.mp3 --fps 30                 # hit lagu yang sebenarnya, dalam frame
python scripts/music_hits.py sound/music.mp3 --fps 30 --actions src/hits.json --offset 0   # tiap aksi dibandingkan hit terdekat
```

- **Ukur, jangan menghitung ketukan.** Bass sering sinkopasi: hit-nya jatuh di antara ketukan tempo nominal. Aksi yang ditempatkan di grid ketukan hasil hitungan mendarat beberapa frame setelah dentumannya, dan penonton merasa "hentakannya tidak pas" tanpa tahu sebabnya.
- **Geser gambar ke musik,** bukan musik ke gambar: ubah keyframe supaya tiap aksen yang terlihat (potongan, pendaratan, hentakan, gestur) berjarak paling jauh satu frame dari hit sungguhan. Memotong musik supaya pas adalah pilihan terakhir.
- **Aksi terbesar mendapat hit paling keras** (skrip menandainya).
- Kalau ada suara orang: kata kunci yang diteriakkan ditaruh dengan **vokalnya** di hit, bukan konsonan pertamanya. Konsonannya datang sebelum itu.
- Mulai musik di frame 0. Satu detik sunyi sebelum musik terbaca sebagai kesalahan.

Jangan pernah mengunduh musik atau suara tanpa bertanya ke user. Sebutkan sumber dan lisensinya saat menawarkan.

## Mix

Level awal: suara orang paling keras; efek 6 sampai 10 dB di bawah suara orang; musik 12 sampai 18 dB di bawahnya selama ada yang berbicara dan sampai 6 dB di bawahnya saat tidak ada suara orang; room tone 25 sampai 30 dB di bawah. Semuanya diberi fade in dan out pendek (5 sampai 10 ms) supaya tidak ada bunyi klik.

Pasang di bawah gambarnya:

```
ffmpeg -i renders/final_silent.mp4 -i sound/sfx.wav -i sound/music.wav \
  -filter_complex "[2:a]volume=-12dB[m];[1:a][m]amix=inputs=2:normalize=0,alimiter=limit=0.9[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest renders/final.mp4
```

Tanpa musik: `ffmpeg -i final_silent.mp4 -i sfx.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4`.

Targetnya sekitar −14 LUFS keseluruhan dengan puncak di bawah −1 dB (`ffmpeg -i final.mp4 -af ebur128 -f null -` mencetak loudness-nya; `check_animation.py` juga melaporkannya).

## Periksa

- Puncak tiap efek dibandingkan frame-nya: `python scripts/music_hits.py renders/final.mp4 --fps 30 --actions src/hits.json --band full` mendaftar selisihnya. Dalam satu frame berarti benar. Whoosh adalah pengecualian: puncaknya ada di frame-nya, jadi serangan awalnya terbaca beberapa frame lebih cepat, dan serangan riser ada di awalnya; nilai keduanya dari tempat puncak dan akhirnya.
- Tidak ada clipping, tidak ada bagian sunyi di awal atau akhir.
- Kamu tidak bisa mendengarnya. Katakan itu saat menyerahkan: "Saya memeriksa timing dan levelnya lewat pengukuran; saya belum mendengarkan mix-nya."
