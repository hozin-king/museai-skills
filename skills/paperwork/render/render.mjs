#!/usr/bin/env node
// Render a Paperwork project to MP4 (or a still PNG) frame by frame.
// usage: node render.mjs <projectDir> [--out file.mp4] [--fps 30] [--from 0] [--to <dur>]
//        [--size 1920x1080] [--audio music.mp3] [--still <t> [--out frame.png]] [--stills 0,5,10]
//        [--no-audio] skip the scene's soundtrack · [--audio-only] rebuild the soundtrack and mux it into the existing MP4
//        [--cpu]  software WebGL (slower, ~3x) if the GPU path renders black or crashes
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { spawn, spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
import puppeteer from 'puppeteer-core';   // resolved from the skill's own node_modules

const args = process.argv.slice(2);
const dir = path.resolve(args[0] && !args[0].startsWith('--') ? args[0] : '.');
const opt = (k, d) => { const i = args.indexOf('--' + k); return i >= 0 ? args[i + 1] : d; };
const fps = +opt('fps', 30), size = opt('size', '1920x1080');
const still = opt('still'), stills = opt('stills');
const name = path.basename(dir);

// --- tiny static server (ES modules need http, not file://)
const types = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json', '.svg': 'image/svg+xml' };
const server = http.createServer((req, res) => {
  const p = path.join(dir, decodeURIComponent(req.url.split('?')[0]).replace(/^\/+/, '') || 'index.html');
  if (!p.startsWith(dir) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'content-type': types[path.extname(p)] || 'application/octet-stream' }); fs.createReadStream(p).pipe(res);
});
await new Promise(r => server.listen(0, '127.0.0.1', r));
const [sw, sh] = size.split('x').map(Number);
const url = `http://127.0.0.1:${server.address().port}/index.html?render&w=${sw}&h=${sh}`;

// Dosis/VM: /opt/meta-chromium refuses generic launch (WebGL domain policy),
// so prefer a downloaded chrome-headless-shell under ~/workspace/tools/paperwork-browsers.
const findHeadlessShell = () => {
  const root = path.join(process.env.HOME || '', 'workspace/tools/paperwork-browsers');
  const walk = (d, depth) => {
    if (depth > 5) return null;
    let entries; try { entries = fs.readdirSync(d, { withFileTypes: true }); } catch { return null; }
    for (const e of entries) {
      const f = path.join(d, e.name);
      if (e.isFile() && e.name === 'chrome-headless-shell') return f;
      if (e.isDirectory()) { const r = walk(f, depth + 1); if (r) return r; }
    }
    return null;
  };
  return walk(root, 0);
};
const chromes = [process.env.CHROME_PATH, findHeadlessShell(), 'C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].filter(Boolean);
const executablePath = chromes.find(p => fs.existsSync(p));
if (!executablePath) { console.error('Chrome not found; set CHROME_PATH'); process.exit(1); }

const browser = await puppeteer.launch({ executablePath, headless: true, args: [...(args.includes('--cpu') ? ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] : ['--enable-gpu', '--ignore-gpu-blocklist']), '--hide-scrollbars', '--force-device-scale-factor=1', '--no-sandbox', '--disable-dev-shm-usage'] });
const page = await browser.newPage();
const errors = [];
page.on('pageerror', e => errors.push(e.message));
page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
const [vw, vh] = size.split('x').map(Number);
await page.setViewport({ width: vw, height: vh, deviceScaleFactor: 1 });
await page.goto(url, { waitUntil: 'load' });
try { await page.waitForFunction('window.__explainerReady === true', { timeout: 20000 }); }
catch { console.error('Scene did not start. Page errors:\n' + errors.join('\n')); await browser.close(); server.close(); process.exit(1); }
if (errors.length) console.warn('page warnings:\n' + errors.join('\n'));
const dur = await page.evaluate('window.__explainer.duration');
console.log(await page.evaluate('`scene: ${window.__explainer.meshes} meshes in ${window.__explainer.parts} named parts, ${window.__explainer.steps.length} steps, ${window.__explainer.duration} s`'));
const shot = async (t, type = 'jpeg') => { await page.evaluate(t => window.__explainer.renderAt(t), t); return page.screenshot({ type, quality: type === 'jpeg' ? 92 : undefined, optimizeForSpeed: true }); };

if (still != null || stills) {
  const ts = stills ? stills.split(',').map(Number) : [+still];
  for (const t of ts) {
    const out = path.resolve(stills ? path.join(dir, 'stills', `t${String(t).replace('.', '_')}.png`) : opt('out', path.join(dir, `${name}-t${t}.png`)));
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, await shot(t, 'png')); console.log('still', t, '→', out);
  }
} else {
  const from = +opt('from', 0), to = +opt('to', dur), out = path.resolve(opt('out', path.join(dir, `${name}.mp4`)));
  // soundtrack: --audio file wins; else the scene's own ex.audio() soundtrack (unless --no-audio)
  let audio = opt('audio');
  const hasAudio = await page.evaluate('window.__explainer.hasAudio');
  if (!audio && hasAudio && !args.includes('--no-audio')) {
    const t0 = Date.now(), len = await page.evaluate('window.__explainer.audioWav()'), CH = 4 << 20, parts = [];
    for (let i = 0; i < len; i += CH) parts.push(Buffer.from(await page.evaluate((i, c) => window.__explainer.wavChunk(i, c), i, CH), 'base64'));
    audio = path.join(dir, `${name}.wav`); fs.writeFileSync(audio, Buffer.concat(parts));
    console.log(`soundtrack → ${audio} (${((Date.now() - t0) / 1000).toFixed(1)}s)`);
  }
  if (args.includes('--audio-only')) {          // re-score an existing video without re-rendering frames
    if (!audio) { console.error('scene has no ex.audio() soundtrack and no --audio given'); process.exit(1); }
    const tmp = out.replace(/\.mp4$/, '.tmp.mp4');
    const r = spawnSync('ffmpeg', ['-y', '-v', 'error', '-i', out, '-i', path.resolve(audio), '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-af', 'apad', '-shortest', '-movflags', '+faststart', tmp], { stdio: 'inherit' });
    if (r.status === 0) { fs.renameSync(tmp, out); console.log(`audio muxed → ${out}`); }
    await browser.close(); server.close(); process.exit(r.status);
  }
  const n = Math.round((to - from) * fps), [w, h] = size.split('x').map(Number);
  const ff = ['-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-'];
  if (audio) ff.push('-ss', String(from), '-i', path.resolve(audio));
  ff.push('-vf', `scale=${w}:${h}:flags=lanczos`, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart');
  if (audio) ff.push('-c:a', 'aac', '-b:a', '192k', '-af', 'apad', '-shortest');
  ff.push(out);
  const proc = spawn('ffmpeg', ff, { stdio: ['pipe', 'ignore', 'pipe'] });
  let ffErr = ''; proc.stderr.on('data', d => { ffErr = (ffErr + d).slice(-4000); });
  const t0 = Date.now();
  for (let i = 0; i < n; i++) {
    const buf = await shot(from + i / fps);
    if (!proc.stdin.write(buf)) await new Promise(r => proc.stdin.once('drain', r));
    if (i % fps === 0 || i === n - 1) process.stdout.write(`\rframe ${i + 1}/${n}  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  proc.stdin.end();
  const code = await new Promise(r => proc.on('close', r));
  console.log(code === 0 ? `\nvideo → ${out}` : `\nffmpeg failed:\n${ffErr}`);
}
await browser.close(); server.close();
