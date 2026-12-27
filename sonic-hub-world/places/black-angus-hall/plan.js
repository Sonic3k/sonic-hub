/* The waiting hall of Black Angus Steakhouse, 3405 W Carson St, Torrance, 28/5/2022, 17:34 and 17:42: measured in December 2026 in his two clips of those minutes (EVIDENCE.md). Metres.
   z 0 is the wall of boards behind the host's counter, heading 0 looks at it (−z), +x is the side of the dining room. At 17:34 he stood by the west wall and turned from the counter round to the glass; at 17:42 he sat
   with his back to the glass and looked round once more. Scale: his telephone held at 1.57 m when he stands, as in his other pictures; the counter is then 1.12 m high, the doors 2.1 m, the posters 0.66 × 0.94.
   NOT SEEN: the way in from the street, west and south-west of where he stood. It is left dark. */
export const WEST = -3.72, SOUTH = 7.13, EAST = 1.30, WALL = 3.10, DECK = 4.60;
export const STAND = [-2.86, 1.57, 4.70], SEAT = [-1.28, 1.17, 6.32];
/** on the wall behind the counter: [x0, y0, x1, y1] */
export const RED_DOOR = [-3.106, 0, -2.204, 2.19], CARD = [-2.717, 2.242, -2.409, 2.476], DISC = [-1.44, 1.76, 0.56], BOARD = [-0.751, 1.343, -0.10, 2.14], POSTER = [0.017, 1.30, 0.68, 2.24], RIDER = [0.752, 1.165, 1.635, 2.26];
/** the opening beside it: a passage runs across behind the wall, two red doors in its far wall */
export const GAP = { x0: 1.744, x1: 2.976, top: 2.27, t: 0.22, back: -1.05, doors: [[2.02, 2.90], [3.50, 4.38]] };
/** on the wall beyond the opening */
export const BLUE = [3.55, 0.98, 4.56, 2.12], RED2 = [5.02, 1.02, 6.29, 2.0];
/** on the west wall: [z0, y0, z1, y1] */
export const BIG = [1.45, 1.10, 3.34, 2.41], SMALL = [0.80, 1.18, 1.41, 2.13], BOX = [3.80, 1.39, 4.05, 1.68], SHELF = { z0: 2.75, z1: 4.12, y0: 0.90, y1: 1.06, out: 0.10 };
export const COUNTER = { x0: -2.36, x1: -1.034, z: 1.883, h: 1.13, over: 0.12, left: -3.30 };
/** the two partitions: boards, a broad smooth one, a moulding, a cap; over the south one glass between posts */
export const RAIL = { board: 0.965, mould: 1.122, cap: 1.157, top: 1.24, mid: [1.593, 1.693], head: [2.066, 2.15] };
export const POSTS = { K: 1.40, thin: [0.15, -2.128], big: -0.93, west: -3.30 };
export const COLUMNS = [[1.36, 4.59, 1.24], [-3.66, 4.22, 0]];
export const PODIUM = { x0: 1.24, x1: 1.66, z0: 1.32, z1: 2.21, h: 1.075 };
/** the seats: [x, z, which way he who sits looks, how wide] — two for two against the glass, one for two and two for one against the dining room's partition */
export const SEATS = [[-1.58, 6.58, 0, 1.54], [-0.07, 6.58, 0, 1.40], [0.82, 5.48, 270, 1.42], [0.82, 4.335, 270, 0.87], [0.82, 3.465, 270, 0.87]], DEPTH = 0.92, RAKE = 0.15;      // (their fronts lean in towards the floor)
export const TABLE = { x0: 0.62, x1: 1.28, z0: 6.26, z1: 7.04, h: 0.70 };
export const SOFFIT = { x0: -4.0, x1: -0.86, z0: 4.30, z1: 7.13, y: 3.38, can: [-1.24, 5.87], horn: [-2.48, 6.48], eye: [-2.06, 5.94] };
export const DUCT = [0.356, 3.02, 3.12, 0.41], EXIT = [2.043, 2.996, 2.30], EXIT2 = [-0.61, 2.88, 5.63];
/** small lamps: the pair over the counter, the pair by the opening, the square ones in their row */
export const SPOTS = [[-1.08, 3.04, 2.44], [-0.98, 2.99, 2.30], [1.094, 2.85, 1.428], [1.141, 2.846, 1.776]], SQUARES = [[1.316, 3.05, 2.52], [2.07, 3.05, 3.75], [1.62, 3.05, 6.05], [1.62, 3.05, 7.7]];
export const PLAN = [{ x0: WEST, z0: 0, x1: EAST, z1: SOUTH }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh đứng lúc 17:34', pose: [...STAND, 72, -5] },
  'ghe-ngoi': { name: 'Ghế anh ngồi lúc 17:42', pose: [...SEAT, 12, -2] },
  'quay-don': { name: 'Quầy đón khách', pose: [-1.35, 1.57, 4.3, 352, -4] },
  'day-ghe': { name: 'Dãy ghế và quầy bar', pose: [-2.3, 1.57, 3.6, 128, -8] },
};
