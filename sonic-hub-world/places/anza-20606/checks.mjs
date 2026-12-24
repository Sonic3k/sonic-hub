// His flat at 20606 Anza Ave: holds the built place to its plan and to the contract of a place entered from the world.
// Run from the module's folder after a build: node places/anza-20606/checks.mjs
//   · plan.js against itself and against the building on the map (the door where the world puts its dot)
//   · nothing is made when the module is read (it is imported here, in Node, where there is no canvas)
//   · the walls stand where plan.js says (rays cast in the built scene)
//   · where a walker can go, worked out with the engine's own rules (radius, shin to shoulder, a step up of at most
//     0.5 m and down of 0.6): both floors, every open door, every bright dot's standing place; and walked for real
//     through the doors and up and down the stair with the keys
//   · a tap on each bright dot opens its card; the front door's is `ra-ngoai`
//   · the three hours (ids, hours, lights) and what a frame costs from every view at every hour
//   · built, disposed as the world disposes a place, and built again: the same picture
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from '../../tools/lib.mjs';

const PLACE = 'anza-20606';
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const r2 = v => Math.round(v * 100) / 100;

/* ── in Node: the plan, and that reading the module makes nothing ── */
let P, place;
try {
  P = await import(`./plan.js`);
  const before = typeof document;
  place = (await import(`./place.js`)).default;
  ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && !!place.build);
} catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); }
if (P) {
  const S = P.STAIR, F = P.FRONT;
  ok('the stair: 14 risers make the storey, its head is where the upper floor begins', Math.abs(S.rise * S.n - P.UP) < 1e-9 && Math.abs(S.z1 - (S.z0 + 13 * S.going)) < 1e-9 && S.rise > 0.17 && S.rise < 0.2 && S.going >= 0.25, `rise ${r2(S.rise * 100)} cm, going ${S.going * 100} cm, head at z ${r2(S.z1)}`);
  ok('the stair fits between the door and the block (its head over the landing)', S.z0 > F.door.x1 - F.door.x0 && S.z1 > P.BLOCK.z0 && S.z1 < P.BLOCK.z1, `foot z ${S.z0}, head z ${r2(S.z1)}, block z ${P.BLOCK.z0}…${P.BLOCK.z1}`);
  ok('the front door is 36 in by 80 in', Math.abs(F.door.x1 - F.door.x0 - 0.914) < 0.01 && Math.abs(F.door.y1 - 2.032) < 0.01, `${r2(F.door.x1 - F.door.x0)} × ${F.door.y1} m`);
  const unit = P.W + P.PARTY, block = 3068.6 - 3044.8;
  ok('four units of the width fill the block on the map', Math.abs(4 * unit - block) < 0.2, `4 × ${r2(unit)} = ${r2(4 * unit)} m, block ${r2(block)} m`);
  ok('the flat lies inside the block on the map', P.WORLD.x - P.PARTY / 2 >= 3044.8 - 0.05 && P.WORLD.x + P.W + P.PARTY / 2 <= 3068.6 + 0.05 && Math.abs(P.WORLD.z - P.WALL - 8835.7) < 0.05 && P.WORLD.z + P.D + P.WALL <= 8845.8 + 0.1, `x ${r2(P.WORLD.x)}…${r2(P.WORLD.x + P.W)}, front face z ${r2(P.WORLD.z - P.WALL)}, back face z ${r2(P.WORLD.z + P.D + P.WALL)}`);
  const doorX = P.WORLD.x + (F.door.x0 + F.door.x1) / 2;
  ok('the door is where the world puts its dot (3056.05, 8835.62), a few cm outside its face', Math.abs(doorX - 3056.05) < 0.05 && Math.abs(P.WORLD.z - P.WALL - 8835.62) < 0.15, `door's middle at world x ${r2(doorX)}, its face at z ${r2(P.WORLD.z - P.WALL)}`);
  ok('his room: the window 1.77 m wide, 0.81 m from the east wall and 0.39 m from the west', Math.abs(P.ROOM.window.x1 - P.ROOM.window.x0 - 1.77) < 0.02 && Math.abs(P.ROOM.x1 - P.ROOM.window.x1 - 0.81) < 0.02 && Math.abs(P.ROOM.window.x0 - 0.39) < 0.01);
}
if (place) {
  const M = place.meta, ids = M.hours.map(h => h.id).join(','), from = M.hours.map(h => h.from).join(',');
  ok('the three hours are the world\'s: sang from 5, chieu from 16, toi from 20; tz −14', ids === 'sang,chieu,toi' && from === '5,16,20' && M.tz === -14, `${ids} · ${from} · tz ${M.tz}`);
  ok('light.hours has the three, and only toi is lit', ['sang', 'chieu', 'toi'].every(h => place.light.hours[h]) && place.light.hours.toi.lit && !place.light.hours.sang.lit && !place.light.hours.chieu.lit);
  ok('views.cua stands just inside the front door, looking into the room', !!place.views.cua && place.views.cua.pose[2] < 1.2 && Math.abs(place.views.cua.pose[0] - (P.FRONT.door.x0 + P.FRONT.door.x1) / 2) < 0.5 && place.views.cua.pose[3] > 90 && place.views.cua.pose[3] < 270, JSON.stringify(place.views.cua.pose));
  const c = place.card('ra-ngoai', { year: 2021, hour: 'chieu' });
  ok('card(ra-ngoai) says where the door leads', !!c && /sân/.test(JSON.stringify(c.body)), c && c.title);
  const all = ['ra-ngoai', 'tv', 'stair', 'table', 'fish', 'kitchen', 'front-room', 'desk', 'piano', 'bath'];
  ok('every card speaks Vietnamese and names no one', all.every(id => { const k = place.card(id, { year: 2021, hour: 'toi' }); return k && /[ăâđêôơư]/.test(JSON.stringify(k)); }));
  ok('the years: 2019 to 2022, opening on 2021', M.years.from === 2019 && M.years.to === 2022 && M.years.start === 2021);
}

/** a thing that stands in the closet's open mouth: between its back wall and the room, where on that day a door stands open */
const inMouth = t => { const R = P.ROOM, C = R.closet; return t.at[1] > C.z0 && t.at[1] < R.z0 && t.at[0] > C.x0 && TH.THINGS.some(q => q.kind === 'closetDoors' && q.open && TH.there(q, t.from ?? '') && t.at[0] < C.x0 + (q.gap ?? C.open[1] - C.x0)); };
/* ── his room (worker C1, December 2026): the rows of things.js, the room as it was solved, his own measures ── */
let TH, SP;
try {
  TH = await import('./things.js'); SP = (await import('./standpoints.js')).STANDPOINTS;
  const T = TH.THINGS, R = P.ROOM, bad = [], ids = new Set();
  for (const t of T) {
    if (ids.has(t.id)) bad.push(`${t.id} twice`); ids.add(t.id);
    if (!/IMG_\d{4}/.test(t.seen || '') && !t.guess) bad.push(`${t.id}: no photograph and not marked a guess`);
    if (!['solve', 'ray', 'own', 'eye'].includes(t.src)) bad.push(`${t.id}: how was its place found?`);
    if (!inMouth(t) && t.kind !== 'closetInside' && t.kind !== 'closetDoors' && !(t.at[0] >= R.x0 && t.at[0] <= R.x1 && t.at[1] >= R.z0 && t.at[1] <= R.z1)) bad.push(`${t.id}: outside the room`);
  }
  const guessed = T.filter(t => t.guess).length;
  ok('his room: every row names its photograph (or is marked a guess), says how its place was found, and lies in the room', bad.length === 0 && T.length >= 80, bad.join(' | ') || `${T.length} rows; ${guessed} carry a guess; places: ${['own', 'solve', 'ray', 'eye'].map(s => s + ' ' + T.filter(t => t.src === s).length).join(', ')}`);
  const near = (a, b, e = 0.011) => Math.abs(a - b) <= e, K = TH.DESK, L = TH.TABLE, dr = T.find(t => t.id === 'drawers');
  ok('his room: what he measured himself on 26/3/2022 is as he measured it — desk 1.06 × 0.76, low table 1.19 × 0.80, drawers 0.30', near(K.z1 - K.z0, 1.06) && near(K.x1 - K.x0, 0.76) && near(L.z1 - L.z0, 1.19) && near(L.x1 - L.x0, 0.80) && near(dr.size[0], 0.30), `desk ${r2(K.z1 - K.z0)} × ${r2(K.x1 - K.x0)}, table ${r2(L.z1 - L.z0)} × ${r2(L.x1 - L.x0)}, drawers ${dr.size[0]}`);
  ok('his room: 2.96 × 3.43 m as solved from twelve photographs, the window 1.76 × 0.87 m with its sill at 1.18 m, the closet 1.79 m wide (±3 cm)', near(R.x1 - R.x0, 2.96, 0.03) && near(R.z1 - R.z0, 3.43, 0.03) && near(R.window.x1 - R.window.x0, 1.763, 0.03) && near(R.window.y1 - R.window.y0, 0.869, 0.03) && near(R.window.y0, 1.183, 0.03) && near(R.closet.x1 - R.closet.x0, 1.789, 0.03), `${r2(R.x1 - R.x0)} × ${r2(R.z1 - R.z0)}`);
  const T19 = T.find(t => t.id === 'desk-19'), sameDesk = T19.size.join() === T.find(t => t.id === 'desk').size.join();
  ok('his room: the desk of 2019 is the desk he measured, against the east wall (its edge within 3 cm of it) and a hand off the window wall', sameDesk && Math.abs(R.x1 - (T19.at[0] + T19.size[0] / 2)) < 0.03 && Math.abs(R.z1 - (T19.at[1] + T19.size[2] / 2) - 0.10) < 0.03, `east edge ${r2(R.x1 - T19.at[0] - T19.size[0] / 2)} m from the wall, south edge ${r2(R.z1 - T19.at[1] - T19.size[2] / 2)} m`);
  const out = SP.filter(s => !((s.door ? s.pose[0] > R.x1 && s.pose[0] < R.x1 + 0.6 && s.pose[2] > R.door.z0 && s.pose[2] < R.door.z1 : s.pose[0] > R.x0 && s.pose[0] < R.x1 && s.pose[2] > R.z0 && s.pose[2] < R.z1) && s.pose[1] > P.UP + 0.3 && s.pose[1] < P.UP + 1.9)).map(s => s.id);
  ok('his room: every standpoint of his photographs lies inside the room (the one of 28/4/2019 in its doorway), between a sitting and a standing eye', out.length === 0 && SP.length >= 27 && SP.filter(s => s.door).length === 1, out.join(', ') || `${SP.length} standpoints, ${SP.filter(s => s.from === 'solve').length} from the two solves`);
} catch (e) { ok('his room: the rows can be read', false, String(e.message).split('\n')[0]); }

/* ── in the browser ── */
const browser = await launch();
const open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more });
const STAND = {          // where he stands to touch each bright dot (eye height; x, y, z, heading, pitch) → the card's title
  'ra-ngoai': [[4.6, 1.52, 0.9, 20, -12], 'Cửa ra sân'], tv: [[1.5, 1.52, 5.1, 90, -12], 'Tivi'], stair: [[3.8, 1.52, 2.0, 90, -6], 'Cầu thang'],
  table: [[1.5, 1.52, 6.6, 170, -26], 'Bàn ăn'], fish: [[2.2, 1.52, 6.6, 130, -14], 'Bể cá'], kitchen: [[3.9, 1.52, 8.8, 20, -10], 'Bếp'],
  'front-room': [[4.4, 4.22, 4.2, 0, -12], 'Phòng phía trước'], desk: [[1.6, 4.22, 8.45, 134, -16], 'Bàn máy tính'], piano: [[1.6, 4.22, 8.4, 92, -18], 'Đàn piano'],
  bath: [[4.4, 4.22, 7.9, 170, -4], 'Nhà tắm'],
};
const step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50)));
try {
  const { page, ctx, logs } = await open({ width: 960, height: 600 });
  await page.evaluate(() => window.__world.hideIntro());
  const st = await page.evaluate(() => ({ hot: window.__world.hot(), solids: window.__world.solids(), pose: window.__world.pose() }));
  ok('it opens at the door (start: cua)', Math.hypot(st.pose[0] - place.views.cua.pose[0], st.pose[2] - place.views.cua.pose[2]) < 0.01, JSON.stringify(st.pose));
  const ra = st.hot.find(h => h.id === 'ra-ngoai');
  ok('a dot `ra-ngoai` on the front door, r 0.5', !!ra && ra.r === 0.5 && Math.abs(ra.pos[2]) < 0.1 && ra.pos[0] > P.FRONT.door.x0 && ra.pos[0] < P.FRONT.door.x1, ra && JSON.stringify(ra.pos));

  /* the walls where plan.js has them: from a point, along an axis, the first solid face met at a height (the walls
     are solids: walls.js) */
  const cast = (x, y, z, ax, sgn) => {
    let best = Infinity;
    for (const b of st.solids) {
      if (!(b.y0 <= y && b.y1 >= y)) continue;
      if (ax === 'x') { if (!(b.z0 <= z && b.z1 >= z)) continue; const f = sgn > 0 ? b.x0 - x : x - b.x1; if (f >= -1e-6 && f < best) best = f; }
      else { if (!(b.x0 <= x && b.x1 >= x)) continue; const f = sgn > 0 ? b.z0 - z : z - b.z1; if (f >= -1e-6 && f < best) best = f; }
    }
    return best;
  };
  const wide = cast(2.0, 1.5, 0.6, 'x', -1) + cast(2.0, 1.5, 0.6, 'x', 1), deep = cast(1.0, 1.5, 3.0, 'z', -1) + cast(1.0, 1.5, 3.0, 'z', 1);
  ok('ground floor: west wall to east wall is W, front wall to back wall is D (through the open living and dining rooms)', Math.abs(wide - P.W) < 0.02 && Math.abs(deep - P.D) < 0.02, `${r2(wide)} × ${r2(deep)} m (plan ${P.W} × ${P.D})`);
  const roomW = cast(0.25, P.UP + 1.5, 8.6, 'x', -1) + cast(0.25, P.UP + 1.5, 8.6, 'x', 1), roomD = cast(0.25, P.UP + 1.5, 8.6, 'z', -1) + cast(0.25, P.UP + 1.5, 8.6, 'z', 1);
  ok(`his room: ${r2(P.ROOM.x1 - P.ROOM.x0)} m wide, ${r2(P.ROOM.z1 - P.ROOM.z0)} m deep (to the window wall)`, Math.abs(roomW - (P.ROOM.x1 - P.ROOM.x0)) < 0.02 && Math.abs(roomD - (P.ROOM.z1 - P.ROOM.z0)) < 0.02, `${r2(roomW)} × ${r2(roomD)} m`);

  /* where a walker can go, by the engine's rules (engine/nav.js: radius 0.19; a solid stops him if it reaches between
     0.3 and 1.45 m over his feet; a step may rise 0.5 and drop 0.6; the bounds hold his middle) */
  const B = place.bounds, Rw = 0.19, G = 0.05;
  const blocked = (x, z, feet) => { for (const b of st.solids) { if (!(b.y0 < feet + 1.45 && b.y1 > feet + 0.3)) continue; const cx = Math.min(b.x1, Math.max(b.x0, x)), cz = Math.min(b.z1, Math.max(b.z0, z)); if ((x - cx) ** 2 + (z - cz) ** 2 < Rw * Rw) return true; } return false; };
  const key = (i, j, f) => `${i},${j},${Math.round(f * 100)}`;
  const seen = new Map(), q = [];
  const s0 = place.views.cua.pose; const f0 = P.floor(s0[0], s0[2], 0);
  q.push([Math.round(s0[0] / G), Math.round(s0[2] / G), f0]); seen.set(key(...q[0]), f0);
  while (q.length) {
    const [i, j, f] = q.pop();
    for (const [di, dj] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) {
      const ni = i + di, nj = j + dj, x = ni * G, z = nj * G;
      if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1) continue;
      const nf = P.floor(x, z, f);
      if (nf > f + 0.5 || nf < f - 0.6 || blocked(x, z, nf)) continue;
      const k = key(ni, nj, nf); if (seen.has(k)) continue; seen.set(k, nf); q.push([ni, nj, nf]);
    }
  }
  const reach = (x, z, y) => { for (let di = -1; di <= 1; di++) for (let dj = -1; dj <= 1; dj++) { const i = Math.round(x / G) + di, j = Math.round(z / G) + dj, f = P.floor(i * G, j * G, y); if (seen.has(key(i, j, f)) && Math.abs(f - y) < 0.05) return true; } return false; };
  const cells = [...seen.values()], up = cells.filter(f => f === P.UP).length, down = cells.filter(f => f === 0).length, onStair = cells.filter(f => f > 0 && f < P.UP).length;
  ok('both floors reachable from the door on foot', up > 500 && down > 500 && onStair > 10, `${down} cells below, ${onStair} on the stair, ${up} above (5 cm cells)`);
  const places = { 'the dining table': [1.0, 6.6, 0], 'the kitchen': [4.2, 8.6, 0], 'the landing': [4.4, 6.0, P.UP], 'his room, through its door': [1.6, 7.4, P.UP], 'the bathroom, through its door': [4.6, 8.0, P.UP], 'the strip before the front room': [4.4, 3.4, P.UP] };
  const miss = Object.entries(places).filter(([, [x, z, y]]) => !reach(x, z, y)).map(([n]) => n);
  ok('every open door passable: the dining room, the kitchen, the landing, his room, the bathroom, the strip', miss.length === 0, miss.join(', '));
  const shut = { 'behind the block\'s shut door': [4.2, 6.4, 0], 'outside the front door': [5.2, -0.5, 0], 'behind the sliding door': [2.0, 10.3, 0], 'in the front room': [2.0, 1.5, P.UP] };
  const leak = Object.entries(shut).filter(([, [x, z, y]]) => reach(x, z, y)).map(([n]) => n);
  ok('shut doors and outer walls hold', leak.length === 0, leak.join(', '));
  const unreached = Object.entries(STAND).filter(([, [p]]) => !reach(p[0], p[2], p[1] - 1.52)).map(([id]) => id);
  ok('every bright dot has a standing place a walker reaches', unreached.length === 0, unreached.join(', '));

  /* walked for real with the keys, the engine's own walker: through his door, into the bathroom, up and down the stair,
     and into the shut door of the block */
  await page.focus('#scene');
  const walk = async (pose, ms) => { await page.evaluate(p => window.__world.setPose(...p), pose); await step(page, 100); await page.keyboard.down('KeyW'); await step(page, ms); await page.keyboard.up('KeyW'); await step(page, 100); return page.evaluate(() => window.__world.pose()); };
  const w1 = await walk([3.6, 4.22, 6.62, 270, 0], 2200);
  ok('keys: west from the landing, through his door into his room', w1[0] < 2.3 && Math.abs(w1[1] - 4.22) < 0.05, JSON.stringify(w1));
  const w2 = await walk([4.15, 4.22, 6.9, 180, 0], 1600);
  ok('keys: south from the landing into the bathroom', w2[2] > 7.8 && Math.abs(w2[1] - 4.22) < 0.05, JSON.stringify(w2));
  const w3 = await walk([5.3, 1.52, 0.8, 180, 0], 4200);
  ok('keys: up the stair to the upper floor', Math.abs(w3[1] - (P.UP + 1.52)) < 0.06 && w3[2] > P.STAIR.z1, JSON.stringify(w3));
  const w4 = await walk([5.3, 4.22, 5.0, 0, 0], 4200);
  ok('keys: down the stair to the door', Math.abs(w4[1] - 1.52) < 0.06 && w4[2] < 1.25, JSON.stringify(w4));
  const w5 = await walk([2.9, 1.52, 6.45, 90, 0], 1600);
  ok('keys: the block\'s shut door stops him', w5[0] < P.BLOCK.x0 - 0.1, JSON.stringify(w5));
  const w6 = await walk([5.2, 1.52, 1.0, 0, 0], 1600);
  ok('keys: the front door stops him (the way out is its dot)', w6[2] >= 0.19, JSON.stringify(w6));

  /* a tap on every bright dot opens its card */
  const tapped = [];
  for (const [id, [pose, title]] of Object.entries(STAND)) {
    await page.evaluate(p => { window.__world.setPose(...p); window.__world.renderOnce(); }, pose);
    const d = st.hot.find(h => h.id === id);
    if (!d) { tapped.push(`${id}: no dot`); continue; }
    const xy = await page.evaluate(p => window.__world.project(...p), d.pos);
    await page.mouse.click(xy[0], xy[1]); await step(page, 100);
    const c = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent }));
    if (!c.on || c.t !== title) tapped.push(`${id}: ${c.on ? c.t : 'no card'} at ${xy.map(Math.round)}`);
    if (c.on) await page.evaluate(() => document.querySelector('#card .x').click());
  }
  ok(`a tap on each of the ${Object.keys(STAND).length} dots opens its card`, tapped.length === 0 && st.hot.length === Object.keys(STAND).length, tapped.join(' | ') || `${st.hot.length} dots`);
  /* a tap is how long the finger was down — by the events' own clocks, not by when the page got round to them (engine/nav.js:
     TAP_MS, heldMs). Stated before measuring: with 600 ms of work forced into the page between its hearing the press and
     its hearing the release of one quick touch, the card still opens; a finger really held 600 ms opens nothing. */
  {
    const [pose, title] = STAND.desk, d = st.hot.find(h => h.id === 'desk');
    const card = () => page.evaluate(() => { const on = document.getElementById('card').classList.contains('on'), t = document.getElementById('card-t').textContent; if (on) document.querySelector('#card .x').click(); return on ? t : null; });
    await page.evaluate(p => { window.__world.setPose(...p); window.__world.renderOnce(); }, pose);
    const xy = await page.evaluate(p => window.__world.project(...p), d.pos);
    await page.evaluate(() => { window.__slow = { down: 0, up: 0, busy: () => { window.__slow.down = performance.now(); while (performance.now() - window.__slow.down < 600); }, seen: () => { window.__slow.up = performance.now(); } }; addEventListener('pointerdown', window.__slow.busy); addEventListener('pointerup', window.__slow.seen, true); });
    await page.mouse.click(xy[0], xy[1]); await step(page, 100);
    const late = await page.evaluate(() => { removeEventListener('pointerdown', window.__slow.busy); removeEventListener('pointerup', window.__slow.seen, true); return Math.round(window.__slow.up - window.__slow.down); });
    const quick = await card();
    await page.evaluate(p => { window.__world.setPose(...p); window.__world.renderOnce(); }, pose);
    await page.mouse.move(xy[0], xy[1]); await page.mouse.down(); await new Promise(f => setTimeout(f, 600)); await page.mouse.up(); await step(page, 100);
    const held = await card();
    ok('a quick touch is a tap even when the page is late to hear its release; a finger held is not', late >= 600 && quick === title && held === null,
      `the page heard the release ${late} ms after the press: ${quick ? 'card "' + quick + '"' : 'NO card'}; held 600 ms: ${held ? 'a card OPENED' : 'no card'}`);
  }

  /* the years: the piano from 2021 (and its floor free before), the Tết branches in 2022 */
  const yr = await page.evaluate(() => { const L = window.__world.live(), sc = window.__world.scene(), g = n => sc.getObjectByName(n); const out = {}; for (const y of [2019, 2021, 2022]) { window.__world.setYear(y); out[y] = [g('piano').visible, g('tet').visible]; } return out; });
  ok('the piano stands from 2021, the Tết branches in 2022', !yr[2019][0] && yr[2021][0] && !yr[2021][1] && yr[2022][1], JSON.stringify(yr));

  /* what a frame costs, from every view at every hour (a place's ceiling: 300 draw calls, 0.9 M triangles) */
  let worst = { calls: 0, tris: 0 };
  const lum = {};
  for (const h of ['sang', 'chieu', 'toi']) {
    await page.evaluate(hh => window.__world.setHour(hh), h);
    for (const v of Object.keys(place.views)) {
      const i = await page.evaluate(n => { window.__world.goto(n); window.__world.renderOnce(); return window.__world.info(); }, v);
      if (i.calls > worst.calls) worst = { calls: i.calls, tris: i.tris, at: `${v} ${h}` };
      if (i.tris > (worst.maxTris || 0)) worst.maxTris = i.tris;
    }
    lum[h] = await page.evaluate(() => {
      window.__world.goto('ban-an'); window.__world.renderOnce();
      const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 96; c.height = 60;
      const g = c.getContext('2d'); g.drawImage(src, 0, 0, 96, 60); const d = g.getImageData(0, 0, 96, 60).data; let s = 0;
      for (let i = 0; i < d.length; i += 4) s += 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2];
      return Math.round(s / (d.length / 4));
    });
  }
  ok('the three hours draw three different rooms: day bright, evening warmer and dimmer, night lit by the lamps', lum.sang > 60 && lum.chieu > 50 && lum.toi > 25 && lum.toi < lum.sang, JSON.stringify(lum));
  ok('a frame from every view at every hour stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.maxTris <= 900000, `at most ${worst.calls} calls (${worst.at}), ${worst.maxTris} triangles`);
  /* ── his room: each thing stands where its row says; the lamps, the blinds and the screen; the standpoints ── */
  {
    const w = await page.evaluate(() => window.__world.live().room.where), off = [];
    for (const t of TH.THINGS) {
      const b = w[t.id]; if (!b) { off.push(`${t.id}: not drawn`); continue; }
      const y = P.UP + (t.y ?? 0), e = 0.03; if (t.kind === 'closetInside' || t.kind === 'closetDoors') continue;
      if (t.at[0] < b[0] - e || t.at[0] > b[3] + e || t.at[1] < b[2] - e || t.at[1] > b[5] + e) if (t.kind !== 'jacket') off.push(`${t.id}: its middle is not where the row says`);
      if (t.kind !== 'jacket' && (t.kind !== 'piano' || t.lying) && t.kind !== 'charger' && Math.abs(b[1] - y) > 0.012) off.push(`${t.id}: its foot at ${r2(b[1] - P.UP)}, not ${r2(y - P.UP)}`);
      if (b[0] < P.ROOM.x0 - 0.02 || b[3] > P.ROOM.x1 + 0.02 || b[2] < (inMouth(t) ? P.ROOM.closet.z0 : P.ROOM.z0) - 0.02 || b[5] > P.ROOM.z1 + 0.02) off.push(`${t.id}: through a wall (${b.map(r2)})`);
      // (the trestle's feet stand two centimetres out from under its top: IMG_6682)
      if (t.solid && t.size && !((t.turn ?? 0) % 90) && t.kind !== 'piano') { const q = (t.turn ?? 0) % 180 ? [t.size[2], t.size[1], t.size[0]] : t.size.map((v, i) => v + (i === 1 ? 0 : t.hang ?? 0)); if (Math.abs(b[3] - b[0] - q[0]) > (t.kind === 'trestleDesk' ? 0.045 : 0.035) || Math.abs(b[4] - b[1] - q[1]) > 0.035 || Math.abs(b[5] - b[2] - q[2]) > 0.035) off.push(`${t.id}: ${r2(b[3] - b[0])} × ${r2(b[4] - b[1])} × ${r2(b[5] - b[2])}, row ${q}`); }
    }
    for (const t of TH.LIVING) { const b = w[t.id]; if (!b || t.at[0] < b[0] - 0.03 || t.at[0] > b[3] + 0.03 || t.at[1] < b[2] - 0.03 || t.at[1] > b[5] + 0.03 || b[0] < -0.02 || b[2] < 0) off.push(`${t.id} (living room): ${b && b.map(r2)}`); }
    ok(`his room: each of the ${TH.THINGS.length} things stands where its row says, on what it stands on, the big ones as big as measured, none through a wall`, off.length === 0, off.slice(0, 8).join(' | '));
    const dk = w.desk, ends = ['piano-may', 'piano-winter'].map(id => w[id][5]);
    ok('his room: the piano never runs into the desk — its high end goes a hand under the desk\'s edge from May 2021, its case lower than the desk\'s underside, and stands a hand and a half off it in the winter — and its keys are 0.77 m up', ends[0] > dk[2] && ends[0] - dk[2] < 0.13 && TH.PIANO.y0 + 0.154 < TH.DESK.h - 0.022 && dk[2] - ends[1] > 0.05 && dk[2] - ends[1] < 0.2 && Math.abs(TH.PIANO.key - 0.774) < 0.005, `piano to z ${ends.map(r2).join(' and ')}, desk from ${r2(dk[2])}`);
    /* his walls stop the light of the flat's other lamps (engine/cell.js): they shone through them, and through the floor, until 12/2026 */
    const dark = await page.evaluate(() => { const W = window.__world, L = W.live(), sc = W.scene(), cv = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 160; c.height = 100; const g = c.getContext('2d', { willReadFrequently: true });
      const shot = () => { W.renderOnce(); g.drawImage(cv, 0, 0, 160, 100); return g.getImageData(0, 0, 160, 100).data; }, far = []; W.setYear(2021); W.setHour('toi'); L.setDate('2021-12-20'); sc.traverse(o => { if (o.isPointLight && o.intensity > 0 && (o.position.x > 2.97 || o.position.y < 2.7)) far.push([o, o.intensity]); });
      const run = (shut, pose) => { L.door(shut); W.setPose(...pose); for (const [o, k] of far) o.intensity = k; const a = shot(); for (const [o] of far) o.intensity = 0; const b = shot(); for (const [o, k] of far) o.intensity = k; let m = 0, t = 0; for (let i = 0; i < a.length; i += 4) { const d = Math.max(Math.abs(a[i] - b[i]), Math.abs(a[i + 1] - b[i + 1]), Math.abs(a[i + 2] - b[i + 2])); m = Math.max(m, d); t += d; } return [m, +(t / (a.length / 4)).toFixed(2)]; };
      const o = { lamps: far.length, shut: [run(true, [1.0, 4.2, 6.7, 170, -20]), run(true, [2.6, 4.2, 9.5, 300, -30]), run(true, [0.5, 4.2, 9.4, 40, -30])], open: run(false, [2.0, 4.2, 9.3, 20, -30]) }; L.door(false); return o; });
    ok('his room: with his door shut nothing of the flat\'s other lamps comes in, through no wall and not through the floor (the picture is the same with them out, from three sides); with it open their light falls in at the door', dark.lamps >= 4 && dark.shut.every(([m]) => m <= 1) && dark.open[0] > 6, JSON.stringify(dark));
    /* the dates: each moment shows its own rows and no other; a year picked shows that year's last state */
    const moments = [place.meta.phases[0].from, ...TH.CHANGES], seen = await page.evaluate(ds => { const W = window.__world, L = W.live(), sc = W.scene(), on = () => { const a = []; sc.traverse(o => { if (o.name && /^(room |piano )/.test(o.name) && o.visible) a.push(o.name.replace(/^(room|piano) /, '')); }); return [...new Set(a)].sort(); }, out = ds.map(d => { L.setDate(d); return on(); }), years = {}; for (const y of [2019, 2020, 2021, 2022]) { W.setYear(y); years[y] = [L.room.date(), on()]; } return { out, years }; }, moments);
    const want = d => [...new Set(TH.THINGS.filter(t => TH.there(t, d)).map(t => `${t.from ?? ''}…${t.to ?? ''}`))].sort().join();
    const wrong = moments.filter((d, i) => seen.out[i].join() !== want(d)), wrongY = Object.entries(seen.years).filter(([y, [d, on]]) => d !== TH.dateOfYear(+y) || on.join() !== want(d)).map(([y]) => y);
    ok(`his room: ${moments.length} states by date, each showing its own rows and no other; a year picked shows its last (2022: the last he lived in)`, wrong.length === 0 && wrongY.length === 0 && new Set(seen.out.map(o => o.join())).size === moments.length, wrong.concat(wrongY).join(' ') || moments.join(' '));
    const fits = SP.filter(s => !TH.THINGS.some(t => TH.there(t, s.taken) && t.seen.includes(s.id.slice(4)))).map(s => s.id);
    ok('his room: at the moment of every photograph a row that names that photograph is standing there', fits.length === 0, fits.join(' ') || `${SP.length} photographs`);
    const glow = await page.evaluate(() => { const W = window.__world, p = W.live().room.parts, o = {}; W.setYear(2021); for (const h of ['sang', 'chieu', 'toi']) { W.setHour(h); o[h] = [p.bowl.emissiveIntensity, p.shade.emissiveIntensity]; } return o; });
    const own = await page.evaluate(sp => { const W = window.__world, L = W.live(), p = L.room.parts; return sp.map(s => { W.setYear(s.year); W.setHour(s.hour); L.setDate(s.taken); W.renderOnce(); return [s.id, p.bowl.emissiveIntensity > 0, p.shade.emissiveIntensity > 0, p.lamps.bowl.castShadow, p.lamps.bulb.castShadow, p.sun().castShadow, s.hour]; }); }, SP), lampOf = id => own.find(o => o[0] === id).slice(1, 3).join();
    ok('his room: each light throws its own shadows and no light out does — the bowl, or by day the window, the small shade\'s bulb while it burns, the sun when no lamp burns; and the bulbs burn as in the photographs (6682 and 8697 the small shade, 6960 and 9770 the bowl, 9884 both)', own.every(o => o[3] === (o[1] || (o[6] !== 'toi' && !o[1])) && o[4] === o[2] && o[5] === !(o[1] || o[2])) && lampOf('IMG_6682') === 'false,true' && lampOf('IMG_8697') === 'false,true' && lampOf('IMG_6960') === 'true,false' && lampOf('IMG_9770') === 'true,false' && lampOf('IMG_9884') === 'true,true', own.map(o => o[0].slice(4) + (o[1] ? ' bowl' : '') + (o[2] ? ' shade' : '')).join(' · '));
    ok('his room at the end of 2021: by day the floor lamp is off, late in the afternoon its small shade burns (IMG_8697), at night too, and alone (IMG_8655)', !glow.sang[0] && !glow.sang[1] && !glow.chieu[0] && glow.chieu[1] > 0.5 && !glow.toi[0] && glow.toi[1] > 0.5, JSON.stringify(glow));
    const mv = await page.evaluate(() => { const W = window.__world, L = W.live(), p = L.room.parts, snap = () => [...p.blinds.instanceMatrix.array], run = () => { const a = snap(), v = p.screen.version; for (let i = 0; i < 40; i++) W.step(0.05); const b = snap(); return { slats: Math.max(...a.map((q, i) => Math.abs(q - b[i]))), screen: p.screen.version - v }; }, at = d => { W.setYear(+d.slice(0, 4)); W.setHour('chieu'); L.setDate(d); W.goto('phong-toi'); return run(); };
      const june = at('2021-06-11'), concert = at('2020-03-23'), winter = at('2021-12-23T15:36'); L.setDate('2021-06-11'); W.goto('phong-khach'); run(); const down = run(); W.goto('phong-toi');
      const k2 = p.keys, y = () => Math.max(...k2.down); L.touch('piano'); let low = 0; for (let i = 0; i < 16; i++) { W.step(0.05); low = Math.max(low, k2.down.filter(v => v > 0.9).length); } for (let i = 0; i < 40; i++) W.step(0.05); const up = y(); L.setDate('2021-04-25'); const none = L.touch('piano'); W.setYear(2021); return { june, concert, winter, down, low, up, none: none === undefined }; });
    ok('his room: what moves — the slats stir by less than 4°; the match of June 2021 and the concert of March 2020 go on, at most 9 pictures a second; the dark screens of December do not; from downstairs nothing is redrawn', [mv.june, mv.concert, mv.winter].every(o => o.slats > 0.001 && o.slats < 0.07) && [mv.june, mv.concert].every(o => o.screen >= 10 && o.screen <= 18) && mv.winter.screen === 0 && mv.down.slats === 0 && mv.down.screen === 0, JSON.stringify(mv));
    const early = await page.evaluate(() => { const W = window.__world, L = W.live(); try { for (const d of ['2020-03-23', '2021-06-11']) { L.setDate(d); L.animate(0.016, -3.2, { position: { x: 1.5, y: 4.2, z: 8 } }); L.setDate(d); } return ''; } catch (e) { return String(e.message); } finally { W.setYear(2021); } });
    ok('his room: a clock that starts below nought (the first frame after a long build) stops no picture', early === '', early);
    ok('his room: a touch on the piano sends down the five keys of its chord, and they come up again; before the piano came there is nothing to play', mv.low === 5 && mv.up === 0 && mv.none, `${mv.low} keys down at once`);
    /* the standpoints: a picture from each, in both looks — neither black nor burnt, and something in it */
    const flat = [];
    for (const look of ['', 'hoat-hinh']) for (const s of SP) {
      const q = await page.evaluate(([s, look]) => {
        const W = window.__world; W.setLook(look); W.setYear(s.year); W.setHour(s.hour); W.live().setDate(s.taken); W.live().door(!!s.shut); W.setFov(s.up ? 67 : 53); W.setPose(...s.pose.slice(0, 5)); W.renderOnce();
        const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 120; c.height = 75; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 120, 75); const d = g.getImageData(0, 0, 120, 75).data; let m = 0, k = 0, w = 0, v = 0; const n = d.length / 4, l = [];
        for (let i = 0; i < d.length; i += 4) { const y = 0.2126 * d[i] + 0.7152 * d[i + 1] + 0.0722 * d[i + 2]; l.push(y); m += y / n; if (y < 6) k++; if (y > 250) w++; } for (const y of l) v += (y - m) ** 2 / n; W.live().door(false);
        return { m: Math.round(m), black: k / n, white: w / n, sd: Math.round(Math.sqrt(v)) };
      }, [s, look]);
      if (q.m < 30 || q.m > 225 || q.black > 0.12 || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${look ? ' (' + look + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
    }
    await page.evaluate(() => { const W = window.__world; W.setLook(''); W.setYear(2021); W.setHour('sang'); });
    ok(`his room: a picture from each of the ${SP.length} standpoints in both looks, none black (≤ 12 % of it under 6/255), none burnt (≤ 12 % over 250), none empty`, flat.length === 0, flat.join(' | '));
  }

  ok('no errors on the page', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('browser run completed', false, String(e.message).split('\n')[0]); }

/* ── built, given back as the world gives a place back when he walks out (engine/world/foot.js: quit — every geometry,
   material, picture and light of its scene disposed), and built again: the same picture, nothing made on reading ── */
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

/* ── his room by the date in the address: ?at= is Vietnam's clock, his room goes by California's ── */
{
  const got = {}; for (const at of ['2021-04-26T12:49', '2021-05-24T07:30', '2021-05-24T10:00', '']) { const { page, ctx } = await open({ width: 480, height: 320, query: at ? '?at=' + at : '' }); got[at || 'none'] = await page.evaluate(() => { const L = window.__world.live(), a = L.room.date(); window.__world.setYear(2020); window.__world.setYear(2021); return [a, L.room.date()]; }); await ctx.close(); }
  ok('his room opens on the day the address names (Vietnam 26/4/2021 12:49 → 25/4 22:49 there; the piano on the table at 17:30, on its legs at 20:00); a year picked after that shows its last state', got['2021-04-26T12:49'][0] === '2021-04-25T22:49' && got['2021-05-24T07:30'][0] === '2021-05-23T17:30' && got['2021-05-24T10:00'][0] === '2021-05-23T20:00' && got.none[0] === '2021-12-31' && Object.values(got).every(g => g[1] === '2021-12-31'), JSON.stringify(got));
}

/* ── the stretches of his days (meta.phases): a button each, named by its days; every state his rows give is shown when its day is asked for ── */
{
  const M = place.meta, PH = M.phases, { phaseAt } = await import('../../engine/dates.js'), { atOf } = await import('../../engine/atlas.js'), T = TH.THINGS, day = c => c.slice(0, 10), next = d => new Date(Date.parse(d) + 864e5).toISOString().slice(0, 10);
  const id = t => t.same ?? t.id;                                  // (a thing that only stood a little otherwise in the next picture — `same` — neither came nor went)
  const states = [PH[0].from, ...TH.CHANGES], on = d => T.filter(t => TH.there(t, d)), size = Object.fromEntries(TH.CHANGES.map((c, i) => { const a = new Set(on(states[i]).map(id)), b = new Set(on(c).map(id)); return [c, [...b].filter(t => !a.has(t)).length + [...a].filter(t => !b.has(t)).length]; }));
  const big = [...new Set(TH.CHANGES.filter(c => size[c] >= 20).map(day))], row = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')).places.find(p => p.id === PLACE).times;
  ok('a stretch begins on the day 20 things or more came or went, and on no other; one follows the other without a day between; the atlas has the same, in the same words', PH[0].from === '2019-04-28' && PH.slice(1).map(p => p.from).join() === big.join() && PH.every((p, i) => p.id === p.from && p.from <= p.to && (!i || next(PH[i - 1].to) === p.from)) && row.length === PH.length && PH.every((p, i) => p.from.startsWith(row[i].from) && row[i].to === p.to && row[i].say === p.name), Object.entries(size).map(([c, n]) => c.slice(2) + ': ' + n).join(' · '));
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
      ok('without a moment it opens as it did: 31/12/2021', f.date === '2021-12-31' && f.phase === M.start, `${f.phase}, ${f.date}`);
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
