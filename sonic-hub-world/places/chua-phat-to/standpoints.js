/* Where his pictures of 1/2/2022 were taken from: [x, y, z, heading, pitch, roll] in the engine's axes (heading from north, clockwise). 9050, 9051, 9059, 9064, 9085: solved from what stands in several pictures at once; the others set by eye.
   PLACE=chua-phat-to node tools/standpoints.mjs <out dir> renders the place from each. `mm`: the lens as a full-frame one's. */
const p = (id, taken, hour, pose, shows, o = {}) => ({ id, taken: '2022-02-01T' + taken, pose, mm: 26, year: 2022, phase: '2022-02-01', hour, from: 'eye', shows, ...o });
export const STANDPOINTS = [
  p('IMG_9030', '16:35', 'chieu', [-17.0, 1.55, 2.1, 180, -7, 0], 'the long house hung with pots, the table with the gold cloth, the stoves'),
  p('IMG_9032', '16:35', 'chieu', [-16.6, 1.34, 1.0, 310, 12, 0], 'the south side of the front house in the low sun: its window with the blind, the eaves, their far corners'),
  p('IMG_9043', '17:39', 'toi', [-11.9, 1.45, 2.6, 318, -6, 0], 'the yellow blossoms over the rail'),
  p('IMG_9050', '17:40', 'toi', [-8.76, 1.59, -4.43, 358.1, -9.0, 0], 'the rows of candles, the car park, the hedge and the house beyond it', { from: 'solved' }),
  p('IMG_9051', '17:40', 'toi', [-8.59, 1.63, -4.95, 349.6, -8.0, -0.9], 'the rows of candles, the lower roof\'s corner', { from: 'solved' }),
  p('IMG_9054', '17:41', 'toi', [-7.2, 1.72, -11.0, 208.6, -6, 0], 'the altar from its north-east corner, the side yard behind'),
  p('IMG_9059', '17:42', 'toi', [-7.04, 1.26, -8.09, 270.5, 2.2, 0], 'the altar and the doors, straight on', { from: 'solved' }),
  p('IMG_9064', '17:43', 'toi', [-6.84, 1.76, -8.43, 281, 6, 0], 'the altar and the north half of the front', { from: 'solved' }),
  p('IMG_9073', '17:45', 'toi', [-9.55, 0.87, -4.65, 351, -2.2, 0], 'the altar from the south, the corner of the lower roof, the white car'),
  p('IMG_9076', '17:46', 'toi', [-8.62, 1.35, -7.80, 133.6, 11, 0], 'the bodhi tree, its lanterns, the orchids'),
  p('IMG_9083', '17:47', 'toi', [-9.0, 1.11, -7.75, 121, -20.5, 0], 'the stone lion, the chest'),
  p('IMG_9085', '17:49', 'toi', [-7.37, 1.54, -11.69, 224.2, -3.7, 0], 'the altar and the front from its north-east', { from: 'solved' }),
  p('IMG_9091', '17:49', 'toi', [-9.45, 1.5, -11.8, 83, 8, 0], 'the bamboo under the lamps, the white car, the avenue'),
];
