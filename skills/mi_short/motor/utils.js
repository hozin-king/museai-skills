// utils.js — utilidades gráficas deterministas para el short (Canvas 2D, 1080×1920)
const W = 1080, H = 1920, TAU = Math.PI * 2;
export const clamp = (v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);
export const lerp = (a, b, t) => a + (b - a) * t;
export const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const azar = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453123; return x - Math.floor(x); };
export function pop(t, t0, dur = 0.3) {
  const p = (t - t0) / dur;
  if (p <= 0) return 0.75;
  if (p >= 1) return 1;
  return p < 0.62 ? lerp(0.75, 1.06, ease(p / 0.62)) : lerp(1.06, 1, ease((p - 0.62) / 0.38));
}
function rgb(color) {
  if (Array.isArray(color)) return color;
  let h = String(color || '#000').trim().replace('#', '');
  if (h.length === 3) h = h[0] + h[0] + h[1] + h[1] + h[2] + h[2];
  const n = parseInt(h.slice(0, 6), 16);
  return Number.isFinite(n) ? [(n >> 16) & 255, (n >> 8) & 255, n & 255] : [0, 0, 0];
}
const rgba = (c, a) => { const [r, g, b] = rgb(c); return `rgba(${r},${g},${b},${a})`; };
let tileGrano = null;
function grano() {
  if (tileGrano) return tileGrano;
  const c = document.createElement('canvas'); c.width = c.height = 160;
  const g = c.getContext('2d'), im = g.createImageData(160, 160);
  for (let i = 0; i < 25600; i++) {
    const v = 110 + Math.floor(azar(i * 1.37 + 5) * 145);
    im.data[i * 4] = im.data[i * 4 + 1] = im.data[i * 4 + 2] = v; im.data[i * 4 + 3] = 24;
  }
  g.putImageData(im, 0, 0);
  return (tileGrano = c);
}
export function fondo(ctx, color1 = '#16324f', color2 = '#04070d', t = 0) {
  ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
  const cy = 900 + Math.sin(t * 0.25) * 24;
  const g = ctx.createRadialGradient(W / 2, cy, 30, W / 2, 960, 1180);
  g.addColorStop(0, color1); g.addColorStop(0.5, color1); g.addColorStop(1, color2);
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  const v = ctx.createRadialGradient(W / 2, 960, 420, W / 2, 960, 1180);
  v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(0.68, 'rgba(0,0,0,0.24)'); v.addColorStop(1, 'rgba(0,0,0,0.8)');
  ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#ffffff';
  for (let i = 0; i < 36; i++) {
    const s = i * 7.13 + 1, sp = 5 + azar(s) * 16;
    const x = ((azar(s + 1) * W + Math.sin(t * 0.3 + i) * 28 + t * (azar(s + 2) - 0.5) * 9) % W + W) % W;
    const y = ((azar(s + 3) * H - t * sp) % H + H) % H, r = 1 + azar(s + 4) * 2.6;
    const a = 0.04 + 0.2 * (0.5 + 0.5 * Math.sin(t * (0.5 + azar(s + 5)) + i * 2.1)) * azar(s + 6);
    ctx.globalAlpha = a; ctx.beginPath(); ctx.arc(x, y, r, 0, TAU); ctx.fill();
  }
  ctx.globalAlpha = 0.55;
  const fr = Math.floor(t * 12), tile = grano(), ox = Math.floor(azar(fr + 3) * 160), oy = Math.floor(azar(fr + 9) * 160);
  ctx.translate(-ox, -oy); ctx.fillStyle = ctx.createPattern(tile, 'repeat'); ctx.fillRect(ox, oy, W + 160, H + 160);
  ctx.restore();
}
export function brillo(ctx, x, y, radio, color = '#38bdf8', fuerza = 0.55) {
  ctx.save(); ctx.globalCompositeOperation = 'lighter';
  const g = ctx.createRadialGradient(x, y, 0, x, y, radio);
  g.addColorStop(0, rgba(color, 0.85 * fuerza)); g.addColorStop(0.35, rgba(color, 0.38 * fuerza));
  g.addColorStop(0.7, rgba(color, 0.12 * fuerza)); g.addColorStop(1, rgba(color, 0));
  ctx.fillStyle = g; ctx.fillRect(x - radio, y - radio, radio * 2, radio * 2);
  ctx.restore();
}
// —— Isla: aura difuminada y silueta tintada cacheadas por color ——
const cacheIsla = new Map();
function auxIsla(color) {
  const img = window.fotos && window.fotos.isla;
  if (!img || !img.naturalWidth) return null;
  const key = String(color || '#38bdf8');
  if (cacheIsla.has(key)) return cacheIsla.get(key);
  const sc = 0.5, pad = 44, iw = Math.round(img.naturalWidth * sc), ih = Math.round(img.naturalHeight * sc);
  const cw = iw + pad * 2, ch = ih + pad * 2;
  const sil = document.createElement('canvas'); sil.width = cw; sil.height = ch;
  const s = sil.getContext('2d'); s.drawImage(img, pad, pad, iw, ih);
  s.globalCompositeOperation = 'source-in'; s.fillStyle = key; s.fillRect(0, 0, cw, ch);
  const aura = document.createElement('canvas'); aura.width = cw; aura.height = ch;
  const a = aura.getContext('2d');
  a.filter = 'blur(15px)'; a.drawImage(sil, 0, 0);
  a.filter = 'blur(5px)'; a.globalAlpha = 0.7; a.drawImage(sil, 0, 0);
  a.filter = 'none'; a.globalAlpha = 1;
  const data = { aura, sil, iw, ih, cw, ch };
  cacheIsla.set(key, data);
  return data;
}
export function dibujaIsla(ctx, x, y, ancho, giro = 0, opt = {}) {
  const img = window.fotos && window.fotos.isla;
  if (!img || !img.naturalWidth) return;
  const col = opt.brillo || '#38bdf8', tinte = opt.tinte || null, op = opt.opacidad == null ? 1 : opt.opacidad;
  const A = auxIsla(col) || auxIsla('#38bdf8');
  if (!A) return;
  const k = ancho / A.iw;
  ctx.save(); ctx.translate(x, y); ctx.rotate(giro); ctx.scale(k, k); ctx.globalAlpha = op;
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.drawImage(A.aura, -A.cw / 2, -A.ch / 2); ctx.restore();
  ctx.save();
  ctx.shadowColor = 'rgba(0,0,0,0.62)'; ctx.shadowBlur = 26; ctx.shadowOffsetY = 14;
  ctx.drawImage(img, -A.iw / 2, -A.ih / 2, A.iw, A.ih);
  ctx.restore();
  if (tinte) {
    const T = auxIsla(tinte) || A;
    ctx.globalAlpha = op * 0.2; ctx.drawImage(T.sil, -T.cw / 2, -T.ch / 2);
  }
  ctx.restore();
}
export function titulo(ctx, texto, y, opt = {}) {
  const { tam = 150, color = '#ffffff', fuente = '"Arial Black", "Helvetica Neue", Helvetica, Arial, sans-serif', x = 540, maxAncho = 940 } = opt;
  const lineas = String(texto == null ? '' : texto).split('\n');
  let size = tam;
  ctx.save(); ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  ctx.font = `900 ${size}px ${fuente}`;
  const w = Math.max(...lineas.map(l => ctx.measureText(l).width), 1);
  if (w > maxAncho) { size = Math.max(22, Math.floor(size * maxAncho / w)); ctx.font = `900 ${size}px ${fuente}`; }
  ctx.lineJoin = 'round'; ctx.fillStyle = color;
  ctx.shadowColor = 'rgba(0,0,0,0.75)'; ctx.shadowBlur = Math.max(8, size * 0.11); ctx.shadowOffsetY = Math.max(4, size * 0.05);
  const lh = size * 1.04, y0 = y - (lineas.length - 1) * lh / 2;
  lineas.forEach((l, i) => ctx.fillText(l, x, y0 + i * lh));
  ctx.restore();
}
export function nota(ctx, texto, x, y, giro = 0, tam = 58) {
  ctx.save(); ctx.translate(x, y); ctx.rotate(giro || 0);
  ctx.font = `700 ${tam}px "Segoe Print", "Comic Sans MS", "Bradley Hand", cursive`;
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  const t = String(texto == null ? '' : texto);
  ctx.strokeStyle = 'rgba(12,10,4,0.92)'; ctx.lineWidth = Math.max(5, tam * 0.16); ctx.strokeText(t, 0, 0);
  ctx.fillStyle = '#FFE24A'; ctx.fillText(t, 0, 0);
  ctx.restore();
}
function rr(g, x, y, w, h, r) {
  r = Math.min(r, w / 2, h / 2);
  g.beginPath(); g.moveTo(x + r, y);
  g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r);
  g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath();
}
const cacheSello = new Map();
function selloCanvas(texto, tam) {
  const key = texto + '|' + tam;
  if (cacheSello.has(key)) return cacheSello.get(key);
  const fs = Math.round(tam * 0.8), f = `900 ${fs}px "Arial Black", "Helvetica Neue", Arial, sans-serif`;
  const med = document.createElement('canvas').getContext('2d'); med.font = f;
  const tw = med.measureText(texto).width, padX = fs * 0.72, padY = fs * 0.6;
  const c = document.createElement('canvas'); c.width = Math.ceil(tw + padX * 2); c.height = Math.ceil(fs + padY * 2);
  const g = c.getContext('2d'), R = '#E6392F', lw = Math.max(4, fs * 0.12);
  g.font = f; g.fillStyle = g.strokeStyle = R; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  rr(g, lw * 0.5 + 1.5, lw * 0.5 + 1.5, c.width - lw - 3, c.height - lw - 3, c.height * 0.24); g.lineWidth = lw; g.stroke();
  const ins = lw * 1.95;
  rr(g, ins, ins, c.width - ins * 2, c.height - ins * 2, c.height * 0.17);
  g.fillStyle = 'rgba(40,4,4,0.72)'; g.fill();
  g.fillStyle = R; g.lineWidth = Math.max(1.6, lw * 0.34); g.stroke();
  g.fillText(texto, c.width / 2, c.height / 2 + fs * 0.02);
  g.globalCompositeOperation = 'destination-out'; // textura gastada
  const n = Math.round((c.width * c.height) / 1320);
  for (let i = 0; i < n; i++) {
    const s = i * 3.71 + texto.length * 17.3 + tam, r = 0.4 + azar(s + 2) * fs * 0.03;
    g.globalAlpha = 0.22 + azar(s + 3) * 0.58;
    g.beginPath(); g.ellipse(azar(s) * c.width, azar(s + 1) * c.height, r * (1 + azar(s + 4)), r, azar(s + 5) * TAU, 0, TAU); g.fill();
  }
  g.lineCap = 'round';
  for (let i = 0; i < 3; i++) {
    const s = i * 9.1 + texto.length * 3.3, x1 = azar(s + 2) * c.width, y1 = azar(s + 3) * c.height;
    g.globalAlpha = 0.2 + azar(s) * 0.28; g.lineWidth = 1 + azar(s + 1) * 3;
    g.beginPath(); g.moveTo(x1, y1);
    g.lineTo(x1 + (azar(s + 4) - 0.5) * c.width * 0.45, y1 + (azar(s + 5) - 0.5) * c.height * 0.3); g.stroke();
  }
  g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
  cacheSello.set(key, c);
  return c;
}
export function sello(ctx, texto, x, y, giro = 0, tam = 70, t = 0, t0 = 0) {
  if (t < t0) return;
  const p = clamp((t - t0) / 0.24, 0, 1), sc = lerp(1.8, 1, 1 - Math.pow(1 - p, 3));
  const c = selloCanvas(String(texto == null ? '' : texto), tam);
  ctx.save(); ctx.translate(x, y); ctx.rotate(giro || 0); ctx.scale(sc, sc);
  ctx.globalAlpha = clamp(p / 0.22, 0, 1) * 0.95;
  ctx.drawImage(c, -c.width / 2, -c.height / 2);
  ctx.restore();
}
// —— Pegatinas: dibujo en auxiliar 900×900 centrado en (0,0), borde blanco grueso y sombra ——
const cachePeg = new WeakMap();
function crearPegatina(dibujar) {
  const S = 900, half = S / 2;
  const base = document.createElement('canvas'); base.width = base.height = S;
  const b = base.getContext('2d'); b.save(); b.translate(half, half);
  try { dibujar(b); } catch (e) { console.warn('pegatina:', e); }
  b.restore();
  const sil = document.createElement('canvas'); sil.width = sil.height = S;
  const s = sil.getContext('2d'); s.drawImage(base, 0, 0);
  s.globalCompositeOperation = 'source-in'; s.fillStyle = '#ffffff'; s.fillRect(0, 0, S, S);
  const fin = document.createElement('canvas'); fin.width = fin.height = S;
  const f = fin.getContext('2d'), borde = 18;
  for (const [r, n] of [[borde, 52], [borde * 0.66, 38], [borde * 0.33, 26]]) {
    for (let i = 0; i < n; i++) { const a = (i / n) * TAU; f.drawImage(sil, Math.cos(a) * r, Math.sin(a) * r); }
  }
  f.drawImage(sil, 0, 0); f.drawImage(base, 0, 0);
  return fin;
}
export function pegatina(ctx, x, y, escala = 1, giro = 0, dibujar) {
  if (typeof dibujar !== 'function') return;
  let c = cachePeg.get(dibujar);
  if (!c) { c = crearPegatina(dibujar); cachePeg.set(dibujar, c); }
  const e = escala || 1;
  ctx.save(); ctx.translate(x, y); ctx.rotate(giro || 0); ctx.scale(e, e);
  ctx.shadowColor = 'rgba(0,0,0,0.5)'; ctx.shadowBlur = 30; ctx.shadowOffsetY = 15;
  ctx.drawImage(c, -450, -450, 900, 900);
  ctx.restore();
}
// —— Bandera ondeante ("es" o "fr") con sombreado de pliegues ——
export function bandera(ctx, pais, x, y, w, h, t = 0) {
  const es = String(pais).toLowerCase().startsWith('es');
  const cols = 30, cw = w / cols, amp = h * 0.085;
  const bandas = [['#AA151B', 0, 0.25], ['#F1BF00', 0.25, 0.5], ['#AA151B', 0.75, 0.25]];
  ctx.save();
  for (let i = 0; i < cols; i++) {
    const u0 = i / cols, u1 = (i + 1) / cols, um = (u0 + u1) / 2;
    const fase = um * TAU * 1.3 + t * 5.2, dy = Math.sin(fase) * amp * (0.15 + um * 0.85);
    const px = x + u0 * w, pw = cw + 0.7, py = y + dy;
    if (es) {
      for (const [col, off, frac] of bandas) { ctx.fillStyle = col; ctx.fillRect(px, py + off * h, pw, frac * h + 0.6); }
    } else {
      ctx.fillStyle = um < 1 / 3 ? '#0055A4' : um < 2 / 3 ? '#FFFFFF' : '#EF4135';
      ctx.fillRect(px, py, pw, h + 0.6);
    }
    const shade = Math.cos(fase) * 0.36 * (0.35 + um * 0.65);
    ctx.fillStyle = shade > 0 ? `rgba(255,255,255,${shade.toFixed(3)})` : `rgba(0,0,0,${(-shade).toFixed(3)})`;
    ctx.fillRect(px, py, pw, h);
    const vg = ctx.createLinearGradient(0, py, 0, py + h);
    vg.addColorStop(0, 'rgba(255,255,255,0.16)'); vg.addColorStop(0.35, 'rgba(255,255,255,0)'); vg.addColorStop(1, 'rgba(0,0,0,0.22)');
    ctx.fillStyle = vg; ctx.fillRect(px, py, pw, h);
  }
  ctx.restore();
}
