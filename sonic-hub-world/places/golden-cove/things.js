/* What stands at Golden Cove, a row each: at [E, N] metres from the place's own point, the picture that shows it, how its place was found (src 'solve': the solve of EVIDENCE.md · 'map': OpenStreetMap or the
   public aerial picture · 'ray': a line of sight of a solved picture laid on the measured ground · 'eye': set beside things that were), and what is guessed. */
const t = (id, kind, at, seen, src, o = {}) => ({ id, kind, at, seen, src, ...o });
export const THINGS = [
  t('stalls', 'stalls', [-59, 95], 'IMG_3491, 3492: two white lines between one stall and the next, a concrete kerb at their heads', 'map', { guess: 'how many stalls: 2.75 m to each' }),
  t('rail', 'rail', [-63.3, 100], 'IMG_3491, 3492: a dark rail of two pipes before the shrubs', 'map', { guess: 'posts every 2.4 m; its height, 0.95 m' }),
  t('board', 'board', [-30, 62.3], 'IMG_3476, 3477: the reserve\'s board (left blank)', 'ray'),
  t('hedge', 'hedge', [0, 23.2], 'IMG_3476: a low clipped hedge along the walk', 'map', { guess: 'its height, 0.7 m' }),
  t('his-car', 'hiscar', [-49.6, 67.5], 'IMG_3491, 3492: his car from behind, the sun going down over its roof', 'solve', { guess: 'which stall, give or take one' }),
  t('cars', 'cars', [-49.6, 67.5], 'IMG_3492: a white one to its left, a dark one to its right', 'ray', { guess: 'their kinds; no other car is drawn' }),
  t('stakes', 'stakes', [-6.3, -8.3], 'IMG_3478, 3479, 3480, 3483, 3490: thin stakes at the edge', 'ray', { guess: 'how high each stands' }),
  t('weed', 'weed', [-8.5, 24.6], 'IMG_3479: a tall weed among dry stalks', 'ray'),
  t('houses', 'houses', [-80, 246], 'IMG_3475: the one on the cliff, palms round it', 'map', { guess: 'every face; the houses over the road are in no picture' }),
  t('palms', 'palms', [-90, 235], 'IMG_3475', 'ray', { guess: 'how far each stands behind the house\'s front' }),
];
