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
export const W = 5.75, D = 9.80, H = 2.44, UP = 2.70, TOP = UP + H, WALL = 0.14, PART = 0.10;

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
   at the strip's north end leads to the front bedroom — in February 2022 the room of the family staying, with their
   children's things; its door is shut here and its inside not built. */
export const LANDING = { x0: 3.07, x1: W, z0: STAIR.z1, z1: 7.30, strip: { x0: 3.95, x1: STAIR.x0, z0: 2.90 } };
export const FRONT_ROOM_DOOR = { x0: 4.02, x1: 4.78, z: 2.90 };
/* His room, at the back (the pictures of 25/4/2021, 23/5/2021, 12/7/2021 with his things; the emptied room on the last
   night, IMG_9882–9886, 31/3/2022, from which its width and its window are taken: the far wall is 1.217 times the
   ceiling's height wide → 2.97 m; the window 1.77 × 0.90 m, its sill 1.13 m up, 0.81 m from the east wall and 0.39 m
   from the west). Its depth is less sure: the piano's wall holds, from the window, the lamp, the piano (1.33 m), a
   light switch and the door → about 3.6 m. A wall heater's louvred front is let into the east wall 1.40…1.69 m from
   the window wall, 0.17…0.74 m up (IMG_9884). The closet with white sliding doors is on the north wall, west of a
   metre of plain wall (IMG_7353, IMG_7355, IMG_6681). */
export const ROOM = {
  x0: 0, x1: 2.97, z0: 6.20, z1: D,
  window: { x0: 0.39, x1: 2.16, y0: 1.13, y1: 2.03 },
  door: { z0: 6.25, z1: 7.01, y1: 2.03 },                             // in the east wall at its north end; knob south, hinges north (IMG_7355)
  closet: { x0: 0.45, x1: 1.95, z0: 5.60, y1: 2.03 },
  heater: { z0: 8.11, z1: 8.40, y0: 0.17, y1: 0.74 },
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
  'cua': { name: 'Cửa vào', pose: [4.95, E, 0.75, 222, -3] },
  'phong-khach': { name: 'Phòng khách', pose: [1.1, E, 4.6, 40, -4] },
  'ban-an': { name: 'Bàn ăn', pose: [1.0, E, 6.4, 165, -8] },
  'bep': { name: 'Bếp', pose: [3.6, E, 8.7, 55, -8] },
  'cau-thang': { name: 'Cầu thang', pose: [5.3, UP + E, 4.9, 358, -24] },
  'phong-toi': { name: 'Phòng của tôi', pose: [0.75, UP + E, 6.75, 132, -8] },
  'dan-piano': { name: 'Đàn piano', pose: [1.55, UP + E, 8.55, 86, -14] },
  'nha-tam': { name: 'Nhà tắm', pose: [4.3, UP + E, 7.75, 176, -10] },
};
