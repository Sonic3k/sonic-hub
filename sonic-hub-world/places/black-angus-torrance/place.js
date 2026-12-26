/* Black Angus Steakhouse, Torrance, the evening of 28/5/2022: his seat at the table, five looks at it by the clock. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const night = { top: '#120c09', mid: '#17100c', horizon: '#20160f', ground: '#120d0a', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#000000', '#000000'] }, down = [-0.30, -1, -0.16], [X, , Z] = P.EYE;
const eve = { dir: down, sky: night, sun: ['#fff0dc', 1.6], hemi: ['#f4ebdf', '#7d6550', 0.86], room: ['#6b4a30', '#a87a4a', '#3a2416', '#ffdca8'], env: 0.34, exposure: 0.95, lamps: {}, lit: true };
export default {
  meta, near: 0.03, far: 40, views: P.VIEWS, start: 'cua', bounds: { x0: X - 0.11, x1: X + 0.05, z0: Z - 0.28, z1: Z + 0.06 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [0.10, 0.8, -0.45], left: -0.9, right: 0.9, top: 0.9, bottom: -0.9, near: 0.1, far: 5, back: 1.5, normalBias: 0.003, bias: -0.0003 }, lamps: {}, hours: Object.fromEntries(meta.hours.map(h => [h.id, eve])) },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3(); return { setYear() {}, setHour(id) { shop.course(id); }, setDate() {}, door() {}, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
