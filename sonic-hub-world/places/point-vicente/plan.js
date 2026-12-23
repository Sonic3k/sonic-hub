/* The bluff at Point Vicente, Rancho Palos Verdes, as measured: the height model of the U.S. Geological Survey (relief.js), the paths, the terrace, the centre and the palms of OpenStreetMap (as they stood
   there on 23/12/2026), and where he stood, solved from his pictures (EVIDENCE.md). Here places are written [E, N]: metres east and north of the lighthouse's mapped point; the engine's own axes are
   x = E, z = −N, y = metres above the sea. */
import { RELIEF } from './relief.js';

/* ── the ground ── */
const got = new Map();
/** a grid of relief.js, read once: { x, n, step, w, h, at(i, j) metres } */
export function grid(id) {
  if (!got.has(id)) { const g = RELIEF.find(r => r.id === id), s = atob(g.data), a = new Int16Array(s.length / 2); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(2 * i) | (s.charCodeAt(2 * i + 1) << 8); got.set(id, { ...g, data: null, at: (i, j) => a[j * g.w + i] * g.unit }); }
  return got.get(id);
}
export const inGrid = (g, E, N, m = 0) => E >= g.x + m && N >= g.n + m && E <= g.x + (g.w - 1) * g.step - m && N <= g.n + (g.h - 1) * g.step - m;
const lerp = (g, E, N) => { const a = (E - g.x) / g.step, b = (N - g.n) / g.step, i = Math.min(g.w - 2, Math.max(0, Math.floor(a))), j = Math.min(g.h - 2, Math.max(0, Math.floor(b))), u = a - i, v = b - j; return (g.at(i, j) * (1 - u) + g.at(i + 1, j) * u) * (1 - v) + (g.at(i, j + 1) * (1 - u) + g.at(i + 1, j + 1) * u) * v; };
/** the ground's height above the sea at [E, N], from the finest grid that has it */
export const ground = (E, N) => { for (const id of ['near', 'head', 'coast', 'hills']) { const g = grid(id); if (inGrid(g, E, N)) return lerp(g, E, N); } return -2; };

export const LIGHT = { at: [-1, 5], foot: 39.5, top: 60 };          // the lighthouse: its mapped place; 67 feet tall, 197 above the sea (its own panel)
export const SEA = 0.95;                                             // the water's level in the same heights (the model has the water between 0 and 1 m; his pictures' stones are bare to about here)
export const HORIZON = 13050;                                        // where the sea ends for an eye 44 m over it: the flat sheet of water stops there, so that its edge stands as low as the round earth's

/* ── what the map has ── */
export const inside = (P, E, N) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > N) !== (P[j][1] > N) && E < (P[j][0] - P[i][0]) * (N - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
export const near = (L, E, N) => { let d = 1e9; for (let i = 1; i < L.length; i++) { const [a, b] = L[i - 1], [c, e] = L[i], u = c - a, v = e - b, t = Math.max(0, Math.min(1, ((E - a) * u + (N - b) * v) / (u * u + v * v || 1))); d = Math.min(d, Math.hypot(E - a - t * u, N - b - t * v)); } return d; };
export const TRAIL = [[-112.2, 355], [-110.5, 350.8], [-109.5, 345.7], [-109.2, 342], [-109.8, 336.4], [-111.1, 333.2], [-112.4, 330], [-115.2, 325.2], [-116.7, 318.8], [-116.8, 314.4], [-115.6, 311.5], [-113.4, 309], [-108.2, 306.3], [-105.9, 305.2], [-98.7, 302.5], [-94.8, 300.1], [-91.6, 298], [-83.9, 292.2], [-80.6, 290.6], [-76.2, 288.3], [-67.6, 286.7], [-56.9, 284.9], [-52.3, 284], [-44.1, 281.6], [-38.9, 276.6], [-37.1, 271], [-36.4, 266.3], [-37.4, 255.4], [-37.3, 250.2], [-35.6, 245.6], [-31.7, 239.9], [-24, 232.8], [-19.7, 226.1], [-14.9, 216.7], [-10.6, 209.8], [-4.8, 206.4], [6.1, 202.6], [14, 199.1], [22.3, 192.7], [30.1, 181.6], [34.6, 172.8], [37.2, 166.5], [39.2, 160.5], [39.5, 158.9], [39.6, 153.2], [38.5, 150.8], [36.7, 148.8], [36.9, 145.9], [36.7, 143.3], [35.3, 140.9], [33.5, 138.9], [33.2, 134.4], [33.4, 124.2]];
/** the garden's small paths: up from the trail to the round one, and on to the terrace */
export const GARDEN_PATHS = [[[-98.7, 302.5], [-96.3, 303.9], [-92.8, 307.7], [-90.6, 312.7]], [[-86.2, 316.1], [-87.7, 317.2], [-89.5, 317.2], [-90.9, 316.1], [-91.3, 314.3], [-90.6, 312.7], [-89, 311.9], [-87.3, 312.2], [-86, 313.5], [-86.2, 316.1]], [[-86.9, 316.8], [-84.6, 320.2], [-86, 323.2]]];
/** two steps off the trail to the rail, where he stood for his pictures of 15:36 and 15:38 */
export const SPURS = [[[-109.6, 307], [-111.7, 303.5]], [[-5.4, 206.6], [-3.2, 200.7]]];
export const TERRACE = { y: 43.05, area: [[-84, 320.8], [-87, 322], [-92.3, 318.5], [-97.6, 319.4], [-100.6, 323.3], [-99.1, 324.8], [-98.6, 329.5], [-97.5, 330.2], [-96.6, 334.3], [-95.7, 337], [-95.1, 342], [-95.1, 344.5], [-92, 344], [-93.6, 333], [-94.6, 326.7], [-88, 325.6], [-83.6, 322.2]],
  wall: [[-87, 322], [-92.3, 318.5], [-97.6, 319.4], [-100.6, 323.3], [-99.1, 324.8], [-98.6, 329.5]], rail: [[-98.6, 329.5], [-97.5, 330.2], [-96.75, 333.6]], high: 1.22 };
/** the broad steps between the trail and the terrace: their foot and their head, 18 of them */
export const STEPS = { foot: [[-107.2, 336], [-107.5, 346.6]], head: [[-96.6, 334.6], [-98.2, 352]], y0: 40.55, y1: TERRACE.y, n: 18 };
export const CENTRE = [[-47.9, 311.9], [-45.7, 312], [-58.9, 296], [-74.6, 308.9], [-69.6, 315], [-72.1, 317.1], [-77, 316.7], [-88, 325.6], [-94.6, 326.7], [-93.6, 333], [-92, 343.7], [-74.6, 341], [-76.4, 330.1], [-52.2, 332.5], [-51.5, 327.5], [-43.9, 324.9], [-36.7, 325.6]];
export const GARDEN = [[-107.2, 335], [-113.1, 322.6], [-114.4, 317.3], [-113.1, 314.1], [-109.6, 310.1], [-98.9, 305.4], [-89, 299.6], [-79.6, 291.5], [-73.6, 289.3], [-57.4, 286.5], [-51.6, 288.4], [-54, 292.7], [-66.6, 292], [-72, 300], [-78, 305.5], [-82, 310], [-82.4, 318], [-87, 321.6], [-92.3, 318], [-97.8, 318.9], [-101, 323.3], [-99.5, 325], [-99, 329.5], [-97, 334.3]];
/** the brown rail along the edge: the park's mapped edge, moved a step out where he stood at it */
export const FENCE = [[31.3, 146.9], [28.3, 156.8], [18.8, 175.4], [1.2, 195.2], [-3.5, 200.05], [-27.3, 223.9], [-42.2, 249.9], [-49.8, 253.7], [-51.3, 267.4], [-59.1, 274.8], [-68.4, 275], [-80.2, 280.9], [-89.3, 294.9], [-111.6, 302.85], [-117, 304.9], [-123.4, 305.8], [-124.2, 313], [-121, 340.9], [-124.4, 370.2], [-130, 384.1], [-131.4, 393.5], [-138.8, 409]];
/** the palms round the lighthouse as the map has them: [E, N, how high the top of its crown stands over the sea] (heights read from IMG_3467 and 3468; the rest by their neighbours) */
export const PALMS = [[9, 5, 61.8], [22, 5, 53.4], [30, -6, 53.6], [30, -16, 53.4], [23, 26, 56.5], [38, -6, 56], [29, 16, 57], [49, -14, 57], [45, -6, 57.5], [15, 59, 55], [31, 43, 57], [53, -11, 56], [57, -15, 57], [46, 9, 57.5], [45, 15, 58], [59, -8, 57], [54, 14, 57], [50, 20, 58], [61, 7, 57], [70, -7, 57], [56, 19, 58], [38, 53, 58.6], [69, 7, 57], [63, 17, 57], [60, 23, 57.5], [67, 13, 57], [55, 32, 58], [51, 48, 58], [46, 58, 58.5], [79, 14, 57], [43, 73, 58], [55, 65, 58], [46, 81, 57], [92, 24, 57], [53, 80, 57], [63, 71, 57], [98, 25, 57], [72, 62, 57], [62, 87, 56], [53, 98, 56], [91, 59, 57], [108, 59, 57]];
/** rocks out in the water, each found where the line of sight of IMG_3467 or 3468 meets the sea: [E, N, across] */
export const SKERRIES = [[-215.8, -271.5, 17], [-135.3, -170.4, 4.4], [-138.8, -125.6, 11], [-134, -26, 5], [-103.7, 26.5, 4.2], [-118.8, 60.3, 3.4], [-91.6, 19, 10], [-111, 36.5, 3.6], [-78.1, 62, 6.2], [-92.2, 161.9, 9], [-91.3, 175.1, 6], [-97.5, 157.2, 2.3], [-104.2, 164.5, 2.2], [-127.2, 161.9, 2.5], [-102.1, 186.6, 1.7], [-87.5, 180.3, 3.2], [-105.1, 182.1, 1.5], [-110.8, 183.6, 1.5], [-91.8, 54.8, 2.6]];

/* ── where he may walk: the trail, the garden's paths, the terrace and the steps; nowhere else ── */
const stepAt = (E, N) => { const { foot: [a, b], head: [c, d] } = STEPS, P = [a, c, d, b]; if (!inside(P, E, N)) return null; const v = (N - a[1]) / (b[1] - a[1]), ew = a[0] + (b[0] - a[0]) * v, ee = c[0] + (d[0] - c[0]) * v; return Math.max(0, Math.min(1, (E - ew) / (ee - ew))); };
export const LIFT = 0.07;                                            // the paths lie this much over the ground's own mesh
/** the height he stands at, or null where he may not go */
export function walk(E, N) {
  const t = stepAt(E, N); if (t !== null) return STEPS.y0 + (STEPS.y1 - STEPS.y0) * Math.min(1, Math.ceil(t * STEPS.n) / STEPS.n);
  if (inside(TERRACE.area, E, N)) { const w = Math.min(near(TERRACE.wall, E, N), near(TERRACE.rail, E, N)), c = near([...CENTRE.slice(6, 11)], E, N); return w < 0.45 || c < 0.3 ? null : TERRACE.y; }
  if (near(TRAIL, E, N) < 1.2 || GARDEN_PATHS.some(p => near(p, E, N) < 0.8) || SPURS.some(p => near(p, E, N) < 0.6)) return ground(E, N) + LIFT;
  return null;
}
export const BOUNDS = { x0: -118.5, x1: 41.5, z0: -351.5, z1: -123.4 };

const E0 = 1.55, on = (E, N, eye = E0) => +(walk(E, N) + eye).toFixed(2);
/** the places he can be put, each with the day's own direction. (made when asked for: the ground is read then) */
export const views = () => ({
  'cua': { name: 'Bên hàng rào', pose: [-111.7, on(-111.7, 303.5), -303.5, 176, 3] },
  'vuon': { name: 'Trong vườn', pose: [-91.4, on(-91.4, 313.6), -313.6, 172, 2] },
  'gan': { name: 'Gần hải đăng', pose: [-3.2, on(-3.2, 200.7), -200.7, 201, 3] },
  'cuoi': { name: 'Cuối lối mòn', pose: [34, on(34, 125.5), -125.5, 299.5, 2] },
  'bac': { name: 'Chân bậc đá', pose: [-109.1, on(-109.1, 335.9), -335.9, 88, 6] },
  'san': { name: 'Sân đá', pose: [-92.6, on(-92.6, 321.8), -321.8, 186, 0] },
});
