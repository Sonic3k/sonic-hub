// South Bay's layers of years (layers.js; engine/world/layers.js): what of the ground stood there on some dates only.
//   - every row says what was seen, when and what in it is a guess; its dates are the world's; each building it takes away is one building of
//     the tiles, and the row's point lies in it; every box takes something; what it adds stands on no street, walk or drive, on ground that is there
//   - on a date no row holds, a tile is handed on as it was
//   - on the page: in 2015 the buildings that came later are not there and the ground lies open, in 2019 they stand; the date moved to and fro on one
//     page changes them, each time in one frame, with the squares round him in place; no error, no tile failed
//   - on foot in 2015 the fences stop him, the walks beside them stay free
// Run from the module's folder after a build: node places/south-bay/layer-checks.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import { makeLayers } from '../../engine/world/layers.js';
import { yearsOf, dateOf } from '../../engine/atlas.js';
import { LAYERS } from './layers.js';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const W = new URL('./world/tiles/', import.meta.url), tile = k => JSON.parse(fs.readFileSync(new URL(k + '.json', W))), T = 500, L = makeLayers(LAYERS), YEARS = yearsOf('south-bay');
const inside = (x, z, P) => { let c = false; for (let i = 0, n = P.length, j = n - 1; i < n; j = i++) if ((P[i][1] > z) !== (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
const far = (x, z, P) => { let b = 1e9; for (let i = 0, n = P.length, j = n - 1; i < n; j = i++) { const dx = P[i][0] - P[j][0], dz = P[i][1] - P[j][1], t = Math.max(0, Math.min(1, ((x - P[j][0]) * dx + (z - P[j][1]) * dz) / (dx * dx + dz * dz || 1e-9))); b = Math.min(b, Math.hypot(P[j][0] + dx * t - x, P[j][1] + dz * t - z)); } return b; };

/* ── the rows ── */
ok('every row says what was seen and what in it is a guess, and holds in a year this world shows', LAYERS.every(r => r.src && /seen|read/.test(r.src) && r.guess && YEARS.some(y => y >= dateOf(r.from).y && y <= dateOf(r.to).y)) && new Set(LAYERS.map(r => r.id)).size === LAYERS.length, LAYERS.map(r => `${r.id} ${r.from}${r.to === r.from ? '' : '–' + r.to}`).join(' · '));
const lost = [], idle = [], gone = [];
for (const r of LAYERS) {
  for (const [x, z] of (r.off && r.off.b) || []) {
    const k = Math.floor(x / T) + '_' + Math.floor(z / T), t = tile(k), hit = t.b.map((b, i) => [i, b]).filter(([, b]) => { const P = []; for (let q = 2; q + 1 < b.length; q += 2) P.push([b[q] / 10 + t.i * T, b[q + 1] / 10 + t.j * T]); return inside(x, z, P); });
    if (hit.length !== 1) lost.push(`${r.id} (${x}, ${z}): ${hit.length} buildings`); else gone.push({ id: r.id, x, z, h: hit[0][1][0] / 10, k });
  }
  const told = []; for (const k of L.keys) L.alter(k, tile(k), r.from, told);
  const mine = told.filter(n => n.id === r.id), sum = f => mine.reduce((a, n) => a + f(n), 0), want = Object.values(r.add || {}).reduce((a, l) => a + l.length, 0);
  if (sum(n => n.b) !== ((r.off && r.off.b) || []).length || sum(n => Object.values(n.add).reduce((a, v) => a + v, 0)) !== want) idle.push(`${r.id}: ${JSON.stringify(mine)}`);
}
ok('each building a row takes away is one building of the tiles, and everything it adds lies in a tile that is there', !lost.length && !idle.length && gone.length > 0, [...lost, ...idle].join(' · ') || gone.map(g => `${g.id}: ${g.h} m high at (${g.x}, ${g.z})`).join(' · '));
{
  const bad = [];
  for (const k of L.keys) {
    const t = tile(k), ways = [];
    for (const v of t.k || []) { if (![0, 1, 3, 5].includes(v[0])) continue; let x = 0, z = 0; const A = [], B = []; for (let q = 1; q + 3 < v.length; q += 4) { x += v[q]; z += v[q + 1]; A.push([x / 100 + t.i * T, z / 100 + t.j * T]); B.push([(x + v[q + 2]) / 100 + t.i * T, (z + v[q + 3]) / 100 + t.j * T]); } for (let q = 0; q + 1 < A.length; q++) ways.push([v[0], [A[q], A[q + 1], B[q + 1], B[q]]]); }
    for (const r of LAYERS) for (const [kind, list] of Object.entries(r.add || {})) { if (kind === 'a') continue; for (const q of list) for (const p of Array.isArray(q.at[0]) ? q.at : [q.at]) { const w = ways.find(([, P]) => inside(...p, P) || far(...p, P) < 0.12); if (w && w[0] !== 5) bad.push(`${r.id} ${kind} at (${p.map(v => v.toFixed(1))})`); } }
  }
  ok('what a row adds stands on no street and no walk', !bad.length, bad.slice(0, 6).join(' · ') || 'none');
}
{ const k = [...L.keys].find(q => !L.say(q, '2019-04-10')), a = JSON.stringify(tile(k)), b = JSON.stringify(L.alter(k, tile(k), '2019-04-10')); ok('on a date no row holds, a tile is handed on as it was', k && a === b, k); }

/* ── on the page ── */
const browser = await launch();
const { page, logs } = await openPage(browser, { width: 640, height: 400, mobile: false, place: 'south-bay', query: '?at=2015-08-20T23:00&to=att&spot=cua-toa-nha' });
const at = (x, z, when) => page.evaluate(async ([x, z, when]) => {
  const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)); if (when) W.setWhen(when); W.from([x, 40, z + 60], [x, 0, z]);
  const there = [], seen = () => W.scene().getObjectByName('tiles').children.some(c => c.name === `tile ${Math.floor(x / 500)} ${Math.floor(z / 500)}`);
  for (let k = 0; k < 1200 && !W.settled(1); k++) { W.step(1 / 30); there.push(seen()); if (k % 3 === 0) await wait(10); } W.step(1 / 30);
  const T3 = await import('https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js'), ray = new T3.Raycaster(new T3.Vector3(x, 200, z), new T3.Vector3(0, -1, 0)), hit = ray.intersectObjects(W.scene().children.filter(c => c.name === 'tiles'), true).find(h => !h.object.isSprite && !h.object.isInstancedMesh);
  const f = there.indexOf(true), hole = f >= 0 && there.slice(f).includes(false);
  return { y: hit ? +hit.point.y.toFixed(2) : null, when: W.when(), hole, failed: W.tiles().failed };
}, [x, z, when]);
for (const g of gone) {
  const a = await at(g.x, g.z, '2015-08-20'), b = await at(g.x, g.z, '2019-04-10'), c = await at(g.x, g.z, '2015-08-20');
  ok(`${g.id}: at (${g.x}, ${g.z}) open ground in 2015, a building in 2019, open ground again in 2015, on one page`, a.y !== null && a.y < 0.3 && b.y > g.h - 1.5 && c.y < 0.3 && !b.hole && !c.hole, `${a.y} m · ${b.y} m · ${c.y} m${b.hole || c.hole ? '; the ground was GONE for a frame' : ''}`);
}
{
  // on foot in 2015, against the lot's fence and the building site's, from the walk before each
  const r = await page.evaluate(async () => {
    const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)); W.from(null); await W.goTo('att', { spot: 'cua-toa-nha', when: '2015-08-20', foot: true }); await W.loadZones();
    const out = []; for (const [x, z] of [[790, -439.5], [340, -434.9]]) {
      W.footTo(x, z, 180, 0); for (let k = 0; k < 900 && !W.settled(1); k++) { W.step(1 / 30); if (k % 3 === 0) await wait(10); } W.footTo(x, z, 180, 0);
      const free = W.walker() && W.zoneFree(x, z); dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w' })); for (let k = 0; k < 150; k++) W.step(1 / 30); dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w' })); const f = W.foot(); out.push({ x, z, free, to: +f.z.toFixed(2) });
    } return out;
  });
  ok('on foot in 2015: he stands on the walk before the vacant lot and the building site, and their fences stop him', r.every(q => q.free && q.to > q.z - 0.5 && q.to < q.z + 2.2), r.map(q => `from ${q.z} to ${q.to}`).join(' · '));
}
{
  // the walk zone's ground is baked with today's buildings closed: where a row takes one away he walks on, and on a later date it stops him again
  const free = async (g, when) => { await at(g.x, g.z, when); return page.evaluate(([x, z]) => { const W = window.__world, o = []; for (const [u, v] of [[0, 0], [6, 0], [-6, 0], [0, 6], [0, -6]]) o.push(W.zoneFree(x + u, z + v)); return o; }, [g.x, g.z]); }, out = []; await page.evaluate(() => window.__world.loadZones());
  for (const g of gone) { const a = await free(g, '2015-08-20'), b = await free(g, '2019-04-10'), c = await free(g, '2015-08-20'); out.push([g.id, b.filter(q => !q).length, a.every((q, i) => q || b[i]) && a.filter(Boolean).length, c.every((q, i) => q || b[i]) && c.filter(Boolean).length]); }
  ok('on foot: open where a building did not stand yet, closed on the dates it stands there', out.length > 0 && out.every(o => o[1] >= 3 && o[2] === 5 && o[3] === 5), out.map(o => `${o[0]}: of five points ${o[1]} closed in 2019, ${o[2]} and ${o[3]} open in 2015`).join(' · '));
}
ok('no errors, no tile failed', logs.length === 0 && (await page.evaluate(() => window.__world.tiles().failed)) === 0, logs.slice(0, 3).join(' | '));
await browser.close(); const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`); process.exit(bad ? 1 : 0);
