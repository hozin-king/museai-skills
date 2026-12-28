---
name: paperwork
description: "Buat video animasi 3D cara kerja mesin/mekanisme (Paperwork, three.js dari kode tanpa berkas model): bagian dibangun satu per satu, gerakan terhubung fisik sesuai rasio asli, kartu langkah, label penunjuk, cutaway tembus pandang, exploded view, partikel aliran, suara sintetis terkunci gerakan, render MP4 vertikal Shorts 720x1280 mode CPU atau horizontal. Pakai saat Kings minta konten cara kerja, kenapa mesin bisa, animasi 3D ekskavator/alat berat/mesin, atau menyebut Paperwork."
---

# Paperwork: topic in, detailed 3D explainer out

> **Adaptasi Dosis untuk Kings (28 Des 2026).** Sumber: https://github.com/Yunuzz/paperwork
> commit `e323edde3ea89c8f502268296c1efb1e28e3e296` (Paperwork 1.0.0, 21 Des 2026, MIT,
> kredit Habibi). Di upstream skill ini untuk Claude Code; di sini Dosis menjalankannya
> langsung di terminal VM. Pasangannya skill `machine_reel_skills` (teknik contact-frame,
> tracked-marker, explode-reassemble, one-take) untuk hook/retensi, dan gerbang mutu
> `shorts_berhenti_scroll` tetap wajib sebelum render.
>
> **Yang sudah diubah dari upstream:**
> 1. `engine/engine.js`: ukuran panggung dari `?w=&h=` — vertikal 720×1280 render asli,
>    bukan panggung 1920×1080 yang terpotong. Mode potret: kartu langkah selebar frame
>    di atas, tag kanan disembunyikan, FOV kamera minimal 58 supaya model tidak terpotong
>    kiri-kanan.
> 2. `render/render.mjs`: viewport mengikuti `--size`; mencari `chrome-headless-shell`
>    di `~/workspace/tools/paperwork-browsers/` lebih dulu karena `/opt/meta-chromium`
>    menolak diluncurkan generik (Hatch WebGL domain policy); tambah `--no-sandbox
>    --disable-dev-shm-usage`. Browser uji: chrome-headless-shell 159.0.8154.112.
> 3. Dependensi `puppeteer-core` sudah terpasang di folder skill ini (`npm install`);
>    three.js terbawa di `engine/`. `node_modules/` tidak ikut repo skill.
>
> **Cara pakai untuk Kings (Shorts vertikal):**
> - Proyek di `~/workspace/paperwork/<slug>/`, scaffold:
>   `node ~/workspace/custom-skills/paperwork/render/new.mjs ~/workspace/paperwork/<slug> "<judul>"`
>   lalu ganti `scene.js` (contoh bawaan mesin 4-tak hanya referensi detail, jangan
>   diupload sebagai konten kita).
> - Cek frame dulu: `node ~/workspace/custom-skills/paperwork/render/render.mjs ~/workspace/paperwork/<slug> --cpu --size 720x1280 --stills 1,5,10`
>   dan LIHAT setiap PNG-nya. Render: perintah sama tanpa `--stills`, tambah
>   `--from/--to` untuk potongan. VM ini tanpa GPU: **selalu `--cpu`**.
> - Bingkai potret: kartu di atas, jadi model ditaruh tengah-bawah frame, target kamera
>   x di tengah (bukan digeser kiri seperti contoh horizontal), subjek besar 40–60%
>   frame sejak detik 0, hook aksi/menghitung ala bedah ekskavator Dramapendek di
>   `shorts_berhenti_scroll`. Durasi Shorts ±25–35 detik, bukan 60–80 detik bawaan.
> - Teks kartu/label bahasa Indonesia, narasi Gadis ekspresif (`narator_tts_id`)
>   menggantikan/menimpa soundtrack sintetis lewat `--audio <narasi.wav>`; audio akhir
>   sekitar -14 LUFS. Suara mesin sintetis boleh tipis di bawah narasi.
> - Aturan Kings tetap: audit menyeluruh pra-produksi (`pipeline_konten_auto`), fakta
>   mekanisme diverifikasi sebelum dimodelkan, paket hook lengkap, upload private dulu,
>   publikasi hanya atas persetujuan Kings, penanda AI diurus Kings sendiri, isi selalu
>   baru tidak menyalin video kreator lain adegan demi adegan.
> - Kecepatan CPU terukur 28 Des 2026: contoh mesin 4-tak 263 mesh, vertikal
>   720×1280 30 fps, 5 detik (150 frame) selesai 2 menit 32 detik termasuk soundtrack
>   (±0,92 detik/frame); Shorts 30 detik kira-kira 14 menit. Render potongan pendek
>   dulu untuk menilai sebelum render penuh.

You write ONE file per explainer (`scene.js`). The engine handles camera, cards,
callouts (auto-placed so they never collide), highlights, section cuts, ghosting,
explode, flows, the timecode bar, a live player and frame-exact rendering.
No external assets: every part is built from primitives.

**The standard is "down to the smallest detail".** A viewer who pauses on any frame
should find real sub-parts: fasteners, springs, seals, bearings, ribs, threads,
linkages. Never a bare box standing in for a mechanism.

Skill folder: the directory that contains this SKILL.md (call it `$S`).

**First run:** if `$S/node_modules` is missing, run `npm install` in `$S` once (installs `puppeteer-core` for rendering; three.js is already vendored in `$S/engine`). Rendering needs Node 18+, Google Chrome (or `CHROME_PATH`) and `ffmpeg` on the PATH.
- `$S/engine/engine.js` – the engine
- `$S/examples/four-stroke/scene.js` – the reference: 263 meshes in 18 named parts, 9 steps, 74 s. **Read it first every time** and match its level of detail.
- `$S/examples/watch/scene.js` – a second reference: a hand-wound mechanical watch, 288 meshes, slow motion and time-lapse driven by one watch-time variable.
- `$S/render/new.mjs` – scaffold a project. `$S/render/render.mjs` – stills / MP4.

## Workflow

1. **Pin the brief** (ask only if missing): topic, length (default 60–80 s for full detail;
   35–45 s if the user wants it short), theme (`paper` default, `blueprint`, `night`), accent colour, voiceover yes/no.
2. **Research the mechanism before modelling.** List how it really works: every
   moving part, what drives what, ratios (gear teeth, speeds), timing, materials,
   typical numbers. Check facts you are not sure of (web search). Detail that is wrong is worse than none.
3. **Write a parts tree** (in your head or a scratch note) before any code:
   assemblies → parts → sub-parts → fasteners. Use the detail checklist below. Aim for
   **100+ meshes for a simple device, 200+ for a machine** (the renderer prints the count on every run).
4. **Plan the story**: intro → outside anatomy → cutaway inside → how it is driven/timed →
   one step per stage of the cycle → exploded view (split in two steps if > 6 parts to label) → outro.
   Each step: one idea, one camera, 1–2 highlighted parts, 2–3 callouts **each with a `note`**
   giving a number, material, ratio or purpose. Card body ≤ 25 words, plain language.
5. **Scaffold**: `node $S/render/new.mjs explainers/<slug> "<title>"` (in the user's working dir), then replace `scene.js`.
6. **Reference photos: off by default.** Only add `ex.reference` if the user asks for it. Even then, use a photo only
   if it shows the SAME design as the model (same layout, same parts in the same places). A similar-but-different
   machine confuses viewers (for example, a pushrod engine photo beside an overhead-cam model).
   If no matching free-licensed photo exists, say so instead of using a near miss. Downloading needs the user's OK.
7. **Build `scene.js`**, following the example's structure:
   - Parts from helpers, registered with `ex.part(name, obj, {explode, anchor})`.
   - Mechanism animated ONLY from `t` in `ex.on(t => ...)`. Never use clocks, `Math.random` or accumulated state.
     Add to positions (`obj.position.y += ...`), don't assign, so explode offsets still work.
   - Make motion physically linked: derive every moving part from one master variable
     (crank angle, rotor angle...) using the real ratios. Example: cam = crank/2, valve lift
     read from the same profile the cam lobe was built with, chain advance = angle × sprocket radius.
8. **Check stills** before any video: `node $S/render/render.mjs explainers/<slug> --stills 3,9,17,...`
   (one per step, mid-step) and LOOK at every PNG in `stills/`. Fix: parts cropped or hidden behind
   the card (top-left), a callout dot pointing at nothing, a cut that hides the thing being explained,
   parts colliding or floating, an exploded view where parts overlap. Iterate until every still is clean. If the printed mesh count is under target, add detail before rendering.
9. **Render**: `node $S/render/render.mjs explainers/<slug>` (GPU, ~0.15 s/frame; run in background). The scene's soundtrack is built and muxed automatically.
   Options: `--fps 60`, `--size 1280x720`, `--from 10 --to 20`, `--audio track.mp3` (replaces the soundtrack), `--no-audio`, `--audio-only` (rebuild the soundtrack and remux into the existing MP4 in seconds), `--out file.mp4`, `--cpu` (software WebGL: use it if frames come out black, or if the machine is unstable under heavy GPU load; about 3.5× slower). Long videos can be rendered in chunks with `--from/--to --no-audio`, joined with ffmpeg's concat, then `--audio-only` adds the soundtrack.
10. **Verify the sound** (you cannot listen): draw the waveform (`ffmpeg -i <slug>.wav -filter_complex showwavespic ...`), check its shape matches the story, then find the loudest onsets in the WAV and grab the video frames at those exact times: each must show the event (bang ↔ spark frame).
11. **Deliver**: the MP4. The folder is also an interactive page: `node $S/render/serve.mjs explainers/<slug>` → http://127.0.0.1:5180/ (space play/pause, ←/→ steps, click to seek, `?t=12` to start at 12 s). The folder is self-contained, so it can be deployed as a static site as-is.
   For voiceover/music on top, use the media-use / hyperframes skills to make a track, mix it with `<slug>.wav`, then `--audio mix.wav --audio-only`.

## Sound (always): the machine must sound like it works

Write `ex.audio((a, ex) => {...})` in every scene. Take every sound time from the SAME function that drives
the motion (e.g. `crankDeg`) with `a.crossings(fn, period, phase)`, so sound cannot drift from picture:
- `a.bang(t)` combustion/impact · `a.pop(t)` gas release · `a.hiss(t, len, {freq})` flow while a valve/port is open
- `a.tick(t)` valve seating, latch, tooth · `a.snap(t)` spark/relay · `a.whir(t => revsPerSecond, {...})` continuous hum + rattle
- `a.room()` quiet room tone · `a.rate(fn, t)` speed of fn · soft UI ticks on every card are automatic (`uiSounds: false` to turn off).
Gate gas sounds off while the model is exploded. Slow steps → single, separate events you can hear one by one;
spin up at the end so the events merge into the real running note. See the four-stroke example.

## Detail checklist (go through it for every assembly)

- **Fasteners**: bolts with hex heads and threads (`ex.bolt`), nuts (`ex.hex`), bolt circles (`ex.around`), studs, circlips, washers.
- **Moving joints**: pins, bearings/bushes (`ex.ring`), journals, pivots, bearing caps with their bolts.
- **Springs, seals, rings**: `ex.spring`, piston/O-rings (`ex.torus`), gaskets (thin `ex.ring`/box).
- **Drive**: gears with correct tooth counts (`ex.gear`), sprockets + moving chain/belt (`ex.loop` + `ex.chain`), cams (`ex.cam`), linkages.
- **Housings**: walls with real thickness, cooling fins (`ex.fins`), ribs, bosses, mounting feet, covers; rounded machined edges (`ex.rbox`).
- **Fluids & energy**: what flows where (`ex.flow`), fluid volumes (translucent meshes), sparks/flames/heat as coloured, t-driven meshes.
- **Small touches**: drain plugs, dipsticks, labels/stickers, wires and hoses (`ex.tube`), handles, filters with pleats, grilles.
- **Inside**: use `section` (cutaway) to show interiors; hollow parts should be hollow (`ex.ring`, `ex.lathe` with an inner wall).

## Engine API (cheat sheet)

```js
import { Explainer, THREE, ease, clamp01, prog, window01 } from './engine/engine.js';
const ex = new Explainer({ title, kicker, accent: '#d8402f', theme: 'paper', duration: 74, tag: 'small<br><b>spec</b>', credit: '', sectionAt: 0 });
const M = ex.mat;   // M.body() M.metal() M.dark() M.accent() M.glass() M.color('#hex')
```
Shapes (all ink-outlined, `o = { pos:[x,y,z], rot:[degX,degY,degZ], mat }`; "axis Y" = rotate to re-aim):
- `ex.box(w,h,d)` · `ex.rbox(w,h,d,radius)` rounded · `ex.cyl(r,h,{r2,seg,open})` axis Y · `ex.ring(rIn,rOut,h)` hollow tube wall, axis Y
- `ex.sphere(r)` · `ex.cone(r,h)` · `ex.torus(R,r,{arc})` in XY plane (rot [90,0,0] to lie flat) · `ex.lathe([[radius,y],...])` (spin a profile; trace in and back out for hollow parts)
- `ex.tube([[x,y,z],...], r, {closed})` pipes, wires, hoses · `ex.extrude([[x,y],...], depth)` · raw `THREE.Shape` + `ExtrudeGeometry` then `ex.ink(mesh)` for custom outlines
- `ex.gear(R, teeth, thick, {hole})` axis Y · `ex.cam(base, lift, thick, {span, hole})` axis Z, peak at +X · `ex.blades(n,len,width,{hub,pitch})`
- `ex.spring(r, h, turns, wire)` along Y · `ex.bolt(r, len, {threads})` tip at y=0, head up · `ex.hex(r, h, {hole})` nut/bolt head
- `ex.around(n, R, i => obj, {start, face})` copies around Y · `ex.fins(n, rIn, rOut, thick, gap, {square})` · `ex.group([children], o)` · `ex.shadow(radius, floorY)`
- Chains/belts: `const lp = ex.loop([{c:[x,y], r}, ...], z)` (hull around pulleys) → `const links = ex.chain(lp.curve, n, {link:[l,h,w]})`, then `links.update(distance)` in `ex.on`.

Parts & animation:
- `ex.part('name', obj, { explode:[dx,dy,dz], anchor:[x,y,z] /*local callout point*/, parent:'otherPart' })` → returns obj
- `ex.on((t, ex) => { ... })` – drive everything from t. Helpers: `prog(t,a,b)` eased 0→1, `window01(t,a,b)` fade in/out, `ease.inOut`. `ex._explode(t)` = current explode amount.
- `ex.flow({ points:[[x,y,z],...], color, count:40, size:0.05, speed:0.3, show:[tStart,tEnd], parent })` – particles along a path.
- To colour something dynamically every frame, keep it OUT of `ex.part` (parts get their colours re-applied).

Timeline (camera: `{ pos:[x,y,z], target:[x,y,z], drift: deg/s orbit, move: transition s (1.8), fov }`):
- `ex.intro({ kicker, title /* <em>word</em> = accent italic */, body, dur: 5, camera })`
- `ex.step({ at, title, kicker, body, camera, highlight:[...], section:[...] /*cutaway: removes z > sectionAt, sweeping in*/, ghost:[...] /*see-through*/, hide:[...], explode: 0..1, labels:[{ part, at:[x,y,z], text:'UPPERCASE', note:'one useful fact', offset:[dx,dy], hot:true }] })` – lasts until the next step. A part kept in the same role by consecutive steps stays put (no blink).
- `ex.outro({ kicker, title, body, dur: 5, camera, explode: 0 })` · `ex.shot(at, camera)` extra camera key.
- `ex.reference({ src: 'assets/x.jpg', caption, credit, mark:[x%,y%], fit:'cover'|'contain', pos })` – OPTIONAL real photo panel (only on request, only exact matches), bottom-left. Steps take `ref: {...}` to swap the photo (the panel cross-fades) or `ref: false` to hide it. `mark` puts a pulsing ring on the part in the photo; check it lands right in the stills.
- `ex.audio((a, ex) => {...})` – the soundtrack (see Sound).

## Style rules

- Composition: the card owns the top-left. Put the camera `target` 1–3 units to the model's left so the model sits right of centre. The section cut removes the half facing +z, so cutaway cameras sit on the +z side.
- Callouts are auto-placed (kept on screen, off the card, apart from each other), but still choose offsets that point into empty space, ~200–320 px from the anchor.
- Every step: something moves, and every camera has a slow drift (±1.5–3 °/s).
- One `explode: 1` view (or two: top and bottom), parts spread on clear lanes with no overlaps, back to 0 in the outro.
- Highlight only what the card talks about. `hot: true` on the one callout that matters most.
- Plain, accurate copy. Kicker = one word; title = the stage name; body = what happens and why; notes = the precise fact.
- Make it original: build the user's subject your own way; never copy another creator's video shot for shot.

## Troubleshooting

- "Scene did not start" → JS error in scene.js; the renderer prints the page errors.
- Callout dot in the wrong place → set `anchor` on the part (local coords) or `at` on the label (part-local).
- Frames black / renderer crashes → add `--cpu`.
- Dependencies live in `$S/node_modules` (`npm install` there if missing). Chrome not found → set `CHROME_PATH`.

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
Untuk mesin: bagian bergerak mulai dengan beban/antisipasi kecil sesuai tenaga, kontak diberi contact frame dan redaman/overshoot kecil teredam agar terasa berbobot, bagian terhubung berhenti berantai bukan serentak, dan hold singkat sesudah langkah selesai agar kartu langkah sempat dibaca.
