/* The plan of what one can walk of the Children's Palace: from the terrace door on the second floor up the stair behind the pierced screen, along
   the third floor's corridor to the drawing room and the table-tennis room. Metres; x runs east along the corridor, z south, y up (0: the third
   floor); its own north (−z, the yard's side) is 8.5° east of the compass's.

        the pierced screen ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒
     ┌────────────────────┬──────────────┬───────┬────────┐ z −6.2
     │  (shut)            │ drawing room │(shut) │ stair  │
     ├──[ ]────────[ ]────┴────────[ ]───┴───────┘        │ z 0
     │  corridor                                  landing │
     ├─[ ]──┬──────[ ]───────┬─────[ ]────────────────────┤ z 2.6
     │(shut)│  table tennis  │  (shut)                    │
     └──────┴────────────────┴────────────────────────────┘ z 8.9
     x 0    6               24                    36      42                                                              */
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
export const DOWN = -3.6; const RUN = 0.32, RISE = 1.8 / 11, ZT = -0.6, ZL = ZT - 11 * RUN;                // (data/make/cung.py)
export const ROOMS = { corridor: R(0, 0, 42, 2.6), art: R(20, -6.2, 33, -0.2), pong: R(6, 2.8, 24, 8.9), stair: R(36, -6.2, 42, 0) };
/** the height of what he stands on at (x, z) when his feet are at y: of what lies there, the highest he can step onto */
export function floor(x, z, y) {
  const at = x < 36 ? [0] : z > ZT ? [DOWN, 0] : z <= ZL ? [DOWN, -1.8] : x < 39 ? [DOWN, -(Math.floor((ZT - z) / RUN) + 1) * RISE] : [-1.8 - (Math.floor((z - ZL) / RUN) + 1) * RISE];
  return at.reduce((b, h) => (h <= y + 0.5 && h > b ? h : b), at[0]);
}
/** which room a spot is in, by the names the light's files use */
export function room(x, y, z) {
  if (x >= 36) return y < -0.6 ? 'duoi' : z > ZT ? 'sanh' : 'cau-thang';
  return z < -0.1 ? 'phong-ve' : z > 2.7 ? 'bong-ban' : 'hanh-lang';
}
/** where each part is entered when picked from the list: x, y, z, heading (0 = the yard's side, 90 = east), pitch */
export const VIEWS = {
  'cua': { name: 'Sảnh tầng 2', pose: [40.3, DOWN + 1.5, 1.75, 342, 7] },
  'cau-thang': { name: 'Chiếu nghỉ cầu thang', pose: [41.5, -0.3, -5.5, 262, 2] },
  'hanh-lang': { name: 'Hành lang tầng 3', pose: [34.6, 1.5, 1.35, 269, -3] },
  'phong-ve': { name: 'Phòng vẽ', pose: [30.6, 1.5, -1.9, 284, -6] },
  'bong-ban': { name: 'Phòng bóng bàn', pose: [23.2, 1.5, 8.1, 284, -8] },
  'cuoi-hanh-lang': { name: 'Cuối hành lang', pose: [1.3, 1.5, 1.3, 89, -2] },
};
/** what answers a touch: x, y, z, how near a tap has to come */
export const DOTS = {
  'cua': [41.7, DOWN + 1.25, 1.25, 0.5], 'thang': [39.0, -0.95, -2.4, 0.5], 'man': [39.0, 1.5, -6.05, 0.7], 'bien': [30.5, 2.53, 0.06, 0.5], 've': [24.0, 1.12, -3.1, 0.5], 'dan-tuong': [20.06, 1.85, -3.2, 0.6],
  'tranh': [9.4, 1.68, 0.05, 0.5], 'thong-bao': [6.4, 1.8, 2.55, 0.5], 'bong-ban': [18.4, 0.95, 5.9, 0.6], 'cup': [6.28, 1.05, 8.1, 0.4], 'lop-khac': [13.0, 1.35, -0.06, 0.5],
};
