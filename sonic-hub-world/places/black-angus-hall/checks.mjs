// The waiting hall of Black Angus Steakhouse, Torrance, 28/5/2022, 17:34–17:42. Run from the module's folder after a build: node places/black-angus-hall/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import { launch, open } from '../../tools/lib.mjs';
import * as P from './plan.js';

/* What both clips saw, as they saw it: each thing's heading and height over the level, in degrees, read in the clip laid on a sphere (its own turn and lean taken out), from 17:34 (standing) and from 17:42 (seated). The
   telephone went round him on his arm, 24 cm from the axis he turned about: that is where each reading was taken from. The plan has to give the same angles. */
const AXIS = [[-3.007, 1.57, 4.669], [-1.338, 1.174, 6.525]], ARM = 0.24, D = 180 / Math.PI, { RIDER: A, POSTER: B, BOARD: C, CARD: K, COUNTER: Q, GAP: G, RAIL: R, POSTS: T, TABLE: O, PODIUM: N } = P;
const SEEN = [
  ['the red picture, top left', [A[0], A[3], 0], [39.0, 6.7], [17.6, 9.6]], ['top right', [A[2], A[3], 0], [44.8, 6.0], [24.5, 9.0]], ['bottom left', [A[0], A[1], 0], [39.1, -3.3], [17.6, -0.7]], ['bottom right', [A[2], A[1], 0], [44.9, -4.1], [24.5, -0.1]],
  ['the bill, top left', [B[0], B[3], 0], [32.9, 7.2], [11.8, 9.3]], ['top right', [B[2], B[3], 0], [38.5, 6.8], [17.1, 9.2]], ['bottom right', [B[2], B[1], 0], null, [17.1, 1.0]], ['the blackboard, top left', [C[0], C[3], 0], [25.6, 6.5], [5.3, 8.6]], ['bottom right', [C[2], C[1], 0], null, [10.7, 1.5]],
  ['the green card', [K[0], K[3], 0], [3.3, 11.6], [-11.4, 11.4]], ['the opening\'s corner', [G.x0, G.top, 0], [45.6, 6.3], [25.2, 9.2]], ['the counter\'s foot, right', [Q.x1, 0, Q.z], [35.4, -26.8], [3.8, -14.8]], ['its foot, left', [Q.x0, 0, Q.z], null, [-12.4, -14.2]], ['its top, right', [Q.x1 + Q.over, Q.h - 0.015, Q.z + 0.03], [37.3, -8.1], [5.3, -0.7]],
  ['the way-out sign', P.EXIT, [64.8, 14.6], [38.7, 19.8]], ['the duct\'s mouth', [P.DUCT[0], P.DUCT[2], P.DUCT[1]], [63.9, 23.9], [25.8, 28.0]], ['a spot', P.SPOTS[2], [51.7, 14.3], [25.5, 17.3]], ['the next', P.SPOTS[3], [55.1, 14.6], [27.6, 18.3]], ['a square lamp', P.SQUARES[0], [63.5, 18.0], [33.5, 23.0]],
  ['the stand, near', [N.x0, N.h, N.z0], [51.7, -5.7], [26.3, -1.1]], ['the column at the cap', [P.COLUMNS[0][0], 1.15, P.COLUMNS[0][1]], [89.0, -6.1], [54.3, -0.9]], ['the partitions\' corner', [T.K, R.top, P.SOUTH], [119.0, -4.6], [102.5, 1.0]],
  ['the table, north-east', [O.x1, O.h, O.z0], [111.3, -11.5], [85.2, -10.5]], ['north-west', [O.x0, O.h, O.z0], [114.2, -13.0], [82.4, -17.0]], ['south-west', [O.x0, O.h, O.z1], [122.6, -11.8], [103.7, -15.9]], ['south-east', [O.x1, O.h, O.z1], [119.0, -10.2], [102.6, -9.5]],
  ...[[141.2, 11.2, 9.7], [161.3, 13.9, 12.1], [171.3, 14.6, 12.6], [181.3, 14.9, 12.9]].flatMap(([h, a, b]) => [['the glass\'s head', [h, R.head[1]], [h, a], null], ['its underside', [h, R.head[0]], [h, b], null]]), ...[[143.1, 2.6, 0.8], [161.1, 3.1, 0.8], [185.1, 3.3, 0.6]].flatMap(([h, a, b]) => [['the middle rail', [h, R.mid[1]], [h, a], null], ['its underside', [h, R.mid[0]], [h, b], null]]),
  ...[[158, -7.6], [171, -8.1], [185, -8.6]].map(([h, a]) => ['the cap under the glass', [h, R.top], [h, a], null]), ['the south partition\'s foot', [166.6, 0], [166.6, -34.2], null], ['and further on', [183.6, 0], [183.6, -35.5], null], ['the great post', [T.big, 1.57, P.SOUTH], [139.0, 0.5], null], ['a thin post', [T.thin[1], 1.57, P.SOUTH], [160.4, 0.2], null],
];
const off = [];
for (const [name, at, ...by] of SEEN) by.forEach((s, i) => {
  if (!s) return; const [h, e] = s, a = h / D, X = [AXIS[i][0] + ARM * Math.sin(a), AXIS[i][1], AXIS[i][2] - ARM * Math.cos(a)], p = at.length === 3 ? at : (() => { const k = (P.SOUTH - X[2]) / -Math.cos(a); return [X[0] + k * Math.sin(a), at[1], P.SOUTH]; })();
  const d = [p[0] - X[0], p[1] - X[1], p[2] - X[2]], g = Math.atan2(d[0], -d[2]) * D, u = Math.atan2(d[1], Math.hypot(d[0], d[2])) * D, w = ((g - h + 540) % 360 - 180) * Math.cos(e / D); off.push([name, i ? '17:42' : '17:34', Math.hypot(w, u - e), Math.hypot(...d)]);
});
const cm = off.map(([n, t, a, m]) => [n, t, Math.tan(a / D) * m * 100]).sort((a, b) => b[2] - a[2]), rms = Math.sqrt(cm.reduce((s, q) => s + q[2] ** 2, 0) / cm.length);
console.log(`(${off.length} readings of ${SEEN.length} things; the furthest off: ${cm.slice(0, 5).map(([n, t, c]) => `${n} ${t} ${c.toFixed(0)} cm`).join(', ')})`);

await eatery('black-angus-hall', {
  words: ['A', 'EXIT'],
  dots: { quay: 'Quầy đón khách', tranh: 'Khung tranh lớn', ghe: 'Dãy ghế đỏ', 'quay-bar': 'Quầy bar', 'vao-ban': 'Vào bàn', 'ra-ngoai': 'Lối ra' },
  same: [['what both clips saw, against where the plan puts it, on the average:', rms / 100, 0, 0.11], ['and the furthest off:', cm[0][2] / 100, 0, 0.26], ['the counter is 3 ft 8 in high:', Q.h, 1.118, 0.03], ['the bill is 2 × 3 ft with its frame:', B[3] - B[1], 0.94, 0.03], ['the doors behind the opening are 2 ft 10 in and over:', G.doors[0][1] - G.doors[0][0], 0.88, 0.03], ['a seat\'s cushion is 44 cm high:', 0.44, 0.44, 0.02]],
  moments: [['2022-05-29T07:34', 'chieu'], ['2022-05-29T07:42', 'chieu']],
  walk: {
    from: [P.STAND[0], P.STAND[2]], to: { 'the counter': [-1.6, 2.25], 'the seats': [-0.2, 5.8], 'the west wall': [-3.3, 2.6], 'the way to the table': [2.1, 0.8] }, never: { 'on a seat': [-0.1, 6.6], 'on the table': [0.95, 6.6], 'behind the glass': [-1.5, 7.6], 'through the low partition': [1.9, 4.5] },
    sits: ['ghe-ngoi'],
    stops: [[[-1.6, 1.57, 4.0, 0, 0], 2, Q.z + 0.19, -1], [[-0.9, 1.57, 4.4, 90, 0], 0, 0.41 - 0.19 + 0.1, 1], [[-0.4, 1.57, 4.4, 180, 0], 2, 6.17 - 0.19 + 0.02, 1]],
  },
  stand: { quay: [-1.6, 1.57, 4.0], tranh: [-1.6, 1.57, 3.0], ghe: [-0.6, 1.57, 4.2], 'quay-bar': [-1.2, 1.57, 4.4], 'vao-ban': [0.3, 1.57, 2.6], 'ra-ngoai': [-2.4, 1.57, 4.6] },
  black: { 'IMG_0416-24': 0.42, 'IMG_0416-32': 0.45, 'IMG_0416-48': 0.35, 'IMG_0416-56': 0.35, 'IMG_0416-64': 0.35, 'IMG_0417-04': 0.40, 'IMG_0417-16': 0.35, 'IMG_0417-30': 0.30, 'IMG_0417-42': 0.35, 'IMG_0417-50': 0.40, 'IMG_0417-62': 0.45, 'IMG_0417-72': 0.40, 'IMG_0416-00': 0.35, 'IMG_0416-16': 0.35 },
});

/* ── from the hall to the table, and back ── */
{
  let bad = 0; const ok = (name, cond, extra = '') => { if (!cond) bad++; console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); }, browser = await launch();
  const { page, logs } = await open(browser, { width: 640, height: 400, mobile: false, place: 'black-angus-hall', query: '?at=2022-05-29T07:42', site: true });
  await page.evaluate(() => { const W = window.__world; W.hideIntro(); W.setPose(0.3, 1.52, 0.9, 90, -4); W.step(0.05); }); await page.focus('#scene'); await page.keyboard.down('KeyW'); const early = await page.evaluate(() => { for (let i = 0; i < 12; i++) window.__world.step(0.05); return window.__world.pose()[0]; });
  await page.evaluate(() => { for (let i = 0; i < 60; i++) window.__world.step(0.05); }).catch(() => {}); await page.waitForURL(/black-angus-torrance/, { timeout: 15000 }).catch(() => {}); await page.keyboard.up('KeyW').catch(() => {}); const u = new URL(page.url()); await page.waitForFunction(() => window.__world && window.__world.ready, null, { timeout: 60000 }).catch(() => {});
  const at = await page.evaluate(() => [window.__world.state().hour]).catch(() => []); ok('past the stand and on, he is at his table at 17:59', early < 1.4 && u.pathname === '/places/black-angus-torrance' && u.searchParams.get('at') === '2022-05-29T07:59' && at[0] === 'h1759', `${u.pathname}${u.search} opens on ${at[0]}`);
  const { card } = (await import('../black-angus-torrance/place.js')).default, back = card('ra-ngoai', { hour: 'h1759' }).body.find(r => r[0] === 'a'), there = back && new URL(back[2], 'http://x'); ok('the table\'s way out leads back to the hall at 17:42', !!back && back[3] === 'here' && there.pathname === '/places/black-angus-hall' && there.searchParams.get('at') === '2022-05-29T07:42', back ? back.slice(1, 3).join(' → ') : 'no link');
  ok('no errors on the way', logs.length === 0, logs.slice(0, 3).join(' | ')); await browser.close(); console.log(bad ? `black-angus-hall: ${bad} more FAILED` : 'black-angus-hall: the way to the table and back holds'); if (bad) process.exit(1);
}
