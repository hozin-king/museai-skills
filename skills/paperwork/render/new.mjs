#!/usr/bin/env node
// Scaffold a new explainer project: node new.mjs <targetDir> ["Title"]
// Copies the engine in so the folder is self-contained (open, share or deploy as-is).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const dir = path.resolve(process.argv[2] || 'explainer');
const title = process.argv[3] || 'How does it work?';
fs.mkdirSync(path.join(dir, 'engine'), { recursive: true });
for (const f of ['engine.js', 'three.module.js', 'three.core.js']) fs.copyFileSync(path.join(here, '..', 'engine', f), path.join(dir, 'engine', f));
if (!fs.existsSync(path.join(dir, 'index.html'))) fs.writeFileSync(path.join(dir, 'index.html'),
`<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${title.replace(/</g, '&lt;')}</title></head>
<body><script type="module" src="scene.js"></script></body></html>
`);
if (!fs.existsSync(path.join(dir, 'scene.js'))) fs.copyFileSync(path.join(here, '..', 'examples', 'four-stroke', 'scene.js'), path.join(dir, 'scene.js'));
console.log('scaffolded', dir);
