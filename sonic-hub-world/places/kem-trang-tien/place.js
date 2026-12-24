/* The ice-cream hall at 35 Tràng Tiền, 2008 to 2018, in four phases (meta.js). Its shapes and light were made beforehand (data/make:
   kem.py, bake_kem.py) and are read by engine/rooms.js. EVIDENCE.md says what rests on what. */
import { rooms, daylight } from '../../engine/rooms.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';
import meta from './meta.js';
import { SOLIDS } from './solids.js';
import { VIEWS, DOTS, room } from './plan.js';
import { card, notes } from './cards.js';

const E = 1.5, tour = [
  { p: [0.9, E, -4.1], h: 184, pitch: 10, t: 0.01, cut: true, label: 'Trước cửa' },
  { p: [0.9, E, -4.0], h: 184, pitch: 6, t: 3.0 },
  { p: [1.9, E, -1.0], h: 182, pitch: 3, t: 3.2 },
  { p: [1.9, E, 5.2], h: 184, pitch: 2, t: 4.6, label: 'Lối vào' },
  { p: [1.5, E, 9.8], h: 186, pitch: 4, t: 3.8, label: 'Nhà để xe' },
  { p: [0.4, E, 12.6], h: 262, pitch: 0, t: 3.4, label: 'Bên hông' },
  { p: [0.5, E, 16.0], h: 120, pitch: -4, t: 3.6 },
  { p: [0.5, E, 20.4], h: 178, pitch: 3, t: 4.0 },
  { p: [0.2, E, 24.0], h: 180, pitch: 4, t: 3.6, label: 'Quầy kem' },
  { p: [1.5, E, 26.0], h: 60, pitch: -2, t: 3.0 },
  { p: [1.6, E, 26.1], h: 6, pitch: 2, t: 3.2, label: 'Nhìn ra phố' },
];
const R = rooms({ id: meta.id, first: meta.start, room, solids: SOLIDS, dots: ph => DOTS[ph], speed: 1.6,
  dim: (r, h) => (r === 'pho' && h !== 'toi' ? 0.6 : 1) });                         // (from the kerb the boards stand in the street's own light: the eye keeps to them)

export default {
  meta, views: VIEWS, start: 'trong-nha',
  bounds: { x0: -13.6, x1: 13.6, z0: -4.62, z1: 33.6 }, near: 0.06, far: 900, speed: 1.5, tapRange: 14,
  /* the strip along the kerb, faced from the hall: walked at, it lets him out into the street */
  gate: [-4.2, -4.62, 4.2, -4.1, 0, 0],
  light: daylight(SKY, SUN_AT, 16.7), tour, card, notes, ahead: R.ahead, build: R.build,
};
