/* What stood in his room, a row each: what it is, where, and which photograph says so. Data only (the checks read it in
   Node); room.js knows how each `kind` is drawn. Metres; x from the west wall, z in the flat's own frame (the window wall
   is z 9.80), y from HIS floor.

   at     [x, z] the middle of its foot · y: what it stands on (left out: the floor) · turn: the way its front looks,
          degrees clockwise from south (0 south, 90 west, 180 north, 270 east) · size [w, h, d] where a size is known
   from, to   the dates it stood there: from the first (left out: since he moved in) until the second, not counting it (left
          out: to the end). A day, or a day and an hour, as the photographs' own times have it: on 23/5/2021 the piano lay on
          the table at 17:21 and stood on its legs at 19:44; on 23/12/2021 a jacket changed chairs between 15:32 and 15:36
   hang   (a mattress) how far its sheet stands out from it where it hangs to the floor
   src    how the place was found: 'solve' (a point of the one solve over twelve pictures), 'ray' (a picture's pixel laid on
          the surface the thing stands on, from a solved camera: ±3 cm on the desk, ±5 cm on the floor), 'own' (his own measure),
          'eye' (set beside things that were measured)
   seen   the photographs · guess  what of the row no photograph shows (such a row says so; nothing is left unmarked)  */
import { ROOM as R, D } from './plan.js';
import { there, changesOf } from '../../engine/dates.js';

export const DESK = { x0: 2.14, x1: 2.90, z0: 8.595, z1: 9.655, h: 0.85 };       // his own measure, 26/3/2022: 1.06 × 0.76 m (IMG_9802, IMG_9803); its place and height: solve
export const TABLE = { x0: 0, x1: 0.80, z0: 6.69, z1: 7.88, h: 0.29 };          // his own measure: 1.19 × 0.80 m (IMG_9804, IMG_9805); place and height: solve
export const BED = { x0: 0.01, x1: 1.38, z0: 7.90, z1: D - 0.01, h: 0.17 };     // a full-size mattress (1.37 × 1.90 m) on the floor in the south-west corner: its east edge from IMG_6682 (1.38), its north one from IMG_6681 and IMG_7354
export const PIANO = { x0: 2.50, x1: 2.795, z0: 7.235, z1: 8.561, y0: 0.645, key: 0.774 };   // 1.326 × 0.295 × 0.154 m, the maker's size; height of its keys: solve; its high end stood against the desk's north edge — at 8.68 on 23/5/2021 (IMG_6961), at 8.46 on 23/12/2021 (IMG_8698): drawn between the two
export const LAMP = { x: 2.822, z: 8.578, h: 1.80 };                          // behind the piano's high end, beside the desk, in every picture from 5/2021 to the last night
const T = TABLE.h, K = DESK.h, B = BED.h, U = 0.60;                          // (U: the top of the plastic drawers)

export const THINGS = [
  /* ── furniture ── */
  { id: 'desk', kind: 'trestleDesk', to: '2022-03-31', at: [2.52, 9.125], size: [0.76, 0.85, 1.06], src: 'own', seen: 'IMG_6682, 6960, 8697, 8698; measured IMG_9802, 9803', solid: true },
  { id: 'low-table', kind: 'lacquerTable', to: '2021-04-25', at: [0.40, 7.285], size: [0.80, 0.29, 1.19], look: 'clean', src: 'own', seen: 'IMG_3462 (25/12/2019)', solid: true },
  { id: 'low-table-painted', kind: 'lacquerTable', from: '2021-04-25', to: '2022-03-31', at: [0.40, 7.285], size: [0.80, 0.29, 1.19], look: 'painted', src: 'own', seen: 'IMG_6681, 6683, 6958, 9528, 9804: by 2021 its top has blots of green and pink paint', solid: true },
  { id: 'mattress-grey', kind: 'mattress', to: '2021-04-25', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], hang: 0.046, colour: '#8e8f93', src: 'solve', seen: 'IMG_3462: the grey sheet', guess: 'that the mattress lay the same way in 2019–2020', solid: true },
  { id: 'mattress-grey-july', kind: 'mattress', from: '2021-07-12', to: '2021-08-15', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], hang: 0.046, colour: '#8e8f93', src: 'solve', seen: 'IMG_7353, 7354: the grey sheet on 12/7/2021', solid: true },
  { id: 'mattress-green', kind: 'mattress', from: '2021-04-25', to: '2021-07-12', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], hang: 0.046, colour: '#4e5a22', src: 'solve', seen: 'IMG_6681, 6682, 6958; the clip IMG_6959', solid: true },
  { id: 'mattress-teal', kind: 'mattress', from: '2021-08-15', to: '2022-03-31', at: [0.695, 8.845], size: [1.37, 0.17, 1.89], hang: 0.046, colour: '#1d4a5e', src: 'solve', seen: 'IMG_8697, 8698, 9804, 9805; the clips IMG_7806 (15/8), 7921, 8879', solid: true },
  { id: 'drawers', kind: 'plasticDrawers', to: '2022-03-31', at: [0.205, 6.54], size: [0.30, 0.60, 0.37], turn: 270, src: 'own', seen: 'IMG_3462, 6683, 7353; its width measured, 0.30 m (IMG_9806)', solid: true },
  { id: 'chair-desk', kind: 'slatChair', to: '2021-12-15', at: [1.73, 9.08], turn: 270, src: 'solve', seen: 'IMG_6682, 6960', solid: true },
  { id: 'chair-desk-22', kind: 'slatChair', from: '2021-12-15', to: '2022-03-31', at: [1.83, 9.10], turn: 270, src: 'ray', seen: 'IMG_8697, 8698, 9770: nearer the desk', solid: true },
  { id: 'chair-piano', kind: 'slatChair', from: '2021-05-23', to: '2021-07-12', at: [2.345, 8.02], turn: 268, src: 'solve', seen: 'IMG_6960', solid: true },
  { id: 'chair-piano-july', kind: 'slatChair', from: '2021-07-12', to: '2021-08-15', at: [2.135, 8.09], turn: 268, src: 'ray', seen: 'IMG_7355 (12/7/2021): three of its feet on the floor; it stood a hand nearer the middle of the room than in the other pictures', solid: true },
  { id: 'chair-piano-later', kind: 'slatChair', from: '2021-08-15', to: '2022-03-31', at: [2.345, 8.02], turn: 268, src: 'solve', seen: 'IMG_8698, 9770', guess: 'where it stood between the pictures', solid: true },
  { id: 'lamp-before', kind: 'floorLamp', to: '2021-04-25', at: [LAMP.x, LAMP.z], size: [0.29, 1.80, 0.29], src: 'solve', seen: 'IMG_6960, 8697, 8698, 9884, 9885 (on 25/4/2021 it stood a metre nearer the door)', guess: 'that it stood there in 2019–2020 (no picture of it then)' },
  { id: 'lamp-april', kind: 'floorLamp', from: '2021-04-25', to: '2021-05-23', at: [2.58, 8.50], size: [0.29, 1.80, 0.29], src: 'solve', seen: 'IMG_6682 (25/4/2021): in front of the desk’s north end' },
  { id: 'lamp', kind: 'floorLamp', from: '2021-05-23', at: [LAMP.x, LAMP.z], size: [0.29, 1.80, 0.29], src: 'solve', seen: 'IMG_6960, 8697, 8698, 9884, 9885: left standing on the last night' },
  { id: 'piano-on-table', kind: 'piano', from: '2021-05-23', to: '2021-05-23T18', at: [0.545, 7.30], size: [0.295, 0.154, 1.326], src: 'solve', seen: 'IMG_6958 and the clip IMG_6959 (23/5/2021, 17:21): laid across the low table, its keys to the room', turn: 180, y: T, lying: true },
  { id: 'piano-may', kind: 'piano', from: '2021-05-23T18', to: '2021-12-15', at: [2.6475, 7.925], size: [0.295, 0.154, 1.326], src: 'solve', seen: 'IMG_6960–6962, 6991, 7355, 8697', solid: true },
  { id: 'piano-winter', kind: 'piano', from: '2021-12-15', to: '2022-03-31', at: [2.6475, 7.797], size: [0.295, 0.154, 1.326], src: 'solve', seen: 'IMG_8697, 8698: 0.13 m nearer the door than in May', solid: true },

  /* ── on the desk ── */
  { id: 'monitor-before', kind: 'monitor', to: '2021-04-25', at: [2.70, 9.52], y: K, turn: 124, src: 'ray', seen: 'IMG_6960, 7038, 8655, 8698, 9770', guess: 'that it stood there in 2019–2020', screen: 'off' },
  { id: 'monitor-april', kind: 'monitor', from: '2021-04-25', to: '2021-05-23', at: [0.15, 6.93], y: T, turn: 274, src: 'ray', seen: 'IMG_6681, 6683 (25/4/2021): on the low table, dark', screen: 'off' },
  { id: 'monitor-may', kind: 'monitor', from: '2021-05-23', to: '2021-06-07', at: [2.70, 9.52], y: K, turn: 124, src: 'ray', seen: 'IMG_6960, 7038, 8655, 8698, 9770', screen: 'off' },
  { id: 'monitor-june', kind: 'monitor', from: '2021-06-07', to: '2021-12-15', at: [2.70, 9.52], y: K, turn: 124, src: 'ray', seen: 'IMG_6960, 7038, 8655, 8698, 9770', guess: 'what is on it: IMG_7038 has a football programme; the match is drawn in its place', screen: 'match' },
  { id: 'monitor-winter', kind: 'monitor', from: '2021-12-15', to: '2022-03-13', at: [2.70, 9.52], y: K, turn: 124, src: 'ray', seen: 'IMG_8697 (dark by day), 8655 (a lake at 22:02)', screen: 'off', night: 'lake' },
  { id: 'monitor', kind: 'monitor', from: '2022-03-13', to: '2022-03-31', at: [2.70, 9.52], y: K, turn: 124, src: 'ray', seen: 'IMG_9770 (dark)', screen: 'off' },
  { id: 'laptop-before', kind: 'laptop', to: '2021-04-25', at: [2.555, 8.93], y: K, turn: 116, colour: '#b9b8b4', screen: 'mail', src: 'ray', seen: 'the clips IMG_3817–3821 (23/3/2020): a pale laptop beside the speaker' },
  { id: 'laptop-grey-may', kind: 'laptop', from: '2021-05-23', to: '2021-05-23T18', at: [2.555, 9.03], y: K, turn: 116, colour: '#77736f', screen: 'mail', src: 'ray', seen: 'the clip IMG_6959' },
  { id: 'laptop-grey-shut', kind: 'slab', from: '2021-05-23T18', to: '2021-06-07', at: [2.43, 8.95], y: K, turn: 112, colour: '#1e1f23', src: 'ray', seen: 'IMG_6960: shut, dark', size: [0.36, 0.02, 0.245] },
  { id: 'laptop-grey', kind: 'laptop', from: '2021-06-07', to: '2022-03-31', at: [2.555, 9.03], y: K, turn: 116, colour: '#77736f', screen: 'mail', src: 'ray', seen: 'IMG_7036, 7038, 8698' },
  { id: 'laptop-black-2019', kind: 'laptop', to: '2020-03-23', at: [2.25, 9.56], y: K, turn: 170, colour: '#1b1b1e', screen: 'page', src: 'ray', seen: 'the clip IMG_3814 (22/3/2020)', guess: 'that it stood there in 2019' },
  { id: 'laptop-black-concert', kind: 'laptop', from: '2020-03-23', to: '2021-04-25', at: [2.25, 9.53], y: K, turn: 170, colour: '#1b1b1e', screen: 'concert', src: 'ray', seen: 'the clips IMG_3817, 3819, 3820, 3821 (23/3/2020): a concert playing on it, its light on the keys' },
  { id: 'laptop-black', kind: 'laptop', from: '2021-06-07', to: '2021-12-15', at: [2.25, 9.56], y: K, turn: 170, colour: '#1b1b1e', screen: 'page', src: 'ray', seen: 'IMG_7038, 8655, 8698 (its corner over the desk’s edge)' },
  { id: 'laptop-black-winter', kind: 'laptop', from: '2021-12-15', to: '2022-03-13', at: [2.25, 9.56], y: K, turn: 170, colour: '#1b1b1e', screen: 'off', src: 'ray', seen: 'IMG_8697, 8698 (dark by day), 8655 (lit at 22:02)', night: 'lake' },
  { id: 'speaker-n-before', kind: 'speaker', to: '2021-04-25', at: [2.68, 8.735], y: K, src: 'ray', seen: 'the clips IMG_3814–3821 (3/2020)' },
  { id: 'speaker-n', kind: 'speaker', from: '2021-05-23', to: '2022-01-23', at: [2.68, 8.735], y: K, src: 'ray', seen: 'IMG_6960, 7038, 8655, 8697' },
  { id: 'speaker-s-before', kind: 'speaker', to: '2021-04-25', at: [2.72, 9.18], y: K, src: 'ray', led: true, seen: 'IMG_6960, 7036', guess: 'the second speaker in 2019–2020' },
  { id: 'speaker-s', kind: 'speaker', from: '2021-05-23', to: '2021-12-15', at: [2.72, 9.18], y: K, src: 'ray', led: true, seen: 'IMG_6960, 7036' },
  { id: 'mouse-mat', kind: 'mouseMat', from: '2021-05-23', to: '2022-03-13', at: [2.37, 9.265], y: K, turn: 118, src: 'ray', seen: 'IMG_6960, 7036, 8698, 9802' },
  { id: 'mouse-mat-table', kind: 'mouseMat', from: '2022-03-13', to: '2022-03-26', at: [0.60, 7.045], y: T, turn: 262, src: 'ray', seen: 'IMG_9528 (13/3/2022): beside the laptop on the low table' },
  { id: 'mouse-mat-22', kind: 'mouseMat', from: '2022-03-26', to: '2022-03-31', at: [2.37, 9.265], y: K, turn: 118, src: 'ray', seen: 'IMG_6960, 7036, 8698, 9802' },
  { id: 'mug', kind: 'mug', from: '2021-05-23', to: '2022-03-31', at: [2.42, 8.65], y: K, src: 'ray', seen: 'IMG_6960, 8698, 9802, 9803' },
  { id: 'phone-stand', kind: 'phoneStand', from: '2021-05-23', to: '2022-03-31', at: [2.55, 9.37], y: K, turn: 118, src: 'ray', seen: 'IMG_6960, 7036, 7038' },
  { id: 'power-strip-before', kind: 'powerStrip', to: '2021-04-25', at: [2.835, 8.74], y: K, turn: 4, src: 'ray', seen: 'IMG_6960, 6961, 8698', guess: 'before April 2021' },
  { id: 'power-strip', kind: 'powerStrip', from: '2021-05-23', to: '2022-03-31', at: [2.835, 8.74], y: K, turn: 4, src: 'ray', seen: 'IMG_6960, 6961, 8698' },
  { id: 'wallet', kind: 'slab', from: '2021-05-23T18', to: '2021-06-07', at: [2.25, 8.70], y: K, turn: 20, size: [0.12, 0.022, 0.095], colour: '#2a2320', src: 'ray', seen: 'IMG_6960' },
  { id: 'blue-case', kind: 'slab', from: '2021-05-23T18', to: '2021-06-07', at: [2.26, 8.975], y: K, turn: 30, size: [0.13, 0.016, 0.09], colour: '#2147b8', src: 'ray', seen: 'IMG_6960' },
  { id: 'water-desk', kind: 'waterBottle', from: '2021-12-15', to: '2022-03-13', at: [2.655, 8.86], y: K, src: 'ray', seen: 'IMG_8697, 8698, 9803' },
  { id: 'candle', kind: 'candleJar', from: '2022-03-26', to: '2022-03-31', at: [2.51, 8.72], y: K, src: 'eye', seen: 'IMG_9802, 9803' },
  { id: 'notes-green', kind: 'slab', from: '2021-12-15', to: '2022-03-13', at: [2.225, 8.72], y: K, turn: 24, size: [0.10, 0.006, 0.075], colour: '#c9d58a', src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'cables-before', kind: 'cables', to: '2021-04-25', at: [2.74, 9.0], y: K, src: 'eye', seen: 'the clips IMG_3817–3821' },
  { id: 'cables-desk', kind: 'cables', from: '2021-05-23', to: '2022-03-31', at: [2.74, 9.0], y: K, src: 'eye', seen: 'IMG_6960, 7036, 8655' },

  /* ── the piano's rest ── */
  { id: 'booklet', kind: 'booklet', from: '2021-05-23T18', to: '2021-06-07', at: [2.70, 7.93], y: 0.805, turn: 90, src: 'ray', seen: 'IMG_6960–6962 (23/5/2021)' },

  /* ── on the chairs ── */
  { id: 'jacket-orange', kind: 'jacket', from: '2021-05-23', to: '2021-07-12', on: 'chair-desk', at: [1.73, 9.08], turn: 270, colour: '#b9532c', src: 'ray', seen: 'IMG_6960; the clip IMG_6959' },
  { id: 'jacket-orange-july', kind: 'jacket', from: '2021-07-12', to: '2021-08-15', on: 'chair-piano-july', at: [2.135, 8.09], turn: 268, colour: '#b9532c', src: 'ray', seen: 'IMG_7355 (12/7/2021): on the piano’s chair' },
  { id: 'jacket-orange-august', kind: 'jacket', from: '2021-08-15', to: '2021-12-15', on: 'chair-desk', at: [1.73, 9.08], turn: 270, colour: '#b9532c', src: 'ray', seen: 'the clip IMG_7921 (30/8/2021)' },
  { id: 'jacket-maroon-under', kind: 'jacket', from: '2021-12-15', to: '2021-12-23T15:34', on: 'chair-piano-later', at: [2.345, 8.02], turn: 268, colour: '#481822', src: 'ray', seen: 'IMG_8697 (23/12/2021, 15:32): over the piano’s chair, beside the blue one', part: 'south' },
  { id: 'jacket-maroon', kind: 'jacket', from: '2021-12-23T15:34', to: '2022-03-13', on: 'chair-desk-22', at: [1.83, 9.10], turn: 270, colour: '#481822', src: 'ray', seen: 'IMG_8698 (four minutes later): on the desk’s chair' },
  { id: 'jacket-maroon-march', kind: 'jacket', from: '2022-03-13', to: '2022-03-31', on: 'chair-piano-later', at: [2.345, 8.02], turn: 268, colour: '#481822', src: 'ray', seen: 'IMG_9770 (26/3/2022)' },
  { id: 'jacket-blue', kind: 'jacket', from: '2021-12-15', to: '2022-03-13', on: 'chair-piano-later', at: [2.345, 8.02], turn: 268, colour: '#19366e', src: 'ray', seen: 'IMG_8697, 8698', part: 'north' },
  { id: 'jacket-navy', kind: 'jacket', to: '2021-04-25', on: 'chair-desk', at: [1.73, 9.08], turn: 270, colour: '#1d2f55', src: 'eye', seen: 'IMG_4018–4022 (9/8/2020: dark blue, over a chair)', guess: 'that it hung on the desk’s chair' },

  /* ── on the bed ── */
  { id: 'blanket', kind: 'blanket', from: '2021-05-23', to: '2021-07-12', at: [0.42, 8.72], y: B, turn: 14, size: [0.74, 0.19, 1.0], colour: '#b8a98f', src: 'ray', seen: 'IMG_6684, 6958, 8697, 8698, 9804' },
  { id: 'blanket-winter', kind: 'blanket', from: '2021-08-15', to: '2022-03-31', at: [0.42, 8.72], y: B, turn: 14, size: [0.74, 0.19, 1.0], colour: '#b8a98f', src: 'ray', seen: 'IMG_6684, 6958, 8697, 8698, 9804' },
  { id: 'pillow-white', kind: 'pillow', to: '2021-04-25', at: [0.62, 9.50], y: B, size: [0.68, 0.13, 0.42], colour: '#e9e7e2', src: 'eye', seen: 'IMG_6684', guess: 'the white pillow, seen on 25/4/2021 only' },
  { id: 'pillow-teal', kind: 'pillow', from: '2021-08-15', to: '2022-03-31', at: [0.80, 9.52], y: B, size: [0.70, 0.14, 0.44], colour: '#204f61', src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'tablet-july', kind: 'slab', from: '2021-07-12', to: '2021-08-15', at: [0.42, 8.07], y: B + 0.024, turn: 8, size: [0.18, 0.009, 0.24], colour: '#26262b', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'tablet', kind: 'slab', from: '2021-12-15', to: '2022-03-13', at: [1.20, 9.16], y: B + 0.024, turn: 8, size: [0.18, 0.009, 0.24], colour: '#26262b', src: 'ray', seen: 'IMG_8697, 8698' },
  { id: 'cable-white', kind: 'cableHeap', from: '2021-12-15', to: '2022-03-13', at: [1.24, 9.50], y: B + 0.012, colour: '#ecebe6', src: 'ray', seen: 'IMG_8697, 8698' },

  /* ── the low table, 2019: bare ── */
  { id: 'gift', kind: 'gift', to: '2022-01-23', at: [0.24, 6.53], y: U, turn: 262, size: [0.27, 0.05, 0.11], src: 'ray', seen: 'IMG_3462, 6681, 6958, 7353: a flat box in Christmas paper with a green ribbon, on the drawers all those years' },
  { id: 'jar-red', kind: 'glassJar', from: '2021-04-25', to: '2021-12-15', at: [0.12, 6.62], y: U, lid: '#c2262b', size: [0.085, 0.13, 0.085], src: 'ray', seen: 'IMG_6683, 6958, 7353' },
  { id: 'jar-tall', kind: 'glassJar', from: '2021-04-25', to: '2021-12-15', at: [0.13, 6.47], y: U, lid: '#d9dad6', size: [0.075, 0.17, 0.075], src: 'ray', seen: 'IMG_6683, 7353' },
  /* ── the low table, summer 2021 (IMG_7353, 7354 of 12/7; IMG_6958 of 23/5) ── */
  { id: 'tub-1', kind: 'foodTub', from: '2021-07-12', to: '2021-12-15', at: [0.12, 7.76], y: T, turn: 80, src: 'ray', seen: 'IMG_7353, 7354, 6958' },
  { id: 'tub-2', kind: 'foodTub', from: '2021-07-12', to: '2021-12-15', at: [0.13, 7.53], y: T, turn: 96, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'tub-may-1', kind: 'foodTub', from: '2021-05-23', to: '2021-07-12', at: [0.12, 7.59], y: T, turn: 96, src: 'eye', seen: 'IMG_6958' },
  { id: 'tub-3', kind: 'foodTub', from: '2021-07-12', to: '2021-12-15', at: [0.30, 7.44], y: T, turn: 70, src: 'ray', seen: 'IMG_7353' },
  { id: 'tub-may-2', kind: 'foodTub', from: '2021-05-23', to: '2021-07-12', at: [0.075, 7.47], y: T + 0.06, turn: 92, src: 'eye', seen: 'IMG_6958' },
  { id: 'jar-yellow', kind: 'lidJar', from: '2021-07-12', to: '2021-12-15', at: [0.07, 7.64], y: T, size: [0.075, 0.15, 0.075], colour: '#c9a24c', lid: '#f0c019', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'cup-noodle', kind: 'noodleCup', from: '2021-07-12', to: '2021-12-15', at: [0.09, 7.32], y: T, src: 'ray', seen: 'IMG_7353', lid: '#b8241f' },
  { id: 'cup-may-1', kind: 'noodleCup', from: '2021-05-23', to: '2021-07-12', at: [0.215, 7.475], y: T, src: 'eye', seen: 'IMG_6958', lid: '#1b1514' },
  { id: 'cup-noodle-2', kind: 'noodleCup', from: '2021-05-23', to: '2021-07-12', at: [0.15, 7.375], y: T, src: 'eye', seen: 'IMG_6958', lid: '#b8241f' },
  { id: 'tin-red', kind: 'lidJar', from: '2021-07-12', to: '2021-12-15', at: [0.09, 7.16], y: T, size: [0.11, 0.17, 0.11], colour: '#b52a22', lid: '#d8432f', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'box-black', kind: 'cardBox', from: '2021-07-12', to: '2021-12-15', at: [0.30, 7.19], y: T, turn: 78, size: [0.15, 0.16, 0.10], colour: '#1d1512', band: '#8c1c1a', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'pouch-gold', kind: 'pouch', from: '2021-05-23', to: '2021-07-12', at: [0.11, 7.25], y: T, turn: 84, size: [0.19, 0.27, 0.08], colour: '#d9cfae', band: '#8d8468', src: 'eye', seen: 'IMG_6958', top: '#c79a3e', low: '#1f5a63' },
  { id: 'pouch-red', kind: 'pouch', from: '2021-05-23', to: '2021-07-12', at: [0.13, 7.09], y: T, turn: 96, size: [0.18, 0.31, 0.09], colour: '#8a1c1a', band: '#241816', src: 'eye', seen: 'IMG_6958, 6681', top: '#2a2422' },
  { id: 'box-cream', kind: 'cardBox', from: '2021-07-12', to: '2021-12-15', at: [0.47, 7.20], y: T, turn: 66, size: [0.14, 0.19, 0.06], colour: '#e9dfc2', band: '#6b3a20', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'pouch-brown', kind: 'pouch', from: '2021-07-12', to: '2021-12-15', at: [0.45, 7.06], y: T, turn: 70, size: [0.08, 0.17, 0.04], colour: '#5a2a1c', band: '#e8dcc4', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'packs-yellow', kind: 'pouch', from: '2021-07-12', to: '2021-12-15', at: [0.44, 6.89], y: T, turn: 50, size: [0.15, 0.09, 0.09], colour: '#e9b91d', band: '#8a4a16', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'packs-green', kind: 'sachets', from: '2021-05-23', to: '2021-07-12', at: [0.285, 7.23], y: T, turn: 40, size: [0.26, 0.05, 0.20], colour: '#1f5a35', band: '#cfd8b8', src: 'eye', seen: 'IMG_6958', n: 9 },
  { id: 'laptop-shut', kind: 'slab', from: '2021-07-12', to: '2021-12-15', at: [0.655, 6.86], y: T, turn: 76, size: [0.32, 0.018, 0.22], colour: '#a9a8a6', metal: 0.7, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'papers-1', kind: 'papers', from: '2021-07-12', to: '2021-12-15', at: [0.34, 7.62], y: T, turn: 74, size: [0.21, 0.012, 0.28], n: 5, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'papers-2', kind: 'papers', from: '2021-07-12', to: '2021-12-15', at: [0.60, 7.27], y: T, turn: 24, size: [0.21, 0.004, 0.28], n: 2, src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'wallet-table', kind: 'slab', from: '2021-07-12', to: '2021-12-15', at: [0.70, 7.53], y: T, turn: 80, size: [0.12, 0.02, 0.09], colour: '#15171b', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'packet-red', kind: 'slab', from: '2021-07-12', to: '2021-12-15', at: [0.53, 7.67], y: T, turn: 62, size: [0.09, 0.004, 0.06], colour: '#a51d20', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'handheld', kind: 'handheld', from: '2021-05-23', to: '2021-07-12', at: [0.335, 7.75], y: T, turn: 270, ends: ['#1f9fd0', '#d8352c'], src: 'eye', seen: 'IMG_6958' },
  { id: 'cable-table', kind: 'cableHeap', from: '2021-07-12', to: '2021-12-15', at: [0.32, 7.75], y: T, colour: '#ecebe6', size: [0.24, 0.02, 0.22], src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'boxes-under', kind: 'cardBox', from: '2021-07-12', to: '2021-12-15', at: [0.52, 7.62], turn: 74, size: [0.34, 0.13, 0.24], colour: '#a98356', src: 'ray', seen: 'IMG_7353, 7354: cartons under the table' },
  /* ── the low table as a second desk, March 2022 (IMG_9528, 9804, 9805) ── */
  { id: 'laptop-table-shut', kind: 'slab', from: '2021-12-15', to: '2022-03-13', at: [0.45, 7.28], y: T, turn: 270, colour: '#17171a', src: 'ray', seen: 'the clip IMG_8879 (23/1/2022): shut on the table', size: [0.36, 0.02, 0.245] },
  { id: 'laptop-table', kind: 'laptop', from: '2022-03-13', to: '2022-03-31', at: [0.45, 7.28], y: T, turn: 270, colour: '#17171a', screen: 'page', src: 'ray', seen: 'IMG_9528, 9804' },
  { id: 'speaker-t1', kind: 'speaker', from: '2022-01-23', to: '2022-03-31', at: [0.27, 7.60], y: T, src: 'eye', seen: 'IMG_9528, 9804; the clip IMG_8879' },
  { id: 'speaker-t2', kind: 'speaker', from: '2022-01-23', to: '2022-03-31', at: [0.27, 7.10], y: T, led: true, src: 'eye', seen: 'IMG_9528, 9804; the clip IMG_8879' },
  { id: 'books', kind: 'books', from: '2021-12-15', to: '2022-03-31', at: [0.47, 6.83], y: T, turn: 84, size: [0.19, 0.115, 0.25], src: 'eye', seen: 'IMG_9528, 9804; the clip IMG_8879', guess: 'before 23/1/2022' },
  { id: 'boxes-green', kind: 'cardBox', from: '2021-12-15', to: '2022-03-31', at: [0.13, 7.68], y: T, turn: 80, size: [0.18, 0.12, 0.13], colour: '#5f9a3a', band: '#e8efdc', src: 'eye', seen: 'IMG_9528, 9804, 9805; the clip IMG_8879', guess: 'before 23/1/2022' },
  { id: 'boxes-yellow', kind: 'cardBox', from: '2021-12-15', to: '2022-03-31', at: [0.10, 6.98], y: T, turn: 92, size: [0.26, 0.10, 0.14], colour: '#e0b21c', band: '#c8641c', src: 'eye', seen: 'IMG_9804, 9806', guess: 'before 23/1/2022' },
  { id: 'tub-22', kind: 'foodTub', from: '2021-12-15', to: '2022-03-31', at: [0.10, 7.80], y: T, turn: 90, src: 'eye', seen: 'IMG_9804, 9805', guess: 'before March 2022' },
  { id: 'power-bank', kind: 'slab', from: '2022-03-26', to: '2022-03-31', at: [0.67, 7.66], y: T, turn: 100, size: [0.075, 0.022, 0.15], colour: '#efece2', src: 'eye', seen: 'IMG_9804, 9805' },
  { id: 'phone-white', kind: 'slab', from: '2022-03-26', to: '2022-03-31', at: [0.50, 7.78], y: T, turn: 84, size: [0.07, 0.008, 0.145], colour: '#e7e5e1', src: 'eye', seen: 'IMG_9804, 9805' },
  { id: 'handheld-22', kind: 'handheld', from: '2022-01-23', to: '2022-03-31', at: [0.28, 7.80], y: T, turn: 80, ends: ['#2b49b0', '#d9dc2a'], src: 'eye', seen: 'IMG_9528, 9804, 9805' },
  { id: 'water-1', kind: 'waterBottle', from: '2022-03-13', to: '2022-03-26', at: [0.665, 7.775], y: T, src: 'eye', seen: 'IMG_9528' },
  { id: 'water-2', kind: 'waterBottle', from: '2022-03-13', to: '2022-03-26', at: [0.625, 7.63], y: T, src: 'eye', seen: 'IMG_9528' },
  { id: 'tissue-roll', kind: 'paperRoll', from: '2022-03-13', to: '2022-03-31', at: [0.68, 6.88], y: T, src: 'eye', seen: 'IMG_9528' },
  { id: 'lamp-black-april', kind: 'gooseLamp', from: '2021-04-25', to: '2021-05-23', at: [0.52, 6.92], y: T, turn: 24, src: 'ray', seen: 'IMG_6681, 6683 (25/4/2021)' },
  { id: 'lamp-black', kind: 'gooseLamp', from: '2022-03-26', to: '2022-03-31', at: [0.56, 6.99], y: T, turn: 262, src: 'ray', seen: 'IMG_9804 (26/3/2022)' },
  { id: 'sheet-floor', kind: 'floorSheet', from: '2022-03-13', to: '2022-03-31', at: [1.18, 7.30], size: [0.78, 0.02, 1.02], colour: '#285a70', src: 'eye', seen: 'IMG_9528, 9804: a blue-green sheet spread on the floor before the table' },

  { id: 'charger', kind: 'charger', from: '2021-05-23', to: '2022-03-31', at: [0.006, R.outlets.west[0][0]], y: R.outlets.west[0][1] - 0.01, turn: 270, src: 'ray', seen: 'IMG_6958, 9804, 9805; the clips IMG_7921, 8879' },

  /* ── on the floor ── */
  { id: 'jug', kind: 'waterJug', from: '2021-05-23', to: '2021-12-15', at: [0.90, 6.58], src: 'ray', seen: 'IMG_7353, 7354, 6958' },
  { id: 'bottle-orange', kind: 'lidJar', from: '2021-07-12', to: '2021-12-15', at: [0.91, 6.86], size: [0.065, 0.19, 0.065], colour: '#d9772a', lid: '#f0ede4', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'bottle-pink', kind: 'lidJar', from: '2021-07-12', to: '2021-12-15', at: [0.97, 6.78], size: [0.06, 0.19, 0.06], colour: '#a8364a', lid: '#f0ede4', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'clothes-floor', kind: 'heap', from: '2021-07-12', to: '2021-12-15', at: [1.09, 6.66], turn: 20, size: [0.36, 0.11, 0.26], colour: '#232a40', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'clothes-floor-2', kind: 'heap', from: '2021-07-12', to: '2021-12-15', at: [1.02, 6.80], turn: 60, size: [0.22, 0.08, 0.17], colour: '#8d8f99', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'bag-green', kind: 'shopBag', from: '2021-07-12', to: '2021-12-15', at: [1.36, 6.60], turn: 10, size: [0.38, 0.33, 0.24], colour: '#58c08f', src: 'ray', seen: 'IMG_7353, 7548; the clip IMG_7921' },
  { id: 'sock', kind: 'heap', from: '2021-07-12', to: '2021-12-15', at: [1.03, 7.62], turn: 50, size: [0.30, 0.035, 0.09], colour: '#33363b', src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'bag-white', kind: 'shopBag', from: '2021-05-23', to: '2022-03-31', at: [2.46, 8.72], turn: 30, size: [0.30, 0.24, 0.24], colour: '#e6e5e0', src: 'ray', seen: 'IMG_6960, 9770, 9802' },
  { id: 'cartons-desk', kind: 'cartons', from: '2021-05-23', to: '2022-03-31', at: [2.55, 9.70], size: [0.40, 0.30, 0.17], colour: '#8f6a43', src: 'ray', seen: 'IMG_6960, 8698, 9802: two cartons under the desk against the window wall' },
  { id: 'cables-floor', kind: 'cableHeap', from: '2021-05-23', to: '2022-03-31', at: [2.62, 8.95], colour: '#1a1a1c', size: [0.3, 0.03, 0.3], src: 'ray', seen: 'IMG_6961, 7355, 8698, 9802' },
  { id: 'step-white', kind: 'whiteStep', from: '2021-08-15', to: '2022-03-31', at: [1.58, 9.62], size: [0.38, 0.27, 0.24], src: 'ray', seen: 'IMG_8697, 8698, 9803; the clip IMG_7921' },
  { id: 'bag-grey', kind: 'shopBag', from: '2022-03-13', to: '2022-03-31', at: [1.42, 6.62], turn: 340, size: [0.42, 0.36, 0.28], colour: '#77767a', src: 'ray', seen: 'IMG_9770' },
  { id: 'carton-table', kind: 'cardBox', from: '2022-03-13', to: '2022-03-31', at: [1.02, 6.62], turn: 84, size: [0.44, 0.30, 0.40], colour: '#b98f5e', src: 'eye', seen: 'IMG_9528, 9804: a big carton at the table’s north-east corner' },

  /* ── 25/4/2021, the night he came back: the table and the desk before they were set up (IMG_6681–6683) ── */
  { id: 'suitcase', kind: 'suitcase', from: '2021-04-25', to: '2021-05-23', at: [1.45, 7.13], turn: 8, size: [0.50, 0.80, 0.31], src: 'ray', seen: 'IMG_6681, 6683', solid: true },
  { id: 'coffee-bag', kind: 'pouch', from: '2021-04-25', to: '2021-05-23', at: [0.13, 6.50], y: U, turn: 290, size: [0.22, 0.33, 0.10], colour: '#7e2418', band: '#1b1412', src: 'ray', seen: 'IMG_6681, 6683' },
  { id: 'carton-april', kind: 'cardBox', from: '2021-04-25', to: '2021-05-23', at: [0.08, 7.28], y: T, turn: 84, size: [0.13, 0.19, 0.09], colour: '#b8481c', band: '#e2a24a', src: 'eye', seen: 'IMG_6681' },
  { id: 'cables-april', kind: 'cableHeap', from: '2021-04-25', to: '2021-05-23', at: [0.32, 7.38], y: T, size: [0.40, 0.03, 0.34], colour: '#17171a', src: 'ray', seen: 'IMG_6681, 6683' },
  { id: 'shelf-april', kind: 'whiteShelf', from: '2021-04-25', to: '2021-05-23', at: [1.05, 6.53], size: [0.56, 0.27, 0.25], src: 'ray', seen: 'IMG_6681, 6683: a low white shelf before the shut closet, a lunch box, a carton and a bag on it' },
  { id: 'mask-desk', kind: 'slab', from: '2021-04-25', to: '2021-05-23', at: [2.38, 9.52], y: K, turn: 12, size: [0.17, 0.012, 0.09], colour: '#9cc7d8', src: 'ray', seen: 'IMG_6682' },
  { id: 'strap-desk', kind: 'slab', from: '2021-04-25', to: '2021-05-23', at: [2.42, 8.82], y: K, turn: 82, size: [0.018, 0.004, 0.30], colour: '#7fc23a', src: 'ray', seen: 'IMG_6682' },
  { id: 'box-desk', kind: 'slab', from: '2021-04-25', to: '2021-05-23', at: [2.75, 8.80], y: K, turn: 10, size: [0.10, 0.03, 0.07], colour: '#c9ccc4', src: 'ray', seen: 'IMG_6682' },
  { id: 'jacket-april', kind: 'jacket', from: '2021-04-25', to: '2021-05-23', on: 'chair-desk', at: [1.73, 9.08], turn: 270, colour: '#1b387a', src: 'ray', seen: 'IMG_6682: a blue quilted jacket' },
  { id: 'backpack', kind: 'heap', from: '2021-04-25', to: '2021-05-23', at: [1.52, 9.36], turn: 20, size: [0.32, 0.20, 0.28], colour: '#1b1c22', src: 'ray', seen: 'IMG_6682: behind the chair' },
  /* ── 23/5/2021, the day the piano came (IMG_6958, the clip IMG_6959) ── */
  { id: 'pillow-grey', kind: 'pillow', from: '2021-05-23', to: '2021-07-12', at: [0.86, 9.52], y: B, size: [0.62, 0.12, 0.40], colour: '#7f8387', src: 'eye', seen: 'the clip IMG_6959' },
  { id: 'bag-bed', kind: 'heap', from: '2021-05-23', to: '2021-05-23T18', at: [0.98, 8.52], y: B, size: [0.36, 0.15, 0.30], colour: '#dfe2e6', src: 'eye', seen: 'the clip IMG_6959: a white bag' },
  { id: 'stand-box', kind: 'cardBox', from: '2021-05-23', to: '2021-05-23T18', at: [2.28, 8.62], turn: 24, size: [0.36, 0.15, 0.68], colour: '#1b1c1f', src: 'eye', seen: 'the clip IMG_6959: the box the stand came in, on the floor' },
  { id: 'papers-chair', kind: 'papers', from: '2021-05-23', to: '2021-05-23T18', at: [2.34, 8.03], y: 0.452, turn: 250, size: [0.21, 0.004, 0.28], n: 3, src: 'eye', seen: 'the clip IMG_6959' },
  { id: 'popcorn-bag', kind: 'pouch', from: '2021-05-23', to: '2021-07-12', at: [0.17, 6.965], y: T, turn: 80, size: [0.14, 0.20, 0.07], colour: '#e6dcc0', band: '#3a2a20', src: 'eye', seen: 'IMG_6958' },
  { id: 'bottles-may', kind: 'whiteBottles', from: '2021-05-23', to: '2021-07-12', at: [0.22, 6.86], y: T, size: [0.2, 0.17, 0.08], src: 'eye', seen: 'IMG_6958: white bottles and a clear box' },
  { id: 'water-may', kind: 'waterBottle', from: '2021-05-23', to: '2021-05-23T18', at: [0.27, 7.69], y: T, src: 'eye', seen: 'IMG_6958' },
  { id: 'banana', kind: 'banana', from: '2021-05-23', to: '2021-05-23T18', at: [0.27, 7.50], y: T, turn: 80, src: 'eye', seen: 'IMG_6958' },
  { id: 'mask-may', kind: 'slab', from: '2021-05-23', to: '2021-05-23T18', at: [0.225, 7.60], y: T, turn: 60, size: [0.13, 0.014, 0.08], colour: '#dfe6ec', src: 'eye', seen: 'IMG_6958' },
  /* ── the small things of the low table, from the same photographs (sizes of such things; places by eye against the table's own edges) ── */
  { id: 'tub-clear-may', kind: 'clearTub', from: '2021-05-23', to: '2021-07-12', at: [0.07, 6.95], y: T, turn: 80, size: [0.15, 0.17, 0.10], src: 'eye', seen: 'IMG_6958: a clear box with a white and red lid behind the bags' },
  { id: 'carton-lime', kind: 'cardBox', from: '2021-05-23', to: '2021-07-12', at: [0.09, 6.80], y: T, turn: 96, size: [0.12, 0.12, 0.05], colour: '#8c9a3a', band: '#e9e4cc', src: 'eye', seen: 'IMG_6958' },
  { id: 'carton-orange', kind: 'cardBox', from: '2021-05-23', to: '2021-07-12', at: [0.16, 6.85], y: T, turn: 70, size: [0.05, 0.15, 0.04], colour: '#d9712c', band: '#f0e6cf', src: 'eye', seen: 'IMG_6958' },
  { id: 'cup-white-may', kind: 'mug', from: '2021-05-23', to: '2021-07-12', at: [0.29, 6.92], y: T, turn: 40, src: 'eye', seen: 'IMG_6958' },
  { id: 'wrap-may', kind: 'clearWrap', from: '2021-05-23', to: '2021-07-12', at: [0.31, 6.79], y: T, size: [0.24, 0.08, 0.17], src: 'eye', seen: 'IMG_6958: crumpled clear bags' },
  { id: 'bottles-may-2', kind: 'whiteBottles', from: '2021-05-23', to: '2021-07-12', at: [0.30, 6.87], y: T, turn: 70, size: [0.2, 0.17, 0.08], src: 'eye', seen: 'IMG_6958' },
  { id: 'carton-milk', kind: 'cardBox', from: '2021-07-12', to: '2021-12-15', at: [0.06, 7.07], y: T, turn: 82, size: [0.07, 0.21, 0.07], colour: '#eeeeea', band: '#4f7f5a', src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'box-black-2', kind: 'cardBox', from: '2021-07-12', to: '2021-12-15', at: [0.19, 7.08], y: T, turn: 88, size: [0.14, 0.19, 0.08], colour: '#1b1311', band: '#a32420', src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'pack-orange', kind: 'pouch', from: '2021-07-12', to: '2021-12-15', at: [0.18, 7.27], y: T, turn: 60, size: [0.15, 0.09, 0.07], colour: '#c9822e', band: '#f0dfb8', src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'tub-clear-july', kind: 'clearTub', from: '2021-07-12', to: '2021-12-15', at: [0.08, 6.90], y: T, turn: 86, size: [0.15, 0.19, 0.11], src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'bottles-july', kind: 'whiteBottles', from: '2021-07-12', to: '2021-12-15', at: [0.24, 6.86], y: T, turn: 60, size: [0.2, 0.17, 0.08], src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'wrap-july', kind: 'clearWrap', from: '2021-07-12', to: '2021-12-15', at: [0.30, 6.78], y: T, size: [0.22, 0.09, 0.14], src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'papers-3', kind: 'papers', from: '2021-07-12', to: '2021-12-15', at: [0.47, 7.46], y: T, turn: 96, size: [0.21, 0.008, 0.28], n: 4, src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'leaflet-blue', kind: 'slab', from: '2021-07-12', to: '2021-12-15', at: [0.36, 7.52], y: T + 0.012, turn: 66, size: [0.09, 0.003, 0.15], colour: '#4c7fae', src: 'eye', seen: 'IMG_7353, 7354' },
  { id: 'scissors', kind: 'scissors', from: '2021-07-12', to: '2021-12-15', at: [0.24, 7.79], y: T, turn: 60, size: [0.07, 0.01, 0.18], src: 'ray', seen: 'IMG_7353, 7354' },
  { id: 'cards-games', kind: 'cards', from: '2022-03-13', to: '2022-03-31', at: [0.44, 7.76], y: T, turn: 84, size: [0.20, 0.03, 0.22], src: 'eye', seen: 'IMG_9528, 9804' },
  { id: 'joycon-yellow', kind: 'joycon', from: '2022-03-13', to: '2022-03-26', at: [0.30, 7.80], y: T, turn: 170, colour: '#d6dc34', src: 'eye', seen: 'IMG_9528' },
  { id: 'joycon-blue', kind: 'joycon', from: '2022-03-13', to: '2022-03-26', at: [0.52, 7.70], y: T, turn: 186, colour: '#28398f', src: 'eye', seen: 'IMG_9528' },
  { id: 'drops-box', kind: 'cardBox', from: '2022-03-13', to: '2022-03-31', at: [0.52, 7.55], y: T, turn: 60, size: [0.06, 0.09, 0.10], colour: '#eef2f0', band: '#4fa594', src: 'eye', seen: 'IMG_9528, 9804' },
  { id: 'stand-table', kind: 'phoneStand', from: '2022-03-13', to: '2022-03-26', at: [0.705, 7.51], y: T, turn: 292, src: 'eye', seen: 'IMG_9528' },
  { id: 'tape-roll', kind: 'tapeRoll', from: '2022-03-13', to: '2022-03-31', at: [0.50, 6.955], y: T, src: 'eye', seen: 'IMG_9528; the clip IMG_8879' },
  { id: 'mirror', kind: 'roundMirror', from: '2022-03-13', to: '2022-03-31', at: [0.20, 6.96], y: T, turn: 284, size: [0.17, 0.27, 0.10], src: 'eye', seen: 'IMG_9528, 9804: a round mirror on a black stand' },
  { id: 'papers-books', kind: 'papers', from: '2022-03-13', to: '2022-03-31', at: [0.45, 6.82], y: T + 0.116, turn: 74, size: [0.21, 0.008, 0.28], n: 3, src: 'eye', seen: 'IMG_9528, 9804: papers, a wallet and pens on the books' },
  { id: 'wallet-books', kind: 'slab', from: '2022-03-13', to: '2022-03-31', at: [0.54, 6.80], y: T + 0.126, turn: 50, size: [0.11, 0.022, 0.09], colour: '#17181b', src: 'eye', seen: 'IMG_9528, 9804' },
  { id: 'cables-march', kind: 'cableHeap', from: '2022-03-13', to: '2022-03-31', at: [0.36, 7.68], y: T, size: [0.26, 0.02, 0.24], colour: '#17171a', src: 'eye', seen: 'IMG_9528, 9804' },
  /* ── the evenings of November 2021 (the clips IMG_8386, 8503, 8511) ── */
  { id: 'tablet-rest', kind: 'tablet', from: '2021-11-07', to: '2021-12-15', at: [2.70, 7.98], y: 0.805, turn: 90, screen: 'off', night: 'staves', src: 'ray', seen: 'the clips IMG_8386 (7/11), 8503, 8511 (29/11/2021): a tablet on the music rest, a page on it' },
  /* ── 26/3/2022 (IMG_9770, 9806) ── */
  { id: 'jacket-red', kind: 'jacket', from: '2022-03-13', to: '2022-03-31', on: 'chair-desk-22', at: [1.83, 9.10], turn: 270, colour: '#8a2a1e', hood: '#5f6166', src: 'ray', seen: 'IMG_9770: a red jacket with something grey over its shoulders' },
  { id: 'bottle-box', kind: 'cardBox', from: '2022-01-23', to: '2022-03-31', at: [0.21, 6.55], y: U, turn: 268, size: [0.25, 0.30, 0.13], colour: '#121214', band: '#a8823c', src: 'eye', seen: 'IMG_9806; the clip IMG_8879: a black gift box with a bottle in it, on the drawers' },
  /* ── the closet's doors ── */
  { id: 'closet-shut', kind: 'closetDoors', to: '2021-05-23', at: [1.325, 6.32], open: 0, src: 'solve', seen: 'IMG_6681, 6683 (25/4/2021)', guess: 'shut in 2019–2020' },
  { id: 'closet-open', kind: 'closetDoors', from: '2021-05-23', to: '2021-12-15', at: [1.325, 6.32], open: 1, src: 'solve', seen: 'IMG_7353, 7354; the clips IMG_6959, 7921' },
  { id: 'closet-shut-22', kind: 'closetDoors', from: '2021-12-15', at: [1.325, 6.32], open: 0, src: 'solve', seen: 'IMG_9770 (26/3/2022)', guess: 'shut in December 2021' },

  /* ── the closet, its west part open (IMG_7353, 7354) ── */
  { id: 'closet', kind: 'closetInside', at: [(R.closet.x0 + R.closet.x1) / 2, 6.0], src: 'ray', seen: 'IMG_7353, 7354 (12/7/2021)', guess: 'what hung there in the other years; its east part, never seen' },
];
/* ── the living room's west side, which the flat shared: only what its pictures show standing there for months (IMG_7644,
   7645, 7800 of 8/2021; IMG_9532–9534 of 13/3/2022). Not his things: drawn plainly, no toys, no papers' words. Places by eye from one
   fitted picture (IMG_9532): ±0.2 m. y from the ground floor ── */
export const LIVING = [
  { id: 'hutch', kind: 'hutch', from: '2021', to: '2022-03-31', at: [0.27, 3.98], turn: 270, size: [1.45, 1.80, 0.50], src: 'eye', seen: 'IMG_7645, 7800, 9532, 9534: a brown desk with shelves over it against the west wall', solid: true },
  { id: 'lamp-living', kind: 'floorLamp', from: '2021', to: '2022-03-31', at: [0.22, 2.98], turn: 180, size: [0.29, 1.80, 0.29], off: true, src: 'eye', seen: 'IMG_7800, 9532: a second floor lamp of the same kind' },
  { id: 'calendar', kind: 'calendar', from: '2021', to: '2022-03-31', at: [0.004, 1.62], y: 1.62, turn: 270, size: [0.34, 0.55, 0.004], src: 'eye', seen: 'IMG_7644, 7800, 9532' },
  { id: 'notes-wall', kind: 'wallNotes', from: '2021', to: '2022-03-31', at: [0.004, 1.55], y: 1.35, turn: 270, size: [1.5, 0.6, 0.002], src: 'eye', seen: 'IMG_7644, 7800, 9532: loose sheets taped to the wall round the calendar' },
  { id: 'drawers-black', kind: 'blackDrawers', from: '2021', to: '2022-03-31', at: [0.24, 5.08], turn: 270, size: [0.62, 0.58, 0.42], src: 'eye', seen: 'IMG_7645, 9532', solid: true },
  { id: 'mat-tiles', kind: 'stripedMat', from: '2021', to: '2022-03-31', at: [1.72, 5.92], turn: 4, size: [0.62, 0.012, 0.95], src: 'eye', seen: 'IMG_0332, 9532' },
];
export { there };
/** the moments at which something in the room changes, in order: between two of them it is one state */
export const CHANGES = changesOf(THINGS);
/** what a year shows when no date is asked for: its last state (2022: the last day he lived there, not the emptied room) */
export const dateOfYear = y => (y >= 2022 ? '2022-03-30' : `${y}-12-31`);
/** level: how strong each light is in that state against room.js's own, set on the tones of its photograph (reports: C1f); at: where the fill stands then · dusk: the blue
    window of the two pictures taken as it grew dark: the light outside, on the slats, and in the room from the window
    which bulbs of the floor lamp burn, [bowl, small shade], and how the blinds hang, where a photograph shows it; else by the
    hour (room.js) · blinds: [degrees the slats stand from shut, the share left bare at the west end, the share at the west end that
    stands open while the rest is shut] */
export const NIGHTS = [
  { from: '2021-04-25', to: '2021-05-23', toi: { bulbs: [0, 1], blinds: [6, 0.02, 0.44], level: { fill: 1.5, glow: 2.6, shade: 0.9 } }, seen: 'IMG_6682 (22:49): the small shade alone; the west part of the blinds open, the rest shut' },
  { from: '2021-05-23', to: '2021-06-07', chieu: { bulbs: [0, 0], blinds: [14, 0.02, 0], level: { fill: 7, sky: 1.5 } }, toi: { bulbs: [1, 0], blinds: [26, 0.02, 0], level: { bowl: 1.2, fill: 0.3 }, dusk: { out: '#6f9ae6', slats: '#2f5794', cloth: '#7d8794', window: ['#9db9f5', 0.3] } }, seen: 'IMG_6958 and the clip IMG_6959 (17:21), IMG_6960 (19:44): the bowl alone' },
  { from: '2021-08-15', to: '2021-12-15', toi: { bulbs: [0, 1], blinds: [40, 0.18, 0] }, seen: 'the clip IMG_7921 (30/8/2021, 0:15): the small shade' },
  { from: '2021-12-15', to: '2022-01-23', chieu: { bulbs: [0, 1], level: { shade: 0.42, glow: 0.42, fill: 0.25, sky: 0.3 } }, seen: 'IMG_8697, 8698' },
  { from: '2022-03-13', to: '2022-03-26', toi: { bulbs: [1, 1], blinds: [8, 0.02, 0], level: { fill: 1.6, glow: 2.4, shade: 1.2 } }, seen: 'IMG_9528 (13/3/2022, 0:04): the table well lit from the room; the blinds as on the 26th' },
  { from: '2022-03-26', to: '2022-03-31', toi: { bulbs: [1, 0], blinds: [8, 0.02, 0], level: { bowl: 0.13, fill: 0.6, sky: 0.5, at: [0.45, 0.35, 9.0] } }, seen: 'IMG_9770 (26/3/2022, 3:03): the bowl alone, the blinds shut' },
  { from: '2022-03-31', toi: { bulbs: [1, 1], blinds: [58, 0.29, 0], level: { bowl: 0.36, glow: 0.66, shade: 0.62, fill: 0.04, sky: 0.3 } }, seen: 'IMG_9884, 9885' },
];
