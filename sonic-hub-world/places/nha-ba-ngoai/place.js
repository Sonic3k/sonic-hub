/* The house behind the shop on Cầu Gỗ, from the 1990s to 2018, in seven phases (meta.js). The rooms were made beforehand from
   the family's photographs (data/make: house_make.py has the shapes, bake_house.py the light at each hour) and are read by
   engine/rooms.js; here is what is the place's own: where one stands, the tour, the dots, what turns. EVIDENCE.md says what rests on what. */
import { rooms, daylight } from '../../engine/rooms.js';
import { lookingGlass } from '../../engine/lookingglass.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';
import meta from './meta.js';
import { SOLIDS } from './solids.js';
import { VIEWS, DOTS, UP, TOP, floor, room, between, part, seen, sight } from './plan.js';
import { card, notes } from './cards.js';

/* The walk the tour takes. In by the passage, across the yard; through the long room as its things stood in that time; the stair, the dining room; up the stair, the grandmother's room to the left and the long bedroom to the right; once more up, the garden and the small room.
   Before the works of 2009 the doors' eastern pair stood open, since then the western one. */
const E = 1.5, U = UP + 1.5, V = TOP + 1.5, cut = (p, h, pitch, label) => ({ p, h, pitch, t: 0.01, cut: true, ...(label && { label }) }), to = (p, h, pitch, t, label) => ({ p, h, pitch, t, ...(label && { label }) });
const IN = late => [cut([-1.02, E, -8.05], 180, -3, 'Lối vào'), to([-1.02, E, -8.05], 180, -3, 1.6), to([-1.02, E, -3.2], 176, -2, 4.8),
  ...(late ? [to([-0.98, E, -2.0], 84, -10, 2.8, 'Sân trời'), to([-0.52, E, -0.72], 30, -13, 3.2), to([-0.56, E, -0.8], 178, -4, 3.2)] : [to([-0.95, E, -2.25], 116, -8, 2.6, 'Sân trời'), to([-0.2, E, -1.45], 40, -8, 3.2), to([0.62, E, -1.0], 178, -4, 3.4)])];
const LONG = {
  a1995: [to([0.78, E, 0.55], 212, -10, 2.8, 'Phòng khách'), to([0.66, E, 1.55], 238, -14, 3.0), to([0.72, E, 2.7], 231, -7, 3.2), to([1.06, E, 3.7], 262, -10, 2.4), to([1.06, E, 4.45], 282, -10, 2.0), to([0.4, E, 5.3], 160, -5, 3.0), to([-0.5, E, 6.4], 118, -7, 2.6), to([-0.95, E, 7.5], 24, -7, 3.4)],
  b1999: [to([0.72, E, 0.5], 214, -11, 2.8, 'Phòng khách'), to([0.67, E, 1.5], 246, -14, 3.0), to([0.67, E, 3.0], 200, -5, 3.0), to([0.3, E, 3.75], 232, -11, 2.4), to([-0.19, E, 4.5], 158, -11, 2.6), to([-0.19, E, 5.34], 122, -12, 1.8), to([-0.5, E, 5.57], 112, -10, 1.6), to([-1.02, E, 5.85], 110, -9, 2.4), to([-0.98, E, 7.5], 38, -7, 3.2)],
  c2004: [to([0.7, E, 0.6], 222, -12, 2.8, 'Phòng khách'), to([0.6, E, 2.2], 262, -14, 3.0), to([0.54, E, 3.7], 206, -9, 3.0), to([0.45, E, 5.2], 236, -11, 2.8), to([-0.36, E, 6.05], 104, -7, 2.8), to([-0.56, E, 6.7], 74, -6, 2.4), to([-0.6, E, 7.3], 44, -6, 1.4), to([-0.9, E, 7.6], 22, -7, 1.6)],
  d2008: [to([0.62, E, 0.55], 226, -12, 2.8, 'Phòng khách'), to([0.46, E, 1.7], 262, -15, 3.2), to([0.40, E, 2.9], 200, -7, 3.0), to([0.52, E, 3.6], 262, -10, 2.0), to([0.36, E, 4.1], 306, -10, 2.0), to([-0.12, E, 4.9], 126, -8, 3.2), to([-0.88, E, 7.5], 28, -7, 3.6)],
  e2010: [to([-0.45, E, 0.5], 166, -6, 2.8, 'Phòng khách'), to([-0.24, E, 1.8], 152, -8, 3.0), to([-0.45, E, 4.2], 126, -12, 3.2), to([-0.75, E, 5.6], 146, -8, 3.0), to([-0.88, E, 6.7], 112, -9, 2.2), to([-0.92, E, 7.5], 30, -8, 3.2)],
  f2013: [to([-0.52, E, 0.45], 150, -3, 2.8, 'Phòng khách'), to([-0.36, E, 1.3], 120, 0, 1.6), to([-0.36, E, 1.95], 78, 1, 2.6), to([-0.4, E, 3.3], 160, -8, 3.2), to([-0.82, E, 4.5], 126, -12, 2.8), to([-1.1, E, 5.7], 130, -9, 2.8), to([-1.02, E, 6.9], 114, -8, 2.4), to([-0.95, E, 7.55], 30, -8, 2.8)],
  g2018: [to([-0.5, E, 0.5], 160, -7, 2.8, 'Phòng khách'), to([0.12, E, 2.35], 62, -9, 3.0), to([0.0, E, 3.3], 164, -9, 2.8), to([-0.1, E, 3.8], 160, -9, 1.2), to([-0.66, E, 4.5], 124, -13, 2.6), to([-0.9, E, 6.2], 132, -10, 3.0), to([-0.92, E, 7.5], 30, -8, 3.0)],
};
/* one storey's stair, from the eye's height e: up to the landing at a, along the wall to the next at b, back west to the floor at c; s: where the lowest step stands */
const climb = (e, a, b, c, s, going, there) => [cut([s - 0.4, e, 8.72], 88, 10, going), to([s, e, 8.72], 90, 10, 0.9), to([0.94, e + a * 0.89, 8.72], 94, 8, a * 1.9), to([1.33, e + a, 8.80], 158, 10, 1.6), to([1.39, e + b, 9.90], 184, 5, 2.0), to([1.34, e + b, 10.4], 232, 8, 1.4), to([1.06, e + b, 10.42], 264, 8, 0.8), to([-0.16, e + c, 10.42], 268, 0, 2.8), to([-0.5, e + c, 10.42], 232, -5, 1.4, there)];
const REST = late => [to([-0.92, E, 8.75], 100, 4, 3.0, 'Cầu thang'), to([-1.08, E, 9.9], 64, 6, 3.2), to([-0.92, E, 11.2], 178, -4, 3.0), to([-0.795, E, 13.15], 158, -10, 2.8, 'Phòng ăn'), late ? to([-0.525, E, 13.6], 136, -12, 3.4) : to([0.525, E, 13.7], 196, -12, 3.4),
  ...climb(E, 1.65, 2.345, UP, -0.5, 'Lên cầu thang', 'Tầng 2'), to([-0.5, U, 11.4], 184, -5, 2.4, 'Rẽ trái: phòng bà ngoại'), to([-0.475, U, 13.1], 178, -6, 3.0),
  ...(late ? [to([0.725, U, 13.82], 214, -7, 3.0), to([1.375, U, 14.23], 238, -9, 3.4), to([0.525, U, 13.97], 300, -5, 3.4)] : [to([-0.375, U, 14.57], 158, -10, 3.0), to([-0.295, U, 15.57], 40, -8, 3.4), to([-0.175, U, 15.77], 350, -4, 3.2)]),
  cut([-0.55, U, 9.8], 4, -5, 'Rẽ phải: phòng ngủ dài'), to([-0.5, U, 7.9], 0, -5, 3.0), to([0.02, U, 6.6], 6, -12, 3.0), to([0.04, U, 5.1], late ? 322 : 350, -14, 3.2), to([-0.04, U, 4.1], 14, -12, 3.0), to([-0.28, U, 2.4], 344, -5, 3.4),
  ...climb(U, 1.125, 1.6875, TOP - UP, -0.08, 'Lên nữa', 'Tầng 3'), to([-0.55, V, 11.4], 184, -5, 2.4, 'Rẽ trái: sân vườn'), to([-0.5, V, 13.02], 166, -8, 2.6), to([-0.025, V, 13.97], 172, -9, 3.2), to([0.775, V, 14.67], 222, -11, 3.4), to([0.325, V, 15.07], 120, -8, 3.2),
  cut([-0.6, V, 9.5], 4, -4, 'Rẽ phải: phòng ngủ nhỏ'), to([-0.55, V, 7.7], 24, -10, 3.0), to([-0.27, V, 7.08], 40, -14, 3.2)];
const TOUR = Object.fromEntries(Object.entries(LONG).map(([p, walk]) => [p, [...IN(p >= 'e'), ...walk, ...REST(p >= 'e')]]));
let now = meta.start;                                                               // the phase that stands (what the tour goes by)

/* how much further the eye opens on the ground floor than the light's files say: beside the photographs its white walls came out grey */
const DOWN = new Set(['truoc', 'sau', 'thang', 'phong-an']), OPEN = { c2004: 1.12, d2008: 1.12, e2010: 1.1, f2013: 1.38, g2018: 1.38 }, DINING = { chieu: 1.2, sang: 1.2, toi: 1.42 };      // (DINING: that much more in the innermost room, where one lamp has to do over dark wood)
const R = rooms({
  id: meta.id, first: meta.start, room, between, solids: SOLIDS, dots: ph => DOTS[ph], parts: part, seen, sight, whole: 9000,
  dim: (r, hour, ph) => (DOWN.has(r) ? (OPEN[ph] || 1) * (r === 'phong-an' ? DINING[hour] || 1 : 1) : r === 'phong-dai' ? { sang: [1.35, 1.6], chieu: [1.12, 1.25] }[hour]?.[+(ph >= 'e')] || 1 : 1),      // (the long bedroom has its daylight from one end only)
  more({ renderer, scene, set, phase }) {
    now = phase; const glass = set.glass = lookingGlass({ renderer, scene, set, zone: 'truoc' });                    // the great mirror by the doors
    const TURNS = { quat1: 3.4, quat2: 2.6 };                                         // the ceiling fans, turns a second
    return { glass, tick(dt, clock, cam) { for (const n of set.nodes) if (n.userData.node.kind === 'spin') n.rotation.y -= dt * (TURNS[n.userData.node.name] || 3) * Math.PI * 2; glass.tick(cam); }, dispose() { glass.dispose(); } };
  },
});

export default {
  /* since 2010 one comes in by the doors' western pair, and the yard is full of plants: one looks at them, not back at the doors. Before 2010 the grandmother's room is entered looking back at its door wall, as the pictures of 2003 do */
  meta, views: { ...VIEWS, ...Object.fromEntries(Object.entries({ 'san': [p => p >= 'e', [-0.5, E, -0.62, 26, -13]], 'phong-khach': [p => p >= 'e', [-0.66, E, 0.5, 154, -8]], 'phong-ba': [p => p < 'e', [-0.075, U, 15.97, 338, -7]] }).map(([id, [when, pose]]) => [id, { ...VIEWS[id], get pose() { return when(now) ? pose : VIEWS[id].pose; } }])) }, start: 'phong-khach', floor,
  bounds: { x0: -1.46, x1: 1.72, z0: -8.5, z1: 17.4 }, near: 0.06, far: 900, speed: 1.3, tapRange: 8,
  /* the strip before the sheet-iron gate, faced from inside: walked at, it lets him out into the street */
  gate: [-1.505, -8.62, -0.53, -8.05, 0, 0],
  light: daylight(SKY, SUN_AT, 5), get tour() { return TOUR[now] || TOUR[meta.start]; }, card, notes, ahead: R.ahead, build: R.build,
};
