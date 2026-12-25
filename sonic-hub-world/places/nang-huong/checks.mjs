// The family's flat in tower CT1 of Nàng Hương and the way to it, lane 583 Nguyễn Trãi and the compound behind it
// (places/ha-noi/buildings/nang-huong): opens both the way a visitor would and checks that they hold — every one of the six times has
// its shapes, its light for the world's three hours and its things; from the door the walker gets to every view and within reach of
// every bright dot; the way in can be walked from the street under the sign, down the lane, through the gate, across the court and up
// the steps to the lift, and the lift leads into the flat and out of it again; what the years change; what a frame costs; a telephone.
// Run from the module's folder after a build: node places/nang-huong/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import { inPiece } from '../../engine/nav.js';
import * as P from './plan.js';
import meta from './meta.js';
import worldMeta from '../ha-noi/meta.js';
import BUILDING from '../ha-noi/buildings/nang-huong/index.js';
import { TREES } from '../ha-noi/buildings/nang-huong/row.js';
import fs from 'fs';
import zlib from 'zlib';

const PLACE = 'nang-huong', CEIL = { calls: 300, tris: 0.6e6, texMB: 150, set: 2.6e6 }, OUT = { calls: 270, tris: 1.05e6 };
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const here = f => new URL(f, import.meta.url), size = f => { try { return fs.statSync(here(f)).size; } catch { return 0; } };
const head = f => { const b = zlib.gunzipSync(fs.readFileSync(here(f))); return JSON.parse(b.subarray(8, 8 + b.readUInt32LE(4)).toString()); };
const ATLAS = JSON.parse(fs.readFileSync(here('../../atlas/atlas.json'))), A = ATLAS.places.find(p => p.id === PLACE), I = A.inside[0], HOURS = meta.hours.map(h => h.id), PH = meta.phases;

/* ── the data ── */
{
  const next = d => { const t = new Date(d + 'T00:00:00Z'); t.setUTCDate(t.getUTCDate() + 1); return t.toISOString().slice(0, 10); };
  ok('the six times follow on one another, from the day the keys were handed over to the day they moved out', PH.length === 6 && PH[0].from === '2013-08-20' && PH[5].to === '2023-02-28' && PH.every((q, i) => q.from <= q.to && (!i || next(PH[i - 1].to) === q.from)), PH.map(q => `${q.id} ${q.from}…${q.to}`).join(' · '));
  const T = (A.times || []).map(t => `${t.id || ''}${t.from}…${t.to}`); ok('the atlas has the same six times', T.length === 6 && PH.every(q => T.some(t => t.endsWith(`${q.from}…${q.to}`))), T.join(' · '));
  ok('its hours are the Hà Nội world\'s three', meta.hours.map(h => `${h.id}:${h.from}`).sort().join() === worldMeta.hours.map(h => `${h.id}:${h.from}`).sort().join());
  const views = ['13', '14', '15', '19'].map(y => `world/ngoai${y}`), sets = [...PH.map(q => `world/nha-${q.id}`), ...views, ...BUILDING.glow.map(n => `../ha-noi/world/b/${n}`)], need = sets.flatMap(n => [`${n}.glow`, ...HOURS.flatMap(h => [`${n}-${h}.glow`, `${n}-${h}.webp`])]);
  ok('every set, indoors and out, has its shapes and its light for every hour', need.every(f => size(f) > 200), need.filter(f => size(f) <= 200).join(', ') || need.length + ' files');
  const wear = (n, base) => head(n + '.glow').mats.flatMap(m => [m.map, m.nmap, m.rmap, m.emap]).filter(Boolean).filter(p => !size(base + p + '.webp')), lack = [...sets.slice(0, 10).flatMap(n => wear(n, 'world/')), ...sets.slice(10).flatMap(n => wear(n, '../ha-noi/world/b/'))]; ok('every picture they wear is there', lack.length === 0, lack.join(', '));
  const heavy = Math.max(...PH.map(q => size(`world/nha-${q.id}.glow`) + Math.max(...HOURS.map(h => size(`world/nha-${q.id}-${h}.glow`) + size(`world/nha-${q.id}-${h}.webp`))))); ok('one time at one hour is not too heavy to fetch', heavy < CEIL.set, (heavy / 1e6).toFixed(2) + ' MB');
  const Z = P.ZONES.map(z => z[0]), eyes = PH.flatMap(q => HOURS.map(h => head(`world/nha-${q.id}-${h}.glow`))); ok('how far the eye opens and how it balances its white is written down for every room, time and hour', eyes.every(e => Z.every(z => e.eye[z] && e.eye[z].length === 4 && e.eye[z].every(v => v > 0 && v < 10))), Z.length + ' rooms');
  const off = A.spots.filter(s => !BUILDING.walk.area.some(a => inPiece(a, s.foot[0], s.foot[1]))), F = BUILDING.walk.floor; ok('every spot of the atlas stands on ground he may walk; the passage lies a metre over the court', A.spots.length === 6 && !off.length && Math.abs(F(I.out[0], I.out[1]) + 12.35) < 0.02 && F(518.1, 5892.2) < -13.2, off.map(s => s.id).join(', ') || A.spots.map(s => s.id).join(', '));
}

const browser = await launch();
/* ── the flat, one time after another ── */
{
  const { page, logs } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: PLACE });
  await page.evaluate(async () => { window.__world.hideIntro(); await window.__world.live().settled(); });
  const first = await page.evaluate(() => ({ phase: window.__world.phase(), buttons: [...document.querySelectorAll('#phases button')].map(b => [b.dataset.phase, b.getAttribute('aria-pressed'), b.textContent]) }));
  ok('it opens as it was when they had just moved in, a button for each of the six times', first.phase === meta.start && first.buttons.map(b => b[0]).join() === PH.map(q => q.id).join() && first.buttons.filter(b => b[1] === 'true').map(b => b[0]).join() === meta.start, first.buttons.map(b => b[2]).join(' · '));
  const lum = () => page.evaluate(() => { const H = window.__world; H.renderOnce(); const c = document.getElementById('scene'), gl = c.getContext('webgl2'), w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = new Uint8Array(4); let s = 0, n = 0; for (let i = 3; i < 14; i++) for (let j = 2; j < 8; j++) { gl.readPixels(Math.round(w * i / 16), Math.round(h * j / 9), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); s += 0.2126 * px[0] + 0.7152 * px[1] + 0.0722 * px[2]; n++; } return s / n; });
  const worst = { calls: 0, tris: 0, tex: 0, at: '' }, said = {}, L = {}, town = {}, astray = [];
  for (const ph of PH) {
    await page.evaluate(async id => { await window.__world.setPhase(id); await window.__world.live().settled(); window.__world.renderOnce(); }, ph.id); town[ph.id] = await page.evaluate(() => window.__world.live().view.group.name);
    const S = await page.evaluate(() => window.__world.solids().map(s => [s.x0, s.x1, s.z0, s.z1, s.y0, s.y1])), hot = await page.evaluate(() => window.__world.hot()), ids = hot.map(h => h.id);
    const cards = []; for (const id of ids.filter(i => i !== 'ra-ngoai')) { await page.evaluate(i => window.__world.card(i), id); cards.push(await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card-b').textContent }))); await page.evaluate(() => document.querySelector('#card [data-close]').click()); }
    said[ph.id] = cards.map(c => c.t + c.b).join('|'); ok(`${ph.name}: every bright dot opens a card with something to say`, ids.length >= 5 && cards.every(c => c.on && c.t.length > 2 && c.b.length > 30), `${ids.length} dots`);
    /* the walker (a circle of 0.19 m the solids between shin and shoulder stop): from the door to every view and dot */
    const B = P.BOUNDS, R = 0.19, st = 0.05, nx = Math.round((B.x1 - B.x0) / st) + 1, nz = Math.round((B.z1 - B.z0) / st) + 1, bl = S.filter(s => s[4] < 1.45 && s[5] > 0.3 && s[5] - s[4] >= 0.02), free = new Uint8Array(nx * nz);
    for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) { const x = B.x0 + i * st, z = B.z0 + j * st; let f = 1; for (const s of bl) { const cx = Math.max(s[0], Math.min(s[1], x)), cz = Math.max(s[2], Math.min(s[3], z)); if ((x - cx) ** 2 + (z - cz) ** 2 < R * R) { f = 0; break; } } free[i * nz + j] = f; }
    const cell = (x, z) => [Math.round((x - B.x0) / st), Math.round((z - B.z0) / st)], seen = new Uint8Array(nx * nz), [si, sj] = cell(P.VIEWS.cua.pose[0], P.VIEWS.cua.pose[2]), q = [[si, sj]]; seen[si * nz + sj] = free[si * nz + sj];
    while (q.length) { const [i, j] = q.pop(); for (const [a, c] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) { if (a < 0 || c < 0 || a >= nx || c >= nz) continue; const k = a * nz + c; if (!free[k] || seen[k]) continue; seen[k] = 1; q.push([a, c]); } }
    const reach = (x, z, r) => { const n = Math.ceil(r / st), [i, j] = cell(x, z); for (let a = i - n; a <= i + n; a++) for (let c = j - n; c <= j + n; c++) if (a >= 0 && c >= 0 && a < nx && c < nz && seen[a * nz + c] && Math.hypot(B.x0 + a * st - x, B.z0 + c * st - z) <= r + 1e-9) return true; return false; };
    P.viewsAt(ph.id); const lost = Object.entries(P.VIEWS).filter(([, v]) => !reach(v.pose[0], v.pose[2], 0.25)).map(e => e[0]), far = hot.filter(h => !reach(h.pos[0], h.pos[2], 1.7)).map(h => h.id);
    ok(`${ph.name}: from the door the walker gets to every view, out onto both balconies, and within reach of every dot`, seen[si * nz + sj] === 1 && !lost.length && !far.length, lost.length || far.length ? `cut off: ${lost.join(', ')}; out of reach: ${far.join(', ')}` : `${(seen.reduce((a, b) => a + b, 0) * st * st).toFixed(0)} m² to walk on`);
    L[ph.id] = {};
    for (const h of HOURS) {
      await page.evaluate(async h => { window.__world.setHour(h); await window.__world.live().settled(); window.__world.renderOnce(); }, h);
      for (const v of Object.keys(P.VIEWS)) { const i = await page.evaluate(n => { window.__world.goto(n); window.__world.renderOnce(); return window.__world.info(); }, v), w = P.VIEWS[v].pose; if (Math.hypot(i.pose[0] - w[0], i.pose[2] - w[2]) > 0.05 || Math.abs(i.pose[3] - w[3]) > 0.5) astray.push(`${ph.id} ${v}`); if (i.calls > worst.calls) { worst.calls = i.calls; worst.at = `${ph.id}, ${v}, ${h}`; } worst.tris = Math.max(worst.tris, i.tris); }
      const at = async p => { await page.evaluate(p => { const W = window.__world; W.setPose(...p); for (let i = 0; i < 60; i++) W.step(0.05); }, p); return lum(); }; L[ph.id][h] = { hall: await at([4.35, 1.52, 5.05, 236, -9]), out: await at([-0.62, 1.52, 5.45, 282, 2]) };
    }
    worst.tex = Math.max(worst.tex, (await page.evaluate(() => window.__world.texMB()))[1]);
  }
  ok('every view stands where its time has it (since 2017 the kitchen is looked at from beside the tall cupboard)', !astray.length && P.viewsAt('n19').bep.pose[2] !== P.viewsAt('he14').bep.pose[2], [...new Set(astray)].join(', '));
  ok('no two times tell the same', new Set(Object.values(said)).size === 6);
  ok('a frame stays under a walked place\'s ceiling at every view and hour of every time', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris && worst.tex <= CEIL.texMB, `at most ${worst.calls} draw calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles, ${worst.tex} MB of pictures`);
  ok('the hall is neither black nor white at any hour; from the balcony the evening is darker than the day', PH.every(q => HOURS.every(h => L[q.id][h].hall > 28 && L[q.id][h].hall < 225) && L[q.id].toi.out < 0.75 * L[q.id].chieu.out), PH.map(q => `${q.id} ${HOURS.map(h => `${h} ${L[q.id][h].hall.toFixed(0)}/${L[q.id][h].out.toFixed(0)}`).join(' ')}`).join(' · '));
  ok('what is seen from its windows is the town of that year', JSON.stringify(town) === JSON.stringify({ trong: 'glow ngoai13', moi: 'glow ngoai13', he14: 'glow ngoai14', n16: 'glow ngoai15', n19: 'glow ngoai19', n23: 'glow ngoai19' }), JSON.stringify(town));
  const tv = await page.evaluate(async () => { const W = window.__world; await W.setPhase('he14'); await W.live().settled(); return [W.live().touch('tivi'), W.live().touch('tivi')]; }); ok('a touch turns the television on, the next one off', tv.join() === 'true,false');
  await page.click('#b-tour'); await page.waitForTimeout(80); const tour = await page.evaluate(() => { for (let i = 0; i < 20; i++) window.__world.step(0.05); return window.__world.touring(); }); await page.click('#b-tour'); ok('the tour starts and stops', tour && !(await page.evaluate(() => window.__world.touring())));
  ok('no errors on the page (the flat)', logs.length === 0, logs.slice(0, 3).join(' | ')); await page.close();
}

/* ── the way there, on foot, from the street to the lift and up ── */
{
  const { page, logs } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'ha-noi', query: `?at=2016-09-25T18:00&to=${PLACE}&spot=dau-ngo` });
  const st = await page.evaluate(async () => { const W = window.__world; for (let i = 0; i < 1500; i++) { W.step(0.03); if (W.site('nang-huong') && W.site('nang-huong').state === 'here' && i > 40) break; await new Promise(r => setTimeout(r, 12)); } return { mode: W.mode(), state: W.site('nang-huong').state, f: W.foot() }; });
  ok('an address with a day and this place sets him down under the sign at the lane\'s mouth, the lane before him', st.mode === 'foot' && st.state === 'here' && Math.hypot(st.f.x - A.spots[0].foot[0], st.f.z - A.spots[0].foot[1]) < 1, JSON.stringify([st.mode, st.state, st.f && [st.f.x, st.f.z]]));
  const way = [[469.3, 5844.9], [481.1, 5855.9], [494.0, 5868.0], [503.3, 5876.9], [511.0, 5886.4], [517.6, 5891.0], [522.3, 5882.6], [524.6, 5879.2]];
  const walk = await page.evaluate(async pts => {
    const W = window.__world, k = W.walker(), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = []; let calls = 0, tris = 0;
    for (const [x, z] of pts) {
      let n = 0, d = 1e9; for (; n < 900; n++) { const q = k.at(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.25 || W.mode() !== 'foot') break; if (n % 8 === 0) { key('keyup'); k.setPose(q[0], q[1], q[2], Math.atan2(x - q[0], -(z - q[2])) * 180 / Math.PI, -4); key('keydown'); } W.step(0.03); if (n % 40 === 0) await new Promise(r => setTimeout(r, 0)); }
      key('keyup'); W.step(0.02); W.renderOnce(); const i = W.info(); calls = Math.max(calls, i.calls); tris = Math.max(tris, i.tris); out.push([+d.toFixed(2), +k.feet.toFixed(2)]); if (d > 0.6) break;
    }
    return { out, calls, tris };
  }, way);
  ok('he walks from the street down the lane, through the gate, across the court, up the steps to the lift', walk.out.length === way.length && walk.out.every(q => q[0] < 0.6) && Math.abs(walk.out[7][1] + 12.35) < 0.03, JSON.stringify(walk.out));
  ok('what a frame costs on the way', walk.calls <= OUT.calls && walk.tris <= OUT.tris, `at most ${walk.calls} draw calls, ${Math.round(walk.tris / 1000)}k triangles`);
  const clear = P => page.evaluate(async P => {          // (how far these spots lie off the edge of the nearest roadway, as the traffic knows it)
    const W = window.__world, off = () => { const C = W.site('pho').city; if (!C) return null; let m = null; for (const T of C.tiles.values()) for (const [k, w, , p] of (T.built && T.ways) || []) if (k & 4) for (let q = 0; q + 3 < p.length; q += 2) for (const [X, Z] of P) { const x = X - T.i * 200, z = Z - T.j * 200, dx = p[q + 2] - p[q], dz = p[q + 3] - p[q + 1], t = Math.max(0, Math.min(1, ((x - p[q]) * dx + (z - p[q + 1]) * dz) / (dx * dx + dz * dz || 1))), d = Math.hypot(x - p[q] - dx * t, z - p[q + 1] - dz * t) - w; if (d < 20) m = Math.min(m ?? 99, d); } return m; };
    W.from([462, -11.8, 5839], [470, -11.8, 5846]); let r = null; for (let i = 0; i < 3000 && r == null; i++) { W.step(0.02); r = off(); if (i % 5 === 0) await new Promise(q => setTimeout(q, 20)); } W.from(); return r;
  }, P), kept = await clear([[467.4, 5834.0], [460.5, 5848.4]]), row = await clear(TREES.filter(([x, z]) => Math.hypot(x - 433, z - 5826) < 150).map(([x, z]) => [x, z]));
  ok('the traffic keeps off the pavement at the lane\'s mouth', kept != null && kept > 0.9, `${kept == null ? 'no street found' : kept.toFixed(2) + ' m'}`);
  ok('… and off the row of old trees across the street', row != null && row > 1, `${row == null ? 'no street found' : row.toFixed(2) + ' m'}`);
  const into = await page.evaluate(async ([gx, gz]) => {
    const W = window.__world, k = W.walker(), q = k.at(); k.setPose(q[0], q[1], q[2], Math.atan2(gx - q[0], -(gz - q[2])) * 180 / Math.PI, -4); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 200 && W.mode() === 'foot'; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 12)); } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true }));
    for (let i = 0; i < 400 && W.mode() !== 'inside'; i++) await new Promise(r => setTimeout(r, 20)); const i = W.inside(); return i && { id: i.id, pose: i.pose, dots: i.dots.map(d => d.id) };
  }, [(I.gate[0] + I.gate[2]) / 2, (I.gate[1] + I.gate[3]) / 2]);
  ok('walking at the lift takes him up into the flat', into && into.id === PLACE && into.dots.includes('ra-ngoai') && !into.dots.includes('cua-ra'), JSON.stringify(into));
  if (into) {
    const when = await page.evaluate(async () => { const W = window.__world, S = W.walker().scene(); for (let i = 0; i < 600; i++) { W.step(0.03); const g = S.children.find(o => /^glow nha-/.test(o.name) && o.visible) || (() => { let f = null; S.traverse(o => { if (/^glow nha-/.test(o.name) && o.visible) f = o; }); return f; })(); if (g) return g.name; await new Promise(r => setTimeout(r, 25)); } return null; });
    ok('the flat he comes into is that of the day he carried with him (25/9/2016)', when === 'glow nha-n16', String(when));
    const G = P.VIEWS.cua.pose, out = await page.evaluate(async ([x, y, z]) => { const W = window.__world, k = W.walker(); k.setPose(x, y, z, 90, -4); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 260 && W.mode() === 'inside'; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 12)); } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 400 && W.mode() !== 'foot'; i++) await new Promise(r => setTimeout(r, 20)); W.step(0.03); return { mode: W.mode(), f: W.foot() }; }, G);
    ok('walking at the front door from inside sets him down before the lift again', out.mode === 'foot' && Math.abs(out.f.x - I.out[0]) < 0.4 && Math.abs(out.f.z - I.out[1]) < 0.7, JSON.stringify([out.mode, out.f && [out.f.x, out.f.z]]));
  }
  const years = await page.evaluate(async () => { const W = window.__world, o = {}; for (const y of [2013, 2014, 2016, 2019]) { W.setYear(y); W.step(0.03); const C = W.site('pho').city, old = () => C.planted.has('nang-huong: the row') && !!W.site('nang-huong').object.getObjectByName('strip'); for (let i = 0; i < 400 && old() !== y < 2015; i++) { W.step(0.02); await new Promise(q => setTimeout(q, 15)); } const g = W.site('nang-huong').object, r = { piers: 0, girders: 0, cream: '', trees: old() }; g.traverse(m => { if (!m.isMesh) return; if (/^nh-tau/.test(m.name) && m.visible) r[/girder/.test(m.name) ? 'girders' : 'piers']++; if (m.material.name === 'ctpink') r.cream = m.material.color.getHexString(); }); o[y] = r; } W.setYear(2016); return o; });
  ok('the railway has no piers in 2013, piers alone in 2014, its girders after; the towers are pink until 2017 and white in 2019', years[2013].piers === 0 && years[2013].girders === 0 && years[2014].piers > 0 && years[2014].girders === 0 && years[2016].girders > 0 && years[2016].cream !== years[2019].cream, JSON.stringify(years));
  ok('the old trees stand across the street in 2013 and 2014, and are gone after', years[2013].trees && years[2014].trees && !years[2016].trees && !years[2019].trees);
  ok('no errors on the page (the way there)', logs.length === 0, logs.slice(0, 3).join(' | ')); await page.close();
}

/* ── a telephone ── */
{
  const { page, logs } = await openPage(browser, { width: 390, height: 844, mobile: true, place: PLACE });
  await page.evaluate(async () => { window.__world.hideIntro(); await window.__world.live().settled(); }); const m = await page.evaluate(() => ({ over: document.documentElement.scrollWidth - innerWidth, bar: document.getElementById('phases').getBoundingClientRect().right <= innerWidth + 1, info: (window.__world.renderOnce(), window.__world.info()) }));
  ok('on a telephone nothing runs off the side', m.over <= 0 && m.bar, JSON.stringify(m)); ok('no errors on the page (a telephone)', logs.length === 0, logs.slice(0, 3).join(' | ')); await page.close();
}
await browser.close(); const bad = results.filter(r => !r).length; console.log(`${results.length - bad}/${results.length}`); process.exit(bad ? 1 : 0);
