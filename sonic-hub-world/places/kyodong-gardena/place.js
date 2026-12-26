/* KyoDong Noodles, Gardena, May 2021: two trays on its table. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const grey = { top: '#4a4a4c', mid: '#565452', horizon: '#625e5a', ground: '#3a3734', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#000000', '#000000'] }, down = [0.22, -1, 0.24], [X, , Z] = P.EYE;
const lit = { dir: down, sky: grey, sun: ['#fff8ee', 1.35], hemi: ['#f3f3f2', '#6a5a4a', 0.95], room: ['#a8a6a2', '#d3d2ce', '#5a4e42', '#fff8ec'], env: 0.5, exposure: 0.95, lamps: {}, lit: true };
export default {
  meta, near: 0.02, far: 20, views: P.VIEWS, start: 'cua', bounds: { x0: X - 0.02, x1: X + 0.03, z0: Z - 0.06, z1: Z + 0.04 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [0, 0.78, -0.18], left: -0.45, right: 0.45, top: 0.45, bottom: -0.45, near: 0.1, far: 3, back: 1.2, normalBias: 0.0015, bias: -0.0002 }, lamps: {}, hours: Object.fromEntries(meta.hours.map(h => [h.id, lit])) },
  build({ scene, ctx, phase }) { const shop = buildShop({ ctx, scene, day: phase || meta.start }), eye = new THREE.Vector3(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, phase: shop.day, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
