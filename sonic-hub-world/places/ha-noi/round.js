/* What stands round flat 507: the fifth floor's gallery with its stair, the estate's own block, the yard, the lane, the
   villas to the south and the row across Vạn Bảo — as they stood in June 2013 (places/van-bao-507/EVIDENCE.md says out of
   which frames). It was made beforehand, shapes and light, in sets that are fetched only where they are seen
   (dist/world/ha-noi/, read by engine/glow.js):

     fifth   the fifth floor's gallery, the hall and the flight down to the first landing
     far     everything from the block's own outer walls to the skyline (its node `ring`: what only fills the view; `beyond`:
             the alleys to the block behind, plainly, for whoever looks down on them)
     pho     the street before the estate, Vạn Bảo: both its sides, its trees and wires. It was made with `far` and lies on
             the same page of light, but nothing of it shows from the gallery, where one sets out (data/city/make/halve.py)
     home    507's balconies as they look from outside (from inside, the flat has its own)
     lower   the galleries and the stair of floors 4 to 1
     xe      what goes by on Vạn Bảo: motorbikes with their riders, a bicycle with flowers

   Three pages show it: the world of the estate (place.js), flat 507 on its own page (fifth, far and pho, through its windows
   and its gate), and the flat as the inside behind its gate in that world — there it borrows what the world already
   holds, so that nothing is fetched or kept twice. */
import * as THREE from 'three';
import { glow, filesOf, holds } from '../../engine/glow.js';
import { FRONT, KERB, GROUND } from './walk.js';
import { roomsOf } from './sight.js';

let held = null;                                   // the sets of the world this page is, while one is open
const ROOMS = Object.fromEntries(['far', 'pho', 'home'].map(n => [n, roomsOf(n)]));                    // of these, in the world, only those parts are drawn that show from where he stands

/** how tall the Lotte tower had grown by June of a year (its topping-out: 262 m, December 2013) */
const LOTTE = { 2011: 0.16, 2012: 0.57, 2013: 1 };
/** the tower in a group as it was in that year; on false: not at all (the streets have it: buildings/lotte) */
const grow = (o, y, on = true) => { const k = LOTTE[y] ?? (y > 2013 ? 1 : 0); o.traverse(n => { if (n.name !== 'lotte') return; n.visible = on && k > 0; n.scale.set(1, Math.max(k, 0.01), 1); n.updateMatrix(); }); };

/* ── what goes by ──
   Each is a part of the set `xe` that stands at rest in the middle of the street; here it is sent along: in at one end,
   out at the other, then a while nothing (the turns differ, so that no two rounds are alike). Those of one direction
   keep one pace and never meet; the bicycle has the edge of the road. They go round whoever stands in the street. */
const Z0 = -62, Z1 = 97, across = (z, t) => { const a = KERB(z); return a + (FRONT(z) - 1 - a) * t; };
const spot = (at, stops) => { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'), r = g.createRadialGradient(32, at, 1, 32, 32, 31); for (const [k, v] of stops) r.addColorStop(k, v); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); };
function drive(rides, clock, dt, cam, dark, none) {
  for (const g of rides) {
    if (none) { g.visible = false; continue; }
    const q = g.userData.node, L = Z1 - Z0, T = L / q.v + 9 + 14 * q.lane, s = ((clock / T + q.turn) % 1) * T * q.v, on = s < L; g.visible = on; if (!on) continue;
    const z = q.way > 0 ? Z0 + s : Z1 - s, x = across(z, q.lane), k = Math.min(1, s / 5, (L - s) / 5); let want = 0;
    if (cam && Math.abs(cam.y - GROUND - 1.52) < 1.2) { const a = x - cam.x, near = Math.exp(-(((z - cam.z) / 8) ** 2)); if (Math.abs(a) < 1.25) want = (a < 0 ? -1 : 1) * (1.25 - Math.abs(a)) * near; }
    const d = g.userData.dodge = (g.userData.dodge || 0) + (want - (g.userData.dodge || 0)) * Math.min(1, dt * 5);
    g.position.set(x + d, q.at[1], z); g.rotation.y = Math.atan2(across(z + 1, q.lane) - across(z - 1, q.lane), 2); g.scale.setScalar(Math.max(k, 0.01));
    const p = g.getObjectByName('pool'); if (p) p.visible = dark;
  }
}
/** the parts of a group that are sent along the street, each with its shade under it and the light its lamp throws before it */
function ridesOf(group) {
  const o = group.children.filter(g => g.userData.node && g.userData.node.kind === 'ride'); if (!o.length || o[0].getObjectByName('shade')) return o;
  const flat = (w, l) => new THREE.PlaneGeometry(w, l).rotateX(-Math.PI / 2), under = flat(1.15, 2.5), before = flat(2.8, 7.5);
  const dim = new THREE.MeshBasicMaterial({ map: spot(32, [[0, 'rgba(0,0,0,0.62)'], [0.5, 'rgba(0,0,0,0.34)'], [1, 'rgba(0,0,0,0)']]), transparent: true, depthWrite: false, fog: false });
  const beam = new THREE.MeshBasicMaterial({ map: spot(52, [[0, 'rgba(255,226,170,0.8)'], [0.4, 'rgba(255,214,150,0.26)'], [1, 'rgba(255,205,140,0)']]), transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, color: '#a08c64' });
  for (const g of o) {
    const w = g.userData.node.way, s = new THREE.Mesh(under, dim); s.name = 'shade'; s.position.y = 0.022; s.renderOrder = 3; g.add(s); if (g.userData.node.v < 4) continue;
    const m = new THREE.Mesh(before, beam); m.name = 'pool'; m.position.set(0, 0.03, 4.3 * w); if (w > 0) m.rotation.y = Math.PI; m.renderOrder = 4; m.visible = false; g.add(m);
  }
  return o;
}

/** the foot of the block's own front, under the roofs of its yard (doorsteps, plinth, the joints of the floor): from the flat's windows and its balcony, five floors up in that same wall, nobody sees it, and it is left out for whoever is inside */
const under = m => { const I = m.geometry.index, P = m.geometry.attributes.position; if (!I || I.count > 1250) return false; for (let i = 0; i < I.count; i++) { const v = I.getX(i); if (P.getY(v) > -9.6 || P.getX(v) < 10.4 || P.getX(v) > 15) return false; } return true; };
/** { hour, names }: the sets asked for, each shown when its shapes and its light are there */
export function around({ hour, names = [], own = false }) {
  if (held && !own) return borrowed(held, names);
  const base = filesOf('ha-noi'), sets = new Map(), at = { hour, year: 2013, tower: true };
  const pics = new Map(), pages = new Map();                                                                              // (what several sets wear, and the page two of them share, are kept once)
  const root = new THREE.Group(); root.name = 'round'; root.matrixAutoUpdate = false; let rides = [], none = false, clock = Math.random() * 900;
  function want(name) {
    let s = sets.get(name); if (s) return s;
    const g = glow(base, name, { hour: at.hour, pics, pages, ...(ROOMS[name] ? (own ? { rooms: ROOMS[name].of } : { cells: 50 }) : {}), onHour: (id, head) => { if (head.eye) eyes = { by: head.eye, box: head.box }; g.dim(part(name, id)); } });
    s = { name, g, ready: g.built.then(() => { grow(g.group, at.year, at.tower); g.group.traverse(o => { if (o.name === 'ring') o.position.y = -0.012; if (!own && o.isMesh && under(o)) o.visible = false; }); if (name === 'xe') rides = ridesOf(g.group); }).then(() => g.settled()) }; sets.set(name, s); g.group.name = 'round ' + name; s.hold = new THREE.Group(); s.hold.matrixAutoUpdate = false; s.hold.add(g.group); root.add(s.hold); s.ready.catch(e => console.warn('round:', name, e && e.message || e)); return s;
  }
  let eyes = null, shade = null; const part = (name, id) => ((shade || {})[id] || {})[name] ?? 1;
  const me = {
    root, sets, want, get eyes() { return eyes; }, get clock() { return clock; }, get dark() { return at.hour === 'toi'; },
    ready: (...n) => Promise.all((n.length ? n : [...sets.keys()]).map(q => want(q).ready)), more: n => want(n).ready,
    /** the parts of a set that go by one name, shown or not (`ring`: what stands round the estate's own ground only to fill the view) */
    show(name, node, on) { const s = sets.get(name); if (s) s.g.group.traverse(o => { if (o.name === node) o.visible = on; }); },
    /** a whole set drawn or left out, from where it cannot be seen */
    seen(name, on) { const s = sets.get(name); if (s) s.hold.visible = on; },
    /** … and of those that are cut into rooms only what shows from there (sight.js) */
    look(p) { for (const n in ROOMS) { const s = sets.get(n), on = s && s.g.head ? ROOMS[n].seen(p) : null; if (on && s.looked !== on) { s.looked = on; s.g.rooms(on); } } },
    get waiting() { return [...sets.values()].some(s => !s.g.hour); },
    /** the light of another hour, fetched ahead of its time */
    ahead: id => Promise.all([...sets.values()].map(s => s.g.ahead(id))),
    setHour(id) { at.hour = id; return Promise.all([...sets.values()].map(s => s.g.setHour(id))); },
    get year() { return at.year; }, setYear(y) { at.year = y; for (const s of sets.values()) grow(s.g.group, y, at.tower); },
    /** the Lotte tower as the estate's view has it, shown or not */
    tower(on) { at.tower = on; for (const s of sets.values()) grow(s.g.group, at.year, on); },
    /** what goes by of its own, or nothing: the streets round the estate have their own traffic */
    passing(on) { none = !on; },
    /** what an inside has it dimmed to, { hour: { set: share } }: its own light was made under a plainer sky than the galleries' (null: as it is) */
    dim(t) { if (t === shade) return; shade = t; for (const s of sets.values()) s.g.dim(part(s.name, s.g.hour)); },
    /** cam: where he stands, when he is out there himself */
    tick(dt, cam) { clock += dt; for (const s of sets.values()) s.g.tick(dt); drive(rides, clock, dt, cam, at.hour === 'toi', none); },
    dispose() { if (held === me) held = null; for (const s of sets.values()) s.g.dispose(); for (const m of [pics, pages]) for (const p of m.values()) p.then(t => t.dispose(), () => {}); sets.clear(); root.removeFromParent(); },
  };
  for (const n of names) want(n);
  if (own) held = me;
  return me;
}
/** the same shapes in another scene: copies that wear the very same numbers and pictures */
function borrowed(from, names) {
  const root = new THREE.Group(); root.name = 'round (borrowed)'; root.matrixAutoUpdate = false; let gone = false, rides = []; const got = new Set();
  const take = n => from.want(n).ready.then(() => { if (gone || got.has(n)) return; got.add(n); const s = from.sets.get(n); if (s) { const c = s.g.group.clone(); c.visible = true; c.traverse(o => { if (o.name === 'ring' || o.userData.rooms) o.visible = true; if (o.isMesh && under(o)) o.visible = false; }); grow(c, from.year); root.add(c); if (n === 'xe') rides = ridesOf(c); } });
  const all = names.map(take);
  return { root, sets: from.sets, get eyes() { return from.eyes; }, ready: () => Promise.all(all), more: take, get waiting() { return got.size < names.length; }, ahead: id => from.ahead(id), setHour: id => from.setHour(id), setYear(y) { from.setYear(y); grow(root, y); }, dim: t => from.dim(t), tick(dt) { from.tick(dt); drive(rides, from.clock, dt, null, from.dark); }, dispose() { gone = true; root.removeFromParent(); root.clear(); } };
}
/** how open the eye is at a spot outside, looking that way: [n, e, s, w] of the box it stands in, mixed by the heading */
export function openness(eyes, p, d) {
  if (!eyes || !eyes.by) return null; let e = null, c = null;
  if (eyes.up) p = { x: p.x, y: p.y - eyes.up, z: p.z };                           // (a building's rooms are known in its own metres)
  for (const [n, b] of Object.entries(eyes.box || {})) if (holds(b, p)) { e = eyes.by[n]; if (e && eyes.open && eyes.open.includes(n.split('.')[0])) c = eyes.sunAhead(p, d); break; }
  e = e || eyes.by.sky; if (!e) return null; const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2];
  return Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0)) * (c === null ? 1 : 1.15 - 0.5 * c);      // (c: a court under trees, how much of it lies in the sun)
}
