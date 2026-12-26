/* R&B Tea, Gardena, the noon of 6/4/2022: the shop as he saw it from just inside its door. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const grey = { top: '#cfd8e2', mid: '#dfe5ea', horizon: '#eceff0', ground: '#a9a7a2', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#ffffff', '#ffffff'] };
/* the light that throws shadows stands for the day outside the panes: it comes in from the south, his left, a little down (the noon's sun itself falls on the roof over the walk) */
const day = [1, -0.62, 0.10];
export default {
  meta, near: 0.04, far: 60, views: P.VIEWS, start: 'cua', bounds: { x0: -1.22, x1: 0.62, z0: -4.95, z1: 1.35 }, speed: 1.1, tapRange: 7, notes, sayYear, card,
  light: { sun: day, shadow: { center: [0.6, 0.8, -2.4], left: -4.6, right: 4.6, top: 3.2, bottom: -3.2, near: 0.1, far: 9, back: 4, normalBias: 0.02, bias: -0.0004 }, lamps: {},
    hours: { trua: { dir: day, sky: grey, sun: ['#f3f7fd', 1.15], hemi: ['#e6edf4', '#8f867a', 0.75], room: ['#5a5c60', '#8b8478', '#2a2a2c', '#eef4fa'], env: 0.42, exposure: 1.05, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }); return { setYear() {}, setHour() {}, setDate() {}, door() {}, shop }; },
};
