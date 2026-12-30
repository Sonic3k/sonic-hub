/* A piece of the city that stood otherwise in other years: a street with its walks, its roadway and what stands along it, a school with its yard. Its shapes and its light are traced
   beforehand, a set for each time, and it brings its own ground, on which its own net says where one walks and on which floor. It is fetched when he comes near and given back when he is
   far off; in a year it has nothing for, and until it stands, the city is there as it is. (A building of one plot, or one made here by hand: engine/city/building.js.)

   A plot is an object:
     id, name   its name in the atlas
     at, reach  where it lies, and from how far off its edge it is fetched (metres; default 260)
     states     what it was, and when: [{ from, to, ring, glow, net, own, dark, shut }, …], years, both counted; what a state does not say the plot says for it
                  ring   its ground, [x, z, x, z, …] in the region's metres, or several such: the city leaves its houses, trees and poles out there
                  glow   the names of its sets under world/<region>/b/ (engine/glow.js); what they wear lies with the region's other pictures, in world/<region>/ itself. Where the head of an
                         hour's light names rooms ({ eye, box }: building.js, eyesAt), the eye opens in them as it says; elsewhere as in the city
                  net    the name of its net (world/<region>/b/<net>.net): floors, steps, what stands in the way; and how high what stands there is, for the light round it
                  own    true: the ground is its own, the city's is not drawn there; dark: nor do the city's traffic lights stand there; shut: [ring] round streets that were not there yet
                  cut    where only one state needs it: as the plot's own, below
                  lift   it lies so many metres higher than it was made (a centimetre: where its floor reaches out over its ring, the city's ground under it does not show through)
     asIn(year, date)   the year whose state a day shows, where it changed in the middle of one ('2013-11-30' → 2014)
     cut        what is left of the city's houses that the plot's edge runs through (engine/city/work.js: trimmed)
     sees       ({ x, y, z }) → whether it shows from where he is at all (not known: it does); not drawn where it does not
     dots       what one may touch there for a few words: [{ id, pos: [x, y, z], r, card(year) → { title, body } or null: no dot in that year }, …] (engine/world/foot.js: a site's dots)

   asPlot(plot, city, base) → what a world's `sites` takes; city: () → a promise of the city (engine/city/city.js). */
import * as THREE from 'three';
import { glow, unpackNet, holds } from '../glow.js';
import { standing, seer } from './building.js';
import { land } from './relief.js';

/** small things (a stool, a spoke, a packet) are drawn no farther off than this; wide shapes are cut into squares this wide (from so many corners on), so that what lies behind him is not drawn */
const COARSE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches, SPARE = COARSE ? 0.6 : 1, FINE = 50 * SPARE, CELL = 60, SMALL = 24, CUT = 30000;      // (SPARE: on a telephone all of it nearer)
/** how far off a piece is still drawn, metres: by the size of what it is made of — a railing less far than a wall; what glows by night, trunks and leaves twice as far */
function farOf(m) {
  const q = m.userData.q; if (!q) return Infinity; if (q.zone === 'd') return FINE; const I = m.geometry.index.array, P = m.geometry.attributes.position.array, n = I.length / 3, step = Math.max(1, Math.floor(n / 600)), d = m.material.userData.glow || {}; let a = 0, b = 0;
  for (let t = 0; t < n; t += step) { const [i, j, k] = [3 * I[3 * t], 3 * I[3 * t + 1], 3 * I[3 * t + 2]], x0 = P[j] - P[i], y0 = P[j + 1] - P[i + 1], z0 = P[j + 2] - P[i + 2], x1 = P[k] - P[i], y1 = P[k + 1] - P[i + 1], z1 = P[k + 2] - P[i + 2], A = Math.hypot(y0 * z1 - z0 * y1, z0 * x1 - x0 * z1, x0 * y1 - y0 * x1) / 2; a += A; b += A * A; }
  const s = a > 0 ? Math.sqrt(b / a) : 1; return s > 0.9 ? Infinity : SPARE * Math.max(70, 400 * s) * (d.lamp || /^(bark|shaft|leaves|r?frond|fan|palmt)/.test(d.id || '') ? 2 : 1);
}
const ringsOf = r => (!r || !r.length ? [] : Array.isArray(r[0]) ? r : [r]);

/** the pictures the plots of a region wear, each fetched and kept once however many wear it; the last plot to go gives them back: base → { pics, n: how many sets are out } */
const WORN = new Map();
function worn(base, by) { const w = WORN.get(base) || { pics: new Map(), n: 0 }; WORN.set(base, w); w.n += by; if (w.n <= 0) { for (const p of w.pics.values()) p.then(t => t.dispose(), () => {}); w.pics.clear(); } return w.pics; }

export function asPlot(B, city, base) {
  const reach = B.reach || 260, box = [1e9, 1e9, -1e9, -1e9]; for (const r of B.states.flatMap(s => ringsOf(s.ring || B.ring))) for (let i = 0; i < r.length; i += 2) { box[0] = Math.min(box[0], r[i]); box[1] = Math.min(box[1], r[i + 1]); box[2] = Math.max(box[2], r[i]); box[3] = Math.max(box[3], r[i + 1]); }
  const far = p => Math.hypot(Math.max(box[0] - p.x, 0, p.x - box[2]), Math.max(box[1] - p.z, 0, p.z - box[3])), stateOf = y => { const s = B.states.find(q => y >= q.from && y <= q.to); return s ? { ring: B.ring, own: B.own, ...s } : null; }, key = S => S && [S.glow, S.net, S.lift || 0].join('|');
  return {
    id: B.id, name: B.name, at: B.at, reach: 1e9,
    build({ scene, ctx }) {
      let C = null, hour = ctx.hour, year = null, turn = 0, on = null, coming = null, failed = false, last = 0; const seen = new THREE.Vector3();
      let early = null;                                                          // (the state whose ground was given away before anything of it stood: see come)
      const dots = (B.dots || []).map(d => ({ id: d.id, pos: [...d.pos], y: d.pos[1], r: d.r || 0.6, off: true, card: d.card })); ctx.hot.push(...dots);
      /* on: { S, o, sets, fine } what stands (fine: the pieces that are not drawn from everywhere); coming: the state on its way. What stood there goes only when the next one stands */
      async function come(S) {
        const me = ++turn; coming = S; C = C || await city(); if (me !== turn) return;
        /* where the city's squares there are not made yet (the page opens here, or he is set down here), they wait for this plot's net, a small file, and are made once, by it: no street of the city's own that is taken down again a moment later */
        const net_ = S.net ? unpackNet(base + 'b/' + S.net + '.net') : Promise.resolve(null), ground = { own: S.own, dark: S.dark, shut: S.shut, cut: S.cut || B.cut }; if (!on && (early || C.unmade(S.ring))) { C.hold(B.id, box); net_.then(net => { if (me === turn) { C.walk.lay(B.id, net); early = S; C.give(B.id, S.ring, { ...ground, tall: net && net.tall }); } C.hold(B.id, null); }, () => C.hold(B.id, null)); }
        const o = new THREE.Group(), fine = [], pics = worn(base, S.glow.length), sets = S.glow.map(n => glow(base + 'b/', n, { hour, pictures: base, cells: q => (q.zone === 'd' ? SMALL : CELL), least: CUT, trim: S.trim, pics, lift: (x, z) => land.rise(x, z), flat: COARSE, aniso: COARSE ? 2 : 8 })), it = { S, o, sets, fine }; for (const s of sets) o.add(s.group); o.position.y = S.lift || 0;
        const [net] = await Promise.all([net_, ...sets.map(s => s.built.then(() => s.settled()))]).catch(e => { gone(it); if (me === turn) back(); throw e; });
        for (const s of sets) s.group.traverse(q => { if (!q.isMesh) return; const f = farOf(q); if (f < Infinity) { q.userData.far = f; fine.push(q); } }); if (me !== turn) return gone(it); o.name = 'building ' + B.id;
        if (early !== S) { C.walk.lay(B.id, net); await C.give(B.id, S.ring, { ...ground, tall: net && net.tall }); } early = null; if (me !== turn) { gone(it); if (!on && !coming) { C.walk.lay(B.id, null); C.give(B.id, null); } return; }      // (the net first: the squares are made anew by it)
        const was = on; on = it; coming = null; scene.add(o); if (was) gone(was); standing.add(B.id); near(true);
      }
      function gone({ o, sets }) { o.removeFromParent(); for (const s of sets) s.dispose(); worn(base, -sets.length); }
      function back() { if (early) { early = null; C.walk.lay(B.id, null); C.give(B.id, null); } }
      async function go() { turn++; coming = null; const was = on; on = null; standing.delete(B.id); if (!was) { if (C) { C.hold(B.id, null); back(); } return; } await C.give(B.id, null); if (!on) C.walk.lay(B.id, null); gone(was); }
      seer(p => { const up = land.rise(p.x, p.z), q = up ? { x: p.x, y: p.y - up, z: p.z } : p; for (const s of on ? on.sets : []) if (s.eyes && s.boxes && Object.values(s.boxes).some(b => holds(b, q))) return { by: s.eyes, box: s.boxes, up }; return null; });
      const start = S => come(S).catch(e => { failed = true; coming = null; console.warn('plot', B.id + ':', e && e.message || e); });
      function near(at_once) { if (!on.fine.length) return; const t = performance.now(); if (!at_once && t - last < 160) return; last = t; for (const m of on.fine) { const { min: a, max: b } = m.geometry.boundingBox; m.visible = Math.hypot(Math.max(a.x - seen.x, 0, seen.x - b.x), Math.max(a.z - seen.z, 0, seen.z - b.z)) < m.userData.far; } }
      return {
        get state() { return on ? 'here' : coming ? 'coming' : failed ? 'failed' : 'away'; }, get object() { return on && on.o; }, get shows() { return on && on.S; },
        /** on the way to it, or round it, he waits for what is to stand there in the year asked for (the page's cover) */
        get waiting() { return !!coming && seen.lengthSq() > 0 && far(seen) < (!B.sees || B.sees(seen) ? 150 : 40); },
        get due() { return !!coming && (!B.sees || B.sees(seen)); },
        setHour(id) { hour = id; if (on) for (const s of on.sets) s.setHour(id); },
        setYear(y, date) { year = B.asIn ? B.asIn(y, date) : y; for (const d of dots) d.off = !d.card(year); },
        ...(dots.length ? { card: id => { const d = dots.find(q => q.id === id); return d && year != null ? d.card(year) : null; } } : {}),
        animate(dt, clock, cam) {
          if (!cam || failed) return; seen.copy(cam.position); seen.y -= land.rise(seen.x, seen.z); for (const d of dots) d.pos[1] = d.y + land.rise(d.pos[0], d.pos[2]); const d = far(seen), S = year == null ? null : stateOf(year), near_ = d < reach || (d < reach + 120 && (on || coming));
          if (!near_ || !S) { if (on || coming) go(); } else if (key(coming || (on && on.S)) !== key(S)) start(S);
          if (on && (on.o.visible = !B.sees || B.sees(seen))) { near(); for (const s of on.sets) s.tick(dt); }
        },
      };
    },
  };
}
