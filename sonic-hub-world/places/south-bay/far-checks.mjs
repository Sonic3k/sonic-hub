// What stands beyond the squares held (engine/world/far.js, data/far.py): the city out to six kilometres, the Palos Verdes hills, the mountains, the skylines.
// Its files are whole; no house of it stands in a square that is held in full; the hills are on the picture from his road home and the mountains from the freeway in the evening; the frame stays under the
// world's ceiling by day and at night; on a telephone too.
// Run from the module's folder after a build: node places/south-bay/far-checks.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); }, D = new URL('./world/far/', import.meta.url), J = JSON.parse(fs.readFileSync(new URL('far.json', D))), index = JSON.parse(fs.readFileSync(new URL('./world/index.json', import.meta.url)));

/* ── the files ── */
{ const there = new Set(fs.readdirSync(D)), want = new Set(['far.json', 'hills.bin', ...J.files.map(([I, K]) => `${I}_${K}.bin`)]), lacks = [...want].filter(f => !there.has(f)), more = [...there].filter(f => !want.has(f)), kB = [...there].reduce((s, f) => s + fs.statSync(new URL(f, D)).size, 0) / 1024;
  ok('every file it names is there, none besides, and all of them together are small', !lacks.length && !more.length && kB < 2600, `${there.size} files, ${Math.round(kB)} kB${lacks.length ? ', missing ' + lacks.slice(0, 4) : ''}${more.length ? ', unknown ' + more.slice(0, 4) : ''}`);
  const known = new Set(J.squares.map(q => q.join('_'))), out = index.tiles.filter(t => !known.has(t[0] + '_' + t[1]));
  ok('no square is written twice, and every square of the world itself has its houses for when it is not held', known.size === J.squares.length && !out.length, `${known.size} squares known, ${index.tiles.length} of them the world's own${out.length ? '; without: ' + out.slice(0, 5).map(t => t[0] + '_' + t[1]) : ''}`); }

/* ── the page ── */
const browser = await launch(), wait = ms => new Promise(f => setTimeout(f, ms));
const SPOTS = [['on I-105 before his tower', 860, 13, -905, 3000, 13, -905], ['his road home, Hawthorne Blvd', 3800, 1.3, 7258, 3800, 41, 8258], ['Anza Ave', 3031, 1.3, 8087, 2909, 41, 9080], ['his window at AT&T', 850, 15.2, -842.6, 1100, 13, -2400], ['Redondo Beach Blvd', 5000, 1.5, 3933.7, 6500, 1.5, 3933]];
for (const mobile of [false, true]) {
  const { page, logs } = await openPage(browser, { width: mobile ? 390 : 1280, height: mobile ? 844 : 720, mobile, dpr: 1, place: 'south-bay', query: '?at=2021-04-29T10:00' }); page.setDefaultTimeout(0);
  await page.evaluate(() => { const W = window.__world; W.go(); W.pause(true); if (W.setView) W.setView('road'); });
  const got = await page.evaluate(async ([SPOTS, mobile]) => {
    const W = window.__world, out = [], rest = ms => new Promise(f => setTimeout(f, ms));
    const shot = () => { const c = document.querySelector('canvas'), k = document.createElement('canvas'); k.width = 320; k.height = Math.round(320 * c.height / c.width); const g = k.getContext('2d', { willReadFrequently: true }); g.drawImage(c, 0, 0, k.width, k.height); return g.getImageData(0, 0, k.width, k.height).data; };
    for (const h of ['sang', 'chieu', 'toi']) { W.setHour(h); for (const [name, x, y, z, tx, ty, tz] of SPOTS) {
      W.from([x, y, z], [tx, ty, tz], 60); for (let n = 0; n < 500; n++) { W.step(1 / 60); if (n % 8 === 0) await rest(25); if (n > 60 && W.settled(2)) break; }
      W.step(0.0001); W.renderOnce(); W.renderOnce(); const a = shot(), i = W.info(), b = W.beyond(), root = W.beyondRoot();
      const hills = root.children.filter(o => /hills|towers/.test(o.name)); hills.forEach(o => { o.was = o.visible; o.visible = false; }); W.renderOnce(); const c = shot(); hills.forEach(o => { o.visible = o.was; }); let n = 0; for (let q = 0; q < a.length; q += 4) if (Math.abs(a[q] - c[q]) + Math.abs(a[q + 1] - c[q + 1]) + Math.abs(a[q + 2] - c[q + 2]) > 5) n++;
      const walls = root.getObjectByName('beyond: walls'), M = walls.instanceMatrix.array; let twice = 0; for (let q = 0; q < walls.count; q++) if (W.heldSquare(Math.floor(M[16 * q + 12] / 500), Math.floor(M[16 * q + 14] / 500))) twice++;
      out.push({ h, name, calls: i.calls, tris: i.tris, ...b, parts: undefined, hills: +(400 * n / a.length).toFixed(2), twice }); } }
    return out; }, [SPOTS, mobile]);
  const who = mobile ? 'on a telephone: ' : '', top = got.reduce((a, b) => (b.calls > a.calls ? b : a)), tri = got.reduce((a, b) => (b.tris > a.tris ? b : a));
  ok(who + 'from five places on his roads, morning, evening and night, houses stand beyond the squares held', got.length === 15 && got.every(q => q.squares > 0 && q.boxes > 100), `${Math.min(...got.map(q => q.boxes))}–${Math.max(...got.map(q => q.boxes))} houses, ${Math.min(...got.map(q => q.trees))}–${Math.max(...got.map(q => q.trees))} trees`);
  ok(who + 'none of them stands in a square that is held in full (a house drawn twice)', got.every(q => q.twice <= 3), got.filter(q => q.twice > 3).slice(0, 4).map(q => `${q.name} ${q.h}: ${q.twice}`).join(' · ') || 'at the most ' + Math.max(...got.map(q => q.twice)));
  { const v = (n, h) => got.find(q => q.name.startsWith(n) && q.h === h).hills; ok(who + 'the hills show over the roofs at the end of his roads home, by day and in the evening; the mountains and towers over the airport from his window, on the clear day he photographed them and in the evening', v('his road home', 'sang') > 0.08 && v('his road home', 'chieu') > 0.08 && v('Anza', 'chieu') > 0.1 && v('his window', 'chieu') > 0.4 && v('his window', 'sang') > 0.8, got.filter(q => q.h !== 'toi').map(q => `${q.name} ${q.h} ${q.hills} %`).join(' · ')); }
  ok(who + 'at night the city beyond is lights', got.filter(q => q.h === 'toi').every(q => q.lights > 300), got.filter(q => q.h === 'toi').map(q => q.lights).join(' '));
  ok(who + 'the frame stays under the world\'s ceiling (460 calls, 1.2 million triangles)', top.calls <= 460 && tri.tris <= 1.2e6, `at the most ${top.calls} calls (${top.name}, ${top.h}), ${Math.round(tri.tris / 1000)}k triangles (${tri.name}, ${tri.h})`);
  ok(who + 'copying what is before the eye takes little', got.reduce((s, q) => s + q.ms, 0) / got.length < 14, `${(got.reduce((s, q) => s + q.ms, 0) / got.length).toFixed(1)} ms on average here`);
  ok(who + 'no error on the page', !logs.length, logs.slice(0, 3).join(' | ').slice(0, 300)); await page.close(); await wait(200);
}
await browser.close(); console.log(results.every(Boolean) ? `beyond: all ${results.length} passed` : `beyond: ${results.filter(r => !r).length} of ${results.length} FAILED`); process.exit(results.every(Boolean) ? 0 : 1);
