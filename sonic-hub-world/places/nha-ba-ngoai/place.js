/* The house behind the shop on Cầu Gỗ, from the 1990s to 2018, in seven phases (meta.js). The rooms were made beforehand from
   the family's photographs (data/make: house_make.py has the shapes, bake_house.py the light at each hour) and are read by
   engine/rooms.js; here is what is the place's own: where one stands, the tour, the dots, what turns. EVIDENCE.md says what rests on what. */
import { rooms, daylight } from '../../engine/rooms.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';
import meta from './meta.js';
import { SOLIDS } from './solids.js';
import { VIEWS, DOTS, UP, TOP, floor, room, between, part, seen, sight } from './plan.js';
import { card, notes } from './cards.js';

/* The walk the tour takes. In by the passage, across the yard; through the long room as its things stood in that time; the stair, the kitchen; up the stair, the grandmother's room to the left and the long bedroom to the right; once more up, the garden and the small room. */
const E = 1.5, U = UP + 1.5, V = TOP + 1.5, cut = (p, h, pitch, label) => ({ p, h, pitch, t: 0.01, cut: true, ...(label && { label }) }), to = (p, h, pitch, t, label) => ({ p, h, pitch, t, ...(label && { label }) });
const IN = [cut([-1.36, E, -9.0], 180, -3, 'Lối vào'), to([-1.36, E, -9.0], 180, -3, 1.6), to([-1.36, E, -3.5], 176, -2, 5.0), to([-1.25, E, -2.5], 112, -8, 2.6, 'Sân trời'), to([-0.3, E, -1.6], 40, -8, 3.4), to([0.72, E, -1.1], 176, -4, 3.4)];
const LONG = {
  sofa: [to([0.9, E, 0.6], 200, -6, 2.8, 'Phòng khách'), to([1.02, E, 1.6], 262, -12, 3.0), to([0.72, E, 2.9], 196, -6, 3.4), to([0.62, E, 3.9], 168, -6, 2.6), cut([-0.95, E, 4.5], 118, -7), to([-1.12, E, 6.3], 104, -8, 3.6), to([-1.12, E, 7.8], 24, -6, 3.2)],
  desk: [to([0.9, E, 0.6], 200, -6, 2.8, 'Phòng khách'), to([1.02, E, 1.6], 262, -12, 3.0), to([0.72, E, 2.9], 196, -6, 3.4), to([0.28, E, 3.9], 226, -8, 2.6), to([-0.12, E, 4.6], 256, -14, 2.8), to([-0.2, E, 5.34], 150, -10, 2.6), to([-0.66, E, 5.52], 122, -8, 1.8), to([-1.2, E, 6.2], 104, -8, 2.2), to([-1.2, E, 7.8], 24, -6, 3.0)],
  office: [to([0.72, E, 0.6], 214, -8, 2.8, 'Phòng khách'), to([0.66, E, 1.9], 238, -12, 3.0), to([0.62, E, 3.6], 170, -5, 3.0), to([-0.62, E, 4.9], 122, -7, 3.0), to([-0.88, E, 5.8], 100, -7, 2.2), to([-0.36, E, 6.5], 84, -6, 2.4), to([-0.45, E, 7.3], 48, -6, 2.0), to([-1.12, E, 7.8], 24, -6, 2.0)],
  bench: [to([0.72, E, 0.6], 204, -7, 2.8, 'Phòng khách'), to([0.78, E, 2.2], 250, -14, 3.2), to([0.50, E, 3.5], 176, -6, 3.0), to([-0.3, E, 5.0], 112, -9, 3.0), to([-1.12, E, 7.8], 24, -6, 3.4)],
  wall: [to([0.4, E, 0.6], 190, -6, 2.8, 'Phòng khách'), to([-0.2, E, 3.0], 166, -9, 3.6), to([-1.1, E, 4.6], 122, -12, 3.0), to([-0.96, E, 7.4], 38, -9, 3.6)],
  across: [to([0.55, E, 0.6], 190, -5, 2.8, 'Phòng khách'), to([0.0, E, 1.22], 64, -4, 3.0), to([0.64, E, 1.7], 150, -8, 2.2), to([0.64, E, 2.7], 196, -8, 2.2), to([-0.7, E, 3.22], 160, -9, 2.6), to([-0.95, E, 5.2], 128, -10, 3.0), to([-1.12, E, 7.4], 38, -9, 3.6)],
};
/* a flight, the turn, a flight: from the eye's height e with steps r high; less: how many steps fewer the first flight has */
const climb = (e, r, going, there, less = 0) => [cut([-0.62, e, 8.88], 88, 8, going), to([0.40, e + (4 - less) * r, 8.88], 92, 6, 2.4), to([1.22, e + (7.5 - less) * r, 8.93], 146, 5, 2.0), to([1.38, e + (10.5 - less) * r, 9.52], 250, 4, 2.2), to([0.45, e + (14 - less) * r, 9.82], 266, 0, 2.2), to([-0.55, e + (18 - less) * r, 9.84], 208, -5, 2.4, there)];
const REST = late => [to([-1.05, E, 8.6], 100, 4, 3.0, 'Cầu thang'), to([-0.8, E, 9.9], 180, -4, 2.4), to([-0.76, E, late ? 11.32 : 11.0], 150, -12, 2.4, 'Bếp'), to([late ? 0.45 : 0.2, E, late ? 11.4 : 11.5], late ? 212 : 150, -12, 3.2),
  ...climb(E, 3.45 / 18, 'Lên cầu thang', 'Tầng 2'), to([-0.72, U, 9.9], 190, -5, 2.6, 'Rẽ trái: phòng bà ngoại'), to([-0.7, U, 11.2], 178, -6, 3.0),
  ...(late ? [to([0.5, U, 11.75], 214, -7, 3.0), to([1.15, U, 12.16], 238, -9, 3.4), to([0.3, U, 11.9], 300, -5, 3.4)] : [to([-0.6, U, 12.5], 158, -10, 3.0), to([-0.52, U, 13.5], 40, -8, 3.4), to([-0.4, U, 13.7], 350, -4, 3.2)]),
  cut([-0.7, U, 9.6], 6, -5, 'Rẽ phải: phòng ngủ dài'), to([-0.65, U, 8.1], 0, -5, 2.8), to([0.02, U, 7.2], 6, -12, 3.0), to([0.05, U, 5.7], late ? 322 : 350, -14, 3.2), to([-0.05, U, 4.6], 14, -12, 3.0), to([-0.35, U, 2.6], 344, -5, 3.4),
  ...climb(U, (TOP - UP) / 17, 'Lên nữa', 'Tầng 3', 1), to([-0.72, V, 10.0], 184, -5, 2.4, 'Rẽ trái: sân vườn'), to([-0.72, V, 10.95], 166, -8, 2.6), to([-0.25, V, 11.9], 172, -9, 3.2), to([0.55, V, 12.6], 222, -11, 3.4), to([0.1, V, 13.0], 120, -8, 3.2),
  cut([-0.66, V, 9.4], 4, -4, 'Rẽ phải: phòng ngủ nhỏ'), to([-0.62, V, 7.8], 24, -10, 3.0), to([-0.3, V, 7.1], 40, -14, 3.2)];
const TOUR = { a1995: [...IN, ...LONG.sofa, ...REST(false)], b1999: [...IN, ...LONG.desk, ...REST(false)], c2004: [...IN, ...LONG.office, ...REST(false)], d2008: [...IN, ...LONG.bench, ...REST(false)], e2010: [...IN, ...LONG.wall, ...REST(true)], f2013: [...IN, ...LONG.across, ...REST(true)], g2018: [...IN, ...LONG.wall, ...REST(true)] };
let now = meta.start;                                                               // the phase that stands (what the tour goes by)

const R = rooms({
  id: meta.id, first: meta.start, room, between, solids: SOLIDS, dots: ph => DOTS[ph], parts: part, seen, sight, whole: 9000,
  more({ set, phase }) {
    now = phase;
    const TURNS = { quat1: 3.4, quat2: 2.6 };                                         // the ceiling fans, turns a second
    return { tick(dt) { for (const n of set.nodes) if (n.userData.node.kind === 'spin') n.rotation.y -= dt * (TURNS[n.userData.node.name] || 3) * Math.PI * 2; } };
  },
});

export default {
  /* since 2010 the yard is full of plants: one looks at them, not back at the doors. Before 2010 the grandmother's room is entered looking back at its door wall, as the pictures of 2003 do */
  meta, views: { ...VIEWS, 'san': { ...VIEWS['san'], get pose() { return now >= 'e' ? [-1.3, E, -0.7, 55, -12] : VIEWS['san'].pose; } }, 'phong-ba': { ...VIEWS['phong-ba'], get pose() { return now < 'e' ? [-0.3, U, 13.9, 338, -7] : VIEWS['phong-ba'].pose; } } }, start: 'phong-khach', floor,
  bounds: { x0: -1.86, x1: 1.62, z0: -9.5, z1: 15.42 }, near: 0.06, far: 900, speed: 1.3, tapRange: 8,
  /* the strip before the sheet-iron gate, faced from inside: walked at, it lets him out into the street */
  gate: [-1.9, -9.6, -0.82, -9.02, 0, 0],
  light: daylight(SKY, SUN_AT, 5), get tour() { return TOUR[now] || TOUR[meta.start]; }, card, notes, ahead: R.ahead, build: R.build,
};
