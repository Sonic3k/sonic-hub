// The streets that stand in other years — the old Nguyễn Bá Ngọc school, Đội Cấn before it, Liễu Giai — as a visitor meets them:
// in each period the plots stand in the shape of that year and in no other, their ground has no hole one could fall into, and he
// goes on foot, by the keys, from Đội Cấn down the lane, through the gate, over the yard and up the stairs; so he does in the sports school 10-10.
// Run from the module's folder after a build: node places/ha-noi/checks-years.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import lot from './buildings/lotte/lot.js';
const CEIL = { calls: 340, tris: 1.1e6 }, G0 = -13.4;
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const browser = await launch(), { page, logs } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'ha-noi' });

/** the year is set, he is put there, and the world comes to stand round him */
const stand = (year, date, x, z, a, y = null) => page.evaluate(async ([year, date, x, z, a, y]) => {
  const W = window.__world, S = W.site('pho'); document.documentElement.classList.remove('intro'); if (date) W.setWhen(date); else W.setYear(year); W.footTo(x, z, a, 0, y ?? undefined); let n = 0;
  for (; n < 3000; n++) { W.step(0.03); const C = S.city; if (C && n > 20 && C.settled(x, z, 260) && !W.sites().some(q => q.live && q.live.state === 'coming')) break; await new Promise(q => setTimeout(q, 10)); }
  for (let i = 0; i < 6; i++) { await new Promise(q => setTimeout(q, 60)); W.step(0.1); } W.renderOnce(); const f = W.foot(), i = W.info(), shown = {};
  for (const q of W.sites()) if (q.live && q.live.object && q.live.state === 'here') shown[q.id] = q.live.shows && q.live.shows.glow ? [q.live.shows.glow].flat().join('+') : q.live.object.children.filter(g => g.visible && g.name).map(g => g.name).sort().join('+');
  return { n, f: [+f.x.toFixed(1), +f.z.toFixed(1), +(W.walker().feet).toFixed(2)], calls: i.calls, tris: i.tris, shown, lot: [W.when(), W.site('lotte-dat').stage] };
}, [year, date, x, z, a, y]);

const AT = [['truong', -540.8, -97.4, 246], ['doi-can', -470, -157.4, 85], ['lieu-giai', -342.7, -86.5, 159], ['kim-ma', -213.8, 322, 176]], YEARS = [[1998, null], [2010, null], [2013, '2013-11-30'], [2014, null]], seen = {}, lots = []; let worst = { calls: 0, tris: 0 };
for (const [y, d] of YEARS) for (const [n, x, z, a] of AT) {
  const r = await stand(y, d, x, z, a); seen[y] = { ...seen[y], ...r.shown }; if (n === 'kim-ma') lots.push(r.lot); if (Math.hypot(r.f[0] - x, r.f[1] - z) > 1.5) ok(`${y}: he stands at ${n}`, false, JSON.stringify(r.f));
  if (r.calls > worst.calls) worst = { ...worst, calls: r.calls, at: `${n} ${y}` }; if (r.tris > worst.tris) worst = { ...worst, tris: r.tris, on: `${n} ${y}` };
}
for (const [y] of YEARS) console.log('   ', y, JSON.stringify(seen[y]));
const told = y => JSON.stringify(seen[y]); ok('every period has its own shapes', new Set(YEARS.map(([y]) => told(y))).size >= 3 && told(1998) !== told(2010) && told(2010) !== told(2014) && told(2013) === told(2014), 'the end of 2013 is as 2014');
ok('the ground of the Lotte tower is what it was that day', lots.length === 4 && lots.every(([d, s]) => s === lot.stage(d)) && new Set(lots.map(q => q[1])).size === 4, lots.map(q => q.join(' ')).join(', '));
ok('a frame there costs what it may', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, `${worst.calls} calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles (${worst.on})`);

/** on foot, by the keys, the shortest way from where he was put ([x, z], and the floor's height where it is not the street's) to a goal ([x, z, more than so high over the street, less than so high]) over ground within a box ([x0, z0, x1, z1] and, if he is to stay on one side of a line, a, b, c: a x + b z < c); `rooms`: what else has to be open to him from there ([x, z, from how high over the street, to how high]); `own`: the building on whose own net of floors part of the way lies */
const onFoot = (start, goal_, box, rooms, own = null) => page.evaluate(async ([G0, start, goal_, box, rooms, own]) => {                         // (all heights as if the ground lay flat: it lies lower or higher there, `up`)
    const W = window.__world, k = W.walker(), C = W.site('pho').city.walk, B = own && W.walkSite(own), its = (x, z, h) => (B ? B.floor(x, z, h) : null), F = { free: (x, z, h) => its(x, z, h) !== null || C.free(x, z, h), floor: (x, z, h) => its(x, z, h) ?? C.floor(x, z, h) }, D = 0.15, up = W.site('pho').city.rise, from = [start[0], start[1], (start[2] ?? G0) + up(start[0], start[1])], key = (x, z, h) => `${Math.round(x / D)},${Math.round(z / D)},${Math.round(h * 2)}`;
    const Q = [[from]], was = new Map([[key(...from), null]]); let end = null, cells = 0; const goal = (x, z, h) => Math.hypot(x - goal_[0], z - goal_[1]) < 0.6 && h - up(x, z) > G0 + goal_[2] && h - up(x, z) < G0 + (goal_[3] ?? 99), been = rooms.map(() => 0);
    /* the shortest way that keeps clear of the walls where it can: a step with no elbow-room (a door, the narrow stair) counts as four */
    for (let c = 0; c < Q.length && !(end && been.every(Boolean)); c++) for (const p of Q[c] || []) {
      const [x, z, h] = p; cells++; if (!end && goal(x, z, h)) end = p; rooms.forEach(([u, v, lo, hi], j) => { if (Math.hypot(x - u, z - v) < 0.8 && h - up(x, z) - G0 > lo && h - up(x, z) - G0 < hi) been[j] = 1; });
      for (const [a, b] of [[D, 0], [-D, 0], [0, D], [0, -D]]) { const u = x + a, v = z + b; if (u < box[0] || u > box[2] || v < box[1] || v > box[3] || (box.length > 4 && box[4] * u + box[5] * v > box[6]) || !F.free(u, v, h)) continue; const g = F.floor(u, v, h), q = key(u, v, g); if (Math.abs(g - h) > 0.36 || was.has(q)) continue; was.set(q, p); const n = c + ([[0.22, 0], [-0.22, 0], [0, 0.22], [0, -0.22]].every(([a, b]) => F.free(u + a, v + b, g)) ? 1 : 4); (Q[n] ||= []).push([u, v, g]); }
    }
    if (!end) return { found: false, cells, open: been.join('') }; const way = [], open = been.join(''); for (let q = end; q; q = was.get(key(...q))) way.unshift(q); const press = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })); let far = 0, step = 0, last = k.feet, high = -99;
    /* (caught at a corner of what stands there, he takes a step to one side, then to the other, as anyone would) */
    for (let i = 4; i < way.length; i += 4) { const [x, z] = way[Math.min(i, way.length - 1)]; let d = 9; for (let n = 0; n < 260; n++) { const q = k.at(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.3) break; press('keyup'); k.setPose(q[0], q[1], q[2], Math.atan2(x - q[0], -(z - q[2])) * 180 / Math.PI + (n % 60 > 47 ? (n % 120 > 60 ? 70 : -70) : 0), 0); press('keydown'); W.step(0.03); step = Math.max(step, Math.abs(k.feet - last)); last = k.feet; high = Math.max(high, last); } press('keyup'); far = Math.max(far, d); if (d > 1.2) return { found: true, stuck: [x, z], at: k.at().map(v => +v.toFixed(2)), of: way.length, i }; if (i % 40 === 0) await new Promise(r => setTimeout(r, 0)); }
    return { found: true, metres: Math.round(way.length * D), far: +far.toFixed(2), step: +step.toFixed(2), feet: +(k.feet - G0 - up(k.at()[0], k.at()[2])).toFixed(2), open };
  }, [G0, start, goal_, box, rooms, own]);

/* on foot into the school */
for (const y of [1998, 2010, 2014]) {
  await stand(y, null, -537.3, -147.6, 177); const w = await onFoot([-537.3, -147.6], [-567.95, -75.1, 3], [-592, -152, -522, -40], [[-568.47, -96.39, 0.05, 0.6], [-565.03, -55.6, 3.3, 4], [-552.86, -60.51, 0.05, 0.6]]);      // (to the upper gallery; the inside of the communal house, before its altar; the terrace behind the stair's head; a class-room of the southern row)
  ok(`${y}: on foot from Đội Cấn down the lane, through the gate, over the yard and up the stairs`, w.found && !w.stuck && w.feet > 3 && w.step < 0.4, JSON.stringify(w));
  ok(`${y}: the communal house in the yard is open to him, the terrace behind the stair's head, a class-room under tin`, w.open === '111', w.open);
}
/* the sports school 10-10, in the autumn he trained there: from the lane through its gate, over the yard, up the stairs to the top floor into the chess players' class-room */
{
  await stand(null, '2004-10-15', 859.27, 400.46, 57.7); const w = await onFoot([859.27, 400.46], [879.95, 386.08, 9.8, 10.6], [836, 338, 936, 420], [[872.21, 370.63, 4.5, 5.3], [888.38, 379.75, 6.6, 7.4], [885.94, 384.8, 0.2, 0.7], [920.4, 395.7, -0.2, 0.6], [877.81, 376.4, 2.4, 3], [873.83, 376.28, 5.3, 5.9], [881.02, 393.39, 6.8, 7.4]], 'truong-10-10');
  ok('2004: on foot from the lane into the school 10-10, and up its stairs to the class-room of the chess players', w.found && !w.stuck && w.feet > 9.8 && w.feet < 10.6 && w.step < 0.4, JSON.stringify(w)); ok('2004: the pool, both great halls, the playing field, both winding stairs and the upper hall\'s door by the inner stairs are open to him', w.open === '1111111', w.open);
  const shine = await page.evaluate(async () => { const W = window.__world, S = W.site('truong-10-10'), z = () => { const s = S.sets.get('tt-nha'), q = s && s.zones.get('cv'); return q ? q.mats.map(m => !!m.envMap) : []; }; for (let i = 0; i < 200 && !z().includes(true); i++) { W.step(0.04); await new Promise(q => setTimeout(q, 15)); } return z(); }); ok('2004: the tiles of the class-room he stands in return what is in it', shine.length > 0 && shine.every(Boolean), JSON.stringify(shine));
  /* a summer's morning two years before: from the yard up to the pool, round it and down the steps beside a ladder into the water */
  await stand(null, '2002-07-10', 859.27, 400.46, 57.7); const water = await page.evaluate(() => { let w = ''; window.__world.site('truong-10-10').object.traverse(o => { if (o.isMesh && o.material.name === 'bebe') w = o.material.customProgramCacheKey(); }); return w; }), v = await onFoot([859.27, 400.46], [868.1, 362, 3.2], [836, 338, 936, 420], [[863.3, 364.07, 0.3, 0.8], [853.9, 362.6, 4.6, 5.2], [880.72, 366.8, 4.6, 5.2]], 'truong-10-10');
  ok('2002: from the yard he goes up to the pool, all round it and down into the water', / pool$/.test(water) && v.found && !v.stuck && v.feet > 3.3 && v.feet < 4 && v.step < 0.4 && v.open === '111', JSON.stringify([water.slice(-5), v]));
  /* the lower hall's four glass doors toward the field stand open, on any day and on the day of a tournament; that day he goes from the lobby between the tables and out by one of them onto the field, not round the house */
  const at = (u, v) => [873 + u * 0.9293 - v * 0.3694, 393 + u * 0.3694 + v * 0.9293], doors = () => page.evaluate(ways => { const B = window.__world.walkSite('truong-10-10'); return ways.map(l => { let h = -12.97 + window.__world.site('pho').city.rise(...l[0]); for (const [x, z] of l) { const f = B.floor(x, z, h); if (f === null || Math.abs(f - h) > 0.36) return 0; h = f; } return 1; }).join(''); }, [-9.3, -15.1, -20.95, -26.8].map(v => Array.from({ length: 62 }, (_, i) => at(24.8 + i * 0.1, v))));
  const plain = await doors(); await stand(null, '2004-08-29', ...at(5.2, -10.1), 111.7, -12.97); const set = await doors(), out = await onFoot([...at(5.2, -10.1), -12.97], [...at(40, -17), -0.3, 0.6], [836, 338, 960, 430, -0.3694, 0.9293, 0.9293 * 393 - 0.3694 * 873 - 0.25], [], 'truong-10-10');      // (not round the hall's lane side)
  ok('the hall is open to the field by all four doors, with its tables set too', plain === '1111' && set === '1111', `${plain} ${set}`); ok('2004: on the day of the tournament he goes from the lobby through the hall out onto the playing field', out.found && !out.stuck && out.step < 0.4, JSON.stringify(out));
  /* people are for the streets: nobody is put inside the two schools he went to */
  const his = [(await import('./buildings/truong-10-10/index.js')).default, (await import('./buildings/truong-thong-nhat/index.js')).school]; ok('nobody stands inside either of his two schools', his.every(b => b && b.id && !b.guests), his.map(b => b.id).join(', '));
}
await page.close();
/* by an address that says when, where and which spot: there he stands once the ground has come, on a floor over the street too; one that is not there on that day (a class-room of the school that was pulled down) leads to the place's first */
const NBN = 'truong-nguyen-ba-ngoc', TN = 'truong-thong-nhat';
for (const [day, id, of, to = id] of [['1998-05-20', 'san-truong', NBN], ['2014-03-01', 'tang-2', NBN], ['2014-03-01', 'dau-ngo-294', NBN], ['2003-05-24', 'lop-hoc', TN], ['2003-05-24', 'san-khau', TN], ['2013-06-15', 'san-khau', TN], ['2013-06-15', 'lop-hoc', TN, 'cong-truong'], ['2002-07-10', 'trong-be', 'truong-10-10'], ['2002-07-10', 'san-be', 'truong-10-10'], ['2004-08-29', 'hoi-truong', 'truong-10-10'], ['2004-10-15', 'lop-co', 'truong-10-10']]) {
  const { foot } = JSON.parse(fs.readFileSync('atlas/atlas.json')).places.find(p => p.id === of).spots.find(s => s.id === to), { page: p2 } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'ha-noi', query: `?at=${day}T09:00&to=${of}&spot=${id}` });
  const r = await p2.evaluate(async of => { const W = window.__world, S = W.site(of); for (let n = 0; n < 3000 && !(S.state === 'here' && W.foot() && W.foot().zone); n++) { W.step(0.04); await new Promise(q => setTimeout(q, 15)); } for (let i = 0; i < 20; i++) { W.step(0.04); await new Promise(q => setTimeout(q, 15)); } const f = W.foot() || {}; return { when: W.when(), zone: !!f.zone, x: f.x, z: f.z, feet: +(W.walker().feet + 13.4 - W.site('pho').city.rise(f.x, f.z)).toFixed(2) }; }, of);
  const off = Math.hypot(r.x - foot[0], r.z - foot[1]); ok(`${day}: an address puts him at its spot, ${id}${to === id ? '' : ` (not there then: ${to})`}`, r.when === day && r.zone && off < 0.3 && Math.abs(r.feet - (foot.length > 3 ? foot[3] + 13.4 : 0.1)) < 0.4, `${off.toFixed(2)} m off, feet ${r.feet} m over the street`); await p2.close();
}
/* he sits in a class-room of the old school when the year turns: a deeper house without a way in stands there now, and he stands in its gallery, free to go */
{
  const { page: p3 } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'ha-noi', query: `?at=2003-05-24T09:00&to=${TN}&spot=lop-hoc` });
  const r = await p3.evaluate(async of => {
    const W = window.__world, S = W.site(of), k = W.walker(), there = async () => { for (let n = 0; n < 3000; n++) { W.step(0.04); const C = W.site('pho').city, q = k.at(); if (n > 20 && S.state === 'here' && C && C.settled(q[0], q[2], 120) && !W.sites().some(q => q.live && q.live.state === 'coming')) break; await new Promise(q => setTimeout(q, 15)); } for (let i = 0; i < 60; i++) { W.step(0.04); if (i % 5 === 0) await new Promise(q => setTimeout(q, 30)); } return { at: k.at(), name: document.getElementById('street').textContent }; };
    const key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), goes = () => { const a = k.at(); let far = 0; for (const h of [66, 156, 246, 336]) { k.setPose(a[0], a[1], a[2], h, 0); key('keydown'); for (let i = 0; i < 25; i++) W.step(0.04); key('keyup'); const b = k.at(); far = Math.max(far, Math.hypot(b[0] - a[0], b[2] - a[2])); } k.setPose(a[0], a[1], a[2], a[3], 0); return +far.toFixed(2); };
    const a = await there(), free = goes(); W.setWhen('2013-06-15'); const b = await there(); return { then: a.name, free, now: b.name, off: +Math.hypot(b.at[0] - a.at[0], b.at[2] - a.at[2]).toFixed(1), free2: goes() };
  }, TN);
  ok('the year turns round him in a class-room that is pulled down: he stands beside, on ground he can walk on', /lớp học/.test(r.then) && r.free > 0.5 && !/lớp học/.test(r.now) && r.off > 3 && r.off < 6.5 && r.free2 > 0.8, JSON.stringify(r)); await p3.close();
}
/* the ground is there before the page draws again (a slow machine, a quick line): he stands on the floor he was meant for, his eye over it, and not in the storey below or with his eye at his belt */
{
  const own = browser.newContext.bind(browser), out = []; browser.newContext = async o => { const c = await own(o); await c.addInitScript(() => {
    const raf = window.requestAnimationFrame.bind(window), held = []; let hold = false, since = 0; window.requestAnimationFrame = f => (hold ? held.push(f) : raf(f));
    const t = setInterval(() => { const W = window.__world, f = W && W.foot && W.foot(); if (!f) return; if (!since) { since = performance.now(); hold = true; } if (f.zone || performance.now() - since > 60000) { clearInterval(t); hold = false; for (const g of held.splice(0)) raf(g); } }, 3);
  }); return c; };
  for (const [when, id] of [['2004-10-15T19:30', 'lop-co'], ['2004-08-29T08:00', 'hoi-truong'], ['2002-07-10T08:00', 'be-boi']]) {
    const { foot } = JSON.parse(fs.readFileSync('atlas/atlas.json')).places.find(p => p.id === 'truong-10-10').spots.find(s => s.id === id), { page: p4 } = await openPage(browser, { width: 640, height: 400, mobile: false, place: 'ha-noi', query: `?at=${when}&to=truong-10-10&spot=${id}` });
    const f = await p4.evaluate(async () => { const W = window.__world; for (let i = 0; i < 40; i++) { W.step(0.04); await new Promise(q => setTimeout(q, 30)); } return W.foot(); }); out.push([id, +(f.y - f.feet).toFixed(2), +(f.level - foot[3]).toFixed(2)]); await p4.close();
  }
  browser.newContext = own; ok('the ground comes before the next picture: he stands on the floor he was meant for, his eye over it', out.every(q => Math.abs(q[1] - 1.52) < 0.02 && Math.abs(q[2]) < 0.05), JSON.stringify(out));
}
const bad = logs.filter(l => !/GPU stall/.test(l)); ok('no error on the page', bad.length === 0, [...new Set(bad)].slice(0, 4).join(' | '));
await browser.close(); console.log(results.every(Boolean) ? `all ${results.length} hold` : `${results.filter(v => !v).length} of ${results.length} FAIL`); process.exit(results.every(Boolean) ? 0 : 1);
