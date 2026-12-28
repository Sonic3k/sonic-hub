/* The city's three white cars at the lawn's kerb (white.js), what lies in their beds, and the cars parked in the great car park behind the fence. No badge, no number plate, no crest. */
import * as THREE from 'three';
import { rng } from '../../engine/tex.js';
import { bodyParts } from '../../engine/world/cars.js';
import { saloon, pickup, service } from './white.js';
import { PATROL, PICKUP, SERVICE, ground } from './plan.js';

const KINDS = ['sedan', 'compact', 'suv', 'minivan', 'pickup'], held = new Map(), parts = k => { if (!held.has(k)) { const { geo } = bodyParts(KINDS[k]), o = {}; for (const n of ['paint', 'glass', 'trim']) o[n] = geo[n].index ? geo[n].toNonIndexed() : geo[n]; held.set(k, o); } return held.get(k); };
export const lists = () => ({ paint: { p: [], n: [], c: [] }, glass: { p: [], n: [], c: [] }, trim: { p: [], n: [], c: [] } });
export function setCar(list, [E, N, h, kind, col], [sx, sy, sz] = [1, 1, 1]) {
  const a = -h * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), y = ground(E, N) - 0.02, o = new THREE.Color(col), P = parts(kind);
  for (const k of ['paint', 'glass', 'trim']) { const g = P[k], p = g.attributes.position, n = g.attributes.normal, q = g.attributes.color, L = list[k]; for (let i = 0; i < p.count; i++) { const X = p.getX(i) * sx, Z = p.getZ(i) * sz, nx = n.getX(i), nz = n.getZ(i); L.p.push(E + X * c + Z * s, y + p.getY(i) * sy, -N - X * s + Z * c); L.n.push(nx * c + nz * s, n.getY(i), -nx * s + nz * c); if (k === 'paint') L.c.push(o.r, o.g, o.b); else if (k === 'glass') L.c.push(0.02, 0.022, 0.024); else L.c.push(q.getX(i), q.getY(i), q.getZ(i)); } }
}
/** one of the three near cars (white.js), set down */
function setNear(list, B, [E, N, h]) {
  const a = -h * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), y = ground(E, N) - 0.01; for (const k of ['paint', 'glass', 'trim', 'lamp']) { const P = B[k], L = list[k === 'lamp' ? 'trim' : k]; for (let i = 0; i < P.p.length; i += 3) { const X = P.p[i], Z = P.p[i + 2], nx = P.n[i], nz = P.n[i + 2]; L.p.push(E + X * c + Z * s, y + P.p[i + 1], -N - X * s + Z * c); L.n.push(nx * c + nz * s, P.n[i + 1], -nx * s + nz * c); L.c.push(P.c[i], P.c[i + 1], P.c[i + 2]); } }
}
export function buildCars(S) {
  const C = lists(), near = lists(), G = rng(12); setNear(near, saloon(), PATROL); setNear(near, pickup(), PICKUP); setNear(near, service(), SERVICE);
  /** a point of a car (its right, up, its back) → the place's axes */
  const of = ([E, N, h]) => { const a = -h * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), y = ground(E, N); return (x, v, z) => [E + x * c + z * s, y + v, -N - x * s + z * c]; };
  /* what lies in the pick-up's bed: a long roll of white plastic that looks over its gate, a white box behind the cab */
  { const f = of(PICKUP), W = [0.66, 0.65, 0.62]; S.paint.bar(f(-0.28, 1.56, 1.02), f(-0.05, 1.63, 2.62), 0.115, 0.115, 14, { col: W, cell: 0.4 }); S.paint.bar(f(-0.05, 1.63, 2.62), f(-0.046, 1.631, 2.64), 0.115, 0.02, 14, { col: [0.12, 0.12, 0.12], cell: 9 }); const q = (x0, x1, y0, y1, z0, z1) => { const p = (a, b, c) => f(a, b, c), o = { col: W, cell: 0.6 }; S.paint.quad(p(x0, y0, z1), p(x1, y0, z1), p(x1, y1, z1), p(x0, y1, z1), o); S.paint.quad(p(x0, y0, z0), p(x0, y0, z1), p(x0, y1, z1), p(x0, y1, z0), o); S.paint.quad(p(x0, y1, z1), p(x1, y1, z1), p(x1, y1, z0), p(x0, y1, z0), o); }; q(-0.76, -0.40, 1.44, 1.56, 0.66, 1.72); }
  /* in the truck's: a sheet of brown board stood on edge, a cone behind the cab */
  { const f = of(SERVICE), Bc = [0.30, 0.23, 0.155]; for (const [a, b, c, d] of [[[0.30, 0.95, 1.15], [0.30, 0.95, 2.78], [0.12, 1.98, 2.92], [0.12, 1.92, 1.42]]]) { S.wood.quad(f(...b), f(...a), f(...d), f(...c), { col: Bc, cell: 0.5 }); S.wood.quad(f(...a), f(...b), f(...c), f(...d), { col: Bc, cell: 0.5 }); } S.paint.bar(f(0.42, 1.60, 0.52), f(0.42, 2.08, 0.52), 0.13, 0.025, 12, { col: [0.80, 0.20, 0.05], cell: 0.3 }); S.paint.bar(f(0.42, 1.80, 0.52), f(0.42, 1.89, 0.52), 0.082, 0.064, 12, { col: [0.75, 0.75, 0.72], cell: 9 }); }
  /* parked behind the fence: rows along the great car park (which, and where, guessed; that there were many he shows: IMG_7199) */
  const COL = ['#d8d8d4', '#8d9094', '#1c1d20', '#5e6268', '#b9bab8', '#2c3b57', '#6d1f20', '#c9c4b4', '#3a3d3e', '#e6e6e2']; for (const [a, b, h, m] of [[[47, -34], [74, -26], 74, 9], [[52, -45.5], [84, -36], 254, 10], [[60, -58], [92, -49], 74, 8], [[70, -72], [98, -65], 254, 7], [[104, -24], [150, -10], 74, 6]]) for (let i = 0; i < m; i++) { if (G() < 0.18) continue; const t = i / (m - 1); setCar(C, [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, h + 90 + (G() < 0.3 ? 180 : 0) - 90, [0, 0, 1, 2, 2, 3, 4][G() * 7 | 0], COL[G() * COL.length | 0]]); }
  return { far: C, near };
}
