/* The gates and fences of Thống Nhất park.

   The main gate on Trần Nhân Tông: a slab of concrete 28.4 m long, thin at its rims, on two broad piers and four upright leaves between them, 4.2 m from one to the next. Its measures were taken off street pictures of
   January 2017, October 2018 and June 2019, the front laid straight from several of them, with the pictures from the air of 2002 to 2013 beside them: some 0.7 m one way or the other. Little bulbs run along the slab, the piers and
   the leaves. The name on it: Lê-nin's until 2003, Thống Nhất's from then on; what else stood up there, and when: HOLIDAYS. The wall beside it: blocks of cement like hoppers, on a foot of brick. Everywhere else the park had a fence of iron bars between white pillars. */
export const A = [0.366, 0.9306], E = [0.9306, -0.366], FOUNT = [460.7 + 3000, 577.2], GATE = [3400.93, 428.81];
export const ax = (s, q) => [FOUNT[0] + A[0] * s + E[0] * q, FOUNT[1] + A[1] * s + E[1] * q];

/** a flag on its pole at (a, d), from b0 up; the cloth hangs in three folds */
export function flag(p, a, d, b0, h, w = 1.5) { p.wear('steel', '#c9c9c4').turn(a, d, [[0.045, b0], [0.03, b0 + h]], 6).wear('steel', '#d9a520').turn(a, d, [[0.06, b0 + h], [0.06, b0 + h + 0.1], [0, b0 + h + 0.14]], 6); const n = 6, q = i => [a + 0.05 + w * i / n, d + Math.sin(i * 1.15) * 0.11 * i / n], t = h * 0.0 + w * 0.66, y = i => b0 + h - 0.06 - 0.05 * i / n * w; const [x0, y0, x1, y1] = p.star || [0, 0, 1, 1]; for (let i = 0; i < n; i++) { const [a0, d0] = q(i), [a1, d1] = q(i + 1); p.wear('cloth', '#cf1f18'); p.quad([a0, y(i) - t, d0], [a1, y(i + 1) - t, d1], [a1, y(i + 1), d1], [a0, y(i), d0]).quad([a1, y(i + 1) - t, d1], [a0, y(i) - t, d0], [a0, y(i), d0], [a1, y(i + 1), d1]); } const c = a + 0.05 + w / 2, r = t * 0.3, m = b0 + h - 0.09 - t / 2, D = d + Math.sin(3 * 1.15) * 0.055; p.wear('plain', '#f4dc2a'); for (const s of [1, -1]) for (let k = 0; k < 5; k++) { const e = i => { const g = i * Math.PI / 5, R = i % 2 ? r * 0.4 : r; return [c + Math.sin(g) * R * s, m + Math.cos(g) * R, D + 0.02 * s + (Math.sin(g) * R * s) * 0.12]; }; p.quad([c, m, D + 0.02 * s], e(2 * k + 1), e(2 * k), e(2 * k + 9)); } return p; }

/** the piers and the leaves: the middle of each along the gate, half its width */
export const PIERS = [[-11.35, 1.15], [-6.25, 0.31], [-2.1, 0.31], [2.1, 0.31], [6.25, 0.31], [11.35, 1.15]];
const STONE = '#cfc6b5', CORE = '#a99f90', DARK = '#8b8172', BULB = '#fff0cf';
/** the frame letters stand on */
const frame = (p, w, h) => { p.wear('steel', '#6e6a62').box(-w / 2, 9.98, 0.74, w / 2, 10.03, 0.8).box(-w / 2, 9.86 + h - 0.35, 0.74, w / 2, 9.86 + h - 0.3, 0.8); for (let a = -w / 2 + 0.5; a < w / 2; a += 2.3) p.pipe([[a, 9.7, 0.6], [a, 9.86 + h - 0.1, 0.76]], 0.025, 4).pipe([[a, 9.86 + h - 0.4, 0.74], [a, 9.7, -0.5]], 0.02, 4); };
export function mainGate(S, when) {
  const p = S.pile().facing(GATE[0], GATE[1], -A[0], -A[1]), bulb = (a, b, d) => p.box(a - 0.035, b - 0.035, d, a + 0.035, b + 0.035, d + 0.05, 'uk');
  // the piers: a core, laths of brown clay on the side one walks along, before it a leaf of stone that spreads toward its foot
  for (const g of [-1, 1]) {
    const x = a => g * a, box = (a0, b0, d0, a1, b1, d1, not) => p.box(Math.min(x(a0), x(a1)), b0, d0, Math.max(x(a0), x(a1)), b1, d1, not); p.wear('washed', CORE); box(10.2, 0, -2.5, 12.45, 8.55, 0, 'ut');
    p.wear('slats', '#8f6344', { wide: 0.9 }); { const a = x(10.17), q = [[a, 0.45, -2.3], [a, 0.45, -0.2], [a, 7.9, -0.2], [a, 7.9, -2.3]]; p.quad(...(g < 0 ? q.slice().reverse() : q)); }
    const F = [[10.6, 0], [12.95, 0], [12.3, 7.55], [10.6, 7.55]].map(([a, b]) => [x(a), b]), f = g < 0 ? F.slice().reverse() : F; p.wear('washed', STONE).quad(...f.map(([a, b]) => [a, b, 0.36])); for (let k = 0; k < 4; k++) { const [u, v] = [f[k], f[(k + 1) % 4]]; if (u[1] || v[1]) p.quad([v[0], v[1], 0.36], [u[0], u[1], 0.36], [u[0], u[1], 0], [v[0], v[1], 0]); }
    p.wear('steel', '#8d8576'); for (let b = 1.05; b < 7.4; b += 1.05) box(10.6, b, 0.36, 12.95 - 0.65 * b / 7.55, b + 0.022, 0.366, 'utlr'); p.wear('concrete', '#8f8778'); box(10.1, 0, -2.6, 12.6, 0.3, 0.02);
    p.wear('plain', BULB, { glow: 0.75 }); for (let b = 0.45; b < 7.5; b += 0.3) { bulb(x(12.95 - 0.65 * b / 7.55 - 0.05), b, 0.36); bulb(x(10.65), b, 0.36); }
  }
  p.wear('steel', '#2a251d').box(-12.5, 0.9, 0.36, -11, 1.5, 0.4).wear('steel', '#c9a24a').box(-12.42, 0.96, 0.4, -11.08, 1.44, 0.408, 'ut').wear('steel', '#2a251d').box(-12.38, 1, 0.408, -11.12, 1.4, 0.412, 'ut');
  // the leaves
  for (const [m, h] of PIERS.slice(1, 5)) {
    p.wear('washed', STONE).box(m - h, 0, -2.4, m + h, 7.72, 0, 'u').wear('washed', DARK).shade(0.7, 0.6).box(m - 0.21, 7.72, -2.05, m + 0.21, 8.58, -0.3, 'ut').wear('concrete', '#8f8778').shade(1).box(m - h - 0.05, 0, -2.46, m + h + 0.05, 0.28, 0.05);
    p.wear('washed', '#7f5a4b').box(m - h - 0.035, 6.7, -1.0, m + h + 0.035, 7.6, 0.03, ''); p.wear('steel', '#8d8576'); for (let b = 1.05; b < 6.6; b += 1.05) p.box(m - h - 0.005, b, -2.405, m + h + 0.005, b + 0.022, 0.006, 'ut');
    p.wear('plain', BULB, { glow: 0.75 }); for (let b = 0.45; b < 6.6; b += 0.3) { bulb(m - h + 0.04, b, 0); bulb(m + h - 0.04, b, 0); }
  }
  // the slab: a rim twenty centimetres high, from it the underside falls inward to where it rests
  { const R = 14.2, F = 1.28, B = -3.75, r = 12.55, f = 0.12, b = -2.6, H = 8.55, T = 9.72, E = 9.5; p.wear('concrete', '#d6cfbf').box(-R, E, B, R, T, F, 'u').wear('concrete', '#b1a898', { sky: 0.62, sun: 0.5 }).flat(-r, b, r, f, H, true).quad([-R, E, F], [-r, H, f], [r, H, f], [R, E, F]).quad([R, E, B], [r, H, b], [-r, H, b], [-R, E, B]).quad([-R, E, B], [-r, H, b], [-r, H, f], [-R, E, F]).quad([R, E, F], [r, H, f], [r, H, b], [R, E, B]);
    p.wear('steel', '#3b3831'); for (const a of [-8.3, -4.2, 0, 4.2, 8.3]) p.box(a - 0.3, H - 0.07, -0.75, a + 0.3, H, -0.4, 't'); p.wear('plain', '#ffe9bd', { glow: 1 }); for (const a of [-8.3, -4.2, 0, 4.2, 8.3]) p.flat(a - 0.24, -0.7, a + 0.24, -0.45, H - 0.075, true);
    p.wear('plain', BULB, { glow: 0.75 }); for (let a = -R + 0.1; a < R; a += 0.28) { bulb(a, T - 0.03, F); bulb(a, E + 0.03, F); } for (let d = B + 0.2; d < F; d += 0.32) for (const g of [-1, 1]) p.box(Math.min(g * R, g * (R + 0.05)), T - 0.07, d - 0.035, Math.max(g * R, g * (R + 0.05)), T, d + 0.035, 'u'); }
  // the name on it
  if (when < 2014) {
    const name = when < 2003.2 ? 'cvln' : 'cvtn', r = S.signs[name][4], w = name === 'cvln' ? 14.6 : 19.8; p.wear('plain', '#ffffff', { glow: 0.35 }).sign(name, -w / 2, 9.86, 0.85, w); frame(p, w, w / r);
  }
  // low iron rails between the leaves, a gap in each to walk through; white bowls of flowers before them; the hut of those who sell the tickets
  for (const [a0, a1] of [[-10.1, -8.2], [-5.9, -3.9], [-1.7, 0.2], [3.9, 5.9], [8.2, 10.1]]) p.wear('rails', '#33403a').pane(a0, 0, a1, 1.3, -2.2).wear('steel', '#33403a').box(a0, 0, -2.23, a0 + 0.06, 1.36, -2.17, 'u').box(a1 - 0.06, 0, -2.23, a1, 1.36, -2.17, 'u');
  for (const [a, k] of [[-8.2, 1], [-4.2, 0], [4.2, 0], [8.2, 1]]) p.wear('washed', '#e9e5da').turn(a, 2.4, [[0.44, 0], [0.44, 0.1], [0.22, 0.2], [0.19, 0.44], [0.36, 0.54], [0.78, 0.8], [0.88, 0.96], [0.82, 0.98]], 16).wear('hoa', k ? '#e8b93a' : '#d8574a').turn(a, 2.4, [[0.82, 0.94], [0.62, 1.1], [0.3, 1.2], [0, 1.23]], 12);
  p.wear('plaster', '#ded3b2').box(4.6, 0, -6.4, 6.8, 2.5, -4.4).wear('concrete', '#e3ddd0').box(4.3, 2.5, -6.7, 7.1, 2.64, -4.1, '').wear('window', '#ffffff', { glow: 0.3 }).face(5, 0.95, 6.4, 2.05, -4.39).wear('plain', '#ffffff').sign('soatve', 5.2, 2.12, -4.38, 1.0).sign('ve', -12.7, 1.75, 0.37, 1.7).sign('noiquy', 10.8, 1.3, 0.37, 1.5);
  return S.mesh(p, 'the main gate');
}
/* What comes and goes with the days: [name, when it is there, how it is made]. On 26/9/2014 the slab stood bare; in January 2017 it had letters for the Party's day and for Tết, on 10/2018 a red board and between the leaves
   the five-coloured flags of a village feast, in June 2019 the blue board. That the letters of the name stood there every day until 2014, and that the blue board came with 2018, is guessed. */
export const TET = when => when % 1 > 0.035 && when % 1 < 0.15;
const T = when => when % 1, OCT = when => T(when) > 0.755 && T(when) < 0.795, festive = when => TET(when) || OCT(when) || T(when) > 0.318 && T(when) < 0.352 || T(when) > 0.655 && T(when) < 0.685, face = S => S.pile().facing(GATE[0], GATE[1], -A[0], -A[1]);
function flags(S, lines) {
  const p = face(S); for (const a of [-2.9, 3.0]) flag(p, a, -1.6, 9.7, 4.6, 2.3);
  const C = ['#c8261e', '#e3b52b', '#3fae5a', '#c8261e', '#d97fa0', '#2f8fd0']; let k = 0; for (const L of lines) for (let i = 0; i + 3 < L.length; i += 2) { const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz); p.at(L[i], L[i + 1], dx, dz); for (let a = 1; a < l; a += 2.6) { const n = 5, q = j => [a + 0.05 + 0.42 * Math.sin(Math.PI * Math.min(1, j / n * 1.05)) + 0.06 * Math.sin(j * 1.7 + k), 2.75 + 1.75 * j / n]; p.wear('steel', '#b9b6ac').box(a - 0.015, 0, -0.015, a + 0.015, 4.6, 0.015, 'ut').wear('cloth', C[k++ % 6]); for (let j = 0; j < n; j++) { const [u, b] = q(j), [v, c] = q(j + 1); p.quad([a, b, 0], [u, b, 0.03], [v, c, 0.03], [a, c, 0]).quad([u, b, 0.03], [a, b, 0], [a, c, 0], [v, c, 0.03]); } } }
  return S.mesh(p, 'flags on the days for them');
}
/** hoardings on the slab, by their name on the sheet: how long, how high they stand, how far out */
const board = (S, n, w, d, tone) => { const p = face(S), h = w / S.signs[n][4]; p.wear('plain', '#ffffff', { glow: 0.12 }).sign(n, -w / 2, 9.76, d, w).wear('plain', tone).box(-w / 2, 9.76, d - 0.1, w / 2, 9.76 + h, d - 0.01, 'f').wear('steel', '#7d7a72'); for (let a = -w / 2 + 1; a < w / 2; a += 3.8) p.pipe([[a, 9.7 + h * 0.85, d - 0.1], [a, 9.7, -0.6]], 0.03, 4).wear('steel', '#3a3d3f').box(a - 0.02, 9.7 + h, 0.4, a + 0.02, 10 + h, 0.44, 'ut').box(a - 0.2, 9.95 + h, 0.3, a + 0.2, 10.25 + h, 0.55, '').wear('steel', '#7d7a72'); return p; };
/** Tết: letters of wire, beds of potted flowers before the piers, long red scrolls on them */
function spring(S) { const p = face(S), r = S.signs.mungxuan[4], w = 20.4; p.wear('plain', '#ffffff', { glow: 0.5 }).sign('mungxuan', -w / 2, 9.86, 0.85, w); frame(p, w, w / r); return scrolls(S, p, 'tet', true); }
function scrolls(S, p, n, pots) {
  for (const g of [-1, 1]) p.wear('plain', '#ffffff').sign(n, g * 11.45 - 0.85, 1.5, 0.42, 1.7);
  if (pots) for (const [a, d, R] of [[-9.6, 3.6, 1.9], [9.6, 3.6, 1.9], [-13.6, 2.4, 1.5], [13.6, 2.4, 1.5]]) for (const [r, h, t] of [[1, 0.34, '#efc022'], [0.72, 0.5, '#c23a2c'], [0.42, 0.7, '#efc022']]) p.wear('hoa', t).turn(a, d, [[R * r, 0], [R * r, h * 0.8], [R * r * 0.86, h]], 14).turn(a, d, [[R * r * 0.86, h], [0, h + 0.02]], 14); return S.mesh(p, 'a feast at the gate');
}
/** October: a red board, and in the gaps five flags, square within square */
function october(S) {
  const p = board(S, 'thudo', 17.4, 1.32, '#a31d18'), C = [['#2b4fa8', '#f1f0ea', '#2f8f4a'], ['#d8a21e', '#c8261e', '#2b4fa8'], ['#d8a21e', '#2f7f4a', '#c8261e'], ['#c8261e', '#5a3f9a', '#2f8f4a'], ['#d8a21e', '#c8261e', '#2b4fa8']]; [-8.3, -4.2, 0, 4.2, 8.3].forEach((a, i) => {
    const w = 1.55, lo = 2.7, hi = 8.3, sq = (e, t, d) => { p.wear('cloth', t); for (const b of [false, true]) p.face(a - w + e, lo + e * 1.25, a + w - e, hi - e * 1.25, b ? d - 0.02 : d, b); }; sq(0, C[i][0], 0.55); sq(0.24, C[i][1], 0.56); sq(0.46, C[i][2], 0.57); sq(0.68, '#e9c62a', 0.58); p.wear('cloth', '#c8261e'); for (let k = 0; k < 12; k++) { const u = a - w + k * w / 6; p.quad([u, lo, 0.55], [u + w / 12, lo - 0.28, 0.55], [u + w / 6, lo, 0.55], [u + w / 6, lo, 0.55]).quad([u + w / 12, lo - 0.28, 0.54], [u, lo, 0.54], [u + w / 6, lo, 0.54], [u + w / 6, lo, 0.54]); } p.wear('steel', '#8b8f8f').box(a - w - 0.1, hi, 0.5, a + w + 0.1, hi + 0.06, 0.56, ''); });
  return scrolls(S, p, 'mung10', false);
}
export const HOLIDAYS = [['co-le', festive, flags], ['tet-cong', w => w >= 2014 && TET(w), S => spring(S)], ['thu-do', w => w >= 2010 && OCT(w), S => october(S)], ['kinh-chao', w => w >= 2018 && !OCT(w) && !TET(w), S => S.mesh(board(S, 'kinhchao', 24.9, 1.1, '#2f7fc4'), 'the blue board')]];
/** the iron fence: along lines of [x, z, …]; pillars every 3.6 m, a low wall, bars between */
export function rails(S, list, { step = 3.6, pillar = '#e9e2cd', bars = '#3a4a44', h = 2.1 } = {}) {
  const p = S.pile();
  for (const L of list) for (let i = 0; i + 3 < L.length; i += 2) {
    const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz); if (l < 0.3) continue; const n = Math.max(1, Math.round(l / step)), w = l / n; p.at(L[i], L[i + 1], dx, dz);
    for (let k = 0; k < n; k++) { const a = k * w; p.wear('aged', pillar).box(a - 0.2, 0, -0.2, a + 0.2, h + 0.12, 0.2, 'ut').wear('concrete', '#e3dccb').box(a - 0.26, h + 0.12, -0.26, a + 0.26, h + 0.22, 0.26, 'u'); p.wear('aged', pillar, { wide: 0.5 }).box(a + 0.2, 0, -0.11, a + w - 0.2, 0.5, 0.11, 'ulr').wear('rails', bars).pane(a + 0.2, 0.5, a + w - 0.2, h, 0); }
  }
  return S.mesh(p, 'the fence');
}
/** the wall beside the main gate: a foot of brick, five rows of blocks, a coping */
export function pierced(S, list) {
  const p = S.pile(); for (const L of list) for (let i = 0; i + 3 < L.length; i += 2) {
    const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz); if (l < 0.3) continue; p.at(L[i], L[i + 1], dx, dz); const n = Math.max(1, Math.round(l / 4.8)), w = l / n;
    p.wear('brick', '#c9b3a8').box(0, 0, -0.16, l, 0.42, 0.16, 'ulr').wear('khoi', '#c6bcab', { ov: -0.42 / 1.2 }).face(0, 0.42, l, 2.42, 0.11).face(0, 0.42, l, 2.42, -0.11, true).wear('concrete', '#c3baa8').box(0, 2.42, -0.17, l, 2.54, 0.17, ''); for (let k = 0; k <= n; k++) p.wear('concrete', '#a79e8d').box(k * w - 0.13, 0, -0.15, k * w + 0.13, 2.42, 0.15, 'ut');
  } return S.mesh(p, 'the wall of blocks');
}
