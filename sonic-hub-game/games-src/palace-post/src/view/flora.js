/* Things that grow, and lie about: grass in tufts, flowers, palms, poplars, bushes, stones. */
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
import { Pile, tint, place, egg, tube, rand, V3, col, lerp, turned } from './geo.js';
import { wobble } from './land.js';
import { paint } from './mats.js';

const M = new THREE.Matrix4(), Q = new THREE.Quaternion(), E = new THREE.Euler(), C = new THREE.Color();
/** many of one shape: list of { x, y, z, s, r, c } */
export function many(geo, mat, list, o = {}) {
  const m = new THREE.InstancedMesh(geo, mat, Math.max(1, list.length)); m.count = list.length;
  list.forEach((t, i) => { Q.setFromEuler(E.set(t.rx || 0, t.r || 0, t.rz || 0)); M.compose(V3(t.x, t.y, t.z), Q, V3(t.sx || t.s || 1, t.sy || t.s || 1, t.sz || t.s || 1)); m.setMatrixAt(i, M); m.setColorAt(i, C.set(t.c || '#ffffff')); });
  m.castShadow = !!o.cast; m.receiveShadow = o.receive !== false; m.computeBoundingSphere(); return m;
}
/** lists cut into stretches of the road, so that only what is near is drawn */
export function manyBy(geo, mat, list, w, o = {}) { const g = new THREE.Group(), n = 28; for (let x = 0; x < w; x += n) { const l = list.filter(t => t.x >= (x === 0 ? -99 : x) && t.x < (x + n >= w ? 1e9 : x + n)); if (l.length) g.add(many(geo, mat, l, o)); } return g; }

export function tuftGeo(n = 6, h = 0.34, seed = 1, wide = 0.035) {
  const R = rand(seed), p = [], nn = [], c = [], idx = [], A = col('#7a8f7a'), B = col('#ffffff'), t = new THREE.Color(); let q = 0;
  for (let i = 0; i < n; i++) { const a = R() * 6.28, r = R() * 0.1, x = Math.cos(a) * r, z = Math.sin(a) * r * 0.7, H = h * (0.6 + R() * 0.7), lx = (R() - 0.5) * 0.34 * H / 0.34, lz = (R() - 0.3) * 0.12, w = wide * (0.7 + R() * 0.6); for (let k = 0; k <= 3; k++) { const u = k / 3, X = x + lx * u * u, Z = z + lz * u, W = w * (1 - u * 0.96), y = H * u; for (const s of [-1, 1]) { p.push(X + s * W, y, Z); nn.push(s * 0.25, 0.86, 0.45); t.copy(A).lerp(B, 0.15 + u * 0.85); c.push(t.r, t.g, t.b); } if (k < 3) { const b = q + k * 2; idx.push(b, b + 1, b + 2, b + 1, b + 3, b + 2); } } q += 8; }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nn, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(idx); return g;
}
export function flowerGeo(petal, eye, n = 5) {
  const P = new Pile(); P.add(tube([[0, 0, 0, 0.014], [0.02, 0.16, 0, 0.012], [0, 0.3, 0.02, 0.01]], 5, 4), '#5f8f3e', '#86b552');
  for (let i = 0; i < n; i++) { const a = i / n * 6.283; P.add(place(egg(0.055, 0.075, 0.022, 7, 5), Math.cos(a) * 0.065, 0.32 + Math.sin(a) * 0.065, 0.03, 0, 0, a - Math.PI / 2), petal); } P.add(place(egg(0.04, 0.04, 0.03, 8, 6), 0, 0.32, 0.05), eye); return P.geo();
}
export function stoneGeo(seed, a = '#b9b3a4', b = '#d8d2c0') { const g = whole(new THREE.IcosahedronGeometry(0.5, 3)), p = g.attributes.position, R = rand(seed), s = R() * 9; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 1 + wobble(x * 2.2 + s, y * 2.2, z * 2.4) * 0.22; p.setXYZ(i, x * k * 1.15, Math.max(-0.2, y * k * 0.72), z * k); } g.computeVertexNormals(); return tint(g, a, b); }
export function bushGeo(seed, a, b) { const P = new Pile(), R = rand(seed), n = 7; for (let i = 0; i < n; i++) { const u = i / (n - 1) * 2 - 1, r = 0.34 + R() * 0.2 - Math.abs(u) * 0.12; P.add(leafBall(r, seed + i, a, b, 3), undefined); const g = P.l[P.l.length - 1]; place(g, u * 0.75, r * 0.72 + (1 - Math.abs(u)) * 0.24 * R(), (R() - 0.5) * 0.4); } return P.geo(); }

/** faces that share their corners, so that light runs over them smoothly */
export function whole(g) { g.deleteAttribute('uv'); g.deleteAttribute('normal'); g = mergeVertices(g, 1e-4); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2)); g.computeVertexNormals(); return g; }
/** a head of leaves: a ball pushed out and in until it reads as foliage, darker in the folds */
export function leafBall(r, seed, a, b, det = 3, sy = 1) {
  const g = whole(new THREE.IcosahedronGeometry(1, det)), p = g.attributes.position, n = p.count, c = new Float32Array(n * 3), A = col(a), B = col(b), t = new THREE.Color(), s = seed * 1.7;
  for (let i = 0; i < n; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = wobble(x * 3.1 + s, y * 3.4 + s, z * 3.2) * 0.5 + wobble(x * 7.3 - s, y * 7.7, z * 7.1 + s) * 0.36 + wobble(x * 15 + s, y * 14, z * 15) * 0.14, q = 1 + k * 0.24; p.setXYZ(i, x * r * q, y * r * q * sy, z * r * q); t.copy(A).lerp(B, Math.max(0, Math.min(1, 0.42 + k * 0.8 + y * 0.34))); c[i * 3] = t.r; c[i * 3 + 1] = t.g; c[i * 3 + 2] = t.b; }
  // soft normals from the ball itself mixed with the folds
  g.computeVertexNormals(); const N = g.attributes.normal, v = V3(); for (let i = 0; i < n; i++) { v.set(p.getX(i) / r, p.getY(i) / r / sy, p.getZ(i) / r).normalize().multiplyScalar(1.1); v.x += N.getX(i); v.y += N.getY(i); v.z += N.getZ(i); v.normalize(); N.setXYZ(i, v.x, v.y, v.z); }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); return g;
}

/** a palm as he drew them: a leaning, ringed trunk and long ribbed leaves */
export function palm(h, seed, mats) {
  const R = rand(seed * 7 + 1), g = new THREE.Group(), lean = (R() - 0.42) * 1.1, tr = [], P = new Pile(), n = 9; for (let i = 0; i <= n; i++) { const u = i / n; tr.push([lean * u * u, h * u, 0, lerp(0.34, 0.19, Math.pow(u, 0.6))]); }
  const T = tube(tr, 12, 44), tp = T.attributes.position, tn = T.attributes.normal; for (let i = 0; i < tp.count; i++) { const y = tp.getY(i), k = (Math.abs(((y * 2.6 + tp.getX(i) * 0.25) % 1 + 1) % 1 - 0.5) - 0.25) * 0.11; tp.setXYZ(i, tp.getX(i) + tn.getX(i) * k, y, tp.getZ(i) + tn.getZ(i) * k); } T.computeVertexNormals(); P.add(T, '#9a7650', '#c9a673');
  for (let i = 0; i < 3; i++) P.add(place(egg(0.15, 0.17, 0.15, 10, 8), lean + (i - 1) * 0.2, h - 0.16, 0.18), '#6d4a2c', '#8f6540'); const trunk = P.build(mats.wood); g.add(trunk);
  const L = new Pile(), m = 11; for (let i = 0; i < m; i++) { const a = i / m * 6.283 + R() * 0.4, len = 2.1 + R() * 0.7, up = 0.75 + R() * 0.5; L.add(frond(len, up, seed + i)); const q = L.l[L.l.length - 1]; place(q, 0, 0, 0, 0, a, 0); } const crown = L.build(mats.leaf); crown.position.set(lean, h - 0.02, 0); g.add(crown); g.userData.crown = crown; return g;
}
function frond(len, up, seed) {
  const n = 13, R = rand(seed), p = [], c = [], idx = [], nor = [], A = col('#2f7a3d'), B = col('#a9d65a'), t = new THREE.Color(); let q = 0; const at = u => [len * u * (1 - 0.12 * u), up * Math.sin(u * 2.3) * 0.95 - u * u * 1.15];
  for (const s of [-1, 1]) for (let i = 0; i < n; i++) { const u = i / n * 0.95 + 0.05, [x, y] = at(u), [x2, y2] = at(Math.min(1, u + 0.13)), w = 0.62 * Math.sin(Math.min(1, u * 1.15) * Math.PI * 0.86 + 0.22) * (0.9 + R() * 0.2), dx = x2 - x, dy = y2 - y; // one leaflet, its root on the rib and its tip hanging out and down
    const T = [[x, y, 0], [x + dx * 0.95, y + dy * 0.95, 0], [x + dx * 1.5 + 0.10, y + dy * 1.3 - w * 0.42, s * w], [x + dx * 0.75, y + dy * 0.5 - w * 0.10, s * w * 0.55]]; T.forEach((v, k) => { p.push(...v); nor.push(-dy * 0.5, 0.9, s * 0.38); t.copy(A).lerp(B, [0.1, 0.3, 0.85, 0.5][k] * (0.8 + R() * 0.35)); c.push(t.r, t.g, t.b); }); idx.push(q, q + 1, q + 3, q + 1, q + 2, q + 3); q += 4; }
  const r = []; for (let i = 0; i <= 7; i++) { const [x, y] = at(i / 7); r.push([x, y + 0.015, 0, 0.036 * (1 - i / 8)]); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(p.length / 3 * 2), 2)); g.setIndex(idx);
  const P = new Pile(); P.add(g); P.add(tube(r, 5, 9), '#8aa04a', '#c4d46a'); return P.geo();
}
/** a poplar: a slim flame of leaves on a pale trunk with a few strokes of bark */
export function poplar(h, seed, mats, o = {}) {
  const R = rand(seed * 13 + 5), g = new THREE.Group(), P = new Pile(), th = h * 0.42, b = (R() - 0.5) * 0.25; P.add(tube([[0, -0.1, 0, 0.26], [0.02, 0.25, 0, 0.17], [b * 0.4, th * 0.6, 0, 0.13], [b, th + 0.5, 0, 0.09]], 9, 14), o.bark || '#8d7257', o.bark2 || '#c2a882');
  P.add(tube([[b * 0.5, th * 0.8, 0, 0.06], [b + 0.35, th + 0.55, 0.1, 0.035]], 6, 5), '#a58a69'); P.add(tube([[b * 0.4, th * 0.7, 0, 0.06], [b - 0.35, th + 0.5, 0.05, 0.035]], 6, 5), '#a58a69'); g.add(P.build(mats.wood));
  const L = new Pile(), H = h - th, a = o.a || '#2f6d3a', c = o.b || '#a3cf5c'; const put = (r, sy, x, y, z, s) => { L.add(leafBall(r, s, a, c, 3, sy)); place(L.l[L.l.length - 1], x, y, z); }; const w = H * 0.27; put(w, 1.55, b, th + H * 0.46, 0, seed); put(w * 0.72, 1.3, b + w * 0.42, th + H * 0.27, w * 0.3, seed + 3); put(w * 0.74, 1.3, b - w * 0.45, th + H * 0.30, -w * 0.1, seed + 5); put(w * 0.62, 1.5, b + (R() - 0.5) * 0.2, th + H * 0.78, 0, seed + 8); const lv = L.build(mats.leaf); g.add(lv); return g;
}
/** the small trees that stand on mountainsides */
export function farTree(kind, a, b) { const P = new Pile(); P.add(tube([[0, -0.3, 0, 0.07], [0, 0.5, 0, 0.05]], 6, 3), '#7a5a3c'); if (kind === 'fir') for (let i = 0; i < 3; i++) P.add(place(new THREE.ConeGeometry(0.46 - i * 0.11, 0.7, 10), 0, 0.55 + i * 0.36, 0), a, b); else { P.add(leafBall(0.52, 3, a, b, 3, 0.95)); place(P.l[P.l.length - 1], 0, 0.85, 0); P.add(leafBall(0.36, 6, a, b, 2)); place(P.l[P.l.length - 1], 0.34, 0.62, 0.12); } return P.geo(); }
export function floraMats() { return { wood: paint({ noise: [0.4, 0.3], rim: 0.2 }), leaf: paint({ wind: 'smoothstep(0., 3., length(position.xz)+position.y*.3)*.10', side: THREE.DoubleSide, noise: [0.3, 0.18], rim: 0.3 }), grass: paint({ wind: 'position.y*.28', side: THREE.DoubleSide, noise: [0.1, 0.25], rim: 0 }), stone: paint({ noise: [0.3, 0.3], rim: 0.3 }), stem: paint({ wind: 'position.y*.18', side: THREE.DoubleSide, noise: [0.1, 0], rim: 0.2 }) }; }
/** grass along the edges that people walk on: [x0, x1, y] */
export function grassOn(list, w, mats, o = {}) {
  const R = rand(o.seed || 3), T = [], c = o.colors || ['#8fc94f', '#a7d65c', '#76b844', '#bfe06f']; for (const [a, b, y, back = 2.7] of list) for (let x = a + 0.12; x < b - 0.12; x += (o.step || 0.2) * (0.7 + R() * 0.6)) { const f = R(), z = f < 0.36 ? 0.82 + R() * 0.2 : -0.75 - R() * (back - 0.9); if (f > 0.36 && R() < (o.thin || 0.25)) continue; T.push({ x: x + (R() - 0.5) * 0.1, y: y - 0.05, z, s: (0.62 + R() * 0.62) * (z > 0 ? 0.74 : 1) * (o.tall || 1), r: (R() - 0.5) * 0.9, c: c[Math.floor(R() * c.length)] }); }
  const g = new THREE.Group(); const half = [T.filter((_, i) => i % 2), T.filter((_, i) => !(i % 2))]; half.forEach((l, i) => g.add(manyBy(tuftGeo(7, 0.36, 5 + i * 7), mats.grass, l, w))); return g;
}
export { turned };
