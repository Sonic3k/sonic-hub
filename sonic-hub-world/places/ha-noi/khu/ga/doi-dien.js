/* What faces the station across Lê Duẩn, to either side of Trần Hưng Đạo. Outlines: the map. Manners and heights: the street pictures of September 2014, January 2017 and October 2018. When each came and went: the aerial pictures
   of March 2000, 2002, 2004, October 2008, June and December 2009, February 2010 and June 2012. Guessed: the walls of the old house on the southern corner (only its roof was ever seen), and every side away from the street. */
import { around, house, highOf } from '../nha.js';
import { O, P } from './nen.js';

const pairs = r => { const R = []; for (let i = 0; i < r.length; i += 2) R.push([r[i], r[i + 1]]); return R; };
/** the side of an outline that lies nearest to a point, as house() counts them */
const side = (ring, x, z) => { const R = around(ring); let k = 0, b = 1e9; R.forEach((a, i) => { const e = R[(i + 1) % R.length], d = Math.hypot((a[0] + e[0]) / 2 - x, (a[1] + e[1]) / 2 - z); if (d < b) { b = d; k = i; } }); return k; };
/** stands a pile before a side of an outline: a runs along it from its left end; → how long it is */
const before = (p, ring, k) => { const R = around(ring), a = R[k], b = R[(k + 1) % R.length]; p.at(a[0], a[1], b[0] - a[0], b[1] - a[1]); return Math.hypot(b[0] - a[0], b[1] - a[1]); };
/** a house as it goes up: floors of bare concrete, no walls yet */
const frame = (n, ground, floor) => ({ floors: n, ground, floor, wall: ['concrete', '#b0aba0'], base: ['concrete', '#a6a196'], win: ['plain', '#33363a'], step: 5.0, w: 0.84, h: floor - 0.7, sill: 0.1, deep: 0.6, glow: 0, roof: '#aaa69b' });

/* the corner to the south: an old house in two wings under tiles till 2007; a hoarding; the tower of 2011: glass, its western end round, a slab of ten more floors on it */
const OLD = { floors: 2, ground: 4.3, floor: 3.9, wall: ['plaster', '#e2ca90'], base: ['aged', '#dcc89a'], win: ['louvre', '#6f8778'], step: 3.3, w: 0.4, h: 2.2, sill: 0.7, band: '#e9dcb8', roof: 'clay' };
const TNR = { floors: 6, ground: 5.4, floor: 3.55, wall: ['slabs', '#c8cac6'], base: ['slabs', '#3c4042'], step: 4.4, shops: '#dfe6e4', glass: ['curtain', '#b4d3d8'], band: '#6f7f80', roof: '#a9aaa4' }, SLAB = [2822.2, -133.2, 2803.2, -129.6, 2806.9, -114.6, 2826.8, -124.2];
const tnr = when => (p, ring) => {
  const s = around(SLAB); p.at(0, 0); s.forEach((a, i) => { const b = s[(i + 1) % s.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]), G = highOf(TNR), F = 3.4; p.at(a[0], a[1], b[0] - a[0], b[1] - a[1]); for (let f = 0; f < 10; f++) { p.wear('curtain', '#b4d3d8', { glow: (f * 7 + i * 3) % 5 === 1 ? 0.05 : 0 }).face(0, G + f * F, l, G + (f + 1) * F, 0); p.wear('steel', '#6f7f80').box(-0.1, G + f * F - 0.14, 0, l + 0.1, G + f * F + 0.14, 0.16, 'k'); } p.wear('slabs', '#c8cac6').box(-0.1, G + 34, -0.3, l + 0.1, G + 35.2, 0.16, 'u'); });
  p.at(0, 0).wear('concrete', '#a9aaa4').plate(s, highOf(TNR) + 34.4); p.wear('slabs', '#d6c4ba').turn(2827.4, -127.6, [[1.7, 0], [1.7, highOf(TNR) + 33], [0, highOf(TNR) + 33.2]], 12);
  const k = side(ring, 2809, -132), l = before(p, ring, k); p.wear('slabs', '#e9e8e2').box(-0.1, 4.0, 0, l + 0.1, 5.5, 0.35, 'k'); p.wear('plain', '#ffffff', { glow: 0.5 }); if (when < 2016) for (const f of [0.17, 0.5, 0.83]) p.sign('b_mari', l * f - 4.4, 4.24, 0.37, 8.8); else { p.sign('b_tnr', 0.8, 4.12, 0.37, 11); p.sign('b_mari', l - 13.5, 4.3, 0.37, 8.4); }
  p.wear('washed', '#3b3d3f'); for (let i = 0; i < 5; i++) p.box(l * 0.12, 0, 0, l * 0.36, 0.8 - i * 0.16, 0.6 + i * 0.32, 'k');
};
/* beside it: 23 floors of 2008 to 2010, its lower six between dark piers */
const CAP = { floors: 6, ground: 5.6, floor: 3.9, wall: ['slabs', '#6d7174'], base: ['slabs', '#5a5e61'], win: ['curtain', '#a9c7c6'], step: 5.4, w: 0.76, h: 3.5, sill: 0.2, deep: 0.35, top: { h: 1.4, tone: '#63686b', over: 0.35 }, roof: '#a5a7a4' };
const capital = (p, ring) => {
  const R = around(ring), c = R.reduce((q, v) => [q[0] + v[0] / R.length, q[1] + v[1] / R.length], [0, 0]), S = R.map(v => [c[0] + (v[0] - c[0]) * 0.78, c[1] + (v[1] - c[1]) * 0.8]), G = highOf(CAP), F = 3.45, n = 17;
  S.forEach((a, i) => { const b = S[(i + 1) % S.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]); p.at(a[0], a[1], b[0] - a[0], b[1] - a[1]); for (let f = 0; f < n; f++) p.wear('curtain', '#b9d8da', { glow: (f * 5 + i * 3) % 4 === 1 ? 0.05 : 0 }).face(0, G + f * F, l, G + (f + 1) * F, 0); p.wear('steel', '#7d8b8d'); for (let f = 0; f <= n; f += 2) p.box(0, G + f * F - 0.1, 0, l, G + f * F + 0.1, 0.12, 'klr'); for (const x of [0, l]) p.box(x - 0.35, G, -0.3, x + 0.35, G + n * F + 1.5, 0.3, 'u'); });
  p.at(0, 0).wear('concrete', '#a5a7a4').plate(S, G + n * F + 0.2); const k = side(ring, 2842, -134.5), l = before(p, ring, k); p.wear('plain', '#ffffff', { glow: 0.6 }).sign('b_capital', l / 2 - 5.4, G - 0.2, 0.75, 10.8); p.wear('steel', '#8d979c').box(l * 0.34, 7.0, 0, l * 0.66, 7.2, 3.6, ''); p.wear('washed', '#4a4d4f'); for (let i = 0; i < 6; i++) p.box(l * 0.36, 0, 0, l * 0.64, 1.0 - i * 0.16, 0.8 + i * 0.34, 'k');
};
/* the bank behind the northern corner: a white block with a portal, green glass between white corners over it, a ring on its roof; it stood by March 2000 */
const BANK = { floors: 4, ground: 4.8, floor: 3.4, wall: ['slabs', '#eeeeea'], base: ['slabs', '#d8d5cb'], win: ['glass', '#6fa08c'], step: 5.2, w: 0.24, h: 1.5, sill: 1.1, top: { h: 0.7, tone: '#e6e6e0', over: 0.25 }, roof: '#b9b8b2' };
const bank = when => (p, ring) => {
  const R = around(ring), c = R.reduce((q, v) => [q[0] + v[0] / R.length, q[1] + v[1] / R.length], [0, 0]), S = R.map(v => [c[0] + (v[0] - c[0]) * 0.86, c[1] + (v[1] - c[1]) * 0.86]), G = highOf(BANK), F = 3.35, n = 11;
  S.forEach((a, i) => { const b = S[(i + 1) % S.length], l = Math.hypot(b[0] - a[0], b[1] - a[1]); p.at(a[0], a[1], b[0] - a[0], b[1] - a[1]); for (let f = 0; f < n; f++) p.wear('curtain', '#93d2b6', { glow: (f * 3 + i * 5) % 4 === 1 ? 0.05 : 0 }).face(2.2, G + f * F, l - 2.2, G + (f + 1) * F, -0.3); p.wear('slabs', '#efefeb'); for (const [x0, x1] of [[0, 2.2], [l - 2.2, l]]) p.box(x0, G, -0.5, x1, G + n * F, 0, 'u'); p.box(0, G + n * F, -0.6, l, G + n * F + 1.3, 0.2, 'u'); });
  p.at(0, 0).wear('concrete', '#b9b8b2').plate(S, G + n * F + 0.3); p.wear('slabs', '#e9e9e4').turn(c[0], c[1], [[6.6, G + n * F], [6.6, G + n * F + 2.4], [7.1, G + n * F + 2.4], [7.1, G + n * F + 2.9], [0, G + n * F + 3]], 20);
  const k = side(ring, 2816, -171), l = before(p, ring, k); p.wear('slabs', '#f1f1ec').box(l * 0.22, 5.6, 0, l * 0.78, 12.6, 1.6, '').box(l * 0.3, 12.6, 0, l * 0.7, 13.6, 1.6, 'u'); p.wear('slabs', '#ddd2bb'); for (const f of [0.3, 0.7]) p.box(l * f - 0.55, 0, 0.5, l * f + 0.55, 5.6, 1.6, 'tk'); p.wear('curtain', '#bcd6d2', { sky: 0.6, glow: 0.12 }).face(l * 0.3 + 0.6, 0, l * 0.7 - 0.6, 5.5, 0.3); p.wear('plain', '#ffffff', { glow: 0.5 }).sign(when < 2008.3 ? 'b_vietin' : 'b_viet2', l / 2 - 5.6, 8.6, 1.63, 11.2);
  // a booth for its machines; its low wall toward the street
  if (when >= 2008.3) p.wear('slabs', '#e9ebea').box(-0.9, 0, 6.2, 3.0, 2.9, 8.6, '').wear('plain', '#2f6fae').box(-0.95, 2.3, 8.6, 3.05, 2.9, 8.68, '').wear('curtain', '#cfe2ee', { glow: 0.35 }).face(-0.6, 0.1, 2.7, 2.2, 8.63);
  p.wear('washed', '#cfcbc0').box(-1.5, 0, 6.6, l * 0.52, 1.5, 6.9, '').box(l * 0.78, 0, 6.6, l + 1, 1.5, 6.9, ''); p.wear('rails', '#8c9498').face(l * 0.52, 0, l * 0.78, 1.5, 6.75).face(l * 0.52, 0, l * 0.78, 1.5, 6.75, true);
};
/* the northern corner: three storeys, a balcony all round, half of it shut in with green sheets, eating places below */
const CORNER = { floors: 3, ground: 4.6, floor: 3.8, wall: ['plaster', '#e8dec0'], base: ['plaster', '#d3c8ab'], win: ['louvre', '#6b8a7b'], step: 3.6, w: 0.42, h: 2.4, sill: 0.3, band: '#e4dabd', top: { h: 1.05, tone: '#ddd2b4', over: 0.3 }, roof: '#a39c8c' };
const corner = when => (p, ring) => {
  const R = around(ring), W = [side(ring, 2792.5, -160.8), side(ring, 2778.5, -158.7), side(ring, 2774.8, -160), side(ring, 2772.7, -162.2), side(ring, 2768.6, -170.4)]; W.forEach((k, q) => {
    const l = before(p, ring, k); p.wear('concrete', '#d8d2c0').box(-0.3, 4.4, 0, l + 0.3, 4.6, 1.0, ''); if (l > 4) for (let i = 0, a = 0.2; a < l - 2.5; i++, a += 3.6) {
      const shut = (i * 5 + q * 3) % 4 < (when < 2001 ? 1 : 2), a1 = Math.min(l - 0.1, a + 3.4); if (shut) p.wear('sheet', '#5a8a76').box(a, 4.6, 0, a1, 7.3, 0.98, 'k').wear('window', '#c9d2cf').face(a + 1.1, 5.5, a + 2.1, 6.5, 1.0); else p.wear('rails', '#5c6f66').face(a, 4.6, a1, 5.55, 0.95).face(a, 4.6, a1, 5.55, 0.95, true);
      p.wear('concrete', '#e2d9bf').box(a + 0.7, 11.2, 0, a + 2.9, 11.3, 0.6, 'k'); p.wear('sheet', ['#b04a3c', '#3f6c9c', '#c9a53f', '#4a7f58'][(i + q) % 4]).box(a + 0.1, 3.3, 0, a1 - 0.1, 4.2, 0.2, 'k'); }
  });
  // the blind end toward the bank: stained yellow, small windows as each household cut them
  { const l = before(p, ring, side(ring, 2803, -168)); p.wear('aged', '#e2bd7c').box(-0.1, 3.4, 0, l + 0.1, 13.2, 0.06, 'k').wear('plaster', '#e6e4dc').box(-0.1, 0, 0, l + 0.1, 4.4, 0.08, 'k'); for (const [a, b, w, h] of [[1.6, 6.2, 0.7, 1.1], [3.6, 9.8, 0.5, 0.8], [5.4, 5.9, 0.8, 1.2], [6.6, 9.4, 0.9, 1.5], [8.3, 6.4, 0.7, 1.3], [2.2, 10.2, 0.6, 0.6]]) if (a + w < l) p.wear('window', '#8c9a98').face(a, b, a + w, b + h, 0.09); }
  p.at(0, 0); const c = R.reduce((q, v) => [q[0] + v[0] / R.length, q[1] + v[1] / R.length], [0, 0]); p.at(c[0] + 6, c[1] + 2, 0.98, -0.2).wear('steel', '#a9b0b3').turn(0, 0, [[0.6, 12.6], [0.6, 14.1], [0, 14.3]], 10).wear('sheet', '#6d8f86').box(-9, 12.4, -2, -4, 14.6, 1.6, 'u');
};
/* 141 Lê Duẩn, twelve floors; it stood by November 2002, not in March 2000 */
const FLATS = { floors: 12, ground: 4.6, floor: 3.35, wall: ['plaster', '#ead9b6'], base: ['slabs', '#a48f78'], win: ['window', '#e4e8e4'], step: 3.7, w: 0.5, h: 1.7, band: '#f1e7ce', shops: '#c9d3cf', top: { h: 1.0, tone: '#e4d8bc', over: 0.4 }, roof: '#b9694c' };

/** id, outline, where, manner, from, to, more */
const LIST = [
  ['cu1', 'cu1', [2820, -128], OLD, 0, 2007.6], ['cu2', 'cu2', [2800, -115], OLD, 0, 2007.6],
  ['capital-1', 'capital', [2852, -108], frame(7, 5.6, 3.8), 2008.1, 2008.7], ['capital-2', 'capital', [2852, -108], frame(16, 5.6, 3.6), 2008.7, 2009.3], ['capital-3', 'capital', [2852, -108], frame(23, 5.6, 3.6), 2009.3, 2009.9], ['capital', 'capital', [2852, -108], CAP, 2009.9, 9999, () => capital],
  ['tnr-1', 'tnr', [2809, -124], frame(6, 5.4, 3.55), 2010.5, 2011.6], ['tnr', 'tnr', [2809, -124], TNR, 2011.6, 2016, tnr], ['tnr-4', 'tnr', [2809, -124], TNR, 2016, 9999, tnr],
  ['vietin', 'vietin', [2813, -181], BANK, 1998.9, 2008.3, bank], ['vietin-2', 'vietin', [2813, -181], BANK, 2008.3, 9999, bank], ['goc', 'goc', [2784, -168], CORNER, 0, 2001, corner], ['goc-2', 'goc', [2784, -168], CORNER, 2001, 9999, corner], ['ld141', 'ld141', [2852, -60], FLATS, 2001.6, 9999],
];
const HIGH = { tnr: 58, capital: 85, vietin: 53 }, on = when => LIST.filter(l => when >= l[4] && when < l[5]);
/** the hoarding of 2007 to 2011 round the two lots */
const FENCE = when => (when < 2007.6 || when >= 2011.6 ? null : when < 2009.9 ? [2803.4, -99.4, 2790.4, -125.6, 2791.6, -129.9, 2852.4, -139.9] : [2803.4, -99.4, 2790.4, -125.6, 2791.6, -129.9, 2826.4, -135.7, 2829.6, -128]);
function hoarding(S, when) { const p = S.pile(), F = pairs(FENCE(when)); for (let i = 0; i + 1 < F.length; i++) { const a = F[i], b = F[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]); p.at(b[0], b[1], a[0] - b[0], a[1] - b[1]); p.wear('sheet', '#4c7ea6').box(0, 0.1, -0.03, l, 2.4, 0.03, '').wear('steel', '#c9ccc9').box(0, 2.4, -0.05, l, 2.5, 0.05, 'k'); for (let q = 0; q <= l; q += 3) p.box(q - 0.04, 0, -0.1, q + 0.04, 2.45, -0.02, 'k'); } return S.mesh(p, 'hoarding'); }
/** the bank's yard toward Trần Hưng Đạo; the walks before both corners, where the map's lots have a wall and small houses */
const YARDS = [[2803.6, -173.5, 2805.6, -160.6, 2831.2, -166.2, 2828.6, -176], [2777, -127, 2775.7, -136.6, 2851.7, -147.2, 2853.4, -137], [2774.6, -158.8, 2777.4, -150.2, 2807, -157.4, 2804.4, -163.4]];
/** what the city leaves free for them, the lots in between included */
export const plots = (D, when) => [...new Set([...on(when).map(l => l[1]), ...(when < 1998.9 ? [] : ['vietin']), 'capital', 'tnr', 'cu1', 'cu2'])].map(k => D.lot[k]).filter(Boolean).concat(YARDS);
export const masses = (D, when) => on(when).map(([, k, , m]) => [HIGH[k] && m.glass || m === CAP || m === BANK ? HIGH[k] : highOf(m), D.nha[k]]);
/** where one cannot walk */
export const netOf = (D, when) => [...on(when).map(l => [0, 0.15, [...D.nha[l[1]], D.nha[l[1]][0], D.nha[l[1]][1]]]), ...(FENCE(when) ? [[0, 0.15, FENCE(when)]] : [])];
export const PARTS = [
  ...LIST.map(([id, key, at, m, from, to, more]) => ({ id: 'dd-' + id, at, far: HIGH[key] ? 1100 : key === 'ld141' ? 800 : 420, from, to, make: o => { const p = o.S.pile(); house(p, o.D.nha[key], m); if (more) more(o.when)(p, o.D.nha[key]); return o.S.mesh(p, id); } })),
  ...[[2007.6, 2009.9], [2009.9, 2011.6]].map(([from, to]) => ({ id: 'dd-rao-' + from, at: P(-6, 46), far: 300, from, to, make: o => hoarding(o.S, o.when) })),
];
export const AT = O;
