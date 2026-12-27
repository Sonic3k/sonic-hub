/* Where his pictures of 31/10/2021 were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=doris-way node tools/standpoints.mjs <out dir> renders the place from each. `taken` is the clock his telephone showed. */
import { at, EYE } from './plan.js';
import { floorAt } from './land.js';
const s = (id, taken, x, z, h, pitch, shows, o = {}) => { const [E, N] = at(x, z); return { id, taken: '2021-10-31T' + taken, pose: [E, +(floorAt(E, N) + (o.eye ?? EYE)).toFixed(2), -N, h, pitch, o.roll ?? 0], mm: 26, year: 2021, phase: '2021-10-31', hour: 'toi', from: 'solve', shows, ...o }; };
export const STANDPOINTS = [
  s('IMG_8301', '19:56', 1818.2, 11422.3, 94.5, 4.7, 'the crossing by the school, the pole, the fence with its orange lights'),
  s('IMG_8303', '19:57', 1851.6, 11424.6, 13.6, 8, 'the garden of lights under the tea trees, the flat-roofed house in blue'),
  s('IMG_8306', '19:58', 1874.7, 11414.9, 323.5, 0, 'the flat-roofed house, its steps under a net and strings of blue lights'),
  s('IMG_8307', '19:58', 1880.7, 11414.9, 55, -3.5, 'the forecourt of the grey house, a pumpkin, a table'),
  s('IMG_8310', '20:05', 1959.5, 11438.5, 186, 2.6, 'the white house, its round tower, its court'),
  s('IMG_8311', '20:07', 2008.8, 11444.6, 210.6, 0, 'the brick house, a face in its window'),
  s('IMG_8314', '20:08', 2015.8, 11452.4, 175.6, -1.1, 'the lawn with the skeletons'),
  s('IMG_8315', '20:14', 1968.8, 11645.2, 292, 9, 'the corner house in red light, two trees, a chain on posts'),
];
