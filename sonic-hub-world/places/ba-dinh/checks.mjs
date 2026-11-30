// Vạn Bảo – Ba Đình: the place of scenes (engine/cells). Checks what the walker meets, with numbers:
//   · the squares' meshes are wound the right way and every square builds (no page needed);
//   · the stairs' floor has no step a walker could not take, all the way from the fifth floor to the lane;
//   · each door goes through (by walking into it), builds only the next scene, keeps the one next door, lets the rest go;
//   · every point of the list ("Đi tới") opens with its squares loaded, the walker on free ground, under the frame budget
//     (≤ 460 draws, ≤ 1.2 million triangles: the numbers measured on his phone, claude/chuan-dung-the-gioi-3d.md);
//   · walking and cycling as time series: the pace, and no jump of the eye;
//   · the streets as they were (Liễu Giai's median before 2021, no flyover, Kim Mã before the metro), read off the ground;
//   · the years (Lotte: a pit 2010–2011, 19 floors by June 2012), the night (lit windows).
// Run from the module's folder after a build: node places/ba-dinh/checks.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import { makeCityBuilder } from '../../engine/cells/citywork.js';
import { stairFloor } from './stair.js';
import { GROUND } from '../van-bao-507/frame.js';
import { FL, ST } from './k4.js';

const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const BUDGET = { calls: 460, tris: 1.2e6 };

/* ── the squares, without a page ── */
{
  const build = makeCityBuilder(), dir = 'places/ba-dinh/world/tiles/';
  let tris = 0, wrong = 0, ms = 0, worst = 0, n = 0, fails = 0;
  for (const f of fs.readdirSync(dir)) {
    let r; try { r = build(JSON.parse(fs.readFileSync(dir + f, 'utf8')), f.replace('.json', '').split('_').map(Number)); } catch (e) { fails++; continue; }
    n++; ms += r.ms; worst = Math.max(worst, r.ms);
    for (const m of [r.atlas, r.facade].filter(Boolean)) {
      const P = m.pos, N = m.nor, I = m.idx;
      for (let k = 0; k < I.length; k += 3) {
        const a = I[k] * 3, b = I[k + 1] * 3, c = I[k + 2] * 3;
        const ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2];
        const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz); if (l < 1e-9) continue;
        tris++; if ((nx * N[a] + ny * N[a + 1] + nz * N[a + 2]) / l < -0.2) wrong++;
      }
    }
  }
  ok('every square builds', fails === 0 && n > 100, `${n} squares, ${(ms / n).toFixed(1)} ms each on average, slowest ${worst} ms`);
  ok('faces wound the way their normals face', wrong / tris < 0.002, `${wrong} of ${tris} triangles the wrong way`);
}

/* ── the stairs' floor: from the fifth floor's gallery to the lane, the way one walks it ── */
{
  const path = [[0.9, -3.4], [0.9, -10.0], [-1.0, -10.0], [-2.27, -10.0]];
  let y = 0, worst = 0, steps = 0, blocked = 0, x = 0.9, z = -3.4;
  const go = (tx, tz) => { const d = Math.hypot(tx - x, tz - z), n = Math.ceil(d / 0.05); for (let i = 1; i <= n; i++) { const px = x + (tx - x) * i / n, pz = z + (tz - z) * i / n, h = stairFloor(px, pz, y); if (h > 50) { blocked++; continue; } worst = Math.max(worst, Math.abs(h - y)); y = h; steps++; } x = tx; z = tz; };
  for (const [px, pz] of path) go(px, pz);
  for (let f = 5; f >= 2; f--) { go(-2.27, ST.zL); go(-2.27, ST.zH + 0.2); go(-0.83, ST.zH + 0.2); go(-0.83, ST.zL - 0.3); go(-2.27, ST.zL - 0.3); }
  go(-2.27, -6.0); go(-2.27, -4.2); go(-2.5, -2.0);
  ok('down the stairs: no step a walker cannot take', worst <= 0.2 && blocked === 0, `largest change ${worst.toFixed(3)} m over 5 cm, ${steps} steps, ${blocked} refused`);
  ok('…and the walk ends on the lane', Math.abs(y - GROUND) < 0.01, `ends at y ${y.toFixed(2)} (the ground: ${GROUND})`);
}

/* ── the page ── */
const browser = await launch();
const { page, logs } = await openPage(browser, { width: 900, height: 560, place: 'ba-dinh' });
const W = (f, a) => page.evaluate(f, a);
const idle = () => page.waitForFunction(() => !window.__world.busy(), null, { timeout: 90000 });
const steps = (n, dt = 0.05) => W(([n, dt]) => { const out = []; for (let i = 0; i < n; i++) { window.__world.step(dt); out.push(window.__world.pose()); } return out; }, [n, dt]);
const frame = async () => { await W(() => window.__world.renderOnce()); return W(() => window.__world.info()); };
await W(() => window.__world.hideIntro());
ok('opens in the flat', await W(() => window.__world.cell()) === 'nha', JSON.stringify(await W(() => window.__world.cuts().last)));
{ const i = await frame(); ok('the flat with the city outside: under the budget', i.calls <= BUDGET.calls && i.tris <= BUDGET.tris, `${i.calls} draws, ${(i.tris / 1e6).toFixed(2)} M triangles`); }
// at 3:06 of MVI_3109 (June 2013, about 18:05) the evening sun comes straight in at the loggia: nothing the city draws
// may stand in its way (data/city.py keeps houses of unknown height under that line)
{
  await W(() => window.__world.setHour('chieu'));
  const d = await W(() => window.__world.sunDir()), hits = [];
  for (const x of [2.0, 3.4, 4.8, 6.3, 7.4]) for (const y of [1.15, 2.0]) hits.push(...(await W(([x, y, d]) => window.__world.ray([x, y, 8.9], d, 400), [x, y, d])).filter(h => h[0] === 'ground and walls' || h[0] === 'fronts'));
  ok('the evening sun reaches the loggia, as in the 2013 video: no house in its way', hits.length === 0, hits.length ? JSON.stringify(hits.slice(0, 3)) : `sun from ${d.map(v => v.toFixed(2)).join(', ')}`);
}

// the door from the flat: walk west into the stair head
await W(() => window.__world.setPose(0.9, 1.52, -10.0, 270, 0));
await page.focus('#scene'); await page.keyboard.down('KeyW'); await steps(30); await page.keyboard.up('KeyW');
await idle();
{
  const c = await W(() => ({ cell: window.__world.cell(), cells: window.__world.cells(), last: window.__world.cuts().last, pose: window.__world.pose() }));
  ok('walking to the stair head goes into the stairs', c.cell === 'cau-thang', JSON.stringify(c.last));
  ok('the stairs were built behind the dark, in under a second of the page’s own work', c.last.built && c.last.buildMs < 1000, `built in ${c.last.buildMs} ms, dark for ${c.last.ms} ms (software drawing here)`);
  ok('the flat is kept (next door)', c.cells.includes('nha') && !c.cells.includes('pho'), c.cells.join(', '));
}
// down one flight on foot: the eye follows the steps, no jump
{
  await W(() => window.__world.setPose(-2.27, 1.52, -9.0, 180, 0));
  await page.keyboard.down('KeyW'); const s = await steps(60); await page.keyboard.up('KeyW');
  let jump = 0; for (let i = 1; i < s.length; i++) jump = Math.max(jump, Math.abs(s[i][1] - s[i - 1][1]));
  const y0 = s[0][1], y1 = s[s.length - 1][1];
  ok('down a flight on foot: the eye goes down', y1 < y0 - 1.0, `${y0.toFixed(2)} → ${y1.toFixed(2)}`);
  ok('…without a jump (time series, 50 ms a frame)', jump < 0.2, `largest change in a frame ${jump.toFixed(3)} m`);
}
// the foot of the stairs and out
await W(g => window.__world.setPose(-2.27, g + 1.52, -5.6, 180, 0), GROUND);
await page.keyboard.down('KeyW'); await steps(40); await page.keyboard.up('KeyW'); await idle();
{
  const c = await W(() => ({ cell: window.__world.cell(), cells: window.__world.cells(), last: window.__world.cuts().last, city: window.__world.city() }));
  ok('out of the stairs’ mouth into the street', c.cell === 'pho', JSON.stringify(c.last));
  ok('the flat let go, the stairs kept', !c.cells.includes('nha') && c.cells.includes('cau-thang'), c.cells.join(', '));
  ok('the squares round the arrival were in place before the light came back', c.city.failed === 0 && c.city.live >= 9, `${c.city.live} squares live, ${c.city.mb} MB`);
}
// and back in
{
  const back = await W(() => window.__world.views()['pho:san'].pose);
  await W(p => window.__world.setPose(p[0], p[1], p[2], p[3] - 180, 0), back);
  await page.keyboard.down('KeyW'); await steps(30); await page.keyboard.up('KeyW'); await idle();
  ok('walking into the stairs’ mouth from the lane goes back in', await W(() => window.__world.cell()) === 'cau-thang');
}

// every point of the list
const views = await W(() => window.__world.views());
let worstCalls = 0, worstTris = 0;
for (const key of Object.keys(views).filter(k => k.startsWith('pho:'))) {
  await W(k => window.__world.goto(k), key); await idle();
  for (let i = 0; i < 6; i++) await frame();
  const i = await frame(), fl = await W(p => window.__world.floor(p[0], p[2], p[1] - 1.52), i.pose);
  worstCalls = Math.max(worstCalls, i.calls); worstTris = Math.max(worstTris, i.tris);
  ok(`${views[key].name}: on free ground, under the budget`, fl < 1 && i.calls <= BUDGET.calls && i.tris <= BUDGET.tris, `${i.calls} draws, ${(i.tris / 1e6).toFixed(2)} M, floor ${fl}`);
}
// the streets as they were (data/city.py, PAST_*): read off the ground the walker stands on, across each street
{
  // runs of one kind of ground along a line: [kind, from, to], kind 'raised' (a walk or a median) or 'road'
  const runs = async (pts) => { const v = await W(ps => ps.map(([x, z]) => window.__world.floor(x, z, 0)), pts); const out = []; v.forEach((f, k) => { const kind = f >= 1 ? 'house' : f > 0.05 ? 'raised' : 'road'; if (out.length && out[out.length - 1][0] === kind) out[out.length - 1][2] = k; else out.push([kind, k, k]); }); return out; };
  await W(() => window.__world.goto('pho:lieugiai')); await idle(); for (let i = 0; i < 4; i++) await frame();
  // across Liễu Giai at z −50, square to it (it runs 16° west of south there), every 25 cm
  const ux = 0.96, uz = 0.28, c0 = [-208.5, -50], lg = []; for (let s = -30; s <= 30; s += 0.25) lg.push([c0[0] + ux * s, c0[1] + uz * s]);
  const r1 = await runs(lg), mid = r1.filter(r => r[0] === 'raised').map(r => [r[1] * 0.25 - 30, r[2] * 0.25 - 30 + 0.25]).sort((a, b) => Math.abs((a[0] + a[1]) / 2) - Math.abs((b[0] + b[1]) / 2))[0];
  const roads = r1.filter(r => r[0] === 'road').map(r => (r[2] - r[1] + 1) * 0.25).sort((a, b) => b - a);
  ok('Liễu Giai as in 2002–2013: a median of 11–12 m between carriageways of about 14.5 m (it was narrowed in 2021)', mid && mid[1] - mid[0] > 10.5 && mid[1] - mid[0] < 12.5 && roads.length >= 2 && roads[1] > 13 && roads[0] < 16.5, `median ${mid ? (mid[1] - mid[0]).toFixed(1) : '?'} m, carriageways ${roads.slice(0, 2).map(v => v.toFixed(1)).join(' and ')} m`);
  // the flyover of 2013 is not there: the middle of Liễu Giai at z 200 is its median, not a road
  const fl = await W(() => window.__world.floor(-270.5, 200, 0));
  ok('no flyover over Liễu Giai before 2013 (begun 6/2/2013): its middle at the Daewoo end is the median', fl > 0.05 && fl < 1, `ground there ${fl}`);
  await W(() => window.__world.goto('pho:kimma')); await idle(); for (let i = 0; i < 4; i++) await frame();
  // across Kim Mã at x −120 (between Liễu Giai and Vạn Bảo), north to south
  const km = []; for (let z = 385; z <= 432; z += 0.25) km.push([-120, z]);
  const r2 = await runs(km), big = r2.filter(r => r[0] === 'road').map(r => [(r[2] - r[1] + 1) * 0.25, 385 + r[1] * 0.25]).sort((a, b) => b[0] - a[0])[0];
  ok('Kim Mã between Liễu Giai and Vạn Bảo as in 2002–2013: one carriageway about 19 m across (a metro site now)', big && big[0] > 17 && big[0] < 21 && big[1] > 396 && big[1] < 401, big ? `${big[0].toFixed(1)} m from z ${big[1].toFixed(1)}` : 'no road');
}
// walking and cycling in the street: the pace, as a time series
{
  await W(() => window.__world.goto('pho:kimma')); await idle();
  const p0 = await W(() => window.__world.pose());
  await page.keyboard.down('KeyW'); const s = await steps(40); await page.keyboard.up('KeyW');
  // the pose is read to the centimetre: the pace is measured over half a second (ten frames) at a time
  const v = []; for (let i = 10; i < s.length; i++) v.push(Math.hypot(s[i][0] - s[i - 10][0], s[i][2] - s[i - 10][2]) / 0.5);
  const steady = v.slice(5), mean = steady.reduce((a, b) => a + b, 0) / steady.length, spread = Math.max(...steady) - Math.min(...steady);
  ok('on foot: about 6 km/h, steady', mean > 1.4 && mean < 2.1 && spread < 0.1, `${(mean * 3.6).toFixed(1)} km/h, spread ${spread.toFixed(2)} m/s`);
  await W(p => window.__world.setPose(...p), p0); await W(() => window.__world.bike(true));
  await page.keyboard.down('KeyW'); const b = await steps(60); await page.keyboard.up('KeyW');
  const vb = []; for (let i = 10; i < b.length; i++) vb.push(Math.hypot(b[i][0] - b[i - 10][0], b[i][2] - b[i - 10][2]) / 0.5);
  const sb = vb.slice(10), mb = sb.reduce((a, c) => a + c, 0) / sb.length;
  ok('by bicycle: about 15 km/h, steady', mb > 3.6 && mb < 4.8 && Math.max(...sb) - Math.min(...sb) < 0.2, `${(mb * 3.6).toFixed(1)} km/h, spread ${(Math.max(...sb) - Math.min(...sb)).toFixed(2)} m/s`);
  await W(() => window.__world.bike(false));
}
// the years and the night
{
  await W(() => window.__world.setYear(2008)); const a = await W(() => window.__world.tower());
  await W(() => window.__world.setYear(2011)); const b11 = await W(() => window.__world.towerTop());
  await W(() => window.__world.setYear(2012)); const c = await W(() => window.__world.tower()), c12 = await W(() => window.__world.towerTop());
  // sourced: begun October 2009; a pit with cranes through 2011; its 19th storey in the first week of June 2012 (VIR)
  ok('Lotte Center: not there in 2008, a pit in 2011, 19 floors on its podium by June 2012', a === 0 && b11 <= 3 && c > 5 && c12 > 85 && c12 < 110, `2008: ${a} pieces · 2011: ${b11} m above the ground · 2012: ${c12} m`);
  await W(() => window.__world.setHour('toi')); ok('at night the windows light', await W(() => window.__world.night()) > 0.3);
  await W(() => window.__world.setHour('chieu')); await W(() => window.__world.setYear(2007));
}
// going home lets the street go
{
  await W(() => window.__world.goto('nha:phong-khach')); await idle();
  const c = await W(() => window.__world.cells());
  ok('back in the flat, the street is let go', !c.includes('pho'), c.join(', '));
}
ok('no errors on the page', logs.length === 0, logs.slice(0, 5).join(' | '));
console.log(`worst of the list: ${worstCalls} draws, ${(worstTris / 1e6).toFixed(2)} M triangles`);
await browser.close();
const bad = results.filter(r => r[0] === 'FAIL').length;
console.log(bad ? `${bad} check(s) failed` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
