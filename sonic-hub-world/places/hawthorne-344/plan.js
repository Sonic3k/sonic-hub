/* Hawthorne Boulevard from Carson Street to Del Amo Circle, Torrance, as measured: the ground from the height model of the U.S. Geological Survey (relief.js); the kerbs, lanes, crosswalks and the round roofs read off the public aerial
   picture of 2022 (NAIP) and set back to 2015 by his own pictures of 30/8/2015; the houses' outlines and heights from OpenStreetMap; where he stood, solved from those pictures (EVIDENCE.md). Places are written [E, N]: metres east
   and north of 33.832825 N, 118.352617 W; the engine's x = E, z = −N, y = metres above the sea (NAVD88). */
import { RELIEF } from './relief.js';
import { reliefOf } from '../../engine/coast.js';
import { inside, near } from '../../engine/laid.js';
const model = reliefOf(RELIEF, ['gan', 'doi']); export const { grid, inGrid } = model; export { inside, near };
const G = grid('gan'), x0 = G.x, x1 = G.x + (G.w - 1) * G.step, n0 = G.n, n1 = G.n + (G.h - 1) * G.step;
/** how high the ground lies there; past the measured square, as at its rim, going over into the level of the town */
export const ground = (E, N) => { const e = Math.max(x0, Math.min(x1, E)), n = Math.max(n0, Math.min(n1, N)), h = model.ground(e, n), d = Math.hypot(E - e, N - n); return d ? h + (25.5 - h) * Math.min(1, d / 260) : h; };
export const UP = 0.15;                                                                                  // (a walk's height over the road beside it)

/* ── the boulevard ── */
/** its two kerbs, straight as a rule from one end to the other: how far east they lie at a northing. South of Carson the east one stands back for a lane to turn; north of Del Amo Circle the west one */
export const kw = N => { const e = -37.5 - 0.1344 * N; return N < 124 ? e : N < 177 ? e - 4.5 * Math.min(1, (N - 124) / 2) * Math.min(1, (177 - N) / 22 + 0.75) : e - 3.4 * Math.max(0, 1 - (N - 177) / 45); };
export const ke = N => (N < -168 ? 1.1 - 0.136 * N : -3.5 - 0.1325 * N);
/** the raised middle, from south to north: [N, its west edge, its east edge] — a thin bar of concrete where the lanes to turn left run beside it, broad and planted between */
export const MEDIAN = [
  [[-620, 60.4, 66], [-420, 36.5, 41.5], [-330, 20.4, 26.6], [-300, 16.4, 22.6], [-276, 13.6, 20.2], [-262, 12.2, 15.6], [-250, 10.8, 12.6], [-240, 9.6, 11.4], [-205, 5.0, 7.0], [-170, 0.6, 2.6]],
  [[-134.2, 0.15, 1.3], [-129.4, -0.5, 0.75], [-99, -4.1, -3.1], [-80, -6.8, -5.8], [-60, -9.9, -8.7], [-45, -12.2, -10.9], [-37, -14.8, -12.2], [-30, -17.6, -12.8], [-20, -21.2, -14.7], [-10, -21.9, -16.1], [0, -22.5, -17.2], [10, -24.8, -19.6], [20, -26.4, -22.6], [37, -28.2, -26.2], [45, -30.9, -28.1], [65, -32.9, -30.3], [86.5, -34.9, -32.7]],
  [[-139.4, 0.9, 1.9], [-138, 0.7, 1.9]],
  [[123.4, -35.7, -34.4], [126, -36.0, -34.6], [150, -39.4, -38.2], [170, -41.6, -40.2], [190, -45.6, -42.6], [205, -49.4, -44.2], [240, -53.6, -50.4], [440, -80, -76]],
];
/** what is painted on it: lines along it as [kind, [E, N] …]: 'd' white dashes (seven feet and seventeen between, as his pictures have them), 'w' a white line, 'y' a yellow one along the raised middle */
const L = (N, w) => [w + (N < 0 ? 0 : 0), N], lane = (a, b, f, s = 12) => { const P = []; for (let i = 0; i <= Math.ceil(Math.abs(b - a) / s); i++) { const N = a + (b - a) * i / Math.ceil(Math.abs(b - a) / s); P.push([f(N), N]); } return P; }; void L;
const med = (N, k) => { for (const M of MEDIAN) if (N >= M[0][0] - 0.01 && N <= M[M.length - 1][0] + 0.01) for (let i = 1; i < M.length; i++) if (N <= M[i][0] + 0.01) { const a = M[i - 1], b = M[i], t = (N - a[0]) / (b[0] - a[0]); return a[k] + (b[k] - a[k]) * t; } return null; };
export const medianAt = N => { const w = med(N, 1); return w === null ? null : [w, med(N, 2)]; };
export const PAINT = [
  // southbound, between the two crossings: four lanes, then two more to turn left at Carson
  ...[4.2, 7.25, 10.2].map(o => ['d', lane(84, -119, N => kw(N) + o)]), ['w', lane(-119, -127.6, N => kw(N) + 4.2)], ['w', lane(-119, -127.6, N => kw(N) + 7.25)], ['w', lane(-49, -127.6, N => kw(N) + 13.4)], ['w', lane(-49, -127.6, N => kw(N) + 16.15)],
  // northbound: four lanes, and one to turn left at Del Amo Circle
  ...[3.95, 7.25, 10.7].map(o => ['d', lane(-128.2, 76, N => ke(N) - o)]), ['w', lane(-133.4, -98, N => ke(N) - 11.05)], ['w', lane(76, 86.4, N => ke(N) - 4.05)], ['w', lane(76, 86.4, N => ke(N) - 7.4)], ['w', lane(31, 86.4, N => ke(N) - 13.6)],
  // north of Del Amo Circle
  ...[4.0, 7.2, 10.1].map(o => ['d', lane(128, 440, N => ke(N) - o)]), ...[4.0, 7.0, 10.0].map(o => ['d', lane(142, 440, N => -37.5 - 0.1344 * N + o)]), ['w', lane(127.6, 176, N => -37.5 - 0.1344 * N - 0.2)], ...[10.4, 13.2].map(o => ['w', lane(127.6, 178, N => -37.5 - 0.1344 * N + o)]),
  // south of Carson
  ...[4.1, 7.4, 10.4].map(o => ['d', lane(-172, -620, N => kw(N) + o)]), ...[4.4, 7.7, 10.8].map(o => ['d', lane(-182, -620, N => ke(N) - o)]), ['w', lane(-169, -182, N => ke(N) - 4.4)], ['w', lane(-169, -245, N => ke(N) - 14.2)],
  ...MEDIAN.filter(M => M.length > 2).map(M => ['y', M.map(([N, w]) => [w - 0.28, N])]),
];
/** where the traffic stops: [from, to] across the lanes */
export const STOPS = [[[-20.2, -128.2], [-1.1, -128.2]], [[4.0, -168.6], [22.9, -168.6]], [[-31.4, 84.6], [-15.6, 85.1]], [[-58.9, 127.4], [-36.6, 126.6]], [[-24.6, -150.6], [-23.7, -160.2]], [[27.4, -149.6], [24.5, -134.4]], [[-60.8, 105.6], [-59.8, 98]]];
/** crosswalks: the four corners of each, two white lines along it (2015) */
export const CROSS = [[[-21.4, -136.0], [14.1, -131.6], [17.7, -135.5], [-23.4, -139.6]], [[-24.4, -137.6], [-22.3, -160.8], [-18.1, -160.6], [-20.7, -137.2]], [[18.4, -135.2], [23.2, -160.2], [26.9, -159.6], [22.2, -134.4]], [[-14.2, -166.4], [19.0, -165.6], [21.6, -162.2], [-14.6, -162.6]],
  [[-50.0, 89.9], [-15.6, 91.0], [-15.2, 87.3], [-49.6, 86.2]], [[-59.8, 126.8], [-20.6, 125.0], [-20.4, 121.6], [-59.6, 122.8]], [[-62.0, 121.4], [-57.6, 95.6], [-54.0, 95.2], [-58.4, 121.6]]];

/* ── the streets across it: [the north kerb, the south kerb], each from west to east ── */
export const CARSON = { west: [[[-420, -168], [-300, -158.5], [-200, -152], [-120, -146.5], [-60, -141.4], [-29, -138]], [[-420, -190], [-300, -180.5], [-200, -174], [-120, -168.5], [-60, -163.6], [-23, -161]]], east: [[[21.5, -133.9], [45, -132.6], [110, -128], [300, -118]], [[28.5, -160.2], [60, -159.4], [110, -156], [300, -146]]] };
export const CIRCLE = { west: [[[-330, 32], [-285, 78], [-250, 103], [-215, 114.6], [-170, 119], [-100, 119.3], [-69, 119.2]], [[-312, 12], [-268, 58], [-236, 81.5], [-205, 92.6], [-165, 97], [-100, 97.4], [-58.5, 97.2]]], east: [[[-13.6, 117.2], [30, 117], [70, 116], [120, 115]], [[-9.4, 98.2], [30, 98.2], [70, 97.6], [120, 97]]] };
/** the round corners between a street and the boulevard: kerb lines, each from the boulevard's kerb to the street's */
export const CORNERS = { nw: [[kw(-125), -125], [-20.95, -128.6], [-21.9, -132.2], [-24.4, -135.6], [-29, -138]], sw: [[-23, -161], [-19.4, -162], [-16.4, -164.4], [-14.9, -168], [kw(-172), -172]], ne: [[ke(-127.2), -127.2], [13.72, -128.9], [14.2, -130.6], [15.1, -132], [16.5, -133.1], [18.4, -133.8], [21.5, -133.9]], se: [[28.5, -160.2], [26.0, -161.6], [24.6, -164.4], [24.0, -168.6], [ke(-172), -172]],
  csw: [[-58.5, 97.2], [-54.4, 95.8], [-51.4, 93.2], [-49.8, 90], [kw(86.4), 86.4]], cnw: [[kw(127), 127], [-60.6, 124.6], [-62.6, 121.6], [-65.4, 119.7], [-69, 119.2]], cse: [[ke(86.6), 86.6], [-15.55, 90.6], [-15.5, 94.9], [-12.9, 95.4], [-11.3, 97.2], [-9.4, 98.2]], cne: [[-13.6, 117.2], [-16.8, 118], [-19.2, 120.2], [-20.3, 123.2], [ke(127), 127]] };

/* ── what stands beside it ── */
/** the bank's tower and the low curved house joined to it (OpenStreetMap; its corners as IMG_0931 has them): outlines from the south, against the clock; heights over the street */
export const TOWER = { P: [[-119.7, -6], [-91.3, 6.2], [-70.2, 30.4], [-84.4, 48.6], [-112.9, 34.5], [-132.4, 9.8]], foot: 26.8, top: 78.0, band: 3.9, bays: 17, floors: 12 };
export const BLOCK = { out: [[-122.8, -88.5], [-114.2, -82.6], [-107.9, -76.2], [-102.4, -69.1], [-97.9, -61.4], [-94.3, -53.2], [-91.8, -44.6], [-90.3, -35.7], [-90, -26.8], [-90.6, -18.4], [-91.5, -10.6]], deep: 20, foot: 26.4, top: 47.6, floors: 5 };
export const ROUNDS = [[-61.2, -6], [-59.4, -45.2], [-74, -84.9], [-101, -113.5]], ROUND = 16.3;
export const HOTEL = { P: [[-192.9, 174.3], [-173.9, 176.4], [-181.4, 229.9], [-200.3, 227.8]], stair: [[-189.2, 172.7], [-176.4, 174.5], [-176.7, 176.2], [-189.5, 174.6]], h: 39.3, low: [[-176.5, 195.2], [-150.5, 198.8], [-155.5, 234.5], [-181.5, 230.9]] };
export const BANK = { P: [[16.9, -127.6], [50, -127.6], [50, -105.8], [16.9, -105.8]], h: 5.6 };

/* ── where he stood on 30/8/2015 ── */
/** by the post of line 344 at Carson, and across from the hotel at Del Amo Circle, two hundred metres on (IMG_0922 to 0935, IMG_0936 to 0945) */
export const STOP = [12.3, -110], CIRCLE_STOP = [-10.3, 92.9];
export const POST = [12.32, -114.53], BIN = [12.42, -114.13], HYDRANT = [13.02, -117.22], SEAT = [17.2, -114.6];
/** the strips of bare earth between the kerb and the walk: from … to, going north; how far they lie from the kerb */
export const EARTH = [[-102.3, -65], [-59, -22], [-14, 24], [32, 66]], STRIP = [0.46, 1.83];
export const POST2 = [-12.6, 74.9];

/* ── the walk ── */
const sideE = (E, N) => { const a = E - ke(N); if (!(a > 0.2)) return false; if (N > -124.6 && N < -98.5) return a < 5.4; if (N >= -98.5 && N < 46) return a < 2.95; return a < 5 && ((N >= 46 && N < 90) || (N > 122 && N < 250) || (N < -166 && N > -330)); }, sideW = (E, N) => { const a = kw(N) - E; return a > 0.2 && a < 3.2 && ((N > -127 && N < 90) || (N > 125 && N < 250) || (N < -164 && N > -330)); };
const quad = (P, E, N) => inside(P, E, N);
/** the corners themselves, paved, and the front of the bank */
export const PAVED = [[[12.8, -122], [18.2, -122], [18.2, -128], [21.5, -130.2], [21.5, -133.7], [18.4, -133.6], [16.6, -132.9], [15.25, -131.85], [14.36, -130.5], [13.9, -128.9], [ke(-127.2) + 0.16, -127.2]], [[16.0, -105.2], [19.6, -105.2], [19.6, -126.2], [16.0, -126.2]], [[-24, -122], [-20.9, -122], [-21.2, -128.4], [-22.1, -132], [-24.6, -135.4], [-29, -137.8], [-31, -134.6], [-27, -131.6]], [[24.2, -172], [29, -172], [31, -164.6], [34, -160.6], [28.5, -160.4], [26.2, -161.8], [24.8, -164.6]], [[-23, -161.2], [-26, -164.4], [-19.6, -166.4], [-18.4, -173], [-14.6, -173], [-15.1, -168], [-16.6, -164.6], [-19.5, -162.2]],
  [[-14.4, 84], [-9.4, 84], [-7.8, 91], [-4, 95.6], [-3, 98], [-9.4, 98.1], [-11.4, 97.2], [-12.9, 95.4], [-15.3, 95.0], [-15.45, 92.6], [-15.05, 88]], [[-49.4, 86], [-52.8, 86], [-54, 91], [-60, 93.8], [-60, 97], [-54.5, 95.6], [-51.6, 93], [-50, 89.8]], [[-60.2, 128], [-63.8, 128], [-66, 122.8], [-71, 122.4], [-69, 119.4], [-65.4, 119.9], [-62.8, 121.8], [-60.9, 124.8]], [[-20.1, 128], [-15.4, 128], [-14.4, 121], [-10, 120], [-13.4, 117.4], [-16.9, 118.2], [-19, 120.4], [-20.1, 123.4]]];
/** the broad gutter of concrete across the mouth of the mall's new street (IMG_0936): its west edge, its east edge */
export const DISH = [[[-15.9, 85], [-16.7, 89], [-17.2, 92], [-17.6, 95.5], [-18.4, 100.2], [-19.1, 105.6], [-19.9, 112], [-20.6, 118.4]], [[-14.85, 85], [-15.4, 89], [-15.6, 92], [-15.5, 95], [-16.2, 100.2], [-16.9, 105.6], [-17.8, 112], [-18.4, 117.6]]];
/** the lawns and paths before the round houses, south of the tower */
const LAWN = [[-24.6, -124], [-28.4, -132], [-40, -138], [-84, -141], [-96, -134], [-84, -112], [-88, -98], [-96, -92], [-108, -84], [-100, -70], [-92, -52], [-87.4, -34], [-87, -12], [-80, -4], [-77, 8], [-64, 24], [-62, 40], [-52, 52], [-46.6, 52]];
/** where he crosses: each crossing, and a step more at both its ends, up the ramp */
const OVER = CROSS.map(([p, q, r, s]) => { const on = (a, c) => { const l = Math.hypot(c[0] - a[0], c[1] - a[1]); return [c[0] + (c[0] - a[0]) / l * 2.6, c[1] + (c[1] - a[1]) / l * 2.6]; }; return [on(q, p), on(p, q), on(s, r), on(r, s)]; });
/** the height he walks at, or null where he cannot go */
export function walk(E, N) {
  if (POLES.some(([e, n, r]) => Math.hypot(E - e, N - n) < (r ?? 0.11) + 0.22)) return null;
  if (sideE(E, N) || sideW(E, N) || PAVED.some(P => quad(P, E, N))) return ground(E, N) + UP;
  if (OVER.some(P => quad(P, E, N))) return ground(E, N) + 0.03;
  if (quad(LAWN, E, N) && !ROUNDS.some(([e, n]) => Math.hypot(E - e, N - n) < ROUND - 0.6)) return ground(E, N) + UP;
  return null;
}
/** what stands on the walks: [E, N, how thick] */
export const POLES = [[...POST, 0.06], [...BIN, 0.24], [...HYDRANT, 0.16], [14.2, -128.15, 0.2], [...SEAT, 0.5], [...POST2, 0.06], [10.47, -101.7, 0.05], [8.92, -87.1, 0.07], ...[-41, 10, 61].map(n => [ke(n) + 0.63, n, 0.13]), [-15.3, -171.8, 0.2], [-17.7, -161.2, 0.2], [30, -161.6, 0.2], [22.4, -166.8, 0.1], [-26.6, -135.2, 0.2], [-22.6, -148.8, 0.1], [26.1, -147, 0.1], [-66.1, 119.9, 0.2], [-61.8, 123.7, 0.1], [-17.2, 117.8, 0.2], [-52.6, 92.9, 0.1], [-51.2, 84.6, 0.2]];
export const HORIZON = 9000, BOUNDS = { x0: -110, x1: 40, z0: -252, z1: 332 };
export function views() {
  const eye = ([E, N]) => ground(E, N) + UP + 1.6, V = (at, h, p, name) => ({ name, pose: [at[0], eye(at), -at[1], h, p] });
  return { 'tram-344': V(STOP, 301, 6, 'Trạm xe buýt 344'), 'nga-tu-carson': V([11.6, -110], 190.5, 4, 'Ngã tư Carson St'), 'doi-dien-doubletree': V(CIRCLE_STOP, 293, 5, 'Góc Del Amo Circle') };
}
