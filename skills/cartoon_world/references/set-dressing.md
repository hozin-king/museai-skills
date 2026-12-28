# Set dressing: build a rich 3D world for any story

The style is a flat 2D hero inside a detailed 3D world. The hero is simple on purpose, so the world has to carry the
frame. An empty floor, three boxes and a sky gradient is the most common failure, and it is what makes people say
"the template is bad". This file is the method for any topic: a pirate harbor, a Roman market, a hospital, Mars.

The quality bar is `benchmark/` (jungle, proving ground, rainy neon street). Put your test frame next to them
before every render. If yours looks emptier, flatter or cleaner, keep dressing.

---

## 1. World bible (before any search)

Write five lines for every location in the script:

1. **Place and era**: "fishing harbor, 1700s, Caribbean".
2. **Time and weather**: "late afternoon, low sun, light haze after rain".
3. **Mood in one word and its light**: "tense: warm key light, cold blue shadows".
4. **What happened here a minute ago** (this gives the story details): "a storm just passed: puddles on the planks,
   a torn sail, crates knocked over, gulls back on the posts".
5. **What the hero touches or points at** (the hero props): "a treasure map, an oil lantern".

## 2. Shopping list by layers

Every frame has six layers. Write the list layer by layer, 25–40 words in English for the whole location. Search
words are things, not moods: "rope coil", not "nautical vibe".

| Layer | What goes there | Typical count in our worlds |
|---|---|---|
| L1 sky and far silhouettes | sky colours, distant hills, skyline, far ships, mountains as dark shapes in fog | 1 sky + 3–8 silhouettes |
| L2 big structures | buildings (modular facades), cliffs, big trees, hangars, piers | 2–8 |
| L3 midground clusters | props in groups of 3–7: barrels + crates + rope, cars, carts, tents, stalls | 15–40 placed models |
| L4 hero zone | 1–3 props the hero uses or the voice talks about, the best-looking models you found | 1–3 |
| L5 foreground framing | big leaves, posts, a lamp, a crate edge, a fence cut by the frame edge, blurred by depth of field | 1–3 per shot, always at least 1 |
| L6 ground | a PBR texture with a normal map + scatter on top: leaves, litter, gravel, puddles, cables, planks | 1–2 textures + 30–300 small bits |
| Atmosphere | particles (dust, pollen, rain, snow, sparks, insects), fog cards between layers, light beams, steam | 2–6 particle systems (300–9000 each), 3–4 fog cards, 1–2 beams |
| Practical lights | every lamp, window, sign, fire or screen in the frame really emits light (a point light in its colour) | 2–6 |

Numbers from the benchmark: the jungle has 29 placed models, 900 pollen specks, 4 fog cards, a sun shaft; the proving
ground has 43 models, a factory facade, 1400 dust specks and two flood light beams; the neon street has 18 models plus
two facade blocks, 6 coloured lights, 2600 + 9000 rain drops, 1100 splash rings and steam.

## 3. Hunt for free models

```
python tools/find_assets.py --words "barrel, rope coil, fishing net, oil lantern, wooden dock, anchor, rowing boat,
  seagull, cannon, sail, wooden crate, fish basket" --tex "wet wooden planks, wet sand, mossy stones" --out hunt
```

Open every `hunt/sheet_N.jpg` (8 words per image) and choose by eye. Rules:

- **Poly Haven first** for everything near the camera and in the hero zone: real scans and hand-made models, PBR,
  real size known. poly.pizza (CC0 only, the tool drops CC-BY) for things Poly Haven doesn't have: vehicles, animals,
  ships, tanks, stylised plants, buildings.
- Search words are matched loosely: "wooden house" brings carved elephants, "sled" brings a sledgehammer, "crow" a
  crowbar. Use the plain noun ("chalet", "sledge", "raven"), always look at the sheet, and build in code whatever the
  libraries don't have.
- Poly Haven trees, saplings, barrels and rocks often come as a set of several objects in one file (the sheet shows
  W x H x D: a width far bigger than one object means a set). After fetching run `tools/kit_info.py` and place the
  parts with `placeSub`. fetch_assets prints each model's size and lists the HEAVY ones: a 900 MB tree pack slows
  every render, drop it if a lighter tree does the job.
- poly.pizza models face any direction. After placing, render one still and turn them (`rotation.y`) so the
  front of a stall, a cart or an animal faces the camera or the street.
- One world, one era. A modern plastic barrel in a pirate harbor is a fail.
- Low-poly models are fine in L1–L3 and for big plants: the ink outlines and toon shading pull the styles together.
  The hero-zone props should be the most detailed models in the shot.
- No good model for a word: try two synonyms ("skiff", "rowboat", "dinghy"), a wider word ("boat"), or build it from
  parts (a sail is a curved plane with a cloth texture, a sign is a canvas texture, a wall is a facade kit).
- Poly Haven has modular kits for whole streets: `modular_urban_apartments_facade`, `modular_factory_facade`,
  `modular_fire_escape`, `modular_pipes`, `modular_electric_cables`, `modular_chainlink_fence`. `buildFacade` in the
  engine assembles them into buildings with lit windows.
- Search results are fuzzy: "rope coil" can return a light bulb. Keep only what you actually see is right; for
  small things that don't exist as CC0 (a rope coil, a gull), build them in code from simple shapes with a texture
  (a torus stack, a flat card with a drawn bird): at their size in the frame that reads fine.
- Never letters or logos generated on signs. Signs are shapes and icons drawn on a canvas (see the neon world).

Each thumbnail on the sheet has a number like `3.2` (word 3, candidate 2). Write the picks in `hunt/picks.json`
(a draft with the first candidate of every word is already there: replace, delete, add by number or by id copied
from `candidates.json`, never retyped from the image) with a real height for every poly.pizza model, then:

```
python tools/fetch_assets.py hunt/picks.json --to engine/public/assets
```

It downloads, refuses anything that is not CC0, writes `manifest.json` (paths and heights for the engine) and
`credits.json` (for the video description).

Real heights to keep the scale honest (meters): hero 1.85 · door 2.1 · car 1.5 · truck 3.2 · lamp post 4.5–5 ·
one floor of a building 3.0 · palm 8–12 · crate 0.5–0.9 · barrel 0.9 · chair 0.9 · table 0.75 · cat 0.3 ·
dog 0.6 · horse 1.6 · rowboat 0.8 high, 4 long · market stall 2.4 · tent 2.2 · street sign 2.6.

## 4. Placement

- `placeReal(assets, key, k)` / `place(assets, key, height_m)` scale to the real height (details in `kit-api.md`), puts the bottom on the ground, turns on shadows and
  lifts muddy colours. Never place a model at its native scale.
- **Clusters, not rows.** Group 3–7 things that belong together (crates + barrel + rope + lantern) and vary each copy:
  scale ±12%, random yaw, a small lean (up to 4°), a slight tint. A straight row of identical copies reads as a game
  level, not a place.
- Sink ground objects 1–2 cm into the ground so they don't float, put a soft contact shadow under anything small.
- Leading lines: the street, the pier, the fence, the row of lamps run toward the hero.
- Keep a 1 m circle around the hero's face empty: no leaves, signs, rain or sparks in front of it.
- Something big must break the skyline or the frame edge in every shot (a tree, a mast, a building corner).
- Fill the frame only where the camera looks. Dress each shot along the camera path; don't spread detail over a
  whole map nobody sees.
- Wear and age: dirt tint near the ground, wet dark ground under puddles, rust on metal, moss on stone, litter at
  walls. Clean new surfaces look like a toy.

## 5. Light, fog and atmosphere

- Three lights always: key (sun or moon), fill (hemisphere, sky colour over ground colour), rim from behind the hero.
  Warm key with cold shadows, or the reverse for night.
- Every light source you see is a real light: a point light in its colour at the lamp, window, sign or fire.
- Fog colour = the colour of the far sky near the horizon. Near/far chosen so L1 is a soft silhouette and L3 is
  clear: jungle 12–115 m, proving ground 18–120 m, night street 9–78 m.
- Fog cards (big soft transparent planes) between layers add depth: 3–4 per location.
- Beams: in dusty, foggy or rainy air, aim one or two light shafts across the frame (sun through leaves, a
  searchlight, a street lamp in rain).
- Particles are what make a still frame feel alive: dust in sunlight, pollen, insects, rain + splash rings on the
  ground, snow, embers, steam. Each one is a pure function of time, so renders repeat exactly.
- Wet ground (`WetGround`) for rain, night and harbors: puddles reflect the lights. It is the cheapest big upgrade
  for any night scene.

## 6. Story details

Three small things per location that show what happened (from line 4 of the bible). The neon street: steam from a
manhole, a rat by the trash bags, a car driving away with red tail lights. The proving ground: a radio on a crate,
a covered car, tyre tracks. These are what viewers pause on, and they make each video look made for its topic.

## 7. Check before the full render

Render 3–5 test frames at 1920×1080 and put each next to the benchmark world frames (`tools/sbs_sheet.py`). Go
through the list; any "no" means keep dressing:

- Six layers visible? At least one foreground framing element cut by the edge?
- Is the hero zone the sharpest, best-lit and most detailed part of the frame?
- Count models in view: 12 or more in a wide shot, 6 or more in a close-up (including the out-of-focus foreground)?
- Is the far background soft in fog, the midground clear, the foreground blurred?
- Does at least one particle system move in the frame?
- Do the lights you see actually light the things around them?
- Are there three story details?
- Does anything float, pass through something, or sit at a wrong scale next to the 1.85 m hero?
- Would the frame still read as this exact topic with the hero removed?
