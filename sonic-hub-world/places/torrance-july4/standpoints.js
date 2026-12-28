/* Where his telephone was in the pictures of 4/7/2021 and in the clip, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise), solved together from the stalls, the wall, the cars, the mast and the library (EVIDENCE.md).
   PLACE=torrance-july4 node tools/standpoints.mjs <out dir> renders the place from each. `taken` is the clock his telephone showed; `clip`: a second of the clip; `marks`: what stands in each picture — where it stands (metres east, north, up) and
   where in the picture (0 … 1 across, 0 … 1 down); checks.mjs holds the place to them. */
const s = (id, taken, hour, pose, mm, shows, marks, more = {}) => ({ id, taken: '2021-07-04T' + taken, pose, mm, year: 2021, phase: '2021-07-04', hour, from: 'solve', shows, marks, ...more });
export const STANDPOINTS = [
  s('IMG_7199', '20:29', 'chieu', [-3.41, 1.74, -4.97, 130.9, -18.25, 4.27], 26, 'the blankets at the edge of the lot, the chair, the three white cars, the library, the pool\'s wall', {}, { tall: true }),
  s('IMG_7203', '20:41', 'toi', [0.04, 0.68, 0.02, 116.62, 1.2, -1.32], 26, 'the stalls, the plain wall, the palm, the mast, the white cars', {}),
  s('IMG_7204', '20:41', 'toi', [0.01, 0.70, -0.02, 126.18, -0.15, -0.84], 26, 'the same, further right: the trucks, the lamp, the palms before the pool', {}),
  s('IMG_7212', '21:18', 'dem', [0.0, 0.69, 0.0, 108.27, 34.51, -2.29], 32.45, 'the fireworks behind the palm, at the ninth second of the clip', {}, { tall: true, clip: 9 }),
  s('IMG_7212b', '21:19', 'dem', [0.0, 0.69, 0.0, 105.21, 35.21, -3.83], 32.45, 'the same at the forty-fourth second', {}, { tall: true, clip: 44 }),
];
