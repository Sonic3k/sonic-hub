/* Where his pictures of 19/9/2015 were taken from: [x, y, z, heading, pitch, roll], metres on the hill (plan.js), degrees; the heading from north, clockwise. `out`: he held the camera out over the parapet, so far north of where he stood. `solved`: from what stands in the picture and in the laser survey (a few dots of 1600); `eye`: set by what is seen, good to a metre or two. mm: how far he had zoomed, as it proved in the solving (as a 35 mm camera would say it). */
const p = (id, taken, pose, shows, o = {}) => ({ id, taken: '2015-09-19T' + taken, pose, mm: 26.9, year: 2015, phase: '2015-09-19', hour: taken < '13' ? 'trua' : 'chieu', from: 'eye', shows, ...o }), S = { from: 'solved' };
export const STANDPOINTS = [
  p('IMG_1537', '11:52', [-29.26, 0.5, -151.3, 165.3, 7.0, 0], 'the building over the car park, from the look-out', S),
  p('IMG_1583', '13:22', [28.78, 3.31, 23.87, -19.6, 19.0, -1.8], 'the east wing and its dome from the terrace', S),
  p('IMG_1584', '13:22', [27.8, 3.05, 21.8, 252.6, 22.4, 0], 'the great dome over the terrace\'s wall', S),
  p('IMG_1585', '13:22', [26.4, 2.9, 22.9, -37, 2.5, 0], 'the terrace: the wing, the middle block, the way up to its door', S),
  p('IMG_1593', '13:25', [19.53, 9.24, -0.30, -22.4, -7.78, 3.5], 'the lawns, the monument and the hills from the roof', { ...S, mm: 26.5, out: 0.5 }),
  p('IMG_1596', '13:26', [17.05, 9.29, 1.32, 312.12, -2.46, 0.5], 'the lawns, the monument and the hills over the parapet, a box for air beside it', { ...S, mm: 26.7 }),
  p('IMG_1599', '13:27', [-25.77, 9.32, 1.64, 308.39, -2.54, -3.5], 'the letters on the hill over the round tower, from the west wing\'s roof', { ...S, mm: 54.4 }),
  p('IMG_1601', '13:28', [-24.88, 9.41, -0.12, 6.93, -8.31, -0.2], 'the closed lawn, the monument, the car park and the ridge behind, from the west wing\'s roof', { ...S, mm: 26.3, out: 0.5 }),
  p('IMG_1607', '13:34', [-22.0, 9.25, 1.35, 310.64, 4.86, -0.3], 'the west wing\'s parapet, the letters on the hill', { ...S, mm: 26.7 }),
  p('IMG_1609', '13:35', [-22.72, 9.24, 0.5, 311.33, 0.38, 3.2], 'the round tower, the letters on the hill, from the west wing\'s roof', { ...S, mm: 26.9 }),
  p('IMG_1615', '13:37', [18.42, 9.58, 8.31, 213.62, 4.84, -0.3], 'the great dome from the east wing\'s roof', S),
  p('IMG_1616', '13:37', [8.55, 9.26, 8.89, 136.68, 2.83, 2.4], 'the telescopes at the south parapet, the town and its towers', { ...S, mm: 26.45 }),
  p('IMG_1617', '13:38', [18.42, 9.54, 7.73, 201.23, 4.13, -0.1], 'the great dome over the parapet of the east wing', { ...S, mm: 26.6 }),
];
