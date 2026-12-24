// The bluff at Point Vicente on his two days: holds what is built to the measured ground, to the solve of his pictures and to the sun of those minutes.
// Run from the module's folder after a build: node places/point-vicente/checks.mjs  (modelled on places/manhattan-village/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'point-vicente';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, r3 = v => Math.round(v * 1000) / 1000;
const OWNED = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.some(p => (p.inside || []).some(i => i.scene === PLACE));
const DAYS = ['2019-12-28', '2021-07-03'];

let P, place, TH, SP, SUN;
try {
  P = await import('./plan.js'); const before = typeof document, mod = await import('./place.js'); place = mod.default; SUN = mod.SUN; TH = (await import('./things.js')).THINGS; SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }

/** where the sun stands over the bluff (degrees from north, degrees up), by the almanac's own short formula */
function sunAt(utc) { const D = Math.PI / 180, d = (Date.parse(utc) - Date.UTC(2000, 0, 1, 12)) / 864e5, g = (357.529 + 0.98560028 * d) * D, L = (280.459 + 0.98564736 * d + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * D, e = 23.436 * D, ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), de = Math.asin(Math.sin(e) * Math.sin(L)), H = ((18.697374558 + 24.06570982441908 * d) * 15 - 118.41) * D - ra, p = 33.745 * D; return [(Math.atan2(-Math.sin(H), Math.tan(de) * Math.cos(p) - Math.sin(p) * Math.cos(H)) / D + 360) % 360, Math.asin(Math.sin(p) * Math.sin(de) + Math.cos(p) * Math.cos(de) * Math.cos(H)) / D]; }
{
  const bad = [], ids = new Set(), M = place.meta;
  for (const t of TH) { if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id); if (!/IMG_\d{4}/.test(t.seen || '')) bad.push(`${t.id}: no picture`); if (!['solve', 'map', 'ray', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`); }
  ok('every row names its picture and says how its place was found', bad.length === 0 && TH.length >= 10, bad.join(' | ') || `${TH.length} rows; ${['solve', 'map', 'ray', 'eye'].map(s => s + ' ' + TH.filter(t => t.src === s).length).join(', ')}`);
  const near = P.grid('near'), cat = P.grid('catalina'); let peak = 0; for (let j = 0; j < cat.h; j++) for (let i = 0; i < cat.w; i++) peak = Math.max(peak, cat.at(i, j));
  ok('the measured ground: 39.5 m at the lighthouse, 43 on the terrace, a cliff of over 30 m under the rail, Catalina about 600 m high', Math.abs(P.ground(0, 0) - 39.5) < 0.4 && Math.abs(P.ground(-85, 334) - 43.1) < 0.4 && P.ground(-111.7, 303.5) - P.ground(-128, 268) > 30 && peak > 540 && peak < 660 && near.step === 1, `${r2(P.ground(0, 0))} · ${r2(P.ground(-85, 334))} · ${r2(P.ground(-111.7, 303.5) - P.ground(-128, 268))} · ${Math.round(peak)}`);
  const off = SP.map(s => [s.id, P.walk(s.pose[0], -s.pose[2]), s.pose[1]]).filter(([, w, y]) => w === null || y - w < 1.1 || y - w > 1.7);
  ok('he can stand at every one of his standpoints, his eye (or the telephone) 1.1 to 1.7 m over the ground', SP.length >= 12 && off.length === 0, off.map(o => o.join(' ')).join(' | '));
  ok('two days, one ground: 28/12/2019 (15:34–15:42) and 3/7/2021 (17:57–18:42), a button each, two hours, tz −14', M.phases.map(p => p.id).join() === DAYS.join() && M.hours.length === 2 && M.tz === -14 && SP.every(s => DAYS.includes(s.taken.slice(0, 10)) && s.phase === s.taken.slice(0, 10)));
  const T = [['2019-12-28', 'chieu', '2019-12-28T23:38:25Z'], ['2019-12-28', 'hoang-hon', '2019-12-29T00:40:00Z'], ['2021-07-03', 'chieu', '2021-07-04T01:42:30Z'], ['2021-07-03', 'hoang-hon', '2021-07-04T03:00:00Z']].map(([d, h, u]) => { const a = sunAt(u), b = SUN[d][h]; return [d, h, a, b, Math.abs(a[0] - b[0]) < 0.8 && Math.abs(a[1] - b[1]) < 0.7]; });
  ok('the sun of each day and hour stands where the almanac has it (within 0.8°)', T.every(t => t[4]), T.map(([d, h, a, b]) => `${d} ${h}: ${a.map(r2)} / ${b}`).join(' · '));
  const src = ['build.js', 'land.js', 'place.js', 'things.js'].map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('');
  ok('no word on anything built, and no picture file in the folder', !/fillText|strokeText/.test(src) && fs.readdirSync(`places/${PLACE}`).every(f => f === 'data' || /\.(m?js|md)$/.test(f)));
}
/* the button that lists the spots, on every place's page: the place's own word (meta.spots), "Phòng" where it says none */
{
  const bad = [], said = {}; for (const id of fs.readdirSync('places').filter(d => fs.existsSync(`places/${d}/place.js`)).sort()) {
    const M = (await import(`../${id}/meta.js`)).default; if (M.engine === 'world') continue; const h = fs.readFileSync(`dist/places/${id}.html`, 'utf8'), b = (h.match(/id="b-rooms"[^>]*>([^<]*)</) || [])[1], l = (h.match(/id="rooms"[^>]*aria-label="([^"]*)"/) || [])[1], w = M.spots || 'Phòng'; (said[b] = said[b] || []).push(id); if (b !== w || l !== 'Các ' + w.toLowerCase()) bad.push(`${id}: "${b}", "${l}"`); }
  const own = (said['Chỗ đứng'] || []).join(); ok('the button that lists the spots says each place\'s own word: "Chỗ đứng" here and at the mall, "Phòng" in the rooms', bad.length === 0 && /manhattan-village/.test(own) && /point-vicente/.test(own) && ['anza-20606', 'gardena-2112', 'van-bao-507'].every(i => (said['Phòng'] || []).includes(i)), bad.join(' | ') || Object.entries(said).map(([w, l]) => `${w}: ${l.join(', ')}`).join(' · '));
}
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const t0 = Date.now(), { page, ctx, logs } = await open({ width: 960, height: 600 }), took = Date.now() - t0;
  ok('the bluff is built and drawn in time (12 s here, in software)', took < 12000, `${(took / 1000).toFixed(1)} s with the page`);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.pause(true); });
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), pose: window.__world.pose(), where: window.__world.live().hall.where, phase: window.__world.phase() }));
  ok('it opens on 28/12/2019 at the rail, where he stood at 15:36', st.phase === DAYS[0] && Math.hypot(st.pose[0] + 111.7, st.pose[2] + 303.5) < 0.05, JSON.stringify(st.pose));
  /* nothing floats */
  const fl = TH.map(t => { const b = st.where[t.id], g = P.ground(...t.at); return [t.id, b && b[0] <= b[3], b && b[1] - g]; }).filter(([, d, h]) => !d || h > 0.05 || h < -9);
  ok(`each of the ${TH.length} things is drawn and has its foot in the ground: nothing floats`, fl.length === 0, fl.map(f => f.join(' ')).join(' | '));
  const palms = P.PALMS.map(([E, N, top]) => top - P.ground(E, N)); ok('every palm stands on the ground, 9 to 25 m tall', palms.every(h => h > 9 && h < 25), `${palms.length} palms, ${r2(Math.min(...palms))} to ${r2(Math.max(...palms))} m`);
  /* the tower, the sun and the lone palm stand in each picture where his has them */
  const see = await page.evaluate(async list => { const W = window.__world, out = []; for (const s of list) { await W.setPhase(s.phase); W.setHour('chieu'); const w = s.up ? 768 : 1024, h = s.up ? 1024 : 768, f = s.mm / 43.27 * 1280, cam = W.camera(); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); cam.rotation.z = s.pose[5] * Math.PI / 180; cam.updateMatrixWorld(true); const at = (x, y, z) => { const v = cam.position.clone().set(x, y, z).applyMatrix4(cam.matrixWorldInverse); return v.z < 0 ? [0.5 + f * v.x / -v.z / w, 0.5 - f * v.y / -v.z / h] : null; }, sun = W.scene().getObjectByName('sky').material.uniforms.uSunDir.value; out.push({ id: s.id, top: at(-1, 60, -5), gal: at(-1, 54.9, -5), palm: at(9, 58.5, -5), sun: at(cam.position.x + sun.x * 1e5, cam.position.y + sun.y * 1e5, cam.position.z + sun.z * 1e5) }); } await W.setPhase('2019-12-28'); return out; }, SP);
  const by = Object.fromEntries(see.map(s => [s.id, s])), miss = SP.filter(s => s.tower).map(s => [s.id, by[s.id].top[0] - s.tower[0], by[s.id].top[1] - s.tower[1]]);
  ok('from each of his standpoints the lighthouse stands where his picture has it: within 1.2 % of the picture\'s width and height', miss.length === 9 && miss.every(m => Math.abs(m[1]) < 0.012 && Math.abs(m[2]) < 0.012), miss.map(m => `${m[0].slice(4)} ${r3(m[1])}, ${r3(m[2])}`).join(' · '));
  const size = [['IMG_3465', 42 / 1200], ['IMG_3468', 34 / 1200]].map(([id, want]) => [id, (by[id].gal[1] - by[id].top[1]) / want]);
  ok('and as big: from the gallery to the top within 12 % of what the pictures have', size.every(s => Math.abs(s[1] - 1) < 0.12), size.map(s => `${s[0].slice(4)} ×${r2(s[1])}`).join(' · '));
  const su = SP.filter(s => s.sun).map(s => [s.id, by[s.id].sun[0] - s.sun[0], by[s.id].sun[1] - s.sun[1]]); ok('the sun stands where his pictures have it (15:38: within 2 %; 18:42, a heading set by eye: within 5 %)', su.length === 2 && Math.abs(su[0][1]) < 0.02 && Math.abs(su[0][2]) < 0.02 && Math.abs(su[1][1]) < 0.05 && Math.abs(su[1][2]) < 0.05, su.map(m => `${m[0].slice(4)} ${r3(m[1])}, ${r3(m[2])}`).join(' · '));
  ok('the lone palm stands left of the tower as in IMG_3465 and 3468 (within 1.5 %)', Math.abs(by.IMG_3465.palm[0] - 0.2) < 0.015 && Math.abs(by.IMG_3468.palm[0] - 0.123) < 0.015, `${r3(by.IMG_3465.palm[0])} (0.200) · ${r3(by.IMG_3468.palm[0])} (0.123)`);
  /* and are really seen: nothing in front of them */
  const shown = await page.evaluate(([list, H]) => { const W = window.__world, sc = W.scene(), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 480; c.height = 300; const g = c.getContext('2d'), snap = () => { W.renderOnce(); g.drawImage(src, 0, 0, 480, 300); return g.getImageData(0, 0, 480, 300).data; }, diff = (a, b) => { let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 24) n++; return n; }; W.hold(true); const out = list.map(s => { W.setFov(s.mm > 40 ? 24 : 53); W.setPose(...s.pose.slice(0, 5)); const things = sc.getObjectByName('things'), cat = sc.getObjectByName('catalina'), a = snap().slice(); things.visible = false; const b = snap().slice(); things.visible = true; cat.visible = false; const d = snap().slice(); cat.visible = true; return [s.id, diff(a, b), diff(a, d)]; }); W.hold(false); return out; }, [SP.filter(s => s.phase === DAYS[0] && s.tower)]);
  ok('the tower and Catalina are seen from every standpoint of 2019: nothing hides them', shown.every(s => s[1] > 25 && s[2] > 40), shown.map(s => `${s[0].slice(4)}: ${s[1]}, ${s[2]}`).join(' · '));
  /* where he may walk */
  const G = 0.25, fl2 = (x, z) => place.floor(x, z, 0), seen = new Map(), c0 = P.views().cua.pose, q = [[Math.round(c0[0] / G), Math.round(c0[2] / G)]]; seen.set(q[0].join(), fl2(q[0][0] * G, q[0][1] * G));
  while (q.length) { const [i, j] = q.pop(), h = seen.get([i, j].join()); for (const [a, d] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + d], x = k[0] * G, z = k[1] * G; if (seen.has(k.join()) || x < P.BOUNDS.x0 || x > P.BOUNDS.x1 || z < P.BOUNDS.z0 || z > P.BOUNDS.z1) continue; const f = fl2(x, z); if (f > h + 0.5 || f < h - 0.6) continue; seen.set(k.join(), f); q.push(k); } }
  const reach = (x, z) => { for (let a = -2; a <= 2; a++) for (let d = -2; d <= 2; d++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + d].join())) return true; return false; }, cut = SP.filter(s => !reach(s.pose[0], s.pose[2])).map(s => s.id).concat(Object.entries(P.views()).filter(([, v]) => !reach(v.pose[0], v.pose[2])).map(([k]) => k));
  const over = [...seen.keys()].map(k => k.split(',').map(v => v * G)).filter(([x, z]) => P.ground(x, -z) < 38.5);
  ok('he can walk from the rail to every standpoint and every named view, and nowhere over the edge', cut.length === 0 && over.length === 0, cut.join(', ') || `${Math.round(seen.size * G * G)} m² of path, terrace and steps`);
  await page.evaluate(() => window.__world.goto('cua')); await page.waitForTimeout(900); await page.evaluate(() => window.__world.setPose(-105.9, 42, -305.2, 110, 0)); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 4000); await page.keyboard.up('KeyW'); const w = await page.evaluate(() => window.__world.pose()); ok('keys: he walks along the trail, his eye 1.52 m over it', w[0] > -103 && Math.abs(w[1] - (P.walk(w[0], -w[2]) ?? -9) - 1.52) < 0.25, JSON.stringify(w));
  /* the way out */
  const ra = st.hot.find(h => h.id === 'ra-ngoai'); await page.evaluate(p => { window.__world.setPose(p[0] + 1.3, p[1] + 0.3, p[2] + 3, 338, -5); window.__world.renderOnce(); }, ra.pos); const xy = await page.evaluate(p => window.__world.project(...p), ra.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100); const card = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent })); await page.evaluate(() => { const x = document.querySelector('#card.on .x'); if (x) x.click(); });
  ok('one bright dot, `ra-ngoai`, at the head of the trail, and a tap opens its card', st.hot.length === 1 && ra.r === 0.5 && card.on && card.t === 'Lối ra', JSON.stringify(card));
  /* no hole: under the horizon there is land or water everywhere. (the picture is laid on black each time: the edges of leaves are partly clear, and would else show the picture before) */
  const poses = [...Object.values(P.views()).map(v => v.pose), [-111.7, 41.55, -303.5, 60, -8], [-20, 45, -226, 80, -8], [34, 49.6, -125.5, 100, -8], [-3.2, 48.4, -200.7, 240, -40], [-93, 44.6, -330, 0, -10], [-105, 42.4, -341, 90, 0]];
  const sky = await page.evaluate(poses => { const W = window.__world, sk = W.scene().getObjectByName('sky'), src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), snap = () => { W.renderOnce(); g.fillStyle = '#000'; g.fillRect(0, 0, 240, 150); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data; }; W.setLook(''); W.hold(true); W.setFov(75); const count = p => { W.setPose(...p); const a = snap().slice(); sk.visible = false; const b = snap().slice(); sk.visible = true; const cam = W.camera(); let n = 0; for (let k = 0; k < 36000; k++) { const i = k * 4; if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) <= 60) continue; const v = cam.position.clone().set(((k % 240) + 0.5) / 120 - 1, 1 - ((k / 240 | 0) + 0.5) / 75, 0.5).unproject(cam).sub(cam.position).normalize(); if (v.y < -0.012) n++; } return n / 36000; }; const out = poses.map(count), sea = W.scene().getObjectByName('sea'); sea.visible = false; const torn = count(poses[0]); sea.visible = true; W.hold(false); return { out, torn }; }, poses);
  ok('no hole in the land or the sea: under the horizon no sky is seen (and with the sea taken away the same count finds the hole)', sky.out.every(v => v < 0.0003) && sky.torn > 0.1, sky.out.map(v => (v * 100).toFixed(2) + ' %').join(' ') + ` · without the sea ${(sky.torn * 100).toFixed(0)} %`);
  let worst = { calls: 0, tris: 0 }; for (const look of ['', 'hoat-hinh']) for (const p of poses) { const i = await page.evaluate(([p, look]) => { const W = window.__world; W.setLook(look); W.setPose(...p); W.renderOnce(); return W.info(); }, [p, look]); worst = { calls: Math.max(worst.calls, i.calls), tris: Math.max(worst.tris, i.tris) }; }
  ok('a frame from every view, in both looks, stays under a place\'s ceiling (300 calls, 0.9 M triangles), the sea and the sky in it', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls, ${worst.tris} triangles`);
  const flat = [], bright = {};
  for (const d of DAYS) for (const hour of ['chieu', 'hoang-hon']) for (const look of ['', 'hoat-hinh']) for (const [k, v] of Object.entries(P.views())) {
    const q = await page.evaluate(async ([d, hour, look, p]) => { const W = window.__world; if (W.phase() !== d) await W.setPhase(d); W.setHour(hour); W.setLook(look); W.setFov(60); W.setPose(...p); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const e = g.getImageData(0, 0, 120, 75).data, n = e.length / 4, l = []; let m = 0, bk = 0, w = 0, v = 0; for (let i = 0; i < e.length; i += 4) { const y = 0.2126 * e[i] + 0.7152 * e[i + 1] + 0.0722 * e[i + 2]; l.push(y); m += y / n; if (y < 6) bk++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: bk / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [d, hour, look, v.pose]);
    if (!look) bright[d + hour] = Math.max(bright[d + hour] || 0, q.m); if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${d} ${hour} ${k}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok('on both days, at both hours, in both looks, a picture that is neither black nor burnt from every view', flat.length === 0, flat.join(' | ') || JSON.stringify(bright));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
  await ctx.close();
  /* come at a moment, he stands where he stood that day */
  for (const [at, day, v] of [['2019-12-29T05:38', DAYS[0], 'cua'], ['2021-07-04T08:36', DAYS[1], 'san']]) { const o = await open({ width: 390, height: 844, mobile: true }, { query: `?at=${at}` }), g = await o.page.evaluate(() => ({ phase: window.__world.phase(), pose: window.__world.pose() })), p = P.views()[v].pose; ok(`come at ${at} (Vietnam's clock) he stands on ${day} at "${P.views()[v].name}", on a telephone too`, g.phase === day && Math.hypot(g.pose[0] - p[0], g.pose[2] - p[2]) < 0.1 && o.logs.length === 0, `${g.phase} ${g.pose.map(r2)} ${o.logs.slice(0, 2).join(' ')}`); await o.ctx.close(); }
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
  for (const [day, hour] of [['2019-12-28', 'chieu'], ['2021-07-03', 'hoang-hon']]) {
    const o = await page.evaluate(([h, v, d]) => { window.__day = d; return window.__run(h, v); }, [hour, views, day]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (hour === 'chieu') ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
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
