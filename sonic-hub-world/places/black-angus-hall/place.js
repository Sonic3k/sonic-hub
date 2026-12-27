/* The waiting hall of Black Angus Steakhouse, Torrance, on 28/5/2022, 17:34 to 17:42, before the table (black-angus-torrance). An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear, table } from './cards.js';

const dim = { top: '#120c09', mid: '#17100c', horizon: '#20160f', ground: '#120d0a', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#000000', '#000000'] }, down = [-0.05, -1, -0.06];
export default {
  meta, near: 0.04, far: 60, views: P.VIEWS, start: 'cua', bounds: { x0: P.WEST + 0.28, x1: 2.6, z0: 0.32, z1: P.SOUTH - 0.3 }, floor: () => 0, speed: 1.1, tapRange: 8, notes, sayYear, card,
  /* past the stand at the partition's end one is led to the table */
  gate: [1.75, 0.3, 2.6, 1.25, 90, 0], onward: table,
  light: { sun: down, shadow: { center: [-0.6, 0.9, 4.6], left: -3.6, right: 3.6, top: 3.4, bottom: -3.4, near: 0.1, far: 9, back: 3.6, normalBias: 0.008, bias: -0.0005 }, lamps: {},
    hours: { chieu: { dir: down, sky: dim, sun: ['#ffe9c8', 0.9], hemi: ['#f2e2cc', '#7a6350', 0.92], room: ['#5a3d28', '#8a6440', '#33241a', '#ffd9a4'], env: 0.30, exposure: 1.05, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }); return { setYear() {}, setHour() {}, setDate() {}, door() {}, shop }; },
};
