/* Where his pictures of the forecourt were taken from, in the engine's axes (plan.js): [x, y, z, heading, pitch, roll], heading from north, clockwise. PLACE=phuoc-loc-tho node tools/standpoints.mjs <out dir>
   renders the place from each. `taken` is the place's own clock; `hub`: how many hours the hub's stamp is ahead of it (the Canon of 2015 stood on Vietnam's). `from`: 'solve' the solve of EVIDENCE.md ·
   'eye' set by eye in the tent it belongs to, the way it looks from the light. `mm`: the lens as on 35 mm film. */
import { X, Z } from './plan.js';
const s = (id, taken, [E, N, y, h, p, r = 0], mm, from, shows, o = {}) => ({ id, taken, phase: taken.slice(0, 10), pose: [+X(E).toFixed(2), y, +Z(N).toFixed(2), h, p, r], mm, year: +taken.slice(0, 4), hour: 'ngay', from, shows, ...o });
const A = '2015-08-29T10:43', B = '2022-01-30T', up = { up: true };
export const STANDPOINTS = [
  s('IMG_0819', A, [107.7, -4.0, 1.5, 49.8, 4.3], 79.9, 'solve', 'the west lion, the street behind it', { hub: 14 }),
  s('IMG_0820', A, [107.6, -0.3, 1.5, 91.9, 7.2, -0.4], 51, 'solve', 'the entry, the hedge, the tall board', { hub: 14 }),
  s('IMG_0821', A, [106.4, -4.0, 1.5, 192.9, 8, 0.2], 25, 'solve', 'the front and the gate over the parked cars', { hub: 14 }),
  s('IMG_8937', B + '13:57', [110.5, -1.5, 1.62, 18.6, -13.3], 26, 'solve', 'trees in pots at the corner of the north tent, the lion', up),
  s('IMG_8938', B + '13:57', [108.3, -0.6, 1.55, 5, -10], 26, 'eye', 'two white buckets of budding branches', up),
  s('IMG_8941', B + '13:58', [101, -0.6, 1.55, 205, -8], 26, 'eye', 'dark bins of branches in the middle tent, against the light', up),
  s('IMG_8942', B + '13:59', [101.8, -0.8, 1.55, 12, -8], 26, 'eye', 'the red umbrella, branches behind it', up),
  s('IMG_8946', B + '14:00', [83.2, -3.2, 1.55, 283, -9], 26, 'eye', 'the west tent, white and orange buckets', up),
  s('IMG_8951', B + '14:01', [80.9, -17.4, 1.55, 138, -4], 26, 'eye', 'the corner with the orchids'),
  s('IMG_8952', B + '14:01', [90.2, -17.2, 1.55, 186, -7], 26, 'eye', 'the field of wrapped flowers under the umbrellas'),
  s('IMG_8955', B + '14:02', [99.3, -18.8, 1.55, 158, -10], 26, 'eye', 'silk blossom in buckets, yellow and pink'),
  s('IMG_8957', B + '14:03', [104.8, -18.6, 1.55, 172, -10], 26, 'eye', 'lanterns, little trees in pots'),
  s('IMG_8960', B + '14:03', [109.8, -18.5, 1.55, 190, -14], 26, 'eye', 'trees in pots on stools', up),
  s('IMG_8962', B + '14:07', [130.6, -19.5, 1.55, 86, -6], 26, 'eye', 'orchids on racks in the east tent'),
  s('IMG_8963', B + '14:07', [130, -13.2, 1.6, 19.5, -5.1], 26, 'solve', 'the east tent, red quince and yellow chrysanthemums, the tall board', up),
];
