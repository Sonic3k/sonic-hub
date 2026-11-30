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
  const chairs = S.filter(s => near(s[5], P.CHAIR.seat) && s[1] - s[0] < 0.5 && s[3] - s[2] < 0.5);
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
  const aisles = { 'along the bench\'s chairs': [6.75, 5.0], 'between the two rows': [4.18, 5.0], 'by the tables for two': [1.5, 5.0], 'before the counter': [2.2, 2.2], 'to the toilets\' passage': [8.4, 0.9], 'along the glass': [6.6, D - 0.5], 'the west end of the glass': [1.2, D - 0.6], 'beside his chair': [HIS_SEAT.x - 0.5, HIS_SEAT.z] };
  const stuck = Object.entries(aisles).filter(([, [x, z]]) => !reach(x, z, 0.1)).map(e => e[0]);
  ok('from the door the walker gets down every aisle between the tables', seen[si * nz + sj] === 1 && stuck.length === 0, stuck.length ? 'not reached: ' + stuck.join(', ') : `${Object.keys(aisles).length} places reached; ${(seen.reduce((a, b) => a + b, 0) * step * step).toFixed(1)} m² of floor to walk on`);
  const far = hot.filter(h => !reach(h.pos[0], h.pos[2], h.pos[1] > 1.9 ? 2.4 : 1.5)).map(h => h.id);
  ok('and comes within reach of every bright dot', far.length === 0, far.length ? 'out of reach: ' + far.join(', ') : `${hot.length} dots, each within 1.5 m of somewhere he can stand (2.4 m for the menu overhead)`);
  const lost = Object.entries(VIEWS).filter(([, v]) => !reach(v.pose[0], v.pose[2], 0.15)).map(e => e[0]);
  ok('every view stands where he could have walked to', lost.length === 0, lost.length ? 'cut off: ' + lost.join(', ') : Object.keys(VIEWS).join(' '));
  /* and really walking: up the aisle between the two rows with the key held, 8 seconds */
  const walk = await page.evaluate(async ([x, z0]) => { const H = window.__world; H.setPose(x, 1.52, z0, 0, 0); document.getElementById('scene').focus(); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', bubbles: true })); let top = 0, prev = H.pose(); for (let i = 0; i < 160; i++) { H.step(0.05); const p = H.pose(); top = Math.max(top, Math.hypot(p[0] - prev[0], p[2] - prev[2]) / 0.05); prev = p; } window.dispatchEvent(new KeyboardEvent('keyup', { code: 'KeyW', bubbles: true })); H.step(0.05); return { p: H.pose(), top }; }, [4.18, D - 0.6]);
  ok('walking: 8 s up the middle aisle with the key held takes him the length of the room at a walk, no faster', walk.p[2] < 2.6 && Math.abs(walk.p[0] - 4.18) < 0.5 && walk.top < 1.9, `from z ${(D - 0.6).toFixed(1)} to z ${walk.p[2]}, never faster than ${walk.top.toFixed(2)} m/s`);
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
  ok('by day the glass is the brightest thing in the room; at night it is dark and the lamps light the planks', L.sang.glass > L.sang.wall && L.chieu.glass > L.chieu.wall && L.toi.glass < L.toi.wall && L.toi.glass < 0.5 * L.chieu.glass && L.toi.wall > 35, Object.entries(L).map(([h, v]) => `${h}: glass ${v.glass.toFixed(0)}, planks ${v.wall.toFixed(0)}`).join(' · '));

  /* thrown away and drawn again: the world disposes of a place's scene when he walks out, and builds the place anew
     when he walks in; what this module keeps between the two (its pictures, the engine's materials) must come back */
  await page.evaluate(() => { window.__world.setHour('chieu'); window.__world.goto('ca-phong'); });
  const before = await lum();
  const after = await page.evaluate(() => { const seen = new Set(); let n = 0; window.__world.scene().traverse(o => { if (!o.isMesh) return; for (const m of [].concat(o.material)) { for (const k of ['map', 'emissiveMap', 'alphaMap']) if (m[k] && !seen.has(m[k])) { seen.add(m[k]); m[k].dispose(); n++; } if (!seen.has(m)) { seen.add(m); m.dispose(); n++; } } o.geometry.dispose(); n++; }); return n; });
  const again = await lum();
  ok('its pictures, materials and shapes disposed of, the room draws again as it was', Math.abs(again - before) < 1.5 && logs.length === 0, `${after} things disposed of; the picture's brightness ${before.toFixed(1)} before, ${again.toFixed(1)} after`);
  ok('no errors on the page', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.close();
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

await browser.close();
const bad = results.filter(r => !r).length;
console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
