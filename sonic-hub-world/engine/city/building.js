/* A building of its own along the streets: one that was made by hand (or by the path tracer), standing on its plot in place of
   the house the city would draw there. It is fetched when he comes near and given back when he is far off; until its shapes
   stand, and after they went, the city's own house fills the plot — nothing pops out of an empty lot.

   A building is an object:
     id, name   its name in the atlas (its place there gives its doors: `inside`)
     ring       its ground, [x, z, x, z, …] in the region's metres: the city leaves its houses, trees and poles out there
     at, reach  where it stands, and from how far it is fetched (metres; default 260)
     make(o)    → a THREE.Object3D or a promise of one, in the region's metres: ordinary shapes and materials; it is dressed in the
                city's light here. o: { THREE, city, hour, base, stage }
     glow       or: the names of its sets under world/<region>/b/ (engine/glow.js), shapes and light made beforehand
     solids     what stops him, boxes { x0, y0, z0, x1, y1, z1 }; walk: { area, floor } where he may go on its own ground
     tick(dt, clock, cam, object), setHour(id, object), setYear(year, object, day)   what moves in it, and what it was in another year
   and one that was another thing at another time (a plot, a building site, a street: places/ha-noi/buildings/detech):
     stage(day) → the name of the stage that day falls in ("2010-07-07" …). Each is made for itself, when it is first asked for;
                what stood there stays until the next one stands
     plot(stage) → what the city is told of it (engine/city/city.js, give), or null
     here(stage, object)   it stands now; away()   it is gone

   asSite(building, city, base) → what a world's `sites` takes; city: () → a promise of the city (engine/city/city.js).
   standing: the ids of those that stand just now (for whoever drew the same thing from afar until then). */
import * as THREE from 'three';
import { glow } from '../glow.js';

export const standing = new Set();
export function asSite(B, city, base) {
  const reach = B.reach || 260;
  return {
    id: B.id, name: B.name, at: B.at, reach: 1e9, walk: B.walk,
    build({ scene, shared, ctx }) {
      let state = 'away', C = null, obj = null, sets = [], hour = ctx.hour, year = null, day = null, stage = null, turn = 0, shown = null; for (const s of B.solids || []) shared.solids.push(s);
      /** what stands there on the day, made and set down; what stood there before it goes only then. Of several asked for one after the other the last stays */
      async function come() {
        const my = ++turn, st = stage; if (!obj) state = 'coming'; C = C || await city(); const plot = B.plot ? B.plot(st) : null; let o, own = [];
        if (B.glow) { o = new THREE.Group(); own = B.glow.map(n => glow(base + 'b/', n, { hour })); for (const s of own) o.add(s.group); await Promise.all(own.map(s => s.built)); await Promise.all(own.map(s => s.settled())); }
        else { o = await B.make({ THREE, city: C, hour, base, stage: st }); await C.dress(o, B.ring, plot, B.id); }
        if (my !== turn) return gone(o, own); o.name = 'building ' + B.id; if (B.setHour) B.setHour(hour, o); if (B.setYear && year != null) B.setYear(year, o, day);
        await C.give(B.id, B.ring, plot); if (my !== turn) { if (state === 'away') C.give(B.id, null); return gone(o, own); }
        const was = obj, had = sets; obj = o; sets = own; shown = st; scene.add(o); state = 'here'; standing.add(B.id); if (B.here) B.here(st, o, C); if (was) { was.removeFromParent(); gone(was, had); }
      }
      function gone(o, own) { for (const s of own) s.dispose(); o.traverse(q => { if (q.isMesh && !B.glow) { q.geometry.dispose(); } }); }
      async function go() { const o = obj, own = sets; turn++; state = 'away'; obj = null; sets = []; standing.delete(B.id); if (!o) return; if (B.away) B.away(C); await C.give(B.id, null); o.removeFromParent(); gone(o, own); }
      const fetch_ = () => come().catch(e => { state = 'failed'; console.warn('building', B.id + ':', e && e.message || e); });
      return {
        get state() { return state; }, get object() { return obj; }, get stage() { return stage; }, get shown() { return shown; },
        setHour(id) { hour = id; for (const s of sets) s.setHour(id); if (obj && B.setHour) B.setHour(id, obj); },
        setYear(y, d = null) { year = y; day = d; if (obj && B.setYear) B.setYear(y, obj, d); if (!B.stage) return; const s = B.stage(d || y + '-06-15'); if (s === stage) return; stage = s; if (state === 'here' || state === 'coming') fetch_(); },
        animate(dt, clock, cam) {
          if (!cam) return; const d = Math.hypot(cam.position.x - B.at[0], cam.position.z - B.at[1]);
          if (d < reach && state === 'away') fetch_(); else if (d > reach + 120 && (state === 'here' || state === 'coming')) go();
          if (state === 'here') { for (const s of sets) s.tick(dt); if (B.tick) B.tick(dt, clock, cam, obj); }
        },
      };
    },
  };
}
