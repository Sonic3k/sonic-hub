/* A seat at a conveyor sushi counter, 16/4/2022, 19:31–19:32: solved in December 2026 from his three photographs and four frames of his clip together
   (EVIDENCE.md, "The seat, solved"). Metres. x runs along the counter to his right, z towards him (0: the belt's steel front), y up from the floor.
   Heights were solved from the counter's top; how high that stands over the floor is a GUESS (COUNTER).

   NOT SEEN: whatever lies outside the frames of his pictures. It is left dark (room.js: the dark round the seat, cut to those very frames). */
export const COUNTER = 0.76;
/** his eye: the mean of where the three photographs were taken from, over the counter's top 0.39 */
export const SEAT = [-0.06, COUNTER + 0.39, 0.475];
/** the belt: its top over the counter's; the line its things ride on (straight to the front at x = XL, round the corner about C, along the front at z = ZF); its far
    side runs along z = ZB. The path's own length s is 0 before the seat's x = 0 and grows with the belt's run, to his right */
export const BELT = { h: 0.09, w: 0.125, XL: -0.452, ZF: -0.06, ZB: -1.87, R: 0.14, C: [-0.312, -0.20], x1: 1.25, pitch: 0.115 };
/** what the belt was measured to do: metres a second; the place of its first thing when his clip begins (19:32:06) */
export const RUN = { v: 0.0819, s0: -0.152, begins: '2022-04-16T19:32:06' };
export const FAR = { z: -1.80, y: 0.082, wall: -3.2, x1: 2.6 };                                                    // the far side, and the wall across
const Q = BELT.R * Math.PI / 2, C = BELT.C, LEFT = C[1] - (BELT.ZB + BELT.R);
/** the belt's path: from the far right, along the far side, down the left, past him: s → [x, z, the way it runs, degrees clockwise from away] */
export function along(s) {
  if (s >= C[0]) return [s, BELT.ZF, 90];
  let u = C[0] - s; if (u < Q) { const a = u / BELT.R; return [C[0] - Math.sin(a) * BELT.R, C[1] + Math.cos(a) * BELT.R, 90 + a * 180 / Math.PI]; }
  u -= Q; if (u < LEFT) return [BELT.XL, C[1] - u, 180];
  u -= LEFT; if (u < Q) { const a = u / BELT.R; return [C[0] - Math.cos(a) * BELT.R, C[1] - LEFT - Math.sin(a) * BELT.R, 180 + a * 180 / Math.PI]; }
  u -= Q; return [C[0] + u, BELT.ZB, 270];
}
export const ENDS = [C[0] - 2 * Q - LEFT - (FAR.x1 - 0.1 - C[0]), BELT.x1];
/* what stands round it, heights from the counter's top */
export const CABINET = { x: -0.655, z: -0.215, back: -1.55, body: 0.175, sill: 0.27, top: 0.50, left: -1.5 };       // the glass case at his left: its foot found on four pictures to a centimetre
export const RAIL = { x: -0.376, z: -0.147 }, STEEL = { x: -0.569, r: 0.215, c: [-0.354, -0.21], front: 0.005 };        // the rail inside the belt; the steel front and its round corner
export const DISC = { c: [-0.354, -0.21], r: 0.13 };
export const BOX = { x0: 0.432, x1: 1.0, z0: -0.625, z1: -0.31, y0: -0.07, y1: 0.138 };                             // the steel machine with the pierced sides at his right
export const TOP = { x0: -1.5, x1: 1.4, z1: 0.36 };                                                               // the wooden counter; its near edge is a GUESS
export const PLAN = [{ x0: -1.1, z0: -1.94, x1: 1.1, z1: 0 }, { x0: -1.1, z0: 0, x1: 1.1, z1: 0.8 }];
const [x, y, z] = SEAT;
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [x, y, z, 0, -20] },
  'goc-bang': { name: 'Góc băng chuyền', pose: [x, y, z, 330, -20] },
  'tren-ban': { name: 'Trên bàn', pose: [x, y, z, 2, -42] },
  'ben-kia': { name: 'Bên kia quầy', pose: [x, y, z, 8, -8] },
};
