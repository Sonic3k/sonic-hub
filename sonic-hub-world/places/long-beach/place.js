/* The waterfront at Long Beach on his two nights: New Year's night 2020 with its fireworks, and the evening of 12/9/2015. Out of doors, a place of its own outside the baked South Bay (README: "long-beach"). Neither
   night had a moon (its age: 5 days on 1/1/2020, set by 22:30; new on 13/9/2015). The nights share the ground; which lights burn, and the sky, are the night's. */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand } from './land.js';
import { buildSea } from './sea.js';
import { buildThings } from './build.js';
import { lights, fireworks, smoke, glows, burning } from './fire.js';
import { LOOP } from './fireworks.js';
import { STANDPOINTS } from './standpoints.js';
import { card, notes } from './cards.js';

const N20 = '2020-01-01', down = [0.2, -1, 0.1], shadow = { center: [0, 5, 0], left: -4, right: 4, top: 4, bottom: -4, near: 1, far: 20, back: 10 };
const night = h => ({ sun: down, outdoor: true, shadow, lamps: { dong: [60.5, 9.0, 4.5, 26], bac: [-31.5, 9.0, -52.5, 26] }, hours: { dem: { lit: true, sun: ['#000000', 0], lamps: { dong: ['#ffe6bd', 110], bac: ['#ffe6bd', 110] }, ...h } } });
const LIGHTS = {
  [N20]: night({ sky: { top: '#24273f', mid: '#31334a', horizon: '#443d40', ground: '#0a0a0e', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, hemi: ['#5a5c7c', '#4a4238', 0.95], room: ['#1a2040', '#191a2a', '#0c0c10', '#ffffff'], env: 0.25, exposure: 1.12 }),
  '2015-09-12': night({ sky: { top: '#1e1c1c', mid: '#242121', horizon: '#302824', ground: '#060506', sun: '#000000', glow: '#000000', stars: 0, clouds: [0.56, '#2a2322', '#181415'], bands: 0 }, hemi: ['#4a4c50', '#38342c', 0.8], room: ['#1a1a24', '#191a20', '#0c0c10', '#ffffff'], env: 0.22, exposure: 1.12 }),
};
/* the amber over the port, by his pictures' bearings: [bearing, degrees up, metres off, half-width, half-height, colour] */
const PORT = [[178, 1, 2300, 1200, 640, [0.078, 0.047, 0.007]], [186, 0.8, 2300, 800, 260, [0.080, 0.045, 0.004]], [160, 0.8, 2300, 800, 330, [0.040, 0.022, 0.006]], [128, 0.6, 2600, 800, 200, [0.030, 0.019, 0.008]], [262, 0.8, 1900, 700, 170, [0.10, 0.05, 0.016]], [5, 1.5, 1300, 900, 240, [0.075, 0.05, 0.026]]];

let now = meta.start; const VIEWS = P.views();
export default {
  meta, near: 0.15, far: 12000, views: VIEWS, get start() { return now === N20 ? 'bo-nuoc' : 'loi-di'; }, get arrive() { return now === N20 ? 'bo-nuoc' : 'loi-di'; },
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.6, tapRange: 24, light: LIGHTS[meta.start], lightOf: id => LIGHTS[id], notes, card,
  build({ scene, shared, ctx, renderer, phase }) {
    now = phase || meta.start; const fire = now === N20, b = new Builder(shared), uPx = { value: 900 }, uT = { value: 3 }, uMore = { value: 1 }, uFlash = { value: new THREE.Color(0, 0, 0) };
    const land = buildLand(scene, fire), sea = buildSea(scene, renderer), hall = buildThings({ b, scene, shared, uPx, day: now }); b.build(scene); scene.add(lights(hall.lights, uPx, uMore, 'lights'));
    const G = glows([...PORT.map(([a, e, d, w, h, c]) => [...P.seen(a, e, d), w, h, c.map(v => v * (fire ? 1 : 0.55))]), ...Array.from({ length: 4 }, () => [0, -900, 0, 1, 1, [0, 0, 0]])]); scene.add(G.mesh); if (fire) scene.add(smoke(uT, uFlash), fireworks(uPx, uT));
    ctx.hot.push({ id: 'ra-ngoai', pos: [-203.5, +(P.ground(-203.5, 58) + 1.25).toFixed(2), -58], r: 0.5 });
    const size = new THREE.Vector2(), api = {
      setYear() {}, setHour() {}, door() {}, hall, phase: now, loop: LOOP, mirror: sea.info, time: () => uT.value,
      /** stand at a second of the loop (a tool, a check) */
      at(t) { uT.value = ((t % LOOP) + LOOP) % LOOP; },
      setDate(d) { const s = STANDPOINTS.find(q => q.taken === d && q.clip != null); if (s) api.at(s.clip); },
      animate(dt, clock, camera) {
        uT.value = (uT.value + dt) % LOOP; sea.mat.uniforms.uT.value += dt; const f = uFlash.value.setRGB(0, 0, 0);
        if (fire) { const L = burning(uT.value); L.forEach(([k, , c]) => { f.r += c.r * k; f.g += c.g * k; f.b += c.b * k; }); for (let i = 0; i < 4; i++) { const q = L[i]; if (q) G.set(PORT.length + i, q[1], 260 + 60 * Math.min(3, q[0]), [q[2].r, q[2].g, q[2].b].map(v => v * 0.035 * Math.min(3, q[0]))); else G.set(PORT.length + i, [0, -900, 0], 1, [0, 0, 0]); } const m = Math.max(f.r, f.g, f.b); if (m > 5) f.multiplyScalar(5 / m); for (const m of land.near) m.color.setRGB(1 + f.r * 0.05, 1 + f.g * 0.05, 1 + f.b * 0.05); }
        const sky = scene.getObjectByName('sky'); if (sky) sky.layers.enable(1); if (!camera) return; const px = (h, more = 1) => { uPx.value = h; uMore.value = more; }; sea.reflect(camera, px); renderer.getDrawingBufferSize(size); px(size.y / (2 * Math.tan(camera.fov * Math.PI / 360)));
      },
      dispose() { sea.dispose(); },
    }; return api;
  },
};
