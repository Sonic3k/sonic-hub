// The other cars (A3). Off the page, by the machine: many minutes of them round his car on three drives and round him standing at three
// crossings, every body a box, every step looked at (tools/traffic-measure.mjs — which is itself shown to see each kind of fault). On the
// page: that they are drawn, under the ceiling, day and night, in both looks, that one stops for him and he cannot walk into one, and that
// the page fetches nothing it did not fetch before.
//   node places/south-bay/traffic-checks.mjs [off|page]        by itself; checks.mjs runs it whole
import { world, run, knot, lines, against } from '../../tools/traffic-bench.mjs';
import { measure } from '../../tools/traffic-measure.mjs';
import { signalState } from '../../engine/world/signals.js';

/* the bar, from the brief: metres, seconds, m/s² */
export const BAR = { gap: [1.6, 2.6], line: [0.3, 1.2], headway: 1.1, brake99: 3.2, brake: 5.5, held: 90, first: [128, 60] };
export const DRIVES = [['att-hueoi', 'the freeway'], ['amie-esa-hawthorne', 'the streets'], ['anza-gardena-2112', 'to Gardena']];
export const CROSSINGS = [['Sepulveda Blvd × Imperial Hwy, its south-east corner', -84.3, -871.1], ['Nash St × Imperial Hwy, the south-east corner', 703.2, -868.5], ['Emerald St × Amie Ave, by his home', 4212, 8989]];
const MIN = +process.env.MINUTES || 20, SEED = +process.env.SEED || 7;

export function offPage(ok) {
  /* the measure sees what it is there to see: one car set into another, into his, over a red, too near, braking too hard */
  { const see = (cars, his, more = {}) => { const M = measure(), T = { cars }; for (const c of cars) if (c.way[0].lane) { c.way[0].cars = cars.filter(o => o.way[0] === c.way[0]).sort((a, b) => a.s - b.s); } M.look(T, 0.05, 10, [], his); if (more.then) { more.then(); M.look(T, 0.05, more.time ?? 10.05, [], his); } return M.sum(); };
    const lane = (o = {}) => ({ lane: true, len: 100, kind: 0, sig: 0, group: 0, cars: [], ...o }), car = (id, x, z, l, o = {}) => ({ id, x, z, y: 0, a: 0, half: 2.3, wide: 1.8, v: 10, s: x, k: 0, way: [l], stood: 0, ...o });
    const A = lane(), B = lane(), one = see([car(1, 10, 0, A), car(2, 13, 1, B)]).into, none = see([car(1, 10, 0, A), car(2, 13, 2.2, B)]).into, him = see([car(1, 10, 0, A)], { x: 12, z: 1, y: 0, a: 0.3, half: 2.37, wide: 1.73 }).him;
    let red = 20; while (signalState(5, 0, red) !== 0 || signalState(5, 0, red - 3) !== 0) red += 0.5; const L = lane({ kind: 1, sig: 5 }), c = car(1, 97.5, 0, L), over = (() => { const M = measure(), T = { cars: [c] }; L.cars = [c]; M.look(T, 0.05, red); c.s += 0.5; c.x += 0.5; M.look(T, 0.05, red + 0.05); return M.sum().reds; })();
    const h = car(1, 10, 0, A), hard = see([h], null, { then: () => { h.v -= 0.4; } }).hardest, close = see([car(1, 10, 0, A), car(2, 19, 0, A)]).headway[0];
    ok('other cars · the measure sees a car in another, a car in his, one over the line at red, a brake too hard, a gap too short — and nothing in two that pass 40 cm apart', one > 0 && none === 0 && him > 0 && over === 1 && hard > 7.9 && close < 0.5, `in another ${one}, passing ${none}, in his ${him}, over at red ${over}, braked ${hard} m/s², ${close} s behind`);
  }
  const W = world();
  { const r = lines(W), m = ['walk', 'median', 'building', 'parked'].map(k => `${k} ${r[k].length}`);
    ok('other cars · no lane, and no way from one into the next, lies on a walk, a median, a building or a parked car as the tiles draw them', r.lanes > 8000 && r.km > 900 && r.walk.length + r.median.length + r.building.length + r.parked.length === 0, `${r.lanes} lanes, ${r.km} km, ${r.joins} ways on, ${r.points} m looked at a car's width; on a ${m.join(', on a ')}`); }
  { const r = against(W); ok('other cars · no lane lies on the line of one of his drives the other way', r.length === 0, r.length ? JSON.stringify(r.slice(0, 5)) : `${W.routes.length} drives`); }
  const all = [];
  const judge = (name, r) => { all.push(r);
    ok(`other cars · ${name}: never a car in his, nor in him`, r.him === 0, `${r.carMinutes} car-minutes in ${r.minutes} min, ${r.near} within 150 m of him on average, ${r.most} at most${r.him ? '; at ' + JSON.stringify(r.himAt) : ''}`);
    ok(`other cars · ${name}: none over a line at red`, r.reds === 0, r.reds ? JSON.stringify(r.redsAt) : `${r.line[3]} stopped at one`);
    ok(`other cars · ${name}: they stand ${BAR.gap.join('–')} m behind one another and first at the line ${BAR.line.join('–')} m short of it (19 of 20)`, r.gapIn >= 0.95 && r.lineIn >= 0.95 && r.standing[0] >= BAR.gap[0], `gap ${r.standing[0]}…, the middle one ${r.standing[1]} m, ${(r.gapIn * 100).toFixed(1)} % within; at the line ${r.line[0]}…, middle ${r.line[1]} m, ${(r.lineIn * 100).toFixed(1)} % within; of the ${Math.round((1 - r.lineIn) * r.line[3])} further back ${r.lineBack} stood at a line set back for the traffic that crosses before it`);
    ok(`other cars · ${name}: they follow at ${BAR.headway} s or more (99 of 100), brake under ${BAR.brake99} m/s² 99 times of 100 and never over ${BAR.brake}`, r.headway[2] >= BAR.headway && r.brake99 <= BAR.brake99 && r.hardest <= BAR.brake, `${r.headway[2]} s at the hundredth, ${r.headway[1]} at the thousandth; ${r.brake99} m/s², the hardest ${r.hardest}`);
    ok(`other cars · ${name}: no car's body in another's, ever`, r.pairs === 0, r.pairs ? `${r.pairs} pairs, ${(r.into * 0.05).toFixed(1)} s: ${JSON.stringify(r.intoAt.slice(0, 4))}` : `${r.carMinutes} car-minutes`);
    ok(`other cars · ${name}: none stands first at a line for more than two rounds of its lights (${BAR.first[0]} s), at a sign ${BAR.first[1]} s (and what the queue of a light beyond it takes, that light's two rounds in all)`, r.starved === 0, `the longest ${r.firstMax[0]} s at lights, ${r.firstMax[1]} s at a sign; ${r.behind[0]} waits at a sign behind a light's queue, the longest ${r.behind[1]} s of ${BAR.first[0]} allowed${r.starved ? '; ' + JSON.stringify(r.starvedAt) : ''}`);
    ok(`other cars · ${name}: none comes or goes where he sees it`, r.appeared === 0, JSON.stringify(r.appearedAt)); };
  for (const [id, name] of DRIVES) { const r = run(W, { route: id, minutes: MIN, seed: SEED }); judge(`${name} (${id})`, r);
    ok(`other cars · ${name}: his own car is not held up for good`, r.worstHeld < BAR.held, `stood ${r.held} s for others, the longest ${r.worstHeld.toFixed(1)} s${r.heldAt ? ' at ' + r.heldAt[0] + ' m' : ''}`); }
  for (const [name, x, z] of CROSSINGS) judge(`standing at ${name}`, run(W, { at: [x, z], minutes: MIN / 2, seed: SEED }));
  /* his car stands at the kerb of every place a drive ends at, he beside it, the streets filled round them as the page does it behind the black: nobody comes to stand behind an empty car (S Normandie Ave has one lane that way, and his car stood in it: one waited ten minutes, and all the crossing with it) */
  { const spots = new Map(), late = [], BESIDE = 200; let far = 0; for (const r of W.routes) if (r.park && r.toPlace) spots.set(r.park.x + ',' + r.park.z, [r.toPlace, r.park]); let n = 0;
    for (const [place, p] of spots.values()) { let worst = 0, at = null; const r = run(W, { at: p.eye, car: p, minutes: 3, seed: SEED, each(T) { for (const c of T.cars) if (c.why === 'he' && c.stood > worst && Math.hypot(c.x - p.x, c.z - p.z) < 60) { worst = c.stood; at = [Math.round(c.x), Math.round(c.z)]; } } }); n++; const by = r.starvedAll.filter(q => Math.hypot(q[1] - p.x, q[2] - p.z) < BESIDE).length; far += r.starved - by; if (worst > 20 || r.him || r.pairs || by) late.push([place, Math.round(worst), at, r.him, r.pairs, by]); }
    ok('other cars · his car at the kerb of each place he drives to, three minutes: none stands behind it, none touches it, and the crossing beside it is not stopped', n > 20 && late.length === 0, (late.length ? JSON.stringify(late.slice(0, 5)) : `${n} places`) + (far ? `; further off than ${BESIDE} m ${far} waited longer at a line than the drives above allow` : '')); }
  /* (w46) two that hold one another for good in his way, both in his sight: out of it they are taken away, in it nobody was, and one of some fifty drives stood to its end */
  { const K = [['gardena-2112-emerald-park', 300], ['att-anza-1a', 9000], ['anza-att-hawthorne', 1500]].map(([id, from]) => [id, knot(W, id, { seed: SEED, from })]); ok('other cars · two of them stuck across one another in his way: he gets by within two and a half minutes (a red light may be among them)', K.every(([, k]) => k.by !== null && k.by < 150), K.map(([id, k]) => `${id} at ${k.at} m: stood ${k.longest} s, past it after ${k.by} s`).join(' · ')); }
  ok('other cars · a step of them costs little', all.every(r => r.stepMs < 8), all.map(r => r.stepMs + ' ms').join(', ') + ' on average here');
}

export async function onPage(ok, open) {
  const asked = [], { page, logs } = await open({ width: 1280, height: 720 }, false, { query: '?at=2019-04-10T08:00' }); page.on('request', q => asked.push(q.url()));
  await page.evaluate(() => { const W = window.__world; W.go(); });
  const r = await page.evaluate(async () => {
    const W = window.__world, wait = async n => { for (let w = 0; w < 200 && !W.settled(n); w++) await new Promise(f => setTimeout(f, 50)); }, out = { shots: [] }; await W.route('att-hueoi');
    for (const s of [350, 1200, 5000]) for (const look of ['chan-thuc', 'hoat-hinh']) for (const h of ['sang', 'toi']) {
      W.at(s); W.setHour(h); W.setLook(look); W.step(1 / 60); await wait(1); for (let k = 0; k < 40; k++) W.step(1 / 30); const T = W.traffic(), t0 = performance.now(); W.draw(); const c = W.cost();
      out.shots.push({ s, look: W.lookId(), h, calls: c.world.calls, tris: c.world.tris, n: T.cars.length, near: T.cars.filter(q => Math.hypot(q.x - W.car().x, q.z - W.car().z) < 200).length, ms: performance.now() - t0 }); }
    W.setLook('chan-thuc'); W.setHour('sang'); return out; });
  const top = r.shots.reduce((a, b) => (b.calls > a.calls ? b : a)), tri = Math.max(...r.shots.map(q => q.tris));
  ok('other cars · on the page they are there, by day and at night, in both looks, and the frame stays under the ceiling', r.shots.length === 12 && r.shots.every(q => q.n > 20 && q.near > 0 && q.calls <= 460 && q.tris <= 1.2e6) && new Set(r.shots.map(q => q.look)).size === 2, `${Math.min(...r.shots.map(q => q.n))}–${Math.max(...r.shots.map(q => q.n))} cars; ${top.calls} calls at most (${top.s} m, ${top.look}, ${top.h}), ${Math.round(tri / 1000)}k triangles`);
  const cost = await page.evaluate(() => { const W = window.__world, root = W.scene().getObjectByName('moving cars'), all = []; W.scene().traverse(o => { if (/^(moving cars|parked cars whole)/.test(o.name)) all.push(o); }); W.draw(); const a = W.cost().world; const was = all.map(o => o.visible); all.forEach(o => { o.visible = false; }); const b = W.cost().world; all.forEach((o, k) => { o.visible = was[k]; }); void root; return { calls: a.calls - b.calls, tris: a.tris - b.tris, kinds: all.length }; });
  ok('other cars · all of them together are some twenty draw calls', cost.kinds >= 8 && cost.calls > 0 && cost.calls <= 24, `${cost.calls} calls, ${Math.round(cost.tris / 1000)}k triangles`);
  /* (the conductor's fourth ruling on A3) that they keep their lanes' lines is measured once on the page: at a thousand moments of a drive, the four corners of every moving car on a lane */
  const L = await page.evaluate(async () => {
    const W = window.__world, T = W.traffic(), o = {}, out = { moments: 0, cars: 0, corners: 0, over: -9, worst: 0, half: 0, at: null }; let seed = 9; const R = () => (seed = (seed * 16807) % 2147483647) / 2147483647; W.at(3000); W.step(1 / 60); for (let w = 0; w < 200 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50)); W.go();
    while (out.moments < 1000) { for (let k = 1 + Math.floor(R() * 9); k > 0; k--) W.step(1 / 30); out.moments++; if (out.moments % 100 === 0) await new Promise(f => setTimeout(f, 0));
      for (const c of T.cars) { const q = c.way[c.k]; if (!q.lane || c.v < 0.3 || c.s < c.half || c.s + c.half > q.len) continue; { const a0 = T.at(q, c.s - c.half, o).a, a1 = T.at(q, c.s + c.half, o).a; if (Math.cos(a1 - a0) < 0.88) { out.corners++; continue; } }   /* (it is in a corner of the street that the map draws as one point — 69 degrees at (1986, 1208) —: it turns there as at a crossing, no lane's line runs there) */ out.cars++; for (const u of [-c.half, c.half]) for (const v of [-c.wide / 2, c.wide / 2]) { const x = c.x + Math.cos(c.a) * u - Math.sin(c.a) * v, z = c.z + Math.sin(c.a) * u + Math.cos(c.a) * v; T.at(q, c.s + u, o); const off = Math.abs(-(x - o.x) * Math.sin(o.a) + (z - o.z) * Math.cos(o.a)); const half = q.cls === 0 ? 1.55 : 1.5; if (off - half > out.over) { out.over = off - half; out.worst = off; out.half = half; out.at = [+c.x.toFixed(1), +c.z.toFixed(1), 'lane ' + q.id, +c.s.toFixed(1) + '/' + q.len.toFixed(0)]; } } } }
    return out; });
  ok('other cars · at a thousand moments of a drive every moving car on a lane has its four corners within the lane', L.moments === 1000 && L.cars > 20000 && L.over < 0, `${L.cars} cars looked at (${L.corners} more in a corner of a street); the furthest corner ${L.worst.toFixed(2)} m from its lane's line, at ${JSON.stringify(L.at)} of ${L.half} m to that lane's edge (streets.py: a home street's lane is 3.1 m, QUIETL; no other is laid narrower than 3.0, POCKET_MIN)`);
  /* he comes to a kerb: the page goes black, his car stands there, and the others are on the streets anew — whoever had come behind him is not left standing behind it */
  const K = await page.evaluate(async () => {
    const W = window.__world, T = W.traffic(), rest = ms => new Promise(f => setTimeout(f, ms)); await W.route('gardena-2112-sushi-sumo-gardena'); W.go(); W.at(W.routes().find(r => r.id === 'gardena-2112-sushi-sumo-gardena').length - 150); W.step(1 / 60); for (let w = 0; w < 200 && !W.settled(1); w++) await rest(50); W.go();
    let was = null, n = 0; for (; n < 30 * 90 && !W.foot(); n++) { was = new Set(T.cars.map(c => c.id)); W.step(1 / 30); if (n % 30 === 0) await rest(W.car().phase === 'arrived' ? 700 : 0); }
    W.step(1 / 30); const kept = T.cars.filter(c => was.has(c.id)).length, there = T.cars.length; let worst = 0; for (let k = 0; k < 30 * 60; k++) { W.step(1 / 30); for (const c of T.cars) if (c.why === 'he') worst = Math.max(worst, c.stood); if (k % 60 === 0) await rest(0); }
    return { foot: !!W.foot(), was: was.size, kept, there, worst: Math.round(worst) }; });
  ok('other cars · he comes to a kerb and gets out: behind the black they are put on the streets anew, and none stands behind his car in the minute after', K.foot && K.was > 10 && K.kept === 0 && K.there > 10 && K.worst < 20, `${K.was} cars before, ${K.kept} of them after, ${K.there} there; the longest stood ${K.worst} s for him or his car`);
  const f = await page.evaluate(async () => {
    const W = window.__world, key = (t, code) => document.dispatchEvent(new KeyboardEvent(t, { code, key: 'w', bubbles: true })), out = { tries: [] }; const into = (c, x, z) => { const dx = x - c.x, dz = z - c.z, u = dx * Math.cos(c.a) + dz * Math.sin(c.a), v = -dx * Math.sin(c.a) + dz * Math.cos(c.a); return Math.min(c.half - Math.abs(u), c.wide / 2 - Math.abs(v)); };
    W.footTo(703.2, -868.5, 0, 0); W.step(1 / 60); for (let w = 0; w < 200 && !W.settled(1); w++) await new Promise(g => setTimeout(g, 50));
    /* he steps out before one that comes: it stops for him */
    for (let n = 0; n < 180 * 30 && out.tries.length < 6; n++) { W.step(1 / 30); const w = W.foot(), c = W.traffic().cars.find(q => q.way[q.k].lane && Math.abs(q.y) < 1 && Math.abs(W.traffic().at(q.way[q.k], q.s + q.v * q.v / 6 + 14, {}).y) < 1 &&   /* (A3e: on the ground he can stand on — a freeway's bridge over the street is not: he would be put under it, and its cars go over his head) */  q.v > 5 && q.way[q.k].len - q.s > q.v * q.v / 6 + 20 && Math.hypot(q.x - w.x, q.z - w.z) < 40 && (p => Math.hypot(p.x - w.x, p.z - w.z) < 52)(W.traffic().at(q.way[q.k], q.s + q.v * q.v / 6 + 14, {})) &&   /* (under 60 m: further is a jump, and the streets are filled anew) */ !out.tries.some(t => t.id === q.id)); if (!c) continue;
      const d = c.v * c.v / 6 + 14, p = W.traffic().at(c.way[c.k], c.s + d, {}); W.footTo(p.x, p.z, 0, 0); let least = 1e9, deep = -1e9; for (let k = 0; k < 30 * 8; k++) { W.step(1 / 30); const h = W.foot(); if (!W.traffic().cars.includes(c)) break; least = Math.min(least, Math.hypot(c.x - h.x, c.z - h.z) - c.half); deep = Math.max(deep, into(c, h.x, h.z)); if (k > 20 && c.v < 0.05) break; }
      const e = { id: c.id, v: +c.v.toFixed(2), least: +least.toFixed(2), deep: +deep.toFixed(2), up: +c.y.toFixed(1) };
      if (c.v < 0.05) { const h = W.foot(), a = Math.atan2(c.x - h.x, -(c.z - h.z)) * 180 / Math.PI; W.footTo(h.x, h.z, a, 0); key('keydown', 'KeyW'); let D = -1e9; for (let k = 0; k < 30 * 5; k++) { W.step(1 / 30); const q = W.foot(); D = Math.max(D, into(c, q.x, q.z)); } key('keyup', 'KeyW'); e.pushed = +D.toFixed(2); const q = W.foot(); e.moved = +Math.hypot(q.x - h.x, q.z - h.z).toFixed(2); }
      out.tries.push(e); W.footTo(703.2, -868.5, 0, 0); W.step(1 / 60); }
    return out; });
  ok('other cars · he steps out before one that comes and it stops for him; he walks at it and his body does not go into it', f.tries.length >= 4 && f.tries.every(t => t.deep < 0) && f.tries.filter(t => t.pushed !== undefined).length >= 3 && f.tries.every(t => t.pushed === undefined || (t.pushed < 0 && t.moved > 0.3)), f.tries.map(t => `${t.least} m short (its road ${t.up} m above the ground)${t.pushed !== undefined ? `, pushed at: ${-t.pushed} m from it` : ''}`).join(' · '));
  /* ten minutes on foot at a busy crossing, cars coming and going all the while: what the page holds in memory once its garbage is gone does not grow (a telephone gives a page some hundred megabytes) */
  { const cdp = await page.context().newCDPSession(page), held = async () => { await cdp.send('HeapProfiler.collectGarbage'); await cdp.send('HeapProfiler.collectGarbage'); return (await cdp.send('Runtime.getHeapUsage')).usedSize / 1048576; }, walk = min => page.evaluate(async min => { const W = window.__world; let top = 0; for (let k = 0; k < min * 60 * 30; k++) { W.step(1 / 30); if (k % 900 === 0) { W.draw(); await new Promise(f => setTimeout(f, 0)); } top = Math.max(top, W.traffic().cars.length ? W.traffic().cars[W.traffic().cars.length - 1].id : 0); } return top; }, min);
    await page.evaluate(async () => { const W = window.__world; W.footTo(703.2, -868.5, 0, 0); W.step(1 / 60); for (let w = 0; w < 200 && !W.settled(1); w++) await new Promise(f => setTimeout(f, 50)); });
    const first = await walk(5), a = await held(), mid = await walk(5), b = await held(), last = await walk(5), c = await held();   // (the first five minutes fill what is worked out once, crossing by crossing: 35.4 MB after two, 36.4 after five, 36.8 after twenty, measured by itself on 25/12)
    ok('other cars · ten minutes on foot among them: the page holds no more at the end than at the beginning', last > first + 40 && c - a < 2 && c - b < 1.5, `${a.toFixed(1)} MB after five minutes, ${b.toFixed(1)} after ten, ${c.toFixed(1)} after fifteen; ${last - first} cars came in the ten`); void mid; }
  const odd = asked.filter(u => !/\/world\/south-bay\/((index|routes|places|zones|tiles\/-?\d+_-?\d+|routes\/[\w-]+|zones\/[\w-]+|solids[\w/-]*)\.json|far\/(far\.json|hills\.bin|-?\d+_-?\d+\.bin))|three\.module|^data:|^blob:/.test(u));   // (far/: the city beyond the squares, engine/world/far.js)
  ok('other cars · the page fetches nothing for them', odd.length === 0, `${asked.length} fetches, all of the world's own files${odd.length ? '; NOT: ' + [...new Set(odd)].slice(0, 4).join(' ') : ''}`);
  ok('other cars · no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}

if (import.meta.url === 'file://' + process.argv[1]) {
  let n = 0, bad = 0; const ok = (name, good, note) => { n++; if (!good) bad++; console.log(`${good ? 'PASS' : 'FAIL'} · ${name}${note ? ' — ' + note : ''}`); }, what = process.argv[2];
  if (what !== 'page') offPage(ok);
  if (what !== 'off') { const L = await import('../../tools/lib.mjs'), b = await L.launch(); await onPage(ok, (size, _, o) => L.open(b, { ...size, place: 'south-bay', ...o })); await b.close(); }
  console.log(bad ? `${bad} of ${n} checks FAILED` : `all ${n} checks passed`); process.exit(bad ? 1 : 0);
}
