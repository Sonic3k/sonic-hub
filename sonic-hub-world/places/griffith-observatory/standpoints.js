/* Where his pictures of 19/9/2015 were taken from: [x, y, z, heading, pitch, roll], metres on the hill (plan.js), degrees; the heading from north, clockwise. `solved`: from what stands in the picture and in the laser survey (a few dots of 1600); `eye`: set by what is seen, good to a metre or two. mm: how far he had zoomed (as a 35 mm camera would say it). */
const p = (id, taken, pose, shows, o = {}) => ({ id, taken: '2015-09-19T' + taken, pose, mm: 26, year: 2015, phase: '2015-09-19', hour: taken < '13' ? 'trua' : 'chieu', from: 'eye', shows, ...o }), S = { from: 'solved' };
export const STANDPOINTS = [
  p('IMG_1537', '11:52', [-29.26, 0.5, -151.3, 165.3, 7.0, 0], 'the building over the car park, from the look-out', S),
  p('IMG_1583', '13:22', [28.78, 3.31, 23.87, -19.6, 19.0, -1.8], 'the east wing and its dome from the terrace', S),
  p('IMG_1584', '13:22', [27.8, 3.05, 21.8, 252.6, 22.4, 0], 'the great dome over the terrace\'s wall', S),
  p('IMG_1585', '13:22', [26.4, 2.9, 22.9, -37, 2.5, 0], 'the terrace: the wing, the middle block, the way up to its door', S),
  p('IMG_1593', '13:25', [19.67, 9.51, -0.05, -22.2, -7.5, 2.5], 'the lawns, the monument and the hills from the roof', S),
  p('IMG_1601', '13:28', [-24.97, 9.5, 0.79, 7.0, -8.8, -1.3], 'the closed lawn, the monument, the car park and the ridge behind, from the west wing\'s roof', S),
  p('IMG_1609', '13:35', [-22.6, 9.3, 3.1, 311.6, 0.3, 0], 'the round tower, the letters on the hill, from the west wing\'s roof', S),
  p('IMG_1615', '13:37', [18.42, 9.52, 8.31, 213.6, 4.8, 0], 'the great dome from the east wing\'s roof', S),
  p('IMG_1616', '13:37', [17.9, 9.3, 9.8, 132.8, 4.5, 0], 'the telescopes at the south parapet, the town and its towers'),
];
