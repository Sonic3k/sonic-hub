/* What stood in the hall, a row each: at [x, z], turn in degrees clockwise from above (0: its front looks back towards where he came from), the picture that shows it, how its place was found
   (src 'solve': a point of the one solve · 'ray': a pixel of a solved picture laid on the floor · 'eye': set beside things that were measured), and what is guessed. */
const t = (id, kind, at, turn, seen, src = 'ray', o = {}) => ({ id, kind, at, turn, seen, src, ...o });
export const THINGS = [
  // the first seats (z −4 … 0)
  t('rug-1', 'rug', [1.35, -1.75], 0, 'IMG_9190', 'eye', { size: [3.0, 2.5] }),
  t('chair-1', 'chair', [0.85, -2.35], 14, 'IMG_9190', 'ray', { bolster: true }),
  t('chair-2', 'chair', [2.45, -2.05], 304, 'IMG_9190', 'ray', { bolster: true }),
  t('oval', 'oval', [1.55, -1.10], 62, 'IMG_9190', 'ray'),
  t('side-1', 'side', [1.63, -2.38], 0, 'IMG_9190'),
  t('bowl-1', 'bowl', [1.82, -3.55], 0, 'IMG_9190', 'ray', { tree: 'fig' }),
  t('aframe-1', 'aframe', [5.62, -3.0], 265, 'IMG_9190: a board on legs (left blank)'),
  // the second (z −15.7 … −20.4)
  t('rug-2', 'rug', [1.75, -17.7], 0, 'IMG_9191, 9192', 'eye', { size: [3.0, 2.6] }),
  t('monstera-2', 'pot', [0.42, -16.3], 0, 'IMG_9190, 9191, 9192', 'solve', { plant: 'monstera', r: 0.24, h: 0.46 }),
  t('bowl-2', 'bowl', [2.12, -16.45], 0, 'IMG_9190, 9191, 9192', 'solve', { tree: 'bamboo' }),
  t('lamp-2', 'lamp', [1.30, -16.55], 0, 'IMG_9190, 9191, 9192'),
  t('side-2', 'side', [1.48, -16.95], 0, 'IMG_9191'),
  t('chair-3', 'chair', [0.82, -17.25], 90, 'IMG_9191', 'ray', { pale: true }),
  t('low-2', 'low', [1.55, -18.05], 0, 'IMG_9191', 'eye'),
  t('sofa-2', 'sofa', [1.35, -19.0], 0, 'IMG_9190, 9191', 'ray', { pale: true }),
  t('side-2b', 'side', [2.45, -18.6], 0, 'IMG_9191'),
  t('pot-2b', 'pot', [2.85, -19.4], 0, 'IMG_9190, 9191', 'ray', { plant: 'bamboo', r: 0.36, h: 0.62 }),
  t('aframe-2', 'aframe', [-2.55, -19.6], 90, 'IMG_9191, 9192: a board on legs (left blank)'),
  t('aframe-3', 'aframe', [-2.55, -22.0], 90, 'IMG_9191, 9192: another (left blank)', 'eye'),
  // on the way
  t('board', 'board', [1.85, -28.1], 0, 'IMG_9191, 9192: a lit board on the floor (left blank)'),
  t('pot-3', 'pot', [0.75, -36.5], 0, 'IMG_9191', 'ray', { plant: 'bush', r: 0.36, h: 0.62, guess: 'how far off: read from its foot, 26 m away' }),
  // the third seats (z −44 … −53)
  t('rug-3', 'rug', [1.62, -51.2], 0, 'IMG_9193, 9195, 9196', 'ray', { size: [2.95, 3.1] }),
  t('monstera-3', 'pot', [2.0, -49.05], 0, 'IMG_9193', 'ray', { plant: 'monstera', r: 0.24, h: 0.46 }),
  t('lamp-3', 'lamp', [1.97, -49.55], 0, 'IMG_9193, 9196'),
  t('chair-4', 'chair', [2.78, -49.85], 180, 'IMG_9193, 9196', 'ray', { pale: true }),
  t('low-3', 'low', [1.85, -51.2], 0, 'IMG_9193, 9196', 'eye'),
  t('sofa-3', 'sofa', [1.55, -52.65], 0, 'IMG_9193, 9195, 9196'),
  t('side-3', 'side', [2.6, -52.45], 0, 'IMG_9193, 9195, 9196'),
  t('pot-4', 'pot', [3.08, -53.0], 0, 'IMG_9193, 9195, 9196', 'solve', { plant: 'bush', r: 0.36, h: 0.62 }),
  t('case', 'case', [1.75, -55.0], 0, 'IMG_9193, 9195, 9196: a stall of glass shelves (what lay on them left out)'),
  t('stool', 'stool', [3.2, -55.9], 70, 'IMG_9193, 9194, 9196'),
  t('stand', 'stand', [6.02, -50.3], 0, 'IMG_9191, 9193, 9195, 9196: a poster on a foot (left blank)', 'solve'),
  t('stand-2', 'stand2', [5.75, -62.6], 0, 'IMG_9193, 9194: a dark stand with a pale sheet (left blank)'),
  t('planter', 'planter', [1.1, -68.2], 0, 'IMG_9193, 9194, 9195, 9196'),
];
