/* The street trees of Doris Way: old coast tea trees, their trunks bent and twisted, their leaves hanging. Each stands where the aerial picture has its crown (town.js CROWNS); those by the houses he stopped at are grown limb by limb where his pictures and Street View
   have their trunks. The rest of the crowns, in the yards behind, are a few shapes for all. */
import * as THREE from 'three';
import { boughAt, sprayMaterial } from '../../engine/boughs.js';
import { plantMaterial, mergePlants } from '../../engine/plants.js';
import { lit, shine, twin } from '../../engine/nightlight.js';
import { CROWNS, street, ground, KERB, VIEWS, at } from './plan.js';

/** where a trunk stands and how it leans, for those he saw close by: [x, z of the South Bay world, how wide its crown, how high, lean E, lean N, trunk, kind] */
export const NEAR = [
  // before 1059 Avenue H (IMG_8303): two with their trunks bent, a thick old one in the garden
  [1845.6, 11411.6, 5.4, 8.2, 0.6, -1.0, 0.24, 'tea'], [1856.6, 11412.0, 6.0, 8.8, -1.2, -0.8, 0.25, 'tea'], [1853.2, 11405.4, 4.6, 6.6, 0.4, 0.6, 0.38, 'old'],
  // by the white house's lane and along the first bend
  [1998.0, 11444.8, 5.4, 7.6, 1.0, 0.8, 0.24, 'tea'], [1986.6, 11440.6, 5.0, 7.4, -0.8, 0.8, 0.22, 'tea'], [2011.0, 11452.6, 5.6, 7.8, 1.2, 0.8, 0.27, 'tea'], [2021.6, 11461.0, 5.4, 7.4, 0.8, 0.4, 0.26, 'tea'], [2032.0, 11474.4, 5.4, 7.6, 1.0, 0.0, 0.26, 'tea'],
  // the corner at the bend (IMG_8315): the twisted one at the left, the cedar at the right
  [1948.4, 11640.2, 6.2, 8.4, -0.4, -1.2, 0.30, 'tea'], [1956.2, 11634.4, 6.6, 12.5, 0.6, 0.2, 0.36, 'cedar'],
];
const KIND = {
  tea: { spray: 'twig', n: 9, per: 4, size: 0.62, low: 0.42, fork: 0.27, dome: 0.75, wave: 2.4, hang: -0.7, tint: [['#5c6a44', '#8a9560'], ['#55633f', '#7f8b58']], bark: '#a3917c', limbs: 3, mass: 6, ms: 0.5 },
  old: { spray: 'twig', n: 12, per: 3, size: 0.5, low: 0.36, fork: 0.2, dome: 0.6, wave: 2.0, hang: -0.2, tint: [['#56603f', '#78835a']], bark: '#8f8172', limbs: 4, mass: 7, ms: 0.5 },
  cedar: { spray: 'needle', n: 6, per: 3, size: 0.7, low: 0.3, fork: 0.3, dome: 0.8, wave: 1.0, hang: 0.0, tint: [['#5b6a5c', '#84937f']], bark: '#8d7a69', limbs: 5, mass: 5, ms: 0.6, mid: 0.5 },
  round: { spray: 'gloss', n: 9, per: 2, size: 0.5, low: 0.3, fork: 0.26, dome: 0.5, wave: 1.0, hang: 0.1, tint: [['#4c5a3c', '#6f7d52'], ['#536044', '#78855c']], bark: '#7d7062', limbs: 3, mass: 6, ms: 0.6 },
};
const grow = (k, r, h, o) => { const K = KIND[k], i = o.i || 0, m = o.far ? 0.16 : 1; return boughAt({ at: o.at || [0, 0, 0], h, r, low: h * K.low, fork: Math.min(2.6, h * K.fork), trunk: o.trunk ?? 0.06 + r * 0.03, limbs: K.limbs + i % 2, n: Math.round(Math.max(16, r * r * K.n * m)), per: o.far ? 0 : K.per, size: K.size, spray: K.spray, dome: K.dome, mid: K.mid, wave: K.wave, hang: K.hang, far: o.far, dim: o.far ? 0.8 : 1, mass: Math.round(r * r * (o.far ? 3 : K.mass)), massSize: o.far ? 1.0 : K.ms, seed: 5 + i * 7, turn: i * 1.7, tint: K.tint[i % K.tint.length][0], tint2: K.tint[i % K.tint.length][1], bark: K.bark, lean: [o.lean?.[0] || 0, -(o.lean?.[1] || 0)] }); };
const y0 = (E, N) => ground(E, N) + (street(E, N).s > 0 ? KERB : 0) - 0.05;

export function buildTrees(scene, light) {
  const wood = lit(twin(plantMaterial())), leaf = lit(twin(sprayMaterial())), W = [], L = [], spots = [], stems = [];
  NEAR.forEach(([x, z, r, h, le, ln, t, k], i) => { const [E, N] = at(x, z), o = grow(k, r, h, { at: [E, y0(E, N), -N], i, trunk: t, lean: [le, ln] }); W.push(o.wood); L.push(o.leaves); spots.push([E, N]); stems.push([E, N, t + 0.06]); });
  const v = Object.values(VIEWS).map(q => [q.pose[0], -q.pose[2]]), far = { tea: [], round: [] };
  CROWNS.forEach(([E, N, r, k], i) => { if (r < 1.6 || spots.some(p => Math.hypot(p[0] - E, p[1] - N) < r * 0.75 + 1.4)) return; const s = street(E, N).s, row = s > -2.6 && s < 7.5 && r > 2.6, d = Math.min(...v.map(p => Math.hypot(p[0] - E, p[1] - N))); let e = E, n = N; if (row && s < 1.9) { const g = 0.4, a = street(E + g, N).s - street(E - g, N).s, b = street(E, N + g).s - street(E, N - g).s, l = Math.hypot(a, b) || 1; e += a / l * (2.2 - s); n += b / l * (2.2 - s); }   // (a crown over the roadway has its trunk behind the walk)
    if (row && d < 30) { const o = grow('tea', Math.min(r, 6), 5.4 + r * 0.5, { at: [e, y0(e, n), -n], i, lean: [(E - e) * 0.8, (N - n) * 0.8] }); W.push(o.wood); L.push(o.leaves); stems.push([e, n, 0.3]); } else { far[row ? 'tea' : 'round'].push([e, n, r, i]); if (row) stems.push([e, n, 0.28]); } });
  const add = (g, m, name, wrap) => { if (!g.length) return; const o = new THREE.Mesh(shine(mergePlants(g), light, wrap), m); o.name = name; scene.add(o); }; add(W, wood, 'the trees by him', 0.2); add(L, leaf, 'their leaves', 0.75);
  /* those further off: some shapes for all, each lit as its middle is */
  const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
  for (const k in far) for (let s = 0; s < 3; s++) { const A = far[k].filter((_, i) => i % 3 === s); if (!A.length) continue; const u = grow(k, 5, 8, { i: s + 1, far: true }); for (const [g, m, name] of [[u.wood, plantMaterial(), 'wood'], [u.leaves, sprayMaterial(), 'leaves']]) { const o = new THREE.InstancedMesh(g, m, A.length); A.forEach(([E, N, r, i], j) => { o.setMatrixAt(j, m4.compose(new THREE.Vector3(E, y0(E, N), -N), q.setFromAxisAngle(up, i * 2.4), new THREE.Vector3(r / 5, (4.4 + r * 0.7) / 8, r / 5))); const v = 0.85 + 0.06 * (i % 5); o.setColorAt(j, c.setRGB(v, v, v)); }); o.name = 'trees further off, ' + name; o.frustumCulled = false; scene.add(o); } }
  return { stems, near: W.length, far: far.tea.length + far.round.length };
}
