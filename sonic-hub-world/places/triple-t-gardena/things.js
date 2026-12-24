/* What stands in the shop and before it, a row each: at [x, z] (y over the floor), which way it faces (`turn`, degrees from the back of the shop, clockwise), the picture that shows it. src: 'solve' (a point of the
   solve) · 'ray' (a pixel of a solved picture laid on the surface the thing stands on) · 'eye' (set beside things that were measured). `room`: 'in' seen from the seat, 'out' from the lot, 'both'. */
const A = 'IMG_8805', B = 'IMG_8806', C = 'IMG_8804', t = (id, kind, at, seen, src, o = {}) => ({ id, kind, at, seen, src, room: seen === C ? 'out' : 'in', ...o });
export const THINGS = [
  /* from his seat to the back */
  t('table-his', 'table', [0.14, -0.80], A, 'ray', { size: [0.94, 0.75, 0.80], top: 'boards', guess: 'how far it comes towards him' }),
  t('table-orange', 'table', [0.0, -2.39], A, 'ray', { size: [1.26, 0.75, 0.74], top: 'orange' }),
  t('table-13', 'table', [-0.49, -4.27], A, 'ray', { size: [0.74, 0.75, 1.50], top: 'blocks' }), t('table-14', 'table', [-0.48, -5.90], A, 'ray', { size: [0.72, 0.75, 1.40], top: 'blocks' }), t('table-15', 'table', [-0.44, -7.65], A, 'ray', { size: [0.72, 0.75, 1.35], top: 'blocks' }),
  t('chair-1', 'chair', [-0.09, -1.20], A, 'ray', { turn: 180 }), t('chair-2', 'chair', [0.40, -1.08], A, 'ray', { turn: 184 }), t('chair-3', 'chair', [-0.20, -1.87], A, 'ray', { turn: 0 }), t('chair-4', 'chair', [0.36, -1.85], A, 'ray', { turn: 0 }),
  t('chair-5', 'chair', [0.32, -2.66], A, 'ray', { turn: 180 }), t('chair-6', 'chair', [-0.47, -3.32], A, 'ray', { turn: 0 }), t('chair-7', 'chair', [-0.82, -3.98], A, 'ray', { turn: 90 }), t('chair-8', 'chair', [-0.84, -4.55], A, 'ray', { turn: 90 }), t('chair-9', 'chair', [-0.80, -5.45], A, 'ray', { turn: 90 }), t('chair-10', 'chair', [-0.80, -6.1], A, 'eye', { turn: 90 }), t('chair-11', 'chair', [-0.80, -7.5], A, 'eye', { turn: 90 }),
  t('bench-wall', 'bench', [0.36, -6.05], A, 'ray', { size: [0.56, 0.87, 5.1] }),
  t('table-11', 'table', [-3.52, -7.0], A, 'ray', { size: [0.76, 0.75, 1.5], top: 'blocks' }), t('table-12', 'table', [-3.44, -8.6], A, 'ray', { size: [0.76, 0.75, 1.5], top: 'blocks' }),
  ...[-6.42, -6.98, -7.55, -8.1].map((z, i) => t('metal-' + (i + 1), 'metal', [-2.76, z], A, 'ray', { turn: 270 })),
  t('booth-back', 'booth', [-3.15, -10.1], A, 'ray', { size: [1.15, 0.90], turn: 180 }),
  t('sign-13', 'number', [-0.60, -3.98], A, 'ray', { y: 0.75 }), t('sign-14', 'number', [-0.40, -5.9], A, 'ray', { y: 0.75 }), t('sign-15', 'number', [-0.42, -7.6], A, 'ray', { y: 0.75 }),
  t('screen-1', 'screen', [0.44, -4.95], A, 'ray', { y: 1.98, size: [1.5, 1.15] }), t('screen-2', 'screen', [0.44, -7.2], A, 'ray', { y: 2.04, size: [1.5, 1.05] }),
  t('lantern-1', 'lantern', [0.5, -3.84], A, 'ray', { y: 1.95 }), t('lantern-2', 'lantern', [0.5, -7.68], A, 'ray', { y: 1.92 }),
  t('relief', 'relief', [-4.55, -7.8], A, 'ray', { y: 1.62, size: [2.95, 1.36], guess: 'what is carved on it: only hinted at' }),
  t('spots', 'spots', [-1.6, -7.0], A, 'ray', { y: 3.36 }), t('pendant-1', 'pendant', [-2.30, -2.62], A, 'ray', { y: 2.12 }), t('pendant-2', 'pendant', [-2.18, -3.08], A, 'ray', { y: 2.06 }),
  /* from his seat to the window */
  t('table-7', 'table', [-3.55, 4.45], B, 'ray', { size: [1.38, 0.75, 0.80], top: 'grey', turn: 4 }), t('sign-7', 'number', [-4.0, 4.72], B, 'ray', { y: 0.75 }),
  t('chair-12', 'chair', [-3.05, 4.80], B, 'ray', { turn: 184 }), t('chair-13', 'chair', [-3.62, 5.02], B, 'ray', { turn: 180 }), t('chair-14', 'chair', [-3.60, 4.06], B, 'ray', { turn: 4 }),
  t('table-w', 'table', [-5.75, 6.2], B, 'ray', { size: [1.2, 0.75, 0.72], top: 'grey' }), t('chair-15', 'chair', [-5.35, 6.6], B, 'eye', { turn: 180 }), t('chair-16', 'chair', [-6.05, 6.6], B, 'eye', { turn: 180 }),
  t('table-3', 'table', [-5.85, 4.36], B, 'ray', { size: [1.25, 0.75, 0.75], top: 'grey' }), t('chair-17', 'chair', [-5.55, 4.95], B, 'ray', { turn: 180 }), t('chair-18', 'chair', [-6.2, 4.95], B, 'eye', { turn: 180 }), t('chair-19', 'chair', [-5.5, 3.95], B, 'ray', { turn: 0 }), t('chair-20', 'chair', [-6.12, 3.90], B, 'ray', { turn: 0 }),
  t('booth-1', 'booth', [-8.55, 7.05], B, 'ray', { size: [1.3, 0.92] }), t('booth-2', 'booth', [-8.55, 5.45], B, 'ray', { size: [1.3, 0.92], both: true }), t('booth-3', 'booth', [-8.55, 3.95], B, 'ray', { size: [1.3, 0.92], both: true }),
  t('table-1', 'table', [-8.45, 6.2], B, 'ray', { size: [1.15, 0.75, 0.66], top: 'dark' }), t('table-2', 'table', [-8.45, 4.72], B, 'ray', { size: [1.15, 0.75, 0.62], top: 'dark' }), t('table-4', 'table', [-8.45, 3.05], B, 'ray', { size: [1.15, 0.75, 0.62], top: 'dark' }),
  t('sign-1', 'number', [-8.0, 6.2], B, 'ray', { y: 0.75 }), t('sign-3', 'number', [-8.0, 4.72], B, 'ray', { y: 0.75 }), t('sign-4', 'number', [-8.1, 3.05], B, 'ray', { y: 0.75 }),
  t('shelves', 'pipes', [-9.2, 5.65], B, 'ray', { y: 2.3 }), t('name-wall', 'name', [-9.2, 5.44], B, 'ray', { y: 2.07, size: [1.30, 0.20] }),
  t('sill', 'sill', [-6.9, 8.1], B, 'ray', { size: [3.6, 1.05] }), t('bulbs', 'bulbs', [-6.9, 7.9], B, 'eye', { y: 2.75 }), t('bin', 'bin', [-4.95, 7.35], B, 'ray', {}),
  t('cart', 'cart', [-3.62, 1.98], B, 'ray', { size: [0.92, 0.70, 0.42], turn: 6 }), t('on-counter', 'counterThings', [-2.45, 0.80], B, 'ray', { y: 0.88, guess: 'which small thing is which behind the glass' }), t('guards', 'guards', [-2.75, 0.8], B, 'ray', { y: 1.35 }),
  t('pendant-3', 'pendant', [-3.05, 1.10], B, 'ray', { y: 2.06 }), t('pendant-4', 'pendant', [-3.55, 1.12], B, 'ray', { y: 2.02 }), t('pendant-5', 'pendant', [-4.12, 1.14], B, 'ray', { y: 2.0 }),
  t('window-sign', 'disc', [-5.42, 8.345], 'IMG_8804, 8806', 'solve', { y: 2.33, size: [0.42], room: 'both', guess: 'the name alone, in plain letters: the mark of the shop is not drawn' }),
  /* the front, from the lot */
  t('name-front', 'bigname', [-4.36, 8.46], C, 'solve', { y: 5.06, size: [6.2, 0.62] }), t('board-front', 'board', [-4.41, 8.46], C, 'solve', { y: 4.45, size: [3.9, 0.48], words: 'plateWords' }), t('number-front', 'number15701', [5.37, 8.46], C, 'solve', { y: 3.40, size: [0.62, 0.20] }),
  t('board-next', 'board', [2.85, 8.46], C, 'eye', { y: 4.75, size: [3.6, 0.5], tone: 'blue', guess: 'the neighbour\'s sign, left blank' }),
  t('fence', 'fence', [-7.06, 11.0], C, 'ray', { size: [6.18, 1.0], room: 'both', guess: 'how near the kerb: it stands on the walk, at its edge' }), t('seat-out-1', 'metal', [-4.55, 9.0], C, 'ray', { turn: 60 }), t('round-out', 'round', [-0.86, 8.98], C, 'ray', {}), t('folding-1', 'folding', [-1.45, 8.85], C, 'ray', { turn: 90 }), t('folding-2', 'folding', [-0.22, 8.9], C, 'ray', { turn: 270 }), t('mat', 'mat', [-2.55, 9.35], C, 'ray', { size: [1.9, 0.9] }),
  t('car-1', 'car', [3.25, 12.2], C, 'ray', { turn: 90, tone: '#cfdcf0', guess: 'of no make; how far from the kerb: set a hand clear of it' }), t('pole', 'pole', [-6.1, -7.3], C, 'eye', { guess: 'how far off' }),
];
