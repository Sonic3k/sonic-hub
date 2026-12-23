/* The ground, the paths, the rocks, the far shores and the town. It is night: what the lamps give is worked out once for every point of the ground and painted on it (lit). */
import * as THREE from 'three';
import { rng } from '../../engine/tex.js';
import { grid, inGrid, ground, near, LAMPS, SEA, STOOD } from './plan.js';
import { PATHS, BUILDINGS, TREES, BREAKWATER } from './measured.js';

const hash = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); }, noise = (x, y) => { const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b); return (hash(i, j) * (1 - u) + hash(i + 1, j) * u) * (1 - v) + (hash(i, j + 1) * (1 - u) + hash(i + 1, j + 1) * u) * v; };
const lin = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
/** how much light stands at a point: the night's own, and each lamp's by its distance and the slant */
export function lit(E, N, y) { let s = 0; for (const l of LAMPS) { const d2 = (l.E - E) ** 2 + (l.N - N) ** 2; if (d2 > 1600) continue; const h = ground(l.E, l.N) + 4.1 - y, r2 = d2 + h * h; s += 15 * Math.max(0.12, h / Math.sqrt(r2)) / (r2 + 3); } return 0.055 + Math.min(1.35, s); }
const LAMP = [1.0, 0.95, 0.82], NIGHT = [0.62, 0.72, 1.0];
export const shade = (c, E, N, y, k = 1) => { const s = lit(E, N, y) - 0.055, a = 0.055; return [0, 1, 2].map(i => c[i] * k * (s * LAMP[i] + a * NIGHT[i] * 1.5)); };

const main = PATHS.filter(([, p]) => p.length > 1), wide = ([k, p]) => (k === 'cycleway' ? 5.2 : 3.0);
function park(mat) {
  const g = grid('park'), P = [], C = [], Q = [], at = new Int32Array(g.w * g.h).fill(-1), grass = lin('#5f8a36'), dry = lin('#6f8040'), stone = lin('#8d877c');
  const v = (i, j) => { const k = j * g.w + i; if (at[k] >= 0) return at[k]; const E = g.x + i * g.step, N = g.n + j * g.step, h = g.at(i, j), f = noise(E * 0.7, N * 0.7), b = noise(E * 0.06, N * 0.06), c = h < 2.9 ? stone : grass.map((q, m) => q + (dry[m] - q) * b); P.push(E, h, -N); C.push(...shade(c, E, N, h, 0.72 + 0.5 * f)); return (at[k] = P.length / 3 - 1); };
  for (let j = 0; j < g.h - 1; j++) for (let i = 0; i < g.w - 1; i++) { if ([g.at(i, j), g.at(i + 1, j), g.at(i, j + 1), g.at(i + 1, j + 1)].every(h => h < 0)) continue; const a = v(i, j), b = v(i + 1, j), c = v(i + 1, j + 1), d = v(i, j + 1); Q.push(a, b, c, a, c, d); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); o.setIndex(Q); const m = new THREE.Mesh(o, mat); m.name = 'park'; return m;
}
function paths(mat) {
  const P = [], C = [], Q = [], con = lin('#a39c8e'), line = lin('#d8d2c0'); let k = 0;
  const strip = (L, w, c0, y, dash) => { const S = []; let run = 0; for (let i = 1; i < L.length; i++) { const [a, n] = L[i - 1], [c, e] = L[i], l = Math.hypot(c - a, e - n), q = Math.max(1, Math.ceil(l / 1.2)); for (let j = i === 1 ? 0 : 1; j <= q; j++) S.push([a + (c - a) * j / q, n + (e - n) * j / q]); } S.forEach(([E, N], i) => { const [a, n] = S[Math.max(0, i - 1)], [c, e] = S[Math.min(S.length - 1, i + 1)], l = Math.hypot(c - a, e - n) || 1, nx = -(e - n) / l, ny = (c - a) / l; if (i) run += Math.hypot(E - S[i - 1][0], N - S[i - 1][1]); for (let s = 0; s <= 4; s++) { const d = (s / 4 - 0.5) * w, x = E + nx * d, z = N + ny * d, h = ground(x, z) + y; P.push(x, h, -z); C.push(...shade(c0, x, z, h, 0.85 + 0.25 * noise(x * 1.3, z * 1.3))); } if (i && !(dash && Math.floor(run / 2.4) % 3 !== 0)) for (let s = 0; s < 4; s++) { const a0 = k - 5 + s, b0 = k + s; Q.push(a0, b0, b0 + 1, a0, b0 + 1, a0 + 1); } k += 5; }); };
  for (const p of main) { strip(p[1], wide(p), con, 0.07); if (p[0] === 'cycleway' && p[1].length > 5) strip(p[1], 0.12, line, 0.085, true); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); o.setIndex(Q); const m = new THREE.Mesh(o, mat); m.name = 'paths'; return m;
}
/** the wall of boulders along the water, where the ground falls to it */
function rocks(mat) {
  const G = rng(31), L = [], c = new THREE.Color(), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), s = new THREE.Vector3(), base = lin('#8b8477'); for (let t = 0; t < 90000 && L.length < 1500; t++) { const E = -300 + G() * 385, N = -72 + G() * 172, h = ground(E, N); if (h < 0.2 || h > 4.3 || Math.abs(ground(E + 2, N) - h) + Math.abs(ground(E, N + 2) - h) < 0.55 || main.some(p => near(p[1], E, N) < wide(p) / 2 + 0.5)) continue; if (N > 0 && G() < 0.5) continue; L.push([E, h, N, 0.45 + 0.75 * G() ** 1.6]); }
  const g = new THREE.IcosahedronGeometry(1, 1), p = g.attributes.position, col = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 0.74 + 0.5 * noise(x * 1.7 + z + 9, y * 1.7 + 20); p.setXYZ(i, x * k, y * k * 0.72, z * k); } g.computeVertexNormals(); const n = g.attributes.normal; for (let i = 0; i < p.count; i++) { const k = 0.45 + 0.55 * Math.max(0, n.getY(i)) + 0.12 * n.getX(i); col.push(k, k, k); } g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3));
  const o = new THREE.InstancedMesh(g, mat, L.length); L.forEach(([E, h, N, r], i) => { o.setMatrixAt(i, M.compose(v.set(E, h + 0.1, -N), q.setFromEuler(e.set((G() - 0.5) * 0.8, G() * 6.28, (G() - 0.5) * 0.8)), s.set(r, r, r * (0.8 + 0.4 * G())))); const k = shade(base, E, N, h + 0.6, 0.8 + 0.5 * G()); o.setColorAt(i, c.setRGB(...k)); }); o.name = 'rocks'; o.frustumCulled = false; return o;
}

/* ── what is far: dark land, the breakwater, trees against the port's glow, the town's houses ── */
function far(mat) {
  const P = [], C = [], Q = [], dark = [0.0045, 0.005, 0.007], put = (x, y, z, c) => { P.push(x, y, z); C.push(...c); return P.length / 3 - 1; };
  for (const [id, finer, top] of [['town', 'park', 30], ['port', 'town', 60]]) { const g = grid(id), f = grid(finer), at = new Int32Array(g.w * g.h).fill(-1), v = (i, j) => { const k = j * g.w + i; if (at[k] < 0) at[k] = put(g.x + i * g.step, Math.min(top, g.at(i, j)), -(g.n + j * g.step), dark); return at[k]; }; for (let j = 0; j < g.h - 1; j++) for (let i = 0; i < g.w - 1; i++) { if ([g.at(i, j), g.at(i + 1, j), g.at(i, j + 1), g.at(i + 1, j + 1)].every(h => h < 0) || inGrid(f, g.x + (i + 0.5) * g.step, g.n + (j + 0.5) * g.step, g.step * 0.4)) continue; Q.push(v(i, j), v(i + 1, j), v(i + 1, j + 1), v(i, j), v(i + 1, j + 1), v(i, j + 1)); } }
  const box = (p, y0, y1, c) => { const L = [...p, p[0]]; let a = 0; for (let i = 0; i < p.length; i++) a += p[i][0] * L[i + 1][1] - L[i + 1][0] * p[i][1]; for (let i = 1; i < L.length; i++) { const [q, r] = a > 0 ? [L[i - 1], L[i]] : [L[i], L[i - 1]], n = [put(q[0], y0, -q[1], c), put(r[0], y0, -r[1], c), put(r[0], y1, -r[1], c), put(q[0], y1, -q[1], c)]; Q.push(n[0], n[1], n[2], n[0], n[2], n[3]); } const t = THREE.ShapeUtils.triangulateShape(p.map(q => new THREE.Vector2(...q)), []), b = p.map(q => put(q[0], y1, -q[1], c)); for (const [i, j, k] of t) if (a > 0) Q.push(b[i], b[j], b[k]); else Q.push(b[i], b[k], b[j]); };
  for (const [h, p] of BUILDINGS) { const q = p.slice(0, -1); if (q.length > 2) box(q, 0, h + 3.5, h > 20 ? [0.012, 0.012, 0.017] : [0.03, 0.024, 0.02]); } box(BREAKWATER.slice(0, -1), 0, 3.2, [0.006, 0.007, 0.009]);
  // the trees of the park across the water: dark heads against the glow (their places a guess; how high they stand from IMG_3519)
  const G = rng(8); for (let i = 0; i < 90; i++) { const a = (151.5 + 39 * G()) * Math.PI / 180, d = 690 + 150 * G() + (a < 2.79 ? 90 : 0), x = STOOD[0] + Math.sin(a) * d, z = -(STOOD[1] + Math.cos(a) * d), w = 6 + 7 * G(), h = 7 + 9 * G(), palm = i % 4 === 0; const n = 7, c = put(x, (palm ? h + 5 : h) + 1.5, z, dark), r = []; for (let k = 0; k <= n; k++) { const t = k / n * Math.PI * 2; r.push(put(x + Math.cos(t) * (palm ? 2.4 : w) * Math.cos(a), (palm ? h + 4 : h * 0.62) + Math.sin(t) * (palm ? 1.6 : h * 0.42), z + Math.cos(t) * (palm ? 2.4 : w) * Math.sin(a), dark)); } for (let k = 0; k < n; k++) Q.push(c, r[k], r[k + 1]); const tw = palm ? 0.35 : 0.8, t0 = put(x - tw * Math.cos(a), 1, z - tw * Math.sin(a), dark), t1 = put(x + tw * Math.cos(a), 1, z + tw * Math.sin(a), dark); Q.push(t0, t1, c); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); o.setIndex(Q); const m = new THREE.Mesh(o, mat); m.name = 'far'; m.layers.enable(1); return m;
}
export function buildLand(scene) {
  const own = () => { const m = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide }); m.userData.noCast = true; return m; }, G = own(), F = own(); scene.add(park(G), paths(G), rocks(G), far(F)); return { near: G };
}
export { TREES, SEA };
