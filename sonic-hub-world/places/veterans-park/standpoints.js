/* Where his pictures of 22/8/2021 were taken from: [x, y, z, heading, pitch, roll], metres in the park (plan.js), degrees; the heading from north, clockwise. All seven solved together: one lens, a pose each, what two or more of them see,
   the sun's own place, the sea's edge, eight far palms of the survey (a few dots of 1600). mm: the lens (as a 35 mm camera would say it). */
const p = (id, taken, pose, shows, o = {}) => ({ id, taken: '2021-08-22T' + taken, pose, mm: 27.7, year: 2021, phase: '2021-08-22', hour: taken < '18:36' ? 'chieu' : 'lan', from: 'solved', shows, ...o });
export const STANDPOINTS = [
  p('IMG_7867', '18:13', [59.08, 4.40, 94.13, 275.86, -1.96, -1.92], 'the palms and the sea over the car park, against the sun'),
  p('IMG_7869', '18:59', [-10.62, 1.72, 103.65, 277.99, 2.14, 1.04], 'the tree in the iron grate, the sun over the sea', { portrait: true }),
  p('IMG_7870', '19:00', [-7.81, 1.90, 89.89, 276.34, 0.25, 0.48], 'the sun over the railing, a gull, the bin in front', { portrait: true }),
  p('IMG_7873', '19:04', [-13.71, 1.77, 69.59, 22.82, -8.54, 0.0], 'the gulls on the grass, the old fig, the library'),
  p('IMG_7875', '19:04', [-9.28, 2.06, 62.92, -1.71, -12.11, -2.36], 'the old fig, the wind-bent tree, the tables'),
  p('IMG_7876', '19:05', [-16.78, 1.72, 59.24, 265.25, 7.78, 0.36], 'the sun going down behind the pruned tree'),
  p('IMG_7877', '19:05', [-16.17, 1.48, 59.15, 91.28, 6.79, -1.83], 'the rows of palms, the little house with the red roof'),
];
