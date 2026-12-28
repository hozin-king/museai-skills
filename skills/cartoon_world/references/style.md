# The look: numbers that make it read as this style

The engine already does most of this. Change these values only on purpose.

## Frame and render

- 16:9, 1920×1080, 25 fps. Renders are deterministic: time = frame / 25, randomness through `hash(i, seed)` only.
- Every model and texture loads before the first frame (`delayRender` in `WorldScene.tsx`); an empty frame while
  loading is a fail.
- Final video: H.264, yuv420p, CRF 16–18; audio AAC 192k, 48 kHz stereo (`tools/assemble.py`).

## Post-processing (WorldScene.tsx, in this order)

1. Ink outlines on the world: near-black (`#030303`), about 3.4 px near and 2 px far, thinner on creases. From
   depth jumps and normal angles. Not on sky, clouds, smoke, particles or the hero (`NOINK`).
2. Depth of field (`LensBlur`): focus on the hero's head; far background softly blurred, foreground framing
   blurred more. Fixed sample pattern, no noise.
3. Bloom: intensity 0.55–1.05, threshold 0.62–0.92 (lower and stronger at night with neon), radius 0.62.
4. ACES Filmic tone mapping, exposure 1.0–1.12.
5. Vignette: offset 0.28, darkness 0.34. MSAA 4×.

## Light and mood

Three lights always (key, hemisphere fill, rim from behind the hero) plus practical lights. Change the mood with
light, fog and sky, not with a new world. Tested sets:

| Mood | Sky bottom / mid / top | Fog colour, near–far | Key | Fill (sky / ground, k) |
|---|---|---|---|---|
| clear day | `#cfe5fb` / `#5598eb` / `#1c58b8` | `#bcd7f2`, 32–175 | `#fff2d6`, 3.3 | `#d8ecff` / `#7a6658`, 1.25 |
| jungle shade | greens into haze | `#78a890`, 12–115 | `#ffe0a0`, 4.6 | `#d8f5c4` / `#4a4024`, 1.45 |
| golden hour, dust | warm orange into violet | `#d9a27a`, 18–120 | low warm sun | warm, 1.0 |
| sunset | `#ff9b45` / `#d95b59` / `#2b295e` | `#f29663` | `#ff9a40`, 4.1, low | 0.98 |
| rainy night, neon | `#3a2552` / `#171230` / `#06070f` | `#1d1734`, 9–78 | moon `#8aa0ff`, 0.7 | `#4a5aa8` / `#1c1424`, 0.75 |

Sun or moon placed relative to the camera's look-at point so shadows look good in every shot; shadow map 2048,
box ±20–26 m, bias −0.0005.

## The hero

- Drawn flat on a canvas, standing in the world as an upright card about 1.85 m tall, turned to the camera around
  the vertical axis only (`HeroRig`). Contact shadow under the feet always.
- Thick dark outline, bean head, goggles and a striped azure scarf as the signature; the outfit changes per story.
- Breathing bob, blink every 2–4 s (`blinkAt`), pose and expression change on important words, not on a timer.
- Mouth from the voice (`tools/visemes.py` → `visemeAt`): closed in pauses, wider on loud syllables.
- A 1 m circle around the face stays clear of foreground objects, rain and sparks.

## Camera

- Always moving a little: push-in, arc, crane, pull-back. No locked shot longer than 2 s.
- Height 1.6–2.4 m, distance to the hero 4.5–7 m, field of view 36–45°, roll within ±0.065 rad.
- Smooth curves only: `smooth`, `smoother` for long moves, ease-out (`snapEase` in `camtools.ts`) for about one
  move in five. Long continuous moves through several points: `flight()` with `flightReport()` to check the path
  never goes under the ground or through a wall.
- A big jump in position is a cut, not a move. A whip of 0.15 s with blur on either side of a cut is fine.
- Picture leads the word by 0.2–0.3 s.
