/* The house behind the shop on Cầu Gỗ, from the 1990s to 2018, in seven phases (meta.js). The rooms were made beforehand from
   the family's photographs (data/make: house_make.py has the shapes, bake_house.py the light at each hour) and are read by
   engine/rooms.js; here is what is the place's own: where one stands, the tour, the dots, what turns. EVIDENCE.md says what rests on what. */
import { rooms, daylight } from '../../engine/rooms.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';
import meta from './meta.js';
import { SOLIDS } from './solids.js';
import { VIEWS, DOTS, UP, floor, room } from './plan.js';
import { card, notes } from './cards.js';

/* The walk the tour takes. In by the passage, across the yard; through the long room as its things stood in that time; the stair, the kitchen; above, the back room, the front one, the terrace. */
const E = 1.5, U = UP + 1.5, cut = (p, h, pitch, label) => ({ p, h, pitch, t: 0.01, cut: true, ...(label && { label }) }), to = (p, h, pitch, t, label) => ({ p, h, pitch, t, ...(label && { label }) });
const IN = [cut([-1.36, E, -9.0], 180, -3, 'Lối vào'), to([-1.36, E, -9.0], 180, -3, 1.6), to([-1.36, E, -3.5], 176, -2, 5.0), to([-1.25, E, -2.5], 112, -8, 2.6, 'Sân trời'), to([-0.3, E, -1.6], 40, -8, 3.4), to([0.72, E, -1.1], 176, -4, 3.4)];
const LONG = {
  sofa: [to([0.9, E, 0.6], 200, -6, 2.8, 'Phòng khách'), to([1.02, E, 1.6], 262, -12, 3.0), to([0.72, E, 2.9], 196, -6, 3.4), to([0.62, E, 3.9], 168, -6, 2.6), cut([-0.95, E, 4.5], 118, -7), to([-1.12, E, 6.3], 104, -8, 3.6), to([-1.12, E, 7.8], 24, -6, 3.2)],
  office: [to([0.72, E, 0.6], 214, -8, 2.8, 'Phòng khách'), to([0.66, E, 1.9], 238, -12, 3.0), to([0.62, E, 3.6], 170, -5, 3.0), to([-0.6, E, 5.0], 100, -6, 3.2), to([-0.35, E, 6.7], 84, -6, 2.4), to([-1.12, E, 7.8], 24, -6, 2.6)],
  bench: [to([0.72, E, 0.6], 204, -7, 2.8, 'Phòng khách'), to([0.78, E, 2.2], 250, -14, 3.2), to([0.50, E, 3.5], 176, -6, 3.0), to([-0.3, E, 5.0], 112, -9, 3.0), to([-1.12, E, 7.8], 24, -6, 3.4)],
  wall: [to([0.4, E, 0.6], 190, -6, 2.8, 'Phòng khách'), to([-0.2, E, 3.0], 166, -9, 3.6), to([-1.15, E, 4.6], 122, -12, 3.0), to([-1.12, E, 7.4], 40, -9, 3.6)],
  across: [to([0.5, E, 0.6], 190, -5, 2.8, 'Phòng khách'), to([-0.1, E, 1.3], 64, -4, 3.2), to([-0.9, E, 3.1], 168, -8, 3.4), to([-0.95, E, 5.2], 128, -10, 3.0), to([-1.12, E, 7.4], 38, -9, 3.6)],
};
const REST = late => [to([-1.05, E, 8.6], 100, 4, 3.0, 'Cầu thang'), to([-0.8, E, 9.9], 180, -4, 2.4), to([-0.74, E, 11.0], 150, -12, 2.4, 'Bếp'), to([late ? 0.45 : 0.2, E, 11.5], late ? 212 : 150, -12, 3.2),
  cut([-1.15, U, 8.0], 40, -8, 'Tầng trên'), to([-0.35, U, 7.8], 4, -8, 3.2), to([0.0, U, 6.0], 6, -7, 2.8), ...(late ? [to([0.1, U, 4.2], 24, -10, 2.8), to([0.15, U, 3.2], 78, -9, 3.0), to([0.2, U, 3.0], 330, -14, 3.0)] : [to([0.06, U, 4.9], 2, -4, 2.4), to([0.04, U, 4.12], 346, -8, 1.8), to([-0.86, U, 3.9], 342, -10, 2.2), to([-0.8, U, 2.6], 30, -12, 3.0)]),
  cut([-1.15, U, 9.6], 176, -4, 'Sân thượng'), to([-1.15, U, 11.0], 160, -10, 3.4), to([-0.1, U, 11.2], 176, -8, 3.0), to([0.7, U, 11.9], 226, -10, 3.4)];
const TOUR = { a1995: [...IN, ...LONG.sofa, ...REST(false)], b1999: [...IN, ...LONG.sofa, ...REST(false)], c2004: [...IN, ...LONG.office, ...REST(false)], d2008: [...IN, ...LONG.bench, ...REST(false)], e2010: [...IN, ...LONG.wall, ...REST(true)], f2013: [...IN, ...LONG.across, ...REST(true)], g2018: [...IN, ...LONG.wall, ...REST(true)] };
let now = meta.start;                                                               // the phase that stands (what the tour goes by)

const R = rooms({
  id: meta.id, first: meta.start, room, solids: SOLIDS, dots: ph => DOTS[ph],
  more({ set, phase }) {
    now = phase;
    const TURNS = { quat1: 3.4, quat2: 2.6 };                                         // the ceiling fans, turns a second
    return { tick(dt) { for (const n of set.nodes) if (n.userData.node.kind === 'spin') n.rotation.y -= dt * (TURNS[n.userData.node.name] || 3) * Math.PI * 2; } };
  },
});

export default {
  /* since 2010 the yard is full of plants: one looks at them, not back at the doors. Before 2010 a wardrobe stood in the middle of the front room: one looks past it, along the wall */
  meta, views: { ...VIEWS, 'san': { ...VIEWS['san'], get pose() { return now >= 'e' ? [-1.3, E, -0.7, 55, -12] : VIEWS['san'].pose; } }, 'gac-truoc': { ...VIEWS['gac-truoc'], get pose() { return now < 'e' ? [-1.2, U, 3.85, 14, -12] : VIEWS['gac-truoc'].pose; } } }, start: 'phong-khach', floor,
  bounds: { x0: -1.86, x1: 1.62, z0: -9.5, z1: 14.1 }, near: 0.06, far: 900, speed: 1.3, tapRange: 8,
  /* the strip before the sheet-iron gate, faced from inside: walked at, it lets him out into the street */
  gate: [-1.9, -9.6, -0.82, -9.02, 0, 0],
  light: daylight(SKY, SUN_AT, 5), get tour() { return TOUR[now] || TOUR[meta.start]; }, card, notes, ahead: R.ahead, build: R.build,
};
