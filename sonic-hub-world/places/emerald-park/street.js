/* What stands along the street: the storage's wall, its office and its lit sign, shrubs, poles and wires, the lamps, the two signs, the hydrant, the parked cars — by where his four pictures see them (EVIDENCE.md). */
import * as THREE from 'three';
import { rng } from '../../engine/tex.js';
import { lin } from '../../engine/coast.js';
import { bodyParts } from '../../engine/world/cars.js';
import { WALL, OFFICE, SIGN, NOPARK, POLES, LAMP, CARS, ROAD, ground, floorAt } from './plan.js';

const W3 = v => [v, v, v], mul = (c, k) => c.map(v => v * k);
/** the storage's sign as it was lit, drawn: its name in plain letters; the telephone number under it is left out */
export function drawSign(g, w, h) {
  g.fillStyle = '#f1ecc8'; g.fillRect(0, 0, w, h); const r = g.createRadialGradient(w / 2, h * 0.45, w * 0.1, w / 2, h / 2, w * 0.75); r.addColorStop(0, 'rgba(255,253,228,0.9)'); r.addColorStop(1, 'rgba(205,196,150,0.55)'); g.fillStyle = r; g.fillRect(0, 0, w, h);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#7e2a26'; g.font = `700 ${h * 0.225 | 0}px Arial, Helvetica, sans-serif`; g.save(); g.translate(w / 2, h * 0.20); g.scale(0.92, 1.12); g.fillText('STORMOR', 0, 0); g.restore();
  g.fillStyle = '#27407c'; g.font = `700 ${h * 0.15 | 0}px Arial, Helvetica, sans-serif`; g.save(); g.translate(w / 2, h * 0.52); g.scale(0.92, 1.1); g.fillText('SELF STORAGE', 0, 0); g.restore();
  g.fillStyle = '#75292a'; g.fillRect(w * 0.05, h * 0.72, w * 0.9, h * 0.2);
}
export function drawNoParking(g, w, h) {
  g.fillStyle = '#efeae0'; g.fillRect(0, 0, w, h); g.strokeStyle = '#b3323a'; g.lineWidth = w * 0.03; g.strokeRect(w * 0.05, h * 0.035, w * 0.9, h * 0.93); g.fillStyle = '#b3323a'; g.fillRect(w * 0.09, h * 0.07, w * 0.42, h * 0.24); g.fillStyle = '#efeae0'; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = `700 ${h * 0.19 | 0}px Arial, Helvetica, sans-serif`; g.fillText('NO', w * 0.30, h * 0.195); g.fillStyle = '#b3323a'; g.font = `700 ${h * 0.125 | 0}px Arial, Helvetica, sans-serif`; g.save(); g.translate(w / 2, h * 0.43); g.scale(0.94, 1); g.fillText('PARKING', 0, 0); g.restore(); g.font = `700 ${h * 0.09 | 0}px Arial, Helvetica, sans-serif`; g.fillText('8AM-11AM', w / 2, h * 0.60); g.font = `700 ${h * 0.075 | 0}px Arial, Helvetica, sans-serif`; g.fillText('THURSDAY', w / 2, h * 0.74);
}

export function buildStreet({ S, scene, lamps, dots }) {
  const G = rng(41), up = floorAt, B = [0.80, 0.77, 0.66], BAND = [0.74, 0.715, 0.61], dark = [0.05, 0.05, 0.05];
  /* ── the storage: blocks laid in courses under a plain band; one gap in it, a wall further back; then the office ── */
  const wn = WALL.n, foot = E => ground(E, wn) - 0.1, seg = (a, b, n) => { for (let E = a; E < b - 0.01; E += 4) { const e = Math.min(b, E + 4); const T = WALL.top, L = T - WALL.band, z = -n; S.block.quad([e, foot(e), z], [E, foot(E), z], [E, L, z], [e, L, z], { us: 1.6, vs: 0.8, u0: -e, cell: 0.8, col: B.map(v => v * dim((E + e) / 2)) }); S.plaster.quad([e, L, z - 0.07], [E, L, z - 0.07], [E, T, z - 0.07], [e, T, z - 0.07], { col: BAND.map(v => v * dim((E + e) / 2)), us: 2, cell: 0.8 }); S.plaster.quad([e, L, z], [e, L, z - 0.07], [E, L, z - 0.07], [E, L, z], { col: mul(BAND, 0.25), n: [0, -1, 0], cell: 9 }); S.plaster.quad([e, T, z - 0.07], [E, T, z - 0.07], [E, T, z + 6], [e, T, z + 6], { col: mul(BAND, 0.6), cell: 3, n: [0, 1, 0] }); } };
  /* the great trees keep the lamps behind him off the wall, the more the nearer his own side (IMG_1311) */
  function dim(E) { return E > 2 ? 0.13 : E > -14 ? 0.13 + 0.33 * (2 - E) / 16 : 0.46 + 0.2 * Math.min(1, (-14 - E) / 20); }
  const [ga, gb, gd] = WALL.gap; seg(WALL.office, ga, wn); seg(gb, WALL.e, wn); seg(ga, gb, wn - gd); for (const [E, s] of [[ga, 1], [gb, -1]]) S.block.quad(...(s < 0 ? [[E, foot(E), -wn], [E, foot(E), -wn + gd], [E, WALL.top, -wn + gd], [E, WALL.top, -wn]] : [[E, foot(E), -wn + gd], [E, foot(E), -wn], [E, WALL.top, -wn], [E, WALL.top, -wn + gd]]), { col: mul(B, 0.10), us: 1.6, vs: 0.8, cell: 0.7 });
  S.block.quad([WALL.e, foot(WALL.e), 60], [WALL.e, foot(WALL.e), -wn], [WALL.e, WALL.top, -wn], [WALL.e, WALL.top, 60], { col: B, us: 1.6, vs: 0.8, cell: 2.5 });
  { const O = OFFICE, c = (O.w + O.e) / 2, w = (O.e - O.w) / 2, zc = -(O.n + O.s) / 2, d = (O.n - O.s) / 2, y = foot(c), PL = [0.80, 0.75, 0.64]; S.plaster.box(c, y, zc + 0.55, w - 0.05, d - 0.55, O.over - y, 0, { col: mul(PL, 0.18), us: 2, vs: 2, cell: 0.8 }); S.plaster.box(c, O.over, zc, w, d, O.top - O.over, 0, { col: mul(PL, 0.27), us: 2, vs: 2, cell: 0.8 }); S.plaster.quad([O.w, O.over, -O.n], [O.e, O.over, -O.n], [O.e, O.over, -O.n + 1.2], [O.w, O.over, -O.n + 1.2], { col: mul(PL, 0.4), n: [0, -1, 0] });
    S.wood.box(c, O.top, zc, w + 0.12, d + 0.12, 0.16, 0, { col: [0.28, 0.12, 0.08], cell: 2 });
    /* three round-topped awnings of dark cloth over its windows, a sill's bracket under each */
    for (const [a, b] of [[-49.95, -47.5], [-52.65, -50.7], [-57.35, -54.9]]) { const n = 8, y0 = 5.12, z0 = -O.n, P = t => { const q = t * Math.PI / 2; return [y0 + 0.52 * Math.cos(q), z0 - 0.62 * Math.sin(q)]; }, col = [0.10, 0.065, 0.045]; for (let i = 0; i < n; i++) { const [p, q] = [P(i / n), P((i + 1) / n)]; S.cloth.quad([b, q[0], q[1]], [a, q[0], q[1]], [a, p[0], p[1]], [b, p[0], p[1]], { col, cell: 0.7 }); for (const [E, s] of [[a, -1], [b, 1]]) { const T = s < 0 ? [[E, y0, z0], [E, q[0], q[1]], [E, p[0], p[1]]] : [[E, y0, z0], [E, p[0], p[1]], [E, q[0], q[1]]]; S.cloth.poly(T, [[0, 1, 2]], [s, 0, 0], () => [0, 0], col); } } S.glass.quad([b - 0.2, 4.35, z0 - 0.02], [a + 0.2, 4.35, z0 - 0.02], [a + 0.2, 5.15, z0 - 0.02], [b - 0.2, 5.15, z0 - 0.02], { col: [0.3, 0.32, 0.36], cell: 9 }); S.metal.box((a + b) / 2 - 0.35, 4.1, z0 - 0.08, 0.05, 0.05, 1.0, 0, { col: [0.2, 0.17, 0.14] }); }
    dots.push([-51.9, 5.1, z0(O) - 0.3, 0.05, 1, 0.92, 0.72, 0.9]); lamps.push({ p: [-51.9, 4.95, z0(O) - 0.35], c: [2.4, 2.1, 1.5], r: 6 }); }
  /* its sign on a tall post, both faces lit from within; a thinner white post under its near corner, a little out of true */
  { const e = SIGN.e, [n0, n1] = SIGN.n, [y0, y1] = SIGN.y, y = ground(e, SIGN.post) + 0.1; S.metal.bar([e - 0.05, y, -SIGN.n[1] - 0.95], [e - 0.05, y0 + 0.1, -SIGN.n[1] - 0.95], 0.11, 0.11, 10, { col: [0.24, 0.22, 0.20] }); S.paint.bar([e + 0.05, y, -SIGN.post], [e + 0.02, y0 - 0.55, -SIGN.post + 0.34], 0.045, 0.045, 8, { col: [0.86, 0.84, 0.78] });
    S.metal.box(e - 0.12, y0 - 0.06, -(n0 + n1) / 2, 0.16, (n0 - n1) / 2 + 0.05, y1 - y0 + 0.12, 0, { col: [0.30, 0.31, 0.31] }); S.sign.quad([e + 0.05, y0, -n1], [e + 0.05, y0, -n0], [e + 0.05, y1, -n0], [e + 0.05, y1, -n1], { cell: 9, us: n0 - n1, vs: y1 - y0 }); lamps.push({ p: [e + 0.9, (y0 + y1) / 2, -(n0 + n1) / 2], c: [1.5, 1.42, 1.05], r: 9 }, { p: [e - 1.1, (y0 + y1) / 2, -(n0 + n1) / 2], c: [1.5, 1.42, 1.05], r: 9 }); }
  /* shrubs clipped low before the wall (IMG_1311, from left to right) and the red pipes of the fire service */
  const HEDGE = [[7.4, 3.9, 0.55], [3.85, 3.0, 0.85], [2.9, 2.3, 0.62], [-2.75, -3.5, 0.95], [-4.0, -4.7, 0.6], [-5.3, -6.3, 0.72], [-7.6, -8.7, 0.62], [-9.0, -9.9, 0.85], [-17.4, -19.0, 0.7], [-22.0, -23.4, 0.85], [-24.7, -28.8, 0.75], [-29.4, -31.7, 0.7], [-30.6, -37.6, 1.15], [-38.4, -41.6, 1.0], [10.4, 8.4, 0.7], [15.6, 12.2, 0.6], [20.4, 17.5, 0.8]];
  const bushes = HEDGE.map(([a, b, h]) => ({ e: (a + b) / 2, w: (a - b) / 2, h, n: -19.55 - 0.1 * G() }));
  for (const [e, h] of [[-20.0, 0.95], [-20.7, 0.8], [-21.3, 0.9]]) { const y = ground(e, -19.2) + 0.12; S.paint.bar([e, y, 19.2], [e, y + h, 19.2], 0.06, 0.06, 8, { col: [0.36, 0.06, 0.04] }); S.paint.bar([e - 0.18, y + h * 0.72, 19.2], [e + 0.18, y + h * 0.72, 19.2], 0.075, 0.075, 8, { col: [0.36, 0.06, 0.04] }); }
  /* the no-parking signs on square posts of galvanised steel */
  for (const [E, N] of NOPARK) { const y = up(E, N); S.metal.box(E - 0.04, y - 0.1, -N, 0.03, 0.022, 2.7, 0, { col: [0.62, 0.60, 0.56], cell: 0.4 }); if (N > 0) { S.board.quad([E, y + 1.96, -N + 0.1525], [E, y + 1.96, -N - 0.1525], [E, y + 2.42, -N - 0.1525], [E, y + 2.42, -N + 0.1525], { cell: 9, us: 0.305, vs: 0.46 }); S.metal.quad([E - 0.006, y + 1.96, -N - 0.1525], [E - 0.006, y + 1.96, -N + 0.1525], [E - 0.006, y + 2.42, -N + 0.1525], [E - 0.006, y + 2.42, -N - 0.1525], { col: [0.5, 0.5, 0.5], cell: 9 }); } else S.paint.box(E, y + 1.9, -N, 0.01, 0.15, 0.46, 0, { col: [0.7, 0.25, 0.22] }); }
  /* the yellow hydrant beyond the office's drive */
  { const [E, N] = [-68.6, -14.3], y = up(E, N), Y = [0.80, 0.60, 0.08]; S.paint.bar([E, y, -N], [E, y + 0.55, -N], 0.11, 0.10, 10, { col: Y }); S.paint.ball([E, y + 0.6, -N], [0.13, 0.12, 0.13], 10, { col: Y }); S.paint.bar([E - 0.22, y + 0.42, -N], [E + 0.22, y + 0.42, -N], 0.06, 0.06, 8, { col: Y }); }

  /* ── the poles, their arms, the wires between them, the lamp over the street ── */
  const wood = lin('#5b4636'), steel = [0.42, 0.42, 0.40], tops = [];
  POLES.forEach(([E, N, h], i) => { const y = up(E, N); S.wood.bar([E, y - 0.2, -N], [E, y + h, -N], 0.17, 0.115, 11, { col: wood, cell: 0.7, vs: 2 }); if (i !== 4) for (const [d, w] of [[0.35, 1.25], [1.5, 1.05]]) S.wood.box(E + 0.14, y + h - d, -N, 0.055, w, 0.11, 0, { col: wood }); tops.push([E, y + h, -N]); });
  { const [E, N] = POLES[0], y = up(E, N); for (const d of [2.0, 1.64, 1.29]) S.glow.bar([E, y + d - 0.15 - 0.045, -N], [E, y + d - 0.15 + 0.045, -N], 0.178, 0.178, 11, { col: [0.62, 0.42, 0.03] }); S.paint.box(E - 1.0, y - 0.05, -N - 0.45, 0.07, 0.07, 2.1, 0, { col: [0.55, 0.62, 0.58] });      // (reflecting bands on the pole; a pale post behind it)
    const L = LAMP.p, a = [E, y + 9.4, -N], m = [E - 0.8, y + 10.5, -N + 1.2], b = [L[0] + 0.1, L[1] + 0.16, L[2]]; S.metal.bar(a, m, 0.04, 0.036, 7, { col: steel }); S.metal.bar(m, b, 0.036, 0.032, 7, { col: steel }); S.metal.box(L[0], L[1] + 0.06, L[2], 0.34, 0.14, 0.13, 0, { col: [0.35, 0.35, 0.34] }); }
  const wire = (a, b, sag) => { let p = a; for (let i = 1; i <= 12; i++) { const t = i / 12, q = a.map((v, k) => v + (b[k] - v) * t); q[1] -= sag * 4 * t * (1 - t); S.wood.bar(p, q, 0.011, 0.011, 3, { col: [0.006, 0.006, 0.007], cell: 99 }); p = q; } };
  for (const [i, j] of [[1, 0], [0, 2]]) { const a = tops[i], b = tops[j]; for (const [d, z] of [[0.25, -1.1], [0.25, -0.4], [0.25, 0.4], [0.25, 1.1], [1.4, -0.9], [1.4, 0.9], [3.6, 0.12], [4.1, 0.1]]) wire([a[0], a[1] - d + 0.12, a[2] + z], [b[0], b[1] - d + 0.12, b[2] + z], 0.95 + 0.1 * z); } for (const z of [-1, 0, 1]) wire([tops[1][0], tops[1][1] - 0.15, tops[1][2] + z], [-190, 12, -3.2 + z], 1.4);
  for (const d of [1.2, 2.2]) wire([tops[4][0], tops[4][1] - d, tops[4][2]], [tops[1][0], tops[1][1] - 3 - d, tops[1][2]], 0.5); wire([tops[4][0], tops[4][1] - 1.2, tops[4][2]], [tops[4][0] + 1.2, up(-85.2, 14.4), tops[4][2] + 5.5], 0); wire([tops[4][0], tops[4][1] - 2.6, tops[4][2]], [tops[4][0] + 1.0, up(-85.4, 16.2), tops[4][2] + 3.7], 0);
  /* the light of each lamp: over him, by the medical building behind him, on the pole at Ladeene, in the park's car park, down the street */
  const street = (p, k, r = 46) => lamps.push({ p, c: [k, k * 0.84, k * 0.57], r, dir: [0, -1, 0], cone: -0.03, soft: 0.10, bat: 1.5, top: 3, down: 0.8, size: 2.2 }); street([LAMP.p[0], LAMP.p[1] - 0.1, LAMP.p[2]], 470, 120); dots.push([...LAMP.p, 0.16, 1, 0.90, 0.68, 9]);
  { const p = [46.2, 9.8, 12.6]; S.metal.bar([46.2, up(46.2, -13.95), 13.95], [46.2, 10, 13.95], 0.09, 0.06, 8, { col: steel }); S.metal.bar([46.2, 10, 13.95], [46.2, 10.1, 12.4], 0.035, 0.035, 6, { col: steel }); street(p, 8200, 160); dots.push([...p, 0.16, 1, 0.90, 0.68, 9]); S.metal.bar([94, up(94, -13.95), 13.95], [94, 13, 13.95], 0.09, 0.06, 8, { col: steel }); street([94, 12.8, 12.6], 1800, 50); street([53.6, 9.2, -1.2], 2600, 160); dots.push([53.6, 9.2, -1.2, 0.16, 1, 0.90, 0.68, 9]); S.metal.bar([55.4, 8.9, -3.5], [53.6, 9.3, -1.2], 0.035, 0.03, 6, { col: steel }); dots.push([94, 12.8, 12.6, 0.16, 1, 0.90, 0.68, 7]); }
  { const p = [-85.2, 8.2, -19.6]; S.metal.bar([-86.4, 8.0, -19.9], [-85.2, 8.3, -19.6], 0.035, 0.03, 6, { col: steel }); street(p, 130, 40); dots.push([...p, 0.14, 0.9, 0.95, 1.0, 5]); }
  for (const [E, N] of [[-44, 52], [-36, 62], [-60, 70]]) { const y = up(E, N); S.metal.bar([E, y, -N], [E, y + 4.4, -N], 0.06, 0.05, 7, { col: [0.2, 0.2, 0.19] }); S.metal.box(E, y + 4.4, -N, 0.2, 0.2, 0.12, 0, { col: [0.2, 0.2, 0.19] }); lamps.push({ p: [E, y + 4.3, -N], c: [160, 152, 125], r: 20 }); dots.push([E, y + 4.3, -N, 0.13, 1, 0.95, 0.80, 5]); }
  for (const [E, N, k] of [[-86.4, 62, 110], [-86.4, 108, 100]]) { const y = up(E, N); S.wood.bar([E, y, -N], [E, y + 9, -N], 0.14, 0.1, 9, { col: wood, cell: 1 }); S.metal.bar([E, y + 8, -N], [E + 1.4, y + 8.3, -N], 0.035, 0.03, 6, { col: steel }); street([E + 1.4, y + 8.2, -N], k, 40); dots.push([E + 1.4, y + 8.2, -N, 0.14, 0.95, 0.95, 0.9, 5]); }
  /* the town's own glow, from everywhere above */
  lamps.push({ p: [-15, 150, 40], c: [1500, 1300, 950], r: 900, size: 1 }, { p: [120, 110, -30], c: [700, 620, 480], r: 900, size: 1 });
  /* his own car's small lamps burn (the green sign among his dials): what stands close before them has their light */
  for (const s of [-0.62, 0.62]) lamps.push({ p: [-2.36, 0.66, s], c: [240, 208, 150], r: 30, dir: [-1, -0.035, -0.03], cone: 0.66, soft: 0.30, size: 1.4 });
  return { bushes, tops };
}
const z0 = O => -O.n;

/** a body of engine/world/cars.js set down at [E, N], its nose toward `h`, in its paint */
export function setCar(list, [E, N, h, kind, col]) {
  const { geo } = bodyParts(['sedan', 'compact', 'suv', 'minivan', 'pickup'][kind]), a = -h * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), y = ground(E, N) - 0.03, own = new THREE.Color(col);
  for (const k of ['paint', 'glass', 'trim']) { const g = geo[k].index ? geo[k].toNonIndexed() : geo[k], p = g.attributes.position, n = g.attributes.normal, q = g.attributes.color, L = list[k === 'paint' ? 'paint' : k]; for (let i = 0; i < p.count; i++) { const X = p.getX(i), Z = p.getZ(i), nx = n.getX(i), nz = n.getZ(i); L.p.push(E + X * c + Z * s, y + p.getY(i), -N - X * s + Z * c); L.n.push(nx * c + nz * s, n.getY(i), -nx * s + nz * c); if (k === 'paint') L.c.push(own.r, own.g, own.b); else if (k === 'glass') L.c.push(0.02, 0.022, 0.024); else L.c.push(q.getX(i), q.getY(i), q.getZ(i)); } }
}
export const cars = () => ({ paint: { p: [], n: [], c: [] }, glass: { p: [], n: [], c: [] }, trim: { p: [], n: [], c: [] } });
export { CARS, ROAD };
