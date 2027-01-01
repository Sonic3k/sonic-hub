/* Veterans Park at Redondo Beach, the evening of 22/8/2021: the lawn over the sea, the palms, the old fig, the sun going down in the smoke. A place of its own, outside the baked South Bay.
   Its shapes and their light were made beforehand (data/*.py → world/): `vuon` the park and what stands in it, `quanh` what lies round it; engine/glow.js reads them. Here is only what the page adds: the sky as his pictures have it (sky.js), the sea
   (engine/chop.js), the smoke in the air (engine/veil.js), the birds in the air (birds.js), where he may walk. */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import { measuredSky } from '../../engine/measuredsky.js';
import { chop } from '../../engine/chop.js';
import { veil } from '../../engine/veil.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SUN, SKY, HAZE } from './sky.js';
import { card, notes } from './cards.js';
import { birds } from './birds.js';
export { SUN };

const from = ([az, el]) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const none = { lamps: {}, sun: ['#000000', 0], hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#e8eef4', '#d6dde4', '#a9a08e', '#ffffff'], env: 0.4, exposure: 1, fog: null };
const LIGHT = { sun: from(SUN.lan), outdoor: true, shadow: { center: [0, 1, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {}, hours: {
  chieu: { ...none, dir: from(SUN.chieu), sky: { top: '#6f96c4', mid: '#a6bdcb', horizon: '#dfd6c0', ground: '#7d7a68', sun: '#fff6e0', glow: '#fff3dc', stars: 0, bands: 0 } },
  lan: { ...none, dir: from(SUN.lan), sky: { top: '#6b97d0', mid: '#a9bccb', horizon: '#dcb79a', ground: '#6d6a5c', sun: '#ffd38c', glow: '#ffcf8e', stars: 0, bands: 0 } },
} };
/* the sea of each minute, as IMG_7867, 7870 and 7876 have it: dark under the haze, the sun broken up on it in one narrow path */
const WATER = {
  chieu: { deep: '#4d646b', green: '#5d7576', veil: '#cfcab8', foam: '#d9dedb', silt: '#7d8c88', pale: 0.45, shy: 0.1, mirror: 1.0, grain: 0.8, sun: ['#fff0cf', 1.2] },
  lan: { deep: '#56616a', green: '#667077', veil: '#c4c1ba', foam: '#d2cdc8', silt: '#7c7c7c', pale: 0.72, shy: 0.05, mirror: 1.1, grain: 0.9, sun: ['#ffb066', 1.5] },
};
export default {
  meta, near: 0.08, far: 12000, views: P.VIEWS, start: 'goc-cay', arrive: 'goc-cay', bounds: P.BOUNDS, floor: (x, z) => P.walk(x, z) ?? 999, speed: 1.6, tapRange: 40, light: LIGHT, notes, card,
  build({ scene, ctx, renderer }) {
    film(renderer, true); WHITE.value.set(1, 1, 1); renderer.toneMappingExposure = 1;
    const base = filesOf(meta.id), sets = [glow(base, 'vuon', { hour: ctx.hour, quiet: true, cells: 48, least: 12000 }), glow(base, 'quanh', { hour: ctx.hour, quiet: true, cells: 260, least: 14000 })], sky = measuredSky(SKY, { chieu: null, lan: null });
    const water = chop(sky.mesh.material.uniforms, { at: [-190, -40], sea: P.SEA, wind: 98, edge: P.SHORE.map(([x, z]) => [x, -z]), far: 9000, height: 0.8, surf: { start: 62, breaks: 26, period: 10, shift: 0.4, tall: 0.65, lace: 0.5 } }), W = water.U, air = veil(sky.mesh.material.uniforms, HAZE.lan);
    water.mesh.material.toneMapped = false; air.hang(water.mesh.material, 'vP', 0.72); for (const s of sets) scene.add(s.group); scene.add(sky.mesh, water.mesh); const flock = birds(); flock.group.visible = false; scene.add(flock.group);
    let hour = ctx.hour, gone = false, stands = false, stale = false, eye = 1, drawn = ''; const looks = new THREE.Vector3(), was = new THREE.Vector3(1e9, 0, 0), sun = new THREE.Vector3();
    /** turned to the sun the eye closes, as his telephone did: the land goes dark before it (IMG_7867, 7870, 7876), full again when he turns away (7873, 7877); in the drawn look it stays open, at once */
    const opens = (dt, cam) => { const [x, y, z] = from(SUN[hour]); sun.set(-x, -y, -z); cam.getWorldDirection(looks); const t = Math.min(1, Math.max(0, (looks.dot(sun) - 0.30) / 0.66)), lk = scene.userData.look || '', k = lk ? 1 : 1 - 0.54 * t * t * (3 - 2 * t); eye = lk !== drawn || was.distanceTo(cam.position) > 0.8 ? k : eye * Math.pow(k / eye, 1 - Math.exp(-dt * 2.4)); drawn = lk; was.copy(cam.position); renderer.toneMappingExposure = eye; };
    const dress = id => { flock.setHour(id); const w = WATER[id], c = q => new THREE.Color(q); sky.setHour(id); air.U.uVeil.value = 1 / HAZE[id]; W.uDeep.value.copy(c(w.deep)); W.uFace.value.copy(c(w.green)); W.uHaze.value.copy(c(w.veil)); W.uFoam.value.copy(c(w.foam)); W.uSilt.value.copy(c(w.silt)); W.uSunC.value.copy(c(w.sun[0])); W.uGlint.value = w.sun[1]; W.uPale.value = w.pale; W.uShy.value = w.shy; W.uMirror.value = w.mirror; W.uGrain.value = w.grain; };
    dress(hour);
    const all = id => Promise.all([...sets.map(s => s.setHour(id)), ...sets.map(s => s.built)]).then(() => { if (!gone && hour === id) dress(id); });
    const seen = all(hour).then(() => { if (gone) return; for (const s of sets) { for (const m of s.mats) air.hang(m); s.group.visible = true; } flock.group.visible = true; stands = stale = true; }); seen.catch(e => { if (!gone) console.warn('the park did not come:', e && e.message || e); });
    return {
      loaded: seen, set: sets[0], sets, water, flock, get eye() { return eye; }, get waiting() { return !stands; }, settled: () => seen, setYear() {}, setDate() {}, door() {},
      setHour(id) { if (id === hour) return; hour = id; all(id).then(() => { if (hour === id) stale = true; }, () => {}); },
      animate(dt, clock, cam) { film(renderer, !scene.userData.look); W.uT.value += dt; if (cam) opens(dt, cam); if (!stands) return; for (const s of sets) s.tick(dt); flock.tick(dt); if (stale) { stale = false; sets[0].mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); } },
      dispose() { gone = true; film(renderer, false); sky.dispose(); flock.dispose(); water.mesh.geometry.dispose(); water.mesh.material.dispose(); for (const s of sets) s.dispose(); },
    };
  },
};
