// The FPT University from inside: can every room be walked to, do its cards and pictures come, does its door lead in from the street and out again.
// Run from the module's folder after a build: node places/fpt-detech/checks.mjs [quick]      (quick: without the world of Hà Nội)
import { launch, open } from '../../tools/lib.mjs';
import { VIEWS, DOTS, floor } from './plan.js';
import { SOLIDS } from './solids.js';
import { card } from './cards.js';
import meta from './meta.js';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const SETS = { 2009: ['sanh', 'phong', 'lop-2010', 'tren', 'cangtin-2009'], 2012: ['sanh', 'phong', 'bao-ve-2012', 'tren', 'cangtin-2012'] }, B = { x0: -32.1, x1: 39.2, z0: -35.6, z1: 14 }, R = 0.19, STEP = 0.15;

/* ── on foot: from the way in, in steps of 15 cm, as the walker's own circle goes ── */
for (const ph of Object.keys(SETS)) {
  const S = SETS[ph].flatMap(n => SOLIDS[n]), free = (x, z, y) => x > B.x0 && x < B.x1 && z > B.z0 && z < B.z1 && !S.some(([x0, y0, z0, x1, y1, z1]) => y1 > y + 0.3 && y0 < y + 1.45 && (Math.max(x0 - x, 0, x - x1) ** 2 + Math.max(z0 - z, 0, z - z1) ** 2) < R * R);
  const key = (i, j, y) => `${i},${j},${y > 2.9 ? 1 : 0}`, at = VIEWS.cua.pose, seen = new Map(), q = [[Math.round(at[0] / STEP), Math.round(at[2] / STEP), 0]]; seen.set(key(...q[0]), 0);
  while (q.length) { const [i, j, y] = q.pop(); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const x = (i + a) * STEP, z = (j + b) * STEP, f = floor(x, z, y); if (Math.abs(f - y) > 0.5) continue; const k = key(i + a, j + b, f); if (seen.has(k) || !free(x, z, f)) continue; seen.set(k, f); q.push([i + a, j + b, f]); } }
  const near = (x, z, y) => { for (let a = -2; a <= 2; a++) for (let b = -2; b <= 2; b++) if (seen.has(key(Math.round(x / STEP) + a, Math.round(z / STEP) + b, y))) return true; return false; };
  const lost = Object.entries(VIEWS).filter(([, v]) => !near(v.pose[0], v.pose[2], v.pose[1] - 1.52)).map(([id]) => id); ok(`${ph}: every room is walked to from the door`, !lost.length, lost.join(', ') || `${Math.round(seen.size * STEP * STEP)} m²`); ok(`${ph}: the way out is reached`, near(0, 13.4, 0));
}

/* ── the page of its own ── */
const browser = await launch();
try {
  const { page, logs } = await open(browser, { width: 640, height: 420, place: meta.id, mobile: false });
  for (const { id: ph } of meta.phases) {
    const r = await page.evaluate(async p => { const W = window.__world, o = {}; W.hideIntro(); W.setPhase(p); for (const v of W.views()) { W.goto(v); W.renderOnce(); let on = false; for (let k = 0; k < 8 && !on; k++) { on = await W.live().settled(); W.renderOnce(); } W.renderOnce(); const i = W.info(); o[v] = [on, i.calls, Math.round(i.tris / 1000)]; } return o; }, ph);
    const bad = Object.entries(r).filter(([, v]) => !v[0]).map(([k]) => k), calls = Math.max(...Object.values(r).map(v => v[1])), tris = Math.max(...Object.values(r).map(v => v[2])); ok(`${ph}: every room's shapes and light come`, !bad.length, bad.join(', ')); ok(`${ph}: a frame stays light`, calls < 260 && tris < 320, `${calls} calls, ${tris} k triangles at most`);
    const dots = await page.evaluate(() => window.__world.hot().map(h => h.id)), dumb = dots.filter(id => !card(id, { phase: ph, hour: 'sang' })); ok(`${ph}: each bright dot says something`, dots.length === Object.keys(DOTS).length && !dumb.length, dumb.join(', '));
  }
  for (const h of ['chieu', 'toi']) ok(`the hour "${h}" comes`, await page.evaluate(async h => { const W = window.__world; W.goto('sanh'); W.setHour(h); W.renderOnce(); let on = false; for (let k = 0; k < 8 && !on; k++) { on = await W.live().settled(); W.renderOnce(); } return on && [...W.live().sets.values()].some(s => s.hour === h); }, h));
  ok('nothing complained', !logs.length, logs.slice(0, 3).join(' | ').slice(0, 200)); await page.context().close();
} catch (e) { ok('its page opens', false, String(e).slice(0, 200)); }

/* ── from the street, and back ── */
if (!process.argv.includes('quick')) try {
  const { page, logs } = await open(browser, { width: 480, height: 320, place: 'ha-noi', mobile: false, query: '' });
  const r = await page.evaluate(async () => {
    const W = window.__world, wait = ms => new Promise(q => setTimeout(q, ms)), o = {}; W.setWhen('2009-04-28'); W.setHour('sang'); W.footTo(-2935.95, 2246.55, 341.5, 0); for (let n = 0; n < 1500; n++) { W.step(0.03); const s = W.site('detech'); if (n > 8 && s && s.state === 'here') break; await wait(10); }
    await W.enter('fpt-detech', true); for (let n = 0; n < 200; n++) { W.step(0.03); if (W.inside() && !(W.walker().waiting)) break; await wait(20); } const i = W.inside(); o.in = i && [i.id, i.phase, i.pose]; o.out = i && i.dots.some(d => d.id === 'ra-ngoai'); await W.leave(true); const f = W.foot(); o.foot = f && [f.x, f.z]; return o;
  });
  ok('the door on the porch leads in, in the days of that date', r.in && r.in[0] === 'fpt-detech' && r.in[1] === '2009', JSON.stringify(r.in)); ok('… and has a way out', r.out); ok('out again he stands on the porch', r.foot && Math.hypot(r.foot[0] + 2935.71, r.foot[1] - 2247.3) < 1.5, JSON.stringify(r.foot)); ok('the world did not complain', !logs.length, logs.slice(0, 3).join(' | ').slice(0, 200));
} catch (e) { ok('the world opens', false, String(e).slice(0, 200)); }
await browser.close(); console.log(results.filter(Boolean).length + '/' + results.length); process.exit(results.every(Boolean) ? 0 : 1);
