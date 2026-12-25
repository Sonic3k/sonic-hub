/* The school itself: toà nhà Detech as Trường Đại học FPT had it from 2008 on. The main house, 70 m along the street and 29 deep, three
   storeys and a light roof over a fourth; the wing behind it on the east, its corners cut off; the square block of the stair in the inner
   corner between them, higher than both; the porch of coloured panels, the letters on the roof's edge, the tower at the corner; the lane up
   the east side; behind, the yard with the long shed, the roof over the motorbikes, the steel stair at the north-west corner.
   Measured (data/EVIDENCE.md): the front on eight rounds of the street solved together, its columns 6.94 m apart; how high things are, and what
   the lane sees, on three pictures of his of autumn 2008; the yard behind on his two of 22 April 2009; the roofs, the wing and the block
   on pictures from the air that lean opposite ways. What nobody pictured (the west side, the wing's back) has windows like the rest. */
import { SHED, drill, step } from './plan.js';
import { dice } from './mason.js';

const CREAM = '#f0ddb4', LEDGE = '#e0d0aa', WHITE = '#e6e5e0', STEEL = '#8e9498', RUST = '#7a4a3c', BLUE = '#2f5d9c', DEEP = '#27406e';
const Y = 0.145, F = [0.95, 5.03, 9.08], TOP = 12.76, EDGE = 13.6, T = 13.58;                       // the yard; the floors; the wall's top, the cornice's; the terrace over the third floor
const E = 70.4, N = -29, W = 35.8, B = -45.9, C = 5.3, ax = k => 0.25 + 6.94 * k;                    // the east end, the main house's back wall, the wing's west wall and its back, how much is cut off its corners; the columns' lines
/** the block of the stair: from, to, how high */
export const BLOCK = { u0: 29.0, u1: W, v0: -34.9, v1: -27.6, top: 19.7 };
/** the porch: from, to, its opening, how far out its face stands and how far in its back wall */
export const PORCH = { u0: 26.45, u1: 36.15, o0: 28.95, o1: 33.65, face: 0.4, back: -2.6, floor: F[0], head: 4.3, door: [30.18, 32.42] };

/* ── windows ── */
/** how each kind is divided: bars from sill to head, bars up to the light over it only, bars across (parts of its width and height) */
const DIV = { big: [[0.46], [], []], main: [[0.5], [0.25, 0.75], [0.71]], side: [[], [], [0.71]], pair: [[0.5], [], [0.71]], thin: [[0.333, 0.667], [], [0.25, 0.5, 0.75]], low: [[0.5], [], []], door: [[0.5], [], [0.82]], exit: [[0.42], [], [0.74]], two: [[0.5], [], [0.7]] };
/** a group of three: a wide one between two narrow ones, from its middle */
const TRIO = [[-2.23, -1.66, 'side'], [-1.22, 1.22, 'main'], [1.66, 2.23, 'side']];
/** a window let into a wall (H: what holed() gave back), from s0 to s1 along it */
function win(M, H, s0, s1, y0, y1, kind, r, o = {}) {
  const d = o.deep ?? 0.15, [xs, low, ys] = DIV[kind], w = s1 - s0, h = y1 - y0, f = { k: 'plain', c: o.frame || WHITE, s: 0.85 }, q = r(), cell = o.cell ?? (kind === 'big' ? 0 : q < 0.45 ? 1 : q < 0.7 ? 0 : 2), burn = o.burn ?? (r() < 0.12 ? 0.10 : 0), P = (s, y, e = 0.02) => [...H.at(s, d - e), y], e = 0.03, sill = kind === 'door' || kind === 'exit' ? 0 : e;
  M.pane(H.at, s0, s1, y0, y1, d, cell, { big: true, s: 0.85, b: burn, c: cell < 2 ? '#e4ecec' : '#d6dee2' });
  for (const [s, t] of [[s0 + e, 0.07], [s1 - e, 0.07], ...xs.map(x => [s0 + w * x, 0.055])]) M.beam(P(s, y0), P(s, y1), t, f, 0.05); for (const x of low) M.beam(P(s0 + w * x, y0), P(s0 + w * x, y0 + h * ys[0]), 0.05, f, 0.05);
  for (const y of [y0 + sill, y1 - e, ...ys.map(t => y0 + h * t)]) M.beam(P(s0, y), P(s1, y), 0.06, f, 0.05);
  if (kind === 'big') for (const [a, c] of [[y0 + 0.62, y0 + 1.02], [y0 + 1.08, y0 + 1.12]]) M.wall(H.at(s0 + 0.06, d - 0.012), H.at(s1 - 0.06, d - 0.012), a, c, { k: 'plain', c: '#cdd8d6', s: 0.8, g: 1 });                 // (its frosted bands)
}
/** a piece of wall with what opens in it: list of [kind (or 'trio'), its middle along the wall, half its width, sill, head]; a sill of stone under each */
function pierced(M, r, a, b, y0, y1, list, o, w = {}) {
  const holes = list.flatMap(([kind, c, half, s, h]) => (kind === 'trio' ? TRIO.map(([p, q, k]) => [c + p, c + q, s, h, k]) : [[c - half, c + half, s, h, kind]])), H = M.holed(a, b, y0, y1, holes, { ...o, deep: 0.15 });
  for (const [s0, s1, s, h, k] of holes) win(M, H, s0, s1, s, h, k, r, w);
  for (const [kind, c, half, s] of list) if (kind !== 'door' && kind !== 'exit' && kind !== 'low') { const e = kind === 'trio' ? 2.4 : half + 0.12; M.beam([...H.at(c - e, -0.07), s - 0.05], [...H.at(c + e, -0.07), s - 0.05], 0.2, { k: 'plain', c: LEDGE, ends: true }, 0.09); }
  return H;
}
/** a window seen from afar only: its glass and its bars on the wall's face */
function flatWin(M, H, s0, s1, y0, y1, kind, r) { win(M, { at: (s, d) => H.at(s, d - 0.19) }, s0, s1, y0, y1, kind, r); }
/** an edge that stands out by p round a way of walls R (corner after corner, left to right as one sees them from outside), from y0 to y1; open: no face under it */
function rim(M, R, p, y0, y1, o, closed = false) {
  const n = R.length, m = closed ? n : n - 1, dir = i => { const a = R[i], b = R[(i + 1) % n], w = Math.hypot(b[0] - a[0], b[1] - a[1]); return [(b[0] - a[0]) / w, (b[1] - a[1]) / w]; };
  const X = R.map((q, i) => { const a = closed || i > 0 ? dir((i - 1 + n) % n) : null, b = closed || i < n - 1 ? dir(i) : null, f = a || b, g = b || a, x = [-f[1], f[0]], y = [-g[1], g[0]], k = p / (1 + x[0] * y[0] + x[1] * y[1]); return [q[0] + (x[0] + y[0]) * k, q[1] + (x[1] + y[1]) * k]; });
  let l = 0; for (let i = 0; i < m; i++) { const a = R[i], b = R[(i + 1) % n], A = X[i], D = X[(i + 1) % n], w = Math.hypot(D[0] - A[0], D[1] - A[1]), z = 4, t = [[l / z, 0], [(l + w) / z, 0], [(l + w) / z, p / z], [l / z, p / z]]; M.wall(A, D, y0, y1, { ...o, lie: l }); M.quad([[...a, y0], [...b, y0], [...D, y0], [...A, y0]], t, { ...o, s: 0.5 }); M.quad([[...A, y1], [...D, y1], [...b, y1], [...a, y1]], t, { ...o, ...o.top }); if (!closed && i === 0) M.wall(a, A, y0, y1, o); if (!closed && i === m - 1) M.wall(D, b, y0, y1, o); l += w; }
}
/** a ledge along a wall from a to b (left to right as one stands before it), p deep, whose underside slopes back to the wall */
function cove(M, a, b, p, y0, y1, y2, o) {
  const w = Math.hypot(b[0] - a[0], b[1] - a[1]), x = [-(b[1] - a[1]) / w * p, (b[0] - a[0]) / w * p], A = [a[0] + x[0], a[1] + x[1]], B = [b[0] + x[0], b[1] + x[1]], t = [[0, 0], [w / 4, 0], [w / 4, p / 4], [0, p / 4]]; M.wall(A, B, y1, y2, o); M.quad([[...A, y2], [...B, y2], [...b, y2], [...a, y2]], t, { ...o, k: 'raw', c: '#c9c4b8' });
  M.quad([[...a, y0], [...b, y0], [...B, y1], [...A, y1]], t, { ...o, s: [0.8, 0.8, 0.5, 0.5] }); M.quad([[...a, y0], [...A, y1], [...A, y2], [...a, y2]], [[0, 0], [0.1, 0], [0.1, 0.1], [0, 0.1]], o); M.quad([[...B, y1], [...b, y0], [...b, y2], [...B, y2]], [[0, 0], [0.1, 0], [0.1, 0.1], [0, 0.1]], o);
}
/** an air conditioner's box outside, its grille to the way it looks */
function cooler(M, u, v, y, side = 's') { const o = { k: 'plain', c: '#cfcfc9', s: 0.9, div: 50 }, q = side === 'e' || side === 'w', a = q ? 0.15 : 0.4, b = q ? 0.4 : 0.15; M.box(u - a, v - b, u + a, v + b, y, y + 0.58, o); const H = { at: (s, d) => (side === 's' ? [u - 0.4 + s, v + 0.15 - d] : side === 'n' ? [u + 0.4 - s, v - 0.15 + d] : side === 'e' ? [u + 0.15 - d, v + 0.4 - s] : [u - 0.15 + d, v - 0.4 + s]) }; M.pane(H.at, 0.06, 0.6, y + 0.05, y + 0.53, -0.006, 12, { g: 0 }); }

export function school(M, X, stage) {
  const n = step(stage), r = dice(815), late = n >= 5, wall = { k: 'stucco', c: CREAM }, ledge = { k: 'stucco', c: LEDGE };
  front(M, r, wall, { k: 'stucco', c: late ? '#9fb3c4' : CREAM }, ledge, n); sides(M, r, wall, ledge); block(M, r, wall, ledge);
  // the cornice, round all but the block of the stair; a little step over the ground floor, a deeper ledge under the third
  const edge = { ...ledge, top: { k: 'raw', c: '#c9c4b8', s: 1 } }; rim(M, [[BLOCK.u0, N], [0, N], [0, 0], [E, 0], [E, B + C], [E - C, B], [W + C, B], [W, B + C], [W, BLOCK.v0]], 0.6, TOP, EDGE, edge);
  rim(M, [[E, -17.2], [E, B + C], [E - C, B], [W + C, B], [W, B + C], [W, BLOCK.v0]], 0.45, 8.93, 9.11, ledge); for (const [a, b] of [[BLOCK.u0, 8.3], [4.2, 0.6]]) cove(M, [a, N], [b, N], 0.45, 8.62, 9.1, 9.25, ledge); rim(M, [[E, 0], [E, B + C], [E - C, B], [W + C, B], [W, B + C], [W, BLOCK.v0]], 0.09, 4.53, 4.7, ledge); rim(M, [[BLOCK.u0, N], [0, N], [0, 0]], 0.09, 4.53, 4.7, ledge);
  roof(M, X, n, r); wing(M, n, r); tower(M, r, n); porch(M, X, n); yard(M, X, n, r); lane(M, X, n, r); behind(M, X, n, r); escape(M); back(M, n, r); if (n >= 3) cafe(M, r);
}

/* ── the front: ten pieces between columns 6.94 m apart. Three stand out and are plain: the west end, the seventh, the corner on the lane; the others lie back between their piers ── */
function front(M, r, wall, bay, ledge, n) {
  const ROW = [[Y, 4.35], [4.35, 8.95], [8.95, TOP]], LOW = [1.9, 3.96], MID = [5.92, 8.12], HIGH = [9.99, 12.17], pair = q => [['pair', 2.15, 0.59, ...q], ['pair', 5.18, 0.59, ...q]];
  for (const [u0, u1, f, list] of [[0, 7.69, 0.12, [LOW, MID, HIGH].map(pair)], [41.6, 49.41, 0.12, [LOW, MID, HIGH].map(q => [['main', 3.78, 1.135, ...q]])], [62.28, E, 0, [[2.0, 4.1], [6.35, 8.58], [10.65, 12.69]].map(q => [['thin', 3.94, 0.695, ...q]])]])
    ROW.forEach(([y0, y1], q) => { pierced(M, r, [u0, f], [u1, f], y0, y1, list[q], { ...wall, lie: u0 }); if (f) { M.wall([u0, 0], [u0, f], y0, y1, wall); M.wall([u1, f], [u1, 0], y0, y1, wall); } });
  for (const k of [1, 2, 3, 4, 5, 7, 8]) {
    const a = k === 1 ? 7.69 : k === 7 ? 49.41 : ax(k) + 0.29, b = k === 5 ? 41.6 : k === 8 ? 62.28 : ax(k + 1) - 0.29, c = ax(k) + 3.47 - a, sides = (d, y0, y1) => { M.wall([a, 0], [a, d], y0, y1, { ...wall, s: 0.85 }); M.wall([b, d], [b, 0], y0, y1, { ...wall, s: 0.85 }); }, down = (v0, v1, y) => M.flat(a, v0, b, v1, y, { ...ledge, s: 0.5, down: true });
    if (k !== 4) { const lo = k === 5 ? PORCH.u1 + 0.35 - a : c - 2.15, hi = k === 3 ? PORCH.u0 - 0.35 - a : c + 2.15; pierced(M, r, [a, -0.3], [b, -0.3], Y, 4.35, [['big', (lo + hi) / 2, (hi - lo) / 2, 1.12, 3.96]], { ...bay, lie: a }, { burn: k === 3 || k === 5 ? 0.12 : undefined }); sides(-0.3, Y, 4.35); down(-0.3, -0.22, 4.35); }
    pierced(M, r, [a, -0.22], [b, -0.22], 4.35, 8.8, [['trio', c, 0, ...MID]], { ...bay, lie: a }); sides(-0.22, 4.35, 9.53);
    // under the third floor a deep ledge whose underside slopes; the bay next to the corner has none
    if (k === 8) down(-0.22, -0.12, 8.8); else { M.box(a, -0.22, b, 0.15, 9.09, 9.53, { ...ledge, not: 'nb' }); M.quad([[a, -0.22, 8.8], [b, -0.22, 8.8], [b, 0.15, 9.09], [a, 0.15, 9.09]], [[a / 4, 0], [b / 4, 0], [b / 4, 0.12], [a / 4, 0.12]], { ...ledge, s: 0.55 }); }
    pierced(M, r, [a, -0.12], [b, -0.12], k === 8 ? 8.8 : 9.53, TOP, [['trio', c, 0, ...HIGH]], { ...bay, lie: a }); sides(-0.12, 9.53, TOP);
  }
  for (const k of [2, 3, 4, 5, 8]) M.wall([ax(k) - 0.29, 0], [ax(k) + 0.29, 0], Y, TOP, { ...wall, lie: ax(k) });
  for (const u of [7.81, 49.3, 62.4]) M.post(u, u > 60 ? 0.07 : 0.2, 0.2, TOP, 0.055, { k: 'plain', c: '#d8cfb6' }, 6);                                                        // (rain pipes)
}
/* ── its other sides, left to right as one goes round it from the lane ── */
function sides(M, r, wall, ledge) {
  const ROW = [[Y, 4.6], [4.6, 8.95], [8.95, TOP]], SILL = [[1.86, 4.0], [5.92, 8.12], [9.99, 12.17]], go = (a, b, f, lie = 0) => ROW.forEach(([y0, y1], q) => pierced(M, r, a, b, y0, y1, f(q, ...SILL[q]), { ...wall, lie })), trios = (...c) => (q, s, h) => c.map(x => ['trio', x, 0, s, h]);
  // the lane's: a stair's narrow windows by the corner, two slits, then groups of three
  go([E, 0], [E, B + C], (q, s, h) => [['thin', 2.74, 0.72, [2.0, 6.35, 10.65][q], [4.1, 8.58, 12.69][q]], ['low', 6.68, 0.42, [3.25, 7.6, 11.68][q], [3.74, 8.1, 12.17][q]], ['low', 15.8, 0.73, [3.35, 7.7, 11.78][q], [3.84, 8.2, 12.27][q]], ...trios(20.15, 25.1, 31.6, 36.4)(q, s, h)], 3);
  for (const [v, w] of [[-17.4, 0.4], [-28.3, 0.34]]) M.box(E, v - w / 2, E + 0.1, v + w / 2, Y, TOP, { ...wall, not: 'wtb' }); for (const [v, y] of [[-22.6, 9.11], [-30.8, 9.11], [-35.6, 9.11], [-39.4, 9.11], [-22.7, 4.8], [-34, 4.8]]) cooler(M, E + 0.27, v, y + 0.02, 'e');
  // the wing's cut corner, its back, the other cut corner, its piece of wall to the yard: the way out from the stair, the passage's windows
  go([E, B + C], [E - C, B], trios(C * Math.SQRT1_2), 1); go([E - C, B], [W + C, B], trios(3, 9, 15, 21), 2); go([W + C, B], [W, B + C], (q, s, h) => [['main', C * Math.SQRT1_2, 1.3, s, h]], 5);
  go([W, B + C], [W, BLOCK.v0], (q, s, h) => (q ? [['main', 1.95, 1.3, s, h - 0.35]] : [['door', 4.4, 0.8, F[0], 3.88]]), 7); for (const [u, y] of [[62.1, 9.13], [56, 9.13], [50.1, 4.9], [44, 9.13]]) cooler(M, u, B - 0.27, y, 'n');
  // the main house's back, where the block leaves it free: the front's bays again, two doors on the steel stair; its west end
  go([BLOCK.u0, N], [0, N], (q, s, h) => [...trios(4.46, 11.4, 18.34)(q, s, h), ...(q ? [['exit', 24.5, 0.48, F[q] + 0.02, h]] : [])], 4); for (const k of [1, 2, 3, 4]) M.box(ax(k) - 0.35, N - 0.1, ax(k) + 0.3, N, Y, TOP, { ...wall, not: 'stb' }); M.box(0, N - 0.1, 0.5, N, Y, TOP, { ...wall, not: 'swtb' }); M.post(0.57, N - 0.07, 0.2, TOP, 0.05, { k: 'plain', c: '#d8cfb6' }, 6); for (const [u, y] of [[8.95, 9.26], [13, 9.26], [19.9, 9.26], [21.9, 9.26], [26.7, 9.26], [15, 4.9]]) cooler(M, u, N - 0.27, y, 'n');
  go([0, N], [0, 0], (q, s, h) => [0, 1, 2, 3].map(k => ['main', 3.65 + 7.23 * k, 1.0, s, h]), 6);
}
/* ── the stair's block: a window to every turn of the stair, a tank of steel on its roof ── */
function block(M, r, wall, ledge) {
  const { u0, u1, v0, v1, top } = BLOCK, up = 18.9; pierced(M, r, [u1, v0], [u0, v0], Y, top, [0, 1, 2, 3].map(k => ['main', 3.15, 0.82, 2.32 + 4.06 * k, 4.24 + 4.06 * k]), { ...wall, lie: 2 });
  M.wall([u0, v0], [u0, N], Y, top, { ...wall, lie: 5 }); M.wall([u0, N], [u0, v1], T, top, { ...wall, lie: 11 }); M.wall([u0, v1], [u1, v1], T, top, { ...wall, lie: 1 }); M.wall([u1, v1], [u1, v0], T, top, { ...wall, lie: 3 }); for (const y of [4.53, 8.93, TOP]) M.beam([u1, v0 - 0.04, y + 0.09], [u0, v0 - 0.04, y + 0.09], 0.08, ledge, 0.16);
  const In = [[u0 + 0.2, v0 + 0.2], [u1 - 0.2, v0 + 0.2], [u1 - 0.2, v1 - 0.2], [u0 + 0.2, v1 - 0.2]]; for (let i = 0; i < 4; i++) { const a = In[i], b = In[(i + 1) % 4]; M.wall(a, b, up, top, { ...wall, lie: i }); } M.flat(u0 + 0.2, v0 + 0.2, u1 - 0.2, v1 - 0.2, up, { k: 'concrete', c: '#d3cdc1', s: 0.85 });
  for (const [a, b] of [[[u0, v0 + 0.1], [u1, v0 + 0.1]], [[u0, v1 - 0.1], [u1, v1 - 0.1]], [[u0 + 0.1, v0], [u0 + 0.1, v1]], [[u1 - 0.1, v0], [u1 - 0.1, v1]]]) M.beam([...a, top + 0.02], [...b, top + 0.02], 0.26, { ...ledge, ends: true }, 0.08);
  // the tank: a drum on its side
  const y = 19.75, v = -32.8, q = 0.56, k = 12, st = { k: 'plain', c: '#dfe4e6', div: 50 }, at = i => [v + Math.cos(i * 2 * Math.PI / k) * q, y + Math.sin(i * 2 * Math.PI / k) * q]; for (let i = 0; i < k; i++) { const [a, c] = at(i), [b, d] = at(i + 1); M.quad([[31.2, b, d], [31.2, a, c], [34.2, a, c], [34.2, b, d]], [[0, 0], [0.2, 0], [0.2, 1], [0, 1]], { ...st, s: 0.8 + 0.2 * Math.sin((i + 0.5) * 2 * Math.PI / k) }); for (const [u, p, t] of [[34.2, [a, c], [b, d]], [31.2, [b, d], [a, c]]]) M.quad([[u, v, y], [u, ...p], [u, ...t], [u, v, y]], [[0, 0], [0.2, 0], [0.2, 0.2], [0, 0.2]], { ...st, s: 0.8 }); } for (const u of [31.8, 33.6]) M.box(u - 0.06, v - 0.45, u + 0.06, v + 0.45, up, y - 0.3, { k: 'plain', c: '#7d8488', not: 'b' });
}

function tower(M, r, n) {
  const x0 = 62.83, v = -5.5, y1 = 19.46, w = { k: 'stucco', c: CREAM }; pierced(M, r, [x0, 0], [E, 0], T, y1, [['thin', 3.39, 0.695, 14.67, 16.97]], { ...w, lie: 1 }); pierced(M, r, [E, 0], [E, v], T, y1, [['thin', 2.74, 0.72, 14.67, 16.87]], { ...w, lie: 5 }); M.wall([E, v], [x0, v], T, y1, w); M.wall([x0, v], [x0, 0], T, y1, w);
  for (const [a, c] of [[[x0, 0], [E, 0]], [[E, 0], [E, v]], [[E, v], [x0, v]], [[x0, v], [x0, 0]]]) M.beam([...a, y1 + 0.02], [...c, y1 + 0.02], 0.26, { k: 'stucco', c: LEDGE, ends: true }, 0.12); M.flat(x0, v, E, 0, 18.85, { k: 'raw', c: '#cfc9bd', s: 0.8 });
  for (const u of [65.4, 67, 68.3]) { M.beam([u + 0.5, 0, y1], [u, 1.5, y1 - 0.12], 0.035, { k: 'plain', c: STEEL }); M.box(u - 0.14, 1.42, u + 0.14, 1.66, y1 - 0.24, y1 - 0.08, { k: 'plain', c: '#c9cdce', div: 9 }); }
  for (const p of [[E - 0.55, -0.5], [E - 0.3, v + 0.5]]) M.post(...p, 18.85, 22.1, 0.03, { k: 'plain', c: STEEL }, 5);
}
/* ── above the third floor: a hall under two gables side by side, the terrace before it under panes of light sheet, the canopy on the lane's side ── */
function roof(M, X, n, r) {
  const blue = { k: 'sheet', c: ['#4a6fae', '#5b86cf', '#5479c2', '#54719f', '#54719f', '#54719f'][n], turn: true }, un = { c: '#7f93b4', s: 0.28 }, st = { k: 'plain', c: '#6c7f9c' }, lid = (a, c, d, e, o = {}) => M.slope(a, c, d, e, { ...blue, div: 8, under: un, ...o }), tarp = { k: 'plain', c: DEEP, s: 0.75 }, sheet = { k: 'sheet', c: '#c4ccd0', s: 0.8 };
  M.flat(0, N, E, 0, T, { k: 'concrete', c: '#cfc9bd', s: 0.6 });
  const H = [[-8.5, 15.8], [-14, 17.85], [-19.6, 15.6], [-24.3, 17.8], [-29, 15.8]], a = 8, b = 62, e = 0.4; for (let i = 0; i < 4; i++) { const [v0, h0] = H[i], [v1, h1] = H[i + 1], t = [[0, 0], [3, 0], [3, 1.2], [0, 1.2]]; M.quad([[a, v1, T], [a, v0, T], [a, v0, h0], [a, v1, h1]], t, sheet); M.quad([[b, v0, T], [b, v1, T], [b, v1, h1], [b, v0, h0]], t, sheet); }
  { const G = M.holed([a, -8.5], [b, -8.5], T, 15.8, [], sheet); for (let k = 0; k < 11; k++) M.pane(G.at, 1 + k * 4.85, 4.7 + k * 4.85, 14.3, 15.6, -0.02, 5, { s: 0.6 }); } M.wall([BLOCK.u0, N], [a, N], T, 15.8, sheet);
  lid([a - e, -8.2, 15.7], [b + e, -8.2, 15.7], [b + e, -14, 17.9], [a - e, -14, 17.9]); lid([b + e, -19.6, 15.65], [a - e, -19.6, 15.65], [a - e, -14, 17.9], [b + e, -14, 17.9], { c: '#46699f' }); lid([a - e, -19.6, 15.65], [b + e, -19.6, 15.65], [b + e, -24.3, 17.85], [a - e, -24.3, 17.85]); lid([b + e, -29.4, 15.65], [a - e, -29.4, 15.65], [a - e, -24.3, 17.85], [b + e, -24.3, 17.85], { c: '#46699f' }); M.beam([a - e, -19.6, 15.71], [b + e, -19.6, 15.71], 0.34, { k: 'plain', c: '#3d5679', s: 0.6 }, 0.05);
  // the terrace on the street: in the first year under the same blue, from 2009 on under light panes in steel
  const P = [7.9, 15, 23.8, 33.7, 43.7, 52.8, 62.1]; if (n === 0) lid([a - e, 0.25, 13.8], [b + e, 0.25, 13.8], [b + e, -8.6, 15.8], [a - e, -8.6, 15.8]); else for (let k = 0; k < 6; k++) M.slope([P[k] + 0.12, 0.25, 13.8], [P[k + 1] - 0.12, 0.25, 13.8], [P[k + 1] - 0.12, -8.6, 15.8], [P[k] + 0.12, -8.6, 15.8], { k: 'sheet', c: '#a9c4de', turn: true, div: 9, under: { c: '#c9dcec', s: 0.62 } });
  for (const u of P) { M.beam([u, 0.25, 13.77], [u, -8.6, 15.77], 0.12, st); M.post(u, 0.05, T, 13.8, 0.05, st, 6); }
  // the canopy over the lane's side: sheet, and open slats beside the tower; behind it blue cloth, glass, a grey wall; concrete boxes along the edge, coolers
  const c0 = -5.6, c1 = -14.7, c2 = -28.2, x = 65.9, X1 = 71, y0 = 18.2, fall = u => y0 - (u - b - e) * 0.052; lid([X1, c1, fall(X1)], [X1, c2, fall(X1)], [b + e, c2, y0], [b + e, c1, y0]); lid([x, c0, fall(x)], [x, c1, fall(x)], [b + e, c1, y0], [b + e, c0, y0]); for (let v = c0 - 0.4; v > c1; v -= 0.62) M.beam([x, v, fall(x)], [X1 - 0.1, v, fall(X1)], 0.07, { k: 'plain', c: '#7d8fb0' }, 0.04); for (const u of [67.6, 69.3]) M.beam([u, c0, fall(u) - 0.03], [u, c1, fall(u) - 0.03], 0.07, st);
  for (const v of [-5.8, -9.9, -13.8, -18.2, -22.5, -28]) { M.post(70.3, v, T, fall(70.3) - 0.03, 0.06, st, 6); M.beam([b + e, v, y0 - 0.1], [70.95, v, fall(70.95) - 0.1], 0.09, st); } M.beam([70.95, c0, fall(X1) - 0.05], [70.95, c2, fall(X1) - 0.05], 0.12, { k: 'plain', c: '#3f4a86' }, 0.16); M.beam([70.3, c0, 14.65], [70.3, c1, 14.65], 0.05, st);
  M.wall([65.8, c0], [65.8, -17.1], T, 17.95, tarp); M.wall([65.8, -17.1], [65.8, -22.5], T, 17.95, { k: 'plain', c: '#c9cfcd', s: 0.7 }); { const G = (s, d) => [65.8 - d, -17.1 - s]; for (let k = 0; k < 3; k++) M.pane(G, 0.2 + k * 1.75, 1.75 + k * 1.75, 14.1, 17.1, -0.02, 5, { s: 0.7 }); } M.wall([65.8, -22.5], [65.8, c2], T, 17.95, { k: 'plain', c: '#aeb5a8', s: 0.55 });
  for (const v of [-8.2, -9.75]) { M.box(68.9, v - 0.47, 69.8, v + 0.47, 14.2, 15.2, { k: 'plain', c: '#d3d2cb', not: 'b', div: 9 }); M.pane((s, d) => [69.8 - d, v + 0.47 - s], 0.1, 0.84, 14.28, 15.12, -0.01, 12, { g: 0 }); } for (let v = c1 - 0.7; v > c2; v -= 1.3) M.box(69.6, v - 0.55, 70.2, v + 0.55, T, 14.6, { k: 'raw', c: '#c9c3b6', not: 'b', div: 9 });
}
/* ── the wing's fourth storey: walls of its own a little behind the edge, one long roof whose ridge runs along it, its corners cut like the house's ── */
function wing(M, n, r) {
  const w = { k: 'stucco', c: CREAM }, blue = { k: 'sheet', c: ['#4a6fae', '#5b86cf', '#5479c2', '#54719f', '#54719f', '#54719f'][n], turn: true, div: 8, under: { c: '#7f93b4', s: 0.28 } }, V = -36.8, H = 19.2, h0 = 17.85, e1 = E - 0.55, w1 = W + 0.5, b1 = B + 0.6, c = C - 0.25, top = v => (v > V ? H + (V - v) * (H - h0) / 8.7 : H - (V - v) * 0.158), len = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]) / 4, up = (a, b, y0, y1, o = w) => M.quad([[...a, T], [...b, T], [...b, y1], [...a, y0]], [[0, 0], [len(a, b), 0], [len(a, b), 1.1], [0, 1.1]], o);
  M.wall([W, -28.3], [e1, -28.3], T, h0, w); M.floor([W, -28.3, W, B + C, W + C, B, E - C, B, E, B + C, E, -28.3], T, { k: 'concrete', c: '#cfc9bd', s: 0.6 });
  // to the lane: cream below, blue sheet above it up to the roof, the line between them falling to the north
  const z1 = B + C + 0.25, L = v => 17.6 - (-28.3 - v) * 0.12; for (const [v0, v1] of [[-28.3, V], [V, z1]]) { up([e1, v0], [e1, v1], L(v0), L(v1)); M.quad([[e1, v0, L(v0)], [e1, v1, L(v1)], [e1, v1, top(v1) - 0.05], [e1, v0, top(v0) - 0.05]], [[0, 0], [4, 0], [4, 1.2], [0, 1.2]], { k: 'sheet', c: '#41609a', s: 0.8 }); }
  const F0 = { at: (s, d) => [e1 - d, -28.3 - s] }; flatWin(M, F0, 2.6, 4.7, 14.6, 17.1, 'main', r); flatWin(M, F0, 7.4, 8.9, 14.6, 16.4, 'pair', r);
  const q = [e1, b1 + c], p = [e1 - c, b1], s = [w1 + c, b1], t = [w1, b1 + c]; up(q, p, top(q[1]) - 0.05, top(p[1]) - 0.05); up(p, s, top(b1) - 0.05, top(b1) - 0.05); up(s, t, top(b1) - 0.05, top(t[1]) - 0.05); up(t, [w1, V], top(t[1]) - 0.05, H - 0.05); up([w1, V], [w1, BLOCK.v0], H - 0.05, top(BLOCK.v0) - 0.05);
  { const G = { at: (x, d) => [p[0] - x, b1 + d] }; for (const m of [3, 9, 15, 21]) flatWin(M, G, m - 1.2, m + 1.2, 14.6, 16.5, 'main', r); }
  const x1 = E + 0.35, x0 = W, z = B - 0.4; M.slope([x0, -28.1, h0], [x1, -28.1, h0], [x1, V, H], [x0, V, H], blue); const n1 = { ...blue, c: '#46699f' }, lo = [E - C, z, top(z)], hi = [x1, B + C - 0.1, top(B + C - 0.1)], lw = [W + C, z, top(z)], hw = [x0, B + C - 0.1, top(B + C - 0.1)]; M.slope(lo, lw, [lw[0], V, H], [lo[0], V, H], n1); M.slope(hi, lo, [lo[0], V, H], [x1, V, H], n1); M.slope(lw, hw, [x0, V, H], [lw[0], V, H], n1);
}
function porch(M, X, n) {
  const { u0, u1, o0, o1, face: f, back: k, floor: y, head: h, door } = PORCH, P = { k: 'plain' }, orange = { ...P, c: '#dd4f22' }, green = { ...P, c: '#1f7a3e' }, blue = { ...P, c: '#33539b' }, dark = { ...P, c: '#17351f', s: 0.35 }, seam = (a, c) => M.beam(a, c, 0.014, { ...P, c: '#7a2c14', s: 0.7 }, 0.01), top = 5.25, band = 0.55, m = (o1 - o0 + 0.7) / 5;
  // its face, from outside in: a blue band with white ticks, orange panels, a green edge
  for (const [a, c, s] of [[u0, u0 + band, 1], [u1 - band, u1, -1]]) { M.wall([a, f], [c, f], Y, top, { ...blue, div: 2 }); for (let q = 0, z = 0.55; z < 4.9; z += 0.21, q++) { const w = q % 5 === 0 ? 0.62 : q % 5 === 2 ? 0.42 : 0.26; M.beam([s > 0 ? c - 0.12 : a + 0.12, f + 0.012, z], [s > 0 ? c + w : a - w, f + 0.012, z], 0.012, { ...P, c: '#efeee9' }, 0.05); } }
  M.wall([u0 + band, f], [u1 - band, f], 4.95, top, blue); for (const [a, c] of [[u0 + band, o0 - 0.35], [o1 + 0.35, u1 - band]]) { M.wall([a, f], [c, f], Y, 4.95, { ...orange, div: 1.5 }); for (let z = 0.8; z < 4.9; z += 0.68) seam([a, f + 0.004, z], [c, f + 0.004, z]); } M.wall([o0 - 0.35, f], [o1 + 0.35, f], h + 0.3, 4.95, orange); for (let q = 1; q < 5; q++) seam([o0 - 0.35 + q * m, f + 0.004, h + 0.3], [o0 - 0.35 + q * m, f + 0.004, 4.95]);
  for (const [a, c] of [[o0 - 0.35, o0], [o1, o1 + 0.35]]) M.wall([a, f], [c, f], Y, h + 0.3, green); M.wall([o0, f], [o1, f], h, h + 0.3, green); M.flat(u0, -0.3, u1, f, top, { k: 'raw', c: '#c8c3b7' }); M.wall([u0, -0.3], [u0, f], Y, top, blue); M.wall([u1, f], [u1, -0.3], Y, top, blue);
  // the deep of it: green panels, a dark ceiling, the white frame round the glass of the door
  M.quad([[o0, f, y], [o0, k, y], [o0, k, h], [o0, f, h]], [[0, 0], [1.2, 0], [1.2, 1.2], [0, 1.2]], { ...green, s: [0.8, 0.34, 0.3, 0.62], div: 1.2 }); M.quad([[o1, k, y], [o1, f, y], [o1, f, h], [o1, k, h]], [[0, 0], [1.2, 0], [1.2, 1.2], [0, 1.2]], { ...green, s: [0.34, 0.8, 0.62, 0.3], div: 1.2 });
  for (const u of [o0 + 0.006, o1 - 0.006]) { for (let z = y + 0.85; z < h; z += 0.85) M.beam([u, f, z], [u, k, z], 0.012, { ...P, c: '#0e3d1e', s: 0.5 }, 0.012); for (let v = f - 1.2; v > k; v -= 1.2) M.beam([u, v, y], [u, v, h], 0.012, { ...P, c: '#0e3d1e', s: 0.5 }, 0.012); }
  M.flat(o0, k, o1, f, h, { ...dark, down: true, div: 1.5 }); M.flat(o0, k, o1, f, y, { k: 'granite', c: '#efe6df', s: 0.62, div: 1.2 }); M.wall([o0, k], [o1, k], y, h, { ...green, s: 0.32, div: 1.5 });
  const [d0, d1] = door, w = 0.42, q = k + 0.5, white = { k: 'plain', c: '#cfd2d2', s: 0.55 }; M.box(d0 - w, k, d0, q, y, 3.75, { ...white, not: 'nb' }); M.box(d1, k, d1 + w, q, y, 3.75, { ...white, not: 'nb' }); M.box(d0, k, d1, q, 3.35, 3.75, { ...white, not: 'n', foot: { s: 0.4 } }); M.beam([(d0 + d1) / 2 - 0.5, q + 0.01, 3.55], [(d0 + d1) / 2 + 0.5, q + 0.01, 3.55], 0.03, { k: 'plain', c: '#5d6a70' }, 0.12);
  { const H = { at: (s, d) => [d0 + s, k + 0.12 - d] }, W = d1 - d0; M.pane(H.at, 0, W, y, 3.35, 0, 3, { big: true, s: 0.5, b: 0.10 }); for (const s of [0.03, W * 0.25, W * 0.5 - 0.03, W * 0.5 + 0.03, W * 0.75, W - 0.03]) M.beam([...H.at(s, -0.03), y], [...H.at(s, -0.03), 3.35], 0.05, { k: 'plain', c: '#b9bdbd', s: 0.5 }); M.beam([...H.at(0, -0.03), y + 2.12], [...H.at(W, -0.03), y + 2.12], 0.05, { k: 'plain', c: '#b9bdbd', s: 0.5 }); for (const s of [W * 0.5 - 0.12, W * 0.5 + 0.12]) M.post(...H.at(s, -0.09), y + 0.75, y + 1.35, 0.016, { k: 'plain', c: '#d9dcdc', s: 0.7 }, 6); }
  // steps of red granite, a pot at either side
  for (let i = 0; i < 5; i++) { const z = y - 0.161 * (i + 1), v = f + 0.33 * i; M.wall([o0 - 0.3, v], [o1 + 0.3, v], z, z + 0.161, { k: 'granite', c: '#e9ddd6', s: 0.8 }); M.flat(o0 - 0.3, v, o1 + 0.3, v + 0.33, z, { k: 'granite', c: '#f6eee8', s: 0.92 }); } M.wall([o0 - 0.3, f + 0.33 * 5], [o1 + 0.3, f + 0.33 * 5], 0, 0.147, { k: 'granite' }); M.wall([o0 - 0.3, f], [o0 - 0.3, f + 1.65], Y, 0.79, { k: 'granite', s: 0.85 }); M.wall([o1 + 0.3, f + 1.65], [o1 + 0.3, f], Y, 0.79, { k: 'granite', s: 0.85 });
  for (const u of [o0 - 0.95, o1 + 0.95, o1 + 1.7]) pot(M, X, u, f + 0.75, 0.24, 0.95, u);
  // the canopy: frosted panes in a steel frame, which rises a little to the front
  const g0 = u0 - 0.1, g1 = u1 + 0.1, v0 = f, v1 = f + 3.1, y0 = 5.02, y1 = 5.28, at = v => y0 + (y1 - y0) * (v - v0) / (v1 - v0), st = { k: 'plain', c: '#4f5659', s: 0.8 }; M.slope([g0, v1, y1 + 0.06], [g1, v1, y1 + 0.06], [g1, v0, y0 + 0.06], [g0, v0, y0 + 0.06], { k: 'plain', c: '#c3d3d8', g: 1, div: 3, under: { c: '#e6eff2', s: 0.80 } });
  for (const v of [v0 + 0.05, v0 + 1.05, v0 + 2.05, v1]) M.beam([g0, v, at(v) - 0.05], [g1, v, at(v) - 0.05], v === v1 ? 0.09 : 0.05, st, v === v1 ? 0.24 : 0.09); for (let i = 0; i <= 6; i++) { const u = g0 + (g1 - g0) * i / 6; M.beam([u, v0, at(v0) - 0.04], [u, v1, at(v1) - 0.04], i === 0 || i === 6 ? 0.09 : 0.045, st, i % 6 === 0 ? 0.2 : 0.07); }
  for (const u of [g0 + 1.4, g1 - 1.4]) M.box(u - 0.13, v0 + 1.6, u + 0.13, v0 + 1.95, 5.3, 5.62, { k: 'plain', c: '#5b3a34', div: 9 });
}
/** a big round pot of fired clay with something green in it */
export function pot(M, X, u, v, r0, h, seed, y = Y) { M.post(u, v, y, y + 0.30 * (r0 / 0.3), r0 * 0.68, { k: 'plain', c: '#8a4638', s: 0.85 }, 10, r0); M.post(u, v, y + 0.30 * (r0 / 0.3), y + 0.35 * (r0 / 0.3), r0 * 1.12, { k: 'plain', c: '#a45a48' }, 10, r0 * 1.12); const t = y + 0.34 * (r0 / 0.3), R = []; for (let i = 0; i < 8; i++) R.push(u + Math.cos(i * Math.PI / 4) * r0 * 1.1, v + Math.sin(i * Math.PI / 4) * r0 * 1.1); M.floor(R, t, { k: 'earth', c: '#6f6152', s: 0.7 }); X.tuft(u, v, t - 0.03, h * 1.05, h, 3, seed * 2.7, { sway: false, s0: 0.6 }); X.tuft(u, v, t - 0.03, h * 0.9, h * 0.86, 3, seed * 2.7 + 0.8, { sway: false, s0: 0.55, c: '#e6efd9' }); }
/** a strip of clipped shrubs, yellow at the top */
function hedge(X, u0, u1, v0, v1, y0, y1) { const n = (u1 - u0) / 0.8; for (const [v, s] of [[v1, 0.95], [(v0 + v1) / 2, 0.7], [v0, 0.6]]) X.put([u0, v], [u1, v], y0, y1 + (v === v1 ? 0 : 0.06), 2, { nx: n, ny: 0.98, s, s0: s * 0.55, lit: 0.6 }); for (const u of [u0, u1]) X.put([u, v0], [u, v1], y0, y1, 2, { nx: (v1 - v0) / 0.8, s0: 0.5 }); X.level(u0, v0, u1, v1, y1 - 0.05, 2, { nx: n, ny: (v1 - v0) / 0.8 }); }

function yard(M, X, n, r) {
  // under the windows a low kerb, shrubs behind it; two long roofs for the motorbikes, on posts whose arms bend over (the keeper's box and the coffee house cut them short later)
  for (const [a, c] of [[n >= 3 ? 8.4 : 0.3, 26.1], [36.6, 70.1]]) { M.box(a, 1.42, c, 1.54, Y, 0.30, { k: 'raw', c: '#cfcabf', not: 'bn', div: 9 }); M.flat(a, -0.3, c, 1.42, 0.2, { k: 'earth', c: '#b7a48d', s: 0.75 }); hedge(X, a + 0.1, c - 0.1, 0.5, 1.3, 0.2, 0.98); }
  const lead = { k: 'plain', c: '#6b7276' }; for (const [a, c] of [[n >= 3 ? 9.2 : 2, 27.8], [37.8, n >= 3 ? 66.2 : 70.8]]) {
    M.slope([a, 9.2, 3.02], [c, 9.2, 3.02], [c, 2.9, 3.42], [a, 2.9, 3.42], { k: 'sheet', c: n >= 2 ? '#6d7f7c' : '#8d9496', turn: true, div: 6, under: { c: '#b9c0c2', s: 0.30 } }); M.beam([a, 9.2, 2.99], [c, 9.2, 2.99], 0.07, lead); M.beam([a, 2.9, 3.39], [c, 2.9, 3.39], 0.07, lead); M.beam([a, 5.9, 3.17], [c, 5.9, 3.17], 0.05, lead);
    const m = Math.round((c - a) / 4.6); for (let i = 0; i <= m; i++) { const u = a + 0.3 + (c - a - 0.6) * i / m; M.post(u, 8.2, Y, 3.05, 0.05, lead, 7); let p = [u, 8.2, 2.1]; for (const [v, y] of [[8.0, 2.55], [7.4, 2.88], [6.4, 3.06], [5.0, 3.2], [3.0, 3.36]]) { const q = [u, v, y]; M.beam(p, q, 0.045, lead); p = q; } M.beam([u, 8.2, 2.4], [u, 9.15, 2.98], 0.04, lead); }
  }
}
/* ── the lane on the east: a bed of shrubs and palms under the wall, the way itself, the neighbour's wall on its plinth of brick, and his sheds behind it ── */
function lane(M, X, n, r) {
  const way = n >= 3 ? { k: 'asphalt', c: '#c9c9c6', div: 5 } : { k: 'concrete', c: '#f2ede2', div: 5 }; M.flat(72.75, -52, 77.1, 9.5, 0.16, way); M.flat(E, -8.2, 72.75, 1.6, 0.16, { k: 'concrete', c: '#e6e0d4', div: 5, s: 0.95 });
  M.flat(E, B + C, 72.6, -8.2, 0.26, { k: 'earth', c: '#a99680', s: 0.8 }); M.box(72.6, B + C, 72.75, -8.2, 0.12, 0.36, { k: 'brick', c: '#d99a86', not: 'b', div: 8 }); M.box(E, -8.2, 72.75, -8.05, 0.12, 0.36, { k: 'brick', c: '#d99a86', not: 'b' });
  for (let v = -9; v > B + C + 0.6; v -= 0.95) { const q = r(); X.tuft(E + 0.7 + 0.95 * r(), v, 0.24, 1.0 + 0.5 * q, 0.7 + 0.8 * q, 3, v * 1.7, { sway: false, s0: 0.5, c: q > 0.6 ? '#e6efd9' : '#ffffff' }); }
  const a = n >= 3 ? 4.2 : -9.3, c = -46, P = 77.2, cw = { k: 'stucco', c: '#e6dfc4' }, tin = n === 0 ? '#7d6a68' : '#a34842'; M.wall([P, -52], [P, 5.4], 0.1, 2.35, { ...cw, lie: 2 }); M.wall([P - 0.06, -52], [P - 0.06, 5.4], 0.1, 0.72, { k: 'brick', c: '#c98a70' }); M.beam([P - 0.03, -52, 0.74], [P - 0.03, 5.4, 0.74], 0.1, { k: 'brick', c: '#c98a70' }, 0.05); M.wall([P + 0.16, 5.4], [P + 0.16, -52], 0.1, 2.35, cw); M.box(P - 0.05, -52, P + 0.21, 5.4, 2.35, 2.45, { k: 'raw', c: '#cfc8b8', not: 'b' }); for (let v = 4.6; v > -52; v -= 2.7) M.box(P - 0.07, v - 0.15, P, v + 0.15, 0.72, 2.35, { ...cw, c: '#efeadb', not: 'etb' });
  // (his sheds: their sides of rusty sheet over the wall, low roofs that fall away from the lane)
  const rust = { k: 'sheet', c: RUST, s: 0.85 }; for (const [v0, v1, h, t] of [[c, a, 4.1, tin], [-62, c, 4.0, '#56806f']]) { M.wall([P + 0.5, v0], [P + 0.5, v1], 0.1, h, rust); M.wall([P + 0.5, v1], [89.4, v1], 0.1, 2.9, rust); M.wall([89.4, v1], [89.4, v0], 0.1, 2.8, rust); M.wall([89.4, v0], [P + 0.5, v0], 0.1, 2.9, rust); M.slope([89.7, v1 + 0.3, 2.75], [89.7, v0, 2.75], [P + 0.3, v0, h + 0.1], [P + 0.3, v1 + 0.3, h + 0.1], { k: 'sheet', c: t, div: 6 }); M.quad([[P + 0.5, v1 + 0.02, 2.8], [89.4, v1 + 0.02, 2.8], [89.4, v1 + 0.02, 2.82], [P + 0.5, v1 + 0.02, h]], [[0, 0], [6, 0], [6, 0.1], [0, 0.7]], rust); }
  if (n >= 3) {                                                                    // a pillar at the mouth, across from it the keeper's box
    M.box(P - 0.45, 5.4, P + 0.5, 6.4, 0.1, 3.0, { k: 'stucco', c: '#b9cdd2', not: 'b' }); M.box(P - 0.6, 5.25, P + 0.65, 6.55, 3.0, 3.18, { k: 'raw', c: '#d8d4c8' });
    M.box(67.4, 3.7, 70, 6.3, 0.14, 2.75, { k: 'plain', c: '#e4e6e4', not: 'b' }); M.box(66.9, 3.2, 70.6, 6.8, 2.75, 3.02, { k: 'plain', c: '#eceeec', foot: { s: 0.5 } }); const H = { at: (s, d) => [67.4 + s, 6.3 - d] }, G = { at: (s, d) => [70 - d, 6.3 - s] }; M.pane(H.at, 0.35, 2.2, 1.05, 2.2, -0.02, 7); M.pane(G.at, 0.35, 2.2, 1.05, 2.2, -0.02, 7);
  }
}
/* ── behind: the long shed askew along the garden's wall, the roof over the motorbikes on one row of posts, the bed before it, the steps to the stair's door ── */
/** the old shed had two slopes, a low one to the yard and a short one to the wall; the later ones fall to the wall in one */
function shed(M, X, n, r) {
  const Q = SHED(n), { at, knees: K, deep, len } = Q, two = n < 3, hi = two ? 3.32 : 3.4, top = 3.96, R = 0.65, P = (s, d, y) => [...at(s, d), y], h = (s, d) => { const t = d / deep(s); return !two ? hi - 0.085 * d : t < R ? hi + (top - hi) * t / R : top + (3.15 - top) * (t - R) / (1 - R); };
  const brown = { k: 'plain', c: '#80574a', s: 0.75 }, dull = { k: 'plain', c: '#9a8468', s: 0.7 }, skin = { k: 'sheet', c: n >= 2 ? '#a34842' : '#8a5450', div: 6 }, low = { k: 'sheet', c: '#c3cacd', s: 0.30, up: true, div: 6 }, edge = { k: 'plain', c: RUST, div: 8 }, wall = { k: 'stucco', c: '#e2dabd', s: 0.8 };
  /** one slope between two stations, from the way d up to the way e: above its sheet, below what the ground throws up on it */
  const lid = (a, b, d, e) => { const q = (s, w, l) => P(s, w(s), h(s, w(s)) - l); M.slope(q(a, d, 0), q(b, d, 0), q(b, e, 0), q(a, e, 0), skin); M.slope(q(b, d, 0.09), q(a, d, 0.09), q(a, e, 0.09), q(b, e, 0.09), low); }, nought = () => 0, ridge = k => R * deep(k), back = k => deep(k) + 0.2;
  for (let i = 0; i + 1 < K.length; i++) {
    const a = K[i], b = K[i + 1], along = (d, y, w, o, v = w) => M.beam(P(a, d(a), y(a)), P(b, d(b), y(b)), w, o, v); M.floor([...at(a, deep(a)), ...at(b, deep(b)), ...at(b, 0.15), ...at(a, 0.15)], 0.158, { k: 'hex', s: 0.62 });
    if (two) { lid(a, b, nought, ridge); lid(b, a, back, ridge); } else lid(b, a, back, nought);
    M.wall(at(a, 0), at(b, 0), hi - 0.2, hi + 0.08, edge); M.wall(at(b, 0.07), at(a, 0.07), hi - 0.2, hi + 0.05, { ...edge, s: 0.5 }); M.quad([P(a, 0, hi + 0.08), P(b, 0, hi + 0.08), P(b, 0.07, hi + 0.08), P(a, 0.07, hi + 0.08)], [[0, 0], [4, 0], [4, 0.1], [0, 0.1]], edge);
    for (const d of two ? [() => 0.95, () => 2.4, k => ridge(k) - 0.1, k => ridge(k) + 1.3] : [() => 0.95, () => 2.2, () => 3.4]) along(d, k => h(k, d(k)) - 0.14, 0.055, brown, 0.09);
    M.wall(at(a, deep(a)), at(b, deep(b)), 0.1, 2.15, wall); M.wall(at(b, deep(b) + 0.16), at(a, deep(a) + 0.16), 0.02, 2.15, { ...wall, s: 1 }); along(k => deep(k) + 0.08, () => 2.19, 0.26, { k: 'raw', c: '#cfc8b8', ends: true }, 0.1);
    // a kerb under the eave
    const k0 = Math.max(a, Q.s(2)), k1 = Math.min(b, Q.s(43)); if (k1 > k0) M.beam(P(k0, -0.18, 0.2), P(k1, -0.18, 0.2), 0.2, { k: 'raw', c: '#cdc7bb' }, 0.16);
  }
  // posts a step in from the eave, their arms to it and inward; a second row under the ridge; rafters over both
  const gap = two ? 4.02 : (len - 0.6) / Math.round((len - 0.6) / 4), s0 = two ? (Q.s(20.7) - 0.25) % gap + 0.25 : 0.3, m = Math.floor((len - 0.2 - s0) / gap); for (let i = 0; i <= m; i++) {
    const s = s0 + i * gap, w = deep(s), rows = two ? [[0.95, 0.87, 1.4], [R * w, 1.4, 1.4]] : [[0.95, 0.87, 1.3], [3.3, 1.3, 0]];
    for (const [d, q, e] of rows) { const y = h(s, d) - 0.1, k = d < 1 ? 0.72 : 0.95; M.post(...at(s, d), 0.15, y, 0.06, brown, 7); for (const t of [-q, e]) if (t) M.beam(P(s, d, y - k), P(s, d + t, h(s, d + t) - 0.12), 0.055, dull); if (d > 1) for (const t of [-1.3, 1.3]) if (s + t > 0 && s + t < len) M.beam(P(s, d, y - 0.95), P(s + t, d, y), 0.045, dull); }
    if (two) { M.beam(P(s, 0.05, hi - 0.1), P(s, R * w, top - 0.12), 0.07, brown, 0.11); M.beam(P(s, R * w, top - 0.12), P(s, w, h(s, w) - 0.12), 0.07, brown, 0.11); } else M.beam(P(s, 0.05, hi - 0.12), P(s, w, h(s, w) - 0.12), 0.07, brown, 0.11); M.post(...at(s, w - 0.25), 0.15, h(s, w) - 0.1, 0.035, dull, 6);
    if (i % 2 === 1) for (const t of [-0.13, 0.13]) { const q = at(s + t, rows[1][0] - 0.08); M.post(...q, 1.42, 1.9, 0.075, { k: 'plain', c: '#c21f1c' }, 8); M.post(...q, 1.9, 2.0, 0.03, { k: 'plain', c: '#2b2b2b' }, 6); }                                  // (two extinguishers on every second post)
    if (i < m) { const d = rows[1][0] - 0.45, c = s + gap / 2; M.beam(P(c - 0.6, d, h(c, d) - 0.2), P(c + 0.6, d, h(c, d) - 0.2), 0.045, { k: 'plain', c: '#f4f7f7', b: 1, ends: true }); }
  }
  for (let s = 0.4; s < len; s += 2.6) M.wall(at(s - 0.14, deep(s) - 0.07), at(s + 0.14, deep(s) - 0.07), 0.1, 2.15, { ...wall, s: 0.95 });
  // pots along it, just in from the kerb
  if (two) for (let s = Q.s(Math.max(3, at(0)[0] + 0.6)); s < Q.s(42); s += 1.2 + 0.75 * r()) pot(M, X, ...at(s, 0.36 + 0.22 * r()), 0.25 + 0.15 * r(), 0.7 + 0.75 * r(), s, 0.155);
}
function behind(M, X, n, r) {
  shed(M, X, n, r);
  // the roof on one row of posts, its two edges a little higher than its middle: braces both ways, a red extinguisher on its last post
  { const a = 12.2, b = 27, v0 = -33.1, v1 = -35.2, v = -34.25, y0 = 3.84, y1 = 3.95, y = 3.68, tin = { k: 'sheet', c: n === 2 ? '#96403d' : '#6e4a44', div: 5, under: { c: '#7d6a62', s: 0.3 } }, d = { k: 'plain', c: '#55413a', s: 0.8 }, top = q => (q < v ? y + (y1 - y) * (v - q) / (v - v1) : y + (y0 - y) * (q - v) / (v0 - v));
    M.slope([a, v, y], [b, v, y], [b, v1, y1], [a, v1, y1], tin); M.slope([b, v, y], [a, v, y], [a, v0, y0], [b, v0, y0], tin); for (const q of [v0, v, v1]) M.beam([a, q, top(q) - 0.05], [b, q, top(q) - 0.05], 0.06, d);
    for (let u = a + 0.12; u < b; u += 3.65) { M.post(u, v, Y, y, 0.055, { k: 'plain', c: '#a3a7a8' }, 7); for (const q of [v0, v1]) { M.beam([u, v, y - 0.07], [u, q, top(q) - 0.07], 0.06, d); M.beam([u, v, 2.72], [u, v + (q - v) * 0.92, top(v + (q - v) * 0.92) - 0.1], 0.05, d); } } const e = a + 0.02; M.post(e, v, 1.45, 1.93, 0.08, { k: 'plain', c: '#c21f1c' }, 8); M.post(e, v, 1.93, 2.03, 0.03, { k: 'plain', c: '#2b2b2b' }, 6); }
  M.flat(9.4, -36.5, 19.2, -35.55, 0.24, { k: 'earth', c: '#a99680', s: 0.85 }); for (const [u0, v0, u1, v1] of [[9.3, -36.62, 19.3, -36.5], [9.3, -35.55, 19.3, -35.43], [9.3, -36.5, 9.42, -35.55], [19.18, -36.5, 19.3, -35.55]]) M.box(u0, v0, u1, v1, 0.12, 0.34, { k: 'brick', c: '#d99a86', not: 'b', div: 8 }); for (let u = 9.9; u < 19; u += 1.3 + 0.5 * r()) { const q = r(); X.tuft(u, -36 + 0.4 * (r() - 0.5), 0.22, 0.5 + 0.35 * q, 0.5 + 0.6 * q, 3, u * 2.3, { sway: false, s0: 0.5, c: q > 0.5 ? '#eaf3cf' : '#ffffff' }); }
  // out of the stair: a slab before its door, five steps down to the yard
  const g = { k: 'granite', c: '#d8cfc8' }; M.box(33.9, -37.9, W, BLOCK.v0, 0.05, F[0] - 0.02, { ...g, not: 'eb' }); for (let i = 0; i < 4; i++) M.box(33.9 - 0.3 * (i + 1), -37.9, 33.9 - 0.3 * i, BLOCK.v0, 0.05, F[0] - 0.02 - 0.157 * (i + 1), { ...g, not: 'eb' }); M.box(33.8, -38.05, W, -34.8, 3.92, 4.05, { k: 'stucco', c: '#d9d0b6', foot: { s: 0.5 } });
}
/** the stair of steel at the back, by the west end, as his picture of 22 April 2009 has it: four posts, a landing at every half storey, by turns at the near end and at the far one, where a door opens on it; flights side by
    side between them, the first up from the yard along the wall; over the last a step's breadth only, and from there a steep flight across, onto the roof. The posts by the wall stand a man's half higher than the outer ones */
function escape(M) {
  const s = { k: 'plain', c: '#858d92' }, grate = { ...s, c: '#6f6a66' }, u0 = 4.33, u1 = 8.38, v0 = -29.67, v1 = -32.06, L = [Y, 2.97, F[1], 7.05, F[2], 11.1], inner = [-29.75, -30.84], outer = [-31.0, -32.0], bar = (a, b, w = 0.035, h = w) => M.beam(a, b, w, s, h);
  for (const u of [u0, u1]) for (const [v, y] of [[v0, 12.05], [v1, 11.2]]) M.box(u - 0.09, v - 0.09, u + 0.09, v + 0.09, Y, y, { ...s, not: 'b', div: 9 });
  /** a flight from (ua, p) up to (ub, q) between va and vb, a rail on either side */
  const run = (ua, ub, p, q, [va, vb]) => { const N = Math.round((q - p) / 0.2); for (const v of [va, vb]) { bar([ua, v, p - 0.04], [ub, v, q - 0.08], 0.05, 0.2); bar([ua, v, p + 0.92], [ub, v, q + 0.92]); bar([ua, v, p + 0.48], [ub, v, q + 0.48], 0.025); for (const t of [0.04, 0.5, 0.96]) bar([ua + (ub - ua) * t, v, p + (q - p) * t], [ua + (ub - ua) * t, v, p + (q - p) * t + 0.92], 0.03); } for (let i = 0; i < N; i++) { const t = (i + 0.5) / N, u = ua + (ub - ua) * t, y = p + (q - p) * t; M.box(u - 0.12, Math.min(va, vb), u + 0.12, Math.max(va, vb), y, y + 0.035, { ...grate, div: 9 }); } };
  run(11.75, u1 + 0.1, L[0], L[1], inner); run(7.55, 5.85, L[1], L[2], inner); run(5.5, 7.25, L[2], L[3], outer); run(7.55, 5.85, L[3], L[4], inner); run(4.85, 6.7, L[4], L[5], outer);
  for (let k = 1; k < 5; k++) {
    const near = k % 2 === 1, y = L[k], c = near ? u1 : u0, o = { ...grate, foot: { s: 0.4 }, div: 9 }; if (near) { M.box(7.55, v1, u1, v0, y - 0.09, y, o); M.box(7.22, v1, 7.55, -30.95, y - 0.09, y, o); } else M.box(u0, v1, 5.85, N, y - 0.09, y, o);
    for (const h of [0.5, 0.95]) { bar([c, v1, y + h], [c, v0, y + h]); bar([near ? 7.5 : u0, v1, y + h], [near ? u1 : 4.85, v1, y + h]); }
  }
  // the last step's breadth, its rail, and the flight across onto the roof
  M.box(6.7, v1, 7.42, -31, 11.01, 11.1, { ...grate, foot: { s: 0.4 }, div: 9 }); for (const u of [6.73, 7.4]) bar([u, v0, 11.0], [u, v1, 11.0], 0.06, 0.17); for (const y of [11.55, 12.0]) { bar([6.73, v1, y], [7.41, v1, y]); bar([7.41, v1, y], [7.41, -31.4, y]); } for (const p of [[6.73, v1], [7.41, v1], [7.41, -31.4]]) bar([...p, 11.05], [...p, 12.0]);
  for (const u of [6.77, 7.36]) { bar([u, -31.25, 11.06], [u, -29.62, 13.3], 0.05, 0.18); bar([u, -31.4, 12.0], [u, -29.7, 14.35]); for (const t of [0.1, 0.55, 1]) bar([u, -31.25 + 1.6 * t, 11.1 + 2.2 * t], [u, -31.25 + 1.6 * t, 12.15 + 2.2 * t], 0.03); } for (let i = 1; i < 11; i++) { const v = -31.25 + 1.63 * i / 11, y = 11.08 + 2.24 * i / 11; M.box(6.77, v - 0.1, 7.36, v + 0.1, y, y + 0.03, { ...grate, div: 9 }); }
  // beams at every half storey, crossed braces outside and at both ends
  for (let k = 1; k < 6; k++) { const y = L[k] - 0.1, p = L[k - 1] - (k > 1 ? 0.1 : 0), odd = k % 2; for (const v of k < 5 ? [v0, v1] : [v1]) bar([u0, v, y], [u1, v, y], 0.08, 0.17); for (const u of [u0, u1]) bar([u, v0, y], [u, v1, y], 0.08, 0.17); bar([odd ? u0 : u1, v1, p], [odd ? u1 : u0, v1, y], 0.075); bar([u1, odd ? v1 : v0, p], [u1, odd ? v0 : v1, y], 0.075); bar([u0, odd ? v0 : v1, p], [u0, odd ? v1 : v0, y], 0.075); }
  bar([u0, v0, 11.9], [u1, v0, 11.9], 0.08, 0.17); for (const u of [u0, u1]) bar([u, v0, 11.97], [u, v1, 11.15], 0.08, 0.15);
}
/** farther back: low sheds north of the wing, the garden wall round it all */
function back(M, n, r) {
  const red = { k: 'sheet', c: n >= 2 ? '#9a3f3c' : '#84433e', div: 8 }, w = { k: 'stucco', c: '#d9cfb4' }, own = { k: 'stucco', c: '#e0d6bb' };
  /** storerooms under one roof: a door and a window to each */
  const stores = (u0, v0, u1, v1, y0, y1, o) => {
    const m = Math.round((u1 - u0) / 3.8), g = (u1 - u0) / m, a = v0 - 0.3; M.slope([u0 - 0.2, v0 + 0.35, y0], [u1 + 0.2, v0 + 0.35, y0], [u1 + 0.2, v1, y1], [u0 - 0.2, v1, y1], { ...red, ...o, under: { s: 0.3 } });
    pierced(M, r, [u0, a], [u1, a], 0.05, y0 - 0.02, Array.from({ length: m }, (_, i) => [['door', (i + 0.3) * g, 0.42, 0.18, 2.2], ['pair', (i + 0.72) * g, 0.5, 1.05, 2.15]]).flat(), { ...own, s: 0.97 }); for (const [p, q] of [[[u0, v1], [u0, a]], [[u1, a], [u1, v1]]]) M.quad([[...p, 0.05], [...q, 0.05], [...q, (q[1] === a ? y0 : y1) - 0.03], [...p, (p[1] === a ? y0 : y1) - 0.03]], [[0, 0], [2, 0], [2, 0.7], [0, 0.7]], own);
  };
  stores(51.2, -52.4, 62.9, -60.4, 2.8, 3.4, { c: '#b7d3c4' }); stores(63.4, -52.8, 70.4, -61.5, 2.7, 3.3);
  const Q = SHED(n), q = Q.at(0, Q.deep(0) + 0.1), z = Q.at(Q.len, Q.deep(Q.len) + 0.1), R = [...(n === 0 ? [] : [[0.1, N], [0.1, n < 3 ? -35.2 : -39.6], ...(n < 3 ? [] : [[q[0], q[1]]])]), q, z, [63, -62], [89.5, -63.5]].filter((p, i, A) => !i || Math.hypot(p[0] - A[i - 1][0], p[1] - A[i - 1][1]) > 0.01); for (let i = 0; i + 1 < R.length; i++) { const a = R[i], b = R[i + 1]; if (a === q && b === z) continue; M.thick(a, b, 0.16, 0.02, 2.1, { ...w, lie: i * 7 }); M.beam([...a, 2.14], [...b, 2.14], 0.24, { k: 'raw', c: '#bdb6a8', ends: true }, 0.1); }
}
/** the coffee house before the school's west end, from the summer of 2012 on: two floors of glass between slabs */
function cafe(M, r) {
  const u0 = -5.9, v0 = 1.1, u1 = 7.8, v1 = 6.6, slab = { k: 'plain', c: '#a9adae', div: 9 }; for (const [y0, y1] of [[3.7, 5.05], [7.7, 8.7]]) M.box(u0 - 0.3, v0, u1 + 0.3, v1 + 0.3, y0, y1, { ...slab, foot: { s: 0.5 } });
  for (const [y0, y1, cell] of [[0.14, 3.7, 8], [5.05, 7.7, 5]]) for (const [a, b] of [[[u0, v1], [u1, v1]], [[u1, v1], [u1, v0]], [[u0, v0], [u0, v1]]]) { const w = Math.hypot(b[0] - a[0], b[1] - a[1]), m = Math.round(w / 2.8), U = [(b[0] - a[0]) / w, (b[1] - a[1]) / w], at = (s, d) => [a[0] + U[0] * s + U[1] * d, a[1] + U[1] * s - U[0] * d]; for (let i = 0; i < m; i++) M.pane(at, w * i / m, w * (i + 1) / m, y0, y1, 0.1, cell, { s: 0.75, b: r() < 0.6 ? 0.25 : 0.1 }); for (let i = 0; i <= m; i++) { const p = at(Math.min(w - 0.12, Math.max(0.12, w * i / m)), 0.1); M.box(p[0] - 0.12, p[1] - 0.12, p[0] + 0.12, p[1] + 0.12, y0, y1, { k: 'plain', c: '#8f9496', not: 'tb', div: 9 }); } }
  for (const y of [5.5, 5.95]) { M.beam([u0, v1 + 0.2, y], [u1 + 0.2, v1 + 0.2, y], 0.04, { k: 'plain', c: '#d0d3d4' }); M.beam([u1 + 0.2, v1 + 0.2, y], [u1 + 0.2, v0, y], 0.04, { k: 'plain', c: '#d0d3d4' }); }
}

/** the motorbikes that stood there: [u, v, the way they look (radians from east to south), a throw of the dice] */
export function bikes(stage) {
  const n = step(stage), r = dice(424), B = [], one = (u, v, a, j = 0.24) => B.push([u + (r() - 0.5) * j, v + (r() - 0.5) * j, a + (r() - 0.5) * 0.16, r()]), row = (u0, u1, v, a, gap, full) => { for (let u = u0; u < u1; u += gap + 0.08 * r()) if (r() < full) one(u, v, a); }, N = -Math.PI / 2, S = Math.PI / 2, late = n >= 3;
  const f = n >= 1 ? 0.7 : 0.58; row(late ? 9.8 : 2.6, 27.2, 7.0, S, 0.68, f); row(late ? 9.8 : 2.6, 27.2, 4.5, N, 0.68, f * 0.75); row(38.4, late ? 65.6 : 70.2, 7.0, S, 0.68, f); row(38.4, late ? 65.6 : 70.2, 4.5, N, 0.68, f * 0.7);
  for (let v = -1.2; v > -7.6; v -= 0.8) if (r() < 0.7) one(71.6, v, 0.15);                                       // (by the wall at the lane's mouth)
  // behind: under the roof on its posts, before it, in the long shed against the wall and along the front
  row(19.6, 26.6, -34.1, N, 0.72, 0.8); row(12.6, 19, -33.9, S, 0.75, 0.7); row(19.4, 26.4, -37.4, N, 0.8, 0.62); if (n < 2) for (const [u, v, a] of [[10.6, -38.3, 2.6], [15.3, -38, -0.5], [17.4, -38.1, 0.3], [19.6, -39.7, 2.75], [21.9, -39.4, 2.9], [22.9, -39.5, 2.9]]) one(u, v, a, 0.1); const Q = SHED(n); for (const [t, k] of late ? [[0.72, 0.6]] : [[0.82, 0.66], [0.34, 0.5]]) for (let s = 1; s < Q.len - 1; s += 0.74 + 0.1 * r()) if (r() < k && !(late && Math.abs(s - Q.knees[2]) < 1.1)) { const w = Q.deep(s), [a, b] = Q.at(s), [c, d] = Q.at(s, 1); one(...Q.at(s, w * t), Math.atan2(d - b, c - a) + (t < 0.5 ? Math.PI : 0)); } return B;
}

/** who stood about: [u, v, the way he looks (radians clockwise from north), how, in green, how high the ground]. In the weeks of the drill all in green, by the coaches and along the fence next door; else a few before the porch and under the roofs */
export function people(stage) {
  const r = dice(99), P = [], up = ['t_arms', 't_hip', 't_call', 't_wait', 't_arms', 't_hip'], low = ['s_back', 's_phone', 's_tea'], who = a => a[Math.floor(r() * a.length)], group = (u, v, n, w, h, green, sit = 0) => { for (let i = 0; i < n; i++) { const x = u + (r() - 0.5) * w, z = v + (r() - 0.5) * h, s = r() < sit; P.push([x, z, Math.atan2(u - x, z - v) + (r() - 0.5) * 1.6, who(s ? low : up), green, 0.145]); } };
  if (drill(stage)) { group(31.4, 5.4, 16, 7, 4, true); group(24, 10.6, 7, 6, 1.8, true, 0.3); group(47, 10.8, 9, 8, 1.8, true, 0.3); group(107, 8.2, 13, 13, 1.8, true, 0.25); group(119, 8.4, 9, 10, 1.6, true, 0.3); group(76, 10.6, 8, 7, 2.4, true); }
  else { group(31.4, 6.5, 6, 7, 3.5, false); group(74.8, 3, 3, 2.4, 6, false); group(14, -40, 3, 4, 2, false); group(20, 10.4, 3, 6, 1.4, false); group(52, 10.4, 3, 7, 1.4, false); }
  return P;
}
