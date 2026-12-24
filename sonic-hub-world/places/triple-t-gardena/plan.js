/* Triple-T, Gardena, 14/1/2022, 15:16–15:19: solved in December 2026 from his three photographs (EVIDENCE.md). Metres. The seat is at x 0, z 0; heading 0 looks to the back of the shop (−z), +x to the brick wall,
   +z to the front; y from the floor. The scale at the floor is a GUESS: the counter's base tiles are taken as six inch ones. The ceiling's grid (2 by 4 ft) gives the same height without it.

   NOT SEEN: whatever lies outside the frames of his pictures. It is left dark (room.js: darkness). */
export const H = 3.36;                                                           // the ceiling: 3.36 m by IMG_8805, 3.37 by IMG_8806
export const EYE = [0, 1.21, 0.16];                                                // between the two places his telephone was held at, 0.3 m apart
export const BRICK = 0.66, BACK = -10.45, PARTY = -4.55, DARK = -9.2, FRONT = 8.4;    // the brick wall · the back wall · the wall and beam between the two halves · the dark wall with the shelves · the window
export const PASSAGE = [-2.59, -1.47];                                             // in the back wall
export const WOOD = 1.6;                                                            // how high the planks go on the brick wall
export const LONG = { x: -2.0, z0: -4.0, z1: -1.55, h: 1.53 };                         // the counter's long side: a partition of planks on one row of yellow tiles. z1: where his picture ends, a GUESS
export const NOSE = { a: [-2.70, 1.29], b: [-1.98, 0.10], h: 0.88, turn: -58.82 };                    // its slanted front: 31 degrees off the building's lines
export const BULK = { x0: -2.63, x1: -1.95, z0: -4.0, z1: 1.55, y: 2.65 };              // the dark box over the counter
export const BEAM = { y: 2.66, w: 0.24, posts: [1.45, 4.42, 7.39] };
/** the front, from IMG_8804 and (from inside) 8806: heights over the walk, places along it */
export const FACE = { left: -10.09, right: 5.84, roof: 6.03, belt: 3.99, soffit: 3.14, glass: [-9.30, -7.62, -6.14, -4.79], door: [-4.54, -3.58, -1.71, -0.54, 0.59], next: [1.60, 3.39, 5.37], pierL: [-4.79, -4.54], walk: 2.7, lot: -0.15 };
export const SEAT = EYE, OUT = [-0.35, 1.45, 19.7];                                  // where he stood for the front: 11.3 m before it (the door taken as 2.13 m to its head: a GUESS)
const [x, y, z] = SEAT;
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [x, y, z, 346, -2] },
  'ra-cua-so': { name: 'Nhìn ra cửa sổ', pose: [x, y, z, 238, -4] },
  'mat-tien': { name: 'Trước quán', pose: [...OUT, 354, 9] },
};
export const PLAN = [{ x0: DARK, z0: BACK, x1: BRICK, z1: FRONT }, { x0: DARK, z0: FRONT, x1: 5.8, z1: 13.6 }];
