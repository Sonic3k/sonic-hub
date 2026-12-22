/* The back room of a tea café in Torrance, as far as his pictures of 12/7/2020, 25/7/2020 and 9/5/2021 show it: solved in December 2026 from five of them together
   (EVIDENCE.md, "The room, solved"). Metres, y up, the floor at 0. The axes are the ROOM's: x from the grey wall with the prints to the brick wall, z from the wall
   of shelves into the room. Which way the room looks is not known.

   NOT SEEN: everything beyond z = SEEN (the counter, the front with its door and windows, the wall facing the shelves). The room is closed there by a plain wall
   in its own grey, with nothing on it or before it, and nobody walks past SEEN. */
export const W = 4.67, H = 2.89, SEEN = 6.3, L = 6.9, T = 0.14;
/** the ceiling's metal grid: tiles of 2 by 4 feet (GUESSED to be that common size; the scale of everything here), one crossing at x, z */
export const GRID = { x: 1.046, z: 1.318, w: 0.6096, l: 1.2192 };
export const SHELF = { x0: 1.146, x1: 4.67, h: 2.27, d: 0.262, bays: 9, rows: [0.03, 0.35, 0.67, 0.98, 1.285, 1.565, 1.915, 2.27] };
export const DOOR = { x0: 0.086, x1: 0.993, h: 1.95 };
/** pictures on the walls: along the wall from a to b, from y0 to y1 */
export const PRINTS = [{ a: 2.42, b: 3.03, y0: 1.187, y1: 1.976 }, { a: 1.589, b: 2.196, y0: 1.187, y1: 1.976 }, { a: 0.796, b: 1.401, y0: 1.187, y1: 1.976 }];
export const BOARDS = { small: { a: 0.834, b: 1.609, y0: 1.285, y1: 2.273 }, big: { a: 2.576, b: 4.63, y0: 1.093, y1: 2.327 }, cork: { a: 5.357, b: 6.179, y0: 1.418, y1: 1.995 } };
/** the lamps on their cords, the round lights and the two white squares in the ceiling, the rails */
export const LAMPS = [[1.80, 2.46], [3.42, 2.42], [3.256, 5.078], [1.53, 5.05]], SHADE = { y0: 1.77, y1: 2.17, a: 0.37, b: 0.20 };
export const ROUNDS = [[1.33, 1.60], [3.24, 1.53], [1.33, 3.56], [3.28, 3.556]], SQUARES = [[1.961, 1.05], [2.57, 4.68]];
export const RAILS = { y: 2.40, runs: [[1.61, 0.76, 3.95, 0.76], [3.95, 0.76, 3.95, 2.02], [3.95, 2.59, 3.95, 4.87]], drops: [[1.90, 0.76], [3.65, 0.76], [3.95, 1.40], [3.95, 2.86], [3.95, 4.48]], heads: [[2.06, 0.76], [2.86, 0.76], [3.45, 0.76], [3.95, 1.09], [3.95, 1.66], [3.95, 2.95], [3.95, 3.84], [3.95, 4.38]] };
/** the darker old floor ends here; the strip beyond is lighter */
export const FLOOR_SEAM = 3.58;
export const PLAN = [{ x0: 0, z0: 0, x1: W, z1: SEEN }];
const E = 1.52;
/* He comes in standing where he stood for his own first picture here (IMG_3950, 12/7/2020: x 2.97, z 3.74), looking the way he looked: the rule for an inside whose
   door no picture shows. In May 2021 chairs stand on that spot, so it is 46 cm straight back, where he has room in both states. */
export const VIEWS = {
  'cua': { name: 'Chỗ anh đứng chụp', pose: [2.97, E, 4.20, 86, 4] },
  'phong': { name: 'Cả phòng', pose: [0.32, E, 4.32, 62, -3] },
  'cho-ngoi': { name: 'Chỗ ngồi', pose: [3.72, 1.12, 6.1, 334, 0] },
  'ke-sach': { name: 'Kệ sách', pose: [1.5, E, 4.2, 14, -6] },
  'tuong-gach': { name: 'Tường gạch', pose: [1.0, E, 3.95, 78, 0] },
  'tranh': { name: 'Tranh trên tường', pose: [1.5, E, 4.05, 318, -2] },
};
