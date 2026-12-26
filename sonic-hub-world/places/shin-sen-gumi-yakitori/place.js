/* Shin-Sen-Gumi Yakitori, Gardena, noon of 6/5/2021: a lunch on a table outdoors. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const grey = { top: '#c3c9d1', mid: '#cdd2d8', horizon: '#d6d9dc', ground: '#77787a', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#ffffff', '#ffffff'] }, down = [-0.30, -1, 0.42], [X, , Z] = P.EYE;
export default {
  meta, near: 0.02, far: 20, views: P.VIEWS, start: 'cua', bounds: { x0: X - 0.02, x1: X + 0.03, z0: Z - 0.10, z1: Z + 0.04 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [0.03, 0.78, -0.24], left: -0.45, right: 0.45, top: 0.45, bottom: -0.45, near: 0.1, far: 3, back: 1.2, normalBias: 0.0015, bias: -0.0002 }, lamps: {},
    hours: { trua: { dir: down, sky: grey, sun: ['#fbfaf6', 0.95], hemi: ['#f3f2ee', '#7d766c', 1.40], room: ['#d3d5d8', '#dddedd', '#6a6866', '#ffffff'], env: 0.6, exposure: 0.95, lamps: {}, lit: false } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
