/* Avida Towers Cebu, where he lived: the podium with its shops and its car decks behind three bands of concrete, the screens
   of brown louvres, and the two towers' walls. Measured off IMG_5134 (5/3/2021), its camera solved against the flats' storeys
   (2.85 m), the palms and the lantern before the house (yard.js) and the face's own bands: their heights, where the pale
   paint gives way to the tan, the bay of windows. What lies before the door and the lobby behind it: yard.js.
   A half of the podium is built in a frame of its own: s runs along its face from the gap between the halves (Tower 2's:
   eastwards; Tower 1's: westwards), z into it; the builder's x runs the other way (L − s), as its fronts look along −z. */
import * as THREE from 'three';
import { rng, canvasTex } from '../../../engine/tex.js';
import { paint, tone, spread, swarm, thing } from './kit.js';
import { P, mk } from './mat.js';
import * as T from './things.js';
import { gondola, coolers } from './goods.js';
import { yard, lobby, luggage } from './yard.js';

const D = 180 / Math.PI, O2 = [52.7, -172.5], E2 = [113.6, -144.8], O1 = [49.7, -173.9], W1 = [-10.5, -200.85];
const dir = (a, b) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]); return [(b[0] - a[0]) / l, (b[1] - a[1]) / l, l]; };
const [tx, tz, L2] = dir(O2, E2), [, , L1] = dir(O1, W1), nx = -tz, nz = tx;                                          // along Tower 2's front; out of it, to the street
/** a point of the forecourt: s along the front from the gap, d out from it */
export const at = (s, d) => [O2[0] + tx * s + nx * d, O2[1] + tz * s + nz * d];
const HEAD = Math.atan2(tz, tx) * D;                                                                                       // the front's own way, degrees from east
const inHalf2 = (b, fn) => b.frame(E2[0], E2[1], HEAD + 180, () => fn(s => L2 - s), 0), inHalf1 = (b, fn) => { const h = Math.atan2(W1[1] - O1[1], W1[0] - O1[0]) * D; b.frame(O1[0], O1[1], h, () => fn(s => s), 0); };

const B1 = [4.23, 5.88], B2 = [7.11, 8.88], B3 = [10.08, 12.74], TOPT = 13.41, DECKS = [4.6, 7.55, 10.5];
const PALE = '#dfe0de', TAN = '#94785f', BROWN = '#7a5a41';

/* ── the podium ── */
/** one half's face and what shows behind it; pal: where the pale paint gives way to the tan */
function face(b, env, X, L, pal, seed, front, back) {
  const R = rng(seed), pale = P.plaster(PALE, 4, 0.7), tan = P.plaster(TAN, 4, 0.6), col = P.plaster('#d9d2c4', 4, 0.8), dark = paint('#26272a'), slab = paint('#8d8a83'), gr = paint('#8f8f8c'), gt = paint('#7f6249');
  const span = (s0, s1) => [Math.min(X(s0), X(s1)), Math.max(X(s0), X(s1))];
  for (const [k, [y0, y1]] of [B1, B2, B3].entries()) for (const [s0, s1, m, g, top] of [[0, pal, pale, gr, y1], [pal, L, tan, gt, k === 2 ? TOPT : y1]]) {
    const [x0, x1] = span(s0, s1); b.box(m, x0, y0, m === tan ? -0.04 : 0, x1, top, 0.22, { uv: [4, 4] });
    for (const f of [0.36, 0.7]) b.box(g, x0, y0 + (top - y0) * f, m === tan ? -0.046 : -0.006, x1, y0 + (top - y0) * f + 0.03, 0, { cast: false }); for (let s = Math.ceil(s0 / 2.8) * 2.8; s < s1; s += 2.8) { const x = X(s); b.box(g, x - 0.015, y0, m === tan ? -0.046 : -0.006, x + 0.015, top, 0, { cast: false }); }
  }
  /* the decks: slabs, columns, the dark behind, a car's tail here and there */
  const [a, c] = span(0, L); for (const y of DECKS) b.box(slab, a, y - 0.3, 0.22, c, y, 15); b.box(slab, a, 12.3, 0.22, c, 12.6, 15); b.quad(dark, '-z', (a + c) / 2, 8.6, 14, c - a, 8.2); for (let s = 2.4; s < L; s += 4.7) for (const z of [0.3, 7.5]) b.box(col, X(s) - 0.35, 4.2, z, X(s) + 0.35, 12.3, z + 0.7, { uv: [3, 3], cast: z < 1 });
  for (let s = 1; s < L - 3; s += 2.6) for (const y of DECKS) if (R() < 0.42) env.cars.push([X(s + 1.2), y, 2.9, R() < 0.8 ? 0 : 180, R()]);
  for (const y of [7.2, 10.15]) for (let s = 4; s < L; s += 9.4) b.box(env.lamp('#eef4ff', 1.6, 0.9, 1.2), X(s) - 0.6, y - 0.02, 6, X(s) + 0.6, y, 6.12);
  /* the street's storey: a first row of columns just behind the face, a second 4 m farther in, the beams over them, the edge beam with its white drain and, behind it, the red main of the sprinklers */
  for (const s of front) b.box(col, X(s) - 0.35, 0, 0.35, X(s) + 0.35, 4.23, 1.05, { uv: [3, 3], solid: true }); for (const s of back) b.box(col, X(s) - 0.28, 0, 4.5, X(s) + 0.28, 4.0, 5.1, { uv: [3, 3], solid: true });
  const sof = P.plaster('#d6d3cb', 6, 0.7), pvc = paint('#d9d8d2', 'satin'); b.quad(sof, '-y', (a + c) / 2, 4.22, 7, c - a, 14, { uv: [3, 3] }); b.box(sof, a, 3.92, 0.02, c, 4.24, 0.42, { uv: [3, 3], cast: false }); for (const s of [...new Set([...front, ...back])]) b.box(sof, X(s) - 0.2, 3.72, 0.4, X(s) + 0.2, 4.22, 13.6, { uv: [3, 3], cast: false }); b.box(sof, a, 3.76, 4.6, c, 4.22, 5.0, { uv: [3, 3], cast: false });
  b.bar(pvc, a, 3.9, 0.66, c, 3.9, 0.66, 0.16, { round: true, seg: 10 }); for (let s = 1.2; s < L; s += 3.1) b.bar(paint('#3a3d40'), X(s), 3.82, 0.66, X(s), 4.22, 0.66, 0.012); b.bar(paint('#93413c', 'satin'), a, 3.62, 3.1, c, 3.62, 3.1, 0.11, { round: true, seg: 10 }); for (let s = 2; s < L; s += 6.2) b.bar(paint('#93413c', 'satin'), X(s), 3.62, 3.1, X(s), 3.62, 11, 0.07, { round: true, seg: 8 });
}
/** a screen of brown louvres in a white-topped frame, before the face */
function louvres(b, X, s0, s1, y0, y1) {
  const x0 = Math.min(X(s0), X(s1)), x1 = Math.max(X(s0), X(s1)), br = paint(BROWN, 'satin'), wh = P.plaster('#e6e5e0', 4, 0.7); b.box(wh, x0 - 0.1, y1 - 0.75, -1.9, x1 + 0.1, y1, 0.3, { uv: [3, 3] }); const ups = spread(x0, x1, 5.6); for (const x of ups) b.box(br, x - 0.11, y0, -1.75, x + 0.11, y1 - 0.75, -1.5); for (const x of ups) b.box(br, x - 0.08, y0, -1.5, x + 0.08, y0 + 0.2, 0); for (let y = y0 + 0.2; y < y1 - 0.85; y += 0.46) { b.box(br, x0, y, -1.82, x1, y + 0.13, -1.76); for (const x of [x0, x1]) b.box(br, x - 0.03, y, -1.8, x + 0.03, y + 0.13, 0); }
}
/* ── the shops along the front ── */
function shops(b, env, X, L, list, from) {
  b.push(0, 0, 4.6);                                                                                                        // (their glass: 9 m behind the face, in line with the lobby's)
  const z = 4.4, fr = paint('#c9cccd', 'metal'), S = env.sheet, wall = paint('#e3dfd6'); b.box(P.paleTile(), Math.min(X(from), X(L)), 0, 3.4, Math.max(X(from), X(L)), 0.14, 9.9, { uv: [1.2, 1.2] }); b.floor(Math.min(X(from), X(L)), 3.4, Math.max(X(from), X(L)), z, 0.14);
  for (const [s0, s1, name, bg, fg, kind] of list) {
    const x0 = Math.min(X(s0), X(s1)), x1 = Math.max(X(s0), X(s1)), w = x1 - x0, m = (x0 + x1) / 2, n = Math.max(2, Math.round(w / 1.25)), warm = kind !== 'store';
    for (const x of [x0, x1]) b.box(wall, x - 0.08, 0.14, z - 0.1, x + 0.08, 4.2, 9.8, { solid: true }); b.box(wall, x0, 3.05, z, x1, 4.2, z + 0.12); b.box(wall, x0, 0.14, 9.7, x1, 4.2, 9.85); b.quad(paint('#e8e4da'), '-y', m, 3.1, 7, w, 5.2);
    for (let i = 0; i <= n; i++) b.box(fr, x0 + w * i / n - 0.025, 0.14, z - 0.03, x0 + w * i / n + 0.025, 3.05, z + 0.03); b.box(fr, x0, 2.3, z - 0.03, x1, 2.35, z + 0.03); b.quad(env.glass, '-z', m, 1.6, z, w, 2.9, { cast: false });
    const dk = Math.floor(n / 2), d0 = x0 + w * dk / n, d1 = x0 + w * (dk + 1) / n; b.solid(x0, 0, z - 0.06, d0, 3, z + 0.06); b.solid(d1, 0, z - 0.06, x1, 3, z + 0.06); b.open(x0 + 0.15, z - 0.4, x1 - 0.15, 9.5); b.floor(x0, z, x1, 9.6, 0.14);
    if (name) b.sign(S, S.board('av ' + name, 420, 76, bg, [[name, 46, fg, '900', 0.52]]), m, 3.62, z - 0.03, Math.min(w - 0.5, 4.2), 0.76, 0, { lit: true });
    for (const x of spread(x0 + 1, x1 - 1, 2.4)) { b.box(env.lamp(warm ? '#ffe2b0' : '#f7faff', warm ? 2.2 : 1.7, 0.95, warm ? 0.9 : 1.3), x - 0.5, 3.08, 6.6, x + 0.5, 3.1, 6.75); b.lamp(x, 2.9, 6.6, warm ? '#ffd9a0' : '#eef4ff', 7, 0.6); }
    if (kind === 'cafe') cafe(b, env, x0, x1, z); else if (kind === 'store') { const R = rng(9); for (const q of [6.2, 7.9]) gondola(b, x0 + 0.8, x1 - 0.8, q, R); b.push(0, 0.14, 0); coolers(b, x0 + 0.2, Math.max(3, Math.floor((w - 0.6) / 0.72)), 9.0, env, R); b.pop(); }
    else if (kind === 'barber') { for (const x of spread(x0 + 1.2, x1 - 1.2, 1.7)) { b.box(paint('#2a2c30', 'gloss'), x - 0.3, 0.55, 7.4, x + 0.3, 0.68, 8); b.box(paint('#2a2c30', 'gloss'), x - 0.3, 0.68, 7.35, x + 0.3, 1.35, 7.5); b.cyl(paint('#b9bcbe', 'metal'), x, 0.14, 7.7, 0.05, 0.42, { seg: 10 }); b.cyl(paint('#b9bcbe', 'metal'), x, 0.14, 7.7, 0.28, 0.04, { seg: 18 }); b.quad(paint('#9fb0b8', 'mirror'), '-z', x, 1.75, 9.66, 0.8, 1.3); } const px = X(s0 + 0.35); b.cyl(paint('#e9e9e6'), px, 1.6, z - 0.35, 0.1, 0.75, { seg: 12 }); for (let i = 0; i < 5; i++) b.cyl(paint(i % 2 ? '#2f5fa8' : '#c0392f'), px, 1.66 + i * 0.14, z - 0.35, 0.102, 0.07, { seg: 12 }); for (let i = 0; i < 12; i++) { const x = x0 + (i + 0.5) * w / 12; b.sphere(env.lamp('#ffe8c0', 3, 1, 2), x, 2.92 - 0.12 * Math.sin(i / 11 * Math.PI * 3) ** 2, z - 0.4, 0.05, { seg: 8 }); } b.lamp(m, 2.8, z - 0.5, '#ffe2b8', 8, 0); }
    else { b.box(P.boards('#b99a72', 5), m - 1.3, 0.14, 6.6, m + 1.3, 1.1, 7.2, { uv: [1.6, 1.2], solid: true }); for (const x of [m - 0.8, m + 0.8]) for (const q of T.teaChair()) b.put(q.mat, q.geo, x, 0.14, 5.7, 180); for (let i = 0; i < 5; i++) b.quad(paint(['#4a8fb8', '#d9a35a', '#6aa06a', '#b8584a', '#8f7fb0'][i]), '-z', x0 + 0.8 + i * (w - 1.6) / 4, 2, 9.68, 0.7, 0.95); }
  }  b.pop();
}
/** the coffee and milk-tea shop at the foot of Tower 2: a counter, a board of drinks, wooden tables (its inside is GUESSED) */
function cafe(b, env, x0, x1, z) {
  const S = env.sheet, w = x1 - x0, wood = P.boards('#a67c52', 5), cups = ['#c79a6b', '#e3d2b4', '#8a4a2c', '#cfd98a', '#d9b5c0', '#b98a5a'];
  b.box(P.boards('#8a6242', 5), x0 + 0.4, 0.14, 7.5, x1 - 1.6, 1.12, 8.1, { uv: [1.6, 1.2], solid: true }); b.box(paint('#ece6da', 'gloss'), x0 + 0.35, 1.12, 7.42, x1 - 1.55, 1.16, 8.16); b.box(paint('#3b2f27'), x0, 0.14, 9.6, x1, 3.05, 9.68);
  b.sign(S, S.add('beanleaf menu', 640, 240, (g, W, H) => { g.fillStyle = '#1f2321'; g.fillRect(-1, -1, W + 2, H + 2); g.fillStyle = '#e9e2cf'; g.textAlign = 'center'; g.font = '900 40px Georgia, serif'; g.fillText('COFFEE & MILK TEA', W / 2, 44); const R = rng(3); ['Black Sugar', 'Okinawa', 'Wintermelon', 'Matcha', 'Dark Choco', 'Taro'].forEach((t, i) => { const x = W * (i + 0.5) / 6; g.fillStyle = cups[i]; g.beginPath(); g.moveTo(x - 26, 84); g.lineTo(x + 26, 84); g.lineTo(x + 19, 168); g.lineTo(x - 19, 168); g.fill(); g.fillStyle = '#2a1c14'; for (let k = 0; k < 9; k++) { g.beginPath(); g.arc(x - 14 + R() * 28, 152 + R() * 12, 3.6, 0, 7); g.fill(); } g.fillStyle = '#f0ede6'; g.fillRect(x - 28, 78, 56, 7); g.font = 'bold 17px Arial'; g.fillText(t, x, 196); g.font = '14px Arial'; g.fillStyle = '#b9b29f'; g.fillText('16 oz   22 oz', x, 218); }); }), (x0 + x1) / 2 - 0.4, 2.25, 9.58, 3.6, 1.35, 0, { lit: true });
  for (let i = 0; i < 6; i++) for (const q of T.teaCup(cups[i % 6], ['#3a8f4a', '#d9483b', '#2f6fb0'][i % 3], 'q' + i % 6)) b.put(q.mat, q.geo, x0 + 0.8 + i * 0.26, 1.16, 7.7, i * 50, 1.1); b.box(paint('#c9ccce', 'metal'), x1 - 2.9, 1.16, 7.6, x1 - 2.3, 1.62, 8.05);
  for (const [dx, dz] of [[1.2, 5.6], [w * 0.5, 5.9], [w - 1.3, 5.5]]) { b.cyl(wood, x0 + dx, 0.84, dz, 0.36, 0.035, { seg: 24 }); b.cyl(paint('#26282b', 'satin'), x0 + dx, 0.14, dz, 0.03, 0.7, { seg: 8 }); b.cyl(paint('#26282b', 'satin'), x0 + dx, 0.14, dz, 0.22, 0.02, { seg: 16 }); b.post(x0 + dx, dz, 0.34, 0, 0.9); for (const [q, r] of [[-0.62, 90], [0.62, 270]]) { for (const p of T.woodChair()) b.put(p.mat, p.geo, x0 + dx + q, 0.14, dz, r); b.post(x0 + dx + q, dz, 0.22, 0, 0.9); } }
  for (const x of [x0 + 0.5, x1 - 0.5]) for (const q of T.pot()) b.put(q.mat, q.geo, x, 0.14, z + 0.6);
}

/* ── the towers' walls: a picture of two storeys, the boxes of the air conditioners standing off it ── */
/** what the long side of a tower shows, metres from its corner by the gap: windows [from, width], grey louvres, trays for the boxes; a deep strip of terracotta (IMG_5134) */
const LONG = { win: [[1.95, 1.05], [4.45, 1.15], [7.85, 1.25], [10.25, 0.75], [12.0, 1.3], [16.3, 1.2], [18.6, 1.0], [21.9, 1.0], [24.1, 1.2], [27.6, 1.0], [29.4, 1.1], [33, 1.2], [35.2, 1.0], [38.6, 1.05], [40.7, 1.15]], lou: [[6.25, 0.95], [20.2, 0.8], [26.1, 0.8], [31.3, 0.8], [37.0, 0.8]], ac: [[2.95, 1.6], [9.15, 0.8], [13.3, 0.8], [17.5, 1.1], [22.9, 1.2], [28.6, 0.8], [34.2, 1.0], [39.6, 1.0]], red: [10.1, 14.0], pier: [14.0, 15.4] };
const SHORT = { win: [[1.4, 0.7], [3.6, 0.7], [6.2, 0.7], [16.8, 0.8], [19.4, 0.7], [22.2, 0.8]], lou: [[4.9, 0.8], [20.8, 0.8]], ac: [[2.2, 0.8], [18, 0.8], [23.2, 0.7]], red: [9.5, 15.8], pier: [15.8, 16.4] };
/** Tower 1's face to the market, metres from its east corner, read off IMG_5136 and 5137 (its camera solved on the tower's own uprights): the same flats in another order, the terracotta wider and redder in that light */
const LONG1 = { win: [[1.58, 0.91], [4.68, 0.87], [7.5, 1.14], [10.95, 1.1], [13.05, 1.17], [17.14, 1.08], [19.37, 1.0], [23.47, 1.04], [25.75, 1.05], [29.6, 1.13], [32.58, 0.93], [36.74, 1.05], [40.47, 0.99]], lou: [[6.38, 0.74], [31.16, 0.78], [38.3, 0.78]], ac: [[2.72, 1.79], [8.86, 0.76], [14.7, 0.9], [16.5, 0.8], [20.98, 2.1], [27.4, 2.2], [33.6, 0.9], [35.78, 1.0], [39.36, 1.0]], red: [10.34, 15.73], pier: [15.73, 16.38], tone: '#a4523a' };
const STO = 2.9;
/** the map draws Tower 1 some three metres west of where it stands: IMG_5136 and 5137, taken from a spot that two aerials of the market give, have it under 24.6° of the sky between −3.6° and 21°, and the straight-down satellite picture has its foot there; its corner towards Tower 2, moved so */
const T1E = [2.9, 1.3], T1R = [31.54 + T1E[0], -188.38 + T1E[1]];
const wallTex = (key, W, pat, night) => canvasTex(2048, 256, (g, w, h) => {
  const R = rng(key.length * 7 + 3), k = w / W, y = m => h - m / (2 * STO) * h; g.fillStyle = night ? '#000' : '#e6e2d8'; g.fillRect(0, 0, w, h);
  if (!night) { g.fillStyle = pat.tone || '#8f5f49'; g.fillRect(pat.red[0] * k, 0, (pat.red[1] - pat.red[0]) * k, h); g.fillStyle = '#efece4'; g.fillRect(pat.pier[0] * k, 0, (pat.pier[1] - pat.pier[0]) * k, h); for (let s = 0; s < 2; s++) for (const m of [0, 0.62, 2.25]) { g.fillStyle = 'rgba(70,66,58,0.32)'; g.fillRect(0, y(s * STO + m), w, 2); } for (let i = 0; i < 90; i++) { const x = R() * w, q = R() * h; const gr = g.createLinearGradient(0, q, 0, q + 60); gr.addColorStop(0, 'rgba(90,86,76,0.13)'); gr.addColorStop(1, 'rgba(90,86,76,0)'); g.fillStyle = gr; g.fillRect(x, q, 2 + R() * 5, 60); } }
  for (let s = 0; s < 2; s++) {
    for (const [x, wd] of pat.win) { const X = x * k, Wd = wd * k, Y = y(s * STO + 2.25), H = 1.35 / (2 * STO) * h; if (night) { const q = R(); if (q < 0.42) { g.fillStyle = q < 0.26 ? '#ffd49a' : q < 0.34 ? '#ffe9cc' : '#e4ecff'; g.fillRect(X + 2, Y + 3, Wd - 4, H - 5); if (R() < 0.6) { g.fillStyle = 'rgba(60,34,14,0.55)'; g.fillRect(X + 2, Y + 3, Wd * 0.34, H - 5); } } continue; } g.fillStyle = '#f4f3ef'; g.fillRect(X - 2, Y - 2, Wd + 4, H + 5); const gr = g.createLinearGradient(0, Y, 0, Y + H); gr.addColorStop(0, '#93a9b8'); gr.addColorStop(1, '#4a5a66'); g.fillStyle = gr; g.fillRect(X, Y, Wd, H); if (R() < 0.75) { g.fillStyle = ['rgba(222,226,228,0.8)', 'rgba(196,204,212,0.75)', 'rgba(168,176,190,0.7)', 'rgba(214,202,184,0.75)'][R() * 4 | 0]; const l = Wd * (0.3 + R() * 0.5), a = R() < 0.5 ? X : X + Wd - l; g.fillRect(a, Y, l, H); g.fillStyle = 'rgba(80,88,96,0.25)'; for (let q = a; q < a + l; q += 5) g.fillRect(q, Y, 1.5, H); } g.fillStyle = '#f4f3ef'; g.fillRect(X + Wd / 2 - 1.5, Y, 3, H); g.fillRect(X, Y + H * 0.7, Wd, 2.5); }
    if (!night) for (const [x, wd] of pat.lou) { const X = x * k, Y = y(s * STO + 2.3), H = 1.3 / (2 * STO) * h; g.fillStyle = '#8f8f8b'; g.fillRect(X, Y, wd * k, H); g.fillStyle = 'rgba(50,50,48,0.6)'; for (let q = Y + 2; q < Y + H; q += 5) g.fillRect(X, q, wd * k, 2); } }
});
/** the narrow faces at Tower 2's west corner: three windows and a grille, no boxes; the short wall of the wing behind, a window and a box a storey */
const NEAR = { win: [[1.1, 0.75], [3.55, 0.42], [7.35, 0.75]], lou: [[5.35, 0.8]], ac: [], red: [0, 0], pier: [0, 0] }, WING = { win: [[0.12, 0.72]], lou: [], ac: [[1.05, 0.95]], red: [0, 0], pier: [0, 0] };
/* Tower 2 as IMG_5134 has it, in the front's frame: the map draws one plain block; its south-west corner is cut back 9 m deep, and the wing that shows there is three storeys lower */
const T2 = [[16.6, -5.6], [16.6, -31.4], [54.3, -32.8], [54.7, -22.9], [47.1, -22.6], [47.3, -15.4], [55.6, -15.7], [55.9, -6.8]], T2W = [[13.5, -14.9], [13.5, -31.2], [16.7, -31.2], [16.7, -14.9]];
export function towers(b, env, parent, S) {
  const pairs = f => { const p = []; for (let i = 0; i + 1 < f.length; i += 2) p.push([f[i], f[i + 1]]); return p; }, av = S.avida, y0 = 12.6, N = av.top - av.first + 1, trays = [], boxes = [], R = rng(8), fr = paint('#ecebe6', 'satin');
  const skin = (key, W, pat) => env.late('avida ' + key, 0.85, () => ({ map: wallTex(key, W, pat, false), emissiveMap: wallTex(key, W, pat, true), emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.85 })), lng = skin('long', 43.1, LONG), sht = skin('short', 25, SHORT), nr = skin('near', 9.3, NEAR), wg = skin('wing', 3.1, WING), lg1 = skin('long1', 42.4, LONG1);
  /* a wall from a to c (looking out to its right as one goes): the picture over it, mirrored when the pattern starts at c; its trays */
  const wall = (a, c, mat, W, pat, flip, n, from = null) => { const [dx, dz, L] = dir(a, c), y1 = y0 + n * STO; b.frame(a[0], a[1], Math.atan2(dz, dx) * D, () => { const g = new THREE.PlaneGeometry(L, y1 - y0); g.rotateY(Math.PI); g.translate(L / 2, (y0 + y1) / 2, 0); const uv = g.attributes.uv, p = g.attributes.position; for (let i = 0; i < 4; i++) { const u = p.getX(i) / L; uv.setXY(i, from != null ? (from + u * L) / W : flip ? 1 - u : u, (p.getY(i) - y0) / (2 * STO)); } b.geo(mat, g); }); if (pat) for (let k = 0; k < n; k++) for (const [x, w] of pat.ac) { const s = from != null ? x + w / 2 - from : (x + w / 2) * L / W, q = flip ? L - s : s; if (s < 0.2 || s > L - 0.2) continue; const X = a[0] + dx * q, Z = a[1] + dz * q, o = [dz, -dx]; trays.push([X + o[0] * 0.36, y0 + k * STO + 0.92, Z + o[1] * 0.36, Math.atan2(dz, dx) * D, [w, 1, 1]]); if (R() < 0.8) boxes.push([X + o[0] * 0.34 - dx * (w > 1.3 ? 0.42 : 0), y0 + k * STO + 1.02, Z + o[1] * 0.34 - dz * (w > 1.3 ? 0.42 : 0), Math.atan2(dz, dx) * D, 1]); if (w > 1.3 && R() < 0.6) boxes.push([X + o[0] * 0.34 + dx * 0.42, y0 + k * STO + 1.02, Z + o[1] * 0.34 + dz * 0.42, Math.atan2(dz, dx) * D, 1]); } };
  /* its foot is a storey of plain wall; round the top a slab stands out on short posts at the corners */
  for (const [t, n, own] of [[T2.map(p => at(...p)), N, 1], [T2W.map(p => at(...p)), N - 3, 2], [pairs(av.t1).map(p => [p[0] + T1E[0], p[1] + T1E[1]]), 23, 0]]) {
    const y1 = y0 + n * STO, ar = t.reduce((s, p, i) => { const q = t[(i + 1) % t.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0), r = ar > 0 ? t : t.slice().reverse();
    r.forEach((a, i) => { const c = r[(i + 1) % r.length], [dx, dz, L] = dir(a, c), west = own && dx * nx + dz * nz < -0.9; if (!own && Math.hypot(a[0] - T1R[0], a[1] - T1R[1]) < 0.6) return wall(a, c, lg1, 42.4, LONG1, false, n, 0); if (!own && Math.hypot(a[0] - T1R[0] + 8.51, a[1] - T1R[1] + 5.47) < 0.6) return wall(a, c, lg1, 42.4, LONG1, false, n, 10.02); if (L > 24) wall(a, c, lng, 43.1, LONG, true, n); else if (west && L < 12) wall(a, c, nr, 9.3, NEAR, false, n); else if (own === 2 && L < 4) wall(a, c, wg, 3.1, WING, false, n); else if (L > 8.6) wall(a, c, sht, 25, L > 12 ? SHORT : null, false, n); else wall(a, c, sht, 25, null, true, n); });
    b.slab(paint('#b9b6ae'), r, y1 - 0.1, y1); if (!own) { crown1(b, y0, y1, r); continue; } for (let i = 0; i < r.length; i++) { const a = r[i], c = r[(i + 1) % r.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]); b.frame(a[0], a[1], Math.atan2(c[1] - a[1], c[0] - a[0]) * D, () => { b.box(fr, 0.2, y1, 0.9, L - 0.2, y1 + 0.95, 1.1); b.box(fr, -0.85, y1 + 0.95, -0.85, L + 0.85, y1 + 1.35, 1.4); b.box(paint('#8f8c84'), -0.8, y1 + 0.93, -0.8, L + 0.8, y1 + 0.95, 1.3, { cast: false }); for (const x of L > 24 ? spread(0.35, L - 0.35, 6.2) : [0.35, L - 0.35]) b.cyl(fr, x, y1, 0.3, 0.34, 0.95, { seg: 12 }); if (L > 24) b.box(paint('#a3a199'), L * 0.4, y1 + 1.3, 3, L * 0.62, y1 + 5.2, 9); }); }
  }
  swarm(parent, once('tray', () => thing(q => { const w = paint('#dedbd2'); q.box(w, -0.5, 0, -0.42, 0.5, 0.1, 0.4); q.box(w, -0.5, 0.66, -0.42, 0.5, 0.74, 0.4); q.box(w, -0.5, 0.1, -0.42, 0.5, 0.2, -0.36, { cast: false }); })), trays, 'avida trays'); swarm(parent, once('acbox', () => thing(q => { q.box(paint('#d6d5cf', 'satin'), -0.32, 0, -0.3, 0.32, 0.42, 0.3, { cast: false }); q.box(paint('#6d6f70'), -0.28, 0.05, -0.31, 0.28, 0.37, -0.3, { cast: false }); })), boxes, 'avida boxes');
}
/** Tower 1 over its last storey (IMG_5136): a parapet; along the west part an open trellis of beams held 3 m out; over the east block a great frame on a fin and a round column; the fins and ledges of its face */
function crown1(b, y0, y1, ring) {
  const w = paint('#e2dfd7'), g = paint('#cfccc3'), R = T1R, C = [T1R[0] - 38.01, T1R[1] - 18.79], yP = y1 + 2.2, Z = 1.42; for (let i = 0; i < ring.length; i++) { const a = ring[i], c = ring[(i + 1) % ring.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]); b.frame(a[0], a[1], Math.atan2(c[1] - a[1], c[0] - a[0]) * D, () => b.box(w, 0, y1 - 0.05, 0, L, yP, 0.25, { cast: false })); }
  b.frame(R[0], R[1], Math.atan2(C[1] - R[1], C[0] - R[0]) * D, () => {
    for (const [x, p, z] of [[34.6, 0.4, Z], [15.73, 1.0, Z], [9.72, 0.3, 0], [5.55, 0.3, 0], [0, 0.12, 0], [41.75, 0.12, Z]]) b.box(w, x, y0, z - p, x + 0.65, yP, z + 0.1, { cast: false });
    for (let k = 1; k * 2 * STO < y1 - y0; k++) { const y = y0 + k * 2 * STO; b.box(g, 16.4, y - 0.1, Z - 0.42, 34.6, y + 0.06, Z, { cast: false }); if (k % 2) b.box(g, 10.4, y - 0.1, Z - 0.42, 15.73, y + 0.06, Z, { cast: false }); }
    /* the trellis */
    b.box(w, 16.4, yP - 0.35, Z - 3.3, 42.7, yP + 0.35, Z - 2.75); for (const x of [40, 37.6, 35.3, 32.4, 29.6, 24.8, 20.1]) b.box(w, x - 0.2, yP - 0.3, Z - 2.8, x + 0.2, yP + 0.25, Z + 0.2);
    /* the great frame: its fin, the beam round the corner, the beam back, the column */
    b.box(w, 15.7, yP - 0.4, Z - 3.4, 16.45, yP + 0.4, Z); b.box(w, 15.7, yP - 0.4, Z - 3.4, 16.45, yP + 6, Z - 2.5); b.box(w, -1.0, yP + 4.8, Z - 3.4, 16.45, yP + 6, Z - 2.5); b.box(w, -1.0, yP + 4.8, Z - 2.5, -0.1, yP + 6, 10); b.box(w, 15.7, yP + 4.8, Z - 2.5, 16.45, yP + 6, 7); b.cyl(w, 1.2, yP, 1.0, 0.62, 4.9, { seg: 20 });
    b.box(paint('#a3a199'), 17, y1, 6, 27, y1 + 4.4, 11);
  });
}
const once = (() => { const c = new Map(); return (k, f) => { let v = c.get(k); if (!v) c.set(k, v = f()); return v; }; })();

export function podium(b, env, parent) {
  env.cars = []; inHalf2(b, X => {
    face(b, env, X, L2, 20.1, 3, [21.9, 25.5, 30.5, 35.3, 40, 44.7, 49.4, 54.1, 58.8, 63.5], [3.0, 12.1, 17.25, 21.3, 25.5, 30.5, 35.3, 40, 44.7, 49.4, 54.1, 58.8, 63.5]); louvres(b, X, -14, 8.4, 4.7, 13.9); louvres(b, X, 41, 47.4, 4.7, 14.3);
    { const roof = paint('#a8a49a'), pts = [[X(L2), 0], [X(0), 0], [X(0), 26], [X(L2), 26]]; b.slab(roof, pts, 12.6, 12.7); b.box(P.plaster(TAN, 4, 0.6), X(L2) - 0.02, 4.23, 0.2, X(L2) + 0.3, TOPT, 30, { uv: [4, 4] }); } }); env.cars2 = env.cars; env.cars = [];
  inHalf1(b, X => { face(b, env, X, L1, 30, 5, spread(4, L1 - 3, 5), spread(4, L1 - 3, 5)); louvres(b, X, 27, 33, 4.7, 14.3); b.slab(paint('#a8a49a'), [[0, 0], [L1, 0], [L1, 26], [0, 26]], 12.6, 12.7); b.quad(paint('#4a4d50'), '-z', L1 / 2, 2, 5, L1, 4.2); for (const s of spread(6, L1 - 6, 6)) { b.quad(paint('#d7d2c6'), '-z', s, 1.9, 4.95, 4.6, 3.2); b.quad(tone('#5d6a72', 1, 'mirror'), '-z', s, 1.6, 4.9, 4, 2.5); } b.solid(0, 0, 4.7, L1, 4, 5); }); env.cars1 = env.cars;
  /* the roof over the ramp between the halves, the backs of both */
  const [a, c] = [at(-3.4, -8), HEAD]; b.frame(a[0], a[1], c, () => { b.box(paint('#cfccc4'), -3.6, 4.1, -8.2, 3.6, 4.6, 8); b.box(P.plaster(PALE, 4, 0.7), -3.6, 4.23, 7.6, 3.6, B3[1], 8, { uv: [4, 4] }); });
  const tail = (l, X0, h) => l.map(([x, y, z, r, q]) => { const f = h * Math.PI / 180, cs = Math.cos(f), sn = Math.sin(f); return [X0[0] + x * cs - z * sn, y, X0[1] + x * sn + z * cs, h + r, q]; }); env.deckCars = [...tail(env.cars2, E2, HEAD + 180), ...tail(env.cars1, O1, Math.atan2(W1[1] - O1[1], W1[0] - O1[0]) * D)];
}
export function front(b, env, parent, walk) { env.streetCars = []; inHalf2(b, X => lobby(b, env, X)); yard(b, env, parent, walk, at, HEAD, O2); }
export function bags(b, env) { inHalf2(b, X => luggage(b, env, X)); }
/** the shops under the podium: which names stood where is GUESSED, but for the travel office and the barber (IMG_5134), Beanleaf (at Tower 2's foot) and the 7-Eleven at the east end */
export function shopfronts(b, env) { inHalf2(b, X => shops(b, env, X, L2, [[20.9, 26.2, '', '#333', '#fff', 'office'], [26.2, 31.7, 'TRAVEL', '#20569a', '#ffffff', 'office'], [31.7, 43.2, 'BARBERSHOP', '#17191c', '#f1efe9', 'barber'], [43.6, 48.4, 'LAUNDRY', '#e9ecef', '#1f6fb0', 'office'], [48.6, 55, 'BEANLEAF COFFEE', '#3b2a1e', '#f0dfc0', 'cafe'], [56.4, 65.6, '7-ELEVEN', '#eef0ea', '#2f6a4a', 'store']], 20.8)); }
