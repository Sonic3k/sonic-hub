/* Where his pictures of 28/12/2019, 16:29 to 16:52, were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=golden-cove node tools/standpoints.mjs <out dir>
   renders the place from each. `taken` is the clock his telephone showed, which is the place's own. `from`: 'solve' the solve of EVIDENCE.md · 'same' the same spot, turned by the sun and the horizon · 'eye' set by
   eye on the map. `sun`: where the sun's middle stands in the picture, as parts of its width and height; `edge`: how far under the level the lawn's edge is seen: [bearing, degrees]. */
const s = (id, clock, pose, hour, from, shows, o = {}) => ({ id, taken: '2019-12-28T' + clock, pose, mm: 26, year: 2019, hour, from, shows, ...o });
export const STANDPOINTS = [
  s('IMG_3475', '16:29', [-53.3, 52.6, -129.9, 309.3, 7.5, 0.7], 'som', 'solve', 'the cliffs to the north, the house with the palms over them'),
  s('IMG_3476', '16:32', [-30.4, 51.52, -63.6, 157, -26, 2], 'som', 'eye', 'the park\'s board before him, the walk and the lawn behind it'),
  s('IMG_3478', '16:35', [-9.25, 51.87, -24.75, 239.8, 9.5, -0.2], 'chieu', 'solve', 'the sun over the sea, the lawn\'s edge dark before it', { sun: [0.5, 0.616] }),
  s('IMG_3479', '16:36', [-3.5, 51.82, -26, 239.1, 5.9, -0.9], 'chieu', 'solve', 'the lawn from the walk, a tall weed at the right', { sun: [0.51, 0.561] }),
  s('IMG_3480', '16:36', [3.75, 52.44, -7.75, 188.7, 6.0, -1.1], 'chieu', 'solve', 'the headland to the south, Catalina behind it'),
  s('IMG_3481', '16:36', [3.75, 52.44, -7.75, 191.6, 5.7, -2.4], 'chieu', 'solve', 'the same, a little to the right'),
  s('IMG_3482', '16:37', [-9.75, 51.82, -24.25, 238.8, 1.1, -0.5], 'chieu', 'solve', 'the lawn and the sun', { sun: [0.5175, 0.482] }),
  s('IMG_3483', '16:40', [-11, 52.0, -25.25, 239.9, 4.9, -1.0], 'chieu', 'solve', 'the same, two dry tufts on the lawn'),
  s('IMG_3484', '16:41', [-4, 52.11, -16, 242, 7.5, -0.3], 'chieu', 'solve', 'nine metres farther south'),
  s('IMG_3485', '16:42', [-62.95, 52.05, -100, 239.8, -0.5, -1.6], 'chieu', 'solve', 'over the shrubs west of the stalls'),
  s('IMG_3486', '16:43', [-62.95, 52.05, -100, 238.3, 3.0, -1.4], 'chieu', 'same', 'the same'),
  s('IMG_3489', '16:49', [-25, 51.66, -40, 239.8, 3.2, -1.9], 'lan', 'solve', 'the lawn, the big belt of shrubs at the right', { sun: [0.527, 0.546] }),
  s('IMG_3490', '16:50', [5.25, 52.46, -8.25, 240.1, 3.7, -0.9], 'lan', 'solve', 'the sun a finger over the sea', { sun: [0.523, 0.562] }),
  s('IMG_3491', '16:52', [-46.9, 51.6, -69.4, 236, -10, 0], 'lan', 'eye', 'his car from behind, nearer', { up: true }),
  s('IMG_3492', '16:52', [-46.0, 51.63, -70.35, 236.6, -6.9, 0], 'lan', 'solve', 'his car between two others, the sun half gone'),
];
/** the lawn's edge as the pictures have it: [bearing, degrees over the level], read off each with the sun (or Catalina) as the compass and the sea's edge as the level. What the solve was made from (EVIDENCE.md) */
export const EDGES = {
  IMG_3478: [[207.9,-6.12],[213.5,-6.33],[219.7,-6.38],[226.4,-6.64],[233.6,-6.7],[240.9,-8.91],[248.2,-7.99],[257.5,-6.85],[263.9,-6.53],[269.8,-5.98]],
  IMG_3479: [[206.7,-6.34],[212.3,-5.33],[218.6,-5.07],[225.4,-5.07],[232.7,-5.41],[240.2,-5.8],[250.1,-5.96],[257.1,-5.12],[263.7,-4.83]],
  IMG_3480: [[185.9,-9.36],[190.9,-9.57],[193.4,-9.18],[199.5,-8.69],[205.4,-8.47],[209.8,-8.39],[213.0,-7.61],[215.1,-7.09],[218.0,-6.81],[221.2,-6.96]],
  IMG_3481: [[186.0,-9.32],[191.0,-9.49],[193.5,-9.05],[197.2,-8.75],[203.3,-8.5],[207.4,-8.46],[211.4,-8.16],[213.6,-7.69],[216.8,-7.09],[219.8,-6.94],[223.9,-7.25]],
  IMG_3482: [[206.0,-6.13],[211.7,-6.27],[218.1,-6.41],[225.0,-6.53],[232.4,-6.93],[240.0,-6.66],[247.5,-8.19],[254.7,-7.14],[261.5,-6.56],[267.7,-6.24]],
  IMG_3483: [[207.4,-6.94],[213.0,-6.96],[219.3,-7.36],[226.2,-7.4],[233.4,-8.35],[248.4,-8.14],[255.5,-7.63],[262.2,-7.39],[268.4,-6.66]],
  IMG_3484: [[210.0,-8.03],[215.6,-8.61],[221.8,-8.39],[228.6,-7.87],[235.8,-5.7],[255.3,-7.13],[262.1,-7.08],[268.3,-7.75],[274.0,-6.61]],
  IMG_3489: [[207.0,-7.52],[212.6,-7.75],[218.9,-7.68],[225.8,-8.15],[233.1,-8.4],[240.6,-9.68]],
  IMG_3490: [[206.7,-8.52],[210.8,-8.23],[216.4,-7.07],[223.7,-7.17],[230.5,-7.53],[239.5,-8.09],[245.7,-8.39],[251.7,-8.11],[259.3,-7.02],[264.5,-6.85],[272.9,-5.7]],
};
/** and the headland's outline in IMG_3480, from its flat top down to the water */
export const HEADLAND = [[172.9,-1.63],[175,-2.11],[176.8,-2.46],[178,-3.22],[179.2,-4.78],[180.4,-6.33],[181.6,-7.98]];
