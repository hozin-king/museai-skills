// Estilo BLOQUES: muñecos y mundo de cubos en 3D, dibujados con Canvas 2D
import { clamp, lerp, ease, azar } from './utils.js';
const PIT = 0.24, cp = Math.cos(PIT), sp = Math.sin(PIT);
const tono = (col, k) => { const n = parseInt(col.slice(1), 16); return `rgb(${[n >> 16 & 255, n >> 8 & 255, n & 255].map(v => Math.round(clamp(k < 1 ? v * k : v + (255 - v) * (k - 1), 0, 255))).join(',')})`; };
const CARAS = [ // índices de esquinas (x,y,z en -1/1) y normal
  { n: [0, 0, 1], e: [[-1, 1, 1], [1, 1, 1], [1, -1, 1], [-1, -1, 1]], k: 1, id: 'frente' },
  { n: [0, 0, -1], e: [[1, 1, -1], [-1, 1, -1], [-1, -1, -1], [1, -1, -1]], k: 0.7 },
  { n: [1, 0, 0], e: [[1, 1, 1], [1, 1, -1], [1, -1, -1], [1, -1, 1]], k: 0.74, id: 'lado' },
  { n: [-1, 0, 0], e: [[-1, 1, -1], [-1, 1, 1], [-1, -1, 1], [-1, -1, -1]], k: 0.84, id: 'lado' },
  { n: [0, 1, 0], e: [[-1, 1, -1], [1, 1, -1], [1, 1, 1], [-1, 1, 1]], k: 1.22, id: 'arriba' }];
function pinta(ctx, x, y, esc, giro, cajas) {
  const cy = Math.cos(giro), sy = Math.sin(giro);
  const local = (b, v) => { let [a, q, d] = v; // giro de la pieza alrededor de su pivote
    if (b.rx) { const p = b.piv, c = Math.cos(b.rx), s = Math.sin(b.rx), Y = q - p[1], Z = d - p[2]; q = p[1] + Y * c - Z * s; d = p[2] + Y * s + Z * c; }
    if (b.rz) { const p = b.piv, c = Math.cos(b.rz), s = Math.sin(b.rz), X = a - p[0], Y = q - p[1]; a = p[0] + X * c - Y * s; q = p[1] + X * s + Y * c; }
    return [a, q, d]; };
  const vista = ([a, q, d]) => { const X = a * cy + d * sy, Z = -a * sy + d * cy; return [X * esc, (-q * cp + Z * sp) * esc, Z * cp + q * sp]; };
  const orden = cajas.map(b => ({ b, z: vista(local(b, b.c))[2] + (b.delante || 0) })).sort((p, q) => p.z - q.z);
  ctx.save(); ctx.translate(x, y); ctx.lineJoin = 'round';
  for (const { b } of orden) for (const f of CARAS) {
    const P = f.e.map(e => vista(local(b, e.map((s, i) => b.c[i] + s * b.s[i] / 2))));
    const [p0, p1, , p3] = P;
    if ((p1[0] - p0[0]) * (p3[1] - p0[1]) - (p1[1] - p0[1]) * (p3[0] - p0[0]) <= 0.01) continue;
    const col = f.id === 'arriba' && b.arriba ? b.arriba : b.col;
    ctx.beginPath(); P.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath();
    const g = ctx.createLinearGradient(0, Math.min(p0[1], p1[1]), 0, P[2][1] + 1); g.addColorStop(0, tono(col, f.k * 1.05)); g.addColorStop(1, tono(col, f.k * 0.86));
    ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = tono(col, f.k * 0.72); ctx.lineWidth = Math.max(1, esc * 0.016); ctx.stroke();
    if (b.dibujo && b.dibujo[f.id]) { ctx.save(); ctx.transform((p1[0] - p0[0]) / 100, (p1[1] - p0[1]) / 100, (p3[0] - p0[0]) / 100, (p3[1] - p0[1]) / 100, p0[0], p0[1]); ctx.beginPath(); ctx.rect(0, 0, 100, 100); ctx.clip(); b.dibujo[f.id](ctx); ctx.restore(); }
  }
  ctx.restore();
}
const sombra = (ctx, x, y, rx) => { ctx.save(); const g = ctx.createRadialGradient(0, 0, 0, 0, 0, rx); g.addColorStop(0, 'rgba(0,0,0,.42)'); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.fillStyle = g; ctx.fillRect(-rx, -rx, rx * 2, rx * 2); ctx.restore(); };

function dibujaCara(c, tipo, t, habla) {
  const N = '#1b1410', parp = (t * 0.37 % 1) > 0.965;
  c.lineCap = 'round'; c.lineJoin = 'round'; c.strokeStyle = N; c.fillStyle = N; c.lineWidth = 6;
  const ojo = (x, r = 9) => { if (parp && tipo !== 'sorpresa') { c.beginPath(); c.moveTo(x - 9, 42); c.lineTo(x + 9, 42); c.stroke(); return; } c.beginPath(); c.ellipse(x, 41, r * 0.82, r * 1.2, 0, 0, 7); c.fill(); c.fillStyle = '#fff'; c.beginPath(); c.arc(x + 3, 36, r * 0.33, 0, 7); c.fill(); c.fillStyle = N; };
  const ceja = (x, a, b) => { c.beginPath(); c.moveTo(x - 12, a); c.lineTo(x + 12, b); c.stroke(); };
  if (tipo === 'dormido') { for (const x of [28, 72]) { c.beginPath(); c.arc(x, 38, 10, 0.2, Math.PI - 0.2); c.stroke(); } c.beginPath(); c.ellipse(50, 70, 6, 5 + 3 * Math.sin(t * 2.4), 0, 0, 7); c.fill(); return; }
  if (tipo === 'sorpresa') { for (const x of [28, 72]) { c.fillStyle = '#fff'; c.beginPath(); c.arc(x, 40, 16, 0, 7); c.fill(); c.lineWidth = 4; c.stroke(); c.fillStyle = N; c.beginPath(); c.arc(x, 40, 6, 0, 7); c.fill(); } c.beginPath(); c.ellipse(50, 77, 11, 14, 0, 0, 7); c.fill(); return; }
  ojo(28); ojo(72);
  if (tipo === 'enfadado') { ceja(28, 20, 31); ceja(72, 31, 20); } else if (tipo === 'triste') { ceja(28, 27, 18); ceja(72, 18, 27); } else { ceja(28, 21, 19); ceja(72, 19, 21); }
  if (habla) { const a = 4 + 11 * Math.abs(Math.sin(t * 11) * Math.sin(t * 6.3 + 1)); c.fillStyle = '#6b1f1f'; c.beginPath(); c.ellipse(50, 74, 14, a, 0, 0, 7); c.fill(); c.lineWidth = 4; c.stroke(); return; }
  c.beginPath();
  if (tipo === 'triste' || tipo === 'enfadado') { c.arc(50, 92, 20, Math.PI * 1.2, Math.PI * 1.8); c.stroke(); }
  else { c.fillStyle = '#6b1f1f'; c.moveTo(28, 64); c.quadraticCurveTo(50, 98, 72, 64); c.closePath(); c.fill(); c.fillStyle = '#fff'; c.fillRect(33, 64, 34, 7); c.beginPath(); c.moveTo(28, 64); c.quadraticCurveTo(50, 98, 72, 64); c.closePath(); c.stroke(); }
}

// y son los pies. escala: píxeles por cubo (130 mide unos 720 px de alto)
export function muneco(ctx, x, y, escala, o = {}) {
  const { piel = '#f2c197', camisa = '#2f7df6', pantalon = '#26324d', pelo = '#4a2c17', gorro = 'ninguno', cara = 'feliz', accion = 'quieto', giro = 0.35, t = 0, habla = false } = o;
  const f = t * 9, w = Math.sin(f), P = { li: 0, ld: 0, bi: 0, bd: 0, zi: 0, zd: 0, y: Math.sin(t * 3) * 0.03, cab: Math.sin(t * 1.9) * 0.05 };
  if (accion === 'andar' || accion === 'correr') { const k = accion === 'correr' ? 1.05 : 0.65; P.li = w * k; P.ld = -w * k; P.bi = -w * k; P.bd = w * k; P.y = Math.abs(Math.cos(f)) * 0.14; }
  if (accion === 'saltar' || accion === 'celebrar') { P.y = Math.abs(Math.sin(t * 5.5)) * (accion === 'saltar' ? 1.1 : 0.5); P.zi = -2.6 + w * 0.2; P.zd = 2.6 - w * 0.2; }
  if (accion === 'saludar') P.zd = 2.5 + Math.sin(t * 10) * 0.35;
  if (accion === 'senalar') P.bd = -1.5 + Math.sin(t * 4) * 0.06;
  if (accion === 'pensar') { P.bd = -2.2; P.zd = -0.35; P.cab = 0.12 + Math.sin(t * 1.6) * 0.04; }
  sombra(ctx, x, y, escala * 1.9 * (1 - P.y * 0.25));
  const by = P.y, A = (lado, rx, rz) => { const p = [lado * 1.02, 3.85 + by, 0], q = { piv: p, rx, rz }; return [{ c: [lado * 1.49, 3.45 + by, 0], s: [0.94, 1.1, 0.96], col: camisa, ...q }, { c: [lado * 1.49, 2.45 + by, 0], s: [0.92, 0.95, 0.94], col: piel, ...q }]; };
  const L = (lado, rx) => { const q = { piv: [lado * 0.5, 2 + by, 0], rx }; return [{ c: [lado * 0.5, 1.2 + by, 0], s: [0.98, 1.6, 0.98], col: pantalon, ...q }, { c: [lado * 0.5, 0.2 + by, 0.05], s: [1, 0.4, 1.1], col: '#23232b', ...q }]; };
  const cz = 4.72 + by, H = [];
  H.push({ c: [0, cz, 0], s: [1.42, 1.35, 1.36], col: piel, delante: 0.6, piv: [0, 4 + by, 0], rz: P.cab, dibujo: { frente: c => dibujaCara(c, cara, t, habla) } });
  const cab = (c, s, col, d = 0.9, extra = {}) => H.push({ c: [c[0], c[1] + by, c[2]], s, col, delante: d, piv: [0, 4 + by, 0], rz: P.cab, ...extra });
  if (pelo && gorro !== 'casco') { cab([0, 5.44, -0.04], [1.56, 0.3, 1.52], pelo); cab([0, 4.95, -0.66], [1.56, 1.1, 0.24], pelo, -1.6); if (o.melena) { cab([-0.76, 4.5, -0.2], [0.2, 1.9, 0.95], pelo, 0.7); cab([0.76, 4.5, -0.2], [0.2, 1.9, 0.95], pelo, 0.7); } }
  if (gorro === 'gorra') { cab([0, 5.6, 0], [1.6, 0.42, 1.56], camisa, 1.1); cab([0, 5.44, 1.0], [1.5, 0.12, 0.6], camisa, 1.2); }
  if (gorro === 'casco') { cab([0, 5.5, 0], [1.62, 0.55, 1.6], '#f5b50a', 1.1); cab([0, 5.26, 0.1], [1.95, 0.12, 1.95], '#f5b50a', 1.05); }
  if (gorro === 'corona') { cab([0, 5.68, 0], [1.44, 0.24, 1.4], '#f7c52b', 1.1); for (const [a, d] of [[-0.6, 0.6], [0, 0.6], [0.6, 0.6], [-0.6, -0.6], [0.6, -0.6]]) cab([a, 5.95, d], [0.22, 0.34, 0.18], '#ffd84d', 1.2 + d * 0.2); }
  pinta(ctx, x, y, escala, giro, [...L(-1, P.li), ...L(1, P.ld), { c: [0, 3 + by, 0], s: [2, 2, 1], col: camisa, delante: 0.05, dibujo: o.dibujoCamisa ? { frente: o.dibujoCamisa } : null }, ...A(-1, P.bi, P.zi), ...A(1, P.bd, P.zd), ...H]);
}
// tipo: hierba, tierra, piedra, madera, oro, agua o un color '#rrggbb'. x,y es el centro de la base
export function bloque(ctx, x, y, tam, tipo = 'piedra', giro = 0.6, alto = 1) {
  const T = { hierba: ['#8a5a34', '#5cc24a'], tierra: ['#8a5a34'], piedra: ['#8d949e'], madera: ['#b07a42'], oro: ['#ffc928'], agua: ['#36a8f5'] }[tipo] || [tipo];
  const moteado = c => { for (let i = 0; i < 9; i++) { c.fillStyle = i % 2 ? 'rgba(255,255,255,.16)' : 'rgba(0,0,0,.13)'; c.fillRect(Math.floor(azar(i + 3) * 7) * 14, Math.floor(azar(i + 40) * 7) * 14, 14, 14); } if (tipo === 'hierba') { c.fillStyle = '#57b946'; c.fillRect(0, 0, 100, 18); for (let i = 0; i < 7; i++) if (azar(i + 9) > 0.45) c.fillRect(i * 14.3, 18, 14.3, 10); } };
  sombra(ctx, x, y, tam * 1.05);
  pinta(ctx, x, y, tam, giro, [{ c: [0, alto / 2, 0], s: [1, alto, 1], col: T[0], arriba: T[1], dibujo: { frente: moteado, lado: moteado } }]);
}
export function arbol(ctx, x, y, escala, giro = 0.5, t = 0) {
  const m = Math.sin(t * 1.4 + x) * 0.03; sombra(ctx, x, y, escala * 1.8);
  pinta(ctx, x, y, escala, giro, [{ c: [0, 1, 0], s: [0.7, 2, 0.7], col: '#8a5a34' }, { c: [0, 2.9, 0], s: [2.6, 1.8, 2.6], col: '#3fa63c', piv: [0, 0, 0], rz: m }, { c: [0, 4.2, 0], s: [1.6, 1, 1.6], col: '#54c04a', piv: [0, 0, 0], rz: m, delante: 0.5 }]);
}
export function casa(ctx, x, y, escala, color = '#f0d9b0', giro = 0.45) {
  const v = c => { c.fillStyle = '#6b4123'; c.fillRect(40, 48, 20, 52); c.fillStyle = '#9bdcff'; c.fillRect(10, 30, 20, 24); c.fillRect(70, 30, 20, 24); c.strokeStyle = '#fff'; c.lineWidth = 3; c.strokeRect(10, 30, 20, 24); c.strokeRect(70, 30, 20, 24); };
  sombra(ctx, x, y, escala * 3); const techo = [0, 1, 2, 3].map(i => ({ c: [0, 3.2 + i * 0.45, 0], s: [4.6 - i * 1.1, 0.45, 3.8 - i * 0.9], col: '#c8452f', delante: i * 0.6 + 1 }));
  pinta(ctx, x, y, escala, giro, [{ c: [0, 1.5, 0], s: [4, 3, 3.2], col: color, dibujo: { frente: v } }, ...techo]);
}
// Mundo de fondo. cielo: 'dia', 'atardecer' o 'noche'. El suelo empieza en y=1130; los pies van entre y=1250 y y=1440
export function mundo(ctx, t, cielo = 'dia', suelo = '#5cc24a') {
  const C = { dia: ['#2b9df4', '#bdeaff'], atardecer: ['#5b2a86', '#ff9a56'], noche: ['#070b2a', '#2b3f86'] }[cielo] || ['#2b9df4', '#bdeaff'];
  ctx.save(); let g = ctx.createLinearGradient(0, 0, 0, 1150); g.addColorStop(0, C[0]); g.addColorStop(1, C[1]); ctx.fillStyle = g; ctx.fillRect(-60, -60, 1200, 1230);
  if (cielo === 'noche') for (let i = 0; i < 60; i++) { ctx.fillStyle = `rgba(255,255,255,${0.35 + 0.5 * Math.abs(Math.sin(t * 1.5 + i))})`; const r = 3 + azar(i) * 5; ctx.fillRect(azar(i + 7) * 1080, azar(i + 90) * 950, r, r); }
  ctx.fillStyle = cielo === 'noche' ? '#fdf6d0' : '#fff3a8'; ctx.shadowColor = '#fff3a8'; ctx.shadowBlur = 80; ctx.fillRect(840, 610, 120, 120); ctx.shadowBlur = 0;
  for (let i = 0; i < 5; i++) { const x = ((azar(i + 2) * 1500 + t * (22 + i * 6)) % 1500) - 260, y = 560 + i * 85; ctx.fillStyle = cielo === 'noche' ? 'rgba(150,170,230,.22)' : 'rgba(255,255,255,.85)'; ctx.fillRect(x, y, 200, 42); ctx.fillRect(x + 38, y - 32, 110, 34); }
  const osc = cielo === 'noche' ? 0.42 : cielo === 'atardecer' ? 0.78 : 1;
  for (let i = 0; i < 14; i++) { const h = 60 + Math.floor(azar(i + 20) * 4) * 45; ctx.fillStyle = tono(suelo, 0.62 * osc); ctx.fillRect(i * 90 - 60, 1150 - h, 91, h + 10); ctx.fillStyle = tono(suelo, 0.75 * osc); ctx.fillRect(i * 90 - 60, 1150 - h, 91, 16); }
  g = ctx.createLinearGradient(0, 1130, 0, 1920); g.addColorStop(0, tono(suelo, 0.9 * osc)); g.addColorStop(1, tono(suelo, 0.6 * osc)); ctx.fillStyle = g; ctx.fillRect(-60, 1130, 1200, 860);
  for (let f = 0; f < 9; f++) { const y0 = 1130 + 790 * (f / 9) ** 1.6, y1 = 1130 + 790 * ((f + 1) / 9) ** 1.6, a0 = 60 + f * 26, a1 = 60 + (f + 1) * 26; for (let i = -10; i < 10; i++) if ((i + f) % 2) { ctx.fillStyle = 'rgba(255,255,255,.07)'; ctx.beginPath(); ctx.moveTo(540 + i * a0, y0); ctx.lineTo(540 + (i + 1) * a0, y0); ctx.lineTo(540 + (i + 1) * a1, y1); ctx.lineTo(540 + i * a1, y1); ctx.fill(); } }
  ctx.restore();
}
// Letras gordas con volumen; entran con rebote en t0
export function letras(ctx, texto, y, { tam = 150, color = '#ffffff', fondo = '#1d2b53', t = 9, t0 = 0, maxAncho = 830 } = {}) {
  if (t < t0) return; const p = clamp((t - t0) / 0.35), s = p < 0.6 ? lerp(0.3, 1.12, ease(p / 0.6)) : lerp(1.12, 1, ease((p - 0.6) / 0.4));
  ctx.save(); ctx.font = `900 ${tam}px "Arial Black", Arial, sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
  const k = Math.min(1, maxAncho / ctx.measureText(texto).width); ctx.translate(540, y + Math.sin(t * 2.2) * 5); ctx.scale(s * k, s * k); const n = Math.round(tam * 0.13);
  ctx.strokeStyle = ctx.fillStyle = fondo; ctx.lineWidth = tam * 0.17; for (let i = n; i >= 0; i -= 2) ctx.strokeText(texto, 0, i); ctx.fillStyle = color; ctx.fillText(texto, 0, 0); ctx.restore();
}
