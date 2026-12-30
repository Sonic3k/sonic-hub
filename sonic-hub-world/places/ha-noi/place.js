/* Hà Nội as a world (engine/world), walked on foot only: the housing estate at 32 Vạn Bảo, where the family's flat 507
   is, and the stretch of Vạn Bảo before it, as they stood in June 2013.
     · one site: the estate (round.js: shapes and light made beforehand, fetched set by set as he comes near them), with
       the ground he may walk on (walk.js: five galleries, the stair, the yard, the lane, the street);
     · another: the streets of the city round it (streets.js: squares of 200 m built as he goes, engine/city), in which he
       walks wherever the map has a street or an alley;
     · two doors: 507's gate at the south end of the fifth floor's gallery, which leads into the flat (places/van-bao-507;
       behind it the flat brings its own rooms and borrows the gallery and the view from here), and the foot of the third
       staircase of nhà 222C, which leads into the home there (places/cau-thang-3).
       (The family's next home has a door of its own across the city: the lift of tower CT1, buildings/nang-huong → places/nang-huong.)
   What shows from these floors is in the estate's own sets, out to the skyline; once the streets stand round it, they take
   the place of what was drawn there only to fill the view (the node `ring` of the set `far`); down in the alleys to the
   block behind it the houses drawn one by one take the place of the plain ones (the node `beyond`: buildings/ngo-34).
   What rests on what, and what is guessed: places/van-bao-507/EVIDENCE.md, README "ha-noi". */
import * as THREE from 'three';
import meta from './meta.js';
import { film, WHITE, LIFT as SIGHT, filesOf } from '../../engine/glow.js';
import { placesOf } from '../../engine/atlas.js';
import { around, openness } from './round.js';
import { AREA, floor, solids, GROUND } from './walk.js';
import { sees } from './sight.js';
import * as STREETS from './streets.js';
import { asSite, standing, eyesAt, eyeAt as ownEye } from '../../engine/city/building.js';
import { asPlot } from '../../engine/city/plot.js';
import { BUILDINGS } from './buildings/index.js';
import { asQuarter } from '../../engine/city/quarter.js';
import { QUARTERS } from './khu/index.js';
import { DOTS, card } from './cards.js';
import flat from '../van-bao-507/place.js';
import stair3 from '../cau-thang-3/place.js';
import school from '../fpt-detech/place.js';
import phanDinhPhung from '../phan-dinh-phung/place.js';
import nangHuong from '../nang-huong/place.js';
import home from '../nha-ba-ngoai/place.js';
import kem from '../kem-trang-tien/place.js';
import cung from '../cung-thieu-nhi/place.js';
import { SKY, CLOSED, sunDir, skyFor } from './sky.js';

/* the scenes an inside of this region may be: an ordinary place each (README: "What a place is") */
const SCENES = { 'van-bao-507': flat, 'cau-thang-3': stair3, 'fpt-detech': school, 'phan-dinh-phung': phanDinhPhung, 'nang-huong': nangHuong, 'nha-ba-ngoai': home, 'kem-trang-tien': kem, 'cung-thieu-nhi': cung };
/* where he stood last: the pavement before the estate is the street, not the estate */
const HERE = new THREE.Vector3(), nameAt = () => (HERE.x > 18.6 && HERE.y < GROUND + 3 ? 'Phố Vạn Bảo' : 'Khu tập thể 32 Vạn Bảo');
/* how the camera balances its white on the galleries and the stair, where the evening's sun comes in, as the film's own did, taken over its views (3110): a little colder than the light on the fifth
   floor (1-3 s, 24-44 s), more so from the landing down (98-107 s, 139-143 s, 166-206 s). Down in yard and street most of what one sees lies in the shade, under a blue sky alone: there a camera takes part of the blue out again (his own pictures of
   Kim Mã and Vạn Bảo have their asphalt and their cement grey): of a morning only where no sun falls, the more the wider it had to open, k; in the evening, whose sun lies on the roofs, everywhere; in a hall, where it opens wider still, nothing */
const BALANCE = { chieu: { up: [0.97, 1, 1.08], down: [0.9, 1, 1.16] } }, PLAIN = [1, 1, 1];
const SHADE = { sang: [[1.07, 1, 0.87], 0.07, 0.14], chieu: [[1.09, 1, 0.87], 0, 0.04] };
const white = (hour, y, k = 0, low = 0) => { const b = y > -9.6 && BALANCE[hour], q = y <= -9.6 && !closed && SHADE[hour]; if (q) { const s = low ? 1 : Math.max(0, Math.min(1, (k - q[1]) / q[2], (0.60 - k) / 0.25)); return q[0].map(v => 1 + (v - 1) * s); } if (!b) return PLAIN; const t = Math.max(0, Math.min(1, (y - 0.1) / 1.3)); return b.down.map((v, i) => v + (b.up[i] - v) * t); };

/* how far an eye down in the yard, in the lane or before the wall sees into the shade of the trees and the roofs (engine/glow.js, LIFT); upstairs it is as the film saw it */
const DIM = { sang: [0.55, 7], chieu: [0.6, 9], toi: [0.35, 1.2] }, FRONT = 10.2;

/* the years the estate is known in; the lake's moments go further both ways (atlas.json: "stands") */
const ESTATE = flat.meta.years;
/* how far round the estate the streets have to stand before its filling goes, and from how far down them the estate no longer shows */
const GIVES = 230, AWAY = 260, NEAR = 380, TOWN = 620, IN = 55, STAIR3 = [-38.9, -7.9];                                          // (NEAR: from how far off the estate's outside is fetched, half a minute's walk before it is drawn, once the street he is on stands; IN: its galleries, its stair and the balconies, which show from the yard and from above alone; set down across the city he does without all of them: they are half of what the page weighs; TOWN: from an upper floor of the city it shows as far as this, where the squares end; the sports school's pool deck had all of it fetched and drawn a kilometre off)

/* where the lift of tower CT1 is, whose door leads into the flat there */
const LIFT = placesOf('ha-noi').find(p => p.id === 'nang-huong').inside[0].door.filter((_, i) => i !== 1);

/** the estate, built into its group: the fifth floor and the view first, the rest once those stand */
function build({ scene, shared, ctx, renderer }) {
  const root = () => { let o = scene; while (o.parent) o = o.parent; return o; };
  const R = around({ hour: ctx.hour, own: true }); scene.add(R.root);
  for (const s of solids()) shared.solids.push(s);
  for (const [id, [x, y, z, r]] of Object.entries(DOTS)) ctx.hot.push({ id, pos: [x, y, z], r });
  let begun = false, met = false, rest = false, homes = false, deep = false, seenBy = null, eye = 1, asked = false, fetched = false, lift = false, date = null, gave = false, tall = false, plain = true, ahead3 = false, hour = ctx.hour, year = meta.years.start; const d = new THREE.Vector3(), was = new THREE.Vector3(1e6, 0, 0);
  const aloft = p => p.y > GROUND + 6 && Math.hypot(p.x, p.z) < TOWN, inside = p => aloft(p) || Math.hypot(p.x, p.z) < IN, shows = p => aloft(p) || Math.hypot(p.x, p.z) < AWAY + 20;
  const begin = p => { if (begun) return; begun = true; R.ready(...(inside(p) ? ['fifth', 'far'] : ['far', 'pho']), ...(!aloft(p) && p.x > 14 ? ['pho'] : [])).then(() => { rest = true; }, () => {}); };      // (the street too, when that is where he sets out)
  return {
    /** the page keeps its cover on until the first two sets stand, if he is anywhere near them (engine/world/app.js) */
    get waiting() { return !met || (shows(HERE) && !rest) || (inside(HERE) && !deep); },
    get share() { return met && shows(HERE) ? [rest ? 6 : 0, 6] : null; },
    round: R, settled: () => R.ready(),
    setHour(id) { if (id !== hour) fetched = lift = false; hour = id; R.setHour(id); },
    setYear(y) { y = Math.min(ESTATE.to, Math.max(ESTATE.from, y)); if (y !== year) fetched = false; year = y; R.setYear(y); },
    setWhen(day) { if (day !== date) lift = false; date = day; },
    card,
    animate(dt, clock, cam) {
      film(renderer, !root().userData.look); R.dim(null); R.tick(dt, cam && cam.position);
      if (rest && !asked && cam && inside(cam.position)) { asked = true; R.ready('fifth').then(() => { deep = true; return R.ready('pho'); }).then(() => R.ready('home', 'lower')).then(() => STREETS.city().catch(() => R.ready('xe'))).catch(() => {}); }      // (its own few passers-by only where the city, with its traffic, cannot be had)
      if (rest && !homes && cam && Math.hypot(cam.position.x, cam.position.z) < 110) { homes = true; R.ready('home').catch(() => {}); }                                       // (507's balconies are seen from the street before the house)
      if (!cam) return; const p = cam.position; met = true; HERE.copy(p); if (!begun && (shows(p) || (Math.hypot(p.x, p.z) < NEAR && STREETS.whole(p.x, p.z)))) begin(p);
      // the city's streets stand round the estate, or round whoever is down in a street outside it: they show in place of its filling (whose own piece of Vạn Bảo lay over the street from z 161 to 170, up to four hands high); and from far down them the estate itself is left out
      const out = rest && (STREETS.stand(0, 0, GIVES) || (p.y < GROUND + 6 && Math.hypot(p.x, p.z) > 90 && STREETS.stand(p.x, p.z, 150))); if (out !== gave) { gave = out; R.show('far', 'ring', !out); } R.passing(!(out && STREETS.running())); const by = !(rest && standing.has('ngo-34')); if (by !== plain) { plain = by; R.show('far', 'beyond', plain); } if (standing.has('lotte') !== tall) { tall = !tall; R.tower(!tall); }
      const r = Math.hypot(p.x, p.z), street = p.y < GROUND + 6 && (p.x > 18 || p.x < -14 || r > 90); R.root.visible = aloft(p) || r < AWAY;
      R.seen('fifth', !street); R.seen('lower', !street); R.seen('home', !street || r < 75);                 // (from the street the block's outer walls are all there is of it: its galleries and its stair do not show)
      R.look(p); R.seen('pho', p.y < GROUND + 6 && !(p.x < -30 && p.z < 38));                                            // (the block itself stands between Vạn Bảo and whoever walks its galleries, and between it and the lanes behind)
      // near 507's gate its rooms are fetched ahead, so that the door opens on them
      const near = Math.abs(p.y - 1.5) < 1 && p.z > -9 && p.x > -0.5 && p.x < 2; if (rest && near && !fetched) { fetched = true; flat.ahead({ hour, year }); } else if (!near && p.y < -1.5) fetched = false;
      const over = STREETS.skyAt(p.x, p.z); if (over !== closed) { closed = over; const t = root(); if (t.userData.anew) t.userData.anew(); }
      const by3 = p.y < GROUND + 4 && Math.hypot(p.x - STAIR3[0], p.z - STAIR3[1]) < 22; if (by3 !== ahead3) { ahead3 = by3; if (by3) stair3.ahead({ hour }); }      // (the same at the third staircase of the block behind)
      // … and those of the flat at Nàng Hương once he is in the passage to its lift
      const up = Math.hypot(p.x - LIFT[0], p.z - LIFT[1]) < 9 && p.y > GROUND + 2; if (up && !lift) { lift = true; nangHuong.ahead({ hour, when: date }); } else if (!up) lift = false;
      cam.getWorldDirection(d); const low = p.y < GROUND + 5 && p.x > FRONT && p.x < 34 && Math.abs(p.z) < 60 ? 1 : 0, face = low * Math.max(0, -d.x) / (Math.hypot(d.x, d.z) || 1) * Math.max(0, 1 - Math.max(0, Math.abs(p.z + 3) - 12) / 14), own = eyesAt(p), town = STREETS.eyeAt(p, d); let k = ownEye(p, d) || (own && openness(own, p, d)) || (town && town * (1 + 0.55 * face)) || openness(R.eyes, p, d) * (!low || hour === 'toi' ? 1 : p.x < 18.5 && p.z > -13.8 && p.z < 5.75 ? 0.45 : 0.62); if (!k) return;                // (own: a building he stands in, whose light says how far an eye opens there)
      const jump = was.distanceToSquared(p) > 0.6 || R.eyes !== seenBy; seenBy = R.eyes;                              // (put down elsewhere, or another hour's light: seen as it is at once)
      const w = 1 - Math.exp(-dt * 2.0), b = white(hour, p.y, k, low), sh = DIM[hour] || [0, 1]; SIGHT.value.set(jump ? low * sh[0] : SIGHT.value.x + (low * sh[0] - SIGHT.value.x) * w, sh[1]); eye = jump ? k : eye * Math.pow(k / eye, w); if (jump) WHITE.value.set(...b); else WHITE.value.lerp({ x: b[0], y: b[1], z: b[2] }, w); was.copy(p); renderer.toneMappingExposure = eye;
      const top = root(); if (top.userData.openSky) top.userData.openSky(skyFor(hour, eye));
    },
  };
}

/* Nothing here is lit by the engine's lamps: this is the sky, and the hours' names. closed: under a sky without sun (bo-ho/days.js: weather) */
let closed = null;
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#e9e6e0', '#d8d2c8', '#a89c8c', '#ffffff'], env: 0.5, exposure: 0.3, lamps: {} };
const light = {
  sun: sunDir('chieu'), outdoor: true, shadow: { center: [0, 0, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4, back: 2, follow: 1e9 }, lamps: {},
  at: id => (closed && CLOSED[id] ? { ...light.hours[id], ...CLOSED[id] } : null),
  hours: { sang: { ...none, dir: sunDir('sang'), ...SKY.sang }, chieu: { ...none, dir: sunDir('chieu'), ...SKY.chieu }, toi: { ...none, dir: sunDir('toi'), ...SKY.toi } },
};

export default {
  meta,
  far: 2400, walkFar: 2400,
  light,
  data: '../world/ha-noi/',
  sites: [
    { id: 'van-bao', name: 'Khu tập thể 32 Vạn Bảo', at: [0, 0], reach: 1e5, build, walk: { area: AREA, floor, speed: 1.6, tapRange: 26, nameAt } },
    { id: 'pho', name: 'Đường phố Hà Nội', at: [0, 0], reach: 1e5, build: STREETS.build },
    ...BUILDINGS.map(b => (b.states ? asPlot({ ...b, sees: sees(b.id) }, STREETS.city, filesOf('ha-noi')) : asSite(b, STREETS.city, filesOf('ha-noi')))),                  // (states: a piece of the city that stood otherwise in other years)
    ...QUARTERS.map(q => asQuarter(q, STREETS.city, filesOf('ha-noi'))),
  ],
  /** set down on a street, its files come first of all; in the estate his own house does, the streets after it */
  first: to => { const f = to && to.spots && to.spots[0] && to.spots[0].foot; return f && Math.hypot(f[0], f[1]) > IN ? STREETS.files() : []; },
  zones: STREETS.zones,
  interiors: placesOf('ha-noi').flatMap(p => (p.inside || []).filter(i => i.door && SCENES[i.scene]).map(i => ({
    id: i.scene, place: SCENES[i.scene], door: i.door, gate: i.gate, out: i.out, name: i.name, from: i.from, to: i.to, of: p.id }))),
  /* no tile is drawn here; the engine still asks for the two materials */
  paving: () => ({ road: new THREE.MeshStandardMaterial({ color: '#77777a' }), walk: new THREE.MeshStandardMaterial({ color: '#b8b2a6' }) }),
  music: null,
  start: { route: null, hour: 'chieu' },
};
