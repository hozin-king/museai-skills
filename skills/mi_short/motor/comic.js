// Estilo CÓMIC: cabezones de caras exageradas, rayos, puntos y bocadillos
import { clamp, lerp, ease, azar } from './utils.js';
const N = '#141216', TAU = Math.PI * 2, F = 'Impact, "Arial Black", sans-serif';
const bota = p => (p = clamp(p)) < 0.6 ? lerp(0.2, 1.15, ease(p / 0.6)) : lerp(1.15, 1, ease((p - 0.6) / 0.4));
export function rayos(ctx, c1 = '#ffd21f', c2 = '#ffb300', t = 0, x = 540, y = 850) {
  ctx.save(); ctx.fillStyle = c1; ctx.fillRect(-60, -60, 1200, 2040); ctx.fillStyle = c2;
  for (let i = 0; i < 16; i++) { const a = i / 16 * TAU + t * 0.12; ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + Math.cos(a) * 1900, y + Math.sin(a) * 1900); ctx.lineTo(x + Math.cos(a + 0.196) * 1900, y + Math.sin(a + 0.196) * 1900); ctx.fill(); }
  ctx.fillStyle = 'rgba(0,0,0,.13)'; for (let f = 0; f < 26; f++) for (let k = 0; k < 28; k++) { const r = 15 * (1 - f / 26); ctx.beginPath(); ctx.arc(k * 44 + (f % 2) * 22 - 30, 1950 - f * 38, r, 0, TAU); ctx.fill(); }
  ctx.restore();
}
// cara: risa, listo, susto, enfado, llanto, dormido, loco. pose: quieto, senala, arriba, jarras. x,y son los pies; con escala 1 mide unos 800 px
export function personaje(ctx, x, y, escala, o = {}) {
  const { cara = 'risa', pose = 'quieto', camisa = '#e63946', piel = '#ffd9b5', pelo = '#3a2413', t = 0, habla = false, mira = 1 } = o, b = Math.sin(t * 3.1);
  const L = (pts, w, col) => { ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.strokeStyle = N; ctx.lineWidth = w + 14; ctx.stroke(); ctx.strokeStyle = col; ctx.lineWidth = w; ctx.stroke(); };
  const E = (a, q, rx, ry, col, lw = 8, g = 0) => { ctx.beginPath(); ctx.ellipse(a, q, rx, ry, g, 0, TAU); ctx.fillStyle = col; ctx.fill(); if (lw) { ctx.strokeStyle = N; ctx.lineWidth = lw; ctx.stroke(); } };
  ctx.save(); ctx.translate(x, y); ctx.scale(escala * mira, escala); ctx.lineCap = ctx.lineJoin = 'round';
  E(0, 6, 150, 20, 'rgba(0,0,0,.25)', 0);
  L([[-32, -160], [-40, -15]], 30, '#2b3a67'); L([[32, -160], [40, -15]], 30, '#2b3a67'); E(-54, -10, 40, 18, '#fff'); E(54, -10, 40, 18, '#fff');
  const M = { quieto: [[-120, -190], [120, -190]], senala: [[-120, -190], [215 + b * 8, -330]], arriba: [[-170, -430 + b * 25], [170, -430 - b * 25]], jarras: [[-60, -190], [60, -190]] }[pose] || [[-120, -190], [120, -190]];
  M.forEach((m, i) => { const s = i ? 1 : -1; L([[s * 58, -310], pose === 'jarras' ? [s * 150, -250] : [(s * 58 + m[0]) / 2 + s * 20, (m[1] - 310) / 2], m], 26, camisa); E(m[0], m[1], 26, 26, piel); });
  ctx.beginPath(); ctx.roundRect(-75, -350, 150, 215, 40); ctx.fillStyle = camisa; ctx.fill(); ctx.strokeStyle = N; ctx.lineWidth = 8; ctx.stroke(); ctx.fillStyle = 'rgba(0,0,0,.14)'; ctx.fillRect(28, -335, 40, 185);
  ctx.save(); ctx.translate(0, -340); ctx.rotate(b * 0.035); if (cara === 'susto' || cara === 'loco') ctx.translate(Math.sin(t * 60) * 4, 0); const k = 1 + b * 0.012; ctx.scale(k, 1 / k); ctx.translate(0, -215);
  E(-196, 10, 34, 46, piel); E(196, 10, 34, 46, piel);
  const rojo = cara === 'enfado' ? '#ff8f77' : cara === 'susto' ? '#eef0ff' : piel; E(0, 0, 200, 220, rojo, 10);
  ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, 195, 215, 0, 0, TAU); ctx.clip(); ctx.fillStyle = 'rgba(0,0,0,.08)'; ctx.beginPath(); ctx.ellipse(150, 40, 110, 260, 0, 0, TAU); ctx.fill(); ctx.restore();
  ctx.fillStyle = pelo; ctx.strokeStyle = N; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(-200, -40); ctx.quadraticCurveTo(-215, -230, 0, -245); ctx.quadraticCurveTo(215, -230, 200, -40); for (let i = 0; i < 6; i++) { ctx.lineTo(165 - i * 66, -125 + (i % 2) * 32); } ctx.closePath(); ctx.fill(); ctx.stroke();
  const ojos = (rx, ry, pr, px = 0, py = 0) => { for (const s of [-1, 1]) { E(s * 76, -20, rx, ry, '#fff', 8); E(s * 76 + px, -20 + py, pr, pr * 1.15, N, 0); E(s * 76 + px - pr * 0.3, -24 + py - pr * 0.3, pr * 0.32, pr * 0.32, '#fff', 0); } };
  const cejas = (a, c, w = 16) => { ctx.strokeStyle = N; ctx.lineWidth = w; for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(s * 125, a); ctx.lineTo(s * 32, c); ctx.stroke(); } };
  const boca = (ry, rx = 95, cy = 105) => { ctx.beginPath(); ctx.moveTo(-rx, cy - 20); ctx.quadraticCurveTo(0, cy - 40, rx, cy - 20); ctx.quadraticCurveTo(rx * 0.8, cy + ry, 0, cy + ry); ctx.quadraticCurveTo(-rx * 0.8, cy + ry, -rx, cy - 20); ctx.closePath(); ctx.fillStyle = '#7b1520'; ctx.fill(); ctx.save(); ctx.clip(); ctx.fillStyle = '#fff'; ctx.fillRect(-120, cy - 45, 240, 34); ctx.fillStyle = '#ff6b7a'; ctx.beginPath(); ctx.ellipse(0, cy + ry, 60, 34, 0, 0, TAU); ctx.fill(); ctx.restore(); ctx.strokeStyle = N; ctx.lineWidth = 9; ctx.stroke(); };
  const linea = (q, c) => { ctx.strokeStyle = N; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(-60, q); ctx.quadraticCurveTo(0, c, 60, q); ctx.stroke(); };
  const parp = (t * 0.31 % 1) > 0.965, abre = habla ? 18 + 55 * Math.abs(Math.sin(t * 10) * Math.sin(t * 5.7 + 1)) : 0;
  if (cara === 'dormido') { ctx.strokeStyle = N; ctx.lineWidth = 12; for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(s * 76, -30, 40, 0.3, Math.PI - 0.3); ctx.stroke(); } E(0, 100, 24, 22 + b * 8, '#7b1520'); const r = 24 + 20 * (0.5 + 0.5 * b); E(52 + r * 0.5, 62, r, r, 'rgba(170,225,255,.75)', 5); }
  else if (cara === 'susto') { ojos(66, 82, 12); cejas(-128, -146); boca(85 + b * 8, 62, 100); for (const [a, q] of [[-150, -80], [160, -60], [168, 40]]) E(a, q + (t * 60 % 40), 11, 17, '#7fd0ff', 5); }
  else if (cara === 'loco') { ojos(68, 68, 0); ctx.strokeStyle = N; ctx.lineWidth = 6; for (const s of [-1, 1]) { ctx.beginPath(); for (let i = 0; i < 60; i++) { const a = i * 0.3 + t * 9, r = i * 0.9; ctx.lineTo(s * 76 + Math.cos(a) * r, -20 + Math.sin(a) * r); } ctx.stroke(); } boca(80, 100); }
  else if (cara === 'enfado') { ojos(52, 44, 19, 0, 6); cejas(-88, -44, 22); ctx.fillStyle = '#fff'; ctx.strokeStyle = N; ctx.lineWidth = 9; ctx.beginPath(); ctx.roundRect(-82, 78, 164, 56 + abre * 0.4, 18); ctx.fill(); ctx.stroke(); ctx.lineWidth = 5; ctx.beginPath(); for (let i = -2; i <= 2; i++) { ctx.moveTo(i * 28, 80); ctx.lineTo(i * 28, 132); } ctx.moveTo(-80, 106); ctx.lineTo(80, 106); ctx.stroke(); ctx.fillStyle = 'rgba(255,255,255,.95)'; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { const u = (t * 1.6 + i / 3) % 1; ctx.globalAlpha = 1 - u; ctx.beginPath(); ctx.arc(s * (225 + u * 80), -60 - u * 80, 14 + u * 26, 0, TAU); ctx.fill(); } ctx.globalAlpha = 1; }
  else if (cara === 'llanto') { ojos(54, 50, 26, 0, 8); cejas(-70, -104); for (const s of [-1, 1]) { const g = ctx.createLinearGradient(0, 20, 0, 220); g.addColorStop(0, '#8fdcff'); g.addColorStop(1, 'rgba(90,180,255,.2)'); ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(s * 50, 25); ctx.lineTo(s * 105, 25); ctx.lineTo(s * (118 + b * 5), 215); ctx.lineTo(s * 60, 215); ctx.fill(); } ctx.strokeStyle = N; linea(135, 85); }
  else if (cara === 'listo') { ojos(48, parp ? 5 : 46, parp ? 0 : 20, 10, 4); ctx.strokeStyle = N; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-125, -82); ctx.lineTo(-34, -74); ctx.moveTo(34, -110); ctx.quadraticCurveTo(80, -138, 128, -106); ctx.stroke(); if (habla) boca(abre * 0.8, 62); else { ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(-45, 105); ctx.quadraticCurveTo(30, 130, 88, 78); ctx.stroke(); } }
  else { ojos(54, parp ? 5 : 60, parp ? 0 : 24, 6, 0); cejas(-108, -112); boca(habla ? abre : 72 + b * 5); }
  ctx.restore(); ctx.restore();
}
// Bocadillo con texto (\n para partir líneas). x,y es el centro; cola: [x,y] a donde apunta
export function bocadillo(ctx, texto, x, y, { tam = 62, cola = null, grito = false, t = 9, t0 = 0 } = {}) {
  if (t < t0) return; const l = texto.split('\n'), s = bota((t - t0) / 0.3); ctx.save(); ctx.font = `900 ${tam}px "Comic Sans MS", cursive`; const w = Math.max(...l.map(q => ctx.measureText(q).width)) / 2 + 56, h = l.length * tam * 0.62 + 44;
  ctx.translate(x, y); ctx.scale(s, s); ctx.lineJoin = 'round'; ctx.strokeStyle = N; ctx.lineWidth = 9; ctx.fillStyle = '#fff'; const f = () => { ctx.beginPath(); if (grito) for (let i = 0; i < 28; i++) { const a = i / 28 * TAU, r = i % 2 ? 1.02 : 1.27 + azar(i) * 0.12; ctx.lineTo(Math.cos(a) * w * r, Math.sin(a) * h * r * 1.12); } else ctx.roundRect(-w, -h, w * 2, h * 2, Math.min(70, h)); ctx.closePath(); };
  const pico = () => { if (!cola) return; const a = cola[0] - x, q = cola[1] - y, d = Math.sign(q) || 1; ctx.beginPath(); ctx.moveTo(clamp(a * 0.4, -w * 0.6, w * 0.6) - 34, d * h * 0.9); ctx.lineTo(a, q); ctx.lineTo(clamp(a * 0.4, -w * 0.6, w * 0.6) + 34, d * h * 0.9); };
  f(); ctx.stroke(); pico(); ctx.stroke(); f(); ctx.fill(); pico(); ctx.fill(); ctx.fillStyle = N; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; l.forEach((q, i) => ctx.fillText(q, 0, (i - (l.length - 1) / 2) * tam * 1.18)); ctx.restore();
}
// Explosión con palabra: ¡PUM!, ¡ZAS!, +20 %
export function pum(ctx, texto, x, y, tam, { giro = -0.1, color = '#ff2f2f', fondo = '#ffe600', t = 9, t0 = 0 } = {}) {
  if (t < t0) return; const s = bota((t - t0) / 0.28) * (1 + Math.sin(t * 7) * 0.015); ctx.save(); ctx.font = `900 ${tam}px ${F}`; const w = ctx.measureText(texto).width / 2 + tam * 0.5, m = Math.min(w, 370) * 1.42; x = clamp(x, m + 20, 1060 - m); ctx.translate(x, y); ctx.rotate(giro), h = tam * 0.95, k0 = Math.min(1, 370 / w); ctx.scale(s * k0, s * k0); ctx.lineJoin = 'round';
  for (const [k, c] of [[1.22, N], [1.15, '#fff'], [1, fondo]]) { ctx.beginPath(); for (let i = 0; i < 32; i++) { const a = i / 32 * TAU, r = k * (i % 2 ? 0.98 : 1.3 + azar(i + 4) * 0.22); ctx.lineTo(Math.cos(a) * w * r, Math.sin(a) * h * r); } ctx.closePath(); ctx.fillStyle = c; ctx.fill(); }
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.strokeStyle = N; ctx.lineWidth = tam * 0.17; ctx.strokeText(texto, 6, 8); ctx.fillStyle = color; ctx.fillText(texto, 0, 0); ctx.restore();
}
// Cartel blanco de arriba con el título
export function cartel(ctx, texto, y = 300, { tam = 110, color = N, fondo = '#fff', t = 9, t0 = 0 } = {}) {
  if (t < t0) return; const p = ease((t - t0) / 0.25); ctx.save(); ctx.font = `900 ${tam}px ${F}`; let w = ctx.measureText(texto).width; const k = Math.min(1, 860 / w); w = w * k / 2 + 44; ctx.translate(540, lerp(-200, y, p)); ctx.rotate(-0.015 + Math.sin(t * 1.6) * 0.006); ctx.fillStyle = N; ctx.fillRect(-w + 12, -tam * k * 0.75 + 14, w * 2, tam * k * 1.5); ctx.fillStyle = fondo; ctx.strokeStyle = N; ctx.lineWidth = 9; ctx.fillRect(-w, -tam * k * 0.75, w * 2, tam * k * 1.5); ctx.strokeRect(-w, -tam * k * 0.75, w * 2, tam * k * 1.5); ctx.scale(k, k); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = color; ctx.fillText(texto, 0, 6); ctx.restore();
}
