/* The long garden of the villa at Malibu on 23/8/2015: under the grey deck of a coastal morning, and at noon when it had torn open. A place of its own, outside the baked South Bay.
   Its shapes and their light were made beforehand (data/*.py → world/: vuon.glow, one light to an hour; engine/glow.js reads them). Here is only what the page adds: the sky and what stops the walker. */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { card, notes } from './cards.js';

/** the sun's place at each hour: degrees from north, degrees up (10:34; 12:19) */
export const SUN = { sang: [116.2, 50.3], trua: [156.9, 65.7] };
const from = ([az, el]) => { const a = (az - P.TURN) * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const none = { lamps: {}, sun: ['#000000', 0], hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#eef0ea', '#d9ddd2', '#a9a597', '#ffffff'], env: 0.4, exposure: 1, fog: null };
const LIGHT = {
  sun: from(SUN.sang), outdoor: true, shadow: { center: [0, 1, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: {
    sang: { ...none, dir: from(SUN.sang), sky: { top: '#b9c4d8', mid: '#d0d8e4', horizon: '#d9e0ea', ground: '#8f8a78', sun: '#000000', glow: '#eef0f2', stars: 0, bands: 0, clouds: [0.90, '#eef1f6', '#c3ccdb', 0.86, 1.6, 1.0, 30] } },
    trua: { ...none, dir: from(SUN.trua), sky: { top: '#8fa9c9', mid: '#b4c6da', horizon: '#e4e8ea', ground: '#8f8a78', sun: '#fff4d6', glow: '#fff0cf', stars: 0, bands: 0, clouds: [0.80, '#f2f4f7', '#b6c1cf', 0.86, 1.8, 1.0, 40] } },
  },
};
export default {
  meta, near: 0.06, far: 6000, views: P.VIEWS, start: 'dau-vuon', arrive: 'dau-vuon', bounds: P.BOUNDS, floor: (x, z) => P.walk(x, z) ?? 999, speed: 1.4, tapRange: 30, light: LIGHT, notes, card,
  build({ scene, shared, ctx, renderer }) {
    shared.solids.push(...SOLIDS.map(([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 })));
    film(renderer, true); WHITE.value.set(1, 1, 1); renderer.toneMappingExposure = 1;
    let hour = ctx.hour, gone = false, stands = false, stale = false, todo = []; const shine = new Map(); const g = glow(filesOf(meta.id), 'vuon', { hour, quiet: true, cells: 36, least: 14000 }); scene.add(g.group);
    /* the eye opens a little under a roof, less when it looks out into the day */
    const LOOKS = P.EYE.map(([x, z, h, p, k]) => { const a = h * Math.PI / 180, e = p * Math.PI / 180; return [x, z, Math.sin(a) * Math.cos(e), Math.sin(e), -Math.cos(a) * Math.cos(e), 0.62 * Math.log(k)]; });      // (six tenths of the way: a page is looked at beside its own dark and light, no print by itself)
    const d = new THREE.Vector3(), was = new THREE.Vector3(1e9, 0, 0), ease = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); }; let eye = 1;
    function open(dt, cam) {
      const { x, z } = cam.position; cam.getWorldDirection(d); const side = ease(13.9, 15.4, Math.abs(x)), porch = ease(45.0, 46.6, -z), out = side > porch ? -Math.sign(x) * d.x : d.z, roof = 1 + (hour === 'trua' ? 0.85 : 0.32) * Math.max(side, porch) * (1 - 0.6 * Math.max(0, out)); let k = roof;
      if (hour === 'sang' && side < 1) {                        // (and among the leaves, as his camera did where he stood)
        let w = 0.30, s = w * Math.log(roof); for (const [a, b, i, j, l, q] of LOOKS) { const f = (1 - side) * Math.exp(-((x - a) ** 2 + (z - b) ** 2) / 10 - (1 - d.x * i - d.y * j - d.z * l) / 0.22); w += f; s += f * q; } k = Math.exp(s / w);
      }
      eye = was.distanceTo(cam.position) > 0.8 ? k : eye * Math.pow(k / eye, 1 - Math.exp(-dt * 2.2)); was.copy(cam.position); renderer.toneMappingExposure = eye;
    }
    /** what the floors shine with: the garden, and each long walk as it is seen from the middle of one of its bays; one picture a frame, the walk he stands nearest first */
    function picture(id, cam) {
      if (id === '' && cam && cam.position.x > 0) todo.reverse(); const t = g.mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19)), id); if (!t) return; g.wear(id, t.texture); if (shine.has(id)) shine.get(id).dispose(); shine.set(id, t);
    }
    const seen = g.built.then(() => g.settled()).then(() => { if (gone) return; g.group.visible = stands = stale = true; }); seen.catch(e => { if (!gone) console.warn('the garden did not come:', e && e.message || e); });
    return {
      loaded: seen, set: g, get waiting() { return !stands; }, settled: () => seen, setYear() {}, setDate() {}, door() {},
      setHour(id) { if (id === hour) return; hour = id; g.setHour(id).then(() => { if (hour === id) stale = true; }, () => {}); },
      animate(dt, clock, cam) { film(renderer, !scene.userData.look); if (!stands) return; g.tick(dt); if (cam) open(dt, cam); if (stale) { stale = false; todo = ['', 'tay', 'dong']; } if (todo.length) picture(todo.shift(), cam); },
      dispose() { gone = true; film(renderer, false); g.dispose(); for (const t of shine.values()) t.dispose(); },
    };
  },
};
