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
import { street } from '../../engine/city/street.js';
import { traffic } from '../../engine/city/traffic.js';
import { ahead, take } from '../../engine/ahead.js';
import { filesOf } from '../../engine/glow.js';
import { RULES, resolve } from './rules.js';
import { ROWS } from './rows.js';
import { FRONTS, LAID, DIVIDED } from './fronts.js'; import { PHO } from './khu/pho.js';
import { FILL } from './fill.js';
import { placesOf } from '../../engine/atlas.js';
import { HOURS } from './hours.js';
import { pending } from '../../engine/city/building.js';
import { GROUND } from './walk.js'; import { land } from '../../engine/city/relief.js';
import { onFoot, weather, tet, thousand, garden } from './bo-ho/days.js';
import { GLOBES } from './bo-ho/lamps.js';
import { PLOT, TALL, LAMPS as ALLEYS } from './buildings/ngo-34/ground.js';
import { eraOf } from './eras.js';

/** the estate's own piece of ground (data/make/giveway.py: hold), roughly: nothing of the streets is waited for in there */
const HOLD = [-14, -62, 40, 46];
const held = (x, z) => x > HOLD[0] && x < HOLD[2] && z > HOLD[1] && z < HOLD[3];
/** the three street lamps on that piece of ground: x, height, z, strength; they light the city's own walls beside it too (the third hangs in the leaves at the alley's mouth and gives the roadway little: no more on this side of the seam than on the other) */
const LAMPS = [[20.4, 8.75, 4.5, 3], [21.6, 8.75, -27, 3], [22.95, 8.8, 38.85, 0.3], ...GLOBES];                                       // (and those round Hồ Gươm)
/* south of the estate Vạn Bảo comes out of the shade of its houses, whose light was traced: over ten metres, not at a line across the road */
const SOFT = [[18, 36, 43, 10, 0.5]];
/** how far the squares go: the whole of the map that was read (20.95-21.10 N, 105.74-105.89 E, turned) */
const BOX = [-7600, -7600, 7600, 7600];

/** where he is set down when he comes to a place, and the three metres before it: nobody sits in his way there, no motorbike is left (atlas: spots) */
const KEEP = placesOf('ha-noi').flatMap(p => (p.spots || []).filter(s => s.foot).map(({ foot: [x, z, h] }) => [x + Math.sin(h * Math.PI / 180) * 1.7, z - Math.cos(h * Math.PI / 180) * 1.7, 2.9]));
/** what a phone is spared: squares farther off than this, and shapes near by beyond that (what lies past them is drawn plainer) */
const PHONE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches, SPARE = PHONE ? { reach: 460, nearReach: 26 } : {};

/** the city's files, all of them wanted before a street stands: asked for together, the ones that are read first in front (engine/ahead.js) */
const FILES = ['index.json', 'kit.json', 'relief.bin', 'ghost.json', 'fronts.json', 'strolls.json', 'drawn.json', 'kit.webp', 'kit-mask.webp', 'kit-night.webp', 'boards.webp', 'ground.webp', 'ground-42.webp', 'ground-43.webp', 'ground-44.webp', 'kit.bin', 'kit-mats.webp', 'kit-light.webp', 'trees.json', 'trees.bin', 'trees.webp', 'trees-side.webp', 'trees-leaves.webp', 'trees-bark.webp', 'far.bin', 'street.json', 'street-kit.bin', 'street.bin', 'street.webp', 'traffic.json', 'traffic.bin'];

export const files = () => { const base = filesOf('ha-noi') + 'city/'; return FILES.map(f => base + f); };

let C = null, runs = null, failed = false, asked = null, names = null, day = null;
/** what changes with the season and the day (with the years: engine/city/traffic.js, habits): in winter sleeves are long; round the lake people stroll; and on some days its streets were theirs alone (bo-ho/days.js) */
const LANES = { bank: [], foot: [], flowers: [], garden_sang: [], garden_chieu: [], garden_toi: [], garden_nghi: [] }; let rings = {}, walks = null, wood = null, now = null;
const heads = () => {
  if (wood) wood.bloom(!day || (day.slice(5) >= '05-05' && day.slice(5) <= '07-15'));                                  // (flame trees and crape myrtles flower at the beginning of summer)
  const cold = !!day && (day.slice(5) >= '12-01' || day.slice(5) <= '03-10'); if (runs && runs.cold) runs.cold(cold); if (walks && walks.cold) walks.cold(cold);                     // (long sleeves in winter)
  const feast = !!day && tet(day); if (runs && runs.quiet) runs.quiet(feast ? 0.35 : 1);                                      // (at Tết the streets are empty but for who goes visiting, on foot round the lake)
  const how = day ? onFoot(day, now) : null; if (runs && runs.close) runs.close((how && rings[how]) || null);
  const many = how === 'flowers' ? 62 : how ? (thousand(day) ? { sang: 90, chieu: 130, toi: 150 } : { sang: 60, chieu: 115, toi: 150 })[now] : feast ? 56 : now === 'chieu' ? 26 : 18;
  if (walks && walks.strolls) walks.strolls([...LANES.bank, ...(LANES['garden_' + garden(day, now)] || []), ...(how === 'flowers' ? LANES.flowers : how ? LANES.foot : [])], many, how || feast ? { ware: 0.02, together: 0.6 } : { ware: 0.10, together: 0.35 });      // (who carries wares keeps off the crowd; at the week's end one comes with somebody)
};
/** a line's corners → a point a metre */
const paces = q => { const o = []; let left = 0; for (let i = 0; i + 3 < q.length; i += 2) { const x = q[i], z = q[i + 1], dx = q[i + 2] - x, dz = q[i + 3] - z, l = Math.hypot(dx, dz); let s = left; for (; s < l; s += 1) o.push([x + dx * s / l, z + dz * s / l]); left = s - l; } return o; };
/** a name as one types it in haste: no tones, no capitals */
const bare = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[đĐ]/g, 'd').toLowerCase().replace(/[^a-z0-9/]+/g, ' ').trim();
/** where today's map names a street that was none in the years shown, or leaves a lane without its name (data/city/drawn has what was there): along a line [x, z, x, z, …] within r, or in a box where a street of that name runs → what one says there */
const SAID = [
  { along: [444, -102, 448.6, -94.6], r: 3.4, say: 'cầu qua mương Kẻ Khế' }, { along: [448.6, -94.6, 457.5, -79.1, 478.1, -45, 487, -36.5], r: 5, say: 'Ngách 294/2 Phố Kim Mã' },
  { box: [320, -210, 612, -12], name: 'Phố Vạn Phúc', say: 'bờ mương Kẻ Khế' },
];
const beside = (l, r, x, z) => { for (let i = 0; i + 3 < l.length; i += 2) { const ux = l[i + 2] - l[i], uz = l[i + 3] - l[i + 1], t = Math.max(0, Math.min(1, ((x - l[i]) * ux + (z - l[i + 1]) * uz) / (ux * ux + uz * uz))); if (Math.hypot(x - l[i] - ux * t, z - l[i + 1] - uz * t) < r) return true; } return false; };
const said = (n, x, z) => { for (const q of SAID) if (q.along ? beside(q.along, q.r, x, z) : n === q.name && x > q.box[0] && z > q.box[1] && x < q.box[2] && z < q.box[3]) return q.say; return n; };
/** made once, when the page first wants it: the kit and the list of squares; the squares come as he goes */
export function city() {
  asked = asked || (async () => {
    const base = filesOf('ha-noi') + 'city/'; ahead(...files()); const file = f => take(base + f).then(r => (r.ok ? r.json() : null)).catch(() => null), [ghost, fronts, strolls] = await Promise.all([file('ghost.json'), file('fronts.json'), file('strolls.json')]);              // (how high the estate stands, for the light of the houses beside it; the houses round Hồ Gươm, stretch by stretch: data/bo-ho)
    if (strolls) { rings = strolls.rings; for (const k of Object.keys(LANES)) LANES[k] = (strolls.lanes[k] || []).map(paces).filter(l => l.length > 12); }
    // (drawn: four streets that were read off photographs of several years, data/city/drawn: they stand as they did in the year that is shown)
    const c = await makeCity({ base, ghost, rules: { ...RULES, rows: ROWS, fronts: [...FRONTS, ...PHO], more: FILL, laid: LAID, divided: DIVIDED, keep: KEEP, most: PHONE ? 84 : 170 }, resolve, hours: HOURS, lamps: LAMPS, soft: SOFT, fronts, drawn: 'drawn.json', relief: 'relief.bin', when: day, era: day ? eraOf(day) : null, ...SPARE });
    /** one more kind of thing in the streets: what stands there already gets its own; without its file the city does without it */
    const join = (t, lack) => { c.expect(1); return t.then(o => { c.things.push(o); if (o.setWhen && c.day) o.setWhen(c.day); if (o.add) for (const T of c.tiles.values()) if (T.built) o.add(T); return o; }).catch(e => { console.warn(`city: ${lack}:`, e && e.message || e); return null; }).finally(() => c.expect(-1)); };
    join(Promise.resolve(poles(c)), 'no poles'); join(trees(c, base), 'no trees').then(t => { wood = t; heads(); }); join(belt(c, base), 'nothing beyond the squares');
    c.expect(1); join(street(c, base), 'nothing on the pavements').then(s => { walks = s; heads(); return s; }).then(s => join(traffic(c, base, s ? { signal: s.signal, ahead: s.ahead } : {}), 'nobody on the road')).then(t => { runs = t; heads(); }).finally(() => c.expect(-1));      // (one more is due all along: the traffic begins when the pavements stand)
    /* beyond the gap the squares leave for the estate its own houses go on: the alleys to the block behind it, with their ground */
    c.give('van-bao: ngõ', PLOT, { ground: true, lamps: ALLEYS }); c.give('van-bao: nhà cao', TALL);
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
    const c = await city().catch(() => null); if (!c) return null;
    // two minutes at the most: a slow machine or line needs more than twelve seconds, and who is not given ground stands there for good. Always the squares round where he is to stand by now: two that ask in two places would take them from each other
    for (let k = 0; k < 6000 && (!c.walk.ready(...last) || pending(...last)); k++) { c.tick(0, ...last); await new Promise(r => setTimeout(r, 20)); }
    zone.loaded = zone.loaded || { counts: {}, tiles: [] }; return zone;
  },
  near() {},
  /** how much higher the ground lies there than the flat that every building's floors are counted from */
  rise: (x, z) => land.rise(x, z),
  ready: (x, z) => failed || held(x, z) || (!!C && C.walk.ready(x, z) && !pending(x, z)),               // (pending: a building that lays its own ground there has not come yet)
  has: (x, z) => !!C && C.walk.has(x, z),
  free: (x, z, y) => !!C && C.walk.free(x, z, y),
  floor: (x, z, y) => (C ? C.walk.floor(x, z, y) : GROUND),
  raised: (x, z) => !!C && (C.walk.own(x, z) || C.rise(x, z) > 0.4),                                   // (a building's own floors; and wherever the ground itself lies higher)
  turn: () => (C ? C.walk.turn : 0),
  /** (where the ground is still to come: none; else he would be put into the next square, which is there already) */
  nearest: (x, z) => (C && zones.ready(x, z) ? C.walk.nearest(x, z, 14) : null),
  /** the streets whose names have all these words (tones or none), the better match first, then the nearer: [{ name, foot: [x, z, heading], d }], eight at most */
  async find(words, [x, z]) {
    names = names || fetch(filesOf('ha-noi') + 'city/names.json').then(r => { if (!r.ok) throw new Error('names.json ' + r.status); return r.json(); }).then(l => l.map(([name, a, b, h]) => ({ name, bare: ' ' + bare(name) + ' ', foot: [a, b, h] })));
    names.catch(() => { names = null; }); const q = bare(words).split(' ').filter(Boolean), all = q.join(' '), out = [];
    for (const s of await names) { if (!q.every(w => s.bare.includes(' ' + w))) continue; const own = s.bare.trim().replace(/^(pho|duong|ngo|ngach) /, ''); out.push({ name: s.name, foot: s.foot, d: Math.hypot(s.foot[0] - x, s.foot[1] - z), rank: own === all ? 0 : own.startsWith(all) ? 1 : s.bare.startsWith(' ' + all) ? 2 : 3 }); }
    return out.sort((a, b) => a.rank - b.rank || a.d - b.d).slice(0, 8);
  },
  /** what the street under his feet is called; in an alley without a name of its own, the street it lies by */
  nameAt(x, z) { if (!C) return ''; const n = said(C.nameAt(x, z), x, z); if (n) return n; const by = C.nameAt(x, z, 160); return by ? `ngõ gần ${by.replace(/^(Phố|Đường) /, m => m.toLowerCase())}` : ''; },
};

/** the streets as a site: always there, wherever he stands */
export function build({ scene, ctx }) {
  let hour = now = ctx.hour, on = false; const at = new THREE.Vector3(1e9, 0, 0), g = new THREE.Group(); g.name = 'streets'; scene.add(g);
  city().then(async c => { g.add(c.group); c.setHour(hour); while (day && c.day !== day) await c.setWhen(day, eraOf(day)); on = true; }, () => {});
  return {
    get city() { return C; },
    /** on a street he waits in the dark for what stands round him; on the galleries the estate's own set fills the view meanwhile */
    get waiting() { return !failed && at.x < 1e8 && at.y < GROUND + 4 + (C ? C.rise(at.x, at.z) : 9) && !held(at.x, at.z) && !(on && C.settled(at.x, at.z, 130)); },
    /** … and what he sees from there is not whole yet: trees, traffic, the shapes near by are still to come. The page keeps its cover on for that as well, but not for ever (engine/world/app.js: DUE) */
    get due() { return !failed && at.x < 1e8 && !(on && C.whole(at.x, at.z, 150)); },
    get share() { if (failed || at.x > 1e8) return null; const [a, b] = C ? C.share(at.x, at.z, 150) : [0, 0]; return C ? [2 + a, 3 + Math.max(b, 1)] : [0, 8]; },
    setHour(id) { hour = now = id; if (C) C.setHour(id); heads(); },
    /** the day: the houses known by the day look as they did then */
    setWhen(d) { day = d; if (on) C.setWhen(d, eraOf(d)); heads(); },
    animate(dt, clock, cam) { if (!cam) return; at.copy(cam.position); if (C) C.sky(skyAt(at.x, at.z)); if (on) C.tick(dt, cam.position.x, cam.position.z, cam.position.y); },
  };
}
/** what sky hangs there on the day: round the lake what bo-ho/days.js says; null, a clear one, everywhere else (the light of the estate and of Văn Miếu was followed on clear days) */
export const skyAt = (x, z) => (Math.hypot(x - 3560, z + 1110) < 1300 ? weather(day) : null);
/** how far the eye opens at a spot out there, looking that way (null: the streets are not there yet, or it is the estate's to say: on its floors, in its yard and its lane; Vạn Bảo before it is a street like the others) */
export const eyeAt = (p, d) => (C && (!held(p.x, p.z) || (p.x > 18 && p.y < GROUND + 4 && C.settled(p.x, p.z, 60))) ? C.eyeAt(p.x, p.z, d) : null);
/** does the city's own traffic run (then the estate's few passers-by stay away) */
export const running = () => !!runs;
/** do the streets round a point stand, so that what was drawn there only to fill the view may go */
/** the picture round a point is whole: squares, trees, traffic, the shapes near by */
export const whole = (x, z) => failed || (!!C && C.whole(x, z, 150));
export const stand = (x, z, r = 260) => !!C && C.settled(x, z, r);
