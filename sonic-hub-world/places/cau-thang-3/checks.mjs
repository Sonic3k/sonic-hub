// The home at staircase 3: the plan held to its measures, every spot free, every dot answered, a walk through all of it and out at the door, at three hours, on a wide screen and a telephone.
// Run from the module's folder after a build: node places/cau-thang-3/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import fs from 'fs';
const PLACE = 'cau-thang-3', results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const P = await import('./plan.js'), { SOLIDS } = await import('./solids.js'), place = (await import('./place.js')).default, { card, notes } = await import('./cards.js'), meta = place.meta;
{
  const R = P.ROOMS, w = r => [+(r.x1 - r.x0).toFixed(2), +(r.z1 - r.z0).toFixed(2)];
  ok('the rooms as they were measured', String(w(R.living)) === '3.57,4.66' && String(w(R.back)) === '3.57,3.13' && P.H === 2.79 && P.floor(1, 3) === 0 && P.floor(1, 6) === 0.08);
  const hit = (x, z, y) => SOLIDS.find(s => x > s[0] - 0.12 && x < s[3] + 0.12 && z > s[2] - 0.12 && z < s[5] + 0.12 && y + 0.4 < s[4] && y + 1.5 > s[1]), bad = Object.entries(P.VIEWS).filter(([, v]) => hit(v.pose[0], v.pose[2], P.floor(v.pose[0], v.pose[2])) || Math.abs(v.pose[1] - P.floor(v.pose[0], v.pose[2]) - 1.48) > 0.08);
  ok('every spot of the list stands on free floor, at a man\'s height', !bad.length, bad.map(b => b[0]).join(', '));
  ok('every dot has its card', Object.keys(P.DOTS).every(id => { const c = card(id === 'ra-ngoai' ? 'cua-ra' : id, { hour: 'toi' }); return c && c.title && c.body.length; }));
  const A = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.flatMap(p => (p.inside || []).filter(i => i.scene === PLACE)); ok('the atlas leads to it from the third staircase', A.length === 1 && A[0].door && A[0].gate && A[0].out);
  const text = ['meta.js', 'cards.js', 'plan.js', 'place.js', 'EVIDENCE.md'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('\n'); ok('it says what is real and what is guessed, and names nobody', notes.body.length > 5 && !/\b(cô|chú|bác|anh|chị|em)\s+[A-ZĐ]/.test(text));
}
const browser = await launch(), open = (vp, mobile) => openPage(browser, { ...vp, mobile, place: PLACE });
const walk = (page, pts) => page.evaluate(async pts => { const W = window.__world, key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = [];
  for (const [x, z] of pts) { let d = 1e9; for (let n = 0; n < 700; n++) { const p = W.pose(), h = Math.atan2(x - p[0], -(z - p[2])) * 180 / Math.PI; d = Math.hypot(x - p[0], z - p[2]); if (d < 0.14) break; if (n % 6 === 0) { key('keyup'); W.setPose(p[0], p[1], p[2], h, -6); key('keydown'); } W.step(0.03); if (n % 80 === 0) await new Promise(r => setTimeout(r, 0)); } key('keyup'); W.step(0.02); out.push(+d.toFixed(2)); if (d > 0.4) break; } return out; }, pts);
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  const s = await page.evaluate(async () => { document.documentElement.classList.remove('intro'); const W = window.__world; await W.live().settled(); for (let i = 0; i < 30; i++) W.step(0.05); W.renderOnce(); return { info: W.info() }; });
  ok('it opens, its rooms and their light there', s.info.tris > 60000, JSON.stringify(s.info));
  let worst = { calls: 0, tris: 0 }, dark = []; for (const h of meta.hours) { await page.evaluate(async id => { const W = window.__world; W.setHour(id); await new Promise(r => setTimeout(r, 400)); await W.live().set.settled(); }, h.id);
    for (const [id, v] of Object.entries(P.VIEWS)) { const q = await page.evaluate(async pose => { const W = window.__world; W.setPose(...pose); for (let i = 0; i < 8; i++) W.step(0.05); W.renderOnce(); const c = document.querySelector('canvas'), t = document.createElement('canvas'); t.width = 64; t.height = 36; const g = t.getContext('2d', { willReadFrequently: true }); W.renderOnce(); g.drawImage(c, 0, 0, 64, 36); const a = g.getImageData(0, 0, 64, 36).data; let l = 0; for (let i = 0; i < a.length; i += 4) l += a[i] * 0.3 + a[i + 1] * 0.59 + a[i + 2] * 0.11; return { ...W.info(), light: l / (a.length / 4) }; }, v.pose); worst = { calls: Math.max(worst.calls, q.calls), tris: Math.max(worst.tris, q.tris) }; if (q.light < 26 || q.light > 225) dark.push(`${id} ${h.id} ${Math.round(q.light)}`); } }
  ok('a frame costs what it may', worst.calls <= 130 && worst.tris <= 330000, `${worst.calls} calls, ${Math.round(worst.tris / 1000)}k triangles`); ok('no spot lies in the dark or is washed out, at any hour', !dark.length, dark.join(' · '));
  await page.evaluate(() => { window.__world.setHour('toi'); window.__world.setPose(2.86, 1.52, -0.6, 190, -6); }); const w = await walk(page, [[2.62, 0.5], [2.62, 1.0], [2.42, 2.75], [2.56, 3.4], [2.56, 5.0], [2.45, 6.3], [3.05, 7.4], [3.06, 8.4]]); ok('from the door through the living room and the back room to the loggia, on foot', w.length === 8 && w.every(d => d < 0.4), JSON.stringify(w));
  ok('nothing went wrong on the way', !logs.filter(l => !/GPU stall|fonts\.g/.test(l)).length, logs.filter(l => !/GPU stall/.test(l)).slice(0, 3).join(' | ')); await page.close();
}
{
  const { page } = await open({ width: 390, height: 844 }, true); const wide = await page.evaluate(() => [...document.querySelectorAll('h1, h2, p, button, output')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.right > innerWidth + 1 || r.left < -1) && getComputedStyle(e).visibility !== 'hidden'; }).map(e => e.textContent.slice(0, 30))); ok('on a telephone nothing runs out at the sides', !wide.length, wide.slice(0, 4).join(' | ')); await page.close();
}
await browser.close(); console.log(`${results.filter(Boolean).length}/${results.length}`); process.exit(results.every(Boolean) ? 0 : 1);
