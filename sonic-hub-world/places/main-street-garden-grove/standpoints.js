/* Where his pictures of the street were taken from, in the engine's axes (plan.js): [x, y, z, heading, pitch, roll], heading from north, clockwise. PLACE=main-street-garden-grove node tools/standpoints.mjs <out dir>
   renders the place from each. `taken` is the place's own clock (the clip's is the hour its sky says; its file says 18:31). `from`: 'ray': solved from all the pictures at once (EVIDENCE.md), to less than a metre · 'eye'. `mm`: the lens as on 35 mm film. */
import { X, Z, KERB, TABLE } from './plan.js';
const s = (id, taken, [E, N, h, p, eye = 1.5, r = 0], from, shows, o = {}) => ({ id, taken, phase: taken.slice(0, 10), pose: [X(E), +(eye + (N > TABLE.n[0] && N < TABLE.n[1] ? 0.02 : KERB.y)).toFixed(2), Z(N), h, p, r], mm: 26, up: true, year: +taken.slice(0, 4), hour: 'toi', from, shows, ...o });
const A = '2021-10-09T18:', B = '2021-12-05T19:', C = '2022-12-23T17:';
export const STANDPOINTS = [
  s('IMG_8213', A + '29', [6.6, -25.7, 296, -3.3, 1.5, -1.6], 'ray', 'the terrace from under the cloth, the houses across the street'), s('IMG_8214', A + '29', [6.8, -25.6, 293, -3, 1.5, -1.6], 'eye', 'the same, a step back'),
  s('IMG_8597', B + '05', [5.6, -24.1, 296, -8.3, 1.1], 'ray', 'the rail, the street behind it, from a chair on the terrace'),
  s('IMG_8600', B + '18', [2.05, 1.95, 358.8, 2.8, 1.47, 0.7], 'ray', 'the lit trunk, the lamp, the way to the car park'), s('IMG_8604', B + '18', [1.92, 2.45, 355.2, 4.9, 1.48, 1.6], 'ray', 'the same, the white house at the right'), s('IMG_8606', B + '18', [1.88, 9.22, 3.3, 2.2, 1.45, -1.1], 'ray', 'over the square stones to the white house'),
  s('IMG_8607', B + '18', [1.91, 15.65, 4.35, -3.1, 1.47, -0.3], 'ray', 'along the white house, the rack and the tree in its square'), s('IMG_8609', B + '18', [2.07, 18.47, 355.1, 3.7, 1.6, 0.7], 'ray', 'the tree, the red car, the row of lamps'),
  s('IMG_1434', C + '10', [2.93, -0.45, 321.6, -3.4, 1.48, 2], 'ray', 'the clip at 1.8 s: the lamp with its flags, the old car, the lit trunk, the house with the balcony', { mm: 29.3, wide: 16 / 9, clip: 1.8 }), s('IMG_1434b', C + '10', [2.93, -0.55, 345.8, -1.1, 1.47, 2.6], 'ray', 'the clip at 18 s: the trunk, the tent, the stalls beyond the crossing', { mm: 29.3, wide: 16 / 9, clip: 18 }),
];
