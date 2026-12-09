/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 (October 2020 – March 2021), as numbers: every wall,
   window, door and piece of furniture, in metres. Nothing was measured: the sizes are carried from things of known size
   in his pictures (EVIDENCE.md) — a double bed 1.5 × 1.9 m, a 32-inch television, a door 0.9 × 2.1 m, a window air
   conditioner of the usual 0.66 m — and the usual studio of such a block (some 24 m²).

   The room's own frame: x to the right as one faces the window, z from the window wall into the room, y up from the
   floor. The window looks out north-north-east (22.4°: Tower 2's face on the map, data/site.py); `FRAME` (view.json)
   carries the room to the world and back. A heading inside is the room's: 0 looks out of the window. */
export const W = 3.4, D = 7.0, H = 2.65, WALL = 0.2, E = 1.52;
/* the window: two lights side by side, each a small one under a tall one (the transom 29 % up its height, as his
   picture of 22/11/2020 shows it); its head just under the soffit */
export const WIN = { x0: 1.1, x1: 2.9, y0: 0.55, y1: 2.35, transom: 1.07, mid: 2.0, frame: 0.05 };
/* the soffit across the room over the window, the pier at the left wall by it (his pictures from the door) */
export const BEAM = { z1: 0.55, y0: 2.38 };
export const PIER = { x1: 0.32, z1: 0.62 };
/* the air conditioner in the wall left of the window, the switch under it */
export const AC = { x0: 0.25, x1: 0.91, y0: 1.72, y1: 2.12, depth: 0.26 };
export const SWITCH = [0.62, 1.25];
/* curtains on a rod over the window, gathered at both sides */
export const CURTAIN = { x0: 0.92, x1: 3.1, y: 2.33, z: 0.16, left: [0.92, 1.32], right: [2.7, 3.1] };
/* the bed along the left wall, its head towards the window, the little shelf and his suitcase behind its head */
export const BED = { x0: 0.34, x1: 1.86, z0: 0.72, z1: 2.66, base: 0.42, top: 0.62 };
export const SHELF = { x0: 0.38, x1: 0.8, z0: 0.03, z1: 0.36, h: 0.62 };
export const CASE = { x0: 0.84, x1: 1.32, z0: 0.06, z1: 0.32, h: 0.55 };
/* the right wall: the television on it, the white side table under it, the oval black table he worked at further in */
export const TV = { z: 1.58, y: 1.42, w: 0.74, h: 0.44 };
export const SIDE = { x0: W - 0.42, x1: W - 0.02, z0: 1.24, z1: 1.86, h: 0.62 };
export const TABLE = { x: W - 0.44, z: 3.0, l: 1.16, w: 0.62, h: 0.75 };
export const FOLD = { x: W - 1.02, z: 3.22, seat: 0.46 };            // the black folding chair, facing the table (pulled in to it: the way past the bed's foot stays open)
export const MONO = { x: W - 0.36, z: 2.12, seat: 0.43 };            // the white plastic chair
export const BIN = [W - 0.24, 3.9];
/* the end of the room (IMG_4523, 19/11/2020, from the bed towards the door): the kitchenette in an L — white cupboards
   under a black top along the end wall, its sink, the black little fridge by the door, white cupboards over it with
   the microwave in one, its return along the left wall with a black appliance in it — then the dark wardrobe; the
   door to the corridor at the right end of the end wall, a white door in a short recess. The bathroom is in no picture:
   not built (behind the walls). */
export const WARDROBE = { x1: 0.58, z0: 4.46, z1: 5.44, h: 1.95 };
export const KITCHEN = { x1: 1.86, depth: 0.6, top: 0.88, ret: 5.5, upper: [1.52, 2.2], fridge: [1.86, 2.36, 0.86] };
export const DOOR = { x0: 2.52, x1: 3.32, h: 2.1, recess: 0.6 };
export const LAMP = [W / 2, 2.6];                                       // the rattan lamp of five shades
export const CHAIR = { x: 0.95, z: 4.15 };                             // the black chair by the wardrobe

/* where the walker may stand (the door is shut: the way out is the bright dot on it) */
export const BOUNDS = { x0: 0.2, x1: W - 0.2, z0: 0.22, z1: D - 0.2 };
export const ROOMS = [{ x0: 0, x1: W, z0: 0, z1: D }, { x0: DOOR.x0 - 0.06, x1: W, z0: D, z1: D + DOOR.recess }];
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [(DOOR.x0 + DOOR.x1) / 2, E, D - 0.6, 352, -6] },
  'cua-so': { name: 'Cửa sổ', pose: [WIN.mid, E, 0.95, 0, -6] },
  'giuong': { name: 'Giường', pose: [2.2, E, 4.15, 318, -16] },
  'ban': { name: 'Bàn làm việc', pose: [FOLD.x - 0.5, 1.25, FOLD.z + 0.05, 92, -22] },
  'tivi': { name: 'Tivi', pose: [1.55, E, 2.9, 62, -8] },
};
