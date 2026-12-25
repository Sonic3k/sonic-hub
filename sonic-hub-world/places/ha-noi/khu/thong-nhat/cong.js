/* The gates and fences of Thống Nhất park.

   The main gate on Trần Nhân Tông: a thin slab of concrete, 33 m long, on six upright leaves, three and four metres apart; its measures were taken off street pictures of January 2017 and October 2018 with the
   pictures from the air of 2010, 2016 beside them. The name on it: Lê-nin's until 2003, Thống Nhất's from then on (what stood up there between two festivals is not known: a guess). The wall beside it: blocks of
   pierced cement. Everywhere else the park had a fence of iron bars between white pillars. */
export const A = [0.366, 0.9306], E = [0.9306, -0.366], FOUNT = [460.7 + 3000, 577.2], GATE = [3397.45, 429.08];
export const ax = (s, q) => [FOUNT[0] + A[0] * s + E[0] * q, FOUNT[1] + A[1] * s + E[1] * q];

/** a flag on its pole at (a, d), from b0 up; the cloth hangs in three folds */
export function flag(p, a, d, b0, h, w = 1.5) { p.wear('steel', '#c9c9c4').turn(a, d, [[0.045, b0], [0.03, b0 + h]], 6).wear('steel', '#d9a520').turn(a, d, [[0.06, b0 + h], [0.06, b0 + h + 0.1], [0, b0 + h + 0.14]], 6); const n = 6, q = i => [a + 0.05 + w * i / n, d + Math.sin(i * 1.15) * 0.11 * i / n], t = h * 0.0 + w * 0.66, y = i => b0 + h - 0.06 - 0.05 * i / n * w; const [x0, y0, x1, y1] = p.star || [0, 0, 1, 1]; for (let i = 0; i < n; i++) { const [a0, d0] = q(i), [a1, d1] = q(i + 1); p.wear('cloth', '#cf1f18'); p.quad([a0, y(i) - t, d0], [a1, y(i + 1) - t, d1], [a1, y(i + 1), d1], [a0, y(i), d0]).quad([a1, y(i + 1) - t, d1], [a0, y(i) - t, d0], [a0, y(i), d0], [a1, y(i + 1), d1]); } const c = a + 0.05 + w / 2, r = t * 0.3, m = b0 + h - 0.09 - t / 2, D = d + Math.sin(3 * 1.15) * 0.055; p.wear('plain', '#f4dc2a'); for (const s of [1, -1]) for (let k = 0; k < 5; k++) { const e = i => { const g = i * Math.PI / 5, R = i % 2 ? r * 0.4 : r; return [c + Math.sin(g) * R * s, m + Math.cos(g) * R, D + 0.02 * s + (Math.sin(g) * R * s) * 0.12]; }; p.quad([c, m, D + 0.02 * s], e(2 * k + 1), e(2 * k), e(2 * k + 9)); } return p; }

const FACE = '#c9beac', DARK = '#8f8474';
export function mainGate(S, when) {
  const p = S.pile().facing(GATE[0], GATE[1], -A[0], -A[1]);
  // the leaves: two broad ones at the ends, four thin between
  for (const [a0, a1] of [[-13.65, -11.25], [-7.35, -6.6], [-2.7, -1.95], [1.95, 2.7], [6.6, 7.35], [11.25, 13.65]]) {
    const w = a1 - a0; p.wear('washed', FACE).box(a0, 0, -2.6, a1, 7.75, 0, 'u'); p.wear('washed', DARK).shade(0.7, 0.6).box(a0 + w * 0.12, 7.75, -2.1, a1 - w * 0.12, 8.62, -0.45, 'ut'); p.wear('concrete', '#a99c86').box(a0 - 0.05, 0, -2.65, a1 + 0.05, 0.35, 0.05);
    p.wear('concrete', '#8a5a44').shade(0.8).box(a0 - 0.02, 7.3, -2.62, a1 + 0.02, 7.62, 0.02, 'ut'); for (let b = 1.3; b < 7; b += 1.2) p.wear('steel', '#8c8172').box(a0 - 0.006, b, -2.606, a1 + 0.006, b + 0.025, 0.006, 'ut');
    if (w > 2) p.wear('lattice', '#8d6a55', { sky: 0.5 }).pane(a0, 0.4, a1, 7.2, -2.68);
  }
  // the slab, thinner toward its edges; bulbs along it at night
  p.wear('concrete', '#cfc8b8').box(-16.7, 8.86, -3.7, 16.7, 9.1, 1.25, ''); p.wear('concrete', '#a8a091').shade(0.5, 0.35); p.quad([-16.7, 8.86, 1.25], [-16.0, 8.62, 0.6], [16.0, 8.62, 0.6], [16.7, 8.86, 1.25]).quad([16.7, 8.86, -3.7], [16.0, 8.62, -3.05], [-16.0, 8.62, -3.05], [-16.7, 8.86, -3.7]).flat(-16.0, -3.05, 16.0, 0.6, 8.62, true).quad([-16.7, 8.86, -3.7], [-16.0, 8.62, -3.05], [-16.0, 8.62, 0.6], [-16.7, 8.86, 1.25]).quad([16.7, 8.86, 1.25], [16.0, 8.62, 0.6], [16.0, 8.62, -3.05], [16.7, 8.86, -3.7]);
  p.wear('plain', '#fff1cf', { glow: 0.5 }); for (let a = -16.5; a < 16.6; a += 0.55) p.box(a - 0.03, 9.1, 1.17, a + 0.03, 9.16, 1.23);
  const name = when < 2003.2 ? 'cvln' : 'cvtn', r = S.signs[name][4], w = name === 'cvln' ? 14.6 : 19.2; p.wear('plain', '#ffffff', { glow: 0.35 }).sign(name, -w / 2, 9.3, 0.55, w); p.wear('steel', '#6e6a62').box(-w / 2, 9.42, 0.44, w / 2, 9.47, 0.5).box(-w / 2, 9.3 + w / r - 0.35, 0.44, w / 2, 9.3 + w / r - 0.3, 0.5); for (let a = -w / 2 + 0.5; a < w / 2; a += 2.3) p.pipe([[a, 9.1, 0.3], [a, 9.3 + w / r - 0.1, 0.46]], 0.025, 4).pipe([[a, 9.3 + w / r - 0.4, 0.44], [a, 9.1, -0.7]], 0.02, 4);
  for (const a of [-3.6, 3.6]) flag(p, a, -1.4, 9.1, 3.6, 1.9);
  // bowls of flowers between the leaves, a sentry box, the board with the price
  for (const a of [-9.3, -4.65, 0, 4.65, 9.3]) { p.wear('washed', '#e4dfd2').turn(a, 1.9, [[0.42, 0], [0.42, 0.1], [0.24, 0.2], [0.2, 0.42], [0.36, 0.52], [0.78, 0.78], [0.86, 0.92], [0.8, 0.94]], 16).wear('flowers', '#ffffff').turn(a, 1.9, [[0.8, 0.9], [0.62, 1.06], [0.3, 1.16], [0, 1.19]], 12); }
  p.wear('plaster', '#d9c48e').box(-10.9, 0, -5.4, -8.9, 2.5, -3.6).wear('concrete', '#cfc8b8').box(-11.2, 2.5, -5.7, -8.6, 2.62, -3.3, '').wear('window', '#ffffff').face(-10.5, 0.95, -9.3, 2.05, -3.59).wear('plain', '#ffffff').sign('soatve', -10.4, 2.12, -3.58, 1.0); p.wear('plain', '#ffffff').sign('ve', -13.4, 1.3, 0.07, 1.9).sign('noiquy', 11.7, 1.2, 0.07, 1.5);
  return S.mesh(p, 'the main gate');
}
/** the iron fence: along lines of [x, z, …]; pillars every 3.6 m, a low wall, bars between */
export function rails(S, list, { step = 3.6, pillar = '#e9e2cd', bars = '#3a4a44', h = 2.1 } = {}) {
  const p = S.pile();
  for (const L of list) for (let i = 0; i + 3 < L.length; i += 2) {
    const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz); if (l < 0.3) continue; const n = Math.max(1, Math.round(l / step)), w = l / n; p.at(L[i], L[i + 1], dx, dz);
    for (let k = 0; k < n; k++) { const a = k * w; p.wear('aged', pillar).box(a - 0.2, 0, -0.2, a + 0.2, h + 0.12, 0.2, 'ut').wear('concrete', '#e3dccb').box(a - 0.26, h + 0.12, -0.26, a + 0.26, h + 0.22, 0.26, 'u'); p.wear('aged', pillar, { wide: 0.5 }).box(a + 0.2, 0, -0.11, a + w - 0.2, 0.5, 0.11, 'ulr').wear('rails', bars).pane(a + 0.2, 0.5, a + w - 0.2, h, 0); }
  }
  return S.mesh(p, 'the fence');
}
/** the wall of pierced cement by the main gate */
export function pierced(S, list) {
  const p = S.pile(); for (const L of list) for (let i = 0; i + 3 < L.length; i += 2) { const dx = L[i + 2] - L[i], dz = L[i + 3] - L[i + 1], l = Math.hypot(dx, dz); if (l < 0.3) continue; p.at(L[i], L[i + 1], dx, dz); const n = Math.max(1, Math.round(l / 3)), w = l / n; for (let k = 0; k < n; k++) { const a = k * w; p.wear('concrete', '#a59b88').box(a - 0.14, 0, -0.14, a + 0.14, 2.3, 0.14, 'u'); } p.wear('concrete', '#9a917f').box(0, 0, -0.1, l, 0.35, 0.1, 'u').box(0, 2.14, -0.1, l, 2.26, 0.1, 'u').wear('lattice', '#a89d8a', { wide: 0.36, sky: 0.8 }).face(0, 0.35, l, 2.14, 0.06).face(0, 0.35, l, 2.14, -0.06, true).wear('lattice', '#6d6456', { wide: 0.36, sky: 0.45 }).face(0, 0.35, l, 2.14, -0.02).face(0, 0.35, l, 2.14, 0.02, true); }
  return S.mesh(p, 'the pierced wall');
}
