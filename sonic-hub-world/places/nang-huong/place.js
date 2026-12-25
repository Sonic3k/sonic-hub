/* The family's flat at Nàng Hương, 583 Nguyễn Trãi, from the day it was handed over in August 2013 to February 2023, when it stood swept out, in six stretches of time
   (meta.js: `phases`), each drawn after the photographs taken in it and, from 2017 on, after two films of 2/2023. The rooms were made beforehand (dist/world/nang-huong/: a set of shapes for each time, and how light fell in it at
   each hour, followed from wall to wall — engine/glow.js reads them); here is only what comes and goes: which set, the television, the clock's hands, the fairy lights of the first Tết,
   how the eye opens from room to room, what is seen from the windows.
   It is a place of its own, and the inside behind the lifts of tower CT1 in the world of Hà Nội (places/ha-noi/buildings/nang-huong). */
import * as THREE from 'three';
import { chord } from '../../engine/sound.js';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { liven } from './life.js';
import { card, notes, OUT } from './cards.js';
import { SKY, SUN_AT } from '../ha-noi/sky.js';

/* Nothing in the rooms is lit by the engine's own lamps. What is seen from the windows is a set too (`ngoai…`, four of them by year: the city's own streets as they lie round the tower, taken from this floor);
   the sky here is only what stands behind it while it comes, and no haze is laid over it: the town was taken with its own. The flat's -z looks to azimuth 55.8°. */
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#f4efe6', '#e6d9c8', '#bba894', '#ffffff'], env: 0.4, exposure: 1, lamps: {} };
const way = id => { const [az, alt] = SUN_AT[id], a = (az - 55.8) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const light = {
  sun: way('chieu'), outdoor: true, shadow: { center: [3, 1, 3], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: way(id), ...h, fog: null }])),
};

/* The walk the tour takes: in by the door, the living room, the balcony, the table, his room, the piano, the kitchen, the parents' room.
   A key is { p: [x, y, z], h: heading, pitch, t: seconds to get there, cut?: jump instead of walking, label? }. */
const E = 1.52, tour = [
  { p: [6.6, E, 5.72], h: 276, pitch: -6, t: 0.01, cut: true, label: 'Cửa vào' }, { p: [6.4, E, 5.72], h: 268, pitch: -7, t: 2.4 }, { p: [4.9, E, 5.3], h: 240, pitch: -8, t: 3.4, label: 'Phòng khách' }, { p: [4.1, E, 5.35], h: 218, pitch: -9, t: 3.0 }, { p: [3.5, E, 6.35], h: 316, pitch: -8, t: 3.4 },
  { p: [3.45, E, 5.35], h: 292, pitch: -8, t: 2.2 }, { p: [1.0, E, 5.4], h: 272, pitch: -7, t: 3.2 }, { p: [-0.55, E, 5.38], h: 264, pitch: -14, t: 2.6, label: 'Ban công' }, { p: [-0.62, E, 5.3], h: 200, pitch: -14, t: 3.2 }, { p: [-0.62, E, 5.0], h: 178, pitch: -12, t: 2.4 }, { p: [-0.55, E, 5.35], h: 300, pitch: -10, t: 3.6 },
  { p: [1.0, E, 5.4], h: 92, pitch: -5, t: 3.0 }, { p: [3.5, E, 5.2], h: 74, pitch: -6, t: 3.2 }, { p: [3.7, E, 4.2], h: 330, pitch: -8, t: 2.8, label: 'Chỗ ăn' }, { p: [3.6, E, 2.9], h: 290, pitch: -10, t: 2.8 }, { p: [3.1, E, 1.9], h: 224, pitch: -8, t: 3.0 }, { p: [2.95, E, 0.8], h: 350, pitch: -6, t: 2.6 },
  { p: [2.93, E, -0.65], h: 318, pitch: -12, t: 2.6, label: 'Phòng góc' }, { p: [2.75, E, -1.3], h: 256, pitch: -14, t: 3.0 }, { p: [2.75, E, -1.3], h: 20, pitch: -8, t: 3.0 }, { p: [2.93, E, -0.6], h: 170, pitch: -6, t: 2.6 }, { p: [3.5, E, 0.8], h: 60, pitch: -6, t: 2.6 }, { p: [4.13, E, 0.3], h: 8, pitch: -8, t: 2.0 },
  { p: [4.4, E, -0.75], h: 356, pitch: -12, t: 2.4, label: 'Phòng có đàn' }, { p: [4.65, E, -1.15], h: 300, pitch: -14, t: 2.8 }, { p: [4.62, E, -1.1], h: 60, pitch: -10, t: 3.0 }, { p: [4.13, E, 0.4], h: 176, pitch: -5, t: 3.0 }, { p: [4.0, E, 3.0], h: 130, pitch: -7, t: 3.2, label: 'Bếp' }, { p: [5.85, E, 3.25], h: 84, pitch: -14, t: 3.4 }, { p: [5.9, E, 3.2], h: 186, pitch: -8, t: 3.0 },
  { p: [4.2, E, 3.3], h: 190, pitch: -6, t: 2.8 }, { p: [4.4, E, 5.6], h: 186, pitch: -6, t: 2.8 }, { p: [4.08, E, 7.7], h: 182, pitch: -6, t: 2.6 }, { p: [4.05, E, 9.2], h: 214, pitch: -11, t: 2.8, label: 'Phòng ngủ lớn' }, { p: [3.4, E, 9.5], h: 262, pitch: -10, t: 3.2 }, { p: [3.3, E, 9.6], h: 150, pitch: -12, t: 3.4 },
];
const zoneAt = (x, z) => (P.ZONES.find(r => x >= r[1] && x < r[3] && z >= r[2] && z < r[4]) || P.ZONES[2])[0];
let kept = null;                                   // rooms fetched ahead of a visit: { id, hour, g }
const setOf = phase => 'nha-' + phase;
const VIEW = { trong: 'ngoai13', moi: 'ngoai13', he14: 'ngoai14', n16: 'ngoai15', n19: 'ngoai19', n23: 'ngoai19' };      // the town from its windows: no railway over the street in 2013, its piers alone in summer 2014, then all of it; CT2 across the court white by 2019
const phaseOn = day => meta.phases.reduce((got, p) => (day >= p.from ? p : got), meta.phases[0]).id;

export default {
  meta, views: P.VIEWS, start: 'cua',
  /* how far the walker may go: the flat and its two balconies */
  bounds: P.BOUNDS, near: 0.06, far: 4200, speed: 1.35, tapRange: 8,
  /* the strip of floor before the front door, faced from inside: walked at, it lets him out (engine/world/foot.js; on the flat's own page: engine/app.js) */
  gate: [6.72, 5.1, 7.08, 6.3, 90, 0], onward: OUT,
  light, tour, card, notes,

  /** the rooms fetched ahead of a visit (the world of Hà Nội, when he comes near the lifts) */
  ahead({ hour, when }) { const id = setOf(when ? phaseOn(when) : meta.start); if (kept && (kept.id !== id || kept.hour !== hour)) { kept.g.dispose(); kept = null; } if (!kept) kept = { id, hour, g: glow(filesOf('nang-huong'), id, { hour, quiet: true }) }; },

  /** Builds the flat as it was in a phase (and again after it was disposed: nothing is kept between builds). */
  build({ scene, shared, ctx, renderer, phase }) {
    const at = meta.phases.some(p => p.id === phase) ? phase : meta.start, base = filesOf('nang-huong'), id = setOf(at), box = ([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 });
    shared.solids.push(...SOLIDS[at].map(box)); P.viewsAt(at); const of = P.DOTS_OF[at] || {};
    for (const [k, d] of Object.entries(P.DOTS)) { const q = of[k] === undefined ? d : of[k]; if (q) ctx.hot.push({ id: k === 'cua-ra' && ctx.entered ? 'ra-ngoai' : k, pos: q.slice(0, 3), r: q[3] }); }
    film(renderer, true);
    let gone = false, hour = ctx.hour, on = false, tv = null, stale = false, eye = 1, life = null;
    const g = kept && kept.id === id ? kept.g : glow(base, id, { hour, quiet: true }); if (kept && kept.g === g) kept = null; const out = glow(base, VIEW[at], { hour, quiet: true });
    g.group.visible = out.group.visible = false; scene.add(out.group, g.group);
    /* the television: on by itself only on the evening it was photographed (4/7/2014), until he touches it */
    const tvs = () => g.mats.filter(m => m.name === 'tvshow'), lit = () => tv ?? (at === 'he14' && hour === 'toi'), shine = () => { for (const m of tvs()) m.emissiveIntensity = lit() ? 1.1 : 0; };
    /* the blind that was let down of an evening (summer 2014): by day it is drawn up, and the day's light was followed without it */
    const night = h => g.group.traverse(o => { if (o.isMesh && o.material && o.material.name === 'nightcloth') o.visible = h === 'toi'; });
    function show() {
      const of_ = hour; return Promise.all([g.setHour(of_), out.setHour(of_).catch(e => console.warn('the view did not come:', e && e.message || e))]).then(() => { if (gone || hour !== of_) return; if (!life) life = liven(g, at); g.group.visible = out.group.visible = true; on = true; life.setHour(of_); night(of_); shine(); stale = true; }).catch(e => { if (!gone) console.warn('the rooms did not come:', e && e.message || e); });
    }
    let seen = show(); const d = new THREE.Vector3(), was = { x: 1e9, z: 0 }; let by = null;
    /* a camera carried from the bright balcony into the hall takes a moment to see: how open it is in each room, toward each side, and how it balances its white there come with the light */
    function open_(dt, cam) {
      const z0 = zoneAt(cam.position.x, cam.position.z), all = g.eyes, e = all && all[z0]; if (!e) return; if (all !== by) { by = all; was.x = 1e9; }
      cam.getWorldDirection(d); const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2], k = Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0));
      const jump = Math.hypot(cam.position.x - was.x, cam.position.z - was.z) > 0.6, w1 = 1 - Math.exp(-dt * 2.2), b = (g.whites || {})[z0] || [1, 1, 1]; if (jump) WHITE.value.set(...b); else WHITE.value.lerp({ x: b[0], y: b[1], z: b[2] }, w1);
      eye = jump ? k : eye * Math.pow(k / eye, w1); was.x = cam.position.x; was.z = cam.position.z; renderer.toneMappingExposure = eye;
    }
    return {
      loaded: seen, get waiting() { return !on; }, get set() { return g; }, get view() { return out; },
      async settled() { let s; do { s = seen; await s; } while (s !== seen); return on; },
      setHour(h) { if (h === hour && on) return; hour = h; seen = show(); },
      /** a bright dot was touched; what comes back goes to the card as `extra` */
      touch(k) { if (k === 'tivi') { tv = !lit(); shine(); return tv; } if (k === 'dan') chord(); return undefined; },
      animate(dt, clock, cam) {
        film(renderer, !scene.userData.look); if (!on) return; g.tick(dt); if (life) life.animate(dt);
        if (stale && cam) { stale = false; g.mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); }
        if (cam) open_(dt, cam);
      },
      dispose() { gone = true; WHITE.value.set(1, 1, 1); if (!ctx.entered) film(renderer, false); g.dispose(); out.dispose(); },
    };
  },
};
