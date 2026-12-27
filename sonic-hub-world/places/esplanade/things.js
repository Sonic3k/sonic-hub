/* What stands at the Esplanade, a row each: the picture that shows it, how its place was found (src 'solve': the solve of EVIDENCE.md · 'map': OpenStreetMap or the public aerial picture · 'ray': a line of sight of a
   solved picture laid on the measured ground · 'eye': set beside things that were), and what is guessed. */
const t = (id, kind, seen, src, o = {}) => ({ id, kind, seen, src, ...o });
export const THINGS = [
  t('walk', 'walk', 'IMG_1178: the low wall\'s top at his side; the walk itself behind him in every picture', 'map', { guess: 'the wall\'s height, 45 cm; how it is cast' }),
  t('stairs', 'stairs', 'IMG_1174, 1176: a long flight of worn concrete between two low cheeks, a bronze rail on each', 'map', { guess: 'the flight goes on under its foot as it does above' }),
  t('old-stairs', 'teeth', 'IMG_1174, 1176: a low wall cast in steps along the flight\'s right side, a wing wall sloping away on the left', 'ray', { guess: 'how far down the wall goes' }),
  t('zigzag', 'zigzag', 'the aerial picture: three short flights one after another; IMG_2690 to 2700 were taken from their head', 'map', { guess: 'their rails' }),
  t('ramps', 'ramps', 'the aerial picture: paved ramps slanting down the bank', 'map'),
  t('fence', 'fence', 'IMG_1174, 1176, 1177, 1178: a dark chain-link fence along the bank', 'solve', { guess: 'that it is one fence all the way from the stairs to the ramp' }),
  t('stakes', 'stakes', 'IMG_1174, 1176: a row of dark round stakes at the foot of the bank', 'ray', { guess: 'how far south it goes' }),
  t('kelp', 'kelp', 'IMG_1174, 1184, 2690, 2692: dark weed in shreds above the wet sand', 'eye', { guess: 'where each lies' }),
  t('tracks', 'tracks', 'IMG_1174, 1177, 1184: ruts of wheels in curves, by the huts and along the Strand', 'ray', { guess: 'how each runs on out of the picture' }),
  t('truck', 'truck', 'IMG_1174: a red pickup of the lifeguards beside the second hut', 'solve'),
  t('sails', 'sails', 'IMG_2690, 2692: a white sail each, far out, at 18:36', 'ray'),
  t('strand', 'strand', 'IMG_1174, 1176, 1177: the paved path between bank and sand, white lines on it', 'map'),
  t('huts', 'huts', 'IMG_1174, 1177, 1178: the lifeguards\' pale blue huts', 'ray', { guess: 'the one by Avenue F, in the aerial picture only: they are moved about by the season' }),
  t('nets', 'nets', 'IMG_1177, 1178, 1184: two nets on the sand', 'ray', { guess: 'the third, from the aerial picture; not there in 2019' }),
  t('bins', 'bins', 'IMG_1174, 1176, 1177, 2690, 2692, 2693: bins standing about on the sand', 'ray', { guess: 'those no picture shows' }),
  t('shower', 'shower', 'IMG_1177: a shower\'s post on its slab by the path', 'ray'),
  t('drain', 'drain', 'IMG_2692, 2693: a storm drain running out over the sand, rust down its side, a fence on its top', 'map', { guess: 'its height over the sand' }),
  t('groin', 'groin', 'IMG_1185: dark lines of stone out into the water to the north', 'map', { guess: 'their height' }),
  t('houses', 'houses', 'IMG_1185: the red roofs down on the sand to the north; the houses over the road are in no picture', 'map', { guess: 'every face' }),
  t('lamps', 'lamps', 'the aerial picture: posts along the walk, by their shadows', 'map', { guess: 'where between those the others stand; their shape' }),
  t('cars', 'cars', 'the aerial picture: cars along the kerb', 'map', { guess: 'which cars, and where that evening' }),
];
