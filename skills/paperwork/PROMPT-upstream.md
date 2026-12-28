# Prompts

Copy one of these into Claude Code after installing the skill. Swap the machine for anything you want explained.

## The short way

```
/paperwork how a mechanical watch works
```

## The full brief

```
Make a detailed 3D explainer of how a [MACHINE] works, using the paperwork skill.

- Length: about 70 seconds.
- Look: paper theme, red accent.
- Detail: down to the smallest part. Plan the full parts tree first (fasteners, springs,
  bearings, seals, gears with real tooth counts) and aim for 200+ meshes.
- Motion: drive every moving part from one master variable, using the real ratios.
- Story: intro, the outside, a cutaway of the inside, what drives it, one step per stage
  of its cycle, an exploded view, a one-line outro.
- Sound: make it sound like it works, with every sound timed from the motion.
- Check a still from every step before rendering, and fix anything cropped, overlapping
  or pointing at nothing.
- Then render the MP4 and tell me where it is.
```

## Good subjects

- A bicycle gear hub, a disc brake, a door lock and key
- A jet engine, a steam locomotive, a wind turbine
- A camera shutter, a mechanical keyboard switch, a sewing machine
- A heart, a lung, a knee joint
- A house generator, an air conditioner, a refrigerator

## Tweaks after the first render

```
Slow down the [STEP] step and add a callout for the [PART].
```

```
Make it shorter, about 40 seconds, and keep only the cycle steps.
```

```
Use the blueprint theme and a blue accent.
```

```
Rebuild only the sound and make the [EVENT] louder.
```

## How this was built

- **Built with:** Claude Code (Claude Opus 5.5), December 2026.
- **Started from:** a request for "something like" an X post showing a 3D engine explainer. Rather than install that author's skill, the engine, renderer and skill were written from scratch.
- **Then, in order:** a four-stroke engine as the first example; a push for detail "down to the smallest detail" (detail helpers, a cutaway tool, a parts checklist, mesh-count targets); a soundtrack locked to the crank angle; an optional reference-photo panel (off by default after real photos of a similar-but-different engine confused the anatomy); a mechanical watch as the second example, which uncovered and fixed a see-through-parts bug in the engine.
- **Tested:** both examples render to 1080p30 MP4 with sound. Sound sync was checked by finding each bang and tick in the audio and pulling the video frame at that exact moment (spark frame for the engine; 5.06 ticks a second measured for the watch, design 5).
