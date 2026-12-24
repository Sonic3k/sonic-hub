/* The lie of the land: slabs of earth with a rounded turf edge, hills that are walked over, mountains that stand behind,
   sea stacks, and the plain boxes that walls and ceilings are cut from. */
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { rand, lerp, clamp, smooth } from './geo.js';

const N = (x, y, z = 0) => Math.sin(x * 1.27 + y * 0.83 + z * 1.9) * 0.5 + Math.sin(x * 2.61 - y * 1.73 + 1.7 + z) * 0.3 + Math.sin(x * 0.53 + y * 2.9 + 4.1) * 0.2;
export const wobble = N;

function grid(cols, rows, f, top) {      // f(i, j) → [x, y, z]
  const p = new Float32Array(cols * rows * 3), t = new Float32Array(cols * rows), uv = new Float32Array(cols * rows * 2), c = new Float32Array(cols * rows * 3).fill(1), idx = [];
  for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) { const q = j * cols + i, v = f(i, j); p[q * 3] = v[0]; p[q * 3 + 1] = v[1]; p[q * 3 + 2] = v[2]; t[q] = v[3] ?? top ?? 0; if (i < cols - 1 && j < rows - 1) idx.push(q, q + 1, q + cols, q + 1, q + cols + 1, q + cols); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setAttribute('top', new THREE.BufferAttribute(t, 1)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

/** a slab from x0 to x1: front face, rounded lip, top, back. rl / rr: its ends stand free and are rounded too */
export function slab(x0, x1, top, bot, o = {}) {
  const zf = o.zf ?? 1.1, zb = o.zb ?? -3, r = Math.min(o.r ?? 0.26, (x1 - x0) / 2.2), amp = o.amp ?? 0.1, sec = [];
  for (let y = bot; y < top - r - 0.05; y += y > top - 3 ? 0.55 : 1.6) sec.push([zf, y]);
  for (let k = 0; k <= 4; k++) { const a = k / 4 * Math.PI / 2; sec.push([zf - r + Math.cos(a) * r, top - r + Math.sin(a) * r]); }
  const m = 6; for (let k = 1; k < m; k++) sec.push([lerp(zf - r, zb + r, k / m), top]);
  for (let k = 4; k >= 0; k--) { const a = k / 4 * Math.PI / 2; sec.push([zb + r - Math.cos(a) * r, top - r + Math.sin(a) * r]); } sec.push([zb, top - 3], [zb, bot]);
  const xs = []; if (o.rl) for (let k = 4; k >= 1; k--) { const a = k / 4 * Math.PI / 2; xs.push([x0 + r * (1 - Math.sin(a)), r * (1 - Math.cos(a))]); }
  const a0 = o.rl ? x0 + r : x0, a1 = o.rr ? x1 - r : x1, n = Math.max(1, Math.round((a1 - a0) / 0.5)); for (let i = 0; i <= n; i++) xs.push([lerp(a0, a1, i / n), 0]);
  if (o.rr) for (let k = 1; k <= 4; k++) { const a = k / 4 * Math.PI / 2; xs.push([x1 - r * (1 - Math.sin(a)), r * (1 - Math.cos(a))]); }
  const cz = (zf + zb) / 2, put = (x, z, y, ins) => { const d = top - y, f = smooth(0.25, 1.4, d) * amp * (z > cz ? 1 : 0.4); const zz = z > cz ? z - ins : z + ins; return [x, y - (d < r + 0.02 ? ins * (1 - d / r * 0.6) : 0), zz + f * N(x, y) + (z > cz ? smooth(2, 9, d) * 0.25 : 0), top]; };
  const parts = [grid(xs.length, sec.length, (i, j) => put(xs[i][0], sec[j][0], sec[j][1], xs[i][1]), top)];
  const side = (x, s) => { const ys = sec.filter(q => q[0] === zf).map(q => q[1]).concat([top - r]); const g = grid(5, ys.length, (i, j) => { const z = lerp(s > 0 ? zf - r : zb + r, s > 0 ? zb + r : zf - r, i / 4), d = top - ys[j]; return [x + s * smooth(0.3, 1.4, d) * amp * 0.6 * N(z * 2, ys[j]), ys[j] - (j === ys.length - 1 ? 0 : 0), z, top]; }, top); return g; };
  if (o.rl) { parts.push(side(x0, -1)); } else if (o.fl) parts.push(side(x0, -1)); if (o.rr) parts.push(side(x1, 1)); else if (o.fr) parts.push(side(x1, 1));
  return mergeGeometries(parts);
}

/** a hill that is walked over: its line at z = 0 is the line of the level */
export function hillMesh(h, seed = 1) {
  const st = 0.5, x0 = h.x0, x1 = h.x1, n = Math.round((x1 - x0) / st), zs = [9, 7, 5.4, 4, 2.9, 2, 1.25, 0.6, 0, -0.7, -1.5, -2.6, -4, -6, -8.5, -12], H = x => { const f = clamp((x - x0) / h.step, 0, h.hs.length - 1.001), i = Math.floor(f); return h.hs[i] + (h.hs[i + 1] - h.hs[i]) * (f - i); };
  return grid(n + 1, zs.length, (i, j) => { const x = lerp(x0, x1, i / n), z = zs[j], a = Math.abs(z), y = H(x), k = z > 0 ? Math.max(0, a - 0.55) : Math.max(0, a - 0.9); let f = z > 0 ? k * 0.62 + k * k * 0.105 : k * 0.34 + k * k * 0.075; f *= 1 + N(x * 0.35 + seed, z * 0.6) * 0.22; const bump = Math.min(1, k * 0.7) * N(x * 0.8, z * 0.9 + seed) * 0.38; return [x + (z > 0 ? N(x * 0.4, z) * 0.1 * k : 0), y - f + bump, z, y]; });
}

/** a mountain behind the road: [middle, height, left foot, right foot] as it was drawn. Folds run down it, and trees
 *  stand where it is not too steep: trees(n) says where. */
export function mountain(cx, h, l, r, z, depth, seed) {
  const Q = rand(seed * 17 + 3), a = Q() * 9, nx = Math.max(18, Math.round((r - l) / 0.9)), nz = 16, k = (32.5 - z) / 32.5, H = h * k, sk = 1.0 + Q() * 0.35;
  const prof = u => { const v = Math.abs(u); return (1 - smooth(0, 1, Math.pow(v, sk))) * 0.78 + (1 - v) * 0.22; }, mid = (l + r) / 2, sx = x => mid + (x - mid) * (1 + (k - 1) * 0.75);
  const at = (x, w) => { const u = x < cx ? (x - cx) / (cx - l + 1.5) : (x - cx) / (r - cx + 1.5), q = Math.pow(1 - w * w, 0.72), t = prof(clamp(u, -1, 1)), down = 1 - q, f = Math.sin(x * 0.95 + a + Math.sin(x * 0.31 + a) * 2.2 + w * 1.4) * 0.5 + Math.sin(x * 2.1 - a + w * 2.6) * 0.22, bump = N(x * 0.34 + a, w * 2 + a) * 0.6 + N(x * 1.1 + a, w * 4.4) * 0.2; const y = t * (0.30 + 0.70 * q) * q * H + (f * down * 0.9 + bump * 0.7) * Math.min(1, H * 0.13) * Math.min(1, q * 2) * (0.5 + t); return [sx(x) + N(w * 3, x * 0.3) * 0.5, Math.max(-3.5, y - 1.7 - (1 - q) * 2.2), z - w * depth + f * down * 0.9, y]; };
  const g = grid(nx + 1, nz + 1, (i, j) => at(lerp(l - 1.5, r + 1.5, i / nx), lerp(-1, 1, j / nz)));
  g.trees = n => { const T = []; for (let i = 0; i < n * 3 && T.length < n; i++) { const x = lerp(l, r, Q()), w = -0.96 + Math.pow(Q(), 1.25) * 1.0, p = at(x, w), b = at(x + 0.5, w), c = at(x, w + 0.04), slope = Math.hypot((b[1] - p[1]) / (b[0] - p[0] || 1), (c[1] - p[1]) / (c[2] - p[2] || 1)); if (p[1] < -0.2 || slope > 1.7 || N(x * 0.6 + a * 2, w * 5) < -0.22) continue; T.push({ x: p[0], y: p[1] - 0.12, z: p[2], s: 0.55 + Q() * 0.6, r: Q() * 6 }); } return T; };
  return g;
}
/** a range far off, from x0 to x1 */
export function range(x0, x1, z, h, seed, step = 5, base = -2) {
  const R = rand(seed), a = R() * 20, b = R() * 20, n = Math.round((x1 - x0) / step), rows = 7;
  const H = x => { const s = x / (h * 3.1); return h * Math.max(0.05, 0.42 + 0.34 * Math.sin(s + a) + 0.24 * Math.sin(s * 2.17 + b) + 0.13 * Math.sin(s * 5.1 + a * 2) + 0.05 * Math.sin(s * 11.3)); };
  return grid(n + 1, rows, (i, j) => { const x = lerp(x0, x1, i / n), t = j / (rows - 1), y = H(x) * Math.pow(t, 0.85); return [x + N(x * 0.05, t * 6) * step * 0.4, base + y + N(x * 0.11 / (h * 0.06 + 1), t * 5 + a) * h * 0.06 * (t < 1 ? 1 : 0.2), z - t * h * 0.9, y]; });
}

/** a box with worked edges, its own height kept for the shader; for masonry */
export function block(x0, x1, y0, y1, z0, z1, b = 0.07, fine = 1) {
  const nx = Math.max(1, Math.min(60, Math.round((x1 - x0) * fine))), g = [], face = (ax, bx, c, f) => { const q = grid(ax + 1, bx + 1, f, y1); g.push(q); void c; };
  const ny = Math.max(1, Math.min(24, Math.round((y1 - y0) * fine)));
  face(nx, ny, 0, (i, j) => [lerp(x0 + b, x1 - b, i / nx), lerp(y0 + b, y1 - b, j / ny), z1]);
  face(nx, 2, 0, (i, j) => [lerp(x0 + b, x1 - b, i / nx), y1, lerp(z1 - b, z0, j / 2)]);
  face(nx, 2, 0, (i, j) => [lerp(x0 + b, x1 - b, i / nx), y0, lerp(z0, z1 - b, j / 2)]);
  face(2, ny, 0, (i, j) => [x1, lerp(y0 + b, y1 - b, j / ny), lerp(z1 - b, z0, i / 2)]);
  face(2, ny, 0, (i, j) => [x0, lerp(y0 + b, y1 - b, j / ny), lerp(z0, z1 - b, i / 2)]);
  face(nx, 1, 0, (i, j) => [lerp(x0 + b, x1 - b, i / nx), j ? y1 : y1 - b, j ? z1 - b : z1]); face(nx, 1, 0, (i, j) => [lerp(x0 + b, x1 - b, i / nx), j ? y0 + b : y0, j ? z1 : z1 - b]);
  face(1, ny, 0, (i, j) => [i ? x1 : x1 - b, lerp(y0 + b, y1 - b, j / ny), i ? z1 - b : z1]); face(1, ny, 0, (i, j) => [i ? x0 + b : x0, lerp(y0 + b, y1 - b, j / ny), i ? z1 : z1 - b]);
  return mergeGeometries(g);
}
/** what is under your feet at each square, read off the grid: runs of one height */
export function runs(L, styleOk) {
  const out = []; let cur = null; const H = x => { if (x < 0 || x >= L.w) return null; let y = null; for (const r of L.rects) if (r.g && styleOk(r) && x >= r.x0 && x < r.x1) if (y === null || r.y1 > y) y = r.y1; return y; };
  for (let x = 0; x < L.w; x++) { const y = H(x); if (y === null) { cur = null; continue; } if (cur && cur.y === y && cur.x1 === x) cur.x1 = x + 1; else { cur = { x0: x, x1: x + 1, y }; out.push(cur); } }
  for (const r of out) { const a = H(r.x0 - 1), b = H(r.x1); r.l = a; r.r = b; } return out;
}
