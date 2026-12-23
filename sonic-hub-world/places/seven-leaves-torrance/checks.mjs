// The back room of a tea café in Torrance: holds the built room to its plan, its rows and what his pictures do not show.
// Run from the module's folder after a build: node places/seven-leaves-torrance/checks.mjs  (modelled on places/gardena-2112/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'seven-leaves-torrance';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, near = (a, b, e = 0.011) => Math.abs(a - b) <= e;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));   // (lane B gives the café its row in the atlas later)

/* ── in Node: the plan, the rows, and that reading the module makes nothing ── */
let P, place, TH, SP;
try {
  P = await import('./plan.js'); const before = typeof document; place = (await import('./place.js')).default; TH = await import('./things.js'); SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
{
  const T = TH.THINGS, M = place.meta, bad = [], ids = new Set(), S = P.SHELF, g = P.GRID;
  ok('the room as solved from five photographs: 4.67 m from wall to wall, 2.89 m high; nine bays of shelves 2.27 m high; the door 0.91 m wide (±3 cm)', near(P.W, 4.67, 0.03) && near(P.H, 2.89, 0.03) && S.bays === 9 && near(S.h, 2.27, 0.03) && near(P.DOOR.x1 - P.DOOR.x0, 0.907, 0.03));
  ok('its scale: the ceiling\'s tiles are 2 by 4 feet, and by them the door is the common 36 inches and a course of bricks 68 mm to 3 mm', near(g.w, 0.6096, 1e-6) && near(g.l, 1.2192, 1e-6) && near(P.DOOR.x1 - P.DOOR.x0, 0.9144, 0.03));
  for (const t of T) {
    if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id);
    if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no photograph`);
    if (!['solve', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`);
    if (!(t.at[0] >= 0 && t.at[0] <= P.W && t.at[1] >= 0 && t.at[1] <= P.SEEN)) bad.push(`${t.id}: outside what the pictures show`);
  }
  ok('every row names its photograph, says how its place was found, and stands where the pictures reach (nothing beyond SEEN)', bad.length === 0 && T.length >= 40, bad.join(' | ') || `${T.length} rows; ${T.filter(t => t.guess).length} carry a guess; places: ${['ray', 'eye'].map(s => s + ' ' + T.filter(t => t.src === s).length).join(', ')}`);
  const july = T.filter(t => TH.there(t, '2020-07-25T20:14') && t.kind === 'chair'), may = T.filter(t => TH.there(t, '2021-05-09T17:26') && t.kind === 'chair');
  ok('the two states: in July 2020 the chairs are turned up on the tables but for a few, in May 2021 none is', july.filter(t => t.up).length >= 12 && july.filter(t => !t.up).length <= 5 && may.length >= 10 && !may.some(t => t.up), `July ${july.filter(t => t.up).length} up, ${july.filter(t => !t.up).length} down; May ${may.length} down`);
  const out = SP.filter(s => !(s.pose[0] > 0 && s.pose[0] < P.W && s.pose[2] > 0 && s.pose[2] < P.SEEN && s.pose[1] > 0.7 && s.pose[1] < 1.9)).map(s => s.id), fits = SP.filter(s => !T.some(t => TH.there(t, s.taken) && t.seen.includes(s.id.slice(4)))).map(s => s.id).filter(i => i !== 'IMG_3950');
  ok('every standpoint lies in the part the pictures show, and at its moment a row that names it is standing there (IMG_3950 shows the wall alone)', out.length === 0 && fits.length === 0 && SP.length === 6, out.concat(fits).join(' ') || `${SP.length} standpoints, ${SP.filter(s => s.from === 'solve').length} from the one solve`);
  ok('the hours are those his pictures have, afternoon and evening, and no morning; tz −14; the years 2020 and 2021', M.hours.map(h => h.id).join() === 'chieu,toi' && M.tz === -14 && place.light.hours.toi.lit && !place.light.hours.chieu.lit && M.years.from === 2020 && M.years.to === 2021);
  ok('nobody walks past what the pictures show', place.bounds.z1 <= P.SEEN && P.L > P.SEEN && Object.values(place.views).every(v => v.pose[2] <= P.SEEN));
}
{
  const c = place.views.cua.pose, h = SP.find(s => s.id === 'IMG_3950').pose;
  ok('come at a moment or by a door he stands where he stood for his own first picture (IMG_3950), looking as he looked, no more than half a metre straight back; the café\'s own page opens on the whole room', place.arrive === 'cua' && place.start === 'phong' && near(c[0], h[0]) && c[2] >= h[2] && c[2] - h[2] <= 0.5 && Math.abs(c[3] - h[3]) <= 1 && Math.abs(c[4] - h[4]) <= 1, `${JSON.stringify(c)} for ${JSON.stringify(h.slice(0, 5))}`);
}
const STAND = {            // where he stands to touch each bright dot → the card's title
  'ra-ngoai': [[0.5, 1.52, 5.0, 172, -8], 'Lối ra'],
  ke: [[1.4, 1.52, 1.9, 42, -10], 'Kệ sách'], bang: [[1.0, 1.52, 4.1, 80, 0], 'Tường gạch'], ban: [[1.0, 1.52, 4.1, 40, -18], 'Bàn dài'], tranh: [[1.3, 1.52, 1.9, 270, 0], 'Ba bức tranh'], 'cho-ngoi': [[1.0, 1.52, 4.3, 108, -14], 'Bàn phía trong'],
};
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
const JUL = TH.DAY[2020], MAY = TH.DAY[2021];
try {
  const { page, ctx, logs } = await open({ width: 960, height: 600 });
  await page.evaluate(() => window.__world.hideIntro());
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), solids: window.__world.solids(), pose: window.__world.pose(), date: window.__world.live().room.date() }));
  ok('it opens on May 2021, on the whole room', st.date === MAY && Math.hypot(st.pose[0] - place.views.phong.pose[0], st.pose[2] - place.views.phong.pose[2]) < 0.01 && st.pose[3] === place.views.phong.pose[3], `${st.date} ${JSON.stringify(st.pose)}`);
  const ra = st.hot.find(h => h.id === 'ra-ngoai');
  ok('a dot `ra-ngoai`, r 0.5, on the plain wall of the unseen front', !!ra && ra.r === 0.5 && ra.pos[2] > P.SEEN && ra.pos[2] <= P.L && ra.pos[0] > 0 && ra.pos[0] < P.W, ra && JSON.stringify(ra.pos));
  const cast = (x, y, z, ax, sgn) => { let best = Infinity; for (const b of st.solids) { if (!(b.y0 <= y && b.y1 >= y)) continue; if (ax === 'x') { if (!(b.z0 <= z && b.z1 >= z)) continue; const f = sgn > 0 ? b.x0 - x : x - b.x1; if (f >= -1e-6 && f < best) best = f; } else { if (!(b.x0 <= x && b.x1 >= x)) continue; const f = sgn > 0 ? b.z0 - z : z - b.z1; if (f >= -1e-6 && f < best) best = f; } } return best; };
  const wide = cast(2.0, 2.6, 4.2, 'x', -1) + cast(2.0, 2.6, 4.2, 'x', 1), deep = cast(0.5, 2.6, 4.2, 'z', -1) + cast(0.5, 2.6, 4.2, 'z', 1);
  ok('the walls stand where the plan has them', near(wide, P.W, 0.02) && near(deep, P.L, 0.02), `${r2(wide)} × ${r2(deep)} m (seen to ${P.SEEN})`);
  /* the unseen: nothing drawn but the shell itself beyond SEEN */
  const far = await page.evaluate(z => { const w = window.__world.live().room.where, o = []; for (const k in w) if (w[k][5] > z + 0.25) o.push(k); return o; }, P.SEEN);
  ok('NOT SEEN is left empty: no thing stands beyond where his pictures end', far.length === 0, far.join(' '));

  /* …and nothing there looks like a window: the plain wall has no bright spot (asked below the lamps' shades, which hang between) */
  const wall = await page.evaluate(ds => ds.map(([d, h]) => { const W = window.__world; W.setHour(h); W.live().setDate(d); W.setPose(0.9, 1.52, 4.2, 150, 4); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 960; c.height = 600; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 960, 600); const v = []; for (let x = 0.4; x < 4.4; x += 0.25) for (const y of [1.0, 1.3, 1.6]) { const p = W.project(x, y, 6.895); if (p[2] < 1 && p[0] > 4 && p[0] < 950 && p[1] > 4 && p[1] < 590) { const q = g.getImageData(Math.round(p[0]), Math.round(p[1]), 2, 2).data; v.push((q[0] + q[1] + q[2]) / 3); } } return [Math.round(Math.max(...v)), v.length]; }), [[JUL, 'chieu'], [JUL, 'toi'], [MAY, 'chieu'], [MAY, 'toi']]);
  ok('the plain wall at the end of what is seen shows no window and no burnt spot', wall.every(([m, n]) => m < 215 && n >= 8), JSON.stringify(wall));

  /* where a walker can go, by the engine's rules, in both states */
  const B = place.bounds, Rw = 0.19, G = 0.05, flood = solids => { const blocked = (x, z) => solids.some(b => b.y0 < 1.45 && b.y1 > 0.3 && (x - Math.min(b.x1, Math.max(b.x0, x))) ** 2 + (z - Math.min(b.z1, Math.max(b.z0, z))) ** 2 < Rw * Rw), seen = new Set(), s = place.views.cua.pose, q = [[Math.round(s[0] / G), Math.round(s[2] / G)]]; seen.add(q[0].join()); while (q.length) { const [i, j] = q.pop(); for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + c], x = k[0] * G, z = k[1] * G; if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || seen.has(k.join()) || blocked(x, z)) continue; seen.add(k.join()); q.push(k); } } return seen; };
  const room = (S, p) => S.filter(b => b.y0 < 1.45 && b.y1 > 0.3).reduce((m, b) => Math.min(m, Math.hypot(p[0] - Math.min(b.x1, Math.max(b.x0, p[0])), p[2] - Math.min(b.z1, Math.max(b.z0, p[2])))), 9);
  const reach = (S, x, z) => { for (let a = -1; a <= 1; a++) for (let c = -1; c <= 1; c++) if (S.has([Math.round(x / G) + a, Math.round(z / G) + c].join())) return true; return false; };
  const sol = await page.evaluate(ds => ds.map(d => { window.__world.live().setDate(d); return window.__world.solids().map(s => ({ ...s })); }), [JUL, MAY]), F = sol.map(flood), miss = [];
  F.forEach((S, i) => { for (const [n, [x, z]] of Object.entries({ 'before the shelves': [1.4, 1.0], 'the aisle': [2.2, 4.15], 'the prints': [0.5, 1.9], ...Object.fromEntries(Object.entries(STAND).map(([k, [p]]) => ['the dot ' + k, [p[0], p[2]]])) })) if (!reach(S, x, z)) miss.push(`${['July', 'May'][i]}: ${n}`); if (reach(S, 2.3, P.SEEN + 0.3) || reach(S, 0.5, -0.3)) miss.push('out of the room'); });
  ok('in both states he can walk from the start to the shelves, the aisle, the prints and every dot\'s standing place, and not beyond what is seen', miss.length === 0, miss.join(', ') || `${F.map(S => S.size).join(' and ')} cells of 5 cm`);
  const free = sol.map(S => r2(room(S, place.views.cua.pose)));
  ok('where he comes in nothing stands on him, in either state', free.every(d => d >= Rw + 0.05), `${free.join(' and ')} m clear (his body ${Rw})`);
  await page.focus('#scene'); await page.evaluate(d => window.__world.live().setDate(d), MAY);
  const walk = async (pose, ms) => { await page.evaluate(p => window.__world.setPose(...p), pose); await step(page, 100); await page.keyboard.down('KeyW'); await step(page, ms); await page.keyboard.up('KeyW'); await step(page, 100); return page.evaluate(() => window.__world.pose()); };
  const w1 = await walk([0.6, 1.52, 5.0, 180, 0], 3000), w2 = await walk([1.0, 1.52, 4.1, 90, 0], 1500);
  ok('keys: he stops where his pictures stop; along the aisle he goes', w1[2] <= P.SEEN + 0.001 && w1[2] > P.SEEN - 0.2 && w2[0] > 1.5, `${JSON.stringify(w1)} ${JSON.stringify(w2)}`);
  const tapped = [];
  for (const [y, d] of [[2020, JUL], [2021, MAY]]) for (const [id, [pose, title]] of Object.entries(STAND)) {
    await page.evaluate(([p, y]) => { window.__world.setYear(y); window.__world.setPose(...p); window.__world.renderOnce(); }, [pose, y]); const h = st.hot.find(q => q.id === id); if (!h) { tapped.push(`${id}: no dot`); continue; }
    const xy = await page.evaluate(p => window.__world.project(...p), h.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100);
    const c = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card').textContent })); if (!c.on || c.t !== title) tapped.push(`${y} ${id}: ${c.on ? c.t : 'no card'} at ${xy.map(Math.round)}`); else if (!/[ăâđêôơưạ-ỹ]/.test(c.b)) tapped.push(`${id}: not Vietnamese`); void d;
    if (c.on) await page.evaluate(() => document.querySelector('#card .x').click());
  }
  ok(`a tap on each of the ${Object.keys(STAND).length} dots opens its card, in both years`, tapped.length === 0 && st.hot.length === Object.keys(STAND).length, tapped.join(' | ') || `${st.hot.length} dots`);

  /* each thing where its row says; each date its own rows */
  const w = await page.evaluate(() => window.__world.live().room.where), off = [];
  for (const t of TH.THINGS) {
    const b = w[t.id], e = 0.035; if (!b || b[0] > b[3]) { off.push(`${t.id}: not drawn`); continue; } if (t.kind === 'shelfThings') { if (b[0] < P.SHELF.x0 || b[3] > P.W || b[5] > P.SHELF.d + 0.03) off.push(`${t.id}: not in the shelves`); continue; }
    if (t.at[0] < b[0] - e || t.at[0] > b[3] + e || t.at[1] < b[2] - e || t.at[1] > b[5] + e) off.push(`${t.id}: its middle is not where the row says`);
    if (!t.up && Math.abs(b[1] - (t.y ?? 0)) > 0.02) off.push(`${t.id}: its foot at ${r2(b[1])}, not ${r2(t.y ?? 0)}`); if (t.up && !(b[1] < 0.5 && b[4] > 1.2 && b[4] < 1.26)) off.push(`${t.id}: not turned up on the table (${r2(b[1])}…${r2(b[4])})`);
    if (b[0] < -0.01 || b[3] > P.W + 0.01 || b[2] < 0 || b[5] > P.L) off.push(`${t.id}: through a wall (${b.map(r2)})`);
  }
  ok(`each of the ${TH.THINGS.length} things stands where its row says, the turned-up chairs with their seats on the table, none through a wall`, off.length === 0, off.slice(0, 12).join(' | '));
  const moments = ['2020-07-12', ...TH.CHANGES], seen = await page.evaluate(ds => { const W = window.__world, L = W.live(), sc = W.scene(); return ds.map(d => { L.setDate(d); const a = []; sc.traverse(o => { if (o.name && /^room /.test(o.name) && o.visible) a.push(o.name.slice(5)); }); return [...new Set(a)].sort().join(); }); }, moments), want = d => [...new Set(TH.THINGS.filter(t => TH.there(t, d)).map(t => `${t.from ?? ''}…${t.to ?? ''}`))].sort().join(), wrong = moments.filter((d, i) => seen[i] !== want(d));
  ok(`${moments.length} states by date, each showing its own rows and no other`, wrong.length === 0 && new Set(seen).size === moments.length, wrong.join(' ') || moments.join(' '));
  const lit = await page.evaluate(sp => { const W = window.__world, p = W.live().room; return sp.map(s => { W.setHour(s.hour); W.live().setDate(s.taken); return [s.id.slice(4), p.mood(), p.parts.lamps.every(l => l.intensity > 0), p.parts.lamps.some(l => l.intensity > 0), p.parts.downs.some(l => l.intensity > 0)]; }); }, SP), L1 = i => lit.find(q => q[0] === i);
  ok('the lamps as in his pictures: none lit on 12/7/2020 at 15:38, all of them on 25/7/2020 at 20:14 and on 9/5/2021 at 17:26', !L1('3951')[3] && !L1('3951')[4] && !L1('3950')[3] && L1('3985')[2] && L1('3986')[2] && L1('6897')[2] && L1('6898')[2] && L1('6897')[1] !== L1('3986')[1], lit.map(q => `${q[0]} ${q[1]}`).join(' · '));

  let worst = { calls: 0, tris: 0 }; const lum = {};
  for (const d of [JUL, MAY]) for (const h of ['chieu', 'toi']) for (const v of Object.keys(place.views)) {
    const i = await page.evaluate(([n, d, h]) => { const W = window.__world; W.setHour(h); W.live().setDate(d); W.goto(n); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 96; c.height = 60; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 96, 60); const q = g.getImageData(0, 0, 96, 60).data; let s = 0; for (let k = 0; k < q.length; k += 4) s += 0.2126 * q[k] + 0.7152 * q[k + 1] + 0.0722 * q[k + 2]; return { ...W.info(), l: Math.round(s / (q.length / 4)) }; }, [v, d, h]);
    if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${v} ${h} ${d}` }; worst.tris = Math.max(worst.tris, i.tris); if (v === 'phong') lum[`${d.slice(0, 7)} ${h}`] = i.l;
  }
  ok('every hour of either state is a lit room, neither dark nor burnt', Object.values(lum).every(l => l > 60 && l < 190), JSON.stringify(lum));
  ok('a frame from every view at every hour stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls (${worst.at}), ${worst.tris} triangles`);
  const flat = [];
  for (const look of ['', 'hoat-hinh']) for (const s of SP) {
    const q = await page.evaluate(([s, look]) => { const W = window.__world; W.setLook(look); W.setHour(s.hour); W.live().setDate(s.taken); W.setFov(s.up ? 67 : 53); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(0, 0, 120, 75).data, n = d.length / 4, l = []; let m = 0, k = 0, w = 0, v = 0; for (let i = 0; i < d.length; i += 4) { const y = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; l.push(y); m += y / n; if (y < 6) k++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: k / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [s, look]);
    if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok(`from each of the ${SP.length} standpoints, in both looks, a picture that is neither black nor burnt`, flat.length === 0, flat.join(' | '));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
} catch (e) { ok('the browser run completed', false, String(e.message).split('\n')[0]); }

/* ── no mark of the shop in what is drawn: its name stands in plain letters in the texts and nowhere else ── */
{
  const src = fs.readFileSync(`places/${PLACE}/room.js`, 'utf8') + fs.readFileSync(`places/${PLACE}/things.js`, 'utf8');
  ok('no name, word or mark is drawn in the room (no text is put on any canvas)', !/fillText|strokeText/.test(src) && !/7 ?leaves/i.test(src));
}

/* ── built, disposed as the world disposes a place, and built again (the harness of places/anza-20606/checks.mjs) ── */
try {
  const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js';
  const harness = `
import * as THREE from 'three';
import place from './places/${PLACE}/place.js';
import { setupLight } from './engine/light.js';
const atImport = window.__canvases;
const canvas = document.getElementById('c'), Wd = 320, Ht = 200;
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
renderer.setSize(Wd, Ht, false);
const cam = new THREE.PerspectiveCamera(70, Wd / Ht, 0.05, 700);
const SLOTS = ['map', 'emissiveMap', 'alphaMap', 'bumpMap', 'normalMap', 'roughnessMap', 'metalnessMap', 'aoMap', 'lightMap', 'envMap'];
const matsOf = x => (x.material ? [].concat(x.material) : []);
function enter(hour) {
  const scene = new THREE.Scene(), shared = { solids: [] }, lamps = [], cache = new Map();
  const ctx = { hot: [], spots: {}, clocks: [], hour,
    lampMat(c, k = 2, base = 0.9, day = 0) { const key = c + '|' + k + '|' + base + '|' + day; let m = cache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; cache.set(key, m); lamps.push(m); } return m; } };
  const live = place.build({ scene, shared, ctx, renderer }) || {};
  const light = setupLight(renderer, scene, place.light);
  if (live.setYear) live.setYear(place.meta.years.start);
  light.setHour(hour); const lit = light.lit(hour); for (const m of lamps) m.emissiveIntensity = lit ? m.userData.lamp.k : m.userData.lamp.day;
  if (live.setHour) live.setHour(hour);
  renderer.shadowMap.needsUpdate = true;
  return { scene, shared, ctx, live, light, lamps };
}
function shoot(h, [x, y, z, hd, p]) {
  cam.position.set(x, y, z); cam.rotation.set(p * Math.PI / 180, -hd * Math.PI / 180, 0, 'YXZ'); cam.updateMatrixWorld();
  h.light.follow(cam.position); renderer.shadowMap.needsUpdate = true; renderer.render(h.scene, cam);
  const gl = renderer.getContext(), px = new Uint8Array(Wd * Ht * 4); gl.readPixels(0, 0, Wd, Ht, gl.RGBA, gl.UNSIGNED_BYTE, px); return px;
}
function quit(h) {
  h.light.dispose && h.light.dispose();
  const gone = new Set();
  h.scene.traverse(x => {
    if (x.geometry && !gone.has(x.geometry)) { gone.add(x.geometry); x.geometry.dispose(); }
    for (const m of matsOf(x)) { if (gone.has(m)) continue; gone.add(m); for (const k of SLOTS) { const t = m[k]; if (t && t.isTexture && !gone.has(t)) { gone.add(t); t.dispose(); } } m.dispose(); }
    if (x.isLight && x.dispose) x.dispose();
  });
  for (const m of h.lamps) if (!gone.has(m)) m.dispose();
  if (h.scene.environment && h.scene.environment.dispose) h.scene.environment.dispose();
  if (h.live.dispose) h.live.dispose();
}
window.__run = (hour, views) => {
  const a = enter(hour), pa = views.map(v => shoot(a, v)), na = [a.shared.solids.length, a.ctx.hot.length];
  quit(a); renderer.renderLists.dispose();
  const after = { ...renderer.info.memory };
  const b = enter(hour), pb = views.map(v => shoot(b, v)), nb = [b.shared.solids.length, b.ctx.hot.length];
  const diffs = pa.map((A, i) => { const B = pb[i]; let s = 0, n = 0, lum = 0; for (let j = 0; j < A.length; j += 4) { const d = Math.abs(A[j] - B[j]) + Math.abs(A[j + 1] - B[j + 1]) + Math.abs(A[j + 2] - B[j + 2]); s += d; if (d > 24) n++; lum += A[j] + A[j + 1] + A[j + 2]; } return { mean: s / (A.length / 4) / 3, far: n / (A.length / 4), lum: lum / (A.length / 4) / 3 }; });
  quit(b); renderer.renderLists.dispose();
  return { atImport, na, nb, after, diffs };
};
window.__world = { ready: true, pause() {} };
`;
  const r = await esbuild({ stdin: { contents: harness, resolveDir: process.cwd(), loader: 'js' }, bundle: true, format: 'esm', external: ['three'], write: false, target: 'es2020', legalComments: 'none' });
  const js = r.outputFiles[0].text.replace(/from\s*["']three["']/g, 'from"' + THREE_URL + '"').replace(/<\/script/g, '<\\/script');
  const name = `${PLACE}-rebuild`;
  fs.writeFileSync(`dist/places/${name}.html`, `<!doctype html><meta charset="utf-8"><canvas id="c" width="320" height="200"></canvas>
<script>window.__canvases = 0; { const make = document.createElement.bind(document); document.createElement = (t, o) => { if (String(t).toLowerCase() === 'canvas') window.__canvases++; return make(t, o); }; }</script>
<script type="module">${js}</script>`);
  const { page, ctx, logs } = await openPage(browser, { width: 400, height: 260, place: name });
  const views = Object.values(place.views).map(v => v.pose);
  for (const hour of ['chieu', 'toi']) {
    const o = await page.evaluate(([h, v]) => window.__run(h, v), [hour, views]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (hour === 'chieu') ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
    ok(`${hour}: built, disposed as the world disposes it, built again — the same picture from all ${views.length} views`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join(), `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; solids/dots ${o.na} → ${o.nb}; left on the card after the dispose: ${o.after.geometries} geometries, ${o.after.textures} textures`);
  }
  ok('no errors on the rebuild page', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('rebuild run completed', false, String(e.message).split('\n')[0]); }

/* ── the date in the address: ?at= is Vietnam's clock, the café goes by California's ── */
{
  const got = {}; for (const at of ['2020-07-13T05:38', '2020-07-26T10:14', '2021-05-10T07:26', '2019-05-24T10:00', '']) { const { page, ctx } = await open({ width: 480, height: 320, query: at ? '?at=' + at : '' }); got[at || 'none'] = await page.evaluate(() => [window.__world.live().room.date(), window.__world.live().room.mood()]); await ctx.close(); }
  ok('it opens on the day the address names (Vietnam 13/7/2020 5:38 → 12/7 15:38 there, by daylight; 26/7 10:14 → 25/7 20:14, by lamps); a day before its years is the nearer year\'s, none is May 2021', got['2020-07-13T05:38'].join() === '2020-07-12T15:38,day' && got['2020-07-26T10:14'].join() === '2020-07-25T20:14,night' && got['2021-05-10T07:26'].join() === '2021-05-09T17:26,late' && got['2019-05-24T10:00'][0] === JUL && got.none[0] === MAY, JSON.stringify(got));
}

/* ── round 5 (worker atlas): the button "Đi đâu" — its years, the way out into its region, the list of places (engine/ui.js) ── */
{
  const { goSheet } = await import('../../tools/gosheet.mjs');
  const { page, logs } = await open({ width: 390, height: 844, mobile: true });
  const g = await goSheet(page);
  ok('Đi đâu: the button opens a sheet with its years and Nơi chốn (and Ra vùng once the atlas has it); a year picked there is the page\'s year; it closes', !!g && g.button && g.on && g.fits && g.years.length >= 1 && JSON.stringify(g.links.map(l => l.text)) === JSON.stringify([...(OWNED ? ['Ra vùng'] : []), 'Nơi chốn']) && (!g.picked || g.picked[0] === g.picked[1]) && g.shut,
    g ? `years ${g.years.join(', ')}; ${g.links.map(l => l.text + (l.href ? ' → ' + l.href : ' (' + l.note + ')')).join(' · ')}` : 'no button');
  ok('Đi đâu: no errors', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}


/* ── round 6 (worker moment): the atlas's helpers on a made-up atlas (tools/atlas-test.mjs) — a place's page reads the
   same helpers (engine/ui.js: "Ra vùng" carries a full moment, momentFor) ── */
{
  const { runAtlasTest } = await import('../../tools/atlas-test.mjs'), T = await runAtlasTest();
  ok(`atlas helpers on a made-up atlas: ${T.total} cases`, T.failed.length === 0 && T.total >= 20, T.failed.length ? 'NOT: ' + T.failed.map(f => f.name).join(' · ') : `${T.pass}/${T.total}`);
}

/* ── the way out by "Đi đâu": into his region on the same day and in the same part of it ── */
if (OWNED) {
  const { whenOf } = await import('../../engine/atlas.js'), got = {}; for (const [y, h] of [[2020, 'chieu'], [2021, 'chieu'], [2021, 'toi']]) { const { page, ctx } = await open({ width: 390, height: 844, mobile: true }); await page.goto(`http://world.test/places/${PLACE}.html`); await page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 120000 }); got[`${y} ${h}`] = await page.evaluate(([y, h]) => { const W = window.__world; W.hideIntro(); W.setYear(y); W.setHour(h); document.getElementById('b-go').click(); return document.querySelector('#go-links a').getAttribute('href'); }, [y, h]); await ctx.close(); }
  const t = k => whenOf(new URL(got[k] || '/?at=', 'http://x').searchParams.get('at'), -14) || {};
  ok('Ra vùng: an afternoon there is an afternoon in the world (from 16:00), an evening an evening (from 20:00), in the same year', Object.keys(got).every(k => got[k] && (t(k).when.startsWith(k.slice(0, 4)) && (k.endsWith('toi') ? t(k).hour >= 20 : t(k).hour >= 16 && t(k).hour < 20))), JSON.stringify(got));
}

/* ── come at a moment (the address of "Tới đó") he stands where he stood; a room named after # still opens there ── */
{
  const got = {}, V = place.views, is = (p, v) => Math.hypot(p[0] - v.pose[0], p[2] - v.pose[2]) < 0.01 && p[3] === v.pose[3];
  for (const [k, more] of Object.entries({ jul12: { query: '?at=2020-07-13T05:38' }, jul25: { query: '?at=2020-07-26T10:14' }, may: { query: '?at=2021-05-10T07:26' }, room: { query: '?at=2021-05-10T07:26', hash: '#ke-sach' }, none: {}, broken: { query: '?at=x' } })) { const { page, ctx } = await open({ width: 480, height: 320 }, more); got[k] = await page.evaluate(() => window.__world.pose()); await ctx.close(); }
  ok('come at a moment of a visit he stands where he stood; without one, or with none that can be read, the page opens on the whole room; a view named in the address comes first', ['jul12', 'jul25', 'may'].every(k => is(got[k], V.cua)) && is(got.room, V['ke-sach']) && is(got.none, V.phong) && is(got.broken, V.phong), JSON.stringify(got));
}

const failed = results.filter(r => r[0] === 'FAIL').length;
console.log(failed ? `${PLACE}: ${failed} FAILED` : `${PLACE}: all ${results.length} passed`);
await browser.close();
if (failed) process.exit(1);
