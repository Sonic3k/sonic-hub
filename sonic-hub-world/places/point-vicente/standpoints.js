/* Where his pictures of 28/12/2019 and 3/7/2021 were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=point-vicente node tools/standpoints.mjs <out dir>
   renders the place from each. `taken` is the clock his telephone showed, which is the place's own. `from`: 'solve' the solve of EVIDENCE.md · 'same' the same spot, turned by the tower and the horizon ·
   'eye' set by eye on the map. `tower`: where the top of the lighthouse stands in the picture, as parts of its width and height; `sun` likewise (what checks.mjs holds the place to). */
const A = '2019-12-28', B = '2021-07-03';
const s = (id, taken, pose, mm, from, shows, o = {}) => ({ id, taken, phase: taken.slice(0, 10), pose, mm, year: +taken.slice(0, 4), hour: 'chieu', from, shows, ...o });
export const STANDPOINTS = [
  s('IMG_3465', A + 'T15:34', [-91.4, 44.05, -313.5, 171.9, 3.9, -2.3], 59, 'solve', 'over the garden and the rail to the tower', { tower: [0.256, 0.557] }),
  s('IMG_3466', A + 'T15:35', [-111.7, 41.53, -303.5, 176.9, 6.3, -1.1], 26, 'same', 'the bay, the headland and the tower, from the rail', { tower: [0.268, 0.56] }),
  s('IMG_3467', A + 'T15:36', [-111.7, 41.53, -303.5, 175.2, 5.2, -1.4], 26, 'solve', 'the same, a little to the left', { tower: [0.291, 0.5375] }),
  s('IMG_3468', A + 'T15:38', [-3.2, 48.3, -200.7, 203.1, 5.0, -1.6], 26, 'solve', 'nearer the tower, the sun over the water', { tower: [0.1706, 0.5325], sun: [0.888, 0.325] }),
  s('IMG_3470', A + 'T15:38', [-3.2, 48.3, -200.7, 202.1, 5.4, -2.3], 26, 'same', 'the same', { tower: [0.187, 0.55] }),
  s('IMG_3471', A + 'T15:39', [-3.2, 48.3, -200.7, 201.6, 5.6, -0.5], 26, 'same', 'the same', { tower: [0.194, 0.5375] }),
  s('IMG_3474', A + 'T15:42', [34, 49.55, -125, 299.4, 3.5, -0.9], 26, 'solve', 'the other way: the second bluff and the open sea'),
  s('IMG_7170', B + 'T17:57', [-109.1, 41.70, -335.9, 91, 13, 0], 26, 'eye', 'up the broad steps to the centre', { up: true }),
  s('IMG_7182', B + 'T18:35', [-92.6, 44.34, -321.8, 190.8, 0, 0.5], 26, 'solve', 'the stone wall, the tower over it', { tower: [0.119, 0.442] }),
  s('IMG_7184', B + 'T18:35', [-92.6, 44.34, -321.8, 172.9, -3.7, 0.3], 26, 'same', 'the same, the telephone upright', { up: true, tower: [0.3405, 0.415] }),
  s('IMG_7187', B + 'T18:36', [-92.6, 44.34, -321.8, 188, -1.6, 1.5], 26, 'same', 'the same wall', { tower: [0.164, 0.408] }),
  s('IMG_7191', B + 'T18:42', [-96.2, 44.55, -331.3, 293.4, -13.2, 0], 26, 'eye', 'from the rail by the steps, the sun behind cloud', { up: true, sun: [0.385, 0.075] }),
];
