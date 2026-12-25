// What the other cars do, measured from outside: their bodies as boxes, step by step, against one another, against him and against the
// lights. The checks of a world (places/<world>/checks.mjs) and tools/traffic-bench.mjs read the same numbers.
import { signalState, untilGreen } from '../engine/world/signals.js';
import { CAR_SHAPES } from '../engine/world/carsizes.js';

/** how far two boxes { x, z, a, half, wide } stand in one another, metres (0: apart) */
export function into(p, q) {
  let least = 1e9; for (const [A, B] of [[p, q], [q, p]]) for (const [ux, uz, r] of [[Math.cos(A.a), Math.sin(A.a), A.half], [-Math.sin(A.a), Math.cos(A.a), A.wide / 2]]) {
    const c = Math.cos(B.a), s = Math.sin(B.a), e = Math.abs(ux * c + uz * s) * B.half + Math.abs(-ux * s + uz * c) * B.wide / 2, d = Math.abs((B.x - A.x) * ux + (B.z - A.z) * uz); least = Math.min(least, r + e - d); if (least <= 0) return 0; }
  return least;
}
/** is the road the way w leads into full, from its beginning to a light, of cars that stand (or creep) for that light? c is who would go in */
function queue(T, c, w, time) {
  if (w.lane) return false; let l = w.to, room = 2 * c.half + 2.5, gone = 0; const head = l.cars[0]; if (!head && l.kind === 1 && l.len < 9 && signalState(l.sig, l.group, time) !== 2 && T.cars.some(h => h !== c && h.v < 0.5 && !h.way[h.k].lane && h.way[h.k].to === l)) return true;   /* (a lane before the light too short to stand on: who waits for it stands with his tail out of it) */ if (!head || head.v > 3 || head.s - head.half >= room) return false;
  for (let n = 0; n < 6 && gone < 200; n++) {                                         // (the row of them: bumper to bumper, no gap that would take another, up to the line of a light)
    let back = 0; for (const h of l.cars) { if (h.v > 5) return false; if (h.s - h.half - back > 14) return false; back = h.s + h.half; }
    if (l.len - back > 14 && !(l.kind === 1 && l.len - back < 14)) return false; if (l.kind === 1) return l.cars.length > 0; gone += l.len;
    const last = l.cars[l.cars.length - 1], on = last && last.way[last.k + 1]; if (!on || on.lane) return false; for (const h of on.cars) if (h.v > 5) return false; if (!on.to.cars.length && on.to.kind !== 1) return false; if (!on.to.cars.length) return false; l = on.to; gone += on.len;
  }
  return false;
}
/** does one who waits at a light's red stand across the way w? (before that light there is a lane too short to stand on, a frontage road runs across just behind it: his tail is over it) */
const ONE = { x: 0, z: 0, a: 0, half: 0.6, wide: 2.9 };                             // (a car and half a metre either side of it)
function barred(T, c, w, time) {
  if (w.lane) return false; const { P } = w;
  return T.cars.some(h => {
    if (h === c || h.v > 0.5 || Math.hypot(h.x - c.x, h.z - c.z) > 40) return false; const q = h.way[h.k], l = q.lane ? q : q.to; if (l.kind !== 1 || l.len >= 9 || signalState(l.sig, l.group, time) === 2) return false;
    for (let i = 2; i < P.length; i += 2) { const dx = P[i] - P[i - 2], dz = P[i + 1] - P[i - 1], L = Math.hypot(dx, dz); ONE.a = Math.atan2(dz, dx); for (let s = 0; s < L; s++) { ONE.x = P[i - 2] + dx * s / L; ONE.z = P[i - 1] + dz * s / L; if (into(ONE, h) > 0) return true; } } return false; });
}
export function measure() {
  const m = { t: 0, carS: 0, over: [], him: [], reds: [], stopGap: [], lineGap: [], lineBack: 0, lineOff: [], gapOff: [], headway: [], brake: [], hard: 0, slow: 0, most: 0, appear: [], stuck: [], starved: [], firstMax: [0, 0], behind: [0, 0], standing: 0, moving: 0 }, first = new Map(), was = new Map(), eyeWas = [];
  const body = c => ({ x: c.x, z: c.z, a: c.a, half: c.half - 0.05, wide: c.wide - 0.1 });
  return { m, look(T, dt, time, him, hisBody, seen) {
    m.t += dt; const cars = T.cars, grid = new Map(); m.most = Math.max(m.most, cars.length);
    for (const c of cars) { const k = Math.floor(c.x / 12) * 4096 + Math.floor(c.z / 12); if (!grid.has(k)) grid.set(k, []); grid.get(k).push(c); }
    for (const c of cars) {
      m.carS += dt; const w = was.get(c.id), A = body(c), gx = Math.floor(c.x / 12), gz = Math.floor(c.z / 12);
      for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) for (const h of grid.get((gx + i) * 4096 + gz + j) || []) if (h.id > c.id && Math.abs(h.y - c.y) < 2.5 && (c.x - h.x) ** 2 + (c.z - h.z) ** 2 < 32) { const d = into(A, body(h)); if (d > 0.02) m.over.push([+time.toFixed(1), +c.x.toFixed(1), +c.z.toFixed(1), +d.toFixed(2), c.id, h.id, c.way[c.k].lane ? 'lane' : 'way', h.way[h.k].lane ? 'lane' : 'way', c.way[c.k] === h.way[h.k]]); }
      if (hisBody && Math.abs((hisBody.y || 0) - c.y) < 2.5) { const d = into(A, hisBody); if (d > 0) m.him.push([+time.toFixed(1), +c.x.toFixed(1), +c.z.toFixed(1), +d.toFixed(2), c.id]); }
      const q = c.way[c.k]; if (c.v < 0.1) m.standing += dt; else m.moving += dt;
      if (w) {
        const acc = (c.v - w.v) / dt; if (acc < -0.05) { m.slow++; m.brake.push(-acc); if (-acc > m.hard) m.hard = -acc; }
        const over = q.lane && q.kind === 1 ? [q, q.len - c.s - c.half] : w.q.lane && w.q.kind === 1 && w.q !== q ? [w.q, -1] : null;      // (its nose over the painted line)
        if (over && over[1] <= 0 && (w.q === over[0] ? w.to - c.half > 0 : true) && !(w.q !== over[0] && !w.q.lane && c.k > 0 && c.way[c.k - 1] !== w.q)) { const s = signalState(over[0].sig, over[0].group, time - dt); if (s === 0 && untilGreen(over[0].sig, over[0].group, time - dt) < 34.4) m.reds.push([+time.toFixed(1), +c.x.toFixed(1), +c.z.toFixed(1), c.id]); }
      } else if (seen && m.t > 2 && seen(c.x, c.z)) m.appear.push([+time.toFixed(1), +c.x.toFixed(1), +c.z.toFixed(1)]);
      if (q.lane) {
        const front = q.cars.find(h => h.s > c.s); if (front && front !== c) { const g = front.s - c.s - front.half - c.half; if (c.v < 0.05 && front.v < 0.05 && c.stood > 1 && c.stood < 1.1) { m.stopGap.push(+g.toFixed(2)); if (g > 2.6) m.gapOff.push([+time.toFixed(0), +c.x.toFixed(1), +c.z.toFixed(1), +g.toFixed(1), c.why]); } if (c.v > 5) m.headway.push((g) / c.v); }
        else if (q.kind === 1 && c.v < 0.05 && c.stood > 1 && c.stood < 1.1 && q.len - c.s - c.half < 4 && signalState(q.sig, q.group, time) === 0) { const g = q.len - c.s - c.half; m.lineGap.push(+g.toFixed(2)); if (g > 1.2 && q.hold > 0.5) m.lineBack++; if (g < 0.3 || g > 1.2) m.lineOff.push([+time.toFixed(0), +c.x.toFixed(1), +c.z.toFixed(1), +g.toFixed(2), +(q.hold || 0).toFixed(1), q.id, c.id]); }
      }
      /* first at a line: from when it came to it, nobody before it, to when it left the lane */
      { const D = q.lane && q.kind ? q.len - c.s - c.half - (q.hold || 0) : 99, f = D < 6 && !q.cars.some(h => h.s > c.s); let e = first.get(c.id); if (!f && !(e && e.q === q)) { if (e) first.delete(c.id); } else { if (!e || e.q !== q) first.set(c.id, e = { q, t: 0, full: 0, told: false }); if (!(D < -1.5 && c.v >= 0.3)) e.t += dt;   // (its line may lie well back from the lane's end: gone over it and moving, it stands at it no more)
        if (q.kind !== 1 && c.k + 1 < c.way.length && (queue(T, c, c.way[c.k + 1], time) || barred(T, c, c.way[c.k + 1], time))) e.full += dt;
        /* (A3e, the conductor's ruling of 24/12) at a sign: 60 s — but for the time the road beyond its line was seen to be full of cars standing for a light, or one that stands for a light stands across its way: that is the light's, two rounds of it at the most in all, and counted apart */
        const own = q.kind === 1 ? e.t : e.t - e.full, lim = q.kind === 1 ? 128 : 60; if (own > (m.firstMax[q.kind === 1 ? 0 : 1])) m.firstMax[q.kind === 1 ? 0 : 1] = own; if (q.kind !== 1 && e.t > 60 && own <= 60) { if (!e.behind) { e.behind = true; m.behind[0]++; } m.behind[1] = Math.max(m.behind[1], e.t); }
        if ((own > lim || e.t > 128) && !e.told) { e.told = true; m.starved.push([+time.toFixed(0), +c.x.toFixed(1), +c.z.toFixed(1), q.kind, c.id, q.id, c.no || c.why]); } } }
      if (c.stood > 100 && !m.stuck.some(s => s[0] === c.id)) m.stuck.push([c.id, +c.x.toFixed(1), +c.z.toFixed(1), q.kind, q.lane ? 'lane' : 'way', !!c.forHim]);
      was.set(c.id, { v: c.v, q, to: q.lane ? q.len - c.s : 0 });
    }
    if (seen) { const now = new Set(cars.map(c => c.id)); for (const [id, w] of was) if (!now.has(id)) { first.delete(id); if (w.x !== undefined && seen(w.x, w.z)) m.appear.push(['gone', w.x, w.z]); was.delete(id); } for (const c of cars) Object.assign(was.get(c.id), { x: c.x, z: c.z }); }
  },
  sum() { const p = (a, f) => (a.length ? [...a].sort((x, y) => x - y)[Math.min(a.length - 1, Math.floor(a.length * f))] : null), r = v => (v === null ? null : +v.toFixed(2)); return { minutes: +(m.t / 60).toFixed(1), carMinutes: Math.round(m.carS / 60), pairs: new Set(m.over.map(q => q[4] + '-' + q[5])).size, gapIn: m.stopGap.length ? m.stopGap.filter(g => g >= 1.6 && g <= 2.6).length / m.stopGap.length : 1, lineBack: m.lineBack, lineOff: m.lineOff, gapOff: m.gapOff, lineIn: m.lineGap.length ? m.lineGap.filter(g => g >= 0.3 && g <= 1.2).length / m.lineGap.length : 1, most: m.most, into: m.over.length, intoAt: m.over.filter((q, k, a) => a.findIndex(o => o[4] === q[4] && o[5] === q[5]) === k).slice(0, 8), him: m.him.length, himAt: m.him.slice(0, 5), reds: m.reds.length, redsAt: m.reds.slice(0, 4), standing: [r(p(m.stopGap, 0)), r(p(m.stopGap, 0.5)), r(p(m.stopGap, 0.9999)), m.stopGap.length], line: [r(p(m.lineGap, 0)), r(p(m.lineGap, 0.5)), r(p(m.lineGap, 0.9999)), m.lineGap.length], headway: [r(p(m.headway, 0)), r(p(m.headway, 0.001)), r(p(m.headway, 0.01)), m.headway.length], brake99: r(p(m.brake, 0.99)), hardest: r(m.hard), appeared: m.appear.length, appearedAt: m.appear.slice(0, 4), starved: m.starved.length, starvedAt: m.starved.slice(0, 6), firstMax: m.firstMax.map(t => +t.toFixed(0)), behind: m.behind.map(t => +t.toFixed(0)), stuck: m.stuck.length, stuckAt: m.stuck.slice(0, 6), share: +(m.standing / (m.standing + m.moving)).toFixed(2) }; } };
}
export const sizeOf = k => CAR_SHAPES[k];
