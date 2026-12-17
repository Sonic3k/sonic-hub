/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 (19 November 2020 – 6 March 2021), as numbers: every
   wall, window, door and piece of furniture, in metres. Nothing was measured in the flat itself: the numbers are worked
   out from his pictures (EVIDENCE.md, "How the numbers were found") — the room's straight lines give each picture's
   camera, a kitchen counter of 0.87 m and a door of 2.1 m give the scale, and the same corners seen from six pictures
   fix where everything stands. They hold to some 10 cm.

   The room's own frame: x to the right as one faces the window (0 at the left wall), z from the window wall into the
   room, y up from the floor. The window looks out north-north-east (22.4°: Tower 2's face on the map, data/site.py);
   `FRAME` (view.json) carries the room to the world and back. A heading inside is the room's: 0 looks out of the
   window, 90 at the right wall. */
export const W = 3.2, H = 2.5, WALL = 0.2, E = 1.52;
/* the room ends at the kitchenette's wall (DK); a corridor along the right wall goes on to the door out (DD) */
export const DK = 5.3, DD = 6.85;
export const CORR = { x0: 2.1, h: 2.35 };                                   // its left wall (the bathroom's) and its lower ceiling
/* the corner by the window: a column in the left wall, the beam along the left wall's head (its end shows as a box over
   the column), the soffit across the window wall (IMG_4527, IMG_4539) */
export const COL = { x1: 0.2, z1: 0.25 };
export const BEAM = { x1: 0.3, y0: 2.2 };
export const SOFFIT = { x0: COL.x1, z1: 0.43, y0: 2.08 };
/* the window: two tall lights over two low ones (the transom at 0.89 m), its head under the soffit; aluminium, the left
   upper light the one that opens (its latch) */
export const WIN = { x0: 1.65, x1: 2.78, y0: 0.31, y1: 2.07, transom: 0.89, mid: 2.215, frame: 0.045 };
/* the window air conditioner (a Kolin, two dials) in the wall left of the window, under the soffit; its socket below */
export const AC = { x0: 0.53, x1: 1.15, y0: 1.67, y1: 2.05, depth: 0.24 };
export const OUTLET = [1.05, 1.37];
export const SWITCH = [0.33, 1.3];                                         // on the left wall just past the column: z, y
/* the beige curtains on a rod from the air conditioner to the right wall, gathered at both sides of the window */
export const ROD = { x0: 1.18, x1: W - 0.03, y: 1.99, z: 0.11 };
export const CURTAINS = [[1.24, 1.66], [2.62, 3.02]];
/* the lamp of five woven shades; the round light near the kitchenette */
export const LAMP = [1.63, 1.4];
export const FLUSH = [1.63, 4.1];
/* the bed: its head towards the left wall (no headboard), its foot towards the right wall, a 1.52 × 1.9 m mattress on
   a quilted cream base with a pull-out bed under it; in the gap between its head and the wall, at the room's end, a
   black folding chair stands folded, leaning on the wall (`gap`: from the wall to the bed); the narrow shelf and his
   suitcase between the bed and the window */
export const BED = { x0: 0.12, x1: 2.02, z0: 0.45, z1: 1.97, base: 0.3, top: 0.55 };
export const SHELF = { x0: 0.36, x1: 0.71, z0: 0.02, z1: 0.32, h: 0.92 };
export const CASE = { x0: 0.75, x1: 1.24, z0: 0.04, z1: 0.32, h: 0.8 };
/* along the left wall after the bed: the dark wardrobe (two doors over two drawers), then the kitchenette's return */
export const WARDROBE = { x1: 0.57, z0: 2.3, z1: 3.1, h: 1.8 };
/* the kitchenette in an L (IMG_4523): base cupboards under a black top back along the left wall from the corner
   (`retX` deep, from z `ret`), a cupboard on the corner with its door on the slant, one more along the end wall to
   `run`; the little dark grey fridge after it, the microwave in an open shelf over the fridge; wall cupboards over both
   runs (`upper`: bottom, top), a soffit over those on the end wall; the hood over the cooker on the return; a black
   board hangs from the counter's end (a table leaf, down) */
export const KITCHEN = { top: 0.87, depth: 0.6, retX: 0.62, ret: 3.1, corner: 0.95, run: 1.55, upper: [1.53, 2.2], upperD: 0.33, leftUpper: 3.3,
  fridge: { x0: 1.57, x1: 2.07, d: 0.53, h: 0.82 }, leaf: [3.15, 3.72], cook: [3.58, 3.96] };
/* the corridor's end: the door out (hinged on its right), the bathroom's door on its left wall (in no picture: GUESSED) */
export const DOOR = { x0: 2.2, x1: 3.06, h: 2.1 };
export const BATH = { z0: 5.62, z1: 6.42, h: 2.05 };
/* the right wall: the white desk under the television on its arm, the white plastic chair, the oval black table he
   worked at with the bin under it; the black folding chair at the table; the black chair by the bed */
export const DESK = { x0: W - 0.46, x1: W - 0.01, z0: 0.55, z1: 1.55, h: 0.75 };
export const TV = { z: 1.02, y: 1.16, w: 0.73, h: 0.44, turn: 10 };
export const TABLE = { x0: W - 0.62, x1: W - 0.01, z0: 2.45, z1: 3.45, h: 0.76 };
export const FOLD = { x: 2.15, z: 3.0 };
export const MONO = { x: 2.83, z: 2.02 };
export const CHAIR = { x: 0.95, z: 2.33 };
export const BIN = [2.95, 3.2];

/* where the walker may stand (the door is shut: the way out is the bright dot on it) */
export const BOUNDS = { x0: 0.2, x1: W - 0.2, z0: 0.22, z1: DD - 0.2 };
export const ROOMS = [{ x0: 0, x1: W, z0: 0, z1: DK }, { x0: CORR.x0, x1: W, z0: DK, z1: DD }];
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [2.64, E, 6.2, 343, -6] },
  'cua-so': { name: 'Cửa sổ', pose: [2.3, E, 0.95, 350, -5] },
  'giuong': { name: 'Giường', pose: [1.55, E, 2.8, 292, -22] },
  'ban': { name: 'Bàn làm việc', pose: [1.72, 1.34, 2.98, 90, -24] },
  'tivi': { name: 'Tivi', pose: [1.45, E, 2.62, 48, -8] },
  'bep': { name: 'Bếp', pose: [2.3, E, 0.85, 183, -12] },
};
