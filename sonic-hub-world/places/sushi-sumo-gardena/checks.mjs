// A seat at a conveyor sushi counter: holds what is built to its measures, the belt to his clip, and the dark to what his pictures do not show.
// Run from the module's folder after a build: node places/sushi-sumo-gardena/checks.mjs  (modelled on places/seven-leaves-torrance/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'sushi-sumo-gardena';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, near = (a, b, e = 0.011) => Math.abs(a - b) <= e;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));

/* ── in Node: the plan, the rows, and that reading the module makes nothing ── */
let P, place, TH, SP;
try {
  P = await import('./plan.js'); const before = typeof document; place = (await import('./place.js')).default; TH = await import('./things.js'); SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
{
  const R = TH.BELT_ROW, bad = [], ids = new Set(), M = place.meta;
  for (const t of [...R, ...TH.THINGS]) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); }
  ok('every row, on the belt and off it, names its picture and says how its place was found', bad.length === 0, bad.join(' | ') || `${R.length} on the belt, ${TH.THINGS.length} that stand still; ${[...R, ...TH.THINGS].filter(t => t.guess).length} carry a guess`);
  const gaps = R.slice(1).map((t, i) => R[i].s - t.s);
  ok('the belt as measured from his clip: 8.2 cm a second; 23 things in their order, 9 to 18 cm apart, 14 on the mean', near(P.RUN.v, 0.082, 0.001) && R.length === 23 && gaps.every(g => g > 0.09 && g < 0.18) && near(gaps.reduce((a, g) => a + g) / gaps.length, 0.139, 0.003), `${gaps.map(g => Math.round(g * 100)).join(' ')} cm`);
  const at = SP.map(s => TH.beltAt(s.taken)), clock = [-17, -11, -8];
  ok('one belt for all his pictures: by it the three photographs fall within a second of what the camera\'s clock says', clock.every((c, i) => Math.abs(at[i] - c) < 1) && at.slice(3).join() === '1.8,3.6,5.4,7.2', at.join(' '));
  const [a, b] = P.ENDS, far = P.along(a), near0 = P.along(0), step = 0.01; let jump = 0; for (let s = a; s < b; s += step) { const p = P.along(s), q = P.along(s + step); jump = Math.max(jump, Math.abs(Math.hypot(p[0] - q[0], p[1] - q[1]) - step)); }
  ok('the belt\'s path is one unbroken line: from the far side, down his left, round the corner and past him to the right', jump < 0.0005 && near(near0[0], 0) && near(near0[1], P.BELT.ZF) && near(far[1], P.BELT.ZB) && P.along(b)[0] > 1, `${r2(b - a)} m`);
  ok('a seat, one evening: `still`, one hour, the year 2022, tz −14; he comes in at his seat', M.still === true && M.hours.length === 1 && M.years.from === 2022 && M.years.to === 2022 && M.tz === -14 && place.start === 'cua' && Object.values(place.views).every(v => v.pose.slice(0, 3).every((c, i) => near(c, P.SEAT[i], 1e-6))));
  const mean = [0, 1, 2].map(i => SP.slice(0, 3).reduce((s, q) => s + q.pose[i], 0) / 3);
  ok('his seat is where the three photographs were taken from, on the mean, to 2 cm', mean.every((c, i) => near(c, P.SEAT[i], 0.02)), mean.map(r2).join(' '));
}
const STAND = { bang: [[330, -20], 'Băng chuyền'], ban: [[8, -40], 'Trên bàn'], dia: [[352, -12], 'Chồng đĩa'], 'ben-kia': [[12, -9], 'Bên kia quầy'], 'ra-ngoai': [[108, -4], 'Lối ra'] };   // which way he looks to touch each bright dot
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const { page, ctx, logs } = await open({ width: 960, height: 600 });
  const say = await page.evaluate(() => ({ hint: document.querySelector('#intro .dim').textContent, walk: document.getElementById('go-walk').textContent, aria: document.getElementById('scene').getAttribute('aria-label') }));
  ok('the page says nothing of walking: he can only look and touch', !/đi tới|đẩy để đi|Tự đi/.test(say.hint + say.walk + say.aria) && /Kéo để nhìn quanh/.test(say.hint), JSON.stringify(say));
  await page.evaluate(() => window.__world.hideIntro());
  const S = P.SEAT, pose = () => page.evaluate(() => window.__world.pose()), hot = await page.evaluate(() => window.__world.hot()), here = p => near(p[0], S[0]) && near(p[1], S[1]) && near(p[2], S[2]);
  ok('he sits at his seat', here(await pose()), JSON.stringify(await pose()));

  /* he does not leave it, whatever he does; and he can look all round */
  await page.focus('#scene'); const kept = [];
  for (const k of ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'ArrowUp', 'ArrowDown']) { await page.keyboard.down('ShiftLeft'); await page.keyboard.down(k); await step(page, 1500); await page.keyboard.up(k); await page.keyboard.up('ShiftLeft'); if (!here(await pose())) kept.push(k); }
  await page.mouse.move(480, 300); await page.mouse.wheel(0, -900); await step(page, 300); if (!here(await pose())) kept.push('the wheel');
  await page.mouse.click(700, 560); await step(page, 2500); if (!here(await pose())) kept.push('a tap below');
  await page.evaluate(() => document.querySelector('#card.on .x')?.click());
  const h0 = (await pose())[3]; await page.keyboard.down('ArrowRight'); await step(page, 1000); await page.keyboard.up('ArrowRight'); const h1 = (await pose())[3];
  await page.mouse.move(700, 300); await page.mouse.down(); await page.mouse.move(400, 260, { steps: 6 }); await page.mouse.up(); const h2 = (await pose())[3];
  ok('nothing takes him off his seat (W A S D, the arrows, Shift, the wheel, a tap); the arrows and a drag turn his head', kept.length === 0 && Math.abs(((h1 - h0 + 540) % 360) - 180) > 60 && h2 !== h1 && here(await pose()), kept.join(', ') || `${h0}° → ${h1}° → ${h2}°`);
  { const t = await open({ width: 390, height: 844, mobile: true }); await t.page.evaluate(() => window.__world.hideIntro());
    const r = await t.page.evaluate(() => { const c = document.getElementById('scene'), W = window.__world, ev = (n, x, y) => c.dispatchEvent(new PointerEvent(n, { pointerId: 5, pointerType: 'touch', clientX: x, clientY: y, bubbles: true, cancelable: true, button: 0 })), a = W.pose(); ev('pointerdown', 80, 700); ev('pointermove', 80, 640); ev('pointermove', 130, 640); const ring = getComputedStyle(document.getElementById('stick')).display; for (let i = 0; i < 40; i++) W.step(0.05); ev('pointerup', 130, 640); return { a, b: W.pose(), ring }; });
    ok('on a telephone the left thumb looks round like the right one: no ring to push', r.ring === 'none' && here(r.b) && r.b[3] !== r.a[3], JSON.stringify(r)); await t.ctx.close(); }

  const tapped = [];
  for (const [id, [[h, p], title]] of Object.entries(STAND)) {
    const d = hot.find(q => q.id === id); if (!d) { tapped.push(`${id}: no dot`); continue; } await page.evaluate(([S, h, p]) => { window.__world.setPose(...S, h, p); window.__world.renderOnce(); }, [S, h, p]);
    const xy = await page.evaluate(p => window.__world.project(...p), d.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100);
    const c = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card').textContent })); if (!c.on || c.t !== title) tapped.push(`${id}: ${c.on ? c.t : 'no card'} at ${xy.map(Math.round)}`); else if (!/[ăâđêôơưạ-ỹ]/.test(c.b)) tapped.push(`${id}: not Vietnamese`);
    if (c.on) await page.evaluate(() => document.querySelector('#card .x').click());
  }
  ok(`a tap on each of the ${Object.keys(STAND).length} dots opens its card`, tapped.length === 0 && hot.length === Object.keys(STAND).length, tapped.join(' | ') || `${hot.length} dots`);

  /* the belt runs as his clip shows it */
  const run = await page.evaluate(() => { const W = window.__world, L = W.live(), S = L.seat, snap = () => Object.fromEntries(S.rides().map(r => [r.id + (r.s < -2 ? '·far' : ''), r])); L.setDate('2022-04-16T19:32:06'); const a = snap(), still = JSON.stringify(S.where), m0 = [...S.leaves.instanceMatrix.array.slice(12, 15)]; for (let i = 0; i < 100; i++) W.step(0.05); const b = snap(), ds = Object.keys(a).filter(k => b[k] && Math.abs(b[k].s - a[k].s) < 1).map(k => b[k].s - a[k].s); return { ds, n: Object.keys(a).length, still: still === JSON.stringify(S.where), leaf: m0.join() !== [...S.leaves.instanceMatrix.array.slice(12, 15)].join() }; });
  ok('in five seconds everything on the belt goes 41 cm on, all together, and nothing else moves', run.ds.length >= 20 && run.ds.every(d => near(d, 5 * P.RUN.v, 0.002)) && run.still, `${run.ds.length} things, ${r2(Math.min(...run.ds) * 100)}…${r2(Math.max(...run.ds) * 100)} cm`);
  const row = await page.evaluate(ts => { const W = window.__world, L = W.live(); return ts.map(t => { L.setDate(t); return L.seat.rides().filter(r => r.s > -1.3 && r.s < 0.7).sort((p, q) => q.s - p.s).map(r => [r.id, r.s]); }); }, SP.map(s => s.taken));
  const first = { IMG_0049: [['roll-red-1', 0.071], ['roll-yellow-1', -0.082], ['gyoza-1', -0.238]], IMG_0050: [['avocado', 0.110], ['shumai', -0.017], ['gyoza-2', -0.150], ['sandwich-1', -0.306]], IMG_0051: [['gyoza-2', 0.130], ['sandwich-1', -0.020], ['roll-red-2', -0.200], ['gyoza-3', -0.364], ['straws-2', -0.716]], 'IMG_0052@1.8': [['gyoza-5', -0.003], ['ginger-1', -0.135], ['roll-yellow-2', -0.255]], 'IMG_0052@3.6': [['ginger-1', 0.016], ['eggrolls', -0.254]], 'IMG_0052@5.4': [['ginger-1', 0.159], ['roll-yellow-2', 0.032], ['onions', -0.233], ['edamame', -0.557]], 'IMG_0052@7.2': [['eggrolls', 0.043], ['sandwich-2', -0.250], ['ginger-2', -0.562]] };
  const off = SP.flatMap((s, i) => first[s.id].map(([id, v]) => { const r = row[i].find(q => q[0] === id); return r ? [`${s.id} ${id}`, Math.abs(r[1] - v)] : [`${s.id} ${id} NOT THERE`, 9]; }));
  ok('at the moment of each of his seven pictures the things are where that picture shows them, to 5 cm', off.every(o => o[1] < 0.05), off.filter(o => o[1] >= 0.05).map(o => o.join(' ')).join(' | ') || `${off.length} places read off his pictures; the worst ${r2(Math.max(...off.map(o => o[1])) * 100)} cm off`);
  const whole = await page.evaluate(([a, b]) => { const W = window.__world, S = W.live().seat, bad = []; for (let t = 0; t < 45; t += 1.5) { S.setDate(t); const v = S.rides().map(r => r.s).sort((p, q) => p - q); for (let i = 1; i < v.length; i++) if (v[i] - v[i - 1] < 0.085 || v[i] - v[i - 1] > 0.185) bad.push(`${t}s: ${(v[i] - v[i - 1]).toFixed(3)}`); if (v[0] > a + 0.19 || v[v.length - 1] < b - 0.19) bad.push(`${t}s: an empty end`); } return bad; }, P.ENDS);
  ok('through a whole round of the row the belt is never bare and nothing rides on another', whole.length === 0, whole.slice(0, 5).join(' | '));

  /* things in their places, none in another, none sunk in the wood */
  const w = await page.evaluate(() => window.__world.live().seat.where), bad = []; for (const t of TH.THINGS) { const b = w[t.id]; if (!b || b[0] > b[3]) { bad.push(`${t.id}: not drawn`); continue; } if (t.at[0] < b[0] - 0.02 || t.at[0] > b[3] + 0.02 || t.at[1] < b[2] - 0.03 || t.at[1] > b[5] + 0.03) bad.push(`${t.id}: not where its row says`); if (Math.abs(b[1] - P.COUNTER - (t.y ?? 0)) > 0.012 && t.kind !== 'under') bad.push(`${t.id}: its foot at ${r2(b[1] - P.COUNTER)}`); }
  ok(`each of the ${TH.THINGS.length} things that stand still is where its row says, on what it stands on`, bad.length === 0, bad.join(' | '));

  /* NOT SEEN is dark */
  const look = await page.evaluate(S => { const W = window.__world, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'), sp = []; W.scene().traverse(o => { if (o.isSprite) sp.push(o); }); const at = (h, p) => { W.setPose(...S, h, p); for (const s of sp) s.material.opacity = 0; W.renderOnce(); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(48, 30, 24, 15).data; let m = 0; for (let i = 0; i < d.length; i += 4) m = Math.max(m, (d[i] + d[i + 1] + d[i + 2]) / 3); return Math.round(m); }, out = { dark: [], lit: [] }; for (const q of [[90, 0], [135, -20], [180, 0], [180, -45], [225, -10], [270, 0], [100, -40], [0, 45], [40, 40], [300, 30]]) out.dark.push([...q, at(...q)]); for (const q of [[0, -20], [330, -20], [20, -30], [350, -45], [5, -8]]) out.lit.push([...q, at(...q)]); for (const s of sp) s.material.opacity = 0.9; return out; }, S);
  ok('NOT SEEN is dark: behind him, to the sides beyond his pictures and above them there is nothing; where they looked there is light', look.dark.every(q => q[2] <= 6) && look.lit.every(q => q[2] > 90), JSON.stringify(look));

  let worst = { calls: 0, tris: 0 }; for (let t = 0; t < 40; t += 8) for (const v of Object.keys(place.views)) { const i = await page.evaluate(([n, t]) => { const W = window.__world; W.live().seat.setDate(t); W.goto(n); W.renderOnce(); return W.info(); }, [v, t]); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${v} ${t} s` }; worst.tris = Math.max(worst.tris, i.tris); }
  ok('a frame from every view, the belt anywhere, stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls (${worst.at}), ${worst.tris} triangles`);
  const flat = [];
  for (const look of ['', 'hoat-hinh']) for (const s of SP) {
    const q = await page.evaluate(([s, look]) => { const W = window.__world; W.setLook(look); W.live().setDate(s.taken); W.setFov(s.wide === 0.75 ? 65 : 75); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(18, 10, 84, 55).data, n = d.length / 4, l = []; let m = 0, k = 0, w = 0, v = 0; for (let i = 0; i < d.length; i += 4) { const y = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; l.push(y); m += y / n; if (y < 6) k++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: k / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [s, look]);
    if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok(`from each of the ${SP.length} standpoints, in both looks, the middle of the picture is neither black nor burnt`, flat.length === 0, flat.join(' | '));
  // (the question of tools/lookcheck.mjs, with the place's clock held as that tool holds it: __world.hold)
  const back = await page.evaluate(() => { const W = window.__world, S = W.live().seat, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), grab = () => { S.setDate(3); W.renderOnce(); W.renderOnce(); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data.slice(); }, off = (a, b) => { let m = 0; for (let i = 0; i < a.length; i++) m += Math.abs(a[i] - b[i]) / a.length; return m; }; W.setLook(''); W.setFov(65); W.goto('cua'); W.renderOnce(); W.hold(true); const a = grab(); W.setLook('hoat-hinh'); const drawn = grab(); W.setLook(''); const b = grab(); const s0 = S.time(); W.step(0.5); const stood = S.time() === s0; W.hold(false); W.step(0.5); return { back: off(a, b), look: off(a, drawn), stood, goes: S.time() - s0 }; });
  ok('from the drawn look back to plain, the clock held: the very same picture; let go, the belt runs on', back.back < 0.5 && back.look > 3 && back.stood && Math.abs(back.goes - 0.5) < 0.01, `off by ${back.back.toFixed(3)} of 255; the look itself differs by ${back.look.toFixed(1)}`);
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
} catch (e) { ok('the browser run completed', false, String(e.message).split('\n')[0]); }

/* ── no mark of the shop, no word, and nobody ── */
{
  const src = ['room.js', 'things.js'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('');
  ok('no name, word or mark is drawn at the seat (no text is put on any canvas)', !/fillText|strokeText/.test(src) && !/sumo|kikkoman|nigori/i.test(src));
}

/* ── a place that is not a seat still walks: the engine's `still` is off unless a place says so ── */
{
  const { page, ctx } = await openPage(browser, { width: 640, height: 400, place: 'seven-leaves-torrance' }); await page.evaluate(() => { window.__world.hideIntro(); window.__world.setPose(1.0, 1.52, 4.1, 90, 0); }); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 1000); await page.keyboard.up('KeyW');
  const r = await page.evaluate(() => ({ p: window.__world.pose(), t: document.getElementById('go-walk').textContent, h: document.querySelector('#intro .dim').textContent })); ok('a place that is no seat walks and says so as before', r.p[0] > 1.5 && r.t === 'Tự đi' && /chạm sàn để đi tới · ngón trái đẩy để đi/.test(r.h), JSON.stringify(r)); await ctx.close();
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
  for (const hour of ['toi']) {
    const o = await page.evaluate(([h, v]) => window.__run(h, v), [hour, views]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
    ok(`${hour}: built, disposed as the world disposes it, built again — the same picture from all ${views.length} views`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join(), `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; solids/dots ${o.na} → ${o.nb}; left on the card after the dispose: ${o.after.geometries} geometries, ${o.after.textures} textures`);
  }
  ok('no errors on the rebuild page', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('rebuild run completed', false, String(e.message).split('\n')[0]); }

/* ── the moment in the address: ?at= is Vietnam's clock; it sets the belt ── */
{
  const got = {}; for (const at of ['2022-04-17T09:32:10', '2022-04-17T09:32', '2020-01-01T10:00', '']) { const { page, ctx } = await open({ width: 480, height: 320, query: at ? '?at=' + at : '' }); got[at || 'none'] = await page.evaluate(() => window.__world.live().seat.time()); await ctx.close(); }
  ok('it opens with the belt as it stood at the moment the address names (Vietnam 17/4 9:32:10 → 16/4 19:32:10 there, 4 s into his clip); any other day, or none, at the clip\'s beginning (it runs for a few frames before it is read)', [['2022-04-17T09:32:10', 4], ['2022-04-17T09:32', -6], ['2020-01-01T10:00', 0], ['none', 0]].every(([k, t]) => got[k] >= t - 0.001 && got[k] < t + 0.6), JSON.stringify(got));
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

const failed = results.filter(r => r[0] === 'FAIL').length;
console.log(failed ? `${PLACE}: ${failed} FAILED` : `${PLACE}: all ${results.length} passed`);
await browser.close();
if (failed) process.exit(1);
