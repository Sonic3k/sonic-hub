/* The Esplanade over the beach at Redondo Beach, as measured: the height model of the U.S. Geological Survey (relief.js); the walk, the road, the ramps, the stairs, the Strand and the buildings from OpenStreetMap and the
   public aerial picture; the fence, the towers and the nets, and where he stood and sat, solved from his pictures (EVIDENCE.md). Places are written [E, N]: metres east and north of 33.8262 N, 118.3902 W; the
   engine's own axes are x = E, z = −N, y = metres above the sea. */
import { RELIEF, EDGE } from './relief.js';
import { reliefOf } from '../../engine/coast.js';
import { inside, near, eastAt, beside, every } from '../../engine/laid.js';
export { EDGE };

export const { grid, inGrid, ground } = reliefOf(RELIEF, ['bac', 'nam', 'giua', 'cat', 'pho']);
/** the two days, and how high the water stood at his minutes, read off where its edge lies in his pictures */
export const DAYS = { '2019-09-28': { sea: 1.05 }, '2022-10-29': { sea: 0.4 } };
export const SEA = 0.4;
export const HORIZON = 8900;                                          // where the sea ends for an eye 22 m over it (the flat sheet stops there: its edge stands as low as the round earth's)

/* ── along the top ── */
/** the walk along the road's seaward side, the low wall at its edge (he sat on it), the road */
export const TOP = { w: 4.7, line: [[12.5, 250], [9.8, 215], [6.2, 175], [4.0, 157.7], [2.6, 146.9], [0.4, 130], [-0.7, 114.3], [-1.0, 100], [-1.0, 85.5], [0.2, 50], [2.2, 0], [4.9, -66.7], [5.2, -73.6], [5.7, -85], [10.5, -190], [15.6, -306.8], [19.2, -400], [19.5, -413.2], [20.3, -430.3], [22.4, -481], [25.2, -539.5], [26.3, -568.3], [28.2, -615]] };
export const WALL = { w: 0.38, h: 0.45, off: 2.45 };
export const ROAD = { w: 20, line: TOP.line.map(([E, N]) => [E + 12.5, N]) };
/** the low wall's own line, open where a path or a flight of stairs goes down through it: [from, to] northings */
export const GAPS = [[153.5, 159], [-78.6, -72.8], [-311.5, -306], [-483.4, -479.6], [-571, -566]];
export const wallLines = () => { const L = every(beside(TOP.line, -WALL.off), 1).map(([E, N]) => [E, N]), O = []; let run = []; for (const p of L) { if (GAPS.some(([a, b]) => p[1] > a && p[1] < b)) { if (run.length > 1) O.push(run); run = []; } else run.push(p); } if (run.length > 1) O.push(run); return O; };   // (the line runs from north to south: the sea is on its right hand)

/* ── down the bank ── */
/** the long flight at the foot of Avenue C (IMG_1174, 1176): from the walk straight down to the sand's path */
export const STAIRS = { n: -76.8, w: 2.6, top: -2.4, foot: -22.4, steps: 56, first: 0.54, cheek: 0.95 };   // (the steps counted by their noses in IMG_1176: 56, the first a deep one, 24.5 cm down and 36 in)
/** the three short flights between Avenues F and G, one after another, at whose head he stood on 28/9/2019: [from E, to E, N], down, and the landings between them */
export const ZIGZAG = { w: 1.5, runs: [[19.7, 11.4, -481.2], [11.2, 6.7, -477.4], [6.3, 0.2, -473.2]], turns: [[11.4, -481.2, 11.2, -477.4], [6.7, -477.4, 6.3, -473.2]] };
/** the paved ramps that slant down the bank */
export const RAMPS = { w: 2.3, lines: [[[2.0, 156.6], [-2.2, 152.6], [-11, 133.5], [-28.6, 90], [-31.4, 85]], [[3.4, -74.6], [1.0, -78.5], [-15.6, -141.6], [-18.6, -141.8], [-24.7, -125.7], [-27.4, -123.3]], [[13.6, -308.9], [-2.6, -354], [-4.2, -355.6], [-9.6, -356]]] };
/** the fence along the middle of the bank: from the seat the tops of eleven posts (IMG_1177), from the stairs three whole ones (IMG_1176); h: over the measured ground, brush and all */
export const FENCE = { h: N => 2.3 + 0.35 * Math.max(0, Math.min(1, (N + 60) / 120)), step: 2.95, line: [[-7.7, -74.6], [-8.3, -72.0], [-9.7, -65.9], [-10.2, -40], [-10.2, 0], [-10.8, 66], [-10.8, 126]] };
/** dark round stakes, one beside another, at the bank's foot south of the stairs */
export const STAKES = [[-24.2, -79.2], [-24.6, -92], [-25.4, -104], [-26.2, -113]];

/* ── at the bottom ── */
export const STRAND = { w: 5.4, line: [[-21.2, 278.5], [-25.7, 247.9], [-26.2, 239.8], [-25.2, 233.2], [-21.5, 222.5], [-19.9, 213.8], [-19.9, 205.2], [-21.7, 198.4], [-28.8, 187.6], [-30.5, 180.3], [-33.4, 111.1], [-34.6, 83.6], [-34.4, 65.2], [-28.3, -77.1], [-27.5, -106.4], [-27.9, -123.3], [-29.2, -151.8], [-28.3, -169.5], [-27.1, -174.8], [-18.6, -197.4], [-17.9, -201.5], [-17, -233.1], [-14.1, -334], [-12, -356.1], [-6.2, -416.4], [-3.9, -473.1], [2.5, -615.3]] };
/** the lifeguards' huts: middle, the way the front looks (from north, clockwise) */
export const HUTS = [{ at: [-41.4, 69.6], turn: 262, ramp: -1 }, { at: [-42.4, -167.4], turn: 262, ramp: 1 }, { at: [-31, -421], turn: 266, ramp: 1 }];   // (ramp: the side it goes down on, as one looks out to sea: 1 the right hand, north)
/** the nets: the two posts (the third, by Avenue G, is in the aerial picture and was not there on 28/9/2019: IMG_2692 looks past its place) */
export const NETS = [[[-53.3, 38.6], [-42.7, 39.2]], [[-60, 110], [-49.4, 109.6]], [[-24.8, -497.6], [-14.2, -497.2]]];
/** the bins on the sand and by the Strand: [E, N, dressed in blue]; those of 2019 found from two places at once (IMG_2690, 2692, 2693), those of 2022 by lines of sight */
export const BINS = { '2019-09-28': [[-21.8, -545.5], [-22.6, -521], [-30.5, -491.7, 1], [-31.4, -476.2], [-37.6, 103.8, 1], [-33.4, -60], [-60, -118], [-66, -20, 1], [-9.8, -560]], '2022-10-29': [[-37.6, 103.8, 1], [-38.6, 82.2], [-38.2, 52], [-30.1, -76.2], [-30.4, -47.9, 1], [-30.9, -95.9], [-54.2, -125.5], [-54.3, -101], [-54, -80], [-54.7, -40.8, 1], [-54, -21.9], [-30.5, -491.7, 1], [-31.4, -476.2]] };
/** the lifeguards' red pickup beside the second hut at 17:26 (IMG_1174), its nose to the north */
export const TRUCK = [-45.3, -155];
export const SHOWER = [-39.6, 89.6];
/** the storm drain that runs out over the sand at the foot of Avenue F, a fence on its top (IMG_2692, 2693) */
export const DRAIN = { from: [-46, -428.7], to: [-75.3, -428.7], w: 3.0, top: 2.2 };

/* ── the light's and the water's own line ── */
/** how far the still water's edge of a day lies west of the model's: the sand goes down a metre in 22 there */
export const still = (N, sea) => eastAt(EDGE, N) + 6 - (1.45 - sea) * 22;

/* ── where he may walk ── */
export const LIFT = 0.05;
const A = Math.PI / 180, strandAt = N => eastAt(STRAND.line, N), topAt = N => eastAt(TOP.line, N);
/** how deep the steps of a flight are, and which of them lies `d` metres from its head (0 the first) */
export const tread = f => (f.first ? (f.e0 - f.e1 - f.first) / (f.steps - 1) : (f.e0 - f.e1) / f.steps);
const stepAt = (f, d) => { const t = tread(f), i = d < (f.first ?? t) ? 0 : 1 + Math.floor((d - (f.first ?? t)) / t); return f.y0 + (f.y1 - f.y0) * Math.min(f.steps, i + 1) / f.steps; };
export const flights = (() => { let F = null; return () => { if (F) return F; const S = STAIRS, y0 = ground(S.top + 1.5, S.n) + LIFT, y1 = ground(S.foot - 0.8, S.n) + LIFT, Z = ZIGZAG, z0 = ground(22, -481.2) + LIFT, z1 = ground(-1.2, -473.2) + LIFT, long = Z.runs.map(([a, b]) => Math.abs(a - b)), all = long.reduce((s, v) => s + v, 0); let y = z0; const O = [{ e0: S.top, e1: S.foot, n: S.n, w: S.w, steps: S.steps, first: S.first, cheek: S.cheek, y0, y1 }]; Z.runs.forEach(([a, b, n], i) => { const d = (z0 - z1) * long[i] / all; O.push({ e0: a, e1: b, n, w: Z.w, steps: Math.round(d / 0.18), y0: y, y1: y - d }); y -= d; }); return (F = O); }; })();
/** from the walk to the head of the long flight: a paved landing [E0, E1, N0, N1], its height at either end */
export const HEAD = () => { const f = flights()[0], e = topAt(STAIRS.n) - TOP.w / 2 + 0.1; return { e0: STAIRS.top, e1: e, n0: STAIRS.n - 2.0, n1: STAIRS.n + 2.0, y0: f.y0, y1: ground(e + 0.3, STAIRS.n) + LIFT }; };
/** the landings between the short flights: [E0, N0, E1, N1, height] */
export const landings = () => { const f = flights().slice(1); return ZIGZAG.turns.map(([a, n, c, e], i) => [Math.min(a, c) - 1.0, Math.min(n, e) - ZIGZAG.w / 2, Math.max(a, c) + 0.1, Math.max(n, e) + ZIGZAG.w / 2, f[i].y1]); };
let day = '2022-10-29', sea = SEA; export const setDay = d => { day = d; sea = DAYS[d].sea; };
/** what he stands on at [E, N], or null where he may not go */
export function walk(E, N) {
  for (const f of flights()) if (Math.abs(N - f.n) < f.w / 2 - 0.1 && E <= f.e0 && E >= f.e1) return stepAt(f, f.e0 - E);
  for (const [x0, n0, x1, n1, y] of landings()) if (E > x0 + 0.1 && E < x1 && N > n0 + 0.1 && N < n1 - 0.1) return y;
  { const h = HEAD(); if (E >= h.e0 && E <= h.e1 && N > h.n0 + 0.15 && N < h.n1 - 0.15) return h.y0 + (h.y1 - h.y0) * (E - h.e0) / (h.e1 - h.e0); }
  if (N < 168 && N > -560) {
    const t = topAt(N), d = E - t; if (d > -TOP.w / 2 - 0.08 && d < TOP.w / 2 - 0.15) return ground(E, N) + LIFT;                  // the walk
    if (Math.abs(d + WALL.off) < WALL.w / 2 + 0.08 && !GAPS.some(([a, b]) => N > a && N < b)) return ground(E, N) + WALL.h;       // on the low wall
    if (GAPS.some(([a, b]) => N > a + 0.3 && N < b - 0.3) && d <= -TOP.w / 2 && d > -TOP.w / 2 - 2.4) return ground(E, N) + LIFT;  // through it, to the stairs and the ramps
  }
  for (const L of RAMPS.lines) if (near(L, E, N) < RAMPS.w / 2 - 0.2) return ground(E, N) + LIFT;
  const s = N < 176 && N > -560 ? strandAt(N) : null; if (s !== null && E < s + STRAND.w / 2 + 0.3 && E > still(N, sea) + 1.5) {
    if (HUTS.some(h => Math.hypot(E - h.at[0], N - h.at[1]) < 3.2) || BINS[day].some(b => Math.hypot(E - b[0], N - b[1]) < 0.55) || Math.hypot(E - SHOWER[0], N - SHOWER[1]) < 0.4 || (day === '2022-10-29' && Math.abs(E - TRUCK[0]) < 1.3 && Math.abs(N - TRUCK[1]) < 3.1) || NETS.some(n => n.some(p => Math.hypot(E - p[0], N - p[1]) < 0.3))) return null;
    if (Math.abs(N - DRAIN.from[1]) < DRAIN.w / 2 + 0.3 && E < DRAIN.from[0] + 0.3) return null; return ground(E, N) + (Math.abs(E - s) < STRAND.w / 2 ? LIFT : 0);
  }
  return null;
}
export const onStrand = (E, N, m = 0) => N < 285 && N > -616 && Math.abs(E - strandAt(N)) < STRAND.w / 2 + m;
export const onTop = (E, N) => N < 250 && N > -615 && E - topAt(N) > -TOP.w / 2 - 0.3;
export const onRamp = (E, N, m = 0) => RAMPS.lines.some(L => near(L, E, N) < RAMPS.w / 2 + m);
/** the paved piece between the flight's foot and the Strand */
export const APRON = 2.9;
export const onApron = (E, N, m = 0) => E > STAIRS.foot - APRON - m && E < STAIRS.foot + 0.3 && Math.abs(N - STAIRS.n) < 1.6 + m;
export const onStairs = (E, N, m = 0) => (E > STAIRS.top - 0.1 && E < topAt(STAIRS.n) && Math.abs(N - STAIRS.n) < 2.1 + m) || flights().some(f => Math.abs(N - f.n) < f.w / 2 + (f.cheek ?? 0) + m && E < f.e0 + m && E > f.e1 - m) || landings().some(([x0, n0, x1, n1]) => E > x0 - m && E < x1 + m && N > n0 - m && N < n1 + m);
export const BOUNDS = { x0: -110, x1: 28, z0: -170, z1: 560 };
export { inside, near, topAt, strandAt, A };

const E0 = 1.52, on = (E, N, eye = E0) => +((walk(E, N) ?? ground(E, N)) + eye).toFixed(2), at = (E, N, h, p, eye) => [E, on(E, N, eye), -N, h, p];
/** the places he can be put (made when asked for: the ground is read then) */
export const views = () => ({
  'ngoi': { name: 'Chỗ ngồi, bờ tường thấp', pose: at(topAt(112.5) - WALL.off, 112.5, 252.6, 1.5, 0.80), phase: '2022-10-29' },
  'bac-thang': { name: 'Đầu bậc thang, Avenue C', pose: at(-1.3, -76.9, 262, -9), phase: '2022-10-29' },
  'dau-doc': { name: 'Đầu bậc thang, giữa Avenue F và G', pose: at(topAt(-471.3) - 1.9, -471.3, 267.2, 5.5), phase: '2019-09-28' },
  'ven-duong': { name: 'Vỉa hè trên bờ, Avenue G', pose: at(topAt(-531.5) - 1.9, -531.5, 266.2, 5.5), phase: '2019-09-28' },
  'cat': { name: 'Xuống bãi cát', pose: at(-62, -60, 250, 2) },
  'loi-di': { name: 'Lối đi dưới bãi', pose: at(-29.6, -30, 356, 0) },
});
