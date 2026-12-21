/* What stood in his room, a row each: what it is, where, and which photograph says so. Data only (the checks read it in
   Node); room.js knows how each `kind` is drawn. Metres; x from the west wall, z in the flat's own frame (the window wall
   is z 9.80), y from HIS floor.

   at     [x, z] the middle of its foot · y: what it stands on (left out: the floor) · turn: the way its front looks,
          degrees clockwise from south (0 south, 90 west, 180 north, 270 east) · size [w, h, d] where a size is known
   years  [from, to] of the years it is shown in (left out: all) — three states of the room:
            2019–2020  before he went home (12/2019, 3–8/2020)
            2021       spring and summer (25/4 … 12/7/2021)
            2022       the last winter (15/12/2021 … 27/3/2022)
   src    how the place was found: 'solve' (a point of the one solve over twelve pictures), 'ray' (a picture's pixel laid on
          the surface the thing stands on, from a solved camera: ±3 cm on the desk, ±5 cm on the floor), 'own' (his own measure),
          'eye' (set beside things that were measured)
   seen   the photographs · guess  what of the row no photograph shows (such a row says so; nothing is left unmarked)  */
import { ROOM as R, D } from './plan.js';

export const DESK = { x0: 2.14, x1: 2.90, z0: 8.595, z1: 9.655, h: 0.85 };       // his own measure, 26/3/2022: 1.06 × 0.76 m (IMG_9802, IMG_9803); its place and height: solve
export const TABLE = { x0: 0, x1: 0.80, z0: 6.69, z1: 7.88, h: 0.29 };          // his own measure: 1.19 × 0.80 m (IMG_9804, IMG_9805); place and height: solve
export const BED = { x0: 0.01, x1: 1.38, z0: 7.90, z1: D - 0.01, h: 0.17 };     // a full-size mattress (1.37 × 1.90 m) on the floor in the south-west corner: its east edge from IMG_6682 (1.38), its north one from IMG_6681 and IMG_7354
export const PIANO = { x0: 2.50, x1: 2.795, z0: 7.235, z1: 8.561, y0: 0.645, key: 0.774 };   // 1.326 × 0.295 × 0.154 m, the maker's size; height of its keys: solve; its high end stood against the desk's north edge — at 8.68 on 23/5/2021 (IMG_6961), at 8.46 on 23/12/2021 (IMG_8698): drawn between the two
export const LAMP = { x: 2.822, z: 8.578, h: 1.80 };                          // behind the piano's high end, beside the desk, in every picture from 5/2021 to the last night
const T = TABLE.h, K = DESK.h, B = BED.h, U = 0.60;                          // (U: the top of the plastic drawers)
const EARLY = [2019, 2020], Y21 = [2021, 2021], Y22 = [2022, 2022], LATE = [2021, 2022];

export const THINGS = [
  /* ── furniture ── */
  { id: 'desk', kind: 'trestleDesk', at: [2.52, 9.125], size: [0.76, 0.85, 1.06], src: 'own', seen: 'IMG_6682, 6960, 8697, 8698; measured IMG_9802, 9803', solid: true },
  { id: 'low-table', kind: 'lacquerTable', at: [0.40, 7.285], size: [0.80, 0.29, 1.19], look: 'clean', years: EARLY, src: 'own', seen: 'IMG_3462 (25/12/2019)', solid: true },
  { id: 'low-table-painted', kind: 'lacquerTable', at: [0.40, 7.285], size: [0.80, 0.29, 1.19], look: 'painted', years: LATE, src: 'own', seen: 'IMG_6681, 6683, 6958, 9528, 9804: by 2021 its top has blots of green and pink paint', solid: true },
  { id: 'mattress-grey', kind: 'mattress', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], colour: '#8e8f93', years: EARLY, src: 'solve', seen: 'IMG_3462: the grey sheet', guess: 'that the mattress lay the same way in 2019–2020', solid: true },
  { id: 'mattress-green', kind: 'mattress', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], colour: '#5c7526', years: Y21, src: 'solve', seen: 'IMG_6681, 6682, 6958 (the grey sheet again on 12/7: IMG_7353)', solid: true },
  { id: 'mattress-teal', kind: 'mattress', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], colour: '#22566a', years: Y22, src: 'solve', seen: 'IMG_8697, 8698, 9804, 9805', solid: true },
  { id: 'drawers', kind: 'plasticDrawers', at: [0.205, 6.54], size: [0.30, 0.60, 0.37], turn: 270, src: 'own', seen: 'IMG_3462, 6683, 7353; its width measured, 0.30 m (IMG_9806)', solid: true },
  { id: 'chair-desk', kind: 'slatChair', at: [1.73, 9.08], turn: 270, years: [2019, 2021], src: 'solve', seen: 'IMG_6682, 6960', solid: true },
  { id: 'chair-desk-22', kind: 'slatChair', at: [1.83, 9.10], turn: 270, years: Y22, src: 'ray', seen: 'IMG_8697, 8698, 9770: nearer the desk', solid: true },
  { id: 'chair-piano', kind: 'slatChair', at: [2.345, 8.02], turn: 268, years: LATE, src: 'solve', seen: 'IMG_6960, 7355, 8698, 9770', solid: true },
  { id: 'lamp', kind: 'floorLamp', at: [LAMP.x, LAMP.z], size: [0.29, 1.80, 0.29], src: 'solve', seen: 'IMG_6960, 8697, 8698, 9884, 9885 (on 25/4/2021 it stood a metre nearer the door)' },
  { id: 'piano', kind: 'piano', at: [2.6475, 7.898], size: [0.295, 0.154, 1.326], years: LATE, src: 'solve', seen: 'IMG_6960–6962, 6991, 7355, 8697', solid: true },

  /* ── on the desk ── */
  { id: 'monitor', kind: 'monitor', at: [2.70, 9.52], y: K, turn: 124, src: 'ray', seen: 'IMG_6960, 7038, 8655, 8698, 9770', guess: 'that it stood there in 2019–2020' },
  { id: 'laptop-grey', kind: 'laptop', at: [2.555, 9.03], y: K, turn: 116, colour: '#77736f', screen: 'mail', src: 'ray', seen: 'IMG_7036, 7038, 8698' },
  { id: 'laptop-black', kind: 'laptop', at: [2.25, 9.56], y: K, turn: 170, colour: '#1b1b1e', screen: 'page', src: 'ray', seen: 'IMG_7038, 8655, 8698 (its corner over the desk’s edge)' },
  { id: 'speaker-n', kind: 'speaker', at: [2.68, 8.735], y: K, src: 'ray', years: [2019, 2021], seen: 'IMG_6960, 7038' },
  { id: 'speaker-s', kind: 'speaker', at: [2.72, 9.18], y: K, src: 'ray', years: [2019, 2021], led: true, seen: 'IMG_6960, 7036' },
  { id: 'mouse-mat', kind: 'mouseMat', at: [2.37, 9.265], y: K, turn: 118, src: 'ray', years: LATE, seen: 'IMG_6960, 7036, 8698, 9802' },
  { id: 'mug', kind: 'mug', at: [2.42, 8.65], y: K, src: 'ray', years: LATE, seen: 'IMG_6960, 8698, 9802, 9803' },
  { id: 'phone-stand', kind: 'phoneStand', at: [2.55, 9.37], y: K, turn: 118, src: 'ray', years: LATE, seen: 'IMG_6960, 7036, 7038' },
  { id: 'power-strip', kind: 'powerStrip', at: [2.835, 8.74], y: K, turn: 4, src: 'ray', seen: 'IMG_6960, 6961, 8698' },
  { id: 'wallet', kind: 'slab', at: [2.25, 8.70], y: K, turn: 20, size: [0.12, 0.022, 0.095], colour: '#2a2320', years: Y21, src: 'ray', seen: 'IMG_6960' },
  { id: 'blue-case', kind: 'slab', at: [2.26, 8.975], y: K, turn: 30, size: [0.13, 0.016, 0.09], colour: '#2147b8', years: Y21, src: 'ray', seen: 'IMG_6960' },
  { id: 'water-desk', kind: 'waterBottle', at: [2.655, 8.86], y: K, years: Y22, src: 'ray', seen: 'IMG_8697, 8698, 9803' },
  { id: 'candle', kind: 'candleJar', at: [2.51, 8.72], y: K, years: Y22, src: 'eye', seen: 'IMG_9802, 9803' },
  { id: 'notes-green', kind: 'slab', at: [2.225, 8.72], y: K, turn: 24, size: [0.10, 0.006, 0.075], colour: '#c9d58a', years: Y22, src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'cables-desk', kind: 'cables', at: [2.74, 9.0], y: K, src: 'eye', seen: 'IMG_6960, 7036, 8655' },

  /* ── the piano's rest ── */
  { id: 'booklet', kind: 'booklet', at: [2.70, 7.90], y: 0.805, turn: 90, years: Y21, src: 'ray', seen: 'IMG_6960–6962 (23/5/2021)' },

  /* ── on the chairs ── */
  { id: 'jacket-orange', kind: 'jacket', on: 'chair-desk', at: [1.73, 9.08], turn: 270, colour: '#c8512a', years: Y21, src: 'ray', seen: 'IMG_6960 (on the desk’s chair), 7355 (on the piano’s)' },
  { id: 'jacket-maroon', kind: 'jacket', on: 'chair-desk-22', at: [1.83, 9.10], turn: 270, colour: '#84323f', years: Y22, src: 'ray', seen: 'IMG_8698, 9770' },
  { id: 'jacket-blue', kind: 'jacket', on: 'chair-piano', at: [2.345, 8.02], turn: 268, colour: '#274f8c', years: Y22, src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'jacket-navy', kind: 'jacket', on: 'chair-desk', at: [1.73, 9.08], turn: 270, colour: '#1d2f55', years: EARLY, src: 'eye', seen: 'IMG_4018–4022 (9/8/2020: dark blue, over a chair)', guess: 'that it hung on the desk’s chair' },

  /* ── on the bed ── */
  { id: 'blanket', kind: 'blanket', at: [0.42, 8.72], y: B, turn: 14, size: [0.74, 0.19, 1.0], colour: '#b8a98f', years: LATE, src: 'ray', seen: 'IMG_6684, 6958, 8697, 8698, 9804' },
  { id: 'pillow-white', kind: 'pillow', at: [0.62, 9.50], y: B, size: [0.68, 0.13, 0.42], colour: '#e9e7e2', years: [2019, 2021], src: 'eye', seen: 'IMG_6684', guess: 'the white pillow in 2019–2020' },
  { id: 'pillow-teal', kind: 'pillow', at: [0.80, 9.52], y: B, size: [0.70, 0.14, 0.44], colour: '#204f61', years: Y22, src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'tablet', kind: 'slab', at: [1.20, 9.16], y: B + 0.024, turn: 8, size: [0.18, 0.009, 0.24], colour: '#26262b', years: Y22, src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'cable-white', kind: 'cableHeap', at: [1.24, 9.50], y: B + 0.012, colour: '#ecebe6', years: Y22, src: 'ray', seen: 'IMG_8697, 8698' },

  /* ── the low table, 2019: bare ── */
  { id: 'gift', kind: 'gift', at: [0.24, 6.53], y: U, turn: 262, size: [0.27, 0.05, 0.11], src: 'ray', seen: 'IMG_3462, 6681, 6958, 7353: a flat box in Christmas paper with a green ribbon, on the drawers all those years', years: [2019, 2021] },
  { id: 'jar-red', kind: 'glassJar', at: [0.12, 6.62], y: U, lid: '#c2262b', size: [0.085, 0.13, 0.085], years: Y21, src: 'ray', seen: 'IMG_6683, 6958, 7353' },
  { id: 'jar-tall', kind: 'glassJar', at: [0.13, 6.47], y: U, lid: '#d9dad6', size: [0.075, 0.17, 0.075], years: Y21, src: 'ray', seen: 'IMG_6683, 7353' },
  /* ── the low table, summer 2021 (IMG_7353, 7354 of 12/7; IMG_6958 of 23/5) ── */
  { id: 'tub-1', kind: 'foodTub', at: [0.12, 7.76], y: T, turn: 80, years: Y21, src: 'ray', seen: 'IMG_7353, 7354, 6958' },
  { id: 'tub-2', kind: 'foodTub', at: [0.13, 7.53], y: T, turn: 96, years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'tub-3', kind: 'foodTub', at: [0.30, 7.44], y: T, turn: 70, years: Y21, src: 'ray', seen: 'IMG_7353' },
  { id: 'jar-yellow', kind: 'lidJar', at: [0.07, 7.64], y: T, size: [0.075, 0.15, 0.075], colour: '#c9a24c', lid: '#f0c019', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'cup-noodle', kind: 'noodleCup', at: [0.09, 7.32], y: T, years: Y21, src: 'ray', seen: 'IMG_7353, 6958' },
  { id: 'cup-noodle-2', kind: 'noodleCup', at: [0.21, 7.23], y: T, years: Y21, src: 'ray', seen: 'IMG_6958' },
  { id: 'tin-red', kind: 'lidJar', at: [0.09, 7.16], y: T, size: [0.11, 0.17, 0.11], colour: '#b52a22', lid: '#d8432f', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'box-black', kind: 'cardBox', at: [0.30, 7.19], y: T, turn: 78, size: [0.15, 0.16, 0.10], colour: '#1d1512', band: '#8c1c1a', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'pouch-gold', kind: 'pouch', at: [0.10, 7.03], y: T, turn: 84, size: [0.19, 0.27, 0.08], colour: '#b58a3c', band: '#1f3a35', years: Y21, src: 'ray', seen: 'IMG_6958' },
  { id: 'pouch-red', kind: 'pouch', at: [0.12, 6.85], y: T, turn: 96, size: [0.18, 0.31, 0.09], colour: '#7c1a18', band: '#1b1716', years: Y21, src: 'ray', seen: 'IMG_6958, 6681' },
  { id: 'box-cream', kind: 'cardBox', at: [0.47, 7.20], y: T, turn: 66, size: [0.14, 0.19, 0.06], colour: '#e9dfc2', band: '#6b3a20', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'pouch-brown', kind: 'pouch', at: [0.45, 7.06], y: T, turn: 70, size: [0.08, 0.17, 0.04], colour: '#5a2a1c', band: '#e8dcc4', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'packs-yellow', kind: 'pouch', at: [0.44, 6.89], y: T, turn: 50, size: [0.15, 0.09, 0.09], colour: '#e9b91d', band: '#8a4a16', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'packs-green', kind: 'pouch', at: [0.27, 6.99], y: T, turn: 40, size: [0.24, 0.07, 0.17], colour: '#1c5a3a', band: '#cfd8b8', years: Y21, src: 'ray', seen: 'IMG_6958' },
  { id: 'laptop-shut', kind: 'slab', at: [0.655, 6.86], y: T, turn: 76, size: [0.32, 0.018, 0.22], colour: '#a9a8a6', metal: 0.7, years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'papers-1', kind: 'papers', at: [0.34, 7.62], y: T, turn: 74, size: [0.21, 0.012, 0.28], n: 5, years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'papers-2', kind: 'papers', at: [0.60, 7.27], y: T, turn: 24, size: [0.21, 0.004, 0.28], n: 2, years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'wallet-table', kind: 'slab', at: [0.70, 7.53], y: T, turn: 80, size: [0.12, 0.02, 0.09], colour: '#15171b', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'packet-red', kind: 'slab', at: [0.53, 7.67], y: T, turn: 62, size: [0.09, 0.004, 0.06], colour: '#a51d20', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'handheld', kind: 'handheld', at: [0.64, 7.77], y: T, turn: 84, ends: ['#1f9fd0', '#d8352c'], years: Y21, src: 'eye', seen: 'IMG_6958' },
  { id: 'cable-table', kind: 'cableHeap', at: [0.30, 7.82], y: T, colour: '#ecebe6', size: [0.16, 0.02, 0.10], years: Y21, src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'boxes-under', kind: 'cardBox', at: [0.52, 7.62], turn: 74, size: [0.34, 0.13, 0.24], colour: '#a98356', years: Y21, src: 'ray', seen: 'IMG_7353, 7354: cartons under the table' },
  /* ── the low table as a second desk, March 2022 (IMG_9528, 9804, 9805) ── */
  { id: 'laptop-table', kind: 'laptop', at: [0.45, 7.28], y: T, turn: 270, colour: '#17171a', screen: 'page', years: Y22, src: 'ray', seen: 'IMG_9528, 9804' },
  { id: 'speaker-t1', kind: 'speaker', at: [0.27, 7.55], y: T, years: Y22, src: 'eye', seen: 'IMG_9528, 9804' },
  { id: 'speaker-t2', kind: 'speaker', at: [0.27, 7.03], y: T, led: true, years: Y22, src: 'eye', seen: 'IMG_9528, 9804' },
  { id: 'books', kind: 'books', at: [0.47, 6.83], y: T, turn: 84, size: [0.19, 0.115, 0.25], years: Y22, src: 'eye', seen: 'IMG_9528, 9804' },
  { id: 'boxes-green', kind: 'cardBox', at: [0.13, 7.68], y: T, turn: 80, size: [0.18, 0.12, 0.13], colour: '#5f9a3a', band: '#e8efdc', years: Y22, src: 'eye', seen: 'IMG_9528, 9804, 9805' },
  { id: 'boxes-yellow', kind: 'cardBox', at: [0.10, 6.98], y: T, turn: 92, size: [0.26, 0.10, 0.14], colour: '#e0b21c', band: '#c8641c', years: Y22, src: 'eye', seen: 'IMG_9804, 9806' },
  { id: 'tub-22', kind: 'foodTub', at: [0.10, 7.80], y: T, turn: 90, years: Y22, src: 'eye', seen: 'IMG_9804, 9805' },
  { id: 'power-bank', kind: 'slab', at: [0.67, 7.66], y: T, turn: 100, size: [0.075, 0.022, 0.15], colour: '#efece2', years: Y22, src: 'eye', seen: 'IMG_9804, 9805' },
  { id: 'phone-white', kind: 'slab', at: [0.50, 7.78], y: T, turn: 84, size: [0.07, 0.008, 0.145], colour: '#e7e5e1', years: Y22, src: 'eye', seen: 'IMG_9804, 9805' },
  { id: 'handheld-22', kind: 'handheld', at: [0.28, 7.80], y: T, turn: 80, ends: ['#2b49b0', '#d9dc2a'], years: Y22, src: 'eye', seen: 'IMG_9528, 9804, 9805' },
  { id: 'water-1', kind: 'waterBottle', at: [0.64, 7.80], y: T, years: Y22, src: 'eye', seen: 'IMG_9528' },
  { id: 'tissue-roll', kind: 'paperRoll', at: [0.70, 6.86], y: T, years: Y22, src: 'eye', seen: 'IMG_9528' },
  { id: 'lamp-black', kind: 'gooseLamp', at: [0.56, 6.99], y: T, turn: 262, years: Y22, src: 'ray', seen: 'IMG_9804 (26/3/2022); on the same table on 25/4/2021 (IMG_6681, 6683) but not in that summer (IMG_7353)' },
  { id: 'sheet-floor', kind: 'floorSheet', at: [1.32, 7.32], size: [0.98, 0.012, 1.10], colour: '#23586c', years: Y22, src: 'eye', seen: 'IMG_9528, 9804: a blue-green sheet spread on the floor before the table' },

  { id: 'charger', kind: 'charger', at: [0.006, R.outlets.west[0][0]], y: R.outlets.west[0][1] - 0.01, turn: 270, years: LATE, src: 'ray', seen: 'IMG_6958, 9804, 9805: a black charger in the outlet over the bed' },

  /* ── on the floor ── */
  { id: 'jug', kind: 'waterJug', at: [0.90, 6.58], years: Y21, src: 'ray', seen: 'IMG_7353, 7354, 6958' },
  { id: 'bottle-orange', kind: 'lidJar', at: [0.91, 6.86], size: [0.065, 0.19, 0.065], colour: '#d9772a', lid: '#f0ede4', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'bottle-pink', kind: 'lidJar', at: [0.97, 6.78], size: [0.06, 0.19, 0.06], colour: '#a8364a', lid: '#f0ede4', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'clothes-floor', kind: 'heap', at: [1.09, 6.66], turn: 20, size: [0.36, 0.11, 0.26], colour: '#232a40', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'clothes-floor-2', kind: 'heap', at: [1.02, 6.80], turn: 60, size: [0.22, 0.08, 0.17], colour: '#8d8f99', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'bag-green', kind: 'shopBag', at: [1.36, 6.60], turn: 10, size: [0.38, 0.33, 0.24], colour: '#58c08f', years: Y21, src: 'ray', seen: 'IMG_7353, 7548' },
  { id: 'sock', kind: 'heap', at: [1.03, 7.62], turn: 50, size: [0.30, 0.035, 0.09], colour: '#33363b', years: Y21, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'bag-white', kind: 'shopBag', at: [2.46, 8.72], turn: 30, size: [0.30, 0.24, 0.24], colour: '#e6e5e0', years: LATE, src: 'ray', seen: 'IMG_6960, 9770, 9802' },
  { id: 'cartons-desk', kind: 'cartons', at: [2.55, 9.70], size: [0.40, 0.30, 0.17], colour: '#8f6a43', years: LATE, src: 'ray', seen: 'IMG_6960, 8698, 9802: two cartons under the desk against the window wall' },
  { id: 'cables-floor', kind: 'cableHeap', at: [2.62, 8.95], colour: '#1a1a1c', size: [0.3, 0.03, 0.3], src: 'ray', seen: 'IMG_6961, 7355, 8698, 9802' },
  { id: 'step-white', kind: 'whiteStep', at: [1.58, 9.62], size: [0.38, 0.27, 0.24], years: Y22, src: 'ray', seen: 'IMG_8697 (a low white shelf between the desk and the bed, papers and things on it), 9803' },
  { id: 'bag-grey', kind: 'shopBag', at: [1.42, 6.62], turn: 340, size: [0.42, 0.36, 0.28], colour: '#77767a', years: Y22, src: 'ray', seen: 'IMG_9770' },
  { id: 'carton-table', kind: 'cardBox', at: [1.02, 6.62], turn: 84, size: [0.44, 0.30, 0.40], colour: '#b98f5e', years: Y22, src: 'eye', seen: 'IMG_9528, 9804: a big carton at the table’s north-east corner' },

  /* ── the closet, its west part open (IMG_7353, 7354) ── */
  { id: 'closet', kind: 'closetInside', at: [(R.closet.x0 + R.closet.x1) / 2, 6.0], src: 'ray', seen: 'IMG_7353, 7354 (12/7/2021)', guess: 'what hung there in the other years; its east part, never seen' },
];
/* ── the living room's west side, which the flat shared: only what its pictures show standing there for months (IMG_7644,
   7645, 7800 of 8/2021; IMG_9532–9534 of 13/3/2022). Not his things: drawn plainly, no toys, no papers' words. Places by eye from one
   fitted picture (IMG_9532): ±0.2 m. y from the ground floor ── */
export const LIVING = [
  { id: 'hutch', kind: 'hutch', at: [0.27, 3.98], turn: 270, size: [1.45, 1.80, 0.50], years: LATE, src: 'eye', seen: 'IMG_7645, 7800, 9532, 9534: a brown desk with shelves over it against the west wall', solid: true },
  { id: 'lamp-living', kind: 'floorLamp', at: [0.22, 2.98], turn: 180, size: [0.29, 1.80, 0.29], off: true, years: LATE, src: 'eye', seen: 'IMG_7800, 9532: a second floor lamp of the same kind' },
  { id: 'calendar', kind: 'calendar', at: [0.004, 1.62], y: 1.62, turn: 270, size: [0.34, 0.55, 0.004], years: LATE, src: 'eye', seen: 'IMG_7644, 7800, 9532' },
  { id: 'notes-wall', kind: 'wallNotes', at: [0.004, 1.55], y: 1.35, turn: 270, size: [1.5, 0.6, 0.002], years: LATE, src: 'eye', seen: 'IMG_7644, 7800, 9532: loose sheets taped to the wall round the calendar' },
  { id: 'drawers-black', kind: 'blackDrawers', at: [0.24, 5.08], turn: 270, size: [0.62, 0.58, 0.42], years: LATE, src: 'eye', seen: 'IMG_7645, 9532', solid: true },
  { id: 'mat-tiles', kind: 'stripedMat', at: [1.72, 5.92], turn: 4, size: [0.62, 0.012, 0.95], years: LATE, src: 'eye', seen: 'IMG_0332, 9532' },
];
/** is a row shown in a year */
export const shown = (t, y) => !t.years || (y >= t.years[0] && y <= t.years[1]);
