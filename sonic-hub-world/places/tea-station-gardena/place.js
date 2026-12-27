/* Tea Station, Gardena, two evenings, 28/12/2019 and 9/2/2020: his seat at the table of each. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const night = { top: '#141218', mid: '#1a171c', horizon: '#241f22', ground: '#15121a', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#000000', '#000000'] }, down = [-0.18, -1, -0.24], [X, , Z] = P.EYE;
export default {
  meta, near: 0.03, far: 40, views: P.VIEWS, start: 'cua', bounds: { x0: X, x1: X + 0.08, z0: Z - 0.14, z1: Z + 0.12 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [0, 0.8, -0.3], left: -1.3, right: 1.3, top: 1.3, bottom: -1.3, near: 0.1, far: 5, back: 2.0, normalBias: 0.004, bias: -0.0004 }, lamps: {},
    hours: { muon: { dir: [-0.12, -1, -0.10], sky: night, sun: ['#ffe0b0', 1.0], hemi: ['#f3e2c2', '#8a6a4a', 1.15], room: ['#6a5a40', '#8a744e', '#2c211a', '#ffe4b8'], env: 0.36, exposure: 0.92, lamps: {}, lit: true }, toi: { dir: down, sky: night, sun: ['#ffe4b8', 1.3], hemi: ['#f0dcb4', '#5a4634', 0.72], room: ['#8a7448', '#a98d5c', '#3a2a20', '#ffe9bc'], env: 0.42, exposure: 0.92, lamps: {}, lit: true } } },
  build({ scene, shared, ctx, phase }) { const shop = buildShop({ ctx, scene, shared, day: phase || meta.start }), eye = new THREE.Vector3(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, phase: shop.day, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
