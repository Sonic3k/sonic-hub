/* Shin-Sen-Gumi Yakitori, 18517 S Western Ave, Gardena, 6/5/2021, 13:24: a table outdoors, measured in December 2026 in his one picture of the lunch on it (EVIDENCE.md). Metres. His telephone was at x 0, z 0, 30 cm
   over the table; heading 0 looks across the tray (−z), +x to his right. Scale: the soup bowl taken as 12 cm wide: the rice bowl is then 13 cm, the tray 36 cm.
   NOT SEEN: the street, the front of the house. A second picture, of a paper on the table, shows a strip of dark ground past the table's edge. The rest is left dark (engine/eatery.js: darkness). */
export const EYE = [0, 1.09, 0.03], Y = 0.75;
export const TRAY = { at: [0.017, -0.225], r: 0.181, front: -0.084, flat: [-0.102, 0.141] }, FAR = -0.672;
export const RICE = [-0.107, -0.162], SOUP = [0.106, -0.146], PLATE = [-0.012, -0.322], SALAD = [0.122, -0.262], DISH = [-0.002, -0.163], GLASS = [0.193, -0.473];
export const PLAN = [{ x0: -0.7, z0: -0.8, x1: 0.7, z1: 0.35 }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 0, -48] },
  'khay': { name: 'Nhìn gần', pose: [0.005, 1.00, -0.06, 0, -53] },
};
