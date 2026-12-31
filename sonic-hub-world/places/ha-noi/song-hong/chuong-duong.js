/* Cầu Chương Dương (open since 30/6/1985) and the ring over the dyke road that leads up to it. The ring's floor lies 7 m over his home's ground and five and a half over the streets under it (noted by the cars that drove it); four
   ramps come up to it, two from either roadway; the streets go on below. The bridge: 130 m of concrete between the houses' upper floors, then eleven spans of steel, two trusses each with the cars between them and a lane for
   motorbikes hung outside on either side.
   Seen: the picture from the air of 13/6/2013 (every edge, where each span begins), all-round pictures of 2022 to 2024 from its deck and from under the ring. Guessed: how deep the floors are, where its columns stand, the trusses' height. */
import { kit, sheet, ground, once, nowhere, byRiver, pairs, along, shade, lit, both, pieces } from './kit.js';
import { RING, RAMPS, COLUMNS } from './lines.js';

const Y = 7.05, A = [3460, -1917], B = [4209, -2817], L = Math.hypot(B[0] - A[0], B[1] - A[1]), U = [(B[0] - A[0]) / L, (B[1] - A[1]) / L], N = [-U[1], U[0]], HALF = 9.9, FIRST = 130, SPAN = 90.2, SPANS = 11, END = 1178, NEAR = [6, 20, 41, 65, 89, 113];      // (NEAR: the piers before the first span of steel; Phúc Tân runs through between the second and the third)
/** how high the bridge's roadway lies, t metres from the ring's end of it */
const deck = t => { const P = [[-20, Y], [20, 7.3], [70, 8], [125, 8.4], [365, 8.9], [617, 9.1], [857, 9.2], [1073, 8.6], [1122, 8], [END, 5.7]]; let i = 0; while (i < P.length - 2 && P[i + 1][0] < t) i++; const f = Math.max(0, Math.min(1, (t - P[i][0]) / (P[i + 1][0] - P[i][0]))); return P[i][1] + (P[i + 1][1] - P[i][1]) * f; };
const at = (t, o, y = 0) => [A[0] + U[0] * t + N[0] * o, y, A[1] + U[1] * t + N[1] * o], on = (t, o, h = 0) => { const q = at(t, o); q[1] = deck(t) + h; return q; };
const ease = f => { const e = 0.06; return f < e ? f * f / (2 * e) / (1 - e) : f > 1 - e ? 1 - (1 - f) ** 2 / (2 * e) / (1 - e) : (f - e / 2) / (1 - e); };
/** a ramp's rows, foot first: its two edges and how high it lies there */
const rows = R => { const m = R[0], y0 = ground((m[0] + m[2]) / 2, (m[1] + m[3]) / 2) + 0.02; let s = 0; const S = R.map((q, i) => (i ? s += Math.hypot((q[0] + q[2] - R[i - 1][0] - R[i - 1][2]) / 2, (q[1] + q[3] - R[i - 1][1] - R[i - 1][3]) / 2) : 0)); return R.map((q, i) => ({ l: [q[0], q[1]], r: [q[2], q[3]], y: y0 + (Y - y0) * ease(S[i] / s), g: ground((q[0] + q[2]) / 2, (q[1] + q[3]) / 2) })); };
/** which of a line's two sides its ramp has to its left */
const turned = R => { const [a, b] = [R[0], R[4]]; return (b.l[0] - a.l[0]) * (a.r[1] - a.l[1]) - (b.l[1] - a.l[1]) * (a.r[0] - a.l[0]) > 0 ? R : R.map(q => ({ ...q, l: q.r, r: q.l })); };
const ROAD = ['washed', '#8a8a8b', { wide: 1.6 }], PALE = ['concrete', '#cfcbbe'], SOLID = 3.3, SOFFIT = ['concrete', '#b1ada2', { room: 0.27 }];      // (an underside has what light the streets throw back: the same everywhere)

/** the columns under a ramp, [x, z, how high]: two side by side at every fourth of its rows, one alone where the other would stand in the street that turns in under it */
const LONE = { 'tay-pho 11': 0.24, 'dong-pho 11': 0.76 }, legs = id => { const top = turned(rows(RAMPS[id])).filter(q => q.y - q.g > SOLID - 0.6); return top.flatMap((q, i) => (i % 4 !== 3 || i > top.length - 3 ? [] : (LONE[`${id} ${i}`] ? [LONE[`${id} ${i}`]] : [0.24, 0.76]).map(f => [q.l[0] + (q.r[0] - q.l[0]) * f, q.l[1] + (q.r[1] - q.l[1]) * f, q.y - 0.9]))); };
/** what of the ring and its ramps hangs over the ground: outlines and how high their undersides lie */
const hangs = () => { const o = [{ r: pairs(RING.out), y: Y - 1.05, hole: pairs(RING.hole) }]; for (const id in RAMPS) o.push(...pieces(turned(rows(RAMPS[id])).filter(q => q.y - q.g > 0.6), 0.95)); return o; };
/** the ring and its ramps, one mesh */
async function ring(city) {
  const S = await sheet(city), K = kit(S), p = K.p, out = pairs(RING.out), hole = pairs(RING.hole), green = pairs(RING.green);
  p.wear(...ROAD).plate(out, Y, false, [hole]); p.wear('concrete', '#b1ada2', { room: 0.27 }).plate(out, Y - 1.05, true, [hole]); p.wear('concrete', '#b9b5a8').round(out, Y - 1.05, Y).round(hole.slice().reverse(), Y - 1.05, Y);
  // the inside of the opening looks inward
  p.wear('concrete', '#aaa699'); hole.forEach((q, i) => { const r = hole[(i + 1) % hole.length]; p.quad([r[0], Y - 1.05, r[1]], [q[0], Y - 1.05, q[1]], [q[0], Y, q[1]], [r[0], Y, r[1]]).quad([q[0], Y - 1.05, q[1]], [r[0], Y - 1.05, r[1]], [r[0], Y, r[1]], [q[0], Y, q[1]]); });
  p.wear('concrete', '#c9c4b4').round(green, Y, Y + 0.28); p.wear('hedge', '#a8b27c', { wide: 3 }).plate(green, Y + 0.24);
  const lift = l => l.map(([x, z]) => [x, Y, z]); for (const e of RING.edges) K.parapet(lift(pairs(e)), 0.92, 0.26, PALE); K.parapet(lift(hole), 0.92, 0.26, PALE, true);
  for (const [x, z] of COLUMNS) { K.column(x, z, Y - 1.5, 0.62); p.wear('concrete', '#aba79a', { sky: 0.6 }).turn(x, z, [[0.62, Y - 1.6], [1.25, Y - 1.04]], 14); }
  for (const id in RAMPS) {
    const R = turned(rows(RAMPS[id])), top = R.filter(q => q.y - q.g > SOLID - 0.6), low = R.filter(q => q.y - q.g <= SOLID); K.strip(R, 0, { top: ROAD }); K.strip(top, 0.95, { top: ROAD, under: SOFFIT, ends: true });
    // below: a wall to either side as long as it is low, then columns
    p.wear('concrete', '#a9a598'); for (let i = 0; i + 1 < low.length; i++) { const a = low[i], b = low[i + 1], w = (c, d) => { const g0 = ground(...c) - 0.3, g1 = ground(...d) - 0.3; return [[c[0], g0, c[1]], [d[0], g1, d[1]]]; }; { const [s, t] = w(a.r, b.r); p.quad(s, t, [t[0], b.y, t[2]], [s[0], a.y, s[2]]); } { const [s, t] = w(b.l, a.l); p.quad(s, t, [t[0], a.y, t[2]], [s[0], b.y, s[2]]); } }
    { const q = low[low.length - 1]; p.wear('concrete', '#98958a', { sky: 0.4, sun: 0.1 }).quad([q.r[0], q.g - 0.3, q.r[1]], [q.l[0], q.g - 0.3, q.l[1]], [q.l[0], q.y - 0.9, q.l[1]], [q.r[0], q.y - 0.9, q.r[1]]); }
    for (const [x, z, y] of legs(id)) K.column(x, z, y, 0.5);
    K.parapet(R.map(q => [q.l[0], q.y, q.l[1]]), 0.92, 0.26, PALE); K.parapet(R.map(q => [q.r[0], q.y, q.r[1]]), 0.92, -0.26, PALE);
    p.wear('plain', '#e9e7df', { sky: 0.95 }); for (const f of [0.055, 0.945]) for (let i = 0; i + 1 < R.length; i++) { const m = (q, g) => [q.l[0] + (q.r[0] - q.l[0]) * g, q.y + 0.012, q.l[1] + (q.r[1] - q.l[1]) * g], a = R[i], b = R[i + 1], h = 0.008; p.quad(m(a, f + h), m(b, f + h), m(b, f - h), m(a, f - h)); }
  }
  return both(await K.done('ring of Chương Dương'), shade(city, hangs()));
}

/** the same of the bridge, as far as there is land under it */
const spans = () => pieces([0, 30, 60, 90, FIRST, 175, 220, 265, 315].map(t => { const l = on(t, -HALF), r = on(t, HALF); return { l: [l[0], l[2]], r: [r[0], r[2]], y: l[1] }; }), 1.2);
/** the bridge, one mesh */
async function bridge(city) {
  const S = await sheet(city), K = kit(S), p = K.p, last = FIRST + SPAN * SPANS, steel = ['steel', '#98a19c'], T = [], step = 8.2;
  // the floor: concrete as far as the first span and past the last, thinner between; the opening in the ring's edge is as wide as it
  for (let t = -17.5; t < END; t = Math.min(END, t + step)) T.push(t); T.push(END); const row = (t, a, b) => { const l = on(t, a), r = on(t, b); return { l: [l[0], l[2]], r: [r[0], r[2]], y: l[1] }; };
  K.strip(T.filter(t => t <= FIRST).concat(FIRST).map(t => row(t, -HALF, HALF)), 1.25, { top: ROAD, under: SOFFIT, ends: true }); K.strip([FIRST, ...T.filter(t => t > FIRST && t < last), last].map(t => row(t, -HALF, HALF)), 0.42, { top: ROAD, side: ['steel', '#8b938e'], under: ['steel', '#8b918c', { room: 0.22 }] }); K.strip([last, ...T.filter(t => t > last)].map(t => row(t, -HALF, HALF)), 1.25, { top: ROAD, ends: true });
  // lines, what divides the lanes, the railings with the pipe that rusts
  const line = (o, w, t0, t1, d = 12, gap = 0) => { p.wear('plain', '#e9e7df', { sky: 0.95 }); for (let t = t0; t < t1 - 0.01; t += d + gap) { const e = Math.min(t1, t + d), q = (s, k) => on(s, o + k * w / 2, 0.012); p.quad(q(t, 1), q(e, 1), q(e, -1), q(t, -1)); } };
  line(0, 0.14, -14, END, 3, 5); for (const s of [-1, 1]) { line(s * 9.3, 0.12, -14, END, 24); line(s * 5.3, 0.12, -14, END, 24); line(s * 3.75, 0.12, -14, END, 24); }
  for (const s of [-1, 1]) {
    const e = T.map(t => on(t, s * (HALF - 0.2), 0.2)); K.parapet(T.map(t => on(t, s * (HALF - 0.32), 0)), 0.2, s * 0.32, ['concrete', '#cfc9b8']); K.railing(e, 0.95, { tone: '#cdc5a6', posts: '#b9a98a', pipe: 0.055, post: 2.4 });
    // before the trusses the lanes are kept apart by blocks of concrete, white over red; between trusses and lanes by rails of red and white
    for (let t = -8; t < FIRST - 6; t += 2.05) { const a = on(t, s * 4.6), b = on(t + 2, s * 4.6); p.wear('concrete', '#b2453a'); K.block((a[0] + b[0]) / 2, (a[2] + b[2]) / 2, ...U, 1, 0.24, a[1], a[1] + 0.2, ['concrete', '#b2453a'], 1, 0.21); K.block((a[0] + b[0]) / 2, (a[2] + b[2]) / 2, ...U, 1, 0.2, a[1] + 0.2, a[1] + 0.8, ['concrete', '#dedbd0'], 1, 0.08); }
    for (const o of [3.85, 5.05]) for (const h of [0.42, 0.72]) for (let t = FIRST + 2, k = 0; t < last - 2; t += 3.6, k++) { p.wear('steel', k % 2 ? '#e4e0d6' : '#bc3f33'); K.bar(on(t, s * o, h), on(Math.min(t + 3.6, last - 2), s * o, h), 0.1, 0.16, 'e'); }
  }
  // the trusses
  const H = 10.6, n = 12, G = 4.45; for (let k = 0; k < SPANS; k++) {
    const t0 = FIRST + SPAN * k + 0.9, d = (SPAN - 1.8) / n, t = i => t0 + d * i, lo = (i, s) => on(t(i), s * G, -0.25), hi = (i, s) => on(t(i), s * G, H); p.wear(...steel);
    for (const s of [-1, 1]) {
      K.bar(lo(0, s), lo(n, s), 0.42, 0.62); K.bar(hi(1, s), hi(n - 1, s), 0.46, 0.5); K.bar(lo(0, s), hi(1, s), 0.46, 0.5, 'e'); K.bar(lo(n, s), hi(n - 1, s), 0.46, 0.5, 'e');
      for (let i = 1; i < n; i++) K.bar(lo(i, s), hi(i, s), i % 2 ? 0.3 : 0.36, 0.3, 'e'); for (let i = 1; i < n - 1; i++) (i % 2 ? K.bar(hi(i, s), lo(i + 1, s), 0.32, 0.34, 'e') : K.bar(lo(i, s), hi(i + 1, s), 0.32, 0.34, 'e'));
      for (let i = 0; i <= n; i++) { const a = on(t(i), s * G, -0.5), b = on(t(i), s * (HALF - 0.4), -0.5); K.bar(a, b, 0.22, 0.4, 'e'); }
    }
    for (let i = 1; i < n; i++) { K.bar(hi(i, -1), hi(i, 1), 0.24, 0.3, 'e'); if (i < n - 1) { K.bar(hi(i, -1), hi(i + 1, 1), 0.14, 0.14, 'e'); K.bar(hi(i, 1), hi(i + 1, -1), 0.14, 0.14, 'e'); } } for (const [i, j] of [[1, 0], [n - 1, n]]) { const m = s => { const a = lo(j, s), b = hi(i, s); return [0, 1, 2].map(c => a[c] + (b[c] - a[c]) * 0.62); }; K.bar(m(-1), m(1), 0.26, 0.4, 'e'); K.bar(m(-1), hi(i, 1), 0.16, 0.16, 'e'); K.bar(m(1), hi(i, -1), 0.16, 0.16, 'e'); }
    for (let i = 0; i <= n; i++) K.bar(on(t(i), -G, -0.62), on(t(i), G, -0.62), 0.3, 0.6, 'e');
  }
  // what it stands on
  const foot = (t, o = 0) => { const q = at(t, o); return ground(q[0], q[2]); }; for (const t of NEAR) { const y = deck(t) - 1.25, q = at(t, 0); K.block(q[0], q[2], ...U, 0.75, 8.6, y - 1.1, y, ['concrete', '#b6b2a4']); for (const o of [-6, 0, 6]) { const c = at(t, o); K.column(c[0], c[2], y - 1, 0.6); } }
  for (let k = 0; k <= SPANS; k++) { const t = FIRST + SPAN * k, q = at(t, 0), y = deck(t) - 0.9, g = foot(t) - 2.2; K.block(q[0], q[2], ...U, 1.5, 8.2, y - 1.6, y, ['concrete', '#b6b2a4']); K.block(q[0], q[2], ...U, 1.15, 5.6, g, y - 1.6, ['concrete', '#a8a496']); if (foot(t) < -4) K.block(q[0], q[2], ...U, 3.4, 8, g, foot(t) + 0.9, ['concrete', '#9a978b']); }
  for (const t of [1150]) for (const o of [-6, 0, 6]) { const c = at(t, o); K.column(c[0], c[2], deck(t) - 1.2, 0.6); }
  // lamps, one arm each, on either side by turns
  for (let t = 14, k = 0; t < END - 10; t += 34, k++) { const s = k % 2 ? 1 : -1, a = on(t, s * (HALF - 0.1), 0), b = on(t, s * (HALF - 0.1), 8.4), c = on(t, s * (HALF - 2.4), 8.9); p.wear('steel', '#a7ada9'); K.bar(a, b, 0.14, 0.14, 'e'); K.bar(b, c, 0.08, 0.08, 'e'); p.wear('plain', '#fff0c8', { glow: 1 }); K.bar(c, on(t, s * (HALF - 3.1), 8.86), 0.26, 0.12); }
  return both(await K.done('cầu Chương Dương'), shade(city, spans()));
}

/** what stops whoever walks below: columns, piers, the ramps' walls (boxes square to the map: many small ones along a line) */
const box = (x, z, r, y0, y1) => ({ x0: x - r, y0: -13.4 + y0, z0: z - r, x1: x + r, y1: -13.4 + y1, z1: z + r });
const solids = once(() => {
  const o = []; for (const [x, z] of COLUMNS) o.push(box(x, z, 0.6, ground(x, z) - 0.5, Y)); for (const id in RAMPS) for (const [x, z, y] of legs(id)) o.push(box(x, z, 0.48, ground(x, z) - 0.5, y));
  for (const id in RAMPS) { const R = rows(RAMPS[id]), low = R.filter(q => q.y - q.g <= SOLID && q.y - q.g > 0.25), end = low[low.length - 1]; for (const e of ['l', 'r']) for (const [x, z] of along(low.map(q => q[e]), 0.9)) o.push(box(x, z, 0.5, ground(x, z) - 0.5, ground(x, z) + 4)); if (end) for (const [x, z] of along([end.l, end.r], 0.9)) o.push(box(x, z, 0.5, end.g - 0.5, end.g + 4)); }
  for (const t of NEAR) for (const s of [-6, 0, 6]) { const c = at(t, s); o.push(box(c[0], c[2], 0.6, ground(c[0], c[2]) - 0.5, 7)); } return o;
});
const about = (x, z, r) => [x - r, z - r, x + r, z - r, x + r, z + r, x - r, z + r], feet = () => [...COLUMNS.map(([x, z]) => about(x, z, 0.62)), ...Object.keys(RAMPS).flatMap(id => legs(id).map(([x, z]) => about(x, z, 0.5)))], piers = () => { const o = []; for (const t of NEAR) for (const s of [-6, 0, 6]) { const c = at(t, s); o.push(about(c[0], c[2], 0.6)); } return o; };
const dummy = nowhere(A);
export const CHUONG_DUONG = [
  { id: 'vong-xuyen-chuong-duong', name: 'Vòng xuyến Chương Dương', at: [3422, -1870], reach: 900, level: 0, make: ({ city }) => ring(city), setHour: lit, solids, feet, hangs, walk: dummy },
  { id: 'cau-chuong-duong', name: 'Cầu Chương Dương', at: [3720, -2230], reach: 1900, near: byRiver, level: 0, make: ({ city }) => bridge(city), setHour: lit, feet: piers, hangs: spans },
];
