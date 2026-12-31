/* A building of its own along the streets: one that was made by hand (or by the path tracer), standing on its plot in place of
   the house the city would draw there. It is fetched when he comes near and given back when he is far off; until its shapes
   stand, and after they went, the city's own house fills the plot — nothing pops out of an empty lot.

   A building is an object:
     id, name   its name in the atlas (its place there gives its doors: `inside`)
     ring       its ground, [x, z, x, z, …] in the region's metres: the city leaves its houses, trees and poles out there
     at, reach  where it stands, and from how far it is fetched (metres; default 260)
     near       ({ x, y, z }) → whether it shows from there at all (default: from everywhere within `reach`): it is fetched only then, and while it does not it is not drawn and does not count as standing
     make(o)    → a THREE.Object3D or a promise of one, in the region's metres: ordinary shapes and materials; it is dressed in the
                city's light here. o: { THREE, city, hour, base, stage }
     dir        the folder of its sets and their pictures under world/<region>/ (default 'b/'; '': the region's own, whose pictures it shares)
     glow       or: the names of its sets there (engine/glow.js), shapes and light made beforehand. What was there
                only some of the years: { set, from?, to? } in place of a name (dates as the atlas writes them, '2010', '2010-10',
                '2010-10-01', both counted in): it is fetched when the moment lies in them, and gives way when it does not. when(date, hour): the same by a rule of its own (a class that is held on summer mornings).
                In such an entry too, near: [x, z, metres]: what one sees from close by only (what stands in a hall): fetched and drawn when he is that near, given back when he has gone;
                cells: metres, the squares this one set is cut into, however few its corners; upto: metres, no square of it that lies farther off than this is drawn (small plants: nobody can make them out)
     gleam      true: the rooms its sets speak of (the zones in their heads, engine/glow.js) have what stands in them drawn once, when he comes near, for their lacquer, gold and bronze to return
     rooms      { of: (x, z) → a number, seen: ({ x, y, z }) → [true, false, …] }: the parts it falls into and which of them can be seen from where he is; the others are not drawn
     stand      { at: [x, y, z], turn }: where those sets' own axes lie, when they were made in the building's own and not in the region's (turn: about the upright, in radians, as three.js turns)
     pictures   where the pictures those sets wear lie, from world/<region>/ on, when a place of its own has them already ('../<place>/')
     waited     put down nearer to it than this (metres; default 150) he is kept in the dark until it stands, and does not see the city's own guess first
     ground     true: its sets bring the ground of the whole plot; the city's own is cut away there and its walk net closed
     bare       or: true: it has a pavement of its own: only the city's raised one ends at the ring, its flat ground lies on below; there too one walks by the building's own `walk` or `net` alone
     ways       (w, T) → a way of the city's as it is laid beside it, or null (engine/city/city.js, give)
     cells      metres: the widest of its shapes are cut into squares this wide, drawn only where he looks (72 unless said)
     net        the file of its walk net under world/<region>/b/ (engine/city/walknet.js), whose layers bear the names of the sets; box: [x0, z0, x1, z1] round it
     plants     a file of trees that stand on its ground, [x, z, kind, height, dice, sky, sun, lamps] each, drawn as the city's own are (engine/city/things.js); or (date) → rows of five,
                [x, z, kind, height, dice], whose light the city works out itself: another list, another time (the same time: the same list, not a copy)
     solid      (date) → [{ ring, h }]: how high what stands on it is, for the light and the shade of the streets beside it (left out: they lie as if its plot were bare). As with `plants`: the same time, the same list
     tints      [{ set, mat, in?, at: [[date, '#colour'], …] }]: a colour that changed (a roof laid anew), from each date on; in(x, z): only what of that material lies there
     open       which of the rooms its light knows lie under trees, half in the sun: there the eye opens less toward the sun, more in the shade (a room in pieces, 'yard.0.1': its name without them)
     soil       what time and weather did to its ground, its roofs and its old stone: grass worn and dry in places, fallen leaves, moss, lichen (engine/ground.js)
     shut       [ring, …]: pieces of its ground where nobody goes though no house stands there (steps behind a railing, a garden inside its fence)
     within     (x, z) → does what its light says of an eye hold there (left out: anywhere its boxes reach)
     eye        or: (p, d, eyes) → how far the eye opens at p looking along d on its ground (null: not here); eyes: what its sets have written down of it for the hour, by names of its own
     mirror     a pattern (/^vm$/): the sets whose water returns what stands round it (engine/city/water.js); other water is even and dark. houses: true: the city's houses too (a lake in the open)
     pool       a basin of clear water in one of its sets (engine/city/pool.js): { set, mat, box, level, deep, lanes, round, stir, over, cast } in that set's own axes
     nameAt     (x, z, y) → what the part of it is called where he stands
     guests     (date, hour) → the rows of those who stand about on its ground then (engine/city/city.js: invite)
     parked     (date, hour) → the rows of the motorbikes and cars that stand along it then (engine/city/city.js: give, bikes)
     dots       [{ id, pos: [x, y, z], r }]: the bright dots on it, and card(id, { date, hour }) → { title, body } what each says (engine/world/foot.js)
     solids     what stops him, boxes { x0, y0, z0, x1, y1, z1 } (or (date, hour) → such a list: what stops him just then); walk: { area, floor } where he may go on its own ground (over: true: it hangs over the street, floor() is null for whoever is under it, and he is in the street)
     feet       () → [ring, …]: what of it stands on the ground of a street though it has no plot (a long wall, columns, the foot of a stair): for whoever sets trees and lamps down there, and for the checks (tools/city-ground.mjs); hangs: () → [{ r: [[x, z], …], y }, …]: what of it hangs over a street, and how high its underside lies (for its shade, and for the check that there is room under it)
     from, to   between which days it stood at all (dates as above; left out: always); on(date, hour): or whether it stood there on that day at that hour (a street given to those on foot at the week's end)
     drape      true: it is no house on a level plot but lies along the ground for a long way (a lake's banks, a street's benches and those who sit there): every corner of its shapes, its floors and what stops him there go up and down with the ground (drape.js)
     level      how high over the flat it stands, whatever the ground does there (0: its own heights are told over his home's ground: a bridge); left out: on the ground
     ring       left out: it fills no plot (seats and lamps along a bank, a tower in a lake): the city goes on as it is, and it is not drawn while it waits to be given back
     tick(dt, clock, cam, object), setHour(id, object), setYear(year, object), setWhen(date, object, city)   what moves in it, and what it was at another time
   and one that is made here and was another thing at another time (a plot, a building site, a street: places/ha-noi/buildings/detech):
     stage(date) → the name of the stage that day falls in ('2010-07', …). Each is made for itself, when it is first asked for;
                what stood there stays until the next one stands
     plot(stage) → what the city is told of it (engine/city/city.js, give), or null
     here(stage, object, city)   it stands now; away(city)   it is gone

   asSite(building, city, base) → what a world's `sites` takes; city: () → a promise of the city (engine/city/city.js).
   standing: the ids of those that stand just now (for whoever drew the same thing from afar until then). */
import * as THREE from 'three';
import { glow, picture } from '../glow.js';
import { inPiece } from '../nav.js';
import { walknet } from './walknet.js';
import { still } from './water.js';
import { pool } from './pool.js';
import { land } from './relief.js';
import { drape } from './drape.js';

const COARSE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;
export const standing = new Set();
/** the buildings whose own ground he is waited for on: is the net of one that lies at (x, z) still to come */
const nets = []; export const pending = (x, z) => nets.some(n => n.wait() && x > n.box[0] && x < n.box[2] && z > n.box[1] && z < n.box[3]);
/** how far an eye opens in one of them (its sets say: the head of an hour's light, { eye, box }): null where none has a say */
const seers = []; export const eyesAt = p => { for (const f of seers) { const e = f(p); if (e) return e; } return null; }, seer = f => { seers.push(f); };
/** the same where a building answers for itself (`eye`): how far the eye opens at p, looking along d; null where none does */
const lookers = new Map(); export const eyeAt = (p, d) => { for (const f of lookers.values()) { const k = f(p, d); if (k) return k; } return null; };
const inTime = (q, d, h) => (!q.from || q.from <= d) && (!q.to || d <= q.to + '~') && (!q.when || q.when(d, h));
export function asSite(B, city, base) {
  const reach = B.reach || 260, from = base + (B.dir ?? 'b/'), sets_ = (B.glow || []).map(q => (typeof q === 'string' ? { set: q } : q)), last = { x: 0, y: 0, z: 0, off: 1e9 };
  let state = 'away', net = null, asked = null, live = false, on = false;
  /** a spot of the region on the axes its sets lie on (stand) */
  const onOwn = (x, z) => { if (!B.stand) return [x, z]; const a = x - B.stand.at[0], b = z - B.stand.at[2], c = Math.cos(B.stand.turn), s = Math.sin(B.stand.turn); return [a * c - b * s, a * s + b * c]; };
  /* does it show from where he is */
  const shows = () => !B.near || B.near(last);
  /* its own metres are those of the flat: it stands so much higher as the ground does there (relief.js; the ground of its plot is level: data/city/make/heights.py), and whatever asks it something asks in those metres */
  const up = () => (B.drape ? 0 : B.level ?? land.rise(B.at[0], B.at[1])), by = (x, z) => (B.drape ? land.rise(x, z) : up()), own_ = p => ({ x: p.x, y: p.y - by(p.x, p.z), z: p.z }), risen = w => (!w || !w.floor ? w : { ...w, floor: (x, z, y) => { const u = by(x, z), f = w.floor(x, z, y === undefined || y === null ? y : y - u); return f === null || f === undefined ? f : f + u; }, ...(w.nameAt ? {} : null), ...(w.shut ? { shut: (x, z, y, free) => w.shut(x, z, y - by(x, z), free) } : null) });
  const nameAt = () => (B.nameAt ? B.nameAt(last.x, last.z, last.y) : B.name);
  const walk = risen(!B.net ? B.walk && { nameAt, ...B.walk } : {
    area: [{ box: B.box, has: (x, z) => live && !!net && net.has(x, z) }], floor: (x, z, y) => net.floor(x, z, y), speed: B.speed || 1.6, tapRange: 26, nameAt,
  });
  const fetchNet = () => { asked = asked || walknet(base + 'b/' + B.net).then(n => { net = n; }, e => { net = null; asked = false; console.warn('building', B.id + ':', e && e.message || e); }); return asked; };
  if (B.net) nets.push({ box: B.box, wait: () => state !== 'failed' && asked !== false && !(live && net) });
  return {
    id: B.id, name: B.name, at: B.at, reach: 1e9, walk,
    build({ scene, shared, ctx, renderer }) {
      let early = null, C = null, obj = null, sets = new Map(), ponds = new Map(), pics = new Map(), hour = ctx.hour, year = null, date = null, stage = null, shown = null, turn = 0, stood = 0; const dots = (B.dots || []).map(h => ({ ...h, pos: [...h.pos] })); ctx.hot.push(...dots);
      /** the ground's height is known now, or is another: all of it moves there */
      let known = false; const rises = () => { if (!known && land.known) { known = true; if (B.drape) for (const h of dots) h.pos = [h.pos[0], h.pos[1] + by(h.pos[0], h.pos[2]), h.pos[2]]; if (B.drape || typeof B.solids === 'function') block(); } if (B.drape) return; const u = up(); if (u === stood) return; const d = u - stood; stood = u; for (const h of dots) h.pos = [h.pos[0], h.pos[1] + d, h.pos[2]]; block(); if (obj) lifted(obj, d); }, lifted = (o, d) => { o.position.y += d; if (!o.matrixAutoUpdate) o.updateMatrix(); for (const s of sets.values()) s.raised(d); };
      /** does it stand there on the moment's day at its hour (from, to, on) */
      const there = () => !date || (inTime(B, date, hour) && (!B.on || B.on(date, hour)));
      const block = () => { shared.solids.length = 0; for (const s of typeof B.solids === 'function' ? B.solids(date, hour) : there() ? B.solids || [] : []) { const u = B.drape ? by((s.x0 + s.x1) / 2, (s.z0 + s.z1) / 2) : stood; shared.solids.push(u ? { ...s, y0: s.y0 + u, y1: s.y1 + u } : s); } }; block();
      const close = new Set(), wanted = () => [...new Set(sets_.filter(q => (date ? inTime(q, date, hour) : !q.when) && (!q.near || close.has(q))).map(q => q.set))];
      /** which of those that are seen from close by only he is near enough to: true when that has changed */
      const nearer = () => { let turn_ = false; for (const q of sets_) if (q.near) { const was = close.has(q), is = Math.hypot(last.x - q.near[0], last.z - q.near[1]) < q.near[2] + (was ? 10 : 0); if (is !== was) { if (is) close.add(q); else close.delete(q); turn_ = turn_ || !date || inTime(q, date, hour); } } return turn_; };
      /** the city's own sun and the pictures of its trees' shadow, by which the sun under this building's trees falls through the leaves (engine/ground.js) */
      const sun = () => (C && C.shade ? { ...Object.fromEntries(['tLeafNear', 'tLeafFar', 'uNearAt', 'uFarAt', 'uLeafWayA', 'uLeafWayB'].map(k => [k, C.shade.U[k]])), uSunA: C.U.uSunA, uSunB: C.U.uSunB, uUp: C.U.uUp, uWayA: { value: new THREE.Vector3(...C.suns[0]).normalize() }, uWayB: { value: new THREE.Vector3(...C.suns[1]).normalize() } } : null);
      const own = n => (sets_.find(q => q.set === n && q.cells) || {}).cells, opened = n => glow(from, n, { hour, pictures: B.pictures && base + B.pictures, cells: own(n) || B.cells || 72, least: own(n) ? 6000 : 45000, rooms: B.rooms && B.rooms.of, quiet: true, pics, soil: B.soil && { ...B.soil, sun: sun() }, flat: COARSE, aniso: COARSE ? 2 : 8 });
      /** how much of the hour's sun the leaves let through where he stands and before him, 0 to 1 (null: no sun, or not known yet) */
      const sunAhead = (p, d) => { if (!C || !C.shade || hour === 'toi') return null; const q = Math.hypot(d.x, d.z) || 1, i = hour === 'chieu' ? 1 : 0, b = C.suns[i], high = b[1] / Math.hypot(...b); let n = 0, s = 0; for (const [r, w] of [[0, 1], [6, 1], [14, 0.8], [26, 0.5]]) { const X = p.x + d.x / q * r, Z = p.z + d.z / q * r, u = C.shade.at(X, Z), m = u && C.lightAt(X, Z); if (m) { n += w; s += w * (1 - u[i]) * Math.min(1, m[1 + i] / high); } } return n ? s / n : null; };      // (what lies in a house's shade is no sun either)
      if (!B.eye) seers.push(p => { if (state !== 'here' || (B.within && !B.within(p.x, p.z))) return null; p = own_(p); for (const s of sets.values()) { const e = s.eyes; if (e) return { by: e, box: s.boxes, open: B.open, sunAhead, up: stood }; } return null; });
      /** what need not be drawn a second time in the water: the streets and what goes in them (the houses too, but for a lake they stand round: `houses`); the bright dots that open a card */
      const unseen = () => { let top = scene; while (top.parent) top = top.parent; return [...(C ? C.group.children.filter(o => o.name !== 'trees' && !(B.houses && !o.name)) : []), ...['foot dots', 'foot mark'].map(n => top.getObjectByName(n)).filter(Boolean)]; };
      const root2 = v => Math.sqrt(v), done = new WeakMap();                     // (a colour laid over corners is written down as its root)
      /** what changed its colour (B.tints): a whole material, or of it only the corners that lie where `in` says */
      const colour = () => {
        for (const t of B.tints || []) {
          const s = sets.get(t.set); if (!s) continue; let c = t.at[0][1]; for (const [d, q] of t.at) if (!date || d <= date) c = q;
          if (!t.in) { for (const m of s.mats) if (m.name === t.mat) m.color.set(c); continue; }
          const k = new THREE.Color(c); for (const m of s.meshes) {
            const a = m.geometry.attributes.color, P = m.geometry.attributes.position; if (m.material.name !== t.mat || !a) continue; let q = done.get(a); if (!q) { q = { at: [], was: null }; for (let i = 0; i < P.count; i++) if (t.in(P.getX(i), P.getZ(i))) q.at.push(i); q.was = Uint8Array.from(q.at.flatMap(i => [a.array[3 * i], a.array[3 * i + 1], a.array[3 * i + 2]])); done.set(a, q); }
            const f = [root2(k.r), root2(k.g), root2(k.b)]; q.at.forEach((i, n) => { for (let e = 0; e < 3; e++) a.array[3 * i + e] = Math.min(255, Math.round(q.was[3 * n + e] * f[e])); }); a.needsUpdate = true;
          }
        }
      };
      /** a room he stands in, or just before: what is in it now, seen from its middle, for all that shines there (B.gleam). Drawn anew when the hour, or what stands in it, has changed */
      const rooms = new Map(); let asOf = '';
      const returned = () => {
        const now = hour + ' ' + [...sets.keys()].join(); if (asOf !== now) { asOf = now; for (const r of rooms.values()) r.old = true; } let at = null;
        for (const s of sets.values()) { if (s.hour !== hour) return; for (const z of (s.head && s.head.zones) || []) { const t = (z.turn || 0) * Math.PI / 180, a = last.x - z.eye[0], b = last.z - z.eye[2], X = z.eye[0] + a * Math.cos(t) - b * Math.sin(t), Z = z.eye[2] + a * Math.sin(t) + b * Math.cos(t), d = Math.hypot(Math.max(z.lo[0] - X, 0, X - z.hi[0]), Math.max(z.lo[1] - last.y, 0, last.y - z.hi[1]) * 4, Math.max(z.lo[2] - Z, 0, Z - z.hi[2])); if (d < 9 && (!at || d < at.d)) at = { d, id: z.id }; } }
        const r = at && rooms.get(at.id); if (!at || (r && !r.old)) return; const in_ = [...sets.values()].filter(s => s.zones.has(at.id)), by = in_[in_.length - 1]; let top = scene; while (top.parent) top = top.parent;
        const rt = by.mirror(renderer, top, [...(C ? [C.group] : []), ...unseen(), ...[...ponds.values()].flatMap(w => w.faces)], at.id); if (!rt) return; for (const s of in_) s.wear(at.id, rt.texture); if (r) r.rt.dispose(); rooms.set(at.id, { rt, old: false });
      };
      /** the sets of the moment: those not there yet are fetched, and change places with those whose time is over all at once */
      let due = false, leapt = false, fitting = 0;                                // (due: something came near or went since the last fit; leapt: he was put down beside it, not walked there: the page's black waits)
      async function fit() { fitting++; try { return await fit_(); } finally { if (!--fitting) leapt = false; } }
      async function fit_() {
        const n = ++turn, names = wanted(), fresh = names.filter(k => !sets.has(k)).map(k => [k, opened(k)]); await Promise.all(fresh.map(async ([k, s]) => { try { await s.built; await s.settled(); } catch (e) { console.warn('building', B.id + ':', k, e && e.message || e); } }));
        for (let h = null; h !== hour && n === turn;) { h = hour; await Promise.all(fresh.map(([, s]) => s.setHour(h).catch(() => {}))); }      // (the hour may have turned while their light was on its way: they were not among `sets` yet, and so not told)
        if (n !== turn || state === 'away') { for (const [, s] of fresh) s.dispose(); return false; }
        for (const [k, s] of [...sets]) if (!names.includes(k)) { sets.delete(k); s.dispose(); if (ponds.has(k)) { ponds.get(k).dispose(); ponds.delete(k); } } for (const [k, s] of fresh) { sets.set(k, s); if (stood) s.raised(stood); obj.add(s.group); const w = still(s, { mirror: !!(B.mirror && B.mirror.test(k)), plain: on => { if (C) for (const t of C.things) if (t.plain) t.plain(on); }, hide: () => [...unseen(), ...sets_.filter(q => q.near && sets.has(q.set)).map(q => sets.get(q.set).group)] }); if (w) ponds.set(k, w); else if (B.pool && B.pool.set === k) { const q = pool(s, B.pool, { renderer, hide: () => [...unseen(), ...sets_.filter(e => e.near && sets.has(e.set)).map(e => sets.get(e.set).group)] }); if (q) ponds.set(k, q); } } if (net && net.setLayers(names) && state === 'here' && C) C.walk.turn++; colour(); for (const s of sets.values()) s.group.visible = true; return true;
      }
      /* where the city has not built its squares yet (the page opens here, or he is set down here) its plot is given away at once: the city's guess at a house is not made, to be taken down again a moment later, and the squares are made once.
         early: for which of its stages that has been done, while nothing of its own stands there yet: if it does not come after all, the city has its ground back */
      const forestall = (more, k) => { if (!obj && B.ring && (early !== null || C.unmade(B.ring)) && early !== k) { early = k; C.give(B.id, B.ring, more); } }, back = () => { if (early !== null) { early = null; C.give(B.id, null); } }, given = async (more, k) => { const was = early; early = null; if (was !== k) await C.give(B.id, B.ring, more); };
      /** who stands about and what is parked there, now that the day or the hour is another */
      const turned_ = () => { if (state !== 'here' || !C) return; if (B.guests) C.invite(B.id, B.guests(date, hour)); if (B.parked) C.park(B.id, B.parked(date, hour)); };
      /** what the city is told of its plot, and what grows there, on the moment's day */
      let mass = null, grown = null; const told = () => ({ ground: !!B.ground, bare: !!B.bare, ...(B.ways && { ways: B.ways }), ...(B.shut && { shut: B.shut }), ...(B.parked && { bikes: B.parked(date, hour) }), ...(B.solid && { solid: mass = B.solid(date), stage: mass.map(q => q.h).join() }) });
      const planted = more => { grown = typeof B.plants === 'function' ? B.plants(date) : base + 'b/' + B.plants; return C.plant(B.id, grown, more); };
      const aged = () => { if (state !== 'here') return; if (B.solid && B.solid(date) !== mass) C.give(B.id, B.ring, told()); if (typeof B.plants === 'function' && B.plants(date) !== grown) planted(told()); };
      async function come() {
        state = 'coming'; if (B.net) fetchNet(); C = C || await city(); if (state !== 'coming') return; let o; const more = told(); forestall(more, '');
        rises(); if (B.glow) { o = obj = new THREE.Group(); if (B.stand) { o.position.set(...B.stand.at); o.rotation.y = B.stand.turn; } o.position.y += stood; while (!await fit()) if (state !== 'coming') break; if (B.net) { await asked; if (net) net.setLayers(wanted()); } }
        else { o = await B.make({ THREE, city: C, hour }); if (B.drape) drape(o, land.rise); o.position.y += stood; if (!o.matrixAutoUpdate) o.updateMatrix(); if (!(o.userData && o.userData.lit)) await C.dress(o, B.ring); }
        if (state !== 'coming') { gone(o); back(); return; } o.name = 'building ' + B.id; obj = o; if (B.setHour) B.setHour(hour, o); if (B.setYear && year != null) B.setYear(year, o); if (B.setWhen && date) B.setWhen(date, o, C); if (B.plants && C.plant) await planted(more); if (B.guests) await C.invite(B.id, B.guests(date, hour), false); await given(more, ''); if (B.parked) C.park(B.id, B.parked(date, hour)); if (state !== 'coming') { if (B.guests) C.invite(B.id, null, false); C.give(B.id, null); if (C.plant) C.plant(B.id, null); gone(o); return; } scene.add(o); state = 'here'; live = true; o.visible = shows(); if (o.visible) standing.add(B.id);
        if (B.eye) lookers.set(B.id, (p, d) => { const s = [...sets.values()].find(q => q.eyes); return s ? B.eye(own_(p), d, s.eyes) : null; });
      }
      /** the same for one that was another thing at another time (B.stage): what stands there on the day is made and set down, and what stood there before it goes only then. Of several asked for one after the other the last stays */
      async function turned() {
        const my = ++turn, st = stage = stage ?? B.stage(date || (year || 2013) + '-06-15'); if (!obj) state = 'coming'; C = C || await city(); const plot = B.plot ? B.plot(st) : null; if (my === turn) forestall(plot, st); const o = await B.make({ THREE, city: C, hour, base, stage: st }); rises(); o.position.y += stood; if (!o.matrixAutoUpdate) o.updateMatrix(); await C.dress(o, B.ring, plot, B.id);
        if (my !== turn) { if (state === 'away') back(); return gone(o); } o.name = 'building ' + B.id; if (B.setHour) B.setHour(hour, o); if (B.setYear && year != null) B.setYear(year, o); if (B.setWhen && date) B.setWhen(date, o, C);
        await given(plot, st); if (my !== turn) { if (state === 'away') C.give(B.id, null); return gone(o); }
        const was = obj; obj = o; shown = st; scene.add(o); state = 'here'; live = true; standing.add(B.id); if (B.here) B.here(st, o, C); if (was) { was.removeFromParent(); gone(was); }
      }
      const fetch_ = () => (B.stage ? turned() : come()).catch(e => { if (!B.stage || !obj) { state = 'failed'; back(); } console.warn('building', B.id + ':', e && e.message || e); });
      function gone(o) { for (const s of sets.values()) s.dispose(); sets.clear(); for (const w of ponds.values()) w.dispose(); ponds.clear(); for (const r of rooms.values()) r.rt.dispose(); rooms.clear(); for (const p of pics.values()) p.then(t => t.dispose(), () => {}); pics.clear(); o.traverse(q => { if (q.isMesh && !B.glow) { q.geometry.dispose(); } }); }
      async function go() { const o = obj; state = 'away'; live = false; turn++; obj = null; standing.delete(B.id); lookers.delete(B.id); if (!o) { if (C) back(); return; } if (B.away) B.away(C); if (B.plants && C.plant) C.plant(B.id, null); if (B.guests) C.invite(B.id, null, false); await C.give(B.id, null); o.removeFromParent(); gone(o); }
      return {
        ...(B.card ? { card: (id, { hour: h } = {}) => B.card(id, { date, hour: h || hour }) } : {}),
        get state() { return state; }, get object() { return obj; }, get sets() { return sets; }, get stage() { return stage; }, get shown() { return shown; },
        /** he stands on its ground, or just before it, and it is not there yet */
        get waiting() { return (on && state !== 'here' && state !== 'failed') || leapt && (due || fitting > 0) && state === 'here' || state === 'coming' && last.off < (B.waited ?? 150) || !!B.net && (state === 'coming' || state === 'away') && last.x > B.box[0] - 30 && last.x < B.box[2] + 30 && last.z > B.box[1] - 30 && last.z < B.box[3] + 30; },
        /** it is on its way and shows from where he is: the page keeps its cover on for that too, if not for ever (engine/world/app.js: DUE) */
        get due() { return state === 'coming' && shows(); },
        setHour(id) { hour = id; turned_(); if (B.on || typeof B.solids === 'function') block(); for (const s of sets.values()) s.setHour(id); if (sets_.some(q => q.when)) due = true; if (obj && B.setHour) B.setHour(id, obj); },
        setYear(y) { year = y; if (obj && B.setYear) B.setYear(y, obj); },
        setWhen(d) {
          date = d; block(); if (obj && B.setWhen) B.setWhen(d, obj, C); if (B.stage) { const s = B.stage(d); if (s !== stage) { stage = s; if (state === 'here' || state === 'coming') fetch_(); } return; }
          if (state === 'here' && B.glow) { fit(); aged(); } else if (state === 'coming') turn++; turned_();
        },
        animate(dt, clock, cam) {
          if (!cam) return; const far = Math.hypot(cam.position.x - last.x, cam.position.z - last.z); rises(); last.x = cam.position.x; last.y = cam.position.y - (B.drape ? by(cam.position.x, cam.position.z) : stood); last.z = cam.position.z; const d = last.off = Math.hypot(cam.position.x - B.at[0], cam.position.z - B.at[1]); on = !!(B.walk && B.walk.area) && d < reach && B.walk.area.some(a => inPiece(a, last.x, last.z));
          const seen = shows() && (!!B.ring || d < reach + 20); if (obj && state === 'here' && obj.visible !== seen) { obj.visible = seen; if (seen) standing.add(B.id); else standing.delete(B.id); }
          if (nearer()) { due = true; leapt = far > 25; }
          if (d < reach && seen && state === 'away' && there()) fetch_(); else if ((d > reach + 120 || !there()) && (state === 'here' || state === 'coming')) go();
          if (state === 'here' && due && B.glow) { due = false; fit(); }
          if (state === 'here' && seen) for (const q of sets_) if (q.upto && sets.has(q.set)) sets.get(q.set).upto(...onOwn(last.x, last.z), q.upto);
          if (state === 'here' && seen && B.rooms) { const show = B.rooms.seen(last), k = show.map(Number).join(''); for (const s of sets.values()) if (s.showing !== k) { s.rooms(show); s.showing = k; } }
          if (state === 'here' && seen) { if (B.gleam && renderer) returned(); for (const s of sets.values()) s.tick(dt); for (const w of ponds.values()) w.tick(dt, cam); if (B.tick) B.tick(dt, clock, cam, obj); }
        },
      };
    },
  };
}
