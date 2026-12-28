/* What stands at the pier, a row each: the picture that shows it, how its place was found (src 'solve': the solve of EVIDENCE.md · 'map': OpenStreetMap or the public aerial picture · 'ray': a line of sight of a solved
   picture laid on the plan · 'eye': set beside things that were), and what is guessed. */
const t = (id, kind, seen, src, o = {}) => ({ id, kind, seen, src, ...o });
export const THINGS = [
  t('deck', 'deck', 'IMG_7557: a level concrete deck on piles, some of them leaning, pipes slung under it; IMG_7559: its strips and joints from above', 'map', { guess: 'where each pile stands: the rows eight metres apart and the lean are the picture\'s' }),
  t('arms', 'deck', 'IMG_7557: the older arm on dark timber piles with crossed braces', 'map', { guess: 'how the older arms rise to the concrete' }),
  t('rail', 'rail', 'IMG_7559: teal posts, a round top rail, two square ones, thin cables, an oval plate', 'ray', { guess: 'what is on the plate; how often it comes: every fifth post' }),
  t('posts', 'posts', 'IMG_7559: three brown timber posts at the corner, a grey one beside them; IMG_7557: grey ones in threes, some under white caps', 'ray'),
  t('lamps', 'lamps', 'IMG_7557: slim teal posts, four-sided lanterns, one every ten metres; IMG_7559: the one at the far corner', 'ray', { guess: 'those no picture has' }),
  t('sails', 'sails', 'IMG_7557: white cloths between two tall and two low steel posts, ten of them on the deck', 'ray', { guess: 'those on the south-west leg: the aerial picture has them, the picture their tops' }),
  t('hull', 'row', 'IMG_7557: a white hull with black lines, square lights, three masts and a wire from one to the next', 'solve'),
  t('green', 'row', 'IMG_7557: a white wall under green shingles, one small gable on them', 'solve'),
  t('blue', 'row', 'IMG_7557: glass from floor to eave under a blue band, an eight-sided tower with a blue skirt and a brown roof', 'solve', { guess: 'what is behind the glass' }),
  t('lavender', 'row', 'IMG_7557: a long white wall under a lavender roof', 'solve'),
  t('timbered', 'row', 'IMG_7557: a steep dark roof, cream gables with dark timbers', 'ray', { guess: 'its sides away from the picture; the painted sign on its roof is left out' }),
  t('long', 'long', 'IMG_0878, 0879: two storeys of grey posts and beams, dark glass, shut fronts of slanting boards, a white wall on the sand, rusty timber under the west half', 'solve', { guess: 'its third storey but for the word on it (IMG_7557)' }),
  t('restaurant', 'house', 'no picture: the map\'s outline and height', 'map', { guess: 'all of its front' }),
  t('car-park', 'park', 'IMG_7557: the kerb, posts, steel ropes with turnbuckles, brown posts in pairs under white caps, a drum between them; a black car', 'solve', { guess: 'the same group again along the whole edge; the other cars' }),
  t('lower-walk', 'park', 'IMG_7557: a concrete walk two metres lower, its rail, a planter of dry grass', 'ray'),
  t('shops', 'park', 'no picture: the roofs in the aerial picture', 'map', { guess: 'all of their fronts' }),
  t('breakwater', 'harbour', 'IMG_7558, 7560, 7562: a long low line of rock, a mast with two dark boards at its end, white boats behind it', 'map', { guess: 'each stone; each boat but for the three in the pictures' }),
  t('headland', 'far', 'IMG_7557, 7559: the hill of Palos Verdes, white houses in rows', 'map', { guess: 'each house' }),
  t('beach', 'beach', 'IMG_0878 to 0881: trodden sand, orange flags on poles, a red board, black barrels, blue folding chairs', 'solve', { guess: 'the barrels and flags out of the pictures' }),
  t('gulls', 'birds', 'IMG_7559: one on the corner post; IMG_0878, 0881: a score of them on the sand, more in the air', 'eye', { guess: 'where each stands and flies' }),
];
