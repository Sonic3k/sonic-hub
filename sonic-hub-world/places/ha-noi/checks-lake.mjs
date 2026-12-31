// Round Hồ Gươm through the years: opens the page at its spots and moments the way a visitor would and checks that it holds —
// every spot stands on ground he may walk, he crosses the bridge, climbs to the statue and to the palace's terrace, the three
// doors lead in and out again (walked at, not only touched), walls stop him, what stands on a day is what stood there, on the days its
// streets were given to those on foot nobody drives there and people stroll, what a frame costs.
// Run from the module's folder after a build: node places/ha-noi/checks-lake.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import fs from 'fs'; import { gunzipSync } from 'zlib'; import { riser, unpackRelief } from '../../engine/city/heights.js';

const here = f => new URL(f, import.meta.url), rd = f => JSON.parse(fs.readFileSync(here(f)));
const rise = (b => riser(unpackRelief(b.buffer.slice(b.byteOffset, b.byteOffset + b.length))))(gunzipSync(fs.readFileSync(here('world/city/relief.bin'))));
const ATLAS = rd('../../atlas/atlas.json'), CEIL = { calls: 310, tris: 1.28e6 }, results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const place = id => ATLAS.places.find(p => p.id === id), LAKE = ['ho-guom', 'dong-kinh-nghia-thuc', 'pho-quanh-ho', 'kem-trang-tien', 'cung-thieu-nhi', 'nha-ba-ngoai'].map(place);
const browser = await launch(), open = (vp, mobile, query) => openPage(browser, { ...vp, mobile, place: 'ha-noi', query });
/** lets the city be made round him */
const stand = (page, r = 260) => page.evaluate(async r => { const W = window.__world, C = () => W.site('pho').city; for (let n = 0; n < 3000; n++) { W.step(0.03); const e = W.eye(); if (n > 30 && C() && C().settled && C().settled(e[0], e[2], r)) break; await new Promise(q => setTimeout(q, 12)); } for (let i = 0; i < 6; i++) W.step(0.05); }, r);
/** walks there in straight lines with the key held; where he ends */
const walk = (page, pts) => page.evaluate(async pts => {
  const W = window.__world, k = W.walker(), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = [];
  for (const [x, z] of pts) {
    let n = 0, d = 1e9; const aim = () => { const p = k.at(); k.setPose(p[0], p[1], p[2], Math.atan2(x - p[0], -(z - p[2])) * 180 / Math.PI, -6); }; aim(); key('keydown');
    for (; n < 1500; n++) { const q = k.at(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.15 || W.mode() !== 'foot') break; if (n % 8 === 0) { key('keyup'); aim(); key('keydown'); } W.step(0.03); if (n % 40 === 0) await new Promise(r => setTimeout(r, 0)); }
    key('keyup'); W.step(0.02); const q = k.at(); out.push([x, z, +d.toFixed(2), +k.feet.toFixed(2)]); if (d > 0.6 && W.mode() === 'foot') break;
  }
  return out;
}, pts);

{
  const { page, logs } = await open({ width: 1280, height: 720 }, false, '?at=2009-06-09T18:00&to=ho-guom');
  await page.evaluate(() => document.documentElement.classList.remove('intro')); await stand(page);
  /* every spot, at a day it is open on */
  const worst = { calls: 0, tris: 0, at: '' }, bad = [];
  for (const p of LAKE) for (const s of p.spots) {
    const r = await page.evaluate(([f, day]) => { const W = window.__world; W.setWhen(day); W.footTo(f[0], f[1], f[2], -4, f[3] == null ? undefined : f[3] + 1.52); W.step(0.03); const q = W.foot(); return { x: q.x, z: q.z, feet: q.feet, walk: q.walk }; }, [s.foot, '2009-06-09']);
    await stand(page); const i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return { ...W.info(), feet: W.foot().feet }; });
    if (Math.hypot(r.x - s.foot[0], r.z - s.foot[1]) > 0.3 || Math.abs(i.feet - rise(r.x, r.z) - (s.foot[3] ?? -13.27)) > 0.35) bad.push([s.id, r.x, r.z, i.feet - rise(r.x, r.z)]);      // (the spots are written down over the flat; the streets round the lake climb: world/city/relief.bin)
    if (i.calls > worst.calls) { worst.calls = i.calls; worst.at = p.id + '/' + s.id; } worst.tris = Math.max(worst.tris, i.tris);
  }
  ok('every spot round the lake stands on ground he may walk, at its height', !bad.length, JSON.stringify(bad));
  ok('a frame costs what it may at every spot', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, JSON.stringify(worst));

  /* over the bridge, up to the statue, up to the palace's terrace */
  const go = async (x, z, h, y, pts) => { await page.evaluate(a => window.__world.footTo(a[0], a[1], a[2], -4, a[3]), [x, z, h, y]); await stand(page); return walk(page, pts); };
  const huc = await go(3509.5, -1345.0, 247, undefined, [[3505.0, -1343.0], [3482, -1333.3], [3459, -1323.6], [3455, -1320.6]]); ok('over the bridge onto the island', huc.length === 4 && huc[3][2] < 0.6 && huc[1][3] > -12.6, JSON.stringify(huc));
  const cung = await go(3822, -1243, 186, undefined, place('cung-thieu-nhi').walk || [[3835.0, -1232.0]]); ok('about the palace\'s yard', cung[0][2] < 0.6, JSON.stringify(cung));

  /* walls: he walks at each till he comes to a stand; how far short of its middle he has to stay */
  const wall = [];
  for (const [name, a, b, least] of [['the fountain', [3299.3, -1376], [3299.3, -1385.4], 4], ['the round house', [3318, -1398], [3319, -1418], 9], ['the temple', [3450, -1290], [3450, -1304], 5], ['the post office', [3744, -966], [3772, -965], 7], ['the palace', [3835, -1232], [3822, -1205], 5], ['the opera', [4230, -917], [4262, -920], 15]]) {
    await page.evaluate(a => window.__world.footTo(a[0], a[1], 0, -4), a); await stand(page, 200); const w = await walk(page, [b]); if (w[0][2] < least) wall.push([name, w[0][2]]);
  }
  ok('he does not walk through the fountain, the round house, the temple, the post office, the palace, the opera', !wall.length, JSON.stringify(wall));

  /* the days on which the streets belonged to those on foot, and one on which they did not */
  const days = {}; for (const [day, hour] of [['2010-01-01', 'chieu'], ['2010-10-05', 'toi'], ['2017-06-11', 'chieu'], ['2017-06-14', 'chieu'], ['2017-06-16', 'toi'], ['2002-02-12', 'sang'], ['2011-02-03', 'sang'], ['2011-02-12', 'sang']]) {
    await page.evaluate(([d, h]) => { const W = window.__world; W.setWhen(d); W.setHour(h); W.footTo(3741.9, -971.9, 354, -3); }, [day, hour]); await stand(page);
    days[day] = await page.evaluate(async () => {
      const W = window.__world, C = W.site('pho').city, D = C.things.find(t => t.driving).driving, S = C.things.find(t => t.walkers && t.signal); for (let i = 0; i < 500; i++) { W.step(0.05); if (i % 10 === 0) await new Promise(r => setTimeout(r, 4)); } for (let i = 0; i < 600 && ['pho-hoa-1', 'pho-hoa-2', 'pho-hoa-3', 'pho-hoa-4', 'nguoi-xem-1', 'nguoi-xem-2', 'nguoi-xem-3', 'nguoi-xem-4', 'nguoi-xem-5', 'dai-le', 'di-bo-1', 'di-bo-2', 'tet-co', 'tet-2002', 'tet-2011'].some(id => W.site(id).state === 'coming'); i++) { W.step(0.05); await new Promise(r => setTimeout(r, 20)); }
      let here = 0, all = 0; for (let i = 0; i < D.on.length; i++) if (D.on[i]) { all++; if (Math.hypot(D.X[i] - 3741, D.Z[i] + 975) < 40 && Math.abs((D.X[i] - 3741) * 0.94 - (D.Z[i] + 975) * -0.34) < 12) here++; } const site = id => W.site(id) && W.site(id).state; W.renderOnce();
      return { here, all, people: S.walkers.length, hoa: site('pho-hoa-1'), le: site('dai-le'), bo: site('di-bo-2'), tet: ['tet-co', 'tet-2002', 'tet-2011'].filter(id => site(id) === 'here').join('+'), sun: C.U.uSunA.value.length() + C.U.uSunB.value.length(), wet: C.U.uWet.value, ...W.info() };
    });
  }
  const J = JSON.stringify(Object.fromEntries(Object.entries(days).map(([k, v]) => [k, [v.here, v.all, v.people, v.hoa, v.le, v.bo, v.tet, +v.sun.toFixed(1), v.wet, v.calls, v.tris]])));
  ok('on the days of the street of flowers, of the thousand years and at the week\'s end since 2016 nobody drives on Đinh Tiên Hoàng, and people stroll there', ['2010-01-01', '2010-10-05', '2017-06-11', '2017-06-16'].every(d => days[d].here === 0 && days[d].people > 30) && days['2017-06-14'].here > 0 && days['2011-02-12'].here > 0, J);
  ok('what was put up for those days stands on them and on no other', days['2010-01-01'].hoa === 'here' && days['2010-01-01'].bo === 'away' && days['2010-10-05'].le === 'here' && days['2010-10-05'].hoa === 'away' && days['2017-06-11'].bo === 'here' && days['2017-06-14'].bo === 'away', J);
  ok('at Tết 2002 and 2011 flags are out, few drive and many stroll; nine days later all that is over', days['2002-02-12'].tet === 'tet-co+tet-2002' && days['2011-02-03'].tet === 'tet-co+tet-2011' && days['2011-02-12'].tet === '' && days['2011-02-03'].all < days['2011-02-12'].all * 0.7 && days['2011-02-03'].people > days['2011-02-12'].people, J);
  ok('the days his pictures show grey have a sky without sun, the New Year of 2010 wet ground too; other days are clear and dry', ['2010-01-01', '2002-02-12', '2011-02-03'].every(d => days[d].sun === 0) && days['2010-01-01'].wet > 0.5 && days['2011-02-03'].wet === 0 && ['2011-02-12', '2017-06-11'].every(d => days[d].sun > 1 && days[d].wet === 0), J);
  ok('and a frame costs what it may on them', Object.values(days).every(v => v.calls <= CEIL.calls && v.tris <= CEIL.tris), J); await page.evaluate(() => window.__world.setHour('chieu'));
  /* who is on the square before the statue goes by the hour, and by the week's end on foot */
  { const G = ['sang', 'chieu', 'toi', 'nghi'], want = [['2003-06-10', 'sang', ''], ['2009-06-10', 'sang', 'sang'], ['2009-06-10', 'chieu', 'chieu'], ['2009-06-10', 'toi', 'toi'], ['2016-10-01', 'chieu', 'nghi'], ['2010-10-05', 'toi', '']], got = [];
    for (const [d, h] of want) { await page.evaluate(([d, h]) => { const W = window.__world; W.setWhen(d); W.setHour(h); W.footTo(3736, -1070.9, 73, -3); }, [d, h]); await stand(page, 200); got.push(await page.evaluate(async G => { const W = window.__world; for (let i = 0; i < 600 && G.some(k => W.site('vuon-hoa-' + k).state === 'coming'); i++) { W.step(0.05); await new Promise(r => setTimeout(r, 20)); } return G.filter(k => W.site('vuon-hoa-' + k).state === 'here').join('+'); }, G)); }
    ok('on the square of Lý Thái Tổ each hour has its own people since 2004, the week\'s end on foot others, the stage of October 2010 none of them', want.every((w, i) => got[i] === w[2]), JSON.stringify(got)); }
  /* what was made by hand shows its faces: none looks the other way than its corners say (it would not be drawn, and one would see into the house) */
  { const back = await page.evaluate(() => { const W = window.__world, o = [], q = [0, 0, 0]; for (const { id, live } of W.sites()) { if (!live.object || !live.object.userData.nodes) continue; let bad = 0, all = 0; live.object.traverse(m => { if (!m.isMesh || m.material.side !== 0) return; const P = m.geometry.attributes.position, N = m.geometry.attributes.normal, I = m.geometry.index; for (let t = 0; t < I.count; t += 3) { const v = [0, 1, 2].map(k => { const i = I.getX(t + k); return [P.getX(i), P.getY(i), P.getZ(i), N.getX(i), N.getY(i), N.getZ(i)]; }), a = [0, 1, 2].map(k => v[1][k] - v[0][k]), b = [0, 1, 2].map(k => v[2][k] - v[0][k]); q[0] = a[1] * b[2] - a[2] * b[1]; q[1] = a[2] * b[0] - a[0] * b[2]; q[2] = a[0] * b[1] - a[1] * b[0]; const s = q[0] * (v[0][3] + v[1][3] + v[2][3]) + q[1] * (v[0][4] + v[1][4] + v[2][4]) + q[2] * (v[0][5] + v[1][5] + v[2][5]), A = Math.hypot(...q) / 2; all += A; if (s < 0) bad += A; } }); o.push([id, +(bad / Math.max(all, 1e-6)).toFixed(4)]); } return o; });
    ok('every face made by hand looks out', back.length > 8 && back.every(([, k]) => k < 0.004), `${back.length} things; ${JSON.stringify(back.filter(([, k]) => k >= 0.004))}`); }
  await page.evaluate(() => window.__world.setHour('chieu'));

  /* the street of flowers, walked from its first piece to its last, and across it where the turf leaves a gap */
  {
    await page.evaluate(([x, z]) => { const W = window.__world; W.setWhen('2010-01-01'); W.setHour('sang'); W.footTo(x, z, 150, -4); }, [3573.5, -1359.7]); await stand(page); const cost = { calls: 0, tris: 0 }, along = [[3589.7, -1348.9], [3605.1, -1327.4], [3617.6, -1300.2], [3630.2, -1272.9], [3642.7, -1245.6], [3655.2, -1218.4], [3667.0, -1191.0], [3677.1, -1163.1], [3686.4, -1134.6], [3695.5, -1106.3], [3704.4, -1077.6], [3714.0, -1049.0], [3723.6, -1020.6], [3733.2, -992.2], [3742.6, -963.7], [3752.6, -935.3], [3767.1, -894.8]]; let got = 0;
    for (const p of along) { const w = await walk(page, [p]); if (w[0][2] > 1.2) break; got++; await stand(page, 200); const i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return W.info(); }); cost.calls = Math.max(cost.calls, i.calls); cost.tris = Math.max(cost.tris, i.tris); }
    ok('the street of flowers can be walked from end to end', got === along.length, `${got} of ${along.length} stretches`); ok('at what a frame may cost', cost.calls <= CEIL.calls + 10 && cost.tris <= CEIL.tris, JSON.stringify(cost));
    await page.evaluate(([x, z]) => window.__world.footTo(x, z, 60, -4), [3646.4, -1237.5]); await stand(page, 200); const over = await walk(page, [[3651.1, -1239.7], [3655.7, -1241.8], [3659.0, -1243.3]]); ok('and crossed between two beds', over.length === 3 && over[2][2] < 0.8, JSON.stringify(over)); await page.evaluate(() => window.__world.setHour('chieu'));
  }

  /* the three doors, walked at */
  for (const [id, day] of [['kem-trang-tien', '2013-06-09'], ['nha-ba-ngoai', '2008-06-09'], ['cung-thieu-nhi', '2009-06-09']]) {
    const I = place(id).inside[0], g = I.gate, h = g[4] * Math.PI / 180, cx = (g[0] + g[2]) / 2, cz = (g[1] + g[3]) / 2, back = [cx - Math.sin(h) * 2.6, cz + Math.cos(h) * 2.6];
    await page.evaluate(([x, z, h, y, day]) => { const W = window.__world; W.setWhen(day); W.footTo(x, z, h, -4, y); }, [...back, g[4], g[5] + 1.52, day]); await stand(page);
    const into = await page.evaluate(async () => {
      const W = window.__world, key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), was = W.foot(); key('keydown'); for (let i = 0; i < 260 && W.mode() === 'foot'; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 8)); } key('keyup');
      for (let i = 0; i < 400 && W.mode() !== 'inside'; i++) await new Promise(r => setTimeout(r, 20)); const i = W.inside(); return { mode: W.mode(), was: [was.x, was.z, was.feet], i: i && { id: i.id, pose: i.pose, dots: i.dots.length } }; });
    ok(`${id}: walking at its door takes him in`, into.i && into.i.id === id, JSON.stringify(into));
    if (!into.i) continue; const cost = await page.evaluate(async () => { const W = window.__world; for (let i = 0; i < 300; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 10)); } W.renderOnce(); return W.info(); });
    const most = id === 'nha-ba-ngoai' ? [200, 2.9e5] : [130, 2.2e5]; ok(`${id}: inside a frame costs what it may`, cost.calls < most[0] && cost.tris < most[1], JSON.stringify(cost));      // (the house: as its own checks say)
    const out = await page.evaluate(async () => { const W = window.__world; await W.leave(true); W.step(0.03); W.renderOnce(); const f = W.foot(); return f && [W.mode(), +f.x.toFixed(2), +f.z.toFixed(2), +f.feet.toFixed(2)]; });
    ok(`${id}: and out again before its door`, out && out[0] === 'foot' && Math.hypot(out[1] - I.out[0], out[2] - I.out[1]) < 0.7, JSON.stringify(out));
  }
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | ')); await page.context().close();
}
const failed = results.filter(r => !r).length; console.log(failed ? `the lake: ${failed} FAILED` : `the lake: all ${results.length} passed`); await browser.close(); if (failed) process.exit(1);
