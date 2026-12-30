// Văn Miếu, 2000–2018: every day of those years has one state of each part of it, every set its files; he walks in from the street
// through the five gates and up to the last hall's upper floor; the years change what stands there, the houses across the street and what
// drives by; what a frame costs; a telephone.
// Run from the module's folder after a build: node places/ha-noi/checks-van-mieu.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import { vanMieu, hoVan, place, axes } from './buildings/van-mieu/index.js';
import { card } from './buildings/van-mieu/cards.js';
import { FRONTS } from './fronts.js';
import fs from 'fs';
import zlib from 'zlib';

const here = f => new URL(f, import.meta.url), size = f => { try { return fs.statSync(here('./world/b/' + f)).size; } catch { return 0; } }, HOURS = ['sang', 'chieu', 'toi'];
const CEIL = { calls: 420, tris: 1.05e6 };                                         // (what a frame may cost in its courts and before its gate, the city round it)
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const head = f => { const b = zlib.gunzipSync(fs.readFileSync(here('./world/b/' + f))); return JSON.parse(b.subarray(8, 8 + b.readUInt32LE(4)).toString()); };
const KHU = vanMieu.ring;
const inTime = (q, d) => (!q.from || q.from <= d) && (!q.to || d <= q.to + '~'), setsOn = (B, d) => [...new Set(B.glow.map(q => (typeof q === 'string' ? { set: q } : q)).filter(q => inTime(q, d) && !q.near).map(q => q.set))], NEAR = vanMieu.glow.filter(q => q.near);      // (near: what one sees from close by only)

/* ── the data ── */
{
  const all = [...new Set([...vanMieu.glow, ...hoVan.glow].map(q => q.set || q))], need = all.flatMap(n => [`${n}.glow`, ...HOURS.flatMap(h => [`${n}-${h}.glow`, `${n}-${h}.webp`])]), lack = need.filter(f => size(f) < 60);
  ok('every set has its shapes and its light for every hour', !lack.length, lack.slice(0, 6).join(', ') || `${all.length} sets, ${(need.reduce((a, f) => a + size(f), 0) / 1e6).toFixed(1)} MB in all`);
  const pics = new Set(all.filter(n => size(n + '.glow')).flatMap(n => head(n + '.glow').mats.flatMap(m => [m.map, m.nmap]).filter(Boolean))), gone = [...pics].filter(p => !size(p + '.webp')); ok('every picture they wear is there', !gone.length, gone.join(', ') || `${pics.size} pictures`);
  const kinds = [[vanMieu, /^vm-(dung|hoc)$/], [vanMieu, /^vm-vuon-/], [vanMieu, /^vm-bay-/], [hoVan, /^vm-ho-/]], bad = []; let days = 0;
  for (let t = Date.UTC(2000, 0, 1); t <= Date.UTC(2018, 11, 31); t += 864e5) { const d = new Date(t).toISOString().slice(0, 10); days++; for (const [B, k] of kinds) if (setsOn(B, d).filter(n => k.test(n)).length !== 1) bad.push(d + ' ' + k); }
  ok('on every day of 2000 to 2018 one state of the last court, of the garden, of the great court and of the lake', !bad.length, bad.slice(0, 3).join(', ') || days + ' days');
  ok('the calligraphers sit on Phố Văn Miếu up to 2013, by Hồ Văn from 2014', setsOn(vanMieu, '2011-02-03').includes('vm-tet11') && setsOn(vanMieu, '2013-02-15').includes('vm-tet13') && !setsOn(vanMieu, '2014-01-31').includes('vm-tet11') && !setsOn(hoVan, '2013-02-12').includes('vm-hc') && [2014, 2015, 2016, 2017, 2018].every(y => setsOn(hoVan, y + '-02-10').includes('vm-hc') || y === 2015 && setsOn(hoVan, '2015-02-19').includes('vm-hc')));
  const S = vanMieu.soil, worn = new Set(['vm', 'vm-hoc', 'vm-vuon-d'].flatMap(n => head(n + '.glow').mats.map(m => m.id))); ok('the map of worn ground, fallen leaves and moss is there, and what it lies on', [S.map, S.soil, S.leaf].every(f => size(f + '.webp')) && Object.keys(S.mats).every(k => worn.has(k)) && KHU.every((v, i) => (i % 2 ? v > S.at[1] && v < S.at[3] : v > S.at[0] && v < S.at[2])), Object.entries(S.mats).map(([k, v]) => k + ': ' + v).join(', '));
  const kit = JSON.parse(fs.readFileSync(here('./world/city/trees.json'))), rows = ['vm-cay.json', 'vm-cay-ho.json'].flatMap(f => JSON.parse(fs.readFileSync(here('./world/b/' + f)))); ok('every tree of its ground is of a kind the city can draw', rows.length > 300 && rows.every(r => r.length === 8 && kit.trees.some(t => t.k === r[2]) && r[3] > 2 && r[3] < 26), `${rows.length} trees of ${new Set(rows.map(r => r[2])).size} kinds`);
  const eyes = HOURS.map(h => size(`vm-${h}.glow`) && head(`vm-${h}.glow`)); ok('the light says how far an eye opens in every part of it', eyes.every(e => e && e.eye && e.box && Object.keys(e.eye).length >= 18 && Object.keys(e.eye).every(k => e.box[k] && e.eye[k].every(v => v > 0 && v < 4))));
  const said = [...vanMieu.dots, ...hoVan.dots].every(q => ['2000-05-01', '2005-06-01', '2011-02-03', '2013-06-09', '2018-10-06'].every(date => { const c = card(q.id, { date }); return c && c.title && c.body.length === 2 && c.body[0][1].length > 40; })); ok('every bright dot has its words in every year', said, `${vanMieu.dots.length + hoVan.dots.length} dots`);
  const spots = JSON.parse(fs.readFileSync(here('../../atlas/atlas.json'))).places.find(p => p.id === 'van-mieu'); ok('the atlas has its spots and its states, oldest first', spots.spots.length >= 10 && spots.stages.length >= 6 && spots.stages.every(s => s.what && s.from <= s.to + '~'));
}

const browser = await launch(), open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: 'ha-noi', wait: false, ...more });
const ready = page => page.evaluate(async () => { const W = window.__world, nap = ms => new Promise(r => setTimeout(r, ms)); W.pause(true); document.documentElement.classList.remove('intro'); for (let i = 0; i < 1500; i++) { W.step(0.03); await nap(16); const s = W.site('van-mieu'), h = W.site('ho-van'), c = W.site('pho').city; if (s && s.state === 'here' && h.state === 'here' && c && c.settled(2040, -300, 200) && !c.stats.busy && !document.getElementById('fade').classList.contains('on')) return true; } return false; });

/* ── a wide screen ── */
{
  const { page, logs } = await open({ width: 960, height: 540 }, false, { query: '?at=2013-06-09T09:00&to=van-mieu' }); await page.waitForFunction(() => window.__world && window.__world.kind === 'world', null, { timeout: 90000 });
  ok('it opens before the temple on foot, the temple and the lake standing', await ready(page) && await page.evaluate(() => window.__world.mode() === 'foot' && window.__world.atlas().here === 'van-mieu'));
  /** he walks from point to point with the key held → where he got to */
  const walk = pts => page.evaluate(async pts => {
    const W = window.__world, k = W.walker(), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = [];
    for (const [x, z] of pts) { let d = 1e9, was = 1e9; key('keydown'); for (let n = 0; n < 3000; n++) { const p = k.at(); d = Math.hypot(x - p[0], z - p[2]); if (d < 0.4) break; if (n % 6 === 0) { key('keyup'); k.setPose(p[0], p[1], p[2], Math.atan2(x - p[0], -(z - p[2])) * 180 / Math.PI, -6); key('keydown'); } W.step(0.05); if (n % 60 === 59) { if (was - d < 0.15) break; was = d; } } key('keyup'); W.step(0.3); out.push({ d: +d.toFixed(2), feet: +(W.foot().level + 13.4).toFixed(2), name: document.getElementById('street').textContent }); if (d > 0.6) break; } return out;
  }, pts);
  const at = (...l) => l.map(([u, v]) => place(u, v)), put = (spot, when) => page.evaluate(async ([spot, when]) => { const W = window.__world; W.goTo('van-mieu', { spot, when }); for (let i = 0; i < 900; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 12)); if (i > 60 && !document.getElementById('fade').classList.contains('on')) break; } }, [spot, when]);
  const way = await walk([[2053.2, -159.2], [2047, -166], ...at([0.3, -20], [0, 0], [0.6, 30], [1.4, 63], [0.9, 84], [0.3, 110.6], [0.3, 115.6], [-16.4, 115.8], [-16.4, 131], [-16.4, 148], [-11.4, 155.6], [-0.8, 155.2], [-0.8, 158.2], [0, 172])]);
  ok('over the street and back, through the pillars and the gates, round the well to the great court', way.length === 16 && way.every(q => q.d < 0.6) && ['Văn Miếu Môn', 'Đại Trung Môn', 'Khuê Văn Các', 'Đại Thành Môn', 'sân Đại Bái'].every(n => way.some(q => q.name === n)), way.map(q => q.name).filter((n, i, a) => n !== a[i - 1]).join(' → '));
  await put('thai-hoc'); const up = await walk(at([-1.5, 262], [-1.5, 271], [-2, 276.4], [-13.2, 276.8], [-13.5, 281], [-13.5, 284.8], [-9.6, 284.4])); ok('through the academy\'s halls and up the stair to the upper floor', up.length >= 6 && up.slice(0, 6).every(q => q.d < 0.6) && up[up.length - 1].feet > 4, JSON.stringify(up[up.length - 1]));
  for (const [s, pts] of [['vuon-giam', [[-66, 70], [-62, 95]]], ['ho-van', [[8, -58], [-10, -60]]], ['pho-van-mieu', [[43.5, 90], [43.5, 160]]]]) { await put(s); const w = await walk(at(...pts)); ok(`he walks at ${s}`, w.length === pts.length && w.every(q => q.d < 0.6), JSON.stringify(w[w.length - 1])); }
  ok('all houses of fronts.js are found among the city\'s', await page.evaluate(async F => { const C = window.__world.site('pho').city; let n = 0; for (const [x, z] of F) { const l = await C.ask({ do: 'houses', x, z, r: 14 }); if (l.some(h => { const m = h.ring.length / 2, cx = h.ring.filter((_, i) => i % 2 === 0).reduce((a, b) => a + b) / m, cz = h.ring.filter((_, i) => i % 2).reduce((a, b) => a + b) / m; return Math.abs(cx - x) < 0.6 && Math.abs(cz - z) < 0.6; })) n++; } return n === F.length ? true : n; }, FRONTS.map(r => [r[0], r[1]])) === true, `${FRONTS.length} houses`);

  const near_ = await page.evaluate(async spots => { const W = window.__world, o = []; for (const [x, z] of spots) { W.footTo(x, z, 0, 0); for (let i = 0; i < 60; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 8)); } const s = W.site('van-mieu').sets.get('vm-tham'), all = []; s.group.traverse(m => { if (m.isMesh) all.push(m); }); const far = m => { const b = m.geometry.boundingBox; return Math.hypot(Math.max(b.min.x - x, 0, x - b.max.x), Math.max(b.min.z - z, 0, z - b.max.z)); }; o.push([all.length, all.filter(m => m.visible).length, Math.max(...all.filter(m => m.visible).map(far)), Math.min(...all.filter(m => !m.visible).map(far))]); } return o; }, [place(0.6, 30), place(0, 172)]);
  ok('the plants along the paths are drawn as far as they can be made out, and no farther', near_.every(([n, on, far, off]) => n > 20 && on > 3 && on < n && far < 58 && off >= 56), JSON.stringify(near_.map(r => r.map(v => Math.round(v)))));

  const drawn_ = await page.evaluate(async ([x, z]) => { const W = window.__world, water = []; W.footTo(x, z, 250, -14); for (let i = 0; i < 80; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 8)); } W.renderOnce(); const plain = W.info().calls; W.site('van-mieu').sets.get('vm').group.traverse(m => { if (m.isMesh && /^nuoc/.test(m.material.name)) water.push(m); }); let said = ''; try { W.setLook('hoat-hinh'); W.renderOnce(); W.renderOnce(); } catch (e) { said = e.message; } const look = W.lookId(); W.setLook(''); W.renderOnce(); return { plain, look, said, waters: water.length, back: W.info().calls }; }, place(-13.4, 30));
  ok('by a pond he sees it return what stands round it, in the drawn look too', drawn_.look === 'hoat-hinh' && !drawn_.said && drawn_.waters > 0 && drawn_.back === drawn_.plain, JSON.stringify(drawn_));

  /* the years */
  const years = await page.evaluate(async ([days, near]) => {
    const W = window.__world, nap = ms => new Promise(r => setTimeout(r, ms)), o = {}; for (const d of days) { W.setWhen(d); for (let i = 0; i < 700; i++) { W.step(0.03); await nap(12); const want = i > 90; if (want && !W.site('pho').city.stats.busy) break; }
      const roof = W.site('pho').city.tiles.get('10_-2'); o[d] = { tm: [...W.site('van-mieu').sets.keys()].filter(k => !near.includes(k)).sort().join(' '), ho: [...W.site('ho-van').sets.keys()].join(' '), day: W.site('pho').city.day, tris: roof && roof.tris }; } return o;
  }, [['2000-05-01', '2005-06-01', '2011-02-03', '2014-02-02', '2018-10-06'], NEAR.map(q => q.set)]);
  for (const [d, q] of Object.entries(years)) ok(`on ${d} what stands is what the dates say`, q.tm === setsOn(vanMieu, d).sort().join(' ') && q.ho === setsOn(hoVan, d).join(' ') && q.day === d, `${q.tm} · ${q.ho}`);
  ok('the houses across the street are others in 2018 than in 2005', years['2005-06-01'].tris !== years['2018-10-06'].tris);

  /* what stands in the halls: there when he is near, gone when he is far, dated; its lacquer and gold return the room */
  const seen = await page.evaluate(async l => {
    const W = window.__world, T = () => W.site('van-mieu'), nap = ms => new Promise(r => setTimeout(r, ms)), at = async (x, z, h, when) => { if (when) W.setWhen(when); W.footTo(x, z, h, -3); for (let i = 0; i < 900; i++) { W.step(0.03); await nap(12); if (i > 60 && !W.site('pho').city.stats.busy && [...T().sets.values()].every(s => s.group.visible)) break; } for (let i = 0; i < 60; i++) { W.step(0.03); await nap(12); } W.renderOnce(); return [...T().sets.keys()]; }, o = [];
    for (const [x, z, h, when] of l) o.push(await at(x, z, h, when)); const Z = k => { const s = T().sets.get(k), z = s && s.zones.get('thuongdien'); return !!z && z.mats.length > 0 && z.mats.every(m => m.envMap); }; await at(...l[1]); return { o, shine: Z('vm-do') && Z('vm') };
  }, [[...place(0.2, -20), 353, '2013-06-09'], [...place(-0.2, 204.6), 353], [...place(-1.9, 277.4), 353, '2002-06-01'], [...place(-1.9, 277.4), 353, '2013-06-09'], [...place(-19.4, 133.4), 262]]);
  const has = (i, n) => seen.o[i].includes(n); ok('what stands in the halls and the steles are there when he is near and not when he is at the gate', !NEAR.some(q => has(0, q.set)) && has(1, 'vm-do') && !has(1, 'vm-hocdo') && has(3, 'vm-hocdo') && !has(3, 'vm-do') && has(4, 'vm-bia') && !has(4, 'vm-hocdo'), seen.o.map(q => q.filter(n => NEAR.some(e => e.set === n)).join('+') || '–').join(' · ')); ok('the four bronzes stand in the academy from 2003 on', !has(2, 'vm-hoctuong') && has(2, 'vm-hocdo') && has(3, 'vm-hoctuong')); ok('lacquer and gold return the hall he stands in', seen.shine);

  /* what a frame costs */
  await page.evaluate(() => window.__world.setWhen('2013-06-09')); await ready(page); let worst = { calls: 0, tris: 0, at: '' }; const P = JSON.parse(fs.readFileSync(here('../../atlas/atlas.json'))).places.find(p => p.id === 'van-mieu');
  for (const h of HOURS) { await page.evaluate(async id => { const W = window.__world; W.setHour(id); await Promise.all([W.site('van-mieu'), W.site('ho-van')].flatMap(s => [...s.sets.values()].map(q => q.settled()))); }, h); for (const sp of P.spots) for (const turn of [0, 180]) { const i = await page.evaluate(([f, turn]) => { const W = window.__world; W.footTo(f[0], f[1], f[2] + turn, -3); for (let k = 0; k < 4; k++) W.step(0.03); W.renderOnce(); return W.info(); }, [sp.foot, turn]); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${sp.id} ${h}` }; if (i.tris > worst.tris) worst.tris = i.tris; if (!(i.exposure > 0.01 && i.exposure < 4)) ok(`the eye at ${sp.id}, ${h}`, false, String(i.exposure)); } }
  ok('a frame costs what it may, at every spot, hour and both ways', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, `${worst.calls} calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles`);
  const bad = [...new Set(logs)].filter(l => !/DevTools|GPU stall|swiftshader/i.test(l)); ok('nothing went wrong on the page', !bad.length, bad.slice(0, 3).join(' | ').slice(0, 300)); await page.close();
}
/* ── an address that names an upper floor: its net comes after him (not ready(): Hồ Văn lies too far from there to come) ── */
{
  const { page } = await open({ width: 480, height: 270 }, false, { query: '?at=2013-06-09T09:00&to=van-mieu&spot=gac-hau-duong' }); await page.waitForFunction(() => window.__world && window.__world.kind === 'world', null, { timeout: 90000 });
  const [up, feet] = await page.evaluate(async () => { const W = window.__world, nap = ms => new Promise(r => setTimeout(r, ms)); W.pause(true); let i = 0; for (; i < 1500; i++) { W.step(0.03); await nap(16); if (W.site('van-mieu').state === 'here' && !document.getElementById('fade').classList.contains('on')) break; } for (let k = 0; k < 4; k++) W.step(0.03); return [i < 1500, W.foot().level]; }); ok('whoever comes from elsewhere to the upper floor stands on the upper floor', up && Math.abs(feet + 8.85) < 0.2, `feet at ${feet.toFixed(2)}`); await page.close();
}
/* ── a telephone ── */
{
  const { page, logs } = await open({ width: 390, height: 844 }, true, { query: '?at=2018-10-06T09:00&to=van-mieu' }); await page.waitForFunction(() => window.__world && window.__world.kind === 'world', null, { timeout: 90000 });
  const up = await ready(page), i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return W.info(); }); ok('on a telephone it opens at the temple', up && i.calls <= CEIL.calls && !logs.filter(l => /error/i.test(l)).length, `${i.calls} calls, ${Math.round(i.tris / 1000)}k triangles`); await page.close();
}
await browser.close(); console.log(`${results.filter(Boolean).length}/${results.length}`); process.exit(results.every(Boolean) ? 0 : 1);
