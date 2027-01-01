/* Runs a world: a stretch of country too wide to build at once. Its ground comes 500 m at a time as the eye moves
   (tiles.js); the places built by hand stand in it as sites (the hotel in El Segundo is one); a car follows a route
   through it (drive.js) and the eye rides in its cabin (camry.js) or just above its bonnet's line, with the music he
   kept for driving on the screen in the middle (headunit.js). See claude/chuan-dung-the-gioi-3d.md for the rules this
   keeps: nothing wider than a house is built at load, and what a frame may cost is checked (places/<world>/checks.mjs).

   A world is an object:
     meta      { id, title, sub, hours: [{ id, label }] … }
     light     as a place's (engine/light.js)
     data      the folder its data/world.py wrote, relative to the page: index.json, routes.json, tiles/
     sites     [{ id, at: [x, z], reach: metres beyond which it is not drawn, build({ scene, shared, ctx, renderer }) → live,
                  near?: { at: [x, z], reach, far: /names of the parts seen from afar/ } — the rest only shows within that reach,
                  name?, walk?: { area: [[x0, z0, x1, z1] or { rings, box }, …], floor? } — where he may go on foot round it (foot.js) }]
     interiors [{ id, place, door: [x, y, z], out: [x, z, heading°], name? }] — the doors that lead into a place and back (foot.js)
     paving()  → { road, walk }: the materials the tiles' streets and sidewalks wear
     layers    [{ id, from, to, off, add }] — what of the ground stood there on some dates only (layers.js)
     beyond?   { dir, reach?, air } — what stands farther off than the squares held: the city, the hills, the skylines (far.js)
     music     { api, prefer, fallback } for the head unit
     first?    (place he is set down at, or null) → addresses the page asks for at once, before anything is there to read them (engine/ahead.js)
     start     { route, hour } — the region's start: in the car at that route's beginning, when a car is his on the
               moment's date and the route's first place is of it; else on foot at the first place of it (README: Atlas).
               A world walked on foot only has no route (route: null, routes.json []): he starts on foot.

   A world is a region of the atlas (atlas/atlas.json: the region whose `page` is the world's id). Its places, their
   spots, their times, the insides behind their doors and his car come from there; one moment holds for the session
   (?at=: its DATE — whether a place, a door, a way of going is there is asked of that day; its year only draws the
   scenes and the page's paper), and the panel Đi đâu (panel.js) is the one way on, the same from every screen.
   How he goes is the atlas's `ways`: the engine has a driver per KIND (the walker for `foot`, drive.js with a model's
   body for `car`); a way of a kind with none is still his in the data and the panel says so (README: Atlas). */
import * as THREE from 'three';
import { plantTime, plantCover } from '../plants.js';
import { setAniso } from '../tex.js';
import { setupLight } from '../light.js';
import { setupLook, LOOKS, PLAIN } from '../look.js';
import { setupTiles, signalState, setYellows } from './tiles.js';
import { openWoods } from './woods.js';
import { GROWN, dressed } from '../plants.js';
import { setupFar } from './far.js';
import { makeLayers } from './layers.js';
import { setupDrive, readRoute } from './drive.js';
import { buildCarBody } from './carbody.js';
import { setupCabin } from './camry.js';
import { setupHeadUnit } from './headunit.js';
import { setupFoot } from './foot.js';
import { makeZones } from './zone.js';
import { makeTraffic, sightOf } from './traffic.js';
import { carBody, carKindAt } from './cars.js';
import { setupPanel } from './panel.js';
import { setupYears } from './years.js';
import { ATLAS, withBaked, walkRects, place as placeOf, placesOf, openAt, waysAt, wayOfKind, insideOpen, standable, headingToA, km, yearOf, yearsOf, firstDay, whenOf, atOf, dayForYear, startOf, sayWhen, stageAt, spotsAt, farOff, timeAt } from '../atlas.js';
import { TAP_MS, heldMs } from '../nav.js';
import { eraOf } from '../eras.js';
import { API as API_DEFAULT } from '../hub.js';
import { ahead, take } from '../ahead.js';

export function run(world) { requestAnimationFrame(() => setTimeout(() => start(world).catch(e => { fail(e); throw e; }), 20)); }
const $ = id => document.getElementById(id);
function fail(e) { const f = $('fail'); if (f) { f.classList.add('err'); f.style.display = 'flex'; const p = f.querySelector('small'); if (p) p.textContent = String(e && e.message || e); } }   // (.err: a failure, which stays; without it the notice is only the page being late, and goes when the page is ready — page.html)

async function start(world) {
  const meta = world.meta, canvas = $('scene');
  { const b = new URL(world.data, location.href).href, to = placeOf(new URLSearchParams(location.search).get('to')); if (to) $('soon-name').textContent = to.short || to.name; ahead(...['index.json', 'places.json', 'routes.json'].map(f => b + f), ...(world.first ? world.first(to) : [])); }      // (the line is not to lie idle while the machine makes its canvas ready, nor to carry these one after another)
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); } catch (e) { fail(e); throw e; }
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.autoClear = false;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
  setAniso(Math.min(8, renderer.capabilities.getMaxAnisotropy()));
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(70, 1, 0.5, world.far || 1500);
  const rig = new THREE.Group(); rig.rotation.order = 'YXZ'; scene.add(rig); rig.add(camera); camera.rotation.order = 'YXZ';
  const beams = new THREE.SpotLight('#fff3da', 0, 70, 0.62, 0.7, 1.4); beams.position.set(0, 0.75, -2.0); beams.target.position.set(0, -0.6, -30); rig.add(beams, beams.target);

  /* the data lies beside the site's pages (../world/<id>/ from /places/<id>); a page set up on its own (a preview) has it under itself */
  let base = null, index = null;
  for (const rel of [world.data, world.data.replace(/^(\.\.\/)+/, '')]) {
    const b = new URL(rel, location.href).href;
    try { const r = await take(b + 'index.json'); if (r.ok) { index = await r.json(); base = b; break; } } catch { /* try the next */ }
  }
  if (!index) throw new Error('index.json: not found');
  const woods = world.woods ? openWoods(base).catch(e => { console.warn('woods', e); return null; }) : null;          // (its trees, grown beforehand: asked for now, needed when the first square stands)
  setYellows(index.yellow);                                                       // (each signal's yellow, timed by the bake)
  // the spots the bake found for the places the atlas gives only a point (level 1): their kerb; he may walk on its piece of walk
  // (w41: none where the world's own piece of walk lies already: Emerald St, 14/12/2022, is a spot of the house on Anza and a place of its own, the same kerb)
  try { const r = await take(base + 'places.json'); if (r.ok) { const baked = await r.json(), own = world.sites.filter(s => /^walk-/.test(s.id) && s.walk && s.walk.area).flatMap(s => s.walk.area); withBaked(baked);
    for (const [id, b] of Object.entries(baked.places || {})) for (const sp of b.spots || []) if (sp.walk) { const area = walkRects(sp), p = placeOf(id); if (own.some(a => sp.foot[0] > a[0] - 1 && sp.foot[0] < a[2] + 1 && sp.foot[1] > a[1] - 1 && sp.foot[1] < a[3] + 1)) continue;
      world.sites.push({ id: 'walk-' + id + '-' + sp.id, name: (p ? p.short || p.name : id) + ' · ' + sp.name, at: sp.foot.slice(0, 2), reach: 0, kerb: true, build: () => ({}), walk: { area, floor: () => 0.12 } }); } } } catch { /* none baked */ }
  // (B3) an inside with no door of its own in the atlas, of a place whose kerb the bake found: the bake's door leads to its own page (foot.js `page`)
  world.interiors = [...(world.interiors || []).filter(i => !i.page), ...ATLAS.places.flatMap(p => (p.inside || []).filter(i => i.page && i.door).map(i => ({ id: i.scene, page: true, door: i.door, out: i.out, name: p.short || p.name, from: i.from, to: i.to, of: p.id })))];
  // (run 10; A2: a list of them) the walk zones, if the world has any (world/zones.json: the place's data/walkzone.py): out of doors
  // he walks anywhere in them. The list only — asked for where the place says it has one: a world without (Cebu) must not log a 404
  // — or a world that makes its own ground (streets built as he goes: places/ha-noi/streets.js) hands in the same thing ready made, `own`
  let zones = null; if (world.zones && world.zones.at) zones = world.zones; else if (world.zones) try { const r = await fetch(base + 'zones.json'); if (r.ok) zones = makeZones(await r.json(), f => fetch(base + f).then(q => { if (!q.ok) throw new Error('HTTP ' + q.status); return q.json(); })); } catch { /* none */ }
  // routes.json lists the routes; each is in a file of its own (routes/<id>.json), read when it is first taken
  /* the region of the atlas this world is, and the moment: one DATE for the session (?at= as Sonic Hub writes it, read
     in full: the region's own day), the year derived from it */
  const REG = ATLAS.regions.find(r => r.page === meta.id) || { id: meta.id, name: meta.title, short: meta.title, start: String(meta.years ? meta.years.start : 2019) };
  const YEARS = yearsOf(REG), Q = new URLSearchParams(location.search), askedAt = whenOf(Q.get('at'), meta.tz || 0);
  const nearestOf = (ys, y) => (ys.length ? ys.reduce((a, b) => (Math.abs(b - y) < Math.abs(a - y) ? b : a)) : y);
  // (a date in a year the region has nothing of: the nearest year it has, entered by setYear's rule)
  let when = askedAt ? (YEARS.length && !YEARS.includes(yearOf(askedAt.when)) ? dayForYear(nearestOf(YEARS, yearOf(askedAt.when)), null, REG.id) : askedAt.when) : (startOf(REG) || `${YEARS[0] || 2019}-07-01`);
  let here = null, hereSpot = null;
  const year = () => yearOf(when);
  /* the ways that are his on that date (the atlas's `ways`, foot always); a car: a way of kind `car` among them, its
     `model` the body from BODIES. A route is taken only by a way of its kind with a driver here (ROUTE_DRIVERS) */
  const waysNow = () => waysAt(REG.id, when), carWay = () => wayOfKind(REG.id, when, 'car');
  const carNow = () => !!carWay();
  const BODIES = { camry: buildCarBody };                                       // a car's model → its body (carbody.js); the cabin is camry.js's
  const ROUTE_DRIVERS = { car: true };                                         // the kinds of baked route the engine can drive (drive.js)
  // which places a route joins, and by what: routes.json says so once the baker writes it from the atlas; until then the atlas's own map.
  // Its kind (which way of going drives it): the baked file's `kind`, else a car's (the builder writes it later)
  const routes = new Map((await take(base + 'routes.json').then(r => r.json())).map(r => { const a = (ATLAS.routes || {})[r.id] || {};
    return [r.id, { id: r.id, name: r.name, from: r.frm, to: r.to, length: r.length, home: r.home, by: r.by, kind: r.kind || a.kind || 'car', fromPlace: r.fromPlace || a.from || null, toPlace: r.toPlace || a.to || null, toSpot: r.toSpot || a.spot || null, fromSpot: r.fromSpot || null, via: r.via || a.via || '', edge: r.edge || null }]; }));
  /** a spot of a place → the stall and where he stands, as a route's park ({ x, z, a, eye, at, y }) */
  const parkOf = (p, sp) => { if (!sp || !sp.car) return null; const [x, z, h, y] = sp.car; return { x, z, a: headingToA(h), y: y ?? -0.02, eye: [sp.foot[0], sp.foot[1]], at: [x, z] }; };
  const spotOf = (p, id) => (p && p.spots.find(s => s.id === id)) || null;
  const loaded = new Map();
  // a route the baker gave no stall (the hotel's, the garage's) ends like every other: at its spot's poses in the atlas
  const load = id => { if (!loaded.has(id)) loaded.set(id, fetch(base + 'routes/' + id + '.json').then(r => r.json()).then(readRoute).then(R => { const i = routes.get(id); if (!R.park && i) { const p = placeOf(i.toPlace); R.park = parkOf(p, spotOf(p, i.toSpot)); } return R; })); return loaded.get(id); };
  const ready = new Map();                                                     // the ones read already: taken at once
  /* a world walked on foot only (Cebu: no car, no route baked) has no start route: he stands at the region's first place of the moment */
  const startRoute = world.start && world.start.route && routes.has(world.start.route) ? world.start.route : null;
  await Promise.all([startRoute, ...[...routes.values()].filter(r => r.length < 4000).map(r => r.id)].filter(Boolean).map(id => load(id).then(r => ready.set(id, r))));

  /* ── the sites: the places built by hand, each in its own group ── */
  const lampMats = [], lampCache = new Map();
  const hourOf = h => { const hs = [...meta.hours].sort((a, b) => (a.from ?? 0) - (b.from ?? 0)); let pick = hs[hs.length - 1]; for (const x of hs) if (h >= (x.from ?? 0)) pick = x; return pick.id; };
  /* a moment's hour is the sun's where the region says so (meta.sun: { at: [lat, long], zone, low, dark }): twenty past five is broad day in July and night in December.
     w: the region's day and its wall clock, as his telephone showed it (zone: how far that is behind UTC on the day). The sun by the plain formula: right to half a degree */
  const hourFor = w => {
    const by = hourOf(w.hour), S = meta.sun; if (!S) return by; const R = Math.PI / 180, behind = 20 - +new Intl.DateTimeFormat('en-US', { timeZone: S.zone, hour: 'numeric', hourCycle: 'h23' }).format(new Date(w.when + 'T20:00Z')), t = Date.parse(w.when + 'T00:00Z') + (w.hour * 60 + (w.min || 0) + behind * 60) * 6e4, y = new Date(t).getUTCFullYear(), n = (t - Date.UTC(y, 0, 1)) / 864e5 + 1, B = 360 / 365 * (n - 81) * R;
    const dec = -23.44 * Math.cos(360 / 365 * (n + 10) * R) * R, turn = (((t % 864e5) / 6e4 + 4 * S.at[1] + 9.87 * Math.sin(2 * B) - 7.53 * Math.cos(B) - 1.5 * Math.sin(B) + 1440) % 1440) / 4 - 180, la = S.at[0] * R;
    const up = Math.asin(Math.sin(la) * Math.sin(dec) + Math.cos(la) * Math.cos(dec) * Math.cos(turn * R)) / R; return up < -4 ? S.dark : turn > 0 && up < 22 ? S.low : by === S.dark ? S.low : by;
  };
  let night = false; const hourId = { v: askedAt ? hourFor(askedAt) : (world.start && world.start.hour) || meta.hours[0].id };
  const grove = GROWN.woods = await woods;
  const sites = world.sites.map(s => {
    const group = new THREE.Group(); group.name = 'site ' + s.id; scene.add(group);
    const shared = { solids: [] };
    const ctx = {
      hot: [], spots: {}, clocks: [], hour: hourId.v, when: () => when, world: {},
      lampMat(c, k = 2, b = 0.9, day = 0) { const key = `${c}|${k}|${b}|${day}`; let m = lampCache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(b), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; lampCache.set(key, m); lampMats.push(m); } return m; },
    };
    const live = s.build({ scene: group, shared, ctx, renderer }) || {}; dressed(group);
    const fine = s.near ? group.children.filter(c => !s.near.far.test(c.name || '')) : [];   // what only shows from close by
    return { ...s, group, live, fine, shared, ctx };
  });
  /* a day whose weather was another than the hours' own (world.weather(date, hour) → { wet, by, sheen, sky } or null): its sky, and how wet the roads are (wet.js) */
  const weather = () => (world.weather ? world.weather(when, hourId.v) : null); let wet = null;
  const wetHere = () => { if (!wet) return 0; const B = wet.by; if (!B) return wet.wet; const x = eyeWorld.x; let k = 0; while (k + 1 < B.length && x > B[k + 1][0]) k++; const a = B[k], b = B[k + 1] || a; return wet.wet * (a[1] + (b[1] - a[1]) * Math.max(0, Math.min(1, (x - a[0]) / ((b[0] - a[0]) || 1)))); };   // (it did not rain alike everywhere)
  const light = setupLight(renderer, scene, world.weather ? { ...world.light, at: id => (world.weather(when, id) || {}).sky || null } : world.light);
  const layers = world.layers ? makeLayers(world.layers) : null;                // (the years' layers: what stood on some dates only)
  if (layers && zones && zones.unless) zones.unless((x, z) => layers.gone(x, z, when));
  const tiles = setupTiles(scene, { base: base + 'tiles/', index, layers, when, zoneTiles: zones ? zones.tileKeys : [], flat: world.flat, wet: !!world.weather, sparks: !!world.sparks, renderer, woods: grove, ...world.paving(), onError: (k, e) => console.warn('tile', k, e) });
  const far = world.beyond ? setupFar(scene, { base, beyond: { year: yearOf(when), ...world.beyond }, held: (i, j) => tiles.whole(i + '_' + j), small: Math.min(innerWidth, innerHeight) < 600 }) : null, gaze = new THREE.Vector3();   // (what stands beyond the squares held)
  const look = setupLook(renderer, scene, camera);                               // another way of drawing the same world (engine/look.js; README: Looks)

  /* (A3) the other cars, where the world's tiles hold its lanes (traffic.js drives them, fleet.js draws them). They keep clear of him:
     his car, moving or parked, and he on foot or on the scooter; and his own car keeps clear of them */
  const traffic = world.traffic ? makeTraffic({ tile: index.tile }) : null, T_ = { eye: null, fresh: 0, look: -1, foot: null };
  /** his car's way from here: [[x, z, heading, metres ahead of its middle], …] */
  function hisWay() {
    const R = drive.route; if (!R || !running || st.phase !== 'driving') return []; const out = [], most = sightOf(st.v), nx = -Math.sin(st.heading), nz = Math.cos(st.heading); let i = 0, j = R.n - 1; while (i < j) { const m = (i + j) >> 1; if (R.s[m] < st.s) i = m + 1; else j = m; }
    for (let d = 0, k = i; k < R.n; k++) { d = R.s[k] - st.s; if (d > most) break; if (out.length && d - out[out.length - 1][3] < (d > 60 ? 1.5 : 1)) continue; const off = st.lat * Math.max(0, 1 - d / 30); out.push([R.x[k] + Math.cos(R.hd[k]) * 1.3875 + nx * off, R.z[k] + Math.sin(R.hd[k]) * 1.3875 + nz * off, R.hd[k], d]); }
    return out;
  }
  function others(dt) {
    if (clock - T_.look > 0.4 || T_.look > clock) { T_.look = clock; const now = new Set(); T_.came = new Set(); for (const [key, i, j, tr, tx] of tiles.lanes()) { now.add(key); if (!traffic.has(key)) { traffic.addTile(key, i, j, tr); traffic.addLaps(key, tx); T_.came.add(key); } } for (const key of traffic.keys()) if (!now.has(key)) traffic.dropTile(key); } else T_.came = null;
    const jumped = !T_.eye || Math.hypot(eyeWorld.x - T_.eye[0], eyeWorld.z - T_.eye[1]) > 60; T_.eye = [eyeWorld.x, eyeWorld.z]; if (jumped) T_.fresh = clock;
    const cam = walker.mode === 'foot' ? walker.cam : camera, half = Math.atan(Math.tan(cam.fov * Math.PI / 360) * cam.aspect) + 0.2, dl = Math.hypot(dirWorld.x, dirWorld.z) || 1, him = [], way = walker.mode ? [] : hisWay();
    if (!walker.mode) him.push({ x: st.x, z: st.z, y: st.y, a: st.heading, v: st.v, half: 2.42, wide: 1.83, parked: st.phase === 'parked', drives: running && st.auto && st.phase === 'driving' && !st.waiting, behind: input.lead ? input.lead.id : 0, ahead: way.filter(p => p[3] > 2 && p[3] < Math.min(st.v * 5 + 6, (st.room ?? 1e9) + 1)).map(p => [p[0], p[1], Math.max(0, p[3] - 2.42) / Math.max(1.5, st.v)]) });
    else {
      if (myCar.visible) him.push({ x: myCar.position.x, z: myCar.position.z, y: myCar.position.y, a: -myCar.rotation.y, v: 0, half: 2.42, wide: 1.83, parked: true });
      const f = walker.state(); if (f) { const w = T_.foot, vx = w && dt > 0 ? (f.x - w[0]) / dt : 0, vz = w && dt > 0 ? (f.z - w[1]) / dt : 0, v = Math.hypot(vx, vz); T_.foot = [f.x, f.z]; him.push({ x: f.x, z: f.z, y: f.feet, a: Math.atan2(vz, vx), v: v < 14 ? v : 0, half: 0.3, wide: 0.6, foot: true, ahead: v > 0.3 && v < 14 ? [0.5, 1, 1.5, 2].map(t => [f.x + vx * t, f.z + vz * t, t]) : [] }); }
    }
    traffic.step(dt, clock, { him, eye: { x: eyeWorld.x, z: eyeWorld.z, dx: dirWorld.x / dl, dz: dirWorld.z / dl, cos: over || free ? -2 : Math.cos(Math.min(Math.PI, half)) }, hour: hourId.v, came: clock - T_.fresh < 15 ? T_.came : null }, jumped);
    input.lead = way.length ? traffic.aheadOf(way, st.v, 2.42, 1.83, st.y) : null;
    tiles.fleet.drive(traffic.cars, eyeWorld, night, clock);
  }

  /* ── the car, its cabin, the screen ── */
  const drive = setupDrive(), st = drive.state;
  const unit = setupHeadUnit({ api: API_DEFAULT, prefer: [], fallback: { key: '', title: '', tracks: [] }, ...world.music, el: $('unit'), onGo: () => panel.open(true, 'near'), onOpen: () => { woke = performance.now(); } });   // (a world with no car has no music of its own: the screen is never shown)
  const cabin = setupCabin({ screen: unit.texture });
  let view = 'cabin', running = false, clock = 0, paused = false, woke = performance.now();
  const input = { gas: 0, brake: 0, steer: 0 }, keys = new Set();
  const eyeWorld = new THREE.Vector3(), dirWorld = new THREE.Vector3(), sunCar = new THREE.Vector3();
  const proxy = { position: eyeWorld, getWorldDirection: v => v.copy(dirWorld), aspect: 1, fov: 70, far: 1400, updateProjectionMatrix() {} };

  function takeRoute(id, go) {
    if (!routes.has(id)) return Promise.resolve();
    if (!ready.has(id)) return load(id).then(r => { ready.set(id, r); return takeRoute(id, go); });
    const r = ready.get(id);
    if (walker.mode) { const was = walker.mode; walker.off(); if (was === 'inside') worldHour(); myCar.visible = false; setView('cabin'); }   // a route is taken at the wheel
    drive.setRoute(r); $('arrive').classList.remove('on'); arrivedAt = 0; told = false; pose(0); setAuto(true); T_.eye = null;   // (T_.eye: the other cars are put on the streets anew, behind the black, clear of where his drive begins)
    here = routes.get(id).fromPlace; hereSpot = routes.get(id).fromSpot || null;
    if (go) { running = true; drive.go(); here = null; }
    hud(true); panel.refresh(); return Promise.resolve();
  }
  function setAuto(v) { drive.setAuto(v); document.documentElement.classList.toggle('manual', !v); $('b-auto').setAttribute('aria-pressed', v); $('b-auto').querySelector('b').textContent = v ? 'Tự lái' : 'Cầm lái'; input.gas = input.brake = input.steer = 0; }
  /* ── standing beside the car, once a route is driven: the page fades, the car stands parked (no parking is
     driven: he asked for that, 27/11/2026), he stands by it looking at it; a tap on it and he is back at the wheel ── */
  const carModel = ((ATLAS.ways || []).find(w => w.kind === 'car' && (w.times || []).some(t => !t.regions || t.regions.includes(REG.id))) || {}).model;
  const myCar = (BODIES[carModel] || buildCarBody)(); myCar.visible = false; scene.add(myCar);   // (one car body a page: a second model would swap it here)
  /* the black between two places: it comes down, the scene is set behind it, and it lifts when every square within
     LIFT_NEAR metres of him is built — never on ground that is still coming (a jump may be kilometres: streaming blocked
     behind a fade, as a level load is; the squares further off come a frame apiece after it, as they do when he drives).
     0.42 s at the least, as before; LIFT_MAX at the most, so a square that fails to come never keeps him in the dark; a
     black that lasts says it is on its way (page.html: #fade.on span). Where nothing of the world streams it lifts by the
     clock: with the page's frames stopped (the tools), inside a place, on foot with the panel open. */
  const LIFT_MIN = 420, LIFT_MAX = 6000, LIFT_NEAR = 150;
  /** is he in the dark about something: a site near him, or the place behind the door, may say it is still fetching its shapes and its light (live.waiting) */
  const waitedFor = () => (walker.mode === 'inside' ? !!walker.waiting : sites.some(s => s.live.waiting && Math.hypot(eyeWorld.x - s.at[0], eyeWorld.z - s.at[1]) < s.reach));
  /** … or he could stand there, but the picture is not whole: what is laid over the ground is still to come (live.due: a city's trees, its traffic, the shapes near by). The page keeps him in the dark for that too, DUE at the most: a street
      shown bare that has its trees two seconds later is two pictures, one after the other */
  const DUE = 12000, dueYet = () => walker.mode !== 'inside' && sites.some(s => s.live.due);
  /** how far it has come, 0 to 1 (live.share: [so much, of so much]) */
  const shareOf = () => { let a = 0, b = 0; for (const s of sites) { const q = s.live.share; if (q) { a += q[0]; b += q[1]; } if (s.live.waiting) b += 1; } return b ? a / b : 0; };
  let lifting = null;                                                            // { t: when the scene was set behind the black, min, then } while it waits to lift
  function liftFade(inFrame) {                                                    // (inFrame: called by a frame that has just stepped — only then is the eye where he now is)
    if (!lifting || cutting) return;                                              // (cutting: the black stays down till the next page is there)
    const t = performance.now() - lifting.t;
    if (t < lifting.min) return;
    if ((waitedFor() || dueYet()) && t < LIFT_MAX && !paused && !document.hidden) return;        // (what stands there is still being fetched: a site's or an inside's `waiting`, a site's `due`)
    const still = paused || document.hidden || walker.mode === 'inside' || (panel.state.open && walker.mode);
    if (still || t >= LIFT_MAX || (inFrame === true && tiles.settledWithin(eyeWorld.x, eyeWorld.z, LIFT_NEAR) && (!zones || walker.mode !== 'foot' || zones.ready(eyeWorld.x, eyeWorld.z)))) { const then = lifting.then; lifting = null; $('fade').classList.remove('on'); if (then) then(); }
  }
  /** fadeThen(fn, { down, min, then }): the black comes down (down ms), fn sets the scene, the black lifts (min ms at the least) and then() runs */
  function fadeThen(fn, { down = 600, min = LIFT_MIN, then } = {}) {
    const f = $('fade'); f.classList.add('on');
    setTimeout(() => { fn(); renderer.shadowMap.needsUpdate = true; lifting = { t: performance.now(), min, then }; for (const ms of [min, LIFT_MAX]) setTimeout(liftFade, ms + 4); }, down);   // (by the clock too: its end does not wait for a frame)
  }
  /* on foot round a site that lets him walk, and through its doors into a place and back (foot.js): one walker for the page */
  const walker = setupFoot({
    renderer, canvas, scene, sites, interiors: world.interiors || [], car: myCar, el: $, hours: meta.hours, zone: zones, solids: tiles.solids, far: world.walkFar,
    nameOf: s => { const p = placesOf(REG.id).find(q => q.site === s.id) || placesOf(REG.id).find(q => q.spots.some(k => s.walk.area.some(a => Array.isArray(a) && k.foot[0] >= a[0] && k.foot[0] <= a[2] && k.foot[1] >= a[1] && k.foot[1] <= a[3]))); return p ? p.short : null; },   /* (A2e: the atlas's name for the place a site belongs to) */
    scooter: () => wayOfKind(REG.id, when, 'scooter'), others: traffic ? (x, z) => traffic.cars.filter(c => Math.hypot(c.x - x, c.z - z) < 16) : null,
    hour: () => hourId.v, year: () => year(), when: () => when, doorOpen: it => insideOpen(it, when), fade: fadeThen, getIn: () => getIn(), worldHour: () => worldHour(), toPage: it => cutTo(panel.insidePage(it.id), it.of),
    onMode(m) { if (m === 'inside') { $('arrive').classList.remove('on'); here = (walker.it && walker.it.of) || here; pressHour(walker.ownHour); } setView(m); woke = performance.now(); panel.refresh(); },
  });
  function carAt(x, z, a, y = -0.02) { myCar.position.set(x, y, z); myCar.rotation.set(0, -a, 0); myCar.visible = true; }
  function toFoot(P) {
    carAt(P.x, P.z, P.a, P.y ?? -0.02);   // (y: the ground where it stands, when that is not the street's)
    walker.stand(P); T_.eye = null;       // (the black is down: the other cars are put on the streets anew round where it stands. Whoever had come behind him to the kerb stood behind his empty car for as long as he was there)
  }
  /** back at the wheel of the car where it stands: still on the route it came by if it stands at that route's end,
      else parked with no route — and the panel open on the places to go to */
  function getIn() {
    if (walker.mode !== 'foot' || walker.swapping || !myCar.visible) return;
    fadeThen(() => {
      walker.off(); $('arrive').classList.remove('on');
      const p = myCar.position, a = -myCar.rotation.y, onRoute = drive.route && Math.hypot(st.x - p.x, st.z - p.z) < 1 && Math.abs(st.y - p.y) < 0.5;
      if (!onRoute) { drive.park(p.x, p.z, a, p.y); running = false; }
      myCar.visible = false; setView('cabin'); pose(0); hud(true); panel.open(true, 'near');
    });
  }
  /** out of the car where it stands: beside it, at the spot's own place when the car stands at a spot of the place he is at */
  function getOut() {
    if (walker.mode || !carNow() || (drive.route && st.phase === 'driving' && st.v > 0.3)) return;
    fadeThen(() => {
      running = false; const P = { x: st.x, z: st.z, a: st.heading, y: st.y };
      const p = placeOf(here), sp = p && p.spots.find(s => s.car && Math.hypot(s.car[0] - P.x, s.car[1] - P.z) < 15);
      if (sp) { carAt(P.x, P.z, P.a, P.y); walker.standAt(sp.foot[0], sp.foot[1], sp.foot[2], -6, spotY(sp)); T_.eye = null; }
      else { const rx = -Math.sin(P.a), rz = Math.cos(P.a); toFoot({ ...P, eye: [P.x + rx * 3.2 - Math.cos(P.a) * 2, P.z + rz * 3.2 - Math.sin(P.a) * 2], at: [P.x, P.z] }); }
      if (drive.route && st.phase !== 'arrived') drive.park(P.x, P.z, P.a, P.y);
      hud(true);
    });
  }

  /* ── going somewhere (the panel, the address, the tools): straight there, or by a baked route from where he is ── */
  /** the spot to stand at, of those that are there then: the one asked for, else the one the time that holds then names, else on a date without a car the first one he walked to, else the first */
  const pickSpot = (p, id) => { const l = spotsAt(p, when), of = q => l.find(s => s.id === q); return of(id) || of((p && stageAt(p, when) || {}).spot) || of((p && timeAt(p, when) || {}).spot) || (!carNow() && l.find(s => !s.car)) || l[0] || p.spots[0]; };
  /** (A2) which floor a spot is on: its car's (a structure's third, the ground otherwise), or its own (a basement, on foot) */
  const spotY = sp => (sp.car && sp.car[3]) || sp.foot[3] || 0;
  /** he stands at a place's spot at once (inside a fade, or at the start): on foot, the car beside him when the moment has one */
  function standAt(p, spotId, by) {
    const sp = pickSpot(p, spotId);
    if (walker.mode) { const was = walker.mode; walker.off(); if (was === 'inside') worldHour(); }
    running = false; arrivedAt = 0; told = true; $('arrive').classList.remove('on'); closeMarks();
    const cs = carNow() && by !== 'foot' ? (sp.car ? sp : p.spots.find(s => s.car)) : null;
    if (cs) { const P = parkOf(p, cs); carAt(P.x, P.z, P.a, P.y); drive.park(P.x, P.z, P.a, P.y); }
    else { myCar.visible = false; drive.park(sp.foot[0], sp.foot[1], headingToA(sp.foot[2]), 0); }
    here = p.id; hereSpot = sp.id; walker.standAt(sp.foot[0], sp.foot[1], sp.foot[2], -6, spotY(sp)); T_.eye = null;
    pose(0); hud(true); panel.refresh(); writeAt();
  }
  /** goTo(placeId, { spot, by: 'now' | 'drive', via, kind, when, year }) — now: the page fades and he stands there; drive:
      the route from where he is (resolves when it has begun). With a date (or a year), the moment turns to it first. */
  function goTo(id, o = {}) {
    const p = placeOf(id); if (!p || p.region !== REG.id || !standable(p)) return Promise.resolve(false);
    if (o.by === 'drive') {
      const r = routesTo(id).find(x => (!o.spot || x.spot === o.spot) && (!o.via || x.via === o.via) && (!o.kind || x.kind === o.kind)); if (!r) return Promise.resolve(false);
      return driveRoute(r.id).then(() => true);
    }
    return new Promise(done => fadeThen(() => { here = p.id; if (o.when) setWhen(o.when, true); else if (o.year != null && o.year !== year()) setYear(o.year, true); standAt(p, o.spot, o.foot ? 'foot' : null); if (o.hour) { setHour(o.hour); writeAt(); } done(true); }));
  }
  /** down in a street that was looked up by its name (the region's `zones.find`): the page fades and he stands there, at none of its places */
  function goStreet(s) {
    return new Promise(done => fadeThen(() => {
      if (walker.mode) { const was = walker.mode; walker.off(); if (was === 'inside') worldHour(); } running = false; closeMarks(); myCar.visible = false; here = null; hereSpot = null;
      walker.standAt(s.foot[0], s.foot[1], s.foot[2], -2); pose(0); hud(true); panel.refresh(); writeAt(); done(true);
    }));
  }
  /** the baked routes from where he is to a place: [{ id, kind, spot, via, length }] — a route only when a way of its kind
      is his on the date and the engine drives that kind (none: no such way then, or no route from here) */
  function routesTo(id) {
    if (!here) return [];
    const kinds = new Set(waysNow().map(w => w.kind));
    if (farOff(placeOf(id)) && !(pagesOK && openAt(placeOf(id), when))) return [];   // (a far place: on the days he was there, and where its scene's page can be reached)
    return [...routes.values()].filter(r => r.fromPlace === here && r.toPlace === id && kinds.has(r.kind) && ROUTE_DRIVERS[r.kind]).map(r => ({ id: r.id, kind: r.kind, spot: r.toSpot, via: r.via, length: r.length }));
  }
  function driveRoute(id) { return new Promise(done => fadeThen(() => { takeRoute(id, true).then(done); })); }
  /* ── a place outside the ground (atlas `far`): the drive there leaves by the road that goes on to it, and before the ground ends the
     page changes to the place's own scene, at this moment, the car still moving; from there the way home begins where the ground does
     (?from=): what lies between is not drawn (his words of 25/11/2026). A door with a page of its own is the same change ── */
  let cutting = false, coming = false;                                          // (coming: he is on his way in from outside, and drives on once the ground is there)
  const BLACK = 0.6;                                                              // s: the black is down by then (page.html #fade)
  let leaveBy = null;                                                               // (a tool's: told where the page would go, which then stays: __world.leaveBy)
  /** the black comes down and the next page opens behind it; back in the browser finds him where he set out: at `back`, a place of this ground */
  function cutTo(href, back) {
    if (cutting || !href || !pagesOK) return Promise.resolve(false);
    cutting = true; told = true; closeMarks(); $('fade').classList.add('on');
    const t0 = performance.now(), down = () => +getComputedStyle($('fade')).opacity > 0.98;      // (where frames are slow the black is not down at its hour, and the page changed with the road in full view: it waits for the black, no longer than 3 s)
    return new Promise(done => setTimeout(function go() {
      if (!down() && performance.now() - t0 < 3000) { setTimeout(go, 50); return; }
      try { const u = new URL(location.href); u.searchParams.delete('from'); if (back) u.searchParams.set('to', back); history.replaceState(null, '', u); } catch { /* the address stays as it was */ }
      if (leaveBy) { cutting = false; $('fade').classList.remove('on'); leaveBy(href); } else location.assign(href);
      done(true);
    }, BLACK * 1000));
  }
  const outOfHere = () => { const r = routes.get(drive.route.id); return cutTo(panel.pageOf(r.toPlace), r.fromPlace); };
  addEventListener('pageshow', e => { if (e.persisted && cutting) location.reload(); });

  /* ── the moment: which places are of it, which ways are his, which doors are there; its year, the page's paper ── */
  /** setWhen(date): the moment moves to that day. Inside, a door not there then lets him out; a car not his then leaves
      him on foot where he is; a car his then (and none before) stands at the spot of the place he is at */
  function setWhen(d, quiet) {
    d = firstDay(d); if (d === when && !quiet) { panel.refresh(); return; }
    const hadCar = myCar.visible; when = d; document.documentElement.dataset.era = eraOf(year()).key; title();
    for (const s of sites) { if (s.live.setYear) s.live.setYear(year(), when); if (s.live.setWhen) s.live.setWhen(when); }             // (a site may show another year's face: a tower not yet built; or another day's: a feast, a street of flowers)
    tiles.setWhen(when); if (far) far.setYear(yearOf(when)); walker.afresh(); if (world.weather && walker.mode !== 'inside' && weather() !== wet) worldHour();
    if (walker.mode === 'inside') {                                              // an inside whose door is not there then lets him out
      const it = walker.it; if (it && !insideOpen(it, when)) walker.leave(); else walker.setWhen(when);
    } else if (!carNow()) {                                                       // no car his then: on foot where he is
      if (!walker.mode) {
        if (quiet) myCar.visible = false;
        else { const p = placeOf(here) || nearestPlace(); fadeThen(() => standAt(p, null, 'foot')); }
      } else if (hadCar) { const f = walker.state(); myCar.visible = false; walker.standAt(f.x, f.z, f.heading, -6, f.level); }
    } else if (walker.mode === 'foot' && !myCar.visible) {                        // a car his then: it stands at the spot of the place he is at
      const p = placeOf(here), sp = p && p.spots.find(s => s.car);
      if (sp) { const P = parkOf(p, sp), f = walker.state(); carAt(P.x, P.z, P.a, P.y); drive.park(P.x, P.z, P.a, P.y); walker.standAt(f.x, f.z, f.heading, -6, f.level); }
    }
    renderer.shadowMap.needsUpdate = true; hud(true); panel.refresh(); years.refresh(); writeAt();
  }
  /** setYear(y): the coarse way — to a date in that year (the region's years only, the nearest): the first day in it on
      which the place he is at has a time; else the first day in it on which any place of the region has one; else 1 July */
  function setYear(y, quiet) {
    y = nearestOf(YEARS, +y); if (y === year() && !quiet) { panel.refresh(); return; }
    setWhen(dayForYear(y, here, REG.id), quiet);
  }
  function nearestPlace() { const e = [eyeWorld.x, eyeWorld.z]; let best = null, bd = 1e18; for (const p of placesOf(REG.id)) if (standable(p)) { const d = Math.hypot(p.spots[0].foot[0] - e[0], p.spots[0].foot[1] - e[1]); if (d < bd) { bd = d; best = p; } } return best; }
  /** the moment as Sonic Hub writes it (Vietnam's wall-clock): the date of the session (or the one given), at the
      clock asked for while its hour holds, else at the world's hour (sáng 9:00, chiều 18:00, tối 21:00 there) */
  function moment(d = when) {
    d = firstDay(d);
    if (askedAt && hourFor(askedAt) === hourId.v) return atOf(d, askedAt.hour, askedAt.min, meta.tz || 0);
    let h = { sang: 9, chieu: 18, toi: 21 }[hourId.v] ?? 12; while (meta.sun && h > 12 && h < 20 && hourFor({ when: d, hour: h, min: 0 }) !== hourId.v) h--;   // (a winter's late afternoon ends before six)
    return atOf(d, h, 0, meta.tz || 0);
  }
  /** the page's own title says the moment he is in, to the month ("South Bay · 4/2019") */
  function title() { const h = document.querySelector('#name h1'), t = `${REG.short || meta.title} · ${sayWhen(when.slice(0, 7))}`; if (h) h.textContent = t; document.title = t; subLine(); }
  /** under the title: the address of the spot he was put at, if it has its own, else of the place he is at, else the region's name */
  function subLine() { const sub = document.querySelector('#name p'), p = placeOf(here), sp = p && (p.spots || []).find(s => s.id === hereSpot), t = p ? (sp && sp.address) || p.address : REG.name; if (sub && sub.textContent !== t) sub.textContent = t; }
  /** the address keeps the moment, and the place he stands at (a deep link: README "Addresses") */
  function writeAt() {
    try {
      const u = new URL(location.href); u.searchParams.set('at', moment());
      if (here && walker.mode === 'foot') u.searchParams.set('to', here); else u.searchParams.delete('to');
      if (walker.mode || !(drive.route && drive.route.rolling)) u.searchParams.delete('from');   // (while he is still on his way in, the address keeps it)
      u.searchParams.delete('spot'); u.searchParams.delete('by'); u.searchParams.delete('cho'); history.replaceState(null, '', u);
    } catch { /* the address stays as it was */ }
  }

  /* ── the years of the place he stands at (years.js): the page fades and he stands on the same spot in that year ── */
  const years = setupYears({ el: $('nam'), places: placesOf(REG.id), when: () => when, go: d => fadeThen(() => { setWhen(d, true); }) });
  /* ── the panel Đi đâu (panel.js) ── */
  const pagesOK = /^https?:$/.test(location.protocol) && /\/places\//.test(location.pathname);   // (a preview shut in a frame reaches no other page)
  const panel = setupPanel({
    el: $('panel'), scrim: $('scrim'), regionId: REG.id, pagesOK,
    when: () => when, setWhen: d => setWhen(d), year, setYear: y => setYear(y), here: () => here, car: carNow, ways: waysNow, where: () => [eyeWorld.x, eyeWorld.z],
    skip: () => skip(), marks: () => openMarks(),
    driving: () => (drive.route && running && st.phase === 'driving' ? { place: routes.get(drive.route.id).toPlace, to: (placeOf(routes.get(drive.route.id).toPlace) || {}).short || drive.route.to.split(' · ')[0], left: drive.route.open ? null : drive.route.length - st.s } : null),
    routesTo, goNow: (id, spot, d) => goTo(id, { spot, when: d }), findStreet: zones && zones.find ? q => zones.find(q, [eyeWorld.x, eyeWorld.z]) : null, goStreet: s => goStreet(s),
    /* (a moment without a clock time keeps the part of the day he is in) */
    hourAt: at => { const w = whenOf(at, meta.tz || 0); return w ? w.hour + w.min / 60 : null; },
    goAt: (id, at) => { const w = whenOf(at, meta.tz || 0); return goTo(id, w ? { when: w.when, hour: hourFor(w) } : { when: at }); }, drive: id => driveRoute(id), moment,
    inside: () => (walker.mode === 'inside' && walker.it ? { of: walker.it.of } : null), leave: () => walker.leave(), spot: () => hereSpot,
    enter: id => { if (walker.mode === 'foot') return walker.enter(id); const p = placeOf(here); return p ? new Promise(done => fadeThen(() => { standAt(p, hereSpot); done(); })).then(() => walker.enter(id, true)) : null; },
    onOpen: v => { woke = performance.now(); $('b-where').setAttribute('aria-expanded', v); if (v) closeMarks(); },
    look: () => look.id,
  });
  function skip() {                                                              // straight there: the page fades and the car is at the end of its route
    const R = drive.route; if (!R || st.phase === 'arrived') return;
    if (R.open) return outOfHere();
    fadeThen(() => { if (drive.route !== R) return; running = true; st.s = R.length; st.v = 0; drive.update(1e-6, clock, input); pose(0); closeMarks(); if (R.park) { arrivedAt = clock; toFoot(R.park); arrived(true); } });   // (unless another route was taken meanwhile)
  }
  /* ── fast-forward while driving (like a video's "next 10 s"): the page fades briefly and the car is so far further along
     its lane, at the speed the drive's own profile has there, driving on by itself; or at a checkpoint of the route ── */
  function jumpTo(s, now) {
    const R = drive.route; if (!R || st.phase === 'arrived') return Promise.resolve(false);
    const go = () => { if (drive.route !== R) return; setAuto(true); drive.jump(s); running = true; pose(0); hud(true); };
    if (now) { go(); return Promise.resolve(true); }
    // (a checkpoint may be kilometres on: the car is set there behind the black and waits; it drives on when the black lifts, on ground that is built)
    return new Promise(done => fadeThen(() => { go(); running = false; }, { down: 260, min: 180, then: () => { if (drive.route === R && st.phase !== 'arrived') running = true; done(true); } }));
  }
  const checkpoints = () => { const R = drive.route; if (!R) return []; const end = placeOf((routes.get(R.id) || {}).toPlace); return drive.checkpoints().map(c => (c.end && end ? { ...c, name: end.short } : c)); };
  function openMarks() {
    const el = $('marks'), cs = checkpoints().filter(c => c.s > st.s + 5);
    el.innerHTML = cs.map(c => `<li><button type="button" data-s="${c.s}">${esc(c.name)}${c.end && drive.route.open ? '' : ` · ${km(c.s - st.s)}`}</button></li>`).join('') || '<li><small>Không còn mốc nào phía trước</small></li>';
    el.style.top = Math.round($('road').getBoundingClientRect().bottom + 6) + 'px';   // (under the line, however many rows it takes)
    el.hidden = false; $('b-marks').setAttribute('aria-expanded', 'true');
  }
  function closeMarks() { $('marks').hidden = true; $('b-marks').setAttribute('aria-expanded', 'false'); }
  function setView(v) { view = v; if (v === 'cabin' || v === 'road') $('b-view').querySelector('b').textContent = v === 'cabin' ? 'Trong xe' : 'Mặt đường'; document.documentElement.dataset.view = v; resize(); hud(true); }
  /** the small buttons under the street's name: what his hands can do just now (the words are fixed: Lên xe, Xuống xe, Ra ngoài) */
  function minis() {
    const atWheel = view === 'cabin' || view === 'road', R = drive.route, moving = R && running && st.phase === 'driving';
    $('f-car').hidden = !(view === 'foot' && myCar.visible); $('f-out').hidden = view !== 'inside';
    { const rd = walker.rideable(); $('f-ride').hidden = !(view === 'foot' && rd); if (rd) $('f-ride').textContent = rd.on ? 'Đi bộ' : rd.name || 'Scooter'; }   // (run 10: on and off the scooter, out in the walk zone with a scooter of his on the date)
    $('f-down').hidden = !(atWheel && carNow() && !(moving && st.v > 0.3) && !document.documentElement.classList.contains('intro'));
    $('b-ff').hidden = $('b-marks').hidden = !(atWheel && moving);
    if ($('b-ff').hidden) closeMarks();
  }
  function setHour(id) {
    if (!world.light.hours[id]) return;
    pressHour(id);
    if (walker.mode === 'inside') { walker.setHour(id); pressHour(walker.ownHour); woke = performance.now(); return; }   // inside a place the hour is the place's to show; the world takes it when he is back out
    worldHour();
  }
  /** the hour it is, on the buttons too (none, or one the world has not: it stays) */
  function pressHour(id) { if (!id || !world.light.hours[id]) return; hourId.v = id; for (const h of meta.hours) { const b = $('h-' + h.id); if (b) b.setAttribute('aria-pressed', h.id === id); } }
  /** the world's own lights, lamps and windows at the hour it is (also: the renderer made the world's again after a place had it) */
  function worldHour() {
    const id = hourId.v; light.setHour(id); const lit = light.lit(id);
    for (const m of lampMats) m.emissiveIntensity = lit ? m.userData.lamp.k : m.userData.lamp.day;
    for (const s of sites) if (s.live.setHour) s.live.setHour(id);
    walker.afresh();
    if (far) { const m = (weather() || {}).sky || world.light.hours[id]; far.setHour(id, m, m.dir || world.light.sun); }
    night = lit; tiles.setNight(lit); wet = weather(); tiles.setWet(wetHere(), wet && wet.sheen); cabin.setWet(wet ? wet.wet : 0); lamps();
    cabin.setEnv(scene.environment, scene.environmentIntensity);
    renderer.shadowMap.needsUpdate = true;
  }

  /** his headlamps: after dark, while he is at the wheel — a car he has left stands with its lights out (a world without a route has no car of his) */
  function lamps() { const v = night && routes.size && walker.mode !== 'foot' ? 80 * (1 - 0.4 * wetHere()) : 0; if (beams.intensity !== v) beams.intensity = v; }
  /** puts the eye where the car is (and the car where its route says) */
  function pose(dt) {
    lamps();
    rig.position.set(st.x, st.y, st.z); rig.rotation.set(st.pitch + st.grade, -Math.PI / 2 - st.heading, -st.roll);
    if (view === 'cabin') { const h = cabin.head(); camera.position.copy(h.eye); camera.rotation.set(h.pitch, -h.yaw, 0); }
    else { camera.position.set(0, 1.18, -1.9); camera.rotation.set(-0.07, 0, 0); }
    rig.updateMatrixWorld(true); camera.getWorldPosition(eyeWorld); camera.getWorldDirection(dirWorld);
    if (over) eyeWorld.set(over.x, 1.2, over.z);                                   // the ground is streamed round the place looked at
    if (walker.mode === 'foot') { eyeWorld.copy(walker.cam.position); walker.cam.getWorldDirection(dirWorld); }
    if (free) { eyeWorld.set(...free.eye); dirWorld.set(free.at[0] - free.eye[0], free.at[1] - free.eye[1], free.at[2] - free.eye[2]).normalize(); }
  }
  /* for the tools: the world drawn as a plan — from straight above a place, north up, so many metres across; with `cut`,
     only what lies below that height (trees and roofs hide the street from above) */
  let free = null; const freeCam = new THREE.PerspectiveCamera(55, 1, 0.3, Math.max(4000, world.far || 0));   // for the tools too: the world seen from any point towards any other
  let over = null; const topCam = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 3000), cutPlane = new THREE.Plane(new THREE.Vector3(0, -1, 0), 0);

  let dpr = Math.min(window.devicePixelRatio || 1, 2);
  function resize() {
    const w = canvas.clientWidth || innerWidth, h = canvas.clientHeight || innerHeight;
    renderer.setPixelRatio(dpr); renderer.setSize(w, h, false);
    camera.aspect = w / h; cabin.resize(camera.aspect);
    camera.fov = view === 'cabin' ? cabin.rig.fov : Math.min(92, Math.max(46, 2 * Math.atan(Math.tan(40 * Math.PI / 180) / camera.aspect) * 180 / Math.PI));
    camera.updateProjectionMatrix(); proxy.aspect = camera.aspect; proxy.fov = camera.fov; walker.resize(camera.aspect);
    document.documentElement.classList.toggle('upright', h > w * 1.15);
  }
  addEventListener('resize', resize);
  // how far down the top of the page is taken: --top the name, the hours and the looks; --head those and the street's line (page.html)
  { const root = document.documentElement, bottom = id => $(id).getBoundingClientRect().bottom, fit = () => { root.style.setProperty('--top', Math.round(bottom('top')) + 'px'); root.style.setProperty('--head', Math.round(Math.max(bottom('top'), bottom('road')) + 8) + 'px'); };
    try { const seen = new ResizeObserver(fit); seen.observe($('top')); seen.observe($('road')); } catch { /* an old browser keeps the defaults */ }
    addEventListener('resize', fit); fit(); }

  /* ── what the driver is told ── */
  const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  let hudT = 0, arrivedAt = 0, told = false;                                       // (told: this arrival has been said — the slip may be put away again, on foot)
  function hud(force) {
    if (!force && clock - hudT < 0.2) return; hudT = clock;
    minis(); subLine(); years.near(eyeWorld.x, eyeWorld.z, walker.mode === 'foot', walker.mode === 'foot' ? walker.line()[0] : ''); const R = drive.route, hp = placeOf(here);
    if (walker.mode) {                                                             // on foot, or inside a place: where he is and what his hands can do
      const [where, say] = walker.line(); $('street').textContent = where || (hp ? hp.short : R ? R.to.split(' · ')[0] : ''); $('say').textContent = say; $('why').hidden = true; return;
    }
    if (!R) { $('street').textContent = hp ? hp.short : ''; $('say').textContent = 'Xe đang đỗ'; $('why').hidden = true; $('mph').textContent = 0; $('kmh').textContent = '0 km/h'; return; }
    $('street').textContent = st.street || (st.phase === 'arrived' ? R.to : R.from);
    const left = R.length - st.s, mph = Math.round(st.v * 2.23694);
    let say = st.phase === 'arrived' ? 'Đã tới nơi' : st.phase === 'parked' ? 'Xe đang đỗ' : `${st.auto ? 'Tự lái' : 'Cầm lái'}${R.open ? '' : ` · còn ${km(left)}`}`;   // (to a place outside the ground: how far it still is, the map here does not know)
    if (st.phase === 'driving' && st.next && st.next.in < 260) say += ` · ${st.next.dir > 0 ? 'rẽ phải' : 'rẽ trái'}${st.next.in > 15 ? ' sau ' + km(st.next.in) : ''}`;
    $('say').textContent = say;
    const why = $('why'); why.textContent = st.waiting === 'red' ? 'Đèn đỏ' : st.waiting === 'stop' ? 'Biển stop' : st.waiting === 'gate' ? 'Barie' : ''; why.hidden = !st.waiting;
    $('mph').textContent = mph; $('kmh').textContent = Math.round(st.v * 3.6) + ' km/h';
  }
  /** every drive ends the same way: the page fades, he stands beside the parked car (the route's stall, or its spot's in
      the atlas), and a slip says where he is — "Đi lại tuyến này", "Đi đâu tiếp" */
  function arrived(already) {
    const R = drive.route, info = routes.get(R.id) || {}, p = placeOf(info.toPlace); told = true; here = info.toPlace || null; hereSpot = info.toSpot || null; closeMarks();
    if (R.park && !already) fadeThen(() => { if (drive.route === R && st.phase === 'arrived') { toFoot(R.park); writeAt(); } });   // (unless another route was taken meanwhile)
    const w = R.park && walker.walkAt(R.park.eye[0], R.park.eye[1]), doors = w ? walker.doorsNear(R.park.eye[0], R.park.eye[1], 120) : [];
    $('arrive-t').textContent = (R.home && info.toPlace === 'anza-20606' ? 'Về tới ' : 'Đã tới ') + (p ? p.short : R.to.split(' · ')[0]);
    $('arrive-b').textContent = (R.note ? R.note + ' ' : '') + (w ? 'Ở đây đi bộ được: kéo để nhìn quanh, bấm vào chỗ muốn tới' + (doors.length ? '; chấm sáng trên cửa là lối vào. ' : '. ') : '') + (R.park ? 'Chạm vào xe để lên lại.' : '');
    $('arrive').classList.add('on'); panel.refresh();
  }

  /* ── hands ── */
  const hold = (id, on, off) => { const b = $(id); if (!b) return; const down = e => { e.preventDefault(); try { b.setPointerCapture(e.pointerId); } catch { /* a mouse */ } on(); woke = performance.now(); }, up = () => off(); b.addEventListener('pointerdown', down); b.addEventListener('pointerup', up); b.addEventListener('pointercancel', up); b.addEventListener('lostpointercapture', up); };
  hold('p-left', () => { input.steer = -1; }, () => { if (input.steer < 0) input.steer = 0; }); hold('p-right', () => { input.steer = 1; }, () => { if (input.steer > 0) input.steer = 0; });
  hold('p-gas', () => { input.gas = 1; }, () => { input.gas = 0; }); hold('p-brake', () => { input.brake = 1; }, () => { input.brake = 0; });
  $('b-auto').addEventListener('click', () => setAuto(!st.auto));
  $('b-view').addEventListener('click', () => setView(view === 'cabin' ? 'road' : 'cabin'));
  $('b-music').addEventListener('click', () => unit.open(!unit.state.open, 'music'));
  $('b-where').addEventListener('click', () => { if (unit.state.open) unit.open(false); panel.open(!panel.state.open, 'near'); });
  $('b-ff').addEventListener('click', () => jumpTo(st.s + 500));
  $('b-marks').addEventListener('click', () => ($('marks').hidden ? openMarks() : closeMarks()));
  $('marks').addEventListener('click', e => { const b = e.target.closest('button[data-s]'); if (b) { closeMarks(); jumpTo(+b.dataset.s); } });
  $('f-down').addEventListener('click', getOut);
  $('go-next').addEventListener('click', () => { $('arrive').classList.remove('on'); panel.open(true, 'near'); });
  for (const h of meta.hours) { const b = $('h-' + h.id); if (b) b.addEventListener('click', () => setHour(h.id)); }
  $('go').addEventListener('click', () => { document.documentElement.classList.remove('intro'); if (!walker.mode && drive.route) { running = true; drive.go(); here = null; } woke = performance.now(); hud(true); });
  $('go-again').addEventListener('click', () => { const R = drive.route; if (R) driveRoute(R.id); });
  $('b-skip').addEventListener('click', skip);
  $('f-car').addEventListener('click', getIn); $('f-out').addEventListener('click', () => walker.leave());
  $('f-ride').addEventListener('click', () => { walker.ride(!(walker.rideable() || {}).on); minis(); hud(true); });
  $('arrive').querySelector('.slip').addEventListener('pointerdown', e => { if (walker.mode === 'foot' && walker.state().walk && !e.target.closest('button, a')) $('arrive').classList.remove('on'); });   // (on foot the slip lies where the left thumb walks: a touch puts it away)
  addEventListener('keydown', e => { if (e.target.closest && e.target.closest('input, select')) return; if (walker.mode) { woke = performance.now(); return; }   /* (on foot the keys are the walker's) */ keys.add(e.key.toLowerCase()); if (e.key === 'v') setView(view === 'cabin' ? 'road' : 'cabin'); if (e.key === 't') setAuto(!st.auto); if (e.key === 'm') unit.open(!unit.state.open, 'music'); woke = performance.now(); });
  addEventListener('keyup', e => keys.delete(e.key.toLowerCase()));
  let drag = null, held = false;
  canvas.addEventListener('pointerdown', e => { woke = performance.now(); if (walker.mode) return;   /* (on foot the hands are the walker's: nav.js) */ drag = { x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, t: performance.now(), et: e.timeStamp }; held = true; try { canvas.setPointerCapture(e.pointerId); } catch { /* a mouse */ } woke = performance.now(); });
  canvas.addEventListener('pointermove', e => { if (!drag) return; const k = (camera.fov * Math.PI / 180) / (canvas.clientHeight || 1);
    if (view === 'cabin') cabin.look((e.clientX - drag.x) * k * -1.1, (e.clientY - drag.y) * k * 1.1); drag.x = e.clientX; drag.y = e.clientY; woke = performance.now(); });
  const lift = e => {
    if (drag && Math.hypot(e.clientX - drag.x0, e.clientY - drag.y0) < 8 && heldMs(drag, e) < TAP_MS && view === 'cabin') {
      const r = canvas.getBoundingClientRect(); if (cabin.pick((e.clientX - r.left) / r.width * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1)) unit.open(true, 'music');
    }
    drag = null; held = false;
  };
  canvas.addEventListener('pointerup', lift); canvas.addEventListener('pointercancel', () => { drag = null; held = false; });

  /* ── the first picture: the place the address names (?to=), else the region's start for the moment's year ── */
  document.documentElement.dataset.era = eraOf(year()).key; title();
  for (const s of sites) { if (s.live.setYear) s.live.setYear(year(), when); if (s.live.setWhen) s.live.setWhen(when); }
  resize(); setHour(hourId.v); setView('cabin'); if (startRoute) await takeRoute(startRoute, false);
  {
    const to = placeOf(Q.get('to')), startFrom = startRoute ? placeOf(routes.get(startRoute).fromPlace) : null, deep = to && to.region === REG.id && standable(to);
    if (deep && zones && !zones.own) { const sp = pickSpot(to, Q.get('spot')), z = sp && zones.at(sp.foot[0], sp.foot[1]); if (z) await zones.load(z.id); }   // (he opens the page standing there: on the zone's ground from the first)
    const from = placeOf(Q.get('from')), ins = farOff(from) && carNow() ? [...routes.values()].filter(r => r.edge === 'in' && r.fromPlace === from.id) : [], wayIn = ins.find(r => openAt(placeOf(r.toPlace), when)) || null;
    if (wayIn || !deep) $('soon-name').textContent = ''; if (wayIn) { await takeRoute(wayIn.id, false); coming = true; $('soon-name').textContent = placeOf(wayIn.toPlace).short || placeOf(wayIn.toPlace).name; document.documentElement.classList.add('deep'); }   // (from a place outside the ground: at the wheel, on his way in)
    else if (deep) { standAt(to, Q.get('spot'), Q.get('by') === 'foot' ? 'foot' : null); document.documentElement.classList.add('deep'); }
    else if (!(carNow() && startFrom && openAt(startFrom, when))) {             // no car his then, or the start's place is not of then: on foot at the first place of then
      const p = placesOf(REG.id).find(x => standable(x) && openAt(x, when)) || placesOf(REG.id).find(standable); if (p) standAt(p, null, null);
    }
    const cho = (Q.get('cho') || '').split(',').map(Number); if (!wayIn && cho.length > 1 && cho.every(Number.isFinite) && zones && zones.at(cho[0], cho[1])) { const z = zones.at(cho[0], cho[1]); if (!zones.own) await zones.load(z.id); walker.standAt(cho[0], cho[1], cho[2] || 0, 0); document.documentElement.classList.add('deep'); }      // (?cho=x,z,heading: a spot of the ground that is no place's own, metres of the region)
    document.documentElement.classList.remove('bound'); if (askedAt) writeAt();      // (bound: page.html's own guess, by the address, that he goes somewhere)
  }
  let last = performance.now(), slow = 0, frames = 0, readyAt = 0, stoodAt = 0, come = 0;          // (stoodAt: since when he could stand there; come: how far the page had come when that was last said)
  const hours = world.light.hours;
  function step(dt) {
    clock += dt;
    if (walker.mode === 'inside') { walker.update(dt, clock); hud(false); unit.tick(); return; }   // inside a place the world stands still: nothing of it is stepped (or drawn)
    if (!st.auto) { input.steer = keys.has('arrowleft') || keys.has('a') ? -1 : keys.has('arrowright') || keys.has('d') ? 1 : (keys.size ? 0 : input.steer); if (keys.has('arrowup') || keys.has('w')) input.gas = 1; else if (keys.size) input.gas = 0; if (keys.has('arrowdown') || keys.has('s') || keys.has(' ')) input.brake = 1; else if (keys.size) input.brake = 0; }
    if (running) drive.update(dt, clock, input);
    if (running && !cutting && drive.route && drive.route.open && (st.phase === 'arrived' || drive.route.length - st.s < st.v * BLACK)) outOfHere();
    const hr = (wet && wet.sky) || hours[hourId.v], sd = hr.dir || world.light.sun, c = Math.cos(Math.PI / 2 + st.heading), s = Math.sin(Math.PI / 2 + st.heading);
    sunCar.set(sd[0] * c + sd[2] * s, sd[1], -sd[0] * s + sd[2] * c);                    // the sunlight's travel, seen from the car
    cabin.update(st, dt, sunCar, hr, held);
    if (walker.mode === 'foot') { walker.update(dt, clock); if (zones) zones.near(eyeWorld.x, eyeWorld.z, 300); }   // (a zone's ground is fetched when he is on foot by it: a drive past asks for none)
    pose(dt);
    tiles.update(eyeWorld.x, eyeWorld.z, clock); if (far) { const by = !free && walker.mode === 'foot' ? walker.cam : camera; if (free) gaze.set(free.at[0] - free.eye[0], free.at[1] - free.eye[1], free.at[2] - free.eye[2]); else by.getWorldDirection(gaze); far.update(eyeWorld, gaze, by); } if (traffic) others(dt); if (wet || world.sparks) gleam();
    for (const sI of sites) {
      const d = Math.hypot(eyeWorld.x - sI.at[0], eyeWorld.z - sI.at[1]); sI.group.visible = d < sI.reach;
      if (sI.near) { const on = Math.hypot(eyeWorld.x - sI.near.at[0], eyeWorld.z - sI.near.at[1]) < sI.near.reach; if (on !== sI.fineOn) { sI.fineOn = on; for (const c of sI.fine) c.visible = on; renderer.shadowMap.needsUpdate = true; } }
      if (sI.group.visible && sI.live.animate) { const c = walker.mode === 'foot' ? walker.cam : camera; proxy.onFoot = walker.mode === 'foot'; proxy.aspect = innerWidth / Math.max(1, innerHeight); proxy.fov = (free && free.fov) || c.fov; sI.live.animate(dt, clock, proxy); }
    }
    light.tick(dt); light.follow(eyeWorld);
    if (st.phase === 'arrived' && !arrivedAt && !drive.route.open) arrivedAt = clock;
    if (arrivedAt && clock - arrivedAt > 1.4 && !told) arrived();
    hud(false); unit.tick();
  }
  /** after dark: what burns, as the eye has it; after rain: that it stands in the road, and the drops it lights on the car's glass */
  function gleam() { if (wet) { const v = wetHere(); if (Math.abs(v - tiles.lit().wet) > 0.02) tiles.setWet(v); } const on = walker.mode === 'foot', f = on && walker.state(); tiles.gleam(eyeWorld.x, eyeWorld.z, on ? (f ? f.feet : 0) : st.y + 0.02, traffic ? traffic.cars : []); if (wet && !walker.mode) cabin.drops(tiles.brightest(), rig, clock); }
  function draw() {
    if (look.on && !over) { drawLook(); return; }
    if (walker.mode === 'inside') { walker.draw(); return; }
    if (over) {
      const half = over.span / 2, fog = scene.fog; topCam.left = -half; topCam.right = half; topCam.top = half / camera.aspect; topCam.bottom = -half / camera.aspect; topCam.updateProjectionMatrix();
      topCam.up.set(0, 0, -1); topCam.position.set(over.x, 900, over.z); topCam.lookAt(over.x, 0, over.z);
      if (far) far.root.visible = false; scene.fog = null; cutPlane.constant = over.cut || 0; renderer.clippingPlanes = over.cut ? [cutPlane] : [];
      renderer.clear(); renderer.render(scene, topCam); if (far) far.root.visible = true; scene.fog = fog; renderer.clippingPlanes = []; return;
    }
    if (walker.mode === 'foot' && !free) { walker.draw(); return; }
    if (free) { freeCam.aspect = camera.aspect; freeCam.fov = free.fov || 55; freeCam.updateProjectionMatrix(); freeCam.position.set(...free.eye); freeCam.lookAt(...free.at); renderer.clear(); renderer.render(scene, freeCam); return; }
    renderer.clear(); renderer.render(scene, camera);
    if (view === 'cabin') { renderer.clearDepth(); renderer.render(cabin.scene, cabin.camera); }
  }
  /* the same frames in a look (the plan from above, a tool's, is always drawn plainly): what is drawn, from where */
  function lookView() {
    if (walker.mode === 'inside') look.view(walker.scene(), walker.cam);
    else if (free) { freeCam.aspect = camera.aspect; freeCam.fov = free.fov || 55; freeCam.updateProjectionMatrix(); freeCam.position.set(...free.eye); freeCam.lookAt(...free.at); look.view(scene, freeCam); }
    else look.view(scene, walker.mode === 'foot' ? walker.cam : camera);
    return !walker.mode && !free && view === 'cabin' ? cabin : null;           // (the cabin is drawn over the street, its depth cleared, as plainly)
  }
  function drawLook() { const over = lookView(); look.render(over); }
  /** the look buttons under the hours, as a place's (engine/ui.js): a tap has the card build the look's programs while
      the page goes on, and turns when they are there (the last tap wins); now (the page opening, a tool): at once.
      The address keeps it (?look=), and so does every link the panel makes to another page */
  let asked = 0;
  function setLook(id, now) {
    const L = LOOKS.some(l => l.id === id) ? id : '';
    for (const l of [PLAIN, ...LOOKS]) { const b = $('l-' + (l.id || 'plain')); if (b) b.setAttribute('aria-pressed', String(l.id === L)); }
    try { const u = new URL(location.href); if (L) u.searchParams.set('look', L); else u.searchParams.delete('look'); history.replaceState(null, '', u); } catch { /* the address stays as it was */ }
    const n = ++asked, turn = () => { if (n === asked) { look.set(L); woke = performance.now(); panel.refresh(); } }, cab = lookView();
    if (now) { look.prepare(L, true, cab ? [cab] : []); turn(); } else look.prepare(L, false, cab ? [cab] : []).then(turn);
  }
  for (const l of [PLAIN, ...LOOKS]) { const b = document.createElement('button'); b.type = 'button'; b.id = 'l-' + (l.id || 'plain'); b.textContent = l.label; b.title = l.say; b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', () => setLook(l.id)); $('looks').append(b); }
  setLook(Q.get('look') ?? document.documentElement.dataset.look ?? '', true);   // the look to open in: ?look=hoat-hinh, or the page's own (<html data-look>)
  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden || paused) { last = now; return; }
    if (panel.state.open && walker.mode && !walker.swapping) { last = now; return; }   // the panel is read standing: on foot or inside, nothing steps while it is open
    const moving = running && st.phase === 'driving';
    if (moving || drag || unit.state.open || walker.busy) woke = now;
    const idle = now - woke > 900; if (idle && now - last < 38) return;
    const raw = Math.max(0, (now - last) / 1000), dt = Math.min(0.05, raw); last = now;   // (a frame's own clock may read earlier than the moment the building ended)
    step(dt); draw();
    if (lifting) liftFade(true);
    if (!readyAt) { const k = Math.min(0.97, shareOf()); if (k > come + 0.01) { come = k; $('soon-way').hidden = false; $('soon-bar').style.transform = `scaleX(${k.toFixed(2)})`; } }
    if (!readyAt && !stoodAt && tiles.settled(eyeWorld.x, eyeWorld.z, 1) && !waitedFor()) stoodAt = now;
    if (!readyAt && stoodAt && tiles.settled(eyeWorld.x, eyeWorld.z, 1) && !waitedFor() && (!dueYet() || now - stoodAt > DUE)) { readyAt = now; const b = $('go'); b.disabled = false; b.textContent = walker.mode ? 'Bắt đầu' : 'Lên xe'; $('load').hidden = true; if (document.documentElement.classList.contains('deep')) document.documentElement.classList.remove('intro'); if (coming) { coming = false; running = true; drive.go(); here = null; } hud(true); window.__world.ready = true; document.documentElement.classList.add('ready'); }
    if (!idle) { frames++; if (raw > 0.034) slow++; }
    if (frames >= 90) { if (slow > 55 && dpr > 1) { dpr = Math.max(1, dpr - 0.25); resize(); } frames = slow = 0; }
  }
  requestAnimationFrame(frame);

  /* for the tools (places/<world>/checks.mjs, tools/*.mjs) and for looking around from the console */
  window.__world = {
    ready: false, place: meta.id, kind: 'world',
    pause: v => { paused = v; }, step: dt => step(dt), renderOnce: () => draw(),
    go: () => { document.documentElement.classList.remove('intro'); running = true; drive.go(); }, skip, foot: () => walker.state(), getIn, myCar: () => myCar, draw: () => draw(), route: id => takeRoute(id, true), routes: () => [...routes.values()].map(r => ({ id: r.id, length: r.length, home: r.home || null, ...(ready.has(r.id) ? { ctl: ready.get(r.id).ctl, turns: ready.get(r.id).turns, park: ready.get(r.id).park || null } : {}) })), loadAll: () => Promise.all([...routes.keys()].map(id => load(id).then(r => ready.set(id, r)))),
    setView, setHour, setAuto, input, look: (a, b) => cabin.look(a, b), unit,
    /** the atlas as this page sees it now: { region, when, year, here, car, ways: [{ id, kind, guess }], places: [{ id, name, kind, level, active, here, dist, spots, routes: [{ id, kind, via, spot }] }] } */
    atlas: () => ({ region: REG.id, when, year: year(), here, car: carNow(), ways: waysNow().map(w => ({ id: w.id, kind: w.kind, guess: !!(w.time && w.time.guess) })), mode: walker.mode, places: placesOf(REG.id).map(p => ({ id: p.id, name: p.short, kind: p.kind, level: p.level, active: openAt(p, when), here: p.id === here,
      dist: p.spots[0] ? Math.hypot(p.spots[0].foot[0] - eyeWorld.x, p.spots[0].foot[1] - eyeWorld.z) : null, spots: spotsAt(p, when).map(x => ({ id: x.id, foot: x.foot, car: x.car })), routes: routesTo(p.id).map(r => ({ id: r.id, kind: r.kind, via: r.via, spot: r.spot })) })) }),
    /** a drive out of the ground, or a door with a page of its own, opens another page; f(address) is told instead, and this page stays (null: as he has it) */
    leaveBy: f => { leaveBy = f; },
    /** the moment: when() → "2019-04-10" (the region's day); setWhen(date); year() derived; setYear(y) by its rule; moment() as Sonic Hub writes it */
    goTo, when: () => when, setWhen: d => setWhen(d), year, setYear: y => setYear(y), moment: () => moment(),
    /** while driving: so many metres on (fast-forward), or to a point of the route; now: without the fade (the tools) */
    jump: (m, now) => jumpTo(st.s + m, now), jumpTo: (s, now) => jumpTo(s, now), checkpoints,
    /** the panel Đi đâu: open (true/false) on a tab (near, time, regions, memories); rows() what its list says */
    panel: (open, tab) => panel.open(open, tab), panelState: () => ({ ...panel.state, events: undefined, rows: panel.rows() }), getOut,
    /** put the car this far along its route, standing still */
    at: s => { st.s = Math.max(0, Math.min(drive.route.length, s)); st.v = 0; drive.update(1e-6, clock, input); pose(0); },
    car: () => ({ ...st }), eye: () => [eyeWorld.x, eyeWorld.y, eyeWorld.z], clock: () => clock,
    carShape: (k, lod) => carBody(k, lod), carKindAt, traffic: () => traffic, lead: () => input.lead || null, settled: (reach = 1) => tiles.settled(eyeWorld.x, eyeWorld.z, reach), settledWithin: (r = LIFT_NEAR) => tiles.settledWithin(eyeWorld.x, eyeWorld.z, r), tiles: () => tiles.stats(),
    info: () => ({ calls: renderer.info.render.calls, tris: renderer.info.render.triangles, dpr, geoms: renderer.info.memory.geometries, tex: renderer.info.memory.textures, programs: renderer.info.programs.length, exposure: renderer.toneMappingExposure }),
    /** the look: setLook(id) at once (as a page opened with ?look= does), lookId(); lookCost() what the last frame drawn in it had —
        { calls, tris: the world's (and cabin's) own draw, passes: times the frame was drawn into, total: its calls in all, targets: [w, h] each } */
    setLook: id => setLook(id, true), lookId: () => look.id, lookCost: () => ({ ...look.info, tris: look.info.triangles, targets: look.info.targets.slice() }),
    /** one frame's cost, the two passes told apart */
    /* What a frame costs here: the world's own pass, the cabin's, and — counted apart — the sun's shadow when it is due
       (the light follows the eye in steps: once a step the world is drawn into the shadow map as well, and a measure
       that happened to fall on such a frame used to read double). */
    cost: () => {
      const read = () => ({ calls: renderer.info.render.calls, tris: renderer.info.render.triangles }), once = () => { renderer.info.reset(); renderer.clear(); renderer.render(scene, camera); return read(); };
      renderer.info.autoReset = false;
      const due = renderer.shadowMap.needsUpdate, first = once(), w = due ? once() : first, shadow = due ? { calls: first.calls - w.calls, tris: first.tris - w.tris } : null;
      renderer.info.reset(); if (view === 'cabin') { renderer.clearDepth(); renderer.render(cabin.scene, cabin.camera); } const c = read();
      renderer.info.autoReset = true; return { world: w, cabin: c, shadow };
    },
    renderer: () => renderer, scene: () => scene, camera: () => camera, cabin: () => cabin, drive: () => drive, signal: signalState, view: () => view,
    /** the plants: how many trees and palms are drawn leaf by leaf round the eye just now; the wind's clock; the leaf pictures' cover level by level */
    near: () => tiles.near(), plantTime: () => plantTime.value, plantCover, woods: () => GROWN.woods,
    /** on foot and through doors (foot.js). foot(): where he stands — { x, y, z, yaw, pitch, heading, feet, car, site, walk } — or null;
        footTo(x, z, heading°, pitch°): put him there (walking, if a site has an area there); walks(): the sites he may walk round
        [{ id, area, solids }]; doors(): the doors into places [{ id, door, out }]; enter(id, now) / leave(now) → a promise (now: without
        the fade); inside(): the place he is in { id, hour, pose, dots, builtMs… } or null; mode(): null | 'foot' | 'inside';
        walker(): { pose(), at() (not rounded), setPose(x, y, z, h, p), busy, feet, solids(), hot(), touch(id), card(), project(x, y, z), scene() } */
    footTo: (x, z, h, p, y) => { walker.standAt(x, z, h, p, y); pose(0); }, walks: () => walker.walks(), walkSite: id => walker.walkSite(id), zone: id => walker.zone(id), zones: () => (zones ? zones.list.map(z => ({ id: z.id, loaded: !!z.loaded, box: z.box })) : []), loadZones: (...ids) => Promise.all(zones ? zones.list.filter(z => !ids.length || ids.includes(z.id)).map(z => zones.load(z.id)) : []), zoneFree: (x, z) => walker.zoneFree(x, z), zoneHas: (x, z) => walker.zoneHas(x, z), standable: (x, z) => walker.standable(x, z), tileSolids: () => tiles.solids, treeShape: i => tiles.treeShape(i), treesOf: (i, j) => tiles.treesOf(i, j), palmsOf: (i, j) => tiles.palmsOf(i, j), gates: () => tiles.gates(), cuts: () => tiles.cuts(), reach: (x, z, y) => walker.nav.reach(x, z, y), zoneFloor: (x, z) => walker.zoneFloor(x, z), doors: () => walker.doors(), mode: () => walker.mode,
    enter: (id, now) => walker.enter(id, now), leave: now => walker.leave(now), inside: () => walker.inside(),
    walker: () => ({ pose: () => walker.nav.getPose(), at: () => [walker.nav.pos.x, walker.nav.pos.y, walker.nav.pos.z, walker.nav.heading, walker.nav.pitch], setPose: (...a) => walker.nav.setPose(...a), get busy() { return walker.nav.busy; }, get feet() { return walker.nav.feet; }, solids: () => walker.solids(), hot: () => walker.hot(), touch: id => walker.touch(id), card: () => walker.card(), project: (x, y, z) => walker.project(x, y, z), scene: () => walker.scene(), cam: walker.cam, radius: walker.BODY, eye: walker.EYE }),
    /** what a site built by hand gave back (its live object); sites(): all of them, { id, live } each */
    site: id => (sites.find(s => s.id === id) || {}).live, sites: () => sites.map(s => ({ id: s.id, live: s.live })),
    /** the plan round (x, z), `span` metres across, cut at `cut` metres above the ground (0: nothing cut); over() goes back to the car */
    over: (x, z, span = 120, cut = 0) => { over = x == null ? null : { x, z, span, cut }; pose(0); },
    /** the day's own weather, if it has one ({ wet, sheen, sky }), and what burns now: { strips, sparks, wet } (engine/world/wet.js) */
    weather: () => wet, lit: () => tiles.lit(),
    /** what stands beyond the squares held, as the last frame has it: { squares, boxes, trees, palms, lights } (far.js) */
    beyond: () => (far ? { ...far.info(), parts: far.root.children.map(o => [o.name, o.visible, o.count ?? null]) } : null),
    /** … for the checks: its root, and whether a square is held in full */
    beyondRoot: () => (far ? far.root : null), heldSquare: (i, j) => tiles.whole(i + '_' + j),
    /** the world seen from a point towards another ([x, y, z] each); from() goes back to the car */
    from: (eye, at, fov) => { free = eye ? { eye, at, fov } : null; pose(0); },
    /** for a tool that takes the world's picture its own way (places/nang-huong/data/make/outlook.mjs: with how far everything is) */
    stage: () => ({ THREE, renderer, scene, camera: freeCam }),
  };
}
