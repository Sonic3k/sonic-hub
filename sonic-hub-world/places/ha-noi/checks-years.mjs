// The streets that stand in other years — the old Nguyễn Bá Ngọc school, Đội Cấn before it, Liễu Giai — as a visitor meets them:
// in each period the plots stand in the shape of that year and in no other, their ground has no hole one could fall into, and he
// goes on foot, by the keys, from Đội Cấn down the lane, through the gate, over the yard and up the stairs.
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
ok('the ground of the Lotte tower is what it was that day', lots.length === 4 && lots.every(([d, s]) => s === lot.stage(d)) && new Set(lots.map(q => q[1])).size === 3, lots.map(q => q.join(' ')).join(', '));
ok('a frame there costs what it may', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, `${worst.calls} calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles (${worst.on})`);

/* on foot into the school */
for (const y of [1998, 2010, 2014]) {
  await stand(y, null, -537.3, -147.6, 177); const w = await page.evaluate(async ([G0]) => {
    const W = window.__world, k = W.walker(), F = W.site('pho').city.walk, D = 0.15, from = [-537.3, -147.6, G0], key = (x, z, h) => `${Math.round(x / D)},${Math.round(z / D)},${Math.round(h * 2)}`;
    const Q = [[from]], was = new Map([[key(...from), null]]); let end = null, cells = 0; const goal = (x, z, h) => Math.hypot(x + 567.95, z + 75.1) < 0.6 && h > G0 + 3;            // (the upper gallery)
    const rooms = [[-568.47, -96.39, 0.05, 0.6], [-565.03, -55.6, 3.3, 4], [-552.86, -60.51, 0.05, 0.6]], been = [0, 0, 0];                                         // (the inside of the communal house, before its altar; the terrace behind the stair's head; a class-room of the southern row)
    /* the shortest way that keeps clear of the walls where it can: a step with no elbow-room (a door, the narrow stair) counts as four */
    for (let c = 0; c < Q.length && !(end && been.every(Boolean)); c++) for (const p of Q[c] || []) {
      const [x, z, h] = p; cells++; if (!end && goal(x, z, h)) end = p; rooms.forEach(([u, v, lo, hi], j) => { if (Math.hypot(x - u, z - v) < 0.8 && h - G0 > lo && h - G0 < hi) been[j] = 1; });
      for (const [a, b] of [[D, 0], [-D, 0], [0, D], [0, -D]]) { const u = x + a, v = z + b; if (u < -592 || u > -522 || v < -152 || v > -40 || !F.free(u, v, h)) continue; const g = F.floor(u, v, h), q = key(u, v, g); if (Math.abs(g - h) > 0.45 || was.has(q)) continue; was.set(q, p); const n = c + ([[0.22, 0], [-0.22, 0], [0, 0.22], [0, -0.22]].every(([a, b]) => F.free(u + a, v + b, g)) ? 1 : 4); (Q[n] ||= []).push([u, v, g]); }
    }
    if (!end) return { found: false, cells, open: been.join('') }; const way = [], open = been.join(''); for (let q = end; q; q = was.get(key(...q))) way.unshift(q); const press = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })); let far = 0, step = 0, last = k.feet, high = -99;
    /* (caught at a corner of what stands there, he takes a step to one side, then to the other, as anyone would) */
    for (let i = 4; i < way.length; i += 4) { const [x, z] = way[Math.min(i, way.length - 1)]; let d = 9; for (let n = 0; n < 260; n++) { const q = k.at(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.3) break; press('keyup'); k.setPose(q[0], q[1], q[2], Math.atan2(x - q[0], -(z - q[2])) * 180 / Math.PI + (n % 60 > 47 ? (n % 120 > 60 ? 70 : -70) : 0), 0); press('keydown'); W.step(0.03); step = Math.max(step, Math.abs(k.feet - last)); last = k.feet; high = Math.max(high, last); } press('keyup'); far = Math.max(far, d); if (d > 1.2) return { found: true, stuck: [x, z], at: k.at().map(v => +v.toFixed(2)), of: way.length, i }; if (i % 40 === 0) await new Promise(r => setTimeout(r, 0)); }
    return { found: true, metres: Math.round(way.length * D), far: +far.toFixed(2), step: +step.toFixed(2), feet: +(k.feet - G0).toFixed(2), open };
  }, [G0]);
  ok(`${y}: on foot from Đội Cấn down the lane, through the gate, over the yard and up the stairs`, w.found && !w.stuck && w.feet > 3 && w.step < 0.4, JSON.stringify(w));
  ok(`${y}: the communal house in the yard is open to him, the terrace behind the stair's head, a class-room under tin`, w.open === '111', w.open);
}
await page.close();
/* by an address that says when, where and which spot: there he stands once the ground has come, on a floor over the street too; one that is not there on that day (a class-room of the school that was pulled down) leads to the place's first */
const NBN = 'truong-nguyen-ba-ngoc', TN = 'truong-thong-nhat';
for (const [day, id, of, to = id] of [['1998-05-20', 'san-truong', NBN], ['2014-03-01', 'tang-2', NBN], ['2014-03-01', 'dau-ngo-294', NBN], ['2003-05-24', 'lop-hoc', TN], ['2003-05-24', 'san-khau', TN], ['2013-06-15', 'san-khau', TN], ['2013-06-15', 'lop-hoc', TN, 'cong-truong']]) {
  const { foot } = JSON.parse(fs.readFileSync('atlas/atlas.json')).places.find(p => p.id === of).spots.find(s => s.id === to), { page: p2 } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'ha-noi', query: `?at=${day}T09:00&to=${of}&spot=${id}` });
  const r = await p2.evaluate(async of => { const W = window.__world, S = W.site(of); for (let n = 0; n < 3000 && !(S.state === 'here' && W.foot() && W.foot().zone); n++) { W.step(0.04); await new Promise(q => setTimeout(q, 15)); } for (let i = 0; i < 20; i++) { W.step(0.04); await new Promise(q => setTimeout(q, 15)); } const f = W.foot() || {}; return { when: W.when(), zone: !!f.zone, x: f.x, z: f.z, feet: +(W.walker().feet + 13.4).toFixed(2) }; }, of);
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
const bad = logs.filter(l => !/GPU stall/.test(l)); ok('no error on the page', bad.length === 0, [...new Set(bad)].slice(0, 4).join(' | '));
await browser.close(); console.log(results.every(Boolean) ? `all ${results.length} hold` : `${results.filter(v => !v).length} of ${results.length} FAIL`); process.exit(results.every(Boolean) ? 0 : 1);
