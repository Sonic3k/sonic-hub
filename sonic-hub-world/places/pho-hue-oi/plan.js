/* Phở Huế Ơi, 4051 Inglewood Ave #101, Redondo Beach: the dining room in numbers. Metres; x east, z south, y up — the
   WORLD's axes (no turning), so that the glass looks south over the lot as the building's does and the sun comes in
   as it did. The origin is the inside north-west corner of the dining room; WORLD says where that is in South Bay.

   What each number rests on is said beside it:
     [photo]  his pictures of 14/8/2021, 14:36–14:40 (album usa/2021.08.14-dynosaur-pho-hue-oi, IMG_7750…7781), all taken
              from one table: the wall of old planks with the name on it, the red bench, the tables, what stands on
              them, the south glass and what is seen through it;
     [map]    OpenStreetMap (© its contributors, ODbL): the building's outline (way 307097966) and the five units
              named along its south face (101 is the west end one);
     [sv]     Street View of March 2022 from the lot, looked at (not kept) by the conductor: the arcade, the glass,
              the door (BOARD, 29/11 03:50);
     [sat]    satellite pictures of 29/11/2026, looked at: the walk, the stalls, the islands of the lot;
     [flyer]  the centre's leasing flyer (text only): unit 4051-1, Pho Hue Oi, 1,314 sq ft;
     [guess]  nothing shows it yet. EVIDENCE.md keeps the list, and cards.js tells the visitor. */

/* ── the unit in the world ──
   [map] The building: x 3053.6…3093.0, z 3184.4…3203.5, one storey; five units along its south face, 101 the west end
   one. [sv] Street View of 3/2022 from the lot (the conductor's survey, BOARD 29/11 03:50): the row's front is an
   ARCADE — its piers stand on the line z ≈ 3203.3 and the shops' glass is set back about 2.4 m under it, on z ≈ 3200.9;
   the unit's glass runs from x ≈ 3055.1 to the party wall at x ≈ 3062.9. [flyer] The centre's leasing flyer gives the
   unit as 1,314 sq ft (122 m²): 9.35 m wide to the party wall's middle, that is some 13 m from the glass back, so the
   unit's back wall stands near z 3187.9 and not at the building's north face. */
export const UNIT = { x0: 3053.6, x1: 3063.0, z0: 3187.85, z1: 3200.9 };
export const GLASS_Z = 3200.90;                // [sv] the storefront's glass, world z
export const ROOM = {
  w: 9.10,            // [map][sv] the end wall's inside face (x 3053.80) to the planks on the party wall (x 3062.90)
  d: 8.30,            // [sv] the glass's inside face (z 3200.85) back to [guess] the partition of the kitchen at z 3192.55: the kitchen, the
                      //   toilets and the store behind it take the 4.7 m left of the unit's 13 m [flyer]
  h: 3.30,            // [guess] the planks run past 2.6 m in every picture; no picture shows the ceiling
};
/** where the room's origin (its inside north-west corner) stands in the world (the South Bay world's metres) */
export const WORLD = { x: 3053.80, z: GLASS_Z - 0.05 - ROOM.d };
const W = ROOM.w, D = ROOM.d;
/** local → world, for what others build against (the door, the room) */
export const toWorld = (x, z) => [+(WORLD.x + x).toFixed(2), +(WORLD.z + z).toFixed(2)];

/* ── the south front: aluminium storefront, dark bronze [sv][photo] ──
   From the west [sv]: a stretch of wall behind the corner pier (to x 3055.1), a narrow light 0.4 m, a light 1.4 m
   (menus taped inside), THE DOOR — one glass leaf about 0.9 m, its middle at x ≈ 3057.3 — then lights of 1.4, 1.3 and
   1.6 m to the planks. Each measure ±0.3 m: the door's middle is kept as measured (x 3057.35) and the lights either
   side of it scaled to fill what is left. [photo] 7779, 7780: the glass comes down to a low kerb, a bar crosses the
   panes just below a seated eye, a transom bar at door-head height; the two eastmost lights are fixed glass. */
const MULL = 0.055, DOOR_MID = 3057.35 - 3053.80, LEAF = 0.90, GLASS_X0 = 3055.10 - 3053.80;
const fill = (a, b, ws) => { const n = ws.length, k = (b - a - (n + 1) * MULL) / ws.reduce((s, w) => s + w, 0), out = []; let x = a + MULL; for (const w of ws) { out.push([+x.toFixed(3), +(x + w * k).toFixed(3)]); x += w * k + MULL; } return out; };
const D0 = DOOR_MID - LEAF / 2 - MULL, D1 = DOOR_MID + LEAF / 2 + MULL;      // the door's frame, jambs included
export const FRONT = {
  sill: 0.10,         // [photo] the sunlit walk shows under the lowest bar (7779, 7780)
  rail: 0.92,         // [photo] 7779: the bar lies 2–4° under the far shop's sign as he sits
  transom: 2.13,      // [sv] a bar at door-head height
  head: 2.72,         // [sv] glass from the floor to about 2.7 m
  mull: MULL, deep: 0.11,
  x0: GLASS_X0,       // [sv] west of it: the wall behind the corner pier
  /* the fixed lights, west to east [sv] */
  lights: [...fill(GLASS_X0, D0 + MULL, [0.4, 1.4]), ...fill(D1 - MULL, W, [1.4, 1.3, 1.6])],
  menus: 1,           // [sv] which light has the menus taped inside (the 1.4 m one west of the door)
};
export const DOOR = { x0: D0 + MULL, x1: D1 - MULL, x: DOOR_MID, head: FRONT.transom, hinge: 'w' };   // [sv] one leaf; [guess] hung on its west side, pull on the east
/** the door in the world, for the site outside (`hueoi`) and the world's list of doors */
export const DOOR_WORLD = { x: WORLD.x + DOOR_MID, z: GLASS_Z, out: [WORLD.x + DOOR_MID, 3202.2, 180] };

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
  ...row(EX, [BENCH.z0 - GAP - TABLE.l], { both: true }),
  /* [guess] the floor: two more rows running the same way, and tables for two against the west wall. The way from the
     door (x 3.1…4.0) to the counter is kept clear, and a walk along the glass. */
  ...row(5.05, [2.45, 3.92, 5.39], { both: true }),
  ...row(2.35, [2.45, 3.92, 5.39], { both: true }),
  ...row(0.06, [2.60, 4.20, 5.80], { two: true }),                          // (turned: 0.76 out from the wall, a chair at either end)
];
export const TWO = { w: 0.76, l: 0.61 };

/* ── the north end [guess]: the counter, the kitchen's pass and door, the way to the toilets ── */
export const COUNTER = { x0: 0.50, x1: 3.90, z0: 0.95, z1: 1.65, h: 1.07, back: { z1: 0.62, h: 0.90 } };
export const PASS = { x0: 4.60, x1: 6.20, y0: 1.05, y1: 1.78 };
export const KITCHEN_DOOR = { x0: 6.45, x1: 7.35, h: 2.10 };
export const TOILETS = { x0: 7.80, x1: 8.95, h: 2.20, deep: 3.2 };
export const BOARDS = { x0: 0.55, x1: 3.85, y0: 2.02, y1: 2.72 };          // the menu over the back counter

/* ── light ── [guess] a dark ceiling with small lamps hung over the tables of the east row and over the counter */
export const PENDANTS = { y: 2.15, east: [2.44, 4.20, 5.42, 7.14].map(z => [EX + TABLE.w / 2, z]), counter: [1.2, 2.2, 3.2].map(x => [x, 1.30]) };

/* ── outside, as the glass shows it (local metres; world = local + WORLD) ── */
const L = z => +(z - WORLD.z).toFixed(2), LX = x => +(x - WORLD.x).toFixed(2);
export const OUT = {
  arcade: L(3203.3),                           // [sv] the piers' line and the arcade's edge
  lot: L(3204.7),                              // [sat] the walk ends and the stalls begin (nose-in to the building)
  soffit: 3.0,                                 // [sv] the band of teal glass tile on the arcade's face runs y 3.0…3.6: the soffit is under it
  band: [3.0, 3.6],
  /* [sv] the piers on the arcade's line: the corner one (split-face block 1.5 m high, a pale panel above), the one
     between this unit and the next (block), 1.8 m wide. [photo] 7779 (26 mm lens): with the mullion at x 3061.0 and
     the party wall's frame as the measure (they stand 29.8° apart from his seat, as the plan has them), the pier's
     west edge stands 8.8° east of south from his seat, at x ≈ 3061.9: the survey's 3060.1…3061.9 has the pier on the
     wrong side of that edge, so it stands on the party line, 3061.9…3063.7. [guess] The third stands by the same
     reasoning on the next party line, of units 102 and 103 (x 3068.4, the site's): 3067.5…3069.3 */
  piers: [{ x0: LX(3053.3), x1: LX(3054.9), corner: true }, { x0: LX(3061.9), x1: LX(3063.7) }, { x0: LX(3067.5), x1: LX(3069.3) }],
  pierDeep: 0.6,
  /* [photo] two red umbrellas, shut, nearer than the pier and before its east part: 12–25° east of south from his
     seat (7779, 7780); [sv] 3/2022: they leaned at the pier east of the unit */
  umbrellas: [[LX(3062.25), L(3202.3)], [LX(3062.9), L(3202.45)]],
  /* [sat] the lot: a row of stalls nose-in to the walk, an aisle, islands with trees, more stalls */
  stalls: { z0: L(3204.7), z1: L(3210.1), x0: LX(3054.0), w: 2.73, n: 14 },
  aisle: [L(3210.1), L(3217.5)],
  islands: [[LX(3053), L(3212), LX(3058), L(3220.5), 'tree'], [LX(3068), L(3218), LX(3076), L(3220), 'lamp']],
  rows2: [{ x0: LX(3065), x1: LX(3077), z0: L(3220), z1: L(3228) }, { x0: LX(3051.5), x1: LX(3056), z0: L(3220), z1: L(3234), along: 'z' }],
  /* [photo] the pet shop across the lot (its name read in 7779); [map][sat] its front at z ≈ 3272, x 3055…3077, the
     supermarket's long front west of it */
  shop: { z: L(3272), x0: LX(3055), x1: LX(3077), h: 6.5, word: 'PETCO' },
  /* [sv] west of the unit: a walk along its end wall under a red awning, a planted island with a hedge and a tree */
  west: { walk: [LX(3051.7), LX(3053.6)], awning: [L(3191.4), L(3197.9)], island: [LX(3046), LX(3051.2), L(3196), L(3206)] },
};

/* ── where to stand ── poses are [x, y, z, heading (degrees clockwise from north), pitch]. `sit`: a seated view, taken
   from a chair (he stands beside it when he walks off) */
const EYE = 1.52, SIT = 1.18;
export const HIS_SEAT = { x: EX - 0.40, z: D - 3.30 };   // [photo] his chair: west of the two tables pushed together, the sign straight ahead
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [DOOR.x, EYE, D - 0.95, 24, -4] },
  'ban': { name: 'Bàn anh ngồi', pose: [HIS_SEAT.x, 1.30, HIS_SEAT.z, 90, -5], sit: true },               // [photo] 7751 (taken with the ultra-wide lens, 14 mm: FOV=81 to stand a render beside it), the phone held up a little
  'cua-kinh': { name: 'Nhìn ra bãi xe', pose: [HIS_SEAT.x, SIT, HIS_SEAT.z, 184, 0], sit: true },               // [photo] 7779 (26 mm: FOV=49.5): the mullion at x 3061.0 lies 3.3° left of the middle
  'tuong-go': { name: 'Tường gỗ', pose: [6.45, EYE, D - 3.3, 90, 3] },
  'quay': { name: 'Quầy', pose: [1.42, EYE, 3.7, 10, 1] },
  'ca-phong': { name: 'Cả phòng', pose: [1.05, EYE, 1.95, 136, -8] },
};

/** the rooms as rectangles on the ground, for the card on the list of places */
export const PLAN = [
  { x0: 0, z0: 0, x1: W, z1: D },
  { x0: 0, z0: -(WORLD.z - UNIT.z0), x1: W, z1: 0 },
];
