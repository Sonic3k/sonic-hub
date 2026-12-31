// The streets of Hà Nội round the estate: opens the region's page the way a visitor would and checks that they hold — the squares and the
// kit are there and not too heavy, the streets stand round the estate and its own filling goes, he walks out of the estate and on down
// Phố Vạn Bảo without a step or a gap, goes fast, is set down far off at a place of the atlas, the Lotte stands on its plot as it stood in
// each year, what a frame costs on a street, a telephone.
// Run from the module's folder after a build: node places/ha-noi/checks-streets.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import fs from 'fs';
import zlib from 'zlib';

const here = f => new URL(f, import.meta.url), CITY = './world/city/', rd = f => JSON.parse(fs.readFileSync(here(f))), GROUND = -13.4;
const CEIL = { calls: 340, tris: 1.28e6, kit: 9.3e6, all: 18.7e6, block: 1.2e5 }, SMALL = { calls: 230, tris: 8e5 };      // (what a frame on a street may cost, on a wide screen and on a telephone, both at the mouth of alley 34, where most is to be seen, and where since 30/12/2026 every roadway has its walk and its kerb, 27,000 triangles more, and since the day after the ground follows its heights, cut into smaller pieces for it, some 100,000 more; what the kit, the whole city and one file of squares may weigh on their way to him, where all that is written in letters travels packed (Caddyfile: gzip): the kit has in it what is written down of the streets read off pictures, some ten kilobytes a long street, a kind of tree of some fifty each with its shapes, the four old sấu of Phan Đình Phùng two hundred, the galleried blocks of the khu Giảng Võ a hundred, and since 31/12/2026 how high the ground lies in Ba Đình and Hoàn Kiếm eight hundred, and the dyke road by the Red River, Yên Phụ and Bưởi a hundred more)
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const ATLAS = rd('../../atlas/atlas.json'), PLACES = ATLAS.places.filter(p => p.region === 'ha-noi' && p.id !== 'van-bao-507');

/* ── the data ── */
{
  const size = f => { try { return f.endsWith('.json') ? zlib.gzipSync(fs.readFileSync(here(CITY + f))).length : fs.statSync(here(CITY + f)).size; } catch { return 0; } }, idx = rd(CITY + 'index.json'), files = idx.blocks.map(b => `sq/${b}.bin`), sum = files.reduce((a, f) => a + size(f), 0);
  ok('the squares of the whole map are there', idx.squares.length > 3800 && files.every(f => size(f) > 60), `${idx.squares.length} squares in ${files.length} files, ${(sum / 1e6).toFixed(1)} MB`);
  ok('no file of squares is too heavy to come in while he walks', Math.max(...files.map(size)) < CEIL.block, `the heaviest ${Math.round(Math.max(...files.map(size)) / 1e3)} kB`);
  const kit = fs.readdirSync(here(CITY)).filter(f => /\.(webp|bin|json)$/.test(f) && f !== 'index.json'); ok('the kit, the trees and the pictures are there', ['kit.json', 'kit.bin', 'kit.webp', 'ground.webp', 'boards.webp', 'trees.bin', 'trees.webp', 'far.bin', 'names.json', 'street.bin', 'street-kit.bin', 'traffic.bin', 'drawn.json'].every(f => size(f) > 300), `${kit.length} files, ${(kit.reduce((a, f) => a + size(f), 0) / 1e6).toFixed(1)} MB`);
  { const t = JSON.parse(fs.readFileSync(here(CITY + 'trees.json'))), b = zlib.gunzipSync(fs.readFileSync(here(CITY + 'trees.bin'))), h = JSON.parse(b.subarray(8, 8 + b.readUInt32LE(4)).toString()).at, last = t.trees[t.trees.length - 1].at, [W, H] = t.size;      // (one after the other in the file; no picture over another's edge)
    const kinds = [...new Set(t.trees.map(q => q.k))], drawn = Object.values(JSON.parse(fs.readFileSync(here(CITY + 'drawn.json'))).sq).flatMap(q => (q.trees || []).map(r => r[2]));
    ok('every kind of tree has its shapes, each its picture from the side and its light; those the streets were given by hand are of these kinds', kinds.every((k, i) => k === i) && drawn.length > 500 && drawn.every(k => kinds.includes(k)) && t.trees.every((q, i) => (!i || q.k >= t.trees[i - 1].k) && q.pic[0] >= 0 && q.pic[1] >= 0 && q.pic[0] + q.pic[2] <= W && q.pic[1] + q.pic[3] <= H && q.at[1] > 200 && q.at[3] % 3 === 0 && q.at[4] <= q.at[3]) && h.pos[1] === 3 * (last[0] + last[1]) && h.vis[1] === 4 * (last[0] + last[1]) && h.idx[1] === last[2] + last[3] && h.lay[1] === 10 * t.trees[t.trees.length - 1].cards.reduce((a, b) => a + b) && t.sky.length === 4 && size('trees-side.webp') > 300 && size('trees-leaves.webp') > 300, `${kinds.length} kinds, ${t.trees.length} shapes, ${Math.max(...t.trees.map(q => q.at[3] / 3 + 2 * q.cards[1]))} triangles at most`); }
  ok('they are not too heavy', kit.reduce((a, f) => a + size(f), 0) < CEIL.kit && kit.reduce((a, f) => a + size(f), 0) + sum < CEIL.all);
  const bad = PLACES.filter(p => !p.address || !(p.spots || []).length || p.spots.some(s => !(s.foot.length === 3 || (s.foot.length === 4 && s.foot[3] > -13.4)) || !s.src)); ok('every place of the city says where it is and where one stands before it', bad.length === 0, bad.map(p => p.id).join(', ') || `${PLACES.length} places`);
}

const browser = await launch();
/** stands somewhere (y: on which floor, where it is not the ground's) and waits for the streets round it, their near shapes and their trees */
/* (not while a building near him is still on its way either: the ground before its door is not free till then. Then breath after breath till nothing more comes or goes: in them what stood near the place he was taken from is put away, or its shapes are counted here: 344 calls and 1,302,000 triangles for 161 and 830,000 on Hàng Khay, come from Lê Thái Tổ on a machine with other work) */
const stand = (page, x, z, a, y = null, r = 300) => page.evaluate(async ([x, z, a, y, r]) => {
  const W = window.__world, S = W.site('pho'), t = performance.now(); W.footTo(x, z, a, 2, y ?? undefined); let n = 0;
  for (; n < 3000; n++) { W.step(0.03); const C = S.city; if (C && n > 8 && C.settled(x, z, r) && C.things.length > 1 && !W.sites().some(q => q.live && q.live.state === 'coming') && ![...C.tiles.values()].some(T => [...T.cells.values()].some(c => !c.mesh && !c.none))) break; await new Promise(q => setTimeout(q, 10)); }
  const seen = () => { let k = 0; W.stage().scene.traverseVisible(o => { if (o.isMesh) k++; }); return k; };
  for (let i = 0, was = -1, same = 0; i < 25 && same < 3; i++) { for (let k = 0; k < 4; k++) W.step(0.1); await new Promise(q => setTimeout(q, 40)); const k = seen(); same = k === was ? same + 1 : 0; was = k; } W.renderOnce(); const f = W.foot(); return { ms: Math.round(performance.now() - t), n, f, feet: f.level, info: W.info(), free: W.zoneFree ? W.zoneFree(f.x, f.z) : null, name: document.getElementById('street').textContent };
}, [x, z, a, y, r]);

/* ── a wide screen ── */
{
  const { page, logs } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'ha-noi' });
  const s = await page.evaluate(async () => {
    const W = window.__world, L = W.site('van-bao'), S = W.site('pho'); document.documentElement.classList.remove('intro'); await L.round.ready('home', 'lower');
    for (let n = 0; n < 3000 && !(S.city && S.city.settled(0, 0, 240)); n++) { W.step(0.03); await new Promise(q => setTimeout(q, 10)); } for (let i = 0; i < 5; i++) { W.step(0.05); await new Promise(q => setTimeout(q, 5)); }
    const ring = []; L.round.sets.get('far').g.group.traverse(o => { if (o.name === 'ring') ring.push(o.visible); }); return { mode: W.mode(), squares: S.city.stats.squares, ring };
  });
  ok('from his gallery the city stands round the estate, and what only filled the view is gone', s.mode === 'foot' && s.squares > 3 && s.ring.length > 0 && s.ring.every(v => !v), JSON.stringify(s));

  /* the Lotte on its plot, and in other years */
  const lotte = await page.evaluate(async () => {
    const W = window.__world, B = W.site('lotte'), C = W.site('pho').city; for (let n = 0; n < 1500 && B.state !== 'here'; n++) { W.step(0.03); await new Promise(q => setTimeout(q, 10)); }
    const shown = () => B.object.children.filter(g => g.visible).map(g => g.name).join(), was = W.year(), at = {}; for (const y of [2009, 2012, 2013]) { W.setYear(y); W.step(0.05); at[y] = shown(); } W.setYear(was); W.step(0.05);
    const estates = []; W.site('van-bao').round.sets.get('far').g.group.traverse(o => { if (o.name === 'lotte') estates.push(o.visible); }); const inside = (await C.ask({ do: 'houses', x: -296, z: 441, r: 6 })).length; return { state: B.state, at, estates, inside };
  });
  ok('the Lotte stands on its plot alone, unfinished in 2013, lower in 2012, not yet there in 2009', lotte.state === 'here' && lotte.at[2013] === '2013' && lotte.at[2012] === '2012' && lotte.at[2009] === '' && lotte.estates.every(v => !v) && lotte.inside === 0, JSON.stringify(lotte));

  /* out of the estate and on down the street */
  const walk = await page.evaluate(async () => {
    const W = window.__world, k = W.walker(), C = W.site('pho').city, pts = []; W.footTo(28.2, 20, 180, -4);
    for (const T of C.tiles.values()) for (const [, , nm, p] of T.ways || []) if (/Vạn Bảo/.test(nm) && !/^Ng/.test(nm)) for (let i = 0; i + 1 < p.length; i += 2) pts.push([p[i] + T.i * 200, p[i + 1] + T.j * 200]);
    const way = pts.filter(p => p[1] > 34 && p[1] < 190).sort((a, b) => a[1] - b[1]), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), feet = [], names = new Set(); let last = null;
    for (const [x, z] of way) { let d = 1e9; for (let n = 0; n < 900; n++) { const q = k.at(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.5) break; if (n % 8 === 0) { key('keyup'); k.setPose(q[0], q[1], q[2], Math.atan2(x - q[0], -(z - q[2])) * 180 / Math.PI, -4); key('keydown'); } W.step(0.03); feet.push(k.feet); if (n % 40 === 0) { names.add(document.getElementById('street').textContent); await new Promise(r => setTimeout(r, 0)); } } key('keyup'); last = [+k.at()[0].toFixed(1), +k.at()[2].toFixed(1), +d.toFixed(2)]; if (d > 1) break; }
    let step = 0; for (let i = 1; i < feet.length; i++) step = Math.max(step, Math.abs(feet[i] - feet[i - 1])); return { to: way.length && way[way.length - 1].map(v => +v.toFixed(1)), last, low: Math.min(...feet), high: Math.max(...feet), step, names: [...names] };
  });
  ok('he walks out of the estate and on down Phố Vạn Bảo, which falls a metre and more toward Vạn Phúc: no step in the ground, nothing in the way', walk.last && walk.last[2] < 1 && walk.last[1] > 150 && walk.low >= GROUND - 2 && walk.low <= GROUND - 0.8 && walk.high <= GROUND + 0.2 && walk.step < 0.2 && walk.names.some(n => /Vạn Bảo/.test(n)), JSON.stringify(walk));

  /* fast */
  const ride = await page.evaluate(async () => {
    const W = window.__world, k = W.walker(), a = k.at(), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), b = document.getElementById('f-ride'); W.step(0.05); const label = b.hidden ? null : b.textContent; b.click(); const q = k.at(), C = W.site('pho').city; let best = null, bd = 1e9;
    for (const T of C.tiles.values()) for (const [, , , p] of T.ways || []) for (let i = 0; i + 3 < p.length; i += 2) { const x = p[i] + T.i * 200, z = p[i + 1] + T.j * 200, d = Math.hypot(x - q[0], z - q[2]), l = Math.hypot(p[i + 2] - p[i], p[i + 3] - p[i + 1]); if (l > 12 && d < bd) { bd = d; best = Math.atan2(p[i + 2] - p[i], -(p[i + 3] - p[i + 1])) * 180 / Math.PI; } }
    k.setPose(q[0], q[1], q[2], best, -2); key('keydown'); let v = 0, was = k.at(); for (let n = 0; n < 60; n++) { W.step(0.05); const p = k.at(); v = Math.max(v, Math.hypot(p[0] - was[0], p[2] - was[2]) / 0.05); was = p; } key('keyup'); const on = b.textContent; b.click(); W.step(0.05); return { label, on, v: +v.toFixed(1), back: b.textContent, a };
  });
  ok('on the street he may go fast and be on foot again', ride.label === 'Đi nhanh' && ride.on === 'Đi bộ' && ride.v > 6 && ride.v < 12.5 && ride.back === 'Đi nhanh', JSON.stringify(ride));

  /* the places of the atlas: a spot of each on ground he may walk, on the floor it names (one that was there in other years only: checks-years.mjs) */
  const spots = PLACES.flatMap(p => p.spots.filter(q => !q.from).map(q => ({ id: p.id + '/' + q.id, foot: q.foot }))), off = []; let worst = { calls: 0, tris: 0, at: '' }, slow = 0;
  for (const q of spots) { const r = await stand(page, ...q.foot); slow = Math.max(slow, r.ms); if (!r.f || !r.f.zone || Math.hypot(r.f.x - q.foot[0], r.f.z - q.foot[1]) > 3 || Math.abs(r.feet - (q.foot[3] ?? GROUND)) > (q.foot[3] == null ? 2 : 0.6)) off.push(q.id + ' ' + JSON.stringify(r.f && [r.f.x.toFixed(1), r.f.z.toFixed(1), r.feet.toFixed(2), !!r.f.zone])); if (r.info.calls > worst.calls) worst = { ...worst, calls: r.info.calls, by: q.id }; if (r.info.tris > worst.tris) worst = { ...worst, tris: r.info.tris, at: q.id }; }
  ok('every place of the city has him stand on its street', off.length === 0, off.join('; ') || `${spots.length} spots, the slowest there in ${(slow / 1000).toFixed(1)} s`);
  ok('a frame on a street costs what it may', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, `${worst.calls} calls (${worst.by}), ${Math.round(worst.tris / 1000)}k triangles (${worst.at})`);
  /* the four streets that were read off photographs stand as they did in the year that is shown (data/city/drawn): how high what stands on a plot is, year by year; and the citadel's north gate, whose pavilion is not there in 2000 */
  const near = PLACES.find(p => p.id === 'pho-phan-dinh-phung').spots.find(q => q.id === 'cong-cua-bac').foot; await stand(page, ...near);
  const then = await page.evaluate(async () => {
    const W = window.__world, was = W.when(), C = W.site('pho').city, G = W.site('cua-bac'), PLOTS = [[2045.8, -1788], [1919.1, -2277.8], [1874.8, -1376.2], [1585.6, -1818.5]], out = {}; for (let n = 0; n < 900 && G.state !== 'here'; n++) { W.step(0.03); await new Promise(r => setTimeout(r, 10)); }
    for (const y of [2000, 2004, 2010, 2013, 2017, 2018]) { W.setYear(y); W.step(0.05); const h = [], n_ = y < 2001 ? 1 : 2; for (const [x, z] of PLOTS) h.push(Math.max(0, ...(await C.ask({ do: 'houses', x, z, r: 0.5 })).filter(q => q.d === 0).map(q => q.h))); for (let n = 0; n < 900 && G.sets.size !== n_; n++) { W.step(0.03); await new Promise(r => setTimeout(r, 10)); } out[y] = { h, gate: G.sets.size, year: +C.day.slice(0, 4) }; } W.setWhen(was); return out;
  });
  { const want = { 2000: [5, 0, 4.6, 8], 2004: [5, 0, 0, 8], 2010: [0, 15, 3.2, 8], 2013: [33, 147, 3.2, 0], 2017: [33, 147, 3.2, 44], 2018: [33, 147, 3.2, 44] };
    ok('four plots of the streets read off photographs hold in each year what stood there: a long low house, a site, an office; a switchyard, a tower; the dig before and under its roof; number 105A', Object.entries(want).every(([y, h]) => then[y].year === +y && h.every((v, i) => Math.abs(v - then[y].h[i]) < 0.06)), JSON.stringify(then));
    ok('the pavilion on the north gate is not there in 2000 and is from 2004 on', then[2000].gate === 1 && then[2004].gate === 2 && then[2017].gate === 2); }

  /* the traffic at the big crossing: many of them, clear of one another and of him in the roadway, none through a red light, none stuck for good */
  const road = await page.evaluate(async () => {
    const W = window.__world, C = W.site('pho').city, D = C.things.find(t => t.driving).driving, S = C.things.find(t => t.ahead), at = [170.5, 372]; W.footTo(at[0], at[1], 60, -4); for (let n = 0; n < 1500 && !C.settled(at[0], at[1], 260); n++) { W.step(0.03); await new Promise(r => setTimeout(r, 10)); }
    const me = W.foot(), went = new Map(); let met = 9, near = 9, ran = 0, still = 0, most = 0, seen = 0, clash = 0; const side = i => { const h = Math.atan2(D.HX[i], -D.HZ[i]) * 180 / Math.PI, a = S.ahead(D.X[i], D.Z[i], h); return a && a.d < 12 ? a : null; }, last = new Map();
    for (let n = 0; n < 1600; n++) {
      W.step(0.05); if (n % 100 === 0) await new Promise(r => setTimeout(r, 0)); if (n < 300) continue; const L = []; for (let i = 0; i < D.on.length; i++) if (D.on[i] && Math.hypot(D.X[i] - me.x, D.Z[i] - me.z) < 90) L.push(i); most = Math.max(most, L.length);
      for (const i of L) { const dx = me.x - D.X[i], dz = me.z - D.Z[i]; near = Math.min(near, Math.hypot(Math.max(Math.abs(dx * D.HX[i] + dz * D.HZ[i]) - D.PL[i], 0), Math.max(Math.abs(dz * D.HX[i] - dx * D.HZ[i]) - D.PW[i], 0))); if (D.THRU[i] > 0) went.set(i, n); if (n % 20 === 0) { seen++; for (const j of L) if (j > i && !(n - went.get(i) < 100) && !(n - went.get(j) < 100)) { const g = D.apart(i, j); met = Math.min(met, g); if (g < -0.1) clash += 2; } } }      // (but those who have stood for half a minute and go through the others)
      if (n % 4 === 0) for (const i of L) { const a = side(i), b = last.get(i); if (b && b.state === 'red' && b.d < 1.2 && b.d > 0.2 && D.V[i] > 3 && !a) ran++; last.set(i, a); }
      if (n === 1599) for (const i of L) if (D.STOOD[i] > 60) still++;                                        // (no red light lasts that long)
    } return { most, met: +met.toFixed(2), clash: +(clash / seen).toFixed(4), near: +near.toFixed(2), ran, still };
  });
  ok('the traffic at Kim Mã: many, clear of one another (now and then two touch where they wait at the corner: not one in two hundred) and of him, next to none through a red light, next to none stuck', road.most > 60 && road.clash < 0.005 && road.near > 0.15 && road.ran <= 3 && road.still <= 6, JSON.stringify(road));
  const rode = await page.evaluate(async () => {
    const W = window.__world, was = W.when(), D = W.site('pho').city.things.find(t => t.driving).driving, out = {};
    for (const y of [2001, 2013, 2001, 2013, 2001, 2013]) { W.setYear(y); for (let n = 0; n < 160; n++) { W.step(0.05); if (n % 10 === 0) await new Promise(r => setTimeout(r, 0)); } const c = out[y] = out[y] || [0, 0, 0, 0]; for (let i = 0; i < D.on.length; i++) if (D.on[i]) c[D.sort[i]]++; } W.setWhen(was); return out;
  });
  { const part = (q, k) => q[k] / (q[0] + q[1] + q[2] + q[3]); ok('a third or more of those on the road ride a bicycle in 2001, next to nobody in 2013, and fewer sit in a car', part(rode[2001], 1) > 0.28 && part(rode[2013], 1) < 0.1 && part(rode[2001], 2) < part(rode[2013], 2), JSON.stringify(rode)); }      // (their shares, over three throws of the dice: in one of them some twenty cars stand for a year, and the years' order is chance)
  const kept = await page.evaluate(() => { const C = window.__world.site('pho').city; return { squares: C.stats.squares, near: C.stats.near }; });
  ok('what lies behind him is given back', kept.squares < 75 && kept.near < 90, JSON.stringify(kept));
  ok('no error on the page', logs.filter(l => !/GPU stall/.test(l)).length === 0, logs.filter(l => !/GPU stall/.test(l)).slice(0, 3).join(' | '));
  await page.close();
}

/* ── a telephone, set down at a place by its address ── */
{
  const p = PLACES[0], { page, logs } = await openPage(browser, { width: 390, height: 844, dpr: 2, mobile: true, place: 'ha-noi', query: p ? `?to=${p.id}` : '' });
  const f = p ? p.spots[0].foot : [159.9, 298, 327], r = await stand(page, ...f);
  ok('a telephone opens on the street of the place in its address', r.f && r.f.zone && Math.hypot(r.f.x - f[0], r.f.z - f[1]) < 3, `${p ? p.id : ''} ${r.name}`);
  ok('a frame costs a telephone what it may', r.info.calls <= SMALL.calls && r.info.tris <= SMALL.tris, `${r.info.calls} calls, ${Math.round(r.info.tris / 1000)}k triangles`);
  /* any street by its name, typed in haste; and every place of the city on the list at that date */
  const found = await page.evaluate(async () => {
    const say = s => [...document.querySelectorAll('button')].find(b => s.test(b.textContent)), W = window.__world; say(/Đi đâu/).click(); await new Promise(r => setTimeout(r, 300)); const rows = document.querySelectorAll('.go-row [data-do="now"]').length, later = !!document.querySelector('.go-div');
    const q = document.getElementById('go-q'); q.value = 'hang da'; q.dispatchEvent(new Event('input', { bubbles: true })); for (let i = 0; i < 100 && !document.querySelector('#go-found [data-do="street"]'); i++) await new Promise(r => setTimeout(r, 100));
    const first = document.querySelector('#go-found .go-name'); const name = first && first.textContent; const b = document.querySelector('#go-found [data-do="street"]'); if (b) b.click(); for (let n = 0; n < 1500; n++) { W.step(0.03); if (/Hàng Da/.test(document.getElementById('street').textContent) && W.site('pho').city.settled(W.foot().x, W.foot().z, 120)) break; await new Promise(r => setTimeout(r, 10)); }
    return { rows, later, name, at: document.getElementById('street').textContent, zone: W.foot() && W.foot().zone };
  });
  ok('a street is found by its name without its tones, and he stands in it; the list has every place at any date', found.rows >= PLACES.length - 1 && !found.later && /Hàng Da/.test(found.name || '') && /Hàng Da/.test(found.at) && !!found.zone, JSON.stringify(found));
  ok('no error on the telephone', logs.filter(l => !/GPU stall/.test(l)).length === 0, logs.filter(l => !/GPU stall/.test(l)).slice(0, 3).join(' | ')); await page.close();
}
await browser.close();
console.log(results.every(Boolean) ? `all ${results.length} hold` : `${results.filter(v => !v).length} of ${results.length} FAIL`); process.exit(results.every(Boolean) ? 0 : 1);
