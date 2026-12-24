// The waterfront at Long Beach on his two nights: holds what is built to the measured ground, to the solve of his pictures, and the fireworks to his three clips.
// Run from the module's folder after a build: node places/long-beach/checks.mjs  (modelled on places/point-vicente/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'long-beach';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000, med = a => [...a].sort((x, y) => x - y)[a.length >> 1];
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
const DAYS = ['2015-09-12', '2020-01-01'];

let P, place, TH, SP, F;
try {
  P = await import('./plan.js'); const before = typeof document; place = (await import('./place.js')).default; TH = (await import('./things.js')).THINGS; SP = (await import('./standpoints.js')).STANDPOINTS; F = await import('./fireworks.js');
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
const HIGH = F.SHELLS.filter(s => s[6] !== 'low');
{
  const bad = [], ids = new Set(), M = place.meta;
  for (const t of TH) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'map', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); }
  ok('every row names its picture and says how its place was found', bad.length === 0 && TH.length >= 12, bad.join(' | ') || `${TH.length} rows; ${['solve', 'map', 'ray', 'eye'].map(s => s + ' ' + TH.filter(t => t.src === s).length).join(', ')}`);
  ok('the measured ground: the hill 12 m at the lighthouse, the path by the water under 5, the water under the liner', Math.abs(P.ground(0, 0) - 12) < 0.6 && Math.abs(P.ground(...P.STOOD) - 4.7) < 0.3 && P.ground(400, -814) < 0, [P.ground(0, 0), P.ground(...P.STOOD), P.ground(400, -814)].map(r2).join(', '));
  const off = SP.map(s => [s.id, P.walk(s.pose[0], -s.pose[2]), s.pose[1]]).filter(([, w, y]) => w === null || y - w < 0.7 || y - w > 1.7);
  ok('he can stand at every one of his standpoints, his eye or the telephone 0.7 to 1.7 m over the ground', SP.length >= 14 && off.length === 0, off.map(o => o.join(' ')).join(' | '));
  ok('two nights, one ground: 12/9/2015 (19:58–20:08) and New Year\'s night 2020 (0:02–0:25), a button each, one hour, tz −14', M.phases.map(p => p.id).join() === DAYS.join() && M.phases[1].from === '2019-12-31' && M.hours.length === 1 && M.tz === -14 && DAYS.every(d => SP.some(s => s.phase === d)) && SP.every(s => s.taken.slice(0, 10) === s.phase));
  const bow = P.LINER.bow, st = P.LINER.stern, az = ([E, N], [e, n] = P.STOOD) => Math.atan2(E - e, N - n) * 180 / Math.PI, span = az(bow) - az(st);
  ok('the liner at her distance and size: 310 m long, 818 m from him, 10.1 degrees of his sight', Math.abs(Math.hypot(bow[0] - st[0], bow[1] - st[1]) - 309.6) < 1 && Math.abs(Math.hypot(bow[0] - P.STOOD[0], bow[1] - P.STOOD[1]) - 818) < 6 && Math.abs(span - 10.05) < 0.15, `${r2(span)}°`);
  /* the fireworks against the clips: the numbers read in the clips stand here on their own, and the rows must give them */
  const per = F.CLIPS.map(([id, a, l]) => [id, l / HIGH.filter(s => s[0] >= a - 0.6 && s[0] < a + l - 0.6).length]);
  ok('the loop is as long as his three clips (57.26 + 61.05 + 32.5 s), one after the other, nothing between', Math.abs(F.LOOP - 150.81) < 0.02 && F.CLIPS.every(([, a, l], i) => Math.abs(a + l - (i < 2 ? F.CLIPS[i + 1][1] : F.LOOP)) < 0.02) && F.SHELLS.every(s => s[0] > -1 && s[0] < F.LOOP));
  ok('how often, as in the clips: a high shell every 2.5 s, 3.1 s, then 0.7 s at the end', [2.49, 3.05, 0.72].every((v, i) => Math.abs(per[i][1] - v) < 0.03), per.map(p => `${p[0]} ${r2(p[1])} s`).join(' · '));
  ok('how high and how wide, as in the clips: from 3.6 to 10.4 degrees up, half over 7.2; half wider than 2.8 degrees; all of them behind the stern', Math.abs(med(HIGH.map(s => s[2])) - 7.2) < 0.1 && Math.abs(med(HIGH.map(s => s[3])) - 2.8) < 0.1 && HIGH.every(s => s[2] > 3.5 && s[2] < 10.5 && s[1] > 135 && s[1] < 140 && s[1] < az(st)), `${HIGH.length} high, ${F.SHELLS.length - HIGH.length} low`);
  const src = ['build.js', 'land.js', 'sea.js', 'fire.js', 'place.js', 'things.js'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('');
  ok('no word on anything built, no sound, and no picture file in the folder', !/fillText|strokeText|Audio/.test(src) && fs.readdirSync(`places/${PLACE}`).every(f => f === 'data' || /\.(m?js|md)$/.test(f)) && fs.readdirSync(`places/${PLACE}/data`).every(f => /\.py$/.test(f)));
  const h = fs.readFileSync(`dist/places/${PLACE}.html`, 'utf8'); ok('the button that lists the spots says "Chỗ đứng"; the card says that the visitors are not built and the colours stand still', /id="b-rooms"[^>]*>Chỗ đứng</.test(h) && /Khách không dựng/.test(JSON.stringify(place.notes)) && /đứng yên/.test(JSON.stringify(place.notes)));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0;
  ok('the waterfront is built and drawn in time (12 s here, in software)', took < 12000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.pause(true); });
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), pose: window.__world.pose(), where: window.__world.live().hall.where, phase: window.__world.phase() }));
  ok('it opens on New Year\'s night 2020 at the water, where he stood', st.phase === DAYS[1] && Math.hypot(st.pose[0] - P.STOOD[0], st.pose[2] + P.STOOD[1]) < 0.05, JSON.stringify(st.pose));
  const fl = TH.map(t => { const b = st.where[t.id], g = Math.max(P.SEA, P.ground(...t.at)); return [t.id, b && b[0] <= b[3], b && b[1] - g]; }).filter(([, d, h]) => !d || h > 0.05 || h < -9);
  ok(`each of the ${TH.length} things is drawn and has its foot in the ground or the water: nothing floats`, fl.length === 0, fl.map(f => f.join(' ')).join(' | '));
  const loose = await page.evaluate(() => { const W = window.__world, out = {}; W.scene().traverse(o => { if (o.name === 'palm trunks' || o.name === 'palm heads') out[o.name] = [...Array(o.count).keys()].map(i => [...o.instanceMatrix.array.slice(i * 16 + 12, i * 16 + 15), Math.hypot(...o.instanceMatrix.array.slice(i * 16 + 4, i * 16 + 7))]); }); return out; });
  const palms = loose['palm trunks'].map(([x, y, z, h], i) => [y - P.ground(x, -z), Math.abs(y + h - loose['palm heads'][i][1])]); ok('every palm stands in the ground with its head on its trunk', palms.length > 50 && palms.every(([f, g]) => f < 0 && f > -0.5 && g < 0.25), `${palms.length} palms`);
  /* the lighthouse, the liner and the shells stand in each picture where his has them */
  const see = await page.evaluate(async list => { const W = window.__world, out = []; for (const s of list) { await W.setPhase(s.phase); const h = 500, f = s.mm / 43.27 * Math.hypot(500, s.up ? 375 : 500 / 0.75), w = s.up ? 375 : 500 / 0.75, cam = W.camera(); W.setPose(...s.pose.slice(0, 5)); const v = cam.position.clone(), D = Math.PI / 180, at = ([x, y, z]) => { v.set(x, y, z).sub(cam.position); const a = s.pose[3] * D, p = s.pose[4] * D, r = v.x * Math.cos(a) + v.z * Math.sin(a), k = v.x * Math.sin(a) - v.z * Math.cos(a), d = k * Math.cos(p) + v.y * Math.sin(p), u = v.y * Math.cos(p) - k * Math.sin(p); return [w / 2 + f * r / d, h / 2 - f * u / d]; }; out.push({ id: s.id, w, marks: s.at.map(at) }); } return out; }, SP.map(s => ({ ...s, at: [[0, P.TOWER.foot + P.TOWER.high, 0], [0, P.TOWER.foot, 0], [P.LINER.bow[0], P.SEA, -P.LINER.bow[1]], [P.LINER.stern[0], P.SEA, -P.LINER.stern[1]]] })));
  const by = Object.fromEntries(see.map(s => [s.id, s]));
  const tw = SP.filter(s => s.tower).map(s => { const m = by[s.id], [x, a, b] = s.tower; return [s.id, (m.marks[0][0] - x) / m.w, (m.marks[0][1] - a) / 500, (m.marks[1][1] - b) / 500]; });
  ok('from the lawn and the benches the lighthouse stands where his pictures have it, top and foot: within 2.5 % of the picture', tw.length === 6 && tw.every(m => m.slice(1).every(v => Math.abs(v) < 0.025)), tw.map(m => `${m[0].slice(4)} ${m.slice(1).map(r3)}`).join(' · '));
  const sh = SP.filter(s => s.ship).map(s => { const m = by[s.id], [a, b, y] = s.ship; return [s.id, (m.marks[2][0] - a) / m.w, (m.marks[3][0] - b) / m.w, (m.marks[2][1] - y) / 500]; });
  ok('from the water the liner lies where his pictures have her, bow, stern and waterline: within 2 % (the long lens of 2015: within 5)', sh.length === 5 && sh.every(m => m.slice(1).every(v => Math.abs(v) < (m[0] === 'IMG_1360' ? 0.05 : 0.02))), sh.map(m => `${m[0].slice(4)} ${m.slice(1).map(r3)}`).join(' · '));
  /* a burst: the light on the card, not the row. The brightest new light at a shell's height, against its bearing and height as read */
  const probe = await page.evaluate(async ([list, eye]) => { const W = window.__world; await W.setPhase('2020-01-01'); W.setLook(''); W.setFov(40); W.setPose(eye[0], eye[1], eye[2], 138, 8); const fw = W.scene().getObjectByName('fireworks'), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 480; c.height = 300; const g = c.getContext('2d'), snap = () => { W.renderOnce(); g.fillStyle = '#000'; g.fillRect(0, 0, 480, 300); g.drawImage(src, 0, 0, 480, 300); return g.getImageData(0, 0, 480, 300).data; }; W.hold(true); const f = 150 / Math.tan(20 * Math.PI / 180), out = []; for (const t of list) { W.live().at(t); fw.visible = false; const a = snap().slice(); fw.visible = true; const b = snap().slice(); let n = 0, x = 0, y = 0, lo = 999, hi = 0; for (let k = 0; k < 480 * 170; k++) { const i = k * 4; if (b[i] + b[i + 1] + b[i + 2] - a[i] - a[i + 1] - a[i + 2] < 90) continue; const q = k % 480; n++; x += q; y += k / 480 | 0; lo = Math.min(lo, q); hi = Math.max(hi, q); } out.push(n ? [t, 138 + Math.atan((x / n - 240) / f) * 57.3, 8 - Math.atan((y / n - 150) / f) * 57.3, (hi - lo) / 2 / f * 57.3, n] : [t, 0, 0, 0, 0]); } W.hold(false); return out; }, [[11.9, 41.0, 62.9, 75.6, 86.0, 94.0], [P.STOOD[0], P.ground(...P.STOOD) + P.EYE, -P.STOOD[1]]]);
  const want = probe.map(([t]) => HIGH.filter(s => t > s[0] && t < s[0] + s[7]).pop()), miss = probe.map((m, i) => [m[0], m[1] - want[i][1], m[2] - want[i][2], m[3] / want[i][3]]);
  ok('a shell of the clips is really seen, at its second, where the clip has it: within 0.8 degrees of its bearing, 1.6 of its height (it falls as it burns), and as wide within a quarter', probe.every(m => m[4] > 30) && miss.every(m => Math.abs(m[1]) < 0.8 && Math.abs(m[2]) < 1.6 && m[3] > 0.75 && m[3] < 1.25), miss.map(m => `${m[0]} s: ${r2(m[1])}°, ${r2(m[2])}°, ×${r2(m[3])}`).join(' · '));
  const env = SP.filter(s => s.burst).map(s => { const f = s.mm / 43.27 * 833.3, [x, y] = s.burst; return [s.id, s.pose[3] + Math.atan((x - 333.3) / f) * 57.3, s.pose[4] - Math.atan((y - 250) / f) * 57.3]; });
  ok('and his still pictures have their shells in the same part of the sky: bearing 135 to 140, 5 to 11 degrees up', env.length === 4 && env.every(m => m[1] > 135 && m[1] < 140 && m[2] > 5 && m[2] < 11), env.map(m => `${m[0].slice(4)} ${r2(m[1])}°, ${r2(m[2])}°`).join(' · '));
  const loop = await page.evaluate(() => { const L = window.__world.live(), L0 = L.loop; L.at(L0 - 0.5); const a = L.time(); for (let i = 0; i < 20; i++) window.__world.step(0.05); return [a, L.time()]; });
  ok('the clock of the fireworks runs at the clips\' own pace and comes round', Math.abs(loop[0] - (F.LOOP - 0.5)) < 0.01 && Math.abs(loop[1] - 0.5) < 0.06, loop.map(r2).join(' → '));
  /* their light on the water: with a shell in the air the water under it has its colour; with the shells away it has not */
  const wet = await page.evaluate(eye => { const W = window.__world, L = W.live(), fw = W.scene().getObjectByName('fireworks'), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'); W.setFov(55); W.setPose(...eye, 138, -4); W.hold(true); L.at(62.9); const red = v => { fw.visible = v; W.renderOnce(); g.drawImage(src, 0, 0, 240, 150); const d = g.getImageData(0, 66, 240, 84).data; let s = 0; for (let i = 0; i < d.length; i += 4) s += Math.max(0, d[i + 1] - d[i]); return s / 1000; }; const o = [red(true), red(false)]; fw.visible = true; W.hold(false); return o; }, [P.STOOD[0], P.ground(...P.STOOD) + P.EYE, -P.STOOD[1]]);
  ok('the water takes the colour of the shell over it (a green one: with it and without)', wet[0] > wet[1] * 1.6 + 1, wet.map(r2).join(' / '));
  /* where he may walk */
  const G = 0.25, fl2 = (x, z) => place.floor(x, z, 0), seen = new Map(), c0 = P.views()['bo-nuoc'].pose, q = [[Math.round(c0[0] / G), Math.round(c0[2] / G)]]; seen.set(q[0].join(), fl2(q[0][0] * G, q[0][1] * G));
  while (q.length) { const [i, j] = q.pop(), h = seen.get([i, j].join()); for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + d], x = k[0] * G, z = k[1] * G; if (seen.has(k.join()) || x < P.BOUNDS.x0 || x > P.BOUNDS.x1 || z < P.BOUNDS.z0 || z > P.BOUNDS.z1) continue; const f = fl2(x, z); if (f > h + 0.5 || f < h - 0.6) continue; seen.set(k.join(), f); q.push(k); } }
  const reach = (x, z) => { for (let a = -2; a <= 2; a++) for (let d = -2; d <= 2; d++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + d].join())) return true; return false; }, cut = SP.filter(s => !reach(s.pose[0], s.pose[2])).map(s => s.id).concat(Object.entries(P.views()).filter(([, v]) => !reach(v.pose[0], v.pose[2])).map(([k]) => k));
  const over = [...seen.values()].filter(h => h < 3);
  ok('he can walk from the water to every standpoint and every named view, and nowhere into the water', cut.length === 0 && over.length === 0, cut.join(', ') || `${Math.round(seen.size * G * G)} m² of path, lawn and pier`);
  await page.evaluate(() => window.__world.goto('bo-nuoc')); await page.waitForTimeout(900); await page.evaluate(p => window.__world.setPose(...p), [-138, 6.3, 34, 95, 0]); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 4000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()); ok('keys: he walks along the path, his eye 1.52 m over it', w[0] > -135 && Math.abs(w[1] - (P.walk(w[0], -w[2]) ?? -9) - 1.52) < 0.25, JSON.stringify(w));
  const ra = st.hot.find(h => h.id === 'ra-ngoai'); await page.evaluate(p => { window.__world.setPose(p[0], p[1] + 0.3, p[2] + 3, 0, -5); window.__world.renderOnce(); }, ra.pos); const xy = await page.evaluate(p => window.__world.project(...p), ra.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100); const card = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent })); await page.evaluate(() => { const x = document.querySelector('#card.on .x'); if (x) x.click(); });
  ok('one bright dot, `ra-ngoai`, on the side of the car park, and a tap opens its card', st.hot.length === 1 && ra.r === 0.5 && card.on && card.t === 'Lối ra', JSON.stringify(card));
  /* no hole: under the horizon there is land or water everywhere. At night the sky is as dark as a hole would be, so it is painted bright for the count, and laid on black */
  const poses = [...Object.values(P.views()).map(v => v.pose), [-138, 6.3, 37.5, 60, -10], [-138, 6.3, 37.5, 270, -10], [40, 6.4, 28, 90, -8], [40, 6.4, -28, 20, -8], [-5, 13, -10, 330, -12], [-150, 6.5, -30, 300, -10]];
  const sky = await page.evaluate(poses => { const W = window.__world, sk = W.scene().getObjectByName('sky'), was = sk.material, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'); const flat = was.clone(); flat.fragmentShader = 'void main(){ gl_FragColor = vec4(0.0, 1.0, 0.0, 1.0); }'; W.setLook(''); W.hold(true); W.setFov(75); const water = W.scene().getObjectByName('sea'), hide = ['glow', 'smoke', 'fireworks', 'lights'].map(n => W.scene().getObjectByName(n)); const count = p => { W.setPose(...p); W.renderOnce(); sk.material = flat; sk.layers.set(0); for (const o of hide) if (o) o.visible = false; const cam = W.camera(); W.renderOnce(); sk.layers.set(0); g.fillStyle = '#000'; g.fillRect(0, 0, 240, 150); g.drawImage(src, 0, 0, 240, 150); const a = g.getImageData(0, 0, 240, 150).data; let n = 0; for (let k = 0; k < 36000; k++) { const i = k * 4; if (!(a[i + 1] > 200 && a[i] < 60 && a[i + 2] < 60)) continue; const v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position).normalize(); if (v.y < -0.012) n++; } sk.material = was; for (const o of hide) if (o) o.visible = true; return n / 36000; }; const out = poses.map(count); water.visible = false; const m = water.material; water.scale.setScalar(1e-6); const torn = count(poses[0]); water.scale.setScalar(1); water.visible = true; void m; W.hold(false); return { out, torn }; }, poses);
  ok('no hole in the land or the water: under the horizon no sky is seen (and with the water taken away the same count finds the hole)', sky.out.every(v => v < 0.0003) && sky.torn > 0.1, sky.out.map(v => (v * 100).toFixed(2) + ' %').join(' ') + ` · without the water ${(sky.torn * 100).toFixed(0)} %`);
  /* what a frame costs, the water's own picture with it; at the busiest seconds of the fireworks */
  let worst = { calls: 0, tris: 0 }; for (const vp of [[960, 600], [390, 844]]) { await page.setViewportSize({ width: vp[0], height: vp[1] }); for (const look of ['', 'hoat-hinh']) for (const p of poses) for (const t of [30, 125.6]) { const i = await page.evaluate(([p, look, t]) => { const W = window.__world; W.setLook(look); W.live().at(t); W.setPose(...p); W.renderOnce(); const a = W.info(), m = W.live().mirror; return [a.calls + m.calls + 2, a.tris + m.tris + 4]; }, [p, look, t]); worst = { calls: Math.max(worst.calls, i[0]), tris: Math.max(worst.tris, i[1]) }; } } await page.setViewportSize({ width: 960, height: 600 });
  ok('a frame from every view, in both looks, on a screen and on a telephone, with the fireworks in the air and the water\'s picture in it, stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls, ${worst.tris} triangles`);
  const flat = [], third = {};
  for (const d of DAYS) for (const look of ['', 'hoat-hinh']) for (const [k, v] of Object.entries(P.views())) {
    const q = await page.evaluate(async ([d, look, p]) => { const W = window.__world; if (W.phase() !== d) await W.setPhase(d); W.setLook(look); W.setFov(60); W.live().at(30); W.setPose(...p); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.fillRect(0, 0, 120, 75); g.drawImage(src, 0, 0, 120, 75); const e = g.getImageData(0, 0, 120, 75).data, n = e.length / 4, l = []; let m = 0, w = 0, v = 0; for (let i = 0; i < e.length; i += 4) { const y = 0.2126 * e[i] + 0.7152 * e[i + 1] + 0.0722 * e[i + 2]; l.push(y); m += y / n; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; l.sort((a, b) => a - b); return { m, white: w / n, sd: Math.sqrt(v), low: l.slice(0, n / 3 | 0).reduce((a, b) => a + b, 0) / (n / 3 | 0) }; }, [d, look, v.pose]);
    if (!look) third[d] = Math.min(third[d] || 99, r2(q.low)); const least = d === DAYS[1] ? [12, 28] : [8, 16]; if (q.low < least[0] || q.m < least[1] || q.m > 160 || q.white > 0.08 || q.sd < 8) flat.push(`${d} ${k}${look ? ' (' + look + ')' : ''}: darkest third ${r2(q.low)}, mean ${r2(q.m)}, white ${r2(q.white * 100)} %, spread ${r2(q.sd)}`);
  }
  ok('a night that can still be read: from every view, in both looks, the darkest third of the picture no darker than the darkest of his own pictures of that night from the water or the lawn (13 of 255 in 2020, 9 in 2015; one less allowed)', flat.length === 0, flat.join(' | ') || JSON.stringify(third));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
  for (const [at, day, v] of [['2020-01-01T15:04', DAYS[1], 'bo-nuoc'], ['2015-09-13T09:58', DAYS[0], 'loi-di']]) { const o = await open({ width: 390, height: 844, mobile: true }, { query: `?at=${at}` }), g = await o.page.evaluate(() => ({ phase: window.__world.phase(), pose: window.__world.pose() })), p = P.views()[v].pose; ok(`come at ${at} (Vietnam's clock) he stands on ${day} at "${P.views()[v].name}", on a telephone too`, g.phase === day && Math.hypot(g.pose[0] - p[0], g.pose[2] - p[2]) < 0.1 && o.logs.length === 0, `${g.phase} ${g.pose.map(r2)} ${o.logs.slice(0, 2).join(' ')}`); await o.ctx.close(); }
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
  h.light.follow(cam.position); if (h.live.at) h.live.at(30); if (h.live.animate) h.live.animate(0, 0, cam); renderer.shadowMap.needsUpdate = true; renderer.render(h.scene, cam);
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
  for (const [day, hour] of [['2020-01-01', 'dem'], ['2015-09-12', 'dem']]) {
    const o = await page.evaluate(([h, v, d]) => { window.__day = d; return window.__run(h, v); }, [hour, views, day]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (day === '2020-01-01') ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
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
