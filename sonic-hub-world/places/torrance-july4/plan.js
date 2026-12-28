/* The car park on Madrona Avenue by the Torrance Civic Center, the evening of 4/7/2021: he sits on the ground among the blankets at the edge of the lot and waits for the fireworks. Everything as measured: the ground (relief.js), the outlines of the
   buildings (town.js), the stalls, the cars, the palms and the walls by where his seven pictures and two clips see them (EVIDENCE.md). Places are written [E, N]: metres east and north of where he sat — 33.838741 N, 118.344535 W, the South Bay world's
   (4661.6, 9305.8) —; the engine's axes are x = E, z = −N, y = metres over the pavement under him. */
import { RELIEF } from './relief.js';
import { reliefOf } from '../../engine/coast.js';
export const DAY = '2021-07-04';
const R = reliefOf(RELIEF, ['gan', 'xa']), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), step = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
/** a point of the South Bay world, as this place writes it */
export const at = (x, z) => [+(x - 4661.6).toFixed(2), +(9305.8 - z).toFixed(2)];
const g0 = R.ground(0, 0);
const dem = (E, N) => R.ground(E, N) - g0, strip = (E, N) => E < LOT.w && N > -26.3 && N < 60, brim = N => dem(0.6, N) + 0.05;
/** the measured ground; the kerb he sat at is a step that the measurements round off: up to it the pavement goes on as it slopes */
export const ground = (E, N) => (E < 0.6 && !strip(E, N) && E > LOT.w - 0.03 && N > -26.3 && N < 60 ? Math.min(dem(E, N), brim(N) - 0.05 + 0.038 * (0.6 - E)) : dem(E, N));
export const KERB = 0.15;

/* ── the lot: he sits at its west kerb; the stalls lie across it, each line doubled, its two strokes joined at the far end ── */
export const LOT = { w: -0.7, e: 20.9, n: 44, s: -27.5 };                                             // west kerb; the kerb of the lawn at its east side; how far it runs
export const STALL = { e: 5.38, n: 0.29, step: 2.594, half: 0.271, slant: -0.029, wide: 0.10, from: -9, to: 9 };   // the strokes' far end, the first one's northing, their step (measured), numbered southward
export const LAWN_W = { w: -4.2, e: -0.86 };                                                           // the strip of lawn he and the others sat on, between the walk and the kerb
export const WALK = { w: -6.4, e: -4.2 };                                                              // the walk along Madrona Avenue; west of it bare earth to the street's kerb
export const MADRONA = { e: -8.7, me: -20.4, mw: -25.2, w: -34.4, n: 400, s: -330 };                   // its northbound roadway, the median, the southbound one
/** newer asphalt, darker, under the stalls at the lawn's kerb */
export const PATCH = [[11.9, -1.9], [20.9, -1.9], [20.9, -26.5], [14.9, -26.5], [14.5, -23.4], [11.6, -12.2]];
/** the island at the lot's south end, the lawn before the hall, the pool's lawn: outlines */
export const ISLAND = [[-4.2, -26.2], [-0.8, -26.4], [4.6, -30.4], [2.2, -34.2], [-3.6, -35.4], [-4.2, -34.8]];
export const LAWN1 = [[20.9, 1.6], [20.9, -14.8], [22.0, -20.8], [24.6, -22.6], [28.2, -21.4], [33.4, -16.4], [33.6, -11.0], [32.0, 1.6]];
export const POOLLAWN = [[23.6, -40.6], [27.2, -39.0], [30.2, -40.2], [31.0, -43.5], [18.6, -88], [6.4, -88], [8.4, -74], [13.6, -60], [17.2, -52], [20.4, -45.6]];
const inside = (P, E, N) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > N) !== (P[j][1] > N) && E < (P[j][0] - P[i][0]) * (N - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
/** does it lie on something with a kerb (a lawn, a walk)? */
export const raised = (E, N) => (E < LOT.w && E > MADRONA.e && N > -26.3 && N < 60) || inside(ISLAND, E, N) || inside(LAWN1, E, N) || inside(POOLLAWN, E, N);
/** the top of what has a kerb round it; west of the lot the lawn starts at its kerb's height and climbs to the walk as it was measured */
export const over = (E, N) => (strip(E, N) || (E < LOT.w + 0.02 && E > LOT.w - 0.2) ? Math.max(brim(N) + KERB, dem(E, N)) : dem(E, N) + KERB);
export const floorAt = (E, N) => (raised(E, N) ? over(E, N) : ground(E, N));
export { inside };

/* ── what stands round it ── */
export const HALL = { w: 14.2, s: 1.0, e: 31, n: 43, eave: 3.37, lid: 0.24, edge: 13.3, over: 0.63, door: [2.95, 4.3], grille: [4.4, 5.2], panels: [2.6, 5.25] };   // the hall of yellow brick: its west front, its south end, the underside of its flat roof and how thick its edge is, how far west and south the roof stands out; along the front (northings): the door, the grille beside it, the louvred panels over both
export const SCREEN = { e: 13.4, n: 3.04, s: -1.74, h: 1.75, t: 0.2 };                                 // the plain low wall before its door
export const HEDGE = { e: 12.4, w: 11.2, s: 5.7, n: 13.5, h: 1.9 };                                    // the hedge left of the door, a brick wall behind it
export const SODIUM = [13.72, 3.16, -3.86];                                                             // the lamp under the roof, over the door, that makes the pavement orange (the engine's axes)
export const PALM = { p: [23.5, -4.2], h: 16.8, crown: 18.3, lean: [0.55, -1.25], r: 0.165 };         // the tall palm the fireworks stood behind: its foot, its trunk, the middle of its crown, how far that lies from over its foot
/** more tall palms: [E, N, height of the crown, how far it leans east, north] */
export const PALMS = [[39.0, 0.6, 15.7, -0.3, 0.55], [42.5, 3.4, 15.6, 0, 0.2], [24.6, -40.6, 19.4, -1.07, -0.65], [22.0, -44.6, 16.7, 0, -0.1], [21.0, -43.8, 17.6, -1.6, -0.8], [18.4, -44.4, 15.4, -0.3, -0.1], [16.0, -43.4, 17.6, 0.2, 0.1], [17.2, -47.0, 14.6, 0, 0], [8.6, -41.2, 17.6, 0.4, 0.2], [5.6, -45.0, 17.0, -0.3, 0.3], [9.4, -46.6, 17.8, 0.5, 0], [2.4, -48.8, 17.2, 0.2, 0.2], [7.6, -50.2, 17.4, 0.4, -0.2], [4.2, -54.0, 16.6, 0, 0], [-7.4, -63, 17.0, 0.2, 0], [-0.4, -64.4, 16.4, 0.1, 0], [-8.0, -71.5, 17.0, 0.2, 0.1]];
export const FICUS = { p: [26.0, -17.0], r: 2.75, h: 6.0 };                                            // the round tree at the lawn's south end
export const GLOBE = { p: [21.95, -7.35], y: 1.17, r: 0.5 };                                           // the rings of a globe on a brown block
export const SIGNS = [[21.3, -9.6], [21.5, -14.0]];                                                    // the blue signs at the heads of the stalls
export const FLAGPOLE = [44.6, -4.8, 9.8];
export const LAMP = { p: [17.6, -25.0], h: 9.2, arm: 2.2, rise: 0.62, turn: 22 };                      // the lamp with two arms in the lot: its pole's top, how far each arm reaches and climbs; turn: the bearing its arms lie along
/** the other lamps of the lots: [E, N, the pole's top, how far its arm reaches, the arm's bearing, one arm or two, how bright each of them was: at 20:29 and at 20:41] */
export const LAMPS = [[67.3, -27.9, 8.7, 2.2, -16, 2, 60, 60], [49.7, -37.7, 8.6, 2.3, 30, 2, 60, 0], [113.1, -36.2, 8.3, 2.2, 10, 2, 8, 0], [108.6, -55.9, 8.1, 2.0, 25, 1, 26, 0], [82.2, -48.6, 8.5, 2.3, 30, 1, 60, 30], [90.2, -17.3, 9.0, 2.2, 190, 2, 0, 46], [81.9, -82.1, 8.9, 0.9, 210, 1, 60, 60], [40.4, -63.7, 8.1, 0.8, 200, 1, 80, 80], [60.3, -103.2, 7.8, 0.5, 60, 1, 60, 60]];
/** the cable that comes to the hall from over the street and passes over his head: its two ends (the engine's axes), how much it hangs. Three of his pictures have it, each from another side; the pole it comes from is guessed */
export const CABLE = { a: [14.0, 4.52, -1.28], b: [-36.6, 8.5, 2.7], sag: 0.41 };
/** the street's lamp behind him: its shadow lies across the street in the aerial picture */
export const STREETLAMP = [-8.6, 2.1];
/** the lamp of the lot that stood by him, a little south, out of every picture: by how the shadow falls of a child who stands near him in IMG_7199 */
export const NEAR = { p: [-2.6, -2.1], h: 9.2, arm: 2.2, rise: 0.62, turn: 22 };
export const MAST = { p: [278.4, -83.2], h: 57.5, red: [32.4, 57.4] };                                 // the lattice mast at the city's yard, its red lamps
export const POOL = { a: [29.6, -42.6], b: [18.4, -84.2], h: 2.35, band: [1.42, 2.08], from: 0.4, panel: 12.2 };   // the pool's white wall, its blue band
/** the city's cars at the lawn's kerb: [E, N of the middle, heading, kind] */
export const PATROL = [15.74, -6.95, 84], PICKUP = [15.5, -12.8, 80], SERVICE = [15.5, -20.8, 112];
/** the fence put up for the night: its posts */
export const FENCE = [[20.6, 0.6], [22.9, -5.3], [23.4, -9.6], [23.6, -14.2], [24.2, -19.0], [27.2, -23.4], [30.4, -27.6], [31.6, -32.4], [31.4, -37.6], [30.4, -42.0]];

/* ── what the others had brought (no one is drawn): two blankets, a folding chair, two pushchairs, bags ── */
export const THINGS = { rose: [[1.35, 2.35], [0.62, 0.62], [-0.42, 1.1], [-0.05, 3.1]], blue: [[-0.80, 1.75], [-1.0, -0.2], [-2.35, 0.1], [-2.1, 2.05]], chair: [-2.52, 3.74, 100], prams: [[-0.2, 4.2, 190], [-2.98, 3.07, 182]] };

/* ── the fireworks: where they went up ── */
export const FIRE = { az: 108.8, far: 130 };                                                           // their bearing from his seat; how far (the middle of the great car park that was shut for them: the distance is reasoned, not seen)
/** a direction from his seat, `far` metres off (level), in the engine's axes */
export const SEAT = [0.0, 0.69, 0.0];
export const seen = (az, el, far) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [SEAT[0] + Math.sin(a) * far, SEAT[1] + Math.tan(e) * far, SEAT[2] - Math.cos(a) * far]; };

/* ── where he was ── */
export const VIEWS = {
  'bai-co': { name: 'Trên bãi cỏ', hour: 'chieu', pose: [-3.41, 1.74, -4.97, 118, -10] },
  'mep-bai': { name: 'Ngồi ở mép bãi xe', hour: 'toi', pose: [0.0, 0.69, 0.0, 121, 3] },
  'phao-hoa': { name: 'Xem pháo hoa', hour: 'dem', pose: [0.0, 0.69, 0.0, 107, 30] },
};
/** the ground he may walk on: the lot and the strip of lawn; null: not here */
export const BOUNDS = { x0: -8.4, x1: 20.4, z0: -42, z1: 38 };
export function walk(E, N) {
  if (E < -8.4 || E > 20.6 || N > 42 || N < -38) return null; if (E > 11.0 && N > -1.95 && N < 42) return null; if (E > 13.0 && N < 3.2 && N > -1.95) return null;
  for (const [e, n, h, l, w] of [[...PATROL, 2.95, 1.3], [...PICKUP, 3.65, 1.35], [...SERVICE, 3.45, 1.4]]) { const a = h * Math.PI / 180, f = (E - e) * Math.sin(a) + (N - n) * Math.cos(a), r = (E - e) * Math.cos(a) - (N - n) * Math.sin(a); if (Math.abs(f) < l && Math.abs(r) < w) return null; }
  if (Math.hypot(E - LAMP.p[0], N - LAMP.p[1]) < 0.55) return null; return floorAt(E, N);
}
export { R as RAW, step, clamp };
