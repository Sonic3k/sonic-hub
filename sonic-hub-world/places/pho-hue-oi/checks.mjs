// Phở Huế Ơi: opens the dining room the way a visitor would and checks that it holds — what was built is what plan.js
// says (the room, the bench, the name on the planks, the tables), the walker gets down every aisle and to every bright
// dot, a frame stays under a walked place's ceiling at every view and hour, the three hours differ as they should, and
// the room keeps to what a place entered from a world must be (README: its hours, the view at the door, the dot on the
// door, nothing made when the module is read, drawn again after its scene was thrown away).
// Run from the module's folder after a build: node places/pho-hue-oi/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import * as P from './plan.js';
import meta from './meta.js';

const PLACE = 'pho-hue-oi';
const CEIL = { calls: 300, tris: 0.9e6, texMB: 60 };
const { ROOM, BENCH, SIGN, TABLE, TWO, TABLES, COUNTER, DOOR, FRONT, VIEWS, HIS, HIS_SEAT, PLANKS } = P, W = ROOM.w, D = ROOM.d, H = ROOM.h;
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const near = (a, b, e = 0.011) => Math.abs(a - b) <= e;

/* ── before any page: the place as a module (this is how the world's page carries it) ── */
{
  const had = 'document' in globalThis;
  let place = null, err = '';
  try { place = (await import('./place.js')).default; } catch (e) { err = String(e && e.message || e); }
  ok('the module is read without a canvas or a document: nothing is made until the room is built', !had && place && typeof place.build === 'function', err);
  const hs = meta.hours.map(h => `${h.id}:${h.from}`).join(' ');
  ok('its hours are the world\'s three (sang from 5, chieu from 16, toi from 20), its clock California\'s', hs === 'sang:5 chieu:16 toi:20' && meta.tz === -14 && place && ['sang', 'chieu', 'toi'].every(id => place.light.hours[id]), hs + ', tz ' + meta.tz);
  const cua = VIEWS.cua && VIEWS.cua.pose, h = cua ? ((cua[3] % 360) + 360) % 360 : -1;
  ok('views.cua stands just inside the door and looks into the room', cua && Math.abs(cua[0] - DOOR.x) < 0.3 && D - cua[2] > 0.6 && D - cua[2] < 1.6 && (h < 80 || h > 280), cua ? `${(D - cua[2]).toFixed(2)} m in from the glass, heading ${h}°` : 'no such view');
  /* the front as the survey of Street View has it (BOARD 29/11 03:50): glass on z 3200.9, from x 3055.1 to the party
     wall, one leaf about 0.9 m with its middle at x ≈ 3057.3, lights of 0.4, 1.4, [door], 1.4, 1.3, 1.6 m (±0.3) */
  const lw = P.FRONT.lights.map(([a, b]) => b - a), want = [0.4, 1.4, 1.4, 1.3, 1.6], gz = P.WORLD.z + D + 0.06;
  ok('the front as surveyed: the glass 2.4 m back under the arcade, one door leaf at x 3057.3, the lights either side', Math.abs(gz - 3200.9) < 0.05 && Math.abs(P.DOOR_WORLD.x - 3057.3) < 0.3 && Math.abs(DOOR.x1 - DOOR.x0 - 0.9) < 0.05 && lw.length === 5 && lw.every((w, i) => Math.abs(w - want[i]) < 0.3) && Math.abs(P.WORLD.x + P.FRONT.x0 - 3055.1) < 0.05 && Math.abs(P.WORLD.x + P.FRONT.lights[4][1] + P.FRONT.mull - (P.WORLD.x + W)) < 0.01 && Math.abs(P.WORLD.z + P.OUT.arcade - 3203.3) < 0.01,
    `glass at z ${gz.toFixed(2)}; door x ${(P.WORLD.x + DOOR.x0).toFixed(2)}…${(P.WORLD.x + DOOR.x1).toFixed(2)}; lights ${lw.map(w => w.toFixed(2)).join(', ')} m; the arcade's piers at z ${(P.WORLD.z + P.OUT.arcade).toFixed(2)}`);
  const { BARN, LETTERS } = await import('./mat.js');
  ok('the planks\' picture has the rows plan.js says, and the name\'s canvas the letters', near(BARN.h / BARN.rows, PLANKS.row, 1e-6) && near(SIGN.width / (SIGN.letter / LETTERS.cap), LETTERS.w / LETTERS.h, 0.02), `${(BARN.h / BARN.rows * 100).toFixed(1)} cm a row; the word ${(SIGN.width / SIGN.letter).toFixed(1)} times as wide as its letters are tall`);
}

const browser = await launch();
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: PLACE, ...more });

/* ── a wide screen ── */
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  await page.evaluate(() => window.__world.hideIntro());
  const S = await page.evaluate(() => window.__world.solids().map(s => [s.x0, s.x1, s.z0, s.z1, s.y0, s.y1].map(v => +v.toFixed(3))));
  const box = (x0, x1, z0, z1, y1) => S.find(s => near(s[0], x0) && near(s[1], x1) && near(s[2], z0) && near(s[3], z1) && (y1 == null || near(s[5], y1)));

  /* what was built against the plan */
  const walls = { west: S.some(s => near(s[1], 0) && s[3] - s[2] > D - 0.5), east: S.some(s => near(s[0], W) && s[3] - s[2] > D - 0.5), north: S.some(s => near(s[3], 0) && s[1] - s[0] > 3 && s[5] > H - 0.01), south: S.some(s => near(s[2], D) && s[1] - s[0] > W - 0.5) };
  ok('the room is as wide and as deep as the plan has it, walled all round', Object.values(walls).every(Boolean), `${W} × ${D} m, ${H} m high; walls found: ${Object.entries(walls).filter(e => e[1]).map(e => e[0]).join(' ')}`);
  const bench = box(W - BENCH.depth, W - 0.012, BENCH.z0 - 0.04, BENCH.z1, BENCH.cap);
  ok('the long bench stands along the planks from the glass, 5 m of it, its cap 1.07 m up', !!bench && near(BENCH.z1 - BENCH.z0, 4.9, 0.11), bench ? `x ${bench[0]}…${bench[1]}, z ${bench[2]}…${bench[3]}, cap ${bench[5]} m` : 'not found');
  const tabs = TABLES.map(t => (t.two ? box(t.x, t.x + TWO.w, t.z, t.z + TWO.l, TABLE.h) : box(t.x, t.x + TABLE.w, t.z, t.z + TABLE.l, TABLE.h)));
  ok('every table of the plan stands where it says, 0.75 m high', tabs.every(Boolean), `${tabs.filter(Boolean).length} of ${TABLES.length} tables`);
  const his = TABLES.filter(t => t.his).sort((a, b) => a.z - b.z);
  ok('his party\'s two tables are pushed together under the sign, by the bench', his.length === 2 && near(his[0].z + TABLE.l, his[1].z, 1e-6) && near(his[0].z, HIS.z0, 1e-6) && SIGN.z > HIS.z0 && SIGN.z < HIS.z1 && near(his[0].x + TABLE.w, W - BENCH.depth - 0.05), `z ${HIS.z0.toFixed(2)}…${HIS.z1.toFixed(2)}, the sign's middle at z ${SIGN.z.toFixed(2)}`);
  const chairs = S.filter(s => near(s[5], P.CHAIR.seat) && s[1] - s[0] < 0.65 && s[3] - s[2] < 0.65);   // (his own, pushed back askew, is wider)
  const want = TABLES.reduce((n, t) => n + (t.two ? 2 : t.bench ? 2 : 4), 0);
  ok('the chairs: two a side at the tables, none where the bench is', chairs.length === want, `${chairs.length} chairs for ${TABLES.length} tables (${want} wanted)`);
  ok('the counter is there and nobody walks behind it', !!S.find(s => near(s[0], COUNTER.x0 - 0.03) && near(s[1], COUNTER.x1 + 0.03) && near(s[5], COUNTER.h) && s[2] <= 0.001), `x ${COUNTER.x0}…${COUNTER.x1}, front at z ${COUNTER.z1}`);

  const parts = await page.evaluate(() => {
    const out = {}; window.__world.scene().traverse(o => { if (!o.isMesh || !o.material || !o.material.map || !o.material.map.image) return; const im = o.material.map.image, k = `${im.width}x${im.height}${o.material.alphaTest ? 'a' : ''}`; o.geometry.computeBoundingBox(); const b = o.geometry.boundingBox; (out[k] = out[k] || []).push([b.min.x, b.max.x, b.min.y, b.max.y, b.min.z, b.max.z].map(v => +v.toFixed(3))); });
    return out;
  });
  const sign = (parts['1024x160a'] || [])[0], planks = (parts['2048x1024'] || [])[0];
  ok('the name stands on the planks over his table: its letters 0.2 m high, their feet 1.89 m up, the word 1.6 m wide', sign && near(sign[5] - sign[4], SIGN.width) && near((sign[2] + sign[3]) / 2, SIGN.y0 + SIGN.letter / 2) && near((sign[4] + sign[5]) / 2, SIGN.z) && sign[0] < W && sign[0] > W - 0.05, sign ? `z ${sign[4]}…${sign[5]}, its middle ${((sign[2] + sign[3]) / 2).toFixed(3)} m up, ${((W - sign[0]) * 100).toFixed(1)} cm off the wall` : 'not found');
  ok('the planks cover the whole east wall, floor to ceiling', planks && near(planks[2], 0) && near(planks[3], H) && near(planks[4], 0) && near(planks[5], D) && planks[0] > W - 0.03, planks ? `y ${planks[2]}…${planks[3]}, z ${planks[4]}…${planks[5]}` : 'not found');

  /* the bright dots and their cards */
  const hot = await page.evaluate(() => window.__world.hot());
  const ids = [...new Set(hot.map(h => h.id))], need = ['ra-ngoai', 'ban', 'gia-vi', 'tuong-go', 'bang-ghe', 'cua-kinh', 'quay', 'thuc-don', 'bep'];
  ok('the bright dots: the door, his table, the tray, the planks, the bench, the glass, the counter, the menu, the pass', need.every(id => ids.includes(id)) && ids.length === need.length, ids.join(' '));
  const out = hot.find(h => h.id === 'ra-ngoai');
  ok('the dot on the door: `ra-ngoai`, half a metre round, on the door\'s glass', out && out.r === 0.5 && Math.abs(out.pos[0] - DOOR.x) < 0.05 && D - out.pos[2] < 0.3 && out.pos[1] > 0.9 && out.pos[1] < 1.5, out ? `at ${out.pos.map(v => v.toFixed(2)).join(', ')}` : 'missing');
  const cards = [];
  for (const id of need) { await page.evaluate(i => window.__world.card(i), id); cards.push(await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, n: document.getElementById('card-b').children.length }))); await page.evaluate(() => document.querySelector('#card [data-close]').click()); }
  ok('every dot opens a card that says something', cards.every(c => c.on && c.t.length > 2 && c.n >= 2), cards.map(c => c.t).join(' · '));

  /* the walker: a circle of 0.19 m that the solids between shin and shoulder stop (engine/nav.js). From the door he
     must get down every aisle, to every view and within arm's reach of every dot. */
  const B = { x0: 0.22, x1: W - 0.22, z0: 0.24, z1: D - 0.22 }, R = 0.19, step = 0.05, nx = Math.round((B.x1 - B.x0) / step) + 1, nz = Math.round((B.z1 - B.z0) / step) + 1;
  const blockers = S.filter(s => s[4] < 1.45 && s[5] > 0.3 && s[5] - s[4] >= 0.02);
  const free = new Uint8Array(nx * nz);
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) { const x = B.x0 + i * step, z = B.z0 + j * step; let f = 1; for (const s of blockers) { const cx = Math.max(s[0], Math.min(s[1], x)), cz = Math.max(s[2], Math.min(s[3], z)); if ((x - cx) ** 2 + (z - cz) ** 2 < R * R) { f = 0; break; } } free[i * nz + j] = f; }
  const cell = (x, z) => [Math.round((x - B.x0) / step), Math.round((z - B.z0) / step)];
  const seen = new Uint8Array(nx * nz), [si, sj] = cell(VIEWS.cua.pose[0], VIEWS.cua.pose[2]), q = [[si, sj]]; seen[si * nz + sj] = free[si * nz + sj];
  while (q.length) { const [i, j] = q.pop(); for (const [a, c] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) { if (a < 0 || c < 0 || a >= nx || c >= nz) continue; const k = a * nz + c; if (!free[k] || seen[k]) continue; seen[k] = 1; q.push([a, c]); } }
  const reach = (x, z, r = 0) => { const n = Math.ceil(r / step); const [i, j] = cell(x, z); for (let a = i - n; a <= i + n; a++) for (let c = j - n; c <= j + n; c++) { if (a < 0 || c < 0 || a >= nx || c >= nz) continue; if (seen[a * nz + c] && Math.hypot(B.x0 + a * step - x, B.z0 + c * step - z) <= r + 1e-9) return true; } return false; };
  const aisles = { 'along the bench\'s chairs': [6.75, 3.0], 'between the two rows': [4.08, 4.0], 'by the tables for two': [1.4, 4.0], 'before the counter': [2.2, 2.0], 'to the toilets\' passage': [8.4, 0.9], 'along the glass': [6.6, D - 0.5], 'the west end of the glass': [1.6, D - 0.5], 'at his seat': [HIS_SEAT.x, HIS_SEAT.z] };
  const stuck = Object.entries(aisles).filter(([, [x, z]]) => !reach(x, z, 0.1)).map(e => e[0]);
  ok('from the door the walker gets down every aisle between the tables', seen[si * nz + sj] === 1 && stuck.length === 0, stuck.length ? 'not reached: ' + stuck.join(', ') : `${Object.keys(aisles).length} places reached; ${(seen.reduce((a, b) => a + b, 0) * step * step).toFixed(1)} m² of floor to walk on`);
  const far = hot.filter(h => !reach(h.pos[0], h.pos[2], h.pos[1] > 1.9 ? 2.4 : 1.5)).map(h => h.id);
  ok('and comes within reach of every bright dot', far.length === 0, far.length ? 'out of reach: ' + far.join(', ') : `${hot.length} dots, each within 1.5 m of somewhere he can stand (2.4 m for the menu overhead)`);
  const lost = Object.entries(VIEWS).filter(([, v]) => !reach(v.pose[0], v.pose[2], 0.15)).map(e => e[0]);
  ok('every view stands where he could have walked to', lost.length === 0, lost.length ? 'cut off: ' + lost.join(', ') : Object.keys(VIEWS).join(' '));
  /* and really walking: up the aisle between the two rows with the key held, 8 seconds */
  const walk = await page.evaluate(async ([x, z0]) => { const H = window.__world; H.setPose(x, 1.52, z0, 0, 0); document.getElementById('scene').focus(); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', bubbles: true })); let top = 0, prev = H.pose(); for (let i = 0; i < 160; i++) { H.step(0.05); const p = H.pose(); top = Math.max(top, Math.hypot(p[0] - prev[0], p[2] - prev[2]) / 0.05); prev = p; } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', bubbles: true })); H.step(0.05); return { p: H.pose(), top }; }, [4.08, D - 0.6]);
  ok('walking: 8 s up the middle aisle with the key held takes him the length of the room at a walk, no faster', walk.p[2] < 2.6 && Math.abs(walk.p[0] - 4.08) < 0.5 && walk.top < 1.9, `from z ${(D - 0.6).toFixed(1)} to z ${walk.p[2]}, never faster than ${walk.top.toFixed(2)} m/s`);
  const bump = await page.evaluate(async ([x, z]) => { const H = window.__world; H.setPose(x, 1.52, z, 90, 0); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', bubbles: true })); for (let i = 0; i < 100; i++) H.step(0.05); window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', bubbles: true })); H.step(0.05); return H.pose(); }, [6.75, HIS_SEAT.z + 1.6]);
  ok('walking into the bench stops at it: nobody goes through a table, the bench or the planks', bump[0] < W - BENCH.depth - 0.18 + 0.02, `stopped at x ${bump[0]} (the bench's edge is at ${(W - BENCH.depth).toFixed(2)})`);

  /* what a frame costs, at every view and hour; the three hours */
  const lum = async () => page.evaluate(() => { const H = window.__world; H.renderOnce(); const c = document.getElementById('scene'), gl = c.getContext('webgl2') || c.getContext('webgl'), w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = new Uint8Array(4); let s = 0, n = 0; for (let i = 1; i < 16; i++) for (let j = 1; j < 9; j++) { gl.readPixels(Math.round(w * i / 16), Math.round(h * j / 9), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); s += 0.2126 * px[0] + 0.7152 * px[1] + 0.0722 * px[2]; n++; } return s / n; });
  let worst = { calls: 0, tris: 0, at: '' }; const L = {};
  for (const hour of ['sang', 'chieu', 'toi']) {
    await page.evaluate(h => window.__world.setHour(h), hour);
    for (const v of Object.keys(VIEWS)) { await page.evaluate(n => { window.__world.goto(n); window.__world.renderOnce(); }, v); const i = await page.evaluate(() => window.__world.info()); if (i.calls > worst.calls) worst = { calls: i.calls, tris: i.tris, at: `${v}, ${hour}` }; worst.tris = Math.max(worst.tris, i.tris); }
    await page.evaluate(() => window.__world.goto('cua-kinh')); const glass = await lum(); await page.evaluate(() => window.__world.goto('tuong-go')); const wall = await lum();
    const sun = await page.evaluate(() => { let d = null; window.__world.scene().traverse(o => { if (o.isDirectionalLight) d = [o.position.x - o.target.position.x, o.position.y - o.target.position.y, o.position.z - o.target.position.z, o.intensity]; }); return d; });
    L[hour] = { glass, wall, sun };
  }
  const tex = await page.evaluate(() => window.__world.texMB());
  ok('a frame stays under a walked place\'s ceiling at every view and hour', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris && tex[1] <= CEIL.texMB, `at most ${worst.calls} draw calls (${worst.at}) and ${Math.round(worst.tris / 1000)}k triangles; ${tex[0]} pictures, ${tex[1]} MB`);
  const az = s => (Math.atan2(s[0], -s[2]) * 180 / Math.PI + 360) % 360, alt = s => Math.atan2(s[1], Math.hypot(s[0], s[2])) * 180 / Math.PI;
  ok('the sun of 14/8/2021: east-south-east and high at 11:00, south-west and high at 14:40', Math.abs(az(L.sang.sun) - 119.5) < 1 && Math.abs(alt(L.sang.sun) - 56.7) < 1 && Math.abs(az(L.chieu.sun) - 235) < 1 && Math.abs(alt(L.chieu.sun) - 59.5) < 1, `${az(L.sang.sun).toFixed(0)}° at ${alt(L.sang.sun).toFixed(0)}° up; ${az(L.chieu.sun).toFixed(0)}° at ${alt(L.chieu.sun).toFixed(0)}° up`);
  /* (the view at the glass from his chair holds his table, the bench and the pier outside, which the room's own lamps
     light at night: so the glass's view is darker by night than by day by a fifth at least, not by half; no picture
     of his is taken at night) */
  ok('by day the glass is the brightest thing in the room; at night it is dark and the lamps light the planks', L.sang.glass > L.sang.wall && L.chieu.glass > L.chieu.wall && L.toi.glass < L.toi.wall && L.toi.glass < 0.8 * L.chieu.glass && L.toi.wall > 35, Object.entries(L).map(([h, v]) => `${h}: glass ${v.glass.toFixed(0)}, planks ${v.wall.toFixed(0)}`).join(' · '));

  ok('no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.close();
}

/* ── thrown away and built again, as the world does it (engine/world/foot.js: build into a scene of its own; on the way
   out every geometry, material, picture and light of that scene is disposed of; on the next visit `build` is called
   again). What this module keeps between two visits must come back whole: the same picture, the same draw calls. ── */
{
  const { build: bundle } = await import('esbuild');
  const entry = `import * as THREE from 'three'; import place from './places/pho-hue-oi/place.js'; import { setupLight } from './engine/light.js';
    const canvas = document.createElement('canvas'); canvas.width = 640; canvas.height = 360; document.body.appendChild(canvas);
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true }); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    const cam = new THREE.PerspectiveCamera(70, 16 / 9, 0.05, place.far || 400);
    let S = null;
    function visit(hour) {
      const scene = new THREE.Scene(), shared = { solids: [] }, lamps = [], cache = new Map();
      const ctx = { hot: [], spots: {}, clocks: [], hour, lampMat(c, k = 2, base = 0.9, day = 0) { const key = c + k + base + day; let m = cache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.lamp = { k, day }; cache.set(key, m); lamps.push(m); } return m; } };
      const live = place.build({ scene, shared, ctx, renderer }) || {};
      const light = setupLight(renderer, scene, place.light); light.setHour(hour); for (const m of lamps) m.emissiveIntensity = light.lit(hour) ? m.userData.lamp.k : m.userData.lamp.day;
      const [x, y, z, h, p] = place.views['ca-phong'].pose; cam.position.set(x, y, z); cam.rotation.set(p * Math.PI / 180, -h * Math.PI / 180, 0, 'YXZ'); cam.updateMatrixWorld();
      if (light.follow) light.follow(cam.position); if (live.animate) live.animate(0.016, 1);
      renderer.shadowMap.needsUpdate = true; renderer.render(scene, cam);
      const gl = renderer.getContext(), px = new Uint8Array(4); let s = 0, n = 0;
      for (let i = 1; i < 16; i++) for (let j = 1; j < 9; j++) { gl.readPixels(Math.round(640 * i / 16), Math.round(360 * j / 9), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); s += 0.2126 * px[0] + 0.7152 * px[1] + 0.0722 * px[2]; n++; }
      S = { scene, live, light, lamps, lum: s / n, calls: renderer.info.render.calls, lights: (() => { let k = 0; scene.traverse(o => { if (o.isLight) k++; }); return k; })(), solids: shared.solids.length, dots: ctx.hot.length };
      return { lum: S.lum, calls: S.calls, lights: S.lights, solids: S.solids, dots: S.dots };
    }
    function leave() {
      const gone = new Set(), slots = ['map', 'emissiveMap', 'alphaMap', 'normalMap', 'roughnessMap', 'bumpMap', 'envMap'];
      S.scene.traverse(o => {
        if (o.geometry && !gone.has(o.geometry)) { gone.add(o.geometry); o.geometry.dispose(); }
        for (const m of [].concat(o.material || [])) { if (gone.has(m)) continue; gone.add(m); for (const k of slots) if (m[k] && m[k].isTexture && !gone.has(m[k])) { gone.add(m[k]); m[k].dispose(); } m.dispose(); }
        if (o.isInstancedMesh) o.dispose(); if (o.isLight && o.dispose) o.dispose();
      });
      for (const m of S.lamps) m.dispose(); if (S.live.dispose) S.live.dispose(); S.scene.clear(); S = null; return gone.size;
    }
    window.__rebuild = { visit, leave };`;
  const out = await bundle({ stdin: { contents: entry, resolveDir: process.cwd(), loader: 'js' }, bundle: true, format: 'esm', external: ['three'], write: false, target: 'es2020', logLevel: 'silent' });
  const js = out.outputFiles[0].text.replace(/from\s*["']three["']/g, 'from"http://world.test/three.module.min.js"');
  const fs = await import('fs'), three = fs.readFileSync('node_modules/three/build/three.module.min.js');
  const ctxB = await browser.newContext({ viewport: { width: 640, height: 360 } }), page = await ctxB.newPage(), logs = [];
  page.on('pageerror', e => logs.push('pageerror ' + e.message)); page.on('console', m => { if (m.type() === 'error') logs.push('console ' + m.text()); });
  await page.route('**/*', r => { const u = r.request().url(); if (u.endsWith('/three.module.min.js')) return r.fulfill({ status: 200, contentType: 'text/javascript', body: three }); if (u.endsWith('/h.html')) return r.fulfill({ status: 200, contentType: 'text/html', body: '<!doctype html><body style="margin:0"><script type="module">' + js.replace(/<\/script/g, '<\\/script') + '</script>' }); return r.abort(); });
  await page.goto('http://world.test/h.html'); await page.waitForFunction(() => window.__rebuild, null, { timeout: 60000 });
  const one = await page.evaluate(() => window.__rebuild.visit('chieu'));
  const n = await page.evaluate(() => window.__rebuild.leave());
  const two = await page.evaluate(() => window.__rebuild.visit('chieu'));
  await page.evaluate(() => window.__rebuild.leave());
  const three3 = await page.evaluate(() => window.__rebuild.visit('toi'));
  ok('walked in, out (everything of its scene disposed of) and in again: the room is built again as it was', Math.abs(one.lum - two.lum) < 1.0 && one.calls === two.calls && one.lights === two.lights && one.solids === two.solids && one.dots === two.dots && three3.lum > 5 && logs.length === 0,
    `${n} things disposed of; brightness ${one.lum.toFixed(1)} → ${two.lum.toFixed(1)}, ${one.calls} → ${two.calls} draw calls, ${one.lights} → ${two.lights} lights, ${one.solids} → ${two.solids} solids, ${one.dots} → ${two.dots} dots; then at night ${three3.lum.toFixed(1)}${logs.length ? ' · ' + logs[0] : ''}`);
  await ctxB.close();
}

/* ── a telephone, upright ── */
{
  const { page, logs } = await open({ width: 390, height: 844, dpr: 2 }, true);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.goto('cua'); window.__world.renderOnce(); });
  const i = await page.evaluate(() => window.__world.info());
  const seesSign = await page.evaluate(([x, y, z]) => { window.__world.goto('ban'); window.__world.renderOnce(); const p = window.__world.project(x, y, z); return p[0] > 0 && p[0] < innerWidth && p[1] > 0 && p[1] < innerHeight && p[2] < 1; }, [W - 0.03, SIGN.y0 + SIGN.letter / 2, SIGN.z]);
  ok('on a telephone held upright: the room comes up, and from his chair the name is in the picture', i.calls > 10 && i.calls <= CEIL.calls && seesSign && logs.length === 0, `${i.calls} draw calls, ${Math.round(i.tris / 1000)}k triangles${logs.length ? ' · ' + logs[0] : ''}`);
  await page.close();
}

/* ── round 5 (worker atlas): the button "Đi đâu" — its years, the way out into its region, the list of places (engine/ui.js) ── */
{
  const { goSheet } = await import('../../tools/gosheet.mjs');
  const { page, logs } = await open({ width: 390, height: 844 }, true);
  const g = await goSheet(page);
  ok('Đi đâu: the button opens a sheet with its years, Ra vùng and Nơi chốn; a year picked there is the page\'s year; it closes', !!g && g.button && g.on && g.fits && g.years.length >= 1 && JSON.stringify(g.links.map(l => l.text)) === JSON.stringify(['Ra vùng', 'Nơi chốn']) && (!g.picked || g.picked[0] === g.picked[1]) && g.shut,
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

await browser.close();
const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
