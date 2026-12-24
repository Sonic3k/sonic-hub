/* Flat 507, the family home at Vạn Bảo, as it stood between 2005 and 2013 — drawn after the walk-through videos of June
   2013 and the photographs of those years kept in Sonic Hub, with the machines of each year from the hub's desk. This file
   is the place as the engine sees it. The rooms themselves were made beforehand (dist/world/van-bao-507/: the shapes of a
   set, and how light fell in it at each hour, followed from wall to wall — engine/glow.js reads them); here is only what
   comes and goes: which set a year is shown in, the screens, what moves, how the eye opens in a dark room.
   What is seen from its windows, its balconies and its gate is the estate's own (places/ha-noi/round.js): the gallery
   before the gate and everything out to the skyline. It is a place of its own and the inside behind 507's gate in the
   world of the estate (places/ha-noi): there that world lends what it already holds, and the gate leads back out. */
import * as THREE from 'three';
import { chord } from '../../engine/sound.js';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { SET, OVER, PIANO_FROM, screensOf } from './era.js';
import { liven } from './life.js';
import { card, notes, sayYear, OUT } from './cards.js';
import { SKY, sunDir } from '../ha-noi/sky.js';
import { around } from '../ha-noi/round.js';
import { FLAT } from '../ha-noi/walk.js';

/* The evening sky over the galleries, the yard and the street was made brighter in the west (data/make/light.py: west) after the rooms had their light: from inside, the view keeps the measure the rooms were set to. */
const OUTLOOK = { chieu: { far: 0.45, pho: 0.45, xe: 0.55 } };
/* Nothing in the rooms is lit by the engine's own lamps: this is the sky outside, and how open the eye is to begin with. */
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#f4efe6', '#e6d9c8', '#bba894', '#ffffff'], env: 0.4, exposure: 1, lamps: {} };
const light = {
  sun: sunDir('chieu'), outdoor: true, shadow: { center: [5, 1, 3], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: sunDir(id), ...h }])),
};

/* The walk the tour takes, in the order of the 2013 video: his corner, the big room, the living room, the kitchen, the
   loggia, the parents' room and their balcony, back to the front door.
   A key is { p: [x, y, z], h: heading, pitch, t: seconds to get there, cut?: jump instead of walking, label? }. */
const E = 1.52, tour = [
  { p: [5.5, 1.32, 3.68], h: 270, pitch: -20, t: 0.01, cut: true, label: 'Góc máy tính' },
  { p: [5.5, 1.32, 3.68], h: 270, pitch: -20, t: 3.0 },
  { p: [5.7, E, 4.2], h: 222, pitch: -20, t: 3.4 },
  { p: [5.72, E, 4.7], h: 172, pitch: -6, t: 3.4 },
  { p: [5.78, E, 4.0], h: 60, pitch: -2, t: 3.2 },
  { p: [6.45, E, 3.55], h: 92, pitch: -6, t: 2.8, label: 'Phòng lớn' },
  { p: [7.5, E, 3.66], h: 98, pitch: -8, t: 2.8 },
  { p: [7.98, E, 3.9], h: 84, pitch: -8, t: 1.4 },
  { p: [8.6, E, 4.5], h: 32, pitch: -6, t: 2.8 },
  { p: [8.55, E, 4.6], h: 160, pitch: -10, t: 3.6 },
  { p: [8.5, E, 4.4], h: 276, pitch: -6, t: 3.6 },
  { p: [7.98, E, 3.9], h: 280, pitch: -6, t: 1.6 },
  { p: [6.9, E, 3.55], h: 284, pitch: -4, t: 2.2 },
  { p: [5.9, E, 3.4], h: 330, pitch: -2, t: 2.4 },
  { p: [5.9, E, 2.5], h: 296, pitch: -3, t: 2.4 },
  { p: [4.7, E, 2.2], h: 300, pitch: -5, t: 3.0, label: 'Phòng khách' },
  { p: [2.6, E, 1.85], h: 76, pitch: -5, t: 4.4 },
  { p: [1.05, E, 1.95], h: 66, pitch: -5, t: 3.2 },
  { p: [0.9, E, 1.75], h: 176, pitch: -8, t: 3.2 },
  { p: [3.0, E, 2.2], h: 176, pitch: -7, t: 4.2 },
  { p: [3.1, E, 3.55], h: 150, pitch: -14, t: 3.2, label: 'Bếp' },
  { p: [2.2, E, 3.42], h: 262, pitch: -12, t: 3.2, label: 'Chỗ giặt, nhà tắm' },
  { p: [1.0, E, 3.9], h: 196, pitch: -10, t: 2.8 },
  { p: [1.9, E, 3.42], h: 104, pitch: -8, t: 2.2 },
  { p: [2.78, E, 3.44], h: 146, pitch: -8, t: 1.8 },
  { p: [3.12, E, 4.4], h: 180, pitch: -6, t: 2.2 },
  { p: [2.86, E, 5.7], h: 180, pitch: -5, t: 2.6 },
  { p: [2.86, E, 6.8], h: 110, pitch: -8, t: 2.6, label: 'Lô gia' },
  { p: [3.6, E, 6.95], h: 176, pitch: -8, t: 3.4 },
  { p: [2.9, E, 6.85], h: 262, pitch: -8, t: 3.2 },
  { p: [2.86, E, 5.7], h: 0, pitch: -5, t: 3.0 },
  { p: [3.1, E, 4.2], h: 356, pitch: -4, t: 2.6 },
  { p: [3.1, E, 2.3], h: 60, pitch: -4, t: 3.0 },
  { p: [5.0, E, 2.35], h: 92, pitch: -4, t: 3.0 },
  { p: [6.0, E, 2.36], h: 90, pitch: -5, t: 2.2, label: 'Phòng bố mẹ' },
  { p: [6.95, E, 2.36], h: 52, pitch: -10, t: 2.6 },
  { p: [8.2, E, 2.3], h: 290, pitch: -14, t: 3.6 },
  { p: [8.22, E, 1.62], h: 44, pitch: -8, t: 2.6 },
  { p: [8.9, E, 1.44], h: 72, pitch: -6, t: 2.0 },
  { p: [9.92, E, 1.26], h: 84, pitch: -6, t: 2.4 },
  { p: [10.04, E, 0.45], h: 62, pitch: -6, t: 2.2 },
  { p: [10.86, E, 0.5], h: 104, pitch: -14, t: 2.4, label: 'Ban công nhìn xuống phố' },
  { p: [10.86, E, 0.7], h: 150, pitch: -24, t: 3.6 },
  { p: [10.04, E, 0.45], h: 258, pitch: -5, t: 3.0 },
  { p: [9.92, E, 1.3], h: 268, pitch: -6, t: 2.2 },
  { p: [0.95, E, 1.45], h: 326, pitch: -5, t: 0.01, cut: true, label: 'Cửa ra' },
  { p: [0.75, E, 0.75], h: 356, pitch: -5, t: 3.0 },
];

/** which room a spot is in: the names the light's files use */
const ROOM = [['living', -0.22, 0, 6.35, 2.95], ['parents', 5.56, 0, 10.4, 2.95], ['kitchen', 1.6, 2.93, 4.28, 6.3], ['wet', -0.2, 2.93, 1.62, 6.3], ['corner', 4.28, 2.93, 6.5, 6.3], ['big', 6.5, 2.93, 11.6, 6.3], ['loggia', 1.5, 6.2, 5.3, 7.6], ['west', -1.4, -0.1, -0.1, 3.0], ['cage', 10.3, -0.1, 11.9, 2.95]];
let kept = null;                                   // rooms fetched ahead of a visit: { id, hour, g }
const roomAt = (x, z) => (ROOM.find(r => x >= r[1] && x < r[3] && z >= r[2] && z < r[4]) || ROOM[0])[0];

export default {
  meta, views: P.VIEWS, start: 'phong-khach',
  /* how far the walker may go: the flat, its balconies and its loggia */
  bounds: { x0: -1.0, x1: 11.2, z0: 0.12, z1: 7.2 }, near: 0.06, far: 1400, speed: 1.35, tapRange: 8,
  /* the strip of floor before the front door, faced from inside: walked at, it lets him out (engine/world/foot.js; on the flat's own page: engine/app.js) */
  gate: [0.2, 0.1, 1.12, 0.34, 0, 0], onward: OUT,
  light, tour, card, notes, sayYear,

  /** the rooms of a year fetched ahead of a visit (the world of the estate, when he comes near the gate) */
  ahead({ hour, year = meta.years.start }) { const id = 'flat-' + (SET[year] || '2013'); if (kept && (kept.id !== id || kept.hour !== hour)) { kept.g.dispose(); kept = null; } if (!kept) kept = { id, hour, g: glow(filesOf('van-bao-507'), id, { hour, quiet: true }) }; },

  /** Builds the flat into the scene (and again after the world disposed it: nothing is kept between builds). */
  build({ scene, shared, ctx, renderer }) {
    const base = filesOf('van-bao-507'), sets = new Map(), extra = [], box = ([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 });
    shared.solids.push(...SOLIDS.home.map(box));
    const dots = Object.entries(P.DOTS).map(([id, [x, y, z, r]]) => { const h = { id: id === 'door507' && ctx.entered ? 'ra-ngoai' : id, pos: [x, y, z], r }; ctx.hot.push(h); return [id, h, h.pos]; });
    film(renderer, true);
    /* the estate's sets hang where its gate meets this front door (walk.js: FLAT) */
    const R = around({ hour: ctx.hour, names: ['fifth', 'far', 'pho'] }), there = new THREE.Group(); there.name = 'the estate'; there.position.set(-FLAT[0], 0, -FLAT[1]); there.add(R.root); scene.add(there);
    let gone = false, street = false, hour = ctx.hour, year = meta.years.start, tv = false, now = null, seen = Promise.resolve(), stale = false, eye = 1;
    const tvMat = [];
    /** a year's set of rooms (or what is laid over it): asked for once, kept while it may be wanted again */
    function open(id) {
      let s = sets.get(id); if (s) return s;
      s = { id, g: kept && kept.id === id ? kept.g : glow(base, id, { hour, quiet: true }), life: null }; if (kept && kept.g === s.g) kept = null; sets.set(id, s); s.g.group.visible = false; scene.add(s.g.group);
      s.ready = s.g.built.then(() => { if (gone) return; s.life = liven(s.g); dress(s); });
      return s;
    }
    /** the screens of the year */
    function dress(s) {
      const pic = screensOf(year); for (const m of s.g.mats) {
        const id = m.userData.glow.id; if ((id === 'screen' || id === 'screenpar') && pic[id]) { m.map = pic[id]; m.emissiveMap = pic[id]; m.needsUpdate = true; } if (id === 'calendar' && pic.calendar) { m.map = pic.calendar; m.needsUpdate = true; }
        if (id === 'tvglass') { if (!m.userData.off) m.userData.off = m.color.clone(); m.emissiveMap = pic.tv; m.emissive.set(tv ? '#ffffff' : '#000000'); m.emissiveIntensity = 1.1; m.needsUpdate = true; if (!tvMat.includes(m)) tvMat.push(m); }
      }
    }
    /** where things stand in a set: the dots that go with them, and what stops the walker */
    function settle(set) {
      const of = P.DOTS_OF[set] || {}; for (const [id, h, pos] of dots) { h.off = of[id] === null; h.pos = of[id] || pos; }
      extra.splice(0, extra.length, ...(SOLIDS[set] || []).map(box));
    }
    const setOf = y => 'flat-' + (SET[y] || '2013');
    function show() {
      const of = year, s = open(setOf(of)), all = [s, ...(OVER[of] || []).map(open)]; R.setYear(of);
      seen = Promise.all([...all.flatMap(o => [o.ready, o.g.ahead(hour)]), now && R.ahead(hour)]).then(() => { R.setHour(hour); return Promise.all(all.map(o => o.g.setHour(hour))); }).then(() => {
        if (gone || year !== of) return; for (const o of sets.values()) o.g.group.visible = all.includes(o);
        now = s; for (const o of all) dress(o); s.life.setYear(of); s.life.setClocks(...(meta.hours.find(h => h.id === hour).clock)); settle(SET[of] || '2013'); stale = true; if (!street) { street = true; R.more('xe').catch(() => {}); }
        for (const o of [...sets.values()]) if (sets.size > 3 && !all.includes(o)) { o.g.dispose(); sets.delete(o.id); }
      }).catch(e => { if (!gone) console.warn('the rooms did not come:', e && e.message || e); });
      return seen;
    }
    settle(SET[year]);
    show();
    /* a camera carried from the bright balcony into the kitchen takes a moment to see: how open it is in each room, toward each wind, comes with the light */
    const d = new THREE.Vector3(), was = { x: 1e9, z: 0 }; let seenBy = null;
    function open_(dt, cam) {
      const all = now && now.g.eyes, e = all && all[roomAt(cam.position.x, cam.position.z)]; if (!e) return; if (all !== seenBy) { seenBy = all; was.x = 1e9; }      // (another hour, another set: seen as it is at once)
      cam.getWorldDirection(d); const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2], k = Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0));
      const jump = Math.hypot(cam.position.x - was.x, cam.position.z - was.z) > 0.6; const w1 = 1 - Math.exp(-dt * 2.2), b = (now.g.whites || {})[roomAt(cam.position.x, cam.position.z)] || [1, 1, 1]; if (jump) WHITE.value.set(...b); else WHITE.value.lerp({ x: b[0], y: b[1], z: b[2] }, w1);
      eye = jump ? k : eye * Math.pow(k / eye, w1); was.x = cam.position.x; was.z = cam.position.z; renderer.toneMappingExposure = eye;
    }
    return {
      loaded: seen, get set() { return now; }, round: R, extra, get waiting() { return !now; },
      async settled() { let s; do { s = seen; await s; await R.ready(); } while (s !== seen); return !!now; },
      /* (the slider run through the years: only the year it rests on is fetched) */
      setYear(y) { year = y; if (!now || now.id === setOf(y)) show(); else seen = new Promise(r => setTimeout(r, 200)).then(() => (gone || year !== y ? null : show())); },
      setHour(id) { if (id === 'toi' !== tv) { tv = id === 'toi'; } if (id === hour && now) return; hour = id; show(); },
      /** a bright dot was touched; what comes back goes to the card as `extra` */
      touch(id) { if (id === 'tv') { tv = !tv; for (const m of tvMat) m.emissive.set(tv ? '#ffffff' : '#000000'); return tv; } if (id === 'piano' && SET[year] >= PIANO_FROM) chord(); return undefined; },

      animate(dt, clock, cam) {
        film(renderer, !scene.userData.look); R.dim(OUTLOOK); R.tick(dt); if (!now) return; now.g.tick(dt); now.life.animate(dt, { fan1: 7, fan2: 5, fan3: 4 });
        if (stale && cam) { stale = false; const dots = scene.children.filter(o => o.isSprite || o.isMesh && o.renderOrder >= 19); now.g.mirror(renderer, scene, dots); }
        if (cam) open_(dt, cam);
      },
      dispose() { gone = true; WHITE.value.set(1, 1, 1); if (!ctx.entered) film(renderer, false); for (const s of sets.values()) s.g.dispose(); sets.clear(); R.dispose(); },
    };
  },
};
