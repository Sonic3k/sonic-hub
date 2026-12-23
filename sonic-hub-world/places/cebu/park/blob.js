/* Soft bodies: a shape given as a few round limbs that run into each other (an animal, a boulder, a cushion), turned into one
   smooth skin. The space round it is cut into small cubes; wherever the skin passes through a cube a point is set, at the
   mean of where it crosses the cube's edges, and the points of neighbouring cubes are joined. */
import * as THREE from 'three';

/** limbs: [[ax, ay, az, ra, bx, by, bz, rb, sy?], …] round bars from a to b, thick ra … rb (sy: flattened in height); o: cell (m), k: how softly they run together, colour(x, y, z, n) → [r, g, b], bump(x, y, z) → metres */
export function blob(limbs, o = {}) {
  const c = o.cell || 0.02, k = o.k || 0.04, lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  for (const l of limbs) for (const [q, r] of [[0, l[3]], [4, l[7]]]) for (let i = 0; i < 3; i++) { lo[i] = Math.min(lo[i], l[q + i] - r); hi[i] = Math.max(hi[i], l[q + i] + r); }
  const n = [0, 1, 2].map(i => Math.ceil((hi[i] - lo[i]) / c) + 5), at = [0, 1, 2].map(i => lo[i] - 2 * c), F = new Float32Array(n[0] * n[1] * n[2]);
  const dist = (x, y, z) => {
    let s = 0; for (const [ax, ay, az, ra, bx, by, bz, rb, sy = 1] of limbs) { const vx = bx - ax, vy = by - ay, vz = bz - az, px = x - ax, py = y - ay, pz = z - az, L = vx * vx + vy * vy + vz * vz || 1e-9, t = Math.max(0, Math.min(1, (px * vx + py * vy + pz * vz) / L)), dx = px - vx * t, dy = (py - vy * t) / sy, dz = pz - vz * t; s += Math.exp(-(Math.sqrt(dx * dx + dy * dy + dz * dz) - (ra + (rb - ra) * t)) / k * 2.2); }
    return -Math.log(s) * k / 2.2 + (o.bump ? o.bump(x, y, z) : 0); };
  for (let j = 0, q = 0; j < n[2]; j++) for (let i = 0; i < n[1]; i++) for (let h = 0; h < n[0]; h++, q++) F[q] = dist(at[0] + h * c, at[1] + i * c, at[2] + j * c);
  const id = new Int32Array(F.length).fill(-1), P = [], I = [], X = 1, Y = n[0], Z = n[0] * n[1], C8 = [0, X, Y, X + Y, Z, X + Z, Y + Z, X + Y + Z], E = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
  for (let j = 0; j < n[2] - 1; j++) for (let i = 0; i < n[1] - 1; i++) for (let h = 0; h < n[0] - 1; h++) {
    const q = h + i * Y + j * Z; let m = 0; for (let e = 0; e < 8; e++) if (F[q + C8[e]] < 0) m |= 1 << e; if (!m || m === 255) continue; let sx = 0, sy = 0, sz = 0, w = 0;
    for (const [a, b] of E) { if (((m >> a) & 1) === ((m >> b) & 1)) continue; const fa = F[q + C8[a]], fb = F[q + C8[b]], t = fa / (fa - fb); sx += (a & 1) + ((b & 1) - (a & 1)) * t; sy += ((a >> 1) & 1) + (((b >> 1) & 1) - ((a >> 1) & 1)) * t; sz += ((a >> 2) & 1) + (((b >> 2) & 1) - ((a >> 2) & 1)) * t; w++; }
    id[q] = P.length / 3; P.push(at[0] + (h + sx / w) * c, at[1] + (i + sy / w) * c, at[2] + (j + sz / w) * c); }
  for (let j = 1; j < n[2] - 1; j++) for (let i = 1; i < n[1] - 1; i++) for (let h = 1; h < n[0] - 1; h++) { const q = h + i * Y + j * Z, a = F[q] < 0; for (const [d, u, v] of [[X, Y, Z], [Y, Z, X], [Z, X, Y]]) if (a !== F[q + d] < 0) { const A = id[q - u - v], B = id[q - v], C = id[q], D = id[q - u]; if (a) I.push(A, B, C, A, C, D); else I.push(A, C, B, A, D, C); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); g.setIndex(I); g.computeVertexNormals();
  const N = g.attributes.normal, col = new Float32Array(P.length); for (let i = 0; i < P.length / 3; i++) { const v = o.colour ? o.colour(P[3 * i], P[3 * i + 1], P[3 * i + 2], [N.getX(i), N.getY(i), N.getZ(i)]) : [1, 1, 1]; col.set(v, 3 * i); } g.setAttribute('color', new THREE.BufferAttribute(col, 3)); return g;
}
