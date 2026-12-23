// The forecourt of Phước Lộc Thọ on his two days: holds what is built to the map, to the solve of his pictures, to the sun of those minutes, and to showing no name but the place's own.
// Run from the module's folder after a build: node places/phuoc-loc-tho/checks.mjs  (modelled on places/point-vicente/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'phuoc-loc-tho';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
const DAYS = ['2015-08-29', '2022-01-30'];

let P, place, TH, SP, SUN;
try {
  P = await import('./plan.js'); const before = typeof document, mod = await import('./place.js'); place = mod.default; SUN = mod.SUN; TH = (await import('./things.js')).THINGS; SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
const X = P.X, Z = P.Z;
/** where the sun stands (degrees from north, degrees up), by the almanac's own short formula */
function sunAt(utc) { const D = Math.PI / 180, d = (Date.parse(utc) - Date.UTC(2000, 0, 1, 12)) / 864e5, g = (357.529 + 0.98560028 * d) * D, L = (280.459 + 0.98564736 * d + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * D, e = 23.436 * D, ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), de = Math.asin(Math.sin(e) * Math.sin(L)), H = ((18.697374558 + 24.06570982441908 * d) * 15 - 117.97) * D - ra, p = 33.7446 * D; return [(Math.atan2(-Math.sin(H), Math.tan(de) * Math.cos(p) - Math.sin(p) * Math.cos(H)) / D + 360) % 360, Math.asin(Math.sin(p) * Math.sin(de) + Math.cos(p) * Math.cos(de) * Math.cos(H)) / D]; }
{
  const bad = [], ids = new Set(), M = place.meta;
  for (const t of TH) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'map', 'ray', 'air', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); if (t.day && !DAYS.includes(t.day)) bad.push(`${t.id}: of no day`); if (!t.at && !t.area && !t.spots) bad.push(`${t.id}: nowhere`); }
  for (const t of P.TENTS) if (!/IMG_\d{4}/.test(t.seen) || (t.src === 'eye' && !t.guess)) bad.push(`tent ${t.id}: a guess that is not said`);
  ok('every row names its picture and says how its place was found; a tent set by eye says that it is', bad.length === 0 && TH.length >= 50, bad.join(' | ') || `${TH.length} rows; ${['solve', 'map', 'ray', 'air', 'eye'].map(s => s + ' ' + TH.filter(t => t.src === s).length).join(', ')}`);
  ok('two days, one ground: 29/8/2015 (three pictures, 10:43) and 30/1/2022 (13:57–14:07), a button each, one hour, tz −14; the Canon\'s stamp is said to be 14 hours ahead', M.phases.map(p => p.id).join() === DAYS.join() && M.hours.length === 1 && M.tz === -14 && SP.filter(s => s.phase === DAYS[0]).length === 3 && SP.every(s => DAYS.includes(s.phase) && (s.phase === DAYS[0]) === (s.hub === 14)));
  const T = [[DAYS[0], '2015-08-29T17:43:00Z'], [DAYS[1], '2022-01-30T21:57:00Z']].map(([d, u]) => [d, sunAt(u), SUN[d]]); ok('the sun of each day stands where the almanac has it (within 1.5°)', T.every(([, a, b]) => Math.abs(a[0] - b[0]) < 1.5 && Math.abs(a[1] - b[1]) < 1), T.map(([d, a, b]) => `${d}: ${a.map(r2)} / ${b}`).join(' · '));
  const files = fs.readdirSync(`places/${PLACE}`), src = files.filter(f => /\.js$/.test(f)).map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')), all = src.join('');
  ok('one thing is written on what is built, the place\'s own name; no shop is named, and the folder has no picture file', (all.match(/fillText\(/g) || []).length === 1 && P.NAME.text === 'PHƯỚC LỘC THỌ' && !/strokeText/.test(all) && !/quang trung|tay ho|t[aâ]y h[oồ]|lee'?s|clear ?channel|home ?depot|homer|pechanga|apple|t-mobile|shiseido|acura|toyota/i.test(all) && files.every(f => /\.(m?js|md)$/.test(f)));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0;
  ok('the forecourt is built and drawn in time (12 s here, in software)', took < 12000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.pause(true); });
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), pose: window.__world.pose(), phase: window.__world.phase() }));
  ok('it opens on the flower market of 30/1/2022, where he stood at 13:57', st.phase === DAYS[1] && Math.hypot(st.pose[0] - X(110.5), st.pose[2] - Z(-1.5)) < 0.05, JSON.stringify(st.pose));
  /* what his pictures show stands in them where they have it */
  const MARK = { lion: [X(117.1), 2.75, Z(5.5)], lionE: [X(133), 2.75, Z(6.2)], boardN: [X(139.4), 9.25, Z(0)], boardS: [X(139.4), 9.25, Z(-7.4)], peak: [X(116.7), 11.7, Z(-49.6)], gateE: [X(106.3), 11.3, Z(-47.1)], gateW: [X(85.2), 11.3, Z(-47.1)] };
  const WANT = [['IMG_0819', 'lion', 0.19, 0.44, 0.05], ['IMG_0820', 'lionE', 0.069, 0.665, 0.03], ['IMG_0820', 'boardN', 0.4375, 0.272, 0.02], ['IMG_0820', 'boardS', 0.775, 0.272, 0.02], ['IMG_0821', 'peak', 0.161, 0.4, 0.02], ['IMG_0821', 'gateE', 0.348, 0.43, 0.025], ['IMG_0821', 'gateW', 0.647, 0.423, 0.025], ['IMG_8963', 'boardN', 0.773, 0.051, 0.03]];
  const see = await page.evaluate(async ([list, MARK]) => { const W = window.__world, out = {}; for (const s of list) { await W.setPhase(s.phase); const w = s.up ? 768 : 1024, h = s.up ? 1024 : 768, f = s.mm / 43.27 * 1280, cam = W.camera(); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); cam.rotation.z = s.pose[5] * Math.PI / 180; cam.updateMatrixWorld(true); out[s.id] = Object.fromEntries(Object.entries(MARK).map(([k, p]) => { const v = cam.position.clone().set(...p).applyMatrix4(cam.matrixWorldInverse); return [k, v.z < 0 ? [0.5 + f * v.x / -v.z / w, 0.5 - f * v.y / -v.z / h] : null]; })); } return out; }, [SP, MARK]);
  const miss = WANT.map(([id, k, x, y, e]) => [id, k, see[id][k] ? see[id][k][0] - x : 9, see[id][k] ? see[id][k][1] - y : 9, e]); ok('the lions, the tall board, the wing\'s peak and the gate\'s ends stand in his pictures where they have them (within 2 to 5 % of the picture)', miss.every(m => Math.abs(m[2]) < m[4] && Math.abs(m[3]) < m[4] * 1.4), miss.map(m => `${m[0].slice(4)} ${m[1]} ${r3(m[2])}, ${r3(m[3])}`).join(' · '));
  /* where he may walk, on each day */
  for (const day of DAYS) {
    const solids = await page.evaluate(async d => { await window.__world.setPhase(d); return window.__world.solids().map(s => ({ ...s })); }, day), G = 0.2, Rw = 0.19, B = P.BOUNDS, blocked = (x, z) => solids.some(b => b.y0 < 1.45 && b.y1 > 0.3 && (x - Math.min(b.x1, Math.max(b.x0, x))) ** 2 + (z - Math.min(b.z1, Math.max(b.z0, z))) ** 2 < Rw * Rw), c0 = P.VIEWS[day === DAYS[0] ? 'bai-xe' : 'tuong-da'].pose, seen = new Set(), q = [[Math.round(c0[0] / G), Math.round(c0[2] / G)]]; seen.add(q[0].join());
    while (q.length) { const [i, j] = q.pop(); for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + d], x = k[0] * G, z = k[1] * G; if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || seen.has(k.join()) || blocked(x, z)) continue; seen.add(k.join()); q.push(k); } }
    const reach = (x, z) => { for (let a = -2; a <= 2; a++) for (let d = -2; d <= 2; d++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + d].join())) return true; return false; }, bad = [...SP.filter(s => s.phase === day).map(s => [s.id, s.pose]), ...Object.entries(P.VIEWS).map(([k, v]) => [k, v.pose])].filter(([, p]) => blocked(p[0], p[2]) || !reach(p[0], p[2])).map(([k]) => k), leak = [[96, -55], [77, -52], [140, -20], [66, -20]].filter(([e, n]) => reach(X(e), Z(n)));
    ok(`${day}: he stands in nothing at any of his standpoints and named places, can walk to every one, and through no wall or hedge`, bad.length === 0 && leak.length === 0, bad.concat(leak.map(String)).join(', ') || `${Math.round(seen.size * G * G)} m² to walk on`);
  }
  await page.evaluate(() => window.__world.setPose(12, 1.52, -22.5, 270, 0)); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 3000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()); ok('keys: he walks along the market', w[0] < 10, JSON.stringify(w));
  const ra = st.hot.find(h => h.id === 'ra-ngoai'); await page.evaluate(p => { window.__world.setPose(p[0], 1.52, p[2] + 2.6, 0, -4); window.__world.renderOnce(); }, ra.pos); const xy = await page.evaluate(p => window.__world.project(...p), ra.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100); const card = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent })); await page.evaluate(() => { const x = document.querySelector('#card.on .x'); if (x) x.click(); });
  ok('one bright dot, `ra-ngoai`, at the way out to the street, and a tap opens its card', st.hot.length === 1 && ra.r === 0.5 && card.on && card.t === 'Lối ra', JSON.stringify(card));
  /* no hole under the horizon; the ceilings; both looks */
  const worst = {}, flat = [], bright = {}, holes = [];
  for (const day of DAYS) {
    await page.evaluate(d => window.__world.setPhase(d), day); const poses = [...Object.values(P.VIEWS).map(v => v.pose), [0, 1.55, 14, 0, 0], [30, 1.55, 20, 300, 0]];
    const h = await page.evaluate(poses => { const W = window.__world, sk = W.scene().getObjectByName('sky'), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), snap = () => { W.renderOnce(); g.fillStyle = '#000'; g.fillRect(0, 0, 240, 150); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data; }; W.setLook(''); W.hold(true); W.setFov(75); const out = poses.map(p => { W.setPose(...p); const a = snap().slice(); sk.visible = false; const b = snap().slice(); sk.visible = true; const cam = W.camera(); let n = 0; for (let k = 0; k < 36000; k++) { const i = k * 4; if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) <= 60) continue; const v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position).normalize(); if (v.y < -0.02) n++; } return n / 36000; }); W.hold(false); return out; }, poses); holes.push(...h);
    worst[day] = { calls: 0, tris: 0 }; for (const look of ['', 'hoat-hinh']) for (const [i, p] of poses.entries()) { const q = await page.evaluate(([p, look]) => { const W = window.__world; W.setLook(look); W.setFov(60); W.setPose(...p); W.renderOnce(); const info = W.info(), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const e = g.getImageData(0, 0, 120, 75).data, n = e.length / 4, l = []; let m = 0, bk = 0, w = 0, v = 0; for (let i = 0; i < e.length; i += 4) { const y = 0.2126 * e[i] + 0.7152 * e[i + 1] + 0.0722 * e[i + 2]; l.push(y); m += y / n; if (y < 6) bk++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { calls: info.calls, tris: info.tris, m: Math.round(m), black: bk / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [p, look]); worst[day].calls = Math.max(worst[day].calls, q.calls); worst[day].tris = Math.max(worst[day].tris, q.tris); if (!look) bright[day] = Math.max(bright[day] || 0, q.m); if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${day} ${i}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`); }
  }
  ok('no hole in the ground: under the horizon no sky is seen, on either day', holes.every(v => v < 0.0003), holes.map(v => (v * 100).toFixed(2)).join(' '));
  ok('a frame from every view, on both days, in both looks, stays under a place\'s ceiling (300 calls, 0.9 M triangles)', Object.values(worst).every(w => w.calls <= 300 && w.tris <= 900000), Object.entries(worst).map(([d, w]) => `${d}: at most ${w.calls} calls, ${w.tris} triangles`).join(' · '));
  ok('on both days, in both looks, a picture that is neither black nor burnt from every view', flat.length === 0, flat.join(' | ') || JSON.stringify(bright));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
  for (const [at, day, v] of [['2015-08-30T00:43', DAYS[0], 'bai-xe'], ['2022-01-31T03:57', DAYS[1], 'tuong-da']]) { const o = await open({ width: 390, height: 844, mobile: true }, { query: `?at=${at}` }), g = await o.page.evaluate(() => ({ phase: window.__world.phase(), pose: window.__world.pose() })), p = P.VIEWS[v].pose; ok(`come at ${at} (Vietnam's clock) he stands on ${day} at "${P.VIEWS[v].name}", on a telephone too`, g.phase === day && Math.hypot(g.pose[0] - p[0], g.pose[2] - p[2]) < 0.1 && o.logs.length === 0, `${g.phase} ${g.pose.map(r2)} ${o.logs.slice(0, 2).join(' ')}`); await o.ctx.close(); }
} catch (e) { ok('the browser run completed', false, String(e.message).split('\n')[0]); }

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
const cam = new THREE.PerspectiveCamera(70, Wd / Ht, place.near, place.far);
const SLOTS = ['map', 'emissiveMap', 'alphaMap', 'bumpMap', 'normalMap', 'roughnessMap', 'metalnessMap', 'aoMap', 'lightMap', 'envMap'];
const matsOf = x => (x.material ? [].concat(x.material) : []);
function enter(hour) {
  const scene = new THREE.Scene(), shared = { solids: [] }, lamps = [], cache = new Map();
  const ctx = { hot: [], spots: {}, clocks: [], hour,
    lampMat(c, k = 2, base = 0.9, day = 0) { const key = c + '|' + k + '|' + base + '|' + day; let m = cache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; cache.set(key, m); lamps.push(m); } return m; } };
  const live = place.build({ scene, shared, ctx, renderer, phase: window.__day }) || {};
  const light = setupLight(renderer, scene, place.lightOf(window.__day));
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
  for (const [day, hour] of [['2015-08-29', 'ngay'], ['2022-01-30', 'ngay']]) {
    const o = await page.evaluate(([h, v, d]) => { window.__day = d; return window.__run(h, v); }, [hour, views, day]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (hour === 'ngay') ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
    ok(`${day}, ${hour}: built, disposed as the world disposes it, built again — the same picture from all ${views.length} views`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join(), `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; solids/dots ${o.na} → ${o.nb}; left on the card after the dispose: ${o.after.geometries} geometries, ${o.after.textures} textures`);
  }
  ok('no errors on the rebuild page', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('rebuild run completed', false, String(e.message).split('\n')[0]); }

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

const failed = results.filter(r => r[0] === 'FAIL').length;
console.log(failed ? `${PLACE}: ${failed} FAILED` : `${PLACE}: all ${results.length} passed`);
await browser.close();
if (failed) process.exit(1);
