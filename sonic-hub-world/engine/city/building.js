/* A building of its own along the streets: one that was made by hand (or by the path tracer), standing on its plot in place of
   the house the city would draw there. It is fetched when he comes near and given back when he is far off; until its shapes
   stand, and after they went, the city's own house fills the plot — nothing pops out of an empty lot.

   A building is an object:
     id, name   its name in the atlas (its place there gives its doors: `inside`)
     ring       its ground, [x, z, x, z, …] in the region's metres: the city leaves its houses, trees and poles out there
     at, reach  where it stands, and from how far it is fetched (metres; default 260)
     make(o)    → a THREE.Object3D or a promise of one, in the region's metres: ordinary shapes and materials; it is dressed in the
                city's light here. o: { THREE, city, hour }
     glow       or: the names of its sets under world/<region>/b/ (engine/glow.js), shapes and light made beforehand
     solids     what stops him, boxes { x0, y0, z0, x1, y1, z1 } (or (day, hour) → such a list: what stops him just then); walk: { area, floor } where he may go on its own ground
     tick(dt, clock, cam, object), setHour(id, object), setYear(year, object)   what moves in it, and what it was in another year
     setWhen(day, object), from, to   what it was on a day; and between which days it stood at all ('2004-10-07'; left out: always)
     on(day, hour)   or: whether it stood there on that day at that hour (a street given to those on foot at the week's end)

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
      let state = 'away', C = null, obj = null, sets = [], hour = ctx.hour, year = null, day = null; const there = () => !day || ((!B.from || day >= B.from) && (!B.to || day <= B.to) && (!B.on || B.on(day, hour)));
      const block = () => { shared.solids.length = 0; for (const s of typeof B.solids === 'function' ? B.solids(day, hour) : there() ? B.solids || [] : []) shared.solids.push(s); }; block();
      async function come() {
        state = 'coming'; C = C || await city(); let o;
        if (B.glow) { o = new THREE.Group(); sets = B.glow.map(n => glow(base + 'b/', n, { hour })); for (const s of sets) o.add(s.group); await Promise.all(sets.map(s => s.built)); await Promise.all(sets.map(s => s.settled())); }
        else { o = await B.make({ THREE, city: C, hour }); await C.dress(o, B.ring); }
        if (state !== 'coming') { gone(o); return; } o.name = 'building ' + B.id; obj = o; if (B.setHour) B.setHour(hour, o); if (B.setYear && year != null) B.setYear(year, o); if (B.setWhen && day) B.setWhen(day, o); await C.give(B.id, B.ring); if (state !== 'coming') { C.give(B.id, null); gone(o); return; } scene.add(o); state = 'here'; standing.add(B.id);
      }
      function gone(o) { for (const s of sets) s.dispose(); sets = []; o.traverse(q => { if (q.isMesh && !B.glow) { q.geometry.dispose(); } }); }
      async function go() { const o = obj; state = 'away'; obj = null; standing.delete(B.id); if (!o) return; await C.give(B.id, null); o.removeFromParent(); gone(o); }
      return {
        get state() { return state; }, get object() { return obj; },
        setHour(id) { hour = id; if (B.on || typeof B.solids === 'function') block(); for (const s of sets) s.setHour(id); if (obj && B.setHour) B.setHour(id, obj); },
        setYear(y) { year = y; if (obj && B.setYear) B.setYear(y, obj); },
        setWhen(d) { day = d; block(); if (obj && B.setWhen) B.setWhen(d, obj); },
        animate(dt, clock, cam) {
          if (!cam) return; const d = Math.hypot(cam.position.x - B.at[0], cam.position.z - B.at[1]);
          if (d < reach && state === 'away' && there()) come().catch(e => { state = 'failed'; console.warn('building', B.id + ':', e && e.message || e); }); else if ((d > reach + 120 || !there()) && (state === 'here' || state === 'coming')) go();
          if (state === 'here') { if (!B.ring) obj.visible = d < reach + 20; for (const s of sets) s.tick(dt);                 // (what fills no plot is not drawn while it waits to be given back)
            if (B.tick) B.tick(dt, clock, cam, obj); }
        },
      };
    },
  };
}
