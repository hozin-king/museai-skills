# Outfits, props, creatures, places and sound

Paths are inside the engine folder.

## Already there
| Kind | Names |
|---|---|
| Characters | run `python make_video.py cast`; pictures in `assets/cast_lineup.jpg`. Light-skinned ones suit `_tint_head` best |
| Outfits (`a.worn = "..."`) | `knight`, `sailor`, `space_pilot`, `alien`, `warlord` |
| Hand props | `sword`, `cookie_big`, `laser_blue`, `laser_red`, `racket` |
| Standing props | `sail_boat`, `starfighter`, `power_crystal`, `crystal_pedestal`, `water_spout`, `shark_fin` |
| Creature | the dragon, acted by the `Dragon` class in `bounce/scenes/knight_dragon.py` |
| Places (`set_name=`) | `castle` (night), `ocean` (day), `alien_planet` (twilight), `park`, and the rest of `bounce/render/setlib/` |

## A new outfit
In `bounce/render/armor.py`, write `def name(rig, scene)` and add it to `KITS`. Start with `_strip_head(rig)` (removes hair
and hats) and `_clothes(rig, shirt, pants, sleeve=, shoes=, bulk=)`, then add boxes with
`_box(rig, part, low_corner, high_corner, colour)`. Parts are `Head`, `Torso`, `Left Arm`, `Right Arm`, `Left Leg`, `Right Leg`;
`_bb(part)` gives their corners. The face is on the +y side of the head: **leave it open**, or there is no acting.
Give the hero a colour nobody else wears.

## A new prop
In `bounce/render/proplib.py`, write a function that takes `k` and uses `k.box`, `k.cyl`, `k.sphere` and `k.torus` (`emit=` makes
it glow). Add its name to the `BUILDERS` list, and its size to `bounce/core/propinfo.py`; for a hand prop copy the `sword` line.
Place it with `S.props.append(dict(kind="lib", prop="name", pos=(x, y, z), yaw=0.0))`. To make it move, add
`path=[(t, x, y, yaw, z, pitch), ...]`, one entry per frame.

## A new creature
Copy `bounce/render/dragon.py`: each moving part hangs from a named pivot, so the scene can turn it. Register the style
next to `"dragon"` in `bounce/render/creatures.py`. In the scene, copy the `Dragon` class: you set targets (`to(t, dur, jaw=-40)`)
and springs make the neck, jaw, wings and tail follow with weight. Give it big eyes with pupils, lids and brows; the second
half of the story depends on them.

## A new place
Add `bounce/render/setlib/<name>.py` with `build(rng, lk)` and a `<name>.json` like `castle.json`. Keep the middle clear:
x from -16 to 16, y from -4 to 6. Put detail in three layers: small things near the stage, the main building behind it, and
something huge on the horizon. One light colour for the place and one strong accent colour.

## Sound
The scene lists its sounds in `SFX` with `sfx(time, name, gain)`, and the render tool mixes them.
- A file `assets/sfx/<name>.wav` is used when there is one.
- Otherwise `bounce/tools/kd_sound.py` makes it from scratch: roar, fire, gasp, gulp, yell, grr, bonk, whimper, wail, sob, sniff,
  chomp, crunch, twinkle, snore, sneeze, laugh, laugh_low, rumble, splash, ting and more. Add your own in `make()`.
- An unknown name is skipped with the message "no sound for ...": fix every one.
- `MUSIC = "jig"` is a cheerful tune, `MUSIC = "space"` a slow one. Without it, the music follows the knight and dragon's
  own story cues, so set it in every new scene.
- The recordings in `assets/sfx` are fine in videos, but do not resell the sound files themselves
  (see `assets/sfx/LICENSES.md`).
