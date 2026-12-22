/* A seat at a conveyor sushi counter on the evening of 16/4/2022: the place as the engine sees it. He sits (`still`, meta.js) and looks round; the belt runs. An inside of the atlas's South Bay
   with no door in the world yet (README: "sushi-sumo-gardena"). */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildSeat } from './room.js';
import { beltAt } from './things.js';
import { card, notes, sayYear } from './cards.js';

const [X, , Z] = P.SEAT, D = '#050506';
const sky = { top: D, mid: D, horizon: D, ground: D, sun: '#000000', glow: '#000000', stars: 0, clouds: [0, D, D] }, down = [-0.16, -1, -0.30];
const light = {
  sun: down, shadow: { center: [0, P.COUNTER, -0.35], left: -1.5, right: 1.5, top: 1.5, bottom: -1.5, near: 0.05, far: 4, back: 1.8, normalBias: 0.006, bias: -0.0004 }, lamps: {},
  hours: { toi: { dir: down, sky, sun: ['#ffeedd', 1.5], hemi: ['#ffeedd', '#7a5a3c', 0.75], room: ['#b9ab98', '#8d7a66', '#5d4630', '#fff0d8'], env: 0.6, exposure: 1, lamps: {}, lit: true } },
};
/* a moment asked for in the address (?at=, Vietnam's clock, to the second if it says one) sets where the belt stands; without one it is the beginning of his clip */
function asked() {
  const m = typeof location === 'undefined' ? null : /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)(?::(\d\d))?/.exec(new URLSearchParams(location.search).get('at') || '');
  return m ? new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5], +(m[6] ?? 0)) + meta.tz * 3600e3).toISOString().slice(0, 19) : null;
}

export default {
  meta, views: P.VIEWS, start: 'cua',
  bounds: { x0: X, x1: X, z0: Z, z1: Z }, tapRange: 6, light, notes, sayYear, card,
  build({ scene, shared, ctx, renderer }) {
    const b = new Builder(shared), seat = buildSeat({ b, ctx, scene, shared, renderer }); b.build(scene); seat.setDate(beltAt(asked() || P.RUN.begins));
    return { setYear() {}, setHour() {}, setDate(d) { seat.setDate(beltAt(d)); }, door() {}, animate(dt) { seat.run(dt); }, seat };
  },
};
