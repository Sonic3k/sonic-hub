/* A place whose rooms were made beforehand, in phases: a set of shapes for each stretch of its days, and how light fell in it
   at each hour, followed from wall to wall (engine/glow.js reads them; places/van-bao-507/data/make/glowpack.py writes them).
   Here is only what every such place does with its sets: it opens the one of the phase it is shown in, changes the light with
   the hour, lets the eye open and close from room to room, puts each room's own picture into what shines in it, and says where
   he cannot walk. What is a place's own — its plan, its cards, what moves, what lies beyond its windows — it hands in.

     const R = rooms({ id: 'nha-ba-ngoai', first: 'd2008', room: (x, y, z) => 'san', solids: { all: [...], d2008: [...] }, dots: (phase, ctx) => ({ id: [x, y, z, r] }) });
     export default { meta, views, …, light: daylight(SKY, SUN_AT, 5), ahead: R.ahead, build: R.build };                                     */
import * as THREE from 'three';
import { glow, filesOf, film, WHITE } from './glow.js';

/** the way light travels when the sun stands at a bearing and a height (degrees), in a plan whose −z points `north`° east of north */
export const sunFrom = ([az, alt], north) => { const a = (az - north) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/** what such a place gives the engine for light: nothing in it is lit by lamps of the engine, this is only its sky.
    SKY: { hour: sky and fog }, at: { hour: [bearing, height] of the sun } (places/ha-noi/sky.js), north: as above */
export function daylight(SKY, at, north) {
  const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#f4efe6', '#e6d9c8', '#bba894', '#ffffff'], env: 0.4, exposure: 1, lamps: {} };
  return { sun: sunFrom(at.chieu, north), outdoor: true, shadow: { center: [0, 1, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4 }, lamps: {}, hours: Object.fromEntries(Object.entries(SKY).map(([id, h]) => [id, { ...none, dir: sunFrom(at[id], north), ...h }])) };
}

/** o: id (its folder in world/) · first (the phase shown when none is asked for) · set(phase) → the name of its set (default: the phase itself)
      room(x, y, z) → which room a spot is in, by the names in the light's files · solids: { all: boxes, <phase>: boxes }, each [x0, y0, z0, x1, y1, z1]
      dots(phase, ctx) → { id: [x, y, z, r] } · way: the dot that lets him out when he came in through a door of a world (its name in dots: 'cua')
      more({ scene, shared, ctx, renderer, phase, set }) → { setHour, tick(dt, clock, cam), ready, dispose, touch } : what the place adds itself
      parts(x, z, y) → the number of the part of the house a spot belongs to, seen(room) → the numbers of the parts that can be seen from that room: the rest is not drawn while one is there (a house of several floors); sight(x, y, z) → a name for `seen` where the room's own says too little, half way up a stair
      between(x, y, z) → [room, room, how far from the one toward the other] or null: on a stair that climbs from a dim landing to a bright one the eye is somewhere between the two
      speed: how fast the eye gets used to another room · dim(room, hour, phase) → how much of the light it takes there after all (1: as the light's files say) */
export function rooms(o) {
  const setOf = o.set || (p => p), base = filesOf(o.id), box = ([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 }), cut = o.parts ? { rooms: o.parts, whole: o.whole } : {}, all = Array(64).fill(true); let kept = null;      // (kept: a set fetched ahead of a visit)
  return {
    ahead({ hour, phase }) { const id = setOf(phase || o.first); if (kept && (kept.id !== id || kept.hour !== hour)) { kept.g.dispose(); kept = null; } if (!kept) kept = { id, hour, g: glow(base, id, { hour, quiet: true, ...cut }) }; },
    build({ scene, shared, ctx, renderer, phase }) {
      const ph = phase || o.first, id = setOf(ph); let hour = ctx.hour, gone = false, stands = false, stale = false, eye = 1, seenBy = null, at = null;
      const g = kept && kept.id === id ? kept.g : glow(base, id, { hour, quiet: true, ...cut }); if (kept && kept.g === g) kept = null; g.group.visible = false; scene.add(g.group); film(renderer, true);
      shared.solids.push(...(o.solids.all || []).map(box), ...(o.solids[id] || []).map(box));
      for (const [k, [x, y, z, r]] of Object.entries(o.dots(ph, ctx))) ctx.hot.push({ id: k === (o.way || 'cua') && ctx.entered ? 'ra-ngoai' : k, pos: [x, y, z], r });
      const own = o.more ? o.more({ scene, shared, ctx, renderer, phase: ph, set: g }) || {} : {};
      const show = () => { const at = hour; return Promise.all([g.built, own.ready]).then(() => g.setHour(at)).then(() => { if (gone || at !== hour) return; g.group.visible = true; stands = true; stale = true; }).catch(e => { if (!gone) console.warn('the rooms did not come:', (e && e.message) || e); }); };
      let seen = show(); const d = new THREE.Vector3(), was = new THREE.Vector3(1e9, 0, 0), white = new THREE.Vector3(1, 1, 1);
      /** how open the eye is where he stands and looks: each room toward each wind, as the hour's light says, and what it takes for white there; it takes a moment to get used to another room */
      function open(dt, cam) {
        const all = g.eyes, { x: X, y: Y, z: Z } = cam.position, here = o.room(X, Y, Z), two = all && o.between && o.between(X, Y, Z), e = two && all[two[0]] && all[two[1]] ? all[two[0]].map((v, i) => v ** (1 - two[2]) * all[two[1]][i] ** two[2]) : all && all[here]; if (!e) return; if (all !== seenBy) { seenBy = all; was.x = 1e9; }
        cam.getWorldDirection(d); const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2], k = Math.exp(w.reduce((a, v, i) => a + v * Math.log(e[i]), 0));
        const jump = was.distanceTo(cam.position) > 0.6, soon = 1 - Math.exp(-dt * (o.speed || 2.2)); eye = jump ? k : eye * Math.pow(k / eye, soon); const [r, v, b] = (g.whites || {})[here] || [1, 1, 1]; white.set(r, v, b); if (jump) WHITE.value.copy(white); else WHITE.value.lerp(white, soon); was.copy(cam.position); renderer.toneMappingExposure = o.dim ? eye * o.dim(o.room(cam.position.x, cam.position.y, cam.position.z), hour, ph) : eye;
      }
      return {
        loaded: seen, get waiting() { return !stands; }, get set() { return g; },
        async settled() { let s; do { s = seen; await s; } while (s !== seen); return stands; },
        setYear() {}, setHour(h) { if (h === hour) return; hour = h; if (own.setHour) own.setHour(h); seen = show(); },
        touch: (k, x) => (own.touch ? own.touch(k, x) : undefined),
        animate(dt, clock, cam) {
          film(renderer, !scene.userData.look); if (!stands) return; g.tick(dt); if (own.tick) own.tick(dt, clock, cam);
          if (stale && cam) { stale = false; if (o.parts) { g.rooms(all); at = null; } g.mirror(renderer, scene, scene.children.filter(c => c.isSprite || (c.isMesh && c.renderOrder >= 19))); }
          if (cam && o.parts) { const r = (o.sight || o.room)(cam.position.x, cam.position.y, cam.position.z); if (r !== at) { at = r; const on = []; for (const n of o.seen(r)) on[n] = true; g.rooms(on); } }
          if (cam) open(dt, cam);
        },
        dispose() { gone = true; WHITE.value.set(1, 1, 1); if (!ctx.entered) film(renderer, false); if (own.dispose) own.dispose(); g.dispose(); },
      };
    },
  };
}
