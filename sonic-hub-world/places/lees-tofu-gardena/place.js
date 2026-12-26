/* Lee's Tofu, Gardena, the evening of 17/4/2022: his seat at the table. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const night = { top: '#171516', mid: '#1c191a', horizon: '#242020', ground: '#151314', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#ffffff', '#ffffff'] }, down = [0.26, -1, 0.10], [X, , Z] = P.EYE;
export default {
  meta, near: 0.03, far: 40, views: P.VIEWS, start: 'cua', bounds: { x0: X - 0.03, x1: X + 0.04, z0: Z - 0.08, z1: Z + 0.05 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [0.0, 0.8, -0.24], left: -0.9, right: 0.9, top: 0.9, bottom: -0.9, near: 0.1, far: 5, back: 2.0, normalBias: 0.003, bias: -0.0003 }, lamps: {},
    hours: { toi: { dir: down, sky: night, sun: ['#fff2e0', 1.35], hemi: ['#f3eee6', '#6a5444', 0.85], room: ['#8f8578', '#c9bca8', '#4a3a2e', '#fff2da'], env: 0.45, exposure: 0.95, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
