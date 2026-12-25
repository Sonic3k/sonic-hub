/* The home at the third staircase of block 222C, as it stood on the evening of 12 September 2010: drawn after his own
   photographs of 2008-2010. Shapes and light were made beforehand (dist/world/cau-thang-3/nha.glow and one file of light to
   an hour; places/van-bao-507/data/make: stair3.py, bake_stair3.py); here is only what the engine asks a place for.
   It is a place of its own and the inside behind staircase 3 in the world of Hà Nội (places/ha-noi/buildings/ngo-34). */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import { SKY, sunDir } from '../ha-noi/sky.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { card, notes, OUT } from './cards.js';

/* Nothing in the rooms is lit by the engine's own lamps: this is the sky past the loggia's bars. By night an eye at home in
   two tubes' light finds it all but black, with the city's own glow low down: the street's sky, made for eyes out there, would
   stand in the window like dusk. */
const DARK = { ...SKY.toi, sky: { ...SKY.toi.sky, top: '#05070d', mid: '#090b13', horizon: '#1b1618', ground: '#070708', clouds: [0.28, '#12100f', '#08080b'], gain: 0.7 } };
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#eef0ea', '#d9ddd2', '#a9a597', '#ffffff'], env: 0.4, exposure: 1, lamps: {} };
const light = {
  sun: sunDir('chieu'), outdoor: true, shadow: { center: [1.7, 1, 3.5], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: sunDir(id), ...(id === 'toi' ? DARK : h) }])),
};
let kept = null;                                   // the rooms, fetched ahead of a visit: { hour, g }
/** which room a spot is in: the names the light's files use */
const roomAt = z => (z < -0.05 ? 'hall' : z < 4.72 ? 'living' : z < 7.96 ? 'back' : 'loggia');

export default {
  meta, views: P.VIEWS, start: 'cua',
  bounds: { x0: 0.12, x1: 3.49, z0: -1.02, z1: 9.0 }, near: 0.05, far: 300, speed: 1.2, tapRange: 8,
  floor: P.floor,
  /* the strip of floor before the steel door, faced from inside: walked at, it lets him out to the lane */
  gate: [2.86, -1.02, 3.53, -0.16, 90, 0], onward: OUT,
  light, card, notes, sayYear: () => 'Bày như tối 12/9/2010',

  /** fetched ahead of a visit, when he comes near the staircase */
  ahead({ hour }) { if (kept && kept.hour !== hour) { kept.g.dispose(); kept = null; } if (!kept) kept = { hour, g: glow(filesOf('cau-thang-3'), 'nha', { hour, quiet: true }) }; },

  build({ scene, shared, ctx, renderer }) {
    shared.solids.push(...SOLIDS.map(([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 })));
    for (const [id, [x, y, z, r]] of Object.entries(P.DOTS)) ctx.hot.push({ id: id === 'ra-ngoai' && !ctx.entered ? 'cua-ra' : id, pos: [x, y, z], r });
    film(renderer, true); WHITE.value.set(1, 1, 1); renderer.toneMappingExposure = 1;
    let hour = ctx.hour, gone = false, stands = false, stale = false; const g = kept && kept.hour === hour ? kept.g : glow(filesOf('cau-thang-3'), 'nha', { hour, quiet: true }); if (kept && kept.g !== g) kept.g.dispose(); kept = null; scene.add(g.group);
    const seen = g.built.then(() => g.settled()).then(() => { if (gone) return; g.group.visible = true; stands = true; stale = true; }); seen.catch(e => { if (!gone) console.warn('the rooms did not come:', e && e.message || e); });
    /* an eye carried from the loggia into the living room takes a moment to see: how open it is in each room, toward each wind, comes with the light */
    const d = new THREE.Vector3(), was = { x: 1e9, z: 0 }; let eye = 1, by = null;
    function open_(dt, cam) {
      const all = g.eyes, e = all && all[roomAt(cam.position.z)]; if (!e) { renderer.toneMappingExposure = 1; return; } if (all !== by) { by = all; was.x = 1e9; }
      cam.getWorldDirection(d); const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2], k = Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0));
      const jump = Math.hypot(cam.position.x - was.x, cam.position.z - was.z) > 0.6; eye = jump ? k : eye * Math.pow(k / eye, 1 - Math.exp(-dt * 2.2)); was.x = cam.position.x; was.z = cam.position.z; renderer.toneMappingExposure = eye;
    }
    return {
      loaded: seen, set: g, get waiting() { return !stands; }, settled: () => seen,
      setYear() {}, setHour(id) { if (id === hour) return; hour = id; g.setHour(id).then(() => { stale = true; }, () => {}); },
      animate(dt, clock, cam) {
        film(renderer, !scene.userData.look); if (!stands) return; g.tick(dt); if (cam) open_(dt, cam);
        if (stale) { stale = false; g.mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); }
      },
      dispose() { gone = true; if (!ctx.entered) film(renderer, false); g.dispose(); },
    };
  },
};
