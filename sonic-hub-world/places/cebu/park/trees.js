/* Two trees of the park the engine's kit has no likeness of, grown limb by limb: the feathery street trees along V. Padriga
   (flat layers of fine double-feathered leaves on spreading limbs — they stand before the office in his pictures) and the
   broad-leaved ones over the garden's path (rosettes of leaves as long as a hand at the ends of hanging twigs). Each is a
   trunk, limbs that fork twice, and cards with a drawn picture of leaves at the ends of the twigs; lit and moved by the
   wind as the engine's leaves are. */
import * as THREE from 'three';
import { rng, canvasTex } from '../../../engine/tex.js';
import { plantMaterial } from '../../../engine/plants.js';
import { mk } from './mat.js';

const S = 512, once = (() => { const c = new Map(); return (k, f) => { let v = c.get(k); if (!v) c.set(k, v = f()); return v; }; })();
/** the picture: left a frond of small leaflets, right a rosette of broad leaves, a strip of bark at the foot of each */
const atlas = () => once('atlas', () => {
  const t = canvasTex(2 * S, S, (g, W, H) => {
    g.clearRect(0, 0, W, H); const R = rng(41);
    /* the frond, its stalk from the middle of the cell's foot: nine pairs of side feathers, each of two rows of leaflets */
    const leaflet = (x, y, a, L, w, c) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = c; g.beginPath(); g.ellipse(L / 2, 0, L / 2, w, 0, 0, 7); g.fill(); g.restore(); };
    const mid = t => [S / 2 + Math.sin(t * 2.2) * 9, H - 40 - t * (H - 78)]; g.strokeStyle = '#6f7a48'; g.lineWidth = 5; g.beginPath(); for (let i = 0; i <= 20; i++) { const p = mid(i / 20); g[i ? 'lineTo' : 'moveTo'](...p); } g.stroke();
    for (let k = 0; k < 11; k++) for (const s of [-1, 1]) {
      const t = 0.1 + k * 0.087, [x0, y0] = mid(t), a = -Math.PI / 2 + s * (1.12 - t * 0.52), L = 218 * Math.sin(Math.min(1, 0.24 + t * 0.86) * Math.PI * 0.92) * (0.92 + R() * 0.14), n = Math.max(5, Math.round(L / 8.4)); g.strokeStyle = '#7f8c50'; g.lineWidth = 2; g.beginPath(); g.moveTo(x0, y0); const ex = x0 + Math.cos(a) * L, ey = y0 + Math.sin(a) * L + L * 0.1; g.quadraticCurveTo(x0 + Math.cos(a) * L * 0.5, y0 + Math.sin(a) * L * 0.5 - 6, ex, ey); g.stroke();
      for (let i = 1; i <= n; i++) { const f = i / n, x = x0 + (ex - x0) * f, y = y0 + (ey - y0) * f - 12 * f * (1 - f), l = 20 * (1 - 0.35 * f) * (0.85 + R() * 0.3); for (const q of [-1, 1]) { const v = 0.62 + R() * 0.42; leaflet(x, y, a + q * 1.12, l, 3.3, `rgb(${150 * v | 0},${205 * v | 0},${104 * v | 0})`); } }
    }
    /* the rosette: a dozen leaves widest past their middle, veined, one or two gone brown */
    const cx = S * 1.5, cy = H / 2; for (let ring = 0; ring < 2; ring++) for (let i = 0; i < (ring ? 7 : 9); i++) {
      const a = i / (ring ? 7 : 9) * 6.283 + ring * 0.5 + (R() - 0.5) * 0.35, L = (ring ? 158 : 226) * (0.86 + R() * 0.2), w = L * 0.26, v = (ring ? 0.94 : 0.7) * (0.84 + R() * 0.3), dry = R() < 0.1; g.save(); g.translate(cx, cy); g.rotate(a);
      const col = dry ? [190 * v, 130 * v, 70 * v] : [138 * v, 176 * v, 82 * v], q = g.createLinearGradient(0, -w, 0, w); q.addColorStop(0, `rgb(${col.map(c => c * 0.82 | 0).join(',')})`); q.addColorStop(0.5, `rgb(${col.map(c => Math.min(255, c * 1.16) | 0).join(',')})`); q.addColorStop(1, `rgb(${col.map(c => c * 0.9 | 0).join(',')})`);
      g.fillStyle = q; g.beginPath(); g.moveTo(8, 0); g.bezierCurveTo(L * 0.3, -w * 0.3, L * 0.55, -w * 1.25, L * 0.86, -w * 0.72); g.quadraticCurveTo(L * 1.04, -w * 0.2, L, 0); g.quadraticCurveTo(L * 1.04, w * 0.2, L * 0.86, w * 0.72); g.bezierCurveTo(L * 0.55, w * 1.25, L * 0.3, w * 0.3, 8, 0); g.fill();
      g.strokeStyle = 'rgba(226,232,170,0.75)'; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 0); g.lineTo(L * 0.96, 0); g.stroke(); g.lineWidth = 1.2; g.strokeStyle = 'rgba(226,232,170,0.4)'; for (let k = 2; k < 9; k++) for (const s of [-1, 1]) { g.beginPath(); g.moveTo(L * k * 0.105, 0); g.lineTo(L * (k * 0.105 + 0.12), s * w * 0.8 * Math.sin(k * 0.105 * 3)); g.stroke(); } g.restore();
    }
    for (let i = 0; i < 260; i++) { const v = 120 + R() * 90; g.fillStyle = `rgb(${v | 0},${v * 0.93 | 0},${v * 0.86 | 0})`; g.fillRect(R() * 2 * S, H - 24 + R() * 24, 30 + R() * 60, 3 + R() * 3); } g.globalCompositeOperation = 'destination-over'; g.fillStyle = '#a39a90'; g.fillRect(0, H - 24, W, 24);
    /* what is empty wears the leaves' green under its nothing, so that no dark rim shows round them */
    const d = g.getImageData(0, 0, W, H); for (let i = 0; i < d.data.length; i += 4) if (d.data[i + 3] < 8) { d.data[i] = 96; d.data[i + 1] = 124; d.data[i + 2] = 62; d.data[i + 3] = 1; } g.putImageData(d, 0, 0);
  }, { repeat: false }); return t;
});
export const canopy = () => mk('canopy', () => { const p = plantMaterial(), m = p.clone(); m.map = atlas(); m.alphaTest = 0.34; m.onBeforeCompile = p.onBeforeCompile; m.customProgramCacheKey = () => 'cebu leaves'; m.userData = { ...m.userData, plants: true }; return m; });

const V = (x, y, z) => new THREE.Vector3(x, y, z);
/** grows one: o { seed, h, r (metres), first: where the limbs begin, limbs, forks: [n, n], lean: how far out they reach, leaf: 0 frond | 1 rosette, size, per: cards a twig, tint, bark, flat } */
function grow(o) {
  const R = rng(o.seed), pos = [], nor = [], uv = [], col = [], sway = [], idx = [], C = V(0, o.h * 0.66, 0), tc = new THREE.Color(o.tint), bc = new THREE.Color(o.bark), put = (p, n, u, v, c, s) => { pos.push(p.x, p.y, p.z); nor.push(n.x, n.y, n.z); uv.push(u, v); col.push(c[0], c[1], c[2]); sway.push(s); return pos.length / 3 - 1; };
  const tube = (pts, r0, r1, seg, s0, s1) => { const T = V(), S_ = V(), B = V(), n = V(), rows = []; pts.forEach((p, i) => { const t = i / (pts.length - 1), r = r0 + (r1 - r0) * t; T.copy(pts[Math.min(pts.length - 1, i + 1)]).sub(pts[Math.max(0, i - 1)]).normalize(); if (!i) S_.crossVectors(Math.abs(T.y) > 0.9 ? V(1, 0, 0) : V(0, 1, 0), T).normalize(); else S_.addScaledVector(T, -S_.dot(T)).normalize(); B.crossVectors(T, S_); const row = []; for (let k = 0; k <= seg; k++) { const a = k / seg * 6.2832; n.copy(S_).multiplyScalar(Math.cos(a)).addScaledVector(B, Math.sin(a)); const f = 0.72 + 0.28 * Math.max(0, n.y); row.push(put(V(p.x + n.x * r, p.y + n.y * r, p.z + n.z * r), n, 0.02 + k / seg * 0.2, 0.012 + (i % 2) * 0.02, [bc.r * f, bc.g * f, bc.b * f], s0 + (s1 - s0) * t)); } rows.push(row); }); for (let i = 0; i + 1 < rows.length; i++) for (let k = 0; k < seg; k++) { const a = rows[i][k], b = rows[i][k + 1], c = rows[i + 1][k], d = rows[i + 1][k + 1]; idx.push(a, b, c, b, d, c); } };
  const curve = (a, b, bend, n) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n; return V().lerpVectors(a, b, t).add(V(0, bend * 4 * t * (1 - t), 0)); });
  const shade = p => { const d = Math.min(1, Math.hypot(p.x, (p.y - C.y) * 1.4, p.z) / o.r); return (0.5 + 0.5 * d) * (0.72 + 0.28 * Math.min(1, Math.max(0, (p.y - o.first) / (o.h - o.first)))); };
  const card = (root, dir, len, wid, droop) => {
    const side = V().crossVectors(dir, V(0, 1, 0)).normalize(); if (o.leaf) side.applyAxisAngle(dir, (R() - 0.5) * 1.6); const l = 0.78 + R() * 0.36, warm = R(), ids = [], n = 2, u0 = o.leaf ? 0.5 : 0;
    for (let i = 0; i <= n; i++) { const t = i / n, p = V().copy(root).addScaledVector(dir, len * (o.leaf ? t - 0.5 : t)).add(V(0, -droop * t * t * len, 0)); for (const s of [-1, 1]) { const q = V().copy(p).addScaledVector(side, s * wid / 2), nn = V(q.x, (q.y - C.y) * 1.1 + o.r * 0.55, q.z).normalize(), k = shade(q) * l; ids.push(put(q, nn, u0 + (s < 0 ? 0.004 : 0.496), 0.055 + t * 0.94, [tc.r * k * (0.94 + warm * 0.16), tc.g * k, tc.b * k * (0.86 + warm * 0.1)], 0.5 + t * 0.9)); } }
    for (let i = 0; i < n; i++) { const a = ids[2 * i], b = ids[2 * i + 1], c = ids[2 * i + 2], d = ids[2 * i + 3]; idx.push(a, b, c, b, d, c); }
  };
  const top = V((R() - 0.5) * 0.3, o.first, (R() - 0.5) * 0.3); tube(curve(V(0, 0, 0), top, 0, 3), o.trunk, o.trunk * 0.72, 8, 0, 0);
  for (let i = 0; i < o.limbs; i++) {
    const az = i / o.limbs * 6.283 + (R() - 0.5) * 0.7, reach = o.r * (0.48 + R() * 0.14) * o.lean, y1 = o.first + (o.h - o.first) * (0.5 + R() * 0.24), p1 = V(Math.cos(az) * reach, y1, Math.sin(az) * reach); tube(curve(top, p1, o.bend, 4), o.trunk * 0.5, o.trunk * 0.24, 6, 0, 0.3);
    for (let j = 0; j < o.forks[0]; j++) {
      const a2 = az + (j - (o.forks[0] - 1) / 2) * (1.5 / o.forks[0]) + (R() - 0.5) * 0.3, r2 = o.r * (0.7 + R() * 0.14), y2 = o.flat ? o.h * (0.86 + R() * 0.1) - (r2 / o.r) * 0.5 : o.first + (o.h - o.first) * (0.42 + R() * 0.5), s0 = V().lerpVectors(top, p1, 0.72 + R() * 0.28).add(V(0, o.bend * 0.6, 0)), p2 = V(Math.cos(a2) * r2, y2, Math.sin(a2) * r2); tube(curve(j ? s0 : p1, p2, 0.12, 3), o.trunk * 0.22, o.trunk * 0.1, 5, 0.3, 0.6);
      for (let k = 0; k < o.forks[1]; k++) {
        const a3 = a2 + (k - (o.forks[1] - 1) / 2) * (0.95 / o.forks[1]) + (R() - 0.5) * 0.5, r3 = o.r * (o.inner && k % 2 ? 0.42 + R() * 0.3 : 0.86 + R() * 0.18), s1 = V().lerpVectors(j ? s0 : p1, p2, 0.4 + R() * 0.6), p3 = V(Math.cos(a3) * r3, o.flat ? y2 + (R() - 0.35) * o.h * 0.11 : y2 + (R() - 0.5) * o.h * 0.2 - (o.hang || 0) * R(), Math.sin(a3) * r3); tube(curve(s1, p3, 0.08, 2), o.trunk * 0.09, o.trunk * 0.03, 4, 0.6, 1);
        for (let q = 0; q < o.per; q++) { const f = 0.35 + 0.65 * (q + R()) / o.per, root = V().lerpVectors(s1, p3, f).add(V(0, 0.08 * (1 - f), 0)), a4 = a3 + (q % 2 ? 1 : -1) * (0.35 + R() * 1.0) * (q === 0 ? 0.2 : 1), up = o.flat ? 0.16 + (R() - 0.5) * 0.34 : (R() - 0.55) * 0.9, dir = V(Math.cos(a4), up, Math.sin(a4)).normalize(), L = o.size * (0.78 + R() * 0.44); card(root, dir, L, L * (o.leaf ? 1 : 0.92), o.flat ? 0.18 + R() * 0.2 : 0.1); }
      }
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('sway', new THREE.Float32BufferAttribute(sway, 1)); g.setIndex(idx); return g;
}
/** the feathery one, 7.6 m high and 4.4 m to the edge of its crown; the broad-leaved one, 10.5 and 7 */
export const feathery = (seed = 1) => once('feathery' + seed, () => grow({ seed: seed + 100, h: 7.6, r: 4.4, first: 2.3, limbs: 5, forks: [3, 3], lean: 1, bend: 0.35, trunk: 0.15, leaf: 0, size: 1.25, per: 7, tint: '#5f7d3c', bark: '#5c5148', flat: true, inner: true }));
export const broadleaved = (seed = 1) => once('broadleaved' + seed, () => grow({ seed: seed + 200, h: 10.5, r: 7, first: 3.4, limbs: 6, forks: [3, 4], lean: 1, bend: 0.7, trunk: 0.24, leaf: 1, size: 1.1, per: 6, tint: '#6d7f3f', bark: '#6b6055', inner: true, hang: 3.0 }));
export const SIZE = { rain: [4.4, 7.6], broad: [7, 10.5] };
