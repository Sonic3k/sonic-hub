/* The observatory on its hill at Los Angeles, Saturday 19/9/2015: from the look-out by the car park over the lawns to the doors, round the building and up to its roof. A place of its own, outside the baked South Bay.
   Its shapes and their light were made beforehand (data/*.py → world/): `dai` the building, the lawns and what stands on them, `doi` the slopes, the hills and two rings of picture for the town and the mountains; engine/glow.js reads them.
   Here is only what the page adds: the sky, the rings' picture of the hour, where he may walk. */
import * as THREE from 'three';
import { glow, filesOf, film, picture, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { measuredSky } from '../../engine/measuredsky.js';
import { SUN, SKY as OVER } from './sky.js';
import { card, notes } from './cards.js';

/** the sun's place at each hour: degrees from north, degrees up (11:53; 13:36) */
export { SUN };
const from = ([az, el]) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const none = { lamps: {}, sun: ['#000000', 0], hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#e8eef4', '#d6dde4', '#a9a08e', '#ffffff'], env: 0.4, exposure: 1, fog: null }, SKY = { top: '#1c54ac', mid: '#4488dd', horizon: '#a8c8ea', ground: '#8a7a62', sun: '#fff6e0', glow: '#fff3dc', stars: 0, bands: 0 };
const LIGHT = {
  sun: from(SUN.trua), outdoor: true, shadow: { center: [0, 1, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: { trua: { ...none, dir: from(SUN.trua), sky: { ...SKY } }, chieu: { ...none, dir: from(SUN.chieu), sky: { ...SKY } } },
};
const RINGS = ['gan-1', 'gan-2', 'xa-1', 'xa-2', 'xa-3'];
export default {
  meta, near: 0.08, far: 9000, views: P.VIEWS, start: 'dai-ngam', arrive: 'dai-ngam', bounds: P.BOUNDS, floor: (x, z) => P.walk(x, z) ?? 999, speed: 1.6, tapRange: 40, light: LIGHT, notes, card,
  build({ scene, ctx, renderer }) {
    film(renderer, true); WHITE.value.set(1, 1, 1); renderer.toneMappingExposure = 1;
    const base = filesOf(meta.id), sets = [glow(base, 'dai', { hour: ctx.hour, quiet: true, cells: 30, least: 14000 }), glow(base, 'doi', { hour: ctx.hour, quiet: true, cells: 420, least: 30000 })], air = new Map(), sky = measuredSky(OVER, { trua: null, chieu: null }); for (const s of sets) scene.add(s.group); scene.add(sky.mesh); sky.setHour(ctx.hour);
    let hour = ctx.hour, gone = false, stands = false, stale = false;
    /* the eye opens and shuts as his camera did where he stood: before a white wall in the sun it shuts and the sky goes deep, over the hills it opens, there half the way only: a page is looked at beside its own dark and light, no print by itself */
    const LOOKS = P.EYE.map(([x, z, h, p, k]) => { const a = h * Math.PI / 180, e = p * Math.PI / 180; return [x, z, Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e), (k < 1 ? 0.85 : 0.5) * Math.log(k)]; }), d = new THREE.Vector3(), was = new THREE.Vector3(1e9, 0, 0); let eye = 1;
    function open(dt, cam) {
      const { x, z } = cam.position; cam.getWorldDirection(d); let w = 0.25, s = 0; for (const [a, b, i, j, l, q] of LOOKS) { const f = Math.exp(-((x - a) ** 2 + (z - b) ** 2) / 90 - (1 - d.x * i - d.y * j - d.z * l) / 0.22); w += f; s += f * q; }
      const k = Math.exp(s / w); eye = was.distanceTo(cam.position) > 0.8 ? k : eye * Math.pow(k / eye, 1 - Math.exp(-dt * 2.2)); was.copy(cam.position); renderer.toneMappingExposure = eye; sky.open(eye);
    }
    /** the town and the mountains far off, as they were pictured at an hour */
    const rings = id => { if (!air.has(id)) air.set(id, Promise.all(RINGS.map(n => picture(`${base}${n}-${id}.webp`, { repeat: false }).catch(() => null)))); return air.get(id); };
    const wear = id => rings(id).then(T => { if (gone || hour !== id) return; sky.setHour(id); sets[0].group.traverse(o => { if (o.isMesh && /^tent/.test(o.material.name)) o.visible = id === 'chieu'; });      /* (the blue canopy was put up after he had passed: 1545, 1601) */ for (const m of sets[1].mats) { const i = RINGS.indexOf(m.name); if (i >= 0 && T[i]) { m.map = T[i]; m.needsUpdate = true; } } });
    const all = id => Promise.all([...sets.map(s => s.setHour(id)), ...sets.map(s => s.built)]).then(() => wear(id));
    const lit = async () => { for (let h = null; h !== hour;) { h = hour; await all(h); } };                      // (one who comes by a picture's moment changes the hour while the first is on its way: he waits for his own)
    const seen = lit().then(() => { if (gone) return; for (const s of sets) s.group.visible = true; stands = stale = true; }); seen.catch(e => { if (!gone) console.warn('the hill did not come:', e && e.message || e); });
    return {
      loaded: seen, set: sets[0], sets, get waiting() { return !stands; }, get eye() { return eye; }, settled: () => seen, setYear() {}, setDate() {}, door() {},
      setHour(id) { if (id === hour) return; hour = id; all(id).then(() => { if (hour === id) stale = true; }, () => {}); },
      animate(dt, clock, cam) { film(renderer, !scene.userData.look); if (!stands) return; for (const s of sets) s.tick(dt); if (cam) open(dt, cam); if (stale) { stale = false; sets[0].mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); } },
      dispose() { gone = true; film(renderer, false); sky.dispose(); for (const s of sets) s.dispose(); for (const p of air.values()) p.then(T => T.forEach(t => t && t.dispose()), () => {}); },
    };
  },
};
