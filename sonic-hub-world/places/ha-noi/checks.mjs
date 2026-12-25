// The estate at 32 Vạn Bảo: opens its page the way a visitor would and checks that it holds — the sets are there for every
// hour and not too heavy, every spot of the atlas stands on ground he may walk, he can walk from 507's gate down five
// storeys into the yard and out to the street, the gate leads into the flat and back out (walked at, not only touched),
// the flat borrows what the world already holds, what a frame costs, the year's tower, a telephone.
// Run from the module's folder after a build: node places/ha-noi/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import { inPiece } from '../../engine/nav.js';
import fs from 'fs';
import zlib from 'zlib';

const here = f => new URL(f, import.meta.url), rd = f => JSON.parse(fs.readFileSync(here(f)));
const ATLAS = rd('../../atlas/atlas.json'), { AREA, floor, GROUND, FRONT, KERB } = await import('./walk.js'), meta = (await import('./meta.js')).default;
const CEIL = { calls: 280, tris: 1.12e6, first: 5.6e6 };                              // (what a frame may cost, the city round it, whose nearest streets have every pole, cable and shop of their own; what the first two sets with one hour's light may weigh)
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const inArea = (x, z) => AREA.some(a => inPiece(a, x, z)), P = ATLAS.places.find(p => p.id === 'van-bao-507'), I = P.inside[0];

/* ── the data ── */
{
  const size = f => { try { return fs.statSync(here('./world/' + f)).size; } catch { return 0; } }, SETS = ['far', 'pho', 'fifth', 'home', 'lower', 'xe'], need = SETS.flatMap(n => [`${n}.glow`, ...meta.hours.flatMap(h => [`${n}-${h.id}.glow`, `${n === 'pho' ? 'far' : n}-${h.id}.webp`])]);      // (the street's light lies on the page of `far`)
  ok('every set has its shapes and its light for every hour', need.every(f => size(f) > 300), need.filter(f => size(f) <= 300).join(', ') || need.length + ' files');
  const head = f => { const b = zlib.gunzipSync(fs.readFileSync(here('./world/' + f))); return JSON.parse(b.subarray(8, 8 + b.readUInt32LE(4)).toString()); };
  const pics = new Set(SETS.flatMap(n => head(n + '.glow').mats.flatMap(m => [m.map, m.nmap, m.rmap, m.emap]).filter(Boolean)));
  ok('every picture the sets wear is there', [...pics].every(p => size(p + '.webp') > 0), [...pics].filter(p => !size(p + '.webp')).join(', ') || pics.size + ' pictures');
  const first = Math.max(...meta.hours.map(h => ['far', 'fifth'].reduce((a, n) => a + size(`${n}.glow`) + size(`${n}-${h.id}.glow`) + size(`${n}-${h.id}.webp`), 0)));
  ok('what is fetched before he may start is not too heavy', first < CEIL.first, (first / 1e6).toFixed(2) + ' MB');
  for (const h of meta.hours) { const e = head(`fifth-${h.id}.glow`); ok(`the eye at ${h.id}: every stretch of the way has its box and four winds`, e.eye && e.box && Object.keys(e.eye).every(k => e.box[k] && e.eye[k].length === 4 && e.eye[k].every(v => v > 0))); }
  const idx = rd('./world/index.json'), routes = rd('./world/routes.json'); ok('no tiles and no routes: a world walked on foot', idx.tiles.length === 0 && routes.length === 0);
  const off = P.spots.filter(s => !inArea(s.foot[0], s.foot[1])); ok('every spot of the atlas stands on ground he may walk', P.spots.length >= 4 && off.length === 0, off.map(s => s.id).join(', ') || P.spots.map(s => s.id).join(', '));
  ok('507\'s way out is on the fifth floor\'s gallery, clear of the strip that leads in', inArea(I.out[0], I.out[1]) && Math.abs(floor(I.out[0], I.out[1], 0)) < 0.01 && !(I.out[1] > I.gate[1] && I.out[1] < I.gate[3]));
  ok('five storeys of 3.2 m, the yard 0.6 below the first', [0, -3.2, -6.4, -9.6, -12.8].every(y => floor(0.7, -7, y) === y) && floor(-6.5, 3, -13.4) === GROUND && Math.abs(GROUND + 13.4) < 1e-9);
}

const browser = await launch();
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: 'ha-noi', ...more });
/** walks there in a straight line with the key held; gives back where he ends and how long it took */
const walkTo = (page, pts) => page.evaluate(async pts => {
  const W = window.__world, k = W.walker(), key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = [];
  for (const [x, z] of pts) {
    let n = 0, d = 1e9; const p = k.at(); k.setPose(p[0], p[1], p[2], Math.atan2(x - p[0], -(z - p[2])) * 180 / Math.PI, -6); key('keydown');
    for (; n < 900; n++) { const q = k.at(); d = Math.hypot(x - q[0], z - q[2]); if (d < 0.12 || W.mode() !== 'foot') break; if (n % 8 === 0) { key('keyup'); k.setPose(q[0], q[1], q[2], Math.atan2(x - q[0], -(z - q[2])) * 180 / Math.PI, -6); key('keydown'); } W.step(0.03); if (n % 60 === 0) await new Promise(r => setTimeout(r, 0)); }
    key('keyup'); W.step(0.02); const q = k.at(); out.push({ to: [x, z], d: +d.toFixed(2), feet: +k.feet.toFixed(2), eye: +(q[1] - k.feet).toFixed(2), s: +(n * 0.03).toFixed(1) }); if (d > 0.6 && W.mode() === 'foot') break;
  }
  return out;
}, pts);

/* ── a wide screen ── */
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  const s = await page.evaluate(() => { const W = window.__world, L = W.site('van-bao'); document.documentElement.classList.remove('intro'); return { mode: W.mode(), here: W.atlas().here, year: W.year(), car: W.myCar().visible, f: W.foot(), sets: [...L.round.sets.values()].map(q => [q.name, q.g.group.visible]) }; });
  ok('it opens on foot on the fifth floor\'s gallery, in 2013, the first two sets standing', s.mode === 'foot' && s.here === 'van-bao-507' && s.year === 2013 && !s.car && s.f.walk && Math.abs(s.f.feet) < 0.01 && ['fifth', 'far'].every(n => (s.sets.find(q => q[0] === n) || [])[1]), JSON.stringify(s.sets));
  await page.evaluate(async () => { const L = window.__world.site('van-bao'); window.__world.step(0.03); await L.round.ready('pho', 'home', 'lower'); });

  /* what a frame costs, at every spot and hour */
  let worst = { calls: 0, tris: 0, at: '' };
  for (const h of meta.hours) {
    await page.evaluate(async id => { const W = window.__world; W.setHour(id); await Promise.all([...W.site('van-bao').round.sets.values()].map(q => q.g.settled())); }, h.id);
    for (const sp of P.spots) { const i = await page.evaluate(f => { const W = window.__world; W.footTo(f[0], f[1], f[2], -6); W.step(0.03); W.renderOnce(); return W.info(); }, sp.foot); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${sp.id}, ${h.id}` }; worst.tris = Math.max(worst.tris, i.tris); }
  }
  ok('a frame costs what it may, at every spot and every hour', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris, `${worst.calls} calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles`);
  await page.evaluate(async () => { const W = window.__world; W.setHour('chieu'); await Promise.all([...W.site('van-bao').round.sets.values()].map(q => q.g.settled())); });

  /* down the stair: two flights and a landing a storey, then the steps into the yard, round the tank, the lane, the street */
  await page.evaluate(() => window.__world.footTo(0.7, -2, 0, -6));
  const down = await walkTo(page, [[0.7, -11.5], [-2.98, -11.5], [-2.98, -4.7], [-1.2, -4.7], [-1.2, -10.4]]);
  ok('from 507\'s gate along the gallery, through the hall and down to the fourth floor', down.length === 5 && down[4].d < 0.6 && Math.abs(down[4].feet + 3.2) < 0.05 && Math.abs(down[2].feet + 1.38) < 0.05, JSON.stringify(down.map(q => [q.d, q.feet])));
  for (const y of [-3.2, -6.4, -9.6]) await page.evaluate(y => { const k = window.__world.walker(); k.setPose(-1.2, y + 1.52, -10.6, 270, -6); }, y).then(async () => { const r = await walkTo(page, [[-1.2, -11.5], [-2.98, -11.5], [-2.98, -4.7], [-1.2, -4.7], [-1.2, -10.4]]); ok(`down from the storey at ${y}`, r.length === 5 && r[4].d < 0.6 && Math.abs(r[4].feet - (y - 3.2)) < 0.05, JSON.stringify(r.map(q => [q.d, q.feet]))); });
  const yard = await walkTo(page, [[-1.2, -11.7], [-3.2, -11.3], [-5.0, -11.1], [-6.9, -10.6], [-6.9, -4.0], [-6.7, 0], [-6.35, 3.0], [-6.0, 5.6], [-5.35, 8.0], [-4.2, 9.9], [-2.6, 10.4], [0.6, 9.4], [4, 8.7], [6.9, 7.75], [9.3, 7.75], [12.0, 7.85], [13.0, 8.5], [14.9, 8.5], [15.5, 7.75], [16.3, 7.0], [18.9, 7.0], [23.2, 6.6], [23.4, -16]]);
  ok('out by the steps, across the yard between the old wall and the water tank, down lane 32 past the motorbikes and into Vạn Bảo', yard.length === 23 && yard[22].d < 0.6 && yard[22].feet < -13.2, JSON.stringify(yard.map(q => [q.to, q.d, q.feet])));
  /* nobody goes through the balustrade or the block's walls */
  const wall = await page.evaluate(() => { const W = window.__world, k = W.walker(), out = []; for (const [x, z, h] of [[0.7, -5, 270], [0.7, -5, 90], [-2.6, -11.6, 270], [-2.2, -3.6, 180]]) { k.setPose(x, z === -3.6 ? 0.12 : 1.52, z, h, 0); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 90; i++) W.step(0.05); window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true })); const q = k.at(); out.push([+q[0].toFixed(2), +q[2].toFixed(2), +k.feet.toFixed(2)]); } return out; });
  ok('the balustrade, the flats\' wall, the hall\'s parapet and the landing\'s rail hold him', wall[0][0] > 0 && wall[1][0] < 1.6 && wall[2][0] > -3.85 && wall[3][1] < -3.05, JSON.stringify(wall));

  /* 507's gate, walked at: he is inside; the flat borrows the world's own sets; walked at from inside, he is out again */
  await page.evaluate(() => { const W = window.__world; W.footTo(0.68, -3.2, 180, -4); });
  const into = await page.evaluate(async () => {
    const W = window.__world; window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 160 && W.mode() === 'foot'; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 12)); } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true }));
    for (let i = 0; i < 300 && W.mode() !== 'inside'; i++) await new Promise(r => setTimeout(r, 20)); const i = W.inside(); return i && { id: i.id, pose: i.pose, dots: i.dots.map(d => d.id) };
  });
  ok('walking at 507\'s gate takes him in', into && into.id === 'van-bao-507' && into.dots.includes('ra-ngoai') && !into.dots.includes('door507'), JSON.stringify(into));
  if (into) {
    const files = []; page.on('request', r => files.push(r.url()));
    const lent = await page.evaluate(async () => { const W = window.__world, S = W.walker().scene(); for (let i = 0; i < 400; i++) { W.step(0.03); if (S.getObjectByName('glow flat-2013') && S.getObjectByName('glow flat-2013').visible) break; await new Promise(r => setTimeout(r, 25)); } W.renderOnce(); const a = S.getObjectByName('round (borrowed)'), far = W.site('van-bao').round.sets.get('far').g.group; let same = 0, n = 0; const own = new Set(); far.traverse(o => o.isMesh && own.add(o.geometry)); a.traverse(o => { if (o.isMesh) { n++; if (own.has(o.geometry)) same++; } }); return { n, same, own: own.size, info: W.info() }; });
    ok('inside, the gallery and the view are the world\'s own shapes, fetched once', lent.same === lent.own && lent.n > lent.same && !files.some(f => /ha-noi\/(far|pho|fifth)\.glow/.test(f)), JSON.stringify(lent));
    const out = await page.evaluate(async () => {
      const W = window.__world, k = W.walker(); k.setPose(0.66, 1.52, 1.3, 2, -4); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); for (let i = 0; i < 160 && W.mode() === 'inside'; i++) { W.step(0.03); await new Promise(r => setTimeout(r, 12)); } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', key: 'w', bubbles: true }));
      for (let i = 0; i < 300 && W.mode() !== 'foot'; i++) await new Promise(r => setTimeout(r, 20)); W.step(0.03); W.renderOnce(); return { mode: W.mode(), f: W.foot(), far: W.site('van-bao').round.sets.get('far').g.group.visible, info: W.info() };
    });
    ok('walking at the front door from inside lets him out onto the gallery, the world as he left it', out.mode === 'foot' && Math.abs(out.f.x - I.out[0]) < 0.3 && Math.abs(out.f.z - I.out[1]) < 0.6 && out.far && out.info.tris > 1e5, JSON.stringify([out.mode, out.f && [out.f.x, out.f.z], out.info]));
  }
  /* the tower grows with the years */
  const lotte = await page.evaluate(() => { const W = window.__world, L = W.site('van-bao').round.sets.get('far').g, at = y => { W.setYear(y); const n = L.nodes.find(q => q.name === 'lotte'), S = W.site('lotte'); W.step(0.03); return [n.visible, +n.scale.y.toFixed(2), S && S.object ? S.object.children.filter(g => g.visible).map(g => g.name).join() : '']; }; const r = [2008, 2011, 2012, 2013].map(at); return r; });
  { await page.evaluate(() => window.__world.walker().setPose(23.4, -11.88, 2, 180, -6)); const r = await walkTo(page, [[23.6, 6], [24.6, 18.1], [28.6, 18.2], [31.6, 18.2]]); ok('down the street and in at the gate of lane 49', r.length === 4 && r[3].d < 0.6, JSON.stringify(r.map(q => [q.to, q.d, q.feet]))); }
  // (the estate's own drawing of it, or, once the streets stand, the one on its plot there: buildings/lotte)
  { const own = lotte.map(l => l[0]), its = lotte.map(l => l[2]); ok('no Lotte tower in 2008, a stump in 2011, higher in 2012, up in 2013', !own[0] && !its[0] && lotte.slice(1).every(l => l[0] !== !!l[2]) && lotte[1][1] < lotte[2][1] && lotte[2][1] < lotte[3][1] && lotte[3][1] === 1, JSON.stringify(lotte)); }
  /* what goes by on the street, the city's own traffic (in a minute some six to seventeen pass that spot, as the dice fall): all of it moves, meets none of the others and goes round whoever stands there; the estate's few riders stay away */
  const by = await page.evaluate(async () => {
    const W = window.__world, S = W.site('pho'), R = W.site('van-bao').round, at = [23.1, 2]; W.walker().setPose(at[0], -11.88, at[1], 0, -4); for (let n = 0; n < 1500 && !(S.city && S.city.things.some(t => t.driving)); n++) { W.step(0.03); await new Promise(r => setTimeout(r, 10)); }
    const D = S.city.things.find(t => t.driving).driving, seen = new Set(), was = new Map(); let near = 9, met = 9, still = 0; await R.more('xe');
    for (let n = 0; n < 1400; n++) {
      W.step(0.05); const L = []; for (let i = 0; i < D.on.length; i++) if (D.on[i] && Math.hypot(D.X[i] - at[0], D.Z[i] - at[1]) < 45) L.push(i); if (n % 100 === 0) await new Promise(r => setTimeout(r, 0)); if (n < 200) continue;
      for (const i of L) { const dx = at[0] - D.X[i], dz = at[1] - D.Z[i], l = Math.abs(dx * D.HX[i] + dz * D.HZ[i]) - D.PL[i], w = Math.abs(dz * D.HX[i] - dx * D.HZ[i]) - D.PW[i], d = Math.hypot(Math.max(l, 0), Math.max(w, 0)); near = Math.min(near, d); if (d < 25) seen.add(i); if (n % 10 === 0) for (const j of L) if (j > i) met = Math.min(met, D.apart(i, j)); }
      if (n % 400 === 0) { for (const i of L) { const p = was.get(i), q = [D.X[i], D.Z[i], D.sort[i]]; if (p && p[2] === q[2] && Math.hypot(p[0] - q[0], p[1] - q[1]) < 0.05) still++; was.set(i, q); } }
    }
    return { seen: seen.size, near: +near.toFixed(2), met: +met.toFixed(2), still, riders: R.sets.get('xe').g.nodes.filter(n => n.userData.node.kind === 'ride' && n.visible).length, all: S.city.things.find(t => t.driving).stats.on };
  });
  ok('the street is alive: they go by, clear of each other and of him, none stands still for good; the estate\'s own riders are away', by.seen >= 4 && by.near > 0.2 && by.met > -0.02 && by.still === 0 && by.riders === 0, JSON.stringify(by));
  /* a dot and its card */
  const dot = await page.evaluate(() => { const W = window.__world; W.footTo(0.9, -5.6, 330, -10); W.step(0.02); W.renderOnce(); const h = W.walker().hot().find(d => d.id === 'lan-can'); return h && { p: W.walker().project(...h.pos), shown: h.shown }; });
  ok('the dots stand on the gallery', dot && dot.shown, JSON.stringify(dot));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await page.context().close();
}

/* ── a deep link, the evening, a telephone ── */
{
  const { page, logs } = await open({ width: 390, height: 844 }, true, { query: '?at=2010-06-09T21:00&to=van-bao-507&spot=cua-507' });
  const s = await page.evaluate(() => { const W = window.__world, f = W.foot(); W.step(0.03); W.renderOnce(); return { year: W.year(), f, hour: document.getElementById('h-toi').getAttribute('aria-pressed'), sw: document.documentElement.scrollWidth, iw: innerWidth, exposure: W.info().exposure }; });
  ok('the address of the flat\'s front door in the evening of 2010: before 507, his back to it', s.year === 2010 && s.hour === 'true' && Math.abs(s.f.x - 1.0) < 0.05 && Math.abs(s.f.z + 1.18) < 0.05 && s.sw <= s.iw, JSON.stringify(s));
  ok('no errors on the page (telephone)', logs.length === 0, logs.slice(0, 4).join(' | '));
  await page.context().close();
}

const failed = results.filter(r => !r).length;
console.log(failed ? `ha-noi: ${failed} FAILED` : `ha-noi: all ${results.length} passed`);
await browser.close();
if (failed) process.exit(1);
