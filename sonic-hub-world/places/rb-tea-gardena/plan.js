/* R&B Tea, Gardena, 6/4/2022, 13:36: measured in December 2026 in his two pictures of that minute (EVIDENCE.md). Metres. He stood at x 0, z 0; heading 0 looks to the end wall with the leaves (−z), which is west;
   the shop's windows are on his left (x −1.82), its counter on his right. The floor's tiles, taken as 12 by 24 inch ones, give the scale: both pictures then have the ceiling 2.68 m up in a grid of 2 ft.
   NOT SEEN: everything behind him and to his left nearer than z −2.3 (the way in), and behind the counter. */
export const H = 2.683, EYE = 1.5;
export const WIN = { x: -1.82, sill: 0.05, frost: 0.98, head: 2.47, z0: -5.16, mull: [-2.93, -0.72, 1.49] };   // the panes between z0, the uprights and the wall behind him; the two nearer uprights are GUESSED at the same distance
export const BAR = { y: 1.05, t: 0.07, x0: -1.80, x1: -1.44, post: -1.61, posts: [-3.55, -1.25] };              // the shelf along the panes on round posts (the second post: a guess)
export const BACK = -5.36, LEAF = { x0: -1.57, x1: 0.42, y0: 1.045, y1: 2.64 }, RING = { x: -0.565, y: 1.90, r: 0.453 };
export const COUNTER = { x: 1.015, z1: -3.14, h: 0.80, end: [2.12, -2.10], over: 0.05 };                        // straight along the shop, then slantwise to him
export const CLAD = { z: -2.31, x0: 2.33, h: 1.10 };                                                          // the wall of old boards with the strings of lights
export const TABLE = { x0: 0.74, x1: 1.36, z0: -1.80, z1: 0.62, h: 0.74, feet: [-1.39, -0.62, 0.15] };         // the low black table; its end by him is a GUESS
export const FRONT = 1.9, EAST = 6.4;                                                                          // where the room is closed: behind him, and far to the right (neither seen)
export const PLAN = [{ x0: WIN.x, z0: BACK, x1: EAST, z1: FRONT }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh đứng chụp', pose: [0, EYE, 0, 12, -5] },
  'cuoi-quan': { name: 'Bức tường lá', pose: [-0.35, EYE, -3.0, 354, 2] },
  'ban-cua-so': { name: 'Kệ dọc cửa sổ', pose: [-0.7, EYE, -2.4, 292, -10] },
  'quay': { name: 'Quầy', pose: [0.2, EYE, -2.9, 72, -8] },
};
