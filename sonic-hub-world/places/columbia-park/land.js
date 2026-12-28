/* The ground of Columbia Park: the measured one (relief.js), green or bare as the aerial picture has it (LAWN), each day's own colours off his pictures (EVIDENCE.md); on it the walks, the tracks, the sand with its rocks, the car
   parks with their stalls, the streets round it, the open-air stage, the bowling greens. */
import * as THREE from 'three';
import { fbm, noise, lin, mix, step } from '../../engine/coast.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { layer, every, inside, near } from '../../engine/laid.js';
import { WALKS, TRACKS, SANDS, ROCKS, LOTS, STALLS, BOCCE, STAGE, GARDEN, PLOT, VIEWS, grid, inGrid, ground, LAWN } from './plan.js';

const std = o => new THREE.MeshStandardMaterial(o);
/** the grass of the two days: short and yellowed in February with straw-coloured patches (IMG_9304), greener at the end of March, clover in it, bare earth by the tables (IMG_9824, 9825) */
const GRASS = { '2022-02-13': { lush: lin('#6c7a3c'), green: lin('#828747'), dry: lin('#a5976a'), bare: lin('#927e60') }, '2022-03-27': { lush: lin('#637438'), green: lin('#7b8544'), dry: lin('#a49769'), bare: lin('#94805f') } };
const paved = [...WALKS, ...TRACKS].map(([w, L]) => [w / 2, L]);
/** whether something is laid over the ground there, and how far in from its edge */
export function over(E, N) {
  let d = -1e9; for (const [h, L] of paved) d = Math.max(d, h - near(L, E, N)); for (const P of [...SANDS, ...LOTS.map(l => l.ring), BOCCE.ring, STAGE.ring]) if (inside(P, E, N)) d = Math.max(d, near([...P, P[0]], E, N)); return d; }
const green = (E, N) => { const a = (E - LAWN.x) / LAWN.step - 0.5, b = (N - LAWN.n) / LAWN.step - 0.5, w = LAWN.rows[0].length, h = LAWN.rows.length, i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, g = (x, y) => +LAWN.rows[Math.max(0, Math.min(h - 1, y))][Math.max(0, Math.min(w - 1, x))]; if (a < -2 || b < -2 || a > w + 1 || b > h + 1) return 5 + 3 * (fbm(E * 0.02, N * 0.02) - 0.5) * 2; return (g(i, j) * (1 - u) + g(i + 1, j) * u) * (1 - v) + (g(i, j + 1) * (1 - u) + g(i + 1, j + 1) * u) * v; };
/** how far a spot lies from the nearest place he stood at */
const off = (E, N) => Math.min(...Object.values(VIEWS).map(v => Math.hypot(v.pose[0] - E, -v.pose[2] - N)));
export const inGarden = (E, N) => inside(GARDEN.west.ring, E, N) || inside(GARDEN.east.ring, E, N);

/** turf from above, a metre and a half of it: short blades every way, pale over dark, clover leaves among them */
export const turfTex = day => canvasTex(1024, 1024, (g, w, h) => {
  const G = rng(31); g.fillStyle = '#8a8a86'; g.fillRect(0, 0, w, h); const wrap = (x, y, r, f) => { for (const dx of [0, x < r ? w : x > w - r ? -w : null]) for (const dy of [0, y < r ? h : y > h - r ? -h : null]) if (dx !== null && dy !== null) f(x + dx, y + dy); };
  for (let k = 0; k < 4; k++) for (let i = 0; i < 9500; i++) { const x = G() * w, y = G() * h, a = G() * 6.283, l = 8 + 17 * G(), v = (64 + 42 * k + 60 * G()) | 0, q = G(); g.strokeStyle = q < 0.18 ? `rgb(${v + 26},${v + 14},${v * 0.72 | 0})` : `rgb(${v * 0.96 | 0},${v},${v * 0.82 | 0})`; g.lineWidth = 1.1 + 1.5 * G(); wrap(x, y, 30, (X, Y) => { g.beginPath(); g.moveTo(X, Y); g.quadraticCurveTo(X + Math.cos(a) * l * 0.6 + (G() - 0.5) * 4, Y + Math.sin(a) * l * 0.6, X + Math.cos(a + 0.3) * l, Y + Math.sin(a + 0.3) * l); g.stroke(); }); }
  if (day === '2022-03-27') for (let i = 0; i < 260; i++) { const x = G() * w, y = G() * h, r = 5 + 5 * G(), a = G() * 6.283, v = 96 + 50 * G() | 0; wrap(x, y, 24, (X, Y) => { g.fillStyle = `rgb(${v * 0.82 | 0},${v},${v * 0.74 | 0})`; for (let k = 0; k < 3; k++) { const t = a + k * 2.094; g.beginPath(); g.ellipse(X + Math.cos(t) * r * 0.8, Y + Math.sin(t) * r * 0.8, r * 0.78, r * 0.62, t, 0, 7); g.fill(); } }); }
});
const grit = (seed, base, specks, n = 14000, size = 512, more = null) => canvasTex(size, size, (g, w, h) => { const G = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < 30; i++) { g.globalAlpha = 0.05; g.fillStyle = specks[i % specks.length]; g.beginPath(); g.ellipse(G() * w, G() * h, 30 + G() * 90, 14 + G() * 50, G() * 3, 0, 7); g.fill(); } g.globalAlpha = 0.34; for (let i = 0; i < n; i++) { g.fillStyle = specks[i % specks.length]; g.fillRect(G() * w, G() * h, 0.7 + G() * 1.8, 0.7 + G() * 1.8); } g.globalAlpha = 1; more && more(g, w, h, G); });
const concreteTex = () => grit(12, '#c2bcae', ['#9d978a', '#d6d1c5', '#aaa497'], 9000, 512, (g, w, h) => { g.fillStyle = 'rgba(96,90,80,0.55)'; for (let y = 0; y < h; y += 256) g.fillRect(0, y, w, 3); });
const trackTex = () => grit(13, '#c0a27a', ['#9b7f5b', '#d8bf98', '#8b7354', '#cdb38b'], 16000);
const sandTex = () => grit(14, '#c9b795', ['#b19d78', '#dccfb2', '#a3906c'], 15000, 512, (g, w, h, G) => { for (let i = 0; i < 240; i++) { const x = G() * w, y = G() * h, r = 6 + 9 * G(); g.fillStyle = 'rgba(122,104,76,0.20)'; g.beginPath(); g.ellipse(x, y, r, r * 0.6, G() * 3, 0, 7); g.fill(); g.fillStyle = 'rgba(240,228,204,0.22)'; g.beginPath(); g.ellipse(x + r * 0.4, y + r * 0.4, r * 0.7, r * 0.35, G() * 3, 0, 7); g.fill(); } });
const asphaltTex = () => grit(11, '#6c6a67', ['#3d3c3b', '#918f8b', '#55534f', '#7e7b76'], 16000);
const dirtTex = () => grit(15, '#75695a', ['#5b5045', '#8d8170', '#4d443a', '#998c7a'], 18000, 512, (g, w, h, G) => { for (let i = 0; i < 700; i++) { g.strokeStyle = i % 3 ? 'rgba(178,160,120,0.55)' : 'rgba(84,92,48,0.55)'; g.lineWidth = 1 + G(); const x = G() * w, y = G() * h, a = G() * 6.283; g.beginPath(); g.moveTo(x, y); g.lineTo(x + Math.cos(a) * 12, y + Math.sin(a) * 12); g.stroke(); } });
const carpetTex = () => grit(16, '#4f8a55', ['#3f7646', '#63a069', '#2f5d37'], 15000);

/** one grid of the ground as a mesh, cut `fine` times finer than the model where he comes near or something is laid on it (there it lies a little lower); elsewhere the model's own cells, whose edges run straight, so that the two meet */
function sheet(id, day, fine, hole) {
  const g = grid(id), S = g.step / fine, w = (g.w - 1) * fine + 1, h = (g.h - 1) * fine + 1, P = new Float32Array(w * h * 3), low = new Uint8Array(w * h), K = new Float32Array(w * h * 3), U = new Float32Array(w * h * 2), Q = [], C = GRASS[day];
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const E = g.x + i * S, N = g.n + j * S, k = j * w + i, o = id === 'gan' ? over(E, N) : -1, y = ground(E, N) - (id === 'gan' ? (o > 0.5 ? 0.14 : 0) : 0.02), q = green(E, N) + (fbm(E * 0.16 + 3, N * 0.16) - 0.5) * 3.2 - (day === '2022-03-27' ? 3.4 * step(17, 6, Math.hypot(E + 17, N + 82)) * step(0.36, 0.6, fbm(E * 0.13 + 30, N * 0.13)) : 1.3 * step(0.42, 0.62, fbm(E * 0.07 + 12, N * 0.07))), big = fbm(E * 0.03, N * 0.03);
    let c = mix(C.bare, C.dry, step(0.6, 2.4, q)); c = mix(c, C.green, step(2.2, 5.0, q)); c = mix(c, C.lush, step(5.2, 8.4, q + (big - 0.5) * 2)); const v = 0.92 + 0.30 * fbm(E * 0.5 + 9, N * 0.5);
    low[k] = o > 0.5 ? 1 : 0; P.set([E, y, -N], k * 3); K.set([c[0] * v, c[1] * v, c[2] * v * 1.45], k * 3); U.set([E / 1.5, N / 1.5], k * 2);
  }
  const whole = new Uint8Array(w * h); if (fine === 2) for (let j = 0; j < h - 1; j += 2) for (let i = 0; i < w - 1; i += 2) { let flat = off(g.x + (i + 1) * S, g.n + (j + 1) * S) > 42; for (let n = 0; flat && n < 9; n++) flat = !low[(j + (n / 3 | 0)) * w + i + n % 3]; if (!flat) continue; const a = j * w + i; whole[a] = whole[a + 1] = whole[a + w] = whole[a + w + 1] = 1; if ((i + j) / 2 % 2) Q.push(a, a + 2, a + 2 * w + 2, a, a + 2 * w + 2, a + 2 * w); else Q.push(a, a + 2, a + 2 * w, a + 2, a + 2 * w + 2, a + 2 * w); }
  for (let j = 0; j < h - 1; j++) for (let i = 0; i < w - 1; i++) { if (whole[j * w + i]) continue; const E = g.x + (i + 0.5) * S, N = g.n + (j + 0.5) * S; if (hole && inGrid(grid(hole), E, N, S * 0.5)) continue; const a = j * w + i; if ((i + j) % 2) Q.push(a, a + 1, a + w + 1, a, a + w + 1, a + w); else Q.push(a, a + 1, a + w, a + 1, a + w + 1, a + w); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.BufferAttribute(P, 3)); o.setAttribute('color', new THREE.BufferAttribute(K, 3)); o.setAttribute('uv', new THREE.BufferAttribute(U, 2)); o.setIndex(Q); o.computeVertexNormals(); return o;
}
/** a many-sided piece on the ground, cut until no side is longer than s */
export function drape(b, m, L, lift, u, s = 2.4) {
  const P = L.map(p => [...p]); let T = THREE.ShapeUtils.triangulateShape(P.map(p => new THREE.Vector2(...p)), []);
  for (let round = 0; round < 9; round++) { const half = new Map(), mid = (i, j) => { const k = i < j ? i * 1e5 + j : j * 1e5 + i; if (!half.has(k)) { const l = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); half.set(k, l > s ? P.push([(P[i][0] + P[j][0]) / 2, (P[i][1] + P[j][1]) / 2]) - 1 : -1); } return half.get(k); }, O = []; let cut = false;
    for (const [i, j, k] of T) { const a = mid(i, j), c = mid(j, k), d = mid(k, i), n = (a >= 0) + (c >= 0) + (d >= 0); if (n) cut = true;
      if (n === 0) O.push([i, j, k]); else if (n === 3) O.push([i, a, d], [a, j, c], [d, c, k], [a, c, d]);
      else if (n === 1) { if (a >= 0) O.push([i, a, k], [a, j, k]); else if (c >= 0) O.push([i, j, c], [i, c, k]); else O.push([i, j, d], [d, j, k]); }
      else if (a < 0) O.push([i, j, c], [i, c, d], [d, c, k]); else if (c < 0) O.push([i, a, d], [a, j, k], [a, k, d]); else O.push([i, a, c], [a, j, c], [i, c, k]); }
    T = O; if (!cut) break; }
  b.geo(m, layer(ground).flat(P, P.map(([E, N]) => [E / u, N / u]), T.flat(), lift), { cast: false });
}

export function buildLand({ b, scene, day }) {
  const L = layer(ground), nc = { cast: false }, turf = std({ map: turfTex(day), vertexColors: true, roughness: 0.96 }); turf.name = 'turf'; turf.color.setScalar(1.62);
  for (const [id, fine, hole] of [['gan', 2, null], ['xa', 1, 'gan']]) { const m = new THREE.Mesh(sheet(id, day, fine, hole), turf); m.name = 'ground ' + id; m.receiveShadow = true; scene.add(m); }
  const S = { walk: std({ map: concreteTex(), roughness: 0.9 }), track: std({ map: trackTex(), roughness: 0.97 }), sand: std({ map: sandTex(), roughness: 1 }), asphalt: std({ map: asphaltTex(), roughness: 0.93 }), dirt: std({ map: dirtTex(), roughness: 1 }), carpet: std({ map: carpetTex(), roughness: 1 }), line: std({ color: '#d8d6cc', roughness: 0.8 }), kerb: std({ color: '#b3ad9f', roughness: 0.92 }), yellow: std({ color: '#c39a35', roughness: 0.8 }) };
  // the world beyond the park's own measured ground: flat, the streets on it
  { const f = grid('xa'), x0 = f.x, x1 = f.x + (f.w - 1) * f.step, z1 = -f.n, z0 = -(f.n + (f.h - 1) * f.step), P = []; for (const [a, c, d, e] of [[-1400, z1, 1400, 1400], [-1400, -1400, 1400, z0], [-1400, z0, x0, z1], [x1, z0, 1400, z1]]) P.push(a, -1.15, c, a, -1.15, e, d, -1.15, e, a, -1.15, c, d, -1.15, e, d, -1.15, c); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals(); const m = new THREE.Mesh(g, std({ color: '#7d7b66', roughness: 1 })); m.name = 'far ground'; scene.add(m); }   // (round the measured sheet, not under it: the lawn's hollow lies lower)
  for (const [w, line] of WALKS) L.strip(b, S.walk, line, w, 0.035, 2.4, 2);
  for (const [w, line] of TRACKS) L.strip(b, S.track, line, w, 0.028, 2.6, 2);
  for (const p of SANDS) drape(b, S.sand, p, 0.022, 3);
  LOTS.forEach((l, i) => { drape(b, S.asphalt, l.ring, 0.03 + i * 0.002, 5, 3.2); if (i !== 2) L.wall(b, S.kerb, [...l.ring, l.ring[0]], 0.16, 0.15, 3); });
  /* the stalls' white lines: one between every two, and one at each end */
  for (const { a, b: c, nose, n } of STALLS) { const t = nose * Math.PI / 180, x = Math.sin(t), y = Math.cos(t); for (let i = 0; i <= n; i++) { const f = (i - 0.5) / (n - 1), E = a[0] + (c[0] - a[0]) * f, N = a[1] + (c[1] - a[1]) * f; L.strip(b, S.line, [[E - x * 2.4, N - y * 2.4], [E + x * 2.4, N + y * 2.4]], 0.1, 0.052, 1, 1, 2.4); } }
  /* W 190th Street along the south, Prairie Avenue along the east, their middle lines; 186th Street's bend and the yards' lane in the north */
  const street = (line, w, mid) => { L.strip(b, S.asphalt, line, w, 0.0, 5, 6, 8, () => -0.06); if (mid) for (const d of [-0.12, 0.12]) L.strip(b, S.yellow, line.map(([E, N], i) => { const [e, n] = line[Math.min(line.length - 1, i + 1)], [p, q] = line[Math.max(0, i - 1)], l = Math.hypot(e - p, n - q); return [E - (n - q) / l * d, N + (e - p) / l * d]; }), 0.1, 0.0, 1, 1, 12, () => -0.045); };
  street([[-560, -182], [-230, -182], [0, -182], [150, -182], [420, -182]], 25, true); street([[170, -400], [170, -182], [169.4, 0], [169.2, 120], [168.6, 260], [168, 460]], 25, true); street([[-560, 219], [-300, 219], [-166, 222.6], [-150, 226], [-142, 236], [-142, 330]], 11, true); street([[-150, 222], [96, 222]], 7, false);
  L.strip(b, S.walk, [[156, -160], [155.2, -40], [155, 90], [155, 214]], 2.2, 0.03, 2.4, 1); 
  /* the bowling greens, the stage's floor */
  drape(b, S.walk, BOCCE.ring, 0.026, 2.4); for (const [e0, e1, n0, n1] of BOCCE.lanes) drape(b, S.carpet, [[e0, n0], [e1, n0], [e1, n1], [e0, n1]], 0.04, 3, 4); drape(b, S.track, STAGE.ring, 0.03, 2.6);
  /* the garden's bare earth, its lanes */
  const lane = std({ map: trackTex(), roughness: 1, color: '#d9cdb8' }); for (const k of ['west', 'east']) drape(b, S.dirt, GARDEN[k].ring, 0.018, 2.2, 3); for (const [w, line] of GARDEN.lanes) L.strip(b, lane, line, w, 0.03, 2.6, 2);
  /* the rocks: big pale ones set side by side, smaller ones between */
  { const G = rng(77), R = [], q = new THREE.Quaternion(), e = new THREE.Euler(), c = new THREE.Color(), tone = ['#b7ab96', '#a89c87', '#c4b9a4', '#9b907d', '#b09c83']; for (const { w, line } of ROCKS) for (const [E, N] of every(line, 0.85)) for (let k = 0; k < 2; k++) { const r = (k ? 0.24 : 0.42) + 0.34 * G() * (k ? 0.6 : 1), x = E + (G() - 0.5) * w, n = N + (G() - 0.5) * w; R.push([x, ground(x, n) + r * 0.22, n, r]); }
    const stone = n => { const g = new THREE.IcosahedronGeometry(1, n), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 0.78 + 0.44 * noise(x * 1.6 + z + 9, y * 1.7 + z * 1.3 + 20); p.setXYZ(i, x * k, y * k * 0.78, z * k); } g.computeVertexNormals(); return g; };
    const mat = std({ color: '#ffffff', roughness: 0.95, flatShading: true }), all = R.map(([E, y, N, r]) => { q.setFromEuler(e.set((G() - 0.5) * 0.6, G() * 6.283, (G() - 0.5) * 0.6)); return [new THREE.Matrix4().compose(new THREE.Vector3(E, y, -N), q, new THREE.Vector3(r * (1 + 0.4 * G()), r * (0.8 + 0.3 * G()), r)), tone[G() * 5 | 0], off(E, N) < 34]; });
    for (const near of [true, false]) { const A = all.filter(a => a[2] === near), o = new THREE.InstancedMesh(stone(near ? 1 : 0), mat, A.length); A.forEach((a, i) => { o.setMatrixAt(i, a[0]); o.setColorAt(i, c.set(a[1])); }); o.name = 'rocks'; o.castShadow = near; o.receiveShadow = true; o.frustumCulled = false; scene.add(o); } }
  void PLOT; void nc; return S;
}
