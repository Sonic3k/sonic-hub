/* The home at the third staircase of block 222C. Metres; x runs east from the living room's west wall, z south from its north wall (the one the wall unit stands on), y up from its floor. Solved in December 2026 from his
   own pictures of 2008, 2009 and 2010, each camera's place together with the room; the floor's 30 cm tiles were the ruler (EVIDENCE.md).

                      ┌──────┐ hall: the steel door to the stair, east
        ┌─[unit]──────┤ door ├┐
        │ settee      └──────┘│
        │ keyboards   papers  │ computer
        │             on the  │ settee
        │ ▒ plank bed  floor  │ guitar
        ├──[case]─────────────┤ ← a step up of 8 cm
        │ bed         fridge  │
        │ mattress            │
        ├──[window]───[door]──┤
        └── loggia ───────────┘                                                                                     */
export const H = 2.79, STEP = 0.08, SILL = 4.66;                                 // floor to ceiling; how much higher the back room lies, and from where on
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
export const ROOMS = { hall: R(2.30, -1.10, 3.50, -0.11), living: R(0, 0, 3.5, 4.66), back: R(0, 4.77, 3.5, 7.90), loggia: R(0, 8.02, 3.5, 9.02) };
/** the floor under a spot */
export const floor = (x, z) => (z >= SILL ? STEP : 0);
const E = 1.52, U = E + STEP;
/** where each room is entered when picked from the list: x, y, z, heading (0 = north, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [2.86, E, -0.62, 192, -9] },
  'phong-khach': { name: 'Phòng khách', pose: [2.62, E, 0.46, 208, -12] },
  'tu-tivi': { name: 'Tủ tường', pose: [2.54, 1.46, 2.72, 322, -12] },
  'dan': { name: 'Hai cây đàn', pose: [2.44, 1.46, 2.74, 268, -13] },
  'phong-trong': { name: 'Phòng trong', pose: [2.66, U, 5.02, 204, -14] },
  'lo-gia': { name: 'Lô gia', pose: [3.08, U, 8.42, 262, -8] },
};
/** what answers a touch */
export const DOTS = {
  'ra-ngoai': [3.42, 1.06, -0.60, 0.42], 'banh': [1.90, 0.17, 1.86, 0.3], 'tivi': [0.94, 0.98, 0.62, 0.34], 'dan': [0.36, 0.86, 2.62, 0.42], 'may-tinh': [2.78, 0.50, 1.50, 0.3], 'ghi-ta': [3.42, 1.62, 3.94, 0.4], 'tu-lanh': [3.0, 1.36, 5.78, 0.36], 'sach': [0.34, 0.92, 6.86, 0.3], 'lo-gia': [1.30, 1.64, 7.86, 0.34],
};
