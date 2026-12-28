/* The street trees of Doris Way: old coast tea trees, their trunks bent and twisted, their leaves hanging. Each stands where the aerial picture has its crown (town.js CROWNS); those by the houses he stopped at are grown limb by limb where his pictures and Street View
   have their trunks. The rest of the crowns, in the yards behind, are a few shapes for all. */
import * as THREE from 'three';
import { boughAt, sprayMaterial } from '../../engine/boughs.js';
import { plantMaterial, mergePlants } from '../../engine/plants.js';
import { lit, shine, twin } from '../../engine/nightlight.js';
import { CROWNS, street, ground, KERB, VIEWS, at } from './plan.js';

/** where a trunk stands and how it leans, for those he saw close by: [x, z of the South Bay world, how wide its crown, how high, lean E, lean N, trunk, kind, what his pictures show of its limbs (engine/boughs.js: way, arms, skirt; east, up, south of its foot)] */
export const NEAR = [
  // before the garden of lights (IMG_8303): two with their trunks bent, their leaves hanging over the roadway; a thick old one in the garden
  [1848.2, 11411.6, 6.4, 12.8, -1.7, 1.2, 0.25, 'tea', { way: [[-0.79, 1.87, 0], [-0.98, 3.5, 0], [-0.65, 4.75, 0]], skirt: [40, 1.7], low: 4.7 }], [1855.0, 11412.0, 6.4, 13.2, 0.6, 0.2, 0.26, 'tea', { way: [[0.2, 1.28, 0], [-0.3, 3.25, 0], [-0.59, 4.8, 0]], skirt: [80, 2.4], low: 4.7 }], [1853.5, 11406.0, 4.4, 6.8, 0.4, 0.6, 0.38, 'old', {}],
  // by the white house's lane and along the first bend; the last but one the lit one of IMG_8314, its long low limb over the lawn
  [1998.0, 11444.8, 5.4, 9.6, 1.0, 0.8, 0.24, 'tea', { fork: 3.4, low: 4.6, skirt: [16, 1.2] }], [1986.6, 11440.6, 5.0, 9.2, -0.8, 0.8, 0.22, 'tea', { fork: 3.2, low: 4.4, skirt: [12, 1.2] }], [2011.0, 11452.6, 5.0, 10.2, 1.4, 1.6, 0.27, 'tea', { fork: 3.8, low: 5.2, skirt: [18, 1.0] }],
  [2021.6, 11461.0, 5.2, 10.4, 1.4, 0.2, 0.27, 'tea', { way: [[-0.28, 1.2, 0], [0.12, 2.1, 0], [-0.05, 2.75, 0]], low: 5.0, skirt: [20, 1.3], arms: [[[-0.9, 3.3, 0.1], [-1.9, 4.5, 0], [-2.0, 6.2, 0.1]], [[-0.9, 2.9, -0.1], [-1.8, 3.05, -0.2], [-3.3, 3.5, 0.5], [-4.8, 4.05, 0.8]], [[-1.6, 5.2, -1.2], [-4.2, 6.0, -2.8], [-6.5, 5.1, -3.8]]] }],
  [2032.0, 11474.4, 5.4, 9.8, 1.0, 0.0, 0.26, 'tea', { fork: 3.4, low: 4.6, skirt: [12, 1.2] }],
  // the two grey bushes, tall as trees, behind the fence at the crossing (IMG_8301); the thin young tree by the brick house (IMG_8311)
  [1837.8, 11426.9, 3.6, 9.4, 0, 0, 0.10, 'bush', {}], [1830.8, 11428.4, 4.0, 8.4, 0.2, 0, 0.11, 'bush', {}], [1999.3, 11448.9, 0.95, 4.6, 0.1, 0, 0.045, 'slim', {}],
  // the corner at the bend (IMG_8315): the twisted one at the left, the cedar at the right with its long low limb
  [1948.8, 11638.7, 6.4, 12.0, -0.8, -1.9, 0.40, 'tea', { way: [[0.1, 1.9, 0], [-0.1, 3.4, 0.3], [-0.45, 4.8, 0.5], [-0.5, 6.0, 0.6]], low: 5.6, skirt: [22, 1.2] }], [1957.1, 11633.5, 7.6, 16.0, 0.4, 0.4, 0.44, 'cedar', { way: [[-0.05, 2.0, 0], [-0.2, 4.0, 0], [-0.25, 5.7, 0]], low: 5.0, arms: [[[1.6, 5.95, -0.6], [4.2, 6.7, -1.6], [6.4, 7.3, -2.2]], [[-1.4, 7.6, 1.0], [-2.6, 9.2, 1.9], [-4.2, 9.6, 3.0]]] }],
];
/** no crown of the aerial picture's stands here: the open middle of what he took at the brick house and on the lawn (x, z, heading, half as wide, how far) */
const OPEN = [[2008.8, 11444.6, 210.6, 35, 17], [2015.8, 11452.4, 180, 32, 18], [1818.2, 11422.3, 94.5, 14, 26], [1880.7, 11414.9, 55, 34, 14], [1959.5, 11438.5, 186, 36, 14], [1968.8, 11645.2, 306, 14, 31]];
const open = OPEN.map(([x, z, h, w, d]) => [...at(x, z), h, w, d]), isOpen = (E, N) => open.some(([e, n, h, w, d]) => { const a = Math.hypot(E - e, N - n), t = Math.atan2(E - e, N - n) * 180 / Math.PI; return a < d && Math.abs((t - h + 540) % 360 - 180) < w; });
const KIND = {
  tea: { spray: 'twig', n: 9, per: 4, size: 0.62, low: 0.42, fork: 0.27, dome: 0.75, wave: 2.4, hang: -0.7, tint: [['#5c6a44', '#8a9560'], ['#55633f', '#7f8b58']], bark: '#a3917c', limbs: 3, mass: 6, ms: 0.5 },
  old: { spray: 'twig', n: 12, per: 3, size: 0.5, low: 0.36, fork: 0.2, dome: 0.6, wave: 2.0, hang: -0.2, tint: [['#56603f', '#78835a']], bark: '#8f8172', limbs: 4, mass: 7, ms: 0.5 },
  cedar: { spray: 'twig', n: 7, per: 5, size: 0.55, low: 0.3, fork: 0.3, dome: 0.6, wave: 1.2, hang: -0.25, tint: [['#5f6d5c', '#8e9b83']], bark: '#8d7a69', limbs: 7, mass: 3, ms: 0.5, mid: 0.36 },
  bush: { spray: 'twig', n: 15, per: 4, size: 0.46, low: 0.12, fork: 0.05, dome: 0.2, wave: 1.3, hang: 0.35, tint: [['#4b503c', '#6d7156'], ['#454b38', '#666b51']], bark: '#8b7d68', limbs: 7, mass: 8, ms: 0.45 },
  slim: { spray: 'twig', n: 80, per: 3, size: 0.30, low: 0.2, fork: 0.12, dome: 0.2, wave: 1.0, hang: 0.3, tint: [['#5d6b3c', '#8a9560']], bark: '#7b6c5a', limbs: 4, mass: 0, ms: 0.3 },
  round: { spray: 'gloss', n: 9, per: 2, size: 0.5, low: 0.3, fork: 0.26, dome: 0.5, wave: 1.0, hang: 0.1, tint: [['#4c5a3c', '#6f7d52'], ['#536044', '#78855c']], bark: '#7d7062', limbs: 3, mass: 6, ms: 0.6 },
};
const grow = (k, r, h, o) => { const K = KIND[k], i = o.i || 0, m = o.far ? 0.16 : 1; return boughAt({ at: o.at || [0, 0, 0], h, r, low: o.low ?? h * K.low, fork: o.fork ?? Math.min(2.6, h * K.fork), way: o.way, arms: o.arms, skirt: o.skirt, trunk: o.trunk ?? 0.06 + r * 0.03, limbs: K.limbs + i % 2, n: Math.round(Math.max(16, r * r * K.n * m)), per: o.far ? 0 : K.per, size: K.size, spray: K.spray, dome: K.dome, mid: K.mid, wave: K.wave, hang: K.hang, far: o.far, bare: 6, dim: o.far ? 0.8 : 1, mass: Math.round(r * r * (o.far ? 3 : K.mass)), massSize: o.far ? 1.0 : K.ms, seed: 5 + i * 7, turn: i * 1.7, tint: K.tint[i % K.tint.length][0], tint2: K.tint[i % K.tint.length][1], bark: K.bark, lean: [o.lean?.[0] || 0, -(o.lean?.[1] || 0)] }); };
const y0 = (E, N) => ground(E, N) + (street(E, N).s > 0 ? KERB : 0) - 0.05;

export function buildTrees(scene, light) {
  const wood = lit(twin(plantMaterial())), leaf = lit(twin(sprayMaterial())), W = [], L = [], spots = [], stems = [];
  NEAR.forEach(([x, z, r, h, le, ln, t, k, more], i) => { const [E, N] = at(x, z), o = grow(k, r, h, { at: [E, y0(E, N), -N], i, trunk: t, lean: [le, ln], ...more }); W.push(o.wood); L.push(o.leaves); spots.push([E, N]); stems.push([E, N, t + 0.06]); });
  const v = Object.values(VIEWS).map(q => [q.pose[0], -q.pose[2]]), far = { tea: [], round: [] };
  CROWNS.forEach(([E, N, r, k], i) => { if (r < 1.6 || isOpen(E, N) || spots.some(p => Math.hypot(p[0] - E, p[1] - N) < r * 0.75 + 1.4)) return; const s = street(E, N).s, row = s > -2.6 && s < 7.5 && r > 2.6, d = Math.min(...v.map(p => Math.hypot(p[0] - E, p[1] - N))); let e = E, n = N; if (row && s < 1.9) { const g = 0.4, a = street(E + g, N).s - street(E - g, N).s, b = street(E, N + g).s - street(E, N - g).s, l = Math.hypot(a, b) || 1; e += a / l * (2.2 - s); n += b / l * (2.2 - s); } if (isOpen(e, n)) return;   // (a crown over the roadway has its trunk behind the walk)
    if (row && d < 17) { const o = grow('tea', Math.min(r, 6), 6.5 + r * 0.8, { fork: 2.6 + r * 0.12, low: 3.4 + r * 0.2, skirt: [10, 1.0], at: [e, y0(e, n), -n], i, lean: [(E - e) * 0.8, (N - n) * 0.8] }); W.push(o.wood); L.push(o.leaves); stems.push([e, n, 0.3]); } else { far[row ? 'tea' : 'round'].push([e, n, r, i]); if (row) stems.push([e, n, 0.28]); } });
  const add = (g, m, name, wrap) => { if (!g.length) return; const o = new THREE.Mesh(shine(mergePlants(g), light, wrap), m); o.name = name; scene.add(o); }; add(W, wood, 'the trees by him', 0.2); add(L, leaf, 'their leaves', 0.75);
  /* those further off: some shapes for all, each lit as its middle is */
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
  const row_ = { tea: true }; for (const k in far) for (let s = 0; s < 3; s++) { const A = far[k].filter((_, i) => i % 3 === s); if (!A.length) continue; const u = grow(k, 5, 8, { i: s + 1, far: true }); for (const [g, m, name] of [[u.wood, plantMaterial(), 'wood'], [u.leaves, sprayMaterial(), 'leaves']]) { const o = new THREE.InstancedMesh(g, m, A.length); A.forEach(([E, N, r, i], j) => { o.setMatrixAt(j, m4.compose(new THREE.Vector3(E, y0(E, N), -N), q.setFromAxisAngle(up, i * 2.4), new THREE.Vector3(r / 5, (row_[k] ? 6.2 + r * 0.8 : 4.6 + r * 0.7) / 8, r / 5))); const v = 0.85 + 0.06 * (i % 5); o.setColorAt(j, c.setRGB(v, v, v)); }); o.name = 'trees further off, ' + name; o.frustumCulled = false; scene.add(o); } }
  return { stems, near: W.length, far: far.tea.length + far.round.length };
}
