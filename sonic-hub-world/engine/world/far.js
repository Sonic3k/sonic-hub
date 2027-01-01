/* What stands beyond the squares held round the eye (tiles.js): the city out to `reach`, the hills and the mountains
   round the basin, the towers of the skylines, the ground and the sea under them. Until 30/12/2026 a world ended in white
   air nine hundred metres off; the road to his house runs straight at the Palos Verdes hills, and they were not there.

   A world says so with `beyond`: { dir: the folder of data/far.py's files beside its tiles, reach?: metres, air: { hour: {
   high: how thick the haze lies, m (over a hill's top the air is clearer than at its foot), near, rim: how much of the streets'
   haze lies before the first of the hills and out to the mountains (over one: more), hill: [its colour in the sun,
   in the shade], city: [how bright its lamps are, how bright its windows] after dark (none by day) } } }; how thick the air
   is comes from the hour's own fog (engine/light.js: [the colour of the sky's rim, −share a metre, 1]).

   What it costs: nothing is built for good. What stands in the squares in range that are not held in full, and lies
   before the eye (as wide as its picture is), is copied into one list of walls, one of roofs, one of trees, one of palms
   whenever the eye has gone MOVE metres or turned TURN: a draw call each. Of a box go in the two walls it turns to the eye,
   and its roof where the eye is above it; of a crown the half that faces the eye: what lies behind was never seen from
   there, and it was half of all this costs. A square's things lie biggest first: far off only the first of them are taken.
   stands? in `beyond`: [[x, z, length, width, its turn (degrees), height, wall, roof]] what a world built by hand where its tiles have nothing (its sites are not drawn from this far).
   A square the map was not fetched for wears homes and trees strewn by a rule (GUESSED: far.json `squares` says which
   are known). */
import * as THREE from 'three';

const T = 500, MOVE = 50, TURN = 9 * Math.PI / 180, RISE = 2.5, DOWN = -0.35;       // (RISE: how far the eye may climb before the roofs are looked over again; DOWN: the far ground lies a hand under the squares' own)
const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const mod = (a, n) => ((a % n) + n) % n;                                          // (the squares north and west of the origin count below nought)
/** how many of a square's things are taken at a distance (its nearest corner's) */
const share = d => (d < 1500 ? 1 : d < 2300 ? 0.6 : d < 3200 ? 0.34 : 0.2);

/* a box without its floor: the two of its walls that face the eye (fill() turns the box so that they do), its roof */
function boxes() {
  const w = new THREE.BufferGeometry(), r = new THREE.BufferGeometry(), P = [], N = [], I = [], S = [[1, 0], [0, 1]];
  S.forEach(([nx, nz], k) => { const tx = -nz * 0.5, tz = nx * 0.5, x = nx * 0.5, z = nz * 0.5; P.push(x + tx, 0, z + tz, x - tx, 0, z - tz, x - tx, 1, z - tz, x + tx, 1, z + tz); for (let i = 0; i < 4; i++) N.push(nx, 0, nz); const a = k * 4; I.push(a, a + 1, a + 2, a, a + 2, a + 3); });
  w.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); w.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); w.setIndex(I);
  r.setAttribute('position', new THREE.Float32BufferAttribute([-0.5, 1, -0.5, -0.5, 1, 0.5, 0.5, 1, 0.5, 0.5, 1, -0.5], 3)); r.setAttribute('normal', new THREE.Float32BufferAttribute([0, 1, 0, 0, 1, 0, 0, 1, 0, 0, 1, 0], 3)); r.setIndex([0, 1, 2, 0, 2, 3]);
  return [w, r];
}
/* half a round thing, the half on +z: a point on top, one below, a rim [radius, height] of n places from a little behind the one side to a little behind the other */
function half(P, C, I, top, foot, rim, ctop, crim, cfoot) {
  const a = P.length / 3, n = rim.length; P.push(0, top, 0); C.push(...ctop); rim.forEach(([r, y], k) => { const t = -1.68 + 3.36 * k / (n - 1); P.push(Math.sin(t) * r, y, Math.cos(t) * r); C.push(...crim); }); P.push(0, foot, 0); C.push(...cfoot);
  for (let k = 0; k < n - 1; k++) { const b = a + 1 + k, c = b + 1; I.push(a, b, c, a + n + 1, c, b); }
}
const made = (P, C, I) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeVertexNormals(); return g; };
/* a crown, one unit being its radius (plants.js treeFarUnit from a kilometre off: a dome on nothing) */
function crown() { const P = [], C = [], I = [], k = v => [v, v, v]; half(P, C, I, 2.1, 0.62, [[0.95, 1.36], [1.02, 1.5], [0.96, 1.26], [1.0, 1.46]], k(1), k(0.8), k(0.42)); return made(P, C, I); }
/* a palm, its height one unit, its mop two metres round: a trunk, one sheet a little wider than it is (a line thinner than a pixel flickers) */
function palm() {
  const P = [-0.3, 0, 0, 0.3, 0, 0, 0.3, 0.97, 0, -0.3, 0.97, 0], bark = [0.21, 0.16, 0.11], leaf = [0.075, 0.125, 0.035], C = [...bark, ...bark, ...bark, ...bark], I = [0, 1, 2, 0, 2, 3]; half(P, C, I, 1.05, 0.93, [[2, 0.985], [2, 0.985], [2, 0.985], [2, 0.985]], leaf, leaf, leaf); return made(P, C, I);
}

/* the hills: a colour by the sun and by how high a thing stands, then the air between: thick below, thin above — as much haze as the light meets on its slant way down through it */
const HILL_VERT = `attribute vec3 tone; uniform vec3 uSun, uLit, uShade; uniform float uThick, uHigh, uEye; varying vec3 vCol; varying float vAir;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0); float d = distance(w.xyz, cameraPosition), y = max((w.y - uEye) / uHigh, 0.02);
  vCol = tone * mix(uShade, uLit, max(dot(normal, uSun), 0.0)); vAir = 1.0 - exp(-uThick * d * (1.0 - exp(-y)) / y);
  gl_Position = projectionMatrix * viewMatrix * w; }`;
const HILL_FRAG = `uniform vec3 uAir; varying vec3 vCol; varying float vAir;
void main() { gl_FragColor = vec4(mix(vCol, uAir, vAir), 1.0);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

/** → { update(eye, dir), setHour(id, hour's light, the sunlight's travel), ready, info } · held: (i, j) → is that square there in full */
export function setupFar(scene, { base, beyond, held, small }) {
  const root = new THREE.Group(); root.name = 'beyond'; scene.add(root);
  const reach = beyond.reach || 4200, cap = small ? [5200, 2600, 1000, 2600] : [11000, 5200, 2200, 5200], get = (f, bin) => fetch(base + beyond.dir + f).then(r => { if (!r.ok) throw new Error(f + ': HTTP ' + r.status); return bin ? r.arrayBuffer() : r.json(); });
  const std = o => new THREE.MeshStandardMaterial({ roughness: 1, metalness: 0, ...o }), G = boxes();
  const pool = (name, geo, mat, n, tint = true) => { const m = new THREE.InstancedMesh(geo, mat, n); m.name = 'beyond: ' + name; m.count = 0; m.frustumCulled = false; m.matrixAutoUpdate = false; m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); if (tint) { m.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3); m.instanceColor.setUsage(THREE.DynamicDrawUsage); } m.renderOrder = -4; root.add(m); return m; };
  const walls = pool('walls', G[0], std({}), cap[0]), roofs = pool('roofs', G[1], std({}), cap[0]), trees = pool('trees', crown(), std({ vertexColors: true }), cap[1]), palms = pool('palms', palm(), std({ vertexColors: true }), cap[2], false);
  /* its lamps and windows after dark: points, each as bright as the air lets it be */
  const spark = new THREE.Points(new THREE.BufferGeometry(), new THREE.PointsMaterial({ size: small ? 1.6 : 2, sizeAttenuation: false, vertexColors: true, transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending })); spark.name = 'beyond: lights'; spark.frustumCulled = false; spark.visible = false; spark.renderOrder = 3;
  spark.geometry.setAttribute('position', new THREE.BufferAttribute(new Float32Array(cap[3] * 3), 3).setUsage(THREE.DynamicDrawUsage)); spark.geometry.setAttribute('color', new THREE.BufferAttribute(new Float32Array(cap[3] * 3), 3).setUsage(THREE.DynamicDrawUsage)); spark.geometry.setDrawRange(0, 0); root.add(spark);
  const U = { uSun: { value: new THREE.Vector3(0, 1, 0) }, uLit: { value: new THREE.Color() }, uShade: { value: new THREE.Color() }, uAir: { value: new THREE.Color() }, uThick: { value: 0.0003 }, uHigh: { value: 300 }, uEye: { value: 1.3 } };
  const nearU = { ...U, uThick: { value: 0.0003 } }, hillMat = new THREE.ShaderMaterial({ uniforms: nearU, vertexShader: HILL_VERT, fragmentShader: HILL_FRAG }), rimMat = new THREE.ShaderMaterial({ uniforms: { ...U, uThick: { value: 0.0003 } }, vertexShader: HILL_VERT, fragmentShader: HILL_FRAG });   // (rimMat: what lies beyond the basin, its air as clear as the hour says of its own: on a grey morning the mountains are not there)
  hillMat.userData.noCast = rimMat.userData.noCast = true;
  const st = { squares: 0, boxes: 0, roofs: 0, trees: 0, palms: 0, lights: 0, files: 0, ms: 0 }, SQ = new Map(), files = new Map(), by = new Map(); let J = null, ground = null, night = null, hour = null, dirty = true; const at = { x: 1e9, y: 0, z: 1e9, dx: 0, dz: 1, wide: 0, held: '' };

  /* ── a square's things, ready to be copied: matrices and colours, the biggest first ── */
  const c = new THREE.Color(), lin = ([r, g, b]) => c.setRGB(r / 255, g / 255, b / 255, THREE.SRGBColorSpace).toArray();
  const PLAIN = [[226, 219, 205], [214, 204, 186], [236, 232, 224], [199, 190, 176], [205, 208, 208], [222, 200, 172]].map(lin), LEAF = [[84, 104, 58], [72, 92, 50], [97, 112, 66], [62, 80, 46], [104, 112, 76]].map(lin);   // (walls the frontage gives no colour of their own: the shares tilework.js draws them in, by eye)
  let WL = [], RF = [];
  function square(i, j, n, key = i + '_' + j) {
    const q = { i, j, nb: n[0], nt: n[1], np: n[2], nl: n[3], box: new Float32Array(n[0] * 16), wall: new Float32Array(n[0] * 3), roof: new Float32Array(n[0] * 3), tree: new Float32Array(n[1] * 16), leaf: new Float32Array(n[1] * 3), palm: new Float32Array(n[2] * 16), lamp: new Float32Array(n[3] * 2) }; SQ.set(key, q); return q;
  }
  const putBox = (q, k, x, z, l, w, a, h, wl, rf) => { const o = k * 16, B = q.box, s = Math.sin(a), e = Math.cos(a); B[o] = e * l; B[o + 2] = s * l; B[o + 5] = h; B[o + 8] = -s * w; B[o + 10] = e * w; B[o + 12] = x; B[o + 14] = z; B[o + 15] = 1; q.wall.set(wl, k * 3); q.roof.set(rf, k * 3); };
  const putTree = (q, k, x, z, r, tall, leaf) => { const o = k * 16, B = q.tree; B[o] = r; B[o + 5] = r * tall; B[o + 10] = r; B[o + 12] = x; B[o + 14] = z; B[o + 15] = 1; q.leaf.set(leaf, k * 3); };
  const putPalm = (q, k, x, z, h) => { const o = k * 16, B = q.palm; B[o] = 1; B[o + 5] = h; B[o + 10] = 1; B[o + 12] = x; B[o + 14] = z; B[o + 15] = 1; };
  const TALL = [1, 1.35, 2.4, 1.8, 2.9, 0.9, 2.34, 0.95, 1.55, 1.15, 1.2, 0.95, 0.5];                                                   // (how much taller than a fig each kind of plants.js stands: TREE_BLOB)
  function read(I, K, buf) {
    const D = new DataView(buf); let o = 0; const u16 = () => { const v = D.getUint16(o, true); o += 2; return v; }, u8 = () => D.getUint8(o++);
    for (let b = 0; b < 4; b++) for (let a = 0; a < 4; a++) {
      const i = I * 4 + a, j = K * 4 + b, n = [u16(), u16(), u16(), u16()]; if (!(n[0] + n[1] + n[2] + n[3])) continue; const q = square(i, j, n), ox = i * T, oz = j * T;
      for (let k = 0; k < n[0]; k++) { const x = ox + u16() / 10, z = oz + u16() / 10, l = u8(), w = u8(), r = u8() / 256 * Math.PI, h = u8() / 2, wl = WL[u8()], rf = RF[u8()] || RF[0]; putBox(q, k, x, z, l, w, r, h, wl || PLAIN[mod(k * 7 + i + j * 3, PLAIN.length)], rf); }
      for (let k = 0; k < n[1]; k++) { const x = ox + u16() / 10, z = oz + u16() / 10, r = u8() / 10, kd = u8(); if (kd > 31) putTree(q, k, x, z, r, Math.max(0.4, (kd - 32) / 4 / (2.1 * r)), LEAF[mod(k * 5 + i, LEAF.length)]); else putTree(q, k, x, z, r * (kd === 2 || kd === 3 ? 0.72 : 1), TALL[kd] / (kd === 2 || kd === 3 ? 0.72 : 1) || 1, LEAF[mod(k * 5 + i, LEAF.length)]); }
      for (let k = 0; k < n[2]; k++) { const x = ox + u16() / 10, z = oz + u16() / 10, h = u8() / 10; u8(); putPalm(q, k, x, z, h); }
      for (let k = 0; k < n[3]; k++) { q.lamp[2 * k] = ox + u16() / 10; q.lamp[2 * k + 1] = oz + u16() / 10; }
    }
    st.files++; dirty = true;
  }
  /* what stands there by hand, a thing a list of its own (it goes when its square is there in full, as the rest) */
  function stands() { for (const [x, z, l, w, a, h, wl, rf] of beyond.stands || []) { const i = Math.floor(x / T), j = Math.floor(z / T), k = i + '_' + j + ' ' + x, q = square(i, j, [1, 0, 0, 0], k); q.of = i + '_' + j; putBox(q, 0, x, z, l, w, a * Math.PI / 180, h, c.set(wl).toArray(), c.set(rf).toArray()); } }
  /* a square of land the map was not fetched for: blocks of homes, their trees, a lamp a corner (GUESSED) */
  function strewn(i, j) {
    const R = rng(i * 7349 + j * 9151 + 5), turn = R() < 0.5, ox = i * T, oz = j * T, B = [], rows = 5; for (let a = 0; a < rows; a++) for (let s = -1; s <= 1; s += 2) for (let u = 14; u < T - 10; u += 17 + R() * 5) { if (R() < 0.12) continue; B.push([u, 50 + a * 100 + s * 21 + (R() - 0.5) * 5, 10 + R() * 5, 11 + R() * 6, 3.6 + R() * 1.6 + (R() < 0.12 ? 3 : 0)]); }
    for (let k = B.length - 1; k > 0; k--) { const m = Math.floor(R() * (k + 1)); [B[k], B[m]] = [B[m], B[k]]; }                             // (no size to go by: which are left out far off is chance)
    const nt = 70, np = R() < 0.4 ? 22 : 6, q = square(i, j, [B.length, nt, np, 26]); q.guess = true;
    B.forEach(([u, v, l, w, h], k) => putBox(q, k, ox + (turn ? v : u), oz + (turn ? u : v), l, w, turn ? Math.PI / 2 : 0, h, PLAIN[Math.floor(R() * PLAIN.length)], RF[Math.floor(R() * Math.min(26, RF.length))] || PLAIN[3]));
    for (let k = 0; k < nt; k++) putTree(q, k, ox + R() * T, oz + R() * T, 3 + R() * 2.4, 0.9 + R() * 0.8, LEAF[Math.floor(R() * LEAF.length)]);
    const pu = 30 + R() * 60; for (let k = 0; k < np; k++) putPalm(q, k, ox + (turn ? pu : 12 + k * 21), oz + (turn ? 12 + k * 21 : pu), 12 + R() * 7);
    for (let k = 0; k < 26; k++) { q.lamp[2 * k] = ox + (k % 5) * 100 + 8; q.lamp[2 * k + 1] = oz + Math.floor(k / 5) * 100 + 8; }
  }
  const landAt = (i, j) => { const L = J.land; if (!L) return true; const a = i - L.i0, b = j - L.j0; return b >= 0 && b < L.rows.length && a >= 0 && a < L.rows[0].length ? L.rows[b][a] === '1' : null; };

  /* ── the ground: the squares' own colour or the sea's, open where a square is there in full; round it, out to the sky, four wide sheets ── */
  function layGround() {
    const L = J.land, nx = L.rows[0].length, nz = L.rows.length, P = [], C = [], F = 70000, X0 = L.i0 * T, Z0 = L.j0 * T, X1 = X0 + nx * T, Z1 = Z0 + nz * T, LAND = lin([139, 135, 118]), SEA = lin([92, 118, 134]);
    for (let b = 0; b < nz; b++) for (let a = 0; a < nx; a++) { const x = X0 + a * T, z = Z0 + b * T, k = L.rows[b][a] === '1' ? LAND : SEA, h = 0.94 + 0.12 * rng(a * 91 + b * 7)(); P.push(x, DOWN, z, x, DOWN, z + T, x + T, DOWN, z + T, x + T, DOWN, z); for (let v = 0; v < 4; v++) C.push(k[0] * h, k[1] * h, k[2] * h); }
    const sheet = (x0, z0, x1, z1, k) => { P.push(x0, DOWN, z0, x0, DOWN, z1, x1, DOWN, z1, x1, DOWN, z0); for (let v = 0; v < 4; v++) C.push(...k); }; let far = 0;
    for (const [x0, z0, x1, z1, sea] of [[-F, -F, X0, L.coast[0], 0], [-F, L.coast[0], X0, F, 1], [X0, -F, X1, Z0, 0], [X0, Z1, X1, F, 1], [X1, -F, F, L.coast[1], 0], [X1, L.coast[1], F, F, 1]]) { sheet(x0, z0, x1, z1, sea ? SEA : LAND); far++; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(new Float32Array(P.length).map((_, k) => (k % 3 === 1 ? 1 : 0)), 3)); g.setIndex(new THREE.BufferAttribute(new Uint32Array((nx * nz + far) * 6), 1).setUsage(THREE.DynamicDrawUsage));
    ground = new THREE.Mesh(g, std({ vertexColors: true })); ground.name = 'beyond: ground'; ground.frustumCulled = false; ground.matrixAutoUpdate = false; ground.renderOrder = -5; ground.userData = { nx, nz, far }; root.add(ground);
  }
  function openGround() {
    const { nx, nz, far } = ground.userData, L = J.land, I = ground.geometry.index, A = I.array; let n = 0; const quad = k => { const a = k * 4; A[n++] = a; A[n++] = a + 1; A[n++] = a + 2; A[n++] = a; A[n++] = a + 2; A[n++] = a + 3; };
    for (let b = 0; b < nz; b++) for (let a = 0; a < nx; a++) if (!held(L.i0 + a, L.j0 + b)) quad(b * nx + a);
    for (let k = 0; k < far; k++) quad(nx * nz + k); ground.geometry.setDrawRange(0, n); I.needsUpdate = true;
  }

  /* ── the hills, and the towers of the skylines (they stand in the same air) ── */
  function layHills(buf) {
    let o = 0; const tone = (y, s, h) => { const g = Math.min(1, Math.max(0, (s - 0.86) / 0.12)), k = 0.86 + 0.28 * h; return [(0.30 + 0.10 * g) * k, (0.29 + 0.08 * g) * k, (0.17 + 0.09 * g) * k]; };   // (steep: brush, olive and dark; gentle: dry grass, roofs, streets)
    for (const [name, nv, nt] of J.hills) {
      const XZ = new Int16Array(buf.slice(o, o + nv * 4)); o += nv * 4; const Y = new Int16Array(buf.slice(o, o + nv * 2)); o += nv * 2; const I = new Uint16Array(buf.slice(o, o + nt * 6)); o += nt * 6;
      const P = new Float32Array(nv * 3); for (let k = 0; k < nv; k++) { P[3 * k] = XZ[2 * k] * 4; P[3 * k + 1] = Y[k] / 10; P[3 * k + 2] = XZ[2 * k + 1] * 4; }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setIndex(new THREE.BufferAttribute(I, 1)); g.computeVertexNormals(); g.computeBoundingSphere();
      const N = g.attributes.normal, C = new Float32Array(nv * 3), R = rng(nv); for (let k = 0; k < nv; k++) C.set(tone(P[3 * k + 1], N.getY(k), R()), 3 * k); g.setAttribute('tone', new THREE.BufferAttribute(C, 3));
      const m = new THREE.Mesh(g, J.hills[0][0] === name ? hillMat : rimMat); m.name = 'beyond: hills ' + name; m.matrixAutoUpdate = false; m.renderOrder = -6; root.add(m);
    }
    /* lights on the near hills after dark: homes, up to where the brush begins (GUESSED: where each stands; that the slopes toward the plain are full of them is so) */
    const pv = root.getObjectByName('beyond: hills palos verdes'); if (pv) {
      const g = pv.geometry, P = g.attributes.position, I = g.index.array, R = rng(3), A = []; for (let t = 0; A.length < 900 * 3 && t < 40000; t++) { const f = Math.floor(R() * I.length / 3) * 3, u = R(), v = R() * (1 - u), p = [0, 1, 2].map(e => { const [a, b, d] = [I[f], I[f + 1], I[f + 2]].map(k => P.getComponent(k, e)); return a + (b - a) * u + (d - a) * v; }); if (p[1] < 25 || p[1] > 370 || p[2] > 16800) continue; A.push(p[0], p[1] + 6, p[2]); }
      night = A;
    }
  }
  function layTowers(year) {
    const old = root.getObjectByName('beyond: towers'); if (old) { old.removeFromParent(); old.geometry.dispose(); }
    const V = J.towers.filter(t => !t[6] || t[6] <= year), P = [], N = [], C = [], I = [], S = [[1, 0], [0, 1], [-1, 0], [0, -1]];
    V.forEach(([x, z, l, w, r, h], k) => { const a = r * Math.PI / 180, e = Math.cos(a), s = Math.sin(a), R = rng(k * 77 + 1), q = 0.55 + 0.6 * R(), t = R() < 0.5 ? [0.36 * q, 0.4 * q, 0.45 * q] : [0.5 * q, 0.47 * q, 0.42 * q], y0 = -((x - 3500) ** 2 + (z - 4000) ** 2) / 15.35e6, at2 = (u, v) => [x + e * u * l / 2 - s * v * w / 2, z + s * u * l / 2 + e * v * w / 2];
      const quad = (p, n) => { const b = P.length / 3; for (const c3 of p) { P.push(...c3); N.push(...n); C.push(...t); } I.push(b, b + 1, b + 2, b, b + 2, b + 3); };
      for (const [nx, nz] of S) { const [ax, az] = at2(nx - nz, nz + nx), [bx, bz] = at2(nx + nz, nz - nx); quad([[ax, y0, az], [bx, y0, bz], [bx, y0 + h, bz], [ax, y0 + h, az]], [e * nx - s * nz, 0, s * nx + e * nz]); } });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('tone', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); g.computeBoundingSphere();
    const m = new THREE.Mesh(g, rimMat); m.name = 'beyond: towers'; m.matrixAutoUpdate = false; m.renderOrder = -5.5; m.userData.list = V; root.add(m);
  }

  /* ── what of it is before the eye: copied into the lists ── */
  function fill(x, y, z, dx, dz, wide) {
    const t0 = performance.now(), ci = Math.floor(x / T), cj = Math.floor(z / T), R = Math.ceil(reach / T), L = []; let nb = 0, nr = 0, nt = 0, np = 0, nl = 0, ns = 0;
    /* before the eye: between the two sides of what it sees, and of what it will see before this is done again; round it all when it looks steeply up or down */
    const all = wide > 1.45, s = Math.sin(wide), e = Math.cos(wide), ax = dx * s + dz * e, az = dz * s - dx * e, bx = dx * s - dz * e, bz = dz * s + dx * e, seen = (px, pz, r) => all || (px * ax + pz * az > -r && px * bx + pz * bz > -r);
    for (let i = ci - R; i <= ci + R; i++) for (let j = cj - R; j <= cj + R; j++) {
      if (held(i, j)) continue; const mx = (i + 0.5) * T - x, mz = (j + 0.5) * T - z, d = Math.hypot(mx, mz); if (d > reach) continue;
      const f = files.get(Math.floor(i / 4) + '_' + Math.floor(j / 4)); if (f === 'on its way') continue;
      if (!seen(mx, mz, 440)) continue;                                            // (none of a square whose middle lies so far outside is seen)
      if (!SQ.has(i + '_' + j) && !J.known.has(i + '_' + j) && landAt(i, j) && d < 3400) strewn(i, j); const q = SQ.get(i + '_' + j); if (q) L.push([d, q]); for (const s of by.get(i + '_' + j) || []) L.push([d, s]);
    }
    L.sort((a, b) => a[0] - b[0]); const lit = hour && hour.city, W = walls.instanceMatrix.array, F = roofs.instanceMatrix.array, WC = walls.instanceColor.array, FC = roofs.instanceColor.array, V = trees.instanceMatrix.array, VC = trees.instanceColor.array, M = palms.instanceMatrix.array;
    /** a thing that turns its front to the eye: put at o of the list A, as wide as r, as high as h, turned a little aside (a, sine and cosine) */
    const face = (A, o, px, pz, r, h, sa, ca) => { const d = Math.hypot(px, pz) || 1, u = -(px * ca - pz * sa) / d * r, v = -(pz * ca + px * sa) / d * r; A[o] = v; A[o + 2] = -u; A[o + 5] = h; A[o + 8] = u; A[o + 10] = v; A[o + 12] = x + px; A[o + 14] = z + pz; A[o + 15] = 1; };
    for (const [d, q] of L) {
      const k = share(d - 350), b = Math.ceil(q.nb * k), t = Math.ceil(q.nt * k * 0.8), p = d < 3000 ? q.np : 0, B = q.box, D = q.tree, E = q.palm; ns++;
      for (let a = 0; a < b && nb < cap[0]; a++) {
        const o = a * 16, px = B[o + 12] - x, pz = B[o + 14] - z; if (!seen(px, pz, MOVE + 45)) continue;
        const su = px * B[o] + pz * B[o + 2] > 0 ? -1 : 1, sv = px * B[o + 8] + pz * B[o + 10] > 0 ? -1 : 1, w = nb * 16, one = su * sv > 0, u = one ? o : o + 8, v = one ? o + 8 : o, ku = one ? su : sv, kv = one ? sv : su;
        W[w] = ku * B[u]; W[w + 2] = ku * B[u + 2]; W[w + 5] = B[o + 5]; W[w + 8] = kv * B[v]; W[w + 10] = kv * B[v + 2]; W[w + 12] = B[o + 12]; W[w + 14] = B[o + 14]; W[w + 15] = 1; WC[nb * 3] = q.wall[a * 3]; WC[nb * 3 + 1] = q.wall[a * 3 + 1]; WC[nb * 3 + 2] = q.wall[a * 3 + 2]; nb++;
        if (B[o + 5] < y + RISE) { for (let c = 0; c < 16; c++) F[nr * 16 + c] = B[o + c]; FC[nr * 3] = q.roof[a * 3]; FC[nr * 3 + 1] = q.roof[a * 3 + 1]; FC[nr * 3 + 2] = q.roof[a * 3 + 2]; nr++; }
      }
      for (let a = 0; a < t && nt < cap[1]; a++) { const o = a * 16, px = D[o + 12] - x, pz = D[o + 14] - z; if (!seen(px, pz, MOVE + 8)) continue; const g = ((a * 7) % 9 - 4) * 0.07; face(V, nt * 16, px, pz, D[o], D[o + 5], g, 1 - g * g / 2); VC[nt * 3] = q.leaf[a * 3]; VC[nt * 3 + 1] = q.leaf[a * 3 + 1]; VC[nt * 3 + 2] = q.leaf[a * 3 + 2]; nt++; }
      for (let a = 0; a < p && np < cap[2]; a++) { const o = a * 16, px = E[o + 12] - x, pz = E[o + 14] - z; if (seen(px, pz, MOVE + 4)) { face(M, np * 16, px, pz, 1, E[o + 5], 0, 1); np++; } }
      if (lit) { const A = spark.geometry.attributes.position.array, K = spark.geometry.attributes.color.array, put = (px, py, pz, v, r, g, bl) => { if (nl >= cap[3] || !seen(px - x, pz - z, MOVE)) return; const e = v * Math.exp(-U.uThick.value * Math.hypot(px - x, pz - z)); A.set([px, py, pz], nl * 3); K.set([r * e, g * e, bl * e], nl * 3); nl++; };
        for (let a = 0; a < q.nl; a++) put(q.lamp[2 * a], 8.5, q.lamp[2 * a + 1], lit[0], 1, a % 3 ? 0.62 : 0.86, a % 3 ? 0.28 : 0.7);
        for (let a = 0; a < Math.min(b, 6); a++) { const h = q.box[a * 16 + 5], l = Math.hypot(q.box[a * 16], q.box[a * 16 + 2]); if (h > 16) for (let e = 0; e < Math.min(10, h * l / 260); e++) put(q.box[a * 16 + 12] + ((e * 0.618) % 1 - 0.5) * l * 0.8, h * (0.15 + 0.75 * ((e * 0.37 + a * 0.2) % 1)), q.box[a * 16 + 14], lit[1] * 1.2, 1, 0.9, 0.72); }
        for (let a = 0; a < b; a += 3) put(q.box[a * 16 + 12], Math.min(q.box[a * 16 + 5] * 0.6, 14), q.box[a * 16 + 14], lit[1] * (0.4 + (a * 7 % 10) / 10), 1, 0.8, 0.52); }
    }
    if (lit) { const A = spark.geometry.attributes.position.array, K = spark.geometry.attributes.color.array, air = (px, py, pz) => { const d = Math.hypot(px - x, pz - z), y = Math.max(py / U.uHigh.value, 0.02); return Math.exp(-U.uThick.value * d * (1 - Math.exp(-y)) / y); };
      for (let k = 0; night && k < night.length && nl < cap[3]; k += 3) { const e = lit[1] * 1.3 * air(night[k], night[k + 1], night[k + 2]) * (0.5 + (k * 7 % 11) / 11); A.set([night[k], night[k + 1], night[k + 2]], nl * 3); K.set([e, e * 0.78, e * 0.5], nl * 3); nl++; }
      const tw = root.getObjectByName('beyond: towers'); if (tw) tw.userData.list.forEach(([tx, tz, l, w, , h], k) => { for (let a = 0; a < Math.min(14, h / 14) && nl < cap[3]; a++) { const py = h * (0.12 + 0.82 * ((a * 0.618 + k * 0.37) % 1)), e = lit[1] * 2.2 * air(tx, py, tz); A.set([tx + ((a * 0.37 + k * 0.11) % 1 - 0.5) * l, py, tz + ((a * 0.71) % 1 - 0.5) * w], nl * 3); K.set([e, e * 0.9, e * 0.72], nl * 3); nl++; } }); }
    for (const [m, n] of [[walls, nb], [roofs, nr], [trees, nt], [palms, np]]) { m.count = n; m.visible = n > 0; for (const [a, s] of [[m.instanceMatrix, 16], [m.instanceColor, 3]]) if (a && n) { a.clearUpdateRanges(); a.addUpdateRange(0, n * s); a.needsUpdate = true; } }
    spark.geometry.setDrawRange(0, nl); spark.visible = nl > 0; if (nl) for (const k of ['position', 'color']) { const a = spark.geometry.attributes[k]; a.clearUpdateRanges(); a.addUpdateRange(0, nl * 3); a.needsUpdate = true; }
    Object.assign(st, { squares: ns, boxes: nb, roofs: nr, trees: nt, palms: np, lights: nl, ms: +(performance.now() - t0).toFixed(1) });
  }

  const ready = Promise.all([get('far.json'), get('hills.bin', true)]).then(([j, h]) => {
    J = j; J.known = new Set(j.squares.map(q => q.join('_'))); WL = j.walls.map(k => (k ? lin(k) : null)); RF = j.roofs.map(lin); for (const [I, K] of j.files) files.set(I + '_' + K, 'there'); stands(); for (const q of SQ.values()) if (q.of) by.set(q.of, [...(by.get(q.of) || []), q]); layGround(); layHills(h); layTowers(beyond.year || 9999); if (hour) api.setHour(hour.id, hour.m, hour.sun); dirty = true;
  }).catch(e => console.warn('beyond', e));

  const api = {
    root, ready, info: () => ({ ...st }),
    /** each frame: where the eye is, which way it looks and through what (a camera: how wide its picture is; a picture held up or down is wider in bearings) */
    update({ x, y, z }, look, cam) {
      if (!J || !ground) return;
      let dx = look.x, dz = look.z; const l = Math.hypot(dx, dz), n = Math.hypot(l, look.y) || 1, up = Math.tan(cam.fov * Math.PI / 360), out = up * cam.aspect, wide = Math.max(Math.atan2(out, (l - up * look.y) / n), Math.atan2(out, (l + up * look.y) / n)); if (l < 1e-6) { dx = 0; dz = 1; } else { dx /= l; dz /= l; } let key = ''; const ci = Math.floor(x / T), cj = Math.floor(z / T); for (let i = ci - 3; i <= ci + 3; i++) for (let j = cj - 3; j <= cj + 3; j++) key += held(i, j) ? 1 : 0;
      key += ci + '_' + cj; const shut = key !== at.held; if (!dirty && !shut && Math.hypot(x - at.x, z - at.z) < MOVE && y < at.y + RISE && wide < at.wide + 0.02 && dx * at.dx + dz * at.dz > Math.cos(TURN)) return;
      const Fi = Math.floor((x - reach) / T / 4), Fj = Math.floor((x + reach) / T / 4), Gi = Math.floor((z - reach) / T / 4), Gj = Math.floor((z + reach) / T / 4); let asked = 0;
      for (let I = Fi; I <= Fj; I++) for (let K = Gi; K <= Gj; K++) if (files.get(I + '_' + K) === 'there' && asked < 6) { asked++; files.set(I + '_' + K, 'on its way'); get(I + '_' + K + '.bin', true).then(b => { files.set(I + '_' + K, 'read'); read(I, K, b); }).catch(e => { files.set(I + '_' + K, 'missing'); dirty = true; console.error('beyond', e); }); }
      if (shut) openGround(); Object.assign(at, { x, y, z, dx, dz, wide, held: key }); dirty = false; fill(x, y, z, dx, dz, wide + TURN);
    },
    /** the hour's air: m its light (light.js), sun the way its light travels */
    setHour(id, m, sun) {
      const A = { ...(beyond.air[id] || {}), ...(m.air || {}) }, f = m.fog || ['#ffffff', -0.0003, 1]; hour = { id, m, sun, ...A };   // (m.air: a day whose air was another)
      U.uAir.value.set(f[0]).multiplyScalar(m.sky.gain ?? 1); U.uThick.value = f[1] < 0 ? -f[1] : 0.0009; nearU.uThick.value = U.uThick.value * (A.near ?? 1); rimMat.uniforms.uThick.value = U.uThick.value * (A.rim ?? 1); U.uHigh.value = A.high || 280; U.uLit.value.set((A.hill || ['#fff4e0'])[0]).multiplyScalar(A.sun ?? 2); U.uShade.value.set((A.hill || [0, '#8fa0b8'])[1]).multiplyScalar(A.sky ?? 0.7); U.uSun.value.set(-sun[0], -sun[1], -sun[2]).normalize(); dirty = true;
    },
    setYear(y) { beyond.year = y; if (J) { layTowers(y); dirty = true; } },
  };
  return api;
}
