/* His flat at 20606 Anza Ave, Torrance (number 19 on its door), about September 2019 to 30 March 2022 — a townhouse on
   two floors in "Anza Townhomes" (1963, 26 units round a court with a pool). Nothing here was ever measured: every
   number is worked out from his photographs and from the building's outline on the map, and says which.
   EVIDENCE.md tells the story picture by picture.

   Metres. x runs east, z south, y up — the world's own axes, so that the place stands in the South Bay world unturned.
   The origin is the flat's north-west inside corner on the ground floor: x 0 is the inside of the west party wall,
   z 0 the inside of the front (north) wall, which looks on the pool court; y 0 the ground floor, UP the upper one.

   Where the flat stands in the building (world metres of places/south-bay): the SW block of the ring, x 3044.8…3068.6,
   z 8835.7…8845.8 on the map (way 442655781). That it is this block is from the pictures (the pool court seen through
   the front door, the sun on the back door's blinds); WHICH of the block's four units is GUESSED — the second from
   the west. WORLD puts the origin there. */
export const WORLD = { x: 3050.85, z: 8835.85, unit: 'the second of four from the west — GUESSED', door: [3056.05, 8835.7] };

/* The box. Width: the block is 23.8 m long on the map and its roof and doors (his pictures of 24/3/2020 and 31/3/2022)
   give four units → 5.95 m from party wall to party wall, 5.75 m clear. Depth: the block is 10.1 m deep → 9.80 m clear.
   Storey: a full flight of 14 risers (the treads counted on his pictures from the top of the stairs: 13) of 7⅝ in →
   2.70 m floor to floor; ceilings 2.44 m (8 ft: what such a house of 1963 has; not measurable from the pictures to
   better than 10 cm). */
export const W = 5.75, D = 9.80, H = 2.44, UP = 2.70, TOP = UP + H, WALL = 0.14, PART = 0.10, PARTY = 0.20;   // PARTY: the wall between two units

/* ── ground floor ── */
export const FRONT = {                      // the north wall, as seen in IMG_0363, IMG_0365, IMG_0369 (5/2/2022) and from outside in IMG_9895 (31/3/2022)
  window: { x0: 1.05, x1: 3.45, y0: 0.90, y1: 2.05, lights: 3 },     // a wide slider of three lights behind vertical blinds; its east edge 1.3 m short of the door (outside: lantern, bell and a bush stand between)
  door: { x0: 4.75, x1: 5.66, y1: 2.03 },                             // 36 in; hinges east (brass knob and deadbolt on its west side inside, IMG_0317), swings in against the east wall
  chime: [4.42, 2.16], switch: [4.55, 1.22],                          // the chime's box over the switch, west of the door (IMG_0365)
};
/* The stair: a straight flight along the east wall, its foot a metre and a quarter inside the door, rising south
   (IMG_0333 from the side, IMG_0315–0317 from the top, IMG_0361 from the foot). Treads wrapped in grey carpet on white
   steel stringers, no risers; a white rail with thin square balusters on its room side. */
export const STAIR = { x0: 4.85, x1: W, z0: 1.25, n: 14, going: 0.255, rise: UP / 14, rail: 0.90 };
STAIR.z1 = STAIR.z0 + (STAIR.n - 1) * STAIR.going;                    // 4.565: where the upper floor begins
/** the height of the stair under a foot at z (0 before its first riser, UP beyond its last) */
export const stairY = z => (z < STAIR.z0 ? 0 : z >= STAIR.z1 ? UP : (Math.floor((z - STAIR.z0) / STAIR.going) + 1) * STAIR.rise);

/* South of the stair's head a closed block stands on the east side: its west face is the wall the television stood
   against (IMG_0334, IMG_7488) and has a door with a white casing south of that (IMG_8986, IMG_9210, IMG_9279: a small
   room lit yellow). What the room is — a lavatory under the upper landing, by its place and its light — is GUESSED,
   and its inside is not built: the door stays shut. */
export const BLOCK = { x0: 3.45, x1: W, z0: 4.05, z1: 7.30, door: { z0: 6.05, z1: 6.85, y1: 2.03 } };
/* Wood-look planks in the living room; white tiles of a foot from the block's door southward (IMG_0332, IMG_8986). */
export const TILE_Z = 6.05;
/* The kitchen, open to the dining area on its west (IMG_9279, IMG_9224, IMG_9228 from the dining table; IMG_8986 from
   the living room): grey flat-panelled cabinets with bar pulls under a soffit, a black range with a steel microwave
   over it on the north run, a white refrigerator east of it. The south run and the sink are GUESSED. */
export const KITCHEN = { x0: 3.45, x1: W, z0: 7.30, z1: D, depth: 0.62, counter: 0.92, upper: [1.42, 2.14], soffit: 2.14 };
/* The dining area: a sliding glass door to the south behind vertical blinds, white grid on its east leaf (IMG_8986),
   a ceiling fan with a light, a clock on the west wall, a low dark bench along it (IMG_8986, IMG_8989, IMG_0332). */
export const SLIDER = { x0: 1.10, x1: 2.90, y1: 2.03 };
export const FAN = [1.75, 8.10];

/* ── upper floor ── */
/* The landing at the stair's head, and the strip of floor beside the stair's upper half (IMG_0316, IMG_0317): a door
   at the strip's north end leads to the front bedroom, which was not his: its door is shut here and its inside not
   built. */
export const LANDING = { x0: 3.07, x1: W, z0: STAIR.z1, z1: 7.30, strip: { x0: 3.95, x1: STAIR.x0, z0: 2.90 } };
export const FRONT_ROOM_DOOR = { x0: 4.02, x1: 4.78, z: 2.90 };
/* His room, at the back. Measured in December 2026 by one solve over twelve of his photographs together (EVIDENCE.md,
   "His room, solved"): 2.96 m wide, 3.43 m from the window wall to the closet's wall (3.60 before: that was read off the
   piano's wall alone, ±0.3), 2.44 m high; the window 1.76 × 0.87 m, 0.82 m from the east wall, its sill 1.18 m up. The
   scale rests on what he measured himself with his phone on 26/3/2022 (IMG_9802–9806: the desk 1.06 × 0.76 m, the low table 1.19 × 0.80 m)
   and on the piano's 52 white keys (1.222 m). The door is in the east wall at its north end, knob south, hinges north;
   the closet with two white sliding doors in the north wall, 1.79 m of it, 0.43 m from the west wall. */
export const ROOM = {
  x0: 0, x1: 2.97, z0: 6.37, z1: D,
  window: { x0: 0.39, x1: 2.16, y0: 1.18, y1: 2.05 },
  door: { z0: 6.39, z1: 7.15, y1: 2.03 },
  closet: { x0: 0.43, x1: 2.22, z0: 5.60, y1: 2.00, join: 1.35, open: [0.43, 1.075] },   // join: where the two doors meet when shut (IMG_6681); open: the part left open on 12/7/2021 (IMG_7353)
  heater: { z0: 7.94, z1: 8.22, y0: 0.26, y1: 0.74 },                  // the wall heater's louvred front, in the east wall behind the piano
  switch: [7.44, 1.27],                                                // z, y on the east wall
  outlets: { south: [[1.12, 0.32]], east: [[8.62, 0.30]], west: [[8.20, 0.32], [7.78, 0.34]] },   // along the wall, up
  /* the building across the yard: its wall and two windows seen through his (IMG_8697, IMG_8698: two standpoints 0.24 m
     apart, so its distance is ±1 m); x and heights over HIS floor */
  across: { z: 17.6, windows: [[0.88, 2.99], [-2.67, -1.05]], y0: 2.46, y1: 3.28, vent: [2.36, 0.87] },
};
/* The bathroom (IMG_7412, 16/7/2021, from its door looking at the window): the tub with sliding glass doors on the left,
   a vanity with a white tiled top, an oval basin and oak doors on the right, a frosted sliding window over a towel rail
   between them, cream floor tiles. 2.07 m across (tub 0.76 + 0.75 of floor + vanity 0.56). Where the toilet stands
   and the cupboard between the bathroom and his room (the 0.6 m the heater's wall is deep) are GUESSED. */
export const BATH = { x0: 3.68, x1: W, z0: 7.40, z1: D, door: { x0: 3.80, x1: 4.50, y1: 2.03 }, window: { x0: 4.35, x1: 5.30, y0: 1.35, y1: 1.95 }, tub: 0.76, vanity: 0.56 };

/* ── where a walker may stand: the height of the floor under a foot at (x, z) that is at y now ── */
const overWell = (x, z) => x > STAIR.x0 && z < STAIR.z1;              // the stair's well: open from the entry to the upper ceiling
export function floor(x, z, y) {
  if (overWell(x, z)) return stairY(z);                               // on the flight (or the entry's floor at its foot)
  return y > UP - 0.75 ? UP : 0;                                      // the upper floor for whoever is up there, else the ground floor
}

/* ── the rooms as rectangles on the ground, for the plan on the place's card ── */
export const ROOMS = [
  { x0: 0, z0: 0, x1: STAIR.x0, z1: TILE_Z }, { x0: STAIR.x0, z0: 0, x1: W, z1: BLOCK.z0 }, { x0: BLOCK.x0, z0: BLOCK.z0, x1: W, z1: BLOCK.z1 },
  { x0: 0, z0: TILE_Z, x1: KITCHEN.x0, z1: D }, { x0: KITCHEN.x0, z0: KITCHEN.z0, x1: W, z1: D },
];

/* ── the views (a key is also the page's #address) and the dots ── */
const E = 1.52;
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [4.95, E, 0.75, 212, -6] },
  'phong-khach': { name: 'Phòng khách', pose: [1.1, E, 4.6, 40, -4] },
  'ban-an': { name: 'Bàn ăn', pose: [1.0, E, 6.4, 165, -8] },
  'bep': { name: 'Bếp', pose: [3.6, E, 8.7, 55, -8] },
  'cau-thang': { name: 'Cầu thang', pose: [5.3, UP + E, 4.9, 358, -24] },
  'phong-toi': { name: 'Phòng của tôi', pose: [1.05, UP + E, 6.8, 140, -8] },
  'dan-piano': { name: 'Đàn piano', pose: [1.6, UP + E, 8.45, 78, -20] },
  'nha-tam': { name: 'Nhà tắm', pose: [4.3, UP + E, 7.75, 176, -10] },
};
