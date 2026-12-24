// A seat in a tea house and restaurant, and the spot before it its front was taken from: holds what is built to its measures and its rows, the seat to "he does not walk",
// and the dark to what his three pictures do not show. Run from the module's folder after a build: node places/triple-t-gardena/checks.mjs  (modelled on places/sushi-sumo-gardena/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'triple-t-gardena';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, near = (a, b, e = 0.011) => Math.abs(a - b) <= e;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
/** which way to look from `from` to see `to`: [heading, pitch] in degrees (heading 0 looks to −z, clockwise) */
const toward = (from, to) => { const dx = to[0] - from[0], dy = to[1] - from[1], dz = to[2] - from[2]; return [(Math.atan2(dx, -dz) * 180 / Math.PI + 360) % 360, Math.atan2(dy, Math.hypot(dx, dz)) * 180 / Math.PI]; };

/* ── in Node: the plan, the rows, and that reading the module makes nothing ── */
let P, place, TH, SP;
try {
  P = await import('./plan.js'); const before = typeof document; place = (await import('./place.js')).default; TH = await import('./things.js'); SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
const byId = Object.fromEntries(SP.map(s => [s.id, s])), BODY = (await import('../esa-el-segundo-2015/cars.js')).bodyParts('sedan').B;   // (the car's body: its width and length)
{
  const bad = [], ids = new Set(), M = place.meta, T = TH.THINGS;
  for (const t of T) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_88\d\d/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); if (!['in', 'out', 'both'].includes(t.room)) bad.push(`${t.id}: seen from where?`); }
  ok('every row names its picture, says how its place was found, and from which stand point it is seen', bad.length === 0, bad.join(' | ') || `${T.length} things: ${T.filter(t => t.room === 'in').length} from the seat, ${T.filter(t => t.room === 'out').length} from the car park, ${T.filter(t => t.room === 'both').length} from both; ${T.filter(t => t.guess).length} carry a guess`);
  const a = byId.IMG_8805, b = byId.IMG_8806, c = byId.IMG_8804, apart = Math.hypot(...[0, 1, 2].map(i => a.pose[i] - b.pose[i])), secs = (Date.parse(b.taken + 'Z') - Date.parse(a.taken + 'Z')) / 1000;
  ok('ONE SEAT: his two pictures inside were taken seconds apart, a third of a metre from one another, and the seat lies between them', secs > 0 && secs <= 6 && apart < 0.36 && [0, 1, 2].every(i => P.SEAT[i] >= Math.min(a.pose[i], b.pose[i]) - 1e-6 && P.SEAT[i] <= Math.max(a.pose[i], b.pose[i]) + 1e-6), `${secs} s, ${r2(apart)} m apart; the seat at ${P.SEAT.join(', ')}`);
  ok('the spot before the shop is where his picture of the front was taken from: beyond the walk, in the car park', c.pose.slice(0, 3).every((v, i) => near(v, P.OUT[i], 1e-6)) && P.OUT[2] > P.FRONT + P.FACE.walk + 1 && near(P.OUT[2] - P.FRONT, 11.3, 0.05), `${r2(P.OUT[2] - P.FRONT)} m before the front`);
  ok('a seat, one afternoon: `still`, one hour, the year 2022, tz −14; he comes in at his seat; two views stand at the seat and one before the shop', M.still === true && M.hours.length === 1 && M.hours[0].id === 'chieu' && M.years.from === 2022 && M.years.to === 2022 && M.tz === -14 && place.start === 'cua'
    && ['cua', 'ra-cua-so'].every(v => place.views[v].pose.slice(0, 3).every((q, i) => near(q, P.SEAT[i], 1e-6))) && place.views['mat-tien'].pose.slice(0, 3).every((q, i) => near(q, P.OUT[i], 1e-6)) && Object.keys(place.views).length === 3 && M.spots === 'Chỗ đứng');
  const [p0, p1, p2] = P.BEAM.posts;
  ok('the posts under the beam stand in equal bays; the room is 3.36 m high, as both pictures have it', near(p1 - p0, p2 - p1, 0.02) && near(P.H, 3.365, 0.006), `${P.BEAM.posts.join(', ')} m; ${P.H} m`);
  const car = T.find(t => t.kind === 'car'), kerb = P.FRONT + P.FACE.walk + 0.12, far = car.at[1] - BODY.W / 2;
  ok('the parked car stands in the car park along the kerb: its body clear of the kerb by less than a foot, and inside the stall\'s line', car.room === 'out' && car.turn === 90 && far > kerb && far < kerb + 0.3 && car.at[1] + BODY.W / 2 < 13.25, `its far side ${r2(far - kerb)} m from the kerb, its near side ${r2(13.25 - car.at[1] - BODY.W / 2)} m inside the line`);
}
const STAND = { ban: 'Dãy bàn', quay: 'Quầy', tranh: 'Bức chạm', ke: 'Tường kệ ống nước', 'ra-ngoai': 'Lối ra' };
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const { page, ctx, logs } = await open({ width: 960, height: 600 });
  const say = await page.evaluate(() => ({ hint: document.querySelector('#intro .dim').textContent, walk: document.getElementById('go-walk').textContent, aria: document.getElementById('scene').getAttribute('aria-label') }));
  ok('the page says nothing of walking: he can only look and touch', !/đi tới|đẩy để đi|Tự đi/.test(say.hint + say.walk + say.aria) && /Kéo để nhìn quanh/.test(say.hint), JSON.stringify(say));
  await page.evaluate(() => window.__world.hideIntro());
  const S = P.SEAT, O = P.OUT, pose = () => page.evaluate(() => window.__world.pose()), hot = await page.evaluate(() => window.__world.hot()), at = (p, Q) => near(p[0], Q[0]) && near(p[1], Q[1]) && near(p[2], Q[2]), here = p => at(p, S);
  ok('he sits at his seat', here(await pose()), JSON.stringify(await pose()));

  /* he does not leave it, whatever he does; and he can look all round — at the seat, and before the shop */
  const tryToWalk = async Q => { const kept = []; await page.focus('#scene');
    for (const k of ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'ArrowUp', 'ArrowDown']) { await page.keyboard.down('ShiftLeft'); await page.keyboard.down(k); await step(page, 1500); await page.keyboard.up(k); await page.keyboard.up('ShiftLeft'); if (!at(await pose(), Q)) kept.push(k); }
    await page.mouse.move(480, 300); await page.mouse.wheel(0, -900); await step(page, 300); if (!at(await pose(), Q)) kept.push('the wheel');
    await page.mouse.click(700, 560); await step(page, 2500); if (!at(await pose(), Q)) kept.push('a tap below');
    await page.evaluate(() => document.querySelector('#card.on .x')?.click()); return kept; };
  const kept = await tryToWalk(S);
  const h0 = (await pose())[3]; await page.keyboard.down('ArrowRight'); await step(page, 1000); await page.keyboard.up('ArrowRight'); const h1 = (await pose())[3];
  await page.mouse.move(700, 300); await page.mouse.down(); await page.mouse.move(400, 260, { steps: 6 }); await page.mouse.up(); const h2 = (await pose())[3];
  ok('nothing takes him off his seat (W A S D, the arrows, Shift, the wheel, a tap); the arrows and a drag turn his head', kept.length === 0 && Math.abs(((h1 - h0 + 540) % 360) - 180) > 60 && h2 !== h1 && here(await pose()), kept.join(', ') || `${h0}° → ${h1}° → ${h2}°`);
  { const t = await open({ width: 390, height: 844, mobile: true }); await t.page.evaluate(() => window.__world.hideIntro());
    const r = await t.page.evaluate(() => { const c = document.getElementById('scene'), W = window.__world, ev = (n, x, y) => c.dispatchEvent(new PointerEvent(n, { pointerId: 5, pointerType: 'touch', clientX: x, clientY: y, bubbles: true, cancelable: true, button: 0 })), a = W.pose(); ev('pointerdown', 80, 700); ev('pointermove', 80, 640); ev('pointermove', 130, 640); const ring = getComputedStyle(document.getElementById('stick')).display; for (let i = 0; i < 40; i++) W.step(0.05); ev('pointerup', 130, 640); return { a, b: W.pose(), ring }; });
    ok('on a telephone the left thumb looks round like the right one: no ring to push', r.ring === 'none' && here(r.b) && r.b[3] !== r.a[3], JSON.stringify(r)); await t.ctx.close(); }

  const tapped = [];
  for (const [id, title] of Object.entries(STAND)) {
    const d = hot.find(q => q.id === id); if (!d) { tapped.push(`${id}: no dot`); continue; } const [h, p] = toward(S, d.pos); await page.evaluate(([S, h, p]) => { window.__world.setPose(...S, h, p); window.__world.renderOnce(); }, [S, h, p]);
    const xy = await page.evaluate(p => window.__world.project(...p), d.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100);
    const c = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card').textContent })); if (!c.on || c.t !== title) tapped.push(`${id}: ${c.on ? c.t : 'no card'} at ${xy.map(Math.round)}`); else if (!/[ăâđêôơưạ-ỹ]/.test(c.b)) tapped.push(`${id}: not Vietnamese`);
    if (c.on) await page.evaluate(() => document.querySelector('#card .x').click());
  }
  ok(`from his seat a tap on each of the ${Object.keys(STAND).length} dots opens its card`, tapped.length === 0 && hot.length === Object.keys(STAND).length, tapped.join(' | ') || `${hot.length} dots`);

  /* the second stand point: the list takes him before the shop and back; there too he does not walk; each side hides the other */
  const side = () => page.evaluate(() => { const G = window.__world.live().shop.groups, D = window.__world.live().shop.dark; return { in: G.in.every(g => g.visible), out: G.out.every(g => g.visible), noIn: G.in.every(g => !g.visible), noOut: G.out.every(g => !g.visible), dark: D.map(d => d.visible) }; });
  const s0 = await side(); await page.evaluate(() => window.__world.goto('mat-tien')); await step(page, 3000); const pOut = await pose(), s1 = await side(), keptOut = await tryToWalk(O);
  await page.evaluate(() => window.__world.goto('ra-cua-so')); await step(page, 3000); const pBack = await pose(), s2 = await side();
  ok('"Trước quán" stands him where the front was taken from, and he does not walk there either; "Nhìn ra cửa sổ" brings him back to his seat', at(pOut, O) && keptOut.length === 0 && here(pBack), `${JSON.stringify(pOut.slice(0, 3))} ${keptOut.join(', ')} → ${JSON.stringify(pBack.slice(0, 3))}`);
  ok('at the seat only the inside is built round him, before the shop only the front and the car park; the dark is cut to the pictures of where he stands', s0.in && s0.noOut && s0.dark.join() === 'true,false' && s1.out && s1.noIn && s1.dark.join() === 'false,true' && s2.in && s2.noOut, JSON.stringify([s0, s1, s2]));

  /* things in their places */
  const w = await page.evaluate(() => window.__world.live().shop.where), bad = [];
  for (const t of TH.THINGS) { const b = w[t.id]; if (!b || b[0] > b[3]) { bad.push(`${t.id}: not drawn`); continue; } const e = 0.05, y = (t.y ?? 0) + (t.kind === 'car' || t.kind === 'pole' ? P.FACE.lot : 0);
    if (t.at[0] < b[0] - e || t.at[0] > b[3] + e || t.at[1] < b[2] - e || t.at[1] > b[5] + e) bad.push(`${t.id}: not where its row says`);
    if (y < b[1] - e || y > b[4] + e) bad.push(`${t.id}: not at its row's height (${r2(b[1])}…${r2(b[4])} against ${r2(y)})`); }
  ok(`each of the ${TH.THINGS.length} things is drawn where its row says, at its row's height`, bad.length === 0, bad.join(' | '));
  const cb = w['car-1'], kerb = P.FRONT + P.FACE.walk + 0.12;
  const crow = TH.THINGS.find(t => t.id === 'car-1');
  ok('the car as drawn: on the car park\'s ground, the sedan\'s own length along the kerb, its middle where its row says (its mirrors may hang over the kerb, its body does not)', !!cb && near(cb[1], P.FACE.lot, 0.02) && near(cb[3] - cb[0], BODY.L, 0.06) && near((cb[2] + cb[5]) / 2, crow.at[1], 0.02) && near((cb[0] + cb[3]) / 2, crow.at[0], 0.03) && crow.at[1] - BODY.W / 2 > kerb && cb[5] - cb[2] < BODY.W + 0.4, cb ? `x ${r2(cb[0])}…${r2(cb[3])}, z ${r2(cb[2])}…${r2(cb[5])}, from y ${r2(cb[1])}; its body from z ${r2(crow.at[1] - BODY.W / 2)}; the kerb ends at ${r2(kerb)}` : 'no car');

  /* NOT SEEN is dark */
  const look = async (Q, dirs) => page.evaluate(([Q, dirs]) => { const W = window.__world, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'), sp = []; W.scene().traverse(o => { if (o.isSprite) sp.push(o); }); const r = [], was = sp.map(s => s.material.opacity);
    for (const [h, p] of dirs) { W.setPose(...Q, h, p); for (let i = 0; i < 3; i++) W.step(0.05); for (const s of sp) s.material.opacity = 0; W.renderOnce(); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(45, 28, 30, 19).data; let m = 0, top = 0; for (let i = 0; i < d.length; i += 4) { const l = (d[i] + d[i + 1] + d[i + 2]) / 3; m += l; top = Math.max(top, l); } r.push([Math.round(h), Math.round(p), Math.round(m / (d.length / 4)), Math.round(top)]); } sp.forEach((s, i) => { s.material.opacity = was[i]; }); return r; }, [Q, dirs]);
  const A = byId.IMG_8805.pose, B = byId.IMG_8806.pose, C = byId.IMG_8804.pose, wrap = h => (h + 360) % 360;
  await page.evaluate(() => window.__world.goto('cua')); await step(page, 2000);
  const litIn = await look(S, [[wrap(A[3]), A[4]], [wrap(B[3]), B[4]]]), darkIn = await look(S, [[wrap(A[3]) + 75, 0], [wrap(A[3]) + 120, 0], [wrap(B[3]) - 70, 0], [wrap(A[3]), 80], [wrap(A[3]), -80], [wrap(B[3]), 85]].map(([h, p]) => [wrap(h), p]));
  await page.evaluate(() => window.__world.goto('mat-tien')); await step(page, 2000);
  const litOut = await look(O, [[wrap(C[3]), C[4]]]), darkOut = await look(O, [[wrap(C[3]) + 90, 0], [wrap(C[3]) + 180, 0], [wrap(C[3]) - 90, 0], [wrap(C[3]), -70], [wrap(C[3]), 85]].map(([h, p]) => [wrap(h), p]));
  ok('NOT SEEN is dark: at the seat and before the shop there is nothing beside, behind, above or below what his pictures show; where they looked there is light', [...darkIn, ...darkOut].every(q => q[3] <= 6) && [...litIn, ...litOut].every(q => q[2] > 40), JSON.stringify({ litIn, darkIn, litOut, darkOut }));

  /* the panes: dark from the car park, bright from the seat — as in his pictures */
  const pane = async (Q, to) => { const [h, p] = toward(Q, to); await page.evaluate(() => window.__world.setFov(12)); const v = (await look(Q, [[h, p]]))[0][2]; await page.evaluate(() => window.__world.setFov(75)); return v; };   // (a narrow look: the glass alone)
  const glass = [-8.45, 1.55, P.FRONT], fromLot = await pane(O, glass); await page.evaluate(() => window.__world.goto('ra-cua-so')); await step(page, 2000); const fromSeat = await pane(S, [-7.0, 1.75, P.FRONT]);
  ok('the panes are dark from the car park and bright from his seat: more than twice as bright', fromLot < 90 && fromSeat > 150 && fromSeat > 2 * fromLot, `${fromLot} and ${fromSeat} of 255`);

  let worst = { calls: 0, tris: 0 }; for (const v of Object.keys(place.views)) { const i = await page.evaluate(n => { const W = window.__world; W.goto(n); for (let k = 0; k < 40; k++) W.step(0.05); W.renderOnce(); return W.info(); }, v); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: v }; worst.tris = Math.max(worst.tris, i.tris); }
  ok('a frame from every view stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls (${worst.at}), ${worst.tris} triangles`);
  const flat = [];
  for (const lk of ['', 'hoat-hinh']) for (const s of SP) {
    const q = await page.evaluate(([s, lk, view]) => { const W = window.__world; W.setLook(lk); W.goto(view); W.setFov(75); W.setPose(...s.pose.slice(0, 5)); for (let i = 0; i < 3; i++) W.step(0.05); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const d = (s.up ? g.getImageData(42, 10, 36, 55) : g.getImageData(18, 10, 84, 55)).data; let m = 0, b = 0, wh = 0, n = d.length / 4; const v = []; /* (a picture he took upright covers the middle third of a lying page: beside it is the dark) */ for (let i = 0; i < d.length; i += 4) { const l = (d[i] + d[i + 1] + d[i + 2]) / 3; m += l; if (l < 12) b++; if (l > 243) wh++; v.push(l); } m /= n; return { m: Math.round(m), black: b / n, white: wh / n, sd: Math.round(Math.sqrt(v.reduce((a, l) => a + (l - m) ** 2, 0) / n)) }; }, [s, lk, s.id === 'IMG_8804' ? 'mat-tien' : 'cua']);
    if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${lk ? ' (' + lk + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok(`from each of the ${SP.length} standpoints, in both looks, the middle of the picture is neither black nor burnt`, flat.length === 0, flat.join(' | '));
  const back = await page.evaluate(() => { const W = window.__world, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), grab = () => { W.renderOnce(); W.renderOnce(); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data.slice(); }, off = (a, b) => { let m = 0; for (let i = 0; i < a.length; i += 4) m += Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]); return m / (a.length / 4) / 3; };
    W.setLook(''); W.goto('cua'); W.setFov(75); for (let i = 0; i < 5; i++) W.step(0.05); if (W.hold) W.hold(true); const a = grab(); W.setLook('hoat-hinh'); const l = grab(); W.setLook(''); const b = grab(); if (W.hold) W.hold(false); return { back: off(a, b), look: off(a, l) }; });
  ok('from the drawn look back to plain: the very same picture', back.back < 0.5 && back.look > 3, `off by ${back.back.toFixed(3)} of 255; the look itself differs by ${back.look.toFixed(1)}`);
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
} catch (e) { ok('the browser run completed', false, String(e.message).split('\n')[0]); }

/* ── the only words drawn are the shop's own, in plain letters, where his pictures show them; nobody's mark, and nobody ── */
{
  const src = ['room.js', 'things.js', 'paint.js'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('\n');
  const lettered = [...src.matchAll(/letters\('([^']+)'/g)].map(m => m[1]).sort(), drawn = [...src.matchAll(/fillText\(('[^']*'|[a-z]+)/g)].map(m => m[1]).sort();
  ok('the only words drawn: the shop\'s name (over the door, on the dark wall, on the round sign), the plate\'s own words, the number at the corner', JSON.stringify(lettered) === JSON.stringify(['15701', 'TEA HOUSE & RESTAURANT', 'TRIPLE-T', 'TRIPLE-T', 'TRIPLE-T']) && JSON.stringify(drawn) === JSON.stringify(["'Triple-T'", 'text']) && !/dent|noodle|thank you|family/i.test(src), `${lettered.join(' · ')} · ${drawn.join(' · ')}`);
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
  if (h.live.animate) h.live.animate(0, 0, cam);                                // (which side of the front he stands on decides what is built round him: see() in room.js)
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
    ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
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
