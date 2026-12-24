/* The plan of the flat at Nàng Hương, tower CT1. Metres; x runs from the glass of the balconies (the side of Nguyễn Trãi, azimuth 326°) to the front door, z from the
   bedrooms' wall (azimuth 56°) to the wall behind the sofa and on to the parents' room (the court), y up from the hall's floor.
   Solved from his own photographs: the turn of each camera from the straight lines in it, its place and the walls from points seen in several pictures at once; the scale from the
   developer's drawing of the floor (8,1 m between two of its axes). EVIDENCE.md says how, and what is left as a guess.

              ┌─ window ───────────┬── window ────────────┐
              │ CORNER ROOM        │ SECOND ROOM          │   ← the side of the back lane (56°)
              │ bed, desk, books   │ piano, bed           │
     balcony  ├──────────[d]───────┴─[d]────┬─────────────┤
     (washing)│ DINING                      [d]  WC       │
     glass    │ table                       ├─────────────┤
              │▓▓▓▓ slats, television ▓▓     bar  KITCHEN  │
     balcony  │ LIVING                      └─────────────┤
     (garden) │ low table                                [door] → corridor
     glass    │ sofa along the wall                       │
              ├──────────────────────[d]────┬─────────────┤
              │ PARENTS' ROOM               [ ] wardrobes │
              │ bed, books, desk            └─────────────┘
              └──────── window ─────────────                  ← the court (236°)
*/
export const H = 2.56;
/** how far he may go: the walls hold him before that */
export const BOUNDS = { x0: -1.05, x1: 7.05, z0: -3.6, z1: 12.05 };
const R = (x0, z0, x1, z1) => ({ x0, x1, z0, z1 });
/** each room's floor (inner faces) */
export const ROOMS = {
  hall: R(0, 0, 7.28, 8.29), corner: R(-0.14, -3.79, 3.46, -0.17), second: R(3.58, -3.79, 7.13, -0.17), wc: R(4.74, 0, 7.28, 1.58), parents: R(-0.14, 8.46, 5.10, 12.25), closet: R(5.22, 8.46, 7.28, 9.98),
  garden: R(-1.29, 4.45, -0.16, 8.70), working: R(-1.29, -0.10, -0.16, 4.35), corridor: R(7.48, 4.5, 10.08, 7.4),
};
/** which of the light's zones a spot is in (data/make/nhset.py: Z, the same numbers) */
export const ZONES = [['garden', -1.6, 4.4, -0.1, 9], ['working', -1.6, -0.3, -0.1, 4.4], ['living', -0.12, 4, 4.7, 8.36], ['dining', -0.12, -0.08, 4.66, 4], ['entry', 4.7, 4.6, 7.4, 8.36], ['kitchen', 4.66, 1.64, 7.4, 4.6], ['bath', 4.66, -0.05, 7.4, 1.64],
  ['corner', -0.3, -4, 3.52, -0.08], ['piano', 3.52, -4, 7.4, -0.08], ['parents', -0.3, 8.36, 5.16, 12.5], ['closet', 5.16, 8.36, 7.4, 12.5], ['hallway', 7.4, 4.4, 10.3, 7.5]];
/** where each room is entered when picked from the list: x, y, z, heading (0 = to the bedrooms' wall, 90 = to the front door), pitch */
export const VIEWS = {
  'cua': { name: 'Cửa vào', pose: [6.55, 1.52, 5.72, 276, -6] },
  'phong-khach': { name: 'Phòng khách', pose: [4.35, 1.52, 5.05, 236, -9] },
  'tivi': { name: 'Vách nan, tivi', pose: [4.0, 1.52, 6.0, 306, -7] },
  'phong-an': { name: 'Bàn ăn', pose: [4.1, 1.52, 3.05, 300, -9] },
  'bep': { name: 'Bếp, quầy bar', pose: [3.9, 1.52, 4.75, 112, -7] },
  'phong-goc': { name: 'Phòng góc', pose: [2.95, 1.52, -0.62, 316, -12] },
  'phong-dan': { name: 'Phòng có đàn', pose: [4.35, 1.52, -0.6, 22, -11] },
  'phong-lon': { name: 'Phòng ngủ lớn', pose: [4.05, 1.52, 9.0, 226, -11] },
  'ban-cong': { name: 'Ban công hoa', pose: [-0.62, 1.52, 4.95, 184, -14] },
  'nhin-ra': { name: 'Nhìn ra Nguyễn Trãi', pose: [-0.62, 1.52, 5.45, 282, -12] },
};
/** what glows or answers a touch: x, y, z, how near */
export const DOTS = {
  'cua-ra': [7.2, 1.15, 5.7, 0.45], 'sofa': [2.4, 0.95, 7.55, 0.5], 'ban': [2.36, 0.62, 6.42, 0.4], 'tivi': [1.7, 1.05, 4.34, 0.45], 'vach': [2.5, 1.75, 4.05, 0.4], 'ban-tho': [1.25, 1.42, 3.55, 0.4], 'ban-an': [1.55, 0.98, 1.3, 0.45], 'dong-ho': [3.53, 2.3, 0.06, 0.3],
  'bar': [5.55, 1.3, 4.4, 0.4], 'tu-lanh': [4.75, 1.35, 2.2, 0.4], 'ke': [7.12, 1.95, 7.3, 0.35], 'san': [4.4, 0.05, 5.6, 0.4], 'giuong': [1.0, 0.75, -2.45, 0.5], 'may-tinh': [1.35, 0.95, -0.7, 0.4], 'sach': [0.3, 1.5, -0.4, 0.4], 'dan': [4.0, 1.05, -2.8, 0.5],
  'giuong-lon': [1.1, 0.75, 10.6, 0.5], 'cua-so-lon': [2.2, 1.45, 12.1, 0.4], 'not-nhac': [-0.75, 1.35, 8.45, 0.45], 'hoa': [-1.2, 1.2, 5.6, 0.45], 'phoi': [-0.75, 1.75, 1.4, 0.45], 'pho': [-1.35, 1.45, 4.6, 0.45], 'binh-hoa': [0.35, 1.05, 0.4, 0.35],
};
/** what a time lacks or has elsewhere (null: not there; an array: its place then) */
const BARE = ['sofa', 'ban', 'tivi', 'ban-tho', 'dong-ho', 'giuong', 'may-tinh', 'sach', 'dan', 'giuong-lon', 'hoa', 'phoi', 'tu-lanh', 'ke', 'binh-hoa', 'ban-an'];
export const DOTS_OF = {
  trong: Object.fromEntries(BARE.map(k => [k, null])), moi: { 'binh-hoa': null }, he14: {}, n16: { ban: [1.0, 0.62, 5.6, 0.4], 'binh-hoa': null },
  n19: { vach: [2.66, 1.5, 4.28, 0.4], 'ban-tho': [6.8, 1.35, 7.5, 0.4], bar: [5.65, 1.35, 4.7, 0.4], 'binh-hoa': null, ke: null }, n23: { sofa: [2.4, 0.95, 7.55, 0.5], tivi: null, ban: [2.24, 0.66, 6.13, 0.4], vach: [1.82, 1.5, 4.06, 0.4], 'ban-tho': null, 'dong-ho': null, bar: null, 'tu-lanh': null, ke: null, 'binh-hoa': null, hoa: null, phoi: null },
};
