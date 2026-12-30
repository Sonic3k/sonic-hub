/* A car on a route. The route is a path worked out beforehand (a place's data/world.py): what the back axle of a car
   traces when it is driven along the middle of the lane — every half metre its place (to the millimetre), its heading
   and how tightly it is turning — with the speed each stretch allows, where the signals and stop signs are, and how
   far a hand on the wheel may stray from it. The heading and the turning come with the path: taking them from
   neighbouring points of a line kept to the decimetre made the car's nose and its wheel twitch on a straight street.
   By default the car drives itself along it: it keeps the lane, slows for bends, stops at a red light and at a stop
   sign, and parks at the end. With a hand on the wheel the driver chooses the speed and the
   place in the road; the car still follows the route's turnings (other streets are closed to it).
   A route to a place outside the ground (its `edge` 'out') has no stall at its end: the road goes on, and the car holds its
   speed there (the page changes to that place's scene: app.js); one from there (`edge` 'in') begins on the move. */
import { signalState, untilRed } from './signals.js';   // (not tiles.js: that brings three.js, and this runs off the page too — tools/route-feel.mjs)

const WHEELBASE = 2.775, RATIO = 14.6;            // a 2014 Camry: metres between the axles; turns of the wheel per turn of the road wheels
const AXLE = WHEELBASE / 2;                       // the car's middle is this far ahead of the axle the path belongs to
const A_GO = 1.45, A_EASE = 1.7, A_HARD = 3.6, A_SIDE = 1.9, A_RISE = 1.4;   // m/s²: pulling away, braking gently, braking hard, sideways in a bend, up or down where the slope changes (the mouth of a tunnel, a crest)
const A_YELLOW = 3.0;                             // m/s²: the ordinary braking a yellow is timed for — 10 ft/s², ITE's rate behind Table 4D-102(CA)'s minimum yellows (from memory, not read); a 3.5 s yellow is over the line at this rate's go-on distance up to 21 m/s
const J_BRAKE = 3.4, J_GO = 1.6;                  // m/s³: how fast the foot's push grows, on the brake and on the throttle
const NOSE = 0.6;                                 // m: the nose is this far ahead of the line's point when the car stands at it — past it by more, it is over the line (the checks' measure, tools/route-feel.json red.line)
/** the room a car at speed v (m/s), its push now a (m/s², + forwards), takes to stand still braking at A, the foot
    pressing harder at J_BRAKE until it is there */
function stopRoom(v, a, A) {
  const tr = Math.max(0, (a + A) / J_BRAKE), v1 = v + a * tr - J_BRAKE * tr * tr / 2;
  if (v1 <= 0) { let t = 0, x = 0, u = v, q = a; while (u > 0 && t < 5) { x += u * 0.01; u += q * 0.01; q = Math.max(-A, q - J_BRAKE * 0.01); t += 0.01; } return x; }
  return v * tr + a * tr * tr / 2 - J_BRAKE * tr * tr * tr / 6 + v1 * v1 / (2 * A);
}
/** (A3) the most he drives behind a car g metres before his bumper that goes at u: he stops 2.1 m from it, follows 1.4 s behind it,
    and slows for it as he slows for a line (most: … and one he only lets by has him there no sooner than that). Where one has come
    in close before him he lets it go ahead at 2.2 m/s less than its speed, no slower, as long as there is a quarter of a second
    and a metre and a half between them: the gap opens by itself (it took him from 20 m/s to 9 behind a car that went on at 20) */
export const behind = ({ g, v: u, most }, v) => {
  const room = g - 2.1; if (most !== undefined) return most; if (room <= 0.02) return Math.max(0, Math.min(u, v) - 0.6 - (room < 0 ? 0.6 : 0));
  const follow = u + (room - 1.4 * u) / 1.6 + (u < 1 ? 0.25 : 0), ease = u - 2.2 - 2 * Math.max(0, 0.25 * u + 1.5 - room);
  return Math.min(Math.sqrt(u * u + 2 * A_EASE * 0.9 * room), Math.max(0, follow, u > 3 ? ease : 0));
};
/** (A3f) the braking (m/s²) that keeps him off one g metres before him that goes at u and is braking at b itself: b, and what
    takes the difference of their speeds off in the room there is; if it stands before they are even, what stands him behind it.
    No more than what has him at its speed at the place where it is now: that alone (the rule before) takes a car that goes on
    for one that stays, and stood him on the brake for one 99 m ahead that went over into his lane at 17 m/s to his 29 */
export const needs = ({ g, v: u, b = 0 }, v) => {
  const c = v - u, room = Math.max(0.3, g - 1.2); if (c <= 0) return 0;
  const there = (v * v - u * u) / (2 * room); if (u < 0.05) return there;
  return Math.min(there, b * 2 * room / c < u ? b + c * c / (2 * room) : v * v / (2 * (room + u * u / (2 * b))));
};
/** (A3e) all he has to mind of them: the one that holds him down most, and the others behind it (traffic.js aheadOf) */
const leads = l => (l ? [l, ...(l.more || [])] : []);
const OPEN = 120;                                 // m: a rise in the speed the foot can reach that is narrower than this is not taken (gas, then brake again)

/** route: what routes.json holds for one route → the same, ready for use */
export function readRoute(r) {
  const n = r.pts.length >> 1, x = new Float64Array(n), z = new Float64Array(n), s = new Float64Array(n);
  for (let i = 0; i < n; i++) { x[i] = r.pts[2 * i] / 1000; z[i] = r.pts[2 * i + 1] / 1000; if (i) s[i] = s[i - 1] + Math.hypot(x[i] - x[i - 1], z[i] - z[i - 1]); }
  const hd = new Float64Array(n), k = new Float64Array(n);
  for (let i = 0; i < n; i++) { hd[i] = r.hd[i] / 1e5; k[i] = r.k[i] / 1e6; }        // the heading (it runs on past ±180°); + bends to the right
  const wrap = a => { while (a > Math.PI) a -= 2 * Math.PI; while (a < -Math.PI) a += 2 * Math.PI; return a; };
  // how high the path is, where it climbs (the floors of a parking structure), and how steeply: metres up for a metre on
  const y = new Float32Array(n), grade = new Float32Array(n);
  if (r.y) { for (let i = 0; i < n; i++) y[i] = r.y[i] / 1000; for (let i = 0; i < n; i++) { const a = Math.max(0, i - 3), b = Math.min(n - 1, i + 3); grade[i] = (y[b] - y[a]) / Math.max(1e-6, s[b] - s[a]); } }
  const turnUp = i => (i < 4 || i > n - 5 ? 0 : Math.abs(Math.atan(grade[i + 1]) - Math.atan(grade[i - 1])) / Math.max(1e-6, s[i + 1] - s[i - 1]));   // (how fast the slope changes there, a metre; not at the ends, whose slope is read from one side only)
  // the most each metre allows: the street's own limit, what the bend takes without leaning, and what a change of slope takes without lifting him
  const cap = new Float32Array(n); let li = 0, bi = 0;
  const lo = new Float32Array(n), hi = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    while (li + 1 < r.lim.length && r.lim[li + 1][0] <= s[i]) li++;
    while (bi + 1 < r.band.length && r.band[bi + 1][0] <= s[i]) bi++;
    cap[i] = Math.min(r.lim[li][1], Math.sqrt(A_SIDE / Math.max(1e-4, Math.abs(k[i]))), Math.sqrt(A_RISE / Math.max(1e-4, turnUp(i)))); lo[i] = r.band[bi][1]; hi[i] = r.band[bi][2];
  }
  for (let i = n - 2; i >= 0; i--) cap[i] = Math.min(cap[i], Math.sqrt(cap[i + 1] * cap[i + 1] + 2 * A_EASE * (s[i + 1] - s[i])));   // slow in good time for what comes
  // … and no rise in it narrower than 120 m, in the speed the foot can reach (A_GO): between two bends close together a
  // driver holds the speed, not gas then brake again (an opening: the lowest within 60 m either way, then the highest of that)
  { const reach = new Float32Array(n); reach[0] = cap[0];
    for (let i = 1; i < n; i++) reach[i] = Math.min(cap[i], Math.sqrt(reach[i - 1] * reach[i - 1] + 2 * A_GO * (s[i] - s[i - 1])));
    const run = (src, pick) => {                                                    // the highest (pick 1) or lowest (−1) of src within 60 m either way
      const one = order => { const out = new Float32Array(n), dq = []; let h = 0;
        for (const i of order) {
          while (dq.length > h && pick * (src[dq[dq.length - 1]] - src[i]) <= 0) dq.pop();
          dq.push(i); while (Math.abs(s[dq[h]] - s[i]) > 60) h++; out[i] = src[dq[h]];
        }
        return out; };
      const fwd = one([...Array(n).keys()]), back = one([...Array(n).keys()].reverse()), out = new Float32Array(n);
      for (let i = 0; i < n; i++) out[i] = pick > 0 ? Math.max(fwd[i], back[i]) : Math.min(fwd[i], back[i]);
      return out; };
    const opened = run(run(reach, -1), 1); for (let i = 0; i < n; i++) cap[i] = Math.min(cap[i], opened[i]); }
  // (that opening is worked out from the route's start, the car at the profile's speed; where the car is let go below it —
  // after a stop, or held down by a light — the same rule is applied again from where it is: setupDrive's holdFrom)
  return { id: r.id, name: r.name, from: r.frm, to: r.to, home: r.home, park: r.park, by: r.by, note: r.note, open: r.edge === 'out', rolling: r.edge === 'in', n, x, z, s, hd, k, cap, lo, hi, y, grade, length: s[n - 1], ctl: r.ctl.map(([at, kind, junction, group]) => ({ at, kind, junction, group })), turns: r.turns, names: r.names, straight: r.straight || [], wrap };
}

export function setupDrive() {
  let R = null, i0 = 0, hold = null, held = false;   // hold: { v, until } — the most the car aims at until it is past `until` (see holdFrom)
  const st = {
    phase: 'parked',        // parked · driving · arrived
    auto: true, s: 0, v: 0, lat: 0, dev: 0, acc: 0,
    x: 0, z: 0, heading: 0, pitch: 0, roll: 0,
    y: 0, grade: 0,         // how high the car's middle is, and the slope it stands on (radians, + nose up)
    wheel: 0,               // the steering wheel's angle, radians (+ to the right)
    blink: 0,               // −1 left, +1 right
    street: '', waiting: '', next: null, rpm: 700, gear: 'P', held: 0, stops: 0, gates: 0, progress: 0,
  };
  const passed = new Set();   // stop signs already obeyed
  const yellow = new Map();   // a signal's line → what was decided when its yellow was first seen ('stop' or 'go'), until it is green again
  const at = (arr, f) => { const i = Math.min(R.n - 2, Math.max(0, Math.floor(f))), t = f - i; return arr[i] + (arr[i + 1] - arr[i]) * t; };
  const index = s => { let i = i0; while (i < R.n - 2 && R.s[i + 1] <= s) i++; while (i > 0 && R.s[i] > s) i--; i0 = i; return i + (s - R.s[i]) / Math.max(1e-6, R.s[i + 1] - R.s[i]); };
  function place() {
    const f = index(st.s), x = at(R.x, f), z = at(R.z, f), i = Math.floor(f);
    const h0 = R.hd[i], h1 = R.hd[Math.min(R.n - 1, i + 1)], h = h0 + R.wrap(h1 - h0) * (f - i);
    const nx = -Math.sin(h), nz = Math.cos(h);                                     // to the right of travel
    st.x = x + Math.cos(h) * AXLE + nx * st.lat; st.z = z + Math.sin(h) * AXLE + nz * st.lat; st.heading = h + st.dev; index(st.s);
    const g = at(R.grade, f); st.y = at(R.y, f) + g * AXLE; st.grade = Math.atan(g);
    return f;
  }
  /** Let go below the profile (pulling away from a stop, or a light that held the speed down turning green), the car
      takes the same profile it follows when nothing stopped it: the speed the foot can reach from here (A_GO, within the
      road's cap), and no rise in it narrower than OPEN metres. Without this it pulled away towards the street's speed
      inside or just before a turn and braked a few metres on to the turn's own (hueoi-esa at 7497 m, round 6). The
      rise ends where the reachable speed falls again; if it falls back to a low (the turn) within OPEN metres of where
      it first passed that low, the car aims no higher than the low (or the speed it has, if more) until past it. */
  function holdFrom(s0, v0) {
    let j = Math.max(0, Math.floor(index(s0))), r = v0, peak = v0, falling = false, low = Infinity, lowS = s0, upS = null;
    const rise = [];                                                                  // [s, r] while rising: where it first passed a speed
    for (j = j + 1; j < R.n && R.s[j] - s0 < 260; j++) {
      const nr = Math.min(R.cap[j], Math.sqrt(r * r + 2 * A_GO * (R.s[j] - R.s[j - 1])));
      if (!falling) { if (nr < r - 1e-4 && nr < peak) falling = true; else { peak = Math.max(peak, nr); rise.push([R.s[j], nr]); } }
      if (falling) { if (nr < low) { low = nr; lowS = R.s[j]; } else if (nr > low + 0.05) break; }
      r = nr;
    }
    if (!falling) return null;
    upS = s0; for (const [ss, rr] of rise) if (rr >= low) { upS = ss; break; }
    if (v0 >= low) upS = s0;
    return lowS - upS < OPEN ? { v: low, until: lowS } : null;
  }
  function setRoute(route, o = {}) {
    R = route; i0 = 0; passed.clear(); yellow.clear(); hold = null; held = false;
    Object.assign(st, { phase: 'parked', s: o.s ?? 0, v: 0, lat: 0, dev: 0, acc: 0, wheel: 0, blink: 0, waiting: '', gear: 'P', held: 0, stops: 0, gates: 0, pitch: 0, roll: 0 });
    place(); st.street = streetAt(st.s); st.progress = 0;
  }
  const streetAt = s => { let nm = ''; for (const [a, name] of R.names) { if (a <= s) nm = name; else break; } return nm; };

  /** dt seconds on; time: the world's clock (the signals run on it); input: { gas, brake, steer } each 0…1 / −1…1 */
  function update(dt, time, input) {
    if (!R || dt <= 0) return st;
    const f = index(st.s), i = Math.floor(f), kappa = at(R.k, f);
    if (st.phase === 'driving') {
      let want;                                                                    // the speed to be at
      st.waiting = '';
      if (st.auto) {
        want = Math.min(at(R.cap, f), at(R.cap, index(Math.min(R.length, st.s + st.v * 0.8))));   // and what the road asks a moment ahead
        // what lies ahead that may stop us: the end of the route, a red light, a stop sign not yet obeyed
        let stopAt = R.open ? Infinity : R.length - 0.6, why = 'end', floor = 0;   // floor: gone on at a yellow, the least speed that is over the line before the red
        for (const c of R.ctl) {
          const d = c.at - st.s; if (d < -1.5 || d > 140) continue;
          if (c.kind === 1 || c.kind === 2) { if (!passed.has(c.at) && c.at < stopAt) { stopAt = c.at; why = c.kind === 2 ? 'gate' : 'stop'; } continue; }   // a stop sign; the arm at a parking structure's gate
          // Red: stop (CVC 21453). Yellow (CVC 21452): decided ONCE, when the car first sees it — stop if it can at an
          // ordinary rate (A_YELLOW); else go on if, at the speed it has, the nose is over the line before the red; else
          // (a yellow shorter than its speed needs: 3.5 s at 45 mph) stop braking as hard as the car brakes (A_HARD) if
          // that stands it behind the line; else go on. Gone on, it does not slow below the speed that has the nose over
          // the line before the red (a turn past the line would slow it there): the decision is not taken back, and red
          // does not stop a car that has gone on. (Round 7, worker lights: the rule before it weighed go or stop afresh at every step by
          // an estimate of the time to the line that ran short as the car slowed for the turn past the line; it chose go,
          // took it back 8.6 m before the line at 8.1 m/s, when stopping needed 4.0 m/s², and crossed 0.3 s into the red —
          // att-esa at 1694 m from 8 of 16 start clocks.)
          const sig = signalState(c.junction, c.group, time), was = yellow.get(c.at);
          if (sig === 2) { yellow.delete(c.at); continue; }
          if (sig === 1 && !was) {
            const room = d - 0.35, clears = d + NOSE <= st.v * (untilRed(c.junction, c.group, time) - 0.3);
            yellow.set(c.at, stopRoom(st.v, st.acc, A_YELLOW) <= room ? 'stop' : clears ? 'go' : stopRoom(st.v, st.acc, A_HARD) <= room ? 'stop' : 'go');
          }
          if (yellow.get(c.at) === 'go') {
            const left = untilRed(c.junction, c.group, time) - 0.3;
            if (d > -NOSE) floor = Math.max(floor, left > 0.05 ? Math.min(st.v, (d + NOSE) / left) : st.v);
            continue;
          }
          if (d > -NOSE && c.at < stopAt) { stopAt = c.at; why = 'red'; }   // (not yet over the line: it stays behind it)
        }
        const room = stopAt - st.s, free = want; st.room = why === 'end' || why === 'red' || why === 'stop' || why === 'gate' ? room : 1e9;
        if (room < 160) want = Math.min(want, Math.sqrt(Math.max(0, 2 * A_EASE * 0.92 * Math.max(0, room - 0.35))));
        want = Math.max(want, floor);
        let after = false, need = 0, sharp = 0, near = 1e9; for (const l of leads(input.lead)) { const w = behind(l, st.v), n = l.most !== undefined ? Math.max(0, st.v - l.most) / 1.5 : st.v > l.v ? (st.v * st.v - l.v * l.v) / (2 * Math.max(0.3, l.g - 1.2)) : 0; if (w < want) { after = true; want = w; } need = Math.max(need, n); near = Math.min(near, l.g); if (!l.cross && l.g > -0.5) sharp = Math.max(sharp, l.most !== undefined ? n : needs(l, st.v)); }   // (A3: other cars in the way: their distance and their speed; need: the braking that keeps him off them, sharp: off one that is before him on his own way — not one at his side, its nose by his door: his brake does not undo that, its own does)
        // let go below the profile (it stood, or the line ahead held it down and now does not): the profile from here
        const holding = want < free - 0.3 || st.v < 0.05;
        if (held && !holding && st.v < free - 0.5) hold = holdFrom(st.s, st.v);
        held = holding;
        if (hold && st.s >= hold.until) hold = null;
        if (hold) want = Math.min(want, Math.max(hold.v, st.v));
        if (room < 0.6 && st.v < 0.25) {                                            // standing at the line
          st.v = 0; want = 0;
          if (why === 'end') { st.phase = 'arrived'; st.gear = 'P'; }
          else if (why === 'stop') { st.held += dt; st.waiting = 'stop'; if (st.held > 1.6) { passed.add(stopAt); st.held = 0; st.stops++; } }
          else if (why === 'gate') { st.held += dt; st.waiting = 'gate'; if (st.held > 1.5) { passed.add(stopAt); st.held = 0; st.gates++; } }   // the card, the arm going up
          else st.waiting = 'red';
        } else st.held = 0;
        let a = want > st.v ? Math.min(A_GO, (want - st.v) * 1.6) : Math.max(-A_HARD, (want - st.v) * 3.2);
        if (want < 0.4 && st.v < 1.6) a = Math.max(a, -(0.35 + st.v * 0.9));          // the last metre of a stop: the foot eases off the brake
        if (after && need < 0.6 && near > 0.8 * st.v + 2) a = Math.max(-0.28, Math.min(0.28, a));   // (behind another at about its speed: the foot rests, it does not hunt)
        const hard = sharp > 2.8 ? Math.min(7, sharp * 1.3) : 0; if (hard) a = Math.min(a, -hard);                                          // (one stops short before him: as hard as that asks)
        // a foot does not jump on a pedal: the push grows by so much a second (the brake faster than the throttle)
        const most = (a < st.acc ? (hard ? 14 : J_BRAKE) : J_GO) * dt; st.acc += Math.max(-most, Math.min(most, a - st.acc)); st.v = Math.max(0, st.v + st.acc * dt);
        st.lat += (0 - st.lat) * Math.min(1, dt * 0.9); st.dev += (0 - st.dev) * Math.min(1, dt * 2.5);
      } else {
        const gas = input.gas || 0, brake = input.brake || 0;
        const a = gas * (2.4 - st.v * 0.045) - brake * 5.2 - (0.12 + st.v * 0.012) - (gas || st.v > 0.4 ? 0 : 2);
        st.acc += (a - st.acc) * Math.min(1, dt * 6); st.v = Math.max(0, Math.min(31, st.v + st.acc * dt));
        const reach = 0.34 / (1 + st.v * 0.07), aim = (input.steer || 0) * reach;       // how far the nose may swing off the lane's own line
        for (const l of leads(input.lead)) { if (l.most !== undefined) continue; const most = Math.sqrt(2 * 6.5 * Math.max(0, l.g - 0.8)) + l.v; if (st.v > most) { st.v = Math.max(most, st.v - 7.5 * dt); st.acc = Math.min(st.acc, -4); } if (l.g < 0.5) st.v = Math.min(st.v, l.v); }   // (A3: with his own foot on it: the car brakes itself before it would touch another)
        st.dev += (aim - st.dev) * Math.min(1, dt * 3.2);
        st.lat += st.v * Math.sin(st.dev) * dt;
        const lo = at(R.lo, f), hi = at(R.hi, f);
        if (st.lat < lo) { st.lat = lo; if (st.dev < 0) st.dev *= 0.6; st.v *= 1 - Math.min(1, dt * 1.2); }      // the kerb, or the other side's lanes
        if (st.lat > hi) { st.lat = hi; if (st.dev > 0) st.dev *= 0.6; st.v *= 1 - Math.min(1, dt * 1.2); }
        if (!R.open && st.s >= R.length - 0.8) { st.v = 0; st.phase = 'arrived'; st.gear = 'P'; }
      }
      st.s = Math.min(R.length, st.s + st.v * Math.cos(st.dev) * dt / Math.max(0.5, 1 - kappa * st.lat));
      if (R.open && st.s >= R.length - 0.6) st.phase = 'arrived';                   // (still at the road's speed)
      st.gear = st.phase === 'arrived' ? 'P' : 'D';
    } else { st.v = 0; st.acc += (0 - st.acc) * Math.min(1, dt * 5); }
    place();
    // the wheel: what the bend asks of the road wheels, and the driver's own hand on top of it
    const road = Math.atan(WHEELBASE * kappa) + st.dev * 0.9 + (st.auto ? 0 : (input.steer || 0) * 0.05);
    st.wheel += (road * RATIO - st.wheel) * Math.min(1, dt * 12);
    // the body on its springs: it leans out of a bend (about 0.35° for a tenth of g) and dips under the brake, and takes a moment over both
    st.roll += (-st.v * st.v * kappa * 0.006 - st.roll) * Math.min(1, dt * 3); st.pitch += (st.acc * 0.005 - st.pitch) * Math.min(1, dt * 3);
    st.blink = 0; for (const [a, b, dir] of R.turns) if (st.s >= a && st.s <= b) st.blink = dir;
    if (st.phase === 'arrived' || st.phase === 'parked') st.blink = 0;
    st.street = streetAt(st.s); st.progress = st.s / R.length;
    // the engine's turning: a six-speed automatic's saw-tooth, more with the foot down
    const mph = st.v * 2.23694, G = [0, 16, 30, 44, 58, 74, 200]; let g = 1; while (g < 6 && mph > G[g]) g++;
    const span = (mph - G[g - 1]) / (G[g] - G[g - 1]), load = Math.max(0, st.acc) / A_GO;
    const rpm = st.phase === 'driving' ? 780 + (g === 1 ? mph * 95 : 1150 + span * (700 + 900 * load)) + load * 420 : 700;
    st.rpm += (rpm - st.rpm) * Math.min(1, dt * 6);
    st.next = null; for (const [a, b, dir, at] of R.turns) if (b > st.s) { st.next = { in: Math.max(0, (at ?? a + 38) - st.s), dir }; break; }
    return st;
  }
  /** where the street's name changes along the route (its `names`), and the end: [{ s, name }] */
  function checkpoints() {
    if (!R) return [];
    const out = []; let last = null;
    for (const [s, name] of R.names) { if (!name || name === last) continue; last = name; if (s > 1 && s < R.length - 40) out.push({ s, name }); }
    out.push({ s: R.length - 30, name: (R.to || '').split(' · ')[0] || 'Tới nơi', end: true });
    return out;
  }
  /** the car standing where it was left, with no route (he went somewhere straight, and got in): x, z its middle, a the
      way its nose points (radians, atan2(dz, dx)), y the ground under it */
  function park(x, z, a, y = -0.02) {
    R = null; i0 = 0; passed.clear(); yellow.clear(); hold = null; held = false;
    Object.assign(st, { phase: 'parked', s: 0, v: 0, lat: 0, dev: 0, acc: 0, wheel: 0, blink: 0, waiting: '', gear: 'P', held: 0, pitch: 0, roll: 0, x, z, heading: a, y, grade: 0, street: '', next: null, progress: 0 });
  }
  /** the speed the drive's own profile has at s: what the street and the bend allow there, and no more than lets the car
      stop gently (as it brakes for a line, A_EASE) before whatever lies ahead that may stop it — a stop sign, the gate, a
      signal whatever its colour, the end */
  function speedAt(s) {
    let stopAt = R.open ? Infinity : R.length - 0.6;
    for (const c of R.ctl) if (c.at > s + 0.5 && c.at < stopAt) stopAt = c.at;
    return Math.min(at(R.cap, index(s)), Math.sqrt(2 * A_EASE * 0.92 * Math.max(0, stopAt - s - 0.35)));
  }
  /** fast-forward: the car at s at once, at the profile's speed there, driving on — on the lane's line, the wheel, the lean
      and the pitch as the road there asks (no swing of the wheel from where it was); the stop signs and the gate behind
      it are behind it */
  function jump(s) {
    if (!R) return st;
    s = Math.max(0, Math.min(R.length - 30, s)); i0 = 0;
    for (const c of R.ctl) if ((c.kind === 1 || c.kind === 2) && c.at <= s + 0.5) passed.add(c.at);
    const v = speedAt(s); hold = null; held = false; yellow.clear();
    Object.assign(st, { s, v, acc: 0, lat: 0, dev: 0, held: 0, waiting: '', phase: 'driving', gear: 'D' });
    inMotion(place());
    st.street = streetAt(s); st.progress = s / R.length;
    return st;
  }
  /** the car on the move where it is put: the profile's speed there, the wheel and the lean as the road there asks */
  function inMotion(f) {
    const v = st.v = speedAt(st.s), kappa = at(R.k, f);
    st.wheel = Math.atan(WHEELBASE * kappa) * RATIO; st.roll = -v * v * kappa * 0.006; st.pitch = 0;
  }
  return {
    state: st, update, setRoute, park, jump, checkpoints, speedAt: s => (R ? speedAt(s) : 0),
    get route() { return R; },
    go() { if (R && st.phase !== 'driving') { if (st.phase === 'arrived') return; if (R.rolling && st.s < 1) inMotion(place()); st.phase = 'driving'; st.gear = 'D'; } },
    setAuto(v) { st.auto = !!v; },
  };
}
