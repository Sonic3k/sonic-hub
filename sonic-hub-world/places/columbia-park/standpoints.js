/* Where his pictures of 13/2/2022 and 27/3/2022 were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=columbia-park node tools/standpoints.mjs <out dir> renders the place from each. `taken` is the
   clock his telephone showed, which is the place's own. All solved (EVIDENCE.md); `up`: the picture stands upright. */
import { ground, EYE } from './plan.js';
const s = (id, taken, phase, hour, E, N, h, pitch, mm, shows, o = {}) => ({ id, taken, pose: [E, +(ground(E, N) + (o.eye ?? EYE)).toFixed(2), -N, h, pitch, o.roll ?? 0], mm, year: 2022, phase, hour, from: 'solve', shows, ...o });
/* `sun`: where the sun is in the picture (parts of its width and height); `marks`: what stands in it, [east, north, metres over the ground there] and where the picture has it ([across, down]; down left out where the foot is hidden): checks.mjs holds the place to both */
export const STANDPOINTS = [
  s('IMG_9304', '2022-02-13T15:42', '2022-02-13', 'thong', 37.8, 0.55, 140, -1.5, 26, 'the lawn from under the pines, the gazebo\'s eave at the right, rocks, the homes across Prairie Avenue'),
  s('IMG_9309', '2022-02-13T17:10', '2022-02-13', 'vuon', 32.8, 195.3, 229.4, -7.6, 26, 'over the rosemary into the plot, the sun by the tower', { sun: [0.813, 0.279] }),
  s('IMG_9311', '2022-02-13T17:10', '2022-02-13', 'vuon', 33.2, 195.65, 239.8, -9.5, 26, 'the same with the picket fence and the lane', { sun: [0.651, 0.276] }),
  s('IMG_9312', '2022-02-13T17:10', '2022-02-13', 'vuon', 32.2, 194.4, 233.3, -16.1, 26, 'the three beds from the gate', { sun: [0.758, 0.125] }),
  s('IMG_9316', '2022-02-13T17:11', '2022-02-13', 'vuon', 32.7, 195.35, 236.0, 2.0, 14, 'the garden, the wires running together towards the sun, the wooden frame at the right', { sun: [0.608, 0.477] }),
  s('IMG_9326', '2022-02-13T17:13', '2022-02-13', 'vuon', 31.95, 191.8, 268, -34, 26, 'down on the beds: mugwort, two kales, a cabbage'),
  s('IMG_9328', '2022-02-13T17:14', '2022-02-13', 'vuon', 30.4, 192.4, 340.5, -30, 26, 'the strip by the north fence: rosemary, daisies, the lemon in its pot'),
  s('IMG_9824', '2022-03-27T12:26', '2022-03-27', 'nuong', -17.2, -89.3, 297.5, -5, 14, 'over the grill to the next table and the tent', { marks: { 'the dark tree': [[-25.8, -81.2, 2], [0.603]], 'the lamp': [[-33.7, -61.4, 1], [0.752]] } }),
  s('IMG_9825', '2022-03-27T12:26', '2022-03-27', 'nuong', -19.6, -88.7, 59.5, -2.4, 14, 'his table, the leafless tree, the swings and the play towers', { marks: { 'the tree at the left': [[-17.0, -81.6, 1], [0.147]], 'the leafless tree': [[-8.4, -83.8, 1], [0.567]], 'the sycamore': [[1.0, -52.2, 1], [0.276]], 'the scooter': [[-15.9, -89.55, 0], [0.892, 0.774]], "the grill's post": [[-17.9, -88.42, 0], [0.65, 0.985]] } }),
  s('IMG_9834', '2022-03-27T13:32', '2022-03-27', 'an', -11.9, -88.4, 296, -13, 26, 'the table from its end'),
  s('IMG_9838', '2022-03-27T13:33', '2022-03-27', 'an', -12.24, -88.2, 289.9, -5, 14, 'the table, the drums, the car park, the towers', { marks: { 'the tree by the tent': [[-17.0, -81.6, 1], [0.78]], 'the dark tree': [[-25.8, -81.2, 2], [0.548]], 'the drums': [[-18.45, -90.05, 0], [0.201, 0.632]], 'the scooter': [[-15.9, -89.55, 0], [0.193, 0.715]], 'the lamp': [[-33.7, -61.4, 1], [0.747]] } }),
  s('IMG_9839', '2022-03-27T13:41', '2022-03-27', 'an', -11.2, -89.4, 293, 2, 14, 'the same a step back'),
];
