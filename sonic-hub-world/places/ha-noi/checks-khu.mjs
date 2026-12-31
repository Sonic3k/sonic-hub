// The two quarters that know their years — Thống Nhất park with Thiền Quang lake, Kim Liên and the railway; Hà Nội station — 1998–2018: every
// year has one state of every piece of their ground; the atlas leads to every state; each house across the street is found in the city; he
// walks through the gate to the lake and over to the island, through the station's doors to the tracks; what was not there yet is not there;
// what a frame costs on a wide screen and on a telephone.
// Run from the module's folder after a build: node places/ha-noi/checks-khu.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import { ax } from './khu/thong-nhat/cong.js';
import { BRIDGES } from './khu/thong-nhat/ho.js';
import { TUNNEL, WORKS } from './khu/thong-nhat/kim-lien.js';
import { CUT, OPEN } from './khu/thong-nhat/pho-moi.js';
import { P, LIFT, FLOOR } from './khu/ga/nen.js';
import { PHO } from './khu/pho.js';
import fs from 'fs'; import { gunzipSync } from 'zlib'; import { riser, unpackRelief } from '../../engine/city/heights.js';

const here = f => new URL(f, import.meta.url), json = f => JSON.parse(fs.readFileSync(here(f))), CEIL = { wide: { calls: 260, tris: 1.0e6 }, phone: { calls: 230, tris: 0.7e6 } };
const rise = (b => riser(unpackRelief(b.buffer.slice(b.byteOffset, b.byteOffset + b.length))))(gunzipSync(fs.readFileSync(here('world/city/relief.bin'))));      // (either quarter lies on one level, not that of the flat it was made for: heights are counted from there)
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const PLACES = json('../../atlas/atlas.json').places.filter(p => ['cong-vien-thong-nhat', 'ho-thien-quang', 'ham-kim-lien', 'ga-ha-noi'].includes(p.id));

/* ── the data ── */
{
  const bad = []; let n = 0; for (const f of ['thong-nhat', 'ga']) { const D = json(`./world/khu/${f}.json`); for (const [k, runs] of Object.entries(D.squares)) { n += runs.length; if (runs[0][0] > 1998 || runs[runs.length - 1][1] < 2019 || runs.some((r, i) => !(r[1] > r[0]) || (i && r[0] !== runs[i - 1][1]) || !r[2].length)) bad.push(f + ' ' + k); } }
  ok('every square of their ground has one state in every year, no gap and no two at once', !bad.length, bad.slice(0, 4).join(', ') || n + ' states');
  const next = m => { const [y, q] = m.split('-').map(Number); return !q ? String(y + 1) : q === 12 ? `${y + 1}-01` : `${y}-${String(q + 1).padStart(2, '0')}`; }, day = s => (s.length === 4 ? s + '-01' : s).slice(0, 7), holes = [];
  for (const p of PLACES) { const S = p.stages; if (S[0].from.slice(0, 4) !== '1998' || S[S.length - 1].to.slice(0, 4) !== '2018') holes.push(p.id); S.forEach((s, i) => { if (!(s.at >= s.from && s.at <= s.to + '~') || (i && day(s.from) !== day(next(S[i - 1].to)) && s.from !== '2006-07-05' && s.from !== '2009-06-16')) holes.push(p.id + ' ' + s.from); }); }
  ok('the atlas has their states from 1998 to 2018, one after the other, each with a day in it', PLACES.length === 4 && !holes.length, holes.join(', ') || PLACES.map(p => p.stages.length).join('+') + ' states');
  const K = json('./world/city/kit.json'), mods = new Set(K.mods.map(m => m.n)), trades = K.boards.any ? new Set(Object.keys(K.boards).concat(Object.keys(K.boards.of || {}))) : new Set(), lack = new Set(); for (const r of PHO) for (const s of r.slice(2)) for (const m of [s[3], s[4], s[5]].join('/').split(/[/,]/)) if (m && m !== '-' && !mods.has(m) && !mods.has(m.replace(/^\w+:/, ''))) lack.add(m);
  ok('every piece the houses across the street are made of is in the kit', !lack.size, [...lack].slice(0, 6).join(', ') || PHO.length + ' houses');
}

const browser = await launch(), open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: 'ha-noi', wait: false, ...more });
/** he stands there, on that day, and all that is near is up → what of it failed */
const stand = (page, x, z, a, day, hour) => page.evaluate(async ([x, z, a, day, hour]) => {
  const W = window.__world, nap = ms => new Promise(r => setTimeout(r, ms)), C = () => W.site('pho').city; document.documentElement.classList.remove('intro'); W.pause(true); if (day) W.setWhen(day); if (hour) W.setHour(hour); W.footTo(x, z, a, -4);
  const still = () => C() && C().settled(x, z, 420) && !C().stats.busy && !['thong-nhat', 'ga'].some(id => W.site(id) && W.site(id).waiting); for (let n = 0; n < 2400; n++) { W.step(0.03); await nap(10); if (n > 12 && still()) break; }
  const bad = []; for (const id of ['thong-nhat', 'ga']) { const q = W.site(id); if (!q || q.state === 'away' || q.state === undefined) continue; let done = false; q.settled().then(() => { done = true; }); for (let k = 0; k < 1500 && !done; k++) { W.step(0.02); await nap(10); } if (!done) bad.push(id + ' never stood'); for (const [k, e] of q.up) if (!e.object) bad.push(k); }
  for (let n = 0; n < 900; n++) { W.step(0.03); await nap(8); if (n > 4 && still()) break; } return bad;
}, [x, z, a, day || '', hour || '']);
/** he walks from point to point with the key held → where he got to, how high his feet stood */
const walk = async (page, pts) => (await page.evaluate(async pts => {
  const W = window.__world, k = W.walker(), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = [];
  for (const [x, z] of pts) { let d = 1e9, high = -9, still = 0, was = null; for (let n = 0; n < 3000; n++) { const p = k.at(); d = Math.hypot(x - p[0], z - p[2]); if (d < 0.6) break; if (was && Math.hypot(p[0] - was[0], p[2] - was[2]) < 0.004) { if (++still > 60) break; } else still = 0; was = [...p]; if (n % 6 === 0) { key('keyup'); k.setPose(p[0], p[1], p[2], Math.atan2(x - p[0], -(z - p[2])) * 180 / Math.PI, -5); key('keydown'); } W.step(0.05); high = Math.max(high, k.feet + 13.4); if (n % 80 === 0) await new Promise(r => setTimeout(r, 0)); } key('keyup'); W.step(0.02); out.push({ d: +d.toFixed(2), feet: +(k.feet + 13.4).toFixed(2), high: +high.toFixed(2) }); if (d > 0.8) break; }
  return out;
}, pts)).map((q, i) => ({ d: q.d, feet: +(q.feet - rise(...pts[i])).toFixed(2), high: +(q.high - rise(...pts[i])).toFixed(2) }));
const errors = logs => [...new Set(logs)].filter(l => !/DevTools|GPU stall|swiftshader/i.test(l)), spot = (p, s) => PLACES.find(q => q.id === p).spots.find(q => q.id === s).foot;

/* ── a wide screen ── */
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false, { query: '?at=2013-06-09T09:00&to=cong-vien-thong-nhat' }); await page.waitForFunction(() => window.__world && window.__world.kind === 'world', null, { timeout: 90000 });
  const f = spot('cong-vien-thong-nhat', 'cong-tran-nhan-tong'), lack = await stand(page, ...f); ok('it opens before the park\'s gate on foot, all of it standing', !lack.length && await page.evaluate(() => window.__world.mode() === 'foot' && window.__world.atlas().here === 'cong-vien-thong-nhat'), lack.join(', '));
  let w = await walk(page, [ax(-176, 0), ax(-155, 0), ax(-138, 7), ax(-29, 7), ax(-12, 14), ax(12, 14), ax(30, 7), ax(118, 7)]); ok('through the gate, down the axis, round the fountain to the shore', w.length === 8 && w.every(q => q.d < 0.7), JSON.stringify(w[w.length - 1]));
  const B = BRIDGES[1], on = t => [B.a[0] + (B.b[0] - B.a[0]) * t, B.a[1] + (B.b[1] - B.a[1]) * t]; await stand(page, ...spot('cong-vien-thong-nhat', 'cau-thong-nhat')); w = await walk(page, [on(-0.05), on(0.5), on(1.1)]); ok('over the bridge to the island', w.length === 3 && w.every(q => q.d < 0.7) && w[1].high > 1.2 && w[2].feet < 0.4, w.map(q => q.feet).join(' '));

  const said = {}; for (const [n, x, z] of [['a', 3440.3, 128.7], ['b', 3500, 690], ['c', 3387.6, 404.4]]) { await stand(page, x, z, 0); said[n] = await page.evaluate(async () => { for (let i = 0; i < 60; i++) { window.__world.step(0.05); await new Promise(r => setTimeout(r, 8)); } return document.getElementById('street').textContent + '/' + window.__world.site('pho').city.nameAt(window.__world.foot().x, window.__world.foot().z); }); } ok('by each lake he is told where he is, in the street before the gate the street\'s name', said.a === 'Hồ Thiền Quang/Hồ Thiền Quang' && said.b === 'Công viên Thống Nhất/Công viên Thống Nhất' && said.c === 'Phố Trần Nhân Tông/Phố Trần Nhân Tông', Object.values(said).join(' · '));

  /* the station */
  await stand(page, ...spot('ga-ha-noi', 'truoc-cua')); w = await walk(page, [P(0, 14), P(0, 4), P(0, -8)]); ok('from the station\'s yard through the doors into the hall', w.length === 3 && w.every(q => q.d < 0.7) && Math.abs(w[2].feet - FLOOR) < 0.06, w.map(q => q.feet).join(' '));
  const deck = async day => { await stand(page, ...P(20, -44), 154, day); return +(await page.evaluate(() => window.__world.walker().feet + 13.4) - rise(...P(20, -44))).toFixed(2); }, low = await deck('2013-06-09'), high = await deck('2016-06-15'); ok('the platforms were raised in the autumn of 2014', high - low > 0.45, `${low} m, then ${high} m`);

  /* what was not there yet */
  const seen = {}; for (const day of ['2001-06-15', '2006-10-15', '2013-06-09', '2017-07-28', '2018-06-15']) {
    await stand(page, 3862, 1016, 160, day); seen[day] = await page.evaluate(([M]) => { const W = window.__world, C = W.site('pho').city, q = W.site('thong-nhat'), l = []; for (let i = 0; i + 3 < M.length; i += 2) for (let k = 0; k < 4; k++) l.push(C.walk.free(M[i] + (M[i + 2] - M[i]) * k / 4, M[i + 1] + (M[i + 3] - M[i + 1]) * k / 4) ? 1 : 0); return { free: Math.round(100 * l.reduce((a, b) => a + b, 0) / l.length), tower: q.up.has('thap') ? 2 : q.up.has('thap-1') ? 1 : 0, dip: !!C.dip, works: q.up.has('cong-truong-ndc'), wall: q.up.has('tuong-nha'), line: q.up.has('vach-ndc'), name: document.getElementById('street').textContent }; }, [json('./world/khu/thong-nhat.json').lines.truc]);
  }
  const s = Object.values(seen); ok('the television tower comes in 2002 and is whole in 2006', s.map(q => q.tower).join() === '0,2,2,2,2', s.map(q => q.tower).join());
  ok('the road dives at Kim Liên once the tunnel is open, not before', s.map(q => +q.dip).join() === '0,0,1,1,1' && WORKS < TUNNEL, s.map(q => +q.dip).join());
  ok('below Phố Vân Hồ 3 lies the park up to the houses until 2017, then the works, then the street', s.map(q => +q.wall).join() === '1,1,1,1,0' && s.map(q => +q.works).join() === '0,0,0,1,0' && s.map(q => +q.line).join() === '0,0,0,0,1' && s.every((q, i) => (i === 3 ? q.free < 15 : q.free > 70)) && CUT < OPEN, s.map(q => q.free + '%').join(' ') + ' of its middle free to walk');
  ok('the street there has its name from the day it was a street', /^Phố Nguyễn Đình Chiểu/.test(seen['2018-06-15'].name) && !/^Phố Nguyễn Đình Chiểu/.test(seen['2013-06-09'].name), `${seen['2013-06-09'].name} → ${seen['2018-06-15'].name}`);
  const gone = await page.evaluate(async F => { const C = window.__world.site('pho').city, by = new Map(); for (const [x, z] of F) { const k = Math.floor(x / 100) + '_' + Math.floor(z / 100); if (!by.has(k)) by.set(k, []); by.get(k).push([x, z]); } const out = []; for (const [k, l] of by) { const [i, j] = k.split('_').map(Number), H = await C.ask({ do: 'houses', x: i * 100 + 50, z: j * 100 + 50, r: 95 }), M = H.map(h => { let a = 0, b = 0; const m = h.ring.length / 2; for (let q = 0; q < m; q++) { a += h.ring[2 * q]; b += h.ring[2 * q + 1]; } return [a / m, b / m]; }); for (const [x, z] of l) if (!M.some(m => Math.hypot(m[0] - x, m[1] - z) < 0.75)) out.push([x, z]); } return out; }, PHO.map(r => [r[0], r[1]])); ok('every house of khu/pho.js is found among the city\'s', !gone.length, gone.length ? `${gone.length} not: ${JSON.stringify(gone.slice(0, 4))}` : PHO.length + ' houses');

  /* what a frame costs, at every standing place, all round (a pixel of each is read back, so that it is drawn before the next is asked for: without a graphics card a hundred of them waited in line and kept the telephone's page below from coming up in its time) */
  let worst = { calls: 0, tris: 0, at: '' }; const up = []; for (const day of ['1998-06-15', '2018-06-15']) for (const p of PLACES) for (const q of p.spots) { up.push(...await stand(page, ...q.foot, day)); for (const a of [0, 90, 180, 270]) { const i = await page.evaluate(([x, z, h]) => { const W = window.__world; W.footTo(x, z, h, -4); for (let i = 0; i < 5; i++) W.step(0.05); W.renderOnce(); const g = document.querySelector('canvas').getContext('webgl2'); g.readPixels(0, 0, 1, 1, g.RGBA, g.UNSIGNED_BYTE, new Uint8Array(4)); return W.info(); }, [q.foot[0], q.foot[1], q.foot[2] + a]); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${p.id}/${q.id} ${day}` }; worst.tris = Math.max(worst.tris, i.tris); } }
  ok('a frame costs what it may, at every standing place and in every year', worst.calls <= CEIL.wide.calls && worst.tris <= CEIL.wide.tris, `${worst.calls} calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles`); ok('and all that belongs there stood', !up.length, [...new Set(up)].join(', '));
  const bad = errors(logs); ok('nothing went wrong on the page', !bad.length, bad.slice(0, 3).join(' | ').slice(0, 300)); await page.close();
}
/* ── a telephone ── */
{
  const { page, logs } = await open({ width: 390, height: 844 }, true, { query: '?at=2018-06-15T09:00&to=ga-ha-noi' }); await page.waitForFunction(() => window.__world && window.__world.kind === 'world', null, { timeout: 90000 }); let worst = { calls: 0, tris: 0 };
  for (const [p, s] of [['ga-ha-noi', 'truoc-cua'], ['ga-ha-noi', 'san-ga-1'], ['cong-vien-thong-nhat', 'dai-phun-nuoc'], ['cong-vien-thong-nhat', 'cuoi-nguyen-dinh-chieu'], ['ham-kim-lien', 'mieng-ham'], ['ho-thien-quang', 'bo-nguyen-du']]) { await stand(page, ...spot(p, s)); const i = await page.evaluate(() => { const W = window.__world; W.renderOnce(); return W.info(); }); worst = { calls: Math.max(worst.calls, i.calls), tris: Math.max(worst.tris, i.tris) }; }
  const bad = errors(logs); ok('on a telephone too, for less', worst.calls <= CEIL.phone.calls && worst.tris <= CEIL.phone.tris && !bad.length, `${worst.calls} calls, ${Math.round(worst.tris / 1000)}k triangles ${bad.slice(0, 2).join(' | ')}`); await page.close();
}
await browser.close(); console.log(`${results.filter(Boolean).length}/${results.length}`); process.exit(results.every(Boolean) ? 0 : 1);
