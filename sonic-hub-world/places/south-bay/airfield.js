/* The airport's south side as he saw it from the window of his floor, over Imperial Highway and the freeway (IMG_6737, 29/4/2021): freighters
   on their stands before the long shed, the rows of containers beside them, the white hall of 1929 with its tower and its red tiles.

   SEEN: where the stands lie, how long the aircraft are, the blocks of containers, the hall's roof: the aerial picture (NAIP 2022, read by eye to a
   metre); two aircraft nose to the west one behind the other, white, the tower at the hall's south-west corner with its open top and its dome, the
   tall round window: his picture. GUESSED: which stands were taken on which day; the single boxes; the hall's other sides. The aircraft are of no
   maker's type and carry no name, no colours of an airline (theirs in the picture are left out). */
import * as THREE from 'three';
import { Acc } from '../../engine/world/sitekit.js';

const C = c => new THREE.Color(c), WHITE = C('#e9e9e6'), BELLY = C('#b9bcbf'), DARK = C('#23282e'), ENG = C('#c9cbcc'), STUCCO = C('#ece7da'), TILE = C('#a9583c'), ROOF = C('#c9c5bb'), SHADE = C('#6b6358');
/** where the aircraft stand: nose, the middle line's z, length, span, the height of the fin */
const JETS = [[815, -1153.6, 54, 46, 16.6], [813, -1213.8, 60, 51, 17.4], [812, -1032.4, 60, 51, 17.4]];
/** blocks of containers: x0, z0, x1, z1, how high, colours */
const BOXES = [[811, -1254, 824, -1229, 0.5, ['#a35a4c', '#97544a']], [828, -1251, 842, -1229, 0.5, ['#a35a4c']], [846, -1246, 859, -1229, 0.5, ['#a35a4c', '#8f5046']], [863, -1242, 876, -1229, 0.5, ['#a35a4c']], [822, -1210, 846, -1199, 1.6, ['#b9bcbd', '#9da3a8']], [811, -1137, 824, -1110, 0.6, ['#8f9294', '#7f8486']], [827, -1132, 840, -1110, 0.6, ['#8f9294']],
  [845, -1078, 859, -1071, 1.6, ['#7f97ab', '#b0b6b8']], [811, -1068, 838, -1045, 0.5, ['#b7b0a0', '#a59d8e']], [894, -1016, 929, -1004, 1.6, ['#8d9aa8', '#a9b0b5', '#7a828c']], [947, -1115, 983, -1078, 1.6, ['#aab4bd', '#c4c8c9', '#8195a8']], [946, -1064, 968, -1054, 1.6, ['#c9b88f', '#b9bcbd', '#7f97ab']], [792, -1064, 803, -1010, 0.5, ['#c6bfae', '#b0a898']], [946, -1032, 982, -1016, 1.6, ['#aab4bd', '#c4c8c9']]];
const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

/** an aircraft with two engines under its wings and one at its tail, nose to the west: rings along the body, thin wings */
function jet(A, [x, z, L, span, fin]) {
  const r = 3.0, y = 5.1, N = 12, P = [[0, 0.02, -0.9], [0.012, 0.30, -0.7], [0.035, 0.62, -0.35], [0.075, 0.90, -0.08], [0.12, 1, 0], [0.70, 1, 0], [0.80, 0.90, 0.25], [0.90, 0.62, 0.8], [0.97, 0.30, 1.35], [1, 0.08, 1.7]];
  const ring = ([t, k, up]) => Array.from({ length: N }, (_, i) => { const a = i / N * Math.PI * 2; return [x + t * L, y + up + Math.cos(a) * r * k, z + Math.sin(a) * r * k]; });
  for (let i = 0; i + 1 < P.length; i++) { const a = ring(P[i]), b = ring(P[i + 1]); for (let j = 0; j < N; j++) { const q = (j + 1) % N, m = Math.cos((j + 0.5) / N * Math.PI * 2); A.quad(a[j], b[j], b[q], a[q], m < -0.45 ? BELLY : i === 2 && m > 0.45 ? DARK : WHITE); } }
  const plate = (pts, t, k) => { const up = pts.map(p => [p[0], p[1] + t / 2, p[2]]), dn = pts.map(p => [p[0], p[1] - t / 2, p[2]]), s = (pts[1][0] - pts[0][0]) * (pts[2][2] - pts[0][2]) - (pts[1][2] - pts[0][2]) * (pts[2][0] - pts[0][0]) < 0; A.quad(...(s ? up : [...up].reverse()), k); A.quad(...(s ? [...dn].reverse() : dn), BELLY); for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; A.quad(dn[i], dn[j], up[j], up[i], BELLY); A.quad(up[i], up[j], dn[j], dn[i], BELLY); } };
  for (const s of [-1, 1]) {
    plate([[x + L * 0.33, y - 1.5, z + s * 2.2], [x + L * 0.53, y - 1.5, z + s * 2.2], [x + L * 0.59, y + 0.6, z + s * span / 2], [x + L * 0.555, y + 0.6, z + s * span / 2]], 0.7, WHITE);
    plate([[x + L * 0.86, y + 1.0, z + s * 1.2], [x + L * 0.945, y + 1.0, z + s * 1.2], [x + L * 0.985, y + 1.7, z + s * span * 0.19], [x + L * 0.955, y + 1.7, z + s * span * 0.19]], 0.35, WHITE);
    const ex = x + L * 0.31, ez = z + s * span * 0.19; for (let j = 0; j < 10; j++) { const a = j / 10 * Math.PI * 2, b = (j + 1) / 10 * Math.PI * 2, p = (t, q, k) => [ex + t, 2.35 + Math.cos(q) * k, ez + Math.sin(q) * k]; A.quad(p(0, a, 1.35), p(4.4, a, 1.15), p(4.4, b, 1.15), p(0, b, 1.35), ENG); A.tri(p(0.15, 0, 0), p(0.05, b, 1.25), p(0.05, a, 1.25), DARK); }
    A.box(ex + 1.2, 3.4, ez - 0.2, ex + 4.6, y - 0.6, ez + 0.2, WHITE);
  }
  const f = [[x + L * 0.80, y + 2.4], [x + L * 0.93, y + 2.9], [x + L * 0.995, fin], [x + L * 0.955, fin]]; for (const s of [-1, 1]) { const q = f.map(([u, v]) => [u, v, z + s * 0.22]); A.quad(...(s > 0 ? q : [...q].reverse()), WHITE); }
  for (let j = 0; j < 10; j++) { const a = j / 10 * Math.PI * 2, b = (j + 1) / 10 * Math.PI * 2, p = (t, q, k) => [x + L * 0.845 + t, y + 4.6 + Math.cos(q) * k, z + Math.sin(q) * k]; A.quad(p(0, a, 1.3), p(L * 0.13, a, 0.9), p(L * 0.13, b, 0.9), p(0, b, 1.3), ENG); }
  for (const [t, w] of [[0.09, 0.5], [0.47, 2.6]]) for (const s of w > 1 ? [-1, 1] : [0]) { A.box(x + L * t - 0.15, 0, z + s * w - 0.15, x + L * t + 0.15, y - 2, z + s * w + 0.15, ENG); A.box(x + L * t - (w > 1 ? 1.3 : 0.5), 0, z + s * w - 0.55, x + L * t + (w > 1 ? 1.3 : 0.5), 1.1, z + s * w + 0.55, DARK); }
}
/** the white hall of 1929: two long roofs under tiles before and behind, a flat one between, the square tower */
function hall(A) {
  const x0 = 946.5, x1 = 991.5, z0 = -1204.5, z1 = -1159.5, h = 10.4;
  A.box(x0, 0, z0 + 5, x1, h, z1 - 5, STUCCO, 'y'); A.box(x0 - 0.5, h, z0 + 5, x1 + 0.5, h + 1.1, z1 - 5, STUCCO, 'y'); A.quad([x0, h + 1.12, z1 - 5], [x1, h + 1.12, z1 - 5], [x1, h + 1.12, z0 + 5], [x0, h + 1.12, z0 + 5], ROOF);
  for (const [a, b] of [[z1 - 5.4, z1], [z0, z0 + 5.4]]) {                                                    // the low wings along its south and its north side, their tiles
    A.box(x0, 0, a, x1, 5.2, b, STUCCO, 'yY'); const m = (a + b) / 2; A.quad([x0 - 0.6, 5.0, b + 0.6], [x1 + 0.6, 5.0, b + 0.6], [x1 + 0.6, 7.6, m], [x0 - 0.6, 7.6, m], TILE); A.quad([x1 + 0.6, 5.0, a - 0.6], [x0 - 0.6, 5.0, a - 0.6], [x0 - 0.6, 7.6, m], [x1 + 0.6, 7.6, m], TILE); A.tri([x0, 5.0, a], [x0, 5.0, b], [x0, 7.6, m], STUCCO); A.tri([x1, 5.0, b], [x1, 5.0, a], [x1, 7.6, m], STUCCO);
  }
  const arch = (cx, w, y0, y1, zf, k, n = 8) => { const r = w / 2; A.quad([cx - r, y0, zf], [cx + r, y0, zf], [cx + r, y1 - r, zf], [cx - r, y1 - r, zf], k); for (let i = 0; i < n; i++) { const a = i / n * Math.PI, b = (i + 1) / n * Math.PI; A.tri([cx, y1 - r, zf], [cx + Math.cos(a) * r, y1 - r + Math.sin(a) * r, zf], [cx + Math.cos(b) * r, y1 - r + Math.sin(b) * r, zf], k); } };
  for (let i = 0; i < 7; i++) arch(x0 + 11 + i * 5.2, 2.6, 0.4, 4.0, z1 + 0.05, SHADE);
  for (const s of [0, 1, 2, 3]) A.box(x0 - 0.06, 1.2, z0 + 9 + s * 8.4, x0, 8.8, z0 + 14.2 + s * 8.4, SHADE, 'X');
  /* the tower */
  const tx = x0 - 0.8, tz = z1 - 6.2, w = 6.4; A.box(tx, 0, tz, tx + w, 14.0, tz + w, STUCCO, 'y'); A.box(tx - 0.35, 14.0, tz - 0.35, tx + w + 0.35, 14.5, tz + w + 0.35, STUCCO); A.box(tx + 0.7, 14.5, tz + 0.7, tx + w - 0.7, 18.2, tz + w - 0.7, STUCCO, 'y'); A.box(tx + 0.45, 18.2, tz + 0.45, tx + w - 0.45, 18.6, tz + w - 0.45, STUCCO);
  arch(tx + w / 2, 1.9, 14.9, 17.8, tz + w - 0.65, SHADE); { const k = tx + 0.65; for (const [a, b] of [[tz + w / 2 - 0.95, tz + w / 2 + 0.95]]) A.quad([k, 14.9, a], [k, 14.9, b], [k, 17.4, b], [k, 17.4, a], SHADE); }
  arch(tx + w / 2, 1.5, 3.4, 6.4, tz + w + 0.05, SHADE); arch(tx + w / 2, 1.2, 9.0, 11.6, tz + w + 0.05, SHADE);
  const cx = tx + w / 2, cz = tz + w / 2, R = 2.35; for (let j = 0; j < 3; j++) for (let i = 0; i < 10; i++) { const a = i / 10 * 6.2832, b = (i + 1) / 10 * 6.2832, p = j / 3 * 1.5708, q = (j + 1) / 3 * 1.5708, P = (t, u) => [cx + Math.cos(t) * Math.cos(u) * R, 18.6 + Math.sin(u) * R, cz - Math.sin(t) * Math.cos(u) * R]; A.quad(P(a, p), P(b, p), P(b, q), P(a, q), STUCCO); }
}
export function buildAirfield({ scene }) {
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.62 }), wall = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.88 }), J = Acc(3), H = Acc(3), B = Acc(3), R = rng(77);
  for (const j of JETS) jet(J, j); hall(H);
  for (const [x0, z0, x1, z1, h, k] of BOXES) for (let z = z0; z < z1 - 1; z += 3.0) { if (h > 1 && R() < 0.1) continue; for (let x = x0; x < x1 - 1; x += 4.2) { if (R() < 0.14) continue; const c = C(k[Math.floor(R() * k.length)]).multiplyScalar(0.9 + 0.2 * R()), hh = h * (0.9 + 0.3 * R()); B.box(x, 0, z, x + 3.3, hh, z + 2.2, c, 'y'); } }
  for (const [A, m, n] of [[J, mat, 'airfield jets'], [H, wall, 'airfield hall'], [B, wall, 'airfield boxes']]) scene.add(A.mesh(m, n));
  return {};
}
