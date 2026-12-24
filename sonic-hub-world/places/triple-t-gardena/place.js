/* Triple-T, Gardena, the afternoon of 14/1/2022: his seat, and the spot before the shop where he took its front. He sits (`still`, meta.js) and looks round; the second spot is reached from the list, through the dark.
   An inside of the atlas's South Bay with no door in the world yet (README: "triple-t-gardena"). */
import * as THREE from 'three';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShop } from './room.js';
import { card, notes, sayYear } from './cards.js';

const light = {
  sun: [0.5, -1, 0.35], shadow: { center: [0, 0.7, -2.2], left: -4, right: 4, top: 4, bottom: -4, near: 0.1, far: 9, back: 4, normalBias: 0.02, bias: -0.0004 }, lamps: {},
  hours: { chieu: { dir: [0.25, -1, 0.1], sky: { top: '#5f86bd', mid: '#a9bdd2', horizon: '#d5dadd', ground: '#8f8d88', sun: '#000000', glow: '#000000', stars: 0, bands: 0, clouds: [0.72, '#dfe3e6', '#a7b1ba'] }, sun: ['#fff2e0', 0.55], hemi: ['#f3f0ea', '#7d776e', 1.5], room: ['#b9b6ae', '#a39a8e', '#55504a', '#ffffff'], env: 0.45, exposure: 1.05, lamps: {}, lit: true } },
};
const [X, , Z] = P.SEAT, [OX, , OZ] = P.OUT;
export default {
  meta, near: 0.05, far: 400, views: P.VIEWS, start: 'cua',
  bounds: { x0: Math.min(X, OX), x1: Math.max(X, OX), z0: Z, z1: OZ }, tapRange: 14, light, notes, sayYear, card,
  build({ scene, shared, ctx }) {
    const shop = buildShop({ ctx, scene, shared }), eye = new THREE.Vector3();
    return { setYear() {}, setHour() {}, setDate() {}, door() {}, animate(dt, clock, camera) { if (camera) shop.see(scene.worldToLocal(eye.copy(camera.position))); /* where he is NOW: the camera's matrix is a frame old when this is asked */ }, shop };
  },
};
