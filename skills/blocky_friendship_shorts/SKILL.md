---
name: blocky-friendship-shorts
description: Make a 15-30 second silent-comedy short with blocky 3D characters, where two enemies (a knight and a dragon, a guard and a monster, a pilot and an alien) clash and end up friends. No narration and no captions; the story is told with faces, big movement, moving cameras, sound effects and music. Use when the user asks for a video "like the knight and the dragon", a blocky or Roblox-style funny short, an enemies-become-friends animation, or a new episode, character, creature or place for this series.
---

# Blocky friendship shorts

One small hero, one big problem, one silly kindness that fixes it. Everything is rendered on the user's own
computer with Blender and Python, so it costs nothing per video.

**House rules**
1. **No captions, subtitles or on-screen words.** Never call `S.caption` in a new scene. The render tool also
   leaves out captions written in older scenes.
2. **No narration.** If a beat needs a word to make sense, restage it until the picture says it.
3. **Original characters only.** No characters, names, logos or music from films, games or other channels.
   Public posts carry "Not affiliated with Roblox" in the description.
4. **Look before you claim.** Say a shot works only after opening a picture of it. You cannot hear the sound:
   say so and ask the user to listen.

## What you need
The Town Story Engine in a folder called `town-engine` (it contains `bounce/run.py`) with the `engine-addon` installed, Blender,
Python and FFmpeg. If something is missing, run
`python setup_check.py` in that folder; ask before installing anything. Commands below run from that folder.

`<skill>` is the folder this file is in. Start with:
```
python3 ~/workspace/custom-skills/blocky_friendship_shorts/scripts/render.py check
```


> **Local setup in this workspace (installed 2026-12-26):** Town Story Engine is at
> `~/workspace/tools/town-story-engine/` (CocajolaOffical/town-story-engine, commit `709befb`, engine-addon
> already installed) and Blender 5.3.1 portable is at `~/workspace/tools/blender-5.3.1-linux-x64/blender`
> (pointed to by the engine's `settings.json`). Before rendering, `source ~/workspace/tools/blender-env.sh`
> (software Mesa/EGL libs in `~/workspace/tools/mesa-libs/`, needed because this VM has no GPU/libEGL) and
> use Python `~/workspace/tools/blocky-venv/bin/python` (numpy<2, scipy, soundfile, opencv, Pillow).
> Software EEVEE is slow here (~8 s/frame at 360x640, ~47 min for 326 frames at 270x480/12fps), so proof
> renders should use low resolution/fps and final 1080x1920 renders need Kings' approval for the long run.
> Render outputs go under `~/workspace/blocky-shorts/`.

## Steps

### 1. Pitch
Offer three one-line ideas unless the user already has one: who the hero is, who the problem is, the misunderstanding,
and the gift that fixes it. Read `references/story.md` for the beat plan. Let the user pick.

### 2. Build only what is missing
Check the cast, outfits, props, creatures and places in `references/assets.md` first. Make new ones the way that file
shows, then render one still of each from the front before animating.

### 3. Stage it
Copy `scripts/scene_template.py` to `bounce/scenes/<name>.py` and write the beats in order. Read
`references/staging.md` first: it has the direction rules, the camera helper and the mistakes that cost the most time.
The finished example is `bounce/scenes/knight_dragon.py`.

### 4. Preview, look, fix
```
python3 ~/workspace/custom-skills/blocky_friendship_shorts/scripts/render.py preview <name>
```
This takes about two minutes and writes `bounce/out/<name>_preview/overview_NN.jpg`, three frames per second. Open
every overview page and go through the checklist at the end of `references/staging.md`. Fix and repeat; two or three
rounds is normal.

### 5. Final
```
python3 ~/workspace/custom-skills/blocky_friendship_shorts/scripts/render.py final <name>
```
1080x1920 at 24 frames per second, with sound, saved as `<name>.mp4` in the engine folder. Add `--wide` for 1920x1080
(use it for the preview too, and frame the shots for it). Expect roughly two seconds per frame, so about 20 minutes
for 27 seconds: run it in the background. If it stops, run the same command again and it carries on where it was.
The temporary frames are deleted once the video has been checked.

### 6. Hand over
Open the final overview picture, send the video, and tell the user: the length, anything that looks imperfect, and that
the sound has not been checked by ear.

## Files
| File | What it is |
|---|---|
| `references/story.md` | the beat plan, the knight and dragon broken down, ideas for episodes |
| `references/staging.md` | directions, cameras, acting, faces, checklist |
| `references/assets.md` | outfits, props, creatures, places, sound |
| `scripts/scene_template.py` | a small working scene to copy |
| `scripts/render.py` | check, preview and final render |
