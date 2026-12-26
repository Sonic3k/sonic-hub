// South Bay's eating and shopping places (the brief's sixth item): their fronts as they were seen nearest his days there, and the way to them on foot.
//   - the rows (data/frontage_seen.json, marked `i6`): every one says where and when it was seen; every part of a front stands on its building's face or free on
//     its own ground, never inside a wall; the names are plain letters
//   - the tiles as baked: each place's own name stands within a few steps of its door; the buildings the map does not have are there; the ones whose walls were
//     set back under their roofs stand where the rows say
//   - on the page: from the kerb where his car stands to the door, on ground a person can step on, inside a walk zone; three of the ways walked, the key held
// Run from the module's folder after a build: node places/south-bay/front-checks.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';
import { ROUTE } from '../../tools/walkroute.mjs';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), T = 500, SEEN = rd('./data/frontage_seen.json'), ATL = rd('../../atlas/atlas.json'), BAKED = rd('./world/places.json').places, ZONES = rd('./world/zones.json');
/** the places, the zone round each, the word its front has, and where a person stands at its door */
const PLACES = [
  ['tea-station-gardena', 'pacific-square', 'TEA STATION', [8382.6, 3777.0]], ['kyodong-gardena', 'western-redondo', 'KYODONG', [7959.5, 3449.2]], ['tofu-village-gardena', 'western-redondo', 'TOFU VILLAGE', [7975.5, 3217.0]],
  ['plaza-tozai-gardena', 'western-redondo', 'PHO SO 1', [7951.0, 3774.4]], ['lees-tofu-gardena', 'western-redondo', "LEE'S TOFU", [7982.9, 3764.4]], ['sushi-sumo-gardena', 'western-redondo', 'SUSHI SUMO', [7842.1, 3798.2]],
  ['rb-tea-gardena', 'western-redondo', 'R&B', [7816.2, 3774.5]], ['seven-leaves-torrance', 'western-186', '7LEAVES', [7872.4, 6720.4]], ['shin-sen-gumi-yakitori', 'western-186', 'YAKITORI', [7903.0, 6650.4]],
  ['gong-cha-gardena', 'western-186', 'GONG CHA', [7884.2, 6368.0]], ['shin-sen-gumi-gardena', 'gardena', 'HAKATA', [7484.6, 3896.1]], ['black-angus-torrance', 'carson-madrona', 'BLACK ANGUS', [4565.0, 10109.4]],
  ['momo-paradise-torrance', 'western-carson', 'MO-MO-PARADISE', [7901.4, 10043.5]], ['ranch99-gardena', 'gateway-center', '99 RANCH', [9024.0, 5600.4]], ['green-farm-market', 'rosecrans-van-ness', 'FARM MARKET', [7014.0, 2270.4]],
  ['triple-t-gardena', 'crenshaw-157', 'TRIPLE-T', [6268.0, 3811.4]], ['moms-touch-gardena', 'redondo-normandie', "MOM'S TOUCH", [8738.0, 3539.6]], ['hawthorne-154th', 'hawthorne-154', 'POLLO INKA', [3978.8, 3555.2]],
  ['gardena-post-office', 'redondo-normandie', 'POST OFFICE', [8600.5, 3498.6]], ['douglas-st-el-segundo', 'el-segundo', "NOAH'S", [1067.2, -507.0]],
];
const tiles = {}, tile = k => tiles[k] || (tiles[k] = fs.existsSync(new URL(`./world/tiles/${k}.json`, import.meta.url)) ? rd(`./world/tiles/${k}.json`) : null);
const near = (x, z, r) => { const out = []; for (let i = Math.floor((x - r) / T); i <= Math.floor((x + r) / T); i++) for (let j = Math.floor((z - r) / T); j <= Math.floor((z + r) / T); j++) if (tile(i + '_' + j)) out.push(tile(i + '_' + j)); return out; };
const inP = (x, z, P) => { let c = false; for (let i = 0, n = P.length, j = n - 1; i < n; j = i++) if ((P[i][1] > z) !== (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
const outlines = t => (t.b || []).map(b => { const P = []; for (let q = 2; q + 1 < b.length; q += 2) P.push([b[q] / 10 + t.i * T, b[q + 1] / 10 + t.j * T]); return P; });
const off = (x, z, P) => Math.min(...P.map((a, i) => { const b = P[(i + 1) % P.length], dx = b[0] - a[0], dz = b[1] - a[1], t = Math.max(0, Math.min(1, ((x - a[0]) * dx + (z - a[1]) * dz) / (dx * dx + dz * dz || 1e-9))); return Math.hypot(a[0] + dx * t - x, a[1] + dz * t - z); }));
/** the same outline: every corner the tile kept is one of the row's, and every one of the row's lies on it (the bake leaves out one that lies on a straight wall) */
const same = (P, Q, by = 0.3) => P.length >= 3 && P.length <= Q.length && P.every(([x, z]) => Q.some(([u, v]) => Math.hypot(u - x, v - z) < 0.25)) && Q.every(([x, z]) => off(x, z, P) < by);

/* ── the rows ── */
const BUILT = (SEEN.built || []).filter(r => r.tags.building), LAWNS = (SEEN.built || []).filter(r => !r.tags.building);
const rows = Object.entries(SEEN.buildings).filter(([, r]) => r.i6), parts = rows.flatMap(([id, r]) => (r.on_face || []).map(q => ({ id, q })));
ok('every row of a front says what was seen and when, and has parts', rows.length >= 25 && rows.every(([id, r]) => /^i6: seen: (street|satellite) \d/.test(r.src) && ((r.on_face && r.on_face.length) || BUILT.some(b => b.id === id))) && (SEEN.built || []).every(r => /^i6: seen: /.test(r.src) && r.outline.length >= 4) && BUILT.every(r => SEEN.buildings[r.id]), `${rows.length} buildings, ${parts.length} parts, ${BUILT.length} buildings and ${LAWNS.length} lawns the map does not have`);
{ const odd = parts.filter(({ q }) => q.kind === 'sign' && !/^[A-Z0-9&'. |-]+$/.test(q.text)); ok('its names are plain letters the board can write', !odd.length && parts.some(({ q }) => q.kind === 'sign'), odd.map(({ q }) => q.text).join(' · ') || `${parts.filter(({ q }) => q.kind === 'sign').length} signs`); }

/* ── the tiles ── */
{ const lost = BUILT.filter(r => { const cx = r.outline.reduce((a, p) => a + p[0], 0) / r.outline.length, cz = r.outline.reduce((a, p) => a + p[1], 0) / r.outline.length; return !near(cx, cz, 5).some(t => outlines(t).some(P => same(P, r.outline))); }).map(r => r.id);
  const moved = rows.filter(([, r]) => r.outline).filter(([, r]) => !near(...r.outline[0], 60).some(t => outlines(t).some(P => same(P, r.outline)))).map(([id]) => id);
  ok('the buildings the map does not have stand in the tiles, and those whose walls were seen elsewhere than the map\'s outline stand there', !lost.length && !moved.length, [...lost, ...moved].join(' · ') || `${BUILT.length} and ${rows.filter(([, r]) => r.outline).length}`); }
{ const miss = PLACES.filter(([, , word, d]) => !near(...d, 12).some(t => (t.sk || []).some(q => q[0] === 31 && String(q[6]).includes(word) && Math.hypot(q[1] / 10 + t.i * T - d[0], q[2] / 10 + t.j * T - d[1]) < 11))).map(p => p[0]);
  ok('each place\'s own name stands over its door', !miss.length, miss.join(' · ') || PLACES.length + ' places'); }
{ const hid = []; for (const { id, q } of parts) { if (q.kind !== 'sign') continue; const f = q.facing * Math.PI / 180, x = q.at[0] + Math.cos(f) * 0.9, z = q.at[1] + Math.sin(f) * 0.9; for (const t of near(x, z, 1)) (t.b || []).forEach((b, i) => { if (b[0] / 10 > q.y1 + q.h / 2 && inP(x, z, outlines(t)[i])) hid.push(`${id} ${q.text}`); }); }
  ok('no sign looks into a wall', !hid.length, hid.slice(0, 5).join(' · ') || 'none'); }

{ const bare = LAWNS.filter(r => !near(...r.outline[0], 120).some(t => (t.a || []).some(q => { if (q[0] !== 1) return false; const P = []; for (let k = 1; k + 1 < q.length; k += 2) P.push([q[k] / 10 + t.i * T, q[k + 1] / 10 + t.j * T]); return same(P, r.outline, 0.5); }))).map(r => r.id);   // (an area's outline is kept to half a metre)
  ok('the lawns the map does not have lie there, green', !bare.length, bare.join(' · ') || LAWNS.length + ' lawns'); }

/* ── on foot ── */
{ const none = PLACES.filter(([id, z]) => { const s = (BAKED[id] || {}).spots, q = ZONES.find(v => v.id === z); if (!s || !q) return true; const P = []; for (let i = 0; i < q.ring.length; i += 2) P.push([q.ring[i], q.ring[i + 1]]); return !inP(s[0].foot[0], s[0].foot[1], P); }).map(p => p[0]);
  ok('where he gets out of the car lies in the walk zone round the place', !none.length, none.join(' · ') || 'all ' + PLACES.length); }
const browser = await launch();
const { page, logs } = await openPage(browser, { width: 320, height: 240, mobile: false, place: 'south-bay', query: '?to=tea-station-gardena&at=2019-12-28T19:00' }); page.setDefaultTimeout(0);
const WALKED = new Set(['tea-station-gardena', 'seven-leaves-torrance', 'kyodong-gardena']), said = [], cut = [];
for (const [id, zone, , door] of PLACES) {
  const s = (BAKED[id] || {}).spots; if (!s) { cut.push(id + ': no kerb'); continue; }
  const r = await page.evaluate(ROUTE, { zone, from: [s[0].foot[0], s[0].foot[1]], to: door, go: WALKED.has(id) }).catch(e => ({ found: false, why: String(e.message).slice(0, 90) }));
  if (!r.found) cut.push(`${id}${r.why ? ': ' + r.why : ''}`); else if (WALKED.has(id)) { said.push(`${id} ${r.m} m in ${r.s} s`); if (r.end > 1 || r.still > 1.5) cut.push(`${id}: walked to ${r.end} m of it, stood ${r.still} s`); } else said.push(`${id} ${r.way} m`);
}
ok('from the kerb where his car stands to its door on ground he can walk', !cut.length, cut.join(' · ') || said.join(' · '));
{ const r = await page.evaluate(() => { const W = window.__world, see = () => { let n = 0; W.scene().traverse(m => { if (m.name === 'shops' && m.visible && /^tile /.test(m.parent.name)) n++; }); return n; }; const w = W.hour ? W.hour() : null; W.setHour('sang'); W.step(1 / 60); const day = see(); W.setHour('toi'); W.step(1 / 60); const dark = see(); if (w) W.setHour(w); return { day, dark }; });
  ok('after dark their windows and names are lit, by day they are not', r.day === 0 && r.dark > 0, `${r.dark} squares with lit fronts round him after dark, ${r.day} by day`); }
ok('no error on the page', !logs.length, logs.slice(0, 2).join(' | '));
await browser.close();
console.log(results.every(Boolean) ? `fronts: all ${results.length} passed` : `fronts: ${results.filter(r => !r).length} of ${results.length} FAILED`); process.exit(results.every(Boolean) ? 0 : 1);
