// The bench's drive (xsec, round 7; places/south-bay/data/bench.py): a short route through one freeway terminal driven
// with the page's own driving (engine/world/drive.js, stepped 0.05 s from clock 0, as tools/route-feel.mjs drives a
// whole route), the same limits (tools/route-feel.json), each measure kept only while the car is within the stretch
// [s0, s1] of the route — the terminal's zone; before it the car has pulled away from rest and come up to speed.
//   node tools/bench-feel.mjs <list.json: [{route, s0, s1}]>  → JSON [{id, m, why}] on stdout
import fs from 'fs';
import { readRoute, setupDrive } from '../engine/world/drive.js';

const L = JSON.parse(fs.readFileSync(new URL('./route-feel.json', import.meta.url)));
const deg = 180 / Math.PI;

// The car's speed where the short route begins (xsec2): a short route that starts from rest comes to an entrance slower
// than the whole route does (S12: 38 km/h against 45 — v³ ×1.66 in the sideways jerk), so the bench lied there. With
// `whole` (a whole route's file, as the bake drove it), the whole route is driven from its start as the bake drives it
// and the short route is begun AT SPEED: the whole route's speed at the point nearest the short route's start (jump(0),
// then that speed; the drive goes on from there by its own rules).
const traces = new Map();
function wholeTrace(file) {
  if (traces.has(file)) return traces.get(file);
  const R = readRoute(JSON.parse(fs.readFileSync(file))), D = setupDrive(); D.setRoute(R); D.go(); const st = D.state, out = [];
  let t = 0; for (let k = 0; k < 60000 && st.phase !== 'arrived'; k++) { t += 0.05; D.update(0.05, t, {}); if (k % 4 === 0) out.push([st.x, st.z, st.v]); }
  traces.set(file, out); return out;
}
export function speedNear(file, x, z) {
  let best = null; for (const [px, pz, v] of wholeTrace(file)) { const d = (px - x) ** 2 + (pz - z) ** 2; if (!best || d < best[0]) best = [d, v]; }
  return best && best[0] < 30 * 30 ? best[1] : null;
}

export function zoneFeel(json, s0, s1, v0 = null) {
  const R = readRoute(json), D = setupDrive(); D.setRoute(R); const st = D.state;
  if (v0 !== null) { D.jump(0); st.v = v0; } else D.go();
  const at = (arr, s) => { let i = 0; while (i < R.n - 2 && R.s[i + 1] <= s) i++; return arr[i]; };
  const m = { over: 0, overAt: '', lean: 0, leanAt: '', off: 0, offAt: '', wheelRate: 0, wheelRateAt: '', sideJerk: 0, sideJerkAt: '', push: 0, pushAt: '', vIn: null, vMin: 1e9 };
  let t = 0, gPrev = st.grade, pSide = st.v * st.v * Math.tan(st.wheel / 14.6) / 2.775, pWheel = st.wheel * deg, arrived = false;
  const loc = s => `${Math.round(s)} m at ${Math.round(st.v * 3.6)} km/h`;
  for (let k = 0; k < 60000 && !arrived; k++) {
    t += 0.05; D.update(0.05, t, {});
    const inside = st.s >= s0 && st.s <= s1, v = st.v, w = st.wheel * deg;
    const push = v * v * Math.tan(st.wheel / 14.6) / 2.775, sj = Math.abs(push - pSide) / 0.05, wr = Math.abs(w - pWheel) / 0.05;
    if (inside) {
      if (m.vIn === null) m.vIn = v; m.vMin = Math.min(m.vMin, v);
      const kap = Math.abs(at(R.k, st.s)), ov = v - at(R.cap, st.s), ln = v * v * kap;
      if (ov > m.over) { m.over = ov; m.overAt = loc(st.s); }
      if (ln > m.lean) { m.lean = ln; m.leanAt = loc(st.s); }
      if (Math.abs(st.lat) > m.off) { m.off = Math.abs(st.lat); m.offAt = loc(st.s); }
      if (wr > m.wheelRate) { m.wheelRate = wr; m.wheelRateAt = loc(st.s); }
      if (v > L.sideJerkAbove && sj > m.sideJerk) { m.sideJerk = sj; m.sideJerkAt = loc(st.s); }
      if (v > 0.5) { const p = v * Math.abs(st.grade - gPrev) / 0.05; if (p > m.push) { m.push = p; m.pushAt = loc(st.s); } }
    }
    gPrev = st.grade; pSide = push; pWheel = w; arrived = st.phase === 'arrived';
  }
  const why = [], r2 = x => x.toFixed(2);
  if (!(m.over < L.over)) why.push(`faster than the street allows by ${r2(m.over)} m/s (limit ${L.over}; at ${m.overAt})`);
  if (!(m.lean < L.lean)) why.push(`leans in a bend: ${r2(m.lean)} m/s² sideways (limit ${L.lean}; at ${m.leanAt})`);
  if (!(m.wheelRate < L.wheelRate)) why.push(`the wheel is sawn at: it turns ${Math.round(m.wheelRate)}°/s (limit ${L.wheelRate}; at ${m.wheelRateAt})`);
  if (!(m.sideJerk < L.sideJerk)) why.push(`the wheel is sawn at: the sideways push grows by ${r2(m.sideJerk)} m/s³ (limit ${L.sideJerk}; at ${m.sideJerkAt})`);
  if (!(m.off < L.lane)) why.push(`leaves its lane's line by ${m.off.toFixed(3)} m (limit ${L.lane}; at ${m.offAt})`);
  if (!(m.push < L.freeways.push)) why.push(`a change of slope pushes ${r2(m.push)} m/s² (limit ${L.freeways.push}; at ${m.pushAt})`);
  for (const k of Object.keys(m)) if (typeof m[k] === 'number') m[k] = Math.round(m[k] * 1000) / 1000;
  return { m, why };
}

if (process.argv[1] && new URL(import.meta.url).pathname === fs.realpathSync(process.argv[1])) {
  const list = JSON.parse(fs.readFileSync(process.argv[2]));
  process.stdout.write(JSON.stringify(list.map(q => { const v0 = q.whole && q.a ? speedNear(q.whole, q.a[0], q.a[1]) : null; const f = zoneFeel(q.route, q.s0, q.s1, v0); f.m.v0 = v0 === null ? null : Math.round(v0 * 100) / 100; return { id: q.route.id, ...f }; })) + '\n');
}
