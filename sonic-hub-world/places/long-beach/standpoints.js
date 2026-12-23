/* Where his pictures of the two nights were taken from, in the engine's axes: [x, y, z, heading, pitch, roll], heading from north, clockwise. PLACE=long-beach node tools/standpoints.mjs <out dir> renders the place from each.
   `taken` is the place's own clock; `hub`: how many hours the hub's stamp is ahead of it (the Canon of 2015 stood on Vietnam's). `from`: 'solve' the solve of EVIDENCE.md · 'eye' set by eye. `clip`: the second of
   the loop shown there, a moment like the picture's (the pictures themselves lie between the clips). */
const s = (id, taken, [E, N, y, h, p, r = 0], mm, from, shows, o = {}) => ({ id, taken, phase: taken < '2016' ? '2015-09-12' : '2020-01-01', pose: [E, y, -N, h, p, r], mm, year: +taken.slice(0, 4), hour: 'dem', from, shows, ...o });
const A = '2020-01-01T00:', B = '2015-09-12T', up = { up: true }, can = { hub: 14 };
export const STANDPOINTS = [
  s('IMG_3519', A + '02', [-138, -37.5, 6.27, 156.3, 12.0], 26, 'solve', 'the liner, the shells over her stern, the port\'s lights', { clip: 30.0 }),
  s('IMG_3523', A + '04', [-138, -37.5, 6.27, 150.4, 9.0], 40, 'solve', 'the same, nearer by the lens', { clip: 5.0 }),
  s('IMG_3529', A + '05', [-138, -37.5, 6.27, 144.6, 12.2], 52, 'solve', 'the same, nearer still', { clip: 56.5 }),
  s('IMG_3533', A + '06', [-138, -37.5, 6.27, 144.6, 12.2], 52, 'solve', 'a green shell opened wide', { clip: 62.8 }),
  s('IMG_3541', A + '22', [58.0, 0.5, 6.34, 270.2, 3.4], 26, 'solve', 'the east bench, the hill, the lighthouse'),
  s('IMG_3543', A + '23', [57.6, -0.9, 6.36, 265.6, 7], 26, 'eye', 'the same bench from its side', up),
  s('IMG_3544', A + '25', [-27.7, 49.4, 6.30, 157.8, 0.7], 26, 'solve', 'the north bench, palms, the lighthouse'),
  s('IMG_3545', A + '25', [-26.6, 49.8, 6.29, 155.4, 1], 26, 'eye', 'the same bench', up),
  s('IMG_1360', B + '19:58', [-212, -12.4, 6.54, 143.0, 2.0], 184, 'solve', 'the liner by the long lens', can),
  s('IMG_1361', B + '19:58', [-212, -12.4, 6.54, 270.2, 4.6], 25, 'solve', 'the bridge in its colours, the pier, the rocks', can),
  s('IMG_1365', B + '19:59', [-205, -13.6, 6.60, 97.7, 4.0], 25, 'solve', 'along the path to the east', can),
  s('IMG_1367', B + '20:01', [-28, -50.4, 6.27, 271, 1.5], 25, 'solve', 'back to the bridge from the point', can),
  s('IMG_1369', B + '20:02', [-32, -49.0, 6.30, 101, 4], 25, 'eye', 'on along the path, the hill at the left', can),
  s('IMG_1370', B + '20:02', [-30, -49.4, 6.30, 33.4, 7.0], 25, 'solve', 'the lighthouse from the lawn', can),
  s('IMG_0235', B + '20:07', [-9, 14, 12.52, 352, 4], 35, 'eye', 'the harbour and the town from the hill'),
  s('IMG_0236', B + '20:08', [-14, 36, 7.47, 158.5, 15], 35, 'eye', 'the lighthouse from below', up),
];
