/* What stands on the bluff, a row each: at [E, N] metres from the lighthouse's mapped point, the picture that shows it, how its place was found (src 'solve': the solve of EVIDENCE.md · 'map':
   OpenStreetMap · 'ray': a line of sight of a solved picture laid on the measured ground · 'eye': set beside things that were), and what is guessed. */
const t = (id, kind, at, seen, src, o = {}) => ({ id, kind, at, seen, src, ...o });
export const THINGS = [
  t('lighthouse', 'lighthouse', [-1, 5], 'IMG_3465, 3466, 3467, 3468, 3470, 3471, 7182, 7184, 7187', 'map', { guess: 'its foot: hidden by the scrub in every picture' }),
  t('flagpole', 'flagpole', [13, -1], 'IMG_3468, 3470, 3471', 'map', { guess: 'no flag is drawn' }),
  t('rail', 'rail', [-92, 296], 'IMG_3465, 3474, 7191', 'map', { guess: 'the distance from post to post: 2.4 m; how it ends to the south' }),
  t('stakes', 'stakes', [31.6, 129.4], 'IMG_3474: a few pale stakes left of an older fence', 'ray'),
  t('board-1', 'board', [-92.2, 298.4], 'IMG_3465: a slanted board (left blank)', 'ray'),
  t('board-2', 'board', [38.2, 157.6], 'IMG_3472, 3473: the board on the lighthouse (left blank)', 'map', { turn: 60, wide: 2 }),
  t('bin', 'bin', [-84.6, 293.4], 'IMG_3465', 'ray'),
  t('table', 'table', [-79, 285], 'IMG_3465', 'map', { turn: 35 }),
  t('wall', 'wall', [-92.3, 318.5], 'IMG_7181, 7182, 7183, 7184, 7185, 7186, 7187', 'solve', { guess: 'its height, 1.22 m (4 feet); its western part' }),
  t('steps', 'steps', [-102, 341], 'IMG_7170, 7173, 7188, 7190', 'map', { guess: 'their edges: the map gives 18 steps, not each one' }),
  t('steprail', 'steprail', [-97.5, 331.5], 'IMG_7191, 7192, 7194', 'eye'),
  t('centre', 'centre', [-85, 334], 'IMG_7170, 7173, 7175, 7179, 7196', 'map', { guess: 'all but its west face' }),
];
