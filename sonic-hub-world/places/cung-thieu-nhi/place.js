/* The Children's Palace on Lý Thái Tổ from inside, as it stood between 1999 and 2014. Its shapes and light were made beforehand (data/make: cung.py,
   bake_cung.py) and are read by engine/rooms.js; the house and its yard from outside are the region's (places/ha-noi/bo-ho). EVIDENCE.md says what rests on what. */
import { rooms, daylight } from '../../engine/rooms.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';
import meta from './meta.js';
import { SOLIDS } from './solids.js';
import { VIEWS, DOTS, DOWN, floor, room } from './plan.js';
import { card, notes } from './cards.js';

const E = 1.5, D = DOWN + E, tour = [
  { p: [41.0, D, 1.35], h: 296, pitch: 5, t: 0.01, cut: true, label: 'Sảnh tầng 2' },
  { p: [40.4, D, 1.0], h: 330, pitch: 8, t: 3.0 },
  { p: [40.4, D, -0.4], h: 350, pitch: 10, t: 2.4 },
  { p: [40.4, -0.3, -4.5], h: 340, pitch: 4, t: 5.0, label: 'Cầu thang' },
  { p: [38.0, -0.3, -5.2], h: 0, pitch: 4, t: 3.4 },
  { p: [37.5, -0.3, -4.9], h: 172, pitch: 8, t: 3.0 },
  { p: [37.5, E, -0.3], h: 184, pitch: 0, t: 5.0 },
  { p: [35.4, E, 1.3], h: 270, pitch: -3, t: 3.2, label: 'Hành lang tầng 3' },
  { p: [31.4, E, 1.5], h: 300, pitch: 4, t: 3.6 },
  { p: [30.5, E, 0.4], h: 340, pitch: -2, t: 2.4 },
  { p: [30.5, E, -1.6], h: 262, pitch: -7, t: 2.6, label: 'Phòng vẽ' },
  { p: [28.2, E, -1.0], h: 246, pitch: -9, t: 3.4 },
  { p: [30.0, E, -1.7], h: 130, pitch: -3, t: 3.0 },
  { p: [30.4, E, -0.5], h: 176, pitch: -3, t: 1.6 },
  { p: [30.2, E, 1.3], h: 250, pitch: -3, t: 2.6 },
  { p: [18.0, E, 1.25], h: 268, pitch: -3, t: 8.0 },
  { p: [15.0, E, 1.4], h: 190, pitch: 6, t: 3.0 },
  { p: [15.0, E, 4.2], h: 130, pitch: -8, t: 3.2, label: 'Phòng bóng bàn' },
  { p: [15.0, E, 7.4], h: 60, pitch: -10, t: 3.4 },
  { p: [15.0, E, 7.0], h: 300, pitch: -10, t: 3.0 },
];
const R = rooms({
  id: meta.id, first: meta.start, room, solids: SOLIDS, dots: () => DOTS,
  more: ({ set }) => ({ tick(dt) { for (const n of set.nodes) if (n.userData.node.kind === 'spin') n.rotation.y -= dt * 3 * Math.PI * 2; } }),
});

export default {
  meta, views: VIEWS, start: 'cau-thang', floor,
  bounds: { x0: 0.25, x1: 41.75, z0: -6.0, z1: 8.7 }, near: 0.06, far: 900, speed: 1.5, tapRange: 14,
  /* the strip before the terrace door, faced from inside: walked at, it lets him out onto the terrace */
  gate: [41.1, 0.4, 42.0, 2.1, 90, DOWN],
  light: daylight(SKY, SUN_AT, 8.5), tour, card, notes, ahead: R.ahead, build: R.build,
};
