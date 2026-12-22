// The studio on the 23rd storey of Avida Towers Cebu, Tower 2: opens it the way a visitor would and checks that it
// holds — what was built is what plan.js says, the walker gets from the door to the window, the bed, the table, the
// television and the kitchenette and within reach of every bright dot, a frame stays under a walked place's ceiling at every view and
// hour, the three hours differ as they should (by day the window is the brightest thing, at night the city's lights
// and the lamp), what the window looks out on is there (his own pictures in the plain look, the drawn city in the animated one),
// the room's own light and his cloth come and lie where they should, and the room keeps to what a place entered from a world must be
// (README "Adding an inside": the world's hours, the view at the door, the dot on the door, nothing made when the
// module is read, drawn again after its scene was thrown away).
// Run from the module's folder after a build: node places/avida-cebu-t2/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import * as P from './plan.js';
import meta from './meta.js';
import worldMeta from '../cebu/meta.js';
import fs from 'fs';

const PLACE = 'avida-cebu-t2';
const CEIL = { calls: 300, tris: 0.9e6, texMB: 100 };          // (its pictures: his view of the city alone is 16 MB on the card)
const { W, H, LEFT, DK, DD, CORR, WIN, AC, SOFFIT, DOOR, VIEWS, BED, SHELF, CASE, DESK, TABLE, TV, WARDROBE, KITCHEN } = P;
const results = []; const ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const near = (a, b, e = 0.011) => Math.abs(a - b) <= e;
const { build: bundle } = await import('esbuild');

/* ── before any page: the place as a module (the world's page carries it so), bundled as the build does (it reads JSON) ── */
{
  const out = await bundle({ stdin: { contents: `export { default as place, SUN_AT } from './places/${PLACE}/place.js'; export { SUN } from './places/cebu/place.js';`, resolveDir: process.cwd(), loader: 'js' }, bundle: true, format: 'esm', platform: 'node', external: ['three'], write: false, logLevel: 'silent' });
  const file = `/tmp/${PLACE}-module-${process.pid}.mjs`; fs.writeFileSync(file, out.outputFiles[0].text.replace(/from\s*["']three["']/g, `from "${process.cwd()}/node_modules/three/build/three.module.js"`));
  const had = 'document' in globalThis;
  let M = null, err = '';
  try { M = await import(file); } catch (e) { err = String(e && e.message || e); }
  ok('the module is read without a canvas or a document: nothing is made until the room is built', !had && M && typeof M.place.build === 'function', err);
  const hs = meta.hours.map(h => `${h.id}:${h.from}`).join(' '), ws = worldMeta.hours.map(h => `${h.id}:${h.from}`).join(' ');
  ok('its hours are the Cebu world\'s three, same ids and hours, its clock Cebu\'s', hs === ws && meta.tz === worldMeta.tz && M && ['sang', 'chieu', 'toi'].every(id => M.place.light.hours[id]), `${hs}; tz ${meta.tz}`);
  /* the sun: the room's light is the world's, turned by the window's bearing (the room's north is its window) */
  const az = s => (Math.atan2(-s[0], s[2]) * 180 / Math.PI + 360) % 360, axis = M ? (await import('./view.json', { with: { type: 'json' } })).default.frame.axis : 0;
  const same = M && ['sang', 'chieu'].every(id => { const w = M.SUN[id], r = M.place.light.hours[id].dir || M.place.light.sun; return Math.abs(((az(w) - axis - az(r)) % 360 + 540) % 360 - 180) < 0.5 && Math.abs(w[1] - r[1]) < 1e-6; });
  ok('its sun is the world\'s at each hour, turned by the window\'s bearing', same, `the window looks out at ${axis}°; the morning sun at ${M ? az(M.SUN.sang).toFixed(0) : '?'}°, the evening's at ${M ? az(M.SUN.chieu).toFixed(0) : '?'}°`);
  const cua = VIEWS.cua.pose, h = ((cua[3] % 360) + 360) % 360;
  ok('views.cua stands just inside the door and looks into the room, towards the window', Math.abs(cua[0] - (DOOR.x0 + DOOR.x1) / 2) < 0.3 && DD - cua[2] > 0.5 && DD - cua[2] < 1.4 && (h < 45 || h > 315), `${(DD - cua[2]).toFixed(2)} m in from the door, heading ${h}°`);
  const lay = [WIN.y1 <= SOFFIT.y0 && AC.y1 <= SOFFIT.y0 && AC.x1 < WIN.x0,
    BED.x0 - LEFT < 0.2 && BED.x1 - BED.x0 > 1.85 && BED.z1 - BED.z0 > 1.3 && DESK.x0 - BED.x1 > 0.6 && BED.z1 < WARDROBE.z0,
    SHELF.z + Math.hypot(SHELF.w, SHELF.d) / 2 < BED.z0 && CASE.z1 < BED.z0, WARDROBE.z1 <= KITCHEN.ret + 1e-9,
    KITCHEN.fridge.x1 <= CORR.x0 && DOOR.x0 > CORR.x0 && DOOR.x1 < W && DD - DK > 1.2,
    TV.z > DESK.z0 && TV.z < DESK.z1, TABLE.x1 <= W && TABLE.z0 > DESK.z1];
  ok('the plan holds together: the window and the air conditioner under the soffit, the bed\'s head towards the left wall with a way past its foot, the shelf and the suitcase between it and the window, the wardrobe then the kitchenette along the left wall, the corridor to the door beside the fridge, the television over the desk, the table after it', lay.every(Boolean), lay.map(v => (v ? 'y' : 'n')).join(''));
  fs.unlinkSync(file);
}

const browser = await launch();
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: PLACE, ...more });

/* ── a wide screen ── */
{
  const { page, logs } = await open({ width: 1280, height: 720 }, false);
  await page.evaluate(async () => { window.__world.hideIntro(); await window.__world.live().settled(); });
  const S = await page.evaluate(() => window.__world.solids().map(s => [s.x0, s.x1, s.z0, s.z1, s.y0, s.y1].map(v => +v.toFixed(3))));
  const box = (x0, x1, z0, z1) => S.find(s => near(s[0], x0) && near(s[1], x1) && near(s[2], z0) && near(s[3], z1));
  const walls = { left: S.some(s => near(s[1], LEFT) && s[3] - s[2] > DK - 0.5), right: S.some(s => near(s[0], W) && s[3] - s[2] > DD - 0.5), kitchen: S.some(s => near(s[2], DK) && s[1] - s[0] > 2), corridor: S.some(s => near(s[1], CORR.x0) && s[3] - s[2] > DD - DK - 0.1), door: S.some(s => near(s[2], DD) && s[0] < DOOR.x0) && S.some(s => near(s[2], DD) && s[1] > DOOR.x1), window: S.some(s => near(s[3], 0) && s[5] > H - 0.01) };
  ok('the room is as wide and as deep as the plan has it, walled all round, the corridor to the door along its right wall', Object.values(walls).every(Boolean), `${(W - LEFT).toFixed(2)} × ${DK} m and the corridor to ${DD} m, ${H} m high; walls found: ${Object.entries(walls).filter(e => e[1]).map(e => e[0]).join(' ')}`);
  ok('the bed, the wardrobe, the kitchenette, the desk and the table stand where the plan says', !!box(BED.x0, BED.x1, BED.z0, BED.z1) && !!box(LEFT, WARDROBE.x1, WARDROBE.z0, WARDROBE.z1) && !!box(0, KITCHEN.retX, KITCHEN.ret, DK) && !!box(0, KITCHEN.run, DK - KITCHEN.depth, DK) && !!box(DESK.x0, DESK.x1, DESK.z0, DESK.z1) && !!box(TABLE.x0, TABLE.x1, TABLE.z0, TABLE.z1), `${S.length} solids`);

  /* the bright dots and their cards */
  const hot = await page.evaluate(() => window.__world.hot());
  const ids = hot.map(h => h.id), need = ['ra-ngoai', 'cua-so', 'ban', 'tivi', 'giuong', 'bep'];
  ok('the bright dots: the door, the window, his table, the television, the bed, the kitchenette', need.every(id => ids.includes(id)) && ids.length === need.length, ids.join(' '));
  const out = hot.find(h => h.id === 'ra-ngoai');
  ok('the dot on the door: `ra-ngoai`, half a metre round, on the door', out && out.r === 0.5 && out.pos[0] > DOOR.x0 && out.pos[0] < DOOR.x1 && Math.abs(DD - out.pos[2]) < 0.2 && out.pos[1] > 1 && out.pos[1] < 1.7, out ? `at ${out.pos.map(v => v.toFixed(2)).join(', ')}` : 'missing');
  const cards = [];
  for (const id of need.filter(i => i !== 'ra-ngoai')) { await page.evaluate(i => window.__world.card(i), id); cards.push(await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, n: document.getElementById('card-b').children.length }))); await page.evaluate(() => document.querySelector('#card [data-close]').click()); }
  ok('every dot but the door opens a card that says something', cards.every(c => c.on && c.t.length > 2 && c.n >= 1), cards.map(c => c.t).join(' · '));

  /* the walker (a circle of 0.19 m the solids between shin and shoulder stop): from the door to every view and dot */
  const B = P.BOUNDS, R = 0.19, step = 0.05, nx = Math.round((B.x1 - B.x0) / step) + 1, nz = Math.round((B.z1 - B.z0) / step) + 1;
  const blockers = S.filter(s => s[4] < 1.45 && s[5] > 0.3 && s[5] - s[4] >= 0.02);
  const free = new Uint8Array(nx * nz);
  for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) { const x = B.x0 + i * step, z = B.z0 + j * step; let f = 1; for (const s of blockers) { const cx = Math.max(s[0], Math.min(s[1], x)), cz = Math.max(s[2], Math.min(s[3], z)); if ((x - cx) ** 2 + (z - cz) ** 2 < R * R) { f = 0; break; } } free[i * nz + j] = f; }
  const cell = (x, z) => [Math.round((x - B.x0) / step), Math.round((z - B.z0) / step)];
  const seen = new Uint8Array(nx * nz), [si, sj] = cell(VIEWS.cua.pose[0], VIEWS.cua.pose[2]), q = [[si, sj]]; seen[si * nz + sj] = free[si * nz + sj];
  while (q.length) { const [i, j] = q.pop(); for (const [a, c] of [[i + 1, j], [i - 1, j], [i, j + 1], [i, j - 1]]) { if (a < 0 || c < 0 || a >= nx || c >= nz) continue; const k = a * nz + c; if (!free[k] || seen[k]) continue; seen[k] = 1; q.push([a, c]); } }
  const reach = (x, z, r = 0) => { const n = Math.ceil(r / step); const [i, j] = cell(x, z); for (let a = i - n; a <= i + n; a++) for (let c = j - n; c <= j + n; c++) { if (a < 0 || c < 0 || a >= nx || c >= nz) continue; if (seen[a * nz + c] && Math.hypot(B.x0 + a * step - x, B.z0 + c * step - z) <= r + 1e-9) return true; } return false; };
  const lost = Object.entries(VIEWS).filter(([, v]) => !reach(v.pose[0], v.pose[2], 0.2)).map(e => e[0]);
  ok('from the door the walker gets to every view: the window, the bed, the table, the television, the kitchenette', seen[si * nz + sj] === 1 && lost.length === 0, lost.length ? 'cut off: ' + lost.join(', ') : `${(seen.reduce((a, b) => a + b, 0) * step * step).toFixed(1)} m² of floor to walk on`);
  const far = hot.filter(h => !reach(h.pos[0], h.pos[2], 1.5)).map(h => h.id);
  ok('and comes within reach of every bright dot', far.length === 0, far.length ? 'out of reach: ' + far.join(', ') : `${hot.length} dots, each within 1.5 m of somewhere he can stand`);

  /* what a frame costs, at every view and hour; the three hours; what the window looks out on */
  const lum = async () => page.evaluate(() => { const H = window.__world; H.renderOnce(); const c = document.getElementById('scene'), gl = c.getContext('webgl2') || c.getContext('webgl'), w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = new Uint8Array(4); let s = 0, n = 0; for (let i = 3; i < 14; i++) for (let j = 2; j < 8; j++) { gl.readPixels(Math.round(w * i / 16), Math.round(h * j / 9), 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); s += 0.2126 * px[0] + 0.7152 * px[1] + 0.0722 * px[2]; n++; } return s / n; });
  let worst = { calls: 0, tris: 0, at: '' }; const L = {};
  for (const hour of ['sang', 'chieu', 'toi']) {
    await page.evaluate(async h => { window.__world.setHour(h); await window.__world.live().settled(); window.__world.renderOnce(); }, hour);
    for (const v of Object.keys(VIEWS)) { await page.evaluate(n => { window.__world.goto(n); window.__world.renderOnce(); }, v); const i = await page.evaluate(() => window.__world.info()); if (i.calls > worst.calls) worst = { calls: i.calls, tris: i.tris, at: `${v}, ${hour}` }; worst.tris = Math.max(worst.tris, i.tris); }
    await page.evaluate(() => window.__world.goto('cua-so')); const win = await lum();
    await page.evaluate(() => { window.__world.setPose(1.2, 1.52, 3.2, 270, -2); }); const wall = await lum();
    L[hour] = { win, wall };
  }
  const tex = await page.evaluate(() => window.__world.texMB());
  ok('a frame stays under a walked place\'s ceiling at every view and hour', worst.calls <= CEIL.calls && worst.tris <= CEIL.tris && tex[1] <= CEIL.texMB, `at most ${worst.calls} draw calls (${worst.at}) and ${Math.round(worst.tris / 1000)}k triangles; ${tex[0]} pictures, ${tex[1]} MB`);
  ok('by day the window is brighter than the room\'s walls; at night it is dark and the lamp lights the room', L.sang.win > L.sang.wall && L.toi.win < 0.6 * L.sang.win && L.toi.wall > 25, Object.entries(L).map(([h, v]) => `${h}: window ${v.win.toFixed(0)}, wall ${v.wall.toFixed(0)}`).join(' · '));
  /* what comes after the page: his pictures of the view, the cloth, the light */
  const came = await page.evaluate(async () => {
    const w = window.__world, L = w.live(), s = w.scene(), out = {}; w.setHour('sang'); await L.settled(); w.renderOnce();
    const o = s.getObjectByName('outlook'); out.view = o.visible && o.material.map.image.width; out.city = !!s.getObjectByName('view'); out.lit = L.lit.on; out.painted = s.children.filter(c => c.isMesh && c.material.isMeshBasicMaterial && c.material.transparent && c.material.map && c.name !== 'outlook').map(c => c.visible);
    const names = {}; s.traverse(q => { if (q.isMesh && (/^linen/.test(q.name) || q.name === 'washing')) names[q.name] = (names[q.name] || 0) + 1; }); out.cloth = names; out.standIns = !!s.getObjectByName('linen stand-ins');
    const lit = q => { const a = q.geometry.attributes.aLit; let n = 0, m = 0; if (a) for (let i = 0; i < a.array.length; i++) { if (!(a.array[i] >= 0)) return -1; m += a.array[i]; n++; } return m / n; }; const L2 = []; s.traverse(q => { if (q.isMesh && q.geometry.attributes.aLit) L2.push(lit(q)); }); out.light = L2; out.top = !!(s.getObjectByName('linen sheet top') || { geometry: { attributes: {} } }).geometry.attributes.aChart; out.charts = 0; s.traverse(q => { if (q.isMesh && q.geometry.attributes.aChart) out.charts++; }); return out;
  });
  ok('by the window hang his own pictures of the city, not the drawn one, which is not even built until it is asked for', came.view > 2000 && !came.city, `a picture ${came.view} px wide`);
  ok('the cloth is there: the sheets, the crumpled one and its corner, three pillows, his towel, two curtains, his washing; no stand-in left', came.cloth['linen sheet top'] === 1 && came.cloth['linen heap'] === 1 && came.cloth['linen pillow'] === 2 && came.cloth['linen pillow behind'] === 1 && came.cloth['linen pillow left'] === 2 && came.cloth['linen corner'] === 2 && came.cloth['linen towel'] === 1 && came.cloth['linen curtain'] === 2 && came.cloth.washing === 8 && !came.standIns, Object.entries(came.cloth).map(e => e.join(' × ')).join(', '));
  ok('the room\'s own light is on: on its flat parts and on every point of the cloth, and the painted shadows are gone', came.lit && came.charts > 10 && came.top && came.light.length > 15 && came.light.every(v => v > 0) && came.painted.length > 0 && came.painted.every(v => !v), `${came.charts} meshes with charts; the cloth's light ${Math.min(...came.light).toFixed(2)} … ${Math.max(...came.light).toFixed(2)}`);
  const drawn = await page.evaluate(async () => { const w = window.__world, s = w.scene(); w.setLook('hoat-hinh'); w.renderOnce(); w.renderOnce(); const r = [s.getObjectByName('outlook').visible, s.getObjectByName('view').visible, s.children.filter(c => c.isMesh && c.material.isMeshBasicMaterial && c.material.transparent && c.material.map && c.name !== 'outlook').every(c => c.visible)]; const i = w.info(); w.setLook(''); w.renderOnce(); return [...r, s.getObjectByName('outlook').visible, i.calls, i.tris]; });
  ok('in the animated look the drawn city stands there instead, with the painted shadows; back in the plain one his pictures', !drawn[0] && drawn[1] && drawn[2] && drawn[3] && drawn[4] <= CEIL.calls && drawn[5] <= CEIL.tris, `${drawn[4]} draw calls, ${Math.round(drawn[5] / 1000)}k triangles in it`);
  const view = await page.evaluate(() => { const out = {}; window.__world.scene().traverse(o => { if (/^view /.test(o.name) && o.isMesh) { const g = o.geometry; out[o.name] = (g.index ? g.index.count : g.attributes.position.count) / 3 * (o.isInstancedMesh ? o.count : 1); } }); return out; });
  ok('what the window looks out on is there: the ground near and far, the buildings and their roofs, the cranes and their lamps, the hills', ['view ground far', 'view ground near', 'view buildings walls', 'view buildings roofs', 'view cranes', 'view crane lamps', 'view hills'].every(k => view[k] > 0), Object.entries(view).map(([k, v]) => `${k.slice(5)} ${Math.round(v)}`).join(', '));
  /* from the window, Avida Riala's cranes stand to the right, the hills ahead (the bearings his pictures were taken on) */
  const look = await page.evaluate(() => { const W = window.__world; W.goto('cua-so'); W.renderOnce(); const r = [], s = window.__world.scene(); s.traverse(o => { if (o.name === 'view crane lamps') { const m = new (o.matrixWorld.constructor)(); for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, m); r.push([m.elements[12], m.elements[13], m.elements[14]]); } } }); return r.map(p => (Math.atan2(p[0] - 2.0, -p[2]) * 180 / Math.PI)); });
  ok('the cranes of Avida Riala stand to the right of the window, as in his pictures from it', look.length >= 4 && look.every(a => a > 20 && a < 90), look.map(a => a.toFixed(0) + '°').join(', '));
  ok('no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.close();
}

/* ── thrown away and built again, as the world does it (engine/world/foot.js) ── */
{
  const entry = `import * as THREE from 'three'; import place from './places/${PLACE}/place.js'; import { setupLight } from './engine/light.js';
    const canvas = document.createElement('canvas'); canvas.width = 640; canvas.height = 360; document.body.appendChild(canvas);
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true }); renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    const cam = new THREE.PerspectiveCamera(70, 16 / 9, place.near || 0.05, place.far || 400);
    let S = null;
    async function visit(hour) {
      const scene = new THREE.Scene(), shared = { solids: [] }, lamps = [], cache = new Map();
      const ctx = { hot: [], spots: {}, clocks: [], hour, lampMat(c, k = 2, base = 0.9, day = 0) { const key = c + k + base + day; let m = cache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.lamp = { k, day }; cache.set(key, m); lamps.push(m); } return m; } };
      const live = place.build({ scene, shared, ctx, renderer }) || {};
      const light = setupLight(renderer, scene, place.light); light.setHour(hour); for (const m of lamps) m.emissiveIntensity = light.lit(hour) ? m.userData.lamp.k : m.userData.lamp.day;
      const [x, y, z, h, p] = place.views['cua'].pose; cam.position.set(x, y, z); cam.rotation.set(p * Math.PI / 180, -h * Math.PI / 180, 0, 'YXZ'); cam.updateMatrixWorld();
      if (light.follow) light.follow(cam.position); if (live.setHour) live.setHour(hour); if (live.settled) await live.settled(); if (live.animate) live.animate(0.016, 1, cam);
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
  const three = fs.readFileSync('node_modules/three/build/three.module.min.js');
  const ctxB = await browser.newContext({ viewport: { width: 640, height: 360 } }), page = await ctxB.newPage(), logs = [];
  page.on('pageerror', e => logs.push('pageerror ' + e.message)); page.on('console', m => { if (m.type() === 'error') logs.push('console ' + m.text()); });
  await page.route('**/*', r => { const u = r.request().url(); if (/\/world\/avida-cebu-t2\//.test(u)) { const f = 'dist' + new URL(u).pathname; return fs.existsSync(f) ? r.fulfill({ status: 200, contentType: 'application/octet-stream', body: fs.readFileSync(f) }) : r.fulfill({ status: 404, body: '' }); } if (u.endsWith('/three.module.min.js')) return r.fulfill({ status: 200, contentType: 'text/javascript', body: three }); if (u.endsWith('/h.html')) return r.fulfill({ status: 200, contentType: 'text/html', body: '<!doctype html><body style="margin:0"><script type="module">' + js.replace(/<\/script/g, '<\\/script') + '</script>' }); return r.abort(); });
  await page.goto('http://world.test/places/h.html'); await page.waitForFunction(() => window.__rebuild, null, { timeout: 60000 });
  const one = await page.evaluate(() => window.__rebuild.visit('chieu'));
  const n = await page.evaluate(() => window.__rebuild.leave());
  const two = await page.evaluate(() => window.__rebuild.visit('chieu'));
  await page.evaluate(() => window.__rebuild.leave());
  const night = await page.evaluate(() => window.__rebuild.visit('toi'));
  ok('walked in, out (everything of its scene disposed of) and in again: the room is built again as it was', Math.abs(one.lum - two.lum) < 1.0 && one.calls === two.calls && one.lights === two.lights && one.solids === two.solids && one.dots === two.dots && night.lum > 5 && logs.length === 0,
    `${n} things disposed of; brightness ${one.lum.toFixed(1)} → ${two.lum.toFixed(1)}, ${one.calls} → ${two.calls} draw calls, ${one.lights} → ${two.lights} lights, ${one.solids} → ${two.solids} solids, ${one.dots} → ${two.dots} dots; then at night ${night.lum.toFixed(1)}${logs.length ? ' · ' + logs[0] : ''}`);
  await ctxB.close();
}

/* ── a telephone, upright ── */
{
  const { page, logs } = await open({ width: 390, height: 844, dpr: 2 }, true);
  await page.evaluate(() => { window.__world.hideIntro(); window.__world.goto('cua'); window.__world.renderOnce(); });
  const i = await page.evaluate(() => window.__world.info());
  const sees = await page.evaluate(([x, y, z]) => { window.__world.goto('cua'); window.__world.renderOnce(); const p = window.__world.project(x, y, z); return p[0] > 0 && p[0] < innerWidth && p[1] > 0 && p[1] < innerHeight && p[2] < 1; }, [WIN.mid, 1.6, 0]);
  ok('on a telephone held upright: the room comes up, and from the door the window is in the picture', i.calls > 10 && i.calls <= CEIL.calls && sees && logs.length === 0, `${i.calls} draw calls, ${Math.round(i.tris / 1000)}k triangles${logs.length ? ' · ' + logs[0] : ''}`);
  await page.close();
}

await browser.close();
const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
