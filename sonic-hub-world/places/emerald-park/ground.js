/* The ground of the street by night: roadway, gutters, kerbs, the parkway with its roots and bare earth, the walks and the park's lawn, laid in squares over the measured ground (plan.js) — finer near the car, where a lamp's pool of light is to be seen. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { fbm } from '../../engine/coast.js';
import { ROAD, LADEENE, KERB, PARK, TRUCK, WILGAS, ground, out, floorAt } from './plan.js';

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), step = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const speck = (seed, base, list, n, size, k, more) => canvasTex(size, size, (g, w, h) => { const G = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 60; i++) { g.globalAlpha = 0.06; g.fillStyle = list[i % list.length]; const x = G() * w, y = G() * h, r = 18 + G() * 70; for (const [a, b] of [[0, 0], [w, 0], [-w, 0], [0, h], [0, -h]]) { g.beginPath(); g.ellipse(x + a, y + b, r, r * 0.6, 0, 0, 7); g.fill(); } }
  for (let i = 0; i < n; i++) { g.globalAlpha = 0.18 + 0.5 * G(); g.fillStyle = list[G() * list.length | 0]; const r = k * (0.4 + G()); g.fillRect(G() * w, G() * h, r, r); } g.globalAlpha = 1; if (more) more(g, w, h, G); });
/* the picture of each: grey-brown, its light comes with its corners */
export const TEX = {
  asphalt: () => speck(3, '#8f8a80', ['#6d695f', '#a59f92', '#7d776c', '#b3ad9f', '#5c5850'], 30000, 512, 2.2),
  concrete: () => speck(4, '#aca595', ['#8d8778', '#c0b9a8', '#9a9384'], 14000, 512, 1.8, (g, w, h) => { g.strokeStyle = 'rgba(60,54,44,0.55)'; g.lineWidth = 3; g.beginPath(); g.moveTo(1, 0); g.lineTo(1, h); g.stroke(); }),
  lawn: () => canvasTex(512, 512, (g, w, h) => { const G = rng(9); g.fillStyle = '#5a5c3a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 26000; i++) { const x = G() * w, y = G() * h, a = -1.57 + (G() - 0.5) * 1.9, l = 5 + 10 * G(), v = 70 + 100 * G(); g.strokeStyle = `rgb(${v * 0.93 | 0},${v | 0},${v * 0.52 | 0})`; g.lineWidth = 1 + G(); g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * l, y + Math.sin(a) * l); g.stroke(); } }),
  earth: () => canvasTex(512, 512, (g, w, h) => { const G = rng(10); g.fillStyle = '#8a745a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 15000; i++) { const v = 70 + 120 * G(); g.fillStyle = `rgba(${v | 0},${v * 0.83 | 0},${v * 0.62 | 0},0.55)`; const a = G() * 6.28, l = 2 + 9 * G() * G(); g.save(); g.translate(G() * w, G() * h); g.rotate(a); g.fillRect(-l / 2, -0.9, l, 1.8); g.restore(); } }),
};
/** a sheet over a box, cut along the compass; h(E, N): its height; col(E, N): its colour; u: metres to a repeat of its picture */
function sheet(S, e0, e1, n0, n1, c, h, col, u) {
  const I = Math.max(1, Math.round((e1 - e0) / c)), J = Math.max(1, Math.round((n1 - n0) / c)), b = S.p.length / 3, d = 0.25;
  for (let j = 0; j <= J; j++) for (let i = 0; i <= I; i++) { const E = e0 + (e1 - e0) * i / I, N = n0 + (n1 - n0) * j / J, a = h(E - d, N) - h(E + d, N), q = h(E, N - d) - h(E, N + d), l = Math.hypot(a, 2 * d, q); S.v([E, h(E, N), -N], [a / l, 2 * d / l, -q / l], [E / u, N / u], col(E, N)); }
  for (let j = 0; j < J; j++) for (let i = 0; i < I; i++) { const q = b + j * (I + 1) + i; S.i.push(q, q + 1, q + I + 2, q, q + I + 2, q + I + 1); }
}
const W3 = v => [v, v, v], mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);
/** where along the street the light is worth fine squares: from the storage's drive to behind the car */
const RUNS = [[-46, 14, 0.62], [-90, -46, 1.6], [14, 70, 1.6], [-190, -90, 5], [70, 236, 8], [-620, -190, 14]];

export function buildGround(S) {
  const g = ground, up = (E, N) => g(E, N) + KERB, n = (E, N, k = 9) => fbm(E / k, N / k, 3);
  for (const [a, b, c] of RUNS) {
    /* the roadway: worn pale where wheels run, oil down the middle of a lane, seams along it, old patches (his pictures of the far side) */
    const road = (E, N) => { let v = 0.92 + 0.12 * n(E, N * 2.2, 5); v *= 1.12 * (1 - 0.62 * step(8, 30, E)); v *= 1 - 0.10 * step(0.55, 0.05, Math.abs(((N + 13.6) % 3.6) - 1.8)) - 0.22 * step(1.3, 0, Math.abs(N - 0.1)) * step(-9, -11, E) * step(-20, -16, E); return [v, v * 0.985, v * 0.95]; };
    sheet(S.asphalt, a, b, ROAD.s + ROAD.gs, ROAD.n - ROAD.gn, c, g, road, 2.6);
    sheet(S.concrete, a, b, ROAD.n - ROAD.gn, ROAD.n, Math.min(c, 3), g, (E, N) => W3((0.80 + 0.12 * n(E, N, 2)) * (N > ROAD.n - 0.16 ? 0.55 : 1) * (1 - 0.62 * step(8, 30, E))), 3.0);
    sheet(S.concrete, a, b, ROAD.s, ROAD.s + ROAD.gs, Math.min(c, 3), g, (E, N) => W3((0.80 + 0.12 * n(E, N, 2)) * (N < ROAD.s + 0.14 ? 0.55 : 1) * (1 - 0.62 * step(8, 30, E))), 3.0);
  }
  /* Ladeene Avenue */
  sheet(S.asphalt, LADEENE.w - LADEENE.r, LADEENE.e + LADEENE.r, ROAD.n, ROAD.n + LADEENE.r, 1.2, (E, N) => g(E, N) + (out(E, N) > 0 ? -0.06 : 0.004), () => W3(0.9), 2.6); sheet(S.asphalt, LADEENE.w, LADEENE.e, ROAD.n + LADEENE.r, 70, 2.2, g, () => W3(0.9), 2.6); sheet(S.asphalt, LADEENE.w, LADEENE.e, 70, LADEENE.n, 9, g, () => W3(0.9), 2.6);

  /* the kerbs: their faces and tops. Red before the storage from where the minivan stands to the office (IMG_1310, 1311) */
  const PALE = [0.86, 0.82, 0.70], RED = [0.66, 0.20, 0.145], bar = (a, b, N, dir, col) => { const F = S.concrete; F.quad(...(dir > 0 ? [[a, g(a, N) - 0.02, -N], [b, g(b, N) - 0.02, -N], [b, up(b, N), -N - 0.02], [a, up(a, N), -N - 0.02]] : [[b, g(b, N) - 0.02, -N], [a, g(a, N) - 0.02, -N], [a, up(a, N), -N + 0.02], [b, up(b, N), -N + 0.02]]), { col, cell: 1.2, us: 3 }); const m = N + dir * 0.16; F.quad(...(dir > 0 ? [[a, up(a, N), -N - 0.02], [b, up(b, N), -N - 0.02], [b, up(b, m), -m], [a, up(a, m), -m]] : [[b, up(b, N), -N + 0.02], [a, up(a, N), -N + 0.02], [a, up(a, m), -m], [b, up(b, m), -m]]), { col, cell: 1.2, us: 3 }); };
  const kerb = (a, b, N, dir, col, s = 6) => { for (let E = a; E < b - 0.01; E += s) bar(E, Math.min(b, E + s), N, dir, col); };
  kerb(LADEENE.e + LADEENE.r, 23.6, ROAD.n, 1, PALE, 2); kerb(29, 236, ROAD.n, 1, PALE, 9); kerb(-620, LADEENE.w - LADEENE.r, ROAD.n, 1, PALE, 12); kerb(-27.2, -11.2, ROAD.s, -1, RED, 2); kerb(-11.2, 23.6, ROAD.s, -1, PALE, 2); kerb(-57.4, -27.2, ROAD.s, -1, PALE, 3); kerb(-620, -64, ROAD.s, -1, PALE, 12); kerb(29, 236, ROAD.s, -1, PALE, 9);
  for (const sg of [1, -1]) { const c = [sg > 0 ? LADEENE.e + LADEENE.r : LADEENE.w - LADEENE.r, ROAD.n + LADEENE.r]; for (let i = 0; i < 10; i++) { const P = t => { const a = t * Math.PI / 2; return [c[0] - sg * LADEENE.r * Math.sin(a), c[1] - LADEENE.r * Math.cos(a)]; }, p = P(i / 10), q = P((i + 1) / 10), [A, B] = sg > 0 ? [q, p] : [p, q], hi = 0.004; S.concrete.quad([A[0], g(...A) - 0.02, -A[1]], [B[0], g(...B) - 0.02, -B[1]], [B[0], up(...B) + hi, -B[1]], [A[0], up(...A) + hi, -A[1]], { col: PALE, cell: 2 }); } }
  for (const [E, s] of [[LADEENE.e, 1], [LADEENE.w, -1]]) for (let N = ROAD.n + LADEENE.r; N < 200; N += 8) { const a = N, b = N + 8, P = s > 0 ? [[E, b], [E, a]] : [[E, a], [E, b]]; S.concrete.quad([E, g(...P[0]), -P[0][1]], [E, g(...P[1]), -P[1][1]], [E + s * 0.02, up(...P[1]), -P[1][1]], [E + s * 0.02, up(...P[0]), -P[0][1]], { col: PALE, cell: 3 }); }

  /* the north side: the parkway — bark and bare earth round the trees, thin grass between (IMG_1308) —, the walk, the lawn */
  const bare = (E, N) => Math.max(...WILGAS.map(([e, t]) => step(1.9, 0.7, Math.hypot((E - e) * 0.75, N - t) + 0.9 * (n(E, N, 1.1) - 0.5)))), GRASS = [0.82, 0.86, 0.50], DRY = [0.9, 0.80, 0.46];
  const corner = LADEENE.e + 0.6;   // the park's corner
  for (const [a, b, c] of [[-46, 14, 0.42], [-62.9, -46, 1.2], [14, 23.6, 1.2]]) {
    sheet(S.lawn, a, b, ROAD.n + 0.16, 3.55, c, (E, N) => up(E, N) + 0.02 * n(E, N, 0.9) - 0.09 * bare(E, N), (E, N) => mix(GRASS, DRY, clamp(1.6 * n(E, N, 1.7) - 0.35)), 1.1);
    sheet(S.earth, a, b, ROAD.n + 0.16, 3.55, c, (E, N) => up(E, N) - 0.075 + 0.085 * bare(E, N) + 0.03 * n(E, N, 0.5), () => [1, 0.94, 0.84], 0.9);
    sheet(S.concrete, a, b, 3.55, 4.8, Math.min(c, 0.7), (E, N) => up(E, N) + 0.004, (E, N) => W3(0.80 + 0.16 * n(E, N, 3)), 1.52);
  }
  const lawn = (E, N) => { const t = clamp(1.7 * n(E, N, 6) - 0.4); const k = (1 - 0.45 * step(4.8, 9, N)) * (1 - 0.96 * step(5, 14, N) * step(-24, -6, E)); return mix([0.60, 0.68, 0.42], [0.82, 0.79, 0.52], t).map(v => v * k); };
  sheet(S.lawn, -46, 12, 4.8, 30, 1.0, up, lawn, 1.5); sheet(S.lawn, corner, -46, 4.8, 50.5, 2.4, up, lawn, 1.5); sheet(S.lawn, 12, PARK.e, 4.8, 50.5, 2.2, up, lawn, 1.5); sheet(S.lawn, -46, 12, 30, 50.5, 2.4, up, lawn, 1.5); sheet(S.lawn, -27.6, PARK.e, 50.5, 195, 6, up, lawn, 1.5); sheet(S.lawn, corner, -27.6, 76.5, 195, 6, up, lawn, 1.5);
  sheet(S.asphalt, PARK.lot[0], PARK.lot[1], PARK.lot[2], PARK.lot[3], 2.6, up, () => W3(0.86), 2.6);
  /* the corner by Ladeene, the walk along it */
  sheet(S.concrete, corner, -62.9, ROAD.n, 4.8, 0.9, (E, N) => up(E, N) - (out(E, N) < 0.12 ? 0.3 : 0), () => W3(0.86), 1.52); sheet(S.concrete, corner + 0.8, corner + 2.2, 4.8, 195, 4, (E, N) => up(E, N) + 0.012, () => W3(0.86), 1.52);

  /* the west side of Ladeene: before each house its drive of pale concrete and a piece of lawn (IMG_1308) */
  sheet(S.concrete, -92.5, LADEENE.w - 0.1, 5.2, 195, 2.4, up, () => W3(0.84), 1.6); sheet(S.concrete, -100, LADEENE.w - 1, ROAD.n + 0.1, 5.2, 1.6, (E, N) => up(E, N) - (out(E, N) < 0.12 ? 0.3 : 0), () => W3(0.84), 1.52);
  for (let N = 13; N < 190; N += 13.4) sheet(S.lawn, -90, -84.6, N, N + 5.2, 2.6, (E, m) => up(E, m) + 0.03, () => [0.62, 0.70, 0.34], 1.5); sheet(S.lawn, -620, -92.5, 1.41, 195, 16, (E, N) => up(E, N) - 0.03, () => [0.5, 0.54, 0.3], 1.5);

  /* the south side: grass, the walk, grass up to the bark and the shrubs by the wall (IMG_1311) */
  for (const [a, b, c] of [[-46, 14, 0.62], [-57.4, -46, 1.4], [14, 23.6, 1.6]]) {
    const far = (E, N) => mix([0.60, 0.68, 0.34], [0.72, 0.68, 0.40], clamp(1.7 * n(E, N, 6) - 0.4)).map(v => v * (0.50 - 0.22 * step(-15, -18, N))); sheet(S.lawn, a, b, -15.0, ROAD.s - 0.16, c, up, far, 1.2); sheet(S.concrete, a, b, -16.3, -15.0, c, (E, N) => up(E, N) + 0.006, () => W3(0.30), 1.52); sheet(S.lawn, a, b, -18.6, -16.3, c, up, far, 1.2); sheet(S.earth, a, b, -23, -18.6, c, up, () => [0.16, 0.14, 0.11], 0.9);
  }
  sheet(S.concrete, -64, -57.4, -20.5, ROAD.s, 1.2, (E, N) => g(E, N) + KERB * step(ROAD.s, -15, N), () => W3(0.86), 1.6); sheet(S.asphalt, -64.5, 23.6, -60, -20.5, 6, (E, N) => up(E, N) - 0.02, () => W3(0.8), 2.6);
  sheet(S.lawn, -620, -64, -60, ROAD.s - 0.16, 9, up, () => [0.55, 0.56, 0.3], 1.5); sheet(S.concrete, -110, -64, -16.2, -14.9, 3, (E, N) => up(E, N) + 0.02, () => W3(0.82), 1.52);
  /* behind him: the medical building's car park to the south, the arts school's drive to the north */
  sheet(S.asphalt, 23.6, 236, -60, ROAD.s - 0.16, 6, (E, N) => up(E, N) - 0.02, () => W3(0.34), 2.6); sheet(S.lawn, 29, 110, -15.6, ROAD.s - 0.17, 3, (E, N) => up(E, N) + 0.03, (E, N) => lawn(E, N).map(v => v * 0.45), 1.5); sheet(S.asphalt, 23.6, 41, ROAD.n + 0.1, 100, 4, (E, N) => up(E, N) - 0.03, () => W3(0.34), 2.6); sheet(S.concrete, 41, 236, ROAD.n + 0.16, 14, 3, up, () => W3(0.34), 1.6); sheet(S.lawn, PARK.e, 236, 14, 195, 9, (E, N) => up(E, N) - 0.05, () => [0.22, 0.22, 0.13], 1.5);
  /* roots over the ground at the second tree, a length of them toward the walk (IMG_1308) */
  { const [E, N] = WILGAS[1], col = [0.62, 0.50, 0.40], y = up(E, N); for (const [a, l, r] of [[0.15, 1.5, 0.06], [0.9, 2.3, 0.05], [2.4, 1.1, 0.06], [3.5, 1.3, 0.05], [5.2, 0.9, 0.07]]) { let p = [E + Math.cos(a) * 0.12, y + 0.05, -(N + Math.sin(a) * 0.12)]; for (let i = 1; i <= 6; i++) { const t = i / 6, b = a + 0.25 * Math.sin(i * 1.7), q = [E + Math.cos(b) * (0.12 + l * t), y + 0.05 - 0.075 * t, -(N + Math.sin(b) * (0.12 + l * t))]; S.bark.bar(p, q, r * (1.1 - t), r * (0.98 - t * 0.9), 7, { col, cell: 0.3 }); p = q; } } }
  /* the round iron cover in the roadway (all four pictures), a few leaves and two scraps in the gutter */
  { const [E, N] = [-10.9, -4.6], y = g(E, N) + 0.006, P = [], T = [], k = 20; P.push([E, y, -N]); for (let i = 0; i < k; i++) { const a = i / k * 6.2832; P.push([E + 0.42 * Math.cos(a), y, -(N + 0.42 * Math.sin(a))]); T.push([0, i + 1, (i + 1) % k + 1]); } S.asphalt.poly(P, T, [0, 1, 0], p => [p[0], p[2]], [0.42, 0.40, 0.37]); }
  const G = rng(5); for (let i = 0; i < 260; i++) { const E = -30 + 42 * G(), N = ROAD.n - 0.05 - 1.5 * G() ** 2.4, r = 0.02 + 0.03 * G(), a = G() * 6.3, y = floorAt(E, N) + 0.012, c = 0.55 + 0.6 * G(); S.earth.quad([E - r * Math.cos(a), y, -N + r * Math.sin(a)], [E - r * 0.3 * Math.sin(a), y, -N - r * 0.3 * Math.cos(a)], [E + r * Math.cos(a), y, -N - r * Math.sin(a)], [E + r * 0.3 * Math.sin(a), y, -N + r * 0.3 * Math.cos(a)], { col: [c, c * 0.84, c * 0.5], n: [0, 1, 0] }); }
  for (const [E, N, r] of [[-8.9, 1.0, 0.07], [-9.25, 1.08, 0.05], [-7.3, -1.0, 0.03], [TRUCK[0] + 2.1, 0.4, 0.03]]) { const y = g(E, N) + 0.03; S.paint.quad([E - r, y, -N + r * 0.7], [E + r, y + 0.02, -N + r], [E + r * 0.8, y, -N - r * 0.8], [E - r, y + 0.015, -N - r], { col: [0.9, 0.88, 0.8] }); }
}
export { THREE };
