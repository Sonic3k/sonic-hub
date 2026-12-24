/* The forecourt of Phước Lộc Thọ on his two days: the car park on the morning of 29/8/2015, the flower market on 30/1/2022. The place as the engine sees it: out of doors, flat, a place of its own outside
   the baked South Bay (README: "phuoc-loc-tho"). The days share the ground and the front; the cars or the tents, and the sky, are the day's (build: phase; lightOf). */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { ground, front, around } from './shell.js';
import { buildMarket } from './market.js';
import { card, notes } from './cards.js';

const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/* The sun over 33.7446° N, 117.97° W: 29/8/2015 10:43 at 122°, 51.5° up; 30/1/2022 13:57 at 212°, 32.3° up (his own shadow in IMG_8937 lies that way) */
export const SUN = { '2015-08-29': [121.8, 51.5], '2022-01-30': [211.8, 32.3] };
const shadow = { center: [6, 1.5, -10], left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 220, back: 100, follow: 8, bias: -0.0005, normalBias: 0.035 };
const day = (id, h) => ({ sun: from(...SUN[id]), outdoor: true, shadow, lamps: {}, hours: { ngay: { lamps: {}, lit: false, ...h } } });
const LIGHTS = {
  '2015-08-29': day('2015-08-29', { sky: { top: '#2f6fc4', mid: '#6fa6dc', horizon: '#c9dbe6', ground: '#8a8780', sun: '#fff7e6', glow: '#8a8468', stars: 0, bands: 0 }, sun: ['#fff0d8', 3.9], hemi: ['#c9dcf2', '#a39a8a', 1.7], room: ['#c4c8cb', '#aaa498', '#7d756a', '#ffffff'], env: 0.6, exposure: 0.95, fog: ['#c5d5df', 160, 1500] }),
  '2022-01-30': day('2022-01-30', { sky: { top: '#174f9f', mid: '#3f82cc', horizon: '#b3d2e8', ground: '#8a8780', sun: '#fff4dc', glow: '#8d8062', stars: 0, bands: 0 }, sun: ['#ffe6c2', 4.0], hemi: ['#bcd3ef', '#a2937f', 1.6], room: ['#c4c8cb', '#aaa498', '#7d756a', '#ffffff'], env: 0.55, exposure: 0.95, fog: ['#b5cede', 160, 1500] }),
};
let now = meta.start;                                               // the day the place stands in: it says where he stands when he comes at a moment
export default {
  meta, near: 0.1, far: 1200, views: P.VIEWS, get start() { return now === '2015-08-29' ? 'bai-xe' : 'tuong-da'; }, get arrive() { return now === '2015-08-29' ? 'bai-xe' : 'tuong-da'; },
  bounds: P.BOUNDS, floor: (x, z) => (z > P.Z(-42) ? 0.146 : 0), speed: 1.5, tapRange: 18, light: LIGHTS[meta.start], lightOf: id => LIGHTS[id], notes, card,
  build({ scene, shared, ctx, phase }) {
    now = phase || meta.start; const b = new Builder(shared); ground(b); front(b); around(b, scene); const market = buildMarket({ b, scene, day: now });
    for (const [e0, e1, n] of [[84.4, 118.2, -9.55], [85, 118, -28.6]]) b.solid(P.X(e0), 0, P.Z(n) - 0.6, P.X(e1), 1, P.Z(n) + 0.6);
    b.build(scene); ctx.hot.push({ id: 'ra-ngoai', pos: [P.X(125.4), 1.35, P.Z(9.2)], r: 0.5 });
    return { setYear() {}, setHour() {}, setDate() {}, door() {}, hall: market, phase: now };
  },
};
