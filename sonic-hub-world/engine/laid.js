/* Laying things on measured ground: roads, walks, kerbs and lines that follow it. Places are written [E, N]: metres east and north; x = E, z = −N (engine/coast.js). A place hands in its `ground(E, N)`; it gets back the
   functions that lay a piece in its Builder `b`, in a material `m`, `lift` metres over the ground. (golden-cove, the first of these places, has its own copies.) */
import * as THREE from 'three';

/** a point every `s` metres along a line: [E, N, how far along] */
export const every = (L, s) => { const o = []; let run = 0; for (let i = 1; i < L.length; i++) { const [a, n] = L[i - 1], [c, e] = L[i], l = Math.hypot(c - a, e - n), q = Math.max(1, Math.round(l / s)); for (let j = i === 1 ? 0 : 1; j <= q; j++) o.push([a + (c - a) * j / q, n + (e - n) * j / q, run + l * j / q]); run += l; } return o; };
/** which way a line goes at its i-th point */
export const way = (P, i) => { const [a, n] = P[Math.max(0, i - 1)], [c, e] = P[Math.min(P.length - 1, i + 1)], l = Math.hypot(c - a, e - n) || 1; return [(c - a) / l, (e - n) / l]; };
/** the line `d` metres to the left of this one */
export const beside = (L, d) => L.map(([E, N], i) => { const [x, y] = way(L, i); return [E - y * d, N + x * d]; });
export const inside = (P, E, N) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > N) !== (P[j][1] > N) && E < (P[j][0] - P[i][0]) * (N - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
export const near = (L, E, N) => { let d = 1e9; for (let i = 1; i < L.length; i++) { const [a, b] = L[i - 1], [c, e] = L[i], u = c - a, v = e - b, t = Math.max(0, Math.min(1, ((E - a) * u + (N - b) * v) / (u * u + v * v || 1))); d = Math.min(d, Math.hypot(E - a - t * u, N - b - t * v)); } return d; };
/** where along a line that runs north and south it crosses a northing: its easting there */
export const eastAt = (L, N) => { let p = L[0], q = L[1]; for (let i = 1; i < L.length; i++) { p = L[i - 1]; q = L[i]; if ((p[1] - N) * (q[1] - N) <= 0) break; } return p[0] + (q[0] - p[0]) * (N - p[1]) / ((q[1] - p[1]) || 1e-9); };

const nc = { cast: false };
export function layer(ground) {
  const flat = (P, U, Q, lift = 0) => { const g = new THREE.BufferGeometry(), p = new Float32Array(P.length * 3); P.forEach(([E, N, y], i) => { p[i * 3] = E; p[i * 3 + 1] = (y ?? ground(E, N)) + lift; p[i * 3 + 2] = -N; }); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U.flat(), 2)); g.setIndex(Q); g.computeVertexNormals(); if (g.attributes.normal.getY(0) < 0) { for (let i = 0; i < Q.length; i += 3) [Q[i + 1], Q[i + 2]] = [Q[i + 2], Q[i + 1]]; g.setIndex(Q); g.computeVertexNormals(); } return g; };
  return {
    flat,
    /** a strip `w` wide along a line, `k` pieces across; its picture v along, `u` metres to a repeat; `y(E, N)` in place of the ground's height, if given */
    strip(b, m, L, w, lift, u, k = 2, s = 1.6, y = null) { const A = every(L, s), P = [], U = [], Q = []; A.forEach(([E, N, run], i) => { const [x, z] = way(A, i); for (let j = 0; j <= k; j++) { const d = (j / k - 0.5) * w, e = E - z * d, n = N + x * d; P.push(y ? [e, n, y(e, n)] : [e, n]); U.push([(d + w / 2) / u, run / u]); } if (i) for (let j = 0; j < k; j++) { const a = (i - 1) * (k + 1) + j, c = i * (k + 1) + j; Q.push(a, c, a + 1, c, c + 1, a + 1); } }); b.geo(m, flat(P, U, Q, lift), nc); },
    /** a line painted: dashes `on` long, `off` apart (none: unbroken) */
    dashes(b, m, L, w, lift, on = 0, off = 0) { const A = every(L, 0.5), long = A[A.length - 1][2]; if (!off) return this.strip(b, m, L, w, lift, 1, 1, 2); for (let s = 0; s < long; s += on + off) { const P = A.filter(p => p[2] >= s && p[2] <= s + on).map(p => [p[0], p[1]]); if (P.length > 1) this.strip(b, m, P, w, lift, 1, 1, 2); } },
    /** a square bar along a line, let into the ground: a kerb, a low wall (w wide, h over the ground) */
    wall(b, m, L, w, h, s = 2.4, sink = 0.25, o = {}) { const A = every(L, s); for (let i = 1; i < A.length; i++) { const [a, n] = A[i - 1], [c, e] = A[i], l = Math.hypot(c - a, e - n), g0 = ground(a, n), g1 = ground(c, e), lo = Math.min(g0, g1) - sink, ux = (c - a) / l * w / 2, uy = (e - n) / l * w / 2, g = new THREE.BufferGeometry(), v = [[a + uy, n - ux, g0 + h], [c + uy, e - ux, g1 + h], [c - uy, e + ux, g1 + h], [a - uy, n + ux, g0 + h], [a + uy, n - ux, lo], [c + uy, e - ux, lo], [c - uy, e + ux, lo], [a - uy, n + ux, lo]], p = [], u = [], F = [[0, 1, 2, 3], [4, 5, 1, 0], [6, 7, 3, 2], [7, 4, 0, 3], [5, 6, 2, 1]], ix = []; F.forEach((f, q) => { for (const k of f) { p.push(v[k][0], v[k][2], -v[k][1]); u.push((k === 1 || k === 2 || k === 5 || k === 6 ? l : 0) + i * s, q === 0 ? (k > 1 ? w : 0) : v[k][2]); } ix.push(q * 4, q * 4 + 1, q * 4 + 2, q * 4, q * 4 + 2, q * 4 + 3); }); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(u, 2)); g.setIndex(ix); g.computeVertexNormals(); b.geo(m, g, o); } },
  };
}
