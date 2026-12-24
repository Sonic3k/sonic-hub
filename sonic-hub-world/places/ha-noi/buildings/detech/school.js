/* The school itself: toà nhà Detech as Trường Đại học FPT had it from 2008 on, its porch, its yard of motorbikes, the lane up its
   east side with the long shed, what lies behind it. Ten pieces of 6.2 m along the street (measured on the pictures round a
   point of October 2014 and April 2017), three storeys and a light roof over a fourth; the porch of coloured panels, the
   letters on the roof's edge, the tower at the corner, the terrace with its canopy: his pictures of autumn 2008; the lane,
   the fire escape, the shed with its braces: his of 22 April 2009. What nobody pictured (its back, its west side) is plain. */
import { drill, step } from './plan.js';
import { dice } from './mason.js';

const CREAM = '#f0ddb4', LEDGE = '#e0d0aa', WHITE = '#e6e5e0', STEEL = '#8e9498', RUST = '#7a4a3c', BLUE = '#2f5d9c', DEEP = '#27406e';
const F = [0.95, 4.95, 8.9], TOP = 12.9, U0 = 4.6, U1 = 66.6, MOD = 6.2, b = k => U0 + MOD * k, Y = 0.145;
/** the porch: from, to, its opening, how far out its face stands and how far in its back wall */
export const PORCH = { u0: 28.2, u1: 36.6, o0: 29.9, o1: 34.9, face: 1.0, back: -2.6, floor: F[0], head: 4.35, door: [31.1, 33.7] };

/** a window let into a wall (H: what holed() gave back), from s0 to s1 along it. kind: how it is divided */
const DIV = { big: [[0.25, 0.75], []], three: [[0.2, 0.5, 0.8], [0.68]], block: [[0.3, 0.7], [0.68]], thin: [[0.333, 0.667], [0.25, 0.5, 0.75]], low: [[0.5], []], two: [[0.5], [0.7]] };
function win(M, H, s0, s1, y0, y1, kind, r, o = {}) {
  const d = o.deep ?? 0.15, [xs, ys] = DIV[kind], w = s1 - s0, h = y1 - y0, f = { k: 'plain', c: o.frame || WHITE, s: 0.85 }, q = r(), cell = o.cell ?? (kind === 'big' ? 0 : q < 0.45 ? 1 : q < 0.7 ? 0 : 2), burn = o.burn ?? (r() < 0.12 ? 0.10 : 0), P = (s, y, e = 0.02) => [...H.at(s, d - e), y];
  M.pane(H.at, s0, s1, y0, y1, d, cell, { big: true, s: 0.85, b: burn, c: cell < 2 ? '#e4ecec' : '#d6dee2' });
  const bar = (a, c, t = 0.055) => M.beam(a, c, t, f, 0.05); for (const x of [0, ...xs, 1]) bar(P(s0 + w * x + (x === 0 ? 0.03 : x === 1 ? -0.03 : 0), y0), P(s0 + w * x + (x === 0 ? 0.03 : x === 1 ? -0.03 : 0), y1), x === 0 || x === 1 ? 0.07 : 0.055); for (const t of [0, ...ys, 1]) bar(P(s0, y0 + h * t + (t === 0 ? 0.03 : t === 1 ? -0.03 : 0)), P(s1, y0 + h * t + (t === 0 ? 0.03 : t === 1 ? -0.03 : 0)), 0.06);
  if (o.sill !== false) M.beam([...H.at(s0 - 0.12, -0.05), y0 - 0.05], [...H.at(s1 + 0.12, -0.05), y0 - 0.05], 0.16, { k: 'plain', c: LEDGE, ends: true }, 0.08);
}
/** an air conditioner's box outside, its grille to the way it looks: +1 along v, or along u */
function cooler(M, u, v, y, side = 's') { const o = { k: 'plain', c: '#cfcfc9', s: 0.9, div: 50 }; M.box(u - 0.4, v - 0.15, u + 0.4, v + 0.15, y, y + 0.58, o); const H = { at: (s, d) => (side === 's' ? [u - 0.4 + s, v + 0.15 - d] : side === 'n' ? [u + 0.4 - s, v - 0.15 + d] : [u + 0.4 - d, v + 0.15 - s]) }; if (side !== 'e') M.pane(H.at, 0.06, 0.6, y + 0.05, y + 0.53, -0.006, 12, { g: 0 }); }

export function school(M, X, stage) {
  const n = step(stage), r = dice(815), late = n >= 5, wall = { k: 'stucco', c: CREAM }, bay = { k: 'stucco', c: late ? '#9fb3c4' : CREAM }, ledge = { k: 'stucco', c: LEDGE };
  const STOREY = [[Y, 4.4], [4.95, 8.6], [8.6, 12.35]];
  /* ── the front ── */
  for (let k = 0; k < 10; k++) {
    const x0 = b(k), x1 = b(k + 1), block = k === 0 || k === 6 || k === 9;
    STOREY.forEach(([y0, y1], q) => {
      if (block) {
        const f = k === 9 ? 0 : 0.12, w = k === 9 ? 1.25 : 2.0, m = MOD / 2 + (k === 9 ? 0.25 : 0), top = [3.85, 7.85, 11.7][q], sill = [1.95, 5.8, 9.75][q], H = M.holed([x0, f], [x1, f], y0, q === 0 ? 4.95 : y1, [[m - w / 2, m + w / 2, sill, top]], { ...wall, lie: x0, deep: 0.17 });
        win(M, H, m - w / 2, m + w / 2, sill, top, k === 9 ? 'thin' : 'block', r, { deep: 0.17 }); if (f) { M.wall([x0, 0], [x0, f], y0, q === 0 ? 4.95 : y1, wall); M.wall([x1, f], [x1, 0], y0, q === 0 ? 4.95 : y1, wall); }
        return;
      }
      if (k === 4 && q === 0) return;
      // a bay: set back between its piers
      const e = 0.35, d = -0.22, a0 = x0 + e, a1 = x1 - e, w = a1 - a0; let s0 = w / 2 - 1.65, s1 = w / 2 + 1.65, y2 = [1.15, 5.75, 9.75][q], y3 = [3.95, 7.85, 11.7][q];
      if (q === 0) { s0 = w / 2 - 2.35; s1 = w / 2 + 2.35; if (k === 3) s1 = PORCH.u0 - 0.35 - a0; if (k === 5) s0 = PORCH.u1 + 0.35 - a0; }
      const H = M.holed([a0, d], [a1, d], y0, y1, [[s0, s1, y2, y3]], { ...bay, lie: a0, deep: 0.16 }); win(M, H, s0, s1, y2, y3, q === 0 ? 'big' : 'three', r, { deep: 0.16, burn: q === 0 && (k === 3 || k === 5) ? 0.12 : undefined });
      M.wall([x0, 0], [a0, 0], y0, y1, { ...wall, lie: x0 }); M.wall([a1, 0], [x1, 0], y0, y1, { ...wall, lie: a1 }); M.wall([a0, 0], [a0, d], y0, y1, { ...wall, s: 0.85 }); M.wall([a1, d], [a1, 0], y0, y1, { ...wall, s: 0.85 });
    });
  }
  // the ledge over the ground floor, the cornice under the roof's edge, round three sides
  for (const [x0, x1] of [[b(1), PORCH.u0], [PORCH.u1, b(6)], [b(7), b(9)]]) { M.box(x0, -0.24, x1, 0.26, 4.55, 4.95, { ...ledge, not: 'n', foot: { s: 0.5 } }); M.box(x0, -0.24, x1, 0.13, 4.4, 4.55, { ...ledge, not: 'nt', foot: { s: 0.5 } }); }
  M.box(b(4), -0.24, b(5), 0.1, 4.7, 4.95, { ...ledge, not: 'n' });
  const lip = (u0, v0, u1, v1, y0, y1, o) => { M.box(u0, v0, u1, v1, y0, y1, { ...ledge, ...o }); };
  lip(U0 - 0.35, -31, U1 + 0.35, 0.35, 12.35, 12.62, { not: 't', foot: { s: 0.45 } }); lip(U0 - 0.72, -31.2, U1 + 0.72, 0.75, 12.62, 13.1, { foot: { s: 0.5 }, top: { k: 'raw', c: '#c9c4b8' } });
  lip(32 - 0.35, -49.35, U1 + 0.35, -31, 12.35, 12.62, { not: 'ts', foot: { s: 0.45 } }); lip(32 - 0.72, -49.72, U1 + 0.72, -31.2, 12.62, 13.1, { not: 's', foot: { s: 0.5 }, top: { k: 'raw', c: '#c9c4b8' } });
  for (const u of [b(1) + 0.02, b(6) - 0.3, b(9) - 0.25]) M.post(u + 0.12, 0.09, 0.2, 12.35, 0.055, { k: 'plain', c: '#d8cfb6' }, 6);                                                        // (rain pipes)

  /* ── its other sides ── */
  // east, up the lane: the tower's piece, small high windows of a stair, then groups of three
  STOREY.forEach(([y0, y1], q) => {
    const holes = [], top = q === 0 ? 4.95 : y1; if (q > 0) holes.push([3.0, 4.25, [0, 5.75, 9.6][q], [0, 7.8, 11.7][q], 'thin']); holes.push([8.8, 10.3, top - 1.55, top - 0.95, 'low']); for (let k = 0; k < 5; k++) { const c = 13.6 + k * 6.2; if (c > 38 && q === 0) continue; holes.push(q === 0 ? [c - 1.0, c + 1.0, 1.9, 3.7, 'two'] : [c - 1.55, c + 1.55, [0, 5.75, 9.75][q], [0, 7.85, 11.7][q], 'three']); } holes.push([44.6, 45.6, y0 + (q === 0 ? 0.8 : 0.02), y0 + (q === 0 ? 2.9 : 2.1), 'low']);
    const H = M.holed([U1, 0], [U1, -49], y0, top, holes, { ...wall, lie: 3, deep: 0.16 }); for (const [s0, s1, a, c, kind] of holes) win(M, H, s0, s1, a, c, kind, r, { deep: 0.16, sill: kind !== 'low' });
  });
  for (let k = 0; k < 7; k++) { const v = -7.2 - k * 6.2; M.box(U1, v - 0.2, U1 + 0.1, v + 0.2, Y, 12.35, { ...wall, not: 'wtb' }); if (k > 0 && k < 6) { cooler(M, U1 + 0.24, v + 1.1, 4.95 + 0.1, 'e'); if (k % 2) cooler(M, U1 + 0.24, v + 1.1, 8.75, 'e'); } }
  M.box(U1, -49, U1 + 0.16, -7, 4.6, 4.95, { ...ledge, not: 'w' }); M.box(U1, -49, U1 + 0.14, -7, 8.55, 8.78, { ...ledge, not: 'w' });
  // north, west and the corner between: what no picture shows
  const plain = (a, c, k) => STOREY.forEach(([y0, y1], q) => { const w = Math.hypot(c[0] - a[0], c[1] - a[1]), holes = []; for (let i = 0; i < k; i++) { const m = w * (i + 0.5) / k; holes.push([m - 0.95, m + 0.95, [1.9, 5.8, 9.75][q], [3.8, 7.8, 11.7][q], 'block']); } const H = M.holed(a, c, y0, q === 0 ? 4.95 : y1, holes, { ...wall, lie: 9, deep: 0.14 }); for (const h of holes) win(M, H, h[0], h[1], h[2], h[3], h[4], r, { deep: 0.14 }); });
  plain([U1, -49], [32, -49], 5); plain([32, -49], [32, -31], 2); plain([32, -31], [U0, -31], 4); plain([U0, -31], [U0, 0], 4);

  /* ── above the third floor ── */
  roof(M, X, n, r); tower(M, r, n); porch(M, X, n); yard(M, X, n, r); lane(M, X, n, r); back(M, n);
}

function tower(M, r, n) {
  const v = -7, w = { k: 'stucco', c: CREAM }, x0 = b(9), y1 = 16.55, H = M.holed([x0, 0], [U1, 0], 13.1, y1, [[2.7, 3.95, 13.75, 15.4]], { ...w, lie: 1, deep: 0.17 }); win(M, H, 2.7, 3.95, 13.75, 15.4, 'thin', r, { deep: 0.17 });
  const E = M.holed([U1, 0], [U1, v], 13.1, y1, [[3.2, 4.5, 13.7, 15.7]], { ...w, lie: 5, deep: 0.17 }); win(M, E, 3.2, 4.5, 13.7, 15.7, 'thin', r, { deep: 0.17 }); M.wall([U1, v], [x0, v], 13.1, y1, w); M.wall([x0, v], [x0, 0], 13.1, y1, w);
  for (const [a, c] of [[[x0, 0], [U1, 0]], [[U1, 0], [U1, v]], [[U1, v], [x0, v]], [[x0, v], [x0, 0]]]) M.beam([...a, y1 + 0.02], [...c, y1 + 0.02], 0.26, { k: 'stucco', c: LEDGE, ends: true }, 0.12); M.flat(x0, v, U1, 0, 15.9, { k: 'raw', c: '#cfc9bd', s: 0.8 });
  for (const u of [x0 + 0.9, x0 + 2.5, x0 + 4.1]) { M.beam([u, 0, y1], [u, 1.5, y1 + 0.35], 0.035, { k: 'plain', c: STEEL }); M.box(u - 0.14, 1.42, u + 0.14, 1.66, y1 + 0.28, y1 + 0.42, { k: 'plain', c: '#5a5f63', div: 9 }); }
  M.post(U1 - 0.7, v + 0.8, 15.9, 21, 0.03, { k: 'plain', c: STEEL }, 5);
}
function roof(M, X, n, r) {
  const blue = { k: 'sheet', c: ['#4a6fae', '#5b86cf', '#5479c2', '#54719f', '#54719f', '#54719f'][n], turn: true }, un = { c: '#7f93b4', s: 0.28 }, st = { k: 'plain', c: '#6c7f9c' }, lid = (a, c, d, e, o = {}) => M.slope(a, c, d, e, { ...blue, div: 8, under: un, ...o });
  M.flat(U0, -31, U1, 0, 13.0, { k: 'concrete', c: '#cfc9bd', s: 0.55 }); M.flat(32, -49, U1, -31, 13.0, { k: 'concrete', c: '#cfc9bd', s: 0.5 });
  // the hall under the long roof: its walls of sheets and blue cloth, its two slopes
  const tarp = { k: 'plain', c: DEEP, s: 0.75 }, sheetw = { k: 'sheet', c: '#c4ccd0', s: 0.8 };
  M.wall([5.4, -10], [60.4, -10], 13, 15.6, sheetw); M.wall([60.4, -29], [5.4, -29], 13, 15.6, sheetw); M.quad([[5.4, -29, 13], [5.4, -10, 13], [5.4, -10, 15.6], [5.4, -29, 15.6]], [[0, 0], [8, 0], [8, 1.3], [0, 1.3]], sheetw); for (const [u, a, c] of [[5.4, -29, -10], [60.4, -10, -29]]) M.quad([[u, a, 15.6], [u, c, 15.6], [u, (a + c) / 2, 18], [u, (a + c) / 2, 18]], [[0, 0], [8, 0], [4, 1], [4, 1]], sheetw);
  lid([4.4, -9.4, 15.55], [60.8, -9.4, 15.55], [60.8, -19.5, 18.05], [4.4, -19.5, 18.05]); lid([60.8, -29.6, 15.55], [4.4, -29.6, 15.55], [4.4, -19.5, 18.05], [60.8, -19.5, 18.05], { c: '#46699f' });
  if (n >= 1) {                                                                    // since 2009: panes of light sheet over the terrace before it, on posts
    for (let k = 0; k < 6; k++) { const a = 5.6 + k * 9.1; M.slope([a + 0.12, 0.3, 14.75], [a + 8.98, 0.3, 14.75], [a + 8.98, -9.6, 15.5], [a + 0.12, -9.6, 15.5], { k: 'sheet', c: '#a9c4de', turn: true, div: 9, under: { c: '#c9dcec', s: 0.62 } }); }
    for (let k = 0; k <= 6; k++) { const a = 5.6 + k * 9.1; M.beam([a, 0.3, 14.72], [a, -9.6, 15.47], 0.12, st); M.post(a, 0.05, 13, 14.75, 0.05, st, 6); } M.beam([5.5, 0.3, 14.7], [60.4, 0.3, 14.7], 0.1, st);
  }
  for (let u = 6; u < 60; u += 1.5) M.box(u, -0.45, u + 1.1, -0.05, 13.1, 13.42, { k: 'raw', c: '#c2bdb1', not: 'b', div: 9 });                                                             // (boxes with earth along the edge)
  // the canopy on the lane's side: open slats beside the tower, then sheet; cloth behind, coolers on the edge
  const c0 = -7.1, c1 = -13.4, c2 = -29.4; for (let v = c0 - 0.4; v > c1; v -= 0.62) M.beam([60.6, v, 16.35], [67.1, v, 15.95], 0.07, { k: 'plain', c: '#7d8fb0' }, 0.04); lid([67.3, c1, 15.95], [67.3, c2, 15.95], [60.4, c2, 16.4], [60.4, c1, 16.4]);
  for (let v = c0 - 0.1; v > c2 - 0.2; v -= 3.7) { M.post(U1 + 0.05, v, 13.1, 15.98, 0.05, st, 6); M.beam([60.5, v, 16.3], [67.2, v, 15.88], 0.09, st); } M.beam([U1 + 0.05, c0, 15.9], [U1 + 0.05, c2, 15.9], 0.1, st); M.beam([U1 + 0.05, c0, 14.1], [U1 + 0.05, c2, 14.1], 0.05, st);
  M.wall([61.4, c0], [61.4, -19], 13, 15.9, tarp); M.wall([61.4, -19], [61.4, -23.5], 13, 15.9, { k: 'plain', c: '#c9cfcd', s: 0.7 }); { const H = { at: (s, d) => [61.4 - d, -19 - s] }; for (let k = 0; k < 3; k++) M.pane(H.at, 0.1 + k * 1.45, 1.5 + k * 1.45, 13.7, 15.6, -0.02, 5, { s: 0.7 }); } M.wall([61.4, -23.5], [61.4, c2], 13, 15.9, { k: 'plain', c: '#b9bdb8', s: 0.6 });
  for (const v of [-8.4, -9.5, -10.6]) M.box(65.6, v - 0.42, 66.2, v + 0.42, 13.1, 14.05, { k: 'plain', c: '#d3d2cb', not: 'b', div: 9 }); for (let v = -15; v > c2; v -= 1.3) M.box(66.1, v - 0.5, 66.65, v + 0.5, 13.1, 13.5, { k: 'raw', c: '#b9b4a8', not: 'b', div: 9 });
  // the wing behind: a fourth storey of its own under a roof with cut corners
  const a = 33, c = 66, t = -48.4, e = -29.6, cut = 5.5, R = [a + cut, t, c - cut, t, c, t + cut, c, e, a, e, a, t + cut]; M.round(R, 13, 16.2, { k: 'stucco', c: CREAM, skip: [] }); { const H = { at: (s, d) => [c - d, -31 - s] }; for (const s of [1.5, 6.2]) M.pane(H.at, s, s + 1.9, 13.9, 15.7, -0.02, 11, {}); }
  lid([a - 0.6, e - 0.2, 16.15], [c + 0.6, e - 0.2, 16.15], [c - 6, -39, 18.4], [a + 6, -39, 18.4]); lid([c + 0.6, e - 0.2, 16.15], [c + 0.6, t + cut, 16.15], [c - 6, -39, 18.4], [c - 6, -39, 18.4]); lid([c + 0.6, t + cut, 16.15], [c - cut, t - 0.6, 16.15], [c - 6, -39, 18.4], [c - 6, -39, 18.4]); lid([c - cut, t - 0.6, 16.15], [a + cut, t - 0.6, 16.15], [a + 6, -39, 18.4], [c - 6, -39, 18.4], { c: '#46699f' }); lid([a + cut, t - 0.6, 16.15], [a - 0.6, t + cut, 16.15], [a + 6, -39, 18.4], [a + 6, -39, 18.4]); lid([a - 0.6, t + cut, 16.15], [a - 0.6, e - 0.2, 16.15], [a + 6, -39, 18.4], [a + 6, -39, 18.4]);
}
function porch(M, X, n) {
  const { u0, u1, o0, o1, face: f, back: k, floor: y, head: h, door } = PORCH, P = { k: 'plain' }, orange = { ...P, c: '#dd4f22' }, green = { ...P, c: '#1f7a3e' }, blue = { ...P, c: '#33539b' }, dark = { ...P, c: '#17351f', s: 0.35 }, seam = (a, c) => M.beam(a, c, 0.014, { ...P, c: '#7a2c14', s: 0.7 }, 0.01), top = 5.2;
  // its face, from outside in: a blue band with white ticks, orange panels, a green edge
  for (const [a, c, s] of [[u0, u0 + 0.3, 1], [u1 - 0.3, u1, -1]]) { M.wall([a, f], [c, f], Y, top, { ...blue, div: 2 }); for (let q = 0, z = 0.55; z < 4.9; z += 0.21, q++) { const w = q % 5 === 0 ? 0.62 : q % 5 === 2 ? 0.42 : 0.26; M.beam([s > 0 ? c - 0.12 : a + 0.12, f + 0.012, z], [s > 0 ? c + w : a - w, f + 0.012, z], 0.012, { ...P, c: '#efeee9' }, 0.05); } }
  M.wall([u0 + 0.3, f], [u1 - 0.3, f], 4.95, top, blue); for (const [a, c] of [[u0 + 0.3, o0 - 0.35], [o1 + 0.35, u1 - 0.3]]) { M.wall([a, f], [c, f], Y, 4.95, { ...orange, div: 1.5 }); for (let z = 0.8; z < 4.9; z += 0.68) seam([a, f + 0.004, z], [c, f + 0.004, z]); } M.wall([o0 - 0.35, f], [o1 + 0.35, f], h + 0.3, 4.95, orange); for (let q = 1; q < 5; q++) seam([o0 - 0.35 + q * 1.14, f + 0.004, h + 0.3], [o0 - 0.35 + q * 1.14, f + 0.004, 4.95]);
  for (const [a, c] of [[o0 - 0.35, o0], [o1, o1 + 0.35]]) M.wall([a, f], [c, f], Y, h + 0.3, green); M.wall([o0, f], [o1, f], h, h + 0.3, green); M.flat(u0, -0.24, u1, f, top, { k: 'raw', c: '#c8c3b7' }); M.wall([u0, -0.24], [u0, f], Y, top, blue); M.wall([u1, f], [u1, -0.24], Y, top, blue);
  // the deep of it: green panels, a dark ceiling, the white frame round the glass of the door
  M.quad([[o0, f, y], [o0, k, y], [o0, k, h], [o0, f, h]], [[0, 0], [1.2, 0], [1.2, 1.2], [0, 1.2]], { ...green, s: [0.8, 0.34, 0.3, 0.62], div: 1.2 }); M.quad([[o1, k, y], [o1, f, y], [o1, f, h], [o1, k, h]], [[0, 0], [1.2, 0], [1.2, 1.2], [0, 1.2]], { ...green, s: [0.34, 0.8, 0.62, 0.3], div: 1.2 });
  for (const u of [o0 + 0.006, o1 - 0.006]) { for (let z = y + 0.85; z < h; z += 0.85) M.beam([u, f, z], [u, k, z], 0.012, { ...P, c: '#0e3d1e', s: 0.5 }, 0.012); for (let v = f - 1.2; v > k; v -= 1.2) M.beam([u, v, y], [u, v, h], 0.012, { ...P, c: '#0e3d1e', s: 0.5 }, 0.012); }
  M.flat(o0, k, o1, f, h, { ...dark, down: true, div: 1.5 }); M.flat(o0, k, o1, f, y, { k: 'granite', c: '#efe6df', s: 0.62, div: 1.2 }); M.wall([o0, k], [o1, k], y, h, { ...green, s: 0.32, div: 1.5 });
  const [d0, d1] = door, w = 0.42, q = k + 0.5, white = { k: 'plain', c: '#cfd2d2', s: 0.55 }; M.box(d0 - w, k, d0, q, y, 3.75, { ...white, not: 'nb' }); M.box(d1, k, d1 + w, q, y, 3.75, { ...white, not: 'nb' }); M.box(d0, k, d1, q, 3.35, 3.75, { ...white, not: 'n', foot: { s: 0.4 } }); M.beam([31.9, q + 0.01, 3.55], [32.9, q + 0.01, 3.55], 0.03, { k: 'plain', c: '#5d6a70' }, 0.12);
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
  // under the windows a low kerb, shrubs behind it; two long roofs for the motorbikes, on posts whose arms bend over
  for (const [a, c] of [[5, 27.7], [37.2, 66.2]]) { M.box(a, 1.42, c, 1.54, Y, 0.30, { k: 'raw', c: '#cfcabf', not: 'bn', div: 9 }); M.flat(a, 0, c, 1.42, 0.2, { k: 'earth', c: '#b7a48d', s: 0.75 }); hedge(X, a + 0.1, c - 0.1, 0.5, 1.3, 0.2, 0.98); }
  const lead = { k: 'plain', c: '#6b7276' }; for (const [a, c] of [[4.8, 28], [37.8, 67]]) {
    M.slope([a, 9.2, 3.02], [c, 9.2, 3.02], [c, 2.7, 3.42], [a, 2.7, 3.42], { k: 'sheet', c: n >= 2 ? '#6d7f7c' : '#8d9496', turn: true, div: 6, under: { c: '#b9c0c2', s: 0.30 } }); M.beam([a, 9.2, 2.99], [c, 9.2, 2.99], 0.07, lead); M.beam([a, 2.7, 3.39], [c, 2.7, 3.39], 0.07, lead); M.beam([a, 5.9, 3.17], [c, 5.9, 3.17], 0.05, lead);
    const m = Math.round((c - a) / 4.6); for (let i = 0; i <= m; i++) { const u = a + 0.3 + (c - a - 0.6) * i / m; M.post(u, 8.2, Y, 3.05, 0.05, lead, 7); let p = [u, 8.2, 2.1]; for (const [v, y] of [[8.0, 2.55], [7.4, 2.88], [6.4, 3.06], [5.0, 3.2], [2.8, 3.36]]) { const q = [u, v, y]; M.beam(p, q, 0.045, lead); p = q; } M.beam([u, 8.2, 2.4], [u, 9.15, 2.98], 0.04, lead); }
  }
}
function lane(M, X, n, r) {
  // the lane's own bed, a gutter's kerb, the strip under the wall with its shrubs and the roof over the motorbikes there
  M.flat(70.6, -62, 77.7, 9.5, 0.16, { k: 'concrete', c: '#f2ede2', div: 5 }); M.flat(66.6, -49, 70.6, 1, 0.165, { k: 'concrete', c: '#e6e0d4', div: 5, s: 0.9 }); M.box(70.5, -49, 70.68, -1, 0.14, 0.27, { k: 'raw', c: '#cdc7bb', not: 'b', div: 8 }); M.box(77.65, -60, 77.85, -9, 0.14, 0.26, { k: 'raw', c: '#cdc7bb', not: 'b', div: 8 });
  const rust = { k: 'plain', c: '#6e4a3f' }, tin = { k: 'sheet', c: '#8a6a60' }; M.slope([69.8, -13, 3.02], [69.8, -36, 3.02], [66.75, -36, 3.55], [66.75, -13, 3.55], { ...tin, div: 6, under: { c: '#b9bdc0', s: 0.32 } }); for (let v = -13.2; v >= -36; v -= 3.8) { M.post(69.6, v, 0.16, 3.05, 0.04, { k: 'plain', c: '#a3a7a8' }, 6); M.beam([69.6, v, 2.3], [68.2, v, 3.25], 0.035, { k: 'plain', c: '#a3a7a8' }); } M.beam([69.7, -13, 2.99], [69.7, -36, 2.99], 0.06, rust);
  for (let v = -38; v > -41; v -= 1.1) pot(M, X, 69.6, v, 0.28, 1.0, v, 0.165); for (let v = -2.2; v > -12; v -= 1.6) pot(M, X, 69.7, v, 0.26, 0.9 + 0.3 * r(), v, 0.165); M.box(69.2, -20.4, 69.36, -20.2, 0.9, 1.45, { k: 'plain', c: '#b3231f', div: 9 });
  // the long shed: high to the lane, low over the wall behind; posts with their braces, tubes, two extinguishers a post
  const a = -9.6, c = -60, P = 78.3, Q = 83.4, W = 89.1, high = 4.3, low = 2.62, sl = u => high + (low - high) * (u - 77.7) / (89.4 - 77.7); M.flat(77.85, c, W, a, 0.155, { k: 'hex', div: 5, s: 0.62 });
  M.slope([89.4, a + 0.3, low], [89.4, c, low], [77.7, c, high], [77.7, a + 0.3, high], { k: 'sheet', c: n >= 2 ? '#a34842' : '#8a4a44', div: 6 }); M.slope([77.7, a + 0.3, high - 0.03], [77.7, c, high - 0.03], [89.4, c, low - 0.03], [89.4, a + 0.3, low - 0.03], { k: 'sheet', c: '#c3cacd', s: 0.30, up: true, div: 6 }); M.box(77.5, c, 77.74, a + 0.35, high - 0.16, high + 0.1, { k: 'plain', c: RUST, div: 8 });
  const br = { k: 'plain', c: '#80574a', s: 0.75 }, mus = { k: 'plain', c: '#9a8468', s: 0.7 }; for (let v = a - 0.2; v > c; v -= 4.2) { for (const u of [P, Q]) { const t = sl(u) - 0.1; M.post(u, v, 0.15, t, 0.055, br, 7); M.beam([u, v, t - 1.1], [u + 1.5, v, sl(u + 1.5) - 0.1], 0.05, mus); if (u === Q) M.beam([u, v, t - 1.1], [u - 1.5, v, sl(u - 1.5) - 0.1], 0.05, mus); for (const d of [-1.3, 1.3]) M.beam([u, v, t - 1.05], [u, v + d, t], 0.045, mus); } M.beam([77.7, v, high - 0.1], [89.2, v, low - 0.1], 0.07, br); M.post(W - 0.3, v, 0.15, low, 0.04, br, 6); if (Math.round((a - v) / 4.2) % 2 === 1) for (const d of [-0.13, 0.13]) { M.post(Q - 0.02, v + d, 1.45, 1.92, 0.075, { k: 'plain', c: '#c21f1c' }, 8); M.post(Q - 0.02, v + d, 1.92, 2.02, 0.03, { k: 'plain', c: '#2b2b2b' }, 6); } }
  for (const u of [79.8, 81.6, 85.6, 87.6]) M.beam([u, a, sl(u) - 0.06], [u, c, sl(u) - 0.06], 0.05, br); for (let v = a - 2.3; v > c; v -= 4.2) { M.beam([81.2, v - 0.6, sl(81.2) - 0.16], [81.2, v + 0.6, sl(81.2) - 0.16], 0.045, { k: 'plain', c: '#f4f7f7', b: 1, ends: true }); }
  const cw = { k: 'stucco', c: '#e2dabd', s: 0.8 }; M.wall([W, a], [W, c], 0.1, 2.2, cw); M.wall([W + 0.16, c], [W + 0.16, a], 0.1, 2.2, { ...cw, s: 1 }); M.box(W - 0.05, c, W + 0.21, a, 2.2, 2.3, { k: 'raw', c: '#cfc8b8', not: 'b' }); for (let v = a; v > c; v -= 2.6) M.box(W - 0.12, v - 0.14, W, v + 0.14, 0.1, 2.2, { ...cw, not: 'etb' });
  for (let i = 0, v = a - 1; v > -46; v -= 1.25 + 0.5 * r(), i++) pot(M, X, 78.15, v + 0.2, 0.24 + 0.12 * r(), 0.85 + 0.75 * r(), v, 0.155);
  escape(M);
  // at the lane's mouth: an unpainted hut, shut with blue boards, in the first years; later a keeper's box
  if (n < 2) { const g = { k: 'raw', c: '#b5aca3' }, H = M.holed([79.6, -1.4], [86.4, -1.4], 0.1, 3.0, [[0.9, 2.1, 1.05, 2.45], [3.3, 4.6, 0.9, 2.5]], { ...g, deep: 0.1 }); M.wall([79.6, -1.4], [86.4, -1.4], 0.9, 2.5, { k: 'plain', c: '#2f55a0', s: 0.8 }); void H; M.wall([79.6, -7.8], [79.6, -1.4], 0.1, 3.0, g); M.wall([86.4, -1.4], [86.4, -7.8], 0.1, 3.0, g); M.wall([86.4, -7.8], [79.6, -7.8], 0.1, 3.0, g); M.box(78.9, -8.5, 87.1, -0.6, 3.0, 3.22, { k: 'raw', c: '#aaa196', foot: { s: 0.5 } }); M.slope([79.4, -1.2, 3.22], [84, -1.2, 3.22], [83.2, -4.6, 4.2], [80.2, -4.6, 4.2], { k: 'tile', div: 9 }); M.slope([86.6, -8, 3.22], [79.4, -8, 3.22], [80.2, -4.6, 4.2], [83.2, -4.6, 4.2], { k: 'tile', div: 9 }); M.slope([79.4, -8, 3.22], [79.4, -1.2, 3.22], [80.2, -4.6, 4.2], [80.2, -4.6, 4.2], { k: 'tile', div: 9 }); M.slope([84, -1.2, 3.22], [86.6, -8, 3.22], [83.2, -4.6, 4.2], [83.2, -4.6, 4.2], { k: 'tile', div: 9 }); }
  else { M.box(79.4, 0.6, 81.4, 2.6, 0.14, 2.5, { k: 'plain', c: '#d9d5c8', not: 'b' }); M.box(79.1, 0.3, 81.7, 2.9, 2.5, 2.66, { k: 'plain', c: '#8f3a35' }); const H = { at: (s, d) => [79.4 + s, 2.6 - d] }; M.pane(H.at, 0.25, 1.75, 1.1, 2.2, -0.02, 7); M.box(82.6, 4.1, 85.4, 4.25, 0.14, 2.2, { k: 'plain', c: '#3a5f8c', not: 'b' }); }
}
/** the stair of steel outside its north-east corner */
function escape(M) {
  const s = { k: 'plain', c: '#8f979c' }, u0 = 66.95, u1 = 69.9, v0 = -41.2, v1 = -48.2, lv = [Y, 4.95, 8.9, 12.95]; for (const u of [u0, u1]) for (const v of [v0, v1, (v0 + v1) / 2]) M.post(u, v, Y, 14.1, 0.08, s, 6);
  for (let k = 0; k < 3; k++) { const y0 = lv[k], y1 = lv[k + 1], m = (y0 + y1) / 2, run = (a, c, x0, x1, p, q) => { const N = 11; for (const x of [x0, x1]) M.beam([x, a, p], [x, c, q], 0.05, s, 0.22); for (let i = 0; i < N; i++) { const t = (i + 0.5) / N; M.box(x0, Math.min(a, c) + Math.abs(c - a) * (a < c ? t : 1 - t) - 0.13, x1, Math.min(a, c) + Math.abs(c - a) * (a < c ? t : 1 - t) + 0.13, p + (q - p) * t, p + (q - p) * t + 0.03, { ...s, c: '#7d6f64', div: 9 }); } for (const x of [x0, x1]) { M.beam([x, a, p + 0.95], [x, c, q + 0.95], 0.035, s); for (const t of [0.05, 0.5, 0.95]) M.beam([x, a + (c - a) * t, p + (q - p) * t], [x, a + (c - a) * t, p + (q - p) * t + 0.95], 0.03, s); } };
    run(v0 - 1.0, v1 + 1.2, u0 + 1.55, u1 - 0.1, y0, m); run(v1 + 1.2, v0 - 1.0, u0 + 0.1, u0 + 1.45, m, y1); M.box(u0, v1, u1, v1 + 1.2, m - 0.05, m, { ...s, c: '#7d6f64' }); M.box(u0, v0 - 1.0, u1, v0, y1 - 0.05, y1, { ...s, c: '#7d6f64' }); for (const y of [m, y1]) { const v = y === m ? v1 : v0; M.beam([u0, v, y + 0.95], [u1, v, y + 0.95], 0.035, s); M.beam([u0, v, y - 0.08], [u1, v, y - 0.08], 0.08, s, 0.16); }
    for (const v of [v0, v1]) { M.beam([u0, v, y0], [u1, v, y1], 0.035, s); } M.beam([u1, v0, y0], [u1, (v0 + v1) / 2, y1], 0.035, s); M.beam([u1, v1, y0], [u1, (v0 + v1) / 2, y1], 0.035, s); for (const u of [u0, u1]) M.beam([u, v0, y1 - 0.08], [u, v1, y1 - 0.08], 0.07, s, 0.14); }
}
/** behind: low sheds along the north wall, the wall itself */
function back(M, n) {
  const red = { k: 'sheet', c: n >= 2 ? '#9a3f3c' : '#84433e', div: 8 }, w = { k: 'stucco', c: '#d9cfb4' }, shed = (a, b_, c, d, y0, y1, o) => { M.slope([...a, y0], [...b_, y0], [...c, y1], [...d, y1], { ...red, ...o, under: { s: 0.3 } }); for (const [p, q, t0, t1] of [[a, b_, y0, y0]]) M.wall(p, q, 0.05, t0, { k: 'plain', c: '#c9c2b0', s: 0.75 }); };
  shed([3, -40], [50, -53.5], [48, -60.2], [1, -46.8], 2.7, 3.5); shed([50.5, -51.6], [63, -51.6], [63, -60.4], [50.5, -60.4], 2.8, 3.4, { c: '#b7d3c4' }); shed([63.4, -52], [70.4, -52], [70.4, -61.5], [63.4, -61.5], 2.7, 3.3);
  const R = [[0.2, 2], [0.2, -41], [48, -61], [90, -64]]; for (let i = 0; i + 1 < R.length; i++) { const [p, q] = [R[i], R[i + 1]]; M.wall(p, q, 0.02, 2.1, { ...w, lie: i * 7 }); M.wall(q, p, 0.02, 2.1, w); M.beam([...p, 2.14], [...q, 2.14], 0.24, { k: 'raw', c: '#bdb6a8', ends: true }, 0.1); }
}

/** the motorbikes that stood there: [u, v, the way they look (radians from east to south), a throw of the dice] */
export function bikes(stage) {
  const n = step(stage), r = dice(424), B = [], row = (u0, u1, v, a, gap, full) => { for (let u = u0; u < u1; u += gap + 0.08 * r()) if (r() < full) B.push([u, v + (r() - 0.5) * 0.24, a + (r() - 0.5) * 0.16, r()]); }, col = (u, v0, v1, a, gap, full) => { for (let v = v0; v > v1; v -= gap + 0.1 * r()) if (r() < full) B.push([u + (r() - 0.5) * 0.24, v, a + (r() - 0.5) * 0.16, r()]); }, N = -Math.PI / 2, S = Math.PI / 2;
  const f = n >= 1 ? 0.72 : 0.6; row(5.6, 27.2, 7.0, S, 0.66, f); row(5.6, 27.2, 4.4, N, 0.66, f * 0.8); row(38.6, 66.4, 7.0, S, 0.66, f); row(38.6, 66.4, 4.4, N, 0.66, f * 0.75);
  col(67.9, -14, -35, 0, 0.72, 0.7); col(80.2, -11, -58, Math.PI, 0.7, 0.62); col(87.2, -11, -58, 0, 0.7, 0.66); return B;
}

/** who stood about: [u, v, the way he looks (radians clockwise from north), how, in green, how high the ground]. In the weeks of the drill all in green, by the coaches and along the fence next door; else a few before the porch and under the roofs */
export function people(stage) {
  const r = dice(99), P = [], up = ['t_arms', 't_hip', 't_call', 't_wait', 't_arms', 't_hip'], low = ['s_back', 's_phone', 's_tea'], who = a => a[Math.floor(r() * a.length)], group = (u, v, n, w, h, green, sit = 0) => { for (let i = 0; i < n; i++) { const x = u + (r() - 0.5) * w, z = v + (r() - 0.5) * h, s = r() < sit; P.push([x, z, Math.atan2(u - x, z - v) + (r() - 0.5) * 1.6, who(s ? low : up), green, 0.145]); } };
  if (drill(stage)) { group(32.5, 5.4, 16, 7, 4, true); group(24, 10.6, 7, 6, 1.8, true, 0.3); group(47, 10.8, 9, 8, 1.8, true, 0.3); group(103, 8.2, 13, 13, 1.8, true, 0.25); group(119, 8.4, 9, 10, 1.6, true, 0.3); group(72, 10.6, 8, 7, 2.4, true); }
  else { group(32.5, 6.5, 6, 7, 3.5, false); group(74, 4, 4, 4, 5, false); group(20, 10.4, 3, 6, 1.4, false); group(52, 10.4, 3, 7, 1.4, false); }
  return P;
}
