/* Where his pictures of the two nights were taken from, in the engine's axes: [x, y, z, heading, pitch, roll], heading from north, clockwise. PLACE=long-beach node tools/standpoints.mjs <out dir> renders the place from each.
   `taken` is the place's own clock; `hub`: how many hours the hub's stamp is ahead of it (the Canon of 2015 stood on Vietnam's). `from`: 'solve' the solve of EVIDENCE.md · 'eye' set by eye. `clip`: the second of
   the loop shown there, a moment like the picture's (the pictures themselves lie between the clips).
   What is measured in the picture itself, on a scale of 500 lines: `tower` [middle, top, foot] · `ship` [bow, stern, waterline] · `burst` [middle x, y] of the largest shell. */
const s = (id, taken, [E, N, y, h, p, r = 0], mm, from, shows, o = {}) => ({ id, taken, phase: taken < '2016' ? '2015-09-12' : '2020-01-01', pose: [E, y, -N, h, p, r], mm, year: +taken.slice(0, 4), hour: 'dem', from, shows, ...o });
const A = '2020-01-01T00:', B = '2015-09-12T', up = { up: true }, can = { hub: 14 };
export const STANDPOINTS = [
  s('IMG_3519', A + '02', [-138, -37.5, 6.27, 156.3, 12.0], 26, 'solve', 'the liner, the shells over her stern, the port\'s lights', { clip: 72.5, ship: [286, 196, 355], burst: [160, 268] }),
  s('IMG_3523', A + '04', [-138, -37.5, 6.27, 150.4, 9.0], 40, 'solve', 'the same, nearer by the lens', { clip: 22.5, ship: [342, 207, 370], burst: [168, 246] }),
  s('IMG_3529', A + '05', [-138, -37.5, 6.27, 149.5, 9.2], 52, 'solve', 'the same, nearer still', { clip: 50.4, ship: [355, 180, 418], burst: [132, 305] }),
  s('IMG_3533', A + '06', [-138, -37.5, 6.27, 145.3, 9.7], 52, 'solve', 'a green shell opened wide', { clip: 62.8, ship: [431, 258, 428], burst: [187, 270] }),
  s('IMG_3541', A + '22', [57.8, 0.5, 5.63, 269.4, 3.4], 26, 'solve', 'the east bench, the hill, the lighthouse', { tower: [340, 62, 226] }),
  s('IMG_3543', A + '23', [57.3, 1.1, 5.66, 262.4, 7], 26, 'eye', 'the same bench from its side', { ...up, tower: [228, 138, 260] }),
  s('IMG_3544', A + '25', [-26.8, 48.4, 5.75, 154.1, 0.7], 26, 'solve', 'the north bench, palms, the lighthouse', { tower: [305, 25, 200] }),
  s('IMG_3545', A + '25', [-26.9, 48.4, 5.75, 145.8, 1], 26, 'eye', 'the same bench', { ...up, tower: [221, 88, 218] }),
  s('IMG_1360', B + '19:58', [-212, -12.4, 6.54, 142.7, 1.27], 184, 'solve', 'the liner by the long lens', { ...can, ship: [632, 92, 342] }),
  s('IMG_1361', B + '19:58', [-212, -12.4, 6.54, 270.2, 9.9], 25, 'solve', 'the bridge in its colours, the pier, the rocks', can),
  s('IMG_1365', B + '19:59', [-205, -13.6, 6.60, 107, 2.2], 25, 'solve', 'along the path to the east', can),
  s('IMG_1367', B + '20:01', [-76, -58, 5.95, 273.2, 8.2], 25, 'solve', 'the bridge again, from the pier', can),
  s('IMG_1369', B + '20:02', [-46, -46.6, 6.29, 95, 4], 25, 'eye', 'on along the path, the hill at the left', can),
  s('IMG_1370', B + '20:02', [-30, -49.4, 6.30, 29.5, 11.2], 25, 'solve', 'the lighthouse from the lawn', { ...can, tower: [350, 143, 296] }),
  s('IMG_0235', B + '20:07', [33.4, 3, 9.49, 348, 1.5], 35, 'solve', 'the harbour and the town from the hill'),
  s('IMG_0236', B + '20:08', [-13.5, 34.8, 7.51, 160.3, 20.7], 35, 'eye', 'the lighthouse from below', { ...up, tower: [174, 146, 376] }),
];
