/* Runs a place made of scenes (a "cells" place): a flat, the stairs below it, the streets round it — each scene built
   only when the walker comes to its door, while the screen is dark for a moment, and let go once the walker has
   moved on and it is not next door any more. One renderer, one camera, one walker, one set of slips (year, hour, the
   list of places to go to, the cards); one city (engine/cells/city.js) lent to whichever scene is walked in, turned
   into that scene's own frame.

   What a place hands in (places/<id>/place.js):
     meta                       as any place's (title, years, hours, hour); meta.engine === 'cells'
     world: { data }            where the city's data lies ('../world/<id>/')
     start: { cell, view }      where the page opens
     notes, sayYear             the place's own card of guesses, and what a year says
     cells: { id: {
       name                     what the slip says when the walker comes in
       frame: { turn, y, toWorld(x, z) }   the scene's frame: the world (x east, z south, y up from the ground) turned
                                `turn` radians and lowered `y` (a flat's drawing); toWorld its points on the ground
       keep                     how many squares of the city round the walker (0: no city in this scene)
       light                    as any place's (engine/light.js), with every hour of meta.hours
       views: { key: { name, pose } } or (w) => …   the places in it one can be taken to ("Đi tới")
       bounds, floor(x, z, y, w), speed, bike, tapRange, tour, card(id, s)
       build(w) → { setYear, setHour, touch, animate }   w: { scene (its group), world (a group in the world's frame),
                                city, index, sites, shared, ctx, renderer }
       portals: [{ to, test(p, feet), pose(p) | [x, y, z, h, p], near?(p), prefetch?() }]
       neighbours: [ids]        scenes kept built while the walker is here (the next door, so that turning back is quick)
     } } */
import * as THREE from 'three';
import { setAniso, canvasTex, texKeys, texDrop } from '../tex.js';
import { setupLight } from '../light.js';
import { setupLook, LOOKS, PLAIN } from '../look.js';
import { setupNav } from '../nav.js';
import { setupUI } from '../ui.js';
import { readMoment } from '../hub.js';
import { createCity } from './city.js';

export function run(place) {
  requestAnimationFrame(() => setTimeout(() => start(place).catch(e => { console.error(e); const f = document.getElementById('fail'); if (f) f.style.display = 'flex'; }), 20));
}
const sleep = ms => new Promise(r => setTimeout(r, ms));
const nextFrame = () => new Promise(r => requestAnimationFrame(() => r()));

async function start(place) {
  const meta = place.meta, Y = meta.years || null;
  const canvas = document.getElementById('scene');
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); }
  catch (e) { document.getElementById('fail').style.display = 'flex'; throw e; }
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
  setAniso(Math.min(8, renderer.capabilities.getMaxAnisotropy()));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(70, 1, 0.05, place.far || 900);

  /* the city's data: beside the site's pages (../world/<id>/), or under the page itself in a preview */
  let base = null, index = null;
  for (const rel of [place.world.data, place.world.data.replace(/^(\.\.\/)+/, '')]) {
    const b = new URL(rel, location.href).href;
    try { const r = await fetch(b + 'index.json'); if (r.ok) { index = await r.json(); base = b; break; } } catch { /* the next */ }
  }
  if (!index) throw new Error('index.json: not found');
  const [far, sites] = await Promise.all([fetch(base + 'far.json').then(r => r.json()), fetch(base + 'sites.json').then(r => r.json())]);
  const city = createCity({ base, index, far, keep: 1, onError: (k, e) => console.warn('square', k, e) });
  const look = setupLook(renderer, scene, camera);
  const draw = () => { if (look.on) look.render(); else renderer.render(scene, camera); };

  const dotTex = canvasTex(64, 64, (g) => { g.clearRect(0, 0, 64, 64); const r = g.createRadialGradient(32, 32, 2, 32, 32, 30); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.3, 'rgba(255,255,255,0.95)'); r.addColorStop(0.36, 'rgba(255,255,255,0.28)'); r.addColorStop(0.7, 'rgba(255,255,255,0.22)'); r.addColorStop(0.78, 'rgba(255,255,255,0.9)'); r.addColorStop(0.86, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); }, { repeat: false });
  const walkMark = new THREE.Mesh(new THREE.RingGeometry(0.1, 0.13, 28).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0, depthWrite: false }));
  walkMark.renderOrder = 19; scene.add(walkMark);

  /* the list of places to go to: every scene's own, keyed "scene:place" */
  const W0 = { city, index, sites };
  const views = {};
  for (const [cid, def] of Object.entries(place.cells)) {
    const v = typeof def.views === 'function' ? def.views(W0) : def.views || {};
    def.views = v;
    for (const [k, x] of Object.entries(v)) views[cid + ':' + k] = { ...x, cell: cid, key: k };
  }
  const facade = {
    meta, views, notes: place.notes,
    card: (id, s) => (cur && cur.def.card ? cur.def.card(id, s) : null),
    sayYear: y => (place.sayYear ? place.sayYear(y, cur && cur.id) : ''),
    tour: Object.values(place.cells).some(d => d.tour),
  };

  /* ── a scene: built into a group of its own; its light thinks the group is a scene (the sky, the sun, the lamps go
        into it; what it would set on the scene — the reflections, the haze — waits until the scene is the one shown) ── */
  let cur = null, ui = null, busy = false, armed = true, clock = 0, year = Y ? Y.start : 2007;
  const made = new Map();
  function make(id) {
    const def = place.cells[id]; if (!def) throw new Error('no scene ' + id);
    const t0 = performance.now();
    const group = new THREE.Group(); group.name = 'scene ' + id;
    const stash = { environment: null, environmentIntensity: 1, fog: null };
    const shown = () => cur && cur.group === group;
    const proxy = {
      add(...o) { group.add(...o); return proxy; },
      get environment() { return stash.environment; }, set environment(v) { stash.environment = v; if (shown()) scene.environment = v; },
      get environmentIntensity() { return stash.environmentIntensity; }, set environmentIntensity(v) { stash.environmentIntensity = v; if (shown()) scene.environmentIntensity = v; },
      get fog() { return stash.fog; }, set fog(v) { stash.fog = v; if (shown()) scene.fog = v; },
    };
    const world = new THREE.Group(); world.name = 'world frame of ' + id; world.rotation.y = def.frame.turn || 0; world.position.y = def.frame.y || 0; group.add(world);
    const shared = { solids: [] }, lampMats = [], lampCache = new Map();
    const ctx = {
      hot: [], spots: {}, clocks: [], hour: ui ? ui.state.hour : meta.hour || meta.hours[0].id,
      lampMat(c, k = 2, b = 0.9, day = 0) {
        const key = `${c}|${k}|${b}|${day}`; let m = lampCache.get(key);
        if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(b), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; lampCache.set(key, m); lampMats.push(m); }
        return m;
      },
    };
    const w = { scene: group, world, shared, ctx, renderer, city, index, sites, year };
    const live = def.build(w) || {};
    const light = setupLight(renderer, proxy, def.light);
    const dots = ctx.hot.map(h => {
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex, transparent: true, depthWrite: false, toneMapped: false, opacity: 0.9 }));
      s.position.set(h.pos[0], h.pos[1], h.pos[2]); s.scale.setScalar(0.085); s.renderOrder = 20; group.add(s);
      return { ...h, s, v: new THREE.Vector3(h.pos[0], h.pos[1], h.pos[2]) };
    });
    const floor = def.floor ? (x, z, y) => def.floor(x, z, y, w) : null;
    return { id, def, group, world, stash, light, live, ctx, dots, lampMats, shared, floor, w, ms: Math.round(performance.now() - t0) };
  }
  /* what a scene used that nothing else still uses: freed */
  const collect = (root, set) => root.traverse(o => {
    if (o.geometry) set.add(o.geometry);
    for (const m of [].concat(o.material || [])) { set.add(m); for (const k of ['map', 'emissiveMap', 'alphaMap', 'bumpMap', 'normalMap', 'roughnessMap', 'metalnessMap', 'aoMap', 'lightMap']) if (m[k]) set.add(m[k]); }
  });
  function letGo(c) {
    if (city.root.parent && c.group.getObjectById(city.root.id)) city.root.parent.remove(city.root);
    scene.remove(c.group);
    const keep = new Set([dotTex, walkMark.geometry, walkMark.material]); collect(city.root, keep); for (const x of made.values()) if (x !== c) collect(x.group, keep);
    const mine = new Set(); collect(c.group, mine);
    const drop = new Set([...mine].filter(x => !keep.has(x)));
    for (const x of drop) if (x.dispose) x.dispose();
    texDrop(drop);
    c.light.dispose();
    if (c.live.dispose) c.live.dispose();
    made.delete(c.id); st.dropped++;
  }

  /* ── the walker ── */
  const nav = setupNav(camera, canvas, [], {
    onTap(ray) {
      if (!cur) return false;
      let best = null, bd = 1e9;
      for (const d of cur.dots) {
        const t = d.v.clone().sub(ray.ray.origin).dot(ray.ray.direction); if (t < 0.2 || t > (d.far || 6.5)) continue;
        const miss = ray.ray.distanceToPoint(d.v); if (miss < Math.min(d.r, 0.16 + t * 0.07) && t < bd) { bd = t; best = d; }
      }
      if (!best) return false;
      touch(best.id); return true;
    },
    onWalk(p) { walkMark.position.set(p.x, nav.feet + 0.012, p.z); walkMark.material.opacity = 0.85; },
    onStick: (s, on) => ui && ui.onStick(s, on),
    onTour: on => ui && ui.tourState(on),
    onLabel: name => ui && ui.label(name),
    onTouch: () => { if (ui) ui.hideIntro(); },
    onCut: () => ui && ui.blink(),
  }, { start: [0, 1.52, 0, 0, 0] });
  function touch(id) { const extra = cur.live.touch ? cur.live.touch(id) : undefined; ui.showCard(id, extra); }

  /* on foot, or on a bicycle where the scene is a street */
  const bike = { on: false, walk: 1.75, ride: 4.2 };
  const bikeBtn = document.createElement('button'); bikeBtn.type = 'button'; bikeBtn.className = 'act'; bikeBtn.id = 'b-bike'; bikeBtn.hidden = true;
  const sayBike = () => { bikeBtn.textContent = bike.on ? 'Xe đạp' : 'Đi bộ'; bikeBtn.setAttribute('aria-pressed', String(bike.on)); };
  bikeBtn.addEventListener('click', () => { bike.on = !bike.on; sayBike(); nav.setSpeed(speedOf(cur.def)); ui.label(bike.on ? 'Xe đạp · khoảng 15 km/h' : 'Đi bộ · khoảng 6 km/h'); });
  document.getElementById('bottom').insertBefore(bikeBtn, document.getElementById('b-tour')); sayBike();
  const speedOf = def => (def.bike && bike.on ? bike.ride : def.speed || bike.walk);

  function applyHour(id) {
    if (!cur) return;
    cur.ctx.hour = id; cur.light.setHour(id);
    const lit = cur.light.lit(id);
    for (const m of cur.lampMats) m.emissiveIntensity = lit ? m.userData.lamp.k : m.userData.lamp.day;
    if (cur.live.setHour) cur.live.setHour(id);
    city.setNight(id === 'toi');
    renderer.shadowMap.needsUpdate = true;
  }
  function applyYear(y) { year = y; if (cur && cur.live.setYear) cur.live.setYear(y); city.setYear(y); renderer.shadowMap.needsUpdate = true; }

  /* ── going into a scene: dark, build (or find it built), the walker in, the squares of the city round the arrival
        in place, then light again. The scenes not next door are let go. ── */
  const fade = document.getElementById('fade');
  const st = { cuts: 0, dropped: 0, last: null };
  async function enter(id, pose, o = {}) {
    if (busy) return false; busy = true;
    const t0 = performance.now();
    if (!o.first) { fade.classList.add('on'); await sleep(250); }
    if (nav.touring) nav.stopTour();
    const prev = cur;
    let c = made.get(id), built = false;
    if (!c) { c = make(id); made.set(id, c); built = true; }
    if (prev && prev !== c) scene.remove(prev.group);
    cur = c; scene.add(c.group);
    scene.environment = c.stash.environment; scene.environmentIntensity = c.stash.environmentIntensity; scene.fog = c.stash.fog;
    if (c.def.keep) { c.world.add(city.root); city.setKeep(c.def.keep); } else if (city.root.parent) city.root.parent.remove(city.root);
    const P = (typeof pose === 'function' ? pose() : pose).slice();
    bikeBtn.hidden = !c.def.bike; $tour.hidden = !c.def.tour;
    applyHour(ui ? ui.state.hour : meta.hour || meta.hours[0].id); applyYear(year);
    for (const x of [...made.values()]) if (x !== c && !(c.def.neighbours || []).includes(x.id)) letGo(x);
    // the squares round the arrival, before the light comes back (they are built off the frame, one put in a frame)
    if (c.def.keep) {
      const [wx, wz] = c.def.frame.toWorld(P[0], P[2]), w0 = performance.now();
      while (!city.settled(wx, wz, 1) && performance.now() - w0 < 8000) { city.update(wx, wz, clock); await nextFrame(); }
      for (let k = 0; k < 30 && city.stats().waiting; k++) { city.update(wx, wz, clock); await nextFrame(); }
    }
    // a place to stand: where the pose is, or the nearest free ground round it (a list's point may fall in a made-up house)
    if (c.floor && c.floor(P[0], P[2], P[1] - 1.52) > 50) {
      search: for (let r = 0.5; r <= 8; r += 0.5) for (let a = 0; a < 6.283; a += 0.5 / r) { const x = P[0] + Math.cos(a) * r, z = P[2] + Math.sin(a) * r; if (c.floor(x, z, P[1] - 1.52) < 50) { P[0] = x; P[2] = z; break search; } }
    }
    nav.reset({ solids: c.shared.solids, bounds: c.def.bounds, floor: c.floor, speed: speedOf(c.def), tapRange: c.def.tapRange, pose: P });
    look.set(''); if (lookId) { look.prepare(lookId, true); look.set(lookId); } else look.prepare('', true);
    renderer.shadowMap.needsUpdate = true;
    armed = false;
    st.cuts++; st.last = { to: id, built, buildMs: c.ms, ms: Math.round(performance.now() - t0), calls: 0 };
    if (ui) { $where.textContent = `${c.def.name}${Y ? ' · ' + year : ''}`; if (!o.first) ui.label(c.def.name); }
    if (!o.first) { await nextFrame(); fade.classList.remove('on'); }
    busy = false;
    return true;
  }
  const $tour = document.getElementById('b-tour'), $where = document.getElementById('where');
  /* to a place of the list: a step within the scene, or — further than a street's width, or in another scene — the way
     through a door goes (dark, the squares round it in place, light) */
  function go(v) {
    if (cur && v.cell === cur.id && Math.hypot(v.pose[0] - camera.position.x, v.pose[2] - camera.position.z) < 40) { ui.cut(() => nav.setPose(...v.pose)); return Promise.resolve(true); }
    return enter(v.cell, v.pose);
  }

  /* the slips */
  let lookId = '', asked = 0, woke = performance.now();
  ui = setupUI(facade, {
    setYear(y) { applyYear(y); if (cur) $where.textContent = `${cur.def.name} · ${y}`; },
    setHour: applyHour,
    looks: [PLAIN, ...LOOKS],
    setLook(id, now) {
      lookId = id; const n = ++asked, turn = () => { if (n === asked) { look.set(id); woke = performance.now(); } };
      if (now) { look.prepare(id, true); turn(); } else look.prepare(id).then(turn);
    },
    goto(key) {
      const v = views[key]; if (!v) return;
      go(v);
      try { history.replaceState(null, '', '#' + key.replace(':', '/')); } catch { /* the address stays */ }
    },
    async startTour() {
      ui.close();
      if (!cur.def.tour) { const home = Object.keys(place.cells).find(k => place.cells[k].tour); await enter(home, place.cells[home].tour[0].p.concat([place.cells[home].tour[0].h, place.cells[home].tour[0].pitch])); }
      nav.startTour(cur.def.tour);
    },
    stopTour() { nav.stopTour(); },
  });

  let dpr = Math.min(window.devicePixelRatio || 1, 2);
  function resize() {
    const w = canvas.clientWidth || innerWidth, h = canvas.clientHeight || innerHeight;
    renderer.setPixelRatio(dpr); renderer.setSize(w, h, false);
    camera.aspect = w / h;
    const hf = 80 * Math.PI / 180;
    camera.fov = Math.min(92, Math.max(52, 2 * Math.atan(Math.tan(hf / 2) / camera.aspect) * 180 / Math.PI));
    camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize); resize();

  /* where to open: #scene/place in the address, else the place's own start; the moment as Sonic Hub names it (?at=) */
  const want = readMoment(new URLSearchParams(location.search).get('at'), meta.tz || 0);
  if (Y) { year = want ? Math.min(Y.to, Math.max(Y.from, want.year)) : ui.year0; }
  const fromHash = () => { const k = decodeURIComponent(location.hash.slice(1)).replace('/', ':'); return views[k] ? k : null; };
  const k0 = fromHash() || place.start.cell + ':' + place.start.view, v0 = views[k0];
  await enter(v0.cell, v0.pose, { first: true });
  if (Y) ui.setYear(year, true);
  const hourOf = h => { const hs = [...meta.hours].sort((a, b) => (a.from ?? 0) - (b.from ?? 0)); let pick = hs[hs.length - 1]; for (const x of hs) if (h >= (x.from ?? 0)) pick = x; return pick.id; };
  ui.setHour(want && meta.hours.length > 1 ? hourOf(want.hour) : meta.hour || meta.hours[0].id, true);
  ui.setLook(new URLSearchParams(location.search).get('look') ?? document.documentElement.dataset.look ?? '', true);
  addEventListener('hashchange', () => { const k = fromHash(); if (!k) return; ui.hideIntro(); go(views[k]); });

  /* ── every frame ── */
  let last = performance.now(), slow = 0, frames = 0, paused = false;
  canvas.addEventListener('pointerdown', () => { woke = performance.now(); });
  const P = new THREE.Vector3();
  function animate(dt) {
    clock += dt;
    if (cur.live.animate) cur.live.animate(dt, clock, camera);
    cur.light.tick(dt);
    const pulse = 0.085 + Math.sin(clock * 2.4) * 0.008;
    for (const d of cur.dots) { const dist = d.v.distanceTo(camera.position); d.s.visible = dist < (d.far || 7.5); d.s.scale.setScalar(pulse * Math.min(d.far ? 6 : 1.5, 0.55 + dist * 0.2)); }
    if (walkMark.material.opacity > 0) walkMark.material.opacity = Math.max(0, walkMark.material.opacity - dt * 1.3);
    if (cur.def.keep) { const [wx, wz] = cur.def.frame.toWorld(camera.position.x, camera.position.z); city.update(wx, wz, clock); }
  }
  /* the doors between scenes: walking into one goes through; near one, the next scene's squares are asked for early */
  function doors() {
    if (busy || !cur.def.portals) return;
    P.copy(camera.position); const feet = nav.feet; let inAny = false;
    for (const d of cur.def.portals) {
      if (d.near && d.prefetch && d.near(P, feet)) d.prefetch(cur.w);
      if (!d.test(P, feet, nav.heading)) continue;
      inAny = true;
      if (armed && !nav.touring) { enter(d.to, typeof d.pose === 'function' ? d.pose(P, feet) : d.pose); return; }
    }
    if (!inAny) armed = true;
  }
  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden || paused) { last = now; return; }
    if (nav.busy) woke = now;
    const idle = now - woke > 600 && !busy;
    if (idle && now - last < 38) return;
    const raw = (now - last) / 1000, dt = Math.min(0.05, raw); last = now;
    if (!busy) nav.update(dt);
    animate(dt); doors();
    if (cur.light.follow(camera.position)) renderer.shadowMap.needsUpdate = true;
    draw();
    if (!idle) { frames++; if (raw > 0.034) slow++; }
    if (frames >= 90) { if (slow > 55 && dpr > 1) { dpr = Math.max(1, dpr - 0.25); resize(); } frames = slow = 0; }
  }
  ui.ready();
  requestAnimationFrame(frame);

  /* for the tools (tools/*.mjs, places/<id>/checks.mjs) */
  window.__world = {
    ready: true, place: meta.id,
    cell: () => cur.id, cells: () => [...made.keys()], enter: (id, pose) => enter(id, pose), cuts: () => ({ ...st }), busy: () => busy,
    setPose: (x, y, z, h, p) => nav.setPose(x, y, z, h, p),
    setFov: deg => { camera.fov = deg; camera.updateProjectionMatrix(); },
    goto: key => { const v = views[key]; if (!v) return false; return go(v); },
    /** the camera put anywhere (a look from above, for the checks), the city's squares round it loaded first */
    peek: async (x, y, z, heading, pitch, reach = 1) => {
      const [wx, wz] = cur.def.frame.toWorld(x, z);
      for (let k = 0; k < 600 && (!city.settled(wx, wz, reach) || city.stats().waiting); k++) { city.update(wx, wz, clock); await nextFrame(); }
      camera.position.set(x, y, z); camera.rotation.set(pitch * Math.PI / 180, -heading * Math.PI / 180, 0, 'YXZ'); camera.updateMatrixWorld();
      cur.light.follow(camera.position); renderer.shadowMap.needsUpdate = true; draw(); return true;
    },
    keep: k => city.setKeep(k),
    views: () => Object.fromEntries(Object.entries(views).map(([k, v]) => [k, { name: v.name, pose: v.pose }])),
    setHour: h => ui.setHour(h, true), setYear: y => ui.setYear(y, true), setLook: id => ui.setLook(id, true), look: () => look.id,
    hideIntro: () => ui.hideIntro(), card: id => touch(id),
    renderOnce: () => { nav.update(0); animate(0.016); cur.light.follow(camera.position); draw(); },
    hot: () => cur.dots.map(d => ({ id: d.id, pos: d.pos, r: d.r })),
    project: (x, y, z) => { camera.updateMatrixWorld(); const v = new THREE.Vector3(x, y, z).project(camera), r = canvas.getBoundingClientRect(); return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height, v.z]; },
    texKeys,
    texMB: () => { const seen = new Set(); let n = 0; scene.traverse(o => { for (const m of [].concat(o.material || [])) for (const k of ['map', 'emissiveMap', 'alphaMap', 'bumpMap', 'normalMap', 'roughnessMap']) { const t = m[k]; if (t && t.image && !seen.has(t.uuid)) { seen.add(t.uuid); n += t.image.width * t.image.height * 4 * 4 / 3; } } }); return [seen.size, +(n / 1048576).toFixed(1)]; },
    info: () => ({ calls: (look.on ? look.info : renderer.info.render).calls, tris: (look.on ? look.info : renderer.info.render).triangles, solids: cur.shared.solids.length, pose: nav.getPose(), feet: nav.feet, dpr, geoms: renderer.info.memory.geometries, tex: renderer.info.memory.textures, programs: renderer.info.programs.length, cell: cur.id }),
    city: () => city.stats(), floor: (x, z, y) => (cur.floor ? cur.floor(x, z, y) : 0), world: (x, z) => cur.def.frame.toWorld(x, z),
    pose: () => nav.getPose(), pause: v => { paused = v; },
    scene: () => scene, camera: () => camera, live: () => cur.live,
    step: dt => { if (!busy) nav.update(dt); animate(dt); doors(); },
    tower: () => { let n = 0; city.root.traverse(o => { if (o.parent && o.parent.parent && o.parent.parent.name === 'Lotte Center (đang xây)') n++; }); return n; },
    /** how high the rising tower's floors reach this year (m; its cranes not counted): 0 while it is a pit */
    towerTop: () => { let top = 0; city.root.traverse(o => { if (o.isMesh && o.parent && o.parent.parent && o.parent.parent.name === 'Lotte Center (đang xây)' && o.material !== city.materials.pole) top = Math.max(top, o.position.y + o.scale.y); }); return Math.round(top); },
    night: () => city.materials.facade.emissiveIntensity,
    memory: () => ({ ...renderer.info.memory }),
    /** what of the city a ray meets (from o along d, in the scene's frame): [name, distance] of the first few */
    ray: (o, d, far = 300) => { const rc = new THREE.Raycaster(new THREE.Vector3(...o), new THREE.Vector3(...d).normalize(), 0.05, far); cur.group.updateMatrixWorld(true); return rc.intersectObject(city.root, true).slice(0, 4).map(h => [h.object.name, +h.distance.toFixed(1)]); },
    /** the way towards the sun, in the scene's frame */
    sunDir: () => { const s = cur.light.sun; return s.position.clone().sub(s.target.position).normalize().toArray(); },
    speed: () => nav.speed, bike: on => { bike.on = !!on; sayBike(); nav.setSpeed(speedOf(cur.def)); },
    state: () => ({ ...ui.state }), solids: () => cur.shared.solids,
    stats: () => { const out = {}; for (const c of [...cur.group.children, city.root]) { let t = 0, n = 0; c.traverse(o => { if (o.isMesh && o.geometry && o.visible) { const g = o.geometry; t += (g.index ? g.index.count : g.attributes.position.count) / 3 * (o.isInstancedMesh ? o.count : 1); n++; } }); if (!n) continue; const k = c.name || c.type; out[k] = [(out[k]?.[0] || 0) + Math.round(t), (out[k]?.[1] || 0) + n]; } return out; },
  };
}
