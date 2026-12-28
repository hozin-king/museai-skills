// How a mechanical wristwatch works: case + hand-wound movement, ~72 s.
// Master variable: watch time tau(t) (real seconds of the watch, sped up / slowed down per step).
// Everything moving is derived from tau: balance angle → beats → escape wheel → train → hands.
// 18,000 beats/hour = 5 ticks a second, balance 2.5 Hz. Escape wheel 15 teeth: 12° per tick.
import { Explainer, THREE, prog, ease, clamp01 } from './engine/engine.js';

const ex = new Explainer({
  title: 'How does a mechanical watch work?',
  kicker: 'Watchmaking',
  accent: '#d8402f',
  theme: 'paper',
  duration: 72,
  tag: 'Hand-wound · Swiss lever<br><b>18,000</b> beats an hour',
});
const M = ex.mat;
const deg = d => d * Math.PI / 180;
const BRASS = () => M.color('#d6b56c'), RUBY = () => M.color('#b5172f'), BLUED = () => M.color('#2c4c9c');
const STEEL = M.metal, DIAL = () => M.color('#f8f5ee');

// ---------- layout (dial faces +z, 12 o'clock = +y) ----------
const P = { barrel: [0.6, 1.35], center: [0, 0], third: [0.63, -0.95], fourth: [0, -1.7], escape: [-0.75, -2.2],
  fork: [-1.3, -1.55], balance: [-1.85, -0.75], crownWheel: [1.65, 0.3] };
const Z = { plate: 0.03, wheelA: -0.16, wheelB: -0.26, barrel: -0.2, bridge: -0.42, keyless: -0.5, balance: -0.3, stem: -0.4 };

ex.shadow(4.2, -4.2, 0.16);

// ---------- helpers ----------
function wheel(R, teeth, o = {}) {           // brass wheel, axis Z: toothed rim, spokes, hub, pinion, arbor
  const th = o.thick ?? 0.05, kids = [ex.gear(R, teeth, th, { rot: [90, 0, 0], hole: R * 0.78, mat: BRASS, depth: Math.min(0.06, R * 0.08) })];
  const sp = o.spokes ?? 4;
  for (let i = 0; i < sp; i++) {
    const a = i / sp * Math.PI * 2 + 0.3, b = ex.box(R * 0.8, 0.05 + R * 0.05, th * 0.9, { mat: BRASS });
    b.position.set(Math.cos(a) * R * 0.4, Math.sin(a) * R * 0.4, 0); b.rotation.z = a; kids.push(b);
  }
  kids.push(ex.cyl(R * 0.14 + 0.04, th * 1.4, { rot: [90, 0, 0], mat: BRASS }));
  if (o.pinion) kids.push(ex.gear(o.pinion[0], o.pinion[1], 0.2, { rot: [90, 0, 0], pos: [0, 0, o.pinionZ ?? 0.1], mat: STEEL, depth: o.pinion[0] * 0.3 }));
  kids.push(ex.cyl(0.028, o.arbor ?? 0.55, { rot: [90, 0, 0], pos: [0, 0, o.arborZ ?? 0.05], mat: STEEL }));
  return ex.group(kids, o.pos ? { pos: o.pos } : {});
}
function ribbon(r0, r1, turns, w, depth, mat, n = 600) {   // flat spiral strip in XY (mainspring, hairspring)
  const out = [], inn = [];
  for (let i = 0; i <= n; i++) { const a = i / n * turns * Math.PI * 2, r = r0 + (r1 - r0) * i / n; out.push(new THREE.Vector2(Math.cos(a) * r, Math.sin(a) * r)); inn.push(new THREE.Vector2(Math.cos(a) * (r - w), Math.sin(a) * (r - w))); }
  const s = new THREE.Shape(out.concat(inn.reverse()));
  const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: false, curveSegments: 4 }); g.translate(0, 0, -depth / 2);
  return ex.ink(new THREE.Mesh(g, mat()));
}
function slab(points, depth, z, mat) {      // bridge / plate outline in XY, extruded along Z
  const s = new THREE.Shape(points.map(p => new THREE.Vector2(...p)));
  const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.015, bevelSegments: 2 }); g.translate(0, 0, z - depth / 2);
  return ex.ink(new THREE.Mesh(g, (mat || M.body)()));
}
const screw = (x, y, z, r = 0.085) => ex.group([ex.cyl(r, 0.05, { rot: [90, 0, 0], mat: BLUED }), ex.box(r * 1.7, 0.022, 0.03, { pos: [0, 0, -0.02], rot: [0, 0, 35], mat: M.dark })], { pos: [x, y, z] });
const jewel = (x, y, z) => ex.group([ex.ring(0.07, 0.11, 0.03, { rot: [90, 0, 0], mat: BRASS }), ex.cyl(0.07, 0.035, { rot: [90, 0, 0], mat: RUBY })], { pos: [x, y, z] });
function handMesh(len, w, tail, mat) {
  const s = new THREE.Shape([[-w * 0.45, -tail], [w * 0.45, -tail], [w * 0.6, 0], [w * 0.4, len * 0.82], [0, len], [-w * 0.4, len * 0.82], [-w * 0.6, 0]].map(p => new THREE.Vector2(...p)));
  const g = new THREE.ExtrudeGeometry(s, { depth: 0.02, bevelEnabled: false });
  return ex.group([ex.ink(new THREE.Mesh(g, mat())), ex.cyl(w * 0.75, 0.04, { rot: [90, 0, 0], mat })]);
}

// ---------- case ----------
const lug = (sx, sy) => ex.rbox(0.5, 1.05, 0.62, 0.12, { pos: [sx * 1.45, sy * 3.55, -0.1] });
ex.part('case', ex.group([
  ex.ring(3.0, 3.45, 1.04, { rot: [90, 0, 0], pos: [0, 0, -0.1], seg: 96 }),
  lug(1, 1), lug(-1, 1), lug(1, -1), lug(-1, -1),
  ex.cyl(0.05, 2.7, { rot: [0, 0, 90], pos: [0, 3.85, -0.1], mat: STEEL }), ex.cyl(0.05, 2.7, { rot: [0, 0, 90], pos: [0, -3.85, -0.1], mat: STEEL }), // spring bars
  ex.cyl(0.13, 0.5, { rot: [0, 0, 90], pos: [3.3, 0, Z.stem], mat: STEEL }),          // case tube for the stem
]), { explode: [0, 0, 0], anchor: [-1.45, 3.9, 0.2] });
ex.part('bezel', ex.group([
  ex.lathe([[2.92, 0.42], [3.45, 0.42], [3.42, 0.56], [3.2, 0.64], [2.92, 0.64]], { rot: [90, 0, 0], seg: 96 }),
  ex.torus(2.94, 0.025, { pos: [0, 0, 0.5], mat: M.dark }),                         // crystal gasket
]), { explode: [0, 0, 4.0], anchor: [2.4, 0.6, -2.2] });
ex.part('crystal', ex.lathe([[0, 0.7], [1.6, 0.69], [2.6, 0.64], [2.93, 0.58], [2.93, 0.5], [0, 0.5]], { rot: [90, 0, 0], mat: M.glass, seg: 96 }),
  { explode: [0, 0, 4.7], anchor: [1.5, 0.66, -1.2] });
ex.part('caseback', ex.group([
  ex.ring(2.4, 3.3, 0.12, { rot: [90, 0, 0], pos: [0, 0, -0.68] }),
  ex.cyl(2.4, 0.05, { rot: [90, 0, 0], pos: [0, 0, -0.66], mat: M.glass }),          // display window
  ex.torus(3.05, 0.025, { pos: [0, 0, -0.6], mat: M.dark }),                          // gasket
  ex.around(6, 2.85, () => screw(0, 0, 0, 0.09), { start: 30, pos: [0, 0, -0.75], rot: [90, 0, 0] }),
]), { explode: [0, 0, -4.4], anchor: [2.7, -1.2, -0.7] });

// ---------- crown + stem + winding pinion ----------
const crownSpin = ex.group([
  ex.cyl(0.45, 0.42, { rot: [0, 0, 90], mat: STEEL }),
  ex.group([ex.around(24, 0.45, () => ex.box(0.07, 0.42, 0.05, { mat: STEEL }), { face: true })], { rot: [0, 0, 90] }),   // knurling
  ex.cyl(0.25, 0.05, { rot: [0, 0, 90], pos: [0.22, 0, 0], mat: M.dark }),
  ex.cyl(0.05, 1.55, { rot: [0, 0, 90], pos: [-0.95, 0, 0], mat: STEEL }),            // winding stem
  ex.gear(0.12, 12, 0.14, { rot: [0, 0, 90], pos: [-1.5, 0, 0], depth: 0.04 }),        // winding pinion
], { pos: [3.75, 0, Z.stem] });
ex.part('crown', crownSpin, { explode: [2.4, 0, 0], anchor: [0.2, 0.3, 0] });

// ---------- dial + hands ----------
ex.part('dial', ex.group([
  ex.cyl(2.92, 0.05, { rot: [90, 0, 0], pos: [0, 0, 0.3], mat: DIAL, seg: 96 }),
  ex.group([ex.around(12, 2.4, i => ex.box(i % 3 ? 0.36 : 0.52, 0.04, i % 3 ? 0.09 : 0.14, { mat: M.dark }), { face: true, start: 90 })], { rot: [90, 0, 0], pos: [0, 0, 0.34] }),
  ex.group([ex.around(60, 2.78, () => ex.box(0.12, 0.03, 0.025, { mat: M.dark }), { face: true })], { rot: [90, 0, 0], pos: [0, 0, 0.34] }),
  ex.ring(0.56, 0.6, 0.02, { rot: [90, 0, 0], pos: [P.fourth[0], P.fourth[1], 0.34], mat: M.dark }),
  ex.group([ex.around(12, 0.5, () => ex.box(0.08, 0.02, 0.02, { mat: M.dark }), { face: true })], { rot: [90, 0, 0], pos: [P.fourth[0], P.fourth[1], 0.34] }),
]), { explode: [0, 0, 2.9], anchor: [-1.9, 1.5, 0.35] });
const hHour = ex.part('hand-hour', handMesh(1.5, 0.17, 0.25, M.dark), { explode: [0, 0, 3.4], anchor: [0, 0.8, 0] });
hHour.position.set(0, 0, 0.37);
const hMin = ex.part('hand-min', handMesh(2.45, 0.12, 0.32, M.dark), { explode: [0, 0, 3.65], anchor: [0, 1.4, 0] });
hMin.position.set(0, 0, 0.41);
const hSec = ex.part('hand-sec', handMesh(0.52, 0.045, 0.16, M.accent), { explode: [0, 0, 3.4], anchor: [0, 0.3, 0] });
hSec.position.set(P.fourth[0], P.fourth[1], 0.37);
for (const p of ['hand-hour', 'hand-min', 'hand-sec']) { const q = ex.parts.get(p); q.base.copy(q.obj.position); }

// ---------- motion works (under the dial): cannon pinion 12, minute wheel 36/10, hour wheel 40 → 12:1 ----------
const cannon = ex.gear(0.15, 12, 0.08, { rot: [90, 0, 0], pos: [0, 0, 0.16], depth: 0.04 });
const minuteWheel = ex.group([ex.gear(0.45, 36, 0.04, { rot: [90, 0, 0], mat: BRASS, hole: 0.3 }), ex.cyl(0.1, 0.05, { rot: [90, 0, 0], mat: BRASS }),
  ex.gear(0.11, 10, 0.07, { rot: [90, 0, 0], pos: [0, 0, 0.05], depth: 0.03 })], { pos: [0.42, 0.42, 0.16] });
const hourWheel = ex.group([ex.gear(0.5, 40, 0.035, { rot: [90, 0, 0], mat: BRASS, hole: 0.36 }), ex.ring(0.07, 0.11, 0.12, { rot: [90, 0, 0], pos: [0, 0, 0.05], mat: BRASS }),
  ...[0, 1, 2, 3].map(i => ex.box(0.3, 0.05, 0.03, { pos: [Math.cos(i * 1.57 + 0.4) * 0.22, Math.sin(i * 1.57 + 0.4) * 0.22, 0], rot: [0, 0, (i * 1.57 + 0.4) * 57.3], mat: BRASS }))], { pos: [0, 0, 0.22] });
ex.part('motion', ex.group([cannon, minuteWheel, hourWheel]), { explode: [0, 0, 2.2], anchor: [0.42, 0.42, 0.18] });

// ---------- main plate ----------
ex.part('plate', ex.group([
  ex.cyl(2.98, 0.15, { rot: [90, 0, 0], pos: [0, 0, Z.plate], seg: 96 }),
  ex.ring(2.98, 3.0, 0.15, { rot: [90, 0, 0], pos: [0, 0, Z.plate], mat: STEEL, seg: 96 }),
  ...[[2.5, 1.4], [-2.4, 1.5], [1.6, -2.3]].map(([x, y]) => screw(x, y, Z.plate - 0.1, 0.08)),   // case clamp screws
]), { explode: [0, 0, 1.3], anchor: [2.3, -1.6, -0.06] });

// ---------- barrel: drum with 90 teeth, mainspring, arbor, lid ----------
const mainspring = ribbon(0.24, 0.98, 7, 0.032, 0.24, STEEL);
const barrel = ex.group([
  ex.gear(1.2, 90, 0.07, { rot: [90, 0, 0], pos: [0, 0, 0.07], mat: BRASS, hole: 1.0, depth: 0.05 }),
  ex.ring(1.0, 1.12, 0.3, { rot: [90, 0, 0], mat: BRASS }),
  ex.cyl(1.12, 0.03, { rot: [90, 0, 0], pos: [0, 0, 0.14], mat: BRASS }),               // drum floor
], { pos: [P.barrel[0], P.barrel[1], Z.barrel] });
ex.part('barrel', barrel, { explode: [0, 0, -1.4], anchor: [0.9, 0.6, -0.1] });
const springGrp = ex.group([mainspring, ex.cyl(0.22, 0.34, { rot: [90, 0, 0], mat: STEEL })], { pos: [P.barrel[0], P.barrel[1], Z.barrel] });
ex.part('mainspring', springGrp, { explode: [0, 0, -1.4], anchor: [0.75, 0, 0] });
ex.part('barrel-lid', ex.cyl(1.12, 0.03, { rot: [90, 0, 0], pos: [P.barrel[0], P.barrel[1], Z.barrel - 0.165], mat: BRASS }), { explode: [0, 0, -1.9] });

// ---------- going train: center (1 rev/h), third, fourth (1 rev/min), escape ----------
const center = ex.part('center', wheel(1.0, 80, { pinion: [0.15, 12], pinionZ: 0.06, arbor: 0.9, arborZ: 0.2, pos: [0, 0, Z.wheelB] }), { explode: [0, 0, -0.9], anchor: [0.75, 0.3, 0] });
const third = ex.part('third', wheel(0.85, 75, { pinion: [0.14, 10], pinionZ: 0.1, pos: [P.third[0], P.third[1], Z.wheelA] }), { explode: [0, 0, -1.1], anchor: [0.6, -0.2, 0] });
const fourth = ex.part('fourth', wheel(0.8, 80, { pinion: [0.13, 10], pinionZ: 0.1, arbor: 0.75, arborZ: 0.3, pos: [P.fourth[0], P.fourth[1], Z.wheelB] }), { explode: [0, 0, -0.95], anchor: [-0.55, 0.2, 0] });
const escShape = (() => {
  const s = new THREE.Shape(), n = 15, r0 = 0.33, r1 = 0.46;
  for (let i = 0; i < n; i++) {
    const a = i / n * Math.PI * 2, a2 = (i + 1) / n * Math.PI * 2;
    const pts = [[Math.cos(a) * r0, Math.sin(a) * r0], [Math.cos(a + 0.2) * r1, Math.sin(a + 0.2) * r1], [Math.cos(a + 0.3) * r1 * 0.97, Math.sin(a + 0.3) * r1 * 0.97], [Math.cos(a2 - 0.05) * r0, Math.sin(a2 - 0.05) * r0]];
    pts.forEach((p, k) => (i || k) ? s.lineTo(...p) : s.moveTo(...p));
  }
  const h = new THREE.Path(); h.absarc(0, 0, 0.24, 0, Math.PI * 2, true); s.holes.push(h);
  const g = new THREE.ExtrudeGeometry(s, { depth: 0.04, bevelEnabled: false }); g.translate(0, 0, -0.02);
  return ex.ink(new THREE.Mesh(g, STEEL()));
})();
const escape = ex.part('escape', ex.group([escShape,
  ...[0, 1, 2, 3].map(i => ex.box(0.28, 0.04, 0.035, { pos: [Math.cos(i * 1.57) * 0.13, Math.sin(i * 1.57) * 0.13, 0], rot: [0, 0, i * 90], mat: STEEL })),
  ex.cyl(0.06, 0.06, { rot: [90, 0, 0], mat: STEEL }),
  ex.gear(0.09, 8, 0.2, { rot: [90, 0, 0], pos: [0, 0, -0.1], depth: 0.03 }),          // escape pinion (meshes the fourth wheel)
  ex.cyl(0.022, 0.5, { rot: [90, 0, 0], mat: STEEL }),
], { pos: [P.escape[0], P.escape[1], -0.18] }), { explode: [0, 0, -1.25], anchor: [0.3, -0.3, 0] });

// ---------- pallet fork: lever, horns, guard pin, two ruby pallet stones ----------
const FORK_BASE = 124.5;   // direction from the fork pivot to the balance
const forkInner = ex.group([
  ex.box(0.78, 0.06, 0.035, { pos: [0.39, 0, 0], mat: STEEL }),
  ex.box(0.14, 0.035, 0.035, { pos: [0.8, 0.075, 0], rot: [0, 0, 20], mat: STEEL }), ex.box(0.14, 0.035, 0.035, { pos: [0.8, -0.075, 0], rot: [0, 0, -20], mat: STEEL }), // horns
  ex.cyl(0.015, 0.12, { rot: [90, 0, 0], pos: [0.68, 0, 0.05], mat: STEEL }),          // guard pin
  ex.box(0.5, 0.07, 0.035, { pos: [-0.25, 0, 0], mat: STEEL }),
  ex.box(0.07, 0.68, 0.035, { pos: [-0.5, 0, 0], mat: STEEL }),                        // pallet cross arm
  ex.box(0.07, 0.16, 0.05, { pos: [-0.56, 0.3, 0], rot: [0, 0, 18], mat: RUBY }),      // entry pallet stone
  ex.box(0.07, 0.16, 0.05, { pos: [-0.56, -0.3, 0], rot: [0, 0, -18], mat: RUBY }),    // exit pallet stone
  ex.cyl(0.05, 0.08, { rot: [90, 0, 0], mat: STEEL }), ex.cyl(0.02, 0.4, { rot: [90, 0, 0], mat: STEEL }),
]);
const fork = ex.part('fork', ex.group([forkInner], { pos: [P.fork[0], P.fork[1], -0.18] }), { explode: [0, 0, -1.6], anchor: [0, 0, 0] });
ex.part('banking', ex.group([0.13, -0.13].map(s => ex.cyl(0.03, 0.12, { rot: [90, 0, 0], pos: [P.fork[0] + Math.cos(deg(FORK_BASE + 90 * Math.sign(s))) * 0.0 + Math.cos(deg(FORK_BASE)) * 0.45 + Math.cos(deg(FORK_BASE + 90)) * s, P.fork[1] + Math.sin(deg(FORK_BASE)) * 0.45 + Math.sin(deg(FORK_BASE + 90)) * s, -0.12], mat: BRASS }))),
  { parent: 'plate' });

// ---------- balance: rim, arms, 16 timing screws, staff, roller + impulse jewel ----------
const IMPULSE = FORK_BASE + 180;   // impulse jewel faces the fork at rest
const balance = ex.part('balance', ex.group([
  ex.ring(0.72, 0.82, 0.07, { rot: [90, 0, 0], mat: BRASS }),
  ...[0, 1, 2].map(i => ex.box(0.74, 0.06, 0.045, { pos: [Math.cos(i * 2.094) * 0.37, Math.sin(i * 2.094) * 0.37, 0], rot: [0, 0, i * 120], mat: BRASS })),
  ex.group([ex.around(16, 0.86, () => ex.cyl(0.03, 0.08, { rot: [0, 0, 90], mat: BRASS }), { face: true })], { rot: [90, 0, 0] }),
  ex.cyl(0.08, 0.06, { rot: [90, 0, 0], mat: BRASS }),
  ex.cyl(0.028, 0.62, { rot: [90, 0, 0], pos: [0, 0, 0], mat: STEEL }),                // balance staff
  ex.cyl(0.2, 0.035, { rot: [90, 0, 0], pos: [0, 0, 0.12], mat: STEEL }),              // roller table
  ex.box(0.035, 0.035, 0.09, { pos: [Math.cos(deg(IMPULSE)) * 0.17, Math.sin(deg(IMPULSE)) * 0.17, 0.15], mat: RUBY }), // impulse jewel
], { pos: [P.balance[0], P.balance[1], Z.balance] }), { explode: [0, 0, -2.9], anchor: [0.8, 0.2, 0] });
const hair = ex.part('hairspring', ex.group([ribbon(0.07, 0.52, 10, 0.012, 0.05, STEEL), ex.cyl(0.05, 0.06, { rot: [90, 0, 0], mat: BRASS })],
  { pos: [P.balance[0], P.balance[1], -0.38] }), { explode: [0, 0, -3.15], anchor: [0.4, 0.2, 0] });

// ---------- bridges, jewels, screws ----------
const barrelBridge = [[-0.75, 0.55], [1.25, -0.25], [2.35, 0.45], [2.05, 1.9], [1.0, 2.75], [-0.4, 2.55], [-0.85, 1.5]];
const trainBridge = [[-0.35, 0.35], [0.45, 0.2], [1.35, -0.75], [0.7, -1.75], [-0.3, -2.5], [-1.15, -2.55], [-1.2, -1.95], [-0.45, -1.45], [-0.35, -0.5]];
const palletBridge = [[-1.65, -1.3], [-1.05, -1.25], [-0.95, -1.75], [-1.5, -1.95]];
ex.part('bridges', ex.group([
  slab(barrelBridge, 0.08, Z.bridge), slab(trainBridge, 0.08, Z.bridge), slab(palletBridge, 0.08, Z.bridge),
  screw(-0.45, 2.3, -0.48), screw(1.95, 1.45, -0.48), screw(-0.2, 0.85, -0.48),
  screw(0.95, -0.55, -0.48), screw(-0.85, -2.35, -0.48), screw(0.35, -1.95, -0.48), screw(-1.45, -1.72, -0.48, 0.06),
]), { explode: [0, 0, -2.3], anchor: [1.6, 1.6, -0.46] });
ex.part('jewels', ex.group([P.center, P.third, P.fourth, P.escape, P.fork].map(([x, y]) => jewel(x, y, -0.475))), { explode: [0, 0, -2.3], anchor: [P.third[0], P.third[1], -0.48] });
const cockPts = [[-2.85, -0.1], [-2.6, 0.3], [-1.75, -0.45], [-1.7, -1.0], [-2.05, -1.05]];
ex.part('cock', ex.group([
  slab(cockPts, 0.08, -0.47), ex.cyl(0.3, 0.08, { rot: [90, 0, 0], pos: [P.balance[0], P.balance[1], -0.47], mat: M.body }),
  jewel(P.balance[0], P.balance[1], -0.525), screw(-2.55, 0.0, -0.53),
  ex.box(0.6, 0.04, 0.03, { pos: [P.balance[0] + 0.28, P.balance[1] + 0.2, -0.535], rot: [0, 0, 35], mat: STEEL }),   // regulator index
  ex.box(0.06, 0.06, 0.18, { pos: [P.balance[0] + 0.38, P.balance[1] - 0.36, -0.42], mat: STEEL }),                   // hairspring stud
]), { explode: [0, 0, -3.6], anchor: [-2.3, 0.1, -0.5] });

// ---------- keyless works: ratchet wheel (30 teeth), crown wheel (28), click + spring ----------
const ratchet = ex.group([ex.gear(0.9, 30, 0.06, { rot: [90, 0, 0], depth: 0.09 }), screw(0, 0, -0.05, 0.12)], { pos: [P.barrel[0], P.barrel[1], Z.keyless] });
const crownWheel = ex.group([ex.gear(0.6, 28, 0.06, { rot: [90, 0, 0], depth: 0.06, hole: 0.4 }), ex.cyl(0.42, 0.05, { rot: [90, 0, 0], mat: STEEL }), screw(0, 0, -0.05, 0.09)],
  { pos: [P.crownWheel[0], P.crownWheel[1], Z.keyless] });
const clickPawl = ex.group([ex.box(0.4, 0.1, 0.05, { pos: [0.2, 0, 0], mat: STEEL }), screw(0, 0, -0.03, 0.06)], { pos: [-0.45, 2.15, Z.keyless] });
ex.part('ratchet', ratchet, { explode: [0, 0, -2.75], anchor: [0, 0.6, 0] });
ex.part('crownwheel', crownWheel, { explode: [0, 0, -2.75], anchor: [0, 0, 0] });
ex.part('click', ex.group([clickPawl, ex.tube([[-0.95, 2.6, Z.keyless], [-0.75, 2.5, Z.keyless], [-0.45, 2.3, Z.keyless], [-0.2, 2.2, Z.keyless]], 0.018, { mat: STEEL })]),
  { explode: [0, 0, -2.75], anchor: [-0.25, 2.15, Z.keyless] });

// ---------- watch time ----------
// rate: 1 = real time; 0.1 slow motion for the escapement + balance; 720× time-lapse for the hands.
const rateAt = t => {
  const slow = prog(t, 28.3, 29.3) - prog(t, 44.2, 45.2), fast = prog(t, 45.8, 46.8) - prog(t, 51.6, 52.6);
  return (1 - 0.9 * slow) * (1 + 719 * fast);
};
const DT = 0.002, NT = Math.ceil(73 / DT) + 2, TAU = new Float64Array(NT);
for (let i = 1; i < NT; i++) TAU[i] = TAU[i - 1] + rateAt((i - 0.5) * DT) * DT;
const tauOf = t => { const x = Math.max(0, t) / DT, i = Math.min(NT - 2, Math.floor(x)), f = x - i; return TAU[i] * (1 - f) + TAU[i + 1] * f; };
const AMP = 270, HZ = 2.5, DELTA = Math.asin(20 / AMP);          // balance amplitude, frequency, lift window
const beatsAt = t => {                                            // ticks so far (fractional during the 12° drop)
  const phi = 2 * Math.PI * HZ * tauOf(t), u = (phi + DELTA) / Math.PI, n = Math.floor(u);
  return n + ease.inOut(clamp01((u - n) * Math.PI / (2 * DELTA)));
};
const crownDeg = t => 1080 * prog(t, 13.0, 19.4);                 // three turns of the crown while winding
const ratchetDeg = t => crownDeg(t) * 0.3 * (0.12 / 0.6) * (0.6 / 0.9) * 2.2;

ex.on(t => {
  const tau = tauOf(t), bal = AMP * Math.sin(2 * Math.PI * HZ * tau), beats = beatsAt(t);
  balance.rotation.z = deg(bal);
  hair.rotation.z = deg(bal * 0.35); hair.scale.set(1 + bal / 270 * 0.03, 1 + bal / 270 * 0.03, 1);   // the hairspring breathes
  forkInner.rotation.z = deg(FORK_BASE + 9 * Math.tanh(bal / 12));
  escape.rotation.z = deg(beats * 12);                            // 12° per tick
  fourth.rotation.z = deg(-beats * 1.2);                          // 1 turn a minute
  third.rotation.z = deg(beats * 0.16);                           // 8 turns an hour
  center.rotation.z = deg(-beats * 0.02);                         // 1 turn an hour
  barrel.rotation.z = deg(beats * 0.02 * 12 / 90);                // ~1 turn per 7.5 h
  const rd = ratchetDeg(t);
  springGrp.rotation.z = deg(barrel.rotation.z * 57.3 - rd * 0.6);  // inner end wound by the ratchet
  ratchet.rotation.z = deg(-rd);
  crownWheel.rotation.z = deg(crownDeg(t) * 0.3);
  crownSpin.rotation.x = deg(-crownDeg(t));
  clickPawl.rotation.z = deg(-6 * (1 - ((rd / 12) % 1)) * (rd > 0 && rd < ratchetDeg(19.4) ? 1 : 0));
  // motion works + hands (start at 10:10:00)
  const cen = -beats * 0.02;
  cannon.rotation.z = deg(cen); minuteWheel.rotation.z = deg(-cen / 3); hourWheel.rotation.z = deg(cen / 12);
  hMin.rotation.z = deg(-60 + cen); hHour.rotation.z = deg(-305 + cen / 12); hSec.rotation.z = deg(-beats * 1.2);
});

// energy path: spring → train → escapement → balance
ex.flow({ points: [[P.barrel[0], P.barrel[1], -0.62], [0, 0, -0.62], [P.third[0], P.third[1], -0.62], [P.fourth[0], P.fourth[1], -0.62], [P.escape[0], P.escape[1], -0.62], [P.fork[0], P.fork[1], -0.62], [P.balance[0], P.balance[1], -0.62]],
  color: '#d8402f', count: 40, size: 0.035, speed: 0.35, show: [21.5, 27.8] });

// ---------- sound: every tick read off the same balance phase that moves the escapement ----------
ex.audio((a, ex) => {
  const u = t => (2 * Math.PI * HZ * tauOf(t) + DELTA) / Math.PI;
  a.room(0.01);
  a.crossings(u, 1, 2 * DELTA / Math.PI, { dt: 0.0005 }).forEach((t, i) => {
    const r = rateAt(t); if (r > 1.6 || ex._explode(t) > 0.05) return;
    const slow = r < 0.5;
    a.tick(t, { gain: slow ? 1.5 : 0.85, freq: i % 2 ? 2100 : 2600, pan: -0.2 });   // tick ... tock
    if (slow) a.tick(t + 0.016, { gain: 0.45, freq: 3400, pan: -0.2 });              // the drop onto the next tooth
  });
  a.hiss(45.9, 6.6, { freq: 3800, q: 2, gain: 0.03 });                               // time-lapse buzz
  a.crossings(ratchetDeg, 12, 0.5).forEach(t => a.tick(t, { gain: 0.75, freq: 3700, pan: 0.35 }));   // click over each ratchet tooth
});

// ---------- the script ----------
const BACK = ['caseback'];
ex.intro({
  kicker: 'Watchmaking', title: 'How does a <em>mechanical</em> watch work?',
  body: 'No battery. A coiled spring, a row of gears and a tiny wheel that swings back and forth.',
  dur: 5, camera: { pos: [3.5, 2.4, 15.5], target: [-2.7, 0, 0], drift: 2 },
});
ex.step({
  at: 5, title: 'The outside', kicker: 'anatomy',
  body: 'A steel case sealed by glass on both sides. One crown on the side winds the spring and sets the time.',
  camera: { pos: [10.5, 4.2, 11.5], target: [-2.3, 0, 0], drift: -2 },
  highlight: ['crown'],
  labels: [
    { part: 'crown', text: 'CROWN', note: 'winds the spring, sets the time', offset: [180, -160], hot: true },
    { part: 'crystal', text: 'CRYSTAL', note: 'sealed by a rubber gasket', offset: [-120, -200] },
    { part: 'case', text: 'LUGS + SPRING BARS', note: 'hold the strap', offset: [230, -60] },
  ],
});
ex.step({
  at: 12, title: 'Winding', kicker: 'power',
  body: 'Turning the crown winds a long flat spring inside the barrel. A small click stops it from unwinding.',
  camera: { pos: [-1.8, 4.2, -12.5], target: [2.5, 0.7, 0], drift: 1.5 },
  ghost: ['caseback', 'barrel-lid', 'bridges', 'ratchet'], highlight: ['crown', 'mainspring', 'click'],
  labels: [
    { part: 'mainspring', text: 'MAINSPRING', note: 'stores about two days of power', offset: [-60, -230], hot: true },
    { part: 'click', text: 'CLICK', note: 'lets the ratchet turn one way only', offset: [-220, -120] },
    { part: 'crownwheel', text: 'CROWN WHEEL', note: 'turns the crown\'s spin through 90°', offset: [230, 80] },
  ],
});
ex.step({
  at: 20, title: 'The gear train', kicker: 'gears',
  body: 'The spring turns the barrel. A chain of gears speeds it up into minutes and seconds.',
  camera: { pos: [-3.6, 3.2, -15.5], target: [2.9, -0.3, 0], drift: -1.5 },
  ghost: ['caseback', 'bridges', 'barrel-lid', 'cock'], highlight: ['center', 'fourth'],
  labels: [
    { part: 'center', text: 'CENTER WHEEL', note: 'one turn an hour: minute hand', offset: [-230, -170], hot: true },
    { part: 'fourth', text: 'FOURTH WHEEL', note: 'one turn a minute: seconds hand', offset: [-250, 120] },
    { part: 'barrel', text: 'BARREL', note: 'about one turn every 7½ hours', offset: [-180, -230] },
  ],
});
ex.step({
  at: 28, title: 'The escapement', kicker: 'tick',
  body: 'Left free, the gears would spin out in seconds. The pallet fork locks the escape wheel and lets it go one tooth at a time.',
  camera: { pos: [1.6, 0.4, -8.6], target: [1.1, -1.6, 0], drift: 1 },
  ghost: ['caseback', 'bridges', 'cock', 'jewels'], highlight: ['escape', 'fork'],
  labels: [
    { part: 'escape', text: 'ESCAPE WHEEL', note: '15 teeth, 12° per tick', offset: [-240, 130], hot: true },
    { part: 'fork', text: 'PALLET FORK', note: 'two ruby stones lock and release', offset: [-230, -160] },
    { part: 'balance', at: [Math.cos(deg(IMPULSE)) * 0.17, Math.sin(deg(IMPULSE)) * 0.17, 0.15], text: 'IMPULSE JEWEL', note: 'slowed down 10×', offset: [200, -150] },
  ],
});
ex.step({
  at: 36.5, title: 'The balance', kicker: 'heartbeat',
  body: 'The balance wheel swings back and forth. Its hairspring makes every swing take the same time: 5 ticks a second.',
  camera: { pos: [0.7, 1.4, -8.6], target: [0.3, -0.8, 0], drift: -1 },
  ghost: ['caseback', 'cock', 'bridges'], highlight: ['balance', 'hairspring'],
  labels: [
    { part: 'balance', text: 'BALANCE WHEEL', note: '16 screws trim its weight', offset: [-260, 120], hot: true },
    { part: 'hairspring', text: 'HAIRSPRING', note: 'thinner than a human hair', offset: [-220, -170] },
    { part: 'cock', at: [P.balance[0] + 0.5, P.balance[1] + 0.4, -0.54], text: 'REGULATOR', note: 'nudges the rate faster or slower', offset: [240, -120] },
  ],
});
ex.step({
  at: 45, title: 'The hands', kicker: 'time',
  body: 'Under the dial, three small gears cut the minute hand\'s speed by 12 for the hour hand. Sped up 720×.',
  camera: { pos: [3.2, 1.8, 10], target: [-1.9, 0.1, 0], drift: 1.5 },
  hide: ['dial'], ghost: ['crystal', 'plate'], highlight: ['motion'],
  labels: [
    { part: 'motion', at: [0, 0, 0.16], text: 'CANNON PINION', note: 'carries the minute hand', offset: [-250, 150], hot: true },
    { part: 'motion', at: [0.42, 0.42, 0.18], text: 'MINUTE WHEEL', note: '36 and 10 teeth', offset: [230, -150] },
    { part: 'motion', at: [-0.45, -0.1, 0.22], text: 'HOUR WHEEL', note: 'one turn every 12 hours', offset: [-230, -140] },
  ],
});
ex.step({
  at: 53, title: 'Every part: the front', kicker: 'exploded view',
  body: 'From the glass in: crystal, hands, dial, the gears under the dial, then the main plate everything is built on.',
  camera: { pos: [13.5, 6.5, 12], target: [-2.4, 0, 1.6], drift: 2 }, explode: 1,
  labels: [
    { part: 'crystal', text: 'CRYSTAL', note: 'glass dome', offset: [220, -60] },
    { part: 'hand-min', text: 'HANDS', note: 'hour, minute, small seconds', offset: [240, -20] },
    { part: 'dial', text: 'DIAL', note: '12 markers, 60 minute ticks', offset: [-240, -60] },
    { part: 'motion', text: 'MOTION WORKS', note: '12 : 1', offset: [240, 40] },
    { part: 'plate', text: 'MAIN PLATE', note: 'holds every pivot', offset: [-230, 80] },
  ],
});
ex.step({
  at: 59, title: 'Every part: the back', kicker: 'exploded view',
  body: 'Behind the plate: the spring, the gears, the escapement and balance, held in by bridges set with rubies.',
  camera: { pos: [12.5, 6, -13], target: [-2.4, -0.2, -1.8], drift: -2 }, explode: 1,
  labels: [
    { part: 'barrel', text: 'BARREL', note: 'mainspring inside', offset: [-230, -80] },
    { part: 'center', text: 'GEAR TRAIN', note: '4 wheels', offset: [230, -70] },
    { part: 'bridges', text: 'BRIDGES', note: 'hold the wheels upright', offset: [-240, 40] },
    { part: 'jewels', text: 'JEWELS', note: 'rubies: low-friction bearings', offset: [230, 60], hot: true },
    { part: 'balance', text: 'BALANCE', note: '2.5 swings a second', offset: [-220, 100] },
    { part: 'caseback', text: 'CASE BACK', note: 'glass window', offset: [220, 120] },
  ],
});
ex.outro({
  kicker: 'In short', title: 'A spring pushes.<br>A balance <em>counts</em>.',
  body: '432,000 ticks a day, all from winding the crown.',
  dur: 7, explode: 0, camera: { pos: [3.5, 2.4, 15.5], target: [-2.7, 0, 0], drift: 6 },
});
ex.start();
