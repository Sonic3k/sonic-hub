/* The forecourt of the temple on Orange Avenue in Long Beach, on the first day of Tết, 1/2/2022: in the low sun of 16:35 and at dusk, when the candles before it had been lit. A place of its own, outside the baked South Bay.
   Its shapes and their light were made beforehand (data/*.py → world/: san.glow, one light to an hour; engine/glow.js reads them). Here is only what the page adds: the sky, the flames and how they stir, what stops the walker. */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { flames } from './flames.js';
import { card, notes } from './cards.js';

/** the sun's place at each hour: degrees from north, degrees up (16:35; at 17:43 it has been down for 20 minutes) */
export const SUN = { chieu: [243.1, 8.5], toi: [252.8, -4.6] };
const from = ([az, el]) => { const a = az * Math.PI / 180, e = Math.max(el, 1) * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const none = { lamps: {}, sun: ['#000000', 0], hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#eef0ea', '#d9ddd2', '#a9a597', '#ffffff'], env: 0.4, exposure: 1, fog: null };
const LIGHT = {
  sun: from(SUN.chieu), outdoor: true, shadow: { center: [-9, 1, -8], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: {
    chieu: { ...none, dir: from(SUN.chieu), sky: { top: '#3f7fcd', mid: '#8fbbe6', horizon: '#e6e6dc', ground: '#8f8a78', sun: '#fff0c8', glow: '#ffdf9e', stars: 0, bands: 0 } },
    toi: { ...none, dir: from(SUN.toi), lit: true, sky: { top: '#5a72c8', mid: '#8b93da', horizon: '#c6acd2', ground: '#4c4756', sun: '#000000', glow: '#f2b6ae', stars: 0, bands: 0 } },
  },
};
export default {
  meta, near: 0.05, far: 900, views: P.VIEWS, start: 'ban-nen', arrive: 'ban-nen', bounds: P.BOUNDS, floor: (x, z) => P.walk(x, z) ?? 999, speed: 1.35, tapRange: 26, light: LIGHT, notes, card,
  build({ scene, shared, ctx, renderer }) {
    shared.solids.push(...SOLIDS.map(([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 })));
    film(renderer, true); WHITE.value.set(1, 1, 1); renderer.toneMappingExposure = 1;
    let hour = ctx.hour, gone = false, stands = false, stale = false; const base = filesOf(meta.id), g = glow(base, 'san', { hour, quiet: true, cells: 14, least: 9000 }), fire = flames(base); fire.mesh.visible = false; scene.add(g.group, fire.mesh); fire.setHour(hour);
    const seen = g.built.then(() => Promise.all([g.settled(), fire.ready])).then(() => { if (gone) return; g.group.visible = fire.mesh.visible = stands = stale = true; }); seen.catch(e => { if (!gone) console.warn('the court did not come:', e && e.message || e); });
    return {
      loaded: seen, set: g, get waiting() { return !stands; }, settled: () => seen, setYear() {}, setDate() {}, door() {},
      setHour(id) { if (id === hour) return; hour = id; g.setHour(id).then(() => { if (hour === id) { fire.setHour(id); stale = true; } }, () => {}); },
      animate(dt, clock) {
        film(renderer, !scene.userData.look); if (!stands) return; g.tick(dt); fire.tick(dt);
        if (stale) { stale = false; fire.mesh.visible = false; g.mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); fire.mesh.visible = true; }
      },
      dispose() { gone = true; film(renderer, false); g.dispose(); fire.dispose(); },
    };
  },
};
