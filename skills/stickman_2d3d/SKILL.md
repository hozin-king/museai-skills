# Stickman 2D in 3D Shorts

Make a vertical short where a flat 2D cartoon stickman character walks and
talks inside a 3D world (hills, trees, path, roller-coaster loop), like the
@dida_sida reference video. Use when Kings asks for a "stickman 2D in 3D"
video. For full 55–70 s story Shorts with consistent named characters, use
`ngonten_ai_stickman_studio` instead; this skill is the light, fast path.

## What is installed

- Tool: `~/workspace/tools/stickman-2d3d/`
  - `node_modules/three/` — three.js 0.170.0 (from Kings' Drive package,
    MIT; see NOTICE.md in this skill folder)
  - `demo.html` — three.js scene: 2D canvas-drawn stickman sprite
    (walk cycle, blink, talking mouth, wave) in a real 3D world with
    camera push-in. Deterministic per frame via `demo.html?t=<seconds>`.
  - `render_cpu.py` — PIL software renderer mirroring the same scene.
    **This is the working render path in this VM**: headless Chrome fails
    to create a GPU/WebGL context here (even `about:blank` screenshots
    hang; swiftshader/angle flags did not help, verified 2026-12-26).
- Source downloads: `~/workspace/tools/stickman-2d3d-src/`
  (`three js.tgz`, `video referensi.mp4`, reference frames).
- Output: `~/workspace/stickman-shorts/`

## Render (CPU path, proven)

```bash
cd ~/workspace/tools/stickman-2d3d
python3 render_cpu.py ~/workspace/stickman-shorts/<name>.mp4 5 24
```

540x960, H.264, silent, caption pill included. Proof:
`~/workspace/stickman-shorts/stickman-2d3d-demo-v1.mp4` (5 s, 24 fps).
To change story/captions/character, edit `CAPS`, `frame()`, and
`stickman()` in `render_cpu.py` (keep a copy per episode), or extend it
with narration audio muxed via ffmpeg afterwards.

## Render (three.js path, needs a working browser/GPU)

Open `demo.html?t=<seconds>` in a real browser, or screenshot frames with
headless Chrome on a machine where WebGL works, then stitch with ffmpeg.
Do not claim a three.js render from this VM unless frames were actually
captured and viewed.

## Rules

- Original character/scene only; the @dida_sida reference is style
  reference, never copy its assets or re-upload it.
- Kings chose the main/default stickman characters; keep the red-cap
  overalls character consistent unless he asks otherwise.
- Show Kings the script/captions before a long render; short demos can
  render directly.
- Verify every output with ffprobe and by reading extracted frames.
- No paid services, sign-ups, or credits.

## Gerak anti-kaku (audit KreiiV, 28 Des 2026)

Kings menunjuk video KreiiV "Sudah Banyak Keyframe, Kok Animasi Masih Kaku?"
https://www.youtube.com/watch?v=8N95jz8MpDc agar animasi buatan Dosis lebih
baik. Resep lengkap di `~/workspace/custom-skills/animation_principles/references/anti-kaku-karakter.md`.
Aturan mengikat: banyak keyframe bukan obat kaku — tiap aksi utama ditulis
lima beat (lihat target → antisipasi 0,15–0,35 detik → aksi dengan
timing/spacing tidak linear, gravitasi parabola → kontak dan follow-through
berantai offset 2–5 frame antar bagian tubuh, selektif jangan terasa karet →
hold hidup 0,3–0,8 detik sesudah payoff, bukan freeze dan bukan di pembuka
Shorts). QC spacing: tandai posisi subjek pada selang waktu sama, jarak sama
persis berarti linear berarti kaku. Perbaiki satu bagian setiap kali, uji
gerak pendek, jangan tambah efek sebelum gerakan dasar terbaca tenaganya.
Untuk stickman: lutut/siku menekuk sebagai antisipasi sebelum lompat/berlari, ujung tangan-kaki tertinggal dari badan (overlap), mendarat diredam berantai, dan jeda hidup sesudah aksi sebelum jalan lagi.
