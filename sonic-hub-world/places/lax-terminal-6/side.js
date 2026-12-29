/* The far side of the road and what shuts it in ahead: feather palms along the kerb, a pale wall, the parking structures and the one with the lit stair tower, a blue pylon, the signals by Terminal 7; and the queue beyond the four near cars, with the bus. */
import * as THREE from 'three';
import { bodyParts } from '../../engine/world/cars.js';
import { crown } from '../../engine/palm.js';
import { rng } from '../../engine/tex.js';
import { along, across, level } from './road.js';
import { P, PALMS, WALLS, BLOCKS, TOWER, GUIDE, SIGNALS, QUEUE, BEHIND, BUS, KERB } from './plan.js';

/** the palms: trunks in the soup, the heads one mesh of their own → its geometry (not lit yet) */
export function buildPalms(S) {
  const C = crown(), p = C.attributes.position, n = C.attributes.normal, c = C.attributes.color, A = [], N = [], K = [], G = rng(31);
  for (const [s, t, h] of PALMS) { const lean = (G() - 0.5) * 0.5, q = P(s + lean, t + (G() - 0.5) * 0.3, h), a = G() * 6.283, k = 0.80 + 0.14 * G(), cs = Math.cos(a), sn = Math.sin(a), f = P(s, t, KERB);
    S.bark.bar([f[0], KERB, f[2]], [q[0], h, q[2]], 0.20, 0.13, 9, { col: [0.26, 0.22, 0.17], cell: 0.9 }); S.bark.bar([f[0], KERB, f[2]], [f[0], KERB + 0.5, f[2]], 0.27, 0.20, 9, { col: [0.20, 0.17, 0.13], cell: 0.6 });
    for (let i = 0; i < p.count; i++) { const x = p.getX(i) * k, y = p.getY(i) * k * 0.96, z = p.getZ(i) * k; A.push(q[0] + x * cs + z * sn, q[1] + 0.1 + y, q[2] - x * sn + z * cs); N.push(n.getX(i) * cs + n.getZ(i) * sn, n.getY(i), -n.getX(i) * sn + n.getZ(i) * cs); K.push(c.getX(i) * 0.72, c.getY(i) * 0.50, c.getZ(i) * 0.62); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(A, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); return g;
}

export function buildSide(S, lamps, dots) {
  const D = [0.03, 0.03, 0.032];
  for (const [a, b, t, h] of WALLS) { along(S.concrete, a, b, t, KERB, h, 1, { col: [0.62, 0.61, 0.58], cell: 1.4, us: 4 }); level(S.concrete, a, b, t - 0.25, t, h, { col: [0.5, 0.49, 0.47], cell: 3 }); across(S.concrete, a, t - 0.25, t, KERB, h, -1, { col: [0.4, 0.39, 0.37], cell: 2 }); }
  /* a clipped hedge at the palms' feet */
  { const G = rng(7); for (let s = -50; s < 72; s += 1.1) S.leaf.ball(P(s + G() * 0.3, -13.2 + (G() - 0.5) * 0.3, 0.55), [0.72, 0.42 + 0.12 * G(), 0.42], 7, { col: [0.045, 0.060, 0.030] }); }
  /* small lamps along that wall, among the palms */
  for (let s = -48; s < 74; s += 9.5) { lamps.push({ p: P(s, -12.6, 6.4), c: [15, 13, 11.4], r: 14, size: 1.6 }); lamps.push({ p: P(s + 4.7, -14.3, 3.4), c: [4.6, 4.4, 4.0], r: 9, size: 1.5 }); }
  const G = rng(17); for (const [a, b, t0, t1, h] of BLOCKS) { const far = a > 90, col = far ? [0.26, 0.255, 0.245] : [0.33, 0.325, 0.31], o = { col, cell: 3.5, us: 5 }; along(S.concrete, a, b, t0, KERB, h, 1, o); across(S.concrete, a, t1, t0, KERB, h, -1, o); across(S.concrete, b, t1, t0, KERB, h, 1, o); level(S.concrete, a, b, t1, t0, h, { ...o, cell: 8 });
    if (far) for (let y = 2.9; y < h - 1; y += 3.1) { along(S.trim, a + 0.4, b - 0.4, t0 + 0.02, y, y + 1.5, 1, { col: [0.018, 0.018, 0.018], cell: 9 }); across(S.trim, a - 0.02, t1 + 0.4, t0 - 7.6, y, y + 1.5, -1, { col: [0.018, 0.018, 0.018], cell: 9 }); for (let s = a + 5; s < b; s += 9) if (G() < 0.8) dots.push([...P(s, t0 - 2.2, y + 1.25), 0.22, 1.0, 0.92, 0.72, 0.75]); } }
  /* the stair tower: pale panels, a lit line round its top, its name */
  { const { s, t, w, d, top } = TOWER, o = { col: [0.58, 0.58, 0.56], cell: 1.2, us: 3 }; across(S.concrete, s, t - w / 2, t + w / 2, KERB, top, -1, o); along(S.concrete, s, s + d, t + w / 2, KERB, top, 1, o); along(S.concrete, s, s + d, t - w / 2, KERB, top, -1, o); across(S.concrete, s + d, t - w / 2, t + w / 2, KERB, top, 1, o);
    S.glow.box(...P(s - 0.05, t, top), 0.06, w / 2 + 0.05, 0.12, 0, { col: [3.4, 3.5, 3.2], cell: 9 }); S.glow.box(...P(s + d / 2, t + w / 2 + 0.05, top), d / 2, 0.06, 0.12, 0, { col: [3.4, 3.5, 3.2], cell: 9 }); for (let i = 0; i < 4; i++) { lamps.push({ p: P(s - 1.0, t - w / 2 + (i + 0.5) * w / 4, top + 0.2), c: [46, 42, 38], r: 16, dir: [0, -1, 0], cone: -0.4, soft: 0.6, size: 0.8 }); lamps.push({ p: P(s + (i + 0.5) * d / 4, t + w / 2 + 1.0, top + 0.2), c: [46, 42, 38], r: 16, dir: [0, -1, 0], cone: -0.4, soft: 0.6, size: 0.8 }); }
    S.p7.quad(P(s - 0.04, t + 0.2, top - 2.45), P(s - 0.04, t + w / 2 - 0.45, top - 2.45), P(s - 0.04, t + w / 2 - 0.45, top - 0.75), P(s - 0.04, t + 0.2, top - 0.75), { cell: 9, us: w / 2 - 0.65, vs: 1.7 }); }
  /* the blue pylon: what stands on it could not be read, so pale bars stand for its lines */
  { const { s, t, w, y } = GUIDE; S.metal2.box(...P(s, t, KERB), 0.09, w / 2, y[1] - KERB, 0, { col: [0.012, 0.020, 0.060], cell: 1.5 }); for (let i = 0; i < 5; i++) { const v = y[1] - 0.75 - i * 0.62, k = [0.80, 0.62, 0.74, 0.40, 0.55][i]; S.glow.quad(P(s - 0.10, t - w / 2 + 0.16, v), P(s - 0.10, t - w / 2 + 0.16 + (w - 0.3) * k, v), P(s - 0.10, t - w / 2 + 0.16 + (w - 0.3) * k, v + 0.20), P(s - 0.10, t - w / 2 + 0.16, v + 0.20), { cell: 9, col: [0.55, 0.57, 0.62] }); } }
  /* the red mist over the queue */
  for (const [s, t, y, r, k] of [[70, -1.5, 1.6, 7, 0.20], [105, -1.5, 2.2, 11, 0.22], [150, -1.5, 3.0, 17, 0.20], [58, 3.4, 1.8, 5, 0.12]]) dots.push([...P(s, t, y), r, 1.0, 0.13, 0.08, k]);
  /* the signals, green; the street lamps and windows beyond them */
  for (const [s, t] of SIGNALS) { S.trim.box(...P(s, t, 5.0), 0.12, 0.17, 1.05, 0, { col: D }); S.trim.bar(P(s, t, 6.05), P(s, t + 0.2, 6.4), 0.04, 0.04, 5, { col: D }); dots.push([...P(s - 0.2, t, 5.2), 0.24, 0.10, 1.0, 0.72, 2.6]); } S.trim.bar(P(163, -19.5, 6.4), P(163, 4, 6.4), 0.07, 0.07, 6, { col: D, cell: 6 });
  { const R = rng(5); for (let i = 0; i < 70; i++) { const s = 175 + 340 * R() ** 1.2, t = -90 + 150 * R(), warm = R() < 0.45; dots.push([...P(s, t, 1.5 + 9 * R() * (s / 300)), 0.30, warm ? 1.0 : 0.85, warm ? 0.70 : 0.92, warm ? 0.36 : 0.90, 0.5 + 0.9 * R()]); } for (const [s, t, y] of [[104, -22, 9.2], [120, -20, 8.0], [138, -13.0, 6.6]]) dots.push([...P(s, t, y), 0.28, 1.0, 0.72, 0.34, 1.6]); }
  level(S.concrete, 232, 420, -140, 60, -0.02, { col: [0.07, 0.068, 0.064], cell: 14, us: 9 }); level(S.concrete, -200, 232, -140, -17.6, KERB - 0.03, { col: [0.09, 0.086, 0.08], cell: 12, us: 9 });
}

/** the rest of the queue, and the cars behind him */
export function buildQueue(lists, lamps, dots, mirrored) {
  const put = (s0, t0, kind, col) => { const { B, geo } = bodyParts(kind), c = new THREE.Color(col); for (const k of ['paint', 'glass', 'trim']) { const g = geo[k].index ? geo[k].toNonIndexed() : geo[k], p = g.attributes.position, n = g.attributes.normal, q = g.attributes.color, L = lists[k]; for (let i = 0; i < p.count; i++) { L.p.push(p.getZ(i) - s0, p.getY(i), -t0 - p.getX(i)); L.n.push(n.getZ(i), n.getY(i), -n.getX(i)); if (k === 'paint') L.c.push(c.r, c.g, c.b); else if (k === 'glass') L.c.push(0.012, 0.014, 0.016); else L.c.push(q.getX(i), q.getY(i), q.getZ(i)); } } return B; };
  for (const [s, t, kind, col, brake] of QUEUE) { const B = put(s, t, kind, col), k = brake ? 1 : 0.4, z = B.L / 2 + 0.03 - s; for (const sd of [1, -1]) { const x = -t - sd * (B.W / 2 - 0.27), y = B.tail; for (const [w, h, g] of [[0.17, 0.075, 3.6 * k]]) { const b = lists.lamp; const F = [[z, y - h, x + w], [z, y - h, x - w], [z, y + h, x - w], [z, y + h, x + w]]; for (const j of [0, 1, 2, 0, 2, 3]) { b.p.push(...F[j]); b.n.push(1, 0, 0); b.c.push(g, g * 0.08, g * 0.03); } } dots.push([z + 0.03, y, x, 0.24, 1.0, 0.10, 0.05, 1.5 * k]); if (s < 60) lamps.push({ p: [z + 0.05, y, x], c: [5.5 * k, 0.3 * k, 0.15 * k], r: 8, dir: [1, -0.12, 0], cone: 0.05, soft: 0.6, size: 0.6 }); if (s < 50) mirrored.push([[z, y, x], [1.7 * k, 0.12 * k, 0.05 * k]]); } if (brake) dots.push([z - 0.5, B.glass[3][1] - 0.03, -t, 0.18, 1.0, 0.10, 0.05, 0.9]); }
  for (const [s, t, kind, col] of BEHIND) { const B = put(s, t, kind, col), z = -B.L / 2 - 0.03 - s; for (const sd of [1, -1]) { const x = -t - sd * (B.W / 2 - 0.39); dots.push([z - 0.03, B.head, x, 0.36, 1.0, 0.96, 0.86, 3.0]); const b = lists.lamp, w = 0.2, h = 0.06, F = [[z, B.head - h, x - w], [z, B.head - h, x + w], [z, B.head + h, x + w], [z, B.head + h, x - w]]; for (const j of [0, 1, 2, 0, 2, 3]) { b.p.push(...F[j]); b.n.push(-1, 0, 0); b.c.push(7, 6.7, 6); } if (s > -12) lamps.push({ p: [z, B.head, x], c: [15, 14.2, 12.6], r: 26, dir: [-1, -0.045, 0], cone: 0.955, soft: 0.035, size: 1.2 }); } }
}

/** the shuttle: a white body, dark band of glass, its lamps high and low; no firm's name */
export function buildBus(S, lamps, dots, mirrored) {
  const [s, t] = BUS, L = 8.6, W = 1.22, H = 3.05, y0 = 0.45, back = s - L / 2, o = { col: [0.42, 0.42, 0.43], cell: 0.9 }, B = { col: [0.030, 0.032, 0.085], cell: 0.9 }, K = { col: [0.012, 0.013, 0.016], cell: 1.2 };
  across(S.car, back, t - W, t + W, y0, 1.15, -1, o); across(S.car, back, t - W, t + W, 1.15, H, -1, B); along(S.car, back, back + L, t - W, y0, 1.15, -1, o); along(S.car, back, back + L, t - W, 1.15, H, -1, B); along(S.car, back, back + L, t + W, y0, H, 1, B); level(S.car, back, back + L, t - W, t + W, H, o); across(S.car, back + L, t - W, t + W, y0, H, 1, B);
  across(S.car, back - 0.02, t - 0.80, t + 0.80, 1.55, 2.45, -1, K); along(S.car, back + 0.8, back + L - 0.9, t - W - 0.02, 1.55, 2.5, -1, K); across(S.trim, back - 0.03, t - W, t + W, 0.45, 0.62, -1, { col: [0.02, 0.02, 0.02] }); across(S.car, back - 0.021, t - W + 0.05, t + W - 0.05, 0.98, 1.20, -1, { col: [0.45, 0.20, 0.02], cell: 0.9 });
  for (const s1 of [back + 1.5, back + L - 1.7]) for (const k of [-1, 1]) S.trim.bar(P(s1, t + k * (W - 0.24), 0.46), P(s1, t + k * (W + 0.01), 0.46), 0.46, 0.46, 18, { col: [0.02, 0.02, 0.02], cell: 1 });
  const red = [[-0.95, 0.82, 1.0], [0.95, 0.82, 1.0], [-0.95, 1.36, 0.6], [0.95, 1.36, 0.6], [-1.0, 2.86, 0.5], [1.0, 2.86, 0.5], [0, 2.88, 0.7], [-0.22, 2.88, 0.7], [0.22, 2.88, 0.7]]; for (const [x, y, k] of red) { S.glow.quad(P(back - 0.03, t + x - 0.08, y - 0.07), P(back - 0.03, t + x + 0.08, y - 0.07), P(back - 0.03, t + x + 0.08, y + 0.07), P(back - 0.03, t + x - 0.08, y + 0.07), { cell: 9, col: [5 * k, 0.4 * k, 0.15 * k] }); dots.push([...P(back - 0.06, t + x, y), 0.20, 1.0, 0.10, 0.05, 1.4 * k]); }
  lamps.push({ p: P(back - 0.2, t, 0.9), c: [9, 0.5, 0.25], r: 9, dir: [1, -0.1, 0], cone: 0.05, soft: 0.6, size: 0.8 }); mirrored.push([P(back, t - 0.95, 2.86), [1.6, 0.1, 0.05]]); mirrored.push([P(back, t + 0.95, 2.86), [1.6, 0.1, 0.05]]);
}
