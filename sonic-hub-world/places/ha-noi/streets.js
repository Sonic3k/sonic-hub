/* The streets of Hà Nội round the estate, as the world asks for them: a site that draws them (engine/city/city.js) and the
   zone he walks in out there (engine/world/foot.js: `zone`). The squares, the kit and the pictures lie in world/ha-noi/city/
   (data/city/README.md: how they were made and what from); what a kind of house is put together from is rules.js, what a
   street of its own habits has is rows.js.

   The estate (place.js, round.js) stands in a gap the squares leave for it (HOLD). Inside it his ground, what stops him and
   how far the eye opens are the estate's own; from its edge on they are the streets'. */
import * as THREE from 'three';
import { makeCity } from '../../engine/city/city.js';
import { trees, poles } from '../../engine/city/things.js';
import { belt } from '../../engine/city/belt.js';
import { filesOf } from '../../engine/glow.js';
import { RULES, resolve } from './rules.js';
import { ROWS } from './rows.js';
import { HOURS } from './hours.js';
import { GROUND } from './walk.js';

/** the estate's own piece of ground (data/make/giveway.py: hold), roughly: nothing of the streets is waited for in there */
const HOLD = [-14, -62, 40, 46];
const held = (x, z) => x > HOLD[0] && x < HOLD[2] && z > HOLD[1] && z < HOLD[3];
/** how far the squares go: the whole of the map that was read (20.95-21.10 N, 105.74-105.89 E, turned) */
const BOX = [-7600, -7600, 7600, 7600];

let C = null, failed = false, asked = null;
/** made once, when the page first wants it: the kit and the list of squares; the squares come as he goes */
export function city() {
  asked = asked || (async () => {
    const base = filesOf('ha-noi') + 'city/', c = await makeCity({ base, rules: { ...RULES, rows: ROWS }, resolve, hours: HOURS });
    c.things.push(poles(c)); trees(c, base).then(t => { c.things.push(t); for (const T of c.tiles.values()) if (T.built) t.add(T); }).catch(e => console.warn('city: no trees:', e.message));
    belt(c, base).then(t => { c.things.push(t); }).catch(e => console.warn('city: nothing beyond the squares:', e.message));
    C = c; return c;
  })().catch(e => { failed = true; console.warn('city:', e && e.message || e); throw e; });
  return asked;
}

const zone = { id: 'pho', name: 'Đường phố Hà Nội', ring: [BOX[0], BOX[1], BOX[2], BOX[1], BOX[2], BOX[3], BOX[0], BOX[3]], box: BOX, file: null, tile_list: [], loaded: null };
let last = [0, 0];
/** the ground out there, in the shape engine/world/zone.js has it. `own`: the world makes it itself, as he goes; the site it lies round is a house of many floors */
export const zones = {
  own: true, list: [zone], tileKeys: [], ground: GROUND,
  at(x, z) { if (x < BOX[0] || x > BOX[2] || z < BOX[1] || z > BOX[3]) return null; last = [x, z]; return zone; },
  /** the squares round the point last asked about, built */
  async load() {
    const [x, z] = last, c = await city().catch(() => null); if (!c) return null;
    for (let k = 0; k < 600 && !c.walk.ready(x, z); k++) { c.tick(0, x, z); await new Promise(r => setTimeout(r, 20)); }
    zone.loaded = zone.loaded || { counts: {}, tiles: [] }; return zone;
  },
  near() {},
  ready: (x, z) => failed || held(x, z) || (!!C && C.walk.ready(x, z)),
  has: (x, z) => !!C && C.walk.has(x, z),
  free: (x, z) => !!C && C.walk.free(x, z),
  floor: (x, z) => (C ? C.walk.floor(x, z) : GROUND),
  nearest: (x, z) => (C ? C.walk.nearest(x, z, 14) : null),
  /** what the street under his feet is called; in an alley without a name of its own, the street it lies by */
  nameAt(x, z) { if (!C) return ''; const n = C.nameAt(x, z); if (n) return n; const by = C.nameAt(x, z, 160); return by ? `ngõ gần ${by.replace(/^(Phố|Đường) /, m => m.toLowerCase())}` : ''; },
};

/** the streets as a site: always there, wherever he stands */
export function build({ scene, ctx }) {
  let hour = ctx.hour, on = false; const at = new THREE.Vector3(1e9, 0, 0), g = new THREE.Group(); g.name = 'streets'; scene.add(g);
  city().then(c => { g.add(c.group); c.setHour(hour); on = true; }, () => {});
  return {
    get city() { return C; },
    /** on a street he waits in the dark for what stands round him; on the galleries the estate's own set fills the view meanwhile */
    get waiting() { return !failed && at.x < 1e8 && at.y < GROUND + 4 && !held(at.x, at.z) && !(on && C.settled(at.x, at.z, 130)); },
    setHour(id) { hour = id; if (C) C.setHour(id); },
    animate(dt, clock, cam) { if (!cam) return; at.copy(cam.position); if (on) C.tick(dt, cam.position.x, cam.position.z); },
  };
}
/** how far the eye opens at a spot out there, looking that way (null: the streets are not there yet, or it is the estate's to say) */
export const eyeAt = (p, d) => (C && !held(p.x, p.z) ? C.eyeAt(p.x, p.z, d) : null);
/** do the streets round a point stand, so that what was drawn there only to fill the view may go */
export const stand = (x, z, r = 260) => !!C && C.settled(x, z, r);
