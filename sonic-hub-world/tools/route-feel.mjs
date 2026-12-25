// How a route drives, measured off the page with the page's own driving (engine/world/drive.js, stepped 0.05 s as the
// checks step it, the world's clock from 0): what places/south-bay/checks.mjs measures of a driven route's motion — the
// speed against the street's, the lean, the wheel, body and nose on a straight, the wheel's swings, its rate, how fast
// the sideways push grows, the foot on the pedals, the stops, the red lights, the lane, the slope in the parking
// structure and over the freeways — against the limits both read (tools/route-feel.json).
// The bake (data/world.py) runs it on every route it builds; a route over a limit is held, the measure its reason.
//   node tools/route-feel.mjs <routes.json-like list file | world dir> [id,id…] [--clock s]  → JSON {id: {m, why}} on stdout
// Nothing in it depends on a clock or a random: the same route gives the same numbers on every run.
import fs from 'fs';
import { readRoute, setupDrive } from '../engine/world/drive.js';
import { signalState, CYCLE, setYellows } from '../engine/world/signals.js';

export const LIMITS = JSON.parse(fs.readFileSync(new URL('./route-feel.json', import.meta.url)));
const deg = 180 / Math.PI;

/** where a route is measured on the straight (the browser's checks ask the same function): with more than S.metres of straight
 *  in all, on every straight; with less, on its longest one if that has S.longestAtLeast m, the bounds the same; with less
 *  still it is NOT MEASURED there, and said so by name. (B2, the conductor's ruling of 23/12/2026: two food places 370–870 m
 *  from his Gardena home. A test with nothing long enough to measure on has not found a fault. 120 m is his choice, GUESSED.)
 *  → { by: 'all' | 'longest' | 'none', on: [[from, to], …], total, longest } */
export function straightOf(straight, S = LIMITS.straight) {
  const total = straight.reduce((a, [p, q]) => a + q - p, 0), best = straight.reduce((a, e) => !a || e[1] - e[0] > a[1] - a[0] ? e : a, null), longest = best ? best[1] - best[0] : 0;
  return total > S.metres ? { by: 'all', on: straight, total, longest } : longest >= S.longestAtLeast ? { by: 'longest', on: [best], total, longest } : { by: 'none', on: [], total, longest };
}

/** one route (as a route file holds it) driven by itself from end to end → its measures, as the checks take them */
export function feel(json, clock0 = 0) {
  const R = readRoute(json), D = setupDrive(); D.setRoute(R); D.go(); const st = D.state;
  const at = (arr, s) => { let i = 0; while (i < R.n - 2 && R.s[i + 1] <= s) i++; return arr[i]; };
  const ST = straightOf(R.straight), onStraight = s => ST.on.some(([a, b]) => s >= a && s <= b);
  const m = { t: 0, arrived: false, over: 0, lean: 0, off: 0, straightM: ST.total, straightBy: ST.by, straightLongest: ST.longest, wheelOnStraight: 0, rollOnStraight: 0,
    sideOnStraight: 0, yawOnStraight: 0, swings: 0, moving: 0, pedal: 0, jerk: 0, wheelRate: 0, wheelRateAt: '', sideJerk: 0, sideJerkAt: '', events: R.ctl.length + R.turns.length,
    stops: {}, redRun: [], grade: 0, push: 0, pushAt: '', yTop: 0, garGrade: 0, garGradeRate: 0, gate: false };
  for (const c of R.ctl) if (c.kind === 1) m.stops[c.at] = 99;
  const gate = R.ctl.find(c => c.kind === 2); m.gate = !!gate;
  const arrives = !!gate && gate.at > R.length / 2;                               // (a route that ends up the structure meets its gate near its end; one from it, near its start: the checks' own rule)
  const inGarage = () => !gate || (arrives ? st.s > gate.at - 5 : st.s < gate.at + 5);
  let t = clock0, prev = st.s, gPrev = st.grade, pGrade = st.grade, pSide = st.v * st.v * Math.tan(st.wheel / 14.6) / 2.775, wLast = 0, wDir = 0, aSide = 0, pAcc = 0, pWheel = st.wheel * deg, pHead = st.heading;   // (the push and the wheel it begins with: nought where it stands; a drive that begins on the move, `edge` in, has them already)
  for (let k = 0; k < 60000 && !m.arrived; k++) {
    t += 0.05; D.update(0.05, t, {}); m.t += 0.05;
    if (st.v > 0.5) { const push = st.v * Math.abs(st.grade - gPrev) / 0.05; if (push > m.push) { m.push = push; m.pushAt = `${Math.round(st.s)} m at ${Math.round(st.v * 3.6)} km/h`; } }
    m.grade = Math.max(m.grade, Math.abs(st.grade)); m.yTop = Math.max(m.yTop, st.y); gPrev = st.grade;
    if (gate && inGarage()) { m.garGrade = Math.max(m.garGrade, Math.abs(st.grade)); m.garGradeRate = Math.max(m.garGradeRate, Math.abs(st.grade - pGrade) / 0.05); } pGrade = st.grade;
    const v = st.v, kap = Math.abs(at(R.k, st.s));
    m.over = Math.max(m.over, v - at(R.cap, st.s)); m.lean = Math.max(m.lean, v * v * kap); m.off = Math.max(m.off, Math.abs(st.lat));
    const w = st.wheel * deg;
    if (wDir === 0) { if (Math.abs(w) > 2) { wDir = w > 0 ? 1 : -1; wLast = w; } }
    else if (wDir > 0) { if (w > wLast) wLast = w; else if (wLast - w > 2) { m.swings++; wDir = -1; wLast = w; } }
    else { if (w < wLast) wLast = w; else if (w - wLast > 2) { m.swings++; wDir = 1; wLast = w; } }
    if (v > 0.5) m.moving += 0.05;
    if (onStraight(st.s)) {
      m.wheelOnStraight = Math.max(m.wheelOnStraight, Math.abs(w)); m.rollOnStraight = Math.max(m.rollOnStraight, Math.abs(st.roll) * deg);
      m.sideOnStraight = Math.max(m.sideOnStraight, v * v * kap); m.yawOnStraight = Math.max(m.yawOnStraight, Math.abs(st.heading - pHead) / 0.05 * deg);
    }
    const side = st.acc > 0.3 ? 1 : st.acc < -0.3 ? -1 : 0; if (side && side !== aSide) { if (aSide) m.pedal++; aSide = side; }
    m.jerk = Math.max(m.jerk, Math.abs(st.acc - pAcc) / 0.05); pAcc = st.acc; pHead = st.heading;
    const wr = Math.abs(w - pWheel) / 0.05; if (wr > m.wheelRate) { m.wheelRate = wr; m.wheelRateAt = `${Math.round(st.s)} m at ${Math.round(v * 3.6)} km/h`; } pWheel = w;
    const push = v * v * Math.tan(st.wheel / 14.6) / 2.775, sj = Math.abs(push - pSide) / 0.05;
    if (v > LIMITS.sideJerkAbove && sj > m.sideJerk) { m.sideJerk = sj; m.sideJerkAt = `${Math.round(st.s)} m at ${Math.round(v * 3.6)} km/h`; } pSide = push;
    for (const c of R.ctl) {
      if (c.kind === 1) { if (st.s > c.at - 2.5 && st.s < c.at + 1) m.stops[c.at] = Math.min(m.stops[c.at], v); }
      else if (c.kind === 0 && prev < c.at + LIMITS.red.line && st.s >= c.at + LIMITS.red.line && signalState(c.junction, c.group, t) === 0) m.redRun.push(c.at);
    }
    prev = st.s; m.arrived = st.phase === 'arrived';
  }
  m.perMin = m.swings / (m.moving / 60);
  if (ST.by === 'none') m.wheelOnStraight = m.rollOnStraight = m.sideOnStraight = m.yawOnStraight = null;   // (not measured is not nought)
  return m;
}

/** every signal of a route met at every part of its cycle → [{at, junction, group, from, clock, kmh, clocks, of}]: each line
 *  the nose passes (LIMITS.red.line past it) while its light is red (CVC 21453). A drive is a function of its start clock
 *  alone (no random in it; the signals repeat every CYCLE s), and where the car stands — the route's start, a stop sign, a
 *  parking structure's gate — it forgets how it came (it leaves standing, the same way whenever it got there). So the
 *  route is driven in runs, from each such place to the next, each run from start clocks every LIMITS.red.step s over a
 *  whole cycle: every light is met at every phase its run can bring it to, whatever came before (a run from the route's
 *  start is the whole drive the page makes from that clock). The same drive.js and the same test as feel()'s drive. */
export function reds(json, L = LIMITS.red) {
  const R = readRoute(json), D = setupDrive(), st = D.state, found = new Map(), runs = R.ctl.filter(c => c.kind === 1 || c.kind === 2).map(c => c.at);
  const from = [0, ...runs], n = Math.round(CYCLE / L.step);
  for (let r = 0; r < from.length; r++) {
    const p = from[r], end = r + 1 < from.length ? from[r + 1] : Infinity, lights = R.ctl.filter(c => c.kind === 0 && c.at > p - 1 && c.at <= end);
    if (!lights.length) continue;
    for (let q = 0; q < n; q++) {
      const t0 = q * L.step; D.setRoute(R, { s: p ? p - 0.3 : 0 }); D.go();
      let t = t0, prev = st.s;
      for (let k = 0; k < 40000 && st.phase === 'driving' && prev <= end + 1; k++) {
        t += 0.05; D.update(0.05, t, {});
        for (const c of lights) if (prev < c.at + L.line && st.s >= c.at + L.line && signalState(c.junction, c.group, t) === 0) {
          const key = c.at, f = found.get(key) || { at: c.at, junction: c.junction, group: c.group, from: p, clock: t0, kmh: 0, clocks: 0, of: n };
          f.clocks++; f.kmh = Math.max(f.kmh, Math.round(st.v * 36) / 10); found.set(key, f);
        }
        prev = st.s;
      }
    }
  }
  return [...found.values()];
}

/** a route's measures over the limits → [why, …], in the checks' words (empty: within every one) */
export function faults(id, m, L = LIMITS) {
  const why = [], S = L.straight, r2 = x => x.toFixed(2);
  if (!m.arrived) why.push(`the car does not arrive by itself (stopped after ${Math.round(m.t)} s)`);
  if (!(m.over < L.over)) why.push(`faster than the street allows by ${r2(m.over)} m/s (limit ${L.over})`);
  if (!(m.lean < L.lean)) why.push(`leans in a bend: ${r2(m.lean)} m/s² sideways (limit ${L.lean})`);
  if (m.straightBy !== 'none' && !(m.wheelOnStraight < S.wheel && m.rollOnStraight < S.roll && m.sideOnStraight < S.side && m.yawOnStraight < S.yaw))
    why.push(`on a straight street it does not go straight: ${Math.round(m.straightBy === 'all' ? m.straightM : m.straightLongest)} m of straight, the wheel ${m.wheelOnStraight.toFixed(1)}° (${S.wheel}), the body ${r2(m.rollOnStraight)}° (${S.roll}), ${r2(m.sideOnStraight)} m/s² sideways (${S.side}), the nose ${r2(m.yawOnStraight)}°/s (${S.yaw})`);
  if (!(m.perMin < L.swingsPerMin)) why.push(`the wheel is sawn at: ${m.perMin.toFixed(1)} turns of its direction a minute (limit ${L.swingsPerMin})`);
  if (!(m.wheelRate < L.wheelRate)) why.push(`the wheel is sawn at: it turns ${Math.round(m.wheelRate)}°/s (limit ${L.wheelRate}; at ${m.wheelRateAt})`);
  if (!(m.sideJerk < L.sideJerk)) why.push(`the wheel is sawn at: the sideways push grows by ${r2(m.sideJerk)} m/s³ (limit ${L.sideJerk}; at ${m.sideJerkAt})`);
  if (!(m.pedal <= L.pedal.perEvent * m.events + L.pedal.more && m.jerk < L.jerk)) why.push(`the foot hunts between the pedals: ${m.pedal} changes for ${m.events} signals, signs and turns, the push growing ${m.jerk.toFixed(1)} m/s³ (limit ${L.jerk})`);
  const stops = Object.entries(m.stops).filter(([, v]) => !(v < L.stop));
  if (stops.length) why.push(`no full stop at a stop sign: ${stops.map(([a, v]) => `${Math.round(a)} m down to ${r2(v)} m/s`).join(', ')}`);
  if (m.redRun.length) why.push(`over a line on red at ${m.redRun.map(Math.round).join(', ')} m`);
  if (m.reds && m.reds.length) why.push(`over a line on red from some start clocks: ${m.reds.map(f => `${Math.round(f.at)} m (signal ${f.junction}/${f.group}; the run from ${Math.round(f.from)} m, first from clock ${f.clock} s; up to ${f.kmh} km/h; ${f.clocks} of ${f.of} clocks)`).join(', ')}`);
  if (!(m.off < L.lane)) why.push(`leaves its lane's line by ${m.off.toFixed(3)} m (limit ${L.lane})`);
  if (m.gate && !(m.garGrade * deg < L.garage.grade && m.garGradeRate * deg < L.garage.gradeRate))
    why.push(`the parking structure's slope does not come and go gently: ${(m.garGrade * deg).toFixed(2)}° (${L.garage.grade}), changing ${(m.garGradeRate * deg).toFixed(2)}°/s (${L.garage.gradeRate})`);
  if ((/^att-anza-/.test(id) || m.yTop > L.freeways.above) && !(m.yTop > L.freeways.above && m.grade * deg < L.freeways.grade && m.push < L.freeways.push))
    why.push(`over the freeways the slope does not come and go gently: up to ${m.yTop.toFixed(1)} m, ${(m.grade * deg).toFixed(2)}° (${L.freeways.grade}), a change of slope pushes ${r2(m.push)} m/s² (limit ${L.freeways.push}; at ${m.pushAt})`);
  return why;
}

if (process.argv[1] && new URL(import.meta.url).pathname === fs.realpathSync(process.argv[1])) {
  const args = process.argv.slice(2), ci = args.indexOf('--clock'), clock0 = ci >= 0 ? +args.splice(ci, 2)[1] : 0;
  const yi = args.indexOf('--yellow'), yfile = yi >= 0 ? args.splice(yi, 2)[1] : null;
  const [src, ids] = args, want = ids ? new Set(ids.split(',')) : null;
  // each signal's yellow (the bake passes its table; a baked world's index.json has it), as the page sets it
  setYellows(yfile ? JSON.parse(fs.readFileSync(yfile)) : fs.statSync(src).isDirectory() && fs.existsSync(`${src}/index.json`) ? JSON.parse(fs.readFileSync(`${src}/index.json`)).yellow : null);
  const list = fs.statSync(src).isDirectory()
    ? JSON.parse(fs.readFileSync(`${src}/routes.json`)).filter(r => !want || want.has(r.id)).map(r => JSON.parse(fs.readFileSync(`${src}/routes/${r.id}.json`)))
    : JSON.parse(fs.readFileSync(src)).filter(r => !want || want.has(r.id));
  const out = {};
  for (const r of list) {
    const m = feel(r, clock0); m.reds = reds(r); const round = x => typeof x === 'number' ? Math.round(x * 1000) / 1000 : x;
    out[r.id] = { m: Object.fromEntries(Object.entries(m).map(([k, v]) => [k, Array.isArray(v) ? v.map(round) : v && typeof v === 'object' ? Object.fromEntries(Object.entries(v).map(([a, b]) => [a, round(b)])) : round(v)])), why: faults(r.id, m) };
  }
  process.stdout.write(JSON.stringify(out) + '\n');
}
