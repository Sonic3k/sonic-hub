/* Where his pictures of 6/10/2019 were taken from: [x, y, z, heading, pitch, roll] in the engine's axes (heading from north, clockwise), set by eye until what stands in the picture stands in the view. PLACE=manhattan-beach-15th node tools/standpoints.mjs
   <out dir> renders the place from each. `mm`: the lens as a full-frame one's. */
import { at, walk } from './plan.js';
const p = (id, taken, s, t, y, h, pitch, shows, o = {}) => { const [x, z] = at(s, t); return { id, taken: '2019-10-06T' + taken, pose: [x, (walk(x, z) ?? 0) + y, z, h, pitch, 0], mm: 29, year: 2019, phase: '2019-10-06', hour: 'chieu', from: 'eye', shows, ...o }; };
export const STANDPOINTS = [
  p('IMG_2707', '14:20', 17.0, 0.94, 1.36, 12.1, -9.5, 'the green car from its right front, the post office, the fair behind'),
  p('IMG_2715', '14:20', 14.6, 2.4, 1.55, 276.5, -8.5, 'the grey wagon from its left, the street down to the sea'),
  p('IMG_2719', '14:21', 15.78, 6.4, 1.54, 100.6, -13, 'the green car from its right rear, the hall across the street'),
  p('IMG_2720', '14:21', 23.86, 1.25, 1.42, 18.2, -12.6, 'the teal wagon from its right front'),
  p('IMG_2725', '14:22', 28.08, 5.81, 1.32, 106, -11.5, 'the open car from its right side, the crossing beyond'),
  p('IMG_2709', '14:20', 17.36, 4.95, 1.48, 90, -30, 'into the green car by its right window: the plaid seat, the wheel'),
  p('IMG_2717', '14:21', 12.74, 5.05, 1.46, 236, -26, 'into the grey wagon by the driver\'s window: the wheel, the board of instruments'),
  p('IMG_2721', '14:21', 24.66, 5.05, 1.48, 90, -24, 'into the teal wagon by its right window'),
  p('IMG_2726', '14:22', 28.36, 5.5, 1.44, 111, -14, 'into the open car: the pale wheel, the red board'),
];
