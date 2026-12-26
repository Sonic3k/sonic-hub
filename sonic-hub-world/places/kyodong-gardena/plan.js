/* KyoDong Noodles, 15410 S Western Ave, Gardena: two trays, 2/5/2021 14:28 and 27/5/2021 18:59, measured in December 2026 in his one picture of each (EVIDENCE.md). Metres. Each day has its own frame: his telephone
   over x 0, z 0; heading 0 looks across the tray (−z), +x to his right. Scale: the tray taken as 16 by 12 inches: the lunch box is then 22.5 by 16.5 cm, the sleeve of sticks 21.6 cm, the bowl 21 cm wide.
   NOT SEEN: the room; past the tray his pictures show a strip of the table. It is left dark (engine/eatery.js: darkness). */
export const EYE = [0, 1.05, 0.02], Y = 0.75;
export const TRAY = { '2021-05-02': [0.012, -0.175], '2021-05-27': [-0.053, -0.195] }, SIZE = [0.406, 0.305];
export const BOX = { at: [0.0695, -0.1325], t: 1.6, w: 0.2246, d: 0.165, h: 0.045 };
export const PLAN = [{ x0: -0.6, z0: -0.75, x1: 0.6, z1: 0.35 }];
export const VIEWS = {
  'cua': { name: 'Chỗ anh ngồi', pose: [...EYE, 0, -54] },
  'khay': { name: 'Nhìn gần', pose: [0.01, 0.985, -0.03, 0, -56] },
};
