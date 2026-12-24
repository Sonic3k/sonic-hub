/* A tall feather palm's head, as geometry with its colours on the vertices (first made for places/point-vicente, from his pictures of the date palms there). */
import * as THREE from 'three';
import { rng } from './tex.js';

/** the head of a tall feather palm, 4 m to the side: some seventy leaves, the young ones up, the old ones hanging, each a rib with two rows of narrow blades */
export function crown() {
  const P = [], C = [], N = [], G = rng(8), n = 76; const tri = (a, b, c, k) => { for (const q of [a, b, c]) { P.push(...q); const l = Math.hypot(q[0], q[1] + 1.6, q[2]) || 1; N.push(q[0] / l, (q[1] + 1.6) / l, q[2] / l); C.push(0.15 * k, 0.19 * k, 0.075 * k); } };
  for (let i = 0; i < n; i++) { const a = i * 2.39996, t = (i + 0.5) / n, e0 = (82 - 118 * t) * Math.PI / 180, L = 3.7 + 0.8 * G(), sag = (0.9 + 0.5 * G()) / L, S = 6, k = 0.55 + 0.75 * (1 - t) + 0.25 * G(); let x = 0, y = 0, e = e0; const at = []; for (let j = 0; j <= S; j++) { at.push([x, y, e]); x += Math.cos(e) * L / S; y += Math.sin(e) * L / S; e -= sag * L / S * (0.5 + j / S); }
    const cs = Math.cos(a), sn = Math.sin(a), put = (r, h, w) => [r * cs - w * sn, h, r * sn + w * cs]; for (let j = 0; j < S; j++) { const [x0, y0] = at[j], [x1, y1] = at[j + 1], u = (j + 0.5) / S, w = 0.62 * Math.sin(Math.min(1, u * 1.25 + 0.18) * Math.PI * 0.86) + 0.06; for (let m = 0; m < 2; m++) { const f = m / 2, g = f + 0.26, p = [x0 + (x1 - x0) * f, y0 + (y1 - y0) * f], q = [x0 + (x1 - x0) * g, y0 + (y1 - y0) * g], ox = (x1 - x0) * 1.0, oy = (y1 - y0) * 1.0; for (const s of [-1, 1]) tri(put(p[0], p[1], 0), put(q[0], q[1], 0), put(p[0] + ox, p[1] + oy - 0.16 * w - 0.05 * G(), s * w), k * (0.85 + 0.3 * G())); } tri(put(x0, y0, -0.03), put(x0, y0, 0.03), put(x1, y1, 0), k * 1.3); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C.map(v => v * 1.9), 3)); return g;
}
