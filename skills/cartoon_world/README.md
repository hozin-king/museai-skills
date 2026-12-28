# Cartoon World: 16:9 cartoons with a 2D hero in a detailed 3D world

This pack makes horizontal YouTube cartoons in the style from the video: a flat hand-drawn hero inside a full 3D
world with ink outlines, soft depth of field and film-like light. It doesn't hand you ready scenes. It teaches your AI
agent how to build a new world for every story you tell. The agent finds free 3D models that fit the topic,
downloads them, dresses every shot in layers, lights it, adds rain, dust or smoke, draws the hero's costume and
renders the finished MP4.

Everything here is free: CC0 models from Poly Haven and poly.pizza (fine for monetized videos), open-source code,
no Blender, no video generators.

## What you need

- An AI agent that can run commands on your computer: **Antigravity** (Gemini) or **Claude Code**.
- **Node.js 18+**, **Python 3.9+**, **ffmpeg**, Chrome or Edge. If you don't have them, ask the agent to install
  them first.
- About 2 GB of free disk space.

## How to start

1. Unzip the pack into an empty folder and open that folder in Antigravity or Claude Code.
2. Write: **"Read SKILL.md and set up the engine."** The agent installs everything and renders one test frame.
3. Then describe your video: **"Make a cartoon about <your topic>. The hero is <who>, wearing <what>. Here is my
   voiceover: <file>."**
4. The agent shows you its plan and the models it picked, then 3 test frames next to the reference frames. Say
   what to change, and only after your "ok" does it render the full video.

## Inside

- `SKILL.md` – the step-by-step pipeline for the agent
- `references/set-dressing.md` – how to make a world rich instead of empty (the most important file)
- `references/style.md`, `references/kit-api.md` – the look and the engine
- `tools/` – search and download free 3D models, lip-sync from your voice, the final edit with sound
- `engine/` – the render engine, with five example worlds: jungle, proving ground, rainy neon street, pirate
  harbor, Roman market. The harbor and the market were built from scratch by an AI agent using only this pack.
- `benchmark/` – reference frames, the quality bar for every new world
