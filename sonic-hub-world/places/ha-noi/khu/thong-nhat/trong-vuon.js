/* What stands inside the park where his own pictures of 2007 to 2013 show it (data/khu/trong_vuon.py has its ground and its places, data/khu/EVIDENCE.md which picture says what).

   The green frames: 10/4/2011, 22/4/2012 (and 17/5/2009): square posts of iron on feet of cement, two beams one under the other from post to post, thin bars both ways overhead, trees that grow up through them; how many
   frames there are and how they lie to each other: read off the pictures' depth, not measured. The stage at the corner square: from the air (5/11/2002, 13/10/2008, 19/6/2012, 17/12/2014): a gabled roof of brown
   sheet, since the works steps and white wings before it; what is under the roof is guessed. The edge of the lake since the works: a band of flat stones and a slope of cement: 9/5/2013. The white lamps by the bridge to the
   island, the red banners at Tết: 17/2/2013. */
import { BRIDGES } from './ho.js';
const GREEN = '#1f3f32', T2 = 2 * Math.PI;

/** the frames over the terrace: khung: [middle x, z, the way it runs, length, width] */
export function frames(S, D) {
  const p = S.pile(), H = 2.86; for (const [x, z, ux, uz, L, W] of D.lines.khung) {
    p.at(x, z, ux, uz); const n = Math.round(L / 2.4), s = L / n, w = W / 2; for (let i = 0; i <= n; i++) for (const d of [-w, w]) { const a = -L / 2 + i * s; p.wear('steel', GREEN).box(a - 0.09, 0.05, d - 0.09, a + 0.09, H + 0.2, d + 0.09, 'u').wear('concrete', '#8b867a').box(a - 0.22, 0, d - 0.22, a + 0.22, 0.13, d + 0.22); }
    p.wear('steel', GREEN); for (const d of [-w, w]) { p.box(-L / 2, H - 0.1, d - 0.05, L / 2, H, d + 0.05, '').box(-L / 2, H - 0.42, d - 0.03, L / 2, H - 0.36, d + 0.03, ''); for (let i = 0; i < n; i++) { const a = -L / 2 + i * s; for (let k = 0; k < 4; k++) { const u = a + s * (k + 0.1) / 4, v = a + s * (k + 0.9) / 4; p.pipe([[u, k % 2 ? H - 0.1 : H - 0.37, d], [v, k % 2 ? H - 0.37 : H - 0.1, d]], 0.012, 3); } } }
    for (let i = 0; i <= n; i++) { const a = -L / 2 + i * s; p.box(a - 0.05, H - 0.1, -w, a + 0.05, H, w, '').box(a - 0.03, H - 0.42, -w, a + 0.03, H - 0.36, w, ''); for (const e of [-1, 1]) p.pipe([[a, H - 0.62, e * w], [a, H - 0.12, e * (w - 0.55)]], 0.02, 4); }
    for (let d = -w + 0.7; d < w - 0.3; d += 0.72) p.box(-L / 2 - 0.2, H + 0.01, d - 0.018, L / 2 + 0.2, H + 0.045, d + 0.018, ''); for (let a = -L / 2 + s / 2; a < L / 2; a += s / 2) p.box(a - 0.018, H + 0.045, -w - 0.2, a + 0.018, H + 0.08, w + 0.2, '');
  } return S.mesh(p, 'the green frames');
}
/** the corner square's stage; its front looks north-west over the square */
export function stage(S, D, when) {
  const [x, z, ux, uz, W, L] = D.lines.sankhau, w = W / 2, l = L / 2, p = S.pile().at(x, z, -ux, -uz), now = when >= 2010.8, E = 5.0, R = 6.7, F = 1.0;
  p.wear('concrete', now ? '#cfcabd' : '#aaa496').box(-w + 0.4, 0, -l + 0.4, w - 0.4, F, l - 2.6, 'u').wear('slabs', now ? '#c7a596' : '#9d988c').flat(-w + 0.4, -l + 0.4, w - 0.4, l - 2.6, F + 0.005);
  for (const a of [-w + 0.6, -w / 3 + 0.1, w / 3 - 0.1, w - 0.6]) for (const d of [-l + 0.6, l - 2.9]) p.wear('steel', '#5f6a6e').box(a - 0.1, d > 0 ? F : 0, d - 0.1, a + 0.1, E + 0.5, d + 0.1, 'ut');
  p.wear('plaster', '#d9d3c0').box(-w + 0.5, F, -l + 0.4, w - 0.5, E, -l + 0.62).wear('cloth', '#7e2b2b', { sky: 0.7, sun: 0.4 }).face(-w + 1.4, F + 0.3, w - 1.4, E - 0.5, -l + 0.66).wear('plaster', '#cbc4b0'); for (const e of [-1, 1]) p.box(e > 0 ? w - 0.62 : -w + 0.4, F, -l + 0.6, e > 0 ? w - 0.4 : -w + 0.62, E, -l + 4.2);
  // a gabled roof, its ridge along the front
  p.wear('sheet', '#6f5a53').quad([-w, E, l], [w, E, l], [w, R, 0], [-w, R, 0]).quad([w, E, -l], [-w, E, -l], [-w, R, 0], [w, R, 0]).wear('sheet', '#4b4340').shade(0.4, 0).quad([w, E - 0.05, l], [-w, E - 0.05, l], [-w, R - 0.05, 0], [w, R - 0.05, 0]).quad([-w, E - 0.05, -l], [w, E - 0.05, -l], [w, R - 0.05, 0], [-w, R - 0.05, 0]).shade(1).wear('sheet', '#8c857a'); for (const e of [-1, 1]) { const q = [[e * w, E, l], [e * w, E, -l], [e * w, R, 0], [e * w, R, 0]]; p.quad(...(e > 0 ? q : [q[1], q[0], q[3], q[2]])); } p.wear('sheet', now ? '#e9e5da' : '#7d6a60').box(-w, E - 0.42, l - 0.04, w, E + 0.02, l, '');
  if (now) { p.wear('washed', '#efece2'); for (let k = 0; k < 6; k++) p.box(-w + 1.2, 0, l - 2.6 + k * 0.36, w - 1.2, F - (k + 1) * F / 7, l - 2.6 + (k + 1) * 0.36, 'uk'); for (const e of [-1, 1]) { const a = e > 0 ? w - 1.2 : -w - 1.4; p.box(a, 0, l - 4.6, a + 2.6, F + 0.35, l - 0.2, 'u').wear('hedge', '#dbe6bd').box(a + 0.25, F + 0.35, l - 4.3, a + 2.35, F + 0.7, l - 0.5, 'u').wear('washed', '#efece2'); p.wear('plain', '#1d2023').box(e > 0 ? w - 2.5 : -w + 1.5, F, l - 4.4, e > 0 ? w - 1.5 : -w + 2.5, F + 1.7, l - 3.6).wear('washed', '#efece2'); } }
  else for (let k = 0; k < 4; k++) for (const e of [-1, 1]) p.wear('concrete', '#a49e90').box(e > 0 ? w - 0.4 : -w + 0.4 - 1.4, 0, -1 + k * 0.32, e > 0 ? w + 1 : -w + 0.4, F - (k + 1) * F / 5, -1 + (k + 1) * 0.32, 'u');
  return S.mesh(p, 'the stage');
}
export const stageNet = D => { const [x, z, ux, uz, W, L] = D.lines.sankhau, v = [-uz, ux], q = (a, b) => [x + ux * a + v[0] * b, z + uz * a + v[1] * b]; return [1, 0, [...q(-W / 2 - 1.4, -L / 2), ...q(W / 2 + 1.4, -L / 2), ...q(W / 2 + 1.4, L / 2), ...q(-W / 2 - 1.4, L / 2)]]; };
/** the low clipped hedge between the square's tiles and its lawns */
export function hedges(S, D) {
  const p = S.pile().at(0, 0), w = 0.17, h = 0.36; p.wear('hedge', '#d8e4b8'); for (const l of D.lines.hangrao) { const P = []; for (let i = 0; i < l.length; i += 2) P.push([l[i], l[i + 1]]); const N = P.map((q, i) => { const a = P[Math.max(0, i - 1)], b = P[Math.min(P.length - 1, i + 1)], m = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [-(b[1] - a[1]) / m, (b[0] - a[0]) / m]; }); let run = 0;
    for (let i = 0; i + 1 < P.length; i++) { const [a, b] = [P[i], P[i + 1]], [m, n] = [N[i], N[i + 1]], u = Math.hypot(b[0] - a[0], b[1] - a[1]), R = [a[0] - m[0] * w, a[1] - m[1] * w], L = [a[0] + m[0] * w, a[1] + m[1] * w], R2 = [b[0] - n[0] * w, b[1] - n[1] * w], L2 = [b[0] + n[0] * w, b[1] + n[1] * w], uv = [[run, 0], [run + u, 0], [run + u, h], [run, h]]; p.quad([L[0], 0.1, L[1]], [L2[0], 0.1, L2[1]], [L2[0], 0.1 + h, L2[1]], [L[0], 0.1 + h, L[1]], uv).quad([R2[0], 0.1, R2[1]], [R[0], 0.1, R[1]], [R[0], 0.1 + h, R[1]], [R2[0], 0.1 + h, R2[1]], uv).quad([L[0], 0.1 + h, L[1]], [L2[0], 0.1 + h, L2[1]], [R2[0], 0.1 + h, R2[1]], [R[0], 0.1 + h, R[1]], uv); run += u; } }
  return S.mesh(p, 'the low hedge');
}
/** the slope round the lake: ke: rings [side, x, z on the walk's edge, x, z in the water, …] */
export function slope(S, D) {
  const p = S.pile().at(0, 0), flat = [0, 1, 0]; for (const r of D.lines.ke) { const n = (r.length - 1) / 4, q = i => { i = 1 + 4 * (i % n); return [[r[i], 0.075, r[i + 1]], [r[i + 2], -0.98, r[i + 3]]]; }; let run = 0; for (let i = 0; i < n; i++) { const [a, A] = q(i), [b, B] = q(i + 1), t = 0.62 / 1.9, y = 0.122, i0 = [a[0] - (A[0] - a[0]) * t, y, a[2] - (A[2] - a[2]) * t], i1 = [b[0] - (B[0] - b[0]) * t, y, b[2] - (B[2] - b[2]) * t], o0 = [a[0], y, a[2]], o1 = [b[0], y, b[2]], u = Math.hypot(b[0] - a[0], b[2] - a[2]), up = (b[0] - a[0]) * (A[2] - a[2]) - (b[2] - a[2]) * (A[0] - a[0]) < 0; p.wear('dagep'); if (up) p.quad(o0, i0, i1, o1, null, flat); else p.quad(o1, i1, i0, o0, null, flat); p.wear('doc'); if (up) p.quad(A, a, b, B, [[run, 0], [run, 2.2], [run + u, 2.2], [run + u, 0]]); else p.quad(B, b, a, A, [[run + u, 0], [run + u, 2.2], [run, 2.2], [run, 0]]); run += u; } } return S.mesh(p, 'the slope round the lake');
}
/** the joints across the roads: khe: [x, z, x, z] each */
export function seams(S, D) { const p = S.pile().at(0, 0), k = D.lines.khe; p.wear('plain', '#6f685c'); for (let i = 0; i < k.length; i += 4) { const dx = k[i + 2] - k[i], dz = k[i + 3] - k[i + 1], l = Math.hypot(dx, dz), a = -dz / l * 0.014, b = dx / l * 0.014, y = 0.014; p.quad([k[i] + a, y, k[i + 1] + b], [k[i + 2] + a, y, k[i + 3] + b], [k[i + 2] - a, y, k[i + 3] - b], [k[i] - a, y, k[i + 1] - b], null, [0, 1, 0]); } return S.mesh(p, 'the joints of the roads'); }

/** by the bridge to the island: a white column with five globes on either side of its two ends */
const B = BRIDGES.find(b => b.id === 'cau-dao'), len = Math.hypot(B.b[0] - B.a[0], B.b[1] - B.a[1]), u = [(B.b[0] - B.a[0]) / len, (B.b[1] - B.a[1]) / len], put = (s, q) => [B.a[0] + u[0] * s - u[1] * q, B.a[1] + u[1] * s + u[0] * q];
export const COLUMNS = [-1.3, len + 1.3].flatMap(s => [-1, 1].map(e => put(s, e * (B.w / 2 + 0.5))));
export function columns(S) {
  const p = S.pile(), W = '#ece8dc', G = [[0, 0, 4.2], ...[0, 1, 2, 3].map(k => [Math.cos(k * Math.PI / 2 + 0.5) * 0.48, Math.sin(k * Math.PI / 2 + 0.5) * 0.48, 3.92])]; for (const [x, z] of COLUMNS) { p.at(x, z, u[0], u[1]).wear('washed', '#d9d4c6').box(-0.42, 0, -0.42, 0.42, 0.24, 0.42).box(-0.3, 0.24, -0.3, 0.3, 0.7, 0.3).wear('plaster', W).turn(0, 0, [[0.27, 0.7], [0.27, 0.78], [0.19, 0.9], [0.17, 0.96], [0.125, 3.3], [0.2, 3.42], [0.2, 3.5], [0.08, 3.62], [0.06, 4.16]], 12); for (const [a, d, b] of G) { if (a || d) p.wear('plaster', W).pipe([[0, 3.55, 0], [a * 0.55, 3.56, d * 0.55], [a * 0.95, 3.7, d * 0.95], [a, 3.9, d]], 0.03, 5); p.turn(a, d, [[0.1, b - 0.04], [0.1, b + 0.02]], 8).wear('plain', '#f7f4ea', { glow: 1 }).turn(a, d, [[0.07, b + 0.01], [0.17, b + 0.1], [0.195, b + 0.21], [0.15, b + 0.34], [0, b + 0.41]], 9).wear('plaster', W); } } return S.mesh(p, 'the white lamps by the bridge');
}
/** long red banners on poles, down from the bridge along the island's walk */
const FLAGS = [put(-3, 4.6), put(-3, -4.6), put(len + 3.4, 4.4), put(len + 3.4, -4.4), [3520, 1123], [3526.6, 1131.5], [3536, 1137], [3502.4, 1100], [3495.6, 1090]];
export function banners(S) { const p = S.pile(); for (const [x, z] of FLAGS) { p.at(x, z, u[0], u[1]).wear('steel', '#b9b3a4').pipe([[0, 0, 0], [0.02, 1.8, 0.02], [0.1, 3.7, 0.05]], 0.022, 5).wear('cloth', '#d3261d'); const e = [[0.03, 1.15, 0.03], [0.52, 1.0, 0.16], [0.6, 2.5, -0.06], [0.68, 3.55, 0.12], [0.09, 3.6, 0.05], [0.06, 2.4, 0.03]]; for (const q of [[e[0], e[1], e[2], e[5]], [e[5], e[2], e[3], e[4]]]) p.quad(...q).quad(q[1], q[0], q[3], q[2]); } return S.mesh(p, 'the banners'); }
/** where nobody walks: between two posts one does */
export const netOf = (D, when) => [stageNet(D), ...D.lines.khung.flatMap(([x, z, ux, uz, L, W]) => { const n = Math.round(L / 2.4), o = []; for (let i = 0; i <= n; i++) for (const d of [-W / 2, W / 2]) { const a = -L / 2 + i * L / n, X = x + ux * a - uz * d, Z = z + uz * a + ux * d; o.push([0, 0.22, [X, Z, X + 0.01, Z]]); } return o; }), ...(when >= 2010.8 ? D.lines.hangrao.map(l => [0, 0.2, l]) : []), ...(when >= 2010.5 ? COLUMNS.map(([x, z]) => [0, 0.45, [x, z, x + 0.01, z]]) : [])];
export const massesOf = D => { const [x, z, ux, uz, W, L] = D.lines.sankhau, v = [-uz, ux], q = (a, b) => [x + ux * a + v[0] * b, z + uz * a + v[1] * b]; return [[6, [...q(-W / 2, -L / 2), ...q(W / 2, -L / 2), ...q(W / 2, L / 2), ...q(-W / 2, L / 2)]]]; };
