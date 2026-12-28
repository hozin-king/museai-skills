// Example explainer: how a four-stroke engine works — built to fine detail. ~71 s.
// Pattern: 1) build every part and sub-part from primitives  2) on(t) drives the
// mechanism from t only (cam profile = valve lift, cam at half crank speed)
// 3) intro / steps / outro script camera, cards, labels, highlights, section cuts, explode.
import { Explainer, THREE, prog } from './engine/engine.js';

const ex = new Explainer({
  title: 'How does a four-stroke engine work?',
  kicker: 'Internal combustion',
  accent: '#d8402f',
  theme: 'paper',            // paper | blueprint | night
  duration: 74,
  tag: 'Single cylinder · overhead cam<br><b>4-stroke</b> · Otto cycle',
});
const M = ex.mat;
const deg = d => d * Math.PI / 180;

// ---------- key dimensions (world units) ----------
const R = 0.5, L = 1.6;            // crank throw, rod length (centre to centre)
const TOP = 2.6;                   // underside of the cylinder head
const CAMY = 3.65;                 // camshaft centre
const CHZ = 1.15;                  // timing-chain plane
const VZ = { in: -0.27, ex: 0.27 };// valve positions (z)
const LIFT = 0.2, BASE = 0.13;     // cam lift, cam base-circle radius

ex.shadow(3.6, -1.22, 0.2);

// ---------- crankcase (sectioned in the cutaway steps) ----------
const deck = (() => {          // top deck: plate with the cylinder bore cut out
  const s = new THREE.Shape([[-0.99, -0.66], [0.99, -0.66], [0.99, 0.66], [-0.99, 0.66]].map(p => new THREE.Vector2(...p)));
  const h = new THREE.Path(); h.absarc(0, 0, 0.6, 0, Math.PI * 2, true); s.holes.push(h);
  const g = new THREE.ExtrudeGeometry(s, { depth: 0.08, bevelEnabled: false, curveSegments: 48 }); g.rotateX(-Math.PI / 2);
  const m = new THREE.Mesh(g, M.body()); m.position.y = 0.8; return ex.ink(m);
})();
const crankcase = ex.part('crankcase', ex.group([
  deck,
  ex.box(0.08, 1.8, 1.32, { pos: [-0.95, -0.05, 0] }), ex.box(0.08, 1.8, 1.32, { pos: [0.95, -0.05, 0] }),
  ex.box(1.98, 1.8, 0.08, { pos: [0, -0.05, -0.62] }), ex.box(1.98, 1.8, 0.08, { pos: [0, -0.05, 0.62] }),
  ex.cyl(0.22, 0.2, { pos: [0, 0, -0.66], rot: [90, 0, 0] }), ex.cyl(0.22, 0.2, { pos: [0, 0, 0.66], rot: [90, 0, 0] }),   // main bearing bosses
  ex.rbox(2.12, 0.22, 1.44, 0.06, { pos: [0, -1.0, 0] }),                                                              // sump
  ...[-0.6, -0.3, 0, 0.3, 0.6].map(x => ex.box(0.04, 0.12, 1.3, { pos: [x, -1.17, 0] })),                               // sump fins
  ex.rbox(0.5, 0.1, 1.6, 0.03, { pos: [-0.75, -1.17, 0], mat: M.dark }), ex.rbox(0.5, 0.1, 1.6, 0.03, { pos: [0.75, -1.17, 0], mat: M.dark }), // feet
  ex.bolt(0.06, 0.12, { pos: [0.65, -1.11, 0.35], rot: [180, 0, 0] }),                                                 // drain plug
  ex.tube([[-0.8, 0.84, 0.4], [-0.8, 1.2, 0.42], [-0.86, 1.45, 0.45]], 0.035, { mat: M.metal }),                       // dipstick tube
  ex.torus(0.07, 0.018, { pos: [-0.88, 1.52, 0.45], mat: M.accent }),                                                  // dipstick handle
  ...[[-0.85, -0.55], [0, -0.55], [0.85, -0.55], [-0.85, 0.55], [0, 0.55], [0.85, 0.55]].map(([x, z]) => ex.hex(0.045, 0.04, { pos: [x, 0.9, z] })), // case bolts
]), { explode: [0, -2.7, 0], anchor: [0.95, -0.3, 0.3] });
const oil = new THREE.Mesh(new THREE.BoxGeometry(1.8, 0.32, 1.14), new THREE.MeshStandardMaterial({ color: '#b8862b', transparent: true, opacity: 0.55, roughness: 0.2 }));
oil.position.y = -0.74; oil.userData.noInk = true;
ex.part('oil', oil, { parent: 'crankcase' });

// ---------- crankshaft: journals, counterweighted webs, pin, sprocket ----------
const web = z => {
  const s = new THREE.Shape(); s.absarc(0, 0, 0.55, Math.PI * 1.12, Math.PI * 1.88, false); s.lineTo(0.2, R); s.absarc(0, R, 0.2, 0, Math.PI, false); s.closePath();
  const g = new THREE.ExtrudeGeometry(s, { depth: 0.1, bevelEnabled: false, curveSegments: 24 }); g.translate(0, 0, z - 0.05);
  return ex.ink(new THREE.Mesh(g, M.metal()));
};
const crank = ex.part('crank', ex.group([
  ex.cyl(0.11, 1.0, { pos: [0, 0, -0.75], rot: [90, 0, 0], mat: M.metal }),        // rear main journal
  ex.cyl(0.11, 1.05, { pos: [0, 0, 0.77], rot: [90, 0, 0], mat: M.metal }),        // front main journal
  web(0.2), web(-0.2),
  ex.cyl(0.09, 0.32, { pos: [0, R, 0], rot: [90, 0, 0], mat: M.metal }),           // crank pin
  ex.gear(0.22, 12, 0.08, { pos: [0, 0, CHZ], rot: [90, 0, 0], hole: 0.05 }),      // crank sprocket: 12 teeth
  ex.hex(0.07, 0.06, { pos: [0, 0, CHZ + 0.08], rot: [90, 0, 0] }),
]), { explode: [0, -1.1, 0], anchor: [0.35, -0.35, 0.2] });
const flywheel = ex.part('flywheel', ex.group([
  ex.gear(1.0, 64, 0.12, { rot: [90, 0, 0], hole: 0.12 }),                         // ring gear (starter motor meshes here)
  ex.cyl(0.78, 0.16, { rot: [90, 0, 0], mat: M.dark }),
  ex.cyl(0.22, 0.26, { rot: [90, 0, 0], mat: M.metal }),
  ex.around(6, 0.15, () => ex.hex(0.035, 0.05), { pos: [0, 0, 0.14], rot: [90, 0, 0] }),
], { pos: [0, 0, -1.3] }), { explode: [2.0, -1.1, -1.4], anchor: [0.62, 0.62, 0.1] });

// ---------- connecting rod: big end, cap bolts, I-beam, small end ----------
const rod = ex.part('rod', ex.group([
  ex.box(0.12, L - 0.32, 0.06, { pos: [0, L / 2, 0], mat: M.metal }),
  ex.box(0.03, L - 0.36, 0.1, { pos: [0.055, L / 2, 0], mat: M.metal }), ex.box(0.03, L - 0.36, 0.1, { pos: [-0.055, L / 2, 0], mat: M.metal }), // I-beam flanges
  ex.ring(0.1, 0.19, 0.16, { rot: [90, 0, 0], mat: M.metal }),                    // big end
  ex.box(0.46, 0.08, 0.16, { pos: [0, -0.15, 0], mat: M.metal }),                 // bearing cap
  ex.bolt(0.022, 0.3, { pos: [0.17, -0.2, 0] }), ex.bolt(0.022, 0.3, { pos: [-0.17, -0.2, 0] }),
  ex.ring(0.09, 0.15, 0.12, { pos: [0, L, 0], rot: [90, 0, 0], mat: M.metal }),   // small end
]), { explode: [2.7, 0.2, -1.8], anchor: [0, L * 0.3, 0.05] });

// ---------- piston: hollow skirt, 2 compression rings + oil ring, pin, circlips ----------
const piston = ex.part('piston', ex.group([
  ex.lathe([[0, 0.27], [0.42, 0.262], [0.53, 0.22], [0.53, -0.27], [0.48, -0.27], [0.48, 0.16], [0, 0.16]], { mat: M.metal }),
  ex.torus(0.532, 0.016, { pos: [0, 0.18, 0], rot: [90, 0, 0], mat: M.dark }),
  ex.torus(0.532, 0.016, { pos: [0, 0.11, 0], rot: [90, 0, 0], mat: M.dark }),
  ex.torus(0.532, 0.026, { pos: [0, 0.03, 0], rot: [90, 0, 0], mat: M.dark }),     // oil control ring
  ex.cyl(0.09, 0.92, { rot: [90, 0, 0], mat: M.metal }),                          // gudgeon pin
  ex.torus(0.075, 0.012, { pos: [0, 0, 0.46], mat: M.accent }), ex.torus(0.075, 0.012, { pos: [0, 0, -0.46], mat: M.accent }), // circlips
]), { explode: [2.7, 0.2, -1.8], anchor: [0.3, 0.27, 0.3] });

// ---------- cylinder: bore, cooling fins, base flange, studs ----------
const cylinder = ex.part('cylinder', ex.group([
  ex.ring(0.56, 0.74, TOP - 0.88, { pos: [0, (TOP + 0.88) / 2, 0] }),
  ex.fins(9, 0.74, 1.04, 0.04, 0.17, { pos: [0, 1.06, 0] }),
  ex.ring(0.56, 0.98, 0.08, { pos: [0, 0.92, 0] }),
  ex.around(4, 0.86, () => ex.bolt(0.04, 0.12, { pos: [0, 0.94, 0] }), { start: 45 }),
]), { explode: [0, 1.0, 0], anchor: [-1.04, 0.5, 0.2] });

// ---------- cylinder head: block, ports, head bolts, cam towers ----------
const head = ex.part('head', ex.group([
  ex.rbox(1.8, 0.4, 1.5, 0.06, { pos: [0, TOP + 0.2, 0] }),
  ex.tube([[-1.3, 2.97, VZ.in], [-0.85, 2.93, VZ.in], [-0.35, 2.8, VZ.in], [-0.06, 2.66, VZ.in]], 0.13),   // intake port
  ex.tube([[1.3, 2.97, VZ.ex], [0.85, 2.93, VZ.ex], [0.35, 2.8, VZ.ex], [0.06, 2.66, VZ.ex]], 0.13),       // exhaust port
  ...[[-0.72, -0.6], [0.72, -0.6], [-0.72, 0.6], [0.72, 0.6]].map(([x, z]) => ex.bolt(0.05, 0.42, { pos: [x, TOP, z] })), // head bolts
  ...[-0.6, 0.6].flatMap(z => [
    ex.box(0.3, 0.65, 0.2, { pos: [0, 3.0 + 0.325, z] }),                                  // cam tower
    ex.rbox(0.36, 0.12, 0.24, 0.025, { pos: [0, CAMY + 0.06, z] }),                         // bearing cap
    ex.hex(0.03, 0.04, { pos: [0.12, CAMY + 0.14, z] }), ex.hex(0.03, 0.04, { pos: [-0.12, CAMY + 0.14, z] }),
  ]),
]), { explode: [0, 2.5, 0], anchor: [-0.9, 2.8, 0.75] });

// ---------- valves (stem, head, retainer, bucket tappet) + springs ----------
const valve = z => ex.group([
  ex.cyl(0.17, 0.05, { r2: 0.05, mat: M.metal }),                                 // valve head (tulip)
  ex.cyl(0.035, 0.95, { pos: [0, 0.475, 0], mat: M.metal }),                      // stem
  ex.cyl(0.13, 0.04, { pos: [0, 0.76, 0], mat: M.metal }),                        // spring retainer
  ex.cyl(0.13, 0.12, { pos: [0, 0.89, 0], mat: M.dark }),                         // bucket tappet
], { pos: [0, TOP - 0.03, z] });
const vIn = ex.part('intake', valve(VZ.in), { explode: [0, 3.4, -0.35], anchor: [0, 0.03, 0] });
const vEx = ex.part('exhaust', valve(VZ.ex), { explode: [0, 3.4, 0.35], anchor: [0, 0.03, 0] });
const SPRING_H = 0.31;
const sIn = ex.part('spring-in', ex.spring(0.1, SPRING_H, 6, 0.016, { pos: [0, 3.0, VZ.in] }), { explode: [0, 3.9, -0.35], anchor: [0.1, 0.15, 0] });
const sEx = ex.part('spring-ex', ex.spring(0.1, SPRING_H, 6, 0.016, { pos: [0, 3.0, VZ.ex] }), { explode: [0, 3.9, 0.35], anchor: [0.1, 0.15, 0] });

// ---------- camshaft: shaft, two lobes, 24-tooth sprocket ----------
const lobeIn = ex.cam(BASE, LIFT, 0.14, { pos: [0, 0, VZ.in], hole: 0.05 });
const lobeEx = ex.cam(BASE, LIFT, 0.14, { pos: [0, 0, VZ.ex], hole: 0.05 });
lobeIn.rotation.z = deg(-45);   // peak points down at crank 90° (mid intake)
lobeEx.rotation.z = deg(225);   // peak points down at crank 630° (mid exhaust)
const cam = ex.part('camshaft', ex.group([
  ex.cyl(0.07, 1.95, { pos: [0, 0, 0.27], rot: [90, 0, 0], mat: M.metal }),
  lobeIn, lobeEx,
  ex.gear(0.44, 24, 0.08, { pos: [0, 0, CHZ], rot: [90, 0, 0], hole: 0.07 }),      // cam sprocket: 24 teeth
  ex.hex(0.08, 0.06, { pos: [0, 0, CHZ + 0.08], rot: [90, 0, 0] }),
], { pos: [0, CAMY, 0] }), { explode: [0, 4.6, 0], anchor: [0, 0, VZ.in] });

// ---------- timing chain: links run on a hull around both sprockets ----------
const lp = ex.loop([{ c: [0, 0], r: 0.25 }, { c: [0, CAMY], r: 0.47 }], CHZ);
const links = ex.chain(lp.curve, 112, { link: [0.072, 0.045, 0.1] });
ex.part('chain', ex.group([
  links,
  ex.rbox(0.07, 2.2, 0.08, 0.02, { pos: [0.58, 1.8, CHZ], rot: [0, 0, -3.5], mat: M.dark }),   // tensioner blade
  ex.bolt(0.03, 0.1, { pos: [0.6, 0.75, CHZ], rot: [-90, 0, 0] }),
  ex.rbox(0.06, 2.0, 0.08, 0.02, { pos: [-0.42, 1.85, CHZ], rot: [0, 0, 3.6], mat: M.dark }),   // guide rail
]), { explode: [-2.2, 0.6, 1.2], anchor: [0.36, 1.3, CHZ] });

// ---------- spark plug: thread, hex, ribbed insulator, terminal, ground electrode, lead, coil ----------
const ceramic = () => M.color('#f4f2ec');
ex.part('spark', ex.group([
  ex.cyl(0.012, 0.06, { pos: [0, -0.05, 0], mat: M.metal }),                       // centre electrode
  ex.box(0.02, 0.06, 0.02, { pos: [0.035, -0.06, 0], mat: M.metal }),              // ground electrode
  ex.cyl(0.065, 0.22, { pos: [0, 0.09, 0], mat: M.metal }),                        // threaded body
  ...[0, 1, 2, 3, 4, 5].map(i => ex.torus(0.066, 0.01, { pos: [0, 0.01 + i * 0.035, 0], rot: [90, 0, 0], mat: M.metal, seg: 24 })),
  ex.hex(0.11, 0.1, { pos: [0, 0.25, 0] }),
  ex.lathe([[0.075, 0.3], [0.07, 0.62], [0.035, 0.66], [0.03, 0.7]], { mat: ceramic }), // ceramic insulator
  ...[0, 1, 2, 3].map(i => ex.torus(0.074, 0.008, { pos: [0, 0.4 + i * 0.05, 0], rot: [90, 0, 0], mat: ceramic, seg: 24 })),
  ex.cyl(0.03, 0.08, { pos: [0, 0.74, 0], mat: M.dark }),                          // terminal nut
], { pos: [0.44, TOP + 0.02, 0], rot: [0, 0, -20] }), { explode: [1.6, 3.6, -0.6], anchor: [0, 0.5, 0] });
ex.part('ignition', ex.group([
  ex.tube([[0.72, 3.33, 0], [0.98, 3.58, -0.08], [1.25, 3.62, -0.4], [1.36, 3.48, -0.62]], 0.03, { mat: M.dark }),   // HT lead
  ex.rbox(0.34, 0.5, 0.3, 0.04, { pos: [1.4, 3.3, -0.72], mat: M.dark }),                                              // ignition coil
  ex.box(0.2, 0.06, 0.02, { pos: [1.4, 3.3, -0.555], mat: M.accent }),
]), { explode: [1.6, 3.6, -0.6], anchor: [1.4, 3.3, -0.57] });

// ---------- intake: carburettor (throttle butterfly, float bowl, jet) + pleated air filter ----------
const filter = ex.group([
  ex.cyl(0.38, 0.03, { pos: [0, 0.2, 0], mat: M.dark }), ex.cyl(0.38, 0.03, { pos: [0, -0.2, 0], mat: M.dark }),
  ex.around(30, 0.33, () => ex.box(0.08, 0.37, 0.025), { face: true }),           // pleats
  ex.cyl(0.25, 0.38, { mat: M.dark }),
], { pos: [-2.15, 2.97, VZ.in], rot: [0, 0, 90] });
const butterfly = ex.cyl(0.14, 0.012, { mat: M.accent });
const throttle = ex.group([butterfly], { pos: [-1.5, 2.97, VZ.in], rot: [0, 0, 20] });
ex.part('carb', ex.group([
  ex.cyl(0.16, 0.5, { pos: [-1.6, 2.97, VZ.in], rot: [0, 0, 90], open: true, mat: M.metal }),          // venturi body
  throttle,                                                                                              // throttle plate
  ex.cyl(0.015, 0.36, { pos: [-1.5, 2.97, VZ.in], rot: [90, 0, 0], mat: M.metal }),                    // throttle spindle
  ex.rbox(0.34, 0.3, 0.32, 0.05, { pos: [-1.62, 2.66, VZ.in], mat: M.metal }),                          // float bowl
  ex.cyl(0.02, 0.2, { pos: [-1.65, 2.86, VZ.in], mat: M.dark }),                                        // main jet
  ex.ring(0.13, 0.2, 0.06, { pos: [-1.33, 2.97, VZ.in], rot: [0, 0, 90], mat: M.dark }),               // manifold flange
  filter,
]), { explode: [-1.6, 2.6, 0.8], anchor: [-1.6, 2.97, VZ.in] });

// ---------- exhaust: flange, header pipe, muffler, tailpipe ----------
ex.part('muffler', ex.group([
  ex.ring(0.13, 0.22, 0.06, { pos: [1.33, 2.97, VZ.ex], rot: [0, 0, 90], mat: M.dark }),
  ex.hex(0.04, 0.05, { pos: [1.37, 3.14, VZ.ex], rot: [0, 0, 90] }), ex.hex(0.04, 0.05, { pos: [1.37, 2.8, VZ.ex], rot: [0, 0, 90] }),
  ex.tube([[1.33, 2.97, VZ.ex], [1.8, 2.85, 0.32], [2.08, 2.25, 0.36], [2.12, 1.65, 0.36]], 0.12, { mat: M.metal }),
  ex.lathe([[0, 1.62], [0.22, 1.62], [0.3, 1.5], [0.3, 0.5], [0.22, 0.38], [0, 0.38]], { pos: [2.12, 0, 0.36] }),
  ...[0.75, 1.0, 1.25].map(y => ex.ring(0.295, 0.315, 0.035, { pos: [2.12, y, 0.36], mat: M.dark })),   // clamp bands
  ex.tube([[2.12, 0.4, 0.36], [2.12, 0.18, 0.36], [2.3, 0.02, 0.36], [2.62, -0.04, 0.36]], 0.07, { mat: M.metal }),
]), { explode: [1.4, 3.6, 1.4], anchor: [2.42, 1.0, 0.36] });

// ---------- gas charge + spark flash (not parts: coloured by the cycle) ----------
const chargeMat = new THREE.MeshBasicMaterial({ color: '#6aa7d8', transparent: true, opacity: 0.35, depthWrite: false });
const charge = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 1, 48), chargeMat); charge.renderOrder = 2; ex.root.add(charge);
const flash = new THREE.Mesh(new THREE.SphereGeometry(0.3, 24, 12), new THREE.MeshBasicMaterial({ color: '#ffb02e', transparent: true, depthWrite: false })); ex.root.add(flash);

// ---------- flows ----------
ex.flow({ points: [[-2.55, 2.97, VZ.in], [-1.9, 2.97, VZ.in], [-1.2, 2.96, VZ.in], [-0.5, 2.83, VZ.in], [-0.12, 2.6, VZ.in], [0, 2.2, -0.1], [0, 1.7, 0]], color: '#3f86c6', count: 70, size: 0.04, speed: 0.45, show: [31.2, 36.6] });
ex.flow({ points: [[0, 1.8, 0], [0.05, 2.35, 0.15], [0.12, 2.62, VZ.ex], [0.5, 2.83, VZ.ex], [1.3, 2.97, VZ.ex], [1.85, 2.8, 0.33], [2.1, 2.1, 0.36], [2.12, 1.0, 0.36], [2.12, 0.25, 0.36], [2.62, -0.04, 0.36]], color: '#6b665c', count: 80, size: 0.045, speed: 0.4, show: [52.2, 57.6] });

// ---------- the mechanism, driven only by t ----------
const T = { block: 5, inside: 13, valves: 21, intake: 30, comp: 37, power: 44, exhaust: 51, parts: 58, bottom: 63, outro: 69 };
const STROKES = [T.intake, T.comp, T.power, T.exhaust, T.parts];
function crankDeg(t) {
  if (t < T.inside + 0.5) return 0;
  if (t < T.valves) return 720 * prog(t, T.inside + 0.5, T.valves - 0.3);           // one slow cycle to show it moving
  if (t < T.intake) return 720 + 720 * prog(t, T.valves + 0.6, T.intake - 0.4);    // another, watching the valvetrain
  for (let k = 0; k < 4; k++) if (t < STROKES[k + 1]) return 1440 + k * 180 + 180 * prog(t, STROKES[k] + 0.9, STROKES[k + 1] - 0.7);
  const t2 = t - T.parts, fast = t > T.outro ? 300 * Math.pow(t - T.outro, 2) : 0;
  return 2160 + 60 * t2 + fast;
}
// valve lift taken from the same cam profile the lobe is built with
const camLift = (phi, mid) => { const d = ((phi - mid) % 720 + 1080) % 720 - 360, psi = d / 2; return Math.abs(psi) < 45 ? LIFT * Math.cos(psi / 45 * Math.PI / 2) ** 2 : 0; };
const ccol = { in: new THREE.Color('#6aa7d8'), hot: new THREE.Color('#f0b54a'), burn: new THREE.Color('#e2552f'), out: new THREE.Color('#8c877c') };
ex.on(t => {
  const cd = crankDeg(t), th = deg(cd), phi = ((cd % 720) + 720) % 720;
  crank.rotation.z = -th; flywheel.rotation.z = -th;
  cam.rotation.z = -th / 2;                                   // half crank speed (12 → 24 teeth)
  links.update(-th * 0.25);
  const px = R * Math.sin(th), py = R * Math.cos(th), yp = py + Math.sqrt(L * L - px * px);
  piston.position.y += yp;
  rod.position.x += px; rod.position.y += py; rod.rotation.z = Math.asin(px / L);
  const li = camLift(phi, 90), le = camLift(phi, 630);
  vIn.position.y -= li; vEx.position.y -= le;
  sIn.scale.y = (SPRING_H - li) / SPRING_H; sEx.scale.y = (SPRING_H - le) / SPRING_H;
  throttle.rotation.z = deg(20 + (t > T.outro ? 55 * prog(t, T.outro, T.outro + 1.5) : 0));   // throttle opens as it revs
  const crown = yp + 0.27, exploded = ex._explode(t) > 0.05;
  charge.visible = !exploded; charge.scale.y = Math.max(0.01, TOP - crown); charge.position.y = (TOP + crown) / 2;
  let c, op = 0.35;
  if (phi < 180) c = ccol.in;
  else if (phi < 360) c = ccol.in.clone().lerp(ccol.hot, (phi - 180) / 180), op = 0.35 + 0.2 * (phi - 180) / 180;
  else if (phi < 540) c = ccol.burn.clone().lerp(ccol.out, (phi - 360) / 180), op = 0.6 - 0.25 * (phi - 360) / 180;
  else c = ccol.out, op = 0.3 * (1 - (phi - 540) / 180) + 0.08;
  chargeMat.color.copy(c); chargeMat.opacity = op;
  const f = Math.exp(-(((phi - 356) / 12) ** 2));
  flash.visible = f > 0.01 && !exploded; flash.position.set(0.36, TOP - 0.12, 0); flash.scale.setScalar(0.25 + 0.8 * f); flash.material.opacity = f * 0.75;
});

// ---------- the soundtrack, locked to the same crank angle ----------
// Every sound time is read off crankDeg(t), so the bang lands on the spark frame,
// the hiss lasts exactly as long as the valve is open, ticks fire as valves seat.
ex.audio((a, ex) => {
  const cd = crankDeg;
  const together = (t, t2 = t) => [t, (t + t2) / 2, t2].every(x => ex._explode(x) < 0.05);   // no gas sounds while the engine is pulled apart
  const pair = (opens, shuts) => opens.map(o => [o, shuts.find(s => s > o)]).filter(p => p[1] != null);
  a.room(0.012);
  // mechanical whir + chain rattle, following crank speed (rev/s)
  a.whir(t => a.rate(cd, t) / 360, { base: 38, perRev: 24, gain: 0.09, rattle: 0.035, rattleFreq: 2600, full: 8 });
  // spark just before top dead centre, then the burn
  for (const t of a.crossings(cd, 720, 356)) if (together(t)) a.snap(t, { pan: 0.15 });
  for (const t of a.crossings(cd, 720, 362)) if (together(t)) a.bang(t, { gain: 1 });
  // intake: air rushes in while the valve is open (0°→180°), valve ticks shut
  for (const [o, c] of pair(a.crossings(cd, 720, 0.5), a.crossings(cd, 720, 180))) {
    if (together(o, c)) a.hiss(o, c - o, { freq: 1300, gain: c - o > 1 ? 0.13 : 0.2, pan: -0.35 });
    a.tick(c, { pan: -0.25 });
  }
  // exhaust: blowdown pop as the valve cracks open (540°), hiss out, tick shut (720°)
  for (const [o, c] of pair(a.crossings(cd, 720, 540), a.crossings(cd, 720, 719.5))) {
    if (together(o, c)) { a.pop(o, { gain: 0.8, pan: 0.35 }); a.hiss(o, c - o, { freq: 700, q: 0.6, gain: c - o > 1 ? 0.14 : 0.2, pan: 0.35 }); }
    a.tick(c, { pan: 0.25 });
  }
});

// ---------- the script ----------
const CUT = ['crankcase', 'cylinder', 'head', 'oil'];
const CUTC = [...CUT, 'chain'];   // the cut also removes the chain (it runs in front of the bore)
ex.intro({
  kicker: 'Internal combustion', title: 'How does a <em>four-stroke</em> engine work?',
  body: 'A single-cylinder engine, built part by part. Four strokes, two turns of the crank, one bang.',
  dur: 5, camera: { pos: [8.5, 5.0, 11.5], target: [-2.4, 1.3, 0], drift: 3 },
});
ex.step({
  at: T.block, title: 'The outside', kicker: 'anatomy',
  body: 'Fins pull heat out of the cylinder. Four long bolts clamp the head down against the pressure of every bang.',
  camera: { pos: [6.2, 4.6, 8.4], target: [-1.6, 1.7, 0], drift: -2 },
  highlight: ['cylinder'],
  labels: [
    { part: 'cylinder', text: 'COOLING FINS', note: '9 fins, more surface for the air to carry heat away', offset: [-260, 150], hot: true },
    { part: 'head', at: [0.72, 3.05, 0.6], text: 'HEAD BOLTS', note: '4 bolts clamp the head to the cylinder', offset: [250, -120] },
    { part: 'crankcase', at: [0.65, -1.17, 0.35], text: 'SUMP + DRAIN PLUG', note: 'holds the oil that splashes onto the parts', offset: [270, 40] },
  ],
});
ex.step({
  at: T.inside, title: 'The inside', kicker: 'cutaway',
  body: 'Cut it open. A piston slides in the cylinder, a rod links it to the crankshaft, and up-and-down becomes round-and-round.',
  camera: { pos: [5.6, 4.2, 9.8], target: [-1.7, 1.3, 0], drift: 2 },
  section: CUTC, highlight: ['piston', 'rod'],
  labels: [
    { part: 'piston', text: 'PISTON', note: '2 compression rings seal, 1 oil ring scrapes', offset: [330, -170], hot: true },
    { part: 'rod', text: 'CONNECTING ROD', note: 'bolted cap clamps the crank pin', offset: [330, -10] },
    { part: 'crank', text: 'CRANKSHAFT', note: 'counterweights balance the piston', offset: [280, 90] },
  ],
});
ex.step({
  at: T.valves, title: 'Valve timing', kicker: 'valvetrain',
  body: 'A chain drives the camshaft. Its sprocket has twice the teeth, so the cam turns once for every two crank turns.',
  camera: { pos: [3.4, 5.4, 7.2], target: [-0.9, 2.6, 0.4], drift: -1.5 },
  section: CUT, highlight: ['camshaft', 'chain'],
  labels: [
    { part: 'camshaft', at: [0, 0, VZ.ex], text: 'CAM LOBE', note: 'pushes the valve open', offset: [-300, -100], hot: true },
    { part: 'spring-ex', text: 'VALVE SPRING', note: 'snaps the valve shut again', offset: [-330, 60] },
    { part: 'chain', text: 'TIMING CHAIN', note: '12 teeth on the crank, 24 on the cam', offset: [260, 40] },
  ],
});
ex.step({
  at: T.intake, title: 'Intake', kicker: 'suck',
  body: 'The piston slides down. The intake valve opens and air, mixed with fuel by the carburettor, rushes in.',
  camera: { pos: [-3.6, 4.4, 8.2], target: [-2.0, 2.2, 0], drift: 1.5 },
  section: CUTC, highlight: ['intake', 'carb'],
  labels: [
    { part: 'carb', at: [-1.5, 2.97, VZ.in], text: 'THROTTLE PLATE', note: 'more air in = more power', offset: [-160, -170], hot: true },
    { part: 'intake', text: 'INTAKE VALVE', note: 'open', offset: [250, -150] },
    { part: 'piston', text: 'PISTON ↓', offset: [260, 60] },
  ],
});
ex.step({
  at: T.comp, title: 'Compression', kicker: 'squeeze',
  body: 'Both valves shut. The piston rises and squeezes the mixture into about a tenth of the space, and it heats up.',
  camera: { pos: [1.6, 2.8, 7.4], target: [-1.2, 2.0, 0], drift: -1.5 },
  section: CUTC, highlight: ['piston'],
  labels: [
    { part: 'piston', text: 'PISTON ↑', note: 'rings stop the gas leaking past', offset: [280, 60], hot: true },
    { at: [0, TOP - 0.12, 0], text: 'MIXTURE', note: 'about 10 : 1 compression', offset: [280, -180] },
  ],
});
ex.step({
  at: T.power, title: 'Power', kicker: 'bang',
  body: 'Just before the top, the plug sparks. The burning gas expands and drives the piston down. Only this stroke makes power.',
  camera: { pos: [4.6, 4.8, 7.4], target: [-1.2, 2.0, 0], drift: 1.5 },
  section: CUTC, highlight: ['spark', 'rod'],
  labels: [
    { part: 'spark', text: 'SPARK PLUG', note: 'spark jumps the tiny electrode gap', offset: [240, -170], hot: true },
    { part: 'ignition', text: 'IGNITION COIL', note: 'turns 12 V into thousands of volts', offset: [200, -60] },
    { part: 'rod', text: 'CONNECTING ROD', note: 'pushes the crank round', offset: [280, 90] },
  ],
});
ex.step({
  at: T.exhaust, title: 'Exhaust', kicker: 'blow',
  body: 'The exhaust valve opens. The rising piston pushes the burnt gas out through the muffler. Then it all starts again.',
  camera: { pos: [6.4, 3.8, 7.6], target: [-0.6, 1.6, 0], drift: -1.5 },
  section: CUTC, highlight: ['exhaust', 'muffler'],
  labels: [
    { part: 'exhaust', text: 'EXHAUST VALVE', note: 'open', offset: [300, -210], hot: true },
    { part: 'muffler', text: 'MUFFLER', note: 'chambers soak up the pressure pulses', offset: [200, 40] },
  ],
});
ex.step({
  at: T.parts, title: 'Every part: the top', kicker: 'exploded view',
  body: 'Head, valvetrain and ignition, pulled apart. Each valve is held shut by its spring until a cam lobe pushes it open.',
  camera: { pos: [7.0, 8.6, 15.5], target: [-2.9, 4.4, 0.9], drift: 2 }, explode: 1,
  labels: [
    { part: 'camshaft', text: 'CAMSHAFT', note: '2 lobes, 24-tooth sprocket', offset: [-260, -90] },
    { part: 'spring-in', text: 'VALVE SPRINGS', note: 'one per valve', offset: [-260, -30] },
    { part: 'intake', text: 'VALVES', note: 'intake (in) and exhaust (out)', offset: [-280, 120] },
    { part: 'spark', text: 'SPARK PLUG + COIL', note: 'ceramic insulator, steel thread', offset: [140, -150], hot: true },
    { part: 'head', text: 'CYLINDER HEAD', note: 'ports, 4 bolts, cam towers', offset: [260, 90] },
    { part: 'carb', text: 'CARBURETTOR + FILTER', note: 'meters fuel into the air', offset: [-40, 190] },
  ],
});
ex.step({
  at: T.bottom, title: 'Every part: the bottom', kicker: 'exploded view',
  body: 'The heavy flywheel stores energy from each power stroke and carries the engine through the other three.',
  camera: { pos: [8.6, 4.2, 15.5], target: [-2.5, -0.4, 0.9], drift: -2 }, explode: 1,
  labels: [
    { part: 'cylinder', text: 'CYLINDER', note: 'finned, 4 base studs', offset: [270, -40] },
    { part: 'piston', text: 'PISTON + ROD', note: '3 rings, pin, circlips, cap bolts', offset: [250, -110] },
    { part: 'crank', text: 'CRANKSHAFT', note: 'counterweights, 12-tooth sprocket', offset: [-300, 40] },
    { part: 'flywheel', text: 'FLYWHEEL', note: '64-tooth ring gear for the starter', offset: [260, 60], hot: true },
    { part: 'crankcase', text: 'CRANKCASE + SUMP', note: 'oil, dipstick, drain plug', offset: [-280, 70] },
    { part: 'chain', text: 'TIMING CHAIN', note: 'tensioner + guide rail', offset: [-230, 160] },
  ],
});
ex.outro({
  kicker: 'In short', title: 'Suck. Squeeze.<br><em>Bang.</em> Blow.',
  body: 'Two turns of the crank, one turn of the cam, one power stroke.',
  dur: 5, explode: 0, camera: { pos: [8.0, 4.6, 11.0], target: [-2.2, 1.4, 0], drift: 8 },
});
ex.start();
