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
     stand      { at: [x, y, z], turn } — where those sets' own axes lie, when they were made in the building's own and not in the region's (turn: about the upright, in radians, as three.js turns)
     pictures   where the pictures those sets wear lie, from world/<region>/ on, when a place of its own has them already ('../<place>/')
     solids     what stops him, boxes { x0, y0, z0, x1, y1, z1 }; walk: { area, floor } where he may go on its own ground
     tick(dt, clock, cam, object), setHour(id, object), setYear(year, object, day)   what moves in it, and what it was in another year (day: the world's own, '2008-05-12')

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
      let state = 'away', C = null, obj = null, sets = [], hour = ctx.hour, year = null, day = null, off = 1e9; for (const s of B.solids || []) shared.solids.push(s);
      async function come() {
        state = 'coming'; C = C || await city(); let o;
        if (B.glow) { o = new THREE.Group(); if (B.stand) { o.position.set(...B.stand.at); o.rotation.y = B.stand.turn; } sets = B.glow.map(n => glow(base + 'b/', n, { hour, pictures: B.pictures && base + B.pictures })); for (const s of sets) o.add(s.group); await Promise.all(sets.map(s => s.built)); await Promise.all(sets.map(s => s.settled())); }
        else { o = await B.make({ THREE, city: C, hour }); await C.dress(o, B.ring); }
        if (state !== 'coming') { gone(o); return; } o.name = 'building ' + B.id; obj = o; if (B.setHour) B.setHour(hour, o); if (B.setYear && year != null) B.setYear(year, o, day); await C.give(B.id, B.ring); if (state !== 'coming') { C.give(B.id, null); gone(o); return; } scene.add(o); state = 'here'; standing.add(B.id);
      }
      function gone(o) { for (const s of sets) s.dispose(); sets = []; o.traverse(q => { if (q.isMesh && !B.glow) { q.geometry.dispose(); } }); }
      async function go() { const o = obj; state = 'away'; obj = null; standing.delete(B.id); if (!o) return; await C.give(B.id, null); o.removeFromParent(); gone(o); }
      return {
        get state() { return state; }, get object() { return obj; },
        /** put down before it, he waits in the dark until it is there, and does not see the city's own guess first */
        get waiting() { return state === 'coming' && off < 160; },
        setHour(id) { hour = id; for (const s of sets) s.setHour(id); if (obj && B.setHour) B.setHour(id, obj); },
        setYear(y, d) { year = y; day = d || null; if (obj && B.setYear) B.setYear(y, obj, day); },
        animate(dt, clock, cam) {
          if (!cam) return; const d = off = Math.hypot(cam.position.x - B.at[0], cam.position.z - B.at[1]);
          if (d < reach && state === 'away') come().catch(e => { state = 'failed'; console.warn('building', B.id + ':', e && e.message || e); }); else if (d > reach + 120 && (state === 'here' || state === 'coming')) go();
          if (state === 'here') { for (const s of sets) s.tick(dt); if (B.tick) B.tick(dt, clock, cam, obj); }
        },
      };
    },
  };
}
