/* What stood in the room, a row each: what it is, where, from which date to which, which photograph says so. The fields are those of places/gardena-2112/things.js.
   src: 'solve' (a point of the one solve) · 'ray' (a pixel of a solved picture laid on the surface the thing stands on) · 'eye' (set beside things that were measured).
   Two states: July 2020, the seats closed and the chairs turned up on the tables; May 2021, in use. The day the one became the other is not known (the first picture
   of the second is of 9/5/2021), so the first is kept until that day. */
import { there, changesOf } from '../../engine/dates.js';
export { there };
export const OPEN = '2021-05-09', TOP = 0.76, SIZE = [2.90, TOP, 1.02];
const A = { to: OPEN }, Z = { from: OPEN };
/** a chair turned up on a table: its seat lies on the top, its back hangs over the edge (turn 0: over the side towards the room, 180: over the other) */
const up = (id, x, z, turn, src, seen) => ({ id, kind: 'chair', ...A, up: true, at: [x, z], y: TOP, turn, src, seen });
const chair = (id, when, x, z, turn, src, seen, more = {}) => ({ id, kind: 'chair', ...when, at: [x, z], turn, src, seen, solid: true, size: [0.44, 0.8, 0.44], ...more });

export const THINGS = [
  /* ── July 2020 ── */
  { id: 'books-july', kind: 'shelfThings', ...A, state: 'july', at: [2.9, 0.13], src: 'eye', seen: 'IMG_3951, 3985, 3986: which bay holds what', guess: 'the lowest row, hidden by the table' },
  { id: 'table-1-july', kind: 'table', ...A, at: [2.43, 2.57], size: SIZE, tone: 'pale', src: 'ray', seen: 'IMG_3951, 3985, 3986', solid: true },
  { id: 'table-2-july', kind: 'table', ...A, at: [2.40, 5.06], size: SIZE, tone: 'dark', src: 'ray', seen: 'IMG_3986', guess: 'how deep it is (taken as the first)', solid: true },
  up('up-1a', 1.13, 2.29, 205, 'ray', 'IMG_3986'), up('up-1b', 1.58, 2.30, 184, 'ray', 'IMG_3985, 3986'), up('up-1c', 2.00, 2.30, 178, 'ray', 'IMG_3951, 3985, 3986'), up('up-1d', 2.42, 2.29, 182, 'ray', 'IMG_3951, 3985, 3986'), up('up-1e', 2.90, 2.27, 176, 'ray', 'IMG_3951, 3985, 3986'),
  up('up-1f', 1.98, 2.92, 4, 'ray', 'IMG_3985, 3986'), up('up-1g', 2.42, 2.93, 357, 'ray', 'IMG_3951, 3985, 3986'), up('up-1h', 2.90, 2.93, 3, 'ray', 'IMG_3951, 3985, 3986'), up('up-1i', 3.40, 2.93, 358, 'ray', 'IMG_3985, 3986'),
  up('up-2a', 1.12, 4.74, 183, 'ray', 'IMG_3986'), up('up-2b', 1.60, 4.73, 177, 'ray', 'IMG_3986'), up('up-2c', 2.21, 4.73, 181, 'ray', 'IMG_3985, 3986'), up('up-2d', 2.64, 4.73, 184, 'ray', 'IMG_3985, 3986'), up('up-2e', 3.10, 4.73, 178, 'eye', 'IMG_3986'),
  chair('floor-1', A, 1.33, 3.18, 156, 'ray', 'IMG_3986: the one chair left standing at the table’s end'),
  chair('floor-2', { to: '2020-07-25' }, 3.80, 3.14, 128, 'eye', 'IMG_3951: by the table’s end; gone on 25/7 (IMG_3985)'),
  chair('floor-3', A, 4.02, 2.30, 92, 'eye', 'IMG_3951, 3985, 3986: its back beyond the table'),
  chair('floor-4', A, 4.16, 5.30, 95, 'eye', 'IMG_3986: at the far end of the second table'),
  chair('floor-5', A, 4.05, 6.02, 140, 'eye', 'IMG_3986: at the picture’s edge', { guess: 'where exactly' }),
  { id: 'napkins', kind: 'napkins', from: '2020-07-25', to: OPEN, at: [1.74, 2.82], y: TOP, turn: 20, src: 'ray', seen: 'IMG_3985, 3986: brown paper napkins' },
  { id: 'cable', kind: 'cable', to: '2020-07-25', at: [2.52, 2.52], y: TOP, src: 'ray', seen: 'IMG_3951: a white cable and a blue pen' },
  { id: 'printer', kind: 'printer', from: '2020-07-25', to: OPEN, at: [3.50, 5.30], y: TOP, turn: 96, size: [0.44, 0.24, 0.36], src: 'ray', seen: 'IMG_3986: a white printer and its cable' },

  /* ── May 2021 ── */
  { id: 'books-may', kind: 'shelfThings', ...Z, state: 'may', at: [2.9, 0.13], src: 'eye', seen: 'IMG_6897: which bay holds what', guess: 'the two bays by the brick and the two lowest rows' },
  { id: 'table-1-may', kind: 'table', ...Z, at: [3.21, 3.05], size: SIZE, tone: 'pale', src: 'ray', seen: 'IMG_6897', guess: 'that its far end touches the brick (its length is that of July)', solid: true },
  { id: 'table-2-may', kind: 'table', ...Z, at: [3.21, 5.45], size: SIZE, tone: 'dark', src: 'ray', seen: 'IMG_6897, 6898', solid: true },
  chair('may-1a', Z, 1.80, 2.52, 4, 'ray', 'IMG_6897'), chair('may-1b', Z, 2.41, 2.50, 357, 'ray', 'IMG_6897'), chair('may-1c', Z, 3.06, 2.50, 2, 'ray', 'IMG_6897'),
  chair('may-1d', Z, 2.13, 3.62, 172, 'ray', 'IMG_6897'), chair('may-1e', Z, 2.72, 3.62, 184, 'ray', 'IMG_6897'), chair('may-1f', Z, 3.26, 3.63, 179, 'ray', 'IMG_6897'), chair('may-1g', Z, 3.80, 3.64, 181, 'ray', 'IMG_6897'),
  chair('may-2a', Z, 2.10, 4.80, 3, 'ray', 'IMG_6897'), chair('may-2b', Z, 2.59, 4.80, 358, 'ray', 'IMG_6897'), chair('may-2c', Z, 3.13, 4.80, 2, 'ray', 'IMG_6897'), chair('may-2d', Z, 3.78, 4.80, 359, 'ray', 'IMG_6897'),
  { id: 'stand-white', kind: 'stand', ...Z, at: [2.12, 3.26], y: TOP, turn: 12, size: [0.10, 0.17, 0.05], colour: '#eef0ee', src: 'ray', seen: 'IMG_6897: a small white card standing' },
  { id: 'card', kind: 'tent', ...Z, at: [3.26, 3.34], y: TOP, turn: 4, size: [0.20, 0.06, 0.08], colour: '#f2f0ec', src: 'ray', seen: 'IMG_6897' },
  { id: 'paper-1', kind: 'paper', ...Z, at: [2.52, 3.20], y: TOP, turn: 30, size: [0.21, 0.003, 0.28], colour: '#f0eeea', src: 'ray', seen: 'IMG_6897' },
  { id: 'paper-2', kind: 'paper', ...Z, at: [2.93, 5.24], y: TOP, turn: 28, size: [0.28, 0.003, 0.20], colour: '#f1d9b8', src: 'ray', seen: 'IMG_6897: two notices on the table (not copied out)' },
  { id: 'paper-3', kind: 'paper', ...Z, at: [2.86, 5.31], y: TOP + 0.004, turn: 14, size: [0.28, 0.003, 0.20], colour: '#dfe6ee', src: 'ray', seen: 'IMG_6897' },
  { id: 'stand-red', kind: 'stand', ...Z, at: [3.62, 5.36], y: TOP, turn: 4, size: [0.105, 0.165, 0.06], colour: '#a8455a', src: 'ray', seen: 'IMG_6897: a red card in a clear stand (its words not copied out)' },
  { id: 'cup', kind: 'cup', ...Z, at: [4.06, 5.62], y: TOP, src: 'eye', seen: 'IMG_6898: his cup' },
];
export const CHANGES = changesOf(THINGS);
/** the date each year opens on: the widest picture of its state */
export const DAY = { 2020: '2020-07-25T20:14', 2021: '2021-05-09T17:26' };
/** how the room was lit when each picture was taken (room.js: LIGHT). The night of May 2021 is in none of them: it is July's night over May's room, a GUESS */
export const MOODS = [
  { to: OPEN, chieu: 'day', toi: 'night', seen: 'IMG_3950, 3951 (12/7/2020 15:38: every lamp off, grey daylight) · IMG_3985, 3986 (25/7/2020 20:14: every lamp lit)' },
  { from: OPEN, chieu: 'late', toi: 'night', seen: 'IMG_6897, 6898 (9/5/2021 17:26: the lamps lit, daylight besides)', guess: 'its night' },
];
