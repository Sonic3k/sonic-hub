/* Tea Station, 1610 W Redondo Beach Blvd, Gardena, 28/12/2019, 18:24: measured in December 2026 in his picture over the glass (EVIDENCE.md). Metres. His telephone was at x 0, z 0, 12 cm over the table; heading 0 looks
   to the shop's shelves (−z), +x is his right, the street's windows. Scale: the table 75 cm high, the cup 17 cm: the chairs' backs then stand at 87 cm and the white ceiling at 2.75 m.
   NOT SEEN: what is behind him and on his left. It is left dark (engine/eatery.js: darkness). */
export const H = 2.75, EYE = [0, 0.87, 0];
export const TABLE = { x0: -0.262, x1: 0.50, z0: -0.478, z1: 0.284, h: 0.75 }, CUP = [-0.1002, -0.2495];
export const BACK = -8.3, WALL = 2.76, WEST = -7.4, NEAR = 1.4, HIGH = 3.35;                  // HIGH: the black ceiling over the middle of the shop; round it a lower white one:
export const LOW = { back: -7.15, right: 1.82, left: -5.15, end: -7.72 };
/** the shelf of tins in the middle of the back wall: its sides, the panel with the picture between its two halves, its boards */
export const SHELF = { x: [-0.15, 0.08, 0.33, 0.41, 0.95, 1.05, 1.27, 1.49], top: 2.64, y: [1.32, 1.63, 1.94, 2.25, 2.56] };
export const CASE = { x0: 1.79, x1: 2.72, z0: -7.9, z1: -7.02, h: 1.22, glass: [0.77, 1.14] };
export const LIGHTS = [[-0.24, -7.98], [1.74, -7.98]], DOME = [0.77, -7.86, 0.60];
export const TABLES = [[-0.45, -2.98, 0], [-2.55, -3.05, 0], [0.75, -3.9, 0], [-0.6, -4.9, 0], [1.75, -2.3, 0], [-1.75, -1.5, 0], [-3.9, -4.7, 0]], POST = [-2.98, -4.4];
export const PLAN = [{ x0: WEST, z0: BACK, x1: WALL, z1: NEAR }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 352, -6] },
  'ke-tra': { name: 'Kệ hũ trà', pose: [0.05, 1.02, -0.05, 4, 0] },
  'coc-tra': { name: 'Cốc trà', pose: [0.02, 1.02, 0.12, 342, -20] },
};
