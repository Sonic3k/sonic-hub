/* The FPT University at toà nhà Detech from inside, as his photographs of 2009, 2010 and 2012 have it. This file is the place
   as the engine sees it. The rooms were made beforehand (dist/world/fpt-detech/: seven sets of shapes, and how light fell in
   each at each hour, followed from wall to wall — engine/glow.js reads them; data/make/ made them): here is which sets a stretch
   of days has, which of them show from where he stands, how the eye opens in each room, and what lies outside the windows — five
   pictures of the quarter's own model (places/ha-noi/buildings/detech) set far out round the house.
   It is a place of its own and the inside behind the porch of the school in the world of Hà Nội (places/ha-noi). */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { VIEW, HALF } from './view.js';
import { card, notes, OUT } from './cards.js';
import { SKY, sunDir } from '../ha-noi/sky.js';

/** the sets of rooms of each stretch of days, in the order they are fetched */
const SETS = { 2009: ['sanh', 'phong', 'lop-2010', 'tren', 'cangtin-2009'], 2012: ['sanh', 'phong', 'bao-ve-2012', 'tren', 'cangtin-2012'] };
/** what shows from a spot: the ground floor's rooms behind their doors from the corridor and the glass before it, the floor above from the stair up */
const shows = {
  sanh: (x, y, z) => y < 4.9 || x > 8.2, phong: (x, y, z) => y < 4.4 && x < 1 && z < 5 && x > -24, 'lop-2010': (x, y, z) => y < 4.4 && x < -9 && z < -4.8, 'bao-ve-2012': (x, y, z) => shows['lop-2010'](x, y, z),
  tren: (x, y, z) => y > 4.4 || (x > 22 && z > 5), 'cangtin-2009': (x, y, z) => y > 4.4 || (x > 29 && y > 2.4), 'cangtin-2012': (x, y, z) => shows['cangtin-2009'](x, y, z),
};

/* Nothing in the rooms is lit by the engine's own lamps: this is the sky, and how open the eye is to begin with. */
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#f4efe6', '#e6e2d8', '#a8a89c', '#ffffff'], env: 0.4, exposure: 1, lamps: {} };
const light = {
  sun: sunDir('chieu'), outdoor: true, shadow: { center: [0, 1, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: sunDir(id), ...h }])),
};

/** how bright what lies outside stands against the rooms: by day the eye is set to the rooms */
const BRIGHT = { sang: 1.3, chieu: 1.12, toi: 0.95 };
/** … and itself: the squares of view.js, one picture for each floor's five, fetched when he first comes to that floor */
function outside(base) {
  const g = new THREE.Group(), geos = [], loader = new THREE.TextureLoader(), pics = new Map(), floors = {}; g.name = 'outside'; let want = null;
  for (const [id, list] of Object.entries(VIEW)) {
    const f = floors[id] = { g: new THREE.Group(), mat: new THREE.MeshBasicMaterial({ toneMapped: false, fog: false }), at: null }; f.g.name = 'outside ' + id; f.g.visible = false; g.add(f.g);
    list.forEach(([x, y, z, a, far, east = 0], i) => {
      const q = new THREE.PlaneGeometry(2 * far * HALF, 2 * far * HALF), uv = q.attributes.uv; for (let k = 0; k < uv.count; k++) uv.setX(k, (i + 0.002 + uv.getX(k) * 0.996) / list.length); geos.push(q);
      const m = new THREE.Mesh(q, f.mat), r = a * Math.PI / 180; m.position.set(x + east + Math.sin(r) * far, y, z - Math.cos(r) * far); m.rotation.y = -r; m.renderOrder = -1; f.g.add(m);
    });
  }
  const pic = id => { if (!pics.has(id)) pics.set(id, new Promise(ok => loader.load(base + id + '.webp', t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; ok(t); }, undefined, () => ok(null)))); return pics.get(id); };
  return {
    g,
    /** the picture of an hour for the floor he is on (up: the floor above) */
    show(year, hour, up) {
      const id = up ? 'tren' : 'duoi', f = floors[id], name = `ngoai-${year}-${hour}-${id}`; want = name; if (f.at === name) { for (const q of Object.values(floors)) q.g.visible = q === f; return Promise.resolve(); }
      return pic(name).then(t => { if (want !== name || !t) return; f.at = name; f.mat.map = t; f.mat.color.setScalar(BRIGHT[hour] || 1); f.mat.needsUpdate = true; for (const q of Object.values(floors)) q.g.visible = q === f; });
    },
    dispose() { want = null; geos.forEach(q => q.dispose()); for (const f of Object.values(floors)) f.mat.dispose(); for (const p of pics.values()) p.then(t => t && t.dispose()); g.removeFromParent(); },
  };
}

/* The way round: in by the porch, round the basin, into the students' office through the glass, the corridor and its two rooms, then the glass passage to the stair, up to the
   canteen, the corridor of the classrooms and 225.
   A key is { p: [x, y, z], h: heading, pitch, t: seconds to get there, cut?: jump instead of walking, label? }. */
const E = 1.52, tour = [
  { p: [0, E, 12.2], h: 0, pitch: -3, t: 0.01, cut: true, label: 'Cửa vào' }, { p: [0, E, 6.2], h: 0, pitch: -4, t: 4.6 }, { p: [-1.2, E, 4.2], h: 350, pitch: -6, t: 2.0 }, { p: [-2.0, E, 1.4], h: 48, pitch: -13, t: 2.8, label: 'Bể ca rô, bình hoa ly' },
  { p: [-2.0, E, -1.6], h: 92, pitch: -12, t: 3.4 }, { p: [-2.0, E, -3.2], h: 66, pitch: -4, t: 2.4 }, { p: [-2.0, E, -1.4], h: 180, pitch: -4, t: 2.2 }, { p: [-2.1, E, -0.53], h: 268, pitch: -4, t: 1.8 },
  { p: [-5.2, E, -0.55], h: 266, pitch: -4, t: 2.8 }, { p: [-5.8, E, -1.75], h: 270, pitch: -4, t: 1.8, label: 'Dịch vụ sinh viên' }, { p: [-7.9, E, -1.8], h: 284, pitch: -6, t: 2.4 }, { p: [-8.0, E, -1.8], h: 214, pitch: -6, t: 2.6 },
  { p: [-7.4, E, -1.8], h: 96, pitch: -3, t: 2.8 }, { p: [-5.7, E, -1.85], h: 80, pitch: -3, t: 1.8 }, { p: [-5.6, E, -3.6], h: 2, pitch: -3, t: 2.2 }, { p: [-5.6, E, -5.4], h: 350, pitch: -3, t: 1.8 },
  { p: [-6.4, E, -6.1], h: 276, pitch: -3, t: 1.8, label: 'Hành lang' }, { p: [-8.6, E, -6.1], h: 290, pitch: -3, t: 2.2 }, { p: [-9.55, E, -6.5], h: 346, pitch: -4, t: 1.8 }, { p: [-9.55, E, -8.8], h: 352, pitch: -7, t: 2.4, label: 'Phòng tường kem' },
  { p: [-10.2, E, -11.2], h: 350, pitch: -7, t: 2.6 }, { p: [-10.1, E, -11.0], h: 176, pitch: -5, t: 3.2 }, { p: [-9.6, E, -9.0], h: 176, pitch: -5, t: 2.2 }, { p: [-9.55, E, -6.9], h: 190, pitch: -3, t: 2.0 },
  { p: [-10.4, E, -6.1], h: 262, pitch: -3, t: 1.8 }, { p: [-19.4, E, -6.1], h: 268, pitch: -3, t: 6.2 }, { p: [-21.0, E, -6.3], h: 330, pitch: -4, t: 2.0 }, { p: [-21.2, E, -8.0], h: 16, pitch: -6, t: 2.0, label: 'Phòng tường xanh' },
  { p: [-20.3, E, -8.15], h: 104, pitch: -8, t: 3.4 }, { p: [2.0, E, 5.1], h: 90, pitch: -3, t: 0.01, cut: true, label: 'Lối kính sang cầu thang' }, { p: [11.6, E, 5.1], h: 92, pitch: -3, t: 6.0 }, { p: [12.85, E, 6.2], h: 160, pitch: -3, t: 2.0 },
  { p: [12.85, E, 10.2], h: 150, pitch: -4, t: 2.6 }, { p: [14.2, E, 11.3], h: 96, pitch: -3, t: 2.0 }, { p: [21.4, E, 11.25], h: 90, pitch: -4, t: 4.6 }, { p: [24.6, E, 11.1], h: 74, pitch: -4, t: 2.4, label: 'Sảnh cầu thang' },
  { p: [28.4, E, 11.72], h: 88, pitch: 3, t: 2.8 }, { p: [31.6, E + 1.46, 11.75], h: 88, pitch: 4, t: 2.6 }, { p: [32.95, E + 1.46, 11.7], h: 40, pitch: 6, t: 1.8 }, { p: [33.12, E + 1.72, 10.6], h: 2, pitch: 5, t: 1.6 },
  { p: [33.12, E + 3.86, 7.2], h: 358, pitch: 3, t: 2.8 }, { p: [33.0, E + 4, 6.0], h: 320, pitch: -2, t: 1.6 }, { p: [31.4, E + 4, 5.6], h: 270, pitch: -3, t: 1.8 }, { p: [23.4, E + 4, 5.9], h: 266, pitch: -4, t: 4.8 },
  { p: [20.6, E + 4, 5.95], h: 262, pitch: -5, t: 2.0, label: 'Căng tin' }, { p: [18.4, E + 4, 6.35], h: 226, pitch: -6, t: 2.4 }, { p: [16.2, E + 4, 6.35], h: 122, pitch: -7, t: 3.0 }, { p: [14.2, E + 4, 6.3], h: 20, pitch: -5, t: 3.0 },
  { p: [12.0, E + 4, 5.8], h: 290, pitch: -3, t: 2.4 }, { p: [9.2, E + 4, 5.6], h: 272, pitch: -3, t: 2.2 }, { p: [6.0, E + 4, 5.6], h: 270, pitch: -3, t: 2.4, label: 'Hành lang lớp học' }, { p: [0.9, E + 4, 5.6], h: 264, pitch: -3, t: 3.4 },
  { p: [-0.1, E + 4, 6.0], h: 200, pitch: -3, t: 1.8 }, { p: [-0.1, E + 4, 8.2], h: 162, pitch: -6, t: 2.2, label: 'Phòng 225' }, { p: [0.6, E + 4, 9.6], h: 104, pitch: -9, t: 2.8 }, { p: [0.8, E + 4, 9.7], h: 268, pitch: -4, t: 3.8 },
];

export default {
  meta, views: P.VIEWS, start: 'sanh',
  bounds: { x0: -27.4, x1: 33.9, z0: -15.8, z1: 14.0 }, floor: P.floor, near: 0.06, far: 900, speed: 1.6, tapRange: 12,
  /* the porch before the street, faced from inside: walked at, it lets him out (engine/world/foot.js; on the school's own page: engine/app.js) */
  gate: [-1.2, 13.0, 1.2, 14.2, 180, 0], onward: OUT,
  light, tour, card, notes,

  build({ scene, shared, ctx, renderer, phase }) {
    const base = filesOf(meta.id), year = SETS[phase] ? phase : meta.start, names = SETS[year], sets = new Map(), box = ([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 }), at = new THREE.Vector3(...P.VIEWS.cua.pose.slice(0, 3));
    let gone = false, hour = ctx.hour, turn = 0, eye = 1, was = new THREE.Vector3(1e6, 0, 0), seenBy = null; const d = new THREE.Vector3();
    for (const n of names) for (const s of SOLIDS[n] || []) shared.solids.push(box(s));
    for (const [id, [x, y, z, r]] of Object.entries(P.DOTS)) ctx.hot.push({ id: id === 'cua-truong' && ctx.entered ? 'ra-ngoai' : id, pos: [x, y, z], r });
    film(renderer, true); const view = outside(base); scene.add(view.g); let up = false, looked = view.show(year, hour, up);
    /** one set: asked for once; it shows when its shapes and the light of the hour are there, and he stands where it can be seen */
    function open(n) {
      if (sets.has(n)) return sets.get(n); const s = { n, g: glow(base, n, { hour, quiet: true, cells: n === 'sanh' ? 9 : 0 }), hour: null, stale: false }; sets.set(n, s); scene.add(s.g.group); light_(s); return s;
    }
    function light_(s) { const h = hour; s.coming = s.g.setHour(h).then(() => { if (!gone && hour === h) { s.hour = h; s.stale = true; } }).catch(e => { if (!gone) console.warn(`the rooms "${s.n}" did not come:`, e && e.message || e); }); return s.coming; }
    /** the rooms he stands in or looks into first, the others after them, one by one */
    const wanted = p => names.filter(n => shows[n](p.x, p.y, p.z));
    let first = null; const come = async () => { const my = ++turn, now = wanted(at); first = Promise.all(now.map(n => { const s = open(n); return s.hour === hour ? null : s.coming; })); await first; for (const n of names) { if (gone || my !== turn) return; await open(n).coming; } };
    const ready = p => wanted(p).every(n => sets.has(n) && sets.get(n).hour === hour); let all = come();
    /* how open the eye is in each room, toward each wind, comes with the light; carried from one room into the next it takes a moment */
    function open_(dt, cam) {
      const p = cam.position; let e = null; for (const s of sets.values()) { if (s.hour !== hour || !s.g.eyes || !s.g.head) continue; const z = s.g.head.zones.find(q => q.lo[0] <= p.x && p.x < q.hi[0] && q.lo[2] <= p.z && p.z < q.hi[2] && q.lo[1] - 0.3 <= p.y && p.y < q.hi[1] + 0.3); if (z && s.g.eyes[z.id]) { e = s.g.eyes[z.id]; break; } }
      if (!e) return; cam.getWorldDirection(d); const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2], k = Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0)), jump = was.distanceTo(p) > 0.8 || seenBy !== hour;
      seenBy = hour; was.copy(p); eye = jump ? k : eye * Math.pow(k / eye, 1 - Math.exp(-dt * 2.0)); WHITE.value.set(1, 1, 1); renderer.toneMappingExposure = eye;
    }
    return {
      loaded: first, get waiting() { return !ready(at); }, sets,
      async settled() { let a; do { a = all; await a; await looked; } while (a !== all); return ready(at); },
      setYear() {},
      setHour(id) { if (id === hour) return; hour = id; looked = view.show(year, id, up); for (const s of sets.values()) light_(s); all = come(); },
      animate(dt, clock, cam) {
        film(renderer, !scene.userData.look); if (cam) { const far = at.distanceTo(cam.position) > 3; at.copy(cam.position); if (far && !ready(at)) all = come(); if ((at.y > 4.2) !== up) { up = !up; looked = view.show(year, hour, up); } }
        for (const s of sets.values()) { s.g.group.visible = s.hour !== null && shows[s.n](at.x, at.y, at.z); if (s.g.group.visible) s.g.tick(dt); }
        const s = [...sets.values()].find(q => q.stale && q.g.group.visible); if (s && cam) { s.stale = false; s.g.mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); }      // (what its floors mirror, one set a frame)
        if (cam) open_(dt, cam);
      },
      dispose() { gone = true; turn++; if (!ctx.entered) film(renderer, false); for (const s of sets.values()) s.g.dispose(); sets.clear(); view.dispose(); },
    };
  },
};
