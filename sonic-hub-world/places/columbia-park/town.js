/* What stands round the park, and the cars: the homes across Prairie Avenue and north and west of the fields, the yards along the north edge, the shops across W 190th Street — the map's outlines and heights with plain walls, low roofs and dark panes,
   nothing more — ; the cars in the car parks and along the streets, more of them on the Sunday of the barbecue (IMG_9838) than on the February evening. */
import * as THREE from 'three';
import { carBody, carMaterial, CAR_COLOURS } from '../../engine/world/cars.js';
import { rng } from '../../engine/tex.js';
import { lin } from '../../engine/coast.js';
import { HOUSES } from './around.js';
import { STALLS, LAMPS, ground, inGrid, grid } from './plan.js';

const WALL = ['#cfc4ae', '#d8cfbd', '#c2b59b', '#b9ab93', '#d9d3c6', '#c9b79a', '#aeb0a8'].map(lin), TILE = ['#8f7a66', '#7a6a5c', '#9a6a52', '#6f6962', '#a0765a'].map(lin), HALL = ['#c9c6bd', '#bdb8ac', '#d3cfc6', '#a9b0b5'].map(lin), ROOF = lin('#a9a59b'), PANE = lin('#2c333a'), DOOR = lin('#8f8878');
const level = (E, N) => (inGrid(grid('xa'), E, N, 1) || inGrid(grid('gan'), E, N, 1) ? ground(E, N) : -1.1);

export function buildTown(scene, day) {
  const p = [], c = [], ix = [], quad = (a, b, d, e, col) => { const n = p.length / 3; for (const q of [a, b, d, e]) { p.push(...q); c.push(...col); } ix.push(n, n + 1, n + 2, n, n + 2, n + 3); };
  HOUSES.forEach((h, i) => {
    const H = h[0], home = h[1], G = rng(100 + i); let P = []; for (let k = 2; k < h.length; k += 2) P.push([h[k], h[k + 1]]);
    let area = 0; for (let k = 0; k < P.length; k++) { const a = P[k], b = P[(k + 1) % P.length]; area += a[0] * b[1] - b[0] * a[1]; } if (area < 0) P.reverse();   // (counter-clockwise seen from above: outward is to the right of each side)
    const n = P.length, y0 = Math.max(...P.map(q => level(...q))) + 0.1, foot = Math.min(...P.map(q => level(...q))) - 0.6, far = Math.hypot(P[0][0] - 20, P[0][1] + 20) > 330, two = home && H > 6.2, head = y0 + (home ? Math.max(2.6, H - 1.7) : H), wall = home ? WALL[(G() * WALL.length) | 0] : HALL[(G() * HALL.length) | 0], tile = TILE[(G() * TILE.length) | 0];
    const V = P.map((q, k) => { const a = P[(k + n - 1) % n], b = P[(k + 1) % n], u = [q[0] - a[0], q[1] - a[1]], v = [b[0] - q[0], b[1] - q[1]], lu = Math.hypot(...u) || 1, lv = Math.hypot(...v) || 1, x = u[1] / lu + v[1] / lv, y = -u[0] / lu - v[0] / lv, l = Math.hypot(x, y) || 1, w = 1 / Math.max(0.5, (x * u[1] / lu - y * u[0] / lu) / l); return [x / l * w, y / l * w]; }), out = d => P.map((q, k) => [q[0] + V[k][0] * d, q[1] + V[k][1] * d]), at = (q, y) => [q[0], y, -q[1]];
    const ring = (A, B, ya, yb, col) => { for (let k = 0; k < n; k++) { const m = (k + 1) % n; quad(at(A[k], ya), at(A[m], ya), at(B[m], yb), at(B[k], yb), col); } }, lid = (A, y, col) => { const T = THREE.ShapeUtils.triangulateShape(A.map(q => new THREE.Vector2(...q)), []), s = p.length / 3; for (const q of A) { p.push(q[0], y, -q[1]); c.push(...col); } for (const t of T) ix.push(s + t[0], s + t[1], s + t[2]); };
    ring(P, P, foot, head, wall);
    if (home) { const xs = P.map(q => q[0]), ys = P.map(q => q[1]), w = Math.min(Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)), inset = Math.min(2.2, w * 0.24), e = out(0.5), r = out(-inset); ring(e, e, head - 0.18, head + 0.02, tile); ring(e, r, head + 0.02, head + 0.4 + inset * 0.42, tile); lid(r, head + 0.4 + inset * 0.42, tile); } else { const e = out(-0.3); ring(P, e, head, head, wall); ring(e, e, head, head - 0.4, wall.map(v => v * 0.8)); lid(e, head - 0.4, ROOF); }
    if (!far) for (let k = 0; k < n; k++) { const a = P[k], b = P[(k + 1) % n], l = Math.hypot(b[0] - a[0], b[1] - a[1]); if (l < 3) continue; const ux = (b[0] - a[0]) / l, uy = (b[1] - a[1]) / l, m = Math.floor(l / (home ? 3.4 : 6.5)); for (let j = 0; j < m; j++) for (const f of two ? [0.95, 3.7] : [0.95]) { if (G() < (home ? 0.3 : 0.62)) continue; const big = home && f < 1 && G() < 0.14, w = big ? 1.25 : home ? 0.55 + 0.45 * G() : 1.2 + 1.2 * G(), s = l * (j + 0.5) / m, y = y0 + (big ? 0.05 : f), t = big ? 2.1 : home ? 1.15 : 1.7, e0 = [a[0] + ux * (s - w) + uy * 0.04, a[1] + uy * (s - w) - ux * 0.04], e1 = [a[0] + ux * (s + w) + uy * 0.04, a[1] + uy * (s + w) - ux * 0.04]; if (y + t > head - 0.15) continue; quad(at(e0, y), at(e1, y), at(e1, y + t), at(e0, y + t), big ? DOOR : PANE); } }
  });
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); const o = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92, side: THREE.DoubleSide })); o.name = 'round the park'; o.receiveShadow = false; scene.add(o);

  /* the cars: one row after another, some stalls empty (none on the evening of 13/2 beyond a few), the streets' kerbs */
  const G = rng(day === '2022-03-27' ? 27 : 13), full = day === '2022-03-27' ? [0.94, 0.86, 0.86, 0.7, 0.7, 0.6, 0.9, 0.6, 0.5, 0.4, 0.4, 0.95, 0.9, 0.9, 0.9] : [0.16, 0.1, 0.08, 0.06, 0.06, 0.1, 0.2, 0.1, 0.1, 0.05, 0.05, 0.6, 0.45, 0.4, 0.5], C = [];
  STALLS.forEach(({ a, b, nose, n }, r) => { for (let i = 0; i < n; i++) if (G() < full[r]) { const f = i / (n - 1); C.push([a[0] + (b[0] - a[0]) * f + (G() - 0.5) * 0.25, a[1] + (b[1] - a[1]) * f + (G() - 0.5) * 0.5, G() < 0.3 ? nose + 180 : nose, 0.05]); } });
  for (const [E, n0, n1, h] of [[181.6, -150, 440, 0], [158.6, 130, 214, 180]]) for (let N = n0; N < n1; N += 6.4) if (G() < 0.4) C.push([E, N, h, 0.0]);
  for (let E = -300; E < -160; E += 6.6) if (G() < 0.6) C.push([E, 214.6, 90, 0.0]);
  for (const s of [215, 292, 370]) for (let N = -150; N < 440; N += 7) if (G() < 0.35) C.push([s + (G() < 0.5 ? -3.6 : 3.6), N, 0, -1.05]);
  const mat = carMaterial(), m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), one = new THREE.Vector3(1, 1, 1), k3 = new THREE.Color(), by = new Map(), col = Array.isArray(CAR_COLOURS) ? CAR_COLOURS : ['#d9dad8', '#17191c', '#8f9498', '#5d6266', '#b9bcbe', '#7c1f22', '#1f3a5c', '#e6e5e0'];
  C.forEach(([E, N, h, dy], i) => { const d = Math.hypot(E + 14, N + 90), kind = [0, 2, 1, 2, 0, 3, 0, 2][(G() * 8) | 0], lod = d < 46 ? 0 : d < 110 ? 1 : 2, key = kind * 4 + lod; if (!by.has(key)) by.set(key, []); by.get(key).push([E, (dy < -0.5 ? -1.1 : level(E, N)) + 0.03, N, h, col[(G() * col.length) | 0]]); });
  for (const [key, L] of by) { const o = new THREE.InstancedMesh(carBody(key >> 2, key & 3), mat, L.length); L.forEach(([E, y, N, h, t], i) => { o.setMatrixAt(i, m4.compose(new THREE.Vector3(E, y, -N), q.setFromAxisAngle(up, -h * Math.PI / 180), one)); o.setColorAt(i, k3.set(t)); }); o.name = 'cars ' + key; o.castShadow = (key & 3) === 0; o.receiveShadow = true; o.frustumCulled = false; scene.add(o); }

  /* the park's lamps: a brown post, a dark box of light on it */
  const post = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.075, 0.09, 1, 8).translate(0, 0.5, 0), new THREE.MeshStandardMaterial({ color: '#6b5138', roughness: 0.85 }), LAMPS.length), head = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.30, 0.24, 0.34, 12), new THREE.MeshStandardMaterial({ color: '#2f2a26', roughness: 0.6 }), LAMPS.length);
  LAMPS.forEach(([E, N], i) => { const y = ground(E, N); post.setMatrixAt(i, m4.compose(new THREE.Vector3(E, y - 0.2, -N), q.identity(), new THREE.Vector3(1, 4.9, 1))); head.setMatrixAt(i, m4.compose(new THREE.Vector3(E, y + 4.8, -N), q.identity(), one)); }); for (const o of [post, head]) { o.name = 'lamps'; o.castShadow = true; o.frustumCulled = false; scene.add(o); }
  return { cars: C.length, houses: HOUSES.length, lamps: LAMPS.map(([E, N]) => [E, N, 0.12]) };
}
