/* Emerald Street by the park, Torrance, the night of 14/12/2022, 22:38: he sits at the wheel of his parked car. Everything as measured: the ground (relief.js), the houses' outlines (town.js), the kerbs, the trees, the wall and the parked cars by where his
   four pictures see them (EVIDENCE.md). Places are written [E, N]: metres east and north of the middle of his car — 33.841403 N, 118.359388 W, the South Bay world's (3289.6, 9011.5) —; the engine's axes are x = E, z = −N, y = metres over the roadway under him.
   The car stands at the north kerb and looks west: ahead is −E, its right side is +N. */
import { RELIEF } from './relief.js';
import { reliefOf } from '../../engine/coast.js';
export const DAY = '2022-12-14';
const R = reliefOf(RELIEF, ['gan']), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), step = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
/** a point of the South Bay world, as this place writes it */
export const at = (x, z) => [+(x - 3289.6).toFixed(2), +(9011.5 - z).toFixed(2)];

/* ── the streets: both run with the compass here ── */
export const ROAD = { n: 1.25, s: -13.6, gn: 0.7, gs: 0.6, w: -620, e: 236 };                      // Emerald Street from kerb to kerb, the concrete of its gutters, how far it is laid
export const LADEENE = { w: -82.8, e: -70.1, n: 232, r: 7.2 };                                      // Ladeene Avenue comes in from the north, west of the park; r: its corners
export const KERB = 0.15;
const mid = (ROAD.n + ROAD.s) / 2, half = (ROAD.n - ROAD.s) / 2, crown = N => 0.11 * (1 - ((N - mid) / half) ** 2), y0 = R.ground(0, mid) + crown(0);
/** the roadway of Emerald Street: the measured ground along its middle, a little higher there than at its gutters */
const road = (E, N) => R.ground(E, mid) + crown(clamp(N, ROAD.s, ROAD.n)) - y0;
/** how far outside the kerbs a spot lies (below nought: on a roadway) */
export function out(E, N) {
  const s = N > mid ? N - ROAD.n : ROAD.s - N; if (N < mid || s <= -0.001) return s;
  const a = E > (LADEENE.w + LADEENE.e) / 2 ? E - LADEENE.e : LADEENE.w - E, r = LADEENE.r; if (a <= 0) return a; if (a < r && s < r) return r - Math.hypot(r - a, r - s) < 0 ? r - Math.hypot(r - a, r - s) : Math.min(a, s, r - Math.hypot(r - a, r - s)); return Math.min(a, s);
}
/** the ground without the kerb's step */
export function ground(E, N) {
  if (N <= ROAD.n && N >= ROAD.s) return road(E, N); const g = R.ground(E, N) - R.ground(0, 0) - 0.02;
  if (N > ROAD.n) { const k = step(0, 9, N - ROAD.n); return road(E, ROAD.n) * (1 - k) + g * k; }
  const k = step(0, 5.2, ROAD.s - N); return road(E, ROAD.s) * (1 - k) + g * k;
}
export const floorAt = (E, N) => ground(E, N) + (out(E, N) > 0 ? KERB : 0);

/* ── what stands along the street, by his pictures ── */
/** the willow-leaved trees of the parkway: [E, N, trunk's radius, crown, height, where the trunk parts, how far north of its foot the crown's middle lies] */
export const WILGAS = [[-3.5, 3.0, 0.27, 5.4, 10.2, 1.9, 0.0], [-12.4, 2.45, 0.17, 4.2, 9.6, 2.3, 1.75], [-19.9, 2.4, 0.15, 3.8, 9.0, 2.0, 1.55], [-29.6, 2.3, 0.19, 4.8, 9.6, 2.2, -0.6]];
/** the great dark trees before the storage's wall (IMG_1311): …, their height, how far east of its foot the crown's middle lies */
export const DARK = [[1.8, -19.4, 0.36, 4.7, 25.2, 0.1], [-10.0, -19.2, 0.30, 4.4, 23.2, 0.7], [-18.6, -19.3, 0.27, 3.3, 18.4, 1.6], [-25.0, -19.2, 0.33, 5.9, 23.6, 1.0], [-38.6, -19.1, 0.32, 6.2, 21.8, -1.4]];
export const WALL = { n: -20.3, top: 3.15, band: 0.46, e: 23.6, office: -44.4, gap: [-2.35, 0.28, 2.3] };   // the storage's wall of painted blocks along the street, its band; the gap in it: from, to, how deep
export const OFFICE = { w: -57.65, e: -44.4, n: -20.3, s: -29, over: 3.2, top: 6.05 };                      // its office: the upper floor stands out over the lower
export const SIGN = { e: -26.5, n: [-14.1, -16.0], y: [3.3, 5.1], post: -14.3 };
export const NOPARK = [[-15.0, 1.72], [-73.0, -14.2]];
export const POLES = [[-26.4, 2.0, 11.6], [-90.6, 3.1, 11.4], [55.4, 3.5, 11.4], [23.0, -14.1, 11.0], [-86.4, 19.9, 9.2]];
export const LAMP = { p: [-28.2, 10.6, 0.66], pole: 0 };                                                    // the street lamp over him in all four pictures, on the first pole's arm (the engine's axes)
/** the cars at the kerbs: [E, N of the middle, heading, kind, colour] — kind: engine/world/carsizes.js; the little pick-up before him is built here (truck.js) */
export const TRUCK = [-15.5, -0.12];                                                                        // the middle of its rear bumper
export const CARS = [[-0.55, -12.65, 90, 0, '#0b0c0e'], [-7.9, -12.5, 90, 3, '#a9a596'], [-33.2, -12.5, 90, 4, '#101113'], [-41.2, -12.5, 90, 2, '#3a3d3c']];
/** the cars along Ladeene, before the houses (IMG_1308, 1309: a row of them; which and where, guessed but for the first four) */
export const ALONG = [[-72.0, 16.4, 180, 2, '#59636d'], [-72.0, 22.6, 180, 0, '#1a1c20'], [-72.1, 34.5, 180, 4, '#c9cbc8'], [-72.0, 41.4, 180, 2, '#b9bcbc'], [-72.0, 52.0, 180, 0, '#5b1a1c'], [-72.1, 58.2, 180, 1, '#33506e'], [-72.0, 71.0, 180, 3, '#d4d5d2'], [-72.0, 84.0, 180, 0, '#8b8f92'], [-81.0, 27.5, 0, 0, '#2b2e33'], [-81.0, 47.0, 0, 2, '#9a9da0'], [-81.0, 66.0, 0, 0, '#d9dad8'], [-81.0, 92.0, 0, 1, '#4a4e52']];
export const PARK = { w: -62, e: 23.4, lot: [-67.6, -27.6, 50.5, 76.5] };                                    // the park's lawn, its car park

/* ── where he sat ── */
/** his telephone in each picture, in the car's own axes (engine/world/camry.js: x to its right, y up, z to its back) */
export const EYE = [-0.36, 1.22, -0.10];
/** a point of the car → the place's axes [x, y, z]: the car looks west */
export const ofCar = ([x, y, z]) => [z, y, -x];
const seat = (h, pitch, p = EYE) => [...ofCar(p), h, pitch];
export const VIEWS = {
  'tay-lai': { name: 'Nhìn thẳng', pose: seat(272, -7) },
  'cong-vien': { name: 'Nhìn sang công viên', pose: seat(312, 1) },
  'ben-kia-duong': { name: 'Nhìn sang bên kia đường', pose: seat(214, 6) },
};
export { R as RAW };
