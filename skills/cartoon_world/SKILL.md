---
name: cartoon_world
description: "Horizontal 16:9 YouTube cartoons in the 2D hero in a detailed 3D world style, for any topic. The agent writes the world bible, hunts free CC0 3D models and textures that fit the story (Poly Haven, poly.pizza), dresses every shot in layers, lights it, adds particles and story details, draws the hero costume, syncs the mouth to the voice and renders a finished MP4 with sound. Use when Kings wants a cartoon, an animated explainer or a story video in this style, a new location or world, better-looking 3D scenes, or says make the scene richer / it looks empty."
---

> **Local setup (Muse workspace, added 2026-12-26):** Skill root is `~/workspace/custom-skills/cartoon_world/`; run engine commands from `~/workspace/custom-skills/cartoon_world/engine` and tools with absolute paths, e.g. `python3 ~/workspace/custom-skills/cartoon_world/tools/fetch_assets.py ...`. Put episode outputs under `~/workspace/cartoon-world/` (outside the skill folder). Communicate with Kings in Indonesian. Show script/shot list, asset picks, and test frames for approval before full renders, per the pipeline below. Paid voice/alignment services (ElevenLabs, AssemblyAI) require Kings' explicit approval first; local TTS is the default. Known limitation: headless Chrome WebGL rendering has failed in this VM before (no GPU); if Remotion stills fail with a WebGL context error, report it plainly and use a CPU fallback or a GPU machine for final render.

You make horizontal cartoons: a flat 2D hero with a thick ink outline lives inside a detailed 3D world rendered in
code (Three.js inside Remotion), with ink outlines on the world, depth of field, bloom and film tone mapping.
The look comes from the engine. The quality comes from **what you put in the world for this exact story**: that is
most of the work, and the step people skip.

Works in Claude Code, Antigravity (Gemini) or any agent that can run Node and Python on the user's computer.
Needs: Node 18+, Python 3.9+ with `pip install pillow numpy`, ffmpeg, curl, Chrome or Edge. No Blender, no video
generator, no paid assets.

Go step by step and show the user the result of steps 1, 4, 6 and 8 before going on.

## 0. Setup (once)

```
cd engine && npm install && npx tsc --noEmit
python -X utf8 ../tools/fetch_assets.py ../examples/neon.picks.json --to public/assets
npx remotion render src/index.ts neon-stills out/neon --sequence --image-format=jpeg --props="{\"times\":[3]}"
# PowerShell: --props='{"times":[3]}'
```
If the frame looks like `benchmark/w3_neon_city_4s.jpg`, the engine works on this computer. The three example
worlds (`src/worlds/jungle.ts`, `general.ts`, `neon.ts`) are references for the level of detail, not templates to
reuse: every video gets its own world.

## 1. Script and voice

- Agree the topic and write the narrator text with the user. Clean text for the voice: only spoken words, numbers as
  words, no brackets or stage directions.
- The user records or generates the voice (any TTS or their own mic) and gives you a WAV or MP3 with no music.
- Get word timings: Whisper / AssemblyAI / ElevenLabs alignment → `voice/words.json`
  (`[{"word","start","end"}]`).
- `python -X utf8 tools/visemes.py voice/voice.wav voice/words.json engine/public/voice/visemes.json`

## 2. Shot list

A table: time from–to, what the narrator says, location, what is on screen, camera move, sound event.
- A new thought from the narrator = a new event on screen (pose, object moves, light or shot change).
- No shot without camera motion longer than 2 s; picture starts 0.2–0.3 s before its word.
- 4–8 s per shot is typical. The same camera move at most twice in a row.

## 3. World bible and shopping list (per location)

Follow `references/set-dressing.md` sections 1–2: place and era, time and weather, mood and light, **what happened
here a minute ago**, the hero props; then 25–40 search words by layer (sky and silhouettes, big structures,
midground clusters, hero zone, foreground framing, ground, atmosphere, practical lights).

## 4. Hunt, choose, download

```
python -X utf8 tools/find_assets.py --words "<your 25-40 words>" --tex "<2-4 surfaces>" --out hunt/<location>
```
Open every `hunt/<location>/sheet_N.jpg`, look at every row, pick by eye (rules in set-dressing.md section 3), write
`hunt/<location>/picks.json` with a real `height_m` for every poly.pizza model, then
```
python -X utf8 tools/fetch_assets.py hunt/<location>/picks.json --to engine/public/assets
```
Show the user the sheet with your picks marked before building. Missing a key thing: synonyms, a wider word, or
build it from parts in code.

## 5. Build the world

Read `references/kit-api.md` first. Copy the structure of the closest example world into
`engine/src/worlds/<location>.ts` and register one entry per shot in `src/worlds/index.ts`
(`"harbor-s1": { ..., make: (a) => makeHarbor(a, 1), frames: 150 }`). A world file:
- exports `<NAME>_MODELS` / `<NAME>_TEX` (the keys from your picks) and `make<Name>(a, shot)`;
- builds everything once: sky (`makeSky`), three lights + practical point lights, fog, ground with a PBR texture
  (`WetGround` for wet or night scenes), structures (`buildFacade` for modular buildings), clusters of props with
  `placeReal(a, key, k)` and variation, foreground framing, fog cards (`makeFogCard`), beams (`makeBeam`),
  particles (`Particles`), the hero (`HeroRig`);
- in `update(t, camera)` moves only what moves: the camera for this shot, the hero pose and mouth, particles,
  flickering lights. Everything is a pure function of `t` (no `Math.random()` without `hash`, no clocks), so a
  re-render gives the same picture.
- one world file serves all shots in that location: `make<Name>(a, shot)` picks the camera path and hero action
  for each shot. Models whose ground is not their lowest point (ship hulls, piers): `tools/kit_info.py` gives the
  offsets.

**The hero.** `kit/heroWorlds.ts` draws the hero on a canvas: bean head, ink outline, goggles, scarf, three
outfits. Add an outfit for this story (hat, clothes, a held prop): the list of places to change is in
`kit-api.md`, "A new outfit". Keep the face, the outline width and the proportions. Mouth from the voice:
`const { vis } = visemeAt(shotStart + t)` → `drawWorldHero(p, { ..., vis })`. Blink with `blinkAt(t)`.

## 6. Test frames against the benchmark

```
npx remotion render src/index.ts <location>-s1-stills out/test --sequence --image-format=jpeg --props="{\"times\":[0.5,3,6]}"
# PowerShell eats the \" quotes: there write --props='{"times":[0.5,3,6]}' or put the JSON in a file and pass --props=times.json
python -X utf8 ../tools/sbs_sheet.py out/review.jpg --ours out/test/element-0.jpeg out/test/element-1.jpeg out/test/element-2.jpeg
```
Go through the checklist in set-dressing.md section 7. Any "no" → keep dressing, light or move the camera, render
again. Only show the user frames that hold up next to the benchmark row. Full renders only after their "ok".

## 7. Render the shots

```
npx remotion render src/index.ts <location>-s1 out/shot01.mp4 --codec=h264 --crf=17 --muted
```
One file per shot, silent. Long videos: render shot by shot, never all at once, and keep going from where it
stopped if the machine sleeps.

## 8. Sound and the final file

Write `edit.json` (shots in order, voice, a few effects at real events, optional quiet ambience) and run
`python -X utf8 tools/assemble.py edit.json final.mp4`. No background music unless the user sends a track. Effects only on
real events, quiet under the voice: freesound.org (filter "Creative Commons 0") and kenney.nl audio packs.

Check before handing over: 1920×1080, 25 fps, length = voice + about 1 s; the mouth moves only on words; nothing
floats or passes through anything; something moves in every 2-second stretch; the hero's face is never covered.

## 9. Revisions

Ask for "second + object + action" ("at 0:12 the lantern swings and lights his face"). Change only what was named,
re-render only that shot, re-run assemble.

## Files

- `references/set-dressing.md` – how to build a rich world for any story (read before step 3, every time)
- `references/style.md` – the look: outlines, light, colour, camera numbers
- `references/kit-api.md` – placing models, sky, ground, particles, the hero, outfits, camera
- `tools/find_assets.py`, `tools/fetch_assets.py` – free CC0 models and textures by words
- `tools/kit_info.py` – part names and sizes inside a model (for placeSub, buildFacade, offsets)
- `tools/visemes.py`, `tools/sbs_sheet.py`, `tools/assemble.py`
- `engine/` – Remotion + Three.js project: `src/kit/` the style, `src/worlds/` the locations
- `examples/*.picks.json` – the asset picks of the three example worlds
- `benchmark/` – frames of the three example worlds: the quality bar
