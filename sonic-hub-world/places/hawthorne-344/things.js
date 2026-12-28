/* What stands at the bus stop and up the boulevard, a row each: the picture that shows it, how its place was found (src 'solve': the solve of EVIDENCE.md · 'map': OpenStreetMap or the public aerial picture · 'ray': a line of sight of a
   solved picture laid on the plan · 'eye': set beside things that were), and what is guessed. */
const t = (id, kind, seen, src, o = {}) => ({ id, kind, seen, src, ...o });
export const THINGS = [
  t('kerbs', 'road', 'IMG_0922, 0927: two kerbs dead straight, a foot and a half of concrete gutter, asphalt with long cracks; their line and the lanes from the aerial picture', 'map', { guess: 'how the lanes ran in 2015 where no picture shows them: as in 2022' }),
  t('median', 'road', 'IMG_0931: a low bar of concrete with dry weeds in it; its width along the way from the aerial picture', 'map'),
  t('earth', 'ground', 'IMG_0922: a strip of bare earth between the kerb and the walk, from the stop northward', 'ray'),
  t('crossings', 'paint', 'IMG_0927: two white lines each, not the ladders of today', 'ray'),
  t('mast', 'signals', 'IMG_0927: a mast at the corner with a long bowed arm, three heads, a plate with the street\'s name, a lamp on top', 'ray'),
  t('masts', 'signals', 'IMG_0927, 0936, 0937: the masts on the other corners', 'ray', { guess: 'the four no picture shows whole' }),
  t('post344', 'sign', 'IMG_0927: line 344\'s post', 'ray'),
  t('bin', 'bin', 'IMG_0927: a round bin of concrete pierced all over', 'ray'),
  t('hydrant', 'hydrant', 'IMG_0927: a yellow hydrant behind the post', 'ray'),
  t('seat', 'bench', 'IMG_0933: a bench of wire mesh with its back to the bank', 'eye'),
  t('bank', 'house', 'IMG_0927, 0933: a flat roof with a white band between two blue ones, a black wall with two cash machines, glass', 'map', { guess: 'its sides to the north and east' }),
  t('tower', 'house', 'IMG_0922, 0931: twelve floors of dark glass behind white ribs under a broad white band, its front in two faces', 'solve', { guess: 'the faces that look west and north' }),
  t('bow', 'house', 'IMG_0931: the low house beside it, its front a bow', 'map'),
  t('rounds', 'house', 'IMG_0922, 0931: round houses of one floor, a white disc on white posts over bronze glass, a deck round them', 'map', { guess: 'the lower floor under the deck' }),
  t('pines', 'trees', 'IMG_0922, 0931: four pines clipped to umbrellas before the round houses, a tall thin gum behind them', 'ray'),
  t('hotel', 'house', 'IMG_0936, 0937: a slab of twelve floors, balconies thirteen to a floor, a blank wall to the south', 'solve'),
  t('flats', 'house', 'IMG_0937, 0940: flats under tiled roofs, a little square tower on the corner, some windows lit', 'map', { guess: 'which windows were lit' }),
  t('palms', 'trees', 'IMG_0937, 0940: date palms on the hotel\'s bank', 'ray', { guess: 'those behind the first two' }),
  t('plot', 'trees', 'IMG_0936: great dark crowns on the empty plot at the corner, a board on white posts', 'ray', { guess: 'what the board said' }),
  t('fence', 'fence', 'IMG_0922: wire fence and boards of orange and white along the car park', 'ray'),
  t('south', 'house', 'IMG_0927: the brick bank, the house of three floors under tiles with little towers', 'ray', { guess: 'their backs' }),
  t('dark', 'house', 'IMG_0927, 0930, 0941: a dark tower a kilometre south with a flag over it', 'map'),
  t('hills', 'land', 'IMG_0930, 0941: the hills of Palos Verdes, dark with trees, pale houses all over them; their shape from the height model', 'map', { guess: 'each house on them' }),
];
