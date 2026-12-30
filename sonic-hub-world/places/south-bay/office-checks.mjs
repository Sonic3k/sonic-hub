// The floor he worked on, high over Imperial Highway (att-office.js): the way up and down, the ways about it, what it costs.
// He stands before the tower's south door on 29/4/2021, touches the bright dot, and is before the lifts on the fourth floor; walks from there by the ways between the desks to his own, to the
// bars, the corner room and the tables in the east, never through what stands there; is held by the glass on all four sides; goes down by the lift. The world goes on under him.
// Run from the module's folder after a build: node places/south-bay/office-checks.mjs
import fs from 'fs';
import { launch, open as openPage } from '../../tools/lib.mjs';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const O = JSON.parse(fs.readFileSync(new URL('./att-office.json', import.meta.url))), [X, Y, Z] = O.at, [L, W_] = O.size, DAY = '2021-04-29';
/* the ways he goes, in the floor's own metres (x east from the west glass, z south from the north one) */
const WAYS = { 'the bars': [[24, 11.4], [23.5, 7.5], [21.8, 7.4], [5.7, 10.5], [5.0, 12.3], [5.3, 17.2]], 'his desk': [[16.0, 24.1], [21.2, 24.2], [21.6, 29.2], [22.6, 29.6]], 'the corner room': [[21.4, 29.0], [21.2, 24.2], [14.8, 23.4], [9.0, 16.9], [5.0, 13.7], [3.8, 8.4], [4.7, 3.0]], 'the tables in the east': [[3.8, 8.6], [4.0, 8.9], [20.5, 8.7], [21.9, 7.4], [26.9, 7.2], [41.0, 8.6], [44.4, 11.7], [45.6, 16.9]] };

const browser = await launch(), { page, logs } = await openPage(browser, { width: 1280, height: 720, mobile: false, place: 'south-bay', query: '' }); page.setDefaultTimeout(0);
const go = f => page.evaluate(f);
await page.evaluate(async day => { const W = window.__world; W.go(); W.pause(true); W.setWhen(day); W.setHour('sang'); window.__wait = ms => new Promise(f => setTimeout(f, ms));
  /* how many of the picture's points the bright dots make: the picture with them against the one without (a dot a hand behind a door's face is `shown`, and nobody sees it) */
  window.__dots = () => { const G = W.scene().getObjectByName('foot dots'), cv = document.querySelector('canvas'), c = document.createElement('canvas'); c.width = 640; c.height = 360; const g = c.getContext('2d', { willReadFrequently: true }), grab = () => { W.renderOnce(); g.drawImage(cv, 0, 0, 640, 360); return g.getImageData(0, 0, 640, 360).data.slice(); };
    const a = grab(), was = G.visible; G.visible = false; const b = grab(); G.visible = was; W.renderOnce(); let n = 0; for (let i = 0; i < a.length; i += 4) if (Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]) > 24) n++; return n; };
  window.__stood = async (n = 700) => { const s = W.site('att-office'); for (let k = 0; k < n; k++) { W.step(1 / 60); if (k % 5 === 0) await __wait(30); if (k > 8 && !s.waiting && W.settled(1) && !document.getElementById('fade').classList.contains('on') && !W.walker().busy) return k; } return -1; };
}, DAY);

/* ── up ── */
const up = await page.evaluate(async O => { const W = window.__world; W.footTo(O.down[0], O.down[1] + 4.2, 0, -2); for (let k = 0; k < 400 && !W.settledWithin(60); k++) { W.step(0.05); await __wait(20); } W.footTo(O.down[0], O.down[1] + 4.2, 0, -2); W.step(1 / 60); W.renderOnce();
  const dot = W.walker().hot ? W.walker().hot().find(d => d.id === 'door:att-office') : null; return { at: W.foot(), dot, seen: __dots(), xy: W.walker().project(...O.door) }; }, O);
ok('before the door on the tower\'s south side he stands on the ground, and the bright dot is there to be seen', up.at && Math.abs(up.at.feet) < 0.4 && up.dot && up.dot.shown && up.seen > 12, `his feet at ${up.at && up.at.feet.toFixed(2)} m, ${Math.hypot(up.at.x - O.door[0], up.at.z - O.door[2]).toFixed(1)} m before it; the dot takes ${up.seen} points of a picture of 640 × 360`);
await page.mouse.click(up.xy[0], up.xy[1]);
const there = await page.evaluate(async () => { const W = window.__world; for (let k = 0; k < 200; k++) { W.step(1 / 60); await __wait(20); const f = W.foot(); if (f && f.site === 'att-office') break; } const n = await __stood(); const f = W.foot(); return { n, f, waiting: W.site('att-office').waiting, shown: W.site('att-office').set().group.visible }; });
ok('a touch on it takes him up: before the lifts on the fourth floor, the page dark until the floor is there', there.f.site === 'att-office' && Math.abs(there.f.feet - Y) < 0.02 && !there.waiting && there.shown, `feet ${there.f.feet} m, at x ${(there.f.x - X).toFixed(1)} z ${(there.f.z - Z).toFixed(1)} of the floor`);

/* ── about ── */
const walks = await page.evaluate(async ([WAYS, O]) => {
  const W = window.__world, [X, Y, Z] = O.at, out = [], key = (code, d) => document.dispatchEvent(new KeyboardEvent(d ? 'keydown' : 'keyup', { code, key: code === 'KeyW' ? 'w' : code, bubbles: true })), inIt = (x, z) => O.solids.find(s => s[1] < Y + 0.9 && s[4] > Y + 0.35 && x > s[0] + 0.02 && x < s[3] - 0.02 && z > s[2] + 0.02 && z < s[5] - 0.02);
  for (const [name, way] of Object.entries(WAYS)) {
    let m = 0, stuck = null, hit = 0, t = 0; for (const [a, b] of way) {
      const x = X + a, z = Z + b; let best = 1e9, still = 0; key('KeyW', true);
      for (let k = 0; k < 60 * 40; k++) { const p = W.walker().at(), d = Math.hypot(x - p[0], z - p[2]); if (d < 0.35) break; const h = Math.atan2(x - p[0], -(z - p[2])) * 180 / Math.PI; W.walker().setPose(p[0], p[1], p[2], h, -4); W.step(1 / 60); t++; const q = W.walker().at(); m += Math.hypot(q[0] - p[0], q[2] - p[2]); if (inIt(q[0], q[2])) hit++; if (d < best - 0.02) { best = d; still = 0; } else if (++still > 150) { stuck = [a, b, +d.toFixed(2), +(q[0] - X).toFixed(2), +(q[2] - Z).toFixed(2)]; break; } }
      key('KeyW', false); if (stuck) break; }
    W.step(1 / 60); out.push({ name, m: Math.round(m), s: Math.round(t / 60), stuck, hit }); if (stuck) break;
  } return out; }, [WAYS, O]);
ok('from the lifts he walks to the bars, to his desk, into the corner room and to the tables in the east, held by nothing on the way', walks.length === Object.keys(WAYS).length && walks.every(w => !w.stuck), walks.map(w => `${w.name}: ${w.stuck ? 'STOPPED before ' + JSON.stringify(w.stuck) : w.m + ' m in ' + w.s + ' s'}`).join(' · '));
ok('and through nothing that stands there', walks.every(w => !w.hit), walks.map(w => w.hit).join(' '));
const held = await page.evaluate(async O => { const W = window.__world, [X, Y, Z] = O.at, [L, B] = O.size, out = {}, key = (code, d) => document.dispatchEvent(new KeyboardEvent(d ? 'keydown' : 'keyup', { code, key: 'w', bubbles: true }));
  for (const [n, x, z, h] of [['west', 3.0, 11.2, 270], ['north', 24.9, 7.2, 0], ['south', 21.3, 26.0, 180], ['east', 50.8, 18.4, 90]]) { W.footTo(X + x, Z + z, h, -3, Y); W.step(1 / 60); key('KeyW', true); for (let k = 0; k < 60 * 9; k++) W.step(1 / 60); key('KeyW', false); W.step(1 / 60); const p = W.walker().at(), f = W.foot(); out[n] = { x: +(p[0] - X).toFixed(2), z: +(p[2] - Z).toFixed(2), feet: f.feet, in: p[0] > X + 0.1 && p[0] < X + L - 0.1 && p[2] > Z + 0.1 && p[2] < Z + B - 0.1 }; } return out; }, O);
ok('the glass holds him on all four sides, his feet on the floor', Object.values(held).every(q => q.in && Math.abs(q.feet - Y) < 0.02), Object.entries(held).map(([n, q]) => `${n}: ${q.x}, ${q.z}`).join(' · '));

/* ── what he sees, and what it costs ── */
const seen = await page.evaluate(async O => { const W = window.__world, [X, Y, Z] = O.at, out = []; for (const [n, x, z, h, p] of [['his desk', 22.4, 29.4, 120, -6], ['the bars', 5.3, 19.3, 327, -5], ['the passage', 14.5, 23.9, 90, -3], ['the corner room', 4.6, 6.4, 335, -4], ['the east', 44.6, 10.2, 150, -4]]) { W.footTo(X + x, Z + z, h, p, Y); await __stood(260); W.renderOnce(); W.renderOnce(); const i = W.info(); out.push([n, i.calls, i.tris]); } return out; }, O);
ok('a picture from the floor stays within the world\'s ceilings (460 calls, 1.2 million triangles)', seen.every(q => q[1] <= 460 && q[2] <= 1.2e6), seen.map(q => `${q[0]} ${q[1]} calls ${Math.round(q[2] / 1000)}k`).join(' · '));
const hours = await page.evaluate(async O => { const W = window.__world, [X, Y, Z] = O.at, out = []; W.footTo(X + 14.5, Z + 23.9, 90, -3, Y); for (const h of ['sang', 'chieu', 'toi']) { W.setHour(h); await __wait(100); for (let k = 0; k < 260 && W.site('att-office').set().hour !== h; k++) { W.step(1 / 60); await __wait(40); } out.push([h, W.site('att-office').set().hour]); } W.setHour('sang'); return out; }, O);
ok('its light changes with the hour', hours.every(([a, b]) => a === b), hours.map(q => q.join(' → ')).join(' · '));
const live = await page.evaluate(async O => { const W = window.__world, [X, Y, Z] = O.at; W.footTo(X + 4.6, Z + 3.4, 350, -8, Y); await __stood(200); const T = W.traffic(), at = () => T.cars.filter(c => c.x > X - 400 && c.x < X + 500 && c.z < Z - 10 && c.z > Z - 200).map(c => [c.x, c.z]), a = at(); for (let k = 0; k < 60; k++) W.step(1 / 60); const b = at(); return { n: a.length, moved: a.filter((p, i) => b[i] && Math.hypot(p[0] - b[i][0], p[1] - b[i][1]) > 1).length }; }, O).catch(e => ({ n: 0, moved: 0, e: String(e).slice(0, 80) }));
ok('the world goes on under him: cars drive by on the freeway and Imperial Highway', live.moved > 0, `${live.moved} of ${live.n} within sight moved in a second${live.e ? ' ' + live.e : ''}`);

/* ── down, and the days it is not of ── */
const down = await page.evaluate(async O => { const W = window.__world, [X, Y, Z] = O.at; W.footTo(O.stand[0], O.stand[1] - 0.2, 270, -3, Y); await __stood(120); W.renderOnce(); return { xy: W.walker().project(...O.lift), hot: W.walker().hot().find(d => d.id === 'thang-may'), seen: __dots() }; }, O);
await page.mouse.click(down.xy[0], down.xy[1]);
const below = await page.evaluate(async O => { const W = window.__world; for (let k = 0; k < 300; k++) { W.step(1 / 60); await __wait(20); const f = W.foot(); if (f && f.feet < 3) break; } await __stood(300); const f = W.foot(), g = W.site('att-office').set(); return { f, d: Math.hypot(f.x - O.down[0], f.z - O.down[1]), shown: g.group.visible }; }, O);
ok('a touch on the lift takes him down again, before the tower\'s door; the floor is not drawn any more', down.hot && down.hot.shown && down.seen > 12 && below.f && below.f.feet < 0.5 && below.d < 2.5 && !below.shown, `feet ${below.f && below.f.feet.toFixed(2)} m, ${below.d.toFixed(1)} m from the spot`);
const other = await page.evaluate(async O => { const W = window.__world, out = []; for (const d of ['2015-09-01', '2023-02-01', '2019-04-10']) { await W.setWhen(d); W.footTo(O.down[0], O.down[1] + 4.2, 0, -2); for (let k = 0; k < 4; k++) W.step(1 / 60); const q = W.walker().hot().find(h => h.id === 'door:att-office'); out.push([d, W.when(), !!(q && q.shown)]); } return out; }, O);
ok('the way up is there on the days he worked there and on no other', other.every(([d, w, s]) => s === (w >= '2019-03' && w <= '2022-12-31')), other.map(q => `${q[1]}: ${q[2] ? 'there' : 'not there'}`).join(' · '));
ok('no error on the page', !logs.length, logs.slice(0, 3).join(' | ').slice(0, 300));
await browser.close();
console.log(results.every(Boolean) ? `the office: all ${results.length} passed` : `the office: ${results.filter(r => !r).length} of ${results.length} FAILED`); process.exit(results.every(Boolean) ? 0 : 1);
