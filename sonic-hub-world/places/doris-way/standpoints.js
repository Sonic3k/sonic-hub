/* Where his pictures of 31/10/2021 were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=doris-way node tools/standpoints.mjs <out dir> renders the place from each. `taken` is the clock his telephone showed. */
import { at, EYE } from './plan.js';
import { floorAt } from './land.js';
const s = (id, taken, x, z, h, pitch, shows, o = {}) => { const [E, N] = at(x, z); return { id, taken: '2021-10-31T' + taken, pose: [E, +(floorAt(E, N) + (o.eye ?? EYE)).toFixed(2), -N, h, pitch, o.roll ?? 0], mm: 26, year: 2021, phase: '2021-10-31', hour: 'toi', from: 'solve', shows, ...o }; };
export const STANDPOINTS = [
  s('IMG_8301', '19:56', 1811, 11422.5, 88, 2, 'the crossing by the school, the pole, the fence with its orange lights'),
  s('IMG_8303', '19:57', 1852, 11425.5, 10, 6, 'the garden of lights under the tea trees, the flat-roofed house in blue'),
  s('IMG_8306', '19:58', 1881, 11414.5, 330, 2, 'the flat-roofed house, its steps under a net and strings of blue lights'),
  s('IMG_8307', '19:58', 1882, 11415.5, 45, 2, 'the forecourt of the grey house, a pumpkin, a table'),
  s('IMG_8310', '20:05', 1954.6, 11435.6, 158, 6, 'the white house, its round tower, its court'),
  s('IMG_8311', '20:07', 2003, 11448.5, 215, 2, 'the brick house, a face in its window'),
  s('IMG_8314', '20:08', 2020, 11463, 235, 2, 'the lawn with the skeletons'),
  s('IMG_8315', '20:14', 1966, 11648, 303, 5, 'the corner house in red light, two trees, a chain on posts'),
];
