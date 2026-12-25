/* The hotel at the corner of Lê Duẩn and Trần Nhân Tông, opened in 1998: a slab of fifteen floors of rooms, every room with a bay window, over a lobby whose upper part, white and without a window, stands forward on round
   columns; east of it the deck of its pool and the decks for cars. Its outlines: pictures from the air of 19/6/2012 and 13/1/2013, which look at it from two sides; what it looks like: street pictures of January 2017 and October
   2018. It bore its first name until the end of 2018 (both show it). Guessed: its back, the lobby's inside, whose flags they are. */
import { alake, rect, at, dice } from './pho.js';
const W = '#ebe9e3', WARM = '#dcd9d0', T = { s0: 13, s1: 79, q0: -54, q1: -31, y0: 12.4, f: 3.0, n: 15 }, TOP = T.y0 + T.f * T.n;
export const PLOT = rect(12, -64, 95.4, -13.6), HOTEL = at(48, -30);
export const masses = () => [[TOP, rect(T.s0, T.q0, T.s1, T.q1)], [11, rect(36, -31, 73, -14)], [13, rect(79, -62, 95, -27)]];
export const net = () => [[1, 0, rect(12.6, -54.4, 84, -28.4)], [1, 0, rect(84, -62, 95.2, -26.6)], [1, 0, rect(29.4, -11.4, 47.6, -8.5)], [1, 0, rect(56.4, -10.4, 77.2, -7.5)], ...[38, 46.4, 54.8, 63.2, 71.6].map(s => [0, 0.55, [...at(s, -15.6), ...at(s + 0.01, -15.6)]])];
export function hotel(S) {
  const p = alake(S.pile()), k = 16, w = (T.s1 - T.s0) / k;
  // the slab: its two long sides are all bays, its ends plain but for one row of windows
  p.wear('plaster', W).box(T.s0, 0, T.q0, T.s1, TOP + 0.6, T.q1, 'ut');
  for (let i = 0; i < k; i++) for (let f = 0; f < T.n; f++) {
    const a = T.s0 + (i + 0.5) * w, y = T.y0 + f * T.f, lit = dice(i, f) < 0.34 ? 0.2 : 0, o = 1.62, n = 1.16, d0 = T.q1, d1 = T.q1 + 0.78, ring = [[a - o, d0], [a - n, d1], [a + n, d1], [a + o, d0]];
    const band = (b0, b1) => { for (let q = 0; q < 3; q++) p.quad([ring[q][0], b0, ring[q][1]], [ring[q + 1][0], b0, ring[q + 1][1]], [ring[q + 1][0], b1, ring[q + 1][1]], [ring[q][0], b1, ring[q][1]]); }, lid = (b, under) => (under ? p.quad([ring[0][0], b, d0], [ring[3][0], b, d0], [ring[2][0], b, d1], [ring[1][0], b, d1]) : p.quad([ring[1][0], b, d1], [ring[2][0], b, d1], [ring[3][0], b, d0], [ring[0][0], b, d0]));
    p.wear('plaster', W); band(y + 0.12, y + 0.95); band(y + 2.32, y + 2.62); lid(y + 2.62); p.shade(0.5, 0.25); lid(y + 0.12, true); p.wear('curtain', '#e9ecec', { glow: lit, ou: dice(f, i) }); band(y + 0.95, y + 2.32);
    p.wear('curtain', '#dfe4e4', { glow: dice(f, i, 3) < 0.3 ? 0.18 : 0 }).face(a - 1.3, y + 0.95, a + 1.3, y + 2.32, T.q0 - 0.02, true);
  }
  const end = (x, sg, y0, y1, qa, qb) => (sg < 0 ? p.quad([x, y0, qa], [x, y0, qb], [x, y1, qb], [x, y1, qa]) : p.quad([x, y0, qb], [x, y0, qa], [x, y1, qa], [x, y1, qb]));
  for (const [x, sg, qa] of [[T.s0, -1, -43.6], [T.s1, 1, -44.6]]) for (let f = -3; f < T.n; f++) { const y = T.y0 + f * T.f, e = x + sg * 0.03; p.wear('steel', '#cfccc4'); end(e, sg, y - 0.04, y + 0.03, T.q0, T.q1); p.wear('glass', '#ffffff', { glow: dice(f, x) < 0.3 ? 0.12 : 0 }); end(e, sg, y + 1.0, y + 2.25, qa, qa + 6.4); p.wear('plaster', WARM).box(Math.min(x, x + sg * 0.16), y + 0.86, qa - 0.1, Math.max(x, x + sg * 0.16), y + 1.0, qa + 6.5, ''); }
  p.wear('plaster', WARM).box(T.s0 - 1, TOP + 0.6, T.q0 - 1, T.s1 + 1, TOP + 1.7, T.q1 + 1.1, '').wear('plaster', W).box(30, TOP + 1.7, -50, 62, TOP + 5.2, -38).wear('steel', '#9aa0a2'); for (const s of [22, 26, 66, 70]) p.box(s - 1, TOP + 1.7, -46, s + 1, TOP + 3.1, -43);
  // the lobby's upper part: four white fields with a groove between them, on five columns; behind them dark glass
  const F = [36, 45.4, 54.8, 64.2, 73]; p.wear('plaster', '#f1efea'); for (let i = 0; i < 4; i++) p.box(F[i] + (i ? 0.28 : 0), 5.0, -31, F[i + 1] - (i < 3 ? 0.28 : 0), 11.4, -14, 'uk'); p.wear('concrete', '#a9a69e').box(36.4, 4.9, -31, 72.6, 11.0, -14.7, 'uk').shade(0.42, 0.12).flat(36, -31, 73, -14, 4.9, true).shade(1).wear('concrete', '#c4c1b9').box(36.6, 4.45, -30.5, 72.4, 4.9, -14.9, 't');
  p.wear('plain', '#fff3d4', { glow: 0.7 }); for (let s = 39; s < 72; s += 3.2) for (const q of [-17.5, -21.5, -25.5]) p.box(s - 0.14, 4.41, q - 0.14, s + 0.14, 4.46, q + 0.14, 't');
  p.wear('plaster', '#dedbd2'); for (const s of [38, 46.4, 54.8, 63.2, 71.6]) for (const q of [-15.6, -23]) p.turn(s, q, [[0.52, 0], [0.52, 4.5]], 14); p.wear('glass', '#cfd6d6', { sky: 0.55, sun: 0.2, glow: 0.22, room: 0.3 }).face(33, 0.12, 78, 4.45, -28.6).wear('steel', '#6d6f70'); for (let s = 33; s <= 78; s += 2.5) p.box(s - 0.04, 0.12, -28.6, s + 0.04, 4.45, -28.5, 'kut'); p.wear('terrazzo', '#d8d2c4', { sky: 0.6 }).box(33, 0, -29, 78, 0.14, -25.4, 'u');
  p.wear('plaster', W).box(24, 0, -31, 33, 5.2, -29.6, 'uk').box(17, 0, -31, 24, 4.2, -30.4, 'uk').wear('plain', '#ffffff', { glow: 0.3 }).sign('nikko', 36.9, 8.6, -13.96, 5.6);
  // the wing by the pool, the decks for cars
  p.wear('plaster', W).box(73, 4.9, -44, 84, 13.6, -28, 'k').box(78, 0, -44, 84, 4.9, -28.6, 'kt').wear('glass', '#ffffff').face(73.6, 9.4, 83.4, 10.5, -27.97).wear('plaster', '#e4e1d8').box(79, 0, -62, 85, 7.6, -44, 'u'); p.wear('plain', '#54575a', { sky: 0.4, sun: 0.1 }).box(85.6, 0, -61, 94.4, 12.6, -27.6, 'ut');
  for (let f = 0; f < 5; f++) p.wear('plaster', '#f0eee8').box(84.6, 2.7 + f * 2.8, -62, 95, 3.95 + f * 2.8, -26.6, f < 4 ? '' : 'u'); p.wear('plaster', '#e2dfd6'); for (const s of [84.9, 89.8, 94.7]) p.box(s - 0.3, 0, -27.2, s + 0.3, 14, -26.7, 'ut');
  // before it: hedges in troughs of dark stone, ten poles with the guests' flags
  for (const [a, b, c, d] of [[29.5, -11.3, 47.5, -8.6], [56.5, -10.3, 77, -7.6], [15, -24, 27, -22.6]]) { p.wear('slabs', '#55585a').box(a, 0, b, c, 0.55, d, 'u').wear('hedge', '#cfe0a8').box(a + 0.2, 0.55, b + 0.2, c - 0.2, 1.12, d - 0.2, 'u'); }
  const C = [['#cf1f18'], ['#f4f2ea', '#cf1f18'], ['#1f3f8f', '#f4f2ea', '#c8261e'], ['#c8261e', '#e8b93a', '#22211e'], ['#2f8f55', '#f4f2ea', '#e08a2a'], ['#f4f2ea', '#2f5fa8'], ['#e3bc3b', '#2f5fa8'], ['#c8261e', '#f4f2ea'], ['#3f8fc4', '#e3bc3b'], ['#cf1f18', '#2f5fa8', '#f4f2ea']];
  for (let i = 0; i < 10; i++) { const s = 57.6 + i * 2.05, q = -7.0, h = 8.2, n = C[i].length; p.wear('steel', '#d2d4d2').turn(s, q, [[0.05, 0], [0.03, h]], 6); for (let j = 0; j < n; j++) for (let e = 0; e < 3; e++) { const x = v => s + 0.04 + 1.35 * v, z = v => q + Math.sin(v * 4.2 + i) * 0.12 * v, y = v => h - 0.1 - v * 0.62; p.wear('cloth', C[i][j]); const a = e / 3, b = (e + 1) / 3, y0 = 0.9 * j / n, y1 = 0.9 * (j + 1) / n; p.quad([x(a), y(a) - y1, z(a)], [x(b), y(b) - y1, z(b)], [x(b), y(b) - y0, z(b)], [x(a), y(a) - y0, z(a)]).quad([x(b), y(b) - y1, z(b)], [x(a), y(a) - y1, z(a)], [x(a), y(a) - y0, z(a)], [x(b), y(b) - y0, z(b)]); } }
  return S.mesh(p, 'the hotel');
}
