/* The FPT University at toà nhà Detech from inside, as his photographs of 2009, 2010 and 2012 have it. This file is the place
   as the engine sees it. The rooms were made beforehand (dist/world/fpt-detech/: seven sets of shapes, and how light fell in
   each at each hour, followed from wall to wall — engine/glow.js reads them; data/make/ made them): here is which sets a stretch
   of days has, which of them show from where he stands, how the eye opens in each room, and what lies outside the windows —
   pictures of the quarter's own model (places/ha-noi/buildings/detech) set far out round the house.
   It is a place of its own and the inside behind the porch of the school in the world of Hà Nội (places/ha-noi). */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from '../../engine/glow.js';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { VIEW, HALF, ROW, BACK } from './view.js';
import { card, notes, OUT } from './cards.js';
import { SKY, sunDir } from '../ha-noi/sky.js';

/** the sets of rooms of each stretch of days, in the order they are fetched */
const SETS = { 2009: ['sanh', 'phong', 'lop-2010', 'tren', 'cangtin-2009'], 2012: ['sanh', 'phong', 'bao-ve-2012', 'tren', 'cangtin-2012'] };
/** what shows from a spot: the ground floor's rooms behind their doors from the corridor and the glass before it, the stair from both floors (from the canteen through the glass door at its end, when he looks that way: n, how far south he looks, 1 to -1), the floor above from the stair up */
const shows = {
  sanh: (x, y, z, n = -1) => y < 4.9 || z < -17.4 || (n < -0.2 && x < 10 && z < 1), phong: (x, y, z) => y < 4.4 && ((x < 1 && z < 5 && x > -24) || (z < -4.8 && z > -7.4)), 'lop-2010': (x, y, z) => y < 4.4 && x < -9 && z < -4.8, 'bao-ve-2012': (x, y, z) => shows['lop-2010'](x, y, z),
  tren: (x, y, z) => y > 4.4 || (z < -17 && x < 2.2 && y > 2.2), 'cangtin-2009': (x, y, z) => y > 4.4, 'cangtin-2012': (x, y, z) => y > 4.4,
};

/* Nothing in the rooms is lit by the engine's own lamps: this is the sky, and how open the eye is to begin with. */
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#f4efe6', '#e6e2d8', '#a8a89c', '#ffffff'], env: 0.4, exposure: 1, lamps: {} };
const light = {
  sun: sunDir('chieu'), outdoor: true, shadow: { center: [0, 1, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {},
  hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: sunDir(id), ...h }])),
};

/** how bright what lies outside stands against the rooms: by day the eye is set to the rooms */
const BRIGHT = { sang: 1.3, chieu: 1.12, toi: 0.95 };
/** the walls round the yard behind and its ground (view.js: BACK): plain sheets with their openings left free, a sill under each and a slab over it; the picture they wear is 0.74 bright on the whole */
function behind(pic) {
  const g = new THREE.Group(), sheets = { N: [], W: [], yard: [], fence: [], roof: [] }, mats = {}, geos = [], put = (k, c, uv, s) => sheets[k].push([c, uv, s]); g.name = 'behind'; g.visible = false;
  const cuts = (lo, hi, step, own) => [...new Set([lo, hi, ...own, ...Array.from({ length: Math.floor((hi - lo) / step) }, (_, i) => lo + (i + 1) * step)])].filter(v => v >= lo && v <= hi).sort((a, b) => a - b), foot = BACK.deep - 0.1, dim = v => 1 - 0.3 * Math.exp((foot - v) / 0.55);
  for (const [side, c, a0, a1, top, open] of BACK.walls) {
    const at = (u, v, w = 0) => side === 'N' ? [u, v, c - w] : [c - w, v, u], us = cuts(a0, a1, 2.4, open.flatMap(o => o.slice(0, 2))), vs = cuts(foot, top, 0.9, open.flatMap(o => o.slice(2)));
    const sheet = (u0, u1, v0, v1, w0, w1, s0, s1 = s0) => put(side, [at(u0, v0, w0), at(u1, v0, w0), at(u1, v1, w1), at(u0, v1, w1)], [u0 / 4, v0 / 4, u1 / 4, v0 / 4, u1 / 4, (v1 + w1 - w0) / 4, u0 / 4, (v1 + w1 - w0) / 4], [s0, s0, s1, s1]);
    for (let i = 1; i < us.length; i++) for (let j = 1; j < vs.length; j++) { const u = (us[i - 1] + us[i]) / 2, v = (vs[j - 1] + vs[j]) / 2; if (!open.some(o => u > o[0] && u < o[1] && v > o[2] && v < o[3])) sheet(us[i - 1], us[i], vs[j - 1], vs[j], 0, 0, dim(vs[j - 1]), dim(vs[j])); }
    const shelf = (u0, u1, v0, v1, out) => { sheet(u0, u1, v0, v1, out, out, 0.96); sheet(u0, u1, v1, v1, 0, out, 1.05); sheet(u0, u1, v0, v0, 0, out, 0.42, 0.55); for (const u of [u0, u1]) put(side, [at(u, v0), at(u, v0, out), at(u, v1, out), at(u, v1)], [0, 0, out / 4, 0, out / 4, 0.03, 0, 0.03], [0.8, 0.8, 0.8, 0.8]); };
    for (const [u0, u1, v0, v1] of open) { if (v0 > 0.5) shelf(u0 - 0.08, u1 + 0.08, v0 - 0.07, v0, 0.08); if (v0 > 0.5) shelf(u0 - 0.15, u1 + 0.15, v1 + 0.08, v1 + 0.15, 0.4); }
  }
  const y = BACK.deep, n = 8, [a, b, c, d] = BACK.yard,
    on = (i, j) => { const s = i / n, t = j / n, m = k => (a[k] * (1 - s) + b[k] * s) * (1 - t) + (d[k] * (1 - s) + c[k] * s) * t; return [m(0), y, m(1)]; }, near = q => 1 - 0.3 * Math.exp((q[2] - a[1]) / 0.8) - 0.3 * Math.exp((q[0] - b[0]) / 0.8);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const q = [on(i, j), on(i + 1, j), on(i + 1, j + 1), on(i, j + 1)]; put('yard', q, q.flatMap(p => [p[0] / 5, p[2] / 5]), q.map(near)); }
  const [x0, z0, x1, z1, h] = BACK.slab, block = (x0, z0, z1, y0, y1) => { put('yard', [[x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0]], [0, 0, 0.5, 0, 0.5, 0.06, 0, 0.06], [0.62, 0.62, 0.78, 0.78]); put('yard', [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0]], [0, 0, 0.5, 0, 0.5, 0.06, 0, 0.06], [0.7, 0.7, 0.86, 0.86]); put('yard', [[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], [x0 / 5, z0 / 5, x1 / 5, z0 / 5, x1 / 5, z1 / 5, x0 / 5, z1 / 5], [1.08, 0.9, 0.9, 1.08]); };
  block(x0, z0, z1, y, h - 0.005); block(x0 - 0.32, z0 + 0.35, z1 - 0.35, y, (y + h) / 2);
  const [e, f, up] = BACK.fence; put('fence', [[e[0], y, e[1]], [f[0], y, f[1]], [f[0], up, f[1]], [e[0], up, e[1]]], [0, 0, 2, 0, 2, 0.4, 0, 0.4], [0.8, 0.7, 1, 0.95]); for (const r of BACK.roof) put('roof', r.map(p => [p[0], up, p[1]]), r.flatMap(p => [p[0] / 4, (p[1] + 0.285 * p[0]) / 1.44]), [1, 1, 1, 1]);
  for (const [k, list] of Object.entries(sheets)) {
    const q = new THREE.BufferGeometry(), I = list.flatMap((_, i) => [0, 1, 2, 0, 2, 3].map(j => 4 * i + j)); q.setAttribute('position', new THREE.Float32BufferAttribute(list.flatMap(s => s[0].flat()), 3)); q.setAttribute('uv', new THREE.Float32BufferAttribute(list.flatMap(s => s[1]), 2)); q.setAttribute('color', new THREE.Float32BufferAttribute(list.flatMap(s => s[2].flatMap(v => [v, v, v])), 3)); q.setIndex(I); geos.push(q);
    mats[k] = new THREE.MeshBasicMaterial({ toneMapped: false, fog: false, vertexColors: true, side: THREE.DoubleSide }); const m = new THREE.Mesh(q, mats[k]); m.name = 'behind ' + k; g.add(m); pic('ngoai-' + ({ N: 'vach', W: 'vach', roof: 'ton' }[k] || 'san')).then(t => { if (!t) return; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true; mats[k].map = t; mats[k].needsUpdate = true; });
  }
  return { g, wear(hour) { for (const [k, c] of Object.entries(BACK.paint[hour])) mats[k].color.set(c).multiplyScalar((BRIGHT[hour] || 1) / 0.74); }, dispose() { geos.forEach(q => q.dispose()); Object.values(mats).forEach(m => m.dispose()); } };
}
/** … and itself: the squares of view.js, one picture for each floor's, fetched when he first comes to that floor */
function outside(base) {
  const g = new THREE.Group(), geos = [], some = [], loader = new THREE.TextureLoader(), pics = new Map(), floors = {}; g.name = 'outside'; let want = null;
  for (const [id, list] of Object.entries(VIEW)) {
    const f = floors[id] = { g: new THREE.Group(), mat: new THREE.MeshBasicMaterial({ toneMapped: false, fog: false }), at: null }; f.g.name = 'outside ' + id; f.g.visible = false; g.add(f.g);
    const row = ROW[id], rows = Math.ceil(list.length / row), cut = (n, i, v) => (i + 0.002 + v * 0.996) / n;
    list.forEach(([x, y, z, a, far, east = 0, where, more = 0], i) => {
      const r = a * Math.PI / 180, w = 2 * far * HALF, sheet = (wide, off, u) => {
        const q = new THREE.PlaneGeometry(wide, w), uv = q.attributes.uv; for (let k = 0; k < uv.count; k++) uv.setXY(k, cut(row, i % row, u(uv.getX(k))), cut(rows, rows - 1 - Math.floor(i / row), uv.getY(k))); geos.push(q);
        const m = new THREE.Mesh(q, f.mat); m.position.set(x + east + Math.sin(r) * far + Math.cos(r) * off, y, z - Math.cos(r) * far + Math.sin(r) * off); m.rotation.y = -r; m.renderOrder = -1; f.g.add(m); if (where) some.push([m, where]);
      };
      sheet(w, 0, u => u); if (more) sheet(w * more, -w * (1 + more) / 2, u => (1 - u) * more);
    });
  }
  const pic = id => { if (!pics.has(id)) pics.set(id, new Promise(ok => loader.load(base + id + '.webp', t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; ok(t); }, undefined, () => ok(null)))); return pics.get(id); };
  const back = behind(pic); g.add(back.g);
  return {
    g,
    /** the picture of an hour for the floor he is on (up: the floor above) */
    show(year, hour, up) {
      back.wear(hour);
      const id = up ? 'tren' : 'duoi', f = floors[id], name = `ngoai-${year}-${hour}-${id}`; want = name; if (f.at === name) { for (const q of Object.values(floors)) q.g.visible = q === f; return Promise.resolve(); }
      return pic(name).then(t => { if (want !== name || !t) return; f.at = name; f.mat.map = t; f.mat.color.setScalar(BRIGHT[hour] || 1); f.mat.needsUpdate = true; for (const q of Object.values(floors)) q.g.visible = q === f; });
    },
    /** the squares that belong to one window, while he stands where he can see it */
    from(p) { for (const [m, [x0, z0, x1, z1]] of some) m.visible = p.x > x0 && p.x < x1 && p.z > z0 && p.z < z1; back.g.visible = p.z < -6 && p.x < 16; },
    dispose() { want = null; back.dispose(); geos.forEach(q => q.dispose()); for (const f of Object.values(floors)) f.mat.dispose(); for (const p of pics.values()) p.then(t => t && t.dispose()); g.removeFromParent(); },
  };
}

/* The way round: in by the porch, round the basin, into the students' office through the glass, the corridor and its two rooms; back along the corridor and north past the painting to the
   school's glass doors, up the stair behind them; through the glass door at its head into the canteen, down its whole length, the corridor of the classrooms and 225.
   A key is { p: [x, y, z], h: heading, pitch, t: seconds to get there, cut?: jump instead of walking, label? }. */
const E = 1.52, tour = [
  { p: [0, E, 12.2], h: 0, pitch: -3, t: 0.01, cut: true, label: 'Cửa vào' }, { p: [0, E, 6.2], h: 0, pitch: -4, t: 4.6 }, { p: [-1.2, E, 4.2], h: 350, pitch: -6, t: 2.0 }, { p: [-2.0, E, 1.4], h: 48, pitch: -13, t: 2.8, label: 'Bể ca rô, bình hoa ly' },
  { p: [-2.0, E, -1.6], h: 92, pitch: -12, t: 3.4 }, { p: [-2.0, E, -3.2], h: 66, pitch: -4, t: 2.4 }, { p: [-2.0, E, -1.4], h: 180, pitch: -4, t: 2.2 }, { p: [-2.1, E, -0.53], h: 268, pitch: -4, t: 1.8 },
  { p: [-5.2, E, -0.55], h: 266, pitch: -4, t: 2.8 }, { p: [-5.8, E, -1.75], h: 270, pitch: -4, t: 1.8, label: 'Dịch vụ sinh viên' }, { p: [-7.9, E, -1.8], h: 284, pitch: -6, t: 2.4 }, { p: [-8.0, E, -1.8], h: 214, pitch: -6, t: 2.6 },
  { p: [-7.4, E, -1.8], h: 96, pitch: -3, t: 2.8 }, { p: [-5.7, E, -1.85], h: 80, pitch: -3, t: 1.8 }, { p: [-5.6, E, -3.6], h: 2, pitch: -3, t: 2.2 }, { p: [-5.6, E, -5.4], h: 350, pitch: -3, t: 1.8 },
  { p: [-6.4, E, -6.1], h: 276, pitch: -3, t: 1.8, label: 'Hành lang' }, { p: [-8.6, E, -6.1], h: 290, pitch: -3, t: 2.2 }, { p: [-9.55, E, -6.5], h: 346, pitch: -4, t: 1.8 }, { p: [-9.55, E, -8.8], h: 352, pitch: -7, t: 2.4, label: 'Phòng tường kem' },
  { p: [-10.2, E, -11.2], h: 350, pitch: -7, t: 2.6 }, { p: [-10.1, E, -11.0], h: 176, pitch: -5, t: 3.2 }, { p: [-9.6, E, -9.0], h: 176, pitch: -5, t: 2.2 }, { p: [-9.55, E, -6.9], h: 190, pitch: -3, t: 2.0 },
  { p: [-10.4, E, -6.1], h: 262, pitch: -3, t: 1.8 }, { p: [-19.4, E, -6.1], h: 268, pitch: -3, t: 6.2 }, { p: [-21.0, E, -6.3], h: 330, pitch: -4, t: 2.0 }, { p: [-21.2, E, -8.0], h: 16, pitch: -6, t: 2.0, label: 'Phòng tường xanh' },
  { p: [-20.3, E, -8.15], h: 104, pitch: -8, t: 3.4 }, { p: [4.6, E, -6.1], h: 90, pitch: -3, t: 0.01, cut: true, label: 'Hành lang sang cầu thang' }, { p: [11.6, E, -6.1], h: 88, pitch: -3, t: 4.8 }, { p: [12.95, E, -7.4], h: 10, pitch: -3, t: 2.0 },
  { p: [12.75, E, -11.0], h: 22, pitch: -2, t: 2.8, label: 'Bức tường vẽ' }, { p: [12.85, E, -14.2], h: 14, pitch: -3, t: 3.0 }, { p: [12.95, E, -20.4], h: 350, pitch: -3, t: 4.2 }, { p: [12.2, E, -22.2], h: 284, pitch: -3, t: 2.0 },
  { p: [10.4, E, -22.3], h: 264, pitch: -3, t: 1.8, label: 'Sảnh cầu thang' }, { p: [5.4, E, -22.6], h: 268, pitch: -1, t: 3.8 }, { p: [1.6, E, -22.82], h: 270, pitch: 6, t: 2.6 }, { p: [-1.2, E + 1.33, -22.82], h: 268, pitch: 3, t: 2.4 }, { p: [-2.0, E + 1.33, -22.5], h: 196, pitch: 8, t: 1.6 },
  { p: [-2.02, E + 2.0, -20.8], h: 180, pitch: 7, t: 1.6 }, { p: [-2.02, E + 2.67, -19.2], h: 150, pitch: 5, t: 1.6 }, { p: [-1.5, E + 2.67, -18.72], h: 92, pitch: 8, t: 1.4 }, { p: [1.3, E + 4, -18.72], h: 88, pitch: 0, t: 2.4 },
  { p: [4.2, E + 4, -19.6], h: 40, pitch: -4, t: 2.2, label: 'Đầu cầu thang' }, { p: [5.4, E + 4, -19.4], h: 340, pitch: -4, t: 2.2 }, { p: [5.4, E + 4, -19.2], h: 184, pitch: -4, t: 2.8 }, { p: [5.35, E + 4, -16.8], h: 178, pitch: -5, t: 2.2, label: 'Căng tin' },
  { p: [6.2, E + 4, -13.6], h: 170, pitch: -5, t: 2.6 }, { p: [6.3, E + 4, -8.0], h: 196, pitch: -5, t: 4.2 }, { p: [6.3, E + 4, -3.0], h: 168, pitch: -5, t: 3.8 }, { p: [6.4, E + 4, 3.0], h: 176, pitch: -5, t: 4.2 }, { p: [7.1, E + 4, 6.6], h: 158, pitch: -6, t: 3.0 }, { p: [7.0, E + 4, 6.7], h: 352, pitch: -5, t: 4.2 },
  { p: [6.9, E + 4, 4.0], h: 318, pitch: -4, t: 1.8 }, { p: [4.4, E + 4, 4.0], h: 272, pitch: -3, t: 2.0, label: 'Hành lang lớp học' }, { p: [-3.4, E + 4, 4.4], h: 268, pitch: -3, t: 5.4 }, { p: [-4.6, E + 4, 4.9], h: 196, pitch: -3, t: 1.8 },
  { p: [-4.6, E + 4, 6.9], h: 162, pitch: -6, t: 2.2, label: 'Phòng 225' }, { p: [-3.6, E + 4, 8.6], h: 100, pitch: -9, t: 2.8 }, { p: [-3.5, E + 4, 8.7], h: 268, pitch: -4, t: 3.8 },
];

export default {
  meta, views: P.VIEWS, start: 'sanh',
  bounds: { x0: -32.1, x1: 39.2, z0: -35.6, z1: 14.0 }, floor: P.floor, near: 0.06, far: 900, speed: 1.6, tapRange: 12,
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
        film(renderer, !scene.userData.look); let n = -1; if (cam) { cam.getWorldDirection(d); n = d.z; const far = at.distanceTo(cam.position) > 3; at.copy(cam.position); if (far && !ready(at)) all = come(); if ((at.y > 4.2) !== up) { up = !up; looked = view.show(year, hour, up); } view.from(at); }
        for (const s of sets.values()) { s.g.group.visible = s.hour !== null && shows[s.n](at.x, at.y, at.z, n); if (s.g.group.visible) s.g.tick(dt); }
        const s = [...sets.values()].find(q => q.stale && q.g.group.visible); if (s && cam) { s.stale = false; s.g.mirror(renderer, scene, scene.children.filter(o => o.isSprite || (o.isMesh && o.renderOrder >= 19))); }      // (what its floors mirror, one set a frame)
        if (cam) open_(dt, cam);
      },
      dispose() { gone = true; turn++; if (!ctx.entered) film(renderer, false); for (const s of sets.values()) s.g.dispose(); sets.clear(); view.dispose(); },
    };
  },
};
