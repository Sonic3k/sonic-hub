/* Shin-Sen-Gumi, the ramen house on W Redondo Beach Blvd, Gardena, 11/4/2022, 19:23–19:26: measured in December 2026 in his seven pictures of the table (EVIDENCE.md). Metres. His telephone was at x 0, z 0, over the
   table's right edge; heading 0 looks along the table to the far wall (−z), +x to his right. Scale: the ceiling's boards taken as 2 by 4 ft, the table as 2 ft wide: his bowl then measures 22 cm.
   NOT SEEN: what is behind him and on his right. It is left dark (engine/eatery.js: darkness). */
export const H = 2.98, EYE = [0, 1.131, 0];
export const TABLE = { x0: -0.705, x1: -0.095, z0: -1.70, z1: 0.62, h: 0.75 };
export const PANEL = { x: -1.14, h: 1.385, z0: -1.75, z1: 1.3 }, BENCH = { h: 0.45, d: 0.42 };       // the wooden back of the bench on the left, with its thick cap
export const GRILLE = { z: -1.75, y0: 2.19, y1: 2.255, mid: 2.567, posts: [-4.23, -2.69, -1.12, 0.45, 2.02] };   // the screen of slats hung over the end of the booth, on its posts; past −1.12 to the right: the same bay again
export const WALL = -4.28, FAR = -11.6, EAST = 3.4, GRID = { x: -0.09, z: -4.25 };
export const PLAN = [{ x0: WALL, z0: FAR, x1: EAST, z1: 1.3 }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 327, -14] },
  'bat-mi': { name: 'Bát mì', pose: [0.02, 1.22, 0.10, 318, -48] },
  'trong-quan': { name: 'Nhìn vào trong quán', pose: [...EYE, 342, -5] },
};
