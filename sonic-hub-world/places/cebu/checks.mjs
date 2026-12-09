// The Cebu world: opens it the way a visitor would and checks that it holds — the bake's data (every square of its box,
// none too heavy, no routes), the site's plan against the atlas (every spot on ground he may walk, Tower 2's door the
// same in both), the page (on foot at Avida's door on the moment it opens, no car, walking held to the walk area),
// what a frame costs at every spot and hour, the door up to the studio and back down, the panel Đi đâu, a telephone.
// Run from the module's folder after a build: node places/cebu/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import { inPiece } from '../../engine/nav.js';
import fs from 'fs';

const rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url)));
const INDEX = rd('./world/index.json'), ROUTES = rd('./world/routes.json'), SITE = rd('./itpark.json'), ATLAS = rd('../../atlas/atlas.json');
const CEIL = { calls: 220, tris: 1.3e6, tileKB: 200 };
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const inArea = (x, z) => SITE.walk.area.some(a => inPiece(a, x, z));
const PLACES = ATLAS.places.filter(p => p.region === 'cebu');

/* ── the data ── */
{
  const sizes = INDEX.tiles.map(t => fs.statSync(new URL(`./world/tiles/${t[0]}_${t[1]}.json`, import.meta.url)).size);
  ok('the bake: every square of its box (5 × 5 km round IT Park), none heavier than the ceiling', INDEX.tiles.length === 100 && sizes.every(s => s <= CEIL.tileKB * 1024), `${INDEX.tiles.length} squares, ${(sizes.reduce((a, b) => a + b, 0) / 1048576).toFixed(1)} MB, the largest ${(Math.max(...sizes) / 1024).toFixed(0)} kB`);
  ok('no routes: he went on foot here (routes.json is empty, the start has no route)', Array.isArray(ROUTES) && ROUTES.length === 0);
  const off = PLACES.flatMap(p => p.spots.filter(s => !inArea(s.foot[0], s.foot[1])).map(s => `${p.id}/${s.id}`));
  ok('every spot of the atlas in Cebu stands on ground he may walk (the site\'s walk area)', PLACES.length >= 5 && off.length === 0, off.length ? 'off: ' + off.join(', ') : PLACES.map(p => p.id).join(', '));
  const av = PLACES.find(p => p.id === 'avida-towers-cebu'), ins = av && av.inside && av.inside[0];
  const same = ins && ins.door.every((v, i) => Math.abs(v - SITE.door.at[i]) < 1e-6) && ins.out.every((v, i) => Math.abs(v - SITE.door.out[i]) < 1e-6);
  ok('Tower 2\'s door is the same in the atlas and in the site\'s plan; its way out is on ground he may walk', same && inArea(ins.out[0], ins.out[2 - 1]), ins ? `door ${ins.door.join(', ')}; out ${ins.out.join(', ')}` : 'no inside');
  const win = SITE.avida.unit, a = ((win.axis % 360) + 360) % 360;
  ok('his window: on Tower 2\'s face that looks north-north-east, on the 23rd storey', win.storey === 23 && Math.abs(a - 22.4) < 1.5 && win.y > 60 && win.y < 75, `${a.toFixed(1)}°, ${win.y} m up`);
}

const browser = await launch();
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: 'cebu', ...more });
const settle = page => page.evaluate(async () => { const W = window.__world; for (let k = 0; k < 600; k++) { W.step(0.016); if (k % 10 === 0) await new Promise(r => setTimeout(r, 20)); if (k > 30 && W.settled(2)) break; } W.step(0.0001); W.renderOnce(); });

/* ── a wide screen ── */
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  const s0 = await page.evaluate(() => { const W = window.__world, f = W.foot(); return { mode: W.mode(), year: W.year(), when: W.when(), here: W.atlas().here, car: W.myCar().visible, f }; });
  const sp = PLACES[0].spots[0];
  ok('it opens on foot at Avida Towers Cebu, before Tower 2\'s door, in 2021, with no car', s0.mode === 'foot' && s0.here === 'avida-towers-cebu' && s0.year === 2021 && !s0.car && s0.f && s0.f.walk && s0.f.site === 'cebu-itpark' && Math.hypot(s0.f.x - sp.foot[0], s0.f.z - sp.foot[1]) < 0.3, `${s0.when}; at ${s0.f && s0.f.x.toFixed(1)}, ${s0.f && s0.f.z.toFixed(1)}`);
  /* walking: 6 s up I. Villa Street's walk with the key held moves him on, and never off the walk area */
  const w = await page.evaluate(async () => { const W = window.__world; document.documentElement.classList.remove('intro'); W.footTo(45, -150, 296, 0); for (let i = 0; i < 4; i++) W.step(0.05); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); const path = []; for (let i = 0; i < 120; i++) { W.step(0.05); const f = W.foot(); path.push([f.x, f.z]); } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true })); W.step(0.05); return path; });
  const moved = Math.hypot(w[w.length - 1][0] - w[0][0], w[w.length - 1][1] - w[0][1]), outside = w.filter(p => !inArea(p[0], p[1])).length;
  ok('walking: 6 s with the key held takes him along the walk at a walk, never off the walk area', moved > 3 && moved < 12 && outside === 0, `${moved.toFixed(1)} m; ${outside} of ${w.length} steps outside`);
  /* a wall stops him: straight at eBloc 3's face, he stays out of it */
  const b = await page.evaluate(async ([x, z, h]) => { const W = window.__world; W.footTo(x, z, h, 0); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 200; i++) W.step(0.05); window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true })); W.step(0.05); const f = W.foot(); return [f.x, f.z]; }, PLACES.find(p => p.id === 'fpt-ebloc-3').spots[0].foot);
  const E = SITE.ebloc3.ring, eb = []; for (let i = 0; i < E.length; i += 2) eb.push([E[i], E[i + 1]]);
  const inE = (() => { let c = false; for (let i = 0, j = eb.length - 1; i < eb.length; j = i++) { const [xi, zi] = eb[i], [xj, zj] = eb[j]; if ((zi > b[1]) !== (zj > b[1]) && b[0] < xi + (b[1] - zi) / (zj - zi) * (xj - xi)) c = !c; } return c; })();
  ok('walking into eBloc 3 stops at its face: nobody goes through a building', !inE && inArea(b[0], b[1]), `stopped at ${b[0].toFixed(2)}, ${b[1].toFixed(2)}`);

  /* what a frame costs, at every spot of the atlas and every hour */
  let worst = { calls: 0, tris: 0, at: '' };
  for (const hour of ['sang', 'chieu', 'toi']) {
    await page.evaluate(h => window.__world.setHour(h), hour);
    for (const p of PLACES) for (const s of p.spots) {
      await page.evaluate(f => window.__world.footTo(f[0], f[1], f[2], -6), s.foot); await settle(page);
      const i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return W.info(); });
      if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${p.id}, ${hour}` }; worst.tris = Math.max(worst.tris, i.tris);
    }
  }
  const t = await page.evaluate(() => window.__world.tiles());
  ok('a frame on foot stays under the ceiling at every spot and hour', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, `at most ${worst.calls} draw calls (${worst.at}) and ${Math.round(worst.tris / 1000)}k triangles; ${t.held} squares held, ${t.mb} MB, a square built in ${t.msAvg} ms`);

  /* the door: up to the studio with the hour, and back down where the door lets out */
  await page.evaluate(() => window.__world.setHour('toi'));
  const d = await page.evaluate(async () => { const W = window.__world, dd = W.doors()[0]; const a = await W.enter(dd.id, true); const ins = W.inside(); const b = await W.leave(true); const f = W.foot(); return { dd, a, ins: ins && { id: ins.id, hour: ins.hour, dots: ins.dots.map(x => x.id) }, b, f: f && [f.x, f.z, f.walk], mode: W.mode() }; });
  ok('through Tower 2\'s door: up into the studio at the world\'s hour, its way out on the door; and down again where the door lets out', d.a && d.ins && d.ins.id === 'avida-cebu-t2' && d.ins.hour === 'toi' && d.ins.dots.includes('ra-ngoai') && d.b && d.mode === 'foot' && d.f && Math.hypot(d.f[0] - d.dd.out[0], d.f[1] - d.dd.out[1]) < 0.3 && d.f[2],
    d.ins ? `${d.ins.id} at ${d.ins.hour}, ${d.ins.dots.length} dots; out at ${d.f && d.f.slice(0, 2).map(v => v.toFixed(2)).join(', ')}` : 'not in');
  /* the panel Đi đâu: the places of now, each built place once */
  const P = await page.evaluate(() => { const W = window.__world; W.panel(true, 'near'); const s = W.panelState(); W.panel(false); return { open: s.open, rows: (s.rows || []).map(r => r.id || r.place || r.name) }; });
  const built = PLACES.filter(p => p.level >= 1).map(p => p.id);
  ok('Đi đâu: the panel opens on the places of now, every built place of Cebu among them', P.open && built.every(id => JSON.stringify(P.rows).includes(id) || JSON.stringify(P.rows).includes(PLACES.find(p => p.id === id).short)), JSON.stringify(P.rows).slice(0, 220));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.close();
}

/* ── a telephone, upright ── */
{
  const { page, logs } = await open({ width: 390, height: 844, dpr: 2 }, true);
  await settle(page);
  const i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return { ...W.info(), mode: W.mode() }; });
  ok('on a telephone held upright: the world comes up on foot at the door', i.mode === 'foot' && i.calls > 10 && i.calls <= CEIL.calls && logs.length === 0, `${i.calls} draw calls, ${Math.round(i.tris / 1000)}k triangles${logs.length ? ' · ' + logs[0] : ''}`);
  await page.close();
}

await browser.close();
const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
