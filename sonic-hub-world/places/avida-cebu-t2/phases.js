/* The studio in the four stretches of his stay between which it looked otherwise (meta.js: `phases`): where what was moved about stood in each, and what was there. Data only; the things
   are made elsewhere (furniture.js, tech.js, life.js, kitchen.js, linen.js), each asked for by the phase it is in.

     toi-dau   the evening he came, 19/11/2020, 18:58 to 19:01: IMG_4521, 4522, 4523, 4526, 4527 (their cameras are known: every place below was fitted to three or four of them)
     ngay-dau  the first days: the morning of 22/11 (IMG_4537 to IMG_4539), 20/11 (IMG_4532), 21/11 (IMG_4535), 23/11 (IMG_4547 to IMG_4549)
     nam-moi   December and January: 6/12 (IMG_4599), 12/12 (IMG_4609), 21/12 (IMG_4640 to IMG_4648), 18/1 (IMG_4816), 27/1 (IMG_4824). No picture shows the whole room in them:
               what they do not show stands as in the first days
     cuoi      the last weeks: 28/1 (IMG_5007), 25 and 26/2 (IMG_5050, IMG_5056), 3/3 (IMG_2815), 4/3 (IMG_5116 to IMG_5124)

   A chair: { x, z, h }, h the way the builder turns (at 0 its front looks to the window). tableOff: how far from its place in the first days (plan.js) the oval table stood, and how far turned. tv: how the television stood on its arm, where that is not as in plan.js. basket: the wicker one under the desk (true: pushed in, as in the first days; 'out': drawn out, as in March). hob: where the black cooker lay by itself the first evening (else it is where the rice cooker stands on it: kitchen.js). */
import { MONO, FOLD, CHAIR, BIN, CASE } from './plan.js';

const days = {
  mono: MONO, fold: FOLD, chair: CHAIR, bin: BIN, case: { x: (CASE.x0 + CASE.x1) / 2, z: (CASE.z0 + CASE.z1) / 2, h: 0 },
  pack: { x: 2.862, z: 2.2, h: 4, straps: true, open: true }, desk: 'full', table: 'first', food: 'lunch',
  tableOff: [0, 0], basket: true, leaf: true, ajar: false, lamp: true, plugged: true, stand: true, laptopBag: true, washing: false, bed: 'slept',
};
export const PHASE = {
  /* (the chair of silver tubes stands before the bed, its back to it; the other folding chair open by the right wall beyond the table, and against its seat his suitcase, just set down; the
     leaf of the counter hanging; the door behind him still ajar; the lamp over the bed not lit, the air conditioner's plug out of its socket; nothing yet on the black stand) */
  'toi-dau': {
    ...days, tableOff: [0.004, -0.013, -0.6], mono: { x: 2.888, z: 2.811, h: 174.4 }, fold: { x: 2.87, z: 3.791, h: 269.6 }, chair: { x: 0.938, z: 2.389, h: 186.8 }, bin: [2.81, 3.05], pack: { x: 2.762, z: 2.2, h: 15.4, straps: true }, case: { x: 2.952, z: 4.322, h: -79.4 },
    desk: 'bare', table: 'bare', food: null, basket: false, leaf: false, ajar: true, lamp: false, plugged: false, stand: false, laptopBag: false, bed: 'made', hob: { x: 0.303, z: 3.428, h: 4.3 },
  },
  'ngay-dau': days,
  'nam-moi': { ...days, table: 'winter', food: 'quesadilla' },
  /* (the places of the chairs, the bin and the pack: out of IMG_2815, by its own camera; what it does not show stands as in the first days) */
  'cuoi': { ...days, tableOff: [-0.008, 0.204, 1.1], basket: 'out', pack: { x: 2.846, z: 2.262, h: 185 }, mono: { x: 2.987, z: 2.716, h: 180.8 }, fold: { x: 2.363, z: 3.261, h: 93 }, bin: [2.958, 3.709], tv: { x: 3.028, z: 1.42, y: 1.14, turn: 1.8, tilt: -2.4 }, table: 'late', desk: 'late', food: 'congee', washing: true, bed: 'pale' },
};
/** the phase a place is built in when nobody says which (the tools, a world that has no days) */
export const FIRST = 'ngay-dau';
