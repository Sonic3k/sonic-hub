/* The ground before Avida's Tower 2, as he walked it to his door: the brick path between the wall and the kerb, the steps
   and the lobby's glass; to its left the garden with the pool — a crescent of blue mosaic round a deck of pale concrete,
   basins that step up under the building —, the palms, the short black lamps; to its right the forecourt of grass blocks
   behind its chain, the long island with the clipped bushes and the sodium lantern.

   Measured off five pictures solved together (IMG_4635–4637 of 17/12/2020, 5151–5152 of 6/3/2021) against the map's
   towers and the lamps of the street as the satellite sees them: within some 20 cm to each other, within 1–2 m on the map.
   What no picture shows is GUESSED: how the basins close at the back, the ramp's end under the building, the lobby's west
   half (the desk, the lifts).
   All of it is laid in the front's own frame: s runs along the building's face from the gap between its halves eastwards
   (x of the frame), d out from the face to the street (z of the frame; under the building d is negative); the street's
   surface is y 0. */
import * as THREE from 'three';
import { rng, canvasTex } from '../../../engine/tex.js';
import { paint, spread } from './kit.js';
import { P } from './mat.js';
import * as T from './things.js';
import { trees, foxtails, tuftsAt } from './planting.js';
import { backpack, softCase, handBag } from './bags.js';

const D = 180 / Math.PI;
/* how high things lie over the street */
const LAWN = 0.33, DECK = 0.48, WALL = 0.64, PATH = 0.05, PAV = 0.13, FLOOR = 0.88;
/** the lobby's door in the front's frame, and where one stands before its steps */
export const DOOR = { s: 15.7, d: -8.95, y: FLOOR + 1.15, out: [15.7, -5.6] };

const mix = (a, b, t) => a + (b - a) * t;
const arc = (l, n = 28) => new THREE.CatmullRomCurve3(l.map(([s, d]) => new THREE.Vector3(s, 0, d)), false, 'centripetal').getSpacedPoints(n).map(p => [p.x, p.z]);
const outset = (l, w) => l.map((p, i) => { const a = l[Math.max(0, i - 1)], c = l[Math.min(l.length - 1, i + 1)], k = Math.hypot(c[0] - a[0], c[1] - a[1]) || 1; return [p[0] - (c[1] - a[1]) / k * w, p[1] + (c[0] - a[0]) / k * w]; });      // w metres to the side d grows to as one goes the way of s
/** upright faces along a line from y0 to y1 (a number, or y1(s, d)); as one goes the way of s they look back towards the building (o.back: out to the street) */
function skirt(b, mat, line, y0, y1, o = {}) {
  const pos = [], nor = [], uv = [], idx = []; let run = 0; line.forEach((p, i) => { const a = line[Math.max(0, i - 1)], c = line[Math.min(line.length - 1, i + 1)], k = Math.hypot(c[0] - a[0], c[1] - a[1]) || 1, g = o.back ? -1 : 1, n = [(c[1] - a[1]) / k * g, -(c[0] - a[0]) / k * g]; if (i) run += Math.hypot(p[0] - line[i - 1][0], p[1] - line[i - 1][1]); for (const y of [y0, typeof y1 === 'function' ? y1(...p) : y1]) { pos.push(p[0], y, p[1]); nor.push(n[0], 0, n[1]); uv.push(run / (o.uv || 1), y / (o.uv || 1)); } if (i) { const q = i * 2; if (o.back) idx.push(q - 2, q, q - 1, q - 1, q, q + 1); else idx.push(q - 2, q - 1, q, q - 1, q + 1, q); } });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); b.geo(mat, g, { cast: false });
}
/** a flat piece between two lines of as many points, each point at a height of its own: y(s, d) */
function sheet(b, mat, A, B, m, y, uv = 1) {
  const pos = [], tex = [], idx = [], n = A.length; for (let i = 0; i < n; i++) for (let j = 0; j <= m; j++) { const t = j / m, s = A[i][0] + (B[i][0] - A[i][0]) * t, d = A[i][1] + (B[i][1] - A[i][1]) * t; pos.push(s, y(s, d, t), d); tex.push(s / uv, d / uv); }
  for (let i = 0; i + 1 < n; i++) for (let j = 0; j < m; j++) { const a = i * (m + 1) + j, c = a + m + 1; idx.push(a, a + 1, c, a + 1, c + 1, c); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(tex, 2)); g.setIndex(idx); g.computeVertexNormals();
  const N = g.attributes.normal; if (N.getY(0) < 0) { const I = g.index.array; for (let i = 0; i < I.length; i += 3) { const t = I[i + 1]; I[i + 1] = I[i + 2]; I[i + 2] = t; } g.computeVertexNormals(); } b.geo(mat, g, { cast: false });
}

/* ── the water: blue over its mosaic by day; in the evening the green lamps under it, brightest by each, and rings running out ── */
const GLOW = [[8.65, 1.0, 1], [6.7, -0.95, 1], [9.2, 1.62, 0.3], [11.3, -2.6, 0.55], [6.6, -4.4, 0.5]], SPAN = [10, 10.5];
const waterTex = night => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(61), X = s => ((s / SPAN[0]) % 1 + 1) % 1 * w, Y = d => (1 - ((d / SPAN[1]) % 1 + 1) % 1) * h, m = w / SPAN[0]; g.fillStyle = night ? '#03191e' : '#245c98'; g.fillRect(0, 0, w, h);
  if (night) for (const [s, d, k] of GLOW) for (const ox of [-w, 0, w]) for (const oy of [-h, 0, h]) { const x = X(s) + ox, y = Y(d) + oy, r = 3.1 * m, q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, `rgba(214,255,238,${k})`); q.addColorStop(0.05, `rgba(74,246,196,${0.95 * k})`); q.addColorStop(0.3, `rgba(16,168,140,${0.7 * k})`); q.addColorStop(1, 'rgba(8,84,84,0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  if (!night) for (let i = 0; i < 90; i++) { const x = R() * w, y = R() * h, r = 40 + R() * 120, q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, `rgba(${R() < 0.5 ? '96,160,206' : '22,64,120'},0.22)`); q.addColorStop(1, 'rgba(40,90,150,0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  for (let i = 0; i < 2600; i++) { const x = R() * w, y = R() * h, l = 4 + R() * 15, a = (R() - 0.5) * 1.3; g.strokeStyle = night ? (R() < 0.5 ? `rgba(2,24,30,${0.32 * R()})` : `rgba(190,255,232,${0.2 * R()})`) : (R() < 0.45 ? `rgba(190,222,240,${0.2 * R()})` : `rgba(14,46,92,${0.26 * R()})`); g.lineWidth = 0.8 + R() * 1.6; g.beginPath(); g.moveTo(x - Math.cos(a) * l, y - Math.sin(a) * l); g.quadraticCurveTo(x + (R() - 0.5) * 6, y + (R() - 0.5) * 8, x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); }
});
const water = env => env.late('pool water', 0.8, () => { const t = waterTex(false); return { map: t, bumpMap: t, bumpScale: 1.6, emissiveMap: waterTex(true), color: '#ffffff', roughness: 0.07, metalness: 0.1, emissive: '#ffffff', emissiveIntensity: 0, transparent: true, opacity: 0.9 }; });

/* ── the pool's garden ── */
/* the crescent: its outer edge from the tip by the way in, round to its far end; its inner edge back along the deck */
const RIM = arc([[7.35, 1.5], [8.2, 1.8], [9.2, 1.78], [10.2, 1.53], [11.1, 1.0], [11.68, 0.1], [11.97, -0.95], [12.06, -2.2], [11.98, -3.6], [11.7, -4.7], [11.2, -5.3]], 40), INN = arc([[11.2, -5.3], [10.75, -5.15], [10.52, -4.2], [10.62, -3.1], [10.56, -2.2], [10.3, -1.3], [9.95, -0.5], [9.45, 0.15], [8.8, 0.65], [8.05, 1.12], [7.35, 1.5]], 36);
/* the lower basin on the other side of the deck: the deck's edge, and the front of the step above it */
const EDGE = arc([[5.2, -0.35], [5.8, -0.47], [6.6, -0.63], [7.2, -0.83], [7.66, -1.12], [8.0, -1.6], [8.35, -2.2], [8.6, -3.0], [8.62, -3.8], [8.48, -4.75]], 28), STEP = arc([[5.3, -1.8], [5.6, -2.5], [5.9, -2.95], [6.4, -3.45], [7.0, -4.0], [7.7, -4.6]], 16), STEP3 = [[4.3, -4.3], [5.57, -4.84], [6.1, -5.25], [6.73, -5.69], [7.9, -6.1]];
function pool(b, env, walk) {
  const R = rng(31), gran = paint('#a3adb4', 'satin'), slate = paint('#454d54', 'satin'), mos = P.mosaic(), wet = water(env), floor = paint('#c3ced4', 'gloss'), deck = P.conc('#cdc8c6'), U = [SPAN[0], SPAN[1]], teal = env.lamp('#3ff0cf', 2.2, 0.9, 0.2);
  /* the grass, with holes where the water is */
  const cres = [...RIM, ...INN.slice(1, -1)], low = [...EDGE, [7.95, -4.75], ...STEP.slice().reverse(), [5.2, -1.8]];
  b.slab(P.lawn(), [[7.5, 1.9], [7.62, 3], [7.75, 4.4], [7.85, 5.55], [13.6, 5.55], [14.25, 5.25], [14.45, 4.6], [14.45, -8.7], [9.9, -8.7], [9.9, -0.3], [8.6, 0.85], [7.35, 1.45]], 0.02, LAWN, { holes: [cres], uv: [1.5, 1.5] });
  /* the crescent: floor, mosaic sides, the water, its rim of pale granite with brick below on the outside */
  b.slab(floor, cres, 0.0, 0.08); skirt(b, mos, RIM, 0.08, DECK - 0.06, { uv: 0.4 }); skirt(b, mos, INN, 0.08, DECK - 0.06, { uv: 0.4 }); b.slab(wet, cres, 0.36, 0.365, { uv: U });
  { const out = outset(RIM, 0.32), band = [...out, ...RIM.slice().reverse()]; b.slab(gran, band, DECK - 0.07, DECK); skirt(b, P.brick('#6d4f3e'), out, LAWN - 0.1, DECK - 0.07, { uv: 1, back: true }); for (let i = 2; i < RIM.length - 1; i += 4) { const p = RIM[i], q = out[i]; b.bar(paint('#6f787e'), p[0], DECK + 0.001, p[1], q[0], DECK + 0.001, q[1], 0.008, { t2: 0.004, cast: false }); } }
  /* the deck, and the way in from the street, sloping down to it */
  const plate = [[5.0, -0.3], [4.95, 1.6], [7.42, 1.75], ...INN.slice().reverse().slice(0, -5), [10.35, -5.3], [10.1, -6.3], [9.95, -7.5], [8.48, -7.5], [8.48, -4.75], ...EDGE.slice().reverse()]; b.slab(deck, plate, DECK - 0.08, DECK, { uv: [1.6, 1.6] }); skirt(b, mos, EDGE, 0.08, DECK - 0.08, { uv: 0.4 });
  { const y = d => (d < 1.7 ? DECK : d < 5.6 ? DECK - (d - 1.7) / 3.9 * 0.32 : 0.16 - (d - 5.6) / 0.7 * 0.15), A = [[4.95, 1.6], [4.86, 3], [4.8, 4.4], [4.75, 5.6], [4.72, 6.3]], B = [[7.42, 1.7], [7.58, 3], [7.7, 4.4], [7.85, 5.6], [7.9, 6.3]]; sheet(b, deck, A, B, 3, (s, d) => y(d), 1.6); skirt(b, P.conc('#a9a49c'), A, 0, 0.17, { back: true }); skirt(b, P.conc('#a9a49c'), B, 0, 0.17); for (const d of [2.9, 4.3]) b.box(paint('#8e8984'), 4.85, y(d) - 0.01, d - 0.006, 7.65, y(d) + 0.0015, d + 0.006, { cast: false }); }
  /* the lower basin, the step over it with its curved front, a second step, the dark stone blocks, the wall behind */
  b.slab(floor, low, 0.0, 0.08); b.slab(wet, low, 0.34, 0.345, { uv: U }); b.box(gran, 4.88, DECK - 0.09, -1.95, 5.2, DECK, -0.28); b.box(mos, 4.9, 0.05, -1.95, 5.19, DECK - 0.09, -0.3, { uv: [0.4, 0.4] });
  const two = [...STEP, [7.9, -4.75], ...STEP3.slice().reverse(), [3.9, -3.1], [3.85, -1.85]], cap = (l, y, w, th = 0.11) => b.slab(gran, [...l, ...outset(l, w).reverse()], y - th, y);
  skirt(b, mos, STEP, 0.05, 0.63, { uv: 0.4, back: true }); b.slab(floor, two, 0.3, 0.4); b.slab(wet, two, 0.64, 0.645, { uv: U }); cap(STEP, 0.74, -0.3); b.box(gran, 3.55, 0.63, -4.5, 3.87, 0.74, -1.6); b.box(gran, 3.55, 0.63, -1.9, 5.45, 0.74, -1.6); b.box(mos, 3.57, 0.05, -4.5, 3.86, 0.63, -1.62, { uv: [0.4, 0.4] }); b.box(mos, 3.57, 0.05, -1.88, 5.42, 0.63, -1.62, { uv: [0.4, 0.4] });
  skirt(b, mos, STEP3, 0.4, 0.99, { uv: 0.4, back: true }); cap(STEP3, 1.1, -0.28); const three = [...STEP3, [7.9, -7.3], [3.95, -7.3]]; b.slab(floor, three, 0.6, 0.7); b.slab(wet, three, 1.0, 1.005, { uv: U }); b.box(mos, 3.6, 0.05, -7.6, 8.48, 1.42, -7.3, { uv: [0.4, 0.4] }); b.box(gran, 3.56, 1.42, -7.66, 8.52, 1.52, -7.24); b.box(mos, 3.6, 0.05, -7.3, 3.95, 1.0, -4.3, { uv: [0.4, 0.4] }); b.box(gran, 3.56, 1.0, -7.3, 3.98, 1.1, -4.2);
  for (const [d0, d1, y] of [[-6.0, -4.72, 0.78], [-7.42, -6.0, 1.08]]) { b.box(slate, 7.92, 0.05, d0, 8.46, y - 0.12, d1); b.box(slate, 7.88, y - 0.12, d0, 8.5, y, d1 + 0.03); b.box(paint('#1e1b18'), 8.04, y, d0 + 0.14, 8.36, y + 0.003, d1 - 0.12, { cast: false }); }
  for (const [s, d] of [[6.02, -3.08], [6.05, -3.1], [7.1, -4.1]]) b.quad(paint('#dfe9ee', 'gloss'), 'z', s, 0.5, d + 0.03, 0.03, 0.26, { cast: false });
  /* the lamps under the water, the jet of the crescent */
  for (const [s, d, k] of GLOW) { b.sphere(teal, s, d < -4 ? 0.66 : 0.37, d, 0.05 + 0.03 * k, { seg: 8, sy: 0.4 }); b.lamp(s, (d < -4 ? 0.72 : 0.42) + 0.35, d, '#58c4a0', 1.3 * k, 0, 0); } b.lathe(env.glassEdge, [[0.13, 0.36], [0.1, 0.46], [0.06, 0.6], [0.02, 0.68], [0.003, 0.7]], 10.4, 0, 0.45, { seg: 12, cast: false });
  /* the bed up to the wall: brown earth that rises to its top */
  { const n = 26, A = [], B = [], out = outset(RIM, 0.33); for (let i = 0; i <= n; i++) { const d = 0.5 - i / n * 9.2, q = out.filter(p => p[0] > 11).reduce((a, p) => (Math.abs(p[1] - d) < Math.abs(a[1] - d) ? p : a)), w = 0.35 * Math.sin(i * 1.7) + 0.2 * Math.sin(i * 0.6); A.push([d > -5 ? Math.min(13.9, q[0] + 0.02 + Math.max(0, (d + 0.4) * 1.6)) : 12.2 + (d + 5) * 0.55, d]); B.push([14.46, d + w * 0.05]); } sheet(b, P.earth(), A, B, 5, (s, d, t) => LAWN + 0.02 + 0.27 * t * t * (3 - 2 * t) + 0.015 * Math.sin(s * 9 + d * 7), 2); }
  /* what grows in it: long leaves by the pool, spears, and low plants with reddened leaves towards the building */
  const pl = env.plants, clump = [[13.28, -2.46], [13.1, -2.8], [12.89, -3.2], [13.1, -3.7], [12.95, -4.2], [13.99, -3.9], [12.9, -0.9], [13.3, -1.4]]; clump.forEach(([s, d], i) => pl.strap(b, s, LAWN + 0.1, d, i * 57, 0.62 + (i % 3) * 0.12, i));
  for (const [s, d] of [[11.95, -5.9], [12.4, -6.5], [12.8, -7.05], [12.6, -5.6], [13.2, -6.3], [13.0, -2.2], [12.75, -1.8], [13.5, -7.6], [12.5, -7.4], [13.6, -5.4]]) pl.spears(b, s, LAWN + 0.08, d, R() * 360, 0.5 + R() * 0.3); for (let i = 0; i < 40; i++) { const d = -4.9 - R() * 3.6, s = 12.3 + R() * 1.7; pl.shrub(b, s, LAWN + 0.05, d, 0.13 + R() * 0.09, ['#8f5a4a', '#a8705c', '#7d8a4a', '#6f7a3c', '#9a6a4e', '#5f7a3a'][R() * 6 | 0], 1 + (R() * 9 | 0)); } for (let i = 0; i < 9; i++) pl.shrub(b, 13.5 + R() * 0.7, LAWN + 0.1, -0.6 - R() * 4, 0.09 + R() * 0.06, ['#7d8a4a', '#a8705c'][i % 2], 1 + (i % 9));
  for (const [s, d] of [[12.17, -6.27], [11.1, 1.62]]) { b.box(P.conc('#8f8a80'), s - 0.07, 0.1, d - 0.07, s + 0.07, d < 0 ? 0.86 : LAWN + 0.27, d + 0.07, { uv: [1, 1] }); b.box(paint('#9b978e'), s - 0.08, d < 0 ? 0.86 : LAWN + 0.27, d - 0.08, s + 0.08, d < 0 ? 0.88 : LAWN + 0.29, d + 0.08); }
  /* the grass between the way in and the ramp */
  b.slab(P.lawn(), [[4.86, 3.9], [4.92, 0], [4.88, -0.28], [4.88, -1.6], [3.55, -1.6], [3.5, -2.2], [1.2, -2.2], [0.3, -0.75], [2.3, 1.7], [3.95, 3.55], [4.78, 4.6]], 0.02, LAWN, { uv: [1.5, 1.5] });
  /* he walks on the deck, the grass, the way in; the water and its walls stop him */
  b.open(3.4, -8.7, 14.44, 1.2); b.floor(4.9, -7.6, 10.4, 1.7, DECK); b.floor(10.4, -8.7, 14.44, 0, LAWN + 0.12); b.floor(7.6, 0, 14.44, 5.6, LAWN); b.floor(0.8, -2.2, 4.9, 4.4, LAWN); b.floor(4.75, 1.6, 7.85, 5.6, DECK, 0.16, { along: 'z' }); b.floor(4.72, 5.6, 7.9, 6.3, 0.16, 0.01, { along: 'z' });
  for (const [s, d, r] of [[8.35, 1.42, 0.22], [9.2, 1.25, 0.42], [10.0, 0.95, 0.6], [10.7, 0.4, 0.62], [11.05, -0.4, 0.66], [11.25, -1.3, 0.66], [11.3, -2.3, 0.7], [11.28, -3.3, 0.7], [11.1, -4.3, 0.66], [11.05, -4.9, 0.4]]) b.post(s, d, r, 0, 1.1); b.solid(3.5, 0, -7.7, 7.95, 1.4, -1.9); b.solid(5.25, 0, -1.9, 7.4, 1, -0.95); b.solid(7.4, 0, -4.75, 8.35, 1, -1.9); b.solid(7.88, 0, -7.5, 8.5, 1.1, -4.7);
}

/* ── the wall and the way to the door ── */
function way(b, env) {
  const pl = P.plaster('#cbc9c2', 7, 1.4), steel = paint('#c4c8ca', 'metal'), brick = P.calm('#878d95'), conc = P.conc('#b7b2a6'), wh = paint('#eceae4', 'satin');
  b.box(pl, 14.45, 0, -8.7, 14.6, WALL, 4.9, { uv: [2.4, 2.4] }); b.solid(14.42, 0, -8.7, 14.7, 1, 4.95); for (let d = -8.58; d < 5; d += 1.12) { b.cyl(steel, 14.66, PATH, d, 0.022, 0.77, { seg: 10 }); b.cyl(steel, 14.66, PATH, d, 0.045, 0.012, { seg: 12 }); } b.bar(steel, 14.66, 0.82, -8.66, 14.66, 0.82, 4.86, 0.045, { round: true, seg: 10 }); b.bar(steel, 14.63, 0.665, -8.66, 14.63, 0.665, 4.86, 0.038, { round: true, seg: 10 });
  b.slab(brick, [[14.6, -7.35], [16.66, -7.35], [16.66, 4.3], [16.4, 5.2], [16.35, 6.3], [14.5, 6.3], [14.6, 4.9]], 0, PATH, { uv: [0.8, 0.8] }); b.open(14.7, -8.9, 16.66, 1); b.floor(14.6, -7.35, 16.66, 6.3, PATH);
  /* its kerb, a white band painted along it */
  { const k = [[16.66, -8.7], [16.93, -8.7], [16.93, 4.2], [16.86, 4.75], [16.6, 5.2], [16.38, 5.25], [16.62, 4.6], [16.66, 4.1]]; b.slab(conc, k, 0, 0.17, { uv: [1.6, 1.6] }); b.box(wh, 16.655, 0.1, -8.7, 16.74, 0.173, 4.1, { cast: false }); }
  /* five steps up to the lobby, their rail */
  const tile = P.paleTile(); for (let i = 0; i < 5; i++) { b.box(tile, 14.6, 0, -9.0, 16.92, PATH + (i + 1) * (FLOOR - PATH) / 5, -7.35 - i * 0.28, { uv: [1.2, 1.2] }); b.box(paint('#8d8478'), 14.6, PATH + (i + 1) * (FLOOR - PATH) / 5 - 0.012, -7.39 - i * 0.28, 16.92, PATH + (i + 1) * (FLOOR - PATH) / 5 + 0.002, -7.345 - i * 0.28, { cast: false }); } b.floor(14.6, -8.75, 16.92, -7.35, FLOOR, PATH, { along: 'z' }); b.floor(14.6, -9.2, 16.92, -8.75, FLOOR);
  for (const s of [14.72, 16.8]) { b.bar(steel, s, FLOOR + 0.9, -8.75, s, PATH + 0.95, -7.3, 0.045, { round: true, seg: 10 }); for (const [d, y] of [[-8.75, FLOOR], [-7.3, PATH]]) b.cyl(steel, s, y, d, 0.02, 0.92, { seg: 8 }); } b.solid(16.8, 0, -8.8, 16.95, 2, -7.3);
}

/* ── the forecourt behind its chain, the island, the bays along the street ── */
function court(b, env, parent, walk) {
  const R = rng(37), conc = P.conc('#b2ada2'), yel = paint('#c9972f', 'satin'), white = paint('#dedcd4');
  const flat = (m, l, y, uv = 0.75) => b.slab(m, l, 0.0, y, { uv: [uv, uv] }); flat(P.grid(1), [[16.93, -0.4], [53, -0.4], [53, 2.38], [21.9, 2.38], [21.05, 3], [21.0, 4.3], [21.3, 4.75], [16.9, 4.75], [16.93, 4.2]], PAV); flat(P.grid(1), [[53, -0.4], [66.6, -0.4], [66.6, 4.9], [53, 4.9]], PAV); flat(P.grid(0), [[16.93, -8.96], [66.6, -8.96], [66.6, -0.4], [16.93, -0.4]], PAV);
  sheet(b, conc, [[16.6, 4.75], [16.35, 6.3]], [[21.3, 4.75], [21.75, 6.3]], 4, (s, d) => PAV - (d - 4.75) / 1.55 * (PAV - 0.01), 1.6); sheet(b, conc, [[52.9, 4.9], [52.6, 6.3]], [[66.6, 4.9], [66.6, 6.3]], 6, (s, d) => PAV - (d - 4.9) / 1.4 * (PAV - 0.01), 1.6); b.open(16.93, -8.85, 66.4, 0.6); b.floor(16.93, -9, 66.6, 4.8, PAV);
  for (let s = 17.05; s < 52; s += 2.65) { if (s > 31 && s < 33) continue; b.box(yel, s, PAV, -6.82, s + 1.75, PAV + 0.13, -6.68); b.box(paint('#d8b45a', 'satin'), s, PAV + 0.13, -6.8, s + 1.75, PAV + 0.134, -6.7, { cast: false }); }
  /* the three striped posts, the chain between the first two */
  const at3 = [[17.2, 4.3], [19.1, 4.22], [21.1, 4.12]]; for (const [s, d] of at3) { for (const q of T.chainPost()) b.put(q.mat, q.geo, s, PAV, d); b.post(s, d, 0.08, 0, 1); } { const [p, q] = [at3[1], at3[2]], ch = paint('#7d8184', 'metal'), g = new THREE.TorusGeometry(0.021, 0.0055, 5, 10); g.scale(1.45, 1, 1); for (let i = 0; i < 46; i++) { const f = (i + 0.5) / 46, h = g.clone(); if (i % 2) h.rotateX(Math.PI / 2); h.rotateZ(Math.atan2((8 * f - 4) * 0.44, 2)); b.put(ch, h, p[0] + (q[0] - p[0]) * f, PAV + 0.62 - 0.44 * 4 * f * (1 - f), p[1] + (q[1] - p[1]) * f, 0, 1, { cast: false }); } } b.solid(19.1, 0, 4.1, 21.1, 0.9, 4.3);
  /* the island: a kerb round grass, a clipped hedge, balls of leaves, the lantern; the walk of brown blocks outside it */
  const round = (r, d0, s0, s1) => [...Array.from({ length: 11 }, (_, i) => { const a = Math.PI / 2 + i / 10 * Math.PI; return [s0 + Math.cos(a) * r, d0 + Math.sin(a) * r]; }), ...Array.from({ length: 11 }, (_, i) => { const a = -Math.PI / 2 + i / 10 * Math.PI; return [s1 + Math.cos(a) * r, d0 + Math.sin(a) * r]; })], o = round(1.25, 3.65, 22.3, 50.8), inn = round(1.09, 3.65, 22.3, 50.8);
  flat(P.paver('#85766a'), [[21.35, 4.7], [22, 5.0], [51, 5.0], [51.9, 4.7], [52.1, 5.4], [51.6, 6.2], [51, 6.35], [22.3, 6.35], [21.6, 6.1], [21.25, 5.4]], 0.15, 0.8); b.slab(conc, o, 0, 0.3, { holes: [inn], uv: [1.6, 1.6] }); b.slab(P.lawn(), inn, 0.05, 0.285, { uv: [1.5, 1.5] }); b.floor(21, 2.4, 52, 4.9, 0.29); b.floor(21.3, 4.9, 52, 6.35, 0.15); { const l = [[52.1, 5.5], [51.6, 6.2], [51, 6.4], [22.3, 6.4], [21.6, 6.15], [21.2, 5.5]]; for (let i = 0; i + 1 < l.length; i++) b.bar(conc, l[i][0], 0.075, l[i][1], l[i + 1][0], 0.075, l[i + 1][1], 0.15, { t2: 0.15 }); }
    { const l = [], q = rng(71); for (let i = 0; i < 760; i++) { const a = q(), s = a < 0.62 ? 17.1 + q() * 4.2 : 21.8 + q() * 30, d = a < 0.62 ? 4.7 - Math.pow(q(), 1.5) * 4.6 : 2.2 - Math.pow(q(), 1.3) * 2.2; l.push([s, PAV - 0.004, d, q() * 360, 0.34 + q() * 0.42, q() * 3 | 0]); } env.yardTufts = l; }
  const pl = env.plants; pl.mass(b, Array.from({ length: 14 }, (_, i) => [24.3 + Math.cos(i / 14 * 6.283) * 0.84, 3.72 + Math.sin(i / 14 * 6.283) * 0.84]), 0.27, 0.72, { tint: '#7f8f45', seed: 5, inset: 0.3, size: 0.2, sprigs: 26 }); pl.topiary(b, 24.3, 0.74, 3.72, 0.86, '#8a9a4a', 1); pl.topiary(b, 27.3, 0.66, 3.95, 0.66, '#8a9a4a', 2); pl.topiary(b, 29.9, 0.62, 4.05, 0.7, '#84944a', 3); pl.mass(b, [[25.6, 3.05], [35.4, 3.05], [35.4, 4.5], [25.6, 4.5]], 0.27, 0.62, { tint: '#97a650', seed: 9, inset: 0.2, long: true }); b.solid(23.5, 0, 2.95, 35.4, 1, 4.55); pl.mass(b, [[46.5, 3.1], [50.4, 3.1], [50.4, 4.4], [46.5, 4.4]], 0.27, 0.6, { tint: '#97a650', seed: 10, inset: 0.2, long: true }); b.solid(46.5, 0, 3.1, 50.4, 1, 4.4);
  { const k = paint('#26282a', 'satin'), [s, d] = [25.35, 3.9]; b.cyl(k, s, 0.27, d, 0.06, 3.3, { r2: 0.05, seg: 12 }); b.cyl(k, s, 0.27, d, 0.1, 0.25, { seg: 12 }); b.cyl(env.late('lantern', 1.7, { color: '#efe0c4', roughness: 0.5, emissive: '#ff8a22', emissiveIntensity: 0 }), s, 3.62, d, 0.1, 0.26, { r2: 0.19, seg: 10 }); b.lathe(k, [[0.05, 3.55], [0.12, 3.6], [0.1, 3.63]], s, 0, d, { seg: 10 }); b.lathe(k, [[0.3, 3.88], [0.27, 3.93], [0.12, 3.96], [0.001, 3.97]], s, 0, d, { seg: 14 }); b.lamp(s, 3.7, d, '#ff942e', 60, 0, 0); b.post(s, d, 0.14, 0, 3); }
  /* the bays along the kerb */
  { const y = s => 8.6 + (s - 22) * 0.034; b.bar(white, 22, 0.004, y(22), 51.6, 0.004, y(51.6), 0.004, { t2: 0.13, cast: false }); for (const s of spread(22, 51.6, 5.9)) b.box(white, s - 0.065, 0.001, 6.5, s + 0.065, 0.006, y(s), { cast: false }); } for (const [s, d] of [[8.9, 8.9], [-6.5, 8.4]]) { for (const q of T.cone()) b.put(q.mat, q.geo, s, 0.003, d, 20); b.post(s, d, 0.16, 0, 0.7); }
  /* the kerbs of the street */
  for (const [a, c] of [[7.9, 14.3], [-23, -9.1]]) { b.box(conc, a, 0, 5.55, c, 0.15 + (a > 0 ? 0.1 : 0), 5.72, { uv: [1.6, 1.6] }); b.slab(P.paver('#8f8a83'), [[a, 5.72], [c, 5.72], [c, 6.2], [a, 6.2]], 0, 0.02, { uv: [0.8, 0.8] }); }
}

/* ── the ramp up between the halves; the bed on its far side with its lit palms ── */
function ramp(b, env) {
  const conc = P.conc('#a7a197'), y = d => Math.max(0.01, Math.min(0.62, (6.3 - d) / 6.9 * 0.62)), A = [[-9.3, 6.3], [-8.5, 4.4], [-7.6, 2.4], [-6.9, 0.8], [-6.5, -0.6], [-6.5, -8], [-6.5, -16]], B = [[4.7, 6.3], [4.72, 4.4], [2.95, 2.4], [1.6, 0.8], [0.4, -0.6], [2.6, -8], [2.6, -16]];
  sheet(b, conc, A, B, 6, (s, d) => y(d), 1.6); skirt(b, P.conc('#6f6a62'), B, 0, (s, d) => y(d), { uv: 1.6, back: true }); skirt(b, P.conc('#6f6a62'), A, 0, (s, d) => y(d), { uv: 1.6 }); b.open(-6.4, -15.8, 2.5, 1); b.floor(-9, -0.6, 4.7, 6.3, 0.62, 0.01, { along: 'z' }); b.floor(-6.6, -16, 2.6, -0.6, 0.62);
  { const l = [[-6.3, -0.7], [-6.75, 0.8], [-7.45, 2.4], [-8.35, 4.4], [-8.85, 5.4]]; for (let i = 0; i + 1 < l.length; i++) { const m = (y(l[i][1]) + y(l[i + 1][1])) / 2; b.bar(paint('#d3aa3f', 'satin'), l[i][0], y(l[i][1]) + 0.06, l[i][1], l[i + 1][0], y(l[i + 1][1]) + 0.06, l[i + 1][1], 0.18, { t2: 0.16 }); } }
  b.slab(P.lawn(), [[-8.95, 5.55], [-8.3, 4], [-7.4, 2], [-6.7, 0.4], [-6.6, -2], [-23, -2], [-23, 5.55]], 0, 0.4, { uv: [1.5, 1.5] }); b.floor(-23, -2, -8.2, 5.5, 0.4); b.box(P.conc('#b2ada2'), -23.15, 0, -2, -23, 0.44, 5.6, { uv: [1.6, 1.6] });
  /* a great pot with a plant of yellow and green leaves by the ramp, the back of a road sign on its foot, a clipped ball farther off */
  { const [s, d] = [-6.35, 1.1], Y = 0.5; b.lathe(paint('#a9563a'), [[0.24, 0], [0.33, 0.36], [0.37, 0.42], [0.37, 0.5], [0.32, 0.5], [0.3, 0.42], [0, 0.42]], s, Y, d, { seg: 20 }); for (let i = 0; i < 9; i++) env.plants.shrub(b, s + Math.cos(i * 2.4) * 0.2, Y + 0.5 + (i % 3) * 0.24, d + Math.sin(i * 2.4) * 0.2, 0.42 - (i % 3) * 0.05, ['#c9b83a', '#9aa83a', '#d8c84a', '#7f9a3a'][i % 4], 1 + i % 9); b.post(s, d, 0.4, 0, 1.4); }
  { const [s, d] = [-5.2, 3.4], Y = y(3.4), k = paint('#a7aaab', 'satin'); b.box(P.conc('#9b968c'), s - 0.3, Y - 0.04, d - 0.2, s + 0.3, Y + 0.14, d + 0.2); b.cyl(paint('#8f3a30', 'satin'), s, Y + 0.14, d, 0.022, 1.25, { seg: 8 }); b.cyl(k, s, Y + 1.62, d + 0.02, 0.3, 0.012, { seg: 6, rx: 90 }); b.post(s, d, 0.3, 0, 1); } env.plants.topiary(b, -9.6, 0.42, 1.0, 0.7, '#84944a', 4);
}

/** everything out of doors before Tower 2 */
export function yard(b, env, parent, walk, at, HEAD, O) {
  const glow = env.lamp('#ffe0a8', 2.8, 0.95, 0.25), G = (s, d) => at(s, d);
  b.frame(O[0], O[1], HEAD, () => {
    b.slab(P.earth(), [[-23.2, -0.6], [66.8, -0.6], [66.8, 6.34], [-23.2, 6.34]], -0.12, -0.012, { uv: [2, 2] });
    pool(b, env, walk); way(b, env); court(b, env, parent, walk); ramp(b, env);
    for (const [s, d, y] of [[7.95, 5.2, LAWN], [4.35, 5.1, 0.13], [-9.2, 5.2, 0.4], [-13.7, 5.2, 0.4]]) { for (const q of T.postLamp(glow)) b.put(q.mat, q.geo, s, y, d); b.lamp(s, y + 0.62, d, '#ffe2b8', 2.0, 0, 0); b.post(s, d, 0.09, 0, 1.2); }
    for (const [s, d, r, y] of [[7.75, 4.95, 200, LAWN], [8.0, 4.0, 160, LAWN], [12.05, 2.35, 250, LAWN], [13.3, 1.0, 180, LAWN], [-14.0, 4.4, 20, 0.4], [-17.4, 3.6, 30, 0.4], [-18.4, 3.6, 340, 0.4], [-19.6, 4.2, 60, 0.4]]) { for (const q of T.spot(env.lamp('#fff2d2', 2.6, 0.95, 1.7))) b.put(q.mat, q.geo, s, y, d, r); if (s < 0) b.lamp(s, y + 0.4, d, '#ffd8a0', 2.6, 0, 0); }
  });
  foxtails(parent, [[13.14, 1.49, 2.75, LAWN], [11.76, 1.78, 2.55, LAWN], [7.54, 4.67, 2.9, LAWN], [8.32, 3.07, 3.1, LAWN, 1], [-14.6, 4.75, 2.7, 0.4], [-17.9, 3.95, 2.8, 0.4], [-18.95, 3.9, 2.75, 0.4]].map(([s, d, h, y, k]) => [...G(s, d), h, y, k]), 'avida palms', walk);
  { const by = [[], [], []]; for (const [s, y, d, r, q, k] of env.yardTufts) { const [x, z] = G(s, d); by[k].push([x, y, z, r, q]); } by.forEach((l, k) => tuftsAt(parent, l, k)); }
  trees(parent, [[...G(37.2, 4.4), 2.7, 7.2, 'broad'], [...G(44.1, 4.2), 2.0, 5.8, 'broad']], 'avida trees', walk);
  /* cars by the island and under the building: where the pictures have one, and a few more */
  const R = rng(5); for (const [s, d, t, q] of [[25.1, 7.45, 0, 0.6225], [30.9, 7.4, 0, 0.42], [36.7, 7.45, 0, 0.23], [48.3, 7.4, 0, 0.71]]) { const [x, z] = G(s, d); env.streetCars.push([x, 0.0, z, HEAD - 90 + t, q]); b.frame(x, z, HEAD, () => b.solid(-2.2, 0, -0.9, 2.2, 1.5, 0.9)); }
  for (const [s, q] of [[38.9, 0.05], [41.6, 0.7], [46.9, 0.35]]) { const [x, z] = G(s, -3.9); env.streetCars.push([x, PAV, z, HEAD, q]); b.frame(x, z, HEAD, () => b.solid(-0.9, 0, -2.2, 0.9, 1.5, 2.2)); }
}

/* ── the lobby ── (in the podium's frame: X(s) along it, z into the building) */
const SOFA = '#8f7f68', YELLOW = '#d39a2b';
export function lobby(b, env, X) {
  const S = env.sheet, wh = paint('#e4e4df', 'satin'), gy = paint('#1c1d1f', 'satin'), tile = P.paleTile(), Z = 9.0, ZB = 13.8, ZP = 17.6, S0 = 14.5, S1 = 20.6, SP = 17.6, Y = FLOOR, H = 3.66, cream = paint('#d9cfbd'), wall = paint('#ebe7dd');
  const box = (m, s0, y0, z0, s1, y1, z1, o) => b.box(m, X(s1), y0, z0, X(s0), y1, z1, o);
  b.push(0, Y, 0);
  /* floor of large tiles, the ceiling with its lamps */
  box(tile, S0, -Y, Z - 0.06, S1, 0, ZB, { uv: [1.2, 1.2] }); box(tile, S0, -Y, ZB, SP, 0, ZP, { uv: [1.2, 1.2] }); b.quad(paint('#f3f1ea'), '-y', X((S0 + S1) / 2), H - Y, (Z + ZB) / 2, S1 - S0, ZB - Z); b.quad(paint('#f3f1ea'), '-y', X((S0 + SP) / 2), H - Y, (ZB + ZP) / 2, SP - S0, ZP - ZB); b.open(X(S1) + 0.15, Z - 0.6, X(S0) - 0.15, ZB - 0.2); b.open(X(SP) + 0.1, ZB - 0.3, X(S0) - 0.15, ZP - 0.2); b.floor(X(S1), Z - 0.3, X(S0), ZP, 0);
  /* the front: a low plinth, a white sill, upright bars of white aluminium with a grey side, clear panes; the door over the steps */
  box(cream, SP - 0.75, -Y, Z - 0.02, S1 + 0.1, 0.26, Z + 0.14); box(P.plaster('#d2ccbf', 5, 1), SP - 0.75, -Y, Z - 0.04, S1 + 0.1, 0.2, Z - 0.02, { uv: [2.4, 2.4] }); box(wh, SP - 0.75, 0.26, Z - 0.05, S1 + 0.1, 0.37, Z + 0.12); box(wh, S0, H - Y - 0.1, Z - 0.06, S1 + 0.1, H - Y + 0.05, Z + 0.08);
  for (const s of [16.92, 18.1, 19.3, 20.5]) { box(wh, s - 0.045, 0.3, Z + 0.006, s + 0.045, H - Y, Z + 0.17); box(wh, s - 0.045, 0.3, Z - 0.04, s + 0.045, H - Y, Z - 0.006); box(gy, s - 0.052, 0.36, Z - 0.007, s + 0.052, H - Y, Z + 0.007); } box(wh, 14.5, 0, Z - 0.06, 14.74, H - Y, Z + 0.12); b.quad(env.glass, '-z', X(18.75), 1.55, Z, 3.7, 2.5, { cast: false });
  { const a = X(16.82), c = X(14.74), m = (a + c) / 2, st = paint('#c9ccce', 'metal'); b.box(wh, a, 2.2, Z - 0.05, c, 2.3, Z + 0.06); b.quad(env.glass, '-z', m, 2.5, Z, c - a, 0.42, { cast: false }); b.quad(env.glass, '-z', m, 1.1, Z, c - a, 2.2, { cast: false }); for (const x of [a, m - 0.03, m + 0.0, c - 0.04]) b.box(wh, x, 0, Z - 0.03, x + 0.04, 2.2, Z + 0.03, { cast: false }); for (const s of [-1, 1]) b.bar(st, m + s * 0.11, 0.75, Z - 0.08, m + s * 0.11, 1.55, Z - 0.08, 0.03, { round: true, seg: 8 }); b.solid(a, -1, Z - 0.05, c, 2.6, Z + 0.05); b.solid(X(S1 + 0.1), -1, Z - 0.1, a, 2.6, Z + 0.14);
    b.sign(S, S.board('av lobby', 640, 70, '#2a2d31', [['AVIDA TOWERS CEBU  ·  TOWER 2', 40, '#f1efe9', 'bold', 0.52]]), m, H - Y + 0.22, Z - 0.1, 2.9, 0.32, 0, { lit: true }); }
  /* walls: white split tiles on the right as one comes in from the glass, plaster at the left; at the back dark glass and brown boards with two strips of light */
  box(P.brick('#d4cfc4'), S1, 0, Z, S1 + 0.12, H - Y, ZB, { uv: [1.7, 1.0], solid: true }); box(wall, S0 - 0.14, 0, Z, S0, H - Y, ZP, { solid: true }); box(wall, SP, 0, ZB, S1, H - Y, ZB + 0.14, { solid: true }); box(wall, SP, 0, ZB, SP + 0.14, H - Y, ZP, { solid: true }); box(wall, S0, 0, ZP, SP, H - Y, ZP + 0.14, { solid: true });
  b.quad(paint('#2b2f33', 'mirror'), '-z', X(18.45), 1.3, ZB - 0.01, 1.5, 2.6, { cast: false }); for (const [s0, s1] of [[19.25, 19.62], [19.7, 20.05]]) box(P.boards('#8a5a35', 5), s0, 0, ZB - 0.06, s1, 2.7, ZB, { uv: [1.2, 1.2] }); for (const s of [19.66, 20.09]) box(env.lamp('#fff2d2', 2.6, 0.95, 1.7), s - 0.03, 0.1, ZB - 0.05, s + 0.03, 2.6, ZB - 0.03); box(paint('#d8cfbf', 'satin'), 20.14, 0, ZB - 0.04, 20.56, 2.1, ZB);
  /* the lifts at the end of the passage, the desk by its wall (GUESSED) */
  for (const s of [15.25, 16.75]) { box(paint('#b9bdbf', 'metal'), s - 0.48, 0, ZP - 0.05, s + 0.48, 2.15, ZP); box(paint('#6f7376', 'metal'), s - 0.01, 0, ZP - 0.056, s + 0.01, 2.15, ZP - 0.05); box(P.boards('#7a5236', 5), s - 0.62, 0, ZP - 0.03, s - 0.48, 2.3, ZP, { uv: [1, 1] }); box(P.boards('#7a5236', 5), s + 0.48, 0, ZP - 0.03, s + 0.62, 2.3, ZP, { uv: [1, 1] }); b.box(env.lamp('#ff6a3a', 2.2, 0.9, 1.6), X(s) - 0.05, 2.3, ZP - 0.04, X(s) + 0.05, 2.36, ZP - 0.03); }
  b.rounded(P.boards('#7a5236', 5), X(15.35), 0, 11.6, X(14.75), 1.05, 14.1, 0.02, 1, { uv: [1.6, 1.2], solid: true }); b.box(paint('#e9e4d8', 'gloss'), X(15.42), 1.05, 11.5, X(14.7), 1.1, 14.2); b.box(paint('#1b1d20', 'gloss'), X(15.0) - 0.02, 1.1, 12.5, X(15.0) + 0.02, 1.45, 13.0);
  /* seats: yellow chairs on steel, a brown sofa of ribbed cloth with lace on its back, one like it under the glass, a wicker chair, the drum of white cane, the console on steel legs */
  const seat = (s, z, w, c, r, lace) => { b.push(X(s), 0, z, r); const m = paint(c, 'cloth'), leg = paint('#c3c6c8', 'metal'), sofa = w > 1; if (sofa) { b.rounded(m, -w / 2, 0.06, -0.38, w / 2, 0.4, 0.38, 0.03, 2); b.rounded(m, -w / 2, 0.38, 0.16, w / 2, 0.76, 0.38, 0.04, 2); for (const q of [-1, 1]) { const a = q > 0 ? w / 2 - 0.16 : -w / 2; b.rounded(m, a, 0.38, -0.38, a + 0.16, 0.6, 0.3, 0.04, 2); for (const p of [-1, 1]) b.box(paint('#2a211b'), q * (w / 2 - 0.1) - 0.05, 0, p * 0.3 - 0.05, q * (w / 2 - 0.1) + 0.05, 0.06, p * 0.3 + 0.05); } for (let i = 0; i < w / 0.05; i++) b.box(paint('#7d6e59', 'cloth'), -w / 2 + i * 0.05, 0.08, -0.383, -w / 2 + i * 0.05 + 0.008, 0.38, -0.378, { cast: false }); if (lace) for (const p of [-0.33, 0.33]) { b.box(paint('#e6ddd0', 'cloth'), p - 0.2, 0.56, 0.148, p + 0.2, 0.772, 0.158, { cast: false }); b.box(paint('#e6ddd0', 'cloth'), p - 0.2, 0.764, 0.15, p + 0.2, 0.774, 0.385, { cast: false }); } }
    else { b.rounded(m, -w / 2, 0.3, -0.36, w / 2, 0.5, 0.34, 0.05, 2); b.rounded(m, -w / 2, 0.3, 0.16, w / 2, 0.92, 0.36, 0.05, 2); for (const q of [-1, 1]) { b.box(leg, q * (w / 2 - 0.05) - 0.02, 0, -0.33, q * (w / 2 - 0.05) + 0.02, 0.3, -0.29); b.box(leg, q * (w / 2 - 0.05) - 0.02, 0, 0.27, q * (w / 2 - 0.05) + 0.02, 0.3, 0.31); b.box(leg, q * (w / 2 - 0.05) - 0.02, 0, -0.33, q * (w / 2 - 0.05) + 0.02, 0.04, 0.31); } } b.solid(-w / 2, 0, -0.38, w / 2, 0.8, 0.38); b.pop(); };
  seat(18.35, 12.2, 0.72, YELLOW, 270); seat(18.45, 13.25, 0.72, YELLOW, 270); seat(20.1, 13.0, 1.35, SOFA, 90, true); seat(19.98, 9.62, 1.2, SOFA, 180);
  { const x = X(18.42), z = 12.72, st = paint('#c3c6c8', 'metal'); b.box(env.glassEdge, x - 0.24, 0.5, z - 0.17, x + 0.24, 0.515, z + 0.17, { cast: false }); for (const q of [-1, 1]) for (const p of [-1, 1]) b.box(st, x + q * 0.22 - 0.012, 0, z + p * 0.15 - 0.012, x + q * 0.22 + 0.012, 0.5, z + p * 0.15 + 0.012); b.rounded(paint('#17181a', 'gloss'), x - 0.16, 0.515, z - 0.1, x + 0.16, 0.54, z + 0.1, 0.01, 1); for (const q of [-0.06, 0.05]) b.cyl(paint('#dfe3e4', 'gloss'), x + q, 0.54, z, 0.028, 0.05, { seg: 12 }); }
  { const st = paint('#b9bcbe', 'metal'); for (const z of [12.5, 13.6]) for (const s of [20.28, 20.54]) box(st, s - 0.013, 0, z - 0.013, s + 0.013, 1.15, z + 0.013); for (const y of [0.35, 0.78, 1.15]) { box(env.glassEdge, 20.28, y, 12.5, 20.54, y + 0.012, 13.6, { cast: false }); for (const s of [20.28, 20.54]) box(st, s - 0.01, y - 0.02, 12.5, s + 0.01, y, 13.6, { cast: false }); } b.lathe(paint('#d9d4c6', 'gloss'), [[0.06, 0], [0.11, 0.12], [0.1, 0.24], [0.04, 0.3], [0.05, 0.33], [0, 0.33]], X(20.41), 1.162, 12.85, { seg: 16 }); }
  { const wk = P.weave('#c9bda6'), x = X(20.2), z = 11.35; b.push(x, 0, z, 90); b.rounded(wk, -0.36, 0.1, -0.34, 0.36, 0.4, 0.34, 0.05, 1, { uv: [0.12, 0.12] }); b.rounded(wk, -0.36, 0.38, 0.18, 0.36, 0.85, 0.34, 0.05, 1, { uv: [0.12, 0.12] }); b.rounded(paint('#eceae4', 'cloth'), -0.3, 0.4, -0.3, 0.3, 0.5, 0.2, 0.04, 2); b.solid(-0.36, 0, -0.34, 0.36, 0.9, 0.34); b.pop(); }
  { const x = X(19.35), zc = 11.15, cane = paint('#eceae4', 'satin'); b.cyl(P.weave('#d9d3c6'), x, 0.42, zc, 0.3, 0.02, { seg: 28 }); b.cyl(cane, x, 0.4, zc, 0.312, 0.03, { seg: 28 }); for (const [r, y] of [[0.3, 0.41], [0.43, 0.25], [0.37, 0.05]]) { const g = new THREE.TorusGeometry(r, 0.011, 6, 32); g.rotateX(Math.PI / 2); b.put(cane, g, x, y, zc); } for (let i = 0; i < 14; i++) for (const k of [-1, 1]) { const f = q => { const r = 0.3 + 0.13 * Math.sin(Math.min(1, q * 1.15) * Math.PI * 0.62), a = (i + q * 0.5 * k) / 14 * 6.2832; return [x + Math.cos(a) * r, 0.42 - q * 0.36, zc + Math.sin(a) * r]; }; b.tube(cane, [f(0), f(0.33), f(0.66), f(1)], 0.008, { seg: 5 }); } b.post(x, zc, 0.4, 0, 0.8); }
  /* the tall lamp of dark sticks by the glass, as it stands in his picture */
  { const x = X(17.75), zc = 9.7, sk = paint('#352d27'), R = rng(3), n = 44; for (let i = 0; i < n; i++) { const a = (i + (R() - 0.5) * 0.6) / n * 6.2832, j = (R() - 0.5) * 0.07, q = (R() - 0.5) * 0.12; b.bar(sk, x + Math.cos(a) * 0.165, 0.02, zc + Math.sin(a) * 0.165, x + Math.cos(a + q) * 0.118, 1.42 + j, zc + Math.sin(a + q) * 0.118, 0.0085, { round: true, seg: 5 }); } for (const [y, r] of [[0.04, 0.166], [0.66, 0.146], [1.0, 0.134]]) { const g = new THREE.TorusGeometry(r, 0.006, 5, 28); g.rotateX(Math.PI / 2); b.put(sk, g, x, y, zc); } b.cyl(env.late('lobby shade', 0.9, { color: '#cdbfa8', roughness: 0.95, emissive: '#ffcf90', emissiveIntensity: 0 }), x, 0.06, zc, 0.13, 1.3, { r2: 0.1, seg: 20 }); b.lamp(x, 1.55, zc, '#ffd49a', 1.4, 0, 0); b.post(x, zc, 0.2, 0, 1.4); }
  for (const [s, z] of [[15.8, 10.2], [15.8, 12.6], [15.8, 15.2], [18.6, 10.4], [18.6, 12.8], [20, 11.6]]) { b.cyl(env.lamp('#fff2d2', 2.6, 0.95, 1.7), X(s), H - Y - 0.02, z, 0.08, 0.012, { seg: 14 }); b.lamp(X(s), H - Y - 0.12, z, '#ffe4b8', 1.0, 1); }
  b.pop();
}
/** his luggage (bags.js) by the glass, where IMG_5151 and 5152 have it */
export function luggage(b, env, X) {
  b.push(X(18.52), FLOOR, 9.86, 4); softCase(b); b.contact(0, 0, 0.25, 0.16, 0.6); b.solid(-0.27, 0, -0.17, 0.27, 0.9, 0.17); b.pop();
  b.push(X(18.52), FLOOR, 9.36, 214); b.pushM(new THREE.Matrix4().makeRotationX(0.1)); backpack(b); b.pop(); b.contact(0, 0, 0.14, 0.1, 0.5); b.pop(); b.push(X(17.86), FLOOR, 9.74, 12); handBag(b); b.contact(0, 0, 0.19, 0.11, 0.5); b.solid(-0.2, 0, -0.12, 0.2, 0.85, 0.12); b.pop();
}
