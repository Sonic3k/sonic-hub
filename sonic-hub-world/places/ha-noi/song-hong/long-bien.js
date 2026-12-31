/* Cầu Long Biên (Daydé & Pillé, 1898 to 1902): one line of metre gauge between two trusses, a lane for bicycles and motorbikes hung outside either of them, a footway of slabs outside that, a railing of bent iron. The trusses that
   still stand from then rise over every other pair of piers to a peak on each; what was bombed from 1967 to 1972 was closed with low girders, most of the middle of the river.
   Seen: the picture from the air of 13/6/2013 (where its piers and its peaks stand, its head over the dyke road), all-round pictures of 12/2016, 12/2022 and later from its lanes, its rails and from the street under it.
   Guessed: how high the peaks are (17 m over the lanes), how the low girders of the middle look, how high it lies (4.9 m over the dyke road). It can be walked on, from the foot of either ramp to the far bank. */
import { kit, sheet, ground, once, byRiver, along, shade, lit, both, pieces } from './kit.js';
import { rails } from '../khu/tau.js';

const A = [2836, -2197], B = [3895.5, -3457.5], L = Math.hypot(B[0] - A[0], B[1] - A[1]), U = [(B[0] - A[0]) / L, (B[1] - A[1]) / L], N = [-U[1], U[0]], T0 = -86, T1 = 1646;
/** how high its lanes lie, t metres from where the first truss begins */
const deck = t => { const P = [[-200, 8.4], [-86, 8.6], [120, 8.7], [500, 9.6], [1100, 9.8], [1480, 9], [T1, 6.6]]; let i = 0; while (i < P.length - 2 && P[i + 1][0] < t) i++; const f = Math.max(0, Math.min(1, (t - P[i][0]) / (P[i + 1][0] - P[i][0]))); return P[i][1] + (P[i + 1][1] - P[i][1]) * f; };
const at = (t, o, y = 0) => [A[0] + U[0] * t + N[0] * o, y, A[1] + U[1] * t + N[1] * o], on = (t, o, h = 0) => { const q = at(t, o); q[1] = deck(t) + h; return q; };
/* the old trusses: pairs of peaks 75.5 m apart, a pair every 182 m; one more pair has come through in the middle of the river */
const PEAKS = [...[0, 1, 2, 3].map(k => 30 + 182 * k), 1003], UNIT = 75.5, ARM = 27.5;
/** how high the trusses' upper edge is over the lanes */
const top = t => {
  for (const p of PEAKS) { const a = p - ARM, b = p + UNIT + ARM; if (t < a - 0.01 || t > b + 0.01) continue; if (t < p) return 5.4 + 11.6 * ((t - a) / ARM) ** 1.5; if (t > p + UNIT) return 5.4 + 11.6 * ((b - t) / ARM) ** 1.5; const x = (t - p - UNIT / 2) / (UNIT / 2); return 8.8 + 8.2 * x * x; }
  return t < 700 ? 5.4 : 2.6;
};
const RUST = ['#6f4431', '#7b4c37', '#633a2a'], GREY = '#8b9291', IN = 2.5, OUT = 5.75, EDGE = 6.75;
/* the ramps by which the lanes come down: from the bridge to the street, the middle of each (the map's) */
const DOWN = [
  { side: -1, line: [[2803.8, -2165.3], [2800, -2161], [2795.6, -2158.3], [2791.1, -2158.4], [2787, -2159.2], [2769, -2169.4], [2751.8, -2179.3], [2746.9, -2180], [2743.3, -2179.9], [2739.2, -2179.1], [2732.9, -2174.1], [2725.3, -2167.4]] },
  { side: 1, line: [[2783.8, -2128.4], [2781.7, -2125.8], [2782, -2122], [2783, -2119.7], [2786.1, -2115.3], [2800, -2105], [2807.8, -2099.8], [2817.5, -2095.6], [2826.4, -2093.6], [2834.6, -2092.7], [2840.5, -2093.1], [2848.3, -2095], [2853.9, -2097.5], [2858.9, -2100.4], [2861.7, -2102.8], [2872.1, -2117.9]] }];
const RAMPS = once(() => DOWN.map(({ side, line }) => { const q = along(line, 3), e = q[q.length - 1], y0 = deck(side < 0 ? -45 : -86) + 0.02, y1 = ground(e[0], e[1]) + 0.03, s1 = e[2]; return q.map(([x, z, s, ux, uz]) => { const f = s / s1, k = f < 0.05 ? f * f / 0.1 / 0.95 : f > 0.95 ? 1 - (1 - f) ** 2 / 0.1 / 0.95 : (f - 0.025) / 0.95; return { x, z, s, l: [x + uz * 2, z - ux * 2], r: [x - uz * 2, z + ux * 2], y: y0 + (y1 - y0) * k, g: ground(x, z) }; }); }));

/** what of it hangs over the ground on this bank: outlines and how high their undersides lie (the cross girders of the first spans reach lowest) */
const hangs = () => { const T = Array.from({ length: 21 }, (_, i) => T0 + 26.6 * i); return [...pieces(T.map(t => { const l = on(t, -EDGE), r = on(t, EDGE); return { l: [l[0], l[2]], r: [r[0], r[2]], y: l[1] }; }), 1.1), ...RAMPS().flatMap(R => pieces(R.filter(q => q.y - q.g > 0.6), 0.6))]; };
async function make(city) {
  const S = await sheet(city), K = kit(S), p = K.p, steps = (a, b, d) => { const n = Math.max(1, Math.round((b - a) / d)); return Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n); }, T = steps(T0, T1, 9), LANE = ['washed', '#a5a19a', { wide: 1.6 }], row = (t, a, b, h = 0) => { const l = on(t, a, h), r = on(t, b, h); return { l: [l[0], l[2]], r: [r[0], r[2]], y: l[1] }; };
  for (const s of [-1, 1]) {
    const e = (a, b) => (s > 0 ? [a, b] : [-b, -a]), from = s < 0 ? -48 : T0, Q = [from, ...T.filter(t => t > from + 2)];
    K.strip(Q.map(t => row(t, ...e(2.95, OUT))), 0.2, { top: LANE, side: ['steel', '#5d3a2b'], under: ['steel', '#6b4e3d', { room: 0.22 }] }); K.strip(Q.map(t => row(t, ...e(OUT, EDGE), 0.17)), 0.12, { top: ['slabs', '#c0baa8'], side: ['concrete', '#8d877a'], under: ['concrete', '#a39d90', { room: 0.24 }] });
    K.railing(Q.map(t => on(t, s * (EDGE - 0.06), 0.17)), 1, { pic: 'mesh', tone: '#b8bcb8', cut: [0.05, 0.33], pipe: 0.03, post: 3.2, posts: '#a4a9a6' }); K.railing(Q.map(t => on(t, s * 2.98, 0)), 0.95, { pic: 'mesh', tone: '#8f9694', cut: [0.02, 0.1], pipe: 0.03, post: 3.2, posts: '#8f9694' });
  }
  // the railway: two girders under the rails, sleepers between
  { const l = [T0 - 60, ...steps(T0, T1, 60)].flatMap(t => { const q = at(t, 0); return [q[0], q[2]]; }); p.wear('steel', '#4a352b', { sky: 0.7 }); for (const o of [-0.62, 0.62]) for (let i = 0; i + 1 < T.length; i++) K.bar(on(T[i], o, -0.45), on(T[i + 1], o, -0.45), 0.3, 0.7, 'e'); p.wear('wood', '#6b5a48', { sky: 0.9 }); for (let t = T0 + 0.3; t < Math.min(T1, 330); t += 0.62) K.bar(on(t, -1.05, 0.02), on(t, 1.05, 0.02), 0.2, 0.16, 'e');
    p.wear('steel', '#9a8a7e'); for (const o of [-0.53, 0.53]) for (let i = 0; i + 1 < T.length; i++) K.bar(on(T[i], o, 0.16), on(T[i + 1], o, 0.16), 0.07, 0.13, 'e'); p.wear('strips', '#a08d78'); K.strip([T0, T1].map(t => row(t, -0.28, 0.28, 0.1)), 0); void l; }
  // over the dyke road: girders of plate, painted grey, brackets under the lanes
  p.wear('steel', GREY); for (const s of [-1, 1]) for (const [a, b] of [[T0, -50], [-46, 2]]) { K.bar(on(a, s * IN, -0.35), on(b, s * IN, -0.35), 0.3, 1.5); for (let t = a + 1; t < b; t += 3.9) { K.bar(on(t, s * IN, -0.62), on(t, s * (EDGE - 0.2), -0.32), 0.12, 0.34, 'e'); K.bar(on(t, s * IN, -1.02), on(t, s * (EDGE - 1.6), -0.42), 0.1, 0.14, 'e'); } } for (const [a, b] of [[T0, -50], [-46, 2]]) for (let t = a + 1; t < b; t += 3.9) K.bar(on(t, -IN, -0.8), on(t, IN, -0.8), 0.2, 0.5, 'e');
  // the trusses
  const nodes = []; { let t = 2.5; const marks = [...PEAKS.flatMap(q => [q - ARM, q, q + UNIT, q + UNIT + ARM]), T1 - 1].sort((a, b) => a - b); for (const m of marks) { if (m <= t + 0.1) continue; const n = Math.max(1, Math.round((m - t) / 6.9)); for (let i = 0; i < n; i++) nodes.push(t + (m - t) * i / n); t = m; } nodes.push(t); }
  let k = 0; const rust = () => p.wear('steel', RUST[(k++ * 7) % 3]); const high = PEAKS.flatMap(q => [q, q + UNIT]), big = t => high.some(h => Math.abs(h - t) < 0.2);
  for (const s of [-1, 1]) for (let i = 0; i < nodes.length; i++) {
    const t = nodes[i], h = top(t), lo = on(t, s * IN, -0.3), hi = on(t, s * IN, h); rust(); if (big(t)) { K.bar(on(t, s * IN, -1), hi, 0.75, 0.75, 'e'); } else K.bar(lo, hi, 0.3, 0.34, 'e'); if (i + 1 === nodes.length) break; const u = nodes[i + 1], g = top(u), lo2 = on(u, s * IN, -0.3), hi2 = on(u, s * IN, g); rust(); K.bar(lo, lo2, 0.36, 0.6, 'e'); rust(); K.bar(hi, hi2, 0.36, 0.42, 'e'); rust(); const near = high.reduce((b, q) => (Math.abs(q - t) < Math.abs(b - t) ? q : b), 1e9), up = Math.abs(near - t) < 80 ? near > t : i % 2; up ? K.bar(lo, hi2, 0.26, 0.3, 'e') : K.bar(hi, lo2, 0.26, 0.3, 'e');
    if (h > 7) { rust(); up ? K.bar(hi, lo2, 0.13, 0.16, 'e') : K.bar(lo, hi2, 0.13, 0.16, 'e'); } p.wear('steel', '#5a3a2c'); K.bar(on(t, s * IN, -0.55), on(t, s * (EDGE - 0.2), -0.3), 0.14, 0.32, 'e');
  }
  for (let i = 0; i < nodes.length; i++) { const t = nodes[i], h = top(t); p.wear('steel', '#5f3b2c'); K.bar(on(t, -IN, -0.75), on(t, IN, -0.75), 0.2, 0.5, 'e'); if (h < 5) continue; rust(); K.bar(on(t, -IN, h), on(t, IN, h), 0.2, 0.26, 'e'); if (h > 6.4) { K.bar(on(t, -IN, 5.3), on(t, IN, 5.3), 0.16, 0.24, 'e'); K.bar(on(t, -IN, 5.3), on(t, IN, h), 0.12, 0.12, 'e'); K.bar(on(t, IN, 5.3), on(t, -IN, h), 0.12, 0.12, 'e'); } if (i + 1 < nodes.length && top(nodes[i + 1]) >= 5) { const u = nodes[i + 1], g = top(u); K.bar(on(t, -IN, h), on(u, IN, g), 0.12, 0.12, 'e'); K.bar(on(t, IN, h), on(u, -IN, g), 0.12, 0.12, 'e'); } }
  // piers of stone: under every peak, and where the low girders lie closer ones
  const piers = [T0 - 1, -48, ...high.filter(t => t < 760 || t > 990), ...[715, 757, 800, 842, 885, 928, 972, 1121, 1160, 1200, 1240, 1280, 1318, 1358, 1398, 1438, 1478, 1520, 1562, 1604, T1 - 1]].sort((a, b) => a - b); PIERS.length = 0;
  for (const t of piers) { const q = at(t, 0), g = ground(q[0], q[2]), y = deck(t) - (t < 3 ? 1.12 : 1.05), old = high.includes(t) || t < 3; K.block(q[0], q[2], ...U, old ? 1.5 : 1.1, old ? 3.9 : 3.2, y - 0.7, y, ['concrete', '#b9ad94']); K.block(q[0], q[2], ...U, old ? 1.7 : 1.2, old ? 4 : 3.3, g - 3, y - 0.7, ['rubble', '#c2b79d', { wide: 1.4 }], old ? 1.25 : 0.95, old ? 3.6 : 3); PIERS.push([q[0], q[2]]); }
  // the ramps of the lanes: walls of stone as long as they are low, then on columns
  for (const R of RAMPS()) {
    const low = R.filter(q => q.y - q.g <= 3.4), tall = R.filter(q => q.y - q.g > 2.6), W = ['rubble', '#b9ae97', { wide: 1.3 }]; K.strip(R, 0, { top: LANE }); K.strip(tall, 0.6, { top: LANE, under: ['concrete', '#b1ada2', { room: 0.27 }], ends: true });
    p.wear(...W); for (let i = 0; i + 1 < low.length; i++) { const a = low[i], b = low[i + 1], g = c => ground(c[0], c[1]) - 0.3; p.quad([a.r[0], g(a.r), a.r[1]], [b.r[0], g(b.r), b.r[1]], [b.r[0], b.y, b.r[1]], [a.r[0], a.y, a.r[1]]).quad([b.l[0], g(b.l), b.l[1]], [a.l[0], g(a.l), a.l[1]], [a.l[0], a.y, a.l[1]], [b.l[0], b.y, b.l[1]]); }
    { const q = low[0]; p.quad([q.l[0], q.g - 0.3, q.l[1]], [q.r[0], q.g - 0.3, q.r[1]], [q.r[0], q.y, q.r[1]], [q.l[0], q.y, q.l[1]]); } for (const [x, z, y] of posts(R)) K.column(x, z, y, 0.35);
    for (const e of ['l', 'r']) { K.parapet(R.map(q => [q[e][0], q.y, q[e][1]]), 0.2, e === 'l' ? 0.2 : -0.2, ['concrete', '#c3bba6']); K.railing(R.map(q => [q[e][0] + (q.x - q[e][0]) * 0.05, q.y + 0.2, q[e][1] + (q.z - q[e][1]) * 0.05]), 0.85, { pic: 'mesh', tone: '#b8bcb8', cut: [0.05, 0.33], pipe: 0.03, post: 3.2, posts: '#a4a9a6' }); }
  }
  // where the railway comes to it: the end of its embankment between walls of stone, no further than the houses hide
  { const w = 3.4, R = steps(T0 - 64, T0, 8).map(t => ({ ...row(t, -w, w, 0.02), g: 0 })); K.strip(R, 0, { top: ['ballast', '#b7afa4'] }); p.wear('rubble', '#b9ae97', { wide: 1.3 }); for (let i = 0; i + 1 < R.length; i++) { const a = R[i], b = R[i + 1], g = c => ground(c[0], c[1]) - 0.3; p.quad([a.r[0], g(a.r), a.r[1]], [b.r[0], g(b.r), b.r[1]], [b.r[0], b.y, b.r[1]], [a.r[0], a.y, a.r[1]]).quad([b.l[0], g(b.l), b.l[1]], [a.l[0], g(a.l), a.l[1]], [a.l[0], a.y, a.l[1]], [b.l[0], b.y, b.l[1]]); } { const q = R[0], g = c => ground(c[0], c[1]) - 0.3; p.quad([q.l[0], g(q.l), q.l[1]], [q.r[0], g(q.r), q.r[1]], [q.r[0], q.y, q.r[1]], [q.l[0], q.y, q.l[1]]); }
    for (const s of [-1, 1]) K.parapet(steps(T0 - 64, T0, 8).map(t => on(t, s * w)), 0.9, -s * 0.35, ['concrete', '#c3bba6']); p.wear('steel', '#9a8a7e'); for (const o of [-0.53, 0.53]) K.bar(on(T0 - 63, o, 0.16), on(T0, o, 0.16), 0.07, 0.13, 'e'); p.wear('wood', '#6b5a48'); for (let t = T0 - 63; t < T0; t += 0.62) K.bar(on(t, -1.05, 0.04), on(t, 1.05, 0.04), 0.2, 0.16, 'e'); }
  void rails; return both(await K.done('cầu Long Biên'), shade(city, hangs()));
}
const PIERS = [];

/* ── where he may go on it: the lanes and their footways from bank to bank, the ramps ── */
const of = (x, z) => { const a = x - A[0], b = z - A[1]; return [a * U[0] + b * U[1], a * N[0] + b * N[1]]; };
const onRamp = (x, z) => { for (const R of RAMPS()) { let best = null; for (let i = 0; i + 1 < R.length; i++) { const a = R[i], b = R[i + 1], dx = b.x - a.x, dz = b.z - a.z, l = dx * dx + dz * dz, f = Math.max(0, Math.min(1, ((x - a.x) * dx + (z - a.z) * dz) / l)), d = Math.hypot(x - a.x - dx * f, z - a.z - dz * f); if (d < 1.95 && (!best || d < best[0])) best = [d, a.y + (b.y - a.y) * f]; } if (best) return best[1]; } return null; };
const floor = (x, z, y) => { const G = -13.4, feet = y === undefined || y === null ? 1e9 : y - G + 0.55, [t, o] = of(x, z), a = Math.abs(o); let h = null; if (t > T0 && t < T1 && a > 2.85 && a < EDGE - 0.1 && !(o < 0 && t < -48)) h = deck(t) + (a > OUT ? 0.17 : 0); const r = onRamp(x, z); if (r !== null && (h === null || h > feet)) h = r; return h !== null && h <= feet ? h + G : null; };
const quad = (pts, pad = 0) => { const xs = pts.map(q => q[0]), zs = pts.map(q => q[1]); return { rings: [pts.flat()], box: [Math.min(...xs) - pad, Math.min(...zs) - pad, Math.max(...xs) + pad, Math.max(...zs) + pad] }; };
const lane = s => { const o = []; for (let t = s < 0 ? -48 : T0; t < T1; t += 212) { const e = Math.min(T1, t + 212.5), q = (u, v) => { const c = at(u, v); return [c[0], c[2]]; }; o.push(quad([q(t, s * 2.85), q(e, s * 2.85), q(e, s * (EDGE - 0.1)), q(t, s * (EDGE - 0.1))])); } return o; };
const down = ({ line }) => { const X = line.map(q => q[0]), Z = line.map(q => q[1]); return { box: [Math.min(...X) - 2, Math.min(...Z) - 2, Math.max(...X) + 2, Math.max(...Z) + 2], has: (x, z) => onRamp(x, z) !== null }; };      // (has: whoever is put in the street beside a ramp stays in the street; engine/world/foot.js walkAt)
const box = (x, z, r, y0, y1) => ({ x0: x - r, y0: -13.4 + y0, z0: z - r, x1: x + r, y1: -13.4 + y1, z1: z + r });
/** the columns under a ramp of the lanes where it is high: [x, z, how high] */
const posts = R => { const tall = R.filter(q => q.y - q.g > 2.6); return tall.flatMap((q, i) => (i % 3 === 1 && i < tall.length - 2 ? [0.2, 0.8].map(f => [q.l[0] + (q.r[0] - q.l[0]) * f, q.l[1] + (q.r[1] - q.l[1]) * f, q.y - 0.5]) : [])); };
const solids = once(() => {
  const o = []; for (const s of [-1, 1]) for (const a of [2.6, EDGE + 0.25]) for (let t = s < 0 ? -47 : T0 + 1; t < T1; t += 0.8) { const q = on(t, s * a); o.push(box(q[0], q[2], 0.42, q[1] - 0.2, q[1] + 1.3)); }
  for (const R of RAMPS()) for (const e of ['l', 'r']) for (const [x, z] of along(R.map(q => [q[e][0] + (q[e][0] - q.x) * 0.16, q[e][1] + (q[e][1] - q.z) * 0.16]), 0.7)) { let b = R[0], d = 1e9; for (const q of R) { const g = Math.hypot(q.x - x, q.z - z); if (g < d) { d = g; b = q; } } if (b.y - b.g > 0.12) o.push(box(x, z, 0.36, b.y - b.g < 3.4 ? b.g - 0.5 : b.y - 0.3, b.y + 1.2)); }
  for (const t of [T0 - 1, -48]) for (const s of [-2, 0, 2]) { const q = at(t, s); o.push(box(q[0], q[2], 1.5, ground(q[0], q[2]) - 0.5, deck(t) - 1.2)); } for (const p of PEAKS.slice(0, 2)) for (const t of [p, p + UNIT]) for (const s of [-2, 0, 2]) { const q = at(t, s); o.push(box(q[0], q[2], 1.6, ground(q[0], q[2]) - 0.5, deck(t) - 1.2)); }
  for (const R of RAMPS()) for (const [x, z, y] of posts(R)) o.push(box(x, z, 0.33, ground(x, z) - 0.5, y));
  for (let t = T0 - 64; t < T0; t += 0.9) for (const s of [-3.3, 3.3]) { const q = at(t, s); o.push(box(q[0], q[2], 0.5, ground(q[0], q[2]) - 0.5, deck(t) + 1)); } return o;
});
/* what of it stands on the streets: the piers on this bank, the embankment, the ramps as long as one cannot go under them */
const feet = () => { const four = (t, a, b) => [[t - a, -b], [t + a, -b], [t + a, b], [t - a, b]].flatMap(([u, v]) => { const q = at(u, v); return [q[0], q[2]]; }); return [four(T0 - 1, 1.6, 4), four(-48, 1.6, 4), ...PEAKS.slice(0, 2).flatMap(p => [four(p, 1.7, 4), four(p + UNIT, 1.7, 4)]), four(T0 - 32, 32, 3.5), ...RAMPS().flatMap(R => { const low = R.filter(q => q.y - q.g < 2.4), o = posts(R).map(([x, z]) => [x - 0.35, z - 0.35, x + 0.35, z - 0.35, x + 0.35, z + 0.35, x - 0.35, z + 0.35]); for (let i = 0; i + 1 < low.length; i++) o.push(Object.assign([...low[i].l, ...low[i + 1].l, ...low[i + 1].r, ...low[i].r], { way: true })); return o; })]; };      // (way: a ramp begins in the street that it leaves)
export const LONG_BIEN = [{ id: 'cau-long-bien', name: 'Cầu Long Biên', at: [3000, -2390], reach: 2100, near: byRiver, level: 0, make: ({ city }) => make(city), setHour: lit, solids, feet, hangs, walk: { area: [...lane(-1), ...lane(1), ...DOWN.map(down)], over: true, floor, speed: 1.6, tapRange: 30 } }];
