![Animasi Roblox pake Claude, Sukses Bareng Vincent](images/banner.jpg)

# Animasi Roblox pake Claude

Prompt, skill, sama karakter buat bikin animasi pendek gaya Roblox pake Claude dan Blender. Gratis.

Dari **Sukses Bareng Vincent**: [YouTube](https://www.youtube.com/@suksesbarengvincent) · [Instagram](https://www.instagram.com/suksesbarengvincent/)

Ada dua cara. Pilih yang cocok buat kalian.

| | Cara 1: Prompt | Cara 2: Skill |
|---|---|---|
| Buat siapa | Baru mulai | Mau hasil yang mirip di video |
| Caranya | Copy paste ke Claude | Pasang engine, trus minta Claude |
| Karakter | Claude bikin dari nol | Knight, naga, kapten, astronot, alien, warlord udah ada |
| Yang dibutuhin | Claude, Blender, Blender MCP | Claude Code, Blender, Python, FFmpeg, Town Story Engine |

> Animasi knight sama naga di video dirender pake **Cara 2**. Kalo pake prompt doang, hasil kalian bakal beda, dan biasanya perlu beberapa kali revisi.

## Cara 1: Prompt

Buka **[PROMPT.md](PROMPT.md)**, copy satu-satu, trus ganti cerita, karakter, sama style-nya.

## Cara 2: Skill

**Isinya**

| Folder | Apa itu |
|---|---|
| `blocky-friendship-shorts/` | Skill-nya: cara nyusun cerita, kamera, ekspresi, sama alat render |
| `engine-addon/` | Knight, naga, castle, kostum lain, laut, planet alien, sama pembuat sound effect |

**Cara pasang**

1. Siapin **Town Story Engine**. Ini project terpisah (lisensi MIT) yang ngegambar karakternya, dan ngga termasuk di sini. Taro di folder
   project kalian dengan nama `town-engine`. Yang udah dites: versi `709befb`.
2. Taro `blocky-friendship-shorts` sama `engine-addon` di folder project yang sama.
3. Blender, Python, atau FFmpeg belom ada? Jalanin ini di dalem folder `town-engine`:
   ```
   python setup_check.py --fix
   ```
4. Balik ke folder project, trus pasang karakternya ke engine:
   ```
   python engine-addon/install.py town-engine
   ```
   File yang diubah di-backup dulu ke `town-engine/addon_backup`. Kalo versi engine-nya beda, ngga ada yang diubah.
5. Pindahin folder `blocky-friendship-shorts` ke `.claude/skills/`.
6. Buka folder project-nya di Claude Code, trus ketik:
   ```
   Bikin animasi pendek: tukang roti malem sama hantu yang akhirnya temenan.
   ```

Udah dites di Windows 11 sama Blender 5.3. Di Mac belom dites.

Animasinya ngga pake caption sama narasi. Ceritanya kebaca dari gerak, ekspresi, sama sound effect.

## Lisensi

[MIT](LICENSE): boleh dipake, diubah, sama dipake buat konten yang ngasilin duit. Potongan kode engine di
[engine-addon/NOTICE.md](engine-addon/NOTICE.md) tetep pake lisensi MIT-nya sendiri.

Ngga berafiliasi sama Roblox.
