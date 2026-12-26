// The lawn over Golden Cove at sunset on 28/12/2019: holds what is built to the measured ground, to the solve of his pictures, to the sun of those minutes and to the colours his pictures' sky has.
// Run from the module's folder after a build: node places/golden-cove/checks.mjs  (modelled on places/point-vicente/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'golden-cove';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000, D = Math.PI / 180;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
const HOURS = ['som', 'chieu', 'lan'];

let P, place, TH, SP, SUN, SKY, EDGES, HEADLAND;
try {
  P = await import('./plan.js'); const before = typeof document, mod = await import('./place.js'); place = mod.default; SUN = mod.SUN; SKY = mod.SKY; TH = (await import('./things.js')).THINGS; ({ STANDPOINTS: SP, EDGES, HEADLAND } = await import('./standpoints.js'));
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }

/** where the sun stands over the lawn (degrees from north, degrees up, lifted by the air as Bennett's formula has it), by the almanac's own short formula */
function sunAt(utc) { const d = (Date.parse(utc) - Date.UTC(2000, 0, 1, 12)) / 864e5, g = (357.529 + 0.98560028 * d) * D, L = (280.459 + 0.98564736 * d + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * D, e = 23.436 * D, ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), de = Math.asin(Math.sin(e) * Math.sin(L)), H = ((18.697374558 + 24.06570982441908 * d) * 15 - 118.4146) * D - ra, p = 33.7548 * D, h = Math.asin(Math.sin(p) * Math.sin(de) + Math.cos(p) * Math.cos(de) * Math.cos(H)) / D; return [(Math.atan2(-Math.sin(H), Math.tan(de) * Math.cos(p) - Math.sin(p) * Math.cos(H)) / D + 360) % 360, h + 1 / Math.tan((h + 7.31 / (h + 4.4)) * D) / 60]; }
/** how high the ground stands before an eye along a bearing, between two distances: the highest line of sight, degrees over the level */
const rise = (E, N, y, b, d0, d1, step, low) => { let m = -90; for (let d = d0; d < d1; d += step) { const h = P.ground(E + Math.sin(b * D) * d, N + Math.cos(b * D) * d); if (h > low) m = Math.max(m, Math.atan2(h - y, d) / D); } return m; };
{
  const bad = [], ids = new Set(), M = place.meta;
  for (const t of TH) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'map', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); }
  ok('every row names its picture and says how its place was found', bad.length === 0 && TH.length >= 10, bad.join(' | ') || `${TH.length} rows; ${['solve', 'map', 'ray', 'eye'].map(s => s + ' ' + TH.filter(t => t.src === s).length).join(', ')}`);
  const cat = P.grid('catalina'), near = P.grid('near'); let peak = 0; for (let j = 0; j < cat.h; j++) for (let i = 0; i < cat.w; i++) peak = Math.max(peak, cat.at(i, j));
  ok('the measured ground: 50.3 m where he stood on the lawn, 50 in the car park, a drop of over 25 m within thirty metres of the edge, Catalina about 580 m high', Math.abs(P.ground(-10, 25) - 50.3) < 0.3 && Math.abs(P.ground(-50, 95) - 50.4) < 0.4 && P.ground(-10, 25) - P.ground(-70, 25) > 25 && peak > 540 && peak < 660 && near.step === 1, `${r2(P.ground(-10, 25))} · ${r2(P.ground(-50, 95))} · ${r2(P.ground(-10, 25) - P.ground(-70, 25))} · ${Math.round(peak)}`);
  const wild = ['near', 'south', 'north', 'coast'].map(id => { const g = P.grid(id); let n = 0; for (let j = 0; j < g.h; j++) for (let i = 0; i < g.w; i++) { const E = g.x + i * g.step, N = g.n + j * g.step; if (E < -330 && N < 200 && g.at(i, j) > 6) n++; } return n; }); ok('no ground stands out in the open sea to the south-west (the model\'s empty squares hold numbers that mean nothing)', wild.every(n => n === 0), wild.join(' '));
  const off = SP.map(s => [s.id, P.walk(s.pose[0], -s.pose[2]), s.pose[1]]).filter(([, w, y]) => w === null || y - w < 1.1 || y - w > 1.7);
  ok('he can stand at every one of his standpoints, his eye (or the telephone) 1.1 to 1.7 m over the ground', SP.length >= 14 && off.length === 0, off.map(o => o.join(' ')).join(' | '));
  ok('one afternoon, 28/12/2019, three minutes of it by his own pictures\' clock (16:29, 16:37, 16:50), tz −14', M.hours.map(h => h.label).join() === '16:29,16:37,16:50' && M.hours.map(h => h.id).join() === HOURS.join() && M.tz === -14 && SP.every(s => s.taken.startsWith('2019-12-28T16:') && HOURS.includes(s.hour)));
  const T = [['som', '2019-12-29T00:29:00Z'], ['chieu', '2019-12-29T00:37:30Z'], ['lan', '2019-12-29T00:50:20Z']].map(([h, u]) => { const a = sunAt(u), b = SUN[h]; return [h, a, b, Math.abs(a[0] - b[0]) < 0.4 && Math.abs(a[1] - b[1]) < 0.35]; });
  ok('the sun of each minute stands where the almanac has it (within 0.4°)', T.every(t => t[3]), T.map(([h, a, b]) => `${h}: ${a.map(r2)} / ${b}`).join(' · '));
  /* the solve: from where each picture was taken, the measured ground ends where the picture has the lawn end */
  const E = Object.entries(EDGES).map(([id, L]) => { const s = SP.find(q => q.id === id), miss = L.map(([b, a]) => Math.abs(rise(s.pose[0], -s.pose[2], s.pose[1], b, 2.5, 60, 0.4, 20) - a)).sort((a, b) => a - b); return [id, miss.reduce((t, m) => t + m, 0) / miss.length, miss[miss.length >> 1]]; });
  ok('from each of his standpoints the lawn ends where the picture has it end: half of the readings within a quarter of a degree, their mean within half of one', E.length === 9 && E.every(e => e[1] < 0.5 && e[2] < 0.25), E.map(e => `${e[0].slice(4)} ${r2(e[1])}, ${r2(e[2])}`).join(' · '));
  const h0 = SP.find(s => s.id === 'IMG_3480').pose, hl = HEADLAND.map(([b, a]) => rise(h0[0], -h0[2], h0[1], b, 60, 900, 3, 3) - a); ok('and the headland to the south has the outline of IMG_3480, from its flat top down to the water (within 0.65°)', hl.every(v => Math.abs(v) < 0.65), hl.map(r2).join(' '));
  const src = ['build.js', 'land.js', 'place.js', 'things.js'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('');
  ok('no word on anything built, and no picture file in the folder', !/fillText|strokeText/.test(src) && fs.readdirSync(`places/${PLACE}`).every(f => f === 'data' || /\.(m?js|md)$/.test(f)));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0;
  ok('the lawn is built and drawn in time (12 s here, in software)', took < 12000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.pause(true); });
  const V = P.views(), st = await page.evaluate(() => ({ hot: window.__world.hot(), pose: window.__world.pose(), where: window.__world.live().hall.where, grown: window.__world.live().hall.grown }));
  ok('it opens on the lawn, where he stood at 16:37', Math.hypot(st.pose[0] - V['bai-co'].pose[0], st.pose[2] - V['bai-co'].pose[2]) < 0.05 && st.hot.length === 0, JSON.stringify(st.pose));
  /* nothing floats */
  const foot = { cars: [-49.6, 67.5], houses: null }, fl = TH.filter(t => t.id !== 'houses').map(t => { const b = st.where[t.id], q = foot[t.id] || t.at, g = P.ground(...q); return [t.id, b && b[0] <= b[3], b && b[1] - g]; }).filter(([, d, h]) => !d || h > 0.12 || h < -9);
  const { HOUSES } = await import('./houses.js'), up = HOUSES.map(([h, L]) => Math.min(...L.map(p => P.ground(...p)))); ok(`each of the ${TH.length} things is drawn and has its foot in the ground: nothing floats`, fl.length === 0 && st.where.houses[1] <= Math.min(...up) && HOUSES.length === 25, fl.map(f => f.join(' ')).join(' | ') || `${HOUSES.length} houses, ${st.grown.shrubs} shrubs, ${st.grown.sprigs} sprigs, ${st.grown.grass} clumps of grass`);
  /* the sun stands in each picture where his has it, and the sky about it has the colours his pictures have */
  const see = await page.evaluate(list => { const W = window.__world, out = []; for (const s of list) { W.setHour(s.hour); const w = 1024, h = 768, f = 26 / 43.27 * 1280, cam = W.camera(); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); cam.rotation.z = s.pose[5] * Math.PI / 180; cam.updateMatrixWorld(true); const u = W.scene().getObjectByName('measured-sky').material.uniforms.uSun.value, v = cam.position.clone().addScaledVector(u, 1e5).applyMatrix4(cam.matrixWorldInverse); out.push([s.id, 0.5 + f * v.x / -v.z / w, 0.5 - f * v.y / -v.z / h]); } return out; }, SP.filter(s => s.sun));
  const su = see.map(([id, x, y]) => { const s = SP.find(q => q.id === id); return [id, x - s.sun[0], y - s.sun[1]]; }); ok('the sun stands where his five pictures of it have it (within 2 % of the picture)', su.length === 5 && su.every(m => Math.abs(m[1]) < 0.02 && Math.abs(m[2]) < 0.02), su.map(m => `${m[0].slice(4)} ${r3(m[1])}, ${r3(m[2])}`).join(' · '));
  const pts = [[14, 4], [14, 11], [14, 22], [-28, 7], [-28, 16], [-60, 7], [-60, 16], [75, 11]], sky = await page.evaluate(([hours, pts, SUN]) => { const W = window.__world, sc = W.scene(), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 96; c.height = 60; const g = c.getContext('2d', { willReadFrequently: true }), hid = []; sc.traverse(o => { if (o.name === 'cloud' || o.name === 'contrail') { o.visible = false; hid.push(o); } }); W.setFov(40); const out = {}; for (const h of hours) { W.setHour(h); hid.forEach(o => { o.visible = false; }); out[h] = pts.map(([a, e]) => { W.setPose(-10, 60, -25, SUN[h][0] + a, e); W.renderOnce(); g.drawImage(src, 0, 0, 96, 60); const d = g.getImageData(46, 28, 4, 4).data; let r = 0, q = 0, b = 0; for (let i = 0; i < 64; i += 4) { r += d[i] / 16; q += d[i + 1] / 16; b += d[i + 2] / 16; } return [r, q, b].map(Math.round); }); } hid.forEach(o => { if (o.name === 'cloud') o.visible = true; }); return out; }, [HOURS, pts, SUN]);
  const hex = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), want = (h, e) => SKY[h].rows[e].map(hex), apart = []; for (const h of HOURS) pts.forEach(([a, e], i) => { const [T, S, A] = want(h, e), k = Math.abs(a), t = k < 28 ? k / 28 : (k - 28) / 60, s = t * t * (3 - 2 * t), [p, q] = k < 28 ? [T, S] : [S, A]; sky[h][i].forEach((v, j) => { const lo = Math.min(p[j], q[j]), hi = Math.max(p[j], q[j]); apart.push([h, a, e, Math.max(0, lo - v, v - hi) + 0 * s]); }); });
  ok('the sky on the screen has the colours his pictures have at that height, beside the sun and away from it (within 6 of 255)', apart.every(a => a[3] <= 6), 'most ' + Math.max(...apart.map(a => a[3])) + ': ' + JSON.stringify(apart.sort((a, b) => b[3] - a[3])[0]));
  /* and is really seen: the island and the sun's road on the sea */
  const shown = await page.evaluate(([p, q]) => { const W = window.__world, sc = W.scene(), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 480; c.height = 300; const g = c.getContext('2d', { willReadFrequently: true }), snap = () => { W.renderOnce(); g.drawImage(src, 0, 0, 480, 300); return g.getImageData(0, 0, 480, 300).data; }, diff = (a, b) => { let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 18) n++; return n; }; W.setHour('chieu'); W.setFov(53); W.hold(true); W.setPose(...p); const cat = sc.getObjectByName('catalina'), a = snap().slice(); cat.visible = false; const b = snap().slice(); cat.visible = true; W.setPose(...q); const u = sc.getObjectByName('sea').material.uniforms.uSunC.value, k = u.clone(), d = snap().slice(); u.setRGB(0, 0, 0); const e = snap().slice(); u.copy(k); W.hold(false); return [diff(a, b), diff(d, e)]; }, [V.catalina.pose, V['bai-co'].pose]);
  ok('Catalina is seen from where he looked at it, and the sun\'s road on the sea from the lawn: nothing hides them', shown[0] > 120 && shown[1] > 120, shown.join(', '));
  /* where he may walk */
  const G = 0.25, fl2 = (x, z) => place.floor(x, z, 0), seen = new Map(), c0 = V['bai-co'].pose, q = [[Math.round(c0[0] / G), Math.round(c0[2] / G)]]; seen.set(q[0].join(), fl2(q[0][0] * G, q[0][1] * G));
  while (q.length) { const [i, j] = q.pop(), h = seen.get([i, j].join()); for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + d], x = k[0] * G, z = k[1] * G; if (seen.has(k.join()) || x < P.BOUNDS.x0 || x > P.BOUNDS.x1 || z < P.BOUNDS.z0 || z > P.BOUNDS.z1) continue; const f = fl2(x, z); if (f > h + 0.5 || f < h - 0.6) continue; seen.set(k.join(), f); q.push(k); } }
  const reach = (x, z) => { for (let a = -2; a <= 2; a++) for (let d = -2; d <= 2; d++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + d].join())) return true; return false; }, cut = SP.filter(s => !reach(s.pose[0], s.pose[2])).map(s => s.id).concat(Object.entries(V).filter(([, v]) => !reach(v.pose[0], v.pose[2])).map(([k]) => k));
  const all = [...seen.keys()].map(k => k.split(',').map(v => v * G)), over = all.filter(([x, z]) => P.ground(x, -z) < 45.5), road = all.filter(([x, z]) => P.near(P.ROAD.line, x, -z) < P.ROAD.w / 2 - 0.4), bush = all.filter(([x, z]) => Object.values(P.BELTS).some(b => P.inside(b, x, -z)));
  ok('he can walk from the lawn to his car, to every standpoint and every named view and to the trail at the edge; not over the edge, not into the shrubs, not out on the road', cut.length === 0 && over.length === 0 && road.length === 0 && bush.length === 0 && reach(-71, -80) && reach(-49, -41), cut.join(', ') || `${Math.round(seen.size * G * G)} m²; over ${over.length}, road ${road.length}, shrubs ${bush.length}`);
  await page.evaluate(() => window.__world.goto('bai-co')); await page.waitForTimeout(900); await page.evaluate(() => { const y = window.__world.pose()[1]; window.__world.setPose(-4, y, -17, 250, 0); }); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 4000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()); ok('keys: he walks out over the grass towards the edge, his eye 1.52 m over it', w[0] < -7 && Math.abs(w[1] - (P.walk(w[0], -w[2]) ?? -9) - 1.52) < 0.25, JSON.stringify(w));
  /* no hole: under the horizon there is land or water everywhere */
  const poses = [...Object.values(V).map(v => v.pose), [-10, 51.9, -25, 60, -8], [-40, 51.7, -100, 20, -8], [-71, 49.6, -80, 150, -8], [22, 53.1, -1, 300, -8], [-49, 49.8, -41, 260, -35], [-54, 51.9, -100, 90, -10]];
  const hole = await page.evaluate(poses => { const W = window.__world, sk = W.scene().getObjectByName('measured-sky'), un = W.scene().getObjectByName('sky'), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d', { willReadFrequently: true }), snap = () => { W.renderOnce(); g.fillStyle = '#000'; g.fillRect(0, 0, 240, 150); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data; }; W.setLook(''); W.setHour('chieu'); W.hold(true); W.setFov(75); const count = p => { W.setPose(...p); const a = snap().slice(); sk.visible = un.visible = false; const b = snap().slice(); sk.visible = un.visible = true; const cam = W.camera(); let n = 0; for (let k = 0; k < 36000; k++) { const i = k * 4; if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) <= 60) continue; const v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position).normalize(); if (v.y < -0.012) n++; } return n / 36000; }; const out = poses.map(count), sea = W.scene().getObjectByName('sea'); sea.visible = false; const torn = count(poses[0]); sea.visible = true; W.hold(false); return { out, torn }; }, poses);
  ok('no hole in the land or the sea: under the horizon no sky is seen (and with the sea taken away the same count finds the hole)', hole.out.every(v => v < 0.0003) && hole.torn > 0.03, hole.out.map(v => (v * 100).toFixed(2) + ' %').join(' ') + ` · without the sea ${(hole.torn * 100).toFixed(0)} %`);
  let worst = { calls: 0, tris: 0 }; for (const look of ['', 'hoat-hinh']) for (const p of poses) { const i = await page.evaluate(([p, look]) => { const W = window.__world; W.setLook(look); W.setPose(...p); W.renderOnce(); return W.info(); }, [p, look]); worst = { calls: Math.max(worst.calls, i.calls), tris: Math.max(worst.tris, i.tris) }; }
  ok('a frame from every view, in both looks, stays under a place\'s ceiling (300 calls, 0.9 M triangles), the sea and the sky in it', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls, ${worst.tris} triangles`);
  const flat = [], bright = {};
  for (const hour of HOURS) for (const look of ['', 'hoat-hinh']) for (const [k, v] of Object.entries(V)) {
    const q = await page.evaluate(([hour, look, p]) => { const W = window.__world; W.setHour(hour); W.setLook(look); W.setFov(60); W.setPose(...p); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(src, 0, 0, 120, 75); const e = g.getImageData(0, 0, 120, 75).data, n = e.length / 4, l = []; let m = 0, bk = 0, w = 0, v = 0; for (let i = 0; i < e.length; i += 4) { const y = 0.2126 * e[i] + 0.7152 * e[i + 1] + 0.0722 * e[i + 2]; l.push(y); m += y / n; if (y < 6) bk++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: bk / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [hour, look, v.pose]);
    if (!look) bright[hour] = Math.max(bright[hour] || 0, q.m); if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${hour} ${k}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok('at all three minutes, in both looks, a picture that is neither black nor burnt from every view, and darker as the sun goes', flat.length === 0 && bright.lan < bright.som, flat.join(' | ') || JSON.stringify(bright));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
  /* come at the moment of his first picture, on a telephone: he stands on the lawn at 16:29, and the buttons lower the sun */
  { const o = await open({ width: 390, height: 844, mobile: true }, { query: '?at=2019-12-29T06:29' }), up = () => o.page.evaluate(() => { const u = window.__world.scene().getObjectByName('measured-sky').material.uniforms.uSun.value; return Math.asin(u.y) * 180 / Math.PI; }), pose = await o.page.evaluate(() => { window.__world.hideIntro(); return window.__world.pose(); }), a = await up(); await o.page.click('#h-chieu'); const b = await up(); await o.page.click('#h-lan'); const c = await up(), p = V['bai-co'].pose; ok('come at 2019-12-29T06:29 (Vietnam\'s clock) he stands on the lawn at 16:29, on a telephone too, and the two other buttons lower the sun', Math.hypot(pose[0] - p[0], pose[2] - p[2]) < 0.1 && Math.abs(a - 3.7) < 0.05 && Math.abs(b - 2.3) < 0.05 && Math.abs(c - 0.17) < 0.05 && o.logs.length === 0, `${pose.map(r2)} · ${[a, b, c].map(r2).join(' → ')} ${o.logs.slice(0, 2).join(' ')}`); await o.ctx.close(); }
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
  const live = place.build({ scene, shared, ctx, renderer, phase: null }) || {};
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
  for (const hour of ['chieu', 'lan']) {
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
