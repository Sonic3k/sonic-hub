/* Shin-Sen-Gumi, the ramen house, Gardena, the evening of 11/4/2022: his seat at the table. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const night = { top: '#1a1622', mid: '#1f1a26', horizon: '#2a2330', ground: '#15121a', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#000000', '#000000'] }, down = [-0.22, -1, -0.30], [X, , Z] = P.EYE;
export default {
  meta, near: 0.03, far: 40, views: P.VIEWS, start: 'cua', bounds: { x0: X - 0.07, x1: X + 0.02, z0: Z, z1: Z + 0.10 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [-0.4, 0.8, -0.6], left: -1.7, right: 1.7, top: 1.7, bottom: -1.7, near: 0.1, far: 5, back: 2.1, normalBias: 0.004, bias: -0.0004 }, lamps: {},
    hours: { toi: { dir: down, sky: night, sun: ['#ffe8cb', 1.5], hemi: ['#d2cbe6', '#6a5548', 0.95], room: ['#5b5168', '#8f86a6', '#3b2c24', '#ffe6c2'], env: 0.36, exposure: 1.05, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
