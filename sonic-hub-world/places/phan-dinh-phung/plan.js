/* The school's plan, in metres in its own axes: x runs along the front of the main building to the east (102° on the compass),
   z out into the yard to the south, y up from the yard's paving. The origin is the main building's south-west corner. The same
   numbers the shapes were made with (data/make/nhaa.py, nhab.py, yard.py, room14.py); how they were measured: EVIDENCE.md.

        Cửa Bắc │  ┌──────────────── A, three storeys: arcade, corridors ───────────────┐
        (west)  │  │stairs│  1-2 │ 3-4 │ ROOM 14 │ 7-8 │ hall │ 10 … 17                  │
                │  └──────┴─────────────[ stage ]──────────────────────────────────────┬──┘
                │ row        court          trees                                      │ B
           gate ═            court          trees                                      │
                └─ sheds ─ yellow wall ─┐ ┌───── C: old classrooms, then the new house ┘
                      tiled shed ───────┘ └──────┐
                                 │ bicycles │ WC │        (until 2009; a shut iron door in its south wall)
                  the kindergarten teachers' college, then the school's own ground
                ═══════════════ Phan Đình Phùng ═══ gate ═══                                      */
export const NORTH = 12.2;                                                         // the compass bearing of this plan's own north (-z)
export const BAY = 4.3, X0 = 0.78, L1 = 0.39, L2 = 5.12;                           // a bay of the main building, where the first begins; its ground floor and its second, over the yard
export const ctr = i => X0 + (i + 0.5) * BAY;
const E = 1.52, UP = L2 + E;
/** room 14: bays 5 and 6 of the second floor */
export const ROOM = { x0: 22.43, x1: 30.73, z0: -10.75, z1: -3.75, desk: 29.21, platform: 0.3, ends: -5.1 };
/** where each place in it is entered when picked from the list: x, y, z, heading (0 = this plan's north), pitch */
export const VIEWS = {
  'cua': { name: 'Cổng Cửa Bắc', pose: [-1.2, E, 46.4, 72, 0] },
  'san-truong': { name: 'Sân trường', pose: [40.4, E, 30.6, 3, 3] },
  'san-khau': { name: 'Sân khấu', pose: [41.4, E, 11.6, 0, 2] },
  'san-bong': { name: 'Sân bóng rổ', pose: [22.4, E, 14.7, 182, -2] },
  'phia-nam': { name: 'Phía nam sân', pose: [43.0, E, 41.0, 150, 2] },
  'loi-xe': { name: 'Lối vào chỗ để xe đạp (đến 2009)', pose: [31.75, E, 50.4, 180, -2] },
  'san-xe': { name: 'Chỗ để xe đạp (đến 2009)', pose: [37.6, E, 65.6, 214, -5] },
  'hang-qua': { name: 'Hàng quà (đến 2009)', pose: [9.4, E, 20.8, 290, -3] },
  'hanh-lang-duoi': { name: 'Hiên tầng một', pose: [13.4, L1 + E, -1.95, 90, -4] },
  'cau-thang': { name: 'Cầu thang', pose: [3.4, L1 + E, -1.0, 338, 8] },
  'hanh-lang': { name: 'Hành lang tầng hai', pose: [7.4, UP, -1.95, 90, -5] },
  'cua-so': { name: 'Cửa sổ nhìn xuống sân', pose: [24.5, UP, -1.2, 184, -13] },
  'phong-14': { name: 'Phòng 14', pose: [23.3, UP, -5.0, 62, -5] },
  'cuoi-lop': { name: 'Cuối lớp', pose: [23.2, UP, -9.7, 102, -6] },
};
/** what answers a touch: x, y, z, how wide */
export const DOTS = {
  'ra-ngoai': [-6.5, 1.35, 46.2, 0.55], 'san-khau': [41.63, 1.9, 0.2, 0.6], 'tuong': [33.9, 1.95, 1.75, 0.35], 'bong-ro': [20.66, 2.35, 41.2, 0.5], 'xa-cu': [45.4, 1.7, 32.9, 0.55], 'noi-quy': [31.35, 2.3, 34.95, 0.45], 'nha-b': [67.9, 1.5, 38.8, 0.5],
  'canteen': [6.15, 1.25, 18.0, 0.5], 'xe-dap': [29.3, 1.45, 67.4, 0.5], 'cua-sau': [34.75, 1.5, 77.95, 0.5], 'cong-pdp': [52.6, 1.7, 109.9, 0.6], 'phia-nam': [46.0, 1.7, 53.6, 0.7], 'bang': [30.55, L2 + 1.86, -7.6, 0.6], 'ban-hoc': [25.1, L2 + 0.95, -8.2, 0.35], 'cua-so-lop': [23.6, L2 + 1.5, -10.6, 0.4], 'bien-lop': [28.73, L2 + 3.05, -3.3, 0.35], 'hanh-lang': [20.13, L2 + 1.3, -0.55, 0.4],
};
/** which of them hang only in some of the times (meta.js: phases): the bicycles and the stall until the works were done, the traffic rules in the spring of 2008, the gate on Phan Đình Phùng from the new house on */
export const DOTS_IN = { canteen: ['k05', 'k07', 'k08'], 'xe-dap': ['k05', 'k07', 'k08'], 'cua-sau': ['k05', 'k07', 'k08'], 'cong-pdp': ['k10'], 'noi-quy': ['k08'] };
/** how far the walker may go: from the walls on Cửa Bắc to the east house, from behind the main building to the wall on Phan Đình Phùng (there after 2009 only; until then the bicycles' yard ends at z 78) */
export const BOUNDS = { x0: -13.8, x1: 75.2, z0: -14.0, z1: 112.0 };

/* ── what is underfoot ── */
/* the stairs: thirty-three steps of 14.3 by 31 cm, seventeen up to the landing and sixteen more, the second flight two steps nearer the back (EVIDENCE.md: solved from three photographs) */
const T = 0.31, H = (L2 - L1) / 33, ZS = -3.08, ZE = ZS - 16 * T, ZT = ZE + 15 * T, SA = 1.23, SB = 4.93, MID = (SA + SB) / 2;
export const YM = L1 + 17 * H;
const inside = (x, z, a, b, c, d) => x >= a && x <= c && z >= b && z <= d, mix = (a, b, t) => a + (b - a) * Math.max(0, Math.min(1, t));
/** every surface over a point, given which houses stand on the south side ('cu': the old classrooms, 'moi': the new house) */
export function surfaces(x, z, south = 'cu') {
  const o = [0];
  if (inside(x, z, 5.0, -3.42, 82.1, 0.02)) o.push(L1, L2);                                                                        // the arcade, the corridor over it
  if (inside(x, z, ctr(9) - 1.98, -10.75, ctr(9) + 1.98, -3.4)) o.push(L1);                                                        // the hall behind the entrance
  if (z > -3.8 && z < -3.35 && (Math.abs(x - ctr(5)) < 0.75 || Math.abs(x - ctr(6)) < 0.75)) o.push(L2);                            // the doors of room 14
  if (inside(x, z, ROOM.x0 - 0.1, ROOM.z0 - 0.1, ROOM.x1 + 0.1, ROOM.z1 + 0.06)) { o.push(L2); if (x > ROOM.desk - 0.02 && z < ROOM.ends + 0.02) o.push(L2 + ROOM.platform); else if (x > ROOM.desk + 0.1 && x < ROOM.desk + 1.0 && z < ROOM.ends + 0.36) o.push(L2 + ROOM.platform / 2); }
  if (inside(x, z, 0.8, -11, 5.1, 0.02)) {                                                                                         // the stairs at the west end
    if (z >= ZS - 0.02 || x > MID && z > -4.9) o.push(L1);                                                                            // the hall, and under the second flight as far as the folding gate
    if (z >= ZT - 0.02) o.push(L2);
    if (x < MID && z <= ZS && z >= ZE - T) o.push(mix(L1, YM, (ZS - z) / (ZS - ZE + T * 0.4)));
    if (z <= ZE) o.push(YM);
    if (x >= MID && z <= ZT && z >= ZE - T * 0.2) o.push(mix(YM, L2, (z - ZE) / (ZT - ZE)));
  }
  if (x > 2.15 && x < 4.0 && z > -0.1 && z < 0.72) o.push(mix(L1, 0, (z + 0.1) / 0.82));                                          // out of their door into the yard's corner
  { const a = Math.abs(x - ctr(9)); if (z > -0.6 && z < 5.3 && a < 6.5) { const d = Math.max(a - 5.7, z - 4.5); if (d <= 0) o.push(L1); else if (d < 0.36) o.push(0.26); else if (d < 0.72) o.push(0.13); } }      // the stage and its steps
  if (inside(x, z, 68.2, 27.0, 70.5, 57.2) || inside(x, z, 73.2, 3.8, 75.5, 25.2)) o.push(0.3); else if (x > 67.5 && x < 68.4 && z > 37 && z < 47.1) o.push(mix(0, 0.3, (x - 67.6) / 0.7));       // under the east house's arches
  if (south === 'cu' && x > 32.2 && x < 59.5 && z < 57) { if (z > 54.6) o.push(0.49); else if (z > 54.1) o.push(mix(0, 0.49, (z - 54.1) / 0.5)); }                                        // the old classrooms' walk
  if (south !== 'moi' && inside(x, z, 39.7, 63.9, 44.2, 70.3)) o.push(0.15);                                                       // the lavatory by the bicycles
  if (south === 'moi' && inside(x, z, 29.3, 50.4, 68.3, 65.6)) o.push(0.12);
  return o;
}
/** the floor under somebody whose feet are at y: the highest surface he could step onto */
export function floorAt(x, z, y = 0, south = 'cu') { let best = null; const s = surfaces(x, z, south); for (const h of s) if (h <= y + 0.5 && (best === null || h > best)) best = h; return best === null ? Math.min(...s) : best; }
/** the parts a camera's eye settles in, [x0, y0, z0, x1, y1, z1] (data/make/bake.py: BOX): the first that holds him, with an opening in one of the sets on show */
export const PARTS = {
  loi: [30.9, -1, 51.6, 32.4, 3.6, 59.4],
  // corners far brighter or darker than what they open off: the lavatory, the walk before the old classrooms, those under the east house's arches, under the new house, the alleys behind the row and the main building and the corner between them, the open ground of the last years
  wc: [40.02, 0, 63.9, 44.3, 3.2, 70.3], old: [32.3, 0.2, 54.6, 59.6, 3.4, 56.3], wing: [73.2, -1, 3.8, 75.7, 4.4, 25.3], east: [68.2, -1, 27, 70.6, 4.4, 57.2], under: [29.4, -1, 50.5, 68.3, 4.2, 65.7], corner: [-7.4, -1, -14.8, 0.75, 20, 3.4], alley: [-7.4, -1, 3.4, -2.7, 20, 41.4], behind: [-2.7, -1, -14.8, 95, 20, -10.9], open: [48, -1, 65.7, 90, 20, 130],
  room14: [22.2, L2 - 0.3, -10.9, 30.95, L2 + 4.1, -3.6], stairup: [0.7, L2 - 2.2, -11.2, 5.0, L2 + 4.1, -0.4], stairdown: [0.7, 0, -11.2, 5.0, L2 - 2.2, -0.4], corrw: [5.0, L2 - 0.3, -3.6, 36, L2 + 4.1, -0.4], corrm: [36, L2 - 0.3, -3.6, 60, L2 + 4.1, -0.4], corre: [60, L2 - 0.3, -3.6, 83, L2 + 4.1, -0.4],
  arce: [66, 0, -3.8, 83, 4.8, -0.3], arcade: [5.0, 0, -11, 83, 4.8, -0.3], court: [6, -1, 12, 30, 20, 52], sanxe: [28.4, -1, 55.6, 44.3, 12, 78.6], south: [-0.4, -1, 56, 90, 20, 130], yard: [-0.4, -1, -0.3, 74, 20, 56], gate: [-30, -1, -40, -0.4, 20, 130], sky: [-400, -10, -400, 400, 400, 400],
};
/** where the dot on the south side hangs: before the old classrooms, on the hoarding, under the new house's arches */
export const SOUTHDOT = { cu: [45.9, 1.75, 53.8], dang: [46.0, 1.5, 45.1], moi: [46.6, 1.9, 54.8] };
/** what else closes the yard: the far sides of rooms, corners no house fills, the street beyond the gate */
const all = [[ROOM.x0 - 0.2, L2, -11.2, ROOM.x0, L2 + 3, -3.7], [ROOM.x1, L2, -11.2, ROOM.x1 + 0.2, L2 + 3, -3.7], [ROOM.x0, L2, -11.2, ROOM.x1, L2 + 3, ROOM.z0 + 0.02], [82.0, 0, -3.5, 82.5, 9, 0], [73.3, 0, 0, 76, 3, 3.95], [68.3, 0, 25.0, 73.6, 3, 27.1],
  [-7.6, 0, -14.4, -6.95, 3, 58.2],                                                                                             // the whole side on Cửa Bắc as far as the lodge, the gate in it too: that one is walked at, not through
  [68.2, 0, 57.0, 76.2, 3, 57.4],                                                                                                  // the south end of the walk under the east house's arches
  [73.3, 0, 25.0, 76.4, 3, 27.3],                                                                                                  // and of the one under its other wing
  [5.0, 0, -11.4, 82.6, 4, -10.7]];                                                                                                 // the back of the main building, whose rooms downstairs have nothing in them
const corner = [-0.8, 0, 53.0, -0.55, 3, 58.2];                                                                                      // the side of the low house by the gate
export const WALLS = {
  cu: [...all, corner, [64.9, 0, 55.6, 68.6, 3, 57.2], [70.35, 0, 27, 70.6, 3, 57.2]],
  dang: [...all, corner],
  moi: [...all, [-7.6, 0, 58.0, -2.6, 3, 60.2], [75.0, 0, 57, 75.6, 3, 112.2]],                                               // (its walls on the streets are among the shapes)
};
/** whether somebody at p could see into the bicycles' yard: from inside it, or down the way that leads there; from anywhere else it is not drawn (place.js) */
export const seesBikes = p => p.y < 4.4 && (p.z > 55 ? p.x > 26 && p.x < 52 : Math.abs((31.75 - p.x) / (59 - p.z)) < 0.3);
