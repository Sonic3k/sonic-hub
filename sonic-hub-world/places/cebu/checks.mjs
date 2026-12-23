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
  /* the spots of the atlas: he is stood there and stays, on ground he may walk (the map's, or a floor of the park's own) */
  const stood = await page.evaluate(l => l.map(([n, f]) => { const W = window.__world; W.footTo(f[0], f[1], f[2], 0, f[3] || 0); for (let i = 0; i < 10; i++) W.step(0.05); const p = W.foot(); return [n, +Math.hypot(p.x - f[0], p.z - f[1]).toFixed(2), !!p.walk]; }), PLACES.flatMap(p => p.spots.map(s => [`${p.id}/${s.id}`, s.foot])));
  const off = stood.filter(q => q[1] > 0.4 || !q[2]); ok('every spot of the atlas in Cebu stands on ground he may walk', PLACES.length >= 5 && off.length === 0, off.length ? 'off: ' + off.map(q => q.join(' ')).join(', ') : stood.map(q => q[0]).join(', '));
  /* the park built by hand: he goes where he could and nowhere else. A line of his: from (x, z) with the key held, turned so, for so long → where he comes to, in the office's own frame (u along its front, v into it) or the map's */
  const go = (x, z, h, sec, y) => page.evaluate(async ([x, z, h, sec, y]) => { const W = window.__world; W.footTo(x, z, h, 0, y); const key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })); key('keydown'); for (let i = 0; i < sec * 20; i++) W.step(0.05); key('keyup'); for (let i = 0; i < 6; i++) W.step(0.05); const f = W.foot(); return [f.x, f.z, f.y]; }, [x, z, h, sec, y]);
  const E = { x: -112.17, z: -35.67, a: 26.95 * Math.PI / 180 }, ofE = (u, v) => [E.x + u * Math.cos(E.a) - v * Math.sin(E.a), E.z + u * Math.sin(E.a) + v * Math.cos(E.a)], toE = (x, z) => [(x - E.x) * Math.cos(E.a) + (z - E.z) * Math.sin(E.a), -(x - E.x) * Math.sin(E.a) + (z - E.z) * Math.cos(E.a)], IN = 206.95;
  { const [u, v] = toE(...await go(...ofE(13.5, 1.5), IN, 8)), [u2, v2] = toE(...await go(...ofE(45.1, 2), IN, 6)), [u3, v3] = toE(...await go(...ofE(31.2, 5), IN, 6));
    ok('eBloc 3: FPT\'s glass stops him; the milk-tea shop and the store let him in by their doors', v > 4 && v < 6.5 && v2 > 7 && v3 > 6.9, `before FPT v ${v.toFixed(2)}; in the tea shop at ${u2.toFixed(1)}, ${v2.toFixed(1)}; in the store at ${u3.toFixed(1)}, ${v3.toFixed(1)}`); }
  { const a = await go(-34.2, -16.2, 32, 9), b = await go(-17.6, -48.4, 20, 5); ok('the garden: up the steps from V. Padriga Street to its level; the low wall with the dog stops him', a[2] > -0.5 && b[1] > -52.4, `from the street to y ${a[2].toFixed(2)} at ${a[0].toFixed(1)}, ${a[1].toFixed(1)}; at the wall z ${b[1].toFixed(2)}`); }

  /* before his door: from the pool along the brick path, up the steps, to the lobby's glass; the bar across the street: up its stair to the deck; the market: in under the arch among the tents */
  { const T = [0.91, 0.414], O = [52.7, -172.5], sd = (x, z) => [(x - O[0]) * T[0] + (z - O[1]) * T[1], -(x - O[0]) * T[1] + (z - O[1]) * T[0]], a = await go(65.05, -161.83, 24.5, 9), [sA, dA] = sd(a[0], a[1]), b = await go(61.3, -110.2, 221.3, 8), c = await go(2.79, -102.76, 8, 9), c2 = await go(40.35, -140.45, 255.5, 8);
    ok('I. Villa Street: the brick path and the steps lead to the lobby, whose glass stops him; the bar\'s stair leads up to its deck; the market lets him in under its arch and by the side way', dA < -7 && dA > -9.3 && a[2] > 2.1 && b[2] > 4.4 && c[1] < -110 && c2[0] < 31, `at the lobby s ${sA.toFixed(1)}, d ${dA.toFixed(1)}, y ${a[2].toFixed(2)}; on the deck at ${b.map(v => v.toFixed(1))}; in the market at ${c.map(v => v.toFixed(1))}, by the side at ${c2.map(v => v.toFixed(1))}`); }

  /* the mall: in by the doors on V. Padriga, down the escalator to the supermarket's floor, among its shelves; the tent's rows and the lobby's glass hold him */
  { const M = { x: 229.9, z: 123.7, a: Math.atan2(96.6 - 123.7, 183.2 - 229.9) }, ofM = (u, v) => [M.x + u * Math.cos(M.a) - v * Math.sin(M.a), M.z + u * Math.sin(M.a) + v * Math.cos(M.a)], toM = (x, z) => [(x - M.x) * Math.cos(M.a) + (z - M.z) * Math.sin(M.a), -(x - M.x) * Math.sin(M.a) + (z - M.z) * Math.cos(M.a)], hd = (u, v) => ((Math.atan2(u * Math.cos(M.a) - v * Math.sin(M.a), -(u * Math.sin(M.a) + v * Math.cos(M.a))) * 180 / Math.PI) + 360) % 360;
    const a = await go(...ofM(24.3, -3), hd(0, 1), 5), A = toM(a[0], a[1]), d = await go(...ofM(17.2, 2.62), hd(-1, 0), 11), DD = toM(d[0], d[1]), f = await go(...ofM(5.6, 6.6), hd(0.2, 1), 5, -4.8), F = toM(f[0], f[1]);
    ok('the mall: in by its doors; the escalator takes him down to the supermarket; there he walks on its floor', A[1] > 4 && Math.abs(a[2] - 0.13) < 1.8 && DD[0] < 8.5 && d[2] < -2.6 && F[1] > 10 && f[2] < -2.6, `in the hall at ${A.map(v => v.toFixed(1))}; from the head of the stair to ${DD.map(v => v.toFixed(1))}, y ${d[2].toFixed(2)}; on below to ${F.map(v => v.toFixed(1))}, y ${f[2].toFixed(2)}`); }

  /* what a frame costs, at every spot of the atlas and every hour */
  let worst = { calls: 0, tris: 0, at: '' };
  for (const hour of ['sang', 'chieu', 'toi']) {
    await page.evaluate(h => window.__world.setHour(h), hour);
    for (const p of PLACES) for (const s of p.spots) {
      await page.evaluate(f => window.__world.footTo(f[0], f[1], f[2], -6, f[3] || 0), s.foot); await settle(page);
      const i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return W.info(); });
      if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${p.id}, ${hour}` }; worst.tris = Math.max(worst.tris, i.tris);
    }
  }
  const t = await page.evaluate(() => window.__world.tiles());
  { const n = await page.evaluate(() => { let n = 0; window.__world.setHour('toi'); window.__world.scene().traverse(o => { if (o.isSpotLight && o.intensity > 0) n++; }); return n; }); ok('in the evening no headlamps burn: there is no car of his here', n === 0, `${n} burning`); }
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
