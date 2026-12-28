/* Hawthorne Boulevard at Carson Street, Torrance, on the afternoon of 30/8/2015, when he waited there for line 344 and then walked up to Del Amo Circle as the sun went down: the place as the engine sees it. Out of doors, on measured ground
   (plan.js), under the sky of each minute as his pictures have it (sky.js), its traffic moving (traffic.js). A place of its own, outside the baked South Bay (README: "hawthorne-344"). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { plantTime } from '../../engine/plants.js';
import { measuredSky } from '../../engine/measuredsky.js';
import meta from './meta.js';
import * as P from './plan.js';
import { paves, buildGround, buildFar } from './ground.js';
import { paints, buildHouses, buildLetters } from './houses.js';
import { metals, buildStreet } from './street.js';
import { buildGrowth } from './grow.js';
import { buildTraffic } from './traffic.js';
import { buildHomes, setAir } from './far.js';
import { SUN, SKY, clouds } from './sky.js';
import { card, notes } from './cards.js';
export { SUN, SKY };

const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const EXPOSURE = { cho: 1.0, lan: 1.0 };
/** what each minute does to the lamps, and the light of the bright western half of the sky, which the walls that look east have none of: [colour, how strong] */
const FAR = { cho: { lamps: 0, dusk: 0.3, lit: 0.2, west: ['#dfe8f5', 0.9] }, lan: { lamps: 0.9, dusk: 0.92, lit: 1.3, west: ['#e6dcd8', 0.6] } };
const shadow = { center: [-20, 28, 40], left: -100, right: 100, top: 74, bottom: -74, near: 1, far: 620, back: 300, follow: 34, bias: -0.0007, normalBias: 0.12 };
const at = (id, m) => ({ dir: from(SUN[id][0], Math.max(SUN[id][1], 1.6)), lamps: {}, lit: false, exposure: EXPOSURE[id], ...m });
export const LIGHT = { sun: from(...SUN.cho), outdoor: true, shadow, lamps: {}, hours: {
  cho: at('cho', { sky: { top: '#4e86c9', mid: '#8cbef1', horizon: '#e3e1d4', ground: '#5b636b', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffcf98', 2.2], hemi: ['#b4c3d6', '#8493a6', 0.95], room: ['#b7c4d2', '#a7a69f', '#6e685a', '#ffffff'], env: 0.45, fog: ['#a9b8c4', 0, 4600] }),
  lan: at('lan', { sky: { top: '#46688f', mid: '#87a5c4', horizon: '#d6a878', ground: '#3f4247', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ff9a55', 0.35], hemi: ['#8c98a8', '#5a5854', 1.5], room: ['#9298a8', '#8d8178', '#4e4844', '#ffffff'], env: 0.45, fog: ['#8d7d78', 0, 4600] }),
} };

export default {
  meta, near: 0.12, far: 60000, views: P.views(), start: 'cho', arrive: 'cho',
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.9, tapRange: 34, light: LIGHT, notes, card,
  build({ scene, shared }) {
    const b = new Builder(shared), S = paves(), W = paints(), M = metals(), letters = [];
    const land = buildFar(scene), low = new Builder(shared); buildGround({ b: low, scene, P: S }); low.build(scene); scene.traverse(o => { if (o.isMesh) o.castShadow = false; });   // (the ground throws no shadow that is seen, and under so low a sun its own would lie all over it)
    buildHouses({ b, W, letters }); buildLetters(b, letters); const lights = buildStreet({ b, M, scene }); b.build(scene); buildGrowth({ scene }); buildHomes(scene, land.H); const cars = buildTraffic({ scene });
    const sky = measuredSky(SKY, EXPOSURE); scene.add(sky.mesh); const over = clouds(); for (const o of over) scene.add(o.mesh); let was = ''; const west = new THREE.DirectionalLight('#ffffff', 0); west.position.set(-300, 210, -60); west.target.position.set(0, 0, 0); scene.add(west, west.target);
    return {
      setYear() {}, setDate() {}, door() {}, S, W, M, cars,
      setHour(h) { const f = FAR[h]; if (!f) return; sky.setHour(h); for (const o of over) o.setHour(h); setAir(h, from(...SUN[h]), EXPOSURE[h]); west.color.set(f.west[0]); west.intensity = f.west[1]; W.lit.emissiveIntensity = f.lit; M.lamp.emissiveIntensity = f.lamps; cars.setDusk(f.dusk); cars.draw(); lights.go(cars.light()); },
      animate(dt, clock, cam) { if (cam) cars.look(cam.position.x, cam.position.z); cars.step(Math.min(0.1, dt)); const g = cars.light(); if (g !== was) { was = g; lights.go(g); } plantTime.value = clock; },
      dispose() { sky.dispose(); },
    };
  },
};
