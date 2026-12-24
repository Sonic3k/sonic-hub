/* The house behind the shop on Cầu Gỗ, from the 1990s to 2018, in seven phases (meta.js). The rooms were made beforehand from
   the family's photographs (data/make: house_make.py has the shapes, bake_house.py the light at each hour) and are read by
   engine/rooms.js; here is what is the place's own: where one stands, the tour, the dots, what turns. EVIDENCE.md says what rests on what. */
import { rooms, daylight } from '../../engine/rooms.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';
import meta from './meta.js';
import { SOLIDS } from './solids.js';
import { VIEWS, DOTS, UP, floor, room } from './plan.js';
import { card, notes } from './cards.js';

const E = 1.5, U = UP + 1.5, tour = [
  { p: [-1.36, E, -9.0], h: 180, pitch: -3, t: 0.01, cut: true, label: 'Lối vào' },
  { p: [-1.36, E, -9.0], h: 180, pitch: -3, t: 1.6 },
  { p: [-1.36, E, -3.5], h: 176, pitch: -2, t: 5.0 },
  { p: [-1.25, E, -2.6], h: 118, pitch: 0, t: 2.4, label: 'Sân trời' },
  { p: [-0.3, E, -1.9], h: 100, pitch: 14, t: 3.0 },
  { p: [0.78, E, -1.1], h: 178, pitch: -4, t: 3.2 },
  { p: [1.08, E, 0.55], h: 184, pitch: -5, t: 2.8, label: 'Phòng khách' },
  { p: [1.1, E, 1.5], h: 232, pitch: -9, t: 2.6 },
  { p: [0.95, E, 1.7], h: 196, pitch: -6, t: 2.8 },
  { p: [0.55, E, 3.35], h: 150, pitch: -6, t: 3.2 },
  { p: [-1.02, E, 4.6], h: 110, pitch: -7, t: 3.2, cut: true },
  { p: [-1.12, E, 6.6], h: 120, pitch: -7, t: 3.4 },
  { p: [-1.12, E, 7.9], h: 20, pitch: -6, t: 3.0 },
  { p: [-1.05, E, 8.6], h: 100, pitch: 4, t: 3.0, label: 'Cầu thang' },
  { p: [-0.8, E, 9.9], h: 180, pitch: -4, t: 2.4 },
  { p: [-0.74, E, 11.1], h: 150, pitch: -12, t: 2.4, label: 'Bếp' },
  { p: [-0.70, E, 11.1], h: 110, pitch: -10, t: 3.0 },
  { p: [-1.15, U, 7.7], h: 40, pitch: -8, t: 0.01, cut: true, label: 'Tầng trên' },
  { p: [0.2, U, 7.5], h: 330, pitch: -9, t: 3.4 },
  { p: [0.3, U, 6.1], h: 310, pitch: -7, t: 2.0 },
  { p: [-0.2, U, 5.3], h: 300, pitch: -6, t: 2.0 },
  { p: [-1.02, U, 4.9], h: 0, pitch: -8, t: 2.4 },
  { p: [-1.02, U, 3.95], h: 34, pitch: -13, t: 2.4 },
  { p: [0.25, U, 3.1], h: 336, pitch: -8, t: 3.4 },
];

const R = rooms({
  id: meta.id, first: meta.start, room, solids: SOLIDS, dots: ph => DOTS[ph],
  more({ set }) {
    const TURNS = { quat1: 3.4, quat2: 2.6 };                                         // the ceiling fans, turns a second
    return { tick(dt) { for (const n of set.nodes) if (n.userData.node.kind === 'spin') n.rotation.y -= dt * (TURNS[n.userData.node.name] || 3) * Math.PI * 2; } };
  },
});

export default {
  meta, views: VIEWS, start: 'phong-khach', floor,
  bounds: { x0: -1.86, x1: 1.62, z0: -9.5, z1: 14.1 }, near: 0.06, far: 900, speed: 1.3, tapRange: 8,
  /* the strip before the sheet-iron gate, faced from inside: walked at, it lets him out into the street */
  gate: [-1.9, -9.6, -0.82, -9.02, 0, 0],
  light: daylight(SKY, SUN_AT, 5), tour, card, notes, ahead: R.ahead, build: R.build,
};
