/* Phở Huế Ơi, 4051 Inglewood Ave #101, Redondo Beach: the dining room in numbers. Metres; x east, z south, y up — the
   WORLD's axes (no turning), so that the glass looks south over the lot as the building's does and the sun comes in
   as it did. The origin is the inside north-west corner of the dining room; WORLD says where that is in South Bay.

   What each number rests on is said beside it:
     [photo]  his pictures of 14/8/2021, 14:36–14:40 (album usa/2021.08.14-dynosaur-pho-hue-oi, IMG_7750…7781), all taken
              from one table: the wall of old planks with the name on it, the red bench, the tables, what stands on
              them, the south glass and what is seen through it;
     [map]    OpenStreetMap (© its contributors, ODbL): the building's outline (way 307097966) and the five units
              named along its south face (101 is the west end one);
     [guess]  nothing shows it yet. EVIDENCE.md keeps the list, and cards.js tells the visitor. */

/* ── the unit in the world [map] ──
   The building: x 3053.6…3093.0, z 3184.4…3203.5 (south face), 39.4 × 19.1 m, one storey. The south face steps out
   0.9 m between x 3068.7 and 3078.1: the middle unit's front (103). The two units either side of it share what is
   left evenly; the map's point for 101 (3058.3) is the very middle of x 3053.6…3063.0. So: unit 101 = that stretch,
   9.4 m wide, the full depth of the building. Walls: 0.2 m outside, the party wall's half 0.1 m. */
export const UNIT = { x0: 3053.6, x1: 3063.0, z0: 3184.4, z1: 3203.5 };
export const ROOM = {
  w: 9.10,            // [map] west wall's inside face to the planks of the east wall
  d: 10.80,           // [guess] from the kitchen's partition to the glass: about 1,050 sq ft of dining room, the kitchen and back rooms in the 8 m behind
  h: 3.30,            // [guess] the planks run past 2.6 m in every picture; no picture shows the ceiling
};
/** where the room's origin stands in the world (the South Bay world's metres) */
export const WORLD = { x: UNIT.x0 + 0.20, z: UNIT.z1 - 0.15 - ROOM.d };
const W = ROOM.w, D = ROOM.d;

/* ── the south front: aluminium storefront, dark bronze ── */
export const FRONT = {
  sill: 0.10,         // [photo] the glass comes down to a low kerb: the sunlit walk shows under the rail (7779, 7780)
  rail: 0.92,         // [photo] a bar across the panes just below a seated eye, a hand thick (7779: it lies 2–4° under the far shop's sign)
  transom: 2.13,      // [guess] a second bar at door-head height
  head: 2.75,         // [guess]
  bay: 1.70,          // [photo] 7779: mullions straight ahead of his chair and about 1.7 m west of that
  mull: 0.055, deep: 0.11,
  /* the bays, from the east wall westwards; [photo] the first two are fixed glass, [guess] the rest and which holds the door */
  bays: [[W - 1.70, W], [W - 3.40, W - 1.70], [W - 5.10, W - 3.40], [W - 6.80, W - 5.10], [W - 8.50, W - 6.80]],
  door: 2,            // [guess] the pair of leaves stands in the middle bay
  pier: [0, W - 8.50],                         // [guess] plain wall at the west corner
};
export const DOOR = { x0: FRONT.bays[FRONT.door][0], x1: FRONT.bays[FRONT.door][1], get x() { return (this.x0 + this.x1) / 2; }, head: FRONT.transom };

/* ── the east wall: old barn planks from the bench's cap to the ceiling, the whole length [photo] ── */
export const PLANKS = { row: 0.13 };           // [photo] six rows and a bit between the cap and the letters' feet (7756, a head's height as the measure)
/* the long red bench [photo]: from the glass northwards; its north end, a dark wood panel, is in 7751 at the left */
export const BENCH = {
  z0: D - 5.00, z1: D - 0.10,                  // [photo] the end panel stands about 1.8 m north of his chair, his chair about 3.2 m from the glass
  depth: 0.60, seat: 0.46, seatDeep: 0.48,
  backFoot: 0.54, backTop: 0.96,               // [photo] a dark gap under the back cushions (7765)
  cap: 1.07, capDeep: 0.15,                    // [photo] the black ledge the planks begin on
  cushion: 1.22,                               // [photo] a seam between back cushions about every table's length
};
/* the name on the planks [photo]: red letters standing a finger off the wall; here plain words in a plain face, and
   the drawing of a building that hangs over them is left out (no logo is drawn anywhere in Nơi chốn) */
export const SIGN = { z: D - 3.30, y0: 1.89, letter: 0.20, width: 1.60, text: 'PHO HUE OI' };   // [photo] 7756 (26 mm, a head as the measure): the word 1.5–1.6 m wide and eight times as wide as its letters are tall, their feet 0.82 m over the cap

/* ── tables ── [photo] grey-brown wood-grain laminate four-tops, 30 × 48 in, set in rows along the bench so that two
   push together (his party's two did: the seam is in 7750 and 7751); black metal ladder-back chairs with black seats */
export const TABLE = { w: 0.76, l: 1.22, h: 0.75 };
export const CHAIR = { w: 0.42, d: 0.44, seat: 0.46, back: 0.87 };
const row = (x, zs, o = {}) => zs.map((z, i) => ({ x, z, ...o, n: i }));
const GAP = 0.25;
/* the east row: x of the table's west edge; z of each table's north end. [photo]: the window table, then his two
   pushed together (the sign is over their middle). [guess]: the two north of the bench's end, with chairs both sides
   (7751 shows two such chairs against the planks just past the end panel). */
const EX = W - BENCH.depth - 0.05 - TABLE.w;   // the table's edge 5 cm in front of the seat's
export const HIS = { z0: D - 4.71, z1: D - 2.27 };   // his party's two tables, pushed together
export const TABLES = [
  ...row(EX, [D - 1.77], { bench: true, id: 'cua-so' }),
  ...row(EX, [D - 3.49, D - 4.71], { bench: true, his: true }),
  ...row(EX, [BENCH.z0 - GAP - TABLE.l, BENCH.z0 - 2 * GAP - 2 * TABLE.l], { both: true }),
  /* [guess] the floor: two more rows running the same way, and tables for two against the west wall */
  ...row(5.05, [2.75, 4.22, 5.69, 7.16], { both: true }),                 // (the fifth, in front of the door, is left out)
  ...row(2.55, [2.75, 4.22, 5.69, 7.16, 8.63], { both: true }),
  ...row(0.06, [3.30, 5.00, 6.70, 8.40], { two: true }),                  // (turned: 0.76 out from the wall, a chair at either end)
];
export const TWO = { w: 0.76, l: 0.61 };

/* ── the north end [guess]: the counter, the kitchen's pass and door, the way to the toilets ── */
export const COUNTER = { x0: 0.50, x1: 3.90, z0: 0.95, z1: 1.65, h: 1.07, back: { z1: 0.62, h: 0.90 } };
export const PASS = { x0: 4.60, x1: 6.20, y0: 1.05, y1: 1.78 };
export const KITCHEN_DOOR = { x0: 6.45, x1: 7.35, h: 2.10 };
export const TOILETS = { x0: 7.80, x1: 8.95, h: 2.20, deep: 3.2 };
export const BOARDS = { x0: 0.55, x1: 3.85, y0: 2.02, y1: 2.72 };          // the menu over the back counter

/* ── light ── [guess] a dark ceiling with small lamps hung over the tables of the east row and over the counter */
export const PENDANTS = { y: 2.15, east: [3.47, 4.94, 6.70, 7.92, 9.64].map(z => [EX + TABLE.w / 2, z]), counter: [1.2, 2.2, 3.2].map(x => [x, 1.30]) };

/* ── outside, as the glass shows it ── */
export const OUT = {
  walk: 2.75,                                  // [map] the lot's edge lies 2.6 m south of the building's face
  roof: 3.35,                                  // [guess] the arcade's soffit
  piers: [W - 0.45, -0.35].map(x => [x, D + 2.40]),   // [photo] one, stone-faced: 15° right of where the planks meet the glass, seen from his chair (7779), so about 0.45 m west of the party wall's line; [guess] how far out it stands, and its fellow at the west corner
  pier: 0.75,
  umbrellas: [[W - 0.50, D + 0.70], [W + 0.25, D + 1.30]],     // [photo] two red umbrellas, shut, nearer than the pier and overlapping its east half (7779, 7780): just outside the east pane
  shop: { z: D + 72.5, x0: -2, x1: 22, h: 6.5, word: 'PETCO' },   // [photo] the pet shop across the lot (its name read in 7779); [map] the building 72 m south
};

/* ── where to stand ── poses are [x, y, z, heading (degrees clockwise from north), pitch] */
const EYE = 1.52, SIT = 1.18;
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [DOOR.x, EYE, D - 1.15, 22, -4] },
  'ban': { name: 'Bàn anh ngồi', pose: [EX - 0.34, SIT, D - 3.30, 90, 2] },
  'cua-kinh': { name: 'Nhìn ra bãi xe', pose: [EX - 0.34, SIT, D - 3.30, 172, 0] },
  'tuong-go': { name: 'Tường gỗ', pose: [5.4, EYE, D - 3.6, 90, 3] },
  'quay': { name: 'Quầy', pose: [1.72, EYE, 3.45, 6, 1] },
  'ca-phong': { name: 'Cả phòng', pose: [0.95, EYE, 2.2, 132, -8] },
};
/** his chair: on the west side of the two tables pushed together, the sign straight ahead [photo] */
export const HIS_SEAT = { x: EX - 0.34, z: D - 3.30 };

/** the rooms as rectangles on the ground, for the card on the list of places */
export const PLAN = [
  { x0: 0, z0: 0, x1: W, z1: D },
  { x0: 0, z0: -(UNIT.z1 - 0.15 - D - UNIT.z0), x1: W, z1: 0 },
];
