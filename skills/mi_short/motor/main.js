// Motor: carga fotos, escenas y subtítulos, mueve la cámara y hace los cambios de escena
import * as U from './utils.js';
const { clamp, lerp, ease } = U;

const W = 1080, H = 1920;
const lienzo = document.getElementById('lienzo');
const ctx = lienzo.getContext('2d');

window.fotos = {};
const cargarImg = (clave, src) => new Promise(res => {
  const im = new Image();
  im.onload = () => { window.fotos[clave] = im; res(im); };
  im.onerror = () => { window.fotos[clave] = im; res(null); };
  im.src = src;
});

async function traerTexto(ruta) {
  try {
    const r = await fetch(ruta, { cache: 'no-store' });
    return r.ok ? await r.text() : '';
  } catch (e) { return ''; }
}

// —— Subtítulos ——
let subtitulos = [];
const norm = s => String(s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]/g, '');

function tokensGuion(md) {
  const limpio = String(md || '')
    .replace(/```[\s\S]*?```/g, ' ')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[#>*_`~]/g, ' ')
    .replace(/\s+/g, ' ').trim();
  const out = [];
  for (const raw of limpio.split(' ')) {
    const m = /^([^\p{L}\p{N}]*)([\p{L}\p{N}][\p{L}\p{N}'’\-]*)(.*)$/u.exec(raw);
    if (m) out.push({ pre: m[1], word: m[2], post: m[3] });
  }
  return out;
}

function normalizarTimings(datos) {
  const arr = Array.isArray(datos) ? datos : (datos && (datos.palabras || datos.words || datos.timings || datos.items)) || [];
  if (!Array.isArray(arr)) return [];
  return arr.map(w => {
    if (Array.isArray(w)) return { t: String(w[0] ?? '').trim(), a: Number(w[1]), b: Number(w[2]) };
    return {
      t: String(w.palabra ?? w.texto ?? w.word ?? w.text ?? w[0] ?? '').trim(),
      a: Number(w.inicio ?? w.start ?? w.t0 ?? w.a ?? 0),
      b: Number(w.fin ?? w.end ?? w.t1 ?? w.b ?? NaN)
    };
  }).filter(w => w.t && Number.isFinite(w.a));
}

function construirSubtitulos(datos, script) {
  const ws = normalizarTimings(datos || []);
  const guion = tokensGuion(script || '');
  const med = document.createElement('canvas').getContext('2d');
  const FS = 66, MAXW = 976;
  const pal = [];
  let j = 0;
  for (let i = 0; i < ws.length; i++) {
    const w = ws[i], clave = norm(w.t);
    let k = -1;
    for (let d = 0; d < 14 && j + d < guion.length; d++) {
      if (norm(guion[j + d].word) === clave) { k = j + d; break; }
    }
    let pre = '', core = w.t.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, ''), post = '';
    if (k >= 0) { pre = guion[k].pre; core = guion[k].word; post = guion[k].post; j = k + 1; }
    else {
      const m = /^([^\p{L}\p{N}]*)([\s\S]*?)([^\p{L}\p{N}]*)$/u.exec(w.t);
      if (m) { pre = m[1]; core = m[2] || core; post = m[3]; }
    }
    let a = w.a, b = Number.isFinite(w.b) && w.b > w.a ? w.b : a + 0.28;
    pal.push({ d: pre + core + post, a, b, post: post || w.t });
  }
  for (let i = 0; i < pal.length; i++) {
    const sig = pal[i + 1];
    if (sig && pal[i].b > sig.a) pal[i].b = Math.max(pal[i].a + 0.08, sig.a);
  }

  // Agrupar de 2 a 5 palabras respetando frases y comas
  const finFrase = /[.!?…]["»”')]*$/u, pausa = /[,;:]["»”')]*$/u;
  const esFin = p => finFrase.test(p.post) || finFrase.test(p.d);
  const esPausa = p => pausa.test(p.post) || pausa.test(p.d);
  const clausulas = [];
  let cl = [];
  for (const p of pal) {
    cl.push(p);
    if (esFin(p) || esPausa(p)) { clausulas.push(cl); cl = []; }
  }
  if (cl.length) clausulas.push(cl);
  const grupos = [];
  for (const c of clausulas) {
    const n = c.length, ng = Math.max(1, Math.ceil(n / 5)), base = Math.floor(n / ng), extra = n % ng;
    let idx = 0;
    for (let q = 0; q < ng; q++) {
      const take = base + (q < extra ? 1 : 0);
      const ws = c.slice(idx, idx + take); idx += take;
      grupos.push({ ws, ini: ws[0].a, fin: Math.max(...ws.map(w => w.b)) });
    }
  }

  // Ningún grupo termina en palabra corta suelta: se pasa al grupo siguiente
  const cortas = new Set(['de', 'a', 'y', 'en', 'la', 'el', 'los', 'un', 'su', 'al', 'por']);
  for (let i = 0; i < grupos.length - 1; i++) {
    const g = grupos[i], sig = grupos[i + 1];
    while (g.ws.length && cortas.has(norm(g.ws[g.ws.length - 1].d))) sig.ws.unshift(g.ws.pop());
    if (!g.ws.length) { grupos.splice(i, 1); i--; }
  }

  // Mantener cada subtítulo hasta que empieza el siguiente; el último, 0.5 s tras su última palabra
  grupos.sort((a, b) => a.ws[0].a - b.ws[0].a);
  grupos.forEach((g, i) => {
    const sig = grupos[i + 1];
    g.ini = g.ws[0].a;
    g.fin = sig ? sig.ws[0].a : Math.max(...g.ws.map(w => w.b)) + 0.5;
  });

  // Partir en una o dos líneas equilibradas
  return grupos.map(g => {
    const textos = g.ws.map(w => w.d), todo = textos.join(' ');
    let lineas, k = 1;
    med.font = `800 ${FS}px Arial, "Helvetica Neue", sans-serif`;
    if (med.measureText(todo).width <= MAXW) lineas = [todo];
    else {
      let best = null, bestW = Infinity;
      for (let c = 1; c < textos.length; c++) {
        const l1 = textos.slice(0, c).join(' '), l2 = textos.slice(c).join(' ');
        const w1 = med.measureText(l1).width, w2 = med.measureText(l2).width;
        const sc = Math.max(w1, w2) + Math.abs(w1 - w2) * 0.18;
        if (sc < bestW) { bestW = sc; best = [l1, l2]; }
      }
      lineas = best || [todo];
      const maxL = Math.max(...lineas.map(l => med.measureText(l).width));
      if (maxL > MAXW) k = Math.max(0.66, MAXW / maxL);
    }
    return { ini: g.ini, fin: g.fin, lineas, k };
  }).sort((a, b) => a.ini - b.ini);
}

function dibujarSubtitulos(c, t) {
  let card = null;
  for (const g of subtitulos) {
    if (t >= g.ini && t < g.fin) { card = g; break; }
    if (g.ini > t) break;
  }
  if (!card) return;
  const tc = t - card.ini, dur = card.fin - card.ini;
  const p = clamp(tc / 0.16, 0, 1);
  const sc = p < 0.65 ? lerp(0.72, 1.08, ease(p / 0.65)) : lerp(1.08, 1, ease((p - 0.65) / 0.35));
  const al = clamp(tc / 0.05, 0, 1) * clamp((dur - tc) / 0.05, 0, 1);
  c.save();
  c.translate(W / 2, 1600); c.scale(sc, sc); c.globalAlpha = al;
  c.textAlign = 'center'; c.textBaseline = 'middle'; c.lineJoin = 'round'; c.lineCap = 'round';
  c.font = `800 ${Math.round(66 * card.k)}px Arial, "Helvetica Neue", sans-serif`;
  const lh = 80 * card.k;
  const ys = card.lineas.length === 1 ? [0] : [-lh / 2, lh / 2];
  card.lineas.forEach((line, i) => {
    c.save();
    c.shadowColor = 'rgba(0,0,0,0.68)'; c.shadowBlur = 14; c.shadowOffsetY = 5;
    c.strokeStyle = 'rgba(8,10,16,0.96)'; c.lineWidth = 9; c.strokeText(line, 0, ys[i]);
    c.restore();
    c.fillStyle = '#ffffff'; c.fillText(line, 0, ys[i]);
  });
  c.restore();
}

// —— Escenas ——
let escenas = [], combinar = null, FIN = 1;
const ANTES = 0.2, DESPUES = 0.3;
async function cargarEscenas() {
  for (let i = 1; i <= 9; i++) {
    if (!(await fetch(`escenas-${i}.js`, { method: 'HEAD' })).ok) continue;
    try { escenas.push(...(await import(`../escenas-${i}.js`)).default); } catch (e) { console.error(`escenas-${i}.js:`, String(e)); }
  }
  escenas = escenas.filter(s => s && typeof s.dibuja === 'function').sort((a, b) => a.ini - b.ini);
  if ((await fetch('transiciones.js', { method: 'HEAD' })).ok) {
    try { combinar = (await import('../transiciones.js')).combinar; } catch (e) { console.error('transiciones.js:', String(e)); }
  }
}
const aux = [0, 1].map(() => { const k = document.createElement('canvas'); k.width = W; k.height = H; return k; });

// Polvo, luz que recorre el cuadro y viñeta: la imagen nunca está quieta
function atmosfera(c, t) {
  c.save(); c.globalCompositeOperation = 'screen';
  const x = W * (0.5 + 0.75 * Math.sin(t * 0.55)), g = c.createRadialGradient(x, 380, 0, x, 380, 900);
  g.addColorStop(0, 'rgba(255,214,150,.13)'); g.addColorStop(1, 'rgba(255,214,150,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  for (let i = 0; i < 34; i++) {
    const z = 0.35 + (i * 0.618 % 1), px = ((i * 397 + t * 46 * z + Math.sin(t * 0.8 + i) * 30) % 1240 + 1240) % 1240 - 80, py = ((i * 731 - t * 62 * z) % 2080 + 2080) % 2080 - 80, r = 3 + z * 7;
    const q = c.createRadialGradient(px, py, 0, px, py, r); q.addColorStop(0, `rgba(255,236,205,${0.34 * z * (0.65 + 0.35 * Math.sin(t * 1.7 + i * 2))})`); q.addColorStop(1, 'rgba(255,236,205,0)');
    c.fillStyle = q; c.fillRect(px - r, py - r, r * 2, r * 2);
  }
  c.globalCompositeOperation = 'source-over';
  const v = c.createRadialGradient(W / 2, H / 2, 700, W / 2, H / 2, 1240); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.38)'); c.fillStyle = v; c.fillRect(0, 0, W, H);
  c.restore();
}

// Cámara siempre viva: acercamiento continuo, giro lento, vaivén y sacudida en los golpes
function pintaEscena(c, s, t) {
  const tt = Math.max(s.ini, t), p = (t - s.ini) / (s.fin - s.ini), lado = escenas.indexOf(s) % 2 ? -1 : 1;
  let z = 1.025 + (s.zoom ?? 0.055) * p, sx = Math.sin(t * 1.3) * 4, sy = Math.cos(t * 1.05) * 5;
  for (const g of s.golpes || []) if (t >= g && t < g + 0.7) {
    const k = Math.exp(-(t - g) * 8); z += 0.055 * k; sx += Math.sin(t * 91) * 13 * k; sy += Math.cos(t * 77) * 13 * k;
  }
  c.setTransform(1, 0, 0, 1, 0, 0); c.globalAlpha = 1; c.globalCompositeOperation = 'source-over';
  c.fillStyle = '#04070d'; c.fillRect(0, 0, W, H);
  c.save();
  c.translate(W / 2 + sx, H / 2 + sy); c.rotate(lado * lerp(-0.006, 0.006, p)); c.scale(z, z); c.translate(-W / 2, -H / 2);
  try { s.dibuja(c, tt - s.ini, s.fin - s.ini, tt); } catch (e) { console.error('Error en escena:', String(e)); }
  c.restore();
  if (!s.limpia) atmosfera(c, t); // limpia: sin polvo ni viñeta (pizarra, cómic y bloques)
}

window.renderAt = function (t) {
  t = Number(t) || 0;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  if (!escenas.length) { U.fondo(ctx, '#123250', '#040810', t); dibujarSubtitulos(ctx, t); return; }
  const [A, B] = aux, a = A.getContext('2d'), b = B.getContext('2d'), ult = escenas[escenas.length - 1];
  const i = combinar ? escenas.findIndex((s, k) => k && s.entra && s.entra !== 'corte' && t >= s.ini - ANTES && t < s.ini + DESPUES) : -1;
  const une = (sale, entra, u, tipo) => { ctx.save(); try { combinar(ctx, A, B, clamp(u), tipo); } catch (e) { console.error('transición', tipo, String(e)); ctx.drawImage(u < 0.4 ? A : B, 0, 0); } ctx.restore(); };
  if (combinar && window.completo && t >= FIN - 0.8) { // final en bucle: vuelve al primer fotograma
    pintaEscena(a, ult, t); pintaEscena(b, escenas[0], 0); une(A, B, (t - FIN + 0.8) / 0.8, 'zoom');
  } else if (i > 0) {
    pintaEscena(a, escenas[i - 1], t); pintaEscena(b, escenas[i], t); une(A, B, (t - escenas[i].ini + ANTES) / (ANTES + DESPUES), escenas[i].entra);
  } else pintaEscena(ctx, escenas.find(s => t >= s.ini && t < s.fin) || (t < escenas[0].ini ? escenas[0] : ult), t);
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none';
  dibujarSubtitulos(ctx, t);
};

async function iniciar() {
  const fotos = await (await fetch('lista-fotos.json')).json();
  const [tim, scr] = await Promise.all([traerTexto('voz/tiempos.json'), traerTexto('guion.txt'), ...fotos.map(f => cargarImg(f.replace(/\.\w+$/, ''), 'fotos/' + f))]);
  const d = tim ? JSON.parse(tim) : { palabras: [], dura: 1 };
  FIN = d.dura; subtitulos = construirSubtitulos(d.palabras, scr);
  await cargarEscenas(); window.completo = escenas.length && escenas[escenas.length - 1].fin >= FIN - 0.6;
  window.info = { dura: FIN, escenas: escenas.map(s => ({ ini: s.ini, fin: s.fin, entra: s.entra })) };
}
iniciar().catch(e => console.error('Inicio:', String(e))).finally(() => { window.listo = true; });
