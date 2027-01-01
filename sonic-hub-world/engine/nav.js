/* Walking through a place. On a phone: the left thumb pushes (a stick appears under it), the right one looks around,
   a tap on the floor walks there. With a mouse: drag to look, click the floor to walk, W A S D or the arrows; Shift
   to hurry. The walker is a 36 cm circle that slides along whatever the builders registered as solid.

   A place of more than one floor (a walkway upstairs, stairs, a street) hands in `floor(x, z, y)`: the height of what
   the walker stands on at (x, z), given that its feet are at y now. A step of up to half a metre is taken, a drop of
   more than 0.6 m is a wall (nobody falls off a walkway), and the eye rides 1.52 m over the floor. Without it the floor
   is y = 0 everywhere, as it always was.

   A page that is not a place's own (a world: the same hands walk round a site and through whatever place a door leads
   into) keeps ONE walker and tells it what it walks in: `active()` says whether the hands are the walker's just now
   (off, it hears nothing); `area` holds it inside a union of rectangles (or of outlines with holes: inPiece below); `setWorld()` hands it another set of solids,
   bounds, area, floor and pace; `setExtra()` the few solids that come and go (a parked car). A place's page uses none
   of these and walks as it always did.

   SITTING (`still`): a place that is a seat (its meta says `still: true`). He looks round — the drag, both thumbs, the arrows and Q E —
   and touches what is there; nothing takes him off the spot: no stick, no step, no wheel, no tap on the floor. */
import * as THREE from 'three';

/* A tap is a finger down for less than TAP_MS — by the events' own clocks (e.timeStamp: when the finger went down and
   came up), not by when the page got round to them: a frame that takes long (a slow telephone, ground still coming)
   may fall between the two, and by the page's clock every tap would then be a hold. Where an event carries no time of
   its own, the page's clock. One rule for the walker (here) and the cabin (world/app.js). */
export const TAP_MS = 450;
export const heldMs = (press, e) => (press.et > 0 && e.timeStamp >= press.et ? e.timeStamp - press.et : performance.now() - press.t);
export const R = 0.19, EYE = 1.52, SPEED = 1.75;
const CELL = 4;

/* A piece of a walking area is a rectangle [x0, z0, x1, z1], or — where the ground does not run with the map's axes
   (a city laid out aslant: Cebu) — an outline with its holes: { rings: [[x, z, x, z, …], …], box: [x0, z0, x1, z1] },
   a point being in it when a ray from it crosses its rings an odd number of times (a hole is a ring inside the first:
   a building in a plaza). `box` holds every ring, so most points are turned away by four comparisons.
   Or a net of its own: { box, has(x, z) } — whether he may stand there (a building with walls at every angle: engine/city/walknet.js). */
export function inPiece(a, x, z) {
  if (Array.isArray(a)) return x >= a[0] && x <= a[2] && z >= a[1] && z <= a[3];
  const b = a.box; if (b && (x < b[0] || x > b[2] || z < b[1] || z > b[3])) return false;
  if (a.has) return a.has(x, z);
  let c = false;
  for (const r of a.rings) for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) {
    const xi = r[2 * i], zi = r[2 * i + 1], xj = r[2 * j], zj = r[2 * j + 1];
    if ((zi > z) !== (zj > z) && x < xi + (z - zi) / (zj - zi) * (xj - xi)) c = !c;
  }
  return c;
}
/** the point of a piece nearest (x, z) — (x, z) itself when it lies in it — and how far that is */
export function nearestInPiece(a, x, z) {
  if (Array.isArray(a)) { const px = Math.min(a[2], Math.max(a[0], x)), pz = Math.min(a[3], Math.max(a[1], z)); return { x: px, z: pz, d: Math.hypot(px - x, pz - z) }; }
  if (inPiece(a, x, z)) return { x, z, d: 0 };
  let best = null;
  if (a.has) {                                                                     // (a net: rings of points round him, the first that is open)
    const b = a.box, out = Math.hypot(Math.max(b[0] - x, 0, x - b[2]), Math.max(b[1] - z, 0, z - b[3])); if (out > 6) return { x, z, d: Infinity };
    for (let d = 0.25; d <= 6; d += 0.25) for (let k = 0, n = Math.ceil(d * 10); k < n; k++) { const t = k / n * 2 * Math.PI, px = x + Math.cos(t) * d, pz = z + Math.sin(t) * d; if (inPiece(a, px, pz)) return { x: px, z: pz, d }; }
    return { x, z, d: Infinity };
  }
  for (const r of a.rings) for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) {
    const ax = r[2 * j], az = r[2 * j + 1], dx = r[2 * i] - ax, dz = r[2 * i + 1] - az, L2 = dx * dx + dz * dz || 1e-12;
    const t = Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / L2)), px = ax + dx * t, pz = az + dz * t, d = Math.hypot(px - x, pz - z);
    if (!best || d < best.d) best = { x: px, z: pz, d };
  }
  if (!best) return { x, z, d: Infinity };
  // a hair inside the outline, so that the point found is in the piece and not on its edge
  for (const k of [0.02, 0.05, 0.12]) { const ux = best.x + (x - best.x) * -k / Math.max(best.d, 1e-6), uz = best.z + (z - best.z) * -k / Math.max(best.d, 1e-6); if (inPiece(a, ux, uz)) return { x: ux, z: uz, d: best.d + k }; }
  return best;
}
const rad = d => d * Math.PI / 180;
const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const smooth = t => t * t * (3 - 2 * t);

/** opts: { start: [x, y, z, heading, pitch], bounds: { x0, x1, z0, z1 }, floor(x, z, y), speed, tapRange,
 *          area: [[x0, z0, x1, z1], …], extra: [solid, …], active() } */
export function setupNav(camera, dom, solids, hooks = {}, opts = {}) {
  const st = opts.start || [0, EYE, 0, 0, 0];
  const pos = new THREE.Vector3(st[0], st[1], st[2]);
  let heading = st[3], pitch = st[4];
  const WIDE = { x0: -1e6, x1: 1e6, z0: -1e6, z1: 1e6 };
  let bounds = opts.bounds || WIDE, area = opts.area || null, extra = opts.extra || [];
  let floorAt = opts.floor || null, walk = opts.speed || SPEED, tapRange = opts.tapRange || 9;
  const on = opts.active || (() => true);
  let feet = floorAt ? floorAt(pos.x, pos.z, pos.y - EYE) : 0;

  /* the solids, filed in cells of 4 m: a street of a thousand things costs what a room of fifty did */
  const grid = new Map(), cellKey = (i, j) => (i + 8192) * 16384 + (j + 8192);
  function file(list) {
    grid.clear();
    for (const s of list) {
      if (s.y1 - s.y0 < 0.02) continue;
      for (let i = Math.floor(s.x0 / CELL); i <= Math.floor(s.x1 / CELL); i++) for (let j = Math.floor(s.z0 / CELL); j <= Math.floor(s.z1 / CELL); j++) {
        const k = cellKey(i, j); let a = grid.get(k); if (!a) grid.set(k, a = []); a.push(s);
      }
    }
  }
  file(solids);
  const near = new Set();
  function around(x, z) {
    near.clear();
    for (let i = Math.floor((x - R) / CELL); i <= Math.floor((x + R) / CELL); i++) for (let j = Math.floor((z - R) / CELL); j <= Math.floor((z + R) / CELL); j++) {
      const a = grid.get(cellKey(i, j)); if (a) for (const s of a) near.add(s);
    }
    for (const s of extra) near.add(s);
    return near;
  }
  /* an area of rectangles (and outlines with holes, see inPiece): the walker's middle stays in one of them (none given:
     anywhere inside the bounds) */
  let inside = opts.inside || null;                                               // (run 10: or a test of its own — the walk zone: engine/world/zone.js)
  const inArea = (x, z) => { if (inside) return inside(x, z); if (!area) return true; for (const a of area) if (inPiece(a, x, z)) return true; return false; };
  /* (A1) in the walk zone: `turned` — solids that stand at any angle and come with the ground (engine/world/solids.js) — and
     with them the walker finds his way ROUND what he walks into (goRound below); a place without them walks as it did */
  let turned = opts.turned || null;
  function resolve(p) {
    for (let it = 0; it < 3; it++) {
      if (turned) turned.push(p, feet, R);
      for (const s of around(p.x, p.z)) {
        if (!(s.y0 < feet + 1.45 && s.y1 > feet + 0.3)) continue;      // between shin and shoulder of a walker standing here
        const cx = clamp(p.x, s.x0, s.x1), cz = clamp(p.z, s.z0, s.z1), dx = p.x - cx, dz = p.z - cz, d2 = dx * dx + dz * dz;
        if (d2 >= R * R) continue;
        if (d2 > 1e-9) { const d = Math.sqrt(d2); p.x = cx + dx / d * R; p.z = cz + dz / d * R; }
        else { const l = p.x - s.x0, r = s.x1 - p.x, t = p.z - s.z0, b = s.z1 - p.z, m = Math.min(l, r, t, b); if (m === l) p.x = s.x0 - R; else if (m === r) p.x = s.x1 + R; else if (m === t) p.z = s.z0 - R; else p.z = s.z1 + R; }
      }
    }
    p.x = clamp(p.x, bounds.x0, bounds.x1); p.z = clamp(p.z, bounds.z0, bounds.z1);
  }
  /* (run 10) ON THE SCOOTER: the same hands — forward/back (W S, the stick up/down) are throttle and brake, left/right (A D,
     the stick across) steer it round a curve no tighter than RIDE_R, so it turns as a ride does, not a slide; a press on
     the ground rides there, steering towards it and slowing to stop at it. Bumping into what stands stops it. */
  let ride = null, still = !!opts.still;                                         // (still: he sits: README, `still`)
  const RIDE_R = 3.5, RIDE_ACC = 3.0, RIDE_BRAKE = 6.0, RIDE_COAST = 1.5;
  function rideStep(dt, f, s) {
    const r = ride; let want = 0, steer = s;
    if (f || s) { target = null; want = f > 0 ? r.max * Math.min(1, f) : 0; if (f < 0) r.v = Math.max(0, r.v - RIDE_BRAKE * dt); }
    else if (target) {
      const dx = target.x - pos.x, dz = target.z - pos.z, d = Math.hypot(dx, dz);
      if (d < 0.6) { target = null; } else {
        const to = Math.atan2(dx, -dz) * 180 / Math.PI; let dh = ((to - heading) % 360 + 540) % 360 - 180;
        steer = Math.max(-1, Math.min(1, dh / 25)); want = Math.min(r.max, Math.sqrt(2 * RIDE_BRAKE * 0.6 * Math.max(0, d - 0.5)), Math.abs(dh) > 70 ? 2.5 : r.max);
      }
    }
    if (want > r.v) r.v = Math.min(want, r.v + RIDE_ACC * dt); else if (!(f < 0)) r.v = Math.max(want, r.v - (target ? RIDE_BRAKE : RIDE_COAST) * dt);
    const yaw = Math.min(120, (Math.max(r.v, 1.2) / RIDE_R) * 180 / Math.PI) * steer;   // (degrees a second: the curve's radius held at RIDE_R, a walking pace's turn when it stands)
    heading += yaw * dt;
    if (r.v > 0.01) { const h = rad(heading), bx = pos.x, bz = pos.z, k = r.v * dt; least = Math.min(0.03, 1.2 * dt); move(Math.sin(h) * k, -Math.cos(h) * k); least = 0; if (Math.hypot(pos.x - bx, pos.z - bz) < k * 0.5) { r.v = 0; if (target) { stall += dt; if (stall > 0.35) target = null; } } else stall = 0; }
  }
  /** (run 10) still within his radius of a solid after being pushed out of them (wedged between two: a post and his car):
      the step is not taken — unless (A1) it takes him less deep than he was: put down inside something, he can walk out */
  function squeezed(p) {
    let m = turned ? turned.depth(p.x, p.z, feet, R) : 0;
    for (const s of around(p.x, p.z)) {
      if (!(s.y0 < feet + 1.45 && s.y1 > feet + 0.3)) continue;
      const dx = Math.max(s.x0 - p.x, 0, p.x - s.x1), dz = Math.max(s.z0 - p.z, 0, p.z - s.z1);
      if (dx * dx + dz * dz < R * R) m = Math.max(m, R - Math.sqrt(dx * dx + dz * dz));
    }
    return m > 0.002 ? m : 0;
  }
  /** one small step; on a place with floors, a step that would climb a wall or drop off an edge is not taken */
  function stepTo(x, z) {
    const ox = pos.x, oz = pos.z;
    pos.x = x; pos.z = z; resolve(pos);
    const deep = inArea(pos.x, pos.z) ? squeezed(pos) : 9;
    if (deep) { const nx = pos.x, nz = pos.z; pos.x = ox; pos.z = oz; if (deep === 9 || !(deep < squeezed(pos) - 1e-4)) return false; pos.x = nx; pos.z = nz; }
    if (!floorAt) return true;
    const f = floorAt(pos.x, pos.z, feet);
    if (f > feet + 0.5 || f < feet - 0.6) { pos.x = ox; pos.z = oz; return false; }
    feet = f; return true;
  }
  /* (A1) ROUND WHAT HE WALKS INTO. Headed straight at a post, a trunk or a car's corner he would stand there with the way
     open beside him. So where a step brings him less than half of itself on: is there, within AROUND to one side, a place
     he can get to sideways and go on from? Then he goes that way, the nearer side first, and holds to that side until he
     is past. None (a wall, a fence, a car's flank): he stands — or, met at a slant, slides along it. */
  const AROUND = 1.1, FAR_ROUND = 3.2, LONG = 0.7;   // (w25: once he has pushed LONG seconds at a car and not got on, he looks further to the side: one that stands across the walk at a drive and waits for him to go — he before its flank, it before him: the two stood there for an hour)
  let side = 0, past = 0, blockedAt = null, least = 0, pushed = 0;   // (least: A2 — stopped on the scooter by what he met, he pushes it round at a walk's pace, not from nothing again at every step)
  const stand = { x: 0, z: 0 };
  /** could he stand at (x, z)? */
  function standable(x, z) { stand.x = x; stand.z = z; if (!inArea(x, z) || squeezed(stand)) return false; if (!floorAt) return true; const f = floorAt(x, z, feet); return f <= feet + 0.5 && f >= feet - 0.6; }
  function wayRound(ux, uz) {
    const wide = pushed > LONG && extra.some(s => Math.hypot(Math.max(s.x0 - pos.x, 0, pos.x - s.x1), Math.max(s.z0 - pos.z, 0, pos.z - s.z1)) < R + 0.4) ? FAR_ROUND : AROUND;
    if (blockedAt && blockedAt[4] === wide && Math.hypot(blockedAt[0] - pos.x, blockedAt[1] - pos.z) < 0.01 && blockedAt[2] * ux + blockedAt[3] * uz > 0.999) return 0;
    for (const back of [0.08, 0]) { const shut = [false, false];                         // (from a hand's breadth back: beside a wall that stands a little aslant the way to the side is not in it; else from where he stands: between two cars there is no room to step back)
    for (let o = 0.04; o <= wide + 1e-6; o += 0.04) for (const k of side < 0 ? [1, 0] : [0, 1]) {
      if (shut[k]) continue; const g = k ? -1 : 1, x = pos.x - uz * g * o - ux * back, z = pos.z + ux * g * o - uz * back;
      if (!standable(x, z)) { shut[k] = true; continue; }
      let on = true; for (let a = 0.1; a <= 0.71 && on; a += 0.1) on = standable(x + ux * a, z + uz * a);
      if (on) return g;
    } }
    blockedAt = [pos.x, pos.z, ux, uz, wide]; return 0;
  }
  function goRound(sx, sz) {
    const l = Math.hypot(sx, sz) || 1e-9, ux = sx / l, uz = sz / l, ox = pos.x, oz = pos.z;
    const ok = stepTo(ox + sx, oz + sz), on = ok ? (pos.x - ox) * ux + (pos.z - oz) * uz : 0;
    if (on > 0.5 * l) { if (side && (past += on) > 0.6) side = 0; return; }
    past = 0; if (!side) side = wayRound(ux, uz);
    if (side) { const q = Math.max(l, least), ax = pos.x - uz * side * q, az = pos.z + ux * side * q; if (stepTo(ax, az) || stepTo(ax - ux * q, az - uz * q)) return; side = 0; }   // (A2: or a hair back with it: the face he follows leans towards him)
    if (ok) { if (least > l) stepTo(pos.x + ux * least, pos.z + uz * least); return; }     // (pushed back by what he met, or along it: he has slid as far as it lets him) (1/1/2027: on the scooter too at a walk's pace: from nothing again at every step he crept along a car's slanting front at two centimetres a second)
    // against what holds him by area and not by a push (a building's outline): along it, the least turn that gets him on
    for (const a of [0.26, 0.52, 0.79, 1.05, 1.31]) { const c = Math.cos(a), s = Math.sin(a); for (const g of [1, -1]) { const k = c * l; if (stepTo(pos.x + (ux * c - uz * s * g) * k, pos.z + (uz * c + ux * s * g) * k)) return; } }
  }
  function move(dx, dz) {
    const n = Math.max(1, Math.ceil(Math.hypot(dx, dz) / 0.06));
    if (turned) { for (let i = 0; i < n; i++) goRound(dx / n, dz / n); return; }
    for (let i = 0; i < n; i++) {
      const sx = dx / n, sz = dz / n;
      // blocked straight on: slide along the edge, one axis at a time
      if (!stepTo(pos.x + sx, pos.z + sz) && !stepTo(pos.x + sx, pos.z)) stepTo(pos.x, pos.z + sz);
    }
  }
  function apply() {
    camera.position.copy(pos);
    camera.rotation.set(rad(pitch), -rad(heading), 0, 'YXZ');
  }

  /* ── input ── */
  const keys = new Set();
  const stick = { id: null, ox: 0, oy: 0, x: 0, y: 0, t: 0, moved: 0, hold: 0 };
  const look = { id: null, x: 0, y: 0, sx: 0, sy: 0, t: 0, moved: 0 };
  let target = null, stall = 0, tour = null, fly = null;
  const cancelAuto = () => { if (tour) { tour = null; settle(); hooks.onTour && hooks.onTour(false); } target = null; };
  /** after a jump (a tour, a room picked from the list): which floor the walker now stands on */
  const settle = () => { feet = floorAt ? floorAt(pos.x, pos.z, pos.y - EYE) : 0; };

  const isStickZone = e => !still && e.pointerType === 'touch' && e.clientX < dom.clientWidth * 0.42 && e.clientY > dom.clientHeight * 0.38;
  dom.addEventListener('pointerdown', e => {
    if (!on()) return;
    if (e.pointerType === 'mouse' && e.button !== 0) return;
    cancelAuto(); hooks.onTouch && hooks.onTouch();
    try { dom.setPointerCapture(e.pointerId); } catch { /* not capturable */ }
    try { dom.focus({ preventScroll: true }); } catch { /* the keys then stay with whatever had them */ }
    if (stick.id === null && isStickZone(e)) { stick.id = e.pointerId; stick.ox = e.clientX; stick.oy = e.clientY; stick.x = stick.y = 0; stick.t = performance.now(); stick.et = e.timeStamp; stick.moved = 0; stick.hold = 0; hooks.onStick && hooks.onStick(stick, true); }
    else if (look.id === null) { look.id = e.pointerId; look.x = look.sx = e.clientX; look.y = look.sy = e.clientY; look.t = performance.now(); look.et = e.timeStamp; look.moved = 0; }
    e.preventDefault();
  });
  dom.addEventListener('pointermove', e => {
    if (!on()) return;
    if (e.pointerId === stick.id) {
      const m = 46, dx = e.clientX - stick.ox, dy = e.clientY - stick.oy, d = Math.hypot(dx, dy) || 1, k = Math.min(d, m) / d;
      stick.x = dx * k / m; stick.y = dy * k / m; stick.moved = Math.max(stick.moved, d); hooks.onStick && hooks.onStick(stick, true);
    } else if (e.pointerId === look.id) {
      const dx = e.clientX - look.x, dy = e.clientY - look.y; look.x = e.clientX; look.y = e.clientY; look.moved += Math.abs(dx) + Math.abs(dy);
      const k = (e.pointerType === 'touch' ? 0.2 : 0.16) * (camera.fov / 70);
      heading -= dx * k; pitch = clamp(pitch + dy * k * 0.9, -62, 62);
    }
  });
  const up = e => {
    if (!on()) return;
    if (e.pointerId === stick.id) {
      stick.id = null; stick.x = stick.y = 0; stick.hold = 0; hooks.onStick && hooks.onStick(stick, false);
      // a quick touch that never pushed is a tap like any other: walk there, or open what was touched
      if (stick.moved < 9 && heldMs(stick, e) < TAP_MS && e.type === 'pointerup') tap(e.clientX, e.clientY);
    }
    else if (e.pointerId === look.id) {
      look.id = null;
      if (look.moved < 9 && heldMs(look, e) < TAP_MS && e.type === 'pointerup') tap(e.clientX, e.clientY);
    }
  };
  dom.addEventListener('pointerup', up); dom.addEventListener('pointercancel', up);
  dom.addEventListener('wheel', e => { if (!on()) return; if (still) { e.preventDefault(); return; } cancelAuto(); const h = rad(heading), s = -Math.sign(e.deltaY) * 0.35; move(Math.sin(h) * s, -Math.cos(h) * s); e.preventDefault(); }, { passive: false });
  dom.addEventListener('contextmenu', e => { if (on()) e.preventDefault(); });
  addEventListener('keydown', e => {
    if (!on() || e.ctrlKey || e.metaKey || e.altKey) return;
    // while the year slider has the focus the arrows are its own; the letters still walk
    const t = e.target; if (t && t.tagName === 'INPUT' && e.code.startsWith('Arrow')) return;
    if (/^(Key[WASDQE]|Arrow|Shift)/.test(e.code)) { keys.add(e.code); if (!e.code.startsWith('Shift')) cancelAuto(); if (e.code.startsWith('Arrow')) e.preventDefault(); }
  });
  addEventListener('keyup', e => keys.delete(e.code));
  addEventListener('blur', () => keys.clear());

  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(), floorPlane = new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), hit = new THREE.Vector3();
  function tap(cx, cy) {
    const r = dom.getBoundingClientRect();
    ndc.set((cx - r.left) / r.width * 2 - 1, -((cy - r.top) / r.height) * 2 + 1);
    camera.updateMatrixWorld();   // the tap is aimed from where the camera is now, not from the last picture drawn
    ray.setFromCamera(ndc, camera);
    if (hooks.onTap && hooks.onTap(ray)) return;
    if (still) return;
    floorPlane.constant = -feet;  // the floor the walker stands on
    if (ray.ray.direction.y < -0.04 && ray.ray.intersectPlane(floorPlane, hit)) {
      const d = Math.hypot(hit.x - pos.x, hit.z - pos.z);
      if (d < tapRange) { target = { x: hit.x, z: hit.z, far: d > 8 }; stall = 0; hooks.onWalk && hooks.onWalk(hit); }
    }
  }

  /* ── the camera path of a tour: positions on a spline, headings eased ── */
  const lerpAng = (a, b, t) => a + ((((b - a) % 360) + 540) % 360 - 180) * t;
  function cr(p0, p1, p2, p3, t) { const t2 = t * t, t3 = t2 * t; return 0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3); }
  function startTour(keys_) {
    target = null; fly = null;
    tour = { k: keys_, i: 0, t: 0, from: { p: [pos.x, pos.y, pos.z], h: heading, pitch } };
    hooks.onTour && hooks.onTour(true);
  }
  function stepTour(dt) {
    const k = tour.k, cur = k[tour.i], prev = tour.i === 0 ? tour.from : k[tour.i - 1];
    tour.t += dt / cur.t;
    const t = Math.min(1, tour.t), e = smooth(t);
    // the curve never looks across a cut: the place before it and the place after it are not neighbours
    const nx = k[tour.i + 1], p0 = tour.i > 1 && !prev.cut ? k[tour.i - 2].p : prev.p, p3 = nx && !nx.cut ? nx.p : cur.p;
    if (cur.cut && tour.t < 1e-6 + dt / cur.t) { hooks.onCut && hooks.onCut(); }
    if (cur.cut) { pos.set(cur.p[0], cur.p[1], cur.p[2]); heading = cur.h; pitch = cur.pitch; tour.t = 1; }
    else {
      pos.set(cr(p0[0], prev.p[0], cur.p[0], p3[0], e), cr(p0[1], prev.p[1], cur.p[1], p3[1], e), cr(p0[2], prev.p[2], cur.p[2], p3[2], e));
      heading = lerpAng(prev.h, cur.h, e); pitch = prev.pitch + (cur.pitch - prev.pitch) * e;
    }
    if (cur.label && !cur._said) { cur._said = true; hooks.onLabel && hooks.onLabel(cur.label); }
    if (tour.t >= 1) { tour.i++; tour.t = 0; if (tour.i >= k.length) { for (const q of k) q._said = false; tour = null; settle(); hooks.onTour && hooks.onTour(false); } }
  }

  function update(dt) {
    if (fly) {
      fly.t += dt / fly.d; const e = smooth(Math.min(1, fly.t));
      pos.set(fly.a[0] + (fly.b[0] - fly.a[0]) * e, fly.a[1] + (fly.b[1] - fly.a[1]) * e, fly.a[2] + (fly.b[2] - fly.a[2]) * e);
      heading = lerpAng(fly.a[3], fly.b[3], e); pitch = fly.a[4] + (fly.b[4] - fly.a[4]) * e;
      if (fly.t >= 1) { fly = null; settle(); }
    } else if (tour) stepTour(dt);
    else {
      const h = rad(heading); let f = 0, s = 0, turn = 0;
      if (keys.has('KeyW') || keys.has('ArrowUp')) f += 1; if (keys.has('KeyS') || keys.has('ArrowDown')) f -= 1;
      if (keys.has('KeyD')) s += 1; if (keys.has('KeyA')) s -= 1;
      if (keys.has('ArrowLeft') || keys.has('KeyQ')) turn -= 1; if (keys.has('ArrowRight') || keys.has('KeyE')) turn += 1;
      f -= stick.y; s += stick.x * 0.8; if (still) f = s = 0;
      heading += turn * 95 * dt;
      // Shift hurries; a thumb held hard against the rim of the stick breaks into a jog after a moment
      if (stick.id !== null && Math.hypot(stick.x, stick.y) > 0.92) stick.hold += dt; else stick.hold = 0;
      const pace = keys.has('ShiftLeft') || keys.has('ShiftRight') ? 2.6 : 1 + Math.min(1.3, Math.max(0, stick.hold - 0.8));
      const moving = f || s || target || (ride && ride.v > 0.05), x0 = pos.x, z0 = pos.z;
      if (ride) rideStep(dt, f, s);
      else if (f || s) { target = null; const k = walk * pace * dt; move((Math.sin(h) * f + Math.cos(h) * s) * k, (-Math.cos(h) * f + Math.sin(h) * s) * k); }
      else if (target) {
        const dx = target.x - pos.x, dz = target.z - pos.z, d = Math.hypot(dx, dz);
        if (d < 0.12) target = null;
        else { const bx = pos.x, bz = pos.z, v = walk * (target.far ? 2.2 : 1.15), k = Math.min(d, v * dt) / d; move(dx * k, dz * k); if (Math.hypot(pos.x - bx, pos.z - bz) < v * dt * 0.25) { stall += dt; if (stall > 0.35) target = null; } else stall = 0; }
      }
      // (w25) how long he has been pushing at something and not getting on
      pushed = (f > 0 || s || target) && Math.hypot(pos.x - x0, pos.z - z0) < 0.15 * walk * dt ? pushed + dt : side && pushed > LONG ? pushed : 0;
      // up and down the stairs the eye follows the feet, a little behind them
      if (floorAt && moving) pos.y += (feet + EYE - pos.y) * Math.min(1, dt * 12);
    }
    apply();
  }
  apply();
  return {
    update, pos,
    get heading() { return heading; }, get pitch() { return pitch; }, get feet() { return feet; },
    get busy() { return !!(tour || fly || target || stick.id !== null || look.id !== null || keys.size || (ride && ride.v > 0.05)); },
    get touring() { return !!tour; },
    /** is he being walked just now: a key, the stick or a tap's mark (looking round is not walking) */
    get walking() { return !!(target || stick.x || stick.y || ['KeyW', 'KeyA', 'KeyS', 'KeyD', 'ArrowUp', 'ArrowDown'].some(k => keys.has(k))); },
    setPose(x, y, z, h, p) { cancelAuto(); fly = null; pos.set(x, y, z); heading = h; pitch = p; settle(); apply(); },
    /** another place to walk in (a world's one walker): its solids, and whichever of bounds, area, floor, speed, tapRange it has */
    setWorld(o = {}) {
      cancelAuto(); fly = null; file(o.solids || []); extra = o.extra || [];
      bounds = o.bounds || WIDE; area = o.area || null; inside = o.inside || null; turned = o.turned || null; side = 0; blockedAt = null; floorAt = o.floor || null; walk = o.speed || SPEED; tapRange = o.tapRange || 9; still = !!o.still;
      settle();
    },
    /** (run 10) get on the scooter (max: its top speed, m/s) or off it (null) */
    setRide(max) { ride = max ? { v: 0, max } : null; target = null; },
    get riding() { return ride ? { v: ride.v, max: ride.max } : null; },
    /** the solids that come and go (his own car, standing where this drive ended) */
    setExtra(list) { extra = list || []; },
    /** hands off: whatever was held, pushed or walked towards is let go (the page took the walker's turn away) */
    letGo() { cancelAuto(); keys.clear(); if (stick.id !== null) { stick.id = null; stick.x = stick.y = 0; stick.hold = 0; hooks.onStick && hooks.onStick(stick, false); } look.id = null; },
    /** what stands in the walker's way round a point (for a page's checks) */
    solidsNear(x, z) { return [...around(x, z)]; },
    /** (A1) could he stand at (x, z), as the walker itself tests it */
    standable,
    /** (A1e) from ground at height y beside it, could he step to (x, z)? the height he stands at there, or null */
    reach(x, z, y) { const was = feet; feet = y; const f = standable(x, z) ? (floorAt ? floorAt(x, z, y) : 0) : null; feet = was; return f; },
    getPose() { return [+pos.x.toFixed(2), +pos.y.toFixed(2), +pos.z.toFixed(2), Math.round(((heading % 360) + 360) % 360), Math.round(pitch)]; },
    startTour, stopTour: cancelAuto,
  };
}
