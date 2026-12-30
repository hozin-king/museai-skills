# Dosis Skills

Kumpulan skill khusus Kings untuk Dosis (Muse), dicadangkan dari `~/workspace/custom-skills/`. Repo ini private.

Total: **74 skill** di folder `skills/`.

## Cara pakai

1. Salin folder skill yang dibutuhkan ke `~/workspace/custom-skills/` di mesin Muse.
2. Tiap skill berisi `SKILL.md` (instruksi), `skill.yaml` (deskripsi pemicu), dan `NOTICE.md` (sumber dan lisensi) bila ada.
3. Sebut kebutuhanmu di chat; skill yang cocok terbaca otomatis dari deskripsinya.
4. Dependensi berat (node_modules dan sejenisnya) tidak ikut dicadangkan; pasang ulang mengikuti petunjuk di SKILL.md masing-masing.
5. Kunci API dan kredensial tidak pernah disimpan di repo ini; pakai environment variable atau Secure Vault.

## Daftar skill

- `agent_wrapped` — Video Wrapped pribadi dari riwayat agen lokal, memori, atau catatan Kings, sebagai video HyperFrames yang bisa disunting. Pakai saat Kings minta 'make my Wrappe
- `animated_infographic` — Buat video infografis animasi: ikon, angka kunci, dan konektor yang muncul berurutan dengan hierarki visual rapi; pakai saat Kings minta infografis bergerak, an
- `animation_principles` — Prinsip animasi agar gerakan terasa natural: easing, timing, overshoot, stagger, dan sinkron ke beat; pakai saat Kings minta animasi terasa hidup, tidak kaku, a
- `bang_animation_roblox` — Buat Short anak 3D bernarasi karakter avatar balok gaya Roblox (bang-animation-roblox, three.js): tema -> sinopsis disetujui Kings -> naskah voice-over -> audio
- `blocky_friendship_shorts` — Make a 15-30 second silent-comedy vertical short with original blocky 3D characters where two enemies become friends, rendered locally with Blender; use when Ki
- `cartoon_short_kit` — Buat Short kartun vertikal selesai dari audio: karakter kartu 2D bean-head di dunia 3D lukisan tinta (three.js Chromium headless, tanpa Remotion/GPU), musik dan
- `cartoon_world` — Make a horizontal 16:9 YouTube cartoon with a flat 2D hero in a detailed 3D world, lip-sync and finished MP4; use when Kings asks for a cartoon-world explainer 
- `chart_animation` — Buat video grafik animasi dari data: bar chart race, counter angka, ranking bergerak, visualisasi statistik; pakai saat Kings minta chart bergerak, video dari C
- `cli_anything` — Buat CLI terstruktur beroutput JSON plus SKILL.md untuk aplikasi GUI dan cari harness di CLI-Hub; harness dipasang satu per satu atas perintah Kings.
- `claude_shorts` — Ubah video panjang jadi klip Shorts vertikal siap viral (claude-shorts): transkripsi faster-whisper per kata, penilaian 8-12 kandidat segmen, persetujuan Kings,
- `explainer_video` — Buat video penjelasan 30-90 detik: naskah, storyboard, adegan, narasi dan takarir sinkron; pakai saat Kings minta explainer video, video cara kerja, atau onboar
- `figma_hyperframes` — Bawa Figma ke video HyperFrames: aset render, token brand, komponen, frame storyboard sebagai gerakan. Pakai saat Kings minta memakai desain/frame/logo Figma di
- `geography_videos` — Buat konsep dan prompt video Shorts geografi gaya peta satelit 3D neon (TechReview-ID Geography Videos, vibe @GeoGlobeTales): Fase 1 tabel 10 konsep viral 4 sce
- `ghost_editor` — Editor video AI open-source (ghost-editor): ubah rekaman mentah talking-head dari HP jadi reel vertikal 1080x1920 selesai sekitar 30 detik, pilih take terbaik, 
- `hyperframes` — Skill inti HyperFrames (HeyGen): baca dulu untuk membuat, menyunting, menganimasi, atau me-render video apa pun dengan HyperFrames (HTML dirender jadi video), t
- `hyperframes_cli` — HyperFrames CLI: scaffold proyek, cek frame, sunting timeline, pratinjau, render, berbagi, riwayat proyek. Pakai saat Kings minta menjalankan perintah hyperfram
- `hyperframes_registry` — Registry HyperFrames: sekitar 450 blok dan komponen siap pakai sebagai sumber yang bisa disunting (transisi, overlay, judul, kinetic type, takarir, grafik, peta
- `in-this-town` — Turn a supplied script into an original block-character 3D vertical short with storyboard, local preview, captions and edit plan; use for In This Town or Roblox
- `install_github_tool_or_skill` — Install a tool or skill pack from a GitHub, Drive or zip link the user shares, with a pinned version, a runtime check that its core output can run here, proper 
- `javascript_animation` — Buat animasi canvas JavaScript frame demi frame tanpa aset gambar, satu berkas HTML mandiri lalu render MP4; pakai saat Kings minta animasi digambar dari kode, 
- `lower_thirds` — Buat lower third dan overlay siaran transparan: name strap, corner bug, pengingat subscribe, render WebM alpha atau ProRes 4444; pakai saat Kings minta lower th
- `media_use` — Media untuk video HyperFrames: musik, SFX, gambar, ikon, logo, voiceover, avatar, video hasil generate, transkrip, cutout, color grade, dengan HeyGen atau alat 
- `motion_art_direction` — Arahan seni motion graphics: bahasa gerak, nada, pacing, hierarki, dan konsistensi antaradegan; pakai saat Kings minta direction video motion, menentukan gaya g
- `narator_tts` — Narator TTS bahasa Indonesia gaya Narator_TTS: edge-tts Gadis/Ardi, preset energik/ceria/dramatis, tag [JEDA] dan [SFX], auto-ducking BGM; pakai saat Kings mint
- `narator_tts_id` — Narasi TTS bahasa Indonesia natural (edge-tts Ardi/Gadis, cadangan Piper offline) dengan preset ekspresi dokumenter, horor, berita, ceria, anak, santai; pakai s
- `ngonten_ai_stickman_studio` — Make a 55-70 second vertical stickman animated story Short with 2D cartoon characters in a 3D world, lip-sync, camera takes and a judge loop, rendered locally w
- `photo_cleanup_edit` — Clean up a supplied photo by removing only the dirt or blemish the user named, such as bersihkan foto ini, and deliver it as PNG without changing colour, shape 
- `reference_video_recreation` — Recreate a short video like a reference reel or clip the user points at, matching its look, movement, text and narration, and use it whenever the user asks for 
- `remotion_best_practices` — Skill resmi Remotion (remotion-dev/skills v4.0.551): router praktik terbaik membuat video dengan Remotion/React — buat proyek dan komposisi, markup dan animasi,
- `remotion_to_hyperframes` — Bawa kode video yang sudah ada ke HyperFrames dan verifikasi frame demi frame: Remotion, Motion Canvas, Lottie, Three.js, p5.js, canvas, HTML/CSS, Manim, After 
- `remotion_video` — Buat video programatik Remotion di React dan render MP4/GIF dari kode, sinkron audio/beat; pakai saat Kings minta video Remotion, showreel, atau animasi logo/br
- `repo_launch_video` — Buat video peluncuran/rilis proyek perangkat lunak dari repo-nya sendiri, 15-30 detik MP4 plus GIF README; pakai saat Kings minta launch video, demo video, atau
- `reverse_any_video` — Bangun ulang berkas video apa pun sebagai proyek HyperFrames yang bisa disunting, dicek frame demi frame terhadap aslinya. Pakai saat Kings minta meniru/merekre
- `slideshow_hyperframes` — Slideshow HyperFrames untuk presentasi langsung: slide, fragment reveal, hotspot bercabang, mode presenter dengan catatan. Pakai saat Kings minta deck/presentas
- `stickman_2d3d` — Make a vertical stickman 2D-in-3D animated short locally with three.js or the CPU fallback renderer; use when Kings asks for a stickman 2D in 3D video like the 
- `style_sampling` — Episode baru dalam gaya video terbukti (Collage Explainer, Finance Explainer, Animated Science, 3D Brand, 3D True Crime) dengan topik Kings. Pakai saat Kings mi
- `talking_head_b_roll` — Tambahkan b-roll motion graphics ke video talking-head: transkrip bertiming kata, grafik dari ucapan, render MP4 bersuara asli; pakai saat Kings punya rekaman o
- `yt-audit`
- `yt-chapters`
- `yt-comment`
- `yt-edit`
- `yt-package`
- `yt-plan`
- `yt-retention`
- `yt-script`
- `yt-seo`
- `yt-shorts`
- `yt-viral`
- `yt_channel_growth` — Analisis pertumbuhan channel YouTube Kings secara otomatis: jalankan alat analisis Shorts dari data publik, baca rata-rata vs median 10 Shorts terakhir, ambang 

- `yt_creator_basics` — Dasar resmi YouTube Creator Basics untuk Hozin Wate: channel, format, pedoman/hak cipta, YPP dan iklan, upload, Studio, judul/thumbnail, kartu/layar akhir/playlist, postingan Komunitas, keselamatan kreator.
- `yt_studio_tools` — Alat resmi YouTube Studio dari playlist YouTube Tools: navigasi Studio, tab Konten dan Pemberitahuan, Analytics dan Advanced Mode/Ask Studio, Trim & Cut, layar akhir, uji A/B judul/thumbnail, komentar dan jeda komentar, Copyright Match, deteksi kemiripan, pemulihan channel diretas, podcast RSS, Creator Awards.

## Keamanan

- `.gitignore` menolak `.env`, token, kunci, dan kredensial.
- Sebelum upload, seluruh berkas dipindai pola API key, token, kata sandi, secret, dan private key.
- Placeholder contoh seperti `YOUR_API_KEY` bukan rahasia sungguhan.

