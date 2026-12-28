/* The trees of the street: the willow-leaved ones on the parkway, their thin leaves hanging, the first of them beside his car (its trunk, its limbs and the sawn stub by IMG_1309); the five great dark ones before the storage's wall; the one across that a
   yellow lamp lights from below; the shrubs. Limb by limb where he saw them near (engine/boughs.js), masses of leaves for the rest. */
import * as THREE from 'three';
import { boughAt, sprayMaterial } from '../../engine/boughs.js';
import { plantMaterial, mergePlants } from '../../engine/plants.js';
import { lit, shine, twin } from '../../engine/nightlight.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { WILGAS, DARK, floorAt, ground, KERB } from './plan.js';

/** bark: long furrows between grey-brown plates, broken across */
export const barkTex = () => canvasTex(512, 512, (g, w, h) => { const G = rng(21); g.fillStyle = '#8d7a68'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 620; i++) { const x = G() * w, y = G() * h, a = 14 + 34 * G(), b = 40 + 130 * G(), v = 100 + 105 * G(); for (const dx of [0, w, -w]) for (const dy of [0, h, -h]) { g.fillStyle = `rgba(${v | 0},${v * 0.86 | 0},${v * 0.72 | 0},0.5)`; g.beginPath(); g.ellipse(x + dx, y + dy, a / 2, b / 2, (G() - 0.5) * 0.1, 0, 7); g.fill(); } }
  for (let i = 0; i < 150; i++) { let x = G() * w, y = G() * h; const l = 60 + 190 * G(), k = 2.5 + 8 * G() * G(), W = []; for (let t = 0; t <= l; t += 8) { x += (G() - 0.5) * 5; W.push([x, y + t]); } for (const dx of [0, w, -w]) for (const dy of [0, -h]) { g.strokeStyle = 'rgba(34,24,17,0.74)'; g.lineWidth = k; g.lineCap = 'round'; g.beginPath(); W.forEach((p, i) => (i ? g.lineTo(p[0] + dx, p[1] + dy) : g.moveTo(p[0] + dx, p[1] + dy))); g.stroke(); g.strokeStyle = 'rgba(214,192,164,0.28)'; g.lineWidth = 1.3; g.beginPath(); W.forEach((p, i) => (i ? g.lineTo(p[0] + dx + k * 0.7, p[1] + dy) : g.moveTo(p[0] + dx + k * 0.7, p[1] + dy))); g.stroke(); } }
  for (let i = 0; i < 260; i++) { g.strokeStyle = 'rgba(48,36,26,0.4)'; g.lineWidth = 1 + G(); const x = G() * w, y = G() * h; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 6 + 14 * G(), y + (G() - 0.5) * 7); g.stroke(); } });

/** a limb of bark along points [x, y, z, radius], smooth, its skin furrowed; into a Soup */
export function limb(S, Q, seg = 18, o = {}) {
  const P = []; for (let i = 0; i < Q.length - 1; i++) { const a = Q[Math.max(0, i - 1)], b = Q[i], c = Q[i + 1], d = Q[Math.min(Q.length - 1, i + 2)], n = Math.max(2, Math.ceil(Math.hypot(c[0] - b[0], c[1] - b[1], c[2] - b[2]) / (o.step ?? 0.09))); for (let j = i ? 1 : 0; j <= n; j++) { const t = j / n; P.push([0, 1, 2, 3].map(k => 0.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t * t * t))); } }
  const base = S.p.length / 3, col = o.col || [1, 1, 1], U = Math.max(1, Math.round(2 * Math.PI * Q[0][3] / 0.42)), G = rng(o.seed ?? 3), F = Array.from({ length: 6 }, () => [2 + (G() * 5 | 0) * 2, G() * 6.28, (G() - 0.5) * 2.2, 0.4 + 0.6 * G()]); let u = [1, 0, 0], run = 0;
  P.forEach((p, i) => { const q = P[Math.min(P.length - 1, i + 1)], r = P[Math.max(0, i - 1)]; let d = [q[0] - r[0], q[1] - r[1], q[2] - r[2]]; const l = Math.hypot(...d) || 1; d = d.map(v => v / l); const e = u[0] * d[0] + u[1] * d[1] + u[2] * d[2]; u = u.map((v, k) => v - d[k] * e); const m = Math.hypot(...u) || 1; u = u.map(v => v / m); const v = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]]; if (i) run += Math.hypot(p[0] - P[i - 1][0], p[1] - P[i - 1][1], p[2] - P[i - 1][2]);
    for (let j = 0; j <= seg; j++) { const a = j / seg * 6.28319, w = F.reduce((s, [k, f, t, z]) => s + z * Math.sin(a * k + f + run * t), 0) / 6, R = p[3] * (1 + 0.075 * w), n = [0, 1, 2].map(k => u[k] * Math.cos(a) + v[k] * Math.sin(a)), s = 1 + 0.35 * w; S.v([0, 1, 2].map(k => p[k] + n[k] * R), n, [j / seg * U, run / 0.62], col.map(c => c * s)); } });
  for (let i = 0; i < P.length - 1; i++) for (let j = 0; j < seg; j++) { const q = base + i * (seg + 1) + j; S.i.push(q, q + 1, q + seg + 2, q, q + seg + 2, q + seg + 1); }
}

/* the first tree, beside the car: its trunk and limbs as IMG_1309 has them, [how far east, how high, how far north of its foot, how thick]. The limbs that go south hang over the car and the roadway */
const FIRST = {
  trunk: [[0, -0.12, 0, 0.36], [0, 0.18, 0, 0.30], [0, 0.6, 0, 0.268], [0.0, 1.1, 0.01, 0.262], [0.0, 1.55, 0.02, 0.275], [0.0, 1.88, -0.02, 0.255], [0.02, 2.12, -0.05, 0.12]],
  limbs: [
    [[0.0, 1.42, -0.12, 0.15], [0.03, 1.72, -0.42, 0.115], [0.05, 2.05, -0.72, 0.10], [0.08, 2.5, -0.98, 0.09], [0.12, 3.0, -1.18, 0.078], [0.2, 3.7, -1.35, 0.06], [0.3, 4.6, -1.5, 0.045]],
    [[0.0, 1.95, -0.10, 0.20], [-0.03, 2.42, -0.36, 0.165], [-0.08, 2.80, -0.72, 0.135], [-0.15, 3.02, -1.15, 0.12], [-0.2, 3.2, -1.6, 0.105], [-0.25, 3.32, -2.1, 0.09], [-0.3, 3.38, -2.7, 0.075], [-0.4, 3.62, -3.4, 0.055]],
    [[0.02, 1.72, -0.02, 0.10], [0.04, 2.05, 0.02, 0.165], [0.08, 2.5, 0.10, 0.155], [0.12, 3.0, 0.17, 0.14], [0.15, 3.6, 0.18, 0.12], [0.2, 4.6, 0.05, 0.09], [0.2, 5.8, -0.1, 0.06]],
    [[0.02, 1.45, 0.12, 0.17], [0.06, 1.9, 0.55, 0.135], [0.1, 2.28, 0.90, 0.125], [0.12, 2.6, 1.22, 0.115], [0.15, 2.95, 1.6, 0.10], [0.2, 3.6, 2.1, 0.08], [0.25, 4.5, 2.6, 0.055]],
  ],
};
/* the second and the third (IMG_1308) */
const SECOND = [[[0, 1.6, -0.02, 0.13], [0, 2.4, -0.36, 0.105], [0.05, 3.1, -0.60, 0.085], [0.1, 3.9, -0.66, 0.065], [0.1, 5.0, -0.7, 0.045]], [[0, 1.7, 0, 0.12], [-0.1, 2.7, -0.05, 0.10], [-0.15, 3.8, -0.12, 0.08], [-0.2, 5.0, -0.2, 0.05]], [[0, 1.75, 0.03, 0.13], [0, 2.55, 0.26, 0.11], [0.03, 3.2, 0.62, 0.10], [0.05, 3.62, 1.05, 0.085], [0.08, 4.3, 1.33, 0.07], [0.1, 5.1, 1.7, 0.045]]];
const THIRD = [[[0, 1.2, -0.02, 0.11], [0, 2.0, -0.45, 0.09], [0.05, 2.75, -0.86, 0.075], [0.1, 3.9, -1.1, 0.05]], [[0, 1.4, 0, 0.11], [-0.1, 2.2, -0.05, 0.09], [-0.2, 3.1, -0.32, 0.07], [-0.2, 4.4, -0.4, 0.04]], [[0, 1.4, 0.04, 0.12], [0, 2.15, 0.42, 0.095], [0.05, 2.9, 0.72, 0.08], [0.1, 4.2, 1.0, 0.05]]];

/** the wood of a mesh above a height only: what is under it is drawn by its own limbs here */
function over(g, y) { const p = g.attributes.position, I = g.index.array, J = []; for (let i = 0; i < I.length; i += 3) if ((p.getY(I[i]) + p.getY(I[i + 1]) + p.getY(I[i + 2])) / 3 > y) J.push(I[i], I[i + 1], I[i + 2]); g.setIndex(J); return g; }

export function buildTrees({ S, scene, light, bushes }) {
  const wood = lit(twin(plantMaterial())), leaf = lit(twin(sprayMaterial())), W = [], L = [], stems = [], y0 = (E, N) => floorAt(E, N) - 0.04;
  const set = (E, N, P) => P.map(([e, y, n, r]) => [E + e, y0(E, N) + y, -(N + n), r]), BARK = [0.50, 0.41, 0.29], PALE = [1.2, 0.93, 0.72];   // (the first stands in the light of a lamp behind him, the others in the one ahead: IMG_1309, IMG_1308)
  /* the parkway's */
  WILGAS.forEach(([E, N, t, r, h, fork, lean], i) => {
    const F = [FIRST.limbs, SECOND, THIRD, null][i], arms = F ? F.map(a => a.slice(1).map(([e, y, n]) => [e, y, -n])) : undefined;
    const skin = i ? PALE : BARK; if (F) { limb(S.bark, set(E, N, i ? [[0, -0.12, 0, t * 2.3], [0, 0.03, 0, t * 1.75], [0, 0.18, 0, t * 1.25], [0, 0.5, 0, t * 1.03], [0, 1.1, 0, t * 0.95], [0, fork - 0.3, 0, t * 1.02], [0, fork + 0.1, 0, t * 0.8]] : FIRST.trunk), i ? 14 : 30, { col: skin, seed: 3 + i, step: i ? 0.14 : 0.06 }); F.forEach((a, k) => limb(S.bark, set(E, N, a), i ? 9 : 16, { col: skin, seed: 9 + k + i * 5, step: i ? 0.18 : 0.10 })); }
    const o = boughAt({ at: [E, y0(E, N), -N], h, r, low: i ? 3.3 : 3.5, fork, trunk: F ? t * 0.7 : t, way: F ? [[0, fork * 0.6, 0], [0, fork, 0]] : undefined, arms, skirt: [i === 3 ? 60 : 46, i === 3 ? 2.0 : 1.5], limbs: 5, n: Math.round(r * r * 12), per: 6, size: 0.42, lean: [0, -lean], spray: 'gum', dome: 0.8, wave: 1.7, hang: -0.95, mass: Math.round(r * r * 5), massSize: 0.42, seed: 15 + i * 7, turn: i * 1.7, tint: i === 3 ? '#a3a44e' : '#363d23', tint2: i === 3 ? '#d2cf7c' : '#545c36', bark: '#8d7a68', dim: 0.95 });
    W.push(F ? over(o.wood, y0(E, N) + 3.45) : o.wood); L.push(o.leaves); stems.push([E, N, t + 0.08]);
    { const f = boughAt({ at: [E, y0(E, N), -N], h: h - 0.3, r: r * 0.96, low: i ? 3.6 : 3.8, fork, trunk: 0.02, lean: [0, -lean], limbs: 5, n: Math.round(r * r * 7), per: 0, spray: 'twig', dome: 0.8, bare: 99, far: true, mass: Math.round(r * r * (i === 3 ? 26 : 17)), massSize: 0.50, hang: -0.5, seed: 77 + i * 5, tint: i === 3 ? '#9b9e48' : '#2c331c', tint2: i === 3 ? '#cbc974' : '#454d2c', dim: 0.9 }); L.push(f.leaves); }   // (a fine haze of small leaves through the crown)
  });
  { const [E, N] = WILGAS[0], y = y0(E, N), d = [0.66, 0.14, 0.74], a = [E + 0.06, y + 1.70, -(N - 0.07)], b = a.map((v, k) => v + d[k] * 0.30), u = [0.746, 0, -0.666], w = [d[1] * u[2] - d[2] * u[1], d[2] * u[0] - d[0] * u[2], d[0] * u[1] - d[1] * u[0]]; limb(S.bark, [[...a, 0.15], [...a.map((v, k) => v + d[k] * 0.18), 0.125], [...b, 0.105]], 18, { col: BARK, step: 0.05 }); const P = [b.map((v, k) => v + d[k] * 0.012)], T = [], n = 20; for (let i = 0; i < n; i++) { const q = i / n * 6.2832; P.push(b.map((v, k) => v + (u[k] * Math.cos(q) + w[k] * Math.sin(q)) * 0.107)); T.push([0, i + 1, (i + 1) % n + 1], [0, (i + 1) % n + 1, i + 1]); } S.plaster.poly(P, T, d, p => [p[1] * 2, p[2] * 2], [0.50, 0.37, 0.21]); }   // (a limb sawn off, its cut face toward him)

  /* the great dark ones: a trunk that parts low into limbs that climb close together, a crown like a flame, thick to its edge, in rounded lumps */
  const flame = ([E, N, t, r, h, off], i, T = ['#2c3823', '#465332', '#1c2417', '#26301d'], dim = 0.62, wood = 0.34) => { const G = rng(60 + i), y = y0(E, N), low = 4.0 + 0.6 * G(), n = 5; limb(S.bark, set(E, N, [[0, -0.1, 0, t * 1.5], [0, 0.4, 0, t * 1.12], [0.03, 1.3, 0, t], [0, 1.9, 0.02, t * 1.05]]), 13, { col: [0.50 * wood, 0.36 * wood, 0.27 * wood], seed: 30 + i, step: 0.2 });
    for (let k = 0; k < n; k++) { const a = k / n * 6.283 + G(), d = 0.30 * r * (0.7 + 0.5 * G()); limb(S.bark, set(E, N, [[0.1 * Math.cos(a), 1.6, 0.1 * Math.sin(a), t * 0.55], [d * 0.6 * Math.cos(a), 2.5, d * 0.6 * Math.sin(a), t * 0.42], [d * Math.cos(a), 3.6, d * Math.sin(a), t * 0.34], [d * 1.15 * Math.cos(a), 5.6, d * 1.15 * Math.sin(a), t * 0.2]]), 7, { col: [0.44 * wood, 0.32 * wood, 0.24 * wood], seed: 40 + k, step: 0.4 }); }
    const F = [[0, 0.40], [0.07, 0.80], [0.18, 1], [0.34, 0.92], [0.5, 0.74], [0.65, 0.58], [0.8, 0.37], [0.93, 0.18], [1.01, 0.03]], wide = v => { const j = Math.max(1, F.findIndex(p => p[0] >= v)), [a, b] = [F[j - 1], F[j]]; return r * (a[1] + (b[1] - a[1]) * (v - a[0]) / (b[0] - a[0])); }, m = Math.round(20 + r * h * 0.42); for (let k = 0; k < m; k++) { const v = Math.pow((k + 0.5) / m, 1.25), R = wide(v), a = k * 2.39996 + 0.6 * G(), s = Math.min(1.45, 0.62 + 0.22 * R + 0.25 * G()), q = Math.max(0, R - 0.72 * s) * (0.86 + 0.18 * G()), lx = off * Math.min(1, v * 2.2); const o = boughAt({ at: [E + lx + Math.cos(a) * q, y + low + (h - low) * v - 0.9 * s, -(N + Math.sin(a) * q)], h: 1.9 * s, r: 1.0 * s, low: 0.1, fork: 0.5, trunk: 0.03, limbs: 3, n: 10, per: 0, spray: 'needle', far: true, bare: 99, mass: 12, massSize: 0.74 * s, dome: 0.2, hang: 0.3, seed: 100 + i * 40 + k, tint: T[0], tint2: T[1], dim }); L.push(o.leaves); }
    for (let k = 0; k < 8; k++) { const v = 0.06 + k / 8 * 0.86, R = wide(v) * 0.62; const o = boughAt({ at: [E + off * Math.min(1, v * 2.2), y + low + (h - low) * v - 1.6, -N], h: 3.6, r: Math.max(0.8, R * 1.1), low: 0.1, fork: 0.5, trunk: 0.03, limbs: 3, n: 8, per: 0, spray: 'gloss', far: true, bare: 99, mass: 9, massSize: 1.25, dome: 0.1, seed: 900 + i * 40 + k, tint: T[2], tint2: T[3], dim: dim * 0.73 }); L.push(o.leaves); }
    stems.push([E, N, t + 0.1]); };
  DARK.forEach((d, i) => flame(d, i)); flame([-70.5, -21.8, 0.3, 5.6, 15.5, 0.0], 7, ['#8d8258', '#b0a272', '#5a5238', '#6e6444'], 0.95, 0.8);
  /* across the drive: the tree a yellow lamp lights from below, darker ones behind it and down the street */
  const far = (E, N, r, h, tint, tint2, k = 1, low = 0.28) => { const o = boughAt({ at: [E, y0(E, N), -N], h, r, low: h * low, fork: h * 0.22, trunk: 0.10 + r * 0.035, limbs: 5, n: Math.round(r * r * 3), per: 0, spray: 'needle', dome: 0.35, far: true, bare: 5, mass: Math.round(r * r * 7 * k), massSize: 0.9, hang: 0.1, seed: 300 + Math.round(E * 3 + N), tint, tint2, bark: '#6d5847', dim: 0.85 }); W.push(o.wood); L.push(o.leaves); };
  far(-76.0, -27.5, 7.0, 21.5, '#5a5a3a', '#7a7650', 1.2, 0.2);
  for (const [x, r] of [[-84, 4.6], [-94, 5.4], [-103.6, 5.4], [-112.6, 5.2], [-122.6, 5.4], [-133.6, 5.2], [-144.6, 5.2]]) far(x, -14.9, r, 11.5, '#3f4a2c', '#5e693f', 0.7, 0.3);
  for (const [x, n, r, h] of [[-104, 3.6, 3.4, 7.5], [-128, 3.4, 3.8, 8], [-150, 3.4, 4, 8.5], [-172, 3.4, 4, 8.5], [-196, 3.3, 4.2, 9], [-170, -15, 5, 11], [-200, -15, 5, 11], [-226, -15, 5, 10], [-250, 3.4, 4, 9], [17.7, 8.4, 4.6, 8.4], [40, 6.0, 2.6, 5], [80.5, 9.5, 4.2, 10], [30, -17.0, 3.2, 6.5], [109, -18, 3.4, 7]]) far(x, n, r, h, '#46502f', '#66713f', 0.7, 0.3);
  /* the dark mass of trees north of the park (IMG_1309, right) */
  for (const [x, n, r, h] of [[-58, 96, 6, 12], [-46, 104, 6.5, 13], [-34, 100, 6, 11], [-22, 108, 7, 14], [-8, 104, 6.5, 13], [6, 100, 6, 12], [-14, 52, 3.4, 7], [-52, 80, 3.4, 8], [-50.4, 63, 2.8, 5.5], [-40, 84, 3, 6]]) far(x, n, r, h, '#333d25', '#475231', 0.6, 0.2);
  /* the street trees along Ladeene: small round heads before the houses */
  for (let n = 12; n < 130; n += 13.4) far(-88.2, n + 2, 2.1, 5.0, '#46502f', '#66713f', 1.2, 0.34); for (let n = 20; n < 60; n += 12) far(-68.6, n, 1.4, 3.6, '#4d5a33', '#6f7b45', 1.4, 0.36);
  /* the shrubs by the wall */
  bushes.forEach(({ e, w, h, n }, i) => { const k = Math.max(1, Math.round(w / 0.55)); for (let j = 0; j < k; j++) { const E = e + (k > 1 ? (j / (k - 1) - 0.5) * (2 * w - 0.7) : 0), y = ground(E, n) + KERB - 0.1; const o = boughAt({ at: [E, y, -n], h: h + 0.12, r: Math.max(0.42, w / k * 1.15), low: 0.02, fork: 0.1, trunk: 0.02, limbs: 4, n: 20, per: 2, size: 0.26, spray: 'gloss', dome: 0.1, bare: 99, far: false, mass: 12, massSize: 0.34, hang: 0.4, seed: 500 + i * 9 + j, tint: '#39442a', tint2: '#59653c', dim: 0.8 }); W.push(o.wood); L.push(o.leaves); } });
  const add = (g, m, name, wrap) => { const o = new THREE.Mesh(shine(mergePlants(g), light, wrap), m); o.name = name; scene.add(o); return o.geometry.index ? o.geometry.index.count / 3 : o.geometry.attributes.position.count / 3; };
  const t = add(W, wood, 'limbs', 0.2) + add(L, leaf, 'leaves', 0.75); return { stems, trees: WILGAS.length + DARK.length, tris: t };
}
