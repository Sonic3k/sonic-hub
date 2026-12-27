// The signs over the freeways that somebody saw (data/signs_seen.json → data/signs.py → the tiles' `fs` kinds 3 and 4; engine/world/gantry.js) and the row of towers they stand before (imperial.js):
//   - every row says which picture shows it and what in it is a guess; the tiles hold each of them, once, as the data has it, and no longer the sign the map alone had put there
//   - every word lies on its panel, no panel over another, the arm reaches all of them; a car passes under
//   - no pole stands where a route drives; on the page the panels are drawn, dark by day and lit after dark; the towers' windows are lit after dark only, their names stand from 2019 on
// Run from the module's folder after a build: node places/south-bay/sign-checks.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const here = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), S = here('./data/signs_seen.json').signs, I = here('./imperial.json'), T = 500, D = Math.PI / 180;

/* ── the rows ── */
ok('every sign says which picture shows it, where it stands and what in it is a guess', S.every(s => /IMG_\d{4}|Street View/.test(s.src) && s.guess && s.at) && new Set(S.map(s => s.id)).size === S.length, `${S.length} signs: ${S.map(s => s.id).join(' · ')}`);
{
  const keys = ['side', 'arm', 'arch', 'truss', 'tee', 'bare', 'rust', 'posts', 'under', 'foot', 'h', 'w', 'ground', 'off', 'deep', 'p'], lost = [], left = []; let n = 0;
  const all = fs.readdirSync(new URL('./world/tiles/', import.meta.url)).map(f => here('./world/tiles/' + f)).filter(t => t.fs), rows = all.flatMap(t => t.fs.map(q => ({ q, x: t.i * T + q[1] / 100, z: t.j * T + q[2] / 100 })));
  for (const s of S) { const spec = {}; for (const k of keys) if (k in s) spec[k] = s[k]; const same = rows.filter(r => r.q[0] === (s.board ? 4 : 3) && Math.hypot(r.x - s.at[0], r.z - s.at[1]) < 0.01 && JSON.stringify(r.q[6]) === JSON.stringify(spec) && r.q[4] === Math.round(s.heading * 10)); if (same.length !== 1) lost.push(`${s.id}: ${same.length}`); else { n++; s.road = same[0].q[3] / 100; }
    if (s.instead && rows.some(r => r.q[0] === 1 && Math.hypot(r.x - s.instead[0], r.z - s.instead[1]) < 3)) left.push(s.id); }
  ok('each is in the tiles once, as the data has it (data/signs.py run after the last change), and the one the map alone had put there is gone', !lost.length && !left.length && rows.filter(r => r.q[0] >= 3).length === S.length, [...lost, ...left].join(' · ') || `${n} of ${S.length}`);
}
{
  const bad = []; for (const s of S) {
    const on = (w, h, L, what) => { for (const q of L) { const k = q[0], [x0, y0, x1, y1] = k === 't' || k === 'k' ? (() => { const wide = q[6] || q[1].length * q[4] * 0.72, a = q[5] || 'c'; return [q[2] - (a === 'l' ? 0 : a === 'r' ? wide : wide / 2), q[3] - q[4] / 2, q[2] + (a === 'l' ? wide : a === 'r' ? 0 : wide / 2), q[3] + q[4] / 2]; })() : k === 'y' ? q.slice(1) : k === 'x' ? q.slice(2) : k === 'a' || k === 'b' ? [q[1] - q[3] / 2, q[2] - q[3] / 2, q[1] + q[3] / 2, q[2] + q[3] / 2] : k === 'o' ? [q[2] - q[4], q[3] - q[4], q[2] + q[4], q[3] + q[4]] : k === 'm' ? [q[1] - q[3], q[2] - q[3], q[1] + q[3], q[2] + q[3]] : k === 'v' ? [q[1], q[2], q[1], q[3]] : k === 'd' ? q.slice(1) : [q[1], q[3], q[2], q[3]]; if (x0 < 0 || y0 < 0 || x1 > w || y1 > h) bad.push(`${s.id}: ${what} ${JSON.stringify(q).slice(0, 40)}`); } };
    if (s.board) { on(s.w, s.h, s.p, 'the board'); if (s.under < (s.deep ? 1.1 : 1.5)) bad.push(`${s.id}: hangs too low`); continue; }   /* (deep: a signal's head on a post beside the lanes; a ramp's meter has a second one low down, for who stands at the line) */
    const P = [...s.p].sort((a, b) => a[0] - b[0]); P.forEach((q, i) => { on(q[1], s.h, q.slice(2), 'panel ' + i); if (i && q[0] < P[i - 1][0] + P[i - 1][1] - 0.01) bad.push(`${s.id}: panel ${i} lies on the one before`); });
    const end = -(s.side || 1) * s.arm, far = Math.min(...P.map(q => q[0])), near = Math.max(...P.map(q => q[0] + q[1])); if (s.tee ? far > 0 || near < 0 : s.side === -1 ? far < 0 || end < near - 1 : near > 0 || end > far + 1) bad.push(`${s.id}: its arm does not reach its panels`); if (s.under < 5.5) bad.push(`${s.id}: ${s.under} m over the road`);
  }
  ok('every word lies on its panel, no panel on another, the arm reaches them all, and a lorry passes under', !bad.length, bad.join(' · ') || `${S.reduce((a, s) => a + (s.board ? 1 : s.p.length), 0)} panels`);
}
{
  /* the decks under a point: how high each lies (a tile's `f`: engine/world/tilework.js). A pole up on one is in nobody's way who drives on the ground beneath it */
  const D_ = []; for (const f of fs.readdirSync(new URL('./world/tiles/', import.meta.url))) { const t = here('./world/tiles/' + f); for (const q of t.f || []) for (let k = 6; k + 7 < q.length; k += 4) D_.push([t.i * T + q[k] / 10, t.j * T + q[k + 1] / 10, q[k + 2] / 100, t.i * T + q[k + 4] / 10, t.j * T + q[k + 5] / 10, q[k + 6] / 100, q[2] / 10, q[3] / 10]); }
  const decks = (x, z) => D_.filter(([ax, az, , bx, bz, , wl, wr]) => { const l = Math.hypot(bx - ax, bz - az); if (!l || Math.hypot(x - ax, z - az) > l + 30) return false; const u = ((x - ax) * (bx - ax) + (z - az) * (bz - az)) / l, r = (-(x - ax) * (bz - az) + (z - az) * (bx - ax)) / l; return u > -0.5 && u < l + 0.5 && r > -wl - 0.5 && r < wr + 0.5; }).map(q => (q[2] + q[5]) / 2);
  const feet = S.flatMap(s => { const a = s.heading * D, r = [-Math.sin(a), Math.cos(a)], e = s.arch || s.truss === 1 ? -(s.side || 1) * s.arm : 0, put = (n, d) => [n, s.at[0] + r[0] * d, s.at[1] + r[1] * d, s.road]; return s.posts === 2 ? [put(s.id, (s.off || 0) - s.w * 0.3), put(s.id + ' (its other post)', (s.off || 0) + s.w * 0.3)] : [put(s.id, 0), ...(e ? [put(s.id + ' (its other pole)', e)] : [])]; }), close = []; let least = 1e9, under = 0;
  for (const f of fs.readdirSync(new URL('./world/routes/', import.meta.url))) { const r = here('./world/routes/' + f), P = []; for (let i = 0; i + 1 < r.pts.length; i += 2) P.push([r.pts[i] / 1000, r.pts[i + 1] / 1000]); for (const [id, x, z, road] of feet) { const by = P.filter(([px, pz]) => Math.hypot(px - x, pz - z) < 6); if (!by.length) continue; const here_ = by.filter(([px, pz]) => road < 2 || decks(px, pz).some(h => Math.abs(h - road) < 2)); if (!here_.length) { under++; continue; } const d = Math.min(...here_.map(([px, pz]) => Math.hypot(px - x, pz - z))); least = Math.min(least, d); if (d < 2.2) close.push(`${id} ${d.toFixed(1)} m from ${r.id}`); } }
  const high = S.map(s => { const a = s.heading * D, r = [-Math.sin(a), Math.cos(a)], e = -(s.side || 1) * Math.min(6, s.arm || 0), L = [0, e, -0.8, 0.8, 2, -2, ...(s.posts === 2 ? [3, -3] : [])].flatMap(d => decks(s.at[0] + r[0] * d, s.at[1] + r[1] * d)); return [s.id, L.length ? Math.min(...L.map(h => Math.abs(h - s.road))) : Math.abs(s.road)]; }).filter(([, d]) => d > 0.3);
  ok('each stands as high as the deck beside it', !high.length, high.map(([id, d]) => `${id} ${d.toFixed(1)} m off`).join(' · ') || `${S.length} signs`);
  ok('no pole stands within 2.2 m of the line of any route that drives as high as it stands', !close.length, close.slice(0, 5).join(' · ') || `the nearest ${least.toFixed(1)} m; ${under} times a route passes on the ground beneath one`);
}

{
  /* the wires that cross a road up on its deck (data/wires.py): as the page hangs them (tilework.js: from arm to arm, sagging 2.5 % of the span), the lowest of each span over every deck under it */
  const LOW = { 0: 23, 1: 17.5, 2: 7.6, 3: 8.6, 4: 8.2 }, all = fs.readdirSync(new URL('./world/tiles/', import.meta.url)).map(f => here('./world/tiles/' + f)), cell = new Map(), put = (i, j, q) => { const k = i + '_' + j; (cell.get(k) || cell.set(k, []).get(k)).push(q); };
  for (const t of all) for (const q of t.f || []) for (let k = 6; k + 7 < q.length; k += 4) { const a = [t.i * T + q[k] / 10, t.j * T + q[k + 1] / 10, q[k + 2] / 100], b = [t.i * T + q[k + 4] / 10, t.j * T + q[k + 5] / 10, q[k + 6] / 100], l = Math.hypot(b[0] - a[0], b[1] - a[1]), w = Math.max(q[2], q[3]) / 10; if (l < 0.01 || Math.max(a[2], b[2]) < 0.5) continue; for (let i = Math.floor((Math.min(a[0], b[0]) - w) / 20); i <= Math.floor((Math.max(a[0], b[0]) + w) / 20); i++) for (let j = Math.floor((Math.min(a[1], b[1]) - w) / 20); j <= Math.floor((Math.max(a[1], b[1]) + w) / 20); j++) put(i, j, [a, b, l, q[2] / 10, q[3] / 10]); }
  let least = 1e9, at = '', over = 0; for (const t of all) for (const w of t.pl || []) { const x0 = t.i * T + w[1] / 10, z0 = t.j * T + w[2] / 10, x1 = t.i * T + w[3] / 10, z1 = t.j * T + w[4] / 10, L = Math.hypot(x1 - x0, z1 - z0), y0 = (LOW[w[5]] ?? 7.6) + (w[7] || 0) / 10, y1 = (LOW[w[6]] ?? 7.6) + (w[8] || 0) / 10; if (L < 1) continue; let low = 1e9;
    for (let k = 0; k <= L / 1.5; k++) { const f = Math.min(1, k * 1.5 / L), x = x0 + (x1 - x0) * f, z = z0 + (z1 - z0) * f; for (const [a, b, l, wl, wr] of cell.get(Math.floor(x / 20) + '_' + Math.floor(z / 20)) || []) { const ux = (b[0] - a[0]) / l, uz = (b[1] - a[1]) / l, u = (x - a[0]) * ux + (z - a[1]) * uz, r = (z - a[1]) * ux - (x - a[0]) * uz; if (u < 0 || u > l || r < -wl || r > wr) continue; const h = a[2] + (b[2] - a[2]) * u / l; if (h < 0.5) continue; low = Math.min(low, y0 + (y1 - y0) * f - Math.max(0.3, 0.025 * L) * 4 * f * (1 - f) - h); } }
    if (low < 1e8) over++; if (low < least) { least = low; at = `(${((x0 + x1) / 2).toFixed(0)}, ${((z0 + z1) / 2).toFixed(0)})`; } }
  ok('no wire hangs lower than 8 m over a road up on its deck', least >= 8 && over > 20, `${over} spans cross one; the lowest ${least.toFixed(1)} m at ${at}`);
}

const done = () => { const bad = results.filter(r => !r).length; console.log(bad ? `${bad} of ${results.length} checks FAILED` : `signs: all ${results.length} passed`); process.exit(bad ? 1 : 0); };
if (process.argv[2] === 'data') done();   // (the data alone: no page is opened)

/* ── on the page ── */
const browser = await launch(), { page, logs } = await openPage(browser, { width: 800, height: 450, mobile: false, place: 'south-bay', query: '?at=2022-12-30T07:18&to=att' });
page.setDefaultTimeout(0);
const look = (s, hour, when) => page.evaluate(async ([s, hour, when]) => {
  const W = window.__world, wait = ms => new Promise(f => setTimeout(f, ms)); if (when) W.setWhen(when); W.setHour(hour); W.at(s); for (let k = 0; k < 400; k++) { W.step(0.02); W.at(s); if (k > 8 && W.settled(2)) break; if (k % 3 === 0) await wait(20); }
  const e = W.eye(); W.at(s + 6); const f = W.eye(); W.at(s); W.from(e, [e[0] + (f[0] - e[0]) * 20, e[1] + 18, e[2] + (f[2] - e[2]) * 20], 50); W.draw(); W.draw(); const c = document.createElement('canvas'), src = document.getElementById('scene'); c.width = 400; c.height = 225; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(src, 0, 0, 400, 225); const d = g.getImageData(0, 0, 400, 225).data; let green = 0, sum = 0; for (let i = 0; i < d.length; i += 4) if (d[i + 1] > d[i] * 1.5 && d[i + 1] > d[i + 2] * 1.15 && d[i + 1] > 25) { green++; sum += d[i + 1]; }
  const faces = []; W.scene().traverse(o => { if (o.name === 'freeway sign face') faces.push(o.material.emissiveIntensity); }); const I = {}; W.scene().traverse(o => { if (/^imperial /.test(o.name)) I[o.name] = o.visible; }); const cost = W.cost(); W.from(null); return { green, bright: green ? Math.round(sum / green) : 0, faces: faces.length, lit: faces.filter(v => v > 0.3).length, I, calls: cost.world.calls, tris: cost.world.tris, err: W.tiles().failed };
}, [s, hour, when]);
try {
  await page.evaluate(async () => { const W = window.__world; W.hideIntro && W.hideIntro(); await W.loadAll(); W.route('anza-att-inglewood'); W.go(); });
  const night = await look(12215, 'toi', '2022-12-30T07:18'), day = await look(12215, 'chieu'), off = await look(12215, 'toi', '2015-08-20T23:00');
  ok('under the sign to Nash St: its two panels are drawn, green, and stand lit after dark, not by day', night.green > 1500 && day.green > 1500 && night.lit === night.faces && night.faces > 0 && day.lit === 0 && night.bright > 90, `after dark ${night.green} points of green, ${night.bright} of 255 bright, ${night.lit} of ${night.faces} faces lit; by day ${day.green}, ${day.lit} lit`);
  const w = o => o.I['imperial windows'], n = o => o.I['imperial name AT&T'];
  ok('the towers\' windows are lit after dark only; the names, the glass and the lamps stand there from 2019 on, not in 2015', w(night) === true && n(night) === true && night.I['imperial lamps'] === true && w(day) === false && n(day) === true && day.I['imperial glass'] === true && Object.values(off.I).every(v => v === false), JSON.stringify(night.I));
  ok('a frame there stays under the world\'s ceiling, by day and after dark', [night, day].every(o => o.calls <= 460 && o.tris <= 1.2e6), `${night.calls} calls, ${Math.round(night.tris / 1000)}k triangles · ${day.calls}, ${Math.round(day.tris / 1000)}k`);
  ok('no errors, no tile failed', !logs.filter(l => !/favicon/.test(l)).length && !night.err && !day.err, logs.slice(0, 3).join(' | '));
} catch (e) { ok('the page answers', false, String(e).split('\n')[0]); }
await browser.close(); done();
