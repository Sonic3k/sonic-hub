// The doors that lead to a page of their own: every place of South Bay whose inside is entered so (README: "insides of the places he ate at"; the café, the sushi counter, the tea house, the mall).
// For each, on each of its inside's first and last days: he is put down at the place on that day, walks up to its front (put there), sees the bright dot over nothing but air, touches it,
// and the address it leads to opens the inside on that very day. On a day the inside is not of, there is no dot.
// Run from the module's folder after a build: node places/south-bay/inside-checks.mjs [place ids, comma apart]
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import { whenOf, insideOnly } from '../../engine/atlas.js';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), ATL = rd('../../atlas/atlas.json'), BAKED = rd('./world/places.json').places, only = (process.argv[2] || '').split(',').filter(Boolean);
const P = ATL.places.filter(p => p.region === 'south-bay' && (p.inside || []).some(i => !i.door) && BAKED[p.id] && BAKED[p.id].door && (!only.length || only.includes(p.id))).map(p => ({ id: p.id, inside: p.inside.find(i => !i.door), door: BAKED[p.id].door, foot: BAKED[p.id].spots[0].foot, times: p.times }));
const none = ATL.places.filter(p => p.region === 'south-bay' && (p.inside || []).some(i => !i.door) && !(p.far) && !(BAKED[p.id] && BAKED[p.id].door)), alone = none.filter(insideOnly), lost = none.filter(p => !insideOnly(p)).map(p => p.id);
ok('every place whose inside has no door of its own in the atlas, and that has a point on the streets, was given one by the bake', lost.length === 0, lost.join(' · ') || P.length + ' places');
// (engine/atlas.js insideOnly) a place with no point there yet is entered by its inside's own page alone: that page is there, and opens on the inside's first day
for (const p of alone) { const i = p.inside[0], b = await launch(), q = await openPage(b, { width: 480, height: 320, place: i.scene, query: `?at=${i.from}T20:00` }), s = await q.page.evaluate(() => window.__world.phase()); ok(`${p.id}, with no point on the streets, is entered by its own page`, i.from.startsWith(s) && !q.logs.length, `${s}${q.logs.length ? ' · ' + q.logs[0] : ''}`); await b.close(); }

const browser = await launch(), { page, logs } = await openPage(browser, { width: 960, height: 600, mobile: false, place: 'south-bay', query: `?to=${P[0].id}&at=${P[0].inside.from}T23:47` }); page.setDefaultTimeout(0);
await page.evaluate(() => { const W = window.__world; window.__left = []; W.leaveBy(a => window.__left.push(a)); document.documentElement.classList.remove('intro'); });
const went = [], bad = [], shut = [];
for (const p of P) for (const day of [...new Set([p.inside.from, p.inside.to])]) {
  const r = await page.evaluate(async ([p, day]) => {
    const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)), D = p.door; await W.goTo(p.id, { when: day }); for (let k = 0; k < 400 && (!W.settledWithin(80) || document.getElementById('fade').classList.contains('on')); k++) { W.step(0.05); await wait(50); }   /* (the black that came down for the way there lies over the page till it lifts, and takes every touch) */ if (W.mode() !== 'foot') return { why: 'not on foot there: ' + W.mode() };
    // before the door, on ground a person can stand on, on the side he comes from: the nearest of 2 … 11 m from which nothing stands between
    const a0 = Math.atan2(p.foot[1] - D[2], p.foot[0] - D[0]); let at = null; const tried = [];
    for (const d of [2.4, 3.5, 5, 7, 9, 11]) for (const t of [0, 0.35, -0.35, 0.7, -0.7, 1.05, -1.05]) { if (at) break; const x = D[0] + Math.cos(a0 + t) * d, z = D[2] + Math.sin(a0 + t) * d; if (!W.standable(x, z)) continue; tried.push([+d.toFixed(1), t]); const h = Math.atan2(D[0] - x, -(D[2] - z)) * 180 / Math.PI; W.footTo(x, z, h, Math.atan2(D[1] - 1.6, d) * 180 / Math.PI); for (let k = 0; k < 3; k++) W.step(0.05); at = { d, x, z, h }; }
    if (!at) return { why: 'nowhere to stand before the door' }; W.renderOnce(); const xy = W.walker().project(...D); return { at, xy, when: W.when(), here: W.atlas().here };
  }, [p, day]);
  if (r.why) { bad.push(`${p.id} ${day}: ${r.why}`); continue; }
  await page.evaluate(() => { window.__left.length = 0; }); await page.mouse.click(r.xy[0], r.xy[1]); await page.waitForFunction(() => window.__left.length, null, { timeout: 9000, polling: 100 }).catch(() => {});   // (the page fades out first: in software, with other work on the machine, that took over a second)
  const to = await page.evaluate(() => window.__left[0] || null); if (!to) { bad.push(`${p.id} ${day}: the dot opened nothing (${r.at.d} m off, at ${r.xy.slice(0, 2).map(Math.round)})`); continue; }
  const u = new URL(to, 'http://x'), w = whenOf(u.searchParams.get('at'), -14); if (u.pathname !== `/places/${p.inside.scene}` || !w || w.when !== day) bad.push(`${p.id} ${day}: leads to ${to}`);
  else { const q = await openPage(browser, { width: 480, height: 320, place: p.inside.scene, query: u.search }), s = await q.page.evaluate(() => ({ phase: window.__world.phase(), year: window.__world.state().year })); await q.ctx.close(); if (s.phase ? s.phase !== day && !p.inside.from.startsWith(s.phase) : s.year && s.year !== +day.slice(0, 4)) bad.push(`${p.id} ${day}: its page opens on ${s.phase || s.year}`); if (q.logs.length) bad.push(`${p.id}: ${q.logs[0]}`); went.push(`${p.id} ${day.split('-').reverse().join('/')} (${r.at.d} m)`); }
  // a day it is not of: no dot
  const other = '2021-11-20'; if (!(p.inside.from <= other && other <= p.inside.to)) { const o = await page.evaluate(async ([p, r, other]) => { const W = window.__world; await W.setWhen(other); W.footTo(r.at.x, r.at.z, r.at.h, 0); for (let k = 0; k < 3; k++) W.step(0.05); let n = 0; W.scene().traverse(s => { if (s.isSprite && s.visible && s.parent && s.parent.name === 'foot dots' && Math.hypot(s.position.x - p.door[0], s.position.z - p.door[2]) < 0.05) n++; }); return { n, when: W.when() }; }, [p, r, other]); if (o.n) shut.push(`${p.id} on ${o.when}`); }
}
ok('before each door the bright dot can be touched, and leads to the inside on that very day', bad.length === 0, bad.join(' | ') || went.join(' · '));
ok('on a day an inside is not of there is no dot at its door', shut.length === 0, shut.join(' · ') || 'none on 20/11/2021');
ok('no error on the page', !logs.length, logs.slice(0, 2).join(' | '));
await browser.close();
console.log(results.every(Boolean) ? `insides' doors: all ${results.length} passed` : `insides' doors: ${results.filter(r => !r).length} of ${results.length} FAILED`); process.exit(results.every(Boolean) ? 0 : 1);
