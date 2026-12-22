/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 (19 November 2020 – 6 March 2021), as numbers: every
   wall, window, door and piece of furniture, in metres. Nothing was measured in the flat itself: the numbers are worked
   out from his pictures (EVIDENCE.md, "How the numbers were found") — nine cameras, their lens and the room's planes solved
   together from the room's straight edges and from three thousand points the pictures share, a kitchen counter of 0.86 m for
   the scale; then each thing measured in the pictures that have it. The room's edges hold to a centimetre or two, the
   furniture to two or three. The furniture stands as on 22/11/2020 (IMG_4537 to IMG_4539).

   The room's own frame: x to the right as one faces the window (the left wall stands at LEFT), z from the window wall into
   the room, y up from the floor. The window looks out north-north-east (22.4°: Tower 2's face on the map, data/site.py);
   `FRAME` (view.json) carries the room to the world and back. A heading inside is the room's: 0 looks out of the
   window, 90 at the right wall. */
export const W = 3.2, H = 2.52, WALL = 0.2, E = 1.52;
/* the left wall's face: the zero of x lies a hand's breadth inside the wall, where that was first thought to stand (the room is 3.07 m wide) */
export const LEFT = 0.13;
/* the room ends at the kitchenette's wall (DK); a corridor along the right wall goes on to the door out (DD), under the same ceiling (IMG_4523 and
   IMG_4824 solved at once: sixty points and edges of the two, nearly all within 3 pixels) */
export const DK = 5.375, DD = 6.86;
export const CORR = { x0: 2.154, h: H };                                     // its left wall (the bathroom's)
/* the corner by the window: a column in the left wall, the beam along the left wall's head, a box where it ends that
   stands out into the room over the column, the soffit across the window wall (IMG_4526, IMG_4527, IMG_4539) */
export const COL = { x1: 0.332, x0: 0.365, z1: 0.68 };
export const BEAM = { x1: 0.315, y0: 2.31 };
export const BOX = { x1: 0.632, z0: 0.469, z1: 0.919 };
export const SOFFIT = { x0: 0.3, z1: 0.469, y0: 2.112 };
/* the window: two tall lights over one low one across the whole width (the transom at 0.89 m), its head under the soffit;
   aluminium, the left upper light the one that opens (its latch). The edges of its panes solved from IMG_4537, IMG_4538 and
   IMG_4539 at once: they agree to a centimetre */
export const WIN = { x0: 1.577, x1: 2.756, y0: 0.298, y1: 2.109, transom: 0.893, mid: 2.166, frame: 0.045 };
/* the window air conditioner (a Kolin, two dials) in the wall left of the window, under the soffit; its socket below */
export const AC = { x0: 0.433, x1: 1.101, y0: 1.689, y1: 2.104 };
export const OUTLET = [1.068, 1.397];
/* the socket over the worktop's end by the wardrobe (IMG_4527): how high, how far from the window */
export const COOK_OUTLET = [1.0995, 3.3645];
export const SWITCH = [0.875, 1.303];                                       // on the left wall just past the column: z, y
/* the beige curtains on a chrome rod from the air conditioner to the right wall, gathered at both sides of the window:
   for each, where it hangs from (x0…x1 at the rod) and how far it spreads at the floor */
export const ROD = { x0: 1.105, x1: W - 0.017, y: 2.055, z: 0.055 };
/** his washing on the rod: where each hanger's hook sits, how far it is turned (IMG_5050, IMG_5056: a hanger is wider than the rod is far from the panes; data/cloth/scenes.py: HOOK) */
export const WASHING = { tee: { x: 1.762, ry: -47 }, shorts: { x: 1.732, ry: -47 }, a: { x: 2.05, ry: -42 }, b: { x: 2.19, ry: -43 }, spare: { x: 2.166, ry: -41 } };
export const CURTAINS = [{ top: [1.4, 1.567], foot: [1.252, 1.675] }, { top: [2.785, 2.925], foot: [2.625, 2.938] }];
/* the lamp of six woven shades: its middle, how far under the ceiling its bars lie, and where the foot of each shade hangs (dx, y, dz; long arm
   and short arm by turns, from the one nearest the kitchenette round by the bed) — each solved from the five pictures that have it, IMG_4824
   from right under it, to 2 pixels: it hangs a little crooked; the round light near the kitchenette, the smoke alarm between the two */
export const LAMP = [1.643, 1.47], LAMP_Y = 0.112, SHADES = [[0.05, 2.232, 0.271], [-0.14, 2.233, 0.15], [-0.258, 2.236, -0.074], [-0.038, 2.238, -0.198], [0.206, 2.227, -0.176], [0.185, 2.228, 0.054]];
export const ALARM = [1.642, 3.356];
export const FLUSH = [1.649, 4.183];
/* the bed: its head towards the left wall (no headboard), its foot towards the right wall, a 1.37 × 1.9 m mattress (a double) on
   a quilted cream base with a pull-out bed under it; between it and the wardrobe a black folding chair stands folded
   (furniture.js); the narrow shelf and his suitcase between the bed and the window */
export const BED = { x0: 0.18, x1: 2.082, z0: 0.695, z1: 2.076, base: 0.322, top: 0.532 };
export const SHELF = { x: 0.521, z: 0.184, w: 0.31, d: 0.146, h: 0.925, mid: 0.697, turn: -57.2 };
export const CASE = { x0: 0.736, x1: 1.222, z0: 0.045, z1: 0.31, h: 0.83 };
/* along the left wall after the bed: the dark wardrobe (two doors over two drawers), then the kitchenette's return */
/* (its doors' and drawers' joints, and the very lines of its wood, measured with IMG_4521 to IMG_4527 put straight and laid on one another: they agree to a millimetre; it stands
   a hand's breadth less than that off the wall) */
export const WARDROBE = { x0: 0.166, x1: 0.598, z0: 2.5, z1: 3.284, h: 1.785, drawers: [0.119, 0.3525, 0.587] };
/* the kitchenette in an L (IMG_4523): base cupboards under a black top back along the left wall from the corner
   (`retX` deep, from z `ret`), a cupboard on the corner with its doors on the slant (from `slant[0]` on the return's
   front to `slant[1]` on the end run's), one more along the end wall to `run`; the little dark grey fridge after it,
   the microwave in an open shelf over the fridge; wall cupboards over the end wall (`upper`: bottom, top; `doors`: where
   one door meets the next), across the corner on the slant, and along the left wall as far as `leftUpper`, the last of
   them over the hood; the black board of a table leaf on hinges at the counter's end, hanging or put up */
export const KITCHEN = { wall: LEFT, top: 0.86, depth: 0.663, retX: 0.742, ret: 3.304, slant: [4.343, 1.139], run: 1.647, kick: 0.123, drawer: 0.648, panel: 3.74, upper: [1.506, 2.157], upperD: 0.337, upperX: 0.4, leftUpper: 3.891, leftSplit: 4.533, hoodDoors: 4.14, hood: [1.555, 2.181], cornerUpper: [4.955, 0.692], doors: [0.692, 1.135, 1.594, 2.123],
  fridge: { x0: 1.686, x1: 2.145, d: 0.598, h: 0.83 }, leaf: [3.268, 3.716], cook: [3.574, 3.94] };
/* the corridor's end: the door out (hinged on its right; `ajar`: how far it stood open the evening he came), the bathroom's door on its left wall (in no picture: GUESSED,
   behind the braided mat IMG_4523 shows on the floor there) */
export const DOOR = { x0: 2.205, x1: 3.117, h: 2.107, ajar: 20.5 };
export const BATH = { z0: 5.53, z1: 6.23, h: 2.07 };
export const MAT = { x0: 2.166, x1: 2.445, z0: 5.61, z1: 6.08 };
/* the right wall, from the window: the black stand in the corner behind the curtain; the low white desk (0.6 m) under
   the television on its arm; the white plastic chair pushed under the oval table's end; the oval table he worked at,
   the bin under it; the black folding chair at the table; the black chair by the wardrobe (`h`: where a chair faces) */
export const STAND = { x0: 2.955, x1: 3.186, z0: 0.03, z1: 0.32, h: 0.829 };
export const DESK = { x0: 2.757, x1: 3.176, z0: 0.775, z1: 2.03, h: 0.613, turn: 1.35 };
export const TV = { x: 3.073, z: 1.37, y: 1.124, w: 0.77, h: 0.434, turn: 1.38, tilt: -0.65 };
export const TABLE = { x0: 2.592, x1: 3.192, z0: 2.661, z1: 3.589, h: 0.768, sag: 0.236 };
export const FOLD = { x: 2.198, z: 3.089, h: 95 };
export const MONO = { x: 2.919, z: 2.704, h: 190.7 };
export const CHAIR = { x: 1.209, z: 3.129, h: 209.6 };
export const BIN = [2.988, 2.995];

/* where the walker may stand (short of the door, which stands ajar at night: the way out is the bright dot on it) */
export const BOUNDS = { x0: LEFT + 0.2, x1: W - 0.2, z0: 0.22, z1: DD - 0.52 };
export const ROOMS = [{ x0: LEFT, x1: W, z0: 0, z1: DK }, { x0: CORR.x0, x1: W, z0: DK, z1: DD }];
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [2.76, E, 5.6, 342, -6] },
  'cua-so': { name: 'Cửa sổ', pose: [2.3, E, 0.95, 350, -5] },
  'giuong': { name: 'Giường', pose: [1.72, E, 2.6, 306, -22] },
  'ban': { name: 'Bàn làm việc', pose: [1.72, 1.34, 2.55, 118, -24] },
  'tivi': { name: 'Tivi', pose: [1.6, E, 2.45, 55, -12] },
  'bep': { name: 'Bếp', pose: [2.3, E, 0.85, 183, -12] },
};
