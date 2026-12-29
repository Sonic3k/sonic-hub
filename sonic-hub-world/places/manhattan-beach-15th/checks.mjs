// 15th Street, Manhattan Beach, on 6/10/2019: holds the six cars to their order and their places, the street to the map, the sun to the almanac, his standpoints to ground he can stand on; the page to a place's ceilings.
// Run from the module's folder after a build: node places/manhattan-beach-15th/checks.mjs  (modelled on places/hawthorne-344/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'manhattan-beach-15th';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000, D = Math.PI / 180;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
const DAYS = ['2019-10-06'], HOURS = { '2019-10-06': ['chieu'] };

let P, place, SP, SUN, ROW;
try {
  P = await import('./plan.js'); const before = typeof document, mod = await import('./place.js'); place = mod.default; SUN = mod.SUN; ROW = (await import('./row.js')).CARS; SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }

/** where the sun stands over the crossing (degrees from north, degrees up, lifted by the air as Bennett's formula has it), by the almanac's own short formula */
function sunAt(utc) { const d = (Date.parse(utc) - Date.UTC(2000, 0, 1, 12)) / 864e5, g = (357.529 + 0.98560028 * d) * D, L = (280.459 + 0.98564736 * d + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * D, e = 23.436 * D, ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), de = Math.asin(Math.sin(e) * Math.sin(L)), H = ((18.697374558 + 24.06570982441908 * d) * 15 - 118.3925) * D - ra, p = 33.8395 * D, h = Math.asin(Math.sin(p) * Math.sin(de) + Math.cos(p) * Math.cos(de) * Math.cos(H)) / D; return [(Math.atan2(-Math.sin(H), Math.tan(de) * Math.cos(p) - Math.sin(p) * Math.cos(H)) / D + 360) % 360, h + 1 / Math.tan((h + 7.31 / (h + 4.4)) * D) / 60]; }
{
  const M = place.meta, kinds = P.CARS.map(([id]) => ROW[id].kind).join(), gap = P.CARS.slice(1).map((c, i) => c[1] - P.CARS[i][1] - 2 * P.HALF[1]), tail = P.CARS.map(([, , t]) => P.KERB - t - 2.83);
  ok('six cars in the order of his pictures, from the sea: a dark wagon, the grey one, the green sedan, the one with the black top, the teal wagon, the open one with its hood up; their backs to the north kerb', kinds === 'wagon,wagon,sedan,coupe,wagon,open' && !!ROW.maroon.open && !!ROW.green.rack && gap.every(g => g > 0.6) && tail.every(t => t > 0.2 && t < 1.0), `${gap.map(r2)} m between them, ${tail.map(r2)} m to the kerb`);
  ok('white walls on the tyres of the three that had them, and on no other', ['green', 'teal', 'maroon'].every(k => ROW[k].white) && ['plum', 'grey', 'blue'].every(k => !ROW[k].white));
  const off = SP.map(s => [s.id, P.walk(s.pose[0], s.pose[2]), s.pose[1]]).filter(([, w, y]) => w === null || y - w < 1.3 || y - w > 1.75); ok('he can stand at every one of his standpoints, the camera 1.3 to 1.75 m over the street', SP.length === 9 && off.length === 0, off.map(o => o.join(' ')).join(' | '));
  ok('one afternoon, one minute of it, tz −14', M.phases.map(p => p.id).join() === DAYS.join() && M.hours.map(h => h.id).join() === 'chieu' && M.tz === -14 && SP.every(s => s.phase === DAYS[0] && s.hour === 'chieu'));
  const a = sunAt('2019-10-06T21:21:00Z'); ok('the sun stands where the almanac has it at 14:21 (within 0.6°)', Math.abs(a[0] - SUN[0]) < 0.6 && Math.abs(a[1] - SUN[1]) < 0.6, `${a.map(r2)} / ${SUN}`);
  const files = fs.readdirSync(`places/${PLACE}`).filter(f => /\.js$/.test(f)).map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('\n'), said = [...new Set([...files.matchAll(/(?:fillText|strokeText)\('([^']*)'/g)].map(m => m[1]))], brand = ['chrys' + 'ler', 'che' + 'vrolet', 'fleet' + 'master', 'merc' + 'ury', 'dod' + 'ge', 'ply' + 'mouth', 'pack' + 'ard', 'pont' + 'iac', 'bu' + 'ick'].filter(w => new RegExp(w, 'i').test(files));
  ok('two words out there, the plate at the car park\'s way in and the street\'s own at the lights; no maker\'s name anywhere, no picture file in the folder', said.join('|') === 'ENTER|Fifteenth St' && !brand.length && fs.readdirSync(`places/${PLACE}`).every(f => /\.(js|mjs|md)$/.test(f)), said.join(', ') + (brand.length ? ' · ' + brand : ''));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0; page.setDefaultTimeout(0);
  ok('the place is built and drawn in time (14 s here, in software)', took < 14000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.pause(true); });
  const V = P.views(), st = await page.evaluate(() => ({ hot: window.__world.hot(), pose: window.__world.pose(), phase: window.__world.phase() }));
  ok('it opens before the green car', st.phase === DAYS[0] && Math.hypot(st.pose[0] - V['xe-xanh'].pose[0], st.pose[2] - V['xe-xanh'].pose[2]) < 0.1 && st.hot.length === 0, JSON.stringify(st.pose));
  /* where he may walk */
  { const G = 0.25, fl2 = (x, z) => place.floor(x, z, 0), seen = new Map(), VV = Object.entries(V), c0 = V['xe-xanh'].pose, q = [[Math.round(c0[0] / G), Math.round(c0[2] / G)]]; seen.set(q[0].join(), fl2(q[0][0] * G, q[0][1] * G));
    while (q.length) { const [i, j] = q.pop(), h = seen.get([i, j].join()); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + b], x = k[0] * G, z = k[1] * G; if (seen.has(k.join()) || x < P.BOUNDS.x0 || x > P.BOUNDS.x1 || z < P.BOUNDS.z0 || z > P.BOUNDS.z1) continue; const f = fl2(x, z); if (f > h + 0.5 || f < h - 0.6) continue; seen.set(k.join(), f); q.push(k); } }
    const reach = (x, z, R = 2) => { for (let a = -R; a <= R; a++) for (let b = -R; b <= R; b++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + b].join())) return true; return false; }, cut = SP.filter(s => !reach(s.pose[0], s.pose[2])).map(s => s.id).concat(VV.filter(([, v]) => !reach(v.pose[0], v.pose[2])).map(([k]) => k));
    const into = [...seen.keys()].map(k => k.split(',').map(v => v * G)).filter(([x, z]) => { const [s, t] = P.st(x, z); return P.CARS.some(([, cs, ct]) => Math.abs(s - cs) < P.HALF[1] - 0.05 && Math.abs(t - ct) < P.HALF[0] - 0.2); }), between = P.CARS.slice(1).map((c, i) => reach(...P.at((c[1] + P.CARS[i][1]) / 2, 5), 1)), behind = P.CARS.every(([, s]) => reach(...P.at(s, 9.0), 3));
    ok('he can walk to every standpoint and every named view, between any two of the cars, behind them on the walk, over the street to the other side; never through a car', cut.length === 0 && into.length === 0 && between.every(Boolean) && behind && reach(...P.at(10, -10)) && reach(...P.at(-10, 0)), cut.join(', ') || `${Math.round(seen.size * G * G)} m²`); }
  await page.evaluate(() => window.__world.goto('xe-xanh')); await page.waitForTimeout(900); await page.evaluate(() => { const p = window.__world.pose(); window.__world.setPose(p[0], p[1], p[2], 40, -4); }); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 6000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()), [ws, wt] = P.st(w[0], w[2]); ok('keys: he walks up to the green car and stops before it, his eye 1.6 m over the street', P.walk(w[0], w[2]) !== null && Math.abs(w[1] - P.walk(w[0], w[2]) - 1.6) < 0.2 && Math.hypot(ws - 18.6, wt - 2.4) < 3.4, JSON.stringify(w));
  /* no hole: under the horizon there is land or water everywhere */
  const poses = [...Object.values(V).map(v => v.pose), ...[[-10, 0, 249, 0], [30, 0, 69, 0], [10, -10, 339, -2], [10, 10.6, 159, -2], [30, -9, 20, 0]].map(([a, b, h, p]) => { const [x, z] = P.at(a, b); return [x, 1.7, z, h, p]; })];
  const hole = await page.evaluate(poses => { const W = window.__world, sc = W.scene(), hid = ['measured-sky', 'sky'].map(n => sc.getObjectByName(n)).filter(Boolean), src = document.getElementById('scene'), c = document.createElement('canvas'); sc.traverse(o => { if (['wisps', 'cloud-deck'].includes(o.name)) hid.push(o); }); c.width = 240; c.height = 150; const g = c.getContext('2d', { willReadFrequently: true }), snap = () => { W.renderOnce(); g.fillStyle = '#000'; g.fillRect(0, 0, 240, 150); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data; }; W.setLook(''); W.setHour('chieu'); W.hold(true); W.setFov(75); const was = hid.map(o => o.visible), count = p => { W.setPose(...p); const a = snap().slice(); hid.forEach(o => { o.visible = false; }); const b = snap().slice(); hid.forEach((o, i) => { o.visible = was[i]; }); const cam = W.camera(); let n = 0; for (let k = 0; k < 36000; k++) { const i = k * 4; if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) <= 60) continue; const v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position).normalize(); if (v.y < -0.012) n++; } return n / 36000; }; const out = poses.map(count), sea = []; sc.traverse(o => { if (o.isMesh && (['asphalt', 'concrete', 'grass', 'mulch'].includes(o.name) || (o.material && o.material.isMeshLambertMaterial))) sea.push(o); }); sea.forEach(o => { o.visible = false; }); const torn = count(poses[1]); sea.forEach(o => { o.visible = true; }); W.hold(false); return { out, torn }; }, poses);
  ok('no hole in the land: under the horizon no sky is seen (and with the ground taken away the same count finds the hole)', hole.out.every(v => v < 0.0003) && hole.torn > 0.03, hole.out.map(v => (v * 100).toFixed(2) + ' %').join(' ') + ` · without the ground ${(hole.torn * 100).toFixed(0)} %`);
  const flat = [], bright = {}; let worst = { calls: 0, tris: 0 };
  for (const d of DAYS) { await page.evaluate(d => window.__world.setPhase(d), d); for (const hour of HOURS[d]) for (const look of ['', 'hoat-hinh']) for (const [k, v] of Object.entries(V)) { if (v.phase && v.phase !== d) continue;
    const q = await page.evaluate(([hour, look, p]) => { const W = window.__world; W.setHour(hour); W.setLook(look); W.setFov(60); W.setPose(...p); W.renderOnce(); const I = W.info(), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(src, 0, 0, 120, 75); const e = g.getImageData(0, 0, 120, 75).data, n = e.length / 4, l = []; let m = 0, bk = 0, w = 0, v = 0; for (let i = 0; i < e.length; i += 4) { const y = 0.2126 * e[i] + 0.7152 * e[i + 1] + 0.0722 * e[i + 2]; l.push(y); m += y / n; if (y < 6) bk++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: bk / n, white: w / n, sd: Math.round(Math.sqrt(v)), calls: I.calls, tris: I.tris }; }, [hour, look, v.pose]);
    worst = { calls: Math.max(worst.calls, q.calls), tris: Math.max(worst.tris, q.tris) }; if (!look) bright[hour] = Math.max(bright[hour] || 0, q.m); if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${hour} ${k}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`); } }
  ok('in both looks, a picture that is neither black nor burnt from every view', flat.length === 0, flat.join(' | ') || JSON.stringify(bright));
  ok('a frame from every view, in both looks, stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls, ${worst.tris} triangles`);
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
  /* come at the moment of a picture, he stands where he took it; the hours are that day's own */
  { const o = await open({ width: 390, height: 844, mobile: true }, { query: '?at=2019-10-07T04:21' }), g = await o.page.evaluate(() => { window.__world.hideIntro(); return { phase: window.__world.phase(), pose: window.__world.pose() }; }), p = V['xe-xanh'].pose; ok('come at 04:21 on 7/10 (Vietnam\'s clock) he stands before the green car on 6/10/2019', g.phase === DAYS[0] && Math.hypot(g.pose[0] - p[0], g.pose[2] - p[2]) < 0.3 && !o.logs.length, JSON.stringify(g)); await o.ctx.close(); }
} catch (e) { ok('the browser run completed', false, String(e.message).split('\n')[0]); }

/* ── built, disposed as the world disposes a place, and built again (the harness of places/anza-20606/checks.mjs) ── */
try {
  const from = fs.readFileSync('places/golden-cove/checks.mjs', 'utf8'), harness = from.slice(from.indexOf('const harness = `') + 17, from.indexOf('`;\n  const r = await esbuild')).replaceAll('${PLACE}', PLACE).replace('phase: null', 'phase: window.__day');
  const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js', r = await esbuild({ stdin: { contents: harness, resolveDir: process.cwd(), loader: 'js' }, bundle: true, format: 'esm', external: ['three'], write: false, target: 'es2020', legalComments: 'none' });
  const js = r.outputFiles[0].text.replace(/from\s*["']three["']/g, 'from"' + THREE_URL + '"').replace(/<\/script/g, '<\\/script'), name = `${PLACE}-rebuild`;
  fs.writeFileSync(`dist/places/${name}.html`, `<!doctype html><meta charset="utf-8"><canvas id="c" width="320" height="200"></canvas>
<script>window.__canvases = 0; { const make = document.createElement.bind(document); document.createElement = (t, o) => { if (String(t).toLowerCase() === 'canvas') window.__canvases++; return make(t, o); }; }</script>
<script type="module">${js}</script>`);
  const { page, ctx, logs } = await openPage(browser, { width: 400, height: 260, place: name }); page.setDefaultTimeout(0);
  for (const [day, hour] of [[DAYS[0], 'chieu']]) {
    const views = Object.values(P.views()).filter(v => !v.phase || v.phase === day).map(v => v.pose), o = await page.evaluate(([h, v, d]) => { window.__day = d; return window.__run(h, v); }, [hour, views, day]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (day === DAYS[0]) ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
    ok(`${day}: built, disposed as the world disposes it, built again — the same picture from all ${views.length} views`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join(), `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; left on the card after the dispose: ${o.after.geometries} geometries, ${o.after.textures} textures`);
  }
  ok('no errors on the rebuild page', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('rebuild run completed', false, String(e.message).split('\n')[0]); }

/* ── the button "Đi đâu" (engine/ui.js) ── */
{
  const { goSheet } = await import('../../tools/gosheet.mjs'), { page, logs } = await open({ width: 390, height: 844, mobile: true }), g = await goSheet(page);
  ok('Đi đâu: the button opens a sheet with its years and Nơi chốn (and Ra vùng once the atlas has it); it closes', !!g && g.button && g.on && g.fits && g.years.length >= 1 && JSON.stringify(g.links.map(l => l.text)) === JSON.stringify([...(OWNED ? ['Ra vùng'] : []), 'Nơi chốn']) && (!g.picked || g.picked[0] === g.picked[1]) && g.shut, g ? `years ${g.years.join(', ')}; ${g.links.map(l => l.text + (l.href ? ' → ' + l.href : ' (' + l.note + ')')).join(' · ')}` : 'no button');
  ok('Đi đâu: no errors', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}
const failed = results.filter(r => r[0] === 'FAIL').length;
console.log(failed ? `${PLACE}: ${failed} FAILED` : `${PLACE}: all ${results.length} passed`);
await browser.close();
if (failed) process.exit(1);
