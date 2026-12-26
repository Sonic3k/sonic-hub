/* Mo-Mo-Paradise, Torrance, noon of 21/8/2022: the table with the pot, and the drinks' corner. An inside of the atlas's South Bay (README: "insides of the places he ate at"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const day = { top: '#c9d3dc', mid: '#d3dbe2', horizon: '#dfe3e6', ground: '#6d675f', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0, '#ffffff', '#ffffff'] }, down = [0.34, -1, 0.30], [X, , Z] = P.EYE;
export default {
  meta, near: 0.03, far: 30, views: P.VIEWS, start: 'cua', bounds: { x0: X, x1: X + 0.02, z0: Z, z1: Z + 0.10 }, tapRange: 9, notes, sayYear, card,
  light: { sun: down, shadow: { center: [-0.36, 0.8, -0.45], left: -1.3, right: 1.3, top: 1.3, bottom: -1.3, near: 0.1, far: 5, back: 2.0, normalBias: 0.003, bias: -0.0003 }, lamps: {},
    hours: { trua: { dir: down, sky: day, sun: ['#fff6ea', 1.55], hemi: ['#eef2f6', '#6a5644', 0.72], room: ['#b9c2cc', '#cfd0cc', '#5a4a3c', '#fff6e2'], env: 0.42, exposure: 0.92, lamps: {}, lit: true } } },
  build({ scene, shared, ctx }) { const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3(); let t = 0; return { setYear() {}, setHour() {}, setDate() {}, door() {}, animate(dt, clock, camera) { t += dt || 0; if (camera) { shop.see(scene.worldToLocal(eye.copy(camera.position))); shop.step(t, camera.position); } }, shop }; },
};
