/* I. Villa Street, between Garden Bloc and the towers where he lived, as his pictures show it (IMG_5131–5134, 4635–4637, 4820):
   two carriageways of poured concrete, a median with a hedge of long strap leaves between low kerbs, royal palms and tall lamps with
   two arms, cars along the garden's side; and the low houses under the garden's trees — the bar across from his door (bar.js),
   the open restaurants, their outlines from the map, their looks GUESSED. */
import * as THREE from 'three';
import { rng, canvasTex } from '../../../engine/tex.js';
import { plantMaterial } from '../../../engine/plants.js';
import { paint, spread, swarm, thing } from './kit.js';
import { P, mk } from './mat.js';
import { band, drape, height, WALK } from './lay.js';
import { palms } from './planting.js';
import { bar } from './bar.js';
import PLAN from './plan.json';

const D = 180 / Math.PI, G = 0.12, D2 = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]), deg = (a, b) => Math.atan2(b[1] - a[1], b[0] - a[0]) * D, mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t];
/* the middles of the two carriageways, west to east (plan.py V_S, V_N) */
const VS = [[2, -170.3], [45.3, -148.7], [99.5, -120.5]], VN = [[5.7, -180.2], [50.9, -158.3], [104.7, -132]];
const along = (l, s) => { for (let i = 0; i + 1 < l.length; i++) { const L = D2(l[i], l[i + 1]); if (s <= L || i === l.length - 2) return [...mix(l[i], l[i + 1], s / L), deg(l[i], l[i + 1])]; s -= L; } }, len = l => l.slice(1).reduce((s, p, i) => s + D2(l[i], p), 0);
const off = (p, d) => { const a = (p[2] + 90) / D; return [p[0] + Math.cos(a) * d, p[1] + Math.sin(a) * d]; };                    // d metres to the right (south) of the way

/** a hedge of strap leaves as leaves of paper: a picture of them on sheets one behind the other */
const blades = () => mk('blades', () => { const t = canvasTex(1024, 512, (g, w, h) => {
  g.clearRect(0, 0, w, h); const R = rng(14); for (let layer = 0; layer < 3; layer++) for (let i = 0; i < [44, 46, 34][layer]; i++) {
    const x = R() * w, H = h * (0.52 + R() * 0.45) * [1, 0.94, 0.8][layer], bend = (R() - 0.5) * 330, wd = 9 + R() * 8, v = [0.36, 0.64, 1][layer] * (0.78 + R() * 0.4), y1 = h - H, tip = h - H * (0.62 + R() * 0.34), P = u => [(1 - u) * (1 - u) * x + 2 * u * (1 - u) * (x + bend * 0.22) + u * u * (x + bend), (1 - u) * (1 - u) * h + 2 * u * (1 - u) * (y1 - H * 0.28) + u * u * tip], old = R() < 0.12, c = old ? [176, 160, 78] : [112 + R() * 26, 146 + R() * 22, 58];
    for (const o of [0, -w, w]) { g.fillStyle = `rgb(${c.map(q => q * v | 0).join(',')})`; g.beginPath(); const L = [], Q = []; for (let k = 0; k <= 12; k++) { const u = k / 12, p = P(u), q = P(Math.min(1, u + 0.02)), r = P(Math.max(0, u - 0.02)), dx = q[0] - r[0], dy = q[1] - r[1], l = Math.hypot(dx, dy) || 1, e = wd * (0.72 + 0.5 * Math.sin(u * 2.6)) * (1 - Math.pow(u, 3.2)); L.push([p[0] + o - dy / l * e, p[1] + dx / l * e]); Q.unshift([p[0] + o + dy / l * e, p[1] - dx / l * e]); } [...L, ...Q].forEach((p, k) => g[k ? 'lineTo' : 'moveTo'](...p)); g.fill(); g.strokeStyle = `rgba(214,226,150,${0.34 * v})`; g.lineWidth = 2; g.beginPath(); for (let k = 0; k <= 12; k++) { const p = P(k / 12); g[k ? 'lineTo' : 'moveTo'](p[0] + o, p[1]); } g.stroke(); }
  }
  const d = g.getImageData(0, 0, w, h); for (let i = 0; i < d.data.length; i += 4) if (d.data[i + 3] < 8) { d.data[i] = 78; d.data[i + 1] = 104; d.data[i + 2] = 46; d.data[i + 3] = 1; } g.putImageData(d, 0, 0); }); t.wrapS = THREE.RepeatWrapping; const p = plantMaterial(), m = p.clone(); m.map = t; m.alphaTest = 0.4; m.onBeforeCompile = p.onBeforeCompile; m.customProgramCacheKey = () => 'cebu leaves'; m.userData = { ...m.userData, plants: true }; return m; });
function strapHedge(b, line, w, h, seed = 1) {
  const R = rng(seed), P0 = [], N = [], U = [], C = [], S = [], I = []; for (let k = 0; k < 7; k++) { const o = (k / 6 - 0.5) * w; let u = R(); for (let i = 0; i + 1 < line.length; i++) { const L = D2(line[i], line[i + 1]), n = Math.ceil(L / 1.6), a = deg(line[i], line[i + 1]), q = [Math.cos((a + 90) / D), Math.sin((a + 90) / D)]; for (let j = 0; j < n; j++) { const at = P0.length / 3; for (const e of [0, 1]) { const p = mix(line[i], line[i + 1], (j + e) / n), j2 = Math.sin((j + e) * 2.1 + k) * 0.05, hh = h * (0.86 + 0.24 * Math.sin((j + e) * 1.3 + k * 2)); for (const y of [0, 1]) { P0.push(p[0] + q[0] * (o + j2 + (k - 3) * 0.085 * y), height(p[0], p[1]) + G + 0.06 + y * hh, p[1] + q[1] * (o + j2 + (k - 3) * 0.085 * y)); N.push(q[0] * (k - 3) * 0.24, 1, q[1] * (k - 3) * 0.24); U.push(u + (j + e) * L / n / 1.7, y); const c = (y ? 1.05 : 0.45) * (0.9 + 0.1 * Math.sin(j + k)); C.push(c, c, c); S.push(y * 0.8); } } I.push(at, at + 2, at + 1, at + 1, at + 2, at + 3); } u += L / 1.7; } }
  const g = new THREE.BufferGeometry(); for (const [k, v, n] of [['position', P0, 3], ['normal', N, 3], ['uv', U, 2], ['color', C, 3], ['sway', S, 1]]) g.setAttribute(k, new THREE.Float32BufferAttribute(v, n)); g.setIndex(I); b.geo(blades(), g, { cast: false });
}
/** a lamp of the median, some 11.4 m high (IMG_5131, 5132): a collar round the pole's head with a ball on it, two thin uprights held off it by three short bars, each bent over into an arm that carries a flat dark light; a box two thirds up */
function lamp(b, env, x, z, a) {
  b.push(x, G, z, a); const m = paint('#8d9396', 'metal'), dk = paint('#3a3e42', 'satin'), H = 11.3; b.cyl(m, 0, 0, 0, 0.115, H - 0.5, { r2: 0.062, seg: 12 }); b.cyl(paint('#7c8285'), 0, 0, 0, 0.18, 0.3, { seg: 12 }); b.cyl(m, 0, H - 0.72, 0, 0.082, 0.7, { seg: 12 }); b.sphere(m, 0, H + 0.02, 0, 0.07, { seg: 10 }); b.box(paint('#c9ccca', 'satin'), 0.06, 7.0, -0.12, 0.26, 7.34, 0.12);
  for (const s of [-1, 1]) { b.tube(m, [[0, H - 0.95, s * 0.27], [0, H - 0.3, s * 0.27], [0, H - 0.17, s * 0.3], [0, H - 0.08, s * 0.4], [0, H - 0.04, s * 0.55], [0, H + 0.08, s * 1.85]], 0.026, { seg: 8 }); for (const y of [0.62, 0.43, 0.24]) b.bar(m, 0, H - y, 0, 0, H - y, s * 0.27, 0.032, { round: true, seg: 6 });
    b.push(0, H + 0.085, s * 1.86, s < 0 ? 180 : 0); b.rounded(dk, -0.15, -0.035, 0, 0.15, 0.03, 0.72, 0.03, 2); b.rounded(paint('#8f959a', 'satin'), -0.1, 0.02, 0.02, 0.1, 0.07, 0.42, 0.025, 2); b.cyl(dk, 0, 0.07, 0.2, 0.03, 0.05, { seg: 8 }); b.box(env.late('street lamp', 3.4, { color: '#5b5f63', roughness: 0.5, emissive: '#fff0cf', emissiveIntensity: 0 }), -0.12, -0.045, 0.1, 0.12, -0.034, 0.68); b.pop(); b.lamp(0, H, s * 2.2, '#ffe9c4', 36, 1, 0); }
  b.post(0, 0, 0.16, 0, 3, 5); b.pop();
}

export function street(b, env, parent, walk) {
  const R = rng(41), joint = paint('#77736a'), Ls = len(VS), Ln = len(VN);
  /* the slabs' joints: across every 4.5 m from kerb to kerb, one along the middle; a manhole here and there */
  for (const [l, L, n, f] of [[VS, Ls, -3, 4.3], [VN, Ln, -7.2, 3]]) { for (let s = 3; s < L; s += 4.5) { const p = along(l, s); b.geo(joint, drape(band([off(p, n), off(p, f)], 0.03), 0.005), { cast: false }); } b.geo(joint, drape(band(l.map((q, i) => i === 0 ? along(l, 0.1).slice(0, 2) : i === l.length - 1 ? along(l, L - 0.1).slice(0, 2) : q), 0.03), 0.005), { cast: false }); for (const s of [22, 71]) { const p = along(l, s), q = l === VN && s === 71 ? [64.85, -154.5] : off(p, 0.9); b.cyl(paint('#5d5b56'), q[0], height(q[0], q[1]) + 0.004, q[1], 0.36, 0.006, { seg: 24 }); if (l === VN) { b.cyl(paint('#4d4b47'), q[0], height(q[0], q[1]) + 0.006, q[1], 0.3, 0.006, { seg: 24 }); } } if (l === VN) b.geo(joint, drape(band(spread(0.5, L - 0.5, 12).map(s => off(along(l, s), -3.35)), 0.03), 0.005), { cast: false }); }
  /* the median in its two stretches: grass between the kerbs; long strap leaves east of the gap and 10 m beyond it, then a clipped hedge to the west end; palms; the tall lamps where the satellite has them */
  for (const m of PLAN.medians) b.geo(P.lawn(), drape(m, 0.135, { uv: [2, 2] }), { cast: false });
  const mid = s => { const a = along(VS, s), e = along(VN, s); return mix(a, e, 0.5); }, line = (o, s0, s1) => spread(s0, s1, 7).map(s => { const a = along(VS, s), e = along(VN, s); return mix(a, e, 0.5 + o); }), at = x => { let s = 0; while (s < Ls && mid(s)[0] < x) s += 0.25; return s; };
  for (const [x0, x1] of [[36.2, 44.6], [51.9, 102.6]]) { const s0 = at(x0), s1 = at(x1); strapHedge(b, line(-0.09, s0, s1), 1.5, 1.0, 3); strapHedge(b, line(0.1, s0, s1), 1.3, 0.92, 5); }
  for (let x = 10.2; x < 34; x += 6) { const [p, q] = [at(x), at(Math.min(35.4, x + 5.9))], A = line(-0.085, p, q), B = line(0.085, p, q); env.plants.mass(b, [...A, ...B.reverse()], G, 0.74, { tint: '#b4bd55', seed: 30 + x, inset: 0.16, long: true }); }
  palms(parent, [[30.6, -161.2, 2.7], [80.5, -139.1, 4.6, 1], [88.7, -135.1, 3.9], [100.5, -129.4, 5.4]], 'street palms', walk); for (const [x, z] of [[17.3, -167.5], [35.0, -159.3], [53.6, -151.8], [73.8, -142.3], [94.0, -132.6]]) lamp(b, env, x, z, along(VS, at(x))[2]);
  /* a white pipe stood in a stone, a sheet of paper in a clear sleeve on a rod, as they stood in the road before his door on 5/3/2021 (IMG_5131, 5132) */
  for (const [x, z] of [[62.2, -159.1]]) { const y = height(x, z); b.sphere(paint('#6f6a60'), x, y + 0.05, z, 0.2, { seg: 9, sy: 0.5 }); b.cyl(paint('#e8e8e4'), x, y + 0.1, z, 0.03, 0.95, { seg: 8 }); b.cyl(paint('#b9b9b2'), x, y + 0.62, z, 0.034, 0.1, { seg: 8 }); b.post(x, z, 0.16, 0, 1); }
  b.push(58.7, 0, -160.3, 335); b.sphere(paint('#5f5b53'), 0, 0.03, 0, 0.13, { seg: 9, sy: 0.5 }); b.cyl(paint('#8f9396', 'metal'), 0, 0, 0, 0.0075, 1.13, { seg: 8 }); b.box(paint('#5fae93', 'satin'), -0.118, 0.8, -0.012, 0.118, 1.12, -0.004); b.box(paint('#c9ccc8', 'satin'), -0.1, 0.815, -0.015, 0.1, 1.105, -0.012, { cast: false }); b.pop(); b.post(58.7, -160.3, 0.1, 0, 1);
  /* cars along the garden's side, both sides of that carriageway */
  env.villaCars = []; for (let s = 6; s < Ls - 8; s += 5.6) for (const [o, h, k] of [[3.15, 0, 0.8], [-1.95, 0, 0.22]]) if (R() < k) { const p = along(VS, s + R() * 0.7), q = off(p, o); env.villaCars.push([q[0], height(q[0], q[1]), q[1], p[2] - 90 + 180 * (R() < 0.12) + (R() - 0.5) * 3, R()]); b.frame(q[0], q[1], p[2], () => b.solid(-2.2, 0, -0.85, 2.2, 1.5, 0.85)); }
}

/* ── the low houses under the trees ── */
/** a pavilion on posts over an outline (its long side first): roof, posts, a parapet of slats, tables, bulbs */
function pavilion(b, env, ring, o) {
  { const [a, c, d, e] = ring; if ((c[0] - a[0]) * (d[1] - c[1]) - (c[1] - a[1]) * (d[0] - c[0]) < 0) ring = [c, a, e, d]; }          // (the house lies to the right of its first side)
  const R = rng(o.seed || 1), y = height(ring[0][0], ring[0][1]) + WALK, S = env.sheet, wood = P.boards(o.wood || '#7d5c40'), post = paint(o.post || '#4a3a2e'), [a, c, d, e] = ring, L = D2(a, c), W = D2(c, d), h = o.h || 3.1;
  b.frame(a[0], a[1], deg(a, c), () => {
    b.box(o.floor || P.conc('#a9a499'), 0, -0.02, 0, L, 0.1, W, { uv: [2, 2] }); b.floor(0, 0, L, W, 0.1); b.open(0.2, 0.2, L - 0.2, W - 0.2);
    for (const x of spread(0.25, L - 0.25, 4.6)) for (const z of spread(0.25, W - 0.25, 5.2)) { b.box(post, x - 0.09, 0.1, z - 0.09, x + 0.09, h, z + 0.09); b.post(x, z, 0.16, 0, 2.5); }
    /* the roof: two slopes of sheet metal or a flat deck, its fascia */
    if (o.flat) { b.box(P.boards(o.wood || '#7d5c40'), -0.4, h, -0.4, L + 0.4, h + 0.25, W + 0.4, { uv: [1.6, 1.2] }); b.box(paint(o.fascia || '#c9632a'), -0.45, h - 0.12, -0.45, L + 0.45, h + 0.3, -0.4); b.box(paint(o.fascia || '#c9632a'), -0.45, h - 0.12, W + 0.4, L + 0.45, h + 0.3, W + 0.45); for (const x of [-0.45, L + 0.4]) b.box(paint(o.fascia || '#c9632a'), x, h - 0.12, -0.45, x + 0.05, h + 0.3, W + 0.45); }
    else { const m = paint(o.roof || '#8f9496', 'cloth'), r = h + W * 0.2; for (const [p, q] of [[-0.7, W / 2], [W + 0.7, W / 2]]) { const t = [[-0.6, h, p], [L + 0.6, h, p], [L + 0.6, r, q], [-0.6, r, q]]; b.face(m, p < 0 ? t.slice().reverse() : t); b.face(m, p < 0 ? t : t.slice().reverse()); } for (let i = 0; i <= L * 2; i++) for (const s of [0, 1]) b.bar(paint(o.rib || '#7c8183'), i / 2, h + 0.03, s ? W + 0.7 : -0.7, i / 2, r + 0.03, W / 2, 0.03, { cast: false }); for (const z of [-0.72, W + 0.72]) b.box(paint(o.fascia || '#5a5f62'), -0.6, h - 0.2, z - 0.03, L + 0.6, h + 0.05, z + 0.03); }
    /* slats and railings along the sides, open where one goes in */
    const rail = (x0, z0, x1, z1) => { const l = Math.hypot(x1 - x0, z1 - z0); b.push(x0, 0.1, z0, Math.atan2(z1 - z0, x1 - x0) * D); for (let k = 0; k < 5; k++) b.box(wood, 0, 0.12 + k * 0.19, -0.02, l, 0.26 + k * 0.19, 0.02, { uv: [1.4, 0.5] }); b.solid(0, 0, -0.05, l, 1, 0.05); b.pop(); }, g = 2.2; rail(0, 0, L / 2 - g / 2, 0); rail(L / 2 + g / 2, 0, L, 0); rail(L, 0, L, W); rail(0, W, 0, 0); if (o.back) { b.box(paint(o.back), 0, 0.1, W - 0.12, L, 2.05, W, { solid: true }); b.box(wood, -0.05, 0.1, W, L + 0.05, 1.05, W + 0.05, { uv: [1.4, 1.2] }); for (const x of spread(0, L, 1.5)) b.box(post, x - 0.05, 0.1, W + 0.04, x + 0.05, h, W + 0.1, { cast: false }); b.box(wood, -0.05, 2.02, W - 0.14, L + 0.05, 2.12, W + 0.1, { uv: [1.4, 0.5] }); for (let i = 0; i < L / 1.1; i++) env.plants.shrub(b, 0.5 + i * 1.1, 0, W + 0.55, 0.34 + R() * 0.24, ['#6f8a3e', '#87923c', '#7d3f3a', '#5c7a34'][R() * 4 | 0], 1 + (R() * 8 | 0)); b.box(wood, L * 0.2, 0.1, W - 1.6, L * 0.62, 1.15, W - 1.0, { uv: [1.6, 1.2], solid: true }); for (const yy of [1.6, 2.1]) b.box(wood, L * 0.2, yy, W - 0.42, L * 0.62, yy + 0.04, W - 0.12); for (let i = 0; i < 22; i++) b.cyl(paint(['#3a6a3a', '#7a4a22', '#c9b98a', '#26303a'][R() * 4 | 0], 'gloss'), L * 0.21 + i * L * 0.41 / 22, (i % 2 ? 1.64 : 2.14), W - 0.28, 0.04, 0.26, { seg: 7 }); } else rail(L, W, 0, W);
    if (o.name) b.sign(S, S.board('pv ' + o.name, 420, 90, o.bg || '#6a452c', [[o.name, 52, o.fg || '#f0dcae', '900', 0.52]]), L / 2, h - 0.55, -0.55, 3.6, 0.77, 0, { lit: true });
    const tb = [], ch = []; for (const x of spread(1.6, L - 1.6, 2.7)) for (const z of spread(1.6, W - (o.back ? 3 : 1.6), 2.6)) { if (R() < 0.18) continue; tb.push([x, z]); for (const [p, q] of [[-0.72, 90], [0.72, 270]]) ch.push([x + p, z, q]); }
    for (const [x, z] of tb) { b.box(wood, x - 0.4, 0.82, z - 0.4, x + 0.4, 0.86, z + 0.4, { uv: [1, 1] }); b.box(post, x - 0.04, 0.1, z - 0.04, x + 0.04, 0.82, z + 0.04); b.solid(x - 0.4, 0, z - 0.4, x + 0.4, 0.9, z + 0.4); } for (const [x, z, r] of ch) { const [q, s] = b.way(); const m = b.m.elements; env.stools.push([m[12] + x * q - z * s, y + 0.1, m[14] + x * s + z * q, deg(a, c) + r]); }
    for (const x of spread(1.2, L - 1.2, 3.2)) for (const z of spread(1.4, W - 1.4, 3.6)) { b.cyl(paint('#1c1d1f'), x, h - 0.62, z, 0.006, 0.6, { seg: 4 }); b.sphere(env.lamp('#ffd08a', 3, 0.98, 2), x, h - 0.66, z, 0.06, { seg: 8 }); b.lamp(x, h - 0.7, z, '#ffc67c', 5, 0); } if (o.more) o.more(L, W, h);
  }, y);
}
let STOOL = null;
const plainStool = () => STOOL || (STOOL = thing(b => { const w = paint('#6b4c33', 'satin'); b.box(w, -0.18, 0.46, -0.18, 0.18, 0.5, 0.18, { cast: false }); for (const x of [-1, 1]) for (const z of [-1, 1]) b.box(w, x * 0.15 - 0.018, 0, z * 0.15 - 0.018, x * 0.15 + 0.018, 0.46, z * 0.15 + 0.018, { cast: false }); }));
export function houses(b, env, parent, walk) {
  env.stools = [];
  bar(b, env, parent);          // (the bar by the street with its deck: bar.js)
  /* the open restaurants of the garden: Yakski, The Park Social, the house with the red roof, two small ones */
  pavilion(b, env, [[26.2, -30.6], [0.1, -45.3], [-10.4, -26.9], [15.7, -12.2]], { seed: 3, h: 3.4, roof: '#6d4a3a', rib: '#5e4032', name: 'YAKSKI BARBEQUE', bg: '#8a231c', fg: '#ffffff', back: '#d9cfbd', wood: '#8a5f3c' });
  pavilion(b, env, [[78.8, -4.1], [54.2, -17.6], [41.3, 5.6], [66, 19]], { seed: 4, h: 3.5, roof: '#d6d7d4', rib: '#c2c4c2', name: 'THE PARK SOCIAL', bg: '#22362c', fg: '#f0e9d6', back: '#e6e1d4', wood: '#9a7248' });
  pavilion(b, env, [[84.9, -88.6], [75.2, -93.8], [68.3, -80.9], [78, -75.7]], { seed: 5, h: 2.9, roof: '#84483d', rib: '#743c33', back: '#d8cbb0' });
  pavilion(b, env, [[41.8, -14.5], [32.9, -19], [37.5, -28.2], [46.5, -23.7]], { seed: 6, h: 2.8, roof: '#5f6a5a', back: '#cfc4ac', name: 'THE SOCIAL', bg: '#1d2023', fg: '#f0c33a' }); pavilion(b, env, [[60.5, -53.3], [54.3, -56.5], [48.4, -45.2], [54.7, -42]], { seed: 7, h: 2.8, roof: '#7a6a52', back: '#c9b998', name: 'TAKO TRUCK', bg: '#c0392f', fg: '#ffffff' });
  b.push(29.5, height(29.5, -5) + WALK, -5, 34); b.box(paint('#dcd8cc'), -4, 0, -3, 4, 2.9, 3, { solid: true }); b.box(paint('#8f9496'), -4.4, 2.9, -3.4, 4.4, 3.05, 3.4); b.quad(paint('#5d6a72', 'mirror'), '-z', -1.6, 1.5, -3.01, 2.6, 1.3); b.box(paint('#6a4a34'), 1.4, 0, -3.02, 2.4, 2.1, -3); b.pop(); b.push(-13.3, height(-13, -38) + WALK, -38, 28); b.box(paint('#8a5f3c'), -3.2, 0, -3.6, 3.2, 1.05, 3.6, { solid: true }); for (const x of [-3.1, 3.1]) for (const z of [-3.5, 3.5]) b.box(paint('#4a3a2e'), x - 0.07, 1, z - 0.07, x + 0.07, 2.7, z + 0.07); b.box(paint('#5a4636'), -3.7, 2.7, -4.1, 3.7, 2.86, 4.1); b.pop();
  if (env.stools.length) swarm(parent, plainStool(), env.stools, 'garden stools');
  /* the white roof of cloth over the parking ground's east side */
  { const c = [[-40, -77.6], [-51.8, -83], [-35.2, -118.6], [-23.4, -113.2]], cl = paint('#e9e7e0', 'cloth'), n = 5; for (let i = 0; i < n; i++) { const p = [mix(c[0], c[3], i / n), mix(c[1], c[2], i / n), mix(c[1], c[2], (i + 1) / n), mix(c[0], c[3], (i + 1) / n)], y = height(...p[0]) + WALK, r = [mix(p[0], p[1], 0.5), mix(p[3], p[2], 0.5)]; for (const q of p) { b.cyl(paint('#c9c9c4', 'satin'), q[0], y, q[1], 0.05, 3.2, { seg: 8 }); b.post(q[0], q[1], 0.12, y, y + 3); } for (const [u, v, w, t] of [[p[0], p[3], r[1], r[0]], [p[2], p[1], r[0], r[1]]]) { const f = [[u[0], y + 3.2, u[1]], [v[0], y + 3.2, v[1]], [w[0], y + 5.6, w[1]], [t[0], y + 5.6, t[1]]]; b.face(cl, f); } } }
}
