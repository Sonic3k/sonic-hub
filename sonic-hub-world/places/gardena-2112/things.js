/* What stood in his room at Gardena, a row each: what it is, where, from which date to which, and which photograph says so. The fields are those of
   places/anza-20606/things.js; engine/room.js knows how each `kind` is drawn, room.js here the few that only this room has.

   src: 'solve' (a point of the one solve) · 'ray' (a pixel of a solved picture laid on the surface the thing stands on) · 'own' (he measured the piece himself on
   26/3/2022, before the move) · 'eye' (set beside things that were measured). A thing that came along from Anza keeps its measure. */
import { there, changesOf } from '../../engine/dates.js';
export { there };
export const DESK = { x0: 2.576, x1: 3.336, z0: 2.531, z1: 3.591, h: 0.833 };
export const TABLE = { x0: 0, x1: 0.80, z0: 0.48, z1: 1.67, h: 0.29 };
export const BED = { x0: 0.06, x1: 1.58, z0: 1.68, z1: 3.64, h: 0.25 };
export const PIANO = { x0: 2.90, x1: 3.195, z0: 1.214, z1: 2.54 };
const T = TABLE.h, K = DESK.h, B = BED.h, G = 0.40, GREY = [0.57, G, 0.39];   // G: the small grey table's top. Its measure is the middle of four pictures (IMG_9955, 9957, 0194, the clip IMG_0439: 0.51–0.64 by 0.38–0.41, 0.33–0.42 high)

export const THINGS = [
  /* ── the floor, three times ── */
  { id: 'floor-carpet', kind: 'floorCarpet', to: '2022-04-09T12', at: [1.71, 1.83], src: 'solve', seen: 'the clips IMG_9896 (31/3), 9949–9951 (9/4, 9:48): a brown carpet wall to wall', whole: true },
  { id: 'floor-ply', kind: 'floorPly', from: '2022-04-09T12', to: '2022-04-29', at: [1.71, 1.83], src: 'solve', seen: 'IMG_9955, 9957 (9/4): bare plywood with drops of paint', guess: 'how long it stayed bare: the new boards are first seen on 29/4', whole: true },
  { id: 'floor-boards', kind: 'floorBoards', from: '2022-04-29', at: [1.71, 1.83], src: 'solve', seen: 'IMG_0438, 0442, 0443, 1141, 1142: grey boards 0.132 m wide laid towards the window', whole: true },

  /* ── moving in: 31/3 to 9/4, on the old carpet ── */
  { id: 'mattress-white-1', kind: 'mattress', to: '2022-04-09T12', at: [0.80, 2.66], size: [1.40, 0.25, 1.92], colour: '#dedcd6', src: 'eye', seen: 'IMG_9896', solid: true, hang: 0, fitted: true },
  { id: 'mattress-green-1', kind: 'springMattress', to: '2022-04-09T12', at: [2.90, 2.62], size: [0.97, 0.22, 1.90], src: 'eye', seen: 'IMG_9896, 9949–9951: a single mattress with green piping, along the wall by the window', solid: true },
  { id: 'blanket-red-1', kind: 'blanket', to: '2022-04-09T12', at: [2.92, 2.70], y: 0.22, turn: 80, size: [0.66, 0.18, 0.95], colour: '#8f3122', src: 'eye', seen: 'IMG_9896, 9949', crease: 0.45 },
  { id: 'pillow-1', kind: 'pillow', to: '2022-04-09T12', at: [2.88, 3.34], y: 0.22, size: [0.68, 0.13, 0.42], colour: '#dcdad4', src: 'eye', seen: 'IMG_9896' },
  { id: 'pillow-grey-1', kind: 'pillow', to: '2022-04-09T12', at: [0.72, 3.30], y: B, size: [0.70, 0.14, 0.42], colour: '#6d6c6e', src: 'eye', seen: 'IMG_9896' },
  { id: 'table-grey-1', kind: 'lowGreyTable', to: '2022-04-09T12', at: [0.42, 0.62], size: [0.39, G, 0.57], turn: 0, src: 'eye', seen: 'IMG_9896, 9891 (31/3)', solid: true },
  { id: 'laptop-1', kind: 'laptop', to: '2022-04-09T12', at: [0.40, 0.60], y: G, turn: 12, colour: '#1b1b1e', screen: 'off', src: 'eye', seen: 'IMG_9896, 9891' },
  { id: 'mousemat-1', kind: 'mouseMat', to: '2022-04-09T12', at: [0.46, 0.80], y: G, turn: 10, src: 'eye', seen: 'IMG_9891, 9896' },
  { id: 'suitcase-teal', kind: 'suitcaseFlat', to: '2022-04-09T12', at: [2.05, 0.24], size: [0.76, 0.26, 0.46], colour: '#2d6f6b', src: 'eye', seen: 'IMG_9896, 9949–9951: lying by the wall between the niche and the door', solid: true },
  { id: 'backpack-1', kind: 'backpack', to: '2022-04-09T12', at: [2.12, 0.62], turn: 4, size: [0.34, 0.48, 0.26], colour: '#34363b', src: 'eye', seen: 'IMG_9896, 9950' },
  { id: 'water-pack', kind: 'waterPack', to: '2022-04-09T12', at: [2.18, 3.44], size: [0.40, 0.21, 0.27], src: 'eye', seen: 'IMG_9896: a pack of water under the window' },

  /* ── 9/4/2022: the carpet is out ── */
  { id: 'carpet-piece', kind: 'carpetPiece', from: '2022-04-09T12', to: '2022-04-29', at: [1.565, 2.525], size: [1.73, 0.016, 2.27], src: 'ray', seen: 'IMG_9955, 9957: a piece of the old carpet left to sit on' },
  { id: 'table-grey-2', kind: 'lowGreyTable', from: '2022-04-09T12', to: '2022-04-09T18', at: [1.29, 2.84], size: GREY, turn: 0, src: 'ray', seen: 'IMG_9955 (13:36)', solid: true },
  { id: 'laptop-2', kind: 'laptop', from: '2022-04-09T12', to: '2022-04-09T18', at: [1.20, 2.87], y: G, turn: 2, colour: '#1b1b1e', screen: 'off', src: 'ray', seen: 'IMG_9955' },
  { id: 'drink-2', kind: 'drinkCup', from: '2022-04-09T12', to: '2022-04-09T18', at: [1.52, 2.72], y: G, colour: '#a8442f', src: 'ray', seen: 'IMG_9955' },
  { id: 'cable-2', kind: 'cableHeap', from: '2022-04-09T12', to: '2022-04-09T18', at: [1.95, 2.95], y: 0.018, size: [0.5, 0.02, 0.4], colour: '#141416', src: 'ray', seen: 'IMG_9955' },
  { id: 'table-grey-3', kind: 'lowGreyTable', from: '2022-04-09T18', to: '2022-04-29', at: [1.35, 2.82], size: GREY, turn: 5, src: 'ray', seen: 'IMG_9957 (20:40)', solid: true },
  { id: 'laptop-3', kind: 'laptop', from: '2022-04-09T18', to: '2022-04-29', at: [1.23, 2.83], y: G, turn: 200, colour: '#1b1b1e', screen: 'off', src: 'ray', seen: 'IMG_9957' },
  { id: 'mousemat-3', kind: 'mouseMat', from: '2022-04-09T18', to: '2022-04-29', at: [1.52, 2.90], y: G, turn: 20, src: 'ray', seen: 'IMG_9957' },
  { id: 'cup-3', kind: 'drinkCup', from: '2022-04-09T18', to: '2022-04-29', at: [1.53, 2.73], y: G, colour: '#cfc6b4', src: 'ray', seen: 'IMG_9957' },
  { id: 'jacket-3', kind: 'heap', from: '2022-04-09T18', to: '2022-04-29', at: [1.92, 2.80], y: 0.016, turn: 8, size: [0.74, 0.20, 0.50], colour: '#55585b', src: 'ray', seen: 'IMG_9957: a grey jacket with orange in it', crease: 0.45 },
  { id: 'jacket-3b', kind: 'heap', from: '2022-04-09T18', to: '2022-04-29', at: [1.95, 2.58], y: 0.05, turn: 20, size: [0.16, 0.14, 0.42], colour: '#a24a2c', src: 'ray', seen: 'IMG_9957', crease: 0.45 },
  { id: 'blanket-teal', kind: 'heap', from: '2022-04-09T18', to: '2022-04-29', at: [1.90, 2.09], y: 0.016, turn: 8, size: [0.46, 0.17, 0.90], colour: '#1b4a5c', src: 'ray', seen: 'IMG_9957', crease: 0.45 },
  { id: 'backpack-3', kind: 'backpack', from: '2022-04-09T18', to: '2022-04-29', at: [2.08, 3.38], y: 0.016, turn: 176, size: [0.34, 0.48, 0.24], colour: '#22252d', src: 'ray', seen: 'IMG_9957: against the window’s wall' },
  { id: 'dustpan', kind: 'dustpan', from: '2022-04-09T12', to: '2022-04-29', at: [0.19, 0.17], turn: 40, src: 'ray', seen: 'IMG_9955, 9957: a red dustpan on a stick in the corner' },
  { id: 'slippers-2', kind: 'slippers', from: '2022-04-09T12', to: '2022-04-09T18', at: [2.90, 1.21], turn: 70, src: 'ray', seen: 'IMG_9955' },
  { id: 'slippers-3', kind: 'slippers', from: '2022-04-09T18', to: '2022-04-29', at: [2.73, 1.14], turn: 28, src: 'ray', seen: 'IMG_9957' },

  /* ── 29/4 to 29/5/2022: the new floor, two mattresses, the low table as a desk ── */
  { id: 'mattress-white-4', kind: 'mattress', from: '2022-04-29', to: '2022-05-29', at: [0.76, 2.66], size: [1.40, 0.25, 1.92], colour: '#cfccc4', src: 'ray', seen: 'IMG_0192, 0194', solid: true, hang: 0, fitted: true },
  { id: 'mattress-green-4', kind: 'springMattress', from: '2022-04-29', to: '2022-05-29', at: [2.65, 2.62], size: [0.97, 0.24, 1.90], src: 'ray', seen: 'IMG_0192, 0194', solid: true },
  { id: 'blanket-red-4', kind: 'blanket', from: '2022-04-29', to: '2022-05-29', at: [2.67, 2.86], y: 0.24, turn: 20, size: [0.74, 0.20, 1.10], colour: '#7a2a1a', src: 'ray', seen: 'IMG_0192, 0194', crease: 0.45 },
  { id: 'pillow-4', kind: 'pillow', from: '2022-04-29', to: '2022-05-29', at: [2.75, 3.38], y: 0.24, size: [0.62, 0.13, 0.36], colour: '#9aa19c', src: 'eye', seen: 'IMG_0194' },
  { id: 'table-grey-4', kind: 'lowGreyTable', from: '2022-04-29', to: '2022-05-29', at: [1.975, 3.33], size: [0.39, G, 0.57], turn: 0, src: 'ray', seen: 'IMG_0194: between the two mattresses, under the window', solid: true },
  { id: 'laptops-4', kind: 'books', from: '2022-04-29', to: '2022-05-29', at: [1.95, 3.26], y: G, turn: 80, size: [0.24, 0.07, 0.33], src: 'ray', seen: 'IMG_0194: a pile of dark laptops and a box' },
  { id: 'backpack-4', kind: 'backpack', from: '2022-04-29', to: '2022-05-29', at: [1.86, 2.90], turn: 0, size: [0.32, 0.46, 0.22], colour: '#2f3238', src: 'ray', seen: 'IMG_0194' },
  { id: 'mat-4', kind: 'yogaMat', from: '2022-04-29', to: '2022-05-29', at: [1.815, 1.695], size: [0.70, 0.006, 2.06], colour: '#1d4278', src: 'ray', seen: 'IMG_0194: the blue mat on the floor between the two mattresses' },
  { id: 'pillow-grey-4', kind: 'pillow', from: '2022-04-29', to: '2022-05-29', at: [0.80, 3.40], y: B, size: [0.70, 0.14, 0.34], colour: '#4b4b50', src: 'ray', seen: 'IMG_0194' },
  { id: 'jacket-blue-4', kind: 'heap', from: '2022-04-29', to: '2022-05-29', at: [0.98, 2.36], y: B, turn: 30, size: [0.56, 0.17, 0.48], colour: '#16365f', src: 'ray', seen: 'IMG_0194: a blue quilted jacket', crease: 0.45 },
  { id: 'blanket-4', kind: 'blanket', from: '2022-04-29', to: '2022-05-29', at: [0.36, 2.74], y: B, turn: 8, size: [0.56, 0.18, 1.05], colour: '#9b887b', src: 'ray', seen: 'IMG_0194', crease: 0.45 },
  { id: 'low-table-4', kind: 'lacquerTable', from: '2022-04-29', to: '2022-05-29', at: [0.64, 1.10], turn: 90, size: [0.80, 0.29, 1.19], look: 'clean', src: 'own', seen: 'IMG_0192, 0276: across the room before the white mattress; its place by eye', solid: true },
  { id: 'monitor-4', kind: 'monitor', from: '2022-04-29', to: '2022-05-29', at: [0.26, 1.34], y: T, turn: 196, screen: 'page', src: 'eye', seen: 'IMG_0192, 0276' },
  { id: 'laptop-4a', kind: 'laptop', from: '2022-04-29', to: '2022-05-29', at: [0.42, 1.06], y: T, turn: 186, colour: '#46464a', screen: 'mail', src: 'eye', seen: 'IMG_0192, 0276' },
  { id: 'laptop-4b', kind: 'laptop', from: '2022-04-29', to: '2022-05-29', at: [0.94, 1.10], y: T, turn: 166, colour: '#3c3a38', screen: 'glass', src: 'eye', seen: 'IMG_0192, 0276' },
  { id: 'speaker-4a', kind: 'speaker', from: '2022-04-29', to: '2022-05-29', at: [0.62, 1.38], y: T, led: true, src: 'eye', seen: 'IMG_0192, 0276' },
  { id: 'speaker-4b', kind: 'speaker', from: '2022-04-29', to: '2022-05-29', at: [0.82, 1.40], y: T, src: 'eye', seen: 'IMG_0192, 0276' },
  { id: 'water-4', kind: 'waterBottle', from: '2022-04-29', to: '2022-05-29', at: [0.66, 1.18], y: T, src: 'eye', seen: 'IMG_0276' },
  { id: 'mug-4', kind: 'mug', from: '2022-04-29', to: '2022-05-29', at: [0.14, 1.12], y: T, turn: 60, src: 'eye', seen: 'IMG_0276' },
  { id: 'mousemat-4', kind: 'mouseMat', from: '2022-04-29', to: '2022-05-29', at: [0.17, 0.88], y: T, turn: 184, src: 'eye', seen: 'IMG_0276' },
  { id: 'handheld-4', kind: 'handheld', from: '2022-04-29', to: '2022-05-29', at: [0.44, 0.84], y: T, turn: 186, screen: 'page', ends: ['#d8432f', '#2a8f96'], src: 'eye', seen: 'IMG_0276' },
  { id: 'scissors-4', kind: 'scissors', from: '2022-04-29', to: '2022-05-29', at: [0.64, 0.90], y: T, turn: 160, src: 'eye', seen: 'IMG_0276' },
  { id: 'cables-4', kind: 'cableHeap', from: '2022-04-29', to: '2022-05-29', at: [0.68, 1.14], y: T, size: [0.3, 0.02, 0.4], colour: '#17171a', src: 'eye', seen: 'IMG_0192, 0276' },
  { id: 'carton-4', kind: 'cardBox', from: '2022-04-29', to: '2022-05-29', at: [2.24, 1.53], turn: 8, size: [0.62, 0.38, 0.46], colour: '#8a6544', src: 'ray', seen: 'IMG_0192, 0194, 0276: a big carton used as a table' },
  { id: 'cup-4', kind: 'drinkCup', from: '2022-04-29', to: '2022-05-29', at: [2.13, 1.46], y: 0.38, colour: '#d8cfc0', src: 'ray', seen: 'IMG_0192, 0194' },
  { id: 'cup-4b', kind: 'drinkCup', from: '2022-04-29', to: '2022-05-29', at: [2.21, 1.62], y: 0.38, colour: '#d8cfc0', src: 'ray', seen: 'IMG_0192, 0194' },
  { id: 'water-4b', kind: 'waterBottle', from: '2022-04-29', to: '2022-05-29', at: [2.44, 1.60], y: 0.38, src: 'ray', seen: 'IMG_0194' },
  { id: 'box-white-4', kind: 'cardBox', from: '2022-04-29', to: '2022-05-29', at: [1.60, 1.40], turn: 12, size: [0.40, 0.07, 0.28], colour: '#e4e3df', src: 'ray', seen: 'IMG_0194: a flat white box on the mat, a black laptop open on it' },
  { id: 'laptop-4c', kind: 'laptop', from: '2022-04-29', to: '2022-05-29', at: [1.62, 1.40], y: 0.07, turn: 192, colour: '#1b1b1e', screen: 'page', src: 'ray', seen: 'IMG_0194' },

  /* ── from 29/5/2022: his room as he lived in it ── */
  { id: 'bed', kind: 'mattress', from: '2022-05-29', at: [0.82, 2.66], size: [1.52, 0.25, 1.96], colour: '#e2e1df', dots: '#4a4b55', src: 'solve', seen: 'IMG_0438, 0442, 0443; the clip IMG_0439: a queen mattress on the floor, a white sheet with small dark lozenges', solid: true, hang: 0, fitted: true },
  { id: 'desk', kind: 'trestleDesk', from: '2022-05-29', at: [2.956, 3.061], size: [0.76, 0.833, 1.06], turn: -2.6, src: 'own', seen: 'IMG_0438, 0442, 0439', solid: true },
  { id: 'piano', kind: 'piano', from: '2022-05-29', at: [3.0475, 1.877], size: [0.295, 0.154, 1.326], src: 'solve', seen: 'IMG_0438, 0442, 0443: its high end under the desk’s edge', solid: true },
  { id: 'lamp', kind: 'floorLamp', from: '2022-05-29', at: [3.148, 2.400], size: [0.25, 1.85, 0.25], lean: [-0.028, 0.020], neck: [[-0.037, 1.182, 0.039], [-0.039, 1.216, 0.047], [-0.044, 1.258, 0.064], [-0.054, 1.304, 0.098], [-0.063, 1.341, 0.131], [-0.073, 1.358, 0.165]], cup: [-0.089, 1.355, 0.194], look: [-0.368, -0.818, 0.442], flex: [[3.24, 0.02, 2.36], [3.33, 0.006, 2.34], [3.395, 0.10, 2.42], [3.405, 0.29, 2.45]], src: 'solve', seen: 'IMG_0438, 0442, 0443: the lamp of Anza', guess: 'where its lead ends' },
  { id: 'chair-office-29', kind: 'officeChair', same: 'chair-office', from: '2022-05-29', to: '2022-05-29T18:08', at: [1.99, 2.97], turn: 264, size: [0.62, 1.06, 0.62], src: 'ray', seen: 'IMG_0438 (29/5/2022)', solid: true },
  { id: 'chair-office', kind: 'officeChair', same: 'chair-office', from: '2022-05-29T18:08', at: [2.28, 3.05], turn: 246, size: [0.62, 1.06, 0.62], src: 'ray', seen: 'the clip IMG_0439 (29/5, 18:13), IMG_0442, 0443 (30/5/2022): a hand nearer the desk', solid: true },
  { id: 'chair-piano', kind: 'slatChair', from: '2022-05-30', at: [2.66, 1.86], turn: 262, src: 'ray', seen: 'IMG_0442, 0443 (30/5)', solid: true },
  { id: 'chair-piano-29', kind: 'slatChair', same: 'chair-piano', from: '2022-05-29T18:08', to: '2022-05-30', at: [2.63, 2.03], turn: 270, src: 'ray', seen: 'the clip IMG_0439 (18:13); not there at 18:05 (IMG_0438)', solid: true },
  { id: 'cushion', kind: 'foldedWhite', from: '2022-05-30', at: [2.66, 1.86], y: 0.452, turn: 258, size: [0.34, 0.06, 0.32], src: 'ray', seen: 'IMG_0442: something white folded on the seat' },
  { id: 'cushion-29', kind: 'foldedWhite', same: 'cushion', from: '2022-05-29T18:08', to: '2022-05-30', at: [2.64, 2.04], y: 0.452, turn: 266, size: [0.36, 0.07, 0.36], src: 'ray', seen: 'the clip IMG_0439' },
  { id: 'low-table', kind: 'lacquerTable', from: '2022-05-30', at: [0.40, 1.075], size: [0.80, 0.29, 1.19], look: 'clean', src: 'own', seen: 'IMG_0442, 0443', solid: true },
  { id: 'low-table-29', kind: 'lacquerTable', same: 'low-table', from: '2022-05-29', to: '2022-05-30', at: [0.47, 0.945], turn: 5, size: [0.80, 0.29, 1.19], look: 'clean', src: 'ray', seen: 'the clip IMG_0439 (18:13): a hand nearer the niche than the day after, a little askew', solid: true },
  { id: 'mat', kind: 'yogaMat', from: '2022-05-30', at: [1.62, 1.15], size: [2.06, 0.006, 0.82], colour: '#1d4278', src: 'ray', seen: 'IMG_0442, 0443: a blue mat, its end under the low table' },
  { id: 'mat-29', kind: 'yogaMat', same: 'mat', from: '2022-05-29', to: '2022-05-30', at: [1.49, 1.05], size: [2.06, 0.006, 0.82], colour: '#1d4278', src: 'ray', seen: 'the clip IMG_0439' },
  { id: 'lamp-black', kind: 'gooseLamp', from: '2022-05-30', at: [0.12, 1.52], y: T, turn: 262, src: 'ray', seen: 'IMG_0442, 0443' },
  { id: 'lamp-black-29', kind: 'gooseLamp', same: 'lamp-black', from: '2022-05-29', to: '2022-05-30', at: [0.18, 1.38], y: T, turn: 275, src: 'ray', seen: 'the clip IMG_0439' },
  { id: 'table-grey', kind: 'lowGreyTable', from: '2022-05-30', at: [2.065, 0.356], size: GREY, turn: 0, src: 'ray', seen: 'IMG_0442 (its corner)', solid: true, to: '2022-10-07' },
  { id: 'table-grey-oct', kind: 'lowGreyTable', same: 'table-grey', from: '2022-10-07', at: [1.93, 0.215], size: GREY, turn: 0, src: 'ray', seen: 'IMG_1142 (7/10/2022): against the closet’s wall', guess: 'that it stayed there', solid: true },
  { id: 'table-grey-29', kind: 'lowGreyTable', same: 'table-grey', from: '2022-05-29', to: '2022-05-30', at: [1.975, 0.285], size: GREY, turn: 0, src: 'ray', seen: 'the clip IMG_0439', solid: true },
  { id: 'mug-grey', kind: 'mug', from: '2022-05-29', to: '2022-05-30', at: [2.03, 0.235], y: G, turn: 30, src: 'ray', seen: 'IMG_0439' },
  { id: 'cables-floor', kind: 'cableHeap', from: '2022-05-29', at: [3.18, 1.95], size: [0.34, 0.03, 0.42], colour: '#17171a', src: 'ray', seen: 'IMG_0438, 0442' },
  { id: 'cables-desk', kind: 'cables', from: '2022-05-29', at: [3.22, 2.95], y: K, src: 'eye', seen: 'IMG_0438' },
  { id: 'monitor', kind: 'monitor', from: '2022-05-29', to: '2022-12-18', at: [3.155, 3.402], y: K, turn: 118, screen: 'blank', raise: 0.077, src: 'ray', seen: 'IMG_0438, 0442' },
  { id: 'monitor-final', kind: 'monitor', from: '2022-12-18', at: [3.165, 3.372], y: K, turn: 90, screen: 'match', raise: 0.077, src: 'ray', seen: 'IMG_1325–1327 (18/12/2022, 9:48): turned to face the room, a football match on it; drawn' },
  { id: 'laptop', kind: 'laptop', from: '2022-05-29', at: [2.936, 2.990], y: K, turn: 82.5, colour: '#77736f', screen: 'mail', src: 'ray', seen: 'IMG_0438, 0442', to: '2022-12-18' },
  { id: 'laptop-18', kind: 'laptop', from: '2022-12-18', at: [3.17, 2.80], y: K, turn: 100, colour: '#77736f', screen: 'off', src: 'eye', seen: 'IMG_1325–1327 (18/12): its dark edge at the left of the picture, nothing before the monitor', guess: 'where exactly it stands' },
  { id: 'laptop-black-shut', kind: 'slab', from: '2022-05-29', to: '2022-05-30', at: [2.807, 3.515], y: K, turn: 175.5, size: [0.36, 0.022, 0.245], colour: '#17171a', src: 'ray', seen: 'IMG_0438, 0439: shut, a white mouse on it' },
  { id: 'mouse-white', kind: 'whiteMouse', from: '2022-05-29', to: '2022-05-30', at: [2.698, 3.400], y: K + 0.022, turn: 140, src: 'ray', seen: 'IMG_0438, 0439' },
  { id: 'laptop-black', kind: 'laptop', from: '2022-05-30', at: [2.76, 3.42], y: K, turn: 164, colour: '#17171a', screen: 'page', src: 'ray', seen: 'IMG_0442, 0443', to: '2022-12-18' },
  { id: 'laptop-black-18', kind: 'laptop', same: 'laptop-black', from: '2022-12-18', at: [2.87, 3.40], y: K, turn: 118, colour: '#17171a', screen: 'page', src: 'eye', seen: 'IMG_1325–1327 (18/12): its lit screen at the right of the monitor' },
  { id: 'mousemat', kind: 'mouseMat', from: '2022-05-29', at: [2.840, 3.230], y: K, turn: 90, size: [0.187, 0.003, 0.225], src: 'ray', seen: 'IMG_0438, 0442' },
  { id: 'speaker-n', kind: 'speaker', from: '2022-05-29', at: [3.300, 2.720], y: K, led: true, turn: 72, src: 'ray', seen: 'IMG_0438, 0439, 1327' },
  { id: 'speaker-s', kind: 'speaker', from: '2022-05-29', at: [3.27, 3.24], y: K, turn: 84, src: 'eye', seen: 'IMG_0438, 0439' },
  { id: 'pens', kind: 'penCup', from: '2022-05-29', to: '2022-12-18', at: [3.249, 2.875], y: K, src: 'ray', seen: 'IMG_0438, 0439: a wire cup with scissors' },
  { id: 'phone', kind: 'phoneUp', from: '2022-05-29', at: [3.070, 3.389], y: K, turn: 130, src: 'ray', seen: 'IMG_0438, 0439: a phone standing in its holder', to: '2022-12-18' },
  { id: 'mug', kind: 'mug', from: '2022-05-30', at: [3.05, 2.66], y: K, turn: 20, src: 'eye', seen: 'IMG_0442' },
  { id: 'basket', kind: 'basket', from: '2022-05-29', to: '2022-05-29T18:08', at: [3.17, 1.06], size: [0.44, 0.40, 0.34], turn: 80, src: 'ray', seen: 'IMG_0438: a white laundry basket at the piano’s end', solid: true },
  { id: 'basket-niche', kind: 'basket', from: '2022-05-29T18:08', at: [1.27, -0.93], size: [0.44, 0.40, 0.34], src: 'ray', seen: 'the clip IMG_0439: the basket in the niche, by the bathroom’s door', solid: true },
  { id: 'panel-floor', kind: 'slab', from: '2022-05-29', to: '2022-05-30', at: [2.88, 2.50], turn: 8, size: [0.33, 0.024, 0.30], colour: '#17181b', src: 'ray', seen: 'IMG_0438: a flat black box on the floor' },
  { id: 'tablet-bed', kind: 'slab', from: '2022-05-29', to: '2022-05-30', at: [1.36, 3.42], y: B, turn: 4, size: [0.25, 0.009, 0.18], colour: '#2a2422', src: 'ray', seen: 'IMG_0438, 0439' },
  { id: 'pillow', kind: 'pillow', from: '2022-05-29', at: [0.74, 3.36], y: B, turn: 356, size: [0.68, 0.14, 0.42], colour: '#143f52', src: 'ray', seen: 'IMG_0439, 0442, 0443' },
  { id: 'bolster', kind: 'bolster', from: '2022-05-29', to: '2022-05-30', at: [0.40, 3.02], y: B, turn: 22, size: [0.21, 0.21, 0.86], colour: '#cfc06a', src: 'eye', seen: 'IMG_0439: a yellow flowered bolster' },
  { id: 'bolster-2', kind: 'bolster', from: '2022-05-30', at: [0.55, 3.08], y: B, turn: 8, size: [0.21, 0.21, 0.80], colour: '#cfc06a', src: 'ray', seen: 'IMG_0442, 0443' },
  { id: 'sheet-heap', kind: 'heap', from: '2022-05-29', at: [0.24, 3.02], y: B, turn: 10, size: [0.38, 0.13, 0.80], colour: '#e4e3df', src: 'ray', seen: 'IMG_0439, 0442: a white cover pushed to the wall', crease: 0.45 },
  { id: 'blanket', kind: 'blanket', from: '2022-05-30', at: [0.54, 2.66], y: B, turn: 24, size: [0.62, 0.20, 0.86], colour: '#a58b63', src: 'ray', seen: 'IMG_0442, 0443: a fleece blanket thrown over the bolster', crease: 0.45, under: '#b39b74' },
  { id: 'phone-bed', kind: 'slab', from: '2022-05-30', at: [1.38, 3.42], y: B, turn: 80, size: [0.075, 0.009, 0.15], colour: '#23252a', src: 'ray', seen: 'IMG_0442' },
  { id: 'cards-box', kind: 'cardBox', from: '2022-05-30', at: [0.16, 1.40], y: T, turn: 70, size: [0.075, 0.03, 0.125], colour: '#8a3a2c', band: '#d8c49a', src: 'ray', seen: 'IMG_0442: a pack of cards' },
  /* the low table on the 29th, full (the clip IMG_0439) */
  { id: 'case-29', kind: 'slab', from: '2022-05-29', to: '2022-05-30', at: [0.40, 0.95], y: T, turn: 84, size: [0.26, 0.045, 0.13], colour: '#1d1e22', src: 'ray', seen: 'IMG_0439: a console’s case' },
  { id: 'console-29', kind: 'handheld', from: '2022-05-29', to: '2022-05-30', at: [0.66, 0.56], y: T, turn: 60, ends: ['#2a8f96', '#d8432f'], src: 'ray', seen: 'IMG_0439' },
  { id: 'bottles-29', kind: 'whiteBottles', from: '2022-05-29', to: '2022-05-30', at: [0.38, 0.77], y: T, turn: 80, size: [0.2, 0.17, 0.08], src: 'ray', seen: 'IMG_0439' },
  { id: 'jar-29', kind: 'lidJar', from: '2022-05-29', to: '2022-05-30', at: [0.22, 0.87], y: T, size: [0.05, 0.10, 0.05], colour: '#c9a24c', lid: '#b5302a', src: 'ray', seen: 'IMG_0439' },
  { id: 'wrap-29', kind: 'clearWrap', from: '2022-05-29', to: '2022-05-30', at: [0.38, 0.52], y: T, size: [0.26, 0.13, 0.20], src: 'ray', seen: 'IMG_0439' },
  { id: 'box-blue-29', kind: 'cardBox', from: '2022-05-29', to: '2022-05-30', at: [0.24, 0.50], y: T, turn: 88, size: [0.34, 0.11, 0.20], colour: '#23407c', src: 'ray', seen: 'IMG_0439' },
  { id: 'tape-29', kind: 'tapeRoll', from: '2022-05-29', to: '2022-05-30', at: [0.20, 0.60], y: T + 0.112, src: 'ray', seen: 'IMG_0439' },
  { id: 'papers-29', kind: 'cards', from: '2022-05-29', to: '2022-05-30', at: [0.58, 0.45], y: T, turn: 60, size: [0.20, 0.03, 0.22], src: 'ray', seen: 'IMG_0439' },
  { id: 'cables-29', kind: 'cableHeap', from: '2022-05-29', to: '2022-05-30', at: [0.33, 1.17], y: T, size: [0.22, 0.02, 0.26], colour: '#17171a', src: 'ray', seen: 'IMG_0439' },
  { id: 'bag-29', kind: 'shopBag', from: '2022-05-29', to: '2022-05-30', at: [0.55, 0.17], turn: 10, size: [0.32, 0.34, 0.24], colour: '#e3e4e4', src: 'ray', seen: 'IMG_0439: a white carrier bag between the table and the niche' },
  { id: 'bag-blue-29', kind: 'shopBag', from: '2022-05-29', to: '2022-05-30', at: [0.22, 0.17], turn: 100, size: [0.24, 0.40, 0.30], colour: '#233f93', src: 'ray', seen: 'IMG_0439: a blue bag with something red on it behind the white one' },
  { id: 'box-under-29', kind: 'cardBox', from: '2022-05-29', to: '2022-05-30', at: [0.42, 0.52], turn: 92, size: [0.26, 0.10, 0.30], colour: '#d3d1cb', src: 'ray', seen: 'IMG_0439: a white box under the low table' },
  { id: 'cable-lamp', kind: 'cableHeap', from: '2022-05-30', at: [0.12, 1.30], y: T, size: [0.16, 0.02, 0.36], colour: '#17171a', src: 'ray', seen: 'IMG_0442' },
  { id: 'tablet-rest', kind: 'tablet', from: '2022-05-30', to: '2022-07-25', at: [3.142, 1.90], y: 0.808, turn: 90, screen: 'off', src: 'ray', seen: 'IMG_0442, 0443: a tablet on the music rest, dark' },
  { id: 'notebook', kind: 'notebook', from: '2022-07-25', at: [3.142, 1.99], y: 0.808, turn: 90, src: 'ray', seen: 'the clips IMG_0895, 0904, 0909 (7/2022), 1015, 1142, 1153 (8/2022), 1133, 1134 (3/10), 1288–1263 (4/12): an open spiral notebook on the rest' },

  /* ── 7/10/2022: parcels on the mat ── */
  { id: 'parcel-1', kind: 'cardBox', from: '2022-10-07', to: '2022-10-08', at: [1.72, 1.17], turn: 2, size: [0.21, 0.42, 0.38], colour: '#9c7a5a', src: 'ray', seen: 'IMG_1141, 1142' },
  { id: 'parcel-2', kind: 'cardBox', from: '2022-10-07', to: '2022-10-08', at: [1.965, 1.08], turn: 2, size: [0.25, 0.525, 0.57], colour: '#1b1b1e', src: 'ray', seen: 'IMG_1141, 1142' },
  { id: 'parcel-3', kind: 'cardBox', from: '2022-10-07', to: '2022-10-08', at: [2.268, 1.10], turn: 2, size: [0.30, 0.60, 0.56], colour: '#9c7a5a', src: 'ray', seen: 'IMG_1141, 1142' },
  { id: 'gift-bag', kind: 'tote', from: '2022-10-07', to: '2022-10-08', at: [1.83, 1.56], turn: 184, size: [0.34, 0.38, 0.24], colour: '#24488f', src: 'ray', seen: 'IMG_1141, 1142: a big blue bag with red handles, a blanket in it' },

  { id: 'parcel-s1', kind: 'cardBox', from: '2022-10-07', to: '2022-10-08', at: [1.80, 0.19], y: G, turn: 10, size: [0.24, 0.14, 0.18], colour: '#9c7a5a', src: 'ray', seen: 'IMG_1142: small parcels on the grey table' },
  { id: 'parcel-s2', kind: 'cardBox', from: '2022-10-07', to: '2022-10-08', at: [2.06, 0.14], y: G, turn: 350, size: [0.24, 0.12, 0.18], colour: '#9c7a5a', src: 'ray', seen: 'IMG_1142' },
  { id: 'paper-rolls', kind: 'paperRolls', from: '2022-10-07', to: '2022-10-08', at: [1.24, -0.66], size: [0.24, 0.32, 0.24], src: 'ray', seen: 'IMG_1142: a pack of paper rolls by the niche' },

  /* ── December 2022 ── */
  { id: 'coats-door', kind: 'coatsOnDoor', from: '2022-12-04', at: [3.375, 0.80], turn: 90, y: 0.88, src: 'eye', seen: 'the clips IMG_1288, 1283, 1274, 1273, 1271, 1264, 1263 (4/12/2022): dark and grey coats on the back of the door', guess: 'until when' },
];
export const CHANGES = changesOf(THINGS);
/** the date the place opens on when none is asked for: the afternoon of his widest pictures */
export const OPENS = '2022-05-30T15:07';
/** which bulbs burn, [the lamp's bowl, its small shade, the ceiling fan's light], how the window's blind hangs (how far down, 0–1; its slats' turn, 0 flat) and
    whether the fan turns, where a photograph shows it; else by the hour (room.js) */
export const NIGHTS = [
  { from: '2022-04-09T12', to: '2022-04-09T18', chieu: { bulbs: [0, 0, 0], blinds: [18, 0.62], fan: 0, level: { sun: 0, day: 1.1, air: 0.7, white: '#e6f3f3' } }, seen: 'IMG_9955 (13:36): no sun in the room yet' },
  { to: '2022-04-09T12', toi: { bulbs: [0, 0, 1], blinds: [14, 0.62], fan: 0, level: { all: 0.75, white: '#ffeade' } }, seen: 'the clip IMG_9896 (31/3, 21:05): the ceiling light, its glint on the wall by the switch' },
  { to: '2022-04-29', toi: { bulbs: [0, 0, 1], blinds: [14, 0.62], fan: 1, level: { all: 1.2, white: '#fff9e9' } }, seen: 'IMG_9957 (9/4, 20:40), the clips IMG_9949–9951: the fan turning under its own light; the blind two thirds down' },
  { from: '2022-05-08', to: '2022-05-09', toi: { bulbs: [0, 0, 1], blinds: [80, 0.06], fan: 0, level: { all: 0.6, white: '#ffe8b6' } }, seen: 'IMG_0276 (8/5, 21:05): the ceiling light in the window\'s glass, the room bright' },
  { from: '2022-04-29', to: '2022-05-29', toi: { bulbs: [0, 0, 1], blinds: [80, 0.06], fan: 0, level: { all: 0.6 } }, chieu: { bulbs: [0, 0, 0], blinds: [80, 0.06], fan: 0 }, seen: 'IMG_0194 (29/4, 0:50): the blind drawn up, the cords hanging still' },
  { from: '2022-05-29', to: '2022-05-30', chieu: { bulbs: [0, 0, 0], blinds: [80, 0.08], fan: 0, level: { sun: 0 } }, seen: 'IMG_0438, the clip IMG_0439 (18:05–18:13): the blind drawn up, no sun on the floor any more' },
  { from: '2022-12-04', to: '2022-12-05', toi: { bulbs: [0, 0, 1], blinds: [62, 0.62], fan: 0, level: { all: 0.73, white: '#ffeadb' } }, seen: 'the clips IMG_1263–1288 (4/12, evening): an even, pale light over the wall and the door, no lamp near; that it is the ceiling light is a guess' },
  { from: '2022-05-30', to: '2022-05-31', chieu: { bulbs: [0, 0, 0], blinds: [18, 0.62], fan: 0, level: { sun: 0.45, white: '#eef4e8' } }, seen: 'IMG_0442, 0443 (15:07): the blind two thirds down, the sun under it on the bed' },
  { from: '2022-05-29', toi: { bulbs: [1, 1, 0], blinds: [62, 0.62], fan: 0, level: { all: 0.65 } }, seen: 'no picture of an evening with the floor lamp here: that it burned is a guess, how bright is taken from his other evenings in this room' },
];
