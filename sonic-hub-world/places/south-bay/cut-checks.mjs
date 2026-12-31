// South Bay's changes of scene (B3), as he meets them on his telephone, the links followed from page to page:
//   - a drive to a place outside the ground (atlas `far`: Point Vicente, Long Beach, Phước Lộc Thọ — his words of 25/11/2026: such a drive
//     "changes scene", the freeway is not drawn): offered in "Đi đâu" on the days he was there and lived at that home with a car; it leaves
//     by its road with ground and road still before him, the car moving, and the page changes to the place's scene at that day; from there
//     "Ra vùng" brings him in where the ground begins, at the wheel and on the move, on the way home; back in the browser he stands at home
//   - on a day without a car the place has only "Tới đó", and coming back from it he is on foot, as before
//   - a place whose inside is a page of its own and whose kerb the bake found: its bright dot can be seen and touched from beside his car on
//     the days it was his, "Vào …" stands in "Đi đâu", both open that page at that day, and "Ra vùng" there brings him back to the kerb
// Run from the module's folder after a build: node places/south-bay/cut-checks.mjs [place id …]
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import { whenOf, atOf, holds } from '../../engine/atlas.js';
import meta from './meta.js';

const rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), ATL = rd('../../atlas/atlas.json'), RJ = rd('./world/routes.json'), IX = rd('./world/index.json'), BK = rd('./world/places.json').places;
const ASKED = process.argv.slice(2), TZ = meta.tz, wait = ms => new Promise(f => setTimeout(f, ms));
const browser = await launch(), results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const placeOf = id => ATL.places.find(p => p.id === id), PL = ATL.places.filter(p => p.region === 'south-bay' && p.level >= 1 && (!ASKED.length || ASKED.includes(p.id)));
const PHONE = { width: 390, height: 844, mobile: true, place: 'south-bay' };
/** the page has come to an address: its path, ready, and what it says */
const arrive = async (page, path) => { const there = await page.waitForURL(u => u.pathname.replace(/\.html$/, '') === path, { timeout: 90000 }).then(() => true).catch(() => false); if (!there) return false; return page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 120000 }).then(() => true).catch(() => false); };
const rowOf = (page, id) => page.evaluate(i => { const W = window.__world; W.panel(true, 'near'); const r = W.panelState().rows.find(q => q.id === i) || null; return r; }, id);
const press = (page, id, words) => page.evaluate(([i, w]) => { const b = [...document.querySelectorAll(`#panel .go-row[data-place="${i}"] .go-btn`)].find(e => e.textContent.trim() === w); if (!b) return false; b.click(); return true; }, [id, words]);

/* ── places outside the ground ── */
const carDays = ATL.ways.filter(w => w.kind === 'car').flatMap(w => w.times).filter(t => !t.regions || t.regions.includes('south-bay'));
for (const p of PL.filter(p => p.far)) {
  const out = RJ.filter(r => r.edge === 'out' && r.toPlace === p.id), back = RJ.filter(r => r.edge === 'in' && r.fromPlace === p.id), scene = p.inside[0].scene;
  if (p.times.some(t => carDays.some(q => holds(q, t.from)))) ok(`${p.id}: a drive there and one back for each home he had with a car on a day he was there`, out.length >= 1 && out.length === back.length && out.every(r => back.some(b => b.toPlace === r.fromPlace)), `${out.map(r => r.id).join(', ')}; ${back.map(r => r.id).join(', ')}`);
  else ok(`${p.id}: he had no car on any day he was there, and no drive there or back is in the world`, !out.length && !back.length, `${p.times.map(t => t.from).join(', ')}; ${[...out, ...back].map(r => r.id).join(', ') || 'none'}`);   // (2015: others drove)
  for (const r of back) {                                                        // he comes in at the road's speed: a red he could not stop for would be driven through
    const J = rd(`./world/routes/${r.id}.json`), x = J.pts[0] / 1000, z = J.pts[1] / 1000, h = J.hd[0] / 1e5, ux = Math.cos(h), uz = Math.sin(h), bars = [];
    for (let i = Math.floor(x / 500) - 1; i <= Math.floor(x / 500) + 1; i++) for (let j = Math.floor(z / 500) - 1; j <= Math.floor(z / 500) + 1; j++) {
      if (!IX.tiles.some(t => t[0] === i && t[1] === j)) continue;
      for (const m of rd(`./world/tiles/${i}_${j}.json`).m || []) if (m[0] === 3) for (let q = 2; q + 3 < m.length; q += 2) for (let k = 0; k <= 10; k++) { const X = i * 500 + (m[q] + (m[q + 2] - m[q]) * k / 10) / 100 - x, Z = j * 500 + (m[q + 1] + (m[q + 3] - m[q + 1]) * k / 10) / 100 - z, on = X * ux + Z * uz; if (on > -3 && Math.abs(Z * ux - X * uz) < 4) bars.push(on); }
    }
    const first = Math.min(...bars, 1e9);
    ok(`${r.id}: he comes in past a crossing, not into one: no crosswalk within 60 m before him, the first light 100 m off or more`, first > 60 && (!J.ctl.length || J.ctl[0][0] >= 100), `the first crosswalk ${first < 1e9 ? first.toFixed(0) + ' m on' : 'none near'}, the first line ${J.ctl.length ? J.ctl[0][0] + ' m' : 'none'}`);
  }
  for (const r of out) {
    const J = rd(`./world/routes/${r.id}.json`), n = J.pts.length / 2, x = J.pts[2 * n - 2] / 1000, z = J.pts[2 * n - 1] / 1000, h = J.hd[n - 1] / 1e5, tiles = new Set(IX.tiles.map(t => t[0] + '_' + t[1]));
    const seen = []; for (let d = 0; d <= 700; d += 50) seen.push(tiles.has(Math.floor((x + Math.cos(h) * d) / 500) + '_' + Math.floor((z + Math.sin(h) * d) / 500)));
    ok(`${r.id}: where the page changes, ground lies on before him for 700 m`, seen.every(Boolean), `it ends at (${x.toFixed(0)}, ${z.toFixed(0)}) heading ${((h * 180 / Math.PI + 450) % 360).toFixed(0)}° from north, ${(r.length / 1000).toFixed(1)} km from ${r.fromPlace}; ground for ${50 * seen.filter(Boolean).length - 50} m`);
    const home = placeOf(r.fromPlace), t = p.times.find(t => home.times.some(q => holds(q, t.from)) && carDays.some(q => holds(q, t.from))), at = atOf(t.from, 15, 0, TZ);
    const { page, logs } = await openPage(browser, { ...PHONE, query: `?at=${at}&to=${home.id}`, pause: false });
    const row = await rowOf(page, p.id);
    ok(`${r.id}: on ${t.from}, at home, "Đi đâu" has the drive there and the way straight there`, row && row.buttons.join('|') === 'Lái tới|Tới đó', row ? row.buttons.join(' · ') : 'no row');
    await press(page, p.id, 'Lái tới'); await page.waitForFunction(() => window.__world.car().phase === 'driving' && !document.getElementById('fade').classList.contains('on'), null, { timeout: 60000 }).catch(() => {});
    await page.waitForFunction(() => window.__world.car().s > 0.5, null, { timeout: 60000 }).catch(() => {});
    const d0 = await page.evaluate(() => { const W = window.__world, c = W.car(); W.panel(true, 'near'); const w = document.querySelector('.go-where').textContent, S = W.panelState(); W.panel(false); return { route: W.drive().route.id, s: c.s, v: c.v, say: document.getElementById('say').textContent, w, going: (S.rows.find(q => /Tới nơi/.test(q.buttons.join())) || {}).id }; });
    ok(`${r.id}: "Lái tới" and he drives there; no distance is said that the map here does not know`, d0.route === r.id && d0.s > 0.2 && !/còn/.test(d0.say) && !/còn/.test(d0.w) && d0.going === p.id, `"${d0.say}"; "${d0.w}"`);
    // the last stretch, the page's own frames running: what the car and the black do is written down frame by frame, and read on the page he comes to
    await page.evaluate(() => { const W = window.__world, R = W.drive().route; W.jumpTo(R.length - 90, true); const f = () => { const c = W.car(); localStorage.setItem('cut', JSON.stringify({ v: c.v, left: R.length - c.s, black: +getComputedStyle(document.getElementById('fade')).opacity, slip: document.getElementById('arrive').classList.contains('on') })); requestAnimationFrame(f); }; f(); });
    const came = await arrive(page, `/places/${scene}`);
    const a = came ? await page.evaluate(() => ({ cut: JSON.parse(localStorage.getItem('cut')), at: new URL(location.href).searchParams.get('at'), where: document.getElementById('where').textContent, phase: window.__world.phase ? window.__world.phase() : null })) : null;
    ok(`${r.id}: at its end the page changes to the scene, the car still moving, the black down`, came && a.cut.v > 8 && a.cut.black > 0.9 && !a.cut.slip, a ? `${(a.cut.v * 3.6).toFixed(0)} km/h, ${a.cut.left.toFixed(0)} m of the drive left, the black at ${a.cut.black.toFixed(2)}` : 'NOT there');
    if (!came) { await page.context().close(); continue; }
    ok(`${r.id}: the scene is of that day`, whenOf(a.at, TZ).when === t.from, `${a.at} · ${a.where}`);
    // … and home again
    const way = await page.evaluate(() => { document.getElementById('b-go').click(); const l = [...document.querySelectorAll('#go-links a')].find(e => /Ra vùng/.test(e.textContent)); if (!l) return null; const h = l.getAttribute('href'); l.click(); return h; });
    const home2 = await arrive(page, '/places/south-bay'), b = back.find(q => q.toPlace === r.fromPlace);
    const c = home2 ? await page.evaluate(async () => { const W = window.__world, c0 = W.car(), t0 = W.clock(); await new Promise(f => setTimeout(f, 2500)); const c1 = W.car(); return { route: (W.drive().route || {}).id, v0: c0.v, s0: c0.s, s1: c1.s, t: W.clock() - t0, phase: c1.phase, mode: W.mode(), intro: document.documentElement.classList.contains('intro'), when: W.when(), say: document.getElementById('say').textContent }; }) : null;
    ok(`${b && b.id}: "Ra vùng" in the scene and he is at the wheel where the ground begins, moving, on the way home`, home2 && c.route === b.id && c.phase === 'driving' && c.v0 > 8 && c.s0 < 80 && c.s1 > c.s0 && !c.mode && !c.intro && c.when === t.from, c ? `${way}: ${c.route}, ${(c.v0 * 3.6).toFixed(0)} km/h at ${c.s0.toFixed(0)} m, ${c.s1.toFixed(0)} m after ${c.t.toFixed(1)} s; "${c.say}"` : 'NOT there');
    if (home2) {
      await page.goBack(); const s2 = await arrive(page, `/places/${scene}`); await page.goBack(); const s3 = s2 && await arrive(page, '/places/south-bay');
      const e = s3 ? await page.evaluate(() => ({ here: window.__world.atlas().here, mode: window.__world.mode(), black: document.getElementById('fade').classList.contains('on') })) : null;
      ok(`${r.id}: back twice in the browser and he stands at home, where he set out`, e && e.here === home.id && e.mode === 'foot' && !e.black, e ? `${e.here}, ${e.mode}` : 'NOT there');
    }
    ok(`${r.id}: no errors on the way`, logs.length === 0, logs.slice(0, 3).join(' | '));
    await page.context().close();
  }
  // a day he had no car
  const on = p.times.find(t => !carDays.some(q => holds(q, t.from)));
  if (on) {
    const lived = [].concat(p.far.from).map(placeOf).find(h => h.times.some(q => holds(q, on.from))), at = atOf(on.from, 11, 0, TZ);
    const { page, logs } = await openPage(browser, { ...PHONE, query: `?at=${at}&to=${lived.id}`, pause: false }), row = await rowOf(page, p.id);
    await page.goto(`http://world.test/places/south-bay?at=${at}&from=${p.id}`); await page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 120000 }).catch(() => {});
    const e = await page.evaluate(() => ({ mode: window.__world.mode(), car: window.__world.atlas().car, when: window.__world.when() }));
    ok(`${p.id}: on ${on.from}, without a car, only "Tới đó"; back from it he is on foot`, row && row.buttons.join('|') === 'Tới đó' && e.mode === 'foot' && !e.car && e.when === on.from && !logs.length, `${row ? row.buttons.join(' · ') : 'no row'}; ${e.mode}, ${e.when} ${logs.slice(0, 2).join(' | ')}`);
    await page.context().close();
  }
}

/* ── an inside with a page of its own, from the kerb before it ── */
for (const p of PL.filter(p => BK[p.id] && BK[p.id].door)) {
  const i = p.inside.find(q => !q.door), t = p.times[0], at = atOf(t.from, 15, 0, TZ), door = BK[p.id].door;
  const { page, logs } = await openPage(browser, { ...PHONE, query: `?at=${at}&to=${p.id}`, pause: false });
  const see = () => page.evaluate(async ([scene, d]) => {
    const W = window.__world, f = W.foot(), h = Math.atan2(d[0] - f.x, f.z - d[2]) * 180 / Math.PI; W.footTo(f.x, f.z, h, 0); for (let k = 0; k < 10; k++) await new Promise(q => requestAnimationFrame(q));
    const q = W.walker().hot().find(x => x.id === 'door:' + scene) || null, s = W.walker().project(...d); W.panel(true, 'near'); const r = W.panelState().rows.find(x => x.here); W.panel(false);
    /* (what stands between his eye and the dot: a parked car's roof, a trunk; leaves and glass let it through) */
    const T3 = W.stage().THREE, e = new T3.Vector3(...W.eye()), to = new T3.Vector3(...d).sub(e), far = to.length(), ray = new T3.Raycaster(e, to.normalize(), 0.3, far - 0.04), solid = [];
    W.scene().traverseVisible(o => { if (o.isMesh && ![].concat(o.material).some(m => m.alphaTest > 0 || m.transparent)) solid.push(o); }); const before = ray.intersectObjects(solid, false)[0];
    return { hides: before ? `${before.object.name || before.object.parent.name || before.object.type}, ${before.distance.toFixed(1)} m off` : null, dot: q && { pos: q.pos, shown: q.shown }, s, w: innerWidth, h: innerHeight, dist: Math.hypot(d[0] - f.x, d[2] - f.z), row: r ? r.buttons : null, id: r && r.id, car: W.myCar().visible };
  }, [i.scene, door]);
  const into = `Vào ${p.short}`, front = (p.afoot || [])[0], by = front && await see();
  /* a front that looks away from its car park has a spot on foot before it (`afoot`): from the car "Đi đâu" leads there and in, and there he is before the dot */
  if (front) { ok(`${p.id}: by his car, behind the row, "Đi đâu" has "${into}" and "Sang ${front.name}"`, by.car && by.id === p.id && by.row.includes(into) && by.row.includes(`Sang ${front.name}`) && by.dist < 60, `${by.dist.toFixed(0)} m from the door; ${(by.row || []).join(' · ')}${by.hides ? '; the dot is hidden by ' + by.hides : ''}`); await page.evaluate(async f => { const W = window.__world; W.footTo(f[0], f[1], f[2], 0); await new Promise(r => setTimeout(r, 1200)); }, front.foot); }
  const a = await see();
  ok(`${p.id}: on ${t.from}, ${front ? 'before its front' : 'by his car at the kerb'}, the bright dot of its inside is there to touch, and "${into}" stands in "Đi đâu"`, a.dot && a.dot.shown && !a.hides && a.car && a.dist < 60 && a.s[2] < 1 && a.s[0] > 8 && a.s[0] < a.w - 8 && a.s[1] > 8 && a.s[1] < a.h - 8 && a.id === p.id && a.row.includes(into), `${a.dist.toFixed(0)} m off, at ${a.s.slice(0, 2).map(Math.round).join(', ')} of ${a.w} × ${a.h}; ${(a.row || []).join(' · ')}${a.hides ? '; HIDDEN by ' + a.hides : ''}`);
  await page.mouse.click(a.s[0], a.s[1]); const inn = await arrive(page, `/places/${i.scene}`), day = inn ? await page.evaluate(() => new URL(location.href).searchParams.get('at')) : null;
  ok(`${p.id}: a touch on the dot opens the inside's own page, of that day`, inn && whenOf(day, TZ).when === t.from, day || 'NOT there');
  if (inn) {
    await page.evaluate(() => { document.getElementById('b-go').click(); [...document.querySelectorAll('#go-links a')].find(e => /Ra vùng/.test(e.textContent)).click(); });
    const out = await arrive(page, '/places/south-bay'), e = out ? await page.evaluate(() => ({ here: window.__world.atlas().here, mode: window.__world.mode(), when: window.__world.when(), car: window.__world.myCar().visible })) : null;
    ok(`${p.id}: "Ra vùng" there brings him back to the kerb, his car beside him`, e && e.here === p.id && e.mode === 'foot' && e.when === t.from && e.car, e ? `${e.here}, ${e.mode}, ${e.when}` : 'NOT there');
    if (out) {
      await page.evaluate(id => { const W = window.__world; W.panel(true, 'near'); document.querySelector(`#panel .go-row[data-place="${id}"] [data-do="in"]`).click(); }, p.id);
      ok(`${p.id}: and "${into}" in "Đi đâu" leads there as the dot does`, await arrive(page, `/places/${i.scene}`));
    }
  }
  await page.goto(`http://world.test/places/south-bay?at=${atOf('2022-12-01', 15, 0, TZ)}&to=${p.id}`); await page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 120000 }).catch(() => {});
  const n = await see();
  ok(`${p.id}: on another day (1/12/2022) the dot is not there, nor "${into}"`, !(n.dot && n.dot.shown) && !(n.row || []).includes(into), (n.row || []).join(' · ') || 'no button');
  ok(`${p.id}: no errors`, logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}
await browser.close(); const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`); process.exit(bad ? 1 : 0);
