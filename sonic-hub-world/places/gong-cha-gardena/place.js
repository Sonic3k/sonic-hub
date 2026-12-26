/* Gong Cha, S Western Ave, Gardena, the evening sun of 5/4/2022: the shop as he saw it at 18:18. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const sky = { top: '#c9d3df', mid: '#efe4cf', horizon: '#ffeecb', ground: '#a99f8c', sun: '#fff0c8', glow: '#ffd89a', stars: 0, bands: 0, clouds: [0, '#ffffff', '#ffffff'] };
export default {
  meta, near: 0.04, far: 60, views: P.VIEWS, start: 'cua', bounds: { x0: -1.62, x1: 0.95, z0: -4.55, z1: 0.36 }, speed: 1.1, tapRange: 7, notes, sayYear, card,
  light: { sun: P.SUN, shadow: { center: [-1.2, 0.9, -2.2], left: -3.3, right: 3.3, top: 4.1, bottom: -1.7, near: 0.1, far: 12, back: 5, normalBias: 0.008, bias: -0.0006 }, lamps: {},
    hours: { chieu: { dir: P.SUN, sky, sun: ['#ffe9c4', 5.4], hemi: ['#dfe1e8', '#b5b1ab', 0.95], room: ['#7d7c80', '#b9b6b2', '#6b6970', '#fff2d8'], env: 0.36, exposure: 1.0, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }); return { setYear() {}, setHour() {}, setDate() {}, door() {}, shop }; },
};
