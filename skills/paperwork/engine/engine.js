// Paperwork engine — ink-on-paper 3D explainers built from code.
// One scene.js per explainer imports this, builds parts from primitives,
// declares steps, and the engine handles camera, labels, cards, highlights,
// explode/ghost, flow particles, live playback and frame-exact rendering.
import * as THREE from './three.module.js';
export { THREE };

// Dosis adaptation: stage size from ?w=&h= (render.mjs passes --size), so
// vertical Shorts (720x1280) render natively instead of a cropped 16:9 stage.
const _qs = typeof location !== 'undefined' ? new URLSearchParams(location.search) : new URLSearchParams();
const W = Math.max(320, +_qs.get('w') || 1920), H = Math.max(320, +_qs.get('h') || 1080);
const PORTRAIT = H > W;

// ---------- easing / timing helpers ----------
export const ease = {
  linear: x => x,
  inOut: x => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
  out: x => 1 - Math.pow(1 - x, 3),
  in: x => x * x * x,
};
export const clamp01 = x => Math.max(0, Math.min(1, x));
/** 0→1 over [a, a+fi], 1 until b-fo, →0 at b. Smooth. */
export function window01(t, a, b, fi = 0.5, fo = 0.5) {
  if (t < a || t > b) return 0;
  const up = fi > 0 ? ease.inOut(clamp01((t - a) / fi)) : 1;
  const dn = fo > 0 ? ease.inOut(clamp01((b - t) / fo)) : 1;
  return Math.min(up, dn);
}
/** 0→1 progress of t through [a,b], eased. */
export const prog = (t, a, b, e = ease.inOut) => e(clamp01((t - a) / (b - a)));

// ---------- styles ----------
const THEMES = {
  paper: { bg: '#f3efe6', grid: 'rgba(60,50,30,0.07)', grid2: 'rgba(60,50,30,0.13)', ink: '#1b1a17', body: '#e9e5dc', metal: '#c9c6bf', dark: '#55534e', text: '#1b1a17', sub: '#5d5a52', card: 'rgba(250,248,243,0.94)' },
  blueprint: { bg: '#0f2a4a', grid: 'rgba(160,200,255,0.08)', grid2: 'rgba(160,200,255,0.16)', ink: '#d8e8ff', body: '#1d4270', metal: '#2a5688', dark: '#0b1f38', text: '#eaf2ff', sub: '#a9c2e6', card: 'rgba(12,34,62,0.92)' },
  night: { bg: '#111214', grid: 'rgba(255,255,255,0.04)', grid2: 'rgba(255,255,255,0.08)', ink: '#e8e6e1', body: '#2a2b2e', metal: '#4a4b4f', dark: '#1a1b1d', text: '#f2f0eb', sub: '#a3a09a', card: 'rgba(24,25,28,0.92)' },
};

function css(th, accent) {
  return `
  html,body{margin:0;height:100%;background:${th.bg};overflow:hidden}
  #x3-wrap{position:fixed;inset:0;display:flex;align-items:center;justify-content:center}
  #x3-stage{position:relative;width:${W}px;height:${H}px;flex:none;transform-origin:center;overflow:hidden;
    background-color:${th.bg};
    background-image:linear-gradient(${th.grid2} 1px,transparent 1px),linear-gradient(90deg,${th.grid2} 1px,transparent 1px),
      linear-gradient(${th.grid} 1px,transparent 1px),linear-gradient(90deg,${th.grid} 1px,transparent 1px);
    background-size:200px 200px,200px 200px,40px 40px,40px 40px;background-position:-1px -1px}
  #x3-stage canvas{position:absolute;inset:0;width:${W}px;height:${H}px}
  #x3-ov{position:absolute;inset:0;pointer-events:none;font-family:'Inter','Segoe UI',system-ui,sans-serif;color:${th.text}}
  #x3-ov svg{position:absolute;inset:0;overflow:visible}
  .x3-card{position:absolute;left:72px;top:72px;max-width:620px;background:${th.card};border:1.5px solid ${th.ink};
    padding:30px 36px 32px;box-shadow:8px 8px 0 ${th.ink}1a;opacity:0}
  .x3-card .k{font:600 19px/1 'JetBrains Mono',Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:${accent};margin-bottom:16px}
  .x3-card h1{font:400 64px/1.04 'Iowan Old Style','Palatino Linotype',Georgia,serif;margin:0;letter-spacing:-.01em}
  .x3-card h1 em{font-style:italic;color:${accent}}
  .x3-card h2{font:400 52px/1.05 'Iowan Old Style','Palatino Linotype',Georgia,serif;margin:0}
  .x3-card p{font:400 24px/1.45 'Inter','Segoe UI',sans-serif;color:${th.sub};margin:16px 0 0}
  .x3-card .n{font:500 22px/1 'JetBrains Mono',Consolas,monospace;color:${accent};margin-bottom:12px}
  .x3-lab{position:absolute;white-space:nowrap;font:600 20px/1 'JetBrains Mono',Consolas,monospace;letter-spacing:.04em;
    background:${th.card};border:1.5px solid ${th.ink};padding:9px 13px;opacity:0;transform:translate(-50%,-50%)}
  .x3-lab small{display:block;font:400 16px/1.3 'Inter','Segoe UI',sans-serif;letter-spacing:0;color:${th.sub};margin-top:5px;white-space:normal;width:max-content;max-width:300px}
  .x3-lab.hot{border-color:${accent};color:${accent}}
  .x3-tag{position:absolute;right:72px;top:72px;font:500 18px/1.5 'JetBrains Mono',Consolas,monospace;text-align:right;color:${th.sub};letter-spacing:.08em;text-transform:uppercase}
  .x3-tag b{color:${th.text};font-weight:600}
  .x3-bar{position:absolute;left:72px;right:72px;bottom:56px;height:2px;background:${th.ink}26}
  .x3-bar i{position:absolute;left:0;top:0;bottom:0;background:${accent}}
  .x3-bar u{position:absolute;top:-5px;width:2px;height:12px;background:${th.ink}66}
  .x3-tc{position:absolute;right:72px;bottom:76px;font:500 17px/1 'JetBrains Mono',Consolas,monospace;color:${th.sub};letter-spacing:.06em}
  .x3-step{position:absolute;left:72px;bottom:76px;font:500 17px/1 'JetBrains Mono',Consolas,monospace;color:${th.sub};letter-spacing:.1em;text-transform:uppercase}
  .x3-credit{position:absolute;right:72px;bottom:24px;font:500 14px/1 'JetBrains Mono',Consolas,monospace;color:${th.sub};opacity:.7}
  .x3-ref{position:absolute;left:72px;bottom:112px;width:440px;background:${th.card};border:1.5px solid ${th.ink};padding:14px 14px 12px;opacity:0;box-shadow:8px 8px 0 ${th.ink}1a}
  .x3-ref .k{font:600 15px/1 'JetBrains Mono',Consolas,monospace;letter-spacing:.14em;text-transform:uppercase;color:${accent};margin:2px 0 10px}
  .x3-ref .ph{position:relative;height:250px;background:${th.bg};border:1px solid ${th.ink}33;overflow:hidden}
  .x3-ref img{width:100%;height:100%;object-fit:cover;display:block;filter:saturate(.85) contrast(1.02)}
  .x3-ref .mk{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border:3px solid ${accent};border-radius:50%;box-shadow:0 0 0 3px #fff8}
  .x3-ref .cap{font:500 17px/1.35 'Inter','Segoe UI',sans-serif;color:${th.text};margin-top:10px}
  .x3-ref .cr{font:400 12px/1.3 'Inter','Segoe UI',sans-serif;color:${th.sub};margin-top:4px}
  ${PORTRAIT ? `.x3-card{left:36px;right:36px;top:36px;max-width:none;padding:24px 28px 26px}
  .x3-card h1{font-size:52px}.x3-card h2{font-size:44px}.x3-card p{font-size:23px}
  .x3-tag{display:none}.x3-bar{left:36px;right:36px;bottom:44px}
  .x3-step{left:36px;bottom:64px}.x3-tc{right:36px;bottom:64px}.x3-credit{right:36px}
  .x3-ref{left:36px;right:36px;width:auto;bottom:100px}` : ''}
  #x3-hint{position:fixed;left:16px;bottom:12px;font:12px/1.4 Consolas,monospace;color:${th.sub};opacity:.8}
  `;
}

const fmt = s => { s = Math.max(0, Math.floor(s)); return String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); };

// ---------- the Explainer ----------
export class Explainer {
  constructor(o = {}) {
    this.o = Object.assign({ title: 'How does it work?', kicker: '', accent: '#d8402f', theme: 'paper', duration: 36, tag: '', credit: '', fov: 32, edges: 20 }, o);
    this.th = THEMES[this.o.theme] || THEMES.paper;
    this.accent = new THREE.Color(this.o.accent);
    this.parts = new Map();
    this.steps = [];
    this.keys = [];        // camera keys
    this.xkeys = [];       // explode keys
    this.flows = [];
    this.updaters = [];
    this.labels = [];
    this.cards = [];
    this.t = 0;
    this.render = new URLSearchParams(location.search).has('render');
    this._setupDom();
    this._setup3d();
    this.mat = this._materials();
  }

  // ----- DOM -----
  _setupDom() {
    const st = document.createElement('style'); st.textContent = css(this.th, this.o.accent); document.head.appendChild(st);
    document.body.innerHTML = `<div id="x3-wrap"><div id="x3-stage"><div id="x3-ov"><svg width="${W}" height="${H}"></svg></div></div></div>`;
    this.stage = document.getElementById('x3-stage');
    this.ov = document.getElementById('x3-ov');
    this.svg = this.ov.querySelector('svg');
    const fit = () => { const s = Math.min(innerWidth / W, innerHeight / H); this.stage.style.transform = `scale(${s})`; };
    if (!this.render) { addEventListener('resize', fit); fit(); }
  }
  _setup3d() {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
    this.renderer.setPixelRatio(1);
    this.renderer.setSize(W, H, false);
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.toneMapping = THREE.NoToneMapping;
    this.renderer.localClippingEnabled = true;
    this.stage.insertBefore(this.renderer.domElement, this.ov);
    this.scene = new THREE.Scene();
    this.camera = new THREE.PerspectiveCamera(PORTRAIT ? Math.max(this.o.fov, 58) : this.o.fov, W / H, 0.05, 500);
    const hemi = new THREE.HemisphereLight(0xffffff, 0xb8b2a6, 1.6); this.scene.add(hemi);
    const key = new THREE.DirectionalLight(0xffffff, 1.9); key.position.set(5, 9, 6); this.scene.add(key);
    const rim = new THREE.DirectionalLight(0xffffff, 0.6); rim.position.set(-6, 3, -5); this.scene.add(rim);
    this.root = new THREE.Group(); this.scene.add(this.root);
  }
  _materials() {
    const th = this.th;
    const std = (c, extra = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.75, metalness: 0.05, flatShading: false, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 }, extra));
    return {
      body: () => std(th.body),
      metal: () => std(th.metal, { roughness: 0.45, metalness: 0.25 }),
      dark: () => std(th.dark),
      accent: () => std(this.o.accent),
      color: c => std(c),
      glass: () => std(th.body, { transparent: true, opacity: 0.18, depthWrite: false }),
    };
  }

  // ----- shape helpers (all inked, return Mesh) -----
  ink(obj, color) {
    const lineMat = new THREE.LineBasicMaterial({ color: color || this.th.ink, transparent: true, opacity: 0.9 });
    obj.traverse(m => {
      if (m.isMesh && !m.userData.noInk && !m.userData.inked) {
        const e = new THREE.LineSegments(new THREE.EdgesGeometry(m.geometry, this.o.edges), lineMat.clone());
        e.userData.isInk = true; m.add(e); m.userData.inked = true;
      }
    });
    return obj;
  }
  _mesh(geo, mat, pos, rot) {
    const m = new THREE.Mesh(geo, typeof mat === 'function' ? mat() : (mat || this.mat.body()));
    if (pos) m.position.set(...pos);
    if (rot) m.rotation.set(...rot.map(d => d * Math.PI / 180));
    return this.ink(m);
  }
  box(w, h, d, o = {}) { return this._mesh(new THREE.BoxGeometry(w, h, d), o.mat, o.pos, o.rot); }
  cyl(r, h, o = {}) { return this._mesh(new THREE.CylinderGeometry(o.r2 ?? r, r, h, o.seg || 48, 1, !!o.open), o.mat, o.pos, o.rot); }
  ring(r, R, h, o = {}) { // hollow cylinder (tube wall)
    const s = new THREE.Shape(); s.absarc(0, 0, R, 0, Math.PI * 2, false);
    const hole = new THREE.Path(); hole.absarc(0, 0, r, 0, Math.PI * 2, true); s.holes.push(hole);
    const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: o.seg || 48 });
    g.translate(0, 0, -h / 2); g.rotateX(-Math.PI / 2);
    return this._mesh(g, o.mat, o.pos, o.rot);
  }
  sphere(r, o = {}) { return this._mesh(new THREE.SphereGeometry(r, o.seg || 32, (o.seg || 32) / 2), o.mat, o.pos, o.rot); }
  cone(r, h, o = {}) { return this._mesh(new THREE.ConeGeometry(r, h, o.seg || 40), o.mat, o.pos, o.rot); }
  torus(R, r, o = {}) { return this._mesh(new THREE.TorusGeometry(R, r, 16, o.seg || 64, o.arc ?? Math.PI * 2), o.mat, o.pos, o.rot); }
  /** Lathe: profile [[radius,y],...] spun around Y. */
  lathe(profile, o = {}) { return this._mesh(new THREE.LatheGeometry(profile.map(p => new THREE.Vector2(p[0], p[1])), o.seg || 64), o.mat, o.pos, o.rot); }
  /** Tube along points [[x,y,z],...]. */
  tube(points, r, o = {}) {
    const c = new THREE.CatmullRomCurve3(points.map(p => new THREE.Vector3(...p)), !!o.closed, 'catmullrom', o.tension ?? 0.2);
    return this._mesh(new THREE.TubeGeometry(c, o.tseg || 96, r, o.rseg || 16, !!o.closed), o.mat, o.pos, o.rot);
  }
  /** Spur gear lying in XZ plane (axis = Y). */
  gear(R, teeth, thick, o = {}) {
    const s = new THREE.Shape(), d = o.depth ?? R * 0.12, n = teeth * 4;
    for (let i = 0; i <= n; i++) {
      const a = i / n * Math.PI * 2, q = i % 4, rr = q === 0 || q === 1 ? R : R - d;
      const p = [Math.cos(a) * rr, Math.sin(a) * rr]; i ? s.lineTo(...p) : s.moveTo(...p);
    }
    if (o.hole) { const h = new THREE.Path(); h.absarc(0, 0, o.hole, 0, Math.PI * 2, true); s.holes.push(h); }
    const g = new THREE.ExtrudeGeometry(s, { depth: thick, bevelEnabled: false, curveSegments: 24 });
    g.translate(0, 0, -thick / 2); g.rotateX(-Math.PI / 2);
    return this._mesh(g, o.mat || this.mat.metal, o.pos, o.rot);
  }
  /** Blades: n flat blades around Y axis (fan, turbine, propeller). */
  blades(n, len, width, o = {}) {
    const grp = new THREE.Group();
    for (let i = 0; i < n; i++) {
      const b = this.box(len, o.thick || 0.03, width, { mat: o.mat || this.mat.metal });
      b.position.x = (o.hub || 0) + len / 2;
      const piv = new THREE.Group(); piv.rotation.y = i / n * Math.PI * 2; b.rotation.x = (o.pitch ?? 25) * Math.PI / 180;
      piv.add(b); grp.add(piv);
    }
    if (o.pos) grp.position.set(...o.pos);
    if (o.rot) grp.rotation.set(...o.rot.map(d => d * Math.PI / 180));
    return grp;
  }
  /** Extrude a 2D outline [[x,y],...] by depth (along Z). */
  extrude(outline, depth, o = {}) {
    const s = new THREE.Shape(outline.map(p => new THREE.Vector2(...p)));
    const g = new THREE.ExtrudeGeometry(s, { depth, bevelEnabled: false }); g.translate(0, 0, -depth / 2);
    return this._mesh(g, o.mat, o.pos, o.rot);
  }
  // ----- detail helpers -----
  /** Rounded (machined-looking) box. rad = edge radius. */
  rbox(w, h, d, rad = 0.04, o = {}) {
    rad = Math.min(rad, w / 2 - 1e-3, h / 2 - 1e-3, d / 2 - 1e-3);
    const s = new THREE.Shape(), x = w / 2 - rad, y = h / 2 - rad;
    s.moveTo(-x, -h / 2); s.lineTo(x, -h / 2); s.absarc(x, -y, rad, -Math.PI / 2, 0); s.lineTo(w / 2, y); s.absarc(x, y, rad, 0, Math.PI / 2);
    s.lineTo(-x, h / 2); s.absarc(-x, y, rad, Math.PI / 2, Math.PI); s.lineTo(-w / 2, -y); s.absarc(-x, -y, rad, Math.PI, Math.PI * 1.5);
    const g = new THREE.ExtrudeGeometry(s, { depth: d - 2 * rad, bevelEnabled: true, bevelSize: rad, bevelThickness: rad, bevelSegments: 3, curveSegments: 6 });
    g.translate(0, 0, -(d - 2 * rad) / 2);
    return this._mesh(g, o.mat, o.pos, o.rot);
  }
  /** Coil spring along Y from y=0 to y=h. */
  spring(r, h, turns, wire, o = {}) {
    const pts = [], n = Math.round(turns * 24);
    for (let i = 0; i <= n; i++) { const a = i / n * turns * Math.PI * 2; pts.push([Math.cos(a) * r, i / n * h, Math.sin(a) * r]); }
    return this.tube(pts, wire, Object.assign({ tseg: n * 2, tension: 0.5, mat: this.mat.metal }, o));
  }
  /** Hex prism (nut / bolt head), axis Y. hole = bore radius. */
  hex(r, h, o = {}) {
    const s = new THREE.Shape(); for (let i = 0; i <= 6; i++) { const a = i / 6 * Math.PI * 2; i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(r, 0); }
    if (o.hole) { const p = new THREE.Path(); p.absarc(0, 0, o.hole, 0, Math.PI * 2, true); s.holes.push(p); }
    const g = new THREE.ExtrudeGeometry(s, { depth: h, bevelEnabled: false, curveSegments: 16 }); g.translate(0, 0, -h / 2); g.rotateX(-Math.PI / 2);
    return this._mesh(g, o.mat || this.mat.metal, o.pos, o.rot);
  }
  /** Bolt along Y: tip at y=0, hex head on top. o.threads = ring count. */
  bolt(r, len, o = {}) {
    const kids = [this.cyl(r, len, { pos: [0, len / 2, 0], mat: o.mat || this.mat.metal, seg: 20 }), this.hex(r * 1.75, r * 1.3, { pos: [0, len + r * 0.65, 0], mat: o.mat })];
    const th = o.threads ?? Math.min(10, Math.round(len / (r * 0.9)));
    for (let i = 0; i < th; i++) kids.push(this.torus(r, r * 0.12, { pos: [0, (i + 0.5) * (len * 0.6 / th), 0], rot: [90, 0, 0], mat: o.mat || this.mat.metal, seg: 20 }));
    return this.group(kids, o);
  }
  /** n copies around the Y axis at radius R: make(i) → Object3D. */
  around(n, R, make, o = {}) {
    const g = new THREE.Group();
    for (let i = 0; i < n; i++) { const a = (o.start || 0) * Math.PI / 180 + i / n * Math.PI * 2, c = make(i); c.position.x += Math.cos(a) * R; c.position.z += Math.sin(a) * R; if (o.face) c.rotation.y = -a; g.add(c); }
    if (o.pos) g.position.set(...o.pos); if (o.rot) g.rotation.set(...o.rot.map(d => d * Math.PI / 180));
    return g;
  }
  /** Stack of n cooling fins (thin rings, or square plates if o.square) along Y from y=0. */
  fins(n, rIn, rOut, thick, gap, o = {}) {
    const kids = [];
    for (let i = 0; i < n; i++) kids.push(o.square ? this.box(rOut * 2, thick, rOut * 2, { pos: [0, i * gap, 0], mat: o.mat }) : this.ring(rIn, rOut, thick, { pos: [0, i * gap, 0], mat: o.mat }));
    return this.group(kids, o);
  }
  /** Cam lobe, axis Z (extruded along Z). Peak points +X. base = base circle, lift = peak lift, span = half-width in degrees. */
  cam(base, lift, thick, o = {}) {
    const s = new THREE.Shape(), span = (o.span ?? 45) * Math.PI / 180, n = 120;
    for (let i = 0; i <= n; i++) {
      const a = i / n * Math.PI * 2 - Math.PI, r = base + (Math.abs(a) < span ? lift * Math.cos(a / span * Math.PI / 2) ** 2 : 0);
      i ? s.lineTo(Math.cos(a) * r, Math.sin(a) * r) : s.moveTo(Math.cos(a) * r, Math.sin(a) * r);
    }
    if (o.hole) { const p = new THREE.Path(); p.absarc(0, 0, o.hole, 0, Math.PI * 2, true); s.holes.push(p); }
    const g = new THREE.ExtrudeGeometry(s, { depth: thick, bevelEnabled: false }); g.translate(0, 0, -thick / 2);
    return this._mesh(g, o.mat || this.mat.metal, o.pos, o.rot);
  }
  /** Closed loop path wrapped around circles [{c:[x,y], r}] in an XY plane at z (belt/chain). Returns {points, curve}. */
  loop(circles, z = 0, steps = 200) {
    // convex hull of points sampled on each circle (good for 2–4 pulleys, all wrapped on the outside)
    const pts = []; for (const C of circles) for (let i = 0; i < 90; i++) { const a = i / 90 * Math.PI * 2; pts.push([C.c[0] + Math.cos(a) * C.r, C.c[1] + Math.sin(a) * C.r]); }
    pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), lo = [], up = [];
    for (const p of pts) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }
    for (const p of [...pts].reverse()) { while (up.length >= 2 && cr(up[up.length - 2], up[up.length - 1], p) <= 0) up.pop(); up.push(p); }
    const hull = lo.slice(0, -1).concat(up.slice(0, -1)).map(p => new THREE.Vector3(p[0], p[1], z));
    const curve = new THREE.CatmullRomCurve3(hull, true, 'centripetal');
    return { curve, points: curve.getSpacedPoints(steps).map(v => [v.x, v.y, v.z]) };
  }
  /** Chain/belt links that run along a closed curve; call .update(distance) each frame. */
  chain(curve, n, o = {}) {
    const len = curve.getLength(), mesh = new THREE.InstancedMesh(new THREE.BoxGeometry(...(o.link || [len / n * 0.8, 0.05, 0.12])), typeof o.mat === 'function' ? o.mat() : (o.mat || this.mat.dark()), n);
    mesh.userData.noInk = true; mesh.frustumCulled = false;
    const m = new THREE.Matrix4(), q = new THREE.Quaternion(), p = new THREE.Vector3(), tg = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1), X = new THREE.Vector3(1, 0, 0);
    mesh.update = d => {
      for (let i = 0; i < n; i++) { const u = (((i / n + d / len) % 1) + 1) % 1; curve.getPointAt(u, p); curve.getTangentAt(u, tg); q.setFromUnitVectors(X, tg); m.compose(p, q, one); mesh.setMatrixAt(i, m); }
      mesh.instanceMatrix.needsUpdate = true;
    };
    mesh.update(0); return mesh;
  }
  group(children = [], o = {}) {
    const g = new THREE.Group(); children.forEach(c => g.add(c));
    if (o.pos) g.position.set(...o.pos);
    if (o.rot) g.rotation.set(...o.rot.map(d => d * Math.PI / 180));
    return g;
  }
  /** Soft contact shadow disc on the floor. */
  shadow(radius = 3, y = 0, opacity = 0.22) {
    const c = document.createElement('canvas'); c.width = c.height = 256;
    const g = c.getContext('2d'), gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
    gr.addColorStop(0, `rgba(0,0,0,${opacity})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
    const m = new THREE.Mesh(new THREE.PlaneGeometry(radius * 2, radius * 2), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
    m.rotation.x = -Math.PI / 2; m.position.y = y; m.userData.noInk = true; this.scene.add(m); return m;
  }

  // ----- parts -----
  /** Register a named part. o.explode = [dx,dy,dz] offset when fully exploded. o.parent = group/part name. */
  part(name, obj, o = {}) {
    const parent = typeof o.parent === 'string' ? this.parts.get(o.parent).obj : (o.parent || this.root);
    parent.add(obj);
    const mats = [], inks = [];
    obj.traverse(m => {
      if (m.userData.isInk) { m.material = m.material.clone(); inks.push({ m: m.material, op: m.material.opacity, c: m.material.color.clone() }); }
      else if (m.isMesh && m.material && !m.userData.fixed) {   // noInk meshes (chains, oil) still take highlight/ghost/section
        m.material = m.material.clone();
        mats.push({ m: m.material, c: m.material.color.clone(), op: m.material.opacity, tr: m.material.transparent, dw: m.material.depthWrite, side: m.material.side });
      }
    });
    const p = { name, obj, base: obj.position.clone(), explode: new THREE.Vector3(...(o.explode || [0, 0, 0])), mats, inks, anchor: o.anchor ? new THREE.Vector3(...o.anchor) : null, h: 0, g: 0, s: 0, plane: new THREE.Plane(new THREE.Vector3(0, 0, -1), 100) };
    this.parts.set(name, p); return obj;
  }
  get(name) { const p = this.parts.get(name); if (!p) throw new Error('No part named ' + name); return p.obj; }

  // ----- timeline -----
  /** Camera keyframe. pos/target in world units. move = transition seconds, drift = deg/s orbit. */
  shot(at, cam) { this.keys.push(Object.assign({ at, move: 1.8, drift: 0, fov: this.o.fov }, cam)); return this; }
  intro(o) { this.introO = Object.assign({ at: 0, dur: 4 }, o); if (o.camera) this.shot(0, Object.assign({ move: 0 }, o.camera)); return this; }
  outro(o) { this.outroO = Object.assign({ dur: 4 }, o); this.outroO.at = o.at ?? this.o.duration - this.outroO.dur; if (o.camera) this.shot(this.outroO.at, o.camera); if (o.explode != null) this.xkeys.push({ at: this.outroO.at, v: o.explode, move: o.explodeMove ?? 1.6 }); return this; }
  /** A numbered step: card + camera + highlights + labels + explode/ghost. */
  step(o) {
    const s = Object.assign({ highlight: [], ghost: [], labels: [], hide: [], section: [] }, o);
    this.steps.push(s);
    if (s.camera) this.shot(s.at, s.camera);
    if (s.explode != null) this.xkeys.push({ at: s.at, v: s.explode, move: s.explodeMove ?? 1.6 });
    return this;
  }
  /** Reference photo of the real thing, inset bottom-left. o: { src (file in the project), caption, credit, kicker, mark:[x%,y%], fit:'cover'|'contain', pos:'50% 50%' }.
   *  Shown whenever the current step has no ref of its own. Steps take `ref: {...}` (or `ref: false` to hide it). */
  reference(o) { this.refO = o; return this; }
  /** Per-frame animation callback: fn(t, ex). Must depend only on t. */
  on(fn) { this.updaters.push(fn); return this; }
  /** Particles flowing along a path. o: points, color, count, size, speed (laps/s), show:[a,b], parent */
  flow(o) {
    o = Object.assign({ count: 40, size: 0.05, speed: 0.3, color: this.o.accent, show: [0, this.o.duration], closed: false }, o);
    const curve = new THREE.CatmullRomCurve3(o.points.map(p => new THREE.Vector3(...p)), o.closed, 'catmullrom', 0.3);
    const mesh = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 10, 6), new THREE.MeshBasicMaterial({ color: o.color, transparent: true }), o.count);
    mesh.userData.noInk = true; mesh.frustumCulled = false;
    (typeof o.parent === 'string' ? this.get(o.parent) : (o.parent || this.root)).add(mesh);
    this.flows.push({ o, curve, mesh }); return mesh;
  }

  // ----- evaluation -----
  _finalize() {
    if (this._done) return; this._done = true;
    const sorted = [...this.steps].sort((a, b) => a.at - b.at);
    sorted.forEach((s, i) => { if (s.dur == null) s.dur = (sorted[i + 1]?.at ?? (this.outroO?.at ?? this.o.duration)) - s.at; s.n = s.n ?? String(i + 1).padStart(2, '0'); });
    this.steps = sorted;
    this.keys.sort((a, b) => a.at - b.at);
    if (!this.keys.length) this.keys.push({ at: 0, pos: [6, 4, 8], target: [0, 1, 0], move: 0, drift: 0, fov: this.o.fov });
    this.xkeys.sort((a, b) => a.at - b.at);
    // build DOM for cards
    const mk = (html) => { const d = document.createElement('div'); d.className = 'x3-card'; d.innerHTML = html; this.ov.appendChild(d); return d; };
    if (this.introO) { const i = this.introO; this.introO.el = mk(`${i.kicker ? `<div class="k">${i.kicker}</div>` : ''}<h1>${i.title || this.o.title}</h1>${i.body ? `<p>${i.body}</p>` : ''}`); }
    for (const s of this.steps) {
      s.el = mk(`<div class="n">${s.n}${s.kicker ? ' — ' + s.kicker : ''}</div><h2>${s.title}</h2>${s.body ? `<p>${s.body}</p>` : ''}`);
      s.labs = s.labels.map((L, j) => {
        const el = document.createElement('div'); el.className = 'x3-lab' + (L.hot ? ' hot' : ''); el.innerHTML = L.text + (L.note ? `<small>${L.note}</small>` : '');
        this.ov.appendChild(el);
        const ns = 'http://www.w3.org/2000/svg';
        const line = document.createElementNS(ns, 'line'); line.setAttribute('stroke', L.hot ? this.o.accent : this.th.ink); line.setAttribute('stroke-width', '1.5');
        const dot = document.createElementNS(ns, 'circle'); dot.setAttribute('r', '5'); dot.setAttribute('fill', L.hot ? this.o.accent : this.th.ink);
        const halo = document.createElementNS(ns, 'circle'); halo.setAttribute('r', '11'); halo.setAttribute('fill', 'none'); halo.setAttribute('stroke', L.hot ? this.o.accent : this.th.ink); halo.setAttribute('stroke-width', '1.2');
        this.svg.append(line, halo, dot);
        return { L, el, line, dot, halo, delay: j * 0.25 };
      });
    }
    // reference photos: one element per distinct ref
    const mkRef = r => {
      const d = document.createElement('div'); d.className = 'x3-ref';
      d.innerHTML = `<div class="k">${r.kicker || 'Reference · the real thing'}</div><div class="ph"><img src="${r.src}" alt="" style="object-fit:${r.fit || 'cover'};object-position:${r.pos || '50% 50%'}">${r.mark ? `<div class="mk" style="left:${r.mark[0]}%;top:${r.mark[1]}%"></div>` : ''}</div>${r.caption ? `<div class="cap">${r.caption}</div>` : ''}${r.credit ? `<div class="cr">${r.credit}</div>` : ''}`;
      this.ov.appendChild(d); return d;
    };
    if (this.refO) this.refO.el = mkRef(this.refO);
    for (const s of this.steps) if (s.ref && !s.ref.el) s.ref.el = mkRef(s.ref);   // a ref shared by steps gets one element
    if (this.outroO) { const o = this.outroO; o.el = mk(`${o.kicker ? `<div class="k">${o.kicker}</div>` : ''}<h1>${o.title}</h1>${o.body ? `<p>${o.body}</p>` : ''}`); }
    // chrome
    if (this.o.tag) { const t = document.createElement('div'); t.className = 'x3-tag'; t.innerHTML = this.o.tag; this.ov.appendChild(t); }
    this.bar = document.createElement('div'); this.bar.className = 'x3-bar'; this.bar.innerHTML = '<i></i>' + this.steps.map(s => `<u style="left:${s.at / this.o.duration * 100}%"></u>`).join('');
    this.tc = document.createElement('div'); this.tc.className = 'x3-tc';
    this.stepLab = document.createElement('div'); this.stepLab.className = 'x3-step';
    this.ov.append(this.bar, this.tc, this.stepLab);
    if (this.o.credit) { const c = document.createElement('div'); c.className = 'x3-credit'; c.textContent = this.o.credit; this.ov.appendChild(c); }
  }

  _sph(k, t) { // spherical state of a camera key at time t (with drift)
    const tg = new THREE.Vector3(...k.target), off = new THREE.Vector3(...k.pos).sub(tg), sp = new THREE.Spherical().setFromVector3(off);
    sp.theta += (k.drift || 0) * Math.PI / 180 * Math.max(0, t - k.at);
    return { sp, tg, fov: k.fov ?? this.o.fov };
  }
  _camera(t) {
    const K = this.keys; let i = 0; for (let j = 0; j < K.length; j++) if (K[j].at <= t) i = j;
    let { sp, tg, fov } = this._sph(K[i], t);
    const k = K[i];
    if (i > 0 && k.move > 0 && t < k.at + k.move) {
      const a = this._sph(K[i - 1], t), e = ease.inOut(clamp01((t - k.at) / k.move));
      let dth = sp.theta - a.sp.theta; dth = Math.atan2(Math.sin(dth), Math.cos(dth));
      sp = new THREE.Spherical(a.sp.radius + (sp.radius - a.sp.radius) * e, a.sp.phi + (sp.phi - a.sp.phi) * e, a.sp.theta + dth * e);
      tg = a.tg.clone().lerp(tg, e); fov = a.fov + (fov - a.fov) * e;
    }
    this.camera.position.copy(new THREE.Vector3().setFromSpherical(sp).add(tg));
    this.camera.lookAt(tg); if (this.camera.fov !== fov) { this.camera.fov = fov; this.camera.updateProjectionMatrix(); }
  }
  _explode(t) {
    const X = this.xkeys; let v = 0;
    for (let j = 0; j < X.length; j++) {
      const k = X[j]; if (k.at > t) break;
      const e = k.move > 0 ? ease.inOut(clamp01((t - k.at) / k.move)) : 1; v = v + (k.v - v) * e;
    }
    return v;
  }

  /** Keep callouts readable: inside the safe area, off the card / tag, and not on top of each other. */
  _layoutLabels(items) {
    const M = 40, BOTTOM = H - 120, PAD = 12;
    const obstacles = [...this.ov.querySelectorAll('.x3-card, .x3-tag, .x3-ref')]
      .filter(e => +e.style.opacity > 0.05 || e.classList.contains('x3-tag'))
      .map(e => ({ l: e.offsetLeft - PAD, t: e.offsetTop - PAD, r: e.offsetLeft + e.offsetWidth + PAD, b: e.offsetTop + e.offsetHeight + PAD }));
    const clampIn = L => { L.lx = Math.min(Math.max(L.lx, M + L.bw / 2), W - M - L.bw / 2); L.ly = Math.min(Math.max(L.ly, M + L.bh / 2), BOTTOM - L.bh / 2); };
    const rect = L => ({ l: L.lx - L.bw / 2, t: L.ly - L.bh / 2, r: L.lx + L.bw / 2, b: L.ly + L.bh / 2 });
    const hit = (a, b) => a.l < b.r && a.r > b.l && a.t < b.b && a.b > b.t;
    const avoid = L => {
      for (const o of obstacles) {
        const r = rect(L); if (!hit(r, o)) continue;
        const moves = [[o.r - r.l, 0], [o.l - r.r, 0], [0, o.b - r.t], [0, o.t - r.b]]
          .filter(([mx, my]) => { const c = { ...L, lx: L.lx + mx, ly: L.ly + my }; return c.lx - c.bw / 2 >= M && c.lx + c.bw / 2 <= W - M && c.ly - c.bh / 2 >= M && c.ly + c.bh / 2 <= BOTTOM; });
        const [mx, my] = (moves.length ? moves : [[o.r - r.l, 0]]).sort((a, b) => Math.hypot(...a) - Math.hypot(...b))[0];
        L.lx += mx; L.ly += my;
      }
    };
    for (const L of items) { clampIn(L); avoid(L); }
    for (let pass = 0; pass < 6; pass++) {
      let moved = false;
      for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
        const A = items[i], B = items[j], a = rect(A), b = rect(B);
        if (!hit({ l: a.l - PAD, t: a.t - PAD, r: a.r + PAD, b: a.b + PAD }, b)) continue;
        const ox = Math.min(a.r, b.r) - Math.max(a.l, b.l) + PAD, oy = Math.min(a.b, b.b) - Math.max(a.t, b.t) + PAD;
        if (oy <= ox) { const s = A.ly <= B.ly ? 1 : -1; A.ly -= s * oy / 2; B.ly += s * oy / 2; }
        else { const s = A.lx <= B.lx ? 1 : -1; A.lx -= s * ox / 2; B.lx += s * ox / 2; }
        clampIn(A); clampIn(B); avoid(A); avoid(B); moved = true;
      }
      if (!moved) break;
    }
  }

  /** Render the frame at time t (seconds). Deterministic. */
  renderAt(t) {
    this._finalize();
    this.t = t = Math.max(0, Math.min(this.o.duration, t));
    // parts reset + explode
    const E = this._explode(t);
    for (const p of this.parts.values()) { p.obj.position.copy(p.base).addScaledVector(p.explode, E); p.h = 0; p.g = 0; p.s = 0; p.obj.visible = true; }
    // steps: highlight / ghost / hide weights
    let cur = null;
    for (const s of this.steps) {
      const w = window01(t, s.at, s.at + s.dur, 0.6, 0.5);
      if (t >= s.at && t < s.at + s.dur) cur = s;
      // a part kept in the same role by the neighbouring step does not fade at that boundary
      const si = this.steps.indexOf(s), prev = this.steps[si - 1], next = this.steps[si + 1];
      const wt = (key, n) => window01(t, s.at, s.at + s.dur, prev && prev[key].includes(n) && Math.abs(prev.at + prev.dur - s.at) < 0.01 ? 0 : 0.6, next && next[key].includes(n) ? 0 : 0.5);
      for (const n of s.highlight) { const p = this.parts.get(n); if (p) p.h = Math.max(p.h, wt('highlight', n)); }
      for (const n of s.ghost) { const p = this.parts.get(n); if (p) p.g = Math.max(p.g, wt('ghost', n)); }
      for (const n of s.section) { const p = this.parts.get(n); if (p) p.s = Math.max(p.s, wt('section', n)); }
      for (const n of s.hide) { const p = this.parts.get(n); if (p && w > 0.5) p.obj.visible = false; }
      s.el.style.opacity = w; s.el.style.transform = `translateY(${(1 - w) * 18}px)`;
    }
    // user animation (after reset so it can override positions)
    for (const f of this.updaters) f(t, this);
    // apply material state
    for (const p of this.parts.values()) {
      for (const m of p.mats) {
        m.m.color.copy(m.c).lerp(this.accent, p.h * 0.85);
        const op = m.op * (1 - 0.86 * p.g);
        const tr = m.tr || p.g > 0.001;
        if (m.m.transparent !== tr) { m.m.transparent = tr; m.m.needsUpdate = true; }   // three.js bakes OPAQUE into the shader: rebuild on change
        m.m.opacity = op; m.m.depthWrite = p.g > 0.4 ? false : m.dw;
        // section cut: keep z <= plane; the plane sweeps in from the front as s goes 0→1
        const cut = p.s > 0.001;
        if (cut !== !!m.m.clippingPlanes?.length) { m.m.clippingPlanes = cut ? [p.plane] : null; m.m.side = cut ? THREE.DoubleSide : m.side; m.m.needsUpdate = true; }
      }
      p.plane.constant = (this.o.sectionAt ?? 0) + (1 - p.s) * (this.o.sectionSweep ?? 6);
      for (const k of p.inks) {
        k.m.opacity = k.op * (1 - 0.7 * p.g); k.m.color.copy(k.c).lerp(this.accent, p.h);
        const cut = p.s > 0.001; if (cut !== !!k.m.clippingPlanes?.length) { k.m.clippingPlanes = cut ? [p.plane] : null; k.m.needsUpdate = true; }
      }
    }
    // flows
    const dm = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(), pt = new THREE.Vector3();
    for (const f of this.flows) {
      const w = window01(t, f.o.show[0], f.o.show[1], 0.6, 0.6);
      f.mesh.visible = w > 0.001; f.mesh.material.opacity = w;
      for (let i = 0; i < f.o.count; i++) {
        const u = ((i / f.o.count + t * f.o.speed) % 1 + 1) % 1;
        f.curve.getPointAt(u, pt); const s = f.o.size * (0.6 + 0.4 * Math.sin(i * 12.9898) ** 2) * w;
        sc.set(s, s, s); dm.compose(pt, q, sc); f.mesh.setMatrixAt(i, dm);
      }
      f.mesh.instanceMatrix.needsUpdate = true;
    }
    this._camera(t);
    this.camera.updateMatrixWorld(true);   // camera is not in the scene graph: update it before projecting labels
    this.scene.updateMatrixWorld(true);
    // intro / outro cards
    if (this.introO) { const i = this.introO, w = window01(t, i.at, i.at + i.dur, 0.001, 0.6); i.el.style.opacity = w; i.el.style.transform = `translateY(${(1 - w) * 18}px)`; }
    if (this.outroO) { const o = this.outroO, w = window01(t, o.at + 0.3, this.o.duration + 1, 0.8, 0); o.el.style.opacity = w; o.el.style.transform = `translateY(${(1 - w) * 18}px)`; }
    // reference photos: step ref while its step runs, else the global one (hidden during intro/outro cards)
    {
      let stepW = 0, hideW = 0; const ow = new Map();
      for (const s of this.steps) {
        const w = window01(t, s.at, s.at + s.dur, 0.6, 0.5);
        if (s.ref) { ow.set(s.ref.el, Math.max(ow.get(s.ref.el) || 0, w)); stepW = Math.max(stepW, w); }
        if (s.ref === false) hideW = Math.max(hideW, w);
      }
      for (const [el, w] of ow) { el.style.opacity = w; el.style.transform = `translateY(${(1 - w) * 14}px)`; }
      if (this.refO) {
        const inSteps = this.steps.length ? window01(t, this.steps[0].at, this.outroO?.at ?? this.o.duration, 0.6, 0.6) : 1;
        const w = Math.max(0, inSteps - stepW - hideW);
        this.refO.el.style.opacity = w; this.refO.el.style.transform = `translateY(${(1 - w) * 14}px)`;
      }
      for (const el of this.ov.querySelectorAll('.x3-ref .mk')) el.style.transform = `scale(${1 + 0.18 * Math.sin(t * 4) ** 2})`;
    }
    // labels
    const v = new THREE.Vector3(), box = new THREE.Box3(), live = [];
    for (const s of this.steps) for (const lb of s.labs) {
      const w = window01(t, s.at + 0.7 + lb.delay, s.at + s.dur, 0.45, 0.4);
      const active = t >= s.at && t <= s.at + s.dur;
      if (!active && w <= 0) { lb.el.style.opacity = 0; for (const e of [lb.line, lb.dot, lb.halo]) e.setAttribute('opacity', 0); continue; }
      const p = this.parts.get(lb.L.part);
      // anchor: L.at (part-local, or world if no part) > part anchor (local) > part bbox centre (world)
      if (lb.L.at) { v.set(...lb.L.at); if (p) p.obj.localToWorld(v); }
      else if (p?.anchor) p.obj.localToWorld(v.copy(p.anchor));
      else if (p) box.setFromObject(p.obj).getCenter(v);
      else v.set(0, 0, 0);
      v.project(this.camera);
      const x = (v.x + 1) / 2 * W, y = (1 - v.y) / 2 * H, [dx, dy] = lb.L.offset || [220, -120];
      live.push({ lb, w, x, y, lx: x + dx, ly: y + dy, bw: lb.el.offsetWidth, bh: lb.el.offsetHeight, vis: v.z < 1 ? w : 0 });
    }
    this._layoutLabels(live);
    for (const L of live) {
      const { lb, w, x, y, lx, ly, vis } = L;
      lb.el.style.left = lx + 'px'; lb.el.style.top = ly + 'px'; lb.el.style.opacity = vis;
      // line grows from dot to label
      const g = clamp01(w * 1.4);
      lb.line.setAttribute('x1', x); lb.line.setAttribute('y1', y); lb.line.setAttribute('x2', x + (lx - x) * g); lb.line.setAttribute('y2', y + (ly - y) * g);
      for (const e of [lb.line, lb.dot, lb.halo]) e.setAttribute('opacity', vis);
      lb.dot.setAttribute('cx', x); lb.dot.setAttribute('cy', y); lb.halo.setAttribute('cx', x); lb.halo.setAttribute('cy', y);
      lb.halo.setAttribute('r', 9 + 5 * Math.sin(t * 4) ** 2);
    }
    // chrome
    this.bar.firstChild.style.width = (t / this.o.duration * 100) + '%';
    this.tc.textContent = `${fmt(t)} / ${fmt(this.o.duration)}`;
    this.stepLab.textContent = cur ? `${cur.n} / ${String(this.steps.length).padStart(2, '0')} · ${cur.title}` : (this.o.kicker || '');
    this.renderer.render(this.scene, this.camera);
  }

  // ----- sound -----
  /** Soundtrack: fn(a) schedules sounds with the Synth `a` (see Synth below). Derive event times from the
   *  same t-functions that drive the motion (use a.crossings) so picture and sound stay locked. */
  audio(fn) { (this.audioFns ||= []).push(fn); return this; }
  async renderAudio(sr = 48000) {
    const dur = this.o.duration, ctx = new OfflineAudioContext(2, Math.ceil(sr * dur), sr);
    const a = new Synth(ctx, dur);
    if (this.o.uiSounds !== false) {             // soft paper tick as each card arrives
      const cards = [this.introO?.at, ...this.steps.map(s => s.at), this.outroO?.at].filter(x => x != null);
      for (const at of cards) a.ui(at + 0.05);
    }
    for (const f of this.audioFns || []) f(a, this);
    return ctx.startRendering();
  }
  static wav(buf) {                                // AudioBuffer → 16-bit PCM WAV bytes
    const ch = buf.numberOfChannels, n = buf.length, sr = buf.sampleRate, out = new DataView(new ArrayBuffer(44 + n * ch * 2));
    const str = (o, s) => [...s].forEach((c, i) => out.setUint8(o + i, c.charCodeAt(0)));
    str(0, 'RIFF'); out.setUint32(4, 36 + n * ch * 2, true); str(8, 'WAVE'); str(12, 'fmt '); out.setUint32(16, 16, true);
    out.setUint16(20, 1, true); out.setUint16(22, ch, true); out.setUint32(24, sr, true); out.setUint32(28, sr * ch * 2, true);
    out.setUint16(32, ch * 2, true); out.setUint16(34, 16, true); str(36, 'data'); out.setUint32(40, n * ch * 2, true);
    const data = [...Array(ch)].map((_, c) => buf.getChannelData(c));
    for (let i = 0, o = 44; i < n; i++) for (let c = 0; c < ch; c++, o += 2) out.setInt16(o, Math.max(-1, Math.min(1, data[c][i])) * 32767, true);
    return new Uint8Array(out.buffer);
  }

  // ----- run -----
  start() {
    this._finalize();
    let meshes = 0; this.scene.traverse(m => { if (m.isMesh && !m.userData.isInk) meshes++; });
    window.__explainer = {
      meshes, parts: this.parts.size, duration: this.o.duration, hasAudio: !!this.audioFns?.length,
      renderAt: t => { this.renderAt(t); return true; }, steps: this.steps.map(s => ({ at: s.at, title: s.title })),
      // renderer pulls the WAV through this in base64 chunks
      audioWav: async () => { const b = Explainer.wav(await this.renderAudio(48000)); window.__wav = b; return b.length; },
      wavChunk: (i, size) => { const b = window.__wav.subarray(i, i + size); let s = ''; for (let k = 0; k < b.length; k += 0x8000) s += String.fromCharCode(...b.subarray(k, k + 0x8000)); return btoa(s); },
    };
    if (this.render) {
      const imgs = [...this.ov.querySelectorAll('img')];
      Promise.all(imgs.map(i => i.decode().catch(() => console.error('reference image failed to load: ' + i.getAttribute('src')))))
        .then(() => { this.renderAt(0); window.__explainerReady = true; });
      return;
    }
    // live player: space = play/pause, ←/→ = prev/next step, click bar = seek, R = restart.
    // Sound starts on the first key/click (browsers block audio before a gesture); while it plays it is the clock.
    let playing = true, last = performance.now(), t = +(new URLSearchParams(location.search).get('t') || 0);
    let actx = null, abuf = null, src = null, a0 = 0, t0 = 0, loadingAudio = false;
    const hint = document.createElement('div'); hint.id = 'x3-hint';
    hint.textContent = 'space play/pause · ←/→ steps · click to seek · R restart' + (this.audioFns?.length ? ' · press any key for sound' : '');
    document.body.appendChild(hint);
    const stopA = () => { if (src) { try { src.stop(); } catch { } src = null; } };
    const playA = () => { stopA(); if (!abuf || !playing) return; src = actx.createBufferSource(); src.buffer = abuf; src.connect(actx.destination); src.start(0, Math.min(t, this.o.duration - 0.01)); a0 = actx.currentTime; t0 = t; };
    const wake = async () => {
      if (!this.audioFns?.length || actx || loadingAudio) return;
      loadingAudio = true; actx = new AudioContext(); hint.textContent = 'preparing sound…';
      abuf = await this.renderAudio(actx.sampleRate);
      hint.textContent = 'space play/pause · ←/→ steps · click to seek · R restart · sound on'; playA();
    };
    const seek = nt => { t = nt; playA(); };
    const marks = () => [0, ...this.steps.map(s => s.at), this.outroO?.at].filter(x => x != null);
    addEventListener('keydown', e => {
      wake();
      if (e.code === 'Space') { playing = !playing; e.preventDefault(); playing ? playA() : stopA(); }
      if (e.key === 'r' || e.key === 'R') seek(0);
      if (e.key === 'ArrowRight') { const m = marks().find(x => x > t + 0.05); if (m != null) seek(m); }
      if (e.key === 'ArrowLeft') { const m = marks().filter(x => x < t - 0.6).pop(); seek(m ?? 0); }
    });
    this.stage.addEventListener('click', e => {
      wake(); const r = this.stage.getBoundingClientRect(); seek(clamp01((e.clientX - r.left) / r.width) * this.o.duration);
    });
    const loop = now => {
      const dt = Math.min(0.1, (now - last) / 1000); last = now;
      if (playing) {
        t = src ? t0 + (actx.currentTime - a0) : t + dt;
        if (t >= this.o.duration) seek(0);
      }
      this.renderAt(t); requestAnimationFrame(loop);
    };
    requestAnimationFrame(loop);
  }
}

// ---------- Synth: deterministic, code-made sound design for explainers ----------
// All voices are scheduled into an OfflineAudioContext. Noise is seeded, so every render is identical.
export class Synth {
  constructor(ctx, dur) {
    this.ctx = ctx; this.dur = dur; this.sr = ctx.sampleRate;
    let seed = 1234567; const rnd = () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296) * 2 - 1;
    const nb = ctx.createBuffer(1, this.sr * 2, this.sr), d = nb.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = rnd();
    this.noiseBuf = nb;
    // master: compressor + soft room reverb
    this.out = ctx.createGain(); this.out.gain.value = 0.9;
    const comp = ctx.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 4; comp.attack.value = 0.003; comp.release.value = 0.15;
    this.bus = ctx.createGain(); this.bus.connect(comp); comp.connect(this.out); this.out.connect(ctx.destination);
    const ir = ctx.createBuffer(2, this.sr * 1.4, this.sr);
    for (let c = 0; c < 2; c++) { const x = ir.getChannelData(c); for (let i = 0; i < x.length; i++) x[i] = rnd() * Math.pow(1 - i / x.length, 3.2); }
    const rev = ctx.createConvolver(); rev.buffer = ir; this.wet = ctx.createGain(); this.wet.gain.value = 0.16;
    this.bus.connect(rev); rev.connect(this.wet); this.wet.connect(comp);
  }
  _env(g, t, peak, attack, decay) { g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(peak, t + attack); g.gain.exponentialRampToValueAtTime(0.0001, t + attack + decay); }
  _noise(t, len, filters, peak, attack, decay, pan = 0) {
    if (t < 0 || t > this.dur) return;
    const s = this.ctx.createBufferSource(); s.buffer = this.noiseBuf; s.loop = true;
    let node = s; for (const [type, f, q] of filters) { const b = this.ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; if (q) b.Q.value = q; node.connect(b); node = b; }
    const g = this.ctx.createGain(); this._env(g, t, peak, attack, decay); node.connect(g);
    const p = this.ctx.createStereoPanner(); p.pan.value = pan; g.connect(p); p.connect(this.bus);
    s.start(t, (t * 7.31) % 1.5); s.stop(t + attack + decay + 0.05);
  }
  _tone(t, f0, f1, sweep, peak, attack, decay, type = 'sine', pan = 0) {
    if (t < 0 || t > this.dur) return;
    const o = this.ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + sweep);
    const g = this.ctx.createGain(); this._env(g, t, peak, attack, decay); o.connect(g);
    const p = this.ctx.createStereoPanner(); p.pan.value = pan; g.connect(p); p.connect(this.bus);
    o.start(t); o.stop(t + attack + decay + 0.05);
  }
  /** Combustion / impact: low thump + burst. o: gain, pitch, pan */
  bang(t, o = {}) {
    const g = o.gain ?? 1, p = o.pitch ?? 1, pan = o.pan ?? 0;
    this._tone(t, 150 * p, 42 * p, 0.16, 0.9 * g, 0.003, 0.32, 'sine', pan);
    this._noise(t, 0.2, [['lowpass', 1100 * p, 0.7]], 0.75 * g, 0.002, 0.13, pan);
    this._noise(t, 0.05, [['bandpass', 2600 * p, 1.2]], 0.22 * g, 0.001, 0.035, pan);
  }
  /** Short gas release (exhaust blowdown, valve pop). */
  pop(t, o = {}) {
    const g = o.gain ?? 1, pan = o.pan ?? 0;
    this._noise(t, 0.15, [['bandpass', o.freq ?? 750, 1.1]], 0.5 * g, 0.002, 0.14, pan);
    this._tone(t, 95, 48, 0.1, 0.3 * g, 0.002, 0.12, 'sine', pan);
  }
  /** Airflow hiss over [t, t+len] (intake, exhaust, steam, fans). */
  hiss(t, len, o = {}) {
    if (t > this.dur || len <= 0) return;
    const g0 = o.gain ?? 0.2, s = this.ctx.createBufferSource(); s.buffer = this.noiseBuf; s.loop = true;
    const b = this.ctx.createBiquadFilter(); b.type = 'bandpass'; b.frequency.value = o.freq ?? 1600; b.Q.value = o.q ?? 0.8;
    const g = this.ctx.createGain(), up = Math.min(0.35 * len, 0.25);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(g0, t + up); g.gain.setValueAtTime(g0, t + len - up); g.gain.linearRampToValueAtTime(0, t + len);
    const p = this.ctx.createStereoPanner(); p.pan.value = o.pan ?? 0;
    s.connect(b); b.connect(g); g.connect(p); p.connect(this.bus); s.start(t, (t * 3.7) % 1.5); s.stop(t + len + 0.05);
  }
  /** Metallic tick (valve seating, latch, gear tooth). */
  tick(t, o = {}) { const g = o.gain ?? 1, pan = o.pan ?? 0; this._noise(t, 0.03, [['highpass', 3200]], 0.28 * g, 0.0005, 0.018, pan); this._tone(t, o.freq ?? 2300, (o.freq ?? 2300) * 0.97, 0.02, 0.08 * g, 0.0005, 0.03, 'triangle', pan); }
  /** Electric snap (spark, relay). */
  snap(t, o = {}) { const g = o.gain ?? 1; this._noise(t, 0.01, [['highpass', 5500]], 0.45 * g, 0.0003, 0.007, o.pan ?? 0); this._tone(t, 6800, 6000, 0.005, 0.06 * g, 0.0003, 0.006, 'square', o.pan ?? 0); }
  /** Soft paper/UI tick for cards. */
  ui(t) { this._noise(t, 0.04, [['bandpass', 4200, 2]], 0.05, 0.001, 0.03); this._tone(t, 1250, 1180, 0.03, 0.025, 0.001, 0.05, 'sine'); }
  /** Continuous machine sound following speedFn(t) (revs/s): hum + rattle. o: base, perRev, gain, rattle, rattleFreq */
  whir(speedFn, o = {}) {
    const step = 0.01, n = Math.ceil(this.dur / step) + 1, f = new Float32Array(n), gh = new Float32Array(n), gr = new Float32Array(n);
    for (let i = 0; i < n; i++) {
      const s = Math.max(0, speedFn(i * step));
      f[i] = (o.base ?? 40) + s * (o.perRev ?? 24);
      gh[i] = Math.min(1, s / (o.full ?? 6)) * (o.gain ?? 0.08);
      gr[i] = Math.min(1, s / (o.full ?? 6)) * (o.rattle ?? 0.04);
    }
    const osc = this.ctx.createOscillator(); osc.type = 'sawtooth'; osc.frequency.setValueCurveAtTime(f, 0, this.dur);
    const lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 420;
    const g1 = this.ctx.createGain(); g1.gain.setValueCurveAtTime(gh, 0, this.dur); osc.connect(lp); lp.connect(g1); g1.connect(this.bus);
    const nz = this.ctx.createBufferSource(); nz.buffer = this.noiseBuf; nz.loop = true;
    const bp = this.ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = o.rattleFreq ?? 2400; bp.Q.value = 1.4;
    const g2 = this.ctx.createGain(); g2.gain.setValueCurveAtTime(gr, 0, this.dur); nz.connect(bp); bp.connect(g2); g2.connect(this.bus);
    osc.start(0); nz.start(0); osc.stop(this.dur); nz.stop(this.dur);
  }
  /** Quiet room tone so silences are not dead. */
  room(gain = 0.012) { const s = this.ctx.createBufferSource(); s.buffer = this.noiseBuf; s.loop = true; const lp = this.ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 260; const g = this.ctx.createGain(); g.gain.value = gain; s.connect(lp); lp.connect(g); g.connect(this.bus); s.start(0); s.stop(this.dur); }
  /** Times where fn(t) passes phase + k·period going upward (e.g. crank angle crossing 360 mod 720). */
  crossings(fn, period, phase = 0, o = {}) {
    const out = [], dt = o.dt ?? 0.001; let prevT = o.from ?? 0, prevV = fn(prevT), prevK = Math.floor((prevV - phase) / period);
    for (let t = prevT + dt; t <= (o.to ?? this.dur); t += dt) {
      const v = fn(t), k = Math.floor((v - phase) / period);
      if (k > prevK) { const target = phase + k * period; out.push(prevT + (target - prevV) / (v - prevV || 1) * dt); }
      prevT = t; prevV = v; prevK = k;
    }
    return out;
  }
  /** Numeric speed of fn in units/s. */
  rate(fn, t, h = 0.004) { return (fn(t + h) - fn(t - h)) / (2 * h); }
}
