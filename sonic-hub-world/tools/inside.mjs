// What every place made beforehand room by room (engine/rooms.js) has to hold to, whichever it is: its files, its views, its dots and cards, its walls,
// its stairs, what a frame costs. A place's own checks.mjs says what is its own: node places/<id>/checks.mjs
import fs from 'fs';
import { launch, open as openPage } from './lib.mjs';

/**
 * o: { walls: { phase | all: [[from [x, y, z], to [x, z], how far short of it he has to stay], …] },   walked at with the key held
 *      ways: { phase | all: [[from [x, y, z], [[x, z, the floor there], …]], …] },                     walked from point to point
 *      calls, tris: what a frame may cost, kB: what one phase and hour may weigh with its pictures }
 */
export async function inside(id, o = {}) {
  const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
  const dir = `places/${id}/`, meta = (await import(`../${dir}meta.js`)).default, { VIEWS } = await import(`../${dir}plan.js`), P = meta.phases.map(p => p.id), H = meta.hours.map(h => h.id), CEIL = { calls: o.calls || 130, tris: o.tris || 2e5, kB: o.kB || 900 };
  const size = f => { try { return fs.statSync(dir + 'world/' + f).size / 1e3; } catch { return 0; } }, lack = [], heavy = [];
  for (const p of P) for (const h of H) { const n = [`${p}.glow`, `${p}-${h}.glow`, `${p}-${h}.webp`]; for (const f of n) if (!(size(f) > 2)) lack.push(f); const s = n.reduce((a, f) => a + size(f), 0); if (s > CEIL.kB) heavy.push([p, h, Math.round(s)]); }
  ok('every phase has its shapes, and its light for every hour', !lack.length, lack.join(' ')); ok('none is too heavy to wait for', !heavy.length, JSON.stringify(heavy));
  const days = meta.phases.map(p => [p.from, p.to]); ok('the phases follow one another without a gap, over the years the place says it has', days.every((d, i) => d[0] <= d[1] && (!i || new Date(d[0]) - new Date(days[i - 1][1]) === 864e5)) && +days[0][0].slice(0, 4) === meta.years.from && +days.at(-1)[1].slice(0, 4) === meta.years.to, JSON.stringify(days));

  const b = await launch(), { page, logs } = await openPage(b, { width: 1280, height: 720, place: id, mobile: false }); await page.evaluate(() => window.__world.hideIntro());
  const worst = { calls: 0, tris: 0 }, stuck = [], cards = [], through = [], ways = [];
  for (const p of P) {
    const r = await page.evaluate(async ([p, H, views]) => {
      const W = window.__world, key = (t, c) => window.dispatchEvent(new KeyboardEvent(t, { code: c, key: c.slice(-1).toLowerCase(), bubbles: true })), out = { cost: [], stuck: [], cards: [] }; if (W.phase() !== p) await W.setPhase(p);
      for (const h of H) { W.setHour(h); if (W.live().settled) await W.live().settled(); for (const v of views) { W.goto(v); for (let i = 0; i < 6; i++) W.step(0.05); W.renderOnce(); const i = W.info(); out.cost.push([i.calls, i.tris, `${p}/${h}/${v}`]); } }
      for (const v of views) { let far = 0; for (const c of ['KeyW', 'KeyS', 'KeyA', 'KeyD']) { W.goto(v); W.step(0.02); const a = W.pose(); key('keydown', c); for (let i = 0; i < 14; i++) W.step(0.04); key('keyup', c); const q = W.pose(); far = Math.max(far, Math.hypot(q[0] - a[0], q[2] - a[2])); } if (far < 0.25) out.stuck.push(`${p}/${v}`); }
      for (const d of W.hot()) if (d.id !== 'ra-ngoai') { W.card(d.id); W.step(0.02); const c = document.querySelector('.slip.on, #card.on, .card.on, [data-card].on'); if (!c || (c.textContent || '').trim().length < 12) out.cards.push(`${p}/${d.id}`); const x = c && c.querySelector('.x, .close, button'); if (x) x.click(); }
      return out;
    }, [p, H, Object.keys(VIEWS)]);
    for (const [c, t, at] of r.cost) { if (c > worst.calls) { worst.calls = c; worst.at = at; } worst.tris = Math.max(worst.tris, t); } stuck.push(...r.stuck); cards.push(...r.cards);
    const go = (from, pts) => page.evaluate(async ([from, pts]) => {
      const W = window.__world, key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = []; W.setPose(from[0], from[1], from[2], 0, -4); W.step(0.02);
      for (const [x, z] of pts) { let d = 1e9, n = 0; const aim = () => { const q = W.pose(); W.setPose(q[0], q[1], q[2], Math.atan2(x - q[0], -(z - q[2])) * 180 / Math.PI, -4); }; aim(); key('keydown'); for (; n < 500; n++) { const q = W.pose(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.12) break; if (n % 8 === 0) { key('keyup'); aim(); key('keydown'); } W.step(0.03); } key('keyup'); W.step(0.02); const q = W.pose(); out.push([+d.toFixed(2), +(q[1] - 1.52).toFixed(2)]); if (d > 0.5) break; }
      return out;
    }, [from, pts]);
    for (const [from, to, least] of [...((o.walls || {}).all || []), ...((o.walls || {})[p] || [])]) { const w = await go(from, [to]); if (w[0][0] < least) through.push([p, to, w[0][0]]); }
    for (const [from, pts] of [...((o.ways || {}).all || []), ...((o.ways || {})[p] || [])]) { const w = await go(from, pts); if (w.length < pts.length || w.some((q, i) => q[0] > 0.3 || Math.abs(q[1] - pts[i][2]) > 0.2)) ways.push([p, w]); }
  }
  ok('a frame costs what it may, in every phase, at every hour, from every view', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, JSON.stringify(worst)); ok('from every view he can walk on', !stuck.length, stuck.join(' ')); ok('every dot answers with a card', !cards.length, cards.join(' '));
  if (o.walls) ok('the walls hold him', !through.length, JSON.stringify(through)); if (o.ways) ok('he gets from one end to the other, up and down', !ways.length, JSON.stringify(ways)); ok('no errors on the page', !logs.length, logs.slice(0, 3).join(' | ')); await b.close();
  const failed = results.filter(r => !r).length; console.log(failed ? `${id}: ${failed} FAILED` : `${id}: all ${results.length} passed`); if (failed) process.exit(1);
}
