/* Where his seven pictures of 18/9/2022 were taken from (plan.js: the hall's own frame). PLACE=manhattan-village node tools/standpoints.mjs <out dir> renders the hall from each. `taken` is the
   clock his telephone showed, which is the mall's own. */
const s = (id, taken, pose, mm, from, shows, o = {}) => ({ id, taken, pose, mm, year: 2022, hour: 'chieu', from, shows, ...o });
export const STANDPOINTS = [
  s('IMG_9190', '2022-09-18T15:36', [3.02, 1.53, 0.00, 350.4, 3.7, -0.3], 13.06, 'solve', 'the first seats, the hoarding, the length of the hall'),
  s('IMG_9191', '2022-09-18T15:37', [0.00, 1.51, -10.41, 0.1, 0.9, -0.6], 13.06, 'solve', 'the hall from between the two first shops, the second seats'),
  s('IMG_9192', '2022-09-18T15:37', [0.00, 1.51, -10.99, 1.7, 1.4, 0.0], 13.06, 'solve', 'the same, the telephone upright', { up: true }),
  s('IMG_9193', '2022-09-18T15:37', [4.59, 1.51, -45.79, 351.3, 2.3, -1.3], 26.2, 'solve', 'the third seats, the dark front that shuts the hall'),
  s('IMG_9194', '2022-09-18T15:38', [5.55, 1.56, -52.12, 351.3, 8.3, 3.5], 26.2, 'solve', 'a few steps on: the planter where the hall opens'),
  s('IMG_9195', '2022-09-18T15:38', [5.68, 1.50, -45.89, 353.5, 3.4, 0.3], 26.2, 'solve', 'back by the glass, the telephone upright', { up: true }),
  s('IMG_9196', '2022-09-18T15:38', [5.48, 1.51, -45.81, 347.0, 7.3, 3.0], 26.2, 'solve', 'the third seats again'),
];
