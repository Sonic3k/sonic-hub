/* Where he may go on foot at 32 Vạn Bảo: the galleries of five floors, the hall and the stair between them, the yard, the
   lane to the street and a stretch of the street. Metres in the flat's own axes (x east, z south, y up from the fifth
   floor's level), the same numbers the shapes were built with (places/van-bao-507/data/make: block32, quarter, streetside). */
import { SOLIDS } from './solids.js';

/** how far south and east of its place in the flat's own plan 507's gate stands here: the film's turn by the iron rail
    (3110: 27-34 s) gave the gallery's last bay 32 cm more than the plan had; the flat hangs these sets back by as much */
export const FLAT = [0.34, 0.32];
export const LEVEL = { 5: 0, 4: -3.2, 3: -6.4, 2: -9.6, 1: -12.8 }, GROUND = -13.4, STOREY = 3.2;
/** the stair (block32.py): the pierced wall's faces and the west parapet's, the two parapets in the middle, the one under the gallery; the landing's south edge and how far it lies under a floor; the first and the last riser of the flight up from it, of the flight on down */
const XW = 1.66, XO = -0.3, Z0 = 0.07, FO = -4.09, FX = -3.83, WX = -3.71, M0 = -2.26, M2 = -1.91, E1 = -0.48, C4 = -13.4, ZL = -3.1, LAND = 1.38, UP = [-6.08, -10.316], DN = [-5.84, -9.756];
/** along the street, north to south: the fronts across it, the kerb on the block's side, the walls and shops behind that kerb */
const line = (zs, xs) => z => { let i = 1; while (i < zs.length - 1 && z > zs[i]) i++; const t = Math.max(0, Math.min(1, (z - zs[i - 1]) / (zs[i] - zs[i - 1]))); return xs[i - 1] + (xs[i] - xs[i - 1]) * t; };
export const FRONT = line([-62, -40.8, -28.5, -24.3, -19.8, -16, -14.1, -11.5, 14.6, 16.8, 23.8, 24.4, 30, 43, 98], [24.6, 25.6, 26.25, 26.65, 26.7, 26.85, 26.75, 26.62, 28.84, 28.9, 28.9, 28.0, 28.1, 28.8, 35.4]);
export const KERB = line([-62, -14, 14, 27, 43, 98], [19.2, 20.8, 20.8, 21.7, 22.6, 28.2]);
const BACK = line([-60, -46.6, -34.5, -27.5, -23.4, -17.95, -17.9, -13.4, 5, 9.9, 13, 22.35, 22.45, 37.4, 37.6, 46], [15.7, 16.2, 16.7, 16.9, 17.2, 17.7, 18.3, 18.5, 18.6, 19.25, 19.5, 20.4, 20.5, 21.55, 21.6, 22.35]);

/** the ground he may stand on: rectangles [x0, z0, x1, z1], outlines where a side runs aslant */
const ring = (...p) => { const xs = p.filter((_, i) => i % 2 === 0), zs = p.filter((_, i) => i % 2); return { rings: [p], box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }; };
const WEST = [54, 48, 44, 40, 37.9, 37.4, 30, 22.9, 22.4, 16, 13, 9.9, 9.2, 5.6, 5.2, 0, -5, -13, -13.6, -17.8, -18.1, -23.4, -27.4, -34, -46.6, -60, -69], EAST = [-69, -62, -40.8, -34, -28.5, -24.3, -19.8, -14.1, -11.5, 0, 8, 14.6, 14.7, 24.3, 24.4, 30, 38, 44, 54];
export const AREA = [
  [-0.28, -14.95, 1.62, Z0 - 0.05], [FX, C4, 1.62, DN[1] + 0.1], [FX, -15.35, -1.45, C4 + 0.1], [-1.45, -14.95, -0.1, -13.3], [-0.2, -14.95, 8.5, -13.4],                       // a gallery, the hall, the gallery of the north wing
  [WX, UP[1] - 0.2, M0, -5.8], [FO + 0.2, -5.95, XO - 0.02, ZL], [M2, DN[1] - 0.2, E1, -5.8],                      // the flight down, the landing, the flight on
  ring(-8.65, -12.75, FO - 0.1, -12.75, FO - 0.1, -9.3, -2.62, -9.3, -2.62, 1.05, -1.6, 1.05, -1.6, 11.8, -4.6, 12.2, -6.4, 9.6, -7.12, 8.0, -7.8, 5.25, -8.28, 2.9, -8.6, 1.0),   // the yard, as the frames laid flat show it: to the old fence, round the water tank, to the bend under the mango
  [FO - 1.3, -12.95, FX + 0.1, -10.67],                                                                    // the steps up to the first floor
  ring(-1.7, 5.95, -0.7, 6.65, 1.3, 6.65, 1.3, 7.75, 5.4, 7.75, 5.4, 6.65, 8.55, 6.65, 8.55, 7.45, 10.15, 7.45, 10.15, 6.65, 12, 6.65, 12, 5.85, 20.1, 5.95, 20.1, 8.15, 18.1, 8.2, 17.6, 9.2, 15, 9.25, 11.4, 9.65, 4, 10.45, 3, 11.8, -1.7, 11.8),   // the lane of number 32, from the bend to its two posts
  ring(...WEST.flatMap(z => [BACK(z) + 0.5, z]), ...EAST.flatMap(z => [FRONT(z) - (z > 14.6 && z < 24.4 ? -0.4 : 0.55), z])),                                                // the street: both pavements and the roadway, up and down to where the city's own begin (streets.js: HOLD)
  [28.2, 17.55, 29.9, 20.1], [29.5, 17.4, 37.6, 23.4], [30.6, 14.95, 37.6, 17.6],                                       // lane 49: in at its gate, the yard behind
];
const inside = (r, x, z) => x >= r[0] && x <= r[2] && z >= r[1] && z <= r[3];
const mix = (a, b, t) => a + (b - a) * Math.max(0, Math.min(1, t));
/** every surface over the point (x, z): their heights, high to low */
export function surfaces(x, z) {
  const o = [];
  for (const n of [5, 4, 3, 2, 1]) {
    const y = LEVEL[n];
    if (inside([-0.36, -15, 1.66, Z0], x, z) || inside([FO, C4 - (n > 1 && n < 5 ? 2 : 0.2), 1.66, x < M0 && n > 1 ? UP[1] : DN[1]], x, z) || inside([-1.5, -15, 9, C4], x, z)) o.push(y);
    if (n > 1) {
      if (z <= UP[0] && z >= UP[1] && x >= WX - 0.1 && x <= M0 + 0.1) o.push(mix(y - LAND, y, (UP[0] - z) / (UP[0] - UP[1])));              // down the west side
      if (x >= FO && x <= XO && z >= (x < M0 ? UP[0] : DN[0]) - 0.02 && z <= ZL) o.push(y - LAND);
      if (z <= DN[0] && z >= DN[1] && x >= M2 - 0.1 && x <= XO) o.push(mix(y - LAND, y - STOREY, (DN[0] - z) / (DN[0] - DN[1])));          // back along the gallery
    }
  }
  if (x < FO && x > FO - 1.2 && z > -13 && z < -10.62) o.push(mix(LEVEL[1], GROUND, (FO - x) / 1.2));
  if (x > -5.27 && x < -2.4 && z > -0.21 && z < 9.15 && z < 9.13 + (x + 4.13) * 1.54) o.push(GROUND + 0.37);              // the water tank
  if (x < FO + 1.5 || z > -2.9 || x > 11) { const k = KERB(z); o.push(x > 16 && x > BACK(z) - 0.6 && x < k && (z < 4.7 || z > 9.9) ? GROUND + 0.12 : x > FRONT(z) - 0.9 && x < FRONT(z) + 0.8 ? GROUND + 0.1 : GROUND); }
  return o;
}
/** the floor under somebody whose feet are at y: the highest surface he could step onto */
export function floor(x, z, y = 0) {
  let best = null; const s = surfaces(x, z); for (const h of s) if (h <= y + 0.5 && (best === null || h > best)) best = h;
  if (best !== null) return best; return s.length ? Math.min(...s) : GROUND;
}
/** what cannot be walked through, besides the block's own parts (solids.js): walls of the yard and the lane, trunks, motorbikes */
const box = (x0, z0, x1, z1, h = 2.4, y = GROUND) => ({ x0, x1, z0, z1, y0: y, y1: y + h });
export function solids() {
  const o = [...SOLIDS.fifth, ...SOLIDS.lower, ...SOLIDS.far].map(([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 }));
  o.push(box(-0.5, -0.3, 11.75, 6.4, 16.2), box(FO, -13.7, -0.4, -13.5, 0.6), box(FO - 0.05, DN[1] - 0.1, WX, ZL, 1.6), box(FO, ZL - 0.05, XO, ZL + 0.05, 1.5));   // the block's own walls at the ground
  o.push(box(FO - 0.1, -13.7, FX + 0.05, -13.0, 2.4), box(FO - 0.1, -10.62, FX + 0.05, DN[1], 2.4), box(-4.05, -3.57, -3.77, -3.05, 2.6));                                      // beside the steps, the corner post
  o.push(box(-2.42, -2.66, -0.13, 0.96, 1.1), box(-1.38, 0.85, -0.13, 5.65, 2.4), box(-2.0, 1.0, -0.95, 1.4, 0.45), box(-2.24, 1.5, -1.68, 2.3, 0.8), box(1.55, 6.3, 5.15, 7.5, 2.9), box(8.75, 6.3, 9.95, 7.25, 0.6));   // the terrace, the lean-to, what stands before them; the lowest loggia, the first floor's steps
  o.push(box(-13.2, -16.5, -4.5, -13.0, 3.0));
  for (const [x, z, r] of [[-5.95, 10.95, 0.32], [-3.35, 13, 0.2], [14.2, 6.3, 0.17], [19.55, -0.75, 0.2], [19.33, -9.47, 0.2], [18.55, -12.25, 0.24], [18.5, -24.6, 0.2], [26.75, -14.25, 0.2], [27.72, 24.5, 0.2], [21.85, 33.1, 0.18], [22.05, 34.1, 0.18], [27.35, 12.6, 0.12]]) o.push(box(x - r, z - r, x + r, z + r, 2.6));
  for (const [x, z, ax] of [[-7.75, -0.2, 'z'], [-5.78, -1.27, 'z'], [-1.85, 5.4, 'z'], [-1.78, 3.37, 'z'], [-1.09, 5.18, 'z'], [-1.0, 9.02, 'z'], [-7.91, -9.0, 'z'], [-5.78, -7.08, 'x'], [-5.88, -9.42, 'x'], [26.05, -9.4, 'z'], [19.55, -2.9, 'z'], [26.6, 11, 'z'], [20.45, 16.4, 'z']]) { const a = ax === 'z' ? 0.34 : 0.75, b = ax === 'z' ? 0.85 : 0.5; o.push(box(x - a, z - b, x + a, z + b, 1.1)); }   // motorbikes
  return o;
}
