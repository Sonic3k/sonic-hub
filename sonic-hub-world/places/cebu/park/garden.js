/* The ground between the office and Avida, and what stands on it out of doors: V. Padriga Street with the turning loop
   before eBloc 3, its hedge island, the sign and the tenants' pylon; the bank and its steps; Garden Bloc's lawns, trees
   and paths of concrete slabs; the parking ground at its west side; poles, wires, lamps, benches.
   The streets and paths are the map's (OpenStreetMap); the loop's kerb, the island, the low wall, the sign and the pylon
   are placed off the office's picture of the drop-off (their outlines: plan.json). */
import * as THREE from 'three';
import { rng } from '../../../engine/tex.js';
import { paint } from './kit.js';
import { P } from './mat.js';
import * as T from './things.js';
import { HB, E, STREET, WALK, ROADS, ofE, height, drape, band, kerb, flags, steps, terrain, within, field } from './lay.js';
import { trees, tufts, litter, clumps, greatLeaves, strips } from './planting.js';
import { pole, wire } from './pyramid.js';
import { plainCars } from './vehicles.js';
import { boughs, canopy } from './trees.js';
import BOUGHS from './boughs.json';
import PLAN from './plan.json';

export const STREETS = PLAN.streets;                                                      // V. Padriga with its loop, the drive behind, the ramp up to the parking ground, its strip of concrete: [outline, holes]
/* the garden's paths of slabs: [line, width, slabs across, options] */
const WAYS = [
  [[[-40.4, -68.7], [-18.7, -114]], 3.9, 5, { from: 1.2, to: 2.2, seed: 4, len: [0.62, 1.3], split: 0.12 }], [[[51.3, -26.4], [-37.6, -67.3]], 2.2, 3, { seed: 5, to: 0.5 }], [[[-44.6, -70.4], [-69.5, -80.6]], 2.2, 3, { seed: 6 }],
  [[[-16.6, -114.9], [19.3, -99]], 3.8, 4, { from: 1, to: 1.6, seed: 7, len: [0.9, 1.25], split: 0.08, miss: 0.03, skip: (x, z) => { const [s, d] = [(x - 29.75) * -0.9107 - (z + 145.5) * 0.4131, (z + 145.5) * 0.9107 - (x - 29.75) * 0.4131]; return s > 4.9 && s < 11.9 && d > 44; } }], [[[20.9, -98.6], [36.8, -133.5], [43.9, -149]], 3.8, 2, { from: 2.4, seed: 14, len: [1.1, 1.42], split: 0.06, tone: [0.55, 0.62, 0.72] }], [[[22, -97.7], [77.8, -70.8], [97.8, -62.2]], 2.2, 3, { from: 1.4, seed: 8 }], [[[-17.4, -116.7], [-4.4, -159.5], [0.6, -168.6]], 2.2, 3, { from: 1.4, seed: 9 }], [[[-43.6, -127.2], [-19.3, -116.1]], 2.2, 3, { to: 1.2, seed: 10 }], [[[-29.5, -24.2], [-12, -55.7]], 1.8, 2, { from: 0.4, to: 1, seed: 11 }],
  [[[-36.4, -32.6], [-19.2, -42.6]], 1.9, 2, { seed: 12, len: [0.85, 1] }], [[[-28.9, -38.9], [-36.2, -33.4]], 1.9, 2, { seed: 13, len: [0.85, 1] }],
];
const RINGS = [[-41.4, -65.9, 3.15, 1.5], [-17.9, -115.3, 2.0, 0.55], [20.3, -98.1, 2.1, 0.55]];
const DAILY = [[24.8, 15.2], [30.5, 7.3], [51.3, -26.4], [77.8, -70.8], [85, -84], [99, -108], [102.2, -112.6]];                         // his way home: from V. Padriga across the garden's corner to I. Villa
const TOP = [[33, 11], [22.1, 3.4], [-65.1, -43], [-70.4, -46.6]];                                                               // the concrete walk along the top of the bank

/* the great slabs about the tables before the pyramid's glass face: their corner and way off the joints in IMG_5140 and 5141; the small pyramids stand free */
const SMALL = [[-30.5, -42.1, 2.35], [-25.7, -51, 1.7], [-22.4, -44.4, 1.35]], SEATS = { seed: 9, at: [-18.3, -48.95], deg: 155.7, lu: 1.42, lv: 1.5, gap: 0.14, poly: [[-15.3, -50.7], [-25.9, -54.6], [-28.0, -46.8], [-26.9, -44.2], [-25.4, -38.8], [-20.6, -39.6], [-15.6, -45.4]], skip: (x, z) => SMALL.some(c => Math.hypot(x - c[0], z - c[1]) < c[2] + 0.45) };
export function ground(b, env, parent) {
  const [road, tar] = [P.road(), P.tar()], R = rng(8);
  for (const [r, h] of PLAN.earth) b.geo(terrain(), drape(r, WALK - 0.02, { holes: h }), { cast: false });
  ROADS.length = 0; for (const [k, [ring, holes]] of Object.entries(STREETS)) { ROADS.push([ring, holes]); b.geo(k === 'drive' ? tar : road, drape(ring, k === 'parking' ? WALK + 0.01 : 0, { holes, uv: [3, 3], turn: E.deg, tint: (x, z) => 0.94 + 0.1 * Math.sin(x * 0.31 + z * 0.17) * Math.cos(z * 0.23) }), { cast: false }); }
  const kb = P.conc('#a8a49a', 21, 5), K = PLAN.kerbs, isl = STREETS.padriga[1][0]; kerb(b, kb, K.south); kerb(b, kb, K.east); kerb(b, kb, K.north); kerb(b, kb, K.vS2); for (const m of PLAN.medians) kerb(b, kb, [...m, m[0]]); kerb(b, paint('#54575a'), [...isl, isl[0]], { w: 0.2, h: 0.18 });
  /* joints of the poured slabs: across the street every 4.5 m, one along it */
  const jt = paint('#4a4741'); const line = (p, q, w) => { const n = Math.max(1, Math.ceil(Math.hypot(q[0] - p[0], q[1] - p[1]) / 2.6)), pts = Array.from({ length: n + 1 }, (_, i) => ofE(p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n)); b.geo(jt, drape(band(pts, w), 0.006), { cast: false }); };
  for (let u = 60; u < 146; u += 4.5) line([u, -12.8], [u, -20], 0.035); line([58, -16.3], [146, -14.4], 0.035); for (const u of [39.5, 44, 53, 57]) line([u, u < 50 ? -12.4 : -10], [u, -20], 0.035);
  for (const [r, w] of [[band(TOP, 1.6), 0], [band(DAILY, 2.3), 1]]) b.geo(P.conc(w ? '#aaa493' : '#b6b1a4', w ? 22 : 23, 8), drape(r, 0.135, { uv: [1.7, 1.7] }), { cast: false });
}
/** the paths, the rings, the steps: laid on the ground, near by */
export function paths(b, env, parent) {
  for (const [l, w, n, o] of WAYS) flags(b, l, w, n, { ...o, gap: 0.1, skip: (x, z) => RINGS.some(r => Math.hypot(x - r[0], z - r[1]) < r[2] + 0.2) || (o.skip && o.skip(x, z)) });
  for (const [x, z, r, q] of RINGS) { const ring = (R, n) => Array.from({ length: n }, (_, i) => [x + R * Math.cos(i / n * 6.2832), z + R * Math.sin(i / n * 6.2832)]); b.slab(P.conc('#b9b4a6', 24, 7), ring(r, 40), 0.05, 0.145, { holes: [ring(q, 24)], uv: [1.8, 1.8] }); }
  env.joints = field(b, SEATS); steps(b, [-32.6, -18.7], [-29.6, -24], 2, 15);
  for (const [x, z, r] of [[-22.5, -61, 22], [-12, -107, 24], [-1, -103.5, 24], [6.5, -100.1, 24], [20.4, -93.3, 50], [41.7, -123.6, 116]]) { const y = height(x, z) + WALK; b.frame(x, z, r, () => { for (let i = 0; i < 2; i++) for (let j = 0; j < 3; j++) b.box(P.slab(), -0.95 + j * 0.65, -0.03, -0.62 + i * 0.64, -0.34 + j * 0.65, 0.03, -0.02 + i * 0.64, { uv: [1.5, 1.5], cast: false }); const w = P.boards('#7d5c40', 5); b.rounded(w, -0.8, 0.41, -0.22, 0.8, 0.455, 0.22, 0.01, 1, { uv: [1.4, 0.5] }); for (const s of [-0.55, 0.55]) b.rounded(P.conc('#a5a196', 25, 3), s - 0.07, 0, -0.2, s + 0.07, 0.42, 0.2, 0.015, 1, { uv: [1.2, 1.2] }); b.solid(-0.8, 0, -0.25, 0.8, 0.5, 0.25); }, y); }
}

/* ── before the office: the hedges, the sign, the pylon ── */
export function signs(b, env, parent) {
  const S = env.sheet; b.frame(E.x, E.z, E.deg, () => {
    /* FPT's garden: a clipped hedge along the arcade, another along the loop */
    env.plants.hedge(b, 2.5, -5.4, 16.8, -3.1, 0.05, 1.05, '#dfe58c', 4); env.plants.hedge(b, 18.6, -5.7, 31, -3.0, 0.05, 1.15, '#ece78e', 7); env.plants.hedge(b, 56.5, -5.6, 72.5, -4.5, 0.1, 0.8, '#bccb74', 9);
    b.box(paint('#6d7377', 'metal'), 31.6, 0.02, -3.2, 33.4, 0.135, -2.75); for (let i = 0; i < 18; i++) b.box(paint('#2b2e31'), 31.64 + i * 0.1, 0.136, -3.18, 31.69 + i * 0.1, 0.139, -2.77, { cast: false });
    /* the sign: a low dark wall, the name in thick letters of teal and blue */
    b.push(30.4, 0, -12.2, 90); const gr = P.panelDark(); b.box(gr, -4.4, 0, 0.02, 3.4, 1.15, 0.5, { uv: [2, 2], solid: true }); b.box(gr, -4.6, 0, -0.35, 3.6, 0.3, 0.7, { uv: [2, 2] });
    const f = { font: '900 {} Arial, Helvetica, sans-serif' }; [...'ebloc'].forEach((c, i) => b.words(paint(['#2c9aa8', '#2796b0', '#2390b4', '#1f86b6', '#1c7ab4'][i], 'satin'), c, [2.6, 1.55, 0.72, -0.12, -1.12][i], 0.36, -0.12, 1.02, 0.22, 0, { ...f })); b.words(paint('#1c4f9c', 'satin'), '3', -2.75, 0.34, -0.12, 1.28, 0.24, 0, f); b.pop();
    /* the pylon of the tenants: names in plain letters */
    b.push(28, 0, -15.2, 90); const w = 1.7; b.box(gr, -w, 0, -0.3, w, 9.9, 0.42, { uv: [2.2, 2.2], solid: true }); const bd = (k, x0, y0, x1, y1, bg, words, c, sz) => b.sign(S, S.board('pylon ' + k, Math.round((x1 - x0) * 110), Math.round((y1 - y0) * 110), bg, words ? [[words, sz, c, 'bold', 0.5]] : []), (x0 + x1) / 2, (y0 + y1) / 2, -0.315, x1 - x0, y1 - y0, 0, {});
    bd('a', -1.52, 7.95, 1.52, 9.6, '#3a3d45', 'accenture', '#ffffff', 54); bd('b', -1.52, 6.3, 1.52, 7.85, '#eceff0', 'TECH MAHINDRA', '#b52a3a', 34); for (const [i, y] of [[0, 5.5], [1, 4.7]]) for (const s of [0, 1]) bd('c' + i + s, s ? 0.03 : -1.52, y, s ? 1.52 : -0.03, y + 0.72, '#e7eaeb', null, '#888', 20); bd('k', 0.03, 3.85, 1.52, 4.6, '#c02a30', 'KFC', '#ffffff', 48); bd('f', -1.52, 3.05, -0.03, 3.78, '#20242b', 'FPT Software', '#ffffff', 21); bd('d', -1.52, 3.85, -0.03, 4.6, '#e7eaeb', null, '#888', 20); bd('g', 0.03, 3.05, 1.52, 3.78, '#e7eaeb', null, '#888', 20); b.pop();
    /* the green rail along the kerb and the red-leaved bushes behind it */
    const gn = paint('#2f8a5c', 'satin'), line = [[34.2, -7.8], [34.0, -10], [33.9, -12.5], [33.9, -15], [33.4, -17.6]]; for (let i = 0; i + 1 < line.length; i++) { const [p, q] = [line[i], line[i + 1]]; for (const y of [0.42, 0.8]) b.bar(gn, p[0], y, p[1], q[0], y, q[1], 0.032, { round: true, seg: 6 }); b.bar(gn, p[0], 0, p[1], p[0], 0.84, p[1], 0.036, { round: true, seg: 6 }); b.push(p[0], 0, p[1], Math.atan2(q[1] - p[1], q[0] - p[0]) * 180 / Math.PI); b.solid(0, 0, -0.04, Math.hypot(q[0] - p[0], q[1] - p[1]), 0.9, 0.04); b.pop(); }
    const R = rng(12); for (let i = 0; i < 13; i++) env.plants.shrub(b, 32.9 - R() * 0.9, 0.06, -7.6 - i * 0.78, 0.34 + R() * 0.2, i % 3 ? '#7a2f4c' : '#8f4a5e', i + 2); for (let i = 0; i < 6; i++) env.plants.shrub(b, 26 + R() * 5, 0.06, -8 - R() * 10, 0.4 + R() * 0.25, '#4f6a2c', i + 30);
    /* the island: one clipped mass of small leaves, yellow-green on top */
    env.plants.mass(b, [[45.4, -6.4], [47.6, -6.7], [48.4, -7.5], [48.1, -8.9], [46.3, -10.5], [43.6, -11.4], [41.9, -10.6], [41.1, -8.9], [42.6, -7.2]], 0.1, 1.42, { tint: '#e2e78c', seed: 5, inset: 1.5, sprigs: 15 }); b.solid(41.3, 0, -11, 48.3, 1.3, -6.6);
  }, STREET);
}

/** the street's furniture: lamps, poles and wires, cars at the kerb and on the parking ground */
export function furniture(b, env, parent) {
  const glow = env.lamp('#fff1d6', 3.2, 0.95, 0.1), post = paint('#8f9598', 'metal');
  for (const [u, s] of [[41, 1], [66, 1], [92, 1], [118, 1]]) { const [x, z] = ofE(u, -20.9), y = height(x, z); b.frame(x, z, E.deg, () => { b.cyl(post, 0, 0, 0, 0.085, 8.2, { r2: 0.05, seg: 10 }); b.cyl(paint('#6f7578'), 0, 0, 0, 0.15, 0.35, { seg: 10 }); b.tube(post, [[0, 8, 0], [0, 8.35, 0.35], [0, 8.42, 1.5]], 0.04, { seg: 7 }); b.rounded(paint('#a7acae', 'satin'), -0.12, 8.36, 1.4, 0.12, 8.44, 2.05, 0.03, 1); b.box(glow, -0.09, 8.35, 1.45, 0.09, 8.362, 2.0); b.lamp(0, 8.3, 1.7, '#fff0d4', 34, 1, 0); b.post(0, 0, 0.16, 0, 3, 5); }, y); }
  /* the garden's poles and their wires (his pictures of the pyramid, the office's of 2019) */
  const A = pole(b, -41.3, -72.3, 5.3, 18, { old: true }), X = pole(b, -9.4, -49.2, 7.8, 40, { box: false }), Cc = pole(b, -17.2, -32.3, 8, 70), B_ = pole(b, -25.4, -34.4, 6.6, 20), D = pole(b, -66.5, -79, 8.2, 118), F = pole(b, -33, -21.5, 7.6, 30, { box: false }), G2 = pole(b, 20, -36, 7.6, 60, { box: false });
  const run = (p, q, sag) => p.forEach((a, i) => { wire(b, a, q[i], sag * (0.9 + i * 0.12), 0.007); if (i === 1) wire(b, [a[0], a[1] - 0.3, a[2]], [q[i][0], q[i][1] - 0.7, q[i][2]], sag * 1.3, 0.011); }); run(A, X, 0.8); run(X, Cc, 0.45); run(Cc, B_, 0.2); run(B_, F, 0.3); run(A, D, 0.55); run(X, G2, 0.7);
  /* the cars that stood on the parking ground */
  plainCars(parent, PARKED.map(([x, z, h, q]) => [x, height(x, z) + WALK + 0.01, z, h, q]), 'parking ground'); for (const [x, z, h] of PARKED) b.frame(x, z, h, () => b.solid(-0.85, 0, -2.15, 0.85, 1.5, 2.15));
  /* the lanterns by the paths */
  for (const [x, z] of [[-17.9, -115.3], [20.3, -98.1], [12.5, -96.5], [36, -88.6], [58, -78]]) { for (const q of T.lantern(env.lamp('#ffe0a8', 2.8, 0.95, 0.25))) b.put(q.mat, q.geo, x, height(x, z) + WALK, z); b.lamp(x, 2.45, z, '#ffd89a', 5, 0, 0); b.post(x, z, 0.16, 0, 2.5); }
}
/** cars on the parking ground, where the aerial of 9/1/2021 has them, all with their noses to the garden: [x, z, the way they look, kind and colour] */
const PARKED = [[-83.0, -68.5, 115, 0.62], [-78.8, -72.0, 115, 0.9], [-82.8, -80.2, 115, 0.2], [-66.6, -73.8, 115, 0.3], [-76.0, -96.1, 115, 0.55], [-72.0, -103.7, 115, 0.92], [-70.1, -106.4, 115, 0.95], [-62.1, -103.2, 117, 0.1], [-62.3, -105.5, 117, 0.45], [-60.8, -108.3, 117, 0.89], [-66.5, -112.4, 117, 0.15], [-58.4, -113.2, 117, 0.25], [-57.3, -115.7, 117, 0.5], [-56.3, -118.3, 117, 0.3], [-45.3, -113.8, 117, 0.58], [-43.4, -116.2, 117, 0.42], [-41.3, -118.7, 117, 0.05], [-55.9, -132.4, 117, 0.12], [-43.5, -139.2, 124, 0.47], [-45.4, -142.3, 124, 0.52], [-29.2, -142.3, 124, 0.22], [-25.6, -148.1, 124, 0.33], [-24.6, -150.2, 124, 0.41], [-22.4, -153.3, 124, 0.18], [-32.7, -155.2, 124, 0.28], [-32.1, -157.6, 124, 0.56], [-35.7, -150.3, 124, 0.07], [-34.3, -152.5, 124, 0.36]];
/** green things: trees everywhere; tufts, strap leaves and dead leaves only near */
export function grove(b, env, parent, walk) { trees(parent, PLAN.trees, 'itpark trees', walk); const m = new THREE.Mesh(boughs(BOUGHS), canopy()); m.name = 'itpark boughs over the path'; m.castShadow = true; m.matrixAutoUpdate = false; parent.add(m);
  hung(b); }
/* The leaves that hung before him as he looked up at the market's arch, each where IMG_5136 has it: its foot and its tip (in the picture's own dots, 1536 × 2048), how wide it looks, how far from his eye, how much it is turned
   away, how much light comes through it. Hearts drawn out to a long tip. */
const HUNG = [[30, 530, 40, 588, 62, 1.72, 0.3, 0.9], [104, 552, 181, 716, 50, 1.62, 0.7, 0.8], [98, 611, 112, 746, 25, 1.55, 1.05, 1.1], [68, 697, 36, 816, 88, 1.5, 0.2, 1.25], [152, 684, 169, 833, 44, 1.6, 0.6, 0.95], [131, 662, 120, 798, 30, 1.7, 0.95, 0.7], [30, 660, 2, 776, 58, 1.6, 0.35, 0.85], [70, 590, 6, 664, 58, 1.66, 0.4, 0.6], [92, 655, 104, 742, 34, 1.78, 0.7, 1.6], [34, 566, -26, 618, 46, 1.8, 0.5, 0.45], [128, 644, 152, 700, 24, 1.8, 0.8, 1.5], [-12, 640, -44, 760, 60, 1.62, 0.3, 0.8], [-40, 520, -90, 640, 66, 1.7, 0.4, 0.8], [-110, 430, -150, 560, 70, 1.75, 0.3, 1], [-190, 380, -170, 520, 66, 1.8, 0.6, 0.9]];
const HUNG_STEMS = [[[-420, 60, 2.2], [-260, 250, 1.95], [-120, 400, 1.8], [0, 505, 1.7], [12, 530, 1.7], [33, 566, 1.68], [60, 620, 1.66], [95, 656, 1.64], [112, 676, 1.64]], [[33, 564, 1.68], [53, 580, 1.68], [80, 606, 1.68], [97, 630, 1.68], [100, 652, 1.7]], [[46, 584, 1.67], [74, 570, 1.65], [101, 563, 1.62]], [[72, 626, 1.67], [98, 612, 1.56]], [[92, 660, 1.65], [66, 698, 1.5]], [[112, 676, 1.64], [140, 674, 1.62], [152, 685, 1.6]], [[-120, 400, 1.8], [-112, 432, 1.75]], [[-30, 480, 1.72], [-40, 522, 1.7]]];
function hung(b) {
  const a = 8 * Math.PI / 180, e = 10.78 * Math.PI / 180, F = [Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e)], X = [Math.cos(a), 0, Math.sin(a)], U = [-Math.sin(a) * Math.sin(e), Math.cos(e), Math.cos(a) * Math.sin(e)], O = [2.79, 1.84, -102.76], f = 1024 / Math.tan(33.65 * Math.PI / 180), at = (x, y, d) => O.map((o, i) => o + d * (F[i] + X[i] * (x - 768) / f + U[i] * (1024 - y) / f));
  const OUT = [0.42, 0.86, 1, 0.93, 0.74, 0.5, 0.27, 0.12, 0.05, 0.01], g = [0.058, 0.098, 0.03];
  b.geo(P.leaf(), strips(HUNG.map(([x0, y0, x1, y1, w, d, turn, l], k) => { const L = Math.hypot(x1 - x0, y1 - y0), c = Math.cos(turn), sx = (y1 - y0) / L, sy = -(x1 - x0) / L, side = k % 2 ? 1 : -1, bow = L / f * d * 0.1; return { p: OUT.map((_, i) => { const t = i / 9, q = at(x0 + (x1 - x0) * t + sx * side * L * 0.05 * Math.sin(t * 3.14), y0 + (y1 - y0) * t, d); return q.map((v, j) => v - F[j] * bow * Math.sin(t * 3.14)); }), w: t => OUT[Math.round(t * 9)] * w / 2 / f * d / c, s: [0, 1, 2].map(i => (X[i] * sx - U[i] * -sy) * c + F[i] * Math.sin(turn) * side), c: g.map(v => v * l * 0.8), c2: g.map((v, i) => v * l * (i === 2 ? 0.9 : 1.25)), fold: 0.12 }; })), { cast: false });
  for (const [k, l] of HUNG_STEMS.entries()) b.tube(paint('#3d3a33'), l.map(p => at(...p)), k ? 0.0016 : 0.0034, { seg: 5, cast: false });
}
export function undergrowth(b, env, parent) {
  const R = rng(33), T1 = [], L1 = [], far = (x, z) => Math.hypot(x + 46.4, z + 51.8) < 12.5 || WAYS.some(([l, w]) => near(l, x, z) < w / 2 + 0.05) || near(DAILY, x, z) < 1.3 || near(TOP, x, z) < 0.9 || ROADS.some(([r, h]) => within(r, x, z) && !h.some(q => within(q, x, z)));
  const inside = (x, z) => PLAN.lawns.some(([r]) => within(r, x, z)); for (let i = 0; i < 15000 && T1.length < 3700; i++) { const x = -75 + R() * 110, z = -114 + R() * 110; if (inside(x, z) && !far(x, z)) T1.push([x, z, 1]); }
  for (const [l, w] of WAYS) for (let i = 0; i + 1 < l.length; i++) { const L = Math.hypot(l[i + 1][0] - l[i][0], l[i + 1][1] - l[i][1]); for (let s = 0; s < L; s += 0.24) { const t = s / L, d = (R() < 0.5 ? -1 : 1) * (w / 2 + 0.04 + R() * 0.14), dx = (l[i + 1][0] - l[i][0]) / L, dz = (l[i + 1][1] - l[i][1]) / L, x = l[i][0] + (l[i + 1][0] - l[i][0]) * t - dz * d, z = l[i][1] + (l[i + 1][1] - l[i][1]) * t + dx * d; if (!PLAN.bare.some(c => Math.hypot(x - c[0], z - c[1]) < c[2])) T1.push([x, z, 0.6 + R() * 0.6]); } }
  tufts(parent, T1.filter(p => within(HB, p[0], p[1])), 'grass'); tufts(parent, (env.joints || []).map(p => [p[0], p[1], 0.42 + R() * 0.4]), 'grass between slabs'); for (const [x, z, r] of PLAN.trees) { const n = Math.round(r * 2.2); for (let i = 0; i < n; i++) { const a = R() * 6.283, d = Math.sqrt(R()) * r * 1.1, X = x + Math.cos(a) * d, Z = z + Math.sin(a) * d; if (within(HB, X, Z) && Math.hypot(X + 46.4, Z + 51.8) > 12) L1.push([X, Z, 1]); } } for (let i = 0; i < 70; i++) L1.push([-38 + (R() - 0.5) * 9, -77 + (R() - 0.5) * 14, 1 + R() * 0.4]); litter(parent, L1, 'fallen leaves');
  /* the great leaves of the tree over the path, dry and curled, blown together at the pole's foot and along the slabs (IMG_5138) */
  const L2 = [], heap = (x, z, r, n) => { for (let i = 0; i < n; i++) { const a = R() * 6.283, d = R() * r; L2.push([x + Math.cos(a) * d, z + Math.sin(a) * d]); } }; heap(-41.5, -73.2, 1.3, 46); heap(-40.9, -75.2, 1.1, 30); heap(-41.9, -71.4, 0.9, 16); heap(-36.4, -72.6, 1.2, 12); heap(-38, -73, 4.4, 26); heap(-36, -77.5, 1.6, 14); heap(-41.4, -65.9, 1.5, 9); for (const [x, z] of [[-35.4, -71.6], [-35.1, -71.9], [-35.6, -72.1]]) b.sphere(paint('#6f6558'), x, height(x, z) + 0.12, z, 0.13, { seg: 9, sy: 0.7 }); greatLeaves(parent, L2, 'great leaves');
  /* the round bed's strap leaves, beds along the pyramid's foot and the bank, the plants by the letters */
  const beds = []; for (let i = 0; i < 46; i++) { const a = R() * 6.283, d = 0.22 + Math.sqrt(R()) * 1.12; beds.push([-41.4 + Math.cos(a) * d, -65.9 + Math.sin(a) * d, 0.62 + R() * 0.2]); } for (let u = 52; u < 76; u += 0.55) beds.push([...ofE(u, -30.4 + Math.sin(u) * 0.3), 0.9]); for (let u = 47; u < 78; u += 0.6) beds.push([...ofE(u, -21.3 + (R() - 0.5) * 0.5), 0.75]); clumps(parent, beds, 'strap beds', '#86a544'); const wh = []; for (let u = 56; u < 68; u += 0.8) wh.push([...ofE(u, -29.2 + (R() - 0.5)), 1.1]); clumps(parent, wh, 'pale beds', '#8a9a72');
}
function near(l, x, z) { let m = 1e9; for (let i = 0; i + 1 < l.length; i++) { const [a, b] = [l[i], l[i + 1]], dx = b[0] - a[0], dz = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz))); m = Math.min(m, Math.hypot(x - a[0] - dx * t, z - a[1] - dz * t)); } return m; }
