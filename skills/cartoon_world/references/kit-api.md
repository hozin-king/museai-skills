# Engine API: what you need to write a world

All of this lives in `engine/src/kit/`. Read one example world end to end (`src/worlds/neon.ts` is the shortest)
before writing your own. `src/worlds/harbor.ts` is the example of a world built from scratch by an agent
following this pack (water, storm sky, a new outfit, a pier built from kit parts).

## A world file

```ts
export const HARBOR_MODELS = ["ship", "barrel", "crate", ...];   // keys from your picks.json
export const HARBOR_TEX = ["planks", "sand"];                     // texture keys (all maps) or "planksDiff" (one map)
export function makeHarbor(a: WAssets, shot = 1): World {
  const root = new THREE.Group();
  // build everything once here: sky, lights, ground, structures, props, fog cards, beams, particles, hero rig
  return {
    root, fog: new THREE.Fog("#c9b39a", 14, 140), exposure: 1.05,
    bloom: { intensity: 0.6, threshold: 0.86, radius: 0.62 },
    update(t, cam, renderer) {
      // per frame: hero colour grade (CHAR, RIM), camera for this shot, hero pose, moving things
      return { focus: HERO_HEAD_POINT, cInf: 10 };   // focus = point kept sharp; cInf = blur at infinity, px
    },
  };
}
```
Register in `src/worlds/index.ts`, one entry per shot (the examples `jungle`, `neon`, `harbor` are single-shot and
pass `make` directly; `rome-s1` shows the per-shot form):
```ts
"harbor-s1": { models: HARBOR_MODELS, tex: HARBOR_TEX, make: (a: WAssets) => makeHarbor(a, 1), frames: 150 },
"harbor-s2": { models: HARBOR_MODELS, tex: HARBOR_TEX, make: (a: WAssets) => makeHarbor(a, 2), frames: 110 },
```
That gives the compositions `harbor-s1`, `harbor-s1-stills`, `harbor-s2`, ... In `update`, `t` is the time inside
this shot (0 at its first frame). For lip-sync add the shot's start in the voice: `visemeAt(SHOT_START + t)`.
Everything must be a pure function of `t`: random numbers only through `hash(i, seed)`.

## Placing models

- `placeReal(a, key, k = 1, opts)` – the model at its real height from the manifest, times `k` (use 0.88–1.12 for
  variety). Returns a Group: set `.position`, `.rotation.y`, then `root.add(...)`.
- `place(a, key, heightMeters, opts)` – the same with an explicit height. `heightMeters = 0` keeps the model's
  native scale (Poly Haven ships and modular kits are already in meters; use 0 for them).
- Both scale by the bounding box, **centre the model on X/Z and put the lowest point at y = 0**. Models whose real
  ground is not their lowest point need an offset: a ship's hull hangs ~2 m below the waterline, a pier's posts go
  below the deck. Find the numbers with `python tools/kit_info.py <file>` (min/max Y per part) and lower the group.
- `opts`: `tint` (multiply colour), `boost` (default 1.15, brightens muddy scans), `rough` / `metal` overrides,
  `keepPbr` (keep original roughness/metalness), `cast` (shadows, default true), `cut` (alpha-test foliage,
  default true).
- `placeSub(a, key, prefixOrPrefixes, h, opts)` – only the top-level parts of a kit whose names start with the
  prefix (rock sets, plant sets). Each call centres that part on its own, so parts that must line up (pier sections,
  wall pieces) should be cloned together instead, or offset with the numbers from `kit_info.py`.
- `buildFacade(kitModel, spec)` – a building from Poly Haven modular facade kits: `floors[f][c]` = wall piece names
  per floor and column, `inserts` maps a wall piece to its window/door, `trims` the base/dado/cornice/crown pieces,
  `glass(c, f)` the window material (lit or dark). Piece names: `kit_info.py <file> --filter wall_`.
  See the facade code in `worlds/neon.ts`.

## Things no free model has (`kit/shapes.ts`)

Old eras, fantasy, local details: CC0 libraries have no amphora, no Roman house, no toga, no specific shop sign.
Build them; `worlds/rome.ts` is a whole street made this way (houses with shops, balconies, washing lines, tiled
roofs, awnings, amphora racks, garlands, a temple).
- `lathe(profile, mat, { handles })` + `PROFILES.amphora / pot / vase / column / bottle` – any turned object.
- `awning(w, d, sag, mat)` – sagging cloth between two bars, stripes from a canvas texture (`glyphTex`).
- `uvTile(geometry, w, h, tileMeters)` – **textures share one `repeat` per texture key**, so walls of different
  sizes need their UVs scaled: build each wall's geometry, `uvTile` it, then use the shared texture.
- `scatter(geo, mat, count, at)` – straw, pebbles, leaves, grain, litter as one instanced mesh, already NOINK.
  Small scatter must never get ink outlines: any small thing you add yourself → `mesh.layers.set(NOINK)`.
- Walls and houses: a box with a plaster/stone texture via `uvTile`, dark recesses for doors and windows (an inset
  box with a dark material, a warm point light inside a shop), a roof of tilted planes with a tile texture, timber
  beams as thin boxes. `buildFacade` is only for Poly Haven's modern modular kits.

## Sky, ground, water, atmosphere

- `makeSky({ bot, mid, top, sun?, sunDir?, sunSize?, sunK? })` – gradient dome with an optional soft sun glow.
- Clouds: `cloudHD` from `paint.ts` draws cartoon cumulus for fair weather only. For storm, overcast, sunset or
  any dramatic sky use `makeStormSky({ top, mid, bot, sun, sunDir, cover, gap, dark, lit, rays, drift })`: a shader
  dome with soft cloud layers, a lit break toward a low sun and rays; call `sky.update(t)` in the world's update.
  Options and an example are in the comment above the function in `worldsKit.ts`.
- `WetGround([w, d], diff, nor, res)` – wet asphalt / wet floor with puddles reflecting lights. Uniforms:
  `uPuddle` (amount, 0–1), `uPuddleScale`, `uDark`, `uRain`, `uReflK`. A negative `uPuddle` turns the whole floor
  into a mirror; that is not water.
- Water (sea, harbor, lake, river): `makeWater({ size, shallow, deep, sun, sunDir, rippleScale, rippleSpeed,
  reflect, glint, foamAt })` – coloured body getting deeper with distance, animated ripples, sun glints, a soft sky
  tint and a faint reflection, foam rings at `foamAt` points (posts, rocks, hulls). Call `sea.update(t)` each frame.
  Example: `worlds/harbor.ts`. Keep `reflect` low, a mirror reads as a second sky.
- `makeFogCard(w, h, color, opacity, seed)` – a soft transparent plane; put 3–4 between depth layers.
- `makeBeam(from, to, r0, r1, color, intensity)` / `aimBeam` – a visible light shaft.
- `new Particles({ count, box: [min, max], vel: [x, y, z], size, color, opacity, mode, ... })` – dust, pollen,
  rain, snow, embers, smoke. `mode`: `dot` (soft round), `speck` (hard dot), `streak` (rain, uses `streak`
  length), `ring` (splash rings on the ground). `jit` random velocity, `wobble` side sway, `sizeJit` size
  variety, `flicker` twinkle, `additive` glow, `near` (m) hides particles closer than this to the camera,
  `yFade` fades them with height, `grow` makes them swell over their life (smoke). Counts in the examples:
  300–9000. Daylight dust: size 0.011, opacity 0.45, near 1.5 (the night values 0.02 / 0.7 read as snow by
  day). Smoke: `dot` + `grow`, low opacity; a large `speck` turns into a white sheet.
- `glyphTex(key, w, h, draw)` – a canvas texture for signs, posters, flags (shapes and icons, never generated text).
- `makeHalo(color, size, k)` returns a `THREE.Mesh` (a plane tagged `userData.halo`), not a Sprite: add it at the lamp.
  `faceHalos(root, cam)` walks the whole `root` and turns every halo to the camera; call it once per frame in `update`.

## The hero

- `const hero = new HeroRig(root, blobSize, blobStrength)` once; each frame:
  `hero.update(position, cam, cacheKey, (p) => drawWorldHero(p, opts))`.
- **The cache key must contain every value that changes the drawing** (time step, look, arm, expression, blink,
  mouth). If it doesn't change, the old picture is reused and the hero freezes. Quantise time (`Math.round(t * 12.5)
  / 12.5`) so the drawing updates 12.5 times a second like hand animation.
- The hero is a flat card about 2.1 m tall including the hat, always turned to the camera. Feet at `position`.
  He cannot face into the scene: "looks at the ship" is `look` from −1 (screen left) to 1 (screen right), so frame
  the shot with the ship on the side he looks to. The gesture arm follows the look side.
- `drawWorldHero` options: `outfit`, `t`, `walk` (0 stand … 1 walk cycle), `look`, `blink` (`blinkAt(t, seed)`),
  `expr` (grin, smile, smug, stern, wow, focus), `vis` (mouth from `visemeAt`), `arm` and `tap` (the outfit's
  gesture: jungle raises the machete, general the pointer, noir tilts the umbrella), `light` (canvas angle the key
  light comes from), `scarfDir`.
- **A new outfit**: add its name to the `WorldOutfit` type, then search `heroWorlds.ts` for `outfit ===` and
  `outfit !==` (about 25 places; `pirate` and `roman` are worked examples). In practice 7 groups matter: leg colour,
  footwear, arms and the held prop, the coat hem / skirt, the torso shape and its details, the headwear, the eye
  height. Several `else` branches fall through to the noir look (umbrella, aviator cap, trench): give your outfit
  its own branch there. Helpers inside the function: `drawArm(points, colour, width)` draws a plain stroke with **no ink outline**: fine
  for thin bare arms (pass `SKIN`), but thick sleeves look flat next to the outlined body, so draw them with
  `p.band(curve(points), fill, width, outlineWidth, "round")`. `drawWorldHero` sets `p.rot` for the torso sway
  and clears it at the end: if your prop code changes `p.rot`, save it first and restore it, or the head loses
  the sway. `noir` also moves `torsoBot` / `chin` and adds a front scarf tail; check those lines for your outfit; `ellPts(cx, cy, rx, ry, rot)` takes rotation in **radians**, while
  `p.ell(cx, cy, rx, ry, fill, outline, a0, a1, rot)` takes the arc and rotation in **degrees**; `goggles(y, scale)` draws the signature goggles, call it inside your
  headwear branch. There is no ready open-palm gesture: draw the hand as a small blob at the arm's end.
- Colour grade of the card, set at the top of `update` every frame: `CHAR.uCharTint` (overall tint),
  `CHAR.uCharShade` (shadow side brightness), `CHAR.uGrad` / `uBodyGrad` (top-to-bottom shading), `CHAR.uSideTint`;
  `RIM.uRimL` / `uRimR` (coloured light on the left / right edge of the body, RGB 0–1), `RIM.uRimW` (rim
  strength), `RIM.uTopTint` / `uBotTint` (tint at head / feet). Match them to the scene light: warm key → warm top
  tint, the sky colour in the rim on the side the sky is.

## Camera

`update` sets `cam.position`, `cam.lookAt(point)`, `cam.fov` (+ `updateProjectionMatrix()`), roll with
`cam.rotateZ`. Use `smooth` / `smoother` for moves; `camtools.ts` has `snapEase`, `follow` (ride a moving object),
`flight` (one long move through many points) and `flightReport` (checks the path stays above the ground).

## Paths and speed

Run every `npx remotion ...` command from `engine/`; the tools are then `../tools/...` and outputs land in
`engine/out/`.

Three stills take 25–40 s. Remotion copies `public/` on every render, so delete assets you dropped.
