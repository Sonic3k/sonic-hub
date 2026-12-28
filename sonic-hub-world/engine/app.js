/* Runs a place: draws it, lets a visitor walk through it, and puts the slips of paper (year, hour, rooms, cards) over
   it. A place is an object (see README: "What a place is"); everything here is the same for every place. */
import * as THREE from 'three';
import { setAniso, canvasTex, texKeys } from './tex.js';
import { setupLight } from './light.js';
import { setupLook, LOOKS, PLAIN } from './look.js';
import { setupNav } from './nav.js';
import { setupUI } from './ui.js';
import { giveBack } from './kit.js';
import { phaseAt } from './dates.js';
import { whenOf } from './atlas.js';
import { readMoment } from './hub.js';

/** Let the page show its first slip ("Đang dựng…") before the building, which keeps the browser busy for a moment, begins. */
export function run(place) { requestAnimationFrame(() => setTimeout(() => start(place), 20)); }

function start(place) {
  const meta = place.meta, Y = meta.years || null, PH = meta.phases || null;
  const canvas = document.getElementById('scene');
  let renderer;
  try { renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); }
  catch (e) { document.getElementById('fail').style.display = 'flex'; throw e; }
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
  setAniso(Math.min(8, renderer.capabilities.getMaxAnisotropy()));

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(70, 1, place.near || 0.05, place.far || 700);   // (near: a place that sees far — a city from a high window — moves it out a little, for the depth of what is far)   // a street needs to see further than a flat
  const shared = { solids: [] };

  /* what the rooms hand back: bright dots on what can be touched, spots for things that change, shades that glow */
  const lampMats = [], lampCache = new Map();
  const ctx = {
    hot: [], spots: {}, clocks: [], hour: meta.opens || meta.hours[0].id,
    /** a material that glows when the hour is lit (a lamp shade, a tube): colour, strength lit, its own tint, strength unlit */
    lampMat(c, k = 2, base = 0.9, day = 0) {
      const key = `${c}|${k}|${base}|${day}`; let m = lampCache.get(key);
      if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; lampCache.set(key, m); lampMats.push(m); }
      return m;
    },
  };

  /* the place itself, its lights and the bright dots on what can be touched. A place with `phases` (stretches of days between which it looked otherwise) stands here as it was
     in one of them, and is built anew for another (stand): what it was made of is given back to the card first, and the page's own things in the scene stay */
  const own = new Set(), dotTex = canvasTex(64, 64, (g, w) => { g.clearRect(0, 0, w, w); const r = g.createRadialGradient(32, 32, 2, 32, 32, 30); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.3, 'rgba(255,255,255,0.95)'); r.addColorStop(0.36, 'rgba(255,255,255,0.28)'); r.addColorStop(0.7, 'rgba(255,255,255,0.22)'); r.addColorStop(0.78, 'rgba(255,255,255,0.9)'); r.addColorStop(0.86, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, w, w); }, { repeat: false });
  let live = null, light = null, dots = [], phase = null;
  function stand(id) {
    phase = PH ? id : null;
    if (live) {
      light.dispose(); if (live.dispose) live.dispose(); const roots = scene.children.filter(o => !own.has(o)); for (const o of roots) scene.remove(o); giveBack(roots, new Set([dotTex]));
      ctx.hot.length = 0; ctx.clocks.length = 0; ctx.spots = {}; shared.solids.length = 0; lampMats.length = 0; lampCache.clear();
    }
    live = place.build({ scene, shared, ctx, renderer, phase }) || {};
    light = setupLight(renderer, scene, (place.lightOf && phase && place.lightOf(phase)) || place.light);
    dots = ctx.hot.map(h => {
      const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex, transparent: true, depthWrite: false, toneMapped: false, opacity: 0.9 }));
      s.position.set(h.pos[0], h.pos[1], h.pos[2]); s.scale.setScalar(0.085); s.renderOrder = 20; scene.add(s);
      return { ...h, src: h, s, v: new THREE.Vector3(h.pos[0], h.pos[1], h.pos[2]) };
    });
  }
  /* the moment asked for in the address: its day says which phase the place stands in first; else the one this visitor left it in, else the place's own first */
  const asked0 = whenOf(new URLSearchParams(location.search).get('at'), meta.tz || 0), left = (() => { try { return localStorage.getItem(`world:${meta.id}:phase`); } catch { return null; } })();
  stand(PH && (asked0 ? phaseAt(PH, asked0.when) : PH.find(p => p.id === left) || PH.find(p => p.id === meta.start) || PH[0]).id);
  const look = setupLook(renderer, scene, camera);            // another way of drawing the same place (engine/look.js)
  const draw = () => { if (look.on) look.render(); else renderer.render(scene, camera); };

  /* a place may move one of its dots, or put it away, when the year changes: it writes `pos` or `off` on the one it handed in */
  const follow = d => { if (d.src.pos !== d.pos) { d.pos = d.src.pos; d.v.set(...d.pos); d.s.position.set(...d.pos); } return !d.src.off; };
  const walkMark = new THREE.Mesh(new THREE.RingGeometry(0.1, 0.13, 28).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0, depthWrite: false }));
  walkMark.position.y = 0.012; walkMark.renderOrder = 19; scene.add(walkMark); own.add(walkMark);

  /* ── wiring ── */
  let ui, woke = performance.now(), asked = 0;   // woke: the last moment something asked for a fresh picture · asked: looks asked for so far
  const at0 = new URLSearchParams(location.search).get('at'), named = place.arrive && readMoment(at0, meta.tz || 0);   // (come at a moment, not to look the place over: he stands where he stood)
  /* where he comes to stand: a place whose days had each its own spot names it in the phase (meta.phases, `start`) */
  const spotOf = id => { const p = PH && PH.find(q => q.id === id); return (p && p.start && place.views[p.start]) || null; };
  /* …and in the hour (meta.hours, `start`), where one evening had more than one: come at that minute he stands where he stood then */
  const spotAt = m => { const p = PH && PH.find(q => q.id === phase), hs = m ? meta.hours.filter(h => !p || !p.hours || p.hours.includes(h.id)).sort((a, b) => (a.from ?? 0) - (b.from ?? 0)) : [], h = hs.reduce((got, x) => (m.hour + m.min / 60 >= (x.from ?? 0) ? x : got), hs[0]); return (h && h.start && place.views[h.start]) || null; };
  const first = spotAt(named) || spotOf(phase) || place.views[named ? place.arrive : place.start] || place.views[place.start] || Object.values(place.views)[0];
  const nav = setupNav(camera, canvas, shared.solids, {
    onTap(ray) {
      let best = null, bd = 1e9;
      for (const d of dots) {
        if (d.src.off) continue; const t = d.v.clone().sub(ray.ray.origin).dot(ray.ray.direction); if (t < 0.2 || t > 6.5) continue;
        const miss = ray.ray.distanceToPoint(d.v); if (miss < Math.min(d.r, 0.16 + t * 0.07) && t < bd) { bd = t; best = d; }
      }
      if (!best) return false;
      touch(best.id); return true;
    },
    onWalk(p) { walkMark.position.x = p.x; walkMark.position.z = p.z; walkMark.material.opacity = 0.85; },
    onStick: (s, on) => ui && ui.onStick(s, on),
    onTour: on => ui && ui.tourState(on),
    onLabel: name => ui && ui.label(name),
    onTouch: () => { if (ui) ui.hideIntro(); },
    onCut: () => ui && ui.blink(),
  }, { start: first.pose, bounds: place.bounds, floor: place.floor, speed: place.speed, tapRange: place.tapRange, still: !!meta.still });
  if (live.extra) nav.setExtra(live.extra);                 // solids that come and go with the year: a list the place keeps and refills

  /** a bright dot was touched: the place may act on it (switch the TV, play a chord), then its card opens */
  function touch(id) { const extra = live.touch ? live.touch(id) : undefined; ui.showCard(id, extra); }
  function applyHour(id) {
    ctx.hour = id; light.setHour(id);
    const lit = light.lit(id);
    for (const m of lampMats) m.emissiveIntensity = lit ? m.userData.lamp.k : m.userData.lamp.day;
    if (live.setHour) live.setHour(id);
    renderer.shadowMap.needsUpdate = true;
  }
  /* which room the address names: #bep opens in the kitchen, and picking a room writes its name there */
  const viewOfHash = () => { const k = decodeURIComponent(location.hash.slice(1)); return place.views[k] ? k : null; };
  ui = setupUI(place, {
    phase: () => phase,
    /** the place as it was in another phase of its days: built anew where he stands (or, where something stands there now, at its start); resolves when all of it has come. wait: whether the caller waits in the dark */
    async setPhase(id) {
      if (id === phase) return; const was = nav.getPose(), at = look.id; stand(id); nav.setWorld({ solids: shared.solids, extra: live.extra, bounds: place.bounds, floor: place.floor, speed: place.speed, tapRange: place.tapRange, still: !!meta.still });
      const own1 = spotOf(id); if (own1) nav.setPose(...own1.pose); else if (nav.standable(was[0], was[2])) nav.setPose(...was); else nav.setPose(...first.pose);
      applyHour(ui.state.hour); if (at) look.prepare(at, true); woke = performance.now(); if (live.settled) await Promise.race([live.settled(), new Promise(r => setTimeout(r, 6000))]); renderer.shadowMap.needsUpdate = true;
    },
    setYear(y) { if (live.setYear) live.setYear(y); renderer.shadowMap.needsUpdate = true; },
    setHour: applyHour,
    looks: [PLAIN, ...LOOKS],
    // a tap: the page goes on as it is drawn while the card builds the look's programs, then turns (the last tap wins);
    // now (the page opening, a tool): built and turned before this returns
    setLook(id, now) {
      const n = ++asked, turn = () => { if (n === asked) { look.set(id); woke = performance.now(); } };
      if (now) { look.prepare(id, true); turn(); } else look.prepare(id).then(turn);
    },
    goto(key) { const v = place.views[key]; if (!v) return; ui.cut(() => nav.setPose(...v.pose)); try { history.replaceState(null, '', '#' + key); } catch { /* the address stays as it was */ } },
    startTour() { ui.close(); if (place.tour) nav.startTour(place.tour); },
    stopTour() { nav.stopTour(); },
  });
  addEventListener('hashchange', () => { const k = viewOfHash(); if (k) { ui.hideIntro(); ui.cut(() => nav.setPose(...place.views[k].pose)); ui.label(place.views[k].name); } });

  let dpr = Math.min(window.devicePixelRatio || 1, 2);
  function resize() {
    const w = canvas.clientWidth || innerWidth, h = canvas.clientHeight || innerHeight;
    renderer.setPixelRatio(dpr); renderer.setSize(w, h, false);
    camera.aspect = w / h;
    // about 80° across; a phone held upright gets a taller view instead of a keyhole
    const hf = 80 * Math.PI / 180;
    camera.fov = Math.min(92, Math.max(52, 2 * Math.atan(Math.tan(hf / 2) / camera.aspect) * 180 / Math.PI));
    camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize); resize();

  /* The moment to open on. ?at=2007-06-15T18:05 is how Sonic Hub names a moment (/pc?at=…, /phone?at=…): the year
     picks the machines (kept inside the years this place has), the hour of the clock picks the hour of the day.
     Without it: the year this visitor left it on, or the place's own. */
  const want = readMoment(at0, meta.tz || 0);
  if (PH) ui.setPhase(phase, true); else if (Y) ui.setYear(want ? Math.min(Y.to, Math.max(Y.from, want.year)) : ui.year0, true);
  const hourOf = h => { const hs = [...meta.hours].sort((a, b) => (a.from ?? 0) - (b.from ?? 0)); let pick = hs[hs.length - 1]; for (const x of hs) if (h >= (x.from ?? 0)) pick = x; return pick.id; };
  ui.setHour(want && meta.hours.length > 1 ? hourOf(want.hour + want.min / 60) : meta.opens || meta.hours[0].id, true);   // (to the minute: an hour may begin at 18.3; no moment asked for: the hour the place says it opens at, else its first)
  { const k = viewOfHash(); if (k) nav.setPose(...place.views[k].pose); }
  /* the look to open in: ?look=hoat-hinh, or the one the page itself was made to open in (<html data-look>); this
     also has the card build the programs of whichever way the place is drawn first */
  ui.setLook(new URLSearchParams(location.search).get('look') ?? document.documentElement.dataset.look ?? '', true);

  let last = performance.now(), clock = 0, slow = 0, frames = 0, paused = false, held = false;
  canvas.addEventListener('pointerdown', () => { woke = performance.now(); });
  function animate(dt) {
    if (held) dt = 0;                                          // (the place's clock is held: all that moves by itself stands as it stood)
    clock += dt;
    if (live.animate) live.animate(dt, clock, camera);
    light.tick(dt);
    const pulse = 0.085 + Math.sin(clock * 2.4) * 0.008;
    for (const d of dots) { const on = follow(d), dist = d.v.distanceTo(camera.position); d.s.visible = on && dist < 7.5; d.s.scale.setScalar(pulse * (d.src.size ?? 1) * Math.min(1.5, 0.55 + dist * 0.2)); }
    if (walkMark.material.opacity > 0) walkMark.material.opacity = Math.max(0, walkMark.material.opacity - dt * 1.3);
  }
  /* a door that leads on to another page of these places (place.gate: the strip of floor before it, as engine/world/foot.js
     has it; place.onward({ year, hour, phase }): that page's address): walked at for a moment, faced, it opens */
  let pushed = 0, gone = false;
  function onward(dt) {
    const g = place.gate, p = nav.pos; if (!g || !place.onward || gone) return;
    const at = nav.walking && !nav.touring && p.x >= g[0] && p.x <= g[2] && p.z >= g[1] && p.z <= g[3] && Math.abs((((nav.heading - g[4]) % 360) + 540) % 360 - 180) < 55;
    pushed = at ? pushed + dt : 0; if (pushed < 0.2 || !/^https?:$/.test(location.protocol) || !/\/places\//.test(location.pathname)) return;
    gone = true; nav.letGo(); ui.cut(() => { location.href = place.onward({ year: ui.state.year, hour: ctx.hour, phase }); });
  }
  addEventListener('pageshow', () => { gone = false; pushed = 0; });              // (back again by the browser's own button: the page may be as it was left)
  function frame(now) {
    requestAnimationFrame(frame);
    if (document.hidden || paused) { last = now; return; }
    // standing still, 25 pictures a second are enough for what moves by itself (and kinder to a phone's battery)
    if (nav.busy) woke = now;
    const idle = now - woke > 600;
    if (idle && now - last < 38) return;
    const raw = (now - last) / 1000, dt = Math.min(0.05, Math.max(0, raw)); last = now;
    nav.update(dt); animate(dt); onward(dt);
    light.follow(camera.position);   // a place bigger than one shadow box takes the box along
    draw();
    // a phone that cannot keep up gets a slightly softer picture, not a slower walk
    if (!idle) { frames++; if (raw > 0.034) slow++; }
    if (frames >= 90) { if (slow > 55 && dpr > 1) { dpr = Math.max(1, dpr - 0.25); resize(); } frames = slow = 0; }
  }
  // a place that fetches its rooms (live.waiting, live.loaded) is entered once they stand; after three quarters of a minute in any case
  if (live.waiting && live.loaded) { let up = false; const lift = () => { if (!up) { up = true; ui.ready(); } }; Promise.resolve(live.loaded).then(lift, lift); setTimeout(lift, 45000); } else ui.ready();
  requestAnimationFrame(frame);

  /* for the tools (tools/*.mjs) and for looking around from the console */
  window.__world = {
    ready: true, place: meta.id,
    setPose: (x, y, z, h, p) => nav.setPose(x, y, z, h, p),
    /** a lens for tools/shot.mjs: the vertical field of view in degrees (a resize puts the engine's own back) */
    setFov: deg => { camera.fov = deg; camera.updateProjectionMatrix(); },
    goto: name => { const v = place.views[name]; if (v) nav.setPose(...v.pose); }, views: () => Object.keys(place.views),
    setHour: h => ui.setHour(h, true), setYear: y => ui.setYear(y, true), setPhase: id => ui.setPhase(id, true), phase: () => phase, setLook: id => ui.setLook(id, true), look: () => look.id,
    hideIntro: () => ui.hideIntro(), card: id => touch(id), tour: () => place.tour && nav.startTour(place.tour),
    renderOnce: () => { nav.update(0); animate(0.016); light.follow(camera.position); draw(); },
    hot: () => dots.filter(follow).map(d => ({ id: d.id, pos: d.pos, r: d.r })),
    project: (x, y, z) => { camera.updateMatrixWorld(); const v = new THREE.Vector3(x, y, z).project(camera), r = canvas.getBoundingClientRect(); return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height, v.z]; },
    texKeys,
    texMB: () => { const seen = new Set(); let n = 0; scene.traverse(o => { for (const m of [].concat(o.material || [])) for (const k of ['map', 'emissiveMap', 'alphaMap', 'bumpMap', 'normalMap', 'roughnessMap']) { const t = m[k]; if (t && t.image && !seen.has(t.source.uuid)) { seen.add(t.source.uuid);          /* (one picture laid on twice is on the card once) */ n += t.image.width * t.image.height * 4 * 4 / 3; } } }); return [seen.size, +(n / 1048576).toFixed(1)]; },
    info: () => ({ calls: (look.on ? look.info : renderer.info.render).calls, tris: (look.on ? look.info : renderer.info.render).triangles, solids: shared.solids.length, pose: nav.getPose(), dpr, geoms: renderer.info.memory.geometries, tex: renderer.info.memory.textures, programs: renderer.info.programs.length }),
    pose: () => nav.getPose(), pause: v => { paused = v; },
    /** hold the place's clock (true) or let it go (false): what moves by itself stands still while the pictures go on being drawn; for a tool that compares two of them */
    hold: v => { held = !!v; },
    scene: () => scene, camera: () => camera,                // for a tool that has to look inside (which part draws this pixel?)
    live: () => live,                                        // what the place handed back when it was built (a place's own checks ask it things)
    step: dt => { nav.update(dt); animate(dt); onward(dt); }, touring: () => nav.touring, solids: () => shared.solids, tourKeys: place.tour || [],
    state: () => ({ ...ui.state }),
    /** triangles per top-level part of the scene (instances counted), for tools/stats.mjs */
    stats: () => { const out = {}; for (const c of scene.children) { let t = 0, n = 0; c.traverse(o => { if (o.isMesh && o.geometry) { const g = o.geometry; t += (g.index ? g.index.count : g.attributes.position.count) / 3 * (o.isInstancedMesh ? o.count : 1); n++; } }); if (!n) continue; const k = c.name || c.type; out[k] = [(out[k]?.[0] || 0) + Math.round(t), (out[k]?.[1] || 0) + n]; } return out; },
  };
}
