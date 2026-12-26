// Main Street in Garden Grove on his three evenings: holds what is built to the map, to where his own pictures have the lamps, the trees and the white house, and to showing no name.
// Run from the module's folder after a build: node places/main-street-garden-grove/checks.mjs  (modelled on places/phuoc-loc-tho/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'main-street-garden-grove';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
const DAYS = ['2021-10-09', '2021-12-05', '2022-12-23'];

let P, place, TH, SP;
try {
  P = await import('./plan.js'); const before = typeof document, mod = await import('./place.js'); place = mod.default; TH = (await import('./things.js')).THINGS; SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
const X = P.X, Z = P.Z, at = id => TH.find(t => t.id === id).at;
{
  const bad = [], ids = new Set(), M = place.meta;
  for (const t of TH) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!['ray', 'air', 'eye', 'even'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); if (t.src === 'ray' && !/IMG_\d{4}/.test(t.seen)) bad.push(`${t.id}: no picture`); if (t.src === 'eye' && !/IMG_\d{4}/.test(t.seen) && !t.guess) bad.push(`${t.id}: a guess that is not said`); if (t.day && t.day.some(d => !DAYS.includes(d))) bad.push(`${t.id}: of no day`); if (!Number.isFinite(t.at[0]) || !Number.isFinite(t.at[1])) bad.push(`${t.id}: stands nowhere`); }
  ok('every row says which picture has it and how its place was found; what no picture has says that it is a guess', bad.length === 0 && TH.length >= 100, bad.join(' | ') || `${TH.length} rows; ${['ray', 'air', 'eye', 'even'].map(s => s + ' ' + TH.filter(t => t.src === s).length).join(', ')}`);
  ok('three evenings, one block: 9/10/2021 (18:29), 5/12/2021 (19:05 and 19:18), 23/12/2022 (the clip at dusk), a button each, one hour, tz −14', M.phases.map(p => p.id).join() === DAYS.join() && M.hours.length === 1 && M.tz === -14 && DAYS.map(d => SP.filter(s => s.phase === d).length).join() === '2,6,2' && SP.every(s => s.taken.slice(0, 10) === s.phase), DAYS.map(d => `${d}: ${SP.filter(s => s.phase === d).map(s => s.id.slice(4) + ' ' + s.taken.slice(11)).join(', ')}`).join(' · '));
  const over = P.HOUSES.flatMap((h, i) => P.HOUSES.slice(i + 1).filter(g => g.s === h.s && Math.min(g.n[1], h.n[1]) - Math.max(g.n[0], h.n[0]) > 0.01).map(g => `${h.n} / ${g.n}`)), into = P.HOUSES.filter(h => (h.s === 'e' ? h.x < P.KERB.e + 3 : h.x > P.KERB.w - 3)); ok('the houses stand side by side, none in another, each with its pavement before it (3 m and more)', over.length === 0 && into.length === 0, over.concat(into.map(h => h.n)).join(' | ') || `${P.HOUSES.length} houses`);
  const files = fs.readdirSync(`places/${PLACE}`), src = files.filter(f => /\.js$/.test(f)).map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')), all = src.join('');
  ok('nothing is written on what is built, no shop is named, and the folder has no picture file', !/fillText|strokeText/.test(all) && !/ph[uú]c ?long|azteca|wharf|barcode|sweet ?tooth|thunderbird|kaye|louie|patisserie|aum beer|cafe\b/i.test(all) && !files.some(f => /\.(png|jpe?g|webp|gif|mp4|heic)$/i.test(f)), files.join(' '));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0;
  ok('the street is built and drawn in time (12 s here, in software)', took < 12000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.pause(true); });
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), pose: window.__world.pose(), phase: window.__world.phase() })), V0 = P.VIEWS['via-he'].pose;
  ok('it opens on the evening of 5/12/2021, on the pavement where he stood at 19:18', st.phase === DAYS[1] && Math.hypot(st.pose[0] - V0[0], st.pose[2] - V0[2]) < 0.05, JSON.stringify(st.pose));
  /* what his pictures show stands in them where they have it: read off each picture as parts of its width and height */
  const post = id => [X(at(id)[0]), P.KERB.y + 2.735, Z(at(id)[1])], foot = (id, y = P.KERB.y) => [X(at(id)[0]), y, Z(at(id)[1])], WH = P.HOUSES.find(h => h.white), corner = y => [X(WH.x), y, Z(WH.n[0])];
  const MARK = { lampE3: post('lamp-e3'), lampE6: post('lamp-e6'), lampE7: post('lamp-e7'), lampE8: post('lamp-e8'), lampE9: post('lamp-e9'), footE7: foot('lamp-e7'), footE8: foot('lamp-e8'), footE9: foot('lamp-e9'), treeE6: foot('tree-e6', 0.17), treeE7: foot('tree-e7', 0.17), wall: corner(P.KERB.y), top: corner(P.KERB.y + WH.h - 0.13), hydrant: foot('hydrant'), post2: foot('bollard-2', 0.05), pot3: foot('pot-3'), stop: foot('stop'), bin: foot('bin'), rail: [X(P.TERRACE.rail), P.KERB.y, Z(P.TERRACE.n[1])] };
  const WANT = [['IMG_8600', 'lampE7', 0.325, 0.371], ['IMG_8600', 'footE7', 0.316, 0.731], ['IMG_8600', 'lampE8', 0.438, 0.467], ['IMG_8600', 'treeE6', 0.103, 0.873], ['IMG_8600', 'hydrant', 0.901, 0.8], ['IMG_8600', 'top', 0.648, 0.425], ['IMG_8604', 'lampE7', 0.398, 0.385], ['IMG_8604', 'footE8', 0.501, 0.65], ['IMG_8604', 'wall', 0.72, 0.623], ['IMG_8604', 'stop', 0.843, 0.66], ['IMG_8606', 'lampE8', 0.29, 0.386], ['IMG_8606', 'footE8', 0.291, 0.696], ['IMG_8606', 'wall', 0.648, 0.605], ['IMG_8606', 'post2', 0.12, 0.655],
    ['IMG_8607', 'lampE9', 0.33, 0.368], ['IMG_8607', 'treeE7', 0.264, 0.637], ['IMG_8607', 'wall', 0.808, 0.611], ['IMG_8609', 'lampE9', 0.442, 0.438], ['IMG_8609', 'footE9', 0.434, 0.712], ['IMG_8609', 'treeE7', 0.234, 0.896], ['IMG_8609', 'pot3', 0.503, 0.683], ['IMG_1434', 'lampE6', 0.2875, 0.109], ['IMG_1434', 'treeE6', 0.922, 0.655], ['IMG_1434', 'bin', 0.732, 0.752], ['IMG_1434b', 'lampE7', 0.524, 0.369], ['IMG_1434b', 'bin', 0.164, 0.762], ['IMG_8213', 'lampE3', 0.068, 0.304], ['IMG_8213', 'rail', 0.721, 0.673]];
  const see = await page.evaluate(async ([list, MARK]) => { const W = window.__world, out = {}; for (const s of list) { await W.setPhase(s.phase); const k = s.wide || 4 / 3, D = 1280, long = D * k / Math.hypot(k, 1), short = D / Math.hypot(k, 1), w = s.up ? short : long, h = s.up ? long : short, f = s.mm / 43.27 * D, cam = W.camera(); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); cam.rotation.z = s.pose[5] * Math.PI / 180; cam.updateMatrixWorld(true); out[s.id] = Object.fromEntries(Object.entries(MARK).map(([q, p]) => { const v = cam.position.clone().set(...p).applyMatrix4(cam.matrixWorldInverse); return [q, v.z < 0 ? [0.5 + f * v.x / -v.z / w, 0.5 - f * v.y / -v.z / h] : null]; })); } return out; }, [SP, MARK]);
  const miss = WANT.map(([id, k, x, y]) => [id, k, see[id][k] ? see[id][k][0] - x : 9, see[id][k] ? see[id][k][1] - y : 9]); ok('the lamps, the trees, the white house\'s corner, the hydrant, the tubs stand in his pictures where they have them (within 3 % of the picture; the terrace within 4)', miss.every(m => Math.hypot(m[2], m[3]) < (m[0] === 'IMG_8213' ? 0.04 : 0.03)), `${miss.length} readings; ` + miss.map(m => `${m[0].slice(4)} ${m[1]} ${r3(m[2])}, ${r3(m[3])}`).join(' · '));
  /* where he may walk, on each evening */
  for (const day of DAYS) {
    const solids = await page.evaluate(async d => { await window.__world.setPhase(d); return window.__world.solids().map(s => ({ ...s })); }, day), G = 0.2, Rw = 0.19, B = P.BOUNDS, blocked = (x, z) => solids.some(b => b.y0 < 1.45 && b.y1 > 0.3 && (x - Math.min(b.x1, Math.max(b.x0, x))) ** 2 + (z - Math.min(b.z1, Math.max(b.z0, z))) ** 2 < Rw * Rw), s0 = P.VIEWS[place.start] ? P.VIEWS['via-he'].pose : P.VIEWS['via-he'].pose, seen = new Set(), q = [[Math.round(s0[0] / G), Math.round(s0[2] / G)]]; seen.add(q[0].join());
    while (q.length) { const [i, j] = q.pop(); for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + d], x = k[0] * G, z = k[1] * G; if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || seen.has(k.join()) || blocked(x, z)) continue; seen.add(k.join()); q.push(k); } }
    const reach = (x, z) => { for (let a = -2; a <= 2; a++) for (let d = -2; d <= 2; d++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + d].join())) return true; return false; }, bad = [...SP.filter(s => s.phase === day).map(s => [s.id, s.pose]), ...Object.entries(P.VIEWS).map(([k, v]) => [k, v.pose])].filter(([, p]) => blocked(p[0], p[2]) || !reach(p[0], p[2])).map(([k]) => k);
    const leak = P.HOUSES.map(h => [X(h.s === 'e' ? h.x + 4.5 : h.x - 4.5), Z((h.n[0] + h.n[1]) / 2)]).filter(([x, z]) => x > B.x0 && x < B.x1 && z > B.z0 && z < B.z1 && reach(x, z));
    ok(`${day}: he stands in nothing at any of his standpoints and named places, can walk to every one, and through no wall`, bad.length === 0 && leak.length === 0, bad.concat(leak.map(String)).join(', ') || `${Math.round(seen.size * G * G)} m² to walk on`);
  }
  await page.evaluate(d => window.__world.setPhase(d), DAYS[1]); await page.evaluate(() => window.__world.setPose(3, 1.63, 20, 0, 0)); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 3000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()); ok('keys: he walks up the pavement', w[2] < 17.5, JSON.stringify(w.map(r2)));
  const ra = st.hot.find(h => h.id === 'ra-ngoai'); await page.evaluate(p => { window.__world.setPose(p[0] - 2.6, 1.52, p[2], 90, -4); window.__world.renderOnce(); }, ra.pos); const xy = await page.evaluate(p => window.__world.project(...p), ra.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100); const card = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: (document.querySelector('#card h2, #card h3') || {}).textContent })); await page.evaluate(() => { const c = document.querySelector('#card button'); if (c) c.click(); });
  ok('one bright dot, `ra-ngoai`, in the way to the car park, and a tap opens its card', st.hot.length === 1 && ra.r === 0.5 && card.on && card.t === 'Lối ra', JSON.stringify(card));
  /* no hole under the horizon (at night the sky is as dark as a hole would be: it is painted green for the count); the ceilings; both looks */
  const poses = [...Object.values(P.VIEWS).map(v => v.pose), [-14, 1.6, 0, 90, -4], [-6, 1.6, 30, 180, -2], [12, 1.6, -12, 270, -3]];
  const sky = await page.evaluate(poses => { const W = window.__world, sk = W.scene().getObjectByName('sky'), was = sk.material, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), flat = was.clone(); flat.fragmentShader = 'void main(){ gl_FragColor = vec4(0.0, 1.0, 0.0, 1.0); }'; W.setLook(''); W.hold(true); W.setFov(75); const hide = ['bulbs', 'pools', 'wash', 'fronts'].map(n => W.scene().getObjectByName(n)); sk.material = flat; for (const o of hide) o.visible = false; const out = poses.map(p => { W.setPose(...p); W.renderOnce(); const cam = W.camera(); g.fillStyle = '#000'; g.fillRect(0, 0, 240, 150); g.drawImage(src, 0, 0, 240, 150); const a = g.getImageData(0, 0, 240, 150).data; let n = 0, up = 0; for (let k = 0; k < 36000; k++) { const i = k * 4; if (!(a[i + 1] > 200 && a[i] < 60 && a[i + 2] < 60)) continue; const v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position).normalize(); if (v.y < -0.015) n++; else up++; } return [n / 36000, up / 36000]; }); sk.material = was; for (const o of hide) o.visible = true; W.hold(false); return out; }, poses);
  ok('no hole in the ground: under the horizon no sky is seen (the same count finds it above)', sky.every(v => v[0] < 0.0003) && sky.some(v => v[1] > 0.1), sky.map(v => (v[0] * 100).toFixed(2)).join(' ') + ' % · above ' + sky.map(v => Math.round(v[1] * 100)).join(' ') + ' %');
  const worst = {}, flat = [], third = {};
  for (const day of DAYS) { worst[day] = { calls: 0, tris: 0 }; for (const look of ['', 'hoat-hinh']) for (const [i, p] of poses.entries()) {
    const q = await page.evaluate(async ([d, look, p]) => { const W = window.__world; if (W.phase() !== d) await W.setPhase(d); W.setLook(look); W.setFov(60); W.setPose(...p); W.renderOnce(); const info = W.info(), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.fillRect(0, 0, 120, 75); g.drawImage(src, 0, 0, 120, 75); const e = g.getImageData(0, 0, 120, 75).data, n = e.length / 4, l = []; let m = 0, w = 0, v = 0; for (let i = 0; i < e.length; i += 4) { const y = 0.2126 * e[i] + 0.7152 * e[i + 1] + 0.0722 * e[i + 2]; l.push(y); m += y / n; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; l.sort((a, b) => a - b); return { calls: info.calls, tris: info.tris, m, white: w / n, sd: Math.sqrt(v), low: l.slice(0, n / 3 | 0).reduce((a, b) => a + b, 0) / (n / 3 | 0) }; }, [day, look, p]);
    worst[day].calls = Math.max(worst[day].calls, q.calls); worst[day].tris = Math.max(worst[day].tris, q.tris); if (!look) third[day] = Math.min(third[day] || 99, r2(q.low)); if (q.low < (day === DAYS[1] ? 10 : 12) || q.m < 28 || q.m > 200 || q.white > 0.08 || q.sd < 10) flat.push(`${day} ${i}${look ? ' (' + look + ')' : ''}: darkest third ${r2(q.low)}, mean ${r2(q.m)}, white ${r2(q.white * 100)} %, spread ${r2(q.sd)}`); } }
  ok('a frame from every view, on the three evenings, in both looks, stays under a place\'s ceiling (300 calls, 0.9 M triangles)', Object.values(worst).every(w => w.calls <= 300 && w.tris <= 900000), Object.entries(worst).map(([d, w]) => `${d}: at most ${w.calls} calls, ${w.tris} triangles`).join(' · '));
  ok('an evening that can still be read: from every view, in both looks, the darkest third of the picture no darker than in the darkest of his own of 5/12/2021 (12 of 255; two less allowed), nothing burnt', flat.length === 0, flat.join(' | ') || JSON.stringify(third));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
  for (const [when, day, v] of [['2021-10-10T08:29', DAYS[0], 'hien-quan'], ['2021-12-06T10:18', DAYS[1], 'via-he'], ['2022-12-24T08:10', DAYS[2], 'canh-cot-den']]) { const o = await open({ width: 390, height: 844, mobile: true }, { query: `?at=${when}` }), g = await o.page.evaluate(() => ({ phase: window.__world.phase(), pose: window.__world.pose() })), p = P.VIEWS[v].pose; ok(`come at ${when} (Vietnam's clock) he stands on ${day} at "${P.VIEWS[v].name}", on a telephone too`, g.phase === day && Math.hypot(g.pose[0] - p[0], g.pose[2] - p[2]) < 0.1 && o.logs.length === 0, `${g.phase} ${g.pose.map(r2)} ${o.logs.slice(0, 2).join(' ')}`); await o.ctx.close(); }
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
  for (const [day, hour] of DAYS.map(d => [d, 'toi'])) {
    const o = await page.evaluate(([h, v, d]) => { window.__day = d; return window.__run(h, v); }, [hour, views, day]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 6).length;
    if (day === DAYS[0]) ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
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
