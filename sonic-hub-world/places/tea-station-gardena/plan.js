/* Tea Station, 1610 W Redondo Beach Blvd, Gardena, two evenings, each at its own table and in its own frame. 28/12/2019, 18:24: measured in December 2026 in his picture over the glass (EVIDENCE.md). Metres. His telephone was at x 0, z 0, 12 cm over the table; heading 0 looks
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
/* 9/2/2020, 21:36, a table beside a pane with a frosted film on it: measured in his two pictures of that evening together. x 0, z 0 is the telephone of the first; the pane is before him (−z). Scale: the same cup, 17 cm high.
   The shop behind him is seen in the glass, mirrored: its things stand here where the mirror puts them (as far behind the pane as they are before it). */
export const SECOND = '2020-02-09', PANE = { z: -0.4511, film: [0.7873, 1.0723], over: 1.1026,
  tea: [[-0.420, 0.120, -0.251, 0.250], [-0.234, 0.116, -0.092, 0.250]],                       // the two letters cut out of the film: x0, y0, x1, y1, over the table
  round: [0.050, 0.184, 0.070] };                                                               // a plain round window in place of the shop's mark: x, y over the table, radius
export const TABLE2 = { x: 0.1486, z: -0.4381, turn: 0.887, w: 0.762, d: 0.762 }, CUP2 = [-0.0627, -0.3110], RING = [0.024, -0.237, 0.0351];
/** in the mirror: the lamps in pairs under the black ceiling (y; each pair's x, z; half of what is between the two), the small ones in the white ceiling, the strip of light along the far wall (x0, x1, z), the back wall */
export const MIRROR = { lamps: { y: 2.984, half: 0.115, at: [[-5.12, -7.18], [-3.20, -7.13], [-1.30, -7.0], [0.55, -7.1], [-3.265, -5.54], [-5.39, -3.97], [-6.94, -4.04]] }, small: { y: H, z: -7.95, x: [-5.0, -3.67, -2.34, -0.95, 0.42] }, strip: [-6.85, -2.1, -9.79], back: -8.3 };
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 352, -6] },
  'ke-tra': { name: 'Kệ hũ trà', phase: '2019-12-28', pose: [0.05, 1.02, -0.05, 4, 0] },
  'coc-tra': { name: 'Cốc trà', pose: [0.02, 1.02, 0.12, 342, -20] },
};
