/* The palms (tall, bare, a small crown of fans at the top with the dead ones hanging under it), the round tree on the lawn, the feathered palm behind the hall's corner lit yellow, the dark trees round the lots — by where his pictures see them. */
import * as THREE from 'three';
import { boughAt, sprayMaterial } from '../../engine/boughs.js';
import { palmHead, plantMaterial, mergePlants } from '../../engine/plants.js';
import { crown } from '../../engine/palm.js';
import { lit, shine, twin } from '../../engine/nightlight.js';
import { limb } from '../emerald-park/trees.js';
import { PALM, PALMS, FICUS, HEDGE, ground, floorAt } from './plan.js';

export function buildTrees({ S, scene, light, share }) {
  const wood = lit(twin(plantMaterial()), share), leaf = lit(twin(sprayMaterial()), share), W = [], L = [], F = [];
  /** a crown as they are when no one cuts them: three heads of fans one in the other, the dead ones hanging round the trunk under it; dark */
  const head = (x, y, z, seed, s) => { for (const [k, dy, a, b, dim] of [[0, 0.12, 0.70, 0.74, 0.62], [31, -0.30, 0.74, 0.92, 0.50], [57, 0.0, 0.60, 0.62, 0.70]]) { const g = palmHead(seed + k, 0), c = g.attributes.color; for (let i = 0; i < c.count; i++) c.setXYZ(i, c.getX(i) * dim * 0.62, c.getY(i) * dim * 0.54, c.getZ(i) * dim * 0.56); g.scale(a * s, b * s, a * s); g.rotateY(seed + k); g.rotateZ(0.10 * Math.sin(seed + k)); g.translate(x, y + dy * s, z); F.push(g); } };
  /* a trunk in a slow curve, grey, slender, broader at its very foot; h: the middle of its crown */
  const palm = (E, N, h, le, ln, r, seed, s = 1, bend = 1.8) => { const y = floorAt(E, N) - 0.1, m = 12, P = [], top = h - 0.5; for (let i = 0; i <= m; i++) { const t = i === 1 ? 0.035 : i / m, b = Math.pow(t, bend); P.push([E + le * b, y + (top - y) * t, -(N + ln * b), r * (1.10 - 0.22 * t) + (i === 0 ? r * 1.15 : 0)]); } limb(S.trunk, P, 11, { col: [0.40, 0.40, 0.41], seed, step: 0.9 }); head(E + le, h, -(N + ln), seed, s); };
  palm(...PALM.p, PALM.crown, ...PALM.lean, PALM.r, 3, 1.0, 3); PALMS.forEach(([E, N, h, le, ln], i) => palm(E, N, h, le, ln, 0.165, 11 + i * 3, 0.96 + 0.08 * Math.sin(i * 7)));
  /* the round tree at the lawn's end: small shining leaves, close, on a short trunk that parts in three */
  { const [E, N] = FICUS.p, y = floorAt(E, N) - 0.05, o = boughAt({ at: [E, y, -N], h: FICUS.h, r: FICUS.r, low: 1.75, fork: 1.5, trunk: 0.16, limbs: 6, n: 230, per: 5, size: 0.40, spray: 'gloss', dome: 0.22, bare: 99, mass: 130, massSize: 0.56, hang: 0.1, seed: 21, tint: '#3a4026', tint2: '#565a37', bark: '#6d6152', dim: 0.9 }); W.push(o.wood); L.push(o.leaves); const f = boughAt({ at: [E, y, -N], h: FICUS.h - 0.2, r: FICUS.r * 0.94, low: 1.9, fork: 1.5, trunk: 0.03, limbs: 5, n: 80, per: 0, spray: 'gloss', dome: 0.2, bare: 99, far: true, mass: 120, massSize: 0.9, hang: 0.2, seed: 22, tint: '#232a17', tint2: '#343a22', dim: 0.7 }); L.push(f.leaves); }
  /* dark trees: gums with tall loose heads, round ones; [E, N, r, h, spray, how low its leaves come] */
  const far = (E, N, r, h, sp = 'needle', low = 0.3, a = '#30382a', b = '#444c36', k = 1) => { const o = boughAt({ at: [E, ground(E, N) - 0.1, -N], h, r, low: h * low, fork: h * 0.22, trunk: 0.10 + r * 0.03, limbs: 7, n: Math.round(r * r * 3.0 * k), per: 0, spray: sp, dome: 0.32, far: true, bare: 6, mass: Math.round(r * r * 8 * k), massSize: Math.max(0.9, r * 0.24), hang: 0.1, seed: 300 + Math.abs(Math.round(E * 3 + N)), tint: a, tint2: b, bark: '#7a6a5a', dim: 0.8 }); W.push(o.wood); L.push(o.leaves); };
  /* the great gum over the lots, its pale limbs */
  { const [E, N] = [176, -72], o = boughAt({ at: [E, ground(E, N) - 0.1, -N], h: 24.6, r: 8.8, low: 8.6, fork: 5.2, trunk: 0.55, limbs: 8, n: 150, per: 0, spray: 'gum', dome: 0.2, far: true, bare: 3, mass: 360, massSize: 1.9, hang: 0.25, seed: 71, tint: '#2c3326', tint2: '#414a35', bark: '#a09482', dim: 0.85 }); W.push(o.wood); L.push(o.leaves); }
  for (const q of [[168, -29, 6, 11], [184, -30, 6.4, 12], [198, -36, 6, 10.5], [212, -44, 6.4, 12], [232, -60, 7, 13], [146, -85, 6.4, 12.4], [134, -92, 6.2, 13.6], [122, -98, 6, 13.2], [206, -110, 7.6, 15], [236, -120, 7, 13], [118, 6, 5, 9], [142, 10, 6, 11], [262, -36, 7, 12], [262, -96, 8, 15], [160, -56, 5, 8.6], [92, -21, 4.6, 7.4], [104, -26, 5, 8.4]]) far(...q);
  /* the tall row along the boulevard at the south, behind the pool and the library */
  for (let i = 0; i < 25; i++) { const E = 14 + i * 6.6; far(E, -131 - 0.30 * (E - 18) - 6 * Math.sin(i * 2.1), 6.4 + 1.4 * Math.sin(i * 1.7), 20.4 + 2.8 * Math.sin(i * 2.9 + 1), 'gum', 0.22, '#2c3327', '#3f4735', 0.62); }
  for (const q of [[66, -118, 5, 9], [84, -128, 5, 10], [-6, -86, 5, 9], [-2, -104, 6, 12], [8, -118, 6, 13], [44, 22, 5.2, 8.5], [58, 14, 4, 7], [-22.8, 14, 2.0, 5], [-22.8, -6, 2.0, 4.6], [-22.8, -36, 2.2, 5.2], [-22.8, 44, 2.2, 5], [-23, -52, 2.2, 5], [-40, 22, 4.6, 8], [-42, -14, 4.4, 7.6], [-38, 46, 4, 7], [-44, -46, 5, 9], [-60, 6, 5.4, 9]]) far(...q, 'needle', 0.32);
  /* the hedge by the door, clipped square */
  { const n = 9; for (let i = 0; i < n; i++) for (let j = 0; j < 2; j++) { const N = HEDGE.s + (HEDGE.n - HEDGE.s) * (i + 0.5) / n, E = (HEDGE.e + HEDGE.w) / 2, o = boughAt({ at: [E, ground(E, N) - 0.05 + j * 0.85, -N], h: 1.08, r: 0.66, low: 0.02, fork: 0.1, trunk: 0.02, limbs: 3, n: 26, per: 3, size: 0.24, spray: 'gloss', dome: 0.0, bare: 99, mass: 26, massSize: 0.36, hang: 0.2, seed: 700 + i * 3 + j, tint: '#3b4722', tint2: '#58662f', dim: 0.9 }); L.push(o.leaves); } }
  const add = (g, m, name, wrap) => { const o = new THREE.Mesh(shine(g, light, wrap), m); o.name = name; scene.add(o); return (g.index ? g.index.count : g.attributes.position.count) / 3; };
  let t = add(mergePlants(W), wood, 'limbs', 0.2) + add(mergePlants(L), leaf, 'leaves', 0.7) + add(mergePlants(F), wood, 'fans', 0.8);
  /* the feathered palm close by the hall's corner, low, its right side in the yellow light */
  { const m = lit(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, side: THREE.DoubleSide }), share); for (const [e, n, y, q, a] of [[18.2, 0.35, 1.75, 0.50, 0], [18.6, 0.1, 1.35, 0.42, 1.1]]) { const g = crown(); { const c = g.attributes.color; for (let i = 0; i < c.count; i++) c.setXYZ(i, c.getX(i) * 0.42, c.getY(i) * 0.36, c.getZ(i) * 0.36); } g.scale(q, q * 1.15, q); g.rotateY(a); g.translate(e, floorAt(e, n) + y, -n); t += add(g, m, 'feathers', 0.7); } }
  return { tris: t, trees: PALMS.length + 1 };
}
