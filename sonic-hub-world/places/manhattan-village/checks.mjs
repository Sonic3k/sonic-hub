// The hall of a mall, seen on one afternoon: holds what is built to the solve of his seven pictures, and to showing no name, sign or person.
// Run from the module's folder after a build: node places/manhattan-village/checks.mjs  (modelled on places/seven-leaves-torrance/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'manhattan-village';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, near = (a, b, e = 0.011) => Math.abs(a - b) <= e;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));

let P, place, TH, SP;
try {
  P = await import('./plan.js'); const before = typeof document; place = (await import('./place.js')).default; TH = (await import('./things.js')).THINGS; SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
{
  const bad = [], ids = new Set(), M = place.meta;
  for (const t of TH) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); if (t.at[0] < P.W.L || t.at[0] > P.W.R2 || t.at[1] < P.END.far || t.at[1] > P.END.back) bad.push(`${t.id}: outside the hall`); }
  ok('every row names its picture, says how its place was found, and stands in the hall', bad.length === 0 && TH.length >= 30, bad.join(' | ') || `${TH.length} rows; ${['solve', 'ray', 'eye'].map(s => s + ' ' + TH.filter(t => t.src === s).length).join(', ')}`);
  ok('the hall as solved: a beam every 2.005 m, its underside 5.73 m up; a skylight every four beams, the last after three', near(P.BEAM.d, 2.005, 0.02) && near(P.BEAM.y, 5.73, 0.05) && P.SKY.at.slice(1).map((k, i) => k - P.SKY.at[i]).join() === '4,4,4,4,4,4,4,3');
  ok('his seven standpoints lie in the hall where he may walk, at a man\'s eye, all looking one way, on 18/9/2022 from 15:36 to 15:38', SP.length === 7 && SP.every(s => s.pose[0] >= P.WALK.x0 && s.pose[0] <= P.WALK.x1 && s.pose[2] >= P.WALK.z0 && s.pose[2] <= P.WALK.z1 && s.pose[1] > 1.45 && s.pose[1] < 1.6 && Math.abs(((s.pose[3] + 180) % 360) - 180) < 15 && /^2022-09-18T15:3[678]$/.test(s.taken)));
  ok('one afternoon: one hour, the year 2022, tz −14; he comes in where he stood for his first picture', M.hours.length === 1 && M.years.from === 2022 && M.years.to === 2022 && M.tz === -14 && place.start === 'cua' && near(P.VIEWS.cua.pose[0], SP[0].pose[0], 0.02) && near(P.VIEWS.cua.pose[2], SP[0].pose[2], 0.02) && near(P.VIEWS.cua.pose[3], SP[0].pose[3], 0.1));
  const src = ['hall.js', 'things.js', 'meta.js', 'cards.js'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('');
  ok('no name, word or mark of a shop: no text is put on any canvas, and none is named in the place\'s own words', !/fillText|strokeText/.test(src) && !/pottery|victoria|sephora|\bgap\b|\bvans\b|apple|stein|ruah|williams|corepower|cyclebar/i.test(src));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0;
  ok('the hall is built and drawn in time (12 s here, in software)', took < 12000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => window.__world.hideIntro());
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), solids: window.__world.solids().map(s => ({ ...s })), pose: window.__world.pose(), where: window.__world.live().hall.where }));
  ok('it opens where he stood for his first picture', Math.hypot(st.pose[0] - P.VIEWS.cua.pose[0], st.pose[2] - P.VIEWS.cua.pose[2]) < 0.01, JSON.stringify(st.pose));
  /* things: where their rows say, on the floor; none in a wall */
  const off = []; for (const t of TH) { const b = st.where[t.id]; if (!b || b[0] > b[3]) { off.push(`${t.id}: not drawn`); continue; } if (Math.abs(b[1]) > 0.02 || b[1] < -0.001) off.push(`${t.id}: its foot at ${r2(b[1])}`); if (t.kind !== 'planter' && (t.at[0] < b[0] - 0.03 || t.at[0] > b[3] + 0.03 || t.at[1] < b[2] - 0.03 || t.at[1] > b[5] + 0.03)) off.push(`${t.id}: not where its row says`); }
  ok(`each of the ${TH.length} things stands on the floor where its row says: nothing floats, nothing sinks`, off.length === 0, off.join(' | '));
  /* he can walk from the first standpoint to the last, and stands in nothing at any of them */
  const Rw = 0.19, G = 0.1, B = place.bounds, blocked = (x, z) => st.solids.some(b => b.y0 < 1.45 && b.y1 > 0.3 && (x - Math.min(b.x1, Math.max(b.x0, x))) ** 2 + (z - Math.min(b.z1, Math.max(b.z0, z))) ** 2 < Rw * Rw), seen = new Set(), c = P.VIEWS.cua.pose, q = [[Math.round(c[0] / G), Math.round(c[2] / G)]]; seen.add(q[0].join());
  while (q.length) { const [i, j] = q.pop(); for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + d], x = k[0] * G, z = k[1] * G; if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || seen.has(k.join()) || blocked(x, z)) continue; seen.add(k.join()); q.push(k); } }
  const reach = (x, z) => { for (let a = -2; a <= 2; a++) for (let d = -2; d <= 2; d++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + d].join())) return true; return false; }, miss = SP.filter(s => blocked(s.pose[0], s.pose[2]) || !reach(s.pose[0], s.pose[2])).map(s => s.id), leak = [[-4.5, -20], [-3.2, -8], [7.2, -30], [6.6, -50], [6.3, -10]].filter(([x, z]) => reach(x, z)).map(String);
  ok('he can walk from the first standpoint to every other, stands in nothing at any, and passes no wall or window', miss.length === 0 && leak.length === 0, miss.concat(leak).join(' | ') || `${seen.size} cells of 10 cm`);
  await page.focus('#scene'); await page.evaluate(() => window.__world.setPose(4.2, 1.52, 0, 0, 0)); await page.keyboard.down('KeyW'); await step(page, 3000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()); ok('keys: he walks down the hall', w[2] < -3, JSON.stringify(w));
  /* the one dot: the way out */
  const ra = st.hot.find(h => h.id === 'ra-ngoai'); await page.evaluate(() => { window.__world.setPose(3.0, 1.52, -0.2, 180, 0); window.__world.renderOnce(); }); const xy = await page.evaluate(p => window.__world.project(...p), ra.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100); const card = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent })); await page.evaluate(() => { const x = document.querySelector('#card.on .x'); if (x) x.click(); });
  ok('one bright dot, `ra-ngoai`, r 0.5, on the plain wall behind him, and a tap opens its card', st.hot.length === 1 && ra.r === 0.5 && ra.pos[2] > 1 && card.on && card.t === 'Lối ra', JSON.stringify(card));
  /* no hole: from every standpoint the sky is seen only through the skylights (a pixel of sky whose ray does not pass a skylight's opening in the ceiling is a hole) */
  const sky = await page.evaluate(([poses, holes, ceil]) => { const W = window.__world, sc = W.scene(), sk = sc.getObjectByName('sky'), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), snap = () => { W.renderOnce(); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data; }; W.hold(true); W.setFov(75); const out = poses.map(p => { W.setPose(...p); const a = snap().slice(); sk.visible = false; const b = snap().slice(); sk.visible = true; const cam = W.camera(); let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 60) { const k = i / 4, v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position), t = (ceil - cam.position.y) / v.y, x = cam.position.x + v.x * t, z = cam.position.z + v.z * t; if (!(v.y > 0 && holes.some(q => x > q[0] - 0.15 && x < q[1] + 0.15 && z < q[2] + 0.35 && z > q[3] - 0.35))) n++; } return n / (a.length / 4); }); W.hold(false); return out; }, [[...SP.map(s => [s.pose[0], s.pose[1], s.pose[2], s.pose[3], s.pose[4]]), [0, 1.52, -20, 90, -5], [0, 1.52, -20, 270, -5], [0, 1.52, -50, 90, -5], [0, 1.52, -50, 270, -5], [2, 1.52, -30, 180, -5], [2, 1.52, -18, 90, -5], [2, 1.52, -23, 90, -5], [0, 1.52, -56, 315, -5], [2, 1.52, -8, 180, -5]], P.SKY.at.map(k => { const z = P.beamZ(k) - P.BEAM.w / 2 - 0.12; return [P.SKY.x0, P.SKY.x1, z, z - P.SKY.len]; }), P.CEIL]);
  ok('no hole in the shell: along the hall and to both sides, no sky is seen but through the skylights', sky.every(v => v < 0.0003), sky.map(v => (v * 100).toFixed(2) + ' %').join(' '));
  let worst = { calls: 0, tris: 0 }; for (const p of [...Object.values(place.views).map(v => v.pose), [0, 1.52, -30, 180, 0], [2, 1.52, -50, 180, 0]]) { const i = await page.evaluate(p => { const W = window.__world; W.setPose(...p); W.renderOnce(); return W.info(); }, p); worst = { calls: Math.max(worst.calls, i.calls), tris: Math.max(worst.tris, i.tris) }; }
  ok('a frame from every view stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls, ${worst.tris} triangles`);
  const flat = [];
  for (const look of ['', 'hoat-hinh']) for (const s of SP) {
    const q = await page.evaluate(([s, look]) => { const W = window.__world; W.setLook(look); W.setFov(s.mm < 20 ? 80 : 50); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(0, 0, 120, 75).data, n = d.length / 4, l = []; let m = 0, k = 0, w = 0, v = 0; for (let i = 0; i < d.length; i += 4) { const y = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; l.push(y); m += y / n; if (y < 6) k++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: k / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [s, look]);
    if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok(`from each of the ${SP.length} standpoints, in both looks, a picture that is neither black nor burnt`, flat.length === 0, flat.join(' | '));
  /* what each picture shows stands in the frame from its standpoint */
  await page.evaluate(() => window.__world.setLook('')); const gone = [];
  for (const s of SP) { const inn = await page.evaluate(([s, ts]) => { const W = window.__world, up = !!s.up, h = up ? 800 : 600, f = s.mm / 43.27 * 1000, a = (up ? 600 : 800) / 2 / f, b = h / 2 / f; W.setFov(60); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); const cam = W.camera(); cam.updateMatrixWorld(); return ts.map(([id, q]) => { let on = false; for (let i = 0; i < 125; i++) { const v = cam.position.clone().set(q[0] + (q[3] - q[0]) * (i % 5) / 4, q[1] + (q[4] - q[1]) * ((i / 5 | 0) % 5) / 4, q[2] + (q[5] - q[2]) * (i / 25 | 0) / 4).applyMatrix4(cam.matrixWorldInverse); if (v.z < 0 && Math.abs(v.x / -v.z) < a && Math.abs(v.y / -v.z) < b) on = true; } return [id, on]; }).filter(q => !q[1]).map(q => q[0]); }, [s, TH.filter(t => t.seen.includes(s.id.slice(4))).map(t => { return [t.id, st.where[t.id]]; })]); if (inn.length) gone.push(`${s.id}: ${inn.join(', ')}`); }
  ok('every thing a row says a picture shows is, whole or in part, in the frame from where that picture was taken', gone.length === 0, gone.join(' | '));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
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
  for (const hour of ['chieu']) {
    const o = await page.evaluate(([h, v]) => window.__run(h, v), [hour, views]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (hour === 'chieu') ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
    ok(`${hour}: built, disposed as the world disposes it, built again — the same picture from all ${views.length} views`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join(), `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; solids/dots ${o.na} → ${o.nb}; left on the card after the dispose: ${o.after.geometries} geometries, ${o.after.textures} textures`);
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
