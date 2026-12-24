// His room at 2112 W 157th St, Gardena: holds the built room to its plan, its rows and the contract of a place entered from the world.
// Run from the module's folder after a build: node places/gardena-2112/checks.mjs  (modelled on places/anza-20606/checks.mjs, same ceilings)
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'gardena-2112';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100, near = (a, b, e = 0.011) => Math.abs(a - b) <= e;

/* ── in Node: the plan, the rows, and that reading the module makes nothing ── */
let P, place, TH, SP;
try {
  P = await import('./plan.js'); const before = typeof document; place = (await import('./place.js')).default; TH = await import('./things.js'); SP = (await import('./standpoints.js')).STANDPOINTS;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
{
  const R = P.ROOM, w = R.window, T = TH.THINGS, K = TH.DESK, L = TH.TABLE, M = place.meta, bad = [], ids = new Set();
  ok('the room as solved from six photographs: 3.42 × 3.66 × 2.59 m, the window 1.86 × 0.85 m with its sill at 1.38 m, the door 0.84 m, the niche 0.84 m wide (±3 cm)', near(P.W, 3.42, 0.03) && near(P.L, 3.66, 0.03) && near(P.H, 2.59, 0.03) && near(w.x1 - w.x0, 1.86, 0.03) && near(w.y1 - w.y0, 0.85, 0.03) && near(w.y0, 1.38, 0.03) && near(R.door.z1 - R.door.z0, 0.84, 0.03) && near(R.niche.x1 - R.niche.x0, 0.84, 0.03));
  ok('what he measured himself on 26/3/2022 is as he measured it: desk 1.06 × 0.76, low table 1.19 × 0.80', near(K.z1 - K.z0, 1.06) && near(K.x1 - K.x0, 0.76) && near(L.z1 - L.z0, 1.19) && near(L.x1 - L.x0, 0.80), `desk ${r2(K.z1 - K.z0)} × ${r2(K.x1 - K.x0)}, table ${r2(L.z1 - L.z0)} × ${r2(L.x1 - L.x0)}`);
  for (const t of T) {
    if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id);
    if (!/IMG_\d{4}/.test(t.seen || '') && !t.guess) bad.push(`${t.id}: no photograph and not marked a guess`);
    if (!['solve', 'ray', 'own', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`);
    const inRoom = t.at[0] >= 0 && t.at[0] <= P.W && t.at[1] >= 0 && t.at[1] <= P.L, inNiche = t.at[0] >= R.niche.x0 - 0.7 && t.at[0] <= R.niche.x1 && t.at[1] >= R.niche.z0 && t.at[1] < 0;
    if (!inRoom && !inNiche) bad.push(`${t.id}: outside the room`);
    if ((t.from && t.from < '2022-03-30') || (t.to && t.to > '2022-12-30')) bad.push(`${t.id}: outside his time here`);
  }
  ok('every row names its photograph (or is marked a guess), says how its place was found, lies in the room or its niche and in his time there', bad.length === 0 && T.length >= 60, bad.join(' | ') || `${T.length} rows; ${T.filter(t => t.guess).length} carry a guess; places: ${['own', 'solve', 'ray', 'eye'].map(s => s + ' ' + T.filter(t => t.src === s).length).join(', ')}`);
  const out = SP.filter(s => !(s.pose[0] > 0 && s.pose[0] < P.W + (s.door ? P.T : 0) && s.pose[2] > -0.1 && s.pose[2] < P.L && s.pose[1] > 0.3 && s.pose[1] < 1.9)).map(s => s.id), fits = SP.filter(s => !T.some(t => TH.there(t, s.taken) && t.seen.includes(s.id.slice(4, 8)))).map(s => s.id);
  ok('every standpoint of his photographs lies inside the room (one in its doorway), and at its moment a row that names it is standing there', out.length === 0 && fits.length === 0 && SP.length >= 14, out.concat(fits).join(' ') || `${SP.length} standpoints, ${SP.filter(s => s.from === 'solve').length} from the one solve`);
  const hrs = M.hours.map(h => h.id).join(), from = M.hours.map(h => h.from).join();
  ok('the three hours are the world\'s: sang from 5, chieu from 16, toi from 20; tz −14; only toi is lit; the one year 2022', hrs === 'sang,chieu,toi' && from === '5,16,20' && M.tz === -14 && place.light.hours.toi.lit && !place.light.hours.sang.lit && !place.light.hours.chieu.lit && M.years.from === 2022 && M.years.to === 2022);
  ok('views.cua stands just inside the door, looking into the room', !!place.views.cua && place.views.cua.pose[0] > P.W - 0.7 && place.views.cua.pose[2] > R.door.z0 && place.views.cua.pose[2] < R.door.z1 && place.views.cua.pose[3] > 180, JSON.stringify(place.views.cua.pose));
}
const STAND = {            // where he stands to touch each bright dot → the card's title on the opening day
  'ra-ngoai': [[2.3, 1.52, 0.75, 90, -10], 'Cửa phòng'], desk: [[2.1, 1.52, 2.4, 135, -14], 'Bàn máy tính'], piano: [[2.1, 1.52, 1.6, 105, -24], 'Đàn piano'], bed: [[2.1, 1.52, 1.75, 240, -28], 'Giường'],
  table: [[1.5, 1.52, 1.1, 272, -32], 'Bàn đỏ thấp'], fan: [[2.0, 1.52, 1.1, 204, 22], 'Quạt trần'], closet: [[1.4, 1.52, 1.0, 332, -6], 'Tủ quần áo'],
};
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
const D8 = '2022-05-30T15:07';
try {
  const { page, ctx, logs } = await open({ width: 960, height: 600 });
  await page.evaluate(() => window.__world.hideIntro());
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), solids: window.__world.solids(), pose: window.__world.pose(), date: window.__world.live().room.date() }));
  ok('it opens on his widest picture\'s day, in the view of the whole room', st.date === D8 && Math.hypot(st.pose[0] - place.views.phong.pose[0], st.pose[2] - place.views.phong.pose[2]) < 0.01, `${st.date} ${JSON.stringify(st.pose)}`);
  const ra = st.hot.find(h => h.id === 'ra-ngoai');
  ok('a dot `ra-ngoai` on the door, r 0.5', !!ra && ra.r === 0.5 && Math.abs(ra.pos[0] - P.W) < 0.1 && ra.pos[2] > P.ROOM.door.z0 && ra.pos[2] < P.ROOM.door.z1, ra && JSON.stringify(ra.pos));

  /* the walls where plan.js has them: rays along the axes to the first solid face */
  const cast = (x, y, z, ax, sgn) => { let best = Infinity; for (const b of st.solids) { if (!(b.y0 <= y && b.y1 >= y)) continue; if (ax === 'x') { if (!(b.z0 <= z && b.z1 >= z)) continue; const f = sgn > 0 ? b.x0 - x : x - b.x1; if (f >= -1e-6 && f < best) best = f; } else { if (!(b.x0 <= x && b.x1 >= x)) continue; const f = sgn > 0 ? b.z0 - z : z - b.z1; if (f >= -1e-6 && f < best) best = f; } } return best; };
  const wide = cast(2.0, 2.4, 1.5, 'x', -1) + cast(2.0, 2.4, 1.5, 'x', 1), deep = cast(2.7, 2.4, 1.5, 'z', -1) + cast(2.7, 2.4, 1.5, 'z', 1), nd = cast(1.1, 2.4, 1.0, 'z', -1) - 1.0, nw = cast(1.1, 2.4, -0.8, 'x', -1) + cast(1.1, 2.4, -0.8, 'x', 1);
  ok('the walls stand where the plan has them: the room and its niche', near(wide, P.W, 0.02) && near(deep, P.L, 0.02) && near(nd, -P.ROOM.niche.z0, 0.02) && near(nw, P.ROOM.niche.x1 - P.ROOM.niche.x0, 0.02), `${r2(wide)} × ${r2(deep)} m, niche ${r2(nw)} × ${r2(nd)}`);

  /* where a walker can go, by the engine's rules (engine/nav.js: radius 0.19; a solid stops him between 0.3 and 1.45 m over his feet) */
  const B = place.bounds, Rw = 0.19, G = 0.05;
  const flood = solids => { const blocked = (x, z) => solids.some(b => b.y0 < 1.45 && b.y1 > 0.3 && (x - Math.min(b.x1, Math.max(b.x0, x))) ** 2 + (z - Math.min(b.z1, Math.max(b.z0, z))) ** 2 < Rw * Rw), seen = new Set(), s = place.views.cua.pose, q = [[Math.round(s[0] / G), Math.round(s[2] / G)]]; seen.add(q[0].join()); while (q.length) { const [i, j] = q.pop(); for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + c], x = k[0] * G, z = k[1] * G; if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || seen.has(k.join()) || blocked(x, z)) continue; seen.add(k.join()); q.push(k); } } return seen; };
  const S0 = flood(st.solids), reach = (S, x, z) => { for (let a = -1; a <= 1; a++) for (let c = -1; c <= 1; c++) if (S.has([Math.round(x / G) + a, Math.round(z / G) + c].join())) return true; return false; };
  const miss = Object.entries({ 'the middle of the room': [2.0, 1.4], 'before the desk\'s chair': [2.1, 2.4], 'the niche, as far as the basket': [0.95, -0.45], ...Object.fromEntries(Object.entries(STAND).map(([k, [p]]) => ['the dot ' + k, [p[0], p[2]]])) }).filter(([, [x, z]]) => !reach(S0, x, z)).map(([n]) => n), leak = Object.entries({ 'the passage': [3.9, 0.7], 'the yard': [1.7, 4.2], 'the bathroom': [2.0, -0.9] }).filter(([, [x, z]]) => reach(S0, x, z)).map(([n]) => n);
  ok('from the door a walker reaches the middle, the desk, the niche and every dot\'s standing place, and passes no outer wall or shut door', miss.length === 0 && leak.length === 0 && S0.size > 500, miss.concat(leak).join(', ') || `${S0.size} cells of 5 cm`);
  await page.focus('#scene');
  const walk = async (pose, ms) => { await page.evaluate(p => window.__world.setPose(...p), pose); await step(page, 100); await page.keyboard.down('KeyW'); await step(page, ms); await page.keyboard.up('KeyW'); await step(page, 100); return page.evaluate(() => window.__world.pose()); };
  const w1 = await walk([1.1, 1.52, 1.0, 0, 0], 2600), w2 = await walk([2.5, 1.52, 0.75, 90, 0], 1600);
  ok('keys: into the niche, where the basket stops him; the shut way out stops him too (its dot is the way)', w1[2] < -0.4 && w1[2] > -0.75 && w2[0] <= P.W - 0.19, `${JSON.stringify(w1)} ${JSON.stringify(w2)}`);

  const tapped = [];
  for (const [id, [pose, title]] of Object.entries(STAND)) {
    await page.evaluate(p => { window.__world.setPose(...p); window.__world.renderOnce(); }, pose); const d = st.hot.find(h => h.id === id); if (!d) { tapped.push(`${id}: no dot`); continue; }
    const xy = await page.evaluate(p => window.__world.project(...p), d.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100);
    const c = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card').textContent })); if (!c.on || c.t !== title) tapped.push(`${id}: ${c.on ? c.t : 'no card'} at ${xy.map(Math.round)}`); else if (!/[ăâđêôơư]/.test(c.b)) tapped.push(`${id}: not Vietnamese`);
    if (c.on) await page.evaluate(() => document.querySelector('#card .x').click());
  }
  ok(`a tap on each of the ${Object.keys(STAND).length} dots opens its card`, tapped.length === 0 && st.hot.length === Object.keys(STAND).length, tapped.join(' | ') || `${st.hot.length} dots`);

  /* each thing where its row says; each date its own rows */
  const w = await page.evaluate(() => window.__world.live().room.where), off = [], IN = ['closetInside', 'closetDoors'], HANG = ['jacket', 'coatsOnDoor', 'notebook'];
  for (const t of TH.THINGS) {
    const b = w[t.id], e = 0.035; if (!b || b[0] > b[3]) { off.push(`${t.id}: not drawn`); continue; } if (IN.includes(t.kind) || t.whole || t.at[1] < 0) continue;
    if (t.at[0] < b[0] - e || t.at[0] > b[3] + e || t.at[1] < b[2] - e || t.at[1] > b[5] + e) if (!HANG.includes(t.kind)) off.push(`${t.id}: its middle is not where the row says`);
    if (!HANG.includes(t.kind) && t.kind !== 'piano' && Math.abs(b[1] - (t.y ?? 0)) > 0.02) off.push(`${t.id}: its foot at ${r2(b[1])}, not ${r2(t.y ?? 0)}`);
    if (b[0] < -0.03 || b[3] > P.W + 0.03 || b[2] < -0.03 || b[5] > P.L + 0.03) off.push(`${t.id}: through a wall (${b.map(r2)})`);
  }
  ok(`each of the ${TH.THINGS.length} things stands where its row says, on what it stands on, none through a wall`, off.length === 0, off.slice(0, 12).join(' | '));
  const moments = ['2022-03-30', ...TH.CHANGES], seen = await page.evaluate(ds => { const W = window.__world, L = W.live(), sc = W.scene(); return ds.map(d => { L.setDate(d); const a = []; sc.traverse(o => { if (o.name && /^(room |piano )/.test(o.name) && o.visible) a.push(o.name.replace(/^(room|piano) /, '')); }); return [...new Set(a)].sort().join(); }); }, moments), want = d => [...new Set(TH.THINGS.filter(t => TH.there(t, d)).map(t => `${t.from ?? ''}…${t.to ?? ''}`))].sort().join(), wrong = moments.filter((d, i) => seen[i] !== want(d));
  ok(`${moments.length} states by date, each showing its own rows and no other, none like the one before it`, wrong.length === 0 && seen.every((s, i) => !i || s !== seen[i - 1]), wrong.join(' ') || moments.join(' '));
  const stuck = await page.evaluate(ds => { const W = window.__world, L = W.live(), out = ds.map(d => { L.setDate(d); return W.solids().map(s => ({ ...s })); }); return out; }, moments), noWay = moments.filter((d, i) => !reach(flood(stuck[i]), ...(d < '2022-05-29T18:08' ? [1.1, -1.0] : [0.95, -0.45])) || !reach(flood(stuck[i]), 2.0, 1.4));
  ok('on every one of those days he can walk from the door to the middle and the niche (from 29/5, 18:08, as far as the basket in it: the clip IMG_0439)', noWay.length === 0, noWay.join(' ') || `${stuck.map(s => flood(s).size).join(', ')} cells`);

  /* lamps, fan, keys */
  const lamps = await page.evaluate(sp => { const W = window.__world, L = W.live(), p = L.room.parts; return sp.map(s => { W.setHour(s.hour); L.setDate(s.taken); W.renderOnce(); return [s.id, p.bowl.emissiveIntensity > 0, p.shade.emissiveIntensity > 0, p.globe.emissiveIntensity > 0, p.lamps.bowl.castShadow, p.lamps.bulb.castShadow, p.sun().castShadow, p.fanOn(), s.hour]; }); }, SP), L1 = id => lamps.find(o => o[0] === id);
  ok('each light throws its own shadows and no light out does: the first lamp (the bowl, or the fan\'s globe, or by day the window), the small shade\'s bulb while it burns, the sun when no lamp burns; the ceiling fan\'s light burns on 9/4 and 29/4 at night as in his pictures, no lamp by day', lamps.every(o => o[4] === (o[1] || o[3] || o[8] !== 'toi') && o[5] === o[2] && o[6] === !(o[1] || o[2] || o[3])) && L1('IMG_9957')[3] && L1('IMG_0194')[3] && ['IMG_9955', 'IMG_0438', 'IMG_0442'].every(i => !L1(i)[1] && !L1(i)[2] && !L1(i)[3]), lamps.map(o => o[0].slice(4) + (o[1] ? ' bowl' : '') + (o[2] ? ' shade' : '') + (o[3] ? ' fan-light' : '')).join(' · '));
  const mv = await page.evaluate(() => { const W = window.__world, L = W.live(), p = L.room.parts, run = (d, h) => { W.setHour(h); L.setDate(d); const a = p.wheel.rotation.y, s = [...p.blinds.instanceMatrix.array], v = p.screen.version; for (let i = 0; i < 40; i++) W.step(0.05); const e = p.blinds.instanceMatrix.array; return { fan: Math.abs(p.wheel.rotation.y - a), slats: Math.max(...s.map((q, i) => Math.abs(q - e[i]))), screen: p.screen.version - v }; }; const o = { april: run('2022-04-09T20:40', 'toi'), may: run('2022-05-30T15:07', 'chieu'), final: run('2022-12-18T09:48', 'sang') }; W.setHour('chieu'); L.setDate('2022-05-30T15:07'); L.touch('piano'); let low = 0; for (let i = 0; i < 16; i++) { W.step(0.05); low = Math.max(low, p.keys.down.filter(v => v > 0.9).length); } for (let i = 0; i < 40; i++) W.step(0.05); o.low = low; o.up = Math.max(...p.keys.down); L.setDate('2022-04-29'); o.none = L.touch('piano') === undefined; return o; });
  ok('what moves: the fan turns on the night of 9/4 (his clip) and hangs still on 30/5; the slats hang still (no clip of his shows them stir); the match of 18/12 goes on; the piano answers a touch with five keys, and before it came there is nothing to play', mv.april.fan > 5 && mv.may.fan === 0 && mv.final.fan === 0 && mv.may.slats === 0 && mv.final.screen >= 10 && mv.final.screen <= 18 && mv.may.screen === 0 && mv.low === 5 && mv.up === 0 && mv.none, JSON.stringify(mv));
  const early = await page.evaluate(() => { const L = window.__world.live(); try { L.setDate('2022-12-18T09:48'); L.animate(0.016, -3.2, { position: { x: 1.5, y: 1.5, z: 2 } }); return ''; } catch (e) { return String(e.message); } });
  ok('a clock that starts below nought stops no picture', early === '', early);
  const sunny = await page.evaluate(([W0, L0]) => { const W = window.__world; W.setHour('chieu'); W.live().setDate('2022-05-30T15:07'); W.setPose(2.2, 1.7, 1.6, 220, -40); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 960; c.height = 600; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 960, 600); const at = (x, y, z) => { const p = W.project(x, y, z), d = g.getImageData(Math.round(p[0]), Math.round(p[1]), 3, 3).data; let s = 0; for (let i = 0; i < d.length; i += 4) s += (d[i] + d[i + 1] + d[i + 2]) / 27; return Math.round(s); }; const row = []; for (let z = 3.6; z > 1.9; z -= 0.1) row.push(at(1.72, 0.01, z)); void W0; void L0; return row; }, [P.W, P.L]);
  ok('at 15:05 on 30/5 the sun lies on the floor beside the bed near the window and not further in', Math.max(...sunny.slice(0, 10)) > Math.min(...sunny.slice(10)) + 25, sunny.join(' '));

  /* cost and the three hours */
  let worst = { calls: 0, tris: 0 }; const lum = {};
  for (const d of [D8, '2022-04-29T00:50', '2022-10-07T14:13', '2022-12-18T09:48']) for (const h of ['sang', 'chieu', 'toi']) for (const v of Object.keys(place.views)) {
    const i = await page.evaluate(([n, d, h]) => { const W = window.__world; W.setHour(h); W.live().setDate(d); W.goto(n); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 96; c.height = 60; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 96, 60); const q = g.getImageData(0, 0, 96, 60).data; let s = 0; for (let k = 0; k < q.length; k += 4) s += 0.2126 * q[k] + 0.7152 * q[k + 1] + 0.0722 * q[k + 2]; return { ...W.info(), l: Math.round(s / (q.length / 4)) }; }, [v, d, h]);
    if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${v} ${h} ${d}` }; worst.tris = Math.max(worst.tris, i.tris); if (d === D8 && v === 'phong') lum[h] = i.l;
  }
  ok('the three hours draw three different rooms: the afternoon brightest, night lit by the lamps', lum.chieu > lum.sang && lum.sang > lum.toi && lum.toi > 25, JSON.stringify(lum));
  ok('a frame from every view at every hour stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls (${worst.at}), ${worst.tris} triangles`);
  const flat = [];
  for (const look of ['', 'hoat-hinh']) for (const s of SP) {
    const q = await page.evaluate(([s, look]) => { const W = window.__world; W.setLook(look); W.setHour(s.hour); W.live().setDate(s.taken); W.live().door(!!s.shut); W.setFov(s.up ? 67 : 53); W.setPose(...s.pose.slice(0, 5)); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(0, 0, 120, 75).data, n = d.length / 4, l = []; let m = 0, k = 0, w = 0, v = 0; for (let i = 0; i < d.length; i += 4) { const y = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; l.push(y); m += y / n; if (y < 6) k++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; return { m: Math.round(m), black: k / n, white: w / n, sd: Math.round(Math.sqrt(v)) }; }, [s, look]);
    if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
  }
  ok(`from each of the ${SP.length} standpoints, in both looks, a picture that is neither black nor burnt`, flat.length === 0, flat.join(' | '));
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
  for (const hour of ['chieu', 'toi']) {
    const o = await page.evaluate(([h, v]) => window.__run(h, v), [hour, views]);
    const worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
    if (hour === 'chieu') ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
    ok(`${hour}: built, disposed as the world disposes it, built again — the same picture from all ${views.length} views`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join(), `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; solids/dots ${o.na} → ${o.nb}; left on the card after the dispose: ${o.after.geometries} geometries, ${o.after.textures} textures`);
  }
  ok('no errors on the rebuild page', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('rebuild run completed', false, String(e.message).split('\n')[0]); }

/* ── the date in the address: ?at= is Vietnam's clock, his room goes by California's ── */
{
  const got = {}; for (const at of ['2022-04-10T03:36', '2022-12-19T00:48', '2022-04-01T11:05', '2022-03-31T11:00', '2021-05-24T10:00', '']) { const { page, ctx } = await open({ width: 480, height: 320, query: at ? '?at=' + at : '' }); got[at || 'none'] = await page.evaluate(() => { const L = window.__world.live(), a = L.room.date(); window.__world.setYear(2022); return [a, L.room.date()]; }); await ctx.close(); }
  ok('it opens on the day the address names (Vietnam 10/4 3:36 → 9/4 13:36 there); 31/3, the first pictured day, is itself; so is 30/3 now, a day of the same first stretch; a day outside his time, or none, or the year picked by a tool, is a stretch\'s own day (before it the first, else the opening day)', got['2022-04-10T03:36'][0] === '2022-04-09T13:36' && got['2022-12-19T00:48'][0].startsWith('2022-12-18') && got['2022-04-01T11:05'][0] === '2022-03-31T21:05' && got['2022-03-31T11:00'][0] === '2022-03-30T21:00' && got['2021-05-24T10:00'][0] === '2022-03-30' && got.none[0] === D8 && Object.values(got).every(g => g[1] === D8), JSON.stringify(got));
}

/* ── the stretches of his days (meta.phases): a button each, named by its days; every state his rows give is shown when its day is asked for ── */
{
  const M = place.meta, PH = M.phases, { phaseAt } = await import('../../engine/dates.js'), { atOf } = await import('../../engine/atlas.js'), T = TH.THINGS, day = c => c.slice(0, 10), next = d => new Date(Date.parse(d) + 864e5).toISOString().slice(0, 10);
  const id = t => t.same ?? t.id;                                  // (a thing that only stood a little otherwise in the next picture — `same` — neither came nor went)
  const states = ['2022-03-31', ...TH.CHANGES], on = d => T.filter(t => TH.there(t, d)), size = Object.fromEntries(TH.CHANGES.map((c, i) => { const a = new Set(on(states[i]).map(id)), b = new Set(on(c).map(id)); return [c, [...b].filter(t => !a.has(t)).length + [...a].filter(t => !b.has(t)).length]; }));
  const big = [...new Set(TH.CHANGES.filter(c => size[c] >= 20).map(day))], row = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.find(p => p.id === PLACE).times;
  ok('a stretch begins on the day 20 things or more came or went, and on no other; one follows the other without a day between; the atlas has the same, in the same words', PH[0].from === '2022-03-30' && PH.slice(1).map(p => p.from).join() === big.join() && PH.every((p, i) => p.id === p.from && p.from <= p.to && (!i || next(PH[i - 1].to) === p.from)) && row.length === PH.length && PH.every((p, i) => p.from.startsWith(row[i].from) && row[i].to === p.to && row[i].say === p.name), Object.entries(size).map(([c, n]) => c.slice(2) + ': ' + n).join(' · '));
  ok('a stretch is called by its days and by nothing else', PH.every(p => [p.tick, p.label, p.name].every(s => /^[0-9/–]+$/.test(s)) && !p.say && !p.why), PH.map(p => `${p.tick} (${p.name})`).join(' · '));
  // each state by the address: a moment inside it, on Vietnam's clock
  const wrong = [], order = [], mom = states.map((s, i) => { const t = s.length > 10 ? s.slice(0, 16).padEnd(16, ':00') : s + 'T00:30'; return i && s.length > 10 && s.length < 16 ? s + ':30' : t; });
  for (const [i, m] of mom.entries()) {
    const at = atOf(day(m), +m.slice(11, 13), +m.slice(14, 16), M.tz), { page, ctx } = await open({ width: 320, height: 200, query: '?at=' + at });
    const g = await page.evaluate(() => { const W = window.__world, sc = W.scene(), a = []; sc.traverse(o => { if (o.name && /^(room |piano )/.test(o.name) && o.visible) a.push(o.name.replace(/^(room|piano) /, '')); }); return { on: [...new Set(a)].sort().join(), date: W.live().room.date(), phase: W.phase(), pressed: [...document.querySelectorAll('#phases button')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.phase).join() }; }); await ctx.close();
    const want = [...new Set(on(m).map(t => `${t.from ?? ''}…${t.to ?? ''}`))].sort().join(); if (g.date !== m || g.on !== want || g.phase !== phaseAt(PH, day(m)).id || g.pressed !== g.phase) wrong.push(`${states[i]} (asked ${m}): ${g.date} in ${g.phase}${g.on !== want ? ', other things' : ''}`); order.push(g.on);
  }
  ok(`each of the ${states.length} states is shown when its day is asked for in the address, in its stretch, with its own rows and no other`, wrong.length === 0 && order.every((o, i) => !i || o !== order[i - 1]) && order.length === states.length, wrong.join(' | ') || mom.join(' '));
  // the buttons, on a telephone: they fit, and each shows its stretch's first day
  for (const width of [390, 360]) {
    const { page, ctx, logs } = await open({ width, height: 800, mobile: true }); await page.evaluate(() => window.__world.hideIntro());
    const f = await page.evaluate(() => ({ phase: window.__world.phase(), date: window.__world.live().room.date(), slider: !!document.getElementById('year'), b: [...document.querySelectorAll('#phases button')].map(b => { const r = b.getBoundingClientRect(), g = document.createRange(); g.selectNodeContents(b); const t = g.getBoundingClientRect(); return { t: b.textContent, w: Math.round(r.width * 10) / 10, h: Math.round(r.height), text: Math.round(t.width * 10) / 10, in: r.left >= 0 && r.right <= innerWidth }; }), px: getComputedStyle(document.querySelector('#phases button')).fontSize }));
    ok(`at ${width} px the ${PH.length} buttons stand in one row where the years were, each word inside its button (13 px letters)`, !f.slider && f.b.length === PH.length && f.b.every(b => b.in && b.text <= b.w - 2 && b.h >= 32) && f.px === '13px', f.b.map(b => `${b.t} ${b.text} of ${b.w}`).join(' · '));
    if (width === 390) {
      ok('without a moment it opens as it did: 30/5/2022 15:07', f.date === '2022-05-30T15:07' && f.phase === M.start, `${f.phase}, ${f.date}`);
      const got = []; for (const p of PH) { await page.evaluate(id => document.querySelector(`#phases button[data-phase="${id}"]`).click(), p.id); await page.waitForFunction(id => window.__world.phase() === id && !document.getElementById('fade').classList.contains('on'), p.id, { timeout: 60000 }); got.push(await page.evaluate(() => [window.__world.live().room.date().slice(0, 10), document.getElementById('phase-out').textContent, new URLSearchParams(location.search).get('at')])); }
      ok('a tap on each shows its first day, and says its days', got.every((g, i) => g[0] === PH[i].from && g[1] === PH[i].name && !!g[2]) && logs.length === 0, JSON.stringify(got.map(g => g.slice(0, 2))) + logs.slice(0, 2).join(' '));
    }
    await ctx.close();
  }
}

/* ── round 5 (worker atlas): the button "Đi đâu" — its years, the way out into its region, the list of places (engine/ui.js) ── */
{
  const { goSheet } = await import('../../tools/gosheet.mjs');
  const { page, logs } = await open({ width: 390, height: 844, mobile: true });
  const g = await goSheet(page);
  ok('Đi đâu: the button opens a sheet with the stretches of its days, Ra vùng and Nơi chốn; one picked there is the page\'s; it closes', !!g && g.button && g.on && g.fits && g.years.length >= 1 && JSON.stringify(g.links.map(l => l.text)) === JSON.stringify(['Ra vùng', 'Nơi chốn']) && (!g.picked || g.picked[0] === g.picked[1]) && g.shut,
    g ? `${g.years.join(', ')}; ${g.links.map(l => l.text + (l.href ? ' → ' + l.href : ' (' + l.note + ')')).join(' · ')}` : 'no button');
  const { noteContrast } = await import('../../tools/gosheet.mjs'), { ERAS } = await import('../../engine/eras.js');
  await page.goto(`http://world.test/places/${PLACE}.html`); await page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 120000 }); await page.evaluate(() => { const s = document.createElement('style'); s.textContent = '* { transition: none !important; }'; document.head.append(s); });
  const N = await noteContrast(page, ERAS.map(e => e.key)), low = Object.values(N.notes.reduce((o, n) => { if (!o[n.era] || n.ratio < o[n.era].ratio) o[n.era] = n; return o; }, {}));
  ok('Đi đâu: every note on the sheet can be read, the one on the main link too, in the colours of every era (4.5 : 1 at least; served, as he gets it)', N.linked && low.length === ERAS.length && N.notes.some(n => /South Bay/.test(n.text)) && low.every(n => n.ratio >= 4.5), low.map(n => `${n.era} ${n.ratio}`).join(' · '));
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
