/* On foot in a world, and through its doors.

   A world is driven through; where a drive ends at a stall the page fades and he stands by the car (app.js). From
   there, with the hands of a place (engine/nav.js — ONE walker for the whole page, told what it walks in):

     · round a site that says where he may go — `walk: { area: [[x0, z0, x1, z1], …], floor?, speed?, tapRange? }` on its
       entry in the world's `sites` (world metres; the union of the rectangles — or of outlines with holes,
       `{ rings, box }`, where the ground does not run with the map's axes: Cebu, engine/nav.js inPiece) — he walks: held inside the area, stopped
       by what the site put into `shared.solids` while it was built and by his own car — and, where the site brings one
       (`walk.turned`, set while it is built), by a list of solids that stand at any angle (solids.js): with it he finds his
       way round what he walks into. Where no site has an area (a kerb) he stands and looks, as before;
     · a tap on the car: back at the wheel;
     · a tap on a door's bright dot — the world's `interiors: [{ id, place (or page: its own page), door: [x, y, z], out: [x, z, heading°], name? }]`,
       `place` an ordinary place (README: "What a place is") — and the page fades and he stands inside that place, at its
       `views.cua`: the place's own scene, light, bounds, solids, floor, pace, dots and cards. A touch on its dot
       `ra-ngoai` and the page fades and he stands outside again at `out`;
     · a site may have bright dots of its own (`ctx.hot`; not the ones named `door:…`, which are the interiors'): a touch
       opens what its live object's `card(id)` returns; one with a `to` takes him there: [x, z, heading, pitch, the floor's height];
     · a floor high up in a tower is a site that stands `apart` (`walk.apart`: that floor's height): the ground below never takes him
       up into it, nor is it a part of a walk zone. The door that leads there is an interior with `stand` for a `place`: the page
       fades and he stands at that point, in this same world, its streets going on under him.

   While he is inside, the world is neither stepped nor drawn (app.js): a frame costs the place alone. The place is
   built inside the fade and given back to the card when he leaves — geometries, materials, pictures, its lights'
   shadow map and surroundings — except what the world itself still wears (the drawn pictures of engine/tex.js are
   shared). The hour goes with him both ways; a place that lacks one of the world's hours takes the nearest of its own. */
import * as THREE from 'three';
import { setupNav, EYE, R as BODY, nearestInPiece, inPiece } from '../nav.js';
import { setupLight } from '../light.js';
import { canvasTex } from '../tex.js';
import { wornBy, giveBack } from '../kit.js';
import { phaseAt } from '../dates.js';

const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;
/** the point of an area nearest (x, z), and how far that is (a piece is a rectangle or an outline with holes: nav.js) */
function nearestIn(area, x, z) {
  let best = null;
  for (const a of area) { const n = nearestInPiece(a, x, z); if (!best || n.d < best.d) best = n; }
  return best;
}
/** does the stretch from a to b pass through a box? (slabs; y too) */
function crosses(a, b, s) {
  let t0 = 0, t1 = 1;
  for (const [p, q, lo, hi] of [[a.x, b.x, s.x0, s.x1], [a.y, b.y, s.y0, s.y1], [a.z, b.z, s.z0, s.z1]]) {
    const d = q - p;
    if (Math.abs(d) < 1e-9) { if (p < lo || p > hi) return false; continue; }
    let u0 = (lo - p) / d, u1 = (hi - p) / d; if (u0 > u1) [u0, u1] = [u1, u0];
    t0 = Math.max(t0, u0); t1 = Math.min(t1, u1); if (t0 > t1) return false;
  }
  return true;
}

const DOOR_SEEN = 80, DOOR_REACH = 60;   // metres: from how far a door's dot shows, and from how far a tap on it takes him in

/** o: { renderer, canvas, scene, sites, interiors, car, hour(), year(), doorOpen(it), fade(fn), getIn(), onMode(mode), worldHour(), el(id) }
    (doorOpen: whether a door is there in the moment's year — the atlas gives each inside its years) */
export function setupFoot(o) {
  const { renderer, canvas, scene, sites, car } = o, $ = o.el;
  const interiors = (o.interiors || []).filter(i => i && (i.place || i.page || i.stand) && i.door);
  const open = it => !o.doorOpen || o.doorOpen(it);
  const cam = new THREE.PerspectiveCamera(62, 1, 0.1, 1400);
  let mode = null;               // null (at the wheel) | 'foot' | 'inside'
  let out = null;                // on foot: { site, walk: true | false }
  let here = null;               // inside: { it, place, sceneI, live, light, lamps, dots, ctx, shared, hour, year, builtMs, clock }
  let swapping = false, aspect = 1, lastMove = 0;

  /* ── the bright dots: on a door, on what a site lets him touch, on what a place does ── */
  const dotTex = canvasTex(64, 64, (g, w) => { g.clearRect(0, 0, w, w); const r = g.createRadialGradient(32, 32, 2, 32, 32, 30); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(0.3, 'rgba(255,255,255,0.95)'); r.addColorStop(0.36, 'rgba(255,255,255,0.28)'); r.addColorStop(0.7, 'rgba(255,255,255,0.22)'); r.addColorStop(0.78, 'rgba(255,255,255,0.9)'); r.addColorStop(0.86, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, w, w); }, { repeat: false });
  /* a door's dot is seen out of doors, against sunlit walls and from far: a white disc and ring, each with a dark edge */
  const doorTex = canvasTex(128, 128, (g, w) => {
    g.clearRect(0, 0, w, w); const c = w / 2, ring = (r, lw, col) => { g.beginPath(); g.arc(c, c, r, 0, Math.PI * 2); g.lineWidth = lw; g.strokeStyle = col; g.stroke(); }, disc = (r, col) => { g.beginPath(); g.arc(c, c, r, 0, Math.PI * 2); g.fillStyle = col; g.fill(); };
    ring(54, 12, 'rgba(6,10,14,0.5)'); ring(54, 6, 'rgba(255,255,255,0.96)'); disc(27, 'rgba(6,10,14,0.5)'); disc(22, 'rgba(255,255,255,1)');
  }, { repeat: false });
  const dot = (h, more = {}) => {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: more.door ? doorTex : dotTex, transparent: true, depthWrite: false, toneMapped: false, opacity: 0.9, fog: false }));
    s.position.set(h.pos[0], h.pos[1], h.pos[2]); s.scale.setScalar(0.085); s.renderOrder = 20;
    return { id: h.id, src: h, pos: h.pos, r: h.r ?? 0.3, s, v: new THREE.Vector3(h.pos[0], h.pos[1], h.pos[2]), ...more };
  };
  /* a place may move one of its dots, or put it away, when the year changes: it writes `pos` or `off` on the one it handed in */
  const follow = d => { const up = d.lies ? rise(d.src.pos[0], d.src.pos[2]) : 0; if (d.src.pos !== d.pos || up !== (d.up || 0)) { d.pos = d.src.pos; d.up = up; d.v.set(d.pos[0], d.pos[1] + up, d.pos[2]); d.s.position.copy(d.v); } return !d.src.off; };      // (lies: a door in the street: its height is told over the flat, the ground there may lie higher or lower)
  const outDots = new THREE.Group(); outDots.name = 'foot dots'; outDots.visible = false; scene.add(outDots);
  const doorDots = interiors.map(it => dot({ id: 'door:' + it.id, pos: it.door, r: 0.5 }, { door: it, lies: true }));
  const siteDots = [];
  for (const s of sites) if (s.live) for (const h of (s.ctx && s.ctx.hot) || []) if (!/^door:/.test(h.id) && (h.to || typeof s.live.card === 'function')) siteDots.push(dot(h, { site: s }));   // (a site whose dots open nothing here shows none)
  for (const d of [...doorDots, ...siteDots]) outDots.add(d.s);
  const mark = new THREE.Mesh(new THREE.RingGeometry(0.1, 0.13, 28).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0, depthWrite: false, fog: false }));
  mark.renderOrder = 19; mark.name = 'foot mark'; mark.visible = false; scene.add(mark);   // (the ring where a tap fell; drawn only while it fades)

  /* ── the slips: the stick's ring, a card ── */
  const stickEl = $('stick'), knob = stickEl && stickEl.firstElementChild, cardEl = $('card');
  const mk = (tag, text, cls) => { const e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; };
  let cardId = null;
  function closeCard() { if (cardEl) cardEl.classList.remove('on'); cardId = null; }
  function showCard(id, data) {
    if (!cardEl || !data) return false;
    $('card-t').textContent = data.title; const b = $('card-b'); b.innerHTML = '';
    for (const [tag, text, more, how] of data.body || []) {
      if (tag === 'ul') { const u = mk('ul'); for (const t of text) u.append(mk('li', t)); b.append(u); }
      else if (tag === 'a' && how === 'here') { const a = mk('a'); a.href = more; a.append(text); b.append(a); }
      else if (tag === 'a') { const a = mk('a'); a.href = more; a.target = '_blank'; a.rel = 'noopener'; a.append(text, mk('small', more.replace(/^https:\/\//, ''))); b.append(a); }
      else b.append(mk('p', text, more));
    }
    cardEl.classList.add('on'); cardEl.scrollTop = 0; cardId = id; return true;
  }
  if ($('card-x')) $('card-x').addEventListener('click', closeCard);

  /* ── the walker: one for the page ── */
  const ray2 = new THREE.Raycaster();
  const nav = setupNav(cam, canvas, [], {
    onTap(ray) { return mode === 'inside' ? tapInside(ray) : tapOutside(ray); },
    onWalk(p) { mark.position.set(p.x, nav.feet + (mode === 'foot' && !out.zone && !(out.site && out.site.walk.floor) ? 0.14 : 0.012), p.z); mark.material.opacity = 0.85; mark.visible = true; },   // (out of doors with no floor given: clear of a walk's 12 cm)
    onStick(s, on) { if (on && cardId) closeCard();   /* (a card is read standing: the thumb on the stick puts it away) */ if (!stickEl) return; stickEl.style.display = on ? 'block' : 'none'; if (on) { stickEl.style.left = s.ox + 'px'; stickEl.style.top = s.oy + 'px'; knob.style.transform = `translate(${s.x * 46}px, ${s.y * 46}px)`; } },
    onTouch() { if (mode === 'foot' && out && out.walk) $('arrive').classList.remove('on'); },   // the slip about the arrival lies where the left thumb walks
  }, { active: () => mode !== null && !swapping });

  /** his car as the walker meets it: a row of boxes along it (a car seldom stands square to the map) */
  function carSolids() {
    if (!car.visible) return [];
    const a = -car.rotation.y, c = Math.cos(a), s = Math.sin(a), hw = 0.93, list = [];
    for (const t of [-1.5, -0.75, 0, 0.75, 1.5]) { const x = car.position.x + c * t, z = car.position.z + s * t; list.push({ x0: x - hw, x1: x + hw, z0: z - hw, z1: z + hw, y0: car.position.y, y1: car.position.y + 1.45, car: true }); }
    return list;
  }
  /** (A3) another car as he meets it, the same way: { x, z, y, a, half, wide } */
  const boxes = c => { const l = [], h = c.wide / 2, n = 5, r = c.half - h; for (let k = 0; k < n; k++) { const t = -r + 2 * r * k / (n - 1), x = c.x + Math.cos(c.a) * t, z = c.z + Math.sin(c.a) * t; l.push({ x0: x - h, x1: x + h, z0: z - h, z1: z + h, y0: c.y, y1: c.y + 1.5, car: true }); } return l; };
  /** the site he may walk round at (x, z) — also when he stands just beside its area — and the point to stand at */
  function walkAt(x, z, y = 0) {
    let best = null, last = null;
    for (const s of sites) { if (!s.walk || !s.walk.area || !s.walk.area.length || (s.walk.apart != null && Math.abs(y - s.walk.apart) > 1.5)) continue; if (s.walk.over && !(y > 2) && zone && zone.free(x, z)) continue; const n = nearestIn(s.walk.area, x, z); if (s.walk.apart != null) { if (n.d < 4) return { site: s, x: n.x, z: n.z, zone: false }; continue; } if (n.d > 0.3 && zone && zone.free(x, z) && s.walk.area.some(a => a.has)) continue; const own = s.at ? Math.hypot(x - s.at[0], z - s.at[1]) : 1e9; if (n.d < 4 && (!best || n.d < best.n.d || (n.d === best.n.d && s.kerb && best.site.kerb && own < best.own))) best = { site: s, n, own }; else if (n.d <= 6 && (!last || n.d < last.n.d) && s.walk.area.some(a => a.has)) last = { site: s, n, own }; }      // (a building with a net of its own, he on the open pavement before its fence: the pavement has him; two kerbs the bake found whose pieces of walk lie over one another — Sushi Sumo's and R&B Tea's, in one block —: the one whose own point he is nearer to)
    if (!best && zone && zone.free(x, z)) return { site: null, x, z, zone: true };   // (run 10: out in the walk zone, on ground a person may stand on — a site's area within 4 m still takes him, as before)
    if (!best && zone && zone.nearest) { const n = zone.nearest(x, z); if (n && !(last && last.n.d <= Math.hypot(n[0] - x, n[1] - z))) return { site: null, x: n[0], z: n[1], zone: true }; }              // (a spot that came to lie against a wall: the open ground beside it)
    best = best || last;                                                          // (he stood in a class-room of the old school when the year turned, and a deeper house without a way in stands there now: its gallery, farther than a step beside)
    return best ? { site: best.site, x: best.n.x, z: best.n.z, zone: !!(zone && zone.has(best.n.x, best.n.z)) } : null;
  }
  /* (run 10) THE WALK ZONE (engine/world/zone.js): inside it he walks anywhere a person could out of doors; the sites in it
     keep their own area, floor and solids and join it — he steps from one into the other with no fade and no wall */
  const zone = o.zone || null, zoneSites = [];
  if (zone) for (const s of sites) if (s.walk && s.walk.apart == null && s.walk.area && s.walk.area.length) for (const a of s.walk.area) { const b = Array.isArray(a) ? a : a.has || zone.own ? a.box : null, q = b && zone.at((b[0] + b[2]) / 2, (b[1] + b[3]) / 2); if (q) { zoneSites.push(Object.assign(s, { zoneId: q.id })); break; } }   // (A2: which of the zones a site joins)
  const sitesOf = id => zoneSites.filter(s => s.zoneId === id);
  let zid = null;                                                                // the zone he is in
  /** … which holds the spot, for whoever's feet are at y (not given: as high as one can stand there). `over`: a site that hangs over the zone's ground (a footbridge): whoever is under it is in the street */
  const siteAt = (x, z, y) => { for (const s of zoneSites) for (const a of s.walk.area) if (inPiece(a, x, z) && !(s.walk.over && (s.walk.floor(x, z, y) ?? null) === null)) return s; return null; };
  const drawnSites = new Set();
  /** a hand-built site with no walk of its own that stands in a zone (`stands`: the two towers, and before them a building site or a garden, by the day): what it draws there on this day stops him */
  const standing = zone && !zone.own ? sites.filter(s => s.stands && !s.walk) : [], standAgain = id => { for (const s of standing) { const z = zone.at(...s.at); if (z && z.id === id && s.group) o.solids.addSite(s.group, () => false, s.id); } };
  const zoneWorld = () => { if (o.solids && !(zone && zone.own) && !drawnSites.has(zid)) { drawnSites.add(zid); for (const s of sitesOf(zid)) o.solids.addSite(s.group, (x, z) => s.walk.area.some(a => inPiece(a, x, z))); standAgain(zid); } return zoneOf(); };   // (A1: once, the first time he is out there)
  /** (A2) of a site's own solids those that touch its walk area: they are boxes square to the map, and round a building that stands
      aslant beyond it one is metres wider than the wall — out there what the site draws stops him (addSite). `core`: the
      inside of a thing drawn hollow (a pier), within its faces: that is no ground either */
  const ownSolids = s => !s.shared ? [] : !o.solids || (zone && zone.own) ? s.shared.solids : s.ownSolids || (s.ownSolids = s.shared.solids.filter(q => q.core || s.walk.area.some(a => { const b = Array.isArray(a) ? a : a.box; return !b || (q.x1 > b[0] - 0.2 && q.x0 < b[2] + 0.2 && q.z1 > b[1] - 0.2 && q.z0 < b[3] + 0.2); })));
  const zoneOf = () => ({
    solids: sitesOf(zid).flatMap(ownSolids), extra: carSolids(), tapRange: 30, turned: o.solids || null,                         // (A1: and what the tiles draw, engine/world/solids.js)
    inside: (x, z) => { const s = siteAt(x, z, nav.feet); if (s) return !(s.walk.shut && s.walk.shut(x, z, nav.feet, zone.free)); return ((!zone.own || nav.feet < zone.ground + 0.6 || !!(zone.raised && zone.raised(x, z))) && zone.free(x, z, nav.feet)); },                // (shut: a site laid into the zone's own ground, engine/city/quarter.js, leaves shut what is shut there; own: the zone lies at the foot of a site of many floors: nobody walks out into it from up there; raised: ground of the zone's that has floors of its own)
    floor: (x, z, y) => { const s = siteAt(x, z, y); return s ? (s.walk.floor ? s.walk.floor(x, z, y) : 0) : Math.max(zone.floor(x, z, y), (zone.own ? null : o.solids && o.solids.rise(x, z)) ?? -1e6); },
  });
  function lens() {
    cam.aspect = aspect;
    if (mode === 'inside') { cam.near = here.place.near || 0.05; cam.far = here.place.far || 700; cam.fov = Math.min(92, Math.max(52, 2 * Math.atan(Math.tan(rad(40)) / aspect) * 180 / Math.PI)); }
    else { cam.near = 0.1; cam.far = o.far || 1400; cam.fov = Math.min(92, Math.max(62, 2 * Math.atan(Math.tan(rad(37)) / aspect) * 180 / Math.PI)); }   // (upright, wider: the whole car in the picture)
    cam.updateProjectionMatrix();
  }

  /** (A2) he was put where a zone's ground is still to come: when it is there, and he still stands there on foot, it takes him */
  function awaitGround(x, z) {
    const q = zone && zone.at(x, z); if (!q || (zone.own ? zone.ready(x, z) && q.loaded : q.loaded)) return;
    zone.load(q.id).then(() => {
      if (!q.loaded || mode !== 'foot' || !out || out.zone) return; const p = nav.pos, w = walkAt(p.x, p.z); if (zone.at(p.x, p.z) !== q || !w || !w.zone) return;
      if (zone.own && put && put.at && Math.hypot(p.x - put.at[0], p.z - put.at[1]) < 0.3) return standAt(put.x, put.z, nav.heading, nav.pitch, put.ground);      // (as settle does, and either may be the first: on the floor he was meant for — a class-room upstairs, a hall half a metre over the street — and his eye over that)
      zid = q.id; nav.setWorld(zoneWorld()); out = { site: w.site || null, walk: true, zone: true }; if (Math.hypot(w.x - p.x, w.z - p.z) > 0.05) nav.setPose(w.x, nav.feet + EYE, w.z, nav.heading, nav.pitch); if (put) put.at = [nav.pos.x, nav.pos.z];      // (moved, not walked: see settle)
    });
  }
  /** he stands at (x, z), looking that way (a heading: degrees clockwise from north): walking, if a site has an area there */
  let put = null, turned = 0;                                                      // (where he was put last, and on which floor; how often the zone's ground has changed)
  const rise = (x, z) => (zone && zone.rise ? zone.rise(x, z) : 0);                // (a floor's height is told in its building's own metres, from the flat; the ground there may lie higher or lower)
  function standAt(x, z, heading = 0, pitch = -4, ground = 0) {
    put = { x, z, ground }; nav.setRide(null);                                                                // (run 10: put somewhere, he is on foot)
    const w = walkAt(x, z, ground), s = w && w.site, inZone = !!(w && w.zone && (!s || zoneSites.includes(s)));
    if (w) { x = w.x; z = w.z; } const from = ground ? ground + rise(x, z) : ground;
    if (inZone) zid = (zone.at(x, z) || { id: s && s.zoneId }).id; else if (!(s && s.walk.apart != null)) awaitGround(x, z);
    nav.setWorld(inZone ? zoneWorld() : s ? { solids: s.shared ? s.shared.solids : [], area: s.walk.area, floor: s.walk.floor, speed: s.walk.speed, tapRange: s.walk.tapRange || 30, extra: carSolids(), turned: s.walk.turned || null }
      : { solids: [], area: [[x, z, x, z]], extra: [], tapRange: 0.01, ...(zone && zone.own && zone.at(x, z) ? { floor: (u, v, y) => zone.floor(u, v, y) } : {}) });                    // (no area: he stands where he is put, and a tap on the ground is no walk)
    out = { site: s || null, walk: !!s || inZone, zone: inZone };
    mode = 'foot'; lens();
    nav.setPose(x, (s && s.walk.floor ? s.walk.floor(x, z, from) : zone && zone.own && !s ? zone.floor(x, z, from || null) : from) + EYE, z, heading, pitch); put.at = [nav.pos.x, nav.pos.z];   // (ground: where no site's floor covers the point, the car's own — a deck — or the street's)
    scene.add(mark); mark.material.opacity = 0; mark.visible = false; outDots.visible = true; closeCard(); cam.updateMatrixWorld();
    o.onMode('foot');
  }
  /** the zone's ground changed (a building that brings its own came to stand, or went): he stands where he was put, on that floor, if he has not walked since; else, if he stands in something now, beside it */
  function settle() {
    if (mode !== 'foot' || !out || (!out.zone && out.site)) return; const p = nav.pos; if (siteAt(p.x, p.z, nav.feet)) return;
    if (put && put.at && Math.hypot(p.x - put.at[0], p.z - put.at[1]) < 0.3) return standAt(put.x, put.z, nav.heading, nav.pitch, put.ground);
    if (!out.zone) return;
    if (!zone.free(p.x, p.z, nav.feet)) { const w = walkAt(p.x, p.z); if (w) nav.setPose(w.x, zone.floor(w.x, w.z, nav.feet) + EYE, w.z, nav.heading, nav.pitch); }
  }
  /** beside the car a drive ended at (a route's park: { x, z, a, eye, at }) */
  function stand(P) {                                                             // (his eye goes to what he looks at from where he really stands: a strip of grass along the kerb puts him on the walk behind it)
    const w = walkAt(P.eye[0], P.eye[1]), x = w ? w.x : P.eye[0], z = w ? w.z : P.eye[1];
    standAt(P.eye[0], P.eye[1], deg(Math.atan2(P.at[1] - z, P.at[0] - x)) + 90, -9, Math.abs(P.y || 0) < 0.1 ? 0 : P.y);
  }
  /** back at the wheel (or wherever the page takes him): the walker's hands are let go */
  function off() {
    if (mode === 'inside') quit();
    mode = null; out = null; nav.letGo(); nav.setRide(null); outDots.visible = false; mark.material.opacity = 0; mark.visible = false; closeCard(); if (stickEl) stickEl.style.display = 'none';
  }

  /* ── taps ── */
  function pick(ray, list, far) {
    let best = null, bd = 1e9;
    for (const d of list) {
      if (!d.s.visible) continue;
      const t = d.v.clone().sub(ray.ray.origin).dot(ray.ray.direction); if (t < 0.2 || t > (d.door ? DOOR_REACH : far)) continue;
      const miss = ray.ray.distanceToPoint(d.v); if (miss < Math.max(Math.min(d.r, 0.16 + t * 0.07), d.door ? t * 0.03 : 0) && t < bd) { bd = t; best = d; }
    }
    return best && { d: best, t: bd };
  }
  /** nothing solid of the site (or the car) between the eye and a dot: a door behind a wall is not opened by a tap meant for the ground */
  function clear(d) {
    const a = cam.position, v = d.v.clone().sub(a), L = v.length(); if (L < 0.6) return true;
    const b = a.clone().addScaledVector(v, (L - 0.5) / L);
    for (const s of [...((out && out.site && out.site.shared && out.site.shared.solids) || []), ...carSolids()]) if (crosses(a, b, s)) return false;
    return true;
  }
  function tapOutside(ray) {
    const hit = pick(ray, [...doorDots, ...siteDots], 12), carHit = car.visible ? ray.intersectObjects(car.userData.pick, false)[0] : null;
    if (carHit && (!hit || carHit.distance < hit.t)) { o.getIn(); return true; }
    if (!hit || !clear(hit.d)) return false;
    if (hit.d.door) { enter(hit.d.door.id); return true; }
    if (hit.d.src.to) { carry(hit.d.src.to); return true; }
    const live = hit.d.site.live, data = live && live.card ? live.card(hit.d.id, { hour: o.hour() }) : null;
    return showCard(hit.d.id, data);
  }
  function tapInside(ray) {
    const hit = pick(ray, here.dots, 6.5); if (!hit) return false;
    touch(hit.d.id); return true;
  }
  /** a bright dot of the place he is in was touched: the door takes him out; anything else may act, then its card opens */
  function touch(id) {
    if (!here) return;
    if (id === 'ra-ngoai') { leave(); return; }
    const extra = here.live.touch ? here.live.touch(id) : undefined;
    showCard(id, here.place.card ? here.place.card(id, { year: here.year, hour: here.hour, phase: here.phase ? here.phase.id : null, extra }) : null);
  }

  /* ── through a door ── */
  /** he is taken to a point of this same world: the page fades, he stands there ([x, z, heading, pitch, the floor's height]). now: without the fade (the tools) */
  function carry(to, now) {
    const go = () => standAt(to[0], to[1], to[2] || 0, to[3] ?? -4, to[4] || 0);
    if (now) { go(); return Promise.resolve(true); }
    if (swapping) return Promise.resolve(false); swapping = true; nav.letGo();
    return new Promise(done => o.fade(() => { swapping = false; go(); done(true); }));
  }
  /** the place's own hour for one of the world's: the same id, else the latest of its hours that has begun by then (`ph`: the phase of its days it is in, which may know only some of its hours) */
  function hourIn(place, id, ph) {
    const has = h => !!place.light.hours[h] && !(ph && ph.hours && !ph.hours.includes(h));
    if (has(id)) return id;
    const from = h => (h && h.from != null ? h.from : 0), want = from((o.hours || []).find(h => h.id === id));
    const hs = [...place.meta.hours].filter(h => has(h.id)).sort((a, b) => from(a) - from(b)); let got = hs[0];
    for (const h of hs) if (from(h) <= want) got = h;
    return got ? got.id : Object.keys(place.light.hours)[0];
  }
  function applyHour(id) {
    const h = here; h.hour = hourIn(h.place, id, h.phase); h.ctx.hour = h.hour; h.light.setHour(h.hour);
    const lit = h.light.lit(h.hour);
    for (const m of h.lamps) m.emissiveIntensity = lit ? m.userData.lamp.k : m.userData.lamp.day;
    if (h.live.setHour) h.live.setHour(h.hour);
    renderer.shadowMap.needsUpdate = true;
    if (cardId && cardId !== 'ra-ngoai' && here.place.card) showCard(cardId, here.place.card(cardId, { year: h.year, hour: h.hour, phase: h.phase ? h.phase.id : null }));
  }
  function build(it) {
    const t0 = performance.now(), place = it.place, sceneI = new THREE.Scene(), phase = place.meta.phases && o.when ? phaseAt(place.meta.phases, o.when()) : null; sceneI.name = 'place ' + it.id;
    const shared = { solids: [] }, lamps = [], lampCache = new Map();
    const ctx = {
      hot: [], spots: {}, clocks: [], hour: hourIn(place, o.hour(), phase), entered: true,   // (entered: built behind a door of a world — a place may add its way out then)
      lampMat(c, k = 2, base = 0.9, day = 0) { const key = `${c}|${k}|${base}|${day}`; let m = lampCache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; lampCache.set(key, m); lamps.push(m); } return m; },
    };
    const live = place.build({ scene: sceneI, shared, ctx, renderer, phase: phase && phase.id }) || {};
    const light = setupLight(renderer, sceneI, (place.lightOf && phase && place.lightOf(phase.id)) || place.light);
    const dots = ctx.hot.map(h => { const d = dot(h); sceneI.add(d.s); return d; });
    const Y = place.meta.years || null;
    const wy = o.year ? o.year() : null;                                         // the world's year, kept inside the place's own
    here = { it, place, sceneI, live, light, lamps, dots, ctx, shared, phase, hour: ctx.hour, year: Y ? (wy != null ? Math.min(Y.to, Math.max(Y.from, wy)) : Y.start) : null, clock: 0, builtMs: 0, from: mode === 'foot' ? nav.getPose() : null };
    if (Y && live.setYear) live.setYear(here.year);
    mode = 'inside'; applyHour(o.hour());
    nav.setWorld({ solids: shared.solids, extra: live.extra, bounds: place.bounds, floor: place.floor, speed: place.speed, tapRange: place.tapRange, still: !!place.meta.still });   // (extra: solids that come and go with the year, a list the place keeps and refills)
    const v = place.views.cua || place.views[place.start] || Object.values(place.views)[0];
    lens(); nav.setPose(...v.pose);
    sceneI.add(mark); mark.material.opacity = 0; mark.visible = false; outDots.visible = false; closeCard(); if (stickEl) stickEl.style.display = 'none';
    o.onMode('inside');
    update(0); draw();                                                           // the first picture is made in the dark: its programs are built before the page comes up
    here.builtMs = Math.round(performance.now() - t0);
  }
  /** the days have moved on to another phase of the place he is in: it is given back and built as it was then, in a fade; he stands where he stood */
  function turn() {
    if (swapping) return; swapping = true; nav.letGo();
    o.fade(() => { swapping = false; if (!here) return; const { it, from } = here, pose = nav.getPose(); quit(); build(it); here.from = from; if (nav.standable(pose[0], pose[2])) { nav.setPose(...pose); update(0); draw(); } });
  }
  /** gives the place back to the card: everything of its scene that the world does not wear itself */
  function quit() {
    if (!here) return;
    const h = here, keep = wornBy(scene, new Set([dotTex, doorTex, mark.geometry, mark.material]));
    scene.add(mark); h.light.dispose();
    const gone = giveBack([h.sceneI], keep);
    for (const m of h.lamps) if (!gone.has(m)) m.dispose();
    if (h.live.dispose) h.live.dispose();
    here = null; closeCard();
  }
  /** in by a door: the page fades, the place is built in the dark, he stands at its `cua`. now: without the fade (the tools) */
  function enter(id, now) {
    const it = interiors.find(i => i.id === id);
    if (!it || swapping || mode === 'inside' || !open(it)) return Promise.resolve(false);
    if (it.page) return o.toPage ? o.toPage(it) : Promise.resolve(false);              // (B3: a door that leads to the inside's own page)
    nav.setRide(null);                                                                // (run 10: not inside a place on it)
    if (it.stand) return carry(it.stand, now);
    if (now) { build(it); return Promise.resolve(true); }
    swapping = true; nav.letGo();
    return new Promise(done => o.fade(() => { swapping = false; build(it); done(true); }));
  }
  /** out again: the page fades, the place is given back, he stands at the door's `out` and the world is as he left it */
  function leave(now) {
    if (mode !== 'inside' || swapping) return Promise.resolve(false);
    const go = () => {
      const it = here.it, from = here.from; quit(); o.worldHour();
      const at = it.out || (from ? [from[0], from[2], from[3]] : [it.door[0], it.door[2], 0]);
      standAt(at[0], at[1], at[2] || 0, -4);
    };
    if (now) { go(); return Promise.resolve(true); }
    swapping = true; nav.letGo();
    return new Promise(done => o.fade(() => { swapping = false; go(); done(true); }));
  }

  /* A door he may simply walk through, its dot untouched: `gate` — the strip of floor before it, [x0, z0, x1, z1, the heading it
     is faced at, the height of that floor] — the interior's own out of doors (atlas: inside[].gate), the place's behind it
     (place.gate). He is through once he has kept on towards it for a moment, facing it: standing at a door is not leaving by it. */
  let pushed = 0;
  function through(dt) {
    if (swapping) return;
    const at = (g, up = 0) => g && nav.pos.x >= g[0] && nav.pos.x <= g[2] && nav.pos.z >= g[1] && nav.pos.z <= g[3] && Math.abs((((nav.heading - g[4]) % 360) + 540) % 360 - 180) < 55 && Math.abs(nav.feet - (g[5] || 0) - up) < 0.6;
    const it = mode === 'inside' ? (at(here.place.gate) ? here.it : null) : interiors.find(i => i.gate && open(i) && at(i.gate, rise(nav.pos.x, nav.pos.z)));
    pushed = it && nav.busy && nav.walking ? pushed + dt : 0;
    if (pushed > 0.2) { pushed = 0; if (mode === 'inside') leave(); else enter(it.id); }
  }

  /* ── every frame ── */
  const tmp = new THREE.Vector3();
  function pulseDots(list, clock, seen) {
    const pulse = 0.085 + Math.sin(clock * 2.4) * 0.008;
    for (const d of list) {
      const on = follow(d), dist = d.v.distanceTo(cam.position), far = d.door ? DOOR_SEEN : seen;
      d.s.visible = on && dist < far && (!d.door || open(d.door)) && !(d.site && d.site.walk && d.site.walk.apart != null && (!out || out.site !== d.site));
      // a dot is as big as a place's; a door's is twice that, and from across a lot it keeps the size it has on the screen at five paces
      d.s.scale.setScalar(pulse * (d.door ? 2.2 * Math.max(1, Math.min(9, dist / 4.75)) : Math.min(1.5, 0.55 + dist * 0.2)));
    }
  }
  function update(dt, clock = 0) {
    if (!mode) return;
    if (zone && zone.turn && zone.turn() !== turned) { turned = zone.turn(); settle(); }
    if (put && put.ground && !put.on) {                                              // (he was put on an upper floor of a building whose own net was still to come, and stood on the city's ground till now: up he goes, if he has not walked since)
      const s = siteAt(nav.pos.x, nav.pos.z, nav.feet); if (s && s.walk.floor) { put.on = true; if (Math.hypot(nav.pos.x - put.at[0], nav.pos.z - put.at[1]) < 0.3 && Math.abs(s.walk.floor(nav.pos.x, nav.pos.z, put.ground + rise(nav.pos.x, nav.pos.z)) - nav.feet) > 0.3) standAt(put.x, put.z, nav.heading, nav.pitch, put.ground); }
    }
    const bx = nav.pos.x, bz = nav.pos.z;
    if (mode === 'foot' && out.walk && o.others) { const near = o.others(nav.pos.x, nav.pos.z); if (near.length || out.met) nav.setExtra([...carSolids(), ...near.flatMap(boxes)]); out.met = near.length; }   // (A3: a moving car is as solid as one that stands)
    nav.update(dt); cam.updateMatrixWorld();
    through(dt); if (!mode) return;
    if (Math.hypot(nav.pos.x - bx, nav.pos.z - bz) > 1e-4) { lastMove = performance.now(); if (cardId) closeCard(); }   // a card is read standing: it closes when he walks on
    if (mark.material.opacity > 0) { mark.material.opacity = Math.max(0, mark.material.opacity - dt * 1.3); mark.visible = mark.material.opacity > 0; }
    if (mode === 'inside') {
      const h = here; h.clock += dt;
      if (h.live.animate) h.live.animate(dt, h.clock, cam);
      h.light.tick(dt); h.light.follow(cam.position);
      pulseDots(h.dots, h.clock, 7.5);
    } else pulseDots([...doorDots, ...siteDots], clock, 14);
  }
  function draw() {
    if (!mode) return false;
    renderer.clear(); renderer.render(mode === 'inside' ? here.sceneI : scene, cam); return true;
  }

  const state = () => (mode === 'foot' ? { x: nav.pos.x, y: nav.pos.y, z: nav.pos.z, yaw: rad(nav.heading - 90), pitch: rad(nav.pitch), heading: nav.heading, feet: nav.feet, level: nav.feet - rise(nav.pos.x, nav.pos.z), car: car.visible, site: out.site ? out.site.id : null, walk: out.walk, zone: !!out.zone, riding: nav.riding } : null);
  return {
    get mode() { return mode; }, get busy() { return !!mode && (nav.busy || swapping || performance.now() - lastMove < 300); }, get swapping() { return swapping; },
    cam, nav, stand, standAt, off, enter, carry, leave, touch, update, draw, walkAt, closeCard,
    resize(a) { aspect = a; lens(); },
    /** the hour changed while he is inside: the place takes it (the world takes it when he is back out) */
    setHour(id) { if (here) applyHour(id); },
    /** where he is, for the line under the name: [the place, what his hands can do] */
    line() {
      if (mode === 'inside') return [here.it.name || here.place.meta.title, here.phase ? `${here.phase.name} · chấm sáng ở cửa là lối ra` : 'Chấm sáng ở cửa là lối ra'];
      const said = s => (s && ((s.walk && s.walk.nameAt ? s.walk.nameAt(nav.feet) : s.name) || (o.nameOf && o.nameOf(s)))) || null;   // (a site's name; one without its own: the atlas's for the place there)
      if (mode === 'foot' && out.zone) out.last = siteAt(nav.pos.x, nav.pos.z, nav.feet) || out.last;                         // (between sites: the last he was in — the conductor, 22/12)
      if (mode === 'foot') return [(out.zone && (said(siteAt(nav.pos.x, nav.pos.z, nav.feet)) || (zone.nameAt && zone.nameAt(nav.pos.x, nav.pos.z)))) || said(out.last) || said(out.site), out.walk ? (nav.riding ? `${(o.scooter && o.scooter() || {}).name || 'Scooter'} · bấm vào chỗ muốn tới` : 'Đi bộ · bấm vào chỗ muốn tới') : 'Đứng cạnh xe · kéo để nhìn quanh'];   // (run 10: his words, one short line; a zone that names its own ground says that first)
      return [null, ''];
    },
    doorsNear(x, z, r = DOOR_REACH) { return interiors.filter(it => open(it) && Math.hypot(it.door[0] - x, it.door[2] - z) < r); },
    /** the inside he is in (its interior entry), or null */
    get it() { return here ? here.it : null; },
    /** the place he is in is still fetching what it shows (live.waiting): the page's black waits for it */
    get waiting() { return !!(here && here.live.waiting); },
    /** what stops him out there may be another on another day or at another hour (the sites have just been told): he takes it up anew where he stands */
    afresh() { for (const id of drawnSites) standAgain(id); if (mode === 'foot' && out && out.zone && zone && zone.own) nav.setWorld(zoneWorld()); },
    /** the day changed while he is inside: the place takes its year (within its own years), or is built anew when that day is in another phase of it */
    setWhen(day) {
      if (!here) return; const M = here.place.meta, Y = M.years;
      if (M.phases && phaseAt(M.phases, day) !== here.phase) { turn(); return; }
      if (!Y) return;
      here.year = Math.min(Y.to, Math.max(Y.from, +day.slice(0, 4))); if (here.live.setYear) here.live.setYear(here.year); renderer.shadowMap.needsUpdate = true;
    },
    /** the hour of the place he is in when the phase it is in knows only some hours (the evening he came: no morning), or null: the world's clock goes with it */
    get ownHour() { return here && here.phase && here.phase.hours ? here.hour : null; },
    /* for the tools */
    state,
    walks: () => sites.filter(s => s.walk && s.walk.area).map(s => ({ id: s.id, name: s.name || null, area: s.walk.area, solids: s.shared ? s.shared.solids.length : 0, floor: !!s.walk.floor, wheels: !!s.walk.wheels, outs: s.walk.outs || null, streets: s.walk.streets || null, apart: s.walk.apart ?? null, speed: s.walk.speed || null, stand: s.walk.apart != null ? (interiors.find(i => i.stand && i.id === s.id) || {}).stand || null : null })),
    /** (run 10, for the checks) a site's floor and solids, by its id */
    walkSite: id => { const s = sites.find(q => q.id === id); return s && s.walk ? { floor: s.walk.floor || null, solids: s.shared ? s.shared.solids : [] } : null; },
    doors: () => interiors.filter(it => !it.page && !it.stand).map(it => ({ id: it.id, name: it.name || it.place.meta.title, door: it.door, out: it.out || null, open: open(it), from: it.from || null, to: it.to || null, of: it.of || null, hours: Object.keys(it.place.light.hours), cua: (it.place.views.cua || it.place.views[it.place.start] || Object.values(it.place.views)[0]).pose, exit: !!(it.place.views.cua) })),
    inside: () => (here ? { id: here.it.id, title: here.place.meta.title, hour: here.hour, year: here.year, phase: here.phase ? here.phase.id : null, builtMs: here.builtMs, pose: nav.getPose(), dots: here.dots.filter(follow).map(d => ({ id: d.id, pos: d.pos, r: d.r })), solids: here.shared.solids.length, bounds: here.place.bounds || null, floor: !!here.place.floor, speed: here.place.speed || null, views: Object.entries(here.place.views).map(([k, v]) => [k, v.pose]),
      meshes: (() => { let n = 0; here.sceneI.traverse(x => { if (x.isMesh) n++; }); return n; })() } : null),
    solids: () => (mode === 'inside' ? here.shared.solids : out && out.zone ? [...sitesOf(zid).flatMap(ownSolids), ...carSolids()] : [...((out && out.site && out.site.shared && out.site.shared.solids) || []), ...carSolids()]),
    /** (run 10) the scooter: may he get on it here (out in the walk zone, a scooter of his on the date) — { on, max } — or null */
    rideable() { const w = o.scooter && o.scooter(), p = nav.pos; return mode === 'foot' && out && out.zone && w && (nav.riding || (zone.free(p.x, p.z) && !zone.own) || nav.feet < (zone.ground ?? 0) + 0.2) ? { on: !!nav.riding, max: (w.kmh || 40) / 3.6, way: w.id, name: w.name } : null; },   // (not up on a site's floor or its steps)
    /** on (true) or off: on it, the zone's ground only — not a site's floors above the street, its steps or a place */
    ride(on) {
      const r = this.rideable(); if (!r) { nav.setRide(null); return false; }
      if (on) { const W = zoneWorld(), inner = W.inside; W.inside = (x, z) => zone.free(x, z) || (inner(x, z) && (W.floor(x, z) < (zone.ground ?? 0) + 0.2 || !!(siteAt(x, z) || { walk: {} }).walk.wheels));   /* (A2: `wheels` — a site's floors a car drives on, a parking structure's runs) */ W.tapRange = 80; const p = nav.pos; nav.setWorld(W); nav.setRide(r.max); }
      else { nav.setRide(null); nav.setWorld(zoneWorld()); }
      return true;
    },
    get riding() { return nav.riding; },
    /** (run 10, for the checks) the walk zone: may his middle stand at (x, z) out there, the ground's height, whether he is in it now */
    /** (A2) of one zone by its id, else of the one he is in, else of the first whose ground is there */
    zone: id => { const q = zone && (zone.list.find(z => z.id === (id || zid)) || zone.list.find(z => z.loaded) || zone.list[0]); return q ? { id: q.id, on: !!(out && out.zone && zid === q.id), loaded: !!q.loaded, ...q.loaded, ring: q.ring, sites: sitesOf(q.id).map(s => s.id) } : null; },
    zoneFree: (x, z) => !!zone && zone.free(x, z), standable: (x, z) => nav.standable(x, z), zoneHas: (x, z) => !!zone && zone.has(x, z), zoneFloor: (x, z) => (zone ? zone.floor(x, z) : null),
    hot: () => (mode === 'inside' ? here.dots : [...doorDots, ...siteDots]).map(d => ({ id: d.id, pos: d.pos, r: d.r, shown: d.s.visible })),
    card: () => (cardId ? { id: cardId, title: $('card-t').textContent } : null),
    project(x, y, z) { cam.updateMatrixWorld(); const v = tmp.set(x, y, z).project(cam), r = canvas.getBoundingClientRect(); return [r.left + (v.x + 1) / 2 * r.width, r.top + (1 - v.y) / 2 * r.height, v.z]; },
    scene: () => (here ? here.sceneI : null), BODY, EYE,
  };
}
