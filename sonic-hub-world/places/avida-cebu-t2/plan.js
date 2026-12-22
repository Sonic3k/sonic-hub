/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 (19 November 2020 – 6 March 2021), as numbers: every
   wall, window, door and piece of furniture, in metres. Nothing was measured in the flat itself: the numbers are worked
   out from his pictures (EVIDENCE.md, "How the numbers were found") — the room's straight lines give each picture's
   camera, a kitchen counter of 0.86 m and a door of 2.1 m give the scale, and the same corners seen from up to eight
   pictures fix where everything stands. They hold to some 5 cm. The furniture stands as on 22/11/2020 (IMG_4537 to
   IMG_4539).

   The room's own frame: x to the right as one faces the window (0 at the left wall), z from the window wall into the
   room, y up from the floor. The window looks out north-north-east (22.4°: Tower 2's face on the map, data/site.py);
   `FRAME` (view.json) carries the room to the world and back. A heading inside is the room's: 0 looks out of the
   window, 90 at the right wall. */
export const W = 3.2, H = 2.5, WALL = 0.2, E = 1.52;
/* the room ends at the kitchenette's wall (DK); a corridor along the right wall goes on to the door out (DD), under the same ceiling (IMG_4523 and
   IMG_4824 solved at once: sixty points and edges of the two, nearly all within 3 pixels) */
export const DK = 5.22, DD = 6.72;
export const CORR = { x0: 2.13, h: H };                                     // its left wall (the bathroom's)
/* the corner by the window: a column in the left wall, the beam along the left wall's head, a box where it ends that
   stands out into the room over the column, the soffit across the window wall (IMG_4526, IMG_4527, IMG_4539) */
export const COL = { x1: 0.2, z1: 0.25 };
export const BEAM = { x1: 0.35, y0: 2.29 };
export const BOX = { x1: 0.66, z0: 0.43, z1: 0.83 };
export const SOFFIT = { x0: 0.34, z1: 0.43, y0: 2.08 };
/* the window: two tall lights over one low one across the whole width (the transom at 0.87 m), its head under the soffit;
   aluminium, the left upper light the one that opens (its latch). The edges of its panes solved from IMG_4537, IMG_4538 and
   IMG_4539 at once: they agree to a centimetre */
export const WIN = { x0: 1.6, x1: 2.8, y0: 0.27, y1: 2.08, transom: 0.869, mid: 2.196, frame: 0.045 };
/* the window air conditioner (a Kolin, two dials) in the wall left of the window, under the soffit; its socket below */
export const AC = { x0: 0.53, x1: 1.15, y0: 1.67, y1: 2.05, depth: 0.24 };
export const OUTLET = [1.05, 1.37];
export const SWITCH = [0.44, 1.29];                                         // on the left wall just past the column: z, y
/* the beige curtains on a chrome rod from the air conditioner to the right wall, gathered at both sides of the window:
   for each, where it hangs from (x0…x1 at the rod) and how far it spreads at the floor */
export const ROD = { x0: 1.16, x1: W - 0.02, y: 2.0, z: 0.1 };
export const CURTAINS = [{ top: [1.43, 1.6], foot: [1.26, 1.68] }, { top: [2.75, 2.95], foot: [2.67, 3.09] }];
/* the lamp of six woven shades: its middle, how far under the ceiling its bars lie, and where the foot of each shade hangs (dx, y, dz; long arm
   and short arm by turns, from the one nearest the kitchenette round by the bed) — each solved from the five pictures that have it, IMG_4824
   from right under it, to 2 pixels: it hangs a little crooked; the round light near the kitchenette, the smoke alarm between the two */
export const LAMP = [1.624, 1.4], LAMP_Y = 0.112, SHADES = [[0.05, 2.204, 0.271], [-0.14, 2.205, 0.15], [-0.258, 2.208, -0.074], [-0.038, 2.21, -0.198], [0.206, 2.199, -0.176], [0.185, 2.2, 0.054]];
export const ALARM = [1.618, 3.17];
export const FLUSH = [1.62, 3.99];
/* the bed: its head towards the left wall (no headboard), its foot towards the right wall, a 1.52 × 1.9 m mattress on
   a quilted cream base with a pull-out bed under it; between it and the wardrobe a black folding chair stands folded
   (furniture.js); the narrow shelf and his suitcase between the bed and the window */
export const BED = { x0: 0.12, x1: 2.02, z0: 0.45, z1: 1.97, base: 0.3, top: 0.495 };
export const SHELF = { x: 0.585, z: 0.245, w: 0.31, d: 0.16, h: 0.9, turn: -64 };
export const CASE = { x0: 0.73, x1: 1.22, z0: 0.04, z1: 0.3, h: 0.8 };
/* along the left wall after the bed: the dark wardrobe (two doors over two drawers), then the kitchenette's return */
export const WARDROBE = { x1: 0.56, z0: 2.32, z1: 3.1, h: 1.78 };
/* the kitchenette in an L (IMG_4523): base cupboards under a black top back along the left wall from the corner
   (`retX` deep, from z `ret`), a cupboard on the corner with its doors on the slant (from `slant[0]` on the return's
   front to `slant[1]` on the end run's), one more along the end wall to `run`; the little dark grey fridge after it,
   the microwave in an open shelf over the fridge; wall cupboards over the end wall (`upper`: bottom, top; `doors`: where
   one door meets the next), across the corner on the slant, and along the left wall as far as `leftUpper`, the last of
   them over the hood; the black board of a table leaf on hinges at the counter's end, hanging or put up */
export const KITCHEN = { wall: 0.095, top: 0.855, depth: 0.665, retX: 0.69, ret: 3.15, slant: [4.206, 1.104], run: 1.614, kick: 0.122, drawer: 0.644, panel: 3.61, upper: [1.493, 2.147], upperD: 0.327, upperX: 0.348, leftUpper: 3.738, leftSplit: 4.42, hoodDoors: 4.003, hood: [1.548, 2.185], cornerUpper: [4.853, 0.654], doors: [0.654, 1.1, 1.562, 2.097],
  fridge: { x0: 1.65, x1: 2.112, d: 0.6, h: 0.815 }, leaf: [3.17, 3.59], cook: [3.42, 3.786] };
/* the corridor's end: the door out (hinged on its right; `ajar`: how far it stood open the evening he came), the bathroom's door on its left wall (in no picture: GUESSED,
   behind the braided mat IMG_4523 shows on the floor there) */
export const DOOR = { x0: 2.205, x1: 3.12, h: 2.09, ajar: 20.5 };
export const BATH = { z0: 5.38, z1: 6.08, h: 2.05 };
export const MAT = { x0: 2.13, x1: 2.42, z0: 5.34, z1: 5.8 };
/* the right wall, from the window: the black stand in the corner behind the curtain; the low white desk (0.6 m) under
   the television on its arm; the white plastic chair pushed under the oval table's end; the oval table he worked at,
   the bin under it; the black folding chair at the table; the black chair by the wardrobe (`h`: where a chair faces) */
export const STAND = { x0: 2.95, x1: W - 0.01, z0: 0.05, z1: 0.36, h: 0.8 };
export const DESK = { x0: 2.71, x1: W - 0.01, z0: 0.82, z1: 2.03, h: 0.6 };
export const TV = { x: 3.066, z: 1.197, y: 1.067, w: 0.768, h: 0.451, turn: -1 };
export const TABLE = { x0: 2.49, x1: 3.08, z0: 2.74, z1: 3.62, h: 0.77 };
export const FOLD = { x: 2.09, z: 3.05, h: 97 };
export const MONO = { x: 2.82, z: 2.68, h: 180 };
export const CHAIR = { x: 1.11, z: 3.05, h: 215 };
export const BIN = [2.865, 3.01];

/* where the walker may stand (short of the door, which stands ajar at night: the way out is the bright dot on it) */
export const BOUNDS = { x0: 0.2, x1: W - 0.2, z0: 0.22, z1: DD - 0.52 };
export const ROOMS = [{ x0: 0, x1: W, z0: 0, z1: DK }, { x0: CORR.x0, x1: W, z0: DK, z1: DD }];
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [2.64, E, 6.05, 343, -6] },
  'cua-so': { name: 'Cửa sổ', pose: [2.3, E, 0.95, 350, -5] },
  'giuong': { name: 'Giường', pose: [1.72, E, 2.6, 306, -22] },
  'ban': { name: 'Bàn làm việc', pose: [1.72, 1.34, 2.55, 118, -24] },
  'tivi': { name: 'Tivi', pose: [1.6, E, 2.45, 55, -12] },
  'bep': { name: 'Bếp', pose: [2.3, E, 0.85, 183, -12] },
};
