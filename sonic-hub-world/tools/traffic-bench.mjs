// The other cars, off the page: a world's lanes (its tiles' `tr`), the page's own driving of them (engine/world/traffic.js), his car driven
// along a route by the page's own driving of it (engine/world/drive.js) or he standing at a point, many minutes in some seconds; and
// every lane's line laid against what the tiles draw beside it. Nothing depends on a clock: the same seed, the same numbers.
//   node tools/traffic-bench.mjs route <route id> [minutes] [seed] [hour]     his car along it, again and again
//   node tools/traffic-bench.mjs stand <x,z> [minutes] [seed] [hour]          he stands there
//   node tools/traffic-bench.mjs lines                                         no lane over a walk, a median, a building, a parked car
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';
import { makeTraffic, FAR, BACK, NEAR2, nearOf, sightOf } from '../engine/world/traffic.js';
import { readRoute, setupDrive } from '../engine/world/drive.js';
import { setYellows } from '../engine/world/signals.js';
import { measure } from './traffic-measure.mjs';

const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'places');
export function world(place = 'south-bay') {
  const dir = process.env.TRAFFIC_WORLD || path.join(ROOT, place, 'world'), index = JSON.parse(fs.readFileSync(path.join(dir, 'index.json'))), T = index.tile, have = new Set(index.tiles.map(t => t[0] + '_' + t[1])), held = new Map(); setYellows(index.yellow);
  const tile = k => JSON.parse(fs.readFileSync(path.join(dir, 'tiles', k + '.json'))), roads = k => { if (!held.has(k)) { const t = tile(k); held.set(k, t.tr ? { i: t.i, j: t.j, tr: t.tr, tx: t.tx } : { i: t.i, j: t.j }); } return held.get(k); };   // (its lanes are kept, all else of a square is read when asked for: a whole world held is most of a gigabyte)
  return { dir, T, have, tile, roads, route: id => readRoute(JSON.parse(fs.readFileSync(path.join(dir, 'routes', id + '.json')))), routes: JSON.parse(fs.readFileSync(path.join(dir, 'routes.json'))),
    /** the squares round a point put into the traffic, those far off taken out, as the page holds them */
    around(tr, x, z, keep = 2) { const ci = Math.floor(x / T), cj = Math.floor(z / T), came = new Set(); for (let i = -keep; i <= keep; i++) for (let j = -keep; j <= keep; j++) { const k = (ci + i) + '_' + (cj + j); if (have.has(k) && !tr.has(k) && roads(k).tr) { tr.addTile(k, ci + i, cj + j, roads(k).tr); tr.addLaps(k, roads(k).tx); came.add(k); } } for (const k of tr.keys()) { const [i, j] = k.split('_').map(Number); if (Math.abs(i - ci) > keep + 1 || Math.abs(j - cj) > keep + 1) tr.dropTile(k); } return came; } };
}
/** his car's way ahead, as the page gives it (engine/world/app.js hisWay) */
export function hisWay(R, st) { const out = [], most = sightOf(st.v); let i = 0, j = R.n - 1; while (i < j) { const m = (i + j) >> 1; if (R.s[m] < st.s) i = m + 1; else j = m; } for (let k = i; k < R.n; k++) { const d = R.s[k] - st.s; if (d > most) break; if (out.length && d - out[out.length - 1][3] < (d > 60 ? 1.5 : 1)) continue; out.push([R.x[k] + Math.cos(R.hd[k]) * 1.3875, R.z[k] + Math.sin(R.hd[k]) * 1.3875, R.hd[k], d]); } return out; }

export function run(W, o) {
  const tr = makeTraffic({ seed: o.seed ?? 1, tile: W.T }), M = measure(), dt = 0.05, D = o.route ? setupDrive() : null, R = o.route ? W.route(o.route) : null, st = D && D.state, out = { drives: 0, held: 0, worstHeld: 0, his: [], pedal: 0, side_: 0, hisBrake: 0 }; let t = (o.clock ?? 0), first = true, stood = 0; if (D) { D.setRoute(R); D.go(); if (o.from) D.jump(o.from); }
  const t0 = performance.now(); let msMax = 0, ms = 0, n = 0, near = 0;
  for (let k = 0; k < o.minutes * 60 / dt; k++) {
    t += dt; let him, eye, body = null;
    if (D) {
      const way = hisWay(R, st), lead = tr.aheadOf(way, st.v, 2.42, 1.83, st.y); D.update(dt, t, { lead }); if (st.phase === 'arrived') { out.drives++; D.setRoute(R); D.go(); first = true; }
      const w2 = way.filter(p => p[3] > 2 && p[3] < Math.min(st.v * 5 + 6, (st.room ?? 1e9) + 1)); him = [{ x: st.x, z: st.z, y: st.y, a: st.heading, v: st.v, half: 2.42, wide: 1.83, drives: st.phase === 'driving' && !st.waiting, behind: lead ? lead.id : 0, ahead: w2.map(p => [p[0], p[1], Math.max(0, p[3] - 2.42) / Math.max(1.5, st.v)]) }]; eye = { x: st.x, z: st.z, dx: Math.cos(st.heading), dz: Math.sin(st.heading), cos: Math.cos(0.85) }; body = { x: st.x, z: st.z, y: st.y, a: st.heading, half: 2.37, wide: 1.73 };
      { const p = st.acc > 0.3 ? 1 : st.acc < -0.3 ? -1 : 0; if (p && p !== out.side_) { if (out.side_) out.pedal++; out.side_ = p; } out.hisBrake = Math.max(out.hisBrake, -st.acc); }
      stood = st.v < 0.05 && !st.waiting ? stood + dt : 0; if (stood > 0) out.held += dt; if (stood > out.worstHeld) { out.worstHeld = stood; out.heldAt = [Math.round(st.s), +st.x.toFixed(1), +st.z.toFixed(1)]; }
    } else { const [x, z] = o.at, a = k * dt * 0.1; him = [{ x, z, y: 0.12, a: 0, v: 0, half: 0.3, wide: 0.6, foot: true, ahead: [] }]; body = { x, z, y: 0.12, a: 0, half: 0.2, wide: 0.4 }; eye = { x, z, dx: Math.cos(a), dz: Math.sin(a), cos: Math.cos(0.85) }; if (o.car) { const p = o.car; him.push({ x: p.x, z: p.z, y: 0, a: p.a, v: 0, half: 2.42, wide: 1.83, parked: true, ahead: [] }); body = { x: p.x, z: p.z, y: 0, a: p.a, half: 2.37, wide: 1.73 }; } }   // (o.car: his own car stands parked there, he beside it: what goes into it is what the measure counts)
    const came = k % 8 === 0 || first ? W.around(tr, eye.x, eye.z) : null, q0 = performance.now(); tr.step(dt, t, { him, eye, hour: o.hour || 'sang', came: null }, first); const q = performance.now() - q0; if (!first) { ms += q; n++; msMax = Math.max(msMax, q); } void came;
    const seen = first ? null : (x, z) => { const ux = x - eye.x, uz = z - eye.z, d = Math.hypot(ux, uz); return d < FAR - 12 && (d < BACK - 12 || (ux * eye.dx + uz * eye.dz) / d > Math.cos(0.8)); };
    M.look(tr, dt, t, him, body, seen); near += tr.cars.filter(c => Math.hypot(c.x - eye.x, c.z - eye.z) < 150).length; if (o.each) o.each(tr, t, him, st); first = false;
  }
  return { ...M.sum(), ...out, held: Math.round(out.held), near: +(near / (o.minutes * 60 / dt)).toFixed(1), stepMs: +(ms / n).toFixed(3), stepMsMax: +msMax.toFixed(1), s: Math.round((performance.now() - t0) / 1000), stats: tr.stats() };
}

/** (w46) a knot made on purpose in his way: two cars laid across one another where two ways of a crossing cross on his path, 25 to 60 m before him, so that neither can go and he sees both → { at: his metres then (null: none could be made), longest: the longest he stood,
    by: the seconds until he was 120 m on (null: never, in `most` seconds) } */
export function knot(W, id, { seed = 1, hour = 'sang', from = 300, most = 300 } = {}) {
  const R = W.route(id), p = {}, out = { at: null, longest: 0, by: null }, over = {}; let t0 = 0, stood = 0;
  const lay = (c, w, s) => { Object.assign(c, { way: [w.from, w, w.to], k: 1, s, v: 0, acc: 0, go: null, gate: null, give: null }); c.lets.clear(); };
  const make = (tr, t, st) => {
    const way = hisWay(R, st).filter(q => q[3] > 25 && q[3] < 60), seen = new Set(); if (!way.length) return;
    for (const c of tr.cars) for (const w of c.way) { if (w.lane || seen.has(w)) continue; seen.add(w);
      for (const m of tr.laps(w)) { const a = (m.a0 + m.a1) / 2, b = (m.b0 + m.b1) / 2; if (m.same || m.way.lane || a < 2 || b < 2 || a > w.len - 2 || b > m.way.len - 2) continue; tr.at(w, a, p); if (!way.some(q => Math.hypot(q[0] - p.x, q[1] - p.z) < 0.8)) continue;
        const far = tr.cars.slice().sort((x, y) => Math.hypot(y.x - st.x, y.z - st.z) - Math.hypot(x.x - st.x, x.z - st.z)); lay(far[0], w, a); lay(far[1], m.way, b); out.at = Math.round(st.s); t0 = t; return; } } };
  try { run(W, { route: id, minutes: 60, seed, hour, each: (tr, t, him, st) => {
    if (out.at === null) { if (st.s > from && st.v > 6) make(tr, t, st); return; }
    stood = st.v < 0.05 && !st.waiting ? stood + 0.05 : 0; out.longest = Math.max(out.longest, stood); if (st.s > out.at + 120) { out.by = Math.round(t - t0); throw over; } if (t - t0 > most) throw over; } }); } catch (e) { if (e !== over) throw e; }
  out.longest = Math.round(out.longest); return out;
}

/** every lane and every curve between two, a car's width of it, against what the tiles draw: { lanes, km, joins, walk, median, building, parked, against } — the last five lists of [x, z, …] */
export function lines(W) {
  const tr = makeTraffic({ tile: W.T }), C = 8, G = new Map(), out = { lanes: 0, km: 0, joins: 0, dead: [], walk: [], median: [], building: [], parked: [], points: 0 }, inP = (P, x, z) => { let c = false; for (let i = 0, n = P.length, j = n - 2; i < n; j = i, i += 2) if ((P[i + 1] > z) !== (P[j + 1] > z) && x < P[i] + (z - P[i + 1]) / (P[j + 1] - P[i + 1]) * (P[j] - P[i])) c = !c; return c; };
  const lay = (what, P) => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i < P.length; i += 2) { a = Math.min(a, P[i]); c = Math.max(c, P[i]); b = Math.min(b, P[i + 1]); d = Math.max(d, P[i + 1]); } for (let i = Math.floor(a / C); i <= Math.floor(c / C); i++) for (let j = Math.floor(b / C); j <= Math.floor(d / C); j++) { const k = i * 100003 + j; if (!G.has(k)) G.set(k, []); G.get(k).push([what, P]); } };
  for (const key of W.have) {
    const t = W.tile(key), ox = t.i * W.T, oz = t.j * W.T; if (t.tr) tr.addTile(key, t.i, t.j, t.tr);
    for (const k of t.k || []) { const w = k[0] === 3 ? 'walk' : k[0] === 6 || k[0] === 7 ? 'median' : null; if (!w) continue; let x = 0, z = 0, pa = null; for (let i = 1; i + 3 < k.length; i += 4) { x += k[i]; z += k[i + 1]; const q = [ox + x / 100, oz + z / 100, ox + (x + k[i + 2]) / 100, oz + (z + k[i + 3]) / 100]; if (pa) lay(w, [pa[0], pa[1], q[0], q[1], q[2], q[3], pa[2], pa[3]]); pa = q; } }
    for (const c of t.c || []) { let x = 0, z = 0; const P = []; for (let q = 1; q + 1 < c.length; q += 2) { x += c[q]; z += c[q + 1]; P.push(ox + x / 100, oz + z / 100); } if (P.length > 5) lay('walk', P); }
    for (const c of t.w || []) { let x = 0, z = 0; const P = []; for (let q = 2 + 2 * c[1]; q + 1 < c.length; q += 2) { x += c[q]; z += c[q + 1]; P.push(ox + x / 100, oz + z / 100); } if (P.length > 5 && c[0] !== 5) lay(c[0] === 3 ? 'walk' : 'median', P); }
    for (const b of t.b || []) if (b[1] !== 8) lay('building', b.slice(2).map((v, i) => (i % 2 ? oz : ox) + v / 10));
    for (const p of t.p || []) if (p[0] === 5) { const x = ox + p[1] / 10, z = oz + p[2] / 10, a = p[3] * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), h = 2.3, w = 0.85; lay('parked', [[h, w], [h, -w], [-h, -w], [-h, w]].flatMap(([u, v]) => [x + u * c - v * s, z + u * s + v * c])); }
  }
  const o = {}, test = (q, id) => { for (let s = 0; s <= q.len; s += 1) { tr.at(q, s, o); if (o.y > 0.4 || o.y < -0.4) continue; out.points++; for (const e of [-0.85, 0, 0.85]) { const x = o.x - Math.sin(o.a) * e, z = o.z + Math.cos(o.a) * e; for (const [what, P] of G.get(Math.floor(x / C) * 100003 + Math.floor(z / C)) || []) if (inP(P, x, z)) { const L = out[what]; if (!L.length || L[L.length - 1][3] !== id) L.push([+x.toFixed(1), +z.toFixed(1), q.lane ? 'lane' : 'turn ' + q.turn, id, 1, q.cls ?? q.from.cls, s]); else { L[L.length - 1][4]++; L[L.length - 1][6] = s; } } } } };
  for (const l of tr.lanes.values()) { out.lanes++; out.km += l.len / 1000; test(l, l.id); const js = tr.joins(l); if (!js.length) out.dead.push([l.id, +l.P[2 * l.n - 2].toFixed(1), +l.P[2 * l.n - 1].toFixed(1), l.cls]); for (const j of js) { out.joins++; test(j, l.id + '>' + j.to.id); } }
  out.km = Math.round(out.km); return out;
}

/** the ways of a ramp that cut over two or more lanes of a freeway they do not lead into: [[lane, into, how many], …] (the map ties a ramp to the freeway's one middle line; from the far side it would have to cross all its lanes) */
export function over(W) {
  const tr = makeTraffic({ tile: W.T }), J = new Set(), out = []; for (const k of W.have) { const t = W.roads(k); if (t.tr) tr.addTile(k, t.i, t.j, t.tr); } for (const l of tr.lanes.values()) if (l.J) J.add(l.J);
  for (const j of J) for (const w of tr.meets(j).ways) if (w.from.cls === 3 || w.to.cls === 3) { const n = new Set((w.meet || []).filter(m => !m.merge && m.a1 > 0 && m.way.from.cls === 4 && m.way.to.cls === 4).map(m => m.way.to.id)).size; if (n > 1) out.push([w.from.id, w.to.id, n]); }
  return out;
}

/** the ways that turn a car right round (more than 140°) in less than 25 m: at the join of a ramp and a street, not a turn anybody makes, and its ends swing wide of its line: [[lane, into, degrees], …] */
export function round(W) {
  const tr = makeTraffic({ tile: W.T }), out = [], a = {}, b = {}; for (const k of W.have) { const t = W.roads(k); if (t.tr) tr.addTile(k, t.i, t.j, t.tr); }
  for (const l of tr.lanes.values()) for (const q of tr.joins(l)) { tr.at(l, l.len, a); tr.at(q.to, 0, b); const d = Math.acos(Math.max(-1, Math.min(1, Math.cos(a.a - b.a)))) * 180 / Math.PI; if (d > 140 && q.len < 25) out.push([l.id, q.to.id, Math.round(d)]); }
  return out;
}

/** every two pieces (a lane, a way from one into the next) that lie on one another and that the page does not find by itself — two ways of one
    crossing, two off one lane, a piece and the next —: { square: [[lane, into or 0, from, to (dm along it), lane, into or 0, from, to, the one way?], …] } */
export function laps(W) {
  const tr = makeTraffic({ tile: W.T }), P = [], G = new Map(), o = {}, C = 2.5, D = Math.sqrt(NEAR2), H = new Map(), out = {}; for (const k of W.have) { const t = W.roads(k); if (t.tr) tr.addTile(k, t.i, t.j, t.tr); }
  for (const l of tr.lanes.values()) { P.push(l); for (const q of tr.joins(l)) P.push(q); }
  P.forEach((q, n) => { for (let s = 0; s <= q.len; s += 1) { tr.at(q, s, o); const k = Math.floor(o.x / C) * 100003 + Math.floor(o.z / C); if (!G.has(k)) G.set(k, []); G.get(k).push([n, o.x, o.z, o.y, o.a, s]); } });
  const linked = (a, b) => (a.lane !== b.lane ? (a.lane ? b.from === a || b.to === a : a.from === b || a.to === b) : a.lane ? tr.joins(a).some(q => q.to === b) || tr.joins(b).some(q => q.to === a) : a.from === b.from || (a.J && a.J === b.J) || a.to === b.from || b.to === a.from);
  for (const [k, A] of G) for (const dk of [0, 1, 100002, 100003, 100004]) { const B = G.get(k + dk); if (!B) continue; for (const a of A) for (const b of B) { if (a[0] === b[0] || (!dk && a[0] > b[0])) continue; const d = Math.hypot(a[1] - b[1], a[2] - b[2]); if (d > D || d * d > nearOf(a[4], b[4]) || Math.abs(a[3] - b[3]) > 2.5 || linked(P[a[0]], P[b[0]])) continue;
    const [p, q] = a[0] < b[0] ? [a, b] : [b, a], id = p[0] * 1e6 + q[0]; let e = H.get(id); if (!e) H.set(id, e = [p[0], q[0], 1e9, -1e9, 1e9, -1e9, 0, 0]); e[2] = Math.min(e[2], p[5]); e[3] = Math.max(e[3], p[5]); e[4] = Math.min(e[4], q[5]); e[5] = Math.max(e[5], q[5]); e[6]++; if (Math.cos(p[4] - q[4]) > 0.8) e[7]++; } }
  for (const [a, b, a0, a1, b0, b1, n, one] of H.values()) { const A = P[a], B = P[b], f = A.lane ? A : A.from; (out[f.key] || (out[f.key] = [])).push([f.id, A.lane ? 0 : A.to.id, Math.round(a0 * 10) - 5, Math.round(a1 * 10) + 5, B.lane ? B.id : B.from.id, B.lane ? 0 : B.to.id, Math.round(b0 * 10) - 5, Math.round(b1 * 10) + 5, one > n / 2 ? 1 : 0]); }
  return out;
}

/** the lanes that lie on one of his drives' lines the other way (his line cuts over a turning lane on its way across): [[id, metres, x, z, route], …], those of `least` metres or more */
export function against(W, least = 5) {
  const tr = makeTraffic({ tile: W.T }), G = new Map(), o = {}, H = new Map(), key = (i, j) => i * 100003 + j; for (const k of W.have) { const t = W.roads(k); if (t.tr) tr.addTile(k, t.i, t.j, t.tr); }
  for (const l of tr.lanes.values()) for (let s = 0; s <= l.len; s += 1) { tr.at(l, s, o); const k = key(Math.floor(o.x / 4), Math.floor(o.z / 4)); if (!G.has(k)) G.set(k, []); G.get(k).push([l.id, o.x, o.z, o.y, o.a, Math.round(s)]); }
  for (const { id } of W.routes) { const R = W.route(id); for (let i = 0; i < R.n; i += 2) for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (const [l, x, z, y, h, s] of G.get(key(Math.floor(R.x[i] / 4) + a, Math.floor(R.z[i] / 4) + b)) || []) { if (Math.hypot(x - R.x[i], z - R.z[i]) > 1.7 || Math.cos(h - R.hd[i]) > -0.5 || Math.abs(y - (R.y ? R.y[i] : 0)) > 2) continue; if (!H.has(l)) H.set(l, [new Set(), +x.toFixed(1), +z.toFixed(1), id]); H.get(l)[0].add(s); } }
  return [...H].filter(([, v]) => v[0].size >= least).map(([l, v]) => [l, v[0].size, ...v.slice(1)]);
}

if (import.meta.url === 'file://' + process.argv[1]) {
  const [what, a, min = '10', seed = '1', hour = 'sang'] = process.argv.slice(2), W = world();
  if (what === 'lines') { const r = lines(W); console.log(`${r.lanes} lanes, ${r.km} km, ${r.joins} ways on; ${r.dead.length} lead nowhere`); for (const k of ['walk', 'median', 'building', 'parked']) console.log(k, r[k].length, 'lanes or ways,', r[k].reduce((s, q) => s + q[4], 0), 'm', JSON.stringify(r[k].sort((p, q) => q[4] - p[4]).slice(0, 8))); }
  else console.log(JSON.stringify(run(W, { ...(what === 'route' ? { route: a } : { at: a.split(',').map(Number) }), minutes: +min, seed: +seed, hour })));
}
