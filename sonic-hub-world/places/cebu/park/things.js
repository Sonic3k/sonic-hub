/* The park's movable things, each built once and set down many times (kit.js `swarm`): chairs, tables, umbrellas, stools,
   crates, bottles, lamps, bins, plants in pots. Each stands on y 0 at the origin; a chair looks along −z (its back is at
   +z). Shapes and colours as his pictures of 5–7/3/2021 show them; no maker's mark on anything. */
import * as THREE from 'three';
import { paint, tone, thing } from './kit.js';
import { P } from './mat.js';

const cache = new Map(), once = (k, f) => () => { let v = cache.get(k); if (!v) cache.set(k, v = f()); return v; };
/** a box of nx × ny × nz pieces whose every point fn moves: (x, y, z) in the box → where it goes; its normals follow */
export function bent(b, mat, w, h, d, nx, ny, nz, fn, o = {}) {
  const g = new THREE.BoxGeometry(w, h, d, nx, ny, nz), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const q = fn(p.getX(i), p.getY(i), p.getZ(i)); p.setXYZ(i, q[0], q[1], q[2]); } if (o.uv) { const uv = g.attributes.uv, n = g.attributes.normal; for (let i = 0; i < p.count; i++) uv.setXY(i, (Math.abs(n.getX(i)) > 0.5 ? p.getZ(i) : p.getX(i)) / o.uv[0], (Math.abs(n.getY(i)) > 0.5 ? p.getZ(i) : p.getY(i)) / o.uv[1]); } g.computeVertexNormals(); return b.geo(mat, g, o);
}
const WHITE = '#eef0ef', BLACK = '#191a1d', STEEL = '#c3c7c9';

/** the milk-tea shop's chair: white moulded frame, a pad of pale wood */
export const teaChair = once('teaChair', () => thing(b => {
  const w = paint(WHITE, 'satin'), wood = paint('#d9b98c', 'satin');
  for (const s of [-1, 1]) { b.tube(w, [[s * 0.2, 0, -0.2], [s * 0.195, 0.24, -0.185], [s * 0.19, 0.45, -0.18]], t => 0.013 + 0.006 * t, { seg: 6 }); b.tube(w, [[s * 0.2, 0, 0.235], [s * 0.196, 0.25, 0.2], [s * 0.19, 0.46, 0.185], [s * 0.193, 0.65, 0.215], [s * 0.19, 0.815, 0.252]], t => 0.014 + 0.005 * Math.sin(t * 3), { seg: 6 }); }
  b.rounded(w, -0.205, 0.425, -0.205, 0.205, 0.455, 0.2, 0.012, 2); b.rounded(wood, -0.175, 0.452, -0.18, 0.175, 0.466, 0.165, 0.007, 1);
  bent(b, w, 0.4, 0.33, 0.016, 8, 5, 1, (x, y, z) => [x * (1 - 0.06 * Math.max(0, y) / 0.165), 0.665 + y, 0.205 + (y + 0.165) * 0.17 + z - 0.1 * (0.04 - x * x)]);
}));
/** its table: a white top 60 cm square on a steel post and a foot of four arms */
export const teaTable = once('teaTable', () => thing(b => {
  const w = paint('#f3f3ef', 'gloss'), st = paint(STEEL, 'metal'), dk = paint('#45484b', 'metal');
  b.rounded(w, -0.3, 0.715, -0.3, 0.3, 0.745, 0.3, 0.008, 1); b.cyl(st, 0, 0.09, 0, 0.034, 0.62, { seg: 12 }); b.cyl(dk, 0, 0.69, 0, 0.09, 0.024, { seg: 12 }); b.cyl(dk, 0, 0.05, 0, 0.045, 0.06, { seg: 10 });
  for (let k = 0; k < 4; k++) { const a = Math.PI / 4 + k * Math.PI / 2, c = Math.cos(a), s = Math.sin(a); b.tube(dk, [[c * 0.03, 0.085, s * 0.03], [c * 0.14, 0.07, s * 0.14], [c * 0.29, 0.03, s * 0.29]], t => 0.022 - 0.009 * t, { seg: 6 }); b.cyl(paint(BLACK), c * 0.285, 0, s * 0.285, 0.018, 0.028, { seg: 8 }); }
}));
/** the brown wooden chairs in a row behind FPT's glass: a slatted back, a pad */
export const woodChair = once('woodChair', () => thing(b => {
  const w = paint('#6b4731', 'satin'), pad = paint('#3b2a20', 'cloth'); for (const s of [-1, 1]) { b.box(w, s * 0.2 - 0.018, 0, -0.2, s * 0.2 + 0.018, 0.44, -0.165); b.tube(w, [[s * 0.2, 0, 0.21], [s * 0.2, 0.44, 0.19], [s * 0.2, 0.9, 0.26]], 0.019, { seg: 6 }); } b.rounded(w, -0.22, 0.42, -0.21, 0.22, 0.455, 0.21, 0.01, 1); b.rounded(pad, -0.2, 0.45, -0.195, 0.2, 0.485, 0.19, 0.016, 2);
  for (const y of [0.56, 0.68, 0.8]) b.rbox(w, 0, y + 0.02, 0.205 + (y - 0.44) * 0.152, 0.38, 0.075, 0.016, 0, { rx: 8.6 });
}));
/** the round table before FPT's door: black top, steel stem and foot (.76 m high: read off his picture against the door) */
export const tallTable = once('tallTable', () => thing(b => {
  b.lathe(paint('#121316', 'gloss'), [[0, 0.734], [0.29, 0.734], [0.3, 0.746], [0.29, 0.76], [0, 0.76]], 0, 0, 0, { seg: 28 }); b.cyl(paint(STEEL, 'metal'), 0, 0.03, 0, 0.036, 0.71, { seg: 14 }); b.lathe(paint(STEEL, 'metal'), [[0.21, 0], [0.212, 0.012], [0.18, 0.024], [0.05, 0.04], [0.036, 0.07]], 0, 0, 0, { seg: 26 });
}));
/** black woven chairs and tables of the pyramid's garden */
export const rattanChair = once('rattanChair', () => thing(b => {
  /* a high back that leans and curves a little, a woven seat, thin square legs, arms of one bent tube each (IMG_5140, 5141) */
  const m = P.weave(), uv = [0.12, 0.12], leg = paint('#17181b', 'satin');
  b.rounded(m, -0.23, 0.375, -0.25, 0.23, 0.435, 0.24, 0.02, 2, { uv }); bent(b, m, 0.46, 0.56, 0.032, 6, 6, 1, (x, y, z) => [x * (1 + 0.04 * (y + 0.28)), 0.675 + y, 0.225 + (y + 0.28) * 0.15 + 0.05 * (y + 0.28) * (y + 0.28) + z - 0.045 * (1 - (x / 0.23) ** 2)], { uv });
  for (const s of [-1, 1]) { b.bar(leg, s * 0.215, 0, -0.235, s * 0.205, 0.39, -0.215, 0.028); b.bar(leg, s * 0.215, 0, 0.25, s * 0.205, 0.42, 0.215, 0.028); b.tube(leg, [[s * 0.222, 0.4, -0.2], [s * 0.255, 0.52, -0.215], [s * 0.268, 0.62, -0.16], [s * 0.27, 0.655, -0.05], [s * 0.265, 0.66, 0.1], [s * 0.235, 0.665, 0.25]], 0.0135, { seg: 6 }); }
}));
export const rattanTable = once('rattanTable', () => thing(b => {
  const m = P.weave(), uv = [0.12, 0.12]; b.rounded(m, -0.4, 0.665, -0.4, 0.4, 0.72, 0.4, 0.012, 1, { uv }); b.box(paint('#23262b', 'gloss'), -0.37, 0.72, -0.37, 0.37, 0.727, 0.37);
  for (const x of [-0.365, 0.365]) for (const z of [-0.365, 0.365]) b.box(m, x - 0.03, 0, z - 0.03, x + 0.03, 0.67, z + 0.03, { uv });
}));
/** the woven armchair (w .82) and sofa (w 1.4), their low table */
const seat = w => thing(b => {
  const m = P.weave(), uv = [0.12, 0.12], h = w / 2, cu = paint('#2b2d33', 'cloth');
  b.rounded(m, -h, 0.03, -0.4, h, 0.3, 0.4, 0.03, 2, { uv }); b.rounded(m, -h, 0.28, 0.26, h, 0.74, 0.4, 0.035, 2, { uv }); for (const s of [-1, 1]) b.rounded(m, s * h - (s > 0 ? 0.13 : 0), 0.28, -0.4, s * h + (s > 0 ? 0 : 0.13), 0.58, 0.36, 0.035, 2, { uv });
  const n = w > 1 ? 2 : 1, iw = (w - 0.27) / n; for (let k = 0; k < n; k++) { const x = -h + 0.135 + iw * k; b.rounded(cu, x + 0.005, 0.3, -0.39, x + iw - 0.005, 0.4, 0.26, 0.035, 3); }
});
export const rattanArmchair = once('rattanArmchair', () => seat(0.82)), rattanSofa = once('rattanSofa', () => seat(1.42));
export const rattanLow = once('rattanLow', () => thing(b => { b.rounded(P.weave(), -0.42, 0.02, -0.28, 0.42, 0.38, 0.28, 0.02, 1, { uv: [0.12, 0.12] }); b.box(paint('#1c2026', 'gloss'), -0.4, 0.38, -0.26, 0.4, 0.388, 0.26); }));
/** a garden umbrella of eight ribs, its cloth sagging between them, a fringe round its edge: r its reach, h the height of its edge; `side`: hung from an arm beside it */
const brolly = (r, h, cloth, lip, side) => thing(b => {
  const c = paint(cloth, 'cloth'), l = paint(lip, 'cloth'), pole = paint(side ? '#26282c' : '#d9d5c8', 'satin'), N = 8, S = 4, T = 5, top = h + r * 0.34, at = (k, t) => { const a = k / (N * S) * Math.PI * 2, f = (k % S) / S, sag = Math.sin(f * Math.PI), q = r * t * (1 - 0.085 * sag * t); return [Math.cos(a) * q, top - (top - h) * Math.pow(t, 1.18) - 0.03 * r * sag * t, Math.sin(a) * q]; };
  const pos = [], idx = []; for (let j = 0; j <= T; j++) for (let k = 0; k <= N * S; k++) pos.push(...at(k, j / T)); const W = N * S + 1; for (let j = 0; j < T; j++) for (let k = 0; k < N * S; k++) { const a = j * W + k; idx.push(a, a + 1, a + W, a + 1, a + W + 1, a + W); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(c, g);
  const e = [], ei = []; for (let k = 0; k <= N * S; k++) { const p = at(k, 1); e.push(p[0], p[1], p[2], p[0], p[1] - 0.17, p[2]); } for (let k = 0; k < N * S; k++) ei.push(2 * k, 2 * k + 1, 2 * k + 2, 2 * k + 1, 2 * k + 3, 2 * k + 2); const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(e, 3)); q.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(e.length / 3 * 2), 2)); q.setIndex(ei); q.computeVertexNormals(); b.geo(l, q);
  for (let k = 0; k < N; k++) { const a = at(k * S, 0.06), m = at(k * S, 0.97); b.bar(pole, a[0], a[1] - 0.02, a[2], m[0], m[1] - 0.012, m[2], 0.014); const i = at(k * S, 0.5); if (!side) b.bar(pole, 0, top - 0.75, 0, i[0], i[1] - 0.02, i[2], 0.012); }
  if (side) { b.tube(pole, [[r + 0.35, 0, 0], [r + 0.35, 1.7, 0], [r + 0.3, top + 0.1, 0], [r * 0.7, top + 0.42, 0], [r * 0.3, top + 0.36, 0], [0, top + 0.2, 0]], 0.03, { seg: 8 }); b.bar(pole, 0, top - 0.05, 0, 0, top + 0.22, 0, 0.03); b.box(paint('#33363a'), r - 0.1, 0, -0.45, r + 0.8, 0.07, 0.45); }
  else { b.cyl(pole, 0, 0, 0, 0.022, top + 0.06, { seg: 10 }); b.cyl(paint('#9a978e'), 0, 0, 0, 0.24, 0.09, { r2: 0.2, seg: 18 }); }
});
/** a square canopy 2.7 m wide of grey cloth hung from a mast beside it, a small second roof over the vent in its middle; the mast stands at +x */
export const umbrellaBlack = once('umbrellaBlack', () => thing(b => {
  const c = paint('#5a5c62', 'cloth'), l = paint('#2b2c30', 'cloth'), pole = paint('#5b6067', 'satin'), S = 1.35, RIM = 1.98, TOP = 2.5, n = 7;
  const roof = (s0, s1, y0, y1, sag) => { const pos = [], idx = []; for (let q = 0; q < 4; q++) { const at0 = pos.length / 3; for (let j = 0; j <= 4; j++) for (let i = 0; i <= n; i++) { const t = j / 4, u = i / n * 2 - 1, r = s1 + (s0 - s1) * t, a = q * Math.PI / 2, x = u * r, z = -r + sag * 0.5 * (1 - u * u) * t, y = y1 + (y0 - y1) * Math.pow(t, 1.1) - sag * (1 - u * u) * Math.sin(t * Math.PI) * 0.5; pos.push(x * Math.cos(a) - z * Math.sin(a), y, x * Math.sin(a) + z * Math.cos(a)); } const W = n + 1; for (let j = 0; j < 4; j++) for (let i = 0; i < n; i++) { const k = at0 + j * W + i; idx.push(k, k + 1, k + W, k + 1, k + W + 1, k + W); } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); return g; };
  b.geo(c, roof(S, 0.36, RIM, TOP - 0.08, 0.07)); b.geo(c, roof(0.46, 0.02, TOP - 0.05, TOP + 0.09, 0.02));
  for (let q = 0; q < 4; q++) { b.push(0, 0, 0, q * 90); const pos = [], idx = []; for (let i = 0; i <= 16; i++) { const u = i / 16 * 2 - 1, z = -S + 0.035 * (1 - u * u) + 0.012 * Math.sin(u * 17); pos.push(u * S, RIM, z, u * S, RIM - 0.2 + 0.012 * Math.sin(u * 9), z - 0.012); } for (let i = 0; i < 16; i++) idx.push(2 * i, 2 * i + 2, 2 * i + 1, 2 * i + 1, 2 * i + 2, 2 * i + 3); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(l, g); b.bar(pole, 0.05, TOP - 0.1, -0.05, S * 0.98, RIM - 0.015, -S * 0.98, 0.016); b.bar(pole, 0, TOP - 0.1, -0.05, 0, RIM - 0.03, -S * 0.96, 0.014); b.pop(); }
  b.bar(pole, S + 0.1, 0, 0, S + 0.1, 2.72, 0, 0.055, { t2: 0.055 }); b.bar(pole, S + 0.1, 2.7, 0, 0.2, TOP + 0.05, 0, 0.04, { t2: 0.05 }); b.bar(pole, S + 0.1, 1.5, 0, S * 0.62, 2.24, 0, 0.026, { t2: 0.026 }); b.box(paint('#3c4045'), S - 0.3, 0, -0.42, S + 0.55, 0.06, 0.42);
})), umbrellaWhite = once('umbrellaWhite', () => brolly(1.3, 2.05, '#e6e3da', '#e6e3da', false));
/** a table and its two benches in one, of dark boards on black steel, as stood before the 7-Eleven */
export const picnic = (top = '#4a382b', key = 'dark') => once('picnic' + key, () => thing(b => {
  const w = P.boards(top, 4), k = paint('#1b1c1e', 'satin'), uv = [1.2, 0.7]; b.rounded(w, -0.8, 0.71, -0.36, 0.8, 0.75, 0.36, 0.008, 1, { uv }); for (const s of [-1, 1]) b.rounded(w, -0.8, 0.42, s * 0.62 - 0.14, 0.8, 0.455, s * 0.62 + 0.14, 0.008, 1, { uv });
  for (const x of [-0.6, 0.6]) { b.bar(k, x, 0.02, -0.68, x, 0.71, -0.2, 0.045); b.bar(k, x, 0.02, 0.68, x, 0.71, 0.2, 0.045); b.bar(k, x, 0.4, -0.72, x, 0.4, 0.72, 0.04); }
}))();
/** a square stool and a bistro table of black steel */
export const stool = once('stool', () => thing(b => { const k = paint('#202226', 'satin'); b.rounded(P.boards('#6b4c33', 3), -0.17, 0.44, -0.17, 0.17, 0.475, 0.17, 0.01, 1, { uv: [0.6, 0.35] }); for (const x of [-1, 1]) for (const z of [-1, 1]) b.bar(k, x * 0.19, 0, z * 0.19, x * 0.14, 0.45, z * 0.14, 0.022); for (const s of [-1, 1]) { b.bar(k, -0.17, 0.18, s * 0.17, 0.17, 0.18, s * 0.17, 0.014); b.bar(k, s * 0.17, 0.18, -0.17, s * 0.17, 0.18, 0.17, 0.014); } }));
/** the white plastic chair every yard has */
export const plasticChair = (c = '#ecebe6', key = 'white') => once('plastic' + key, () => thing(b => {
  const w = paint(c, 'satin'); b.rounded(w, -0.22, 0.4, -0.22, 0.22, 0.43, 0.2, 0.012, 1); bent(b, w, 0.44, 0.42, 0.012, 7, 5, 1, (x, y, z) => [x * (1 - 0.1 * Math.max(0, y)), 0.63 + y, 0.2 + (y + 0.21) * 0.2 + z - 0.06 * (1 - (x / 0.22) ** 2)]);
  for (const s of [-1, 1]) { b.tube(w, [[s * 0.25, 0, -0.25], [s * 0.22, 0.42, -0.2]], 0.02, { seg: 5 }); b.tube(w, [[s * 0.25, 0, 0.27], [s * 0.22, 0.42, 0.18]], 0.02, { seg: 5 }); b.tube(w, [[s * 0.23, 0.42, -0.19], [s * 0.255, 0.62, -0.2], [s * 0.26, 0.655, -0.05], [s * 0.25, 0.65, 0.16], [s * 0.225, 0.6, 0.23]], 0.017, { seg: 5 }); }
}))();
/** a five-gallon water bottle, green or blue */
export const waterBottle = (c = '#1f8a4a', key = 'green') => once('water' + key, () => thing(b => { b.lathe(paint(c, 'gloss'), [[0.02, 0], [0.125, 0.004], [0.135, 0.03], [0.135, 0.1], [0.127, 0.115], [0.135, 0.13], [0.135, 0.22], [0.127, 0.235], [0.135, 0.25], [0.133, 0.34], [0.1, 0.4], [0.034, 0.43], [0.032, 0.47], [0.036, 0.475], [0.036, 0.495], [0, 0.496]], 0, 0, 0, { seg: 16 }); }))();
/** a black post with a lantern of glass on a white block of concrete: beside the garden's paths */
export const lantern = glow => once('lantern', () => thing(b => {
  const k = paint('#15161a', 'satin'); b.box(paint('#dcdad3'), -0.13, 0, -0.13, 0.13, 0.5, 0.13); b.cyl(k, 0, 0.5, 0, 0.045, 0.12, { r2: 0.03, seg: 10 }); b.cyl(k, 0, 0.6, 0, 0.026, 1.6, { seg: 10 }); b.cyl(k, 0, 2.18, 0, 0.05, 0.04, { seg: 10 });
  b.lathe(glow, [[0.05, 2.22], [0.088, 2.24], [0.088, 2.42], [0.05, 2.44]], 0, 0, 0, { seg: 10 }); for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283; b.bar(k, Math.cos(a) * 0.096, 2.21, Math.sin(a) * 0.096, Math.cos(a) * 0.096, 2.45, Math.sin(a) * 0.096, 0.012); } b.lathe(k, [[0.105, 2.2], [0.105, 2.225], [0.02, 2.225]], 0, 0, 0, { seg: 12 }); b.lathe(k, [[0.13, 2.445], [0.11, 2.47], [0.03, 2.53], [0.012, 2.56], [0, 2.575]], 0, 0, 0, { seg: 12 });
}))();
/** the low black box lamps by the drive, their sides of milky glass */
export const boxLamp = glow => once('boxLamp', () => thing(b => { const k = paint('#141518', 'satin'); b.box(glow, -0.115, 0.12, -0.115, 0.115, 0.52, 0.115); for (const x of [-1, 1]) for (const z of [-1, 1]) b.box(k, x * 0.12 - 0.018, 0, z * 0.12 - 0.018, x * 0.12 + 0.018, 0.56, z * 0.12 + 0.018); b.box(k, -0.14, 0.52, -0.14, 0.14, 0.57, 0.14); b.box(k, -0.138, 0, -0.138, 0.138, 0.12, 0.138); }))();
/** a bin with a swing lid, silver with a blue band */
export const bin = once('bin', () => thing(b => { b.rounded(paint('#a9adb0', 'metal'), -0.21, 0.02, -0.21, 0.21, 0.72, 0.21, 0.03, 2); b.rounded(paint('#2a4f8c', 'satin'), -0.215, 0.56, -0.215, 0.215, 0.66, 0.215, 0.03, 2); b.rounded(paint('#3a3d42', 'satin'), -0.2, 0.72, -0.2, 0.2, 0.9, 0.2, 0.09, 4); }));
/** a garden lamp as a short black post, its light in a slatted white band under the cap (IMG_4636, 5152), 80 cm */
export const postLamp = glow => once('postLamp', () => thing(b => { const k = paint('#17191b', 'satin'), w = paint('#e9ebe8', 'satin'); b.cyl(k, 0, 0, 0, 0.066, 0.5, { seg: 16 }); b.cyl(glow, 0, 0.5, 0, 0.05, 0.2, { seg: 14 }); for (let i = 0; i < 4; i++) b.cyl(w, 0, 0.515 + i * 0.05, 0, 0.067, 0.012, { seg: 16, cast: false }); b.lathe(k, [[0.068, 0.7], [0.07, 0.74], [0.062, 0.785], [0.03, 0.81], [0, 0.813]], 0, 0, 0, { seg: 16 }); }))();
/** a small spotlight on a spike in the grass, looking up along −z */
export const spot = glow => once('spot', () => thing(b => { const k = paint('#191a1c', 'satin'); b.cyl(k, 0, 0, 0, 0.012, 0.16, { seg: 6 }); b.bar(k, 0, 0.16, 0.06, 0, 0.26, -0.08, 0.13, { round: true, seg: 14 }); b.bar(glow, 0, 0.261, -0.081, 0, 0.268, -0.09, 0.105, { round: true, seg: 14 }); }))();
/** a post with its stripes wound round it, for a chain: 74 cm */
export const chainPost = once('chainPost', () => thing(b => { const g = new THREE.CylinderGeometry(0.052, 0.052, 0.7, 20, 1, true), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setY(i, uv.getY(i) * 0.7 / 0.125); b.put(P.stripe(), g, 0, 0.35, 0); b.cyl(paint('#dcdad2', 'satin'), 0, 0.7, 0, 0.058, 0.035, { seg: 16 }); b.lathe(paint('#dcdad2', 'satin'), [[0.05, 0.735], [0.035, 0.755], [0, 0.76]], 0, 0, 0, { seg: 16 }); }));
/** a traffic cone, 70 cm, its orange gone dull */
export const cone = once('cone', () => thing(b => { b.box(paint('#2a2220'), -0.17, 0, -0.17, 0.17, 0.03, 0.17); b.cyl(paint('#c8502c', 'satin'), 0, 0.03, 0, 0.125, 0.52, { r2: 0.045, seg: 16 }); b.cyl(paint('#2a2220'), 0, 0.55, 0, 0.044, 0.14, { r2: 0.022, seg: 12 }); }));
/** a striped bollard, black and white */
export const bollard = once('bollard', () => thing(b => { for (let k = 0; k < 6; k++) b.cyl(paint(k % 2 ? '#e8e6df' : '#1d1e20', 'satin'), 0, k * 0.15, 0, 0.075, 0.151, { seg: 14 }); b.sphere(paint('#1d1e20', 'satin'), 0, 0.9, 0, 0.075, { seg: 14, sy: 0.5 }); }));
/** a cup of milk tea with its domed lid and wide straw, in one of a few flavours */
export const teaCup = (c = '#c79a6b', straw = '#d9483b', key = c) => once('cup' + key, () => thing(b => {
  b.lathe(paint(c, 'gloss'), [[0, 0.004], [0.027, 0.004], [0.029, 0.01], [0.0405, 0.112], [0, 0.112]], 0, 0, 0, { seg: 12 }); b.lathe(paint('#2a1712', 'gloss'), [[0.0285, 0.004], [0.0318, 0.03], [0, 0.03]], 0, 0.0005, 0, { seg: 12 }); b.lathe(paint('#f0f2f1', 'gloss'), [[0.0435, 0.112], [0.0445, 0.116], [0.036, 0.142], [0.012, 0.152], [0, 0.152]], 0, 0, 0, { seg: 12 }); b.tube(paint(straw, 'satin'), [[0.003, 0.09, 0], [0.012, 0.215, 0.006]], 0.0055, { seg: 6 });
}))();
/** a terracotta or white pot (the plant in it is set by plants.js) */
export const pot = (c = '#dcdad2', key = c) => once('pot' + key, () => thing(b => { b.lathe(paint(c, 'satin'), [[0.13, 0], [0.19, 0.3], [0.21, 0.32], [0.21, 0.36], [0.18, 0.36], [0.17, 0.3], [0, 0.3]], 0, 0, 0, { seg: 18 }); }))();
