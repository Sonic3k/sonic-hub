/* Hà Nội as a world (engine/world), walked on foot only: the housing estate at 32 Vạn Bảo, where the family's flat 507
   is, and the stretch of Vạn Bảo before it, as they stood in June 2013.
     · one site: the estate (round.js: shapes and light made beforehand, fetched set by set as he comes near them), with
       the ground he may walk on (walk.js: five galleries, the stair, the yard, the lane, the street);
     · one door: 507's gate at the south end of the fifth floor's gallery, which leads into the flat (places/van-bao-507).
       Behind it the flat brings its own rooms and borrows the gallery and the view from here.
   No tile of a map lies round it: everything that shows from these floors is in the sets, out to the skyline.
   What rests on what, and what is guessed: places/van-bao-507/EVIDENCE.md, README "ha-noi". */
import * as THREE from 'three';
import meta from './meta.js';
import { film, WHITE } from '../../engine/glow.js';
import { placesOf } from '../../engine/atlas.js';
import { around, openness } from './round.js';
import { AREA, floor, solids } from './walk.js';
import { DOTS, card } from './cards.js';
import flat from '../van-bao-507/place.js';
import { SKY, sunDir, skyFor } from './sky.js';

/* the scenes an inside of this region may be: an ordinary place each (README: "What a place is") */
const SCENES = { 'van-bao-507': flat };
/* how the camera balances its white on the galleries and the stair, where the evening's sun comes in, as the film's own did, taken over its views (3110): a little colder than the light on the fifth
   floor (1-3 s, 24-44 s), more so from the landing down (98-107 s, 139-143 s, 166-206 s). Down in the shade of yard and street it has nothing to balance */
const BALANCE = { chieu: { up: [0.97, 1, 1.08], down: [0.9, 1, 1.16] } }, PLAIN = [1, 1, 1];
const white = (hour, y) => { const b = y > -9.6 && BALANCE[hour]; if (!b) return PLAIN; const t = Math.max(0, Math.min(1, (y - 0.1) / 1.3)); return b.down.map((v, i) => v + (b.up[i] - v) * t); };

/** the estate, built into its group: the fifth floor and the view first, the rest once those stand */
function build({ scene, shared, ctx, renderer }) {
  const root = () => { let o = scene; while (o.parent) o = o.parent; return o; };
  const R = around({ hour: ctx.hour, names: ['fifth', 'far'], own: true }); scene.add(R.root);
  for (const s of solids()) shared.solids.push(s);
  for (const [id, [x, y, z, r]] of Object.entries(DOTS)) ctx.hot.push({ id, pos: [x, y, z], r });
  let rest = false, seenBy = null, eye = 1, asked = false, fetched = false, hour = ctx.hour, year = meta.years.start; const d = new THREE.Vector3(), was = new THREE.Vector3(1e6, 0, 0);
  R.ready('fifth', 'far').then(() => { rest = true; }, () => {});
  return {
    /** the page keeps its cover on until the first two sets stand (engine/world/app.js) */
    get waiting() { return !rest; },
    round: R, settled: () => R.ready(),
    setHour(id) { if (id !== hour) fetched = false; hour = id; R.setHour(id); },
    setYear(y) { if (y !== year) fetched = false; year = y; R.setYear(y); },
    card,
    animate(dt, clock, cam) {
      film(renderer, !root().userData.look); R.dim(null); R.tick(dt, cam && cam.position);
      if (rest && !asked) { asked = true; R.ready('home', 'lower').then(() => R.ready('xe')).catch(() => {}); }
      if (!cam) return; const p = cam.position;
      // near 507's gate its rooms are fetched ahead, so that the door opens on them
      const near = Math.abs(p.y - 1.5) < 1 && p.z > -9 && p.x > -0.5 && p.x < 2; if (rest && near && !fetched) { fetched = true; flat.ahead({ hour, year }); } else if (!near && p.y < -1.5) fetched = false;
      cam.getWorldDirection(d); const k = openness(R.eyes, p, d); if (!k) return;
      const jump = was.distanceToSquared(p) > 0.6 || R.eyes !== seenBy; seenBy = R.eyes;                              // (put down elsewhere, or another hour's light: seen as it is at once)
      const w = 1 - Math.exp(-dt * 2.0), b = white(hour, p.y); eye = jump ? k : eye * Math.pow(k / eye, w); if (jump) WHITE.value.set(...b); else WHITE.value.lerp({ x: b[0], y: b[1], z: b[2] }, w); was.copy(p); renderer.toneMappingExposure = eye;
      const top = root(); if (top.userData.openSky) top.userData.openSky(skyFor(hour, eye));
    },
  };
}

/* Nothing here is lit by the engine's lamps: this is the sky, and the hours' names. */
const none = { hemi: ['#ffffff', '#b8b0a0', 0.9], room: ['#e9e6e0', '#d8d2c8', '#a89c8c', '#ffffff'], env: 0.5, exposure: 0.3, lamps: {} };
const light = {
  sun: sunDir('chieu'), outdoor: true, shadow: { center: [0, 0, 0], left: -1, right: 1, top: 1, bottom: -1, near: 1, far: 4, back: 2, follow: 1e9 }, lamps: {},
  hours: { sang: { ...none, dir: sunDir('sang'), ...SKY.sang }, chieu: { ...none, dir: sunDir('chieu'), ...SKY.chieu }, toi: { ...none, dir: sunDir('toi'), ...SKY.toi } },
};

export default {
  meta,
  far: 1400,
  light,
  data: '../world/ha-noi/',
  sites: [{ id: 'van-bao', name: 'Khu tập thể 32 Vạn Bảo', at: [0, 0], reach: 5000, build, walk: { area: AREA, floor, speed: 1.6, tapRange: 26 } }],
  interiors: placesOf('ha-noi').flatMap(p => (p.inside || []).filter(i => i.door && SCENES[i.scene]).map(i => ({
    id: i.scene, place: SCENES[i.scene], door: i.door, gate: i.gate, out: i.out, name: i.name, from: i.from, to: i.to, of: p.id }))),
  /* no tile is drawn here; the engine still asks for the two materials */
  paving: () => ({ road: new THREE.MeshStandardMaterial({ color: '#77777a' }), walk: new THREE.MeshStandardMaterial({ color: '#b8b2a6' }) }),
  music: null,
  start: { route: null, hour: 'chieu' },
};
