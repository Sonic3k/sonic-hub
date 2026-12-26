/* Tofu Village, 15128 S Western Ave, Gardena, 10/5/2021, 13:21–13:24: measured in December 2026 in two of his five pictures (EVIDENCE.md). Metres. His telephone was at x 0, z 0, 40 cm over the table; heading 0 looks
   across the table into the room (−z), +x to his right. Scale: the paper mat taken as 14 by 10 inches: the table is then 61 by 76 cm, the rice bowl 10.5 cm wide.
   NOT SEEN: what is behind him, on his left and over his head. It is left dark (engine/eatery.js: darkness). */
export const EYE = [0, 1.15, 0];
export const TABLE = { x0: -0.240, x1: 0.375, z0: -0.965, z1: -0.216, h: 0.75 };
export const MAT = { x0: -0.232, x1: 0.119, z0: -0.542, z1: -0.279 };
/** the room: a peach wall with a rail of wood at the end, a short partition with a poster on its side at the right, a white freezer before it, a counter behind */
export const ROOM = { far: -7.6, left: -3.4, right: 2.6, near: 0.9, H: 2.75, rail: 0.70, partition: { x0: 1.46, x1: 1.60, z0: -5.30, z1: -3.76 }, freezer: { x0: 1.37, x1: 2.05, z0: -3.10, z1: -2.05, h: 0.965 }, counter: { x0: 1.26, x1: 2.6, z0: -6.1, z1: -5.45, h: 0.905 } };
/** the other tables: [middle x, middle z, how wide, how deep] */
export const TABLES = [[-0.655, -0.79, 0.61, 0.76], [-0.545, -2.90, 0.83, 0.76], [-0.545, -3.66, 0.83, 0.76], [-0.20, -6.1, 0.9, 0.76], [-2.1, -4.9, 0.76, 0.76]];
export const PLAN = [{ x0: ROOM.left, z0: ROOM.far, x1: ROOM.right, z1: ROOM.near }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 1, -30] },
  'noi-dau-phu': { name: 'Nồi đậu phụ', pose: [-0.05, 1.143, -0.136, 0, -50] },
};
