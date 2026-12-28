// Estilo PIZARRA: todo se dibuja a mano con rotulador delante del que mira
import { clamp, ease, azar } from './utils.js';
const FU = '"Segoe Print", "Comic Sans MS", cursive', cache = new Map();
const mide = d => { if (!cache.has(d)) { cache.set(d, d.trim().split(/(?=M)/).filter(Boolean).map(s => { const e = document.createElementNS('http://www.w3.org/2000/svg', 'path'); e.setAttribute('d', s); return { e, p: new Path2D(s), l: e.getTotalLength() }; })); } return cache.get(d); };
let hoja = null;
export function pizarra(ctx, t) {
  if (!hoja) { hoja = document.createElement('canvas'); hoja.width = 1080; hoja.height = 1920; const g = hoja.getContext('2d'), q = g.createRadialGradient(540, 800, 100, 540, 960, 1200); q.addColorStop(0, '#ffffff'); q.addColorStop(1, '#e9e6dd'); g.fillStyle = q; g.fillRect(0, 0, 1080, 1920); for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(90,80,60,${azar(i) * 0.05})`; g.fillRect(azar(i + 0.3) * 1080, azar(i + 0.6) * 1920, 2, 2); } for (let i = 0; i < 9; i++) { g.strokeStyle = 'rgba(120,130,150,.05)'; g.lineWidth = 40; g.beginPath(); g.moveTo(azar(i) * 1080, azar(i + 5) * 1920); g.lineTo(azar(i + 9) * 1080, azar(i + 5) * 1920 + 60); g.stroke(); } }
  ctx.drawImage(hoja, -60, -60, 1200, 2040);
}
export function rotulador(ctx, x, y, color = '#1c1c1c') {
  ctx.save(); ctx.translate(x, y); ctx.rotate(0.62); ctx.shadowColor = 'rgba(0,0,0,.28)'; ctx.shadowBlur = 16; ctx.shadowOffsetX = 14; ctx.shadowOffsetY = 12;
  ctx.fillStyle = color; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-11, -26); ctx.lineTo(11, -26); ctx.fill();
  ctx.fillStyle = '#d9d9de'; ctx.fillRect(-17, -58, 34, 33); ctx.fillStyle = '#f7f7f9'; ctx.fillRect(-24, -300, 48, 244); ctx.shadowColor = 'transparent'; ctx.fillStyle = color; ctx.fillRect(-24, -165, 48, 60); ctx.fillRect(-24, -316, 48, 26); ctx.fillStyle = 'rgba(255,255,255,.55)'; ctx.fillRect(-15, -290, 8, 226); ctx.fillStyle = 'rgba(0,0,0,.1)'; ctx.fillRect(10, -300, 14, 244); ctx.restore();
}
// d: camino como los de SVG ("M0 0 L100 50 …"), centrado en 0,0. p de 0 a 1 es cuánto está dibujado
export function trazo(ctx, d, x, y, p, { escala = 1, color = '#1c1c1c', grosor = 9, relleno = null, boli = true, t = 0, giro = 0 } = {}) {
  p = clamp(p); if (!p) return; const S = mide(d), tot = S.reduce((a, s) => a + s.l, 0); let q = tot * p, punta = null, f = Math.floor(t * 7);
  ctx.save(); ctx.translate(x + (azar(f + 1) - 0.5) * 2.4, y + (azar(f + 2) - 0.5) * 2.4); ctx.rotate(giro + (azar(f + 3) - 0.5) * 0.006); ctx.scale(escala, escala); ctx.lineCap = ctx.lineJoin = 'round';
  if (relleno && p === 1) { ctx.fillStyle = relleno; for (const s of S) ctx.fill(s.p); }
  ctx.strokeStyle = color; ctx.lineWidth = grosor / escala;
  for (const s of S) { if (q <= 0) break; const l = Math.min(s.l, q); ctx.setLineDash([l, s.l + 50]); ctx.stroke(s.p); if (l < s.l || (q -= l) <= 0) { const u = s.e.getPointAtLength(l); punta = [u.x, u.y]; break; } }
  ctx.setLineDash([]); if (punta && p < 1 && boli) { const m = ctx.getTransform(), a = ctx.canvas; ctx.translate(punta[0], punta[1]); ctx.scale(1 / escala, 1 / escala); ctx.rotate(-giro); rotulador(ctx, 0, 0, color); } ctx.restore();
}
// Escribe un texto a mano, centrado en x,y
export function escribe(ctx, texto, x, y, tam, p, { color = '#1c1c1c', giro = -0.02, maxAncho = 900, boli = true } = {}) {
  p = clamp(p); if (!p) return; ctx.save(); ctx.font = `700 ${tam}px ${FU}`; let w = ctx.measureText(texto).width; if (w > maxAncho) { tam *= maxAncho / w; w = maxAncho; ctx.font = `700 ${tam}px ${FU}`; }
  ctx.translate(x, y); ctx.rotate(giro); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = color; ctx.save(); ctx.beginPath(); ctx.rect(-w / 2 - 20, -tam, (w + 40) * p, tam * 2.1); ctx.clip(); ctx.fillText(texto, 0, 0); ctx.restore();
  if (p < 1 && boli) rotulador(ctx, -w / 2 + w * p, Math.sin(p * texto.length * 5) * tam * 0.28, color); ctx.restore();
}
export const flecha = (ctx, x1, y1, x2, y2, p, o = {}) => { const dx = x2 - x1, dy = y2 - y1, a = Math.atan2(dy, dx), n = v => v.toFixed(1), pt = b => `${n(dx - 46 * Math.cos(a + b))} ${n(dy - 46 * Math.sin(a + b))}`; trazo(ctx, `M0 0 Q${n(dx / 2 - dy * 0.16)} ${n(dy / 2 + dx * 0.16)} ${n(dx)} ${n(dy)} M${pt(0.55)} L${n(dx)} ${n(dy)} L${pt(-0.55)}`, x1, y1, p, o); };
export const rodea = (ctx, x, y, rx, ry, p, o = {}) => trazo(ctx, `M${rx * 0.75} ${-ry * 0.75} C${-rx * 0.4} ${-ry * 1.45} ${-rx * 1.35} ${-ry * 0.5} ${-rx} ${ry * 0.25} C${-rx * 0.6} ${ry * 1.3} ${rx * 0.9} ${ry * 1.25} ${rx} ${ry * 0.1} C${rx * 1.05} ${-ry * 0.7} ${rx * 0.4} ${-ry * 1.1} ${rx * 0.05} ${-ry * 1.05}`, x, y, p, { color: '#e2352b', ...o });
export const subraya = (ctx, x, y, ancho, p, o = {}) => trazo(ctx, `M${-ancho / 2} 0 Q0 -14 ${ancho / 2} -4 M${ancho / 2 - 20} 20 Q0 8 ${-ancho / 2 + 40} 22`, x, y, p, { color: '#e2352b', ...o });
// Monigote de unos 600 px con escala 1; x,y son los pies. pose: quieto, saluda, alegre, piensa, duerme. cara: feliz, triste, sorpresa, dormido
export function monigote(ctx, x, y, escala, p, { pose = 'quieto', cara = 'feliz', color = '#1c1c1c', t = 0 } = {}) {
  const v = Math.sin(t * 6) * 16, B = { quieto: 'M0 -330 L-95 -210 M0 -330 L95 -210', saluda: `M0 -330 L-95 -210 M0 -330 L100 -400 L${130 + v} -500`, alegre: `M0 -330 L-110 -${450 + v | 0} M0 -330 L110 -${450 + v | 0}`, piensa: 'M0 -330 L-100 -250 L-10 -225 M0 -330 L105 -300 L48 -392', duerme: 'M0 -330 L-90 -200 M0 -330 L90 -200' }[pose] || '';
  const C = { feliz: 'M-38 -470 Q0 -425 38 -470', triste: 'M-34 -440 Q0 -475 34 -440', sorpresa: 'M-14 -455 A14 18 0 1 1 14 -455 A14 18 0 1 1 -14 -455', dormido: 'M-12 -452 A12 10 0 1 1 12 -452 A12 10 0 1 1 -12 -452' }[cara] || '';
  const O = cara === 'dormido' ? 'M-48 -510 Q-32 -494 -16 -510 M16 -510 Q32 -494 48 -510' : 'M-32 -522 L-32 -500 M32 -522 L32 -500', m = pose === 'alegre' && p >= 1 ? -Math.abs(Math.sin(t * 5)) * 40 : 0;
  const base = 'M85 -490 A85 85 0 1 0 -85 -490 A85 85 0 1 0 85 -490'; if (p > 0.35) trazo(ctx, base, x, y + m, 1, { escala, relleno: '#fff', color, t, boli: false });
  // La parte animada va sin medir la línea para no llenar la memoria
  trazo(ctx, `${base} ${O} ${C} M0 -405 L0 -180 M0 -180 L-75 0 L-105 0 M0 -180 L75 0 L105 0`, x, y + m, p / 0.8, { escala, color, t, grosor: 10 });
  const q = ease((p - 0.8) / 0.2); if (q > 0) { ctx.save(); ctx.translate(x, y + m); ctx.scale(escala, escala); ctx.globalAlpha *= q; ctx.strokeStyle = color; ctx.lineWidth = 10 / escala; ctx.lineCap = ctx.lineJoin = 'round'; ctx.stroke(new Path2D(B)); ctx.restore(); }
}
