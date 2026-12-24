// What the school's quarter promises (node places/ha-noi/buildings/detech/checks.mjs, from sonic-hub-world, after a build):
// each spot stands where it says, on ground one can walk; the porch's steps are climbed; what is in the way stops him; every
// stage of the street comes with its date, one in place of the other; what a frame costs there, on a wide screen and a phone.
import { launch, open } from '../../../../tools/lib.mjs';
import { ATLAS } from '../../../../engine/atlas.js';
import { STAGES, home, out, stageOf } from './plan.js';

const b = await launch(), quick = process.argv.includes('quick'), P = ATLAS.places.find(p => p.id === 'dai-hoc-fpt-detech'); let bad = 0, n = 0; const say = (ok, what, more = '') => { n++; if (!ok) bad++; console.log((ok ? 'PASS' : 'FAIL') + '  ' + what + (more ? '  — ' + more : '')); };
async function page(o) { const q = await open(b, { place: 'ha-noi', ...o }); await q.page.evaluate(() => { document.documentElement.classList.remove('intro'); }); return q; }
/** time goes on until the quarter stands in the stage of the day, and the squares round him do */
const wait = pg => pg.evaluate(async () => { const W = window.__world; for (let i = 0; i < 6000; i++) { W.step(0.03); const s = W.site('detech'), c = W.site('pho').city, p = W.foot(); if (c && s.state === 'here' && s.object && s.object.name && s.object.children.length && c.planted.has('detech') && c.settled(p.x, p.z, 300) && s.shown === s.stage) return i; await new Promise(r => setTimeout(r, 8)); } return -1; });
{
  const { page: pg, logs } = await page({ width: 1280, height: 800, mobile: false });
  for (const [i, s] of P.spots.entries()) {
    const r = await pg.evaluate(async ([id, spot, when]) => { const W = window.__world; await Promise.race([W.goTo(id, { spot, when }), new Promise(r => { let k = 0; const f = () => { W.step(0.05); if (k++ < 200) setTimeout(f, 5); else r(); }; f(); })]); return W.foot(); }, [P.id, s.id, '2008-12-05']); const k = await wait(pg), q = await pg.evaluate(() => window.__world.foot());
    say(k >= 0 && q && Math.hypot(q.x - s.foot[0], q.z - s.foot[1]) < 0.6 && q.walk, `the spot ${s.id}: he stands there and can walk`, q ? `${Math.hypot(q.x - s.foot[0], q.z - s.foot[1]).toFixed(2)} m off, feet ${(q.feet + 13.4).toFixed(2)} m above the roadway, site ${q.site}` : 'nowhere');
  }
  // over the ground: free, or in the way
  const at = async pts => pg.evaluate(p => p.map(([x, z]) => window.__world.standable(x, z)), pts), free = [[32.4, 6], [32.4, 2.6], [60, 5.8], [74, -20], [74, -55], [83, -30], [120, 9], [100, 25], [60, 42]], shut = [[20, 0.7], [20, -5], [50, -20], [95, -5], [120, 6], [31, -5]], F = await at(free.map(p => out(...p))), S = await at(shut.map(p => out(...p)));
  say(F.every(Boolean), 'one may stand in the yard, the lane, the shed, on the green, across the street', free.filter((_, i) => !F[i]).map(p => p.join(', ')).join(' | ')); say(!S.some(Boolean), 'and not in the walls, the shrubs, through the fence', shut.filter((_, i) => S[i]).map(p => p.join(', ')).join(' | '));
  // up the steps to the door, on his own feet
  await pg.evaluate(([a, h]) => { const W = window.__world; W.footTo(a[0], a[1], h, 0); W.step(0.05); }, [out(32.4, 7.5), 360 - 18.5]); await pg.keyboard.down('ArrowUp'); const top = await pg.evaluate(() => { const W = window.__world; let y = -99; for (let k = 0; k < 260; k++) { W.step(0.03); y = Math.max(y, W.foot().feet); } return [y, W.foot().x, W.foot().z]; }); await pg.keyboard.up('ArrowUp'); const [du, dv] = home(top[1], top[2]);
  say(Math.abs(top[0] + 13.4 - 0.95) < 0.02 && dv < -1.5, 'he climbs the steps and comes before the door', `${(top[0] + 13.4).toFixed(2)} m up, at ${du.toFixed(1)}, ${dv.toFixed(1)}`);
  // the days
  const seen = []; for (const day of ['2008-09-15', '2008-12-01', '2009-10-01', '2010-10-04', '2012-08-28', '2013-12-01', '2015-03-10']) { await pg.evaluate(d => window.__world.setWhen(d), day); const k = await wait(pg), r = await pg.evaluate(() => { const s = window.__world.site('detech'); return { stage: s.stage, name: s.object.children.length, state: s.state }; }); seen.push(`${day} ${r.stage}`); if (k < 0 || r.stage !== stageOf(day)) say(false, 'the stage of ' + day, JSON.stringify(r)); }
  say(new Set(seen.map(s => s.split(' ')[1])).size === STAGES.length + 1, 'every stage is come to by a date, one at a time', seen.join('; '));
  say(!logs.some(l => /error|warn/i.test(l) && !/GPU stall|WebGL/i.test(l)), 'nothing went wrong on the way', logs.slice(0, 3).join(' | ')); await pg.close();
}
for (const [name, o, most] of quick ? [] : [['a wide screen', { width: 1600, height: 900, mobile: false }, { calls: 260, tris: 900e3 }], ['a phone', { mobile: true }, { calls: 230, tris: 700e3 }]]) {
  const { page: pg } = await page(o); let top = { calls: 0, tris: 0 }; for (const day of ['2008-09-15', '2010-10-04', '2015-03-10']) for (const s of P.spots) { await pg.evaluate(([d, f]) => { const W = window.__world; W.setWhen(d); W.footTo(f[0], f[1], f[2], 2); }, [day, s.foot]); await wait(pg); const c = await pg.evaluate(() => { const W = window.__world; for (let i = 0; i < 6; i++) W.step(0.1); W.renderOnce(); return W.info(); }); top = { calls: Math.max(top.calls, c.calls), tris: Math.max(top.tris, c.tris) }; }
  say(top.calls <= most.calls && top.tris <= most.tris, `what a frame costs on ${name}, at the most`, `${top.calls} calls, ${Math.round(top.tris / 1000)} thousand triangles`); await pg.close();
}
await b.close(); console.log(`${n - bad}/${n}`); process.exit(bad ? 1 : 0);
