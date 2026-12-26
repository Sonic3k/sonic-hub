/* Tofu Village, Gardena, noon of 10/5/2021: his seat at the table. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const day = { top: '#cfd3d6', mid: '#d6d6d2', horizon: '#dedad2', ground: '#6d5f52', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#ffffff', '#ffffff'] }, down = [-0.24, -1, 0.22], [X, , Z] = P.EYE;
export default {
  meta, near: 0.03, far: 40, views: P.VIEWS, start: 'cua', bounds: { x0: X - 0.05, x1: X + 0.02, z0: Z - 0.14, z1: Z + 0.10 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [0.05, 0.8, -0.55], left: -0.9, right: 0.9, top: 0.9, bottom: -0.9, near: 0.1, far: 5, back: 2.0, normalBias: 0.003, bias: -0.0003 }, lamps: {},
    hours: { trua: { dir: down, sky: day, sun: ['#fff4e4', 1.35], hemi: ['#eef0f0', '#6a5444', 0.85], room: ['#c6b7a4', '#d9c4aa', '#5a4636', '#fff2da'], env: 0.45, exposure: 0.95, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); }, shop }; },
};
