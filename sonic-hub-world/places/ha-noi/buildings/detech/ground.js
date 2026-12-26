/* The ground of the quarter, the street on it, the green between its roadways, weeds, kerbs, lamps — as they were on a stage's day (plan.js). */
import * as THREE from 'three';
import { BOX, STEP, KIND, MEDIANS, M0, M1, LAMPS, LAMP_V, LAMP_H, groundMap, step } from './plan.js';
import { SKIN, tone, dice } from './mason.js';

/** what the kinds of the map wear: a cell of the skins, a tone, how many metres it is */
const WORN = [null, ['earth', '#d0bca6'], ['grass', '#ffffff'], ['scrub', '#ffffff'], ['concrete', '#efeae0'], ['sand', '#f4e6d2'], ['paver', '#ece6dc'], ['hex', '#ffffff'], ['rubble', '#efe4d6'], ['asphalt', '#d8d6d4'], ['paver', '#c08070'], ['concrete', '#fffdf6']];
const Y0 = 0.07, Y1 = 0.145;                                                      // (fields and yards; what lies level with the walks)
const high = v => (v > -0.2 && v < 13.7) || (v > 38.3 && v < 46.2);

/** the ground as one net of 4 m, each point the kind the map has there */
export function ground(stage) {
  const { a, w, h } = groundMap(stage), us = [], vs = []; for (let u = BOX[0]; u <= BOX[2]; u += 4) us.push(u); for (let v = BOX[1]; v < -5; v += 4) vs.push(v); vs.push(-4, -0.3, -0.1, 4, 8.5, 13.6, 38.4, 42, 46.1, 46.3); for (let v = 50; v <= BOX[3]; v += 4) vs.push(v);
  const some = (u0, v0, u1, v1) => { for (let r = Math.max(0, Math.floor((v0 - BOX[1]) / STEP) - 1); r <= Math.min(h - 1, Math.ceil((v1 - BOX[1]) / STEP)); r += 2) for (let c = Math.max(0, Math.floor((u0 - BOX[0]) / STEP) - 1); c <= Math.min(w - 1, Math.ceil((u1 - BOX[0]) / STEP)); c += 2) if (a[r * w + c]) return true; return false; };
  const P = [], I = [], at = new Map(), put = (i, j) => { const k = i * 1000 + j; let q = at.get(k); if (q == null) { at.set(k, q = P.length / 3); P.push(us[i], high(vs[j]) ? Y1 : Y0, vs[j]); } return q; };
  for (let j = 0; j + 1 < vs.length; j++) { if (vs[j] === 13.6) continue; for (let i = 0; i + 1 < us.length; i++) if (some(us[i], vs[j], us[i + 1], vs[j + 1])) { const p = put(i, j), q = put(i + 1, j), r = put(i + 1, j + 1), s = put(i, j + 1); I.push(p, s, r, p, r, q); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); const n = new Float32Array(P.length); for (let i = 1; i < n.length; i += 3) n[i] = 1; g.setAttribute('normal', new THREE.BufferAttribute(n, 3)); g.setIndex(new THREE.BufferAttribute(P.length / 3 > 65535 ? new Uint32Array(I) : new Uint16Array(I), 1));
  const t = new THREE.DataTexture(a, w, h, THREE.RedFormat); t.minFilter = t.magFilter = THREE.NearestFilter; t.unpackAlignment = 1; t.needsUpdate = true; const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial()); m.name = 'quarter ground'; m.userData.map = t; return m;
}
export function groundPaint(C, pics, map) {
  const n = WORN.length, lay = WORN.map(q => (q ? SKIN[q[0]][0] : 0)), size = WORN.map(q => (q ? SKIN[q[0]][1] : 1)), hue = WORN.map(q => { const t = tone(q ? q[1] : '#ffffff'); return new THREE.Vector3(...t.map(v => (v / 255) ** 2)); });
  return new THREE.ShaderMaterial({ name: 'quarter ground', glslVersion: THREE.GLSL3, fog: true, uniforms: { ...C.U, tSkin: { value: pics.skins }, tKind: { value: map }, uLay: { value: lay }, uSize: { value: size }, uHue: { value: hue } }, vertexShader: C.V_TOP + /* glsl */`
    in vec4 lit; out vec2 vP; out vec4 vL; void main() { vP = position.xz; vL = lit; vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2DArray tSkin; uniform sampler2D tKind; uniform float uLay[${n}], uSize[${n}]; uniform vec3 uHue[${n}]; in vec2 vP; in vec4 vL; ${C.LIGHT}
    float h2(vec2 p) { p = fract(p * vec2(0.1031, 0.1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x * 7.0); }
    float n2(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h2(i), h2(i + vec2(1.0, 0.0)), f.x), mix(h2(i + vec2(0.0, 1.0)), h2(i + vec2(1.0, 1.0)), f.x), f.y); }
    void main() {
      // the edges of what lies there are not ruled: the look-up wanders by up to a metre
      vec2 q = vP + (vec2(n2(vP * 0.7), n2(vP * 0.7 + 31.7)) - 0.5) * 1.5 + (vec2(n2(vP * 3.1 + 7.0), n2(vP * 3.1 + 57.0)) - 0.5) * 0.55, g = (q - vec2(${BOX[0].toFixed(1)}, ${BOX[1].toFixed(1)})) / ${STEP.toFixed(2)} - 0.5; ivec2 i = ivec2(floor(g)), top = textureSize(tKind, 0) - 1; vec2 f = fract(g); f = smoothstep(0.15, 0.85, f);
      vec2 dx = dFdx(vP), dy = dFdy(vP); vec3 c = vec3(0.0); float sum = 0.0, none = 0.0; int last = -1; vec3 had = vec3(0.0);
      for (int k = 0; k < 4; k++) {
        ivec2 o = ivec2(k & 1, k >> 1); float w = (o.x == 1 ? f.x : 1.0 - f.x) * (o.y == 1 ? f.y : 1.0 - f.y); int t = int(texelFetch(tKind, clamp(i + o, ivec2(0), top), 0).r * 255.0 + 0.5); if (w < 0.004) continue; if (t == 0) { none += w; continue; }
        if (t != last) { float s = 1.0 / uSize[t]; vec2 p = vP * vec2(s, -s); had = textureGrad(tSkin, vec3(p, uLay[t]), dx * s * vec2(1.0, -1.0), dy * s * vec2(1.0, -1.0)).rgb * uHue[t]; last = t; } c += had * w; sum += w;
      }
      if (none > 0.5) discard; c /= max(sum, 1e-4); float wide = n2(vP * 0.06) * 0.6 + n2(vP * 0.19 + 11.0) * 0.4; c *= 0.80 + 0.40 * wide;
      gl_FragColor = vec4(c * lightOf(vL, vec3(0.0, 1.0, 0.0)), 1.0); ${C.END}
    }` });
}

/** the roadways, kerbs, what divides them, its lamps; M: faces, R: faces that lie on the city's roadway, X: cut-outs */
export function street(M, R, X, stage) {
  const n = step(stage), r = dice(31), road = { k: n < 2 ? 'road' : 'asphalt', c: ['#d6d1cb', '#dcd9d5', '#e8e6e4', '#dcdad8', '#d6d4d2', '#d2d0ce'][n], div: 6 }, U0 = -236, U1 = 398, y = 0.02;
  R.flat(U0, 13.6, U1, 20.8, y, road); R.flat(U0, 30.6, U1, 38.4, y, road); { let u = U0; for (const [a, b] of [...MEDIANS, [U1, U1]]) { if (a > u) R.flat(u, 20.8, a, 30.6, y, road); u = b; } }
  // broken white lines between the lanes, once the street was finished; a whole one along the green
  if (n >= 2) for (const v of [17.1, 34.6]) for (let u = U0 + 3; u < U1; u += 6) if (r() < 0.93) R.flat(u, v - 0.075, u + 2, v + 0.075, y + 0.008, { k: 'plain', c: '#d9d8d2', div: 50, s: 0.95 });
  if (n >= 3) for (const [a, b] of MEDIANS) for (const v of [20.35, 31.05]) R.flat(a, v - 0.06, b, v + 0.06, y + 0.008, { k: 'plain', c: '#d3d2cc', div: 12, s: 0.95 });
  // kerbs: whole ones; in the first year sunk and broken, earth washed over them
  const kerb = (u0, u1, v, side) => { for (let u = u0; u < u1; u += 1) { const low = n === 0 ? (r() < 0.22 ? 0.12 : r() * 0.05) : r() * 0.012, w = Math.min(1, u1 - u) - 0.012; if (low > 0.11) continue; M.box(u, v - 0.11, u + w, v + 0.11, 0, 0.165 - low, { k: 'raw', c: n === 0 ? '#c9b9a4' : '#d9d6cf', not: 'bew' + (side < 0 ? 'n' : 's'), div: 50, s: 0.95 }); } };
  kerb(U0, U1, 13.5, 1); kerb(U0, U1, 38.5, -1);
  for (const [a, b] of MEDIANS) {
    kerb(a, b, M0 + 0.1, -1); kerb(a, b, M1 - 0.1, 1); for (const [u, s] of [[a, -1], [b, 1]]) M.box(u - 0.11, M0, u + 0.11, M1, 0, 0.16, { k: 'raw', c: '#cfc8bc', not: 'b', div: 5 });
    const e = n === 0 ? 0 : 1.35; if (e) for (const [p, q] of [[M0 + 0.2, M0 + e], [M1 - e, M1 - 0.2]]) M.flat(a, p, b, q, 0.158, { k: 'paver', c: '#c9a796', div: 6 });
    M.flat(a + 0.1, M0 + 0.2 + (e ? e - 0.2 : 0), b - 0.1, M1 - 0.2 - (e ? e - 0.2 : 0), 0.19, { k: 'grass', c: n === 0 ? '#e4e6d6' : '#e8f2dc', div: 4 });
    if (n === 0) { for (let u = a + 0.6; u < b; u += 0.62) for (let v = M0 + 0.5; v < M1 - 0.2; v += 0.95) { const q = r(), x = u + r() * 0.6, z = v + r() * 0.8, edge = Math.min(z - M0, M1 - z); if (q < 0.10 || (edge < 1 && r() < 0.5)) continue; const h = (0.62 + 0.75 * r()) * (edge < 1 ? 0.55 : 1), t = 0.82 + 0.3 * r(); X.tuft(x, z, 0.17, 1.15 + 0.5 * r(), h, q < 0.42 ? 1 : 0, r() * 3, { c: `#${[t * 215, t * 232, t * 175].map(p => Math.min(255, Math.round(p)).toString(16).padStart(2, '0')).join('')}` }); } }
    else if (n === 1) for (let u = a + 2; u < b - 2; u += 2.4) for (const v of [23.4, 28]) X.tuft(u + r() * 0.4, v, 0.18, 0.8, 0.65 + 0.2 * r(), 3, r() * 3, { sway: false });
    else if (n >= 3) for (let u = a + 3; u < b - 3; u += 4.2) ball(M, X, u, 25.7 + (r() - 0.5) * 0.3, 0.5 + 0.12 * r(), r);
  }
  for (const u of LAMPS) lamp(M, u);
}
/** a shrub clipped round: a dark ball, leaves standing out of it */
function ball(M, X, u, v, q, r) {
  const o = { k: 'scrub', c: '#edf7d6', div: 9, z: 0.25 }, N = 9, L = 5, at = (i, j) => { const a = i / N * 2 * Math.PI, b = -0.45 + (Math.PI / 2 + 0.45) * j / L; return [u + Math.cos(a) * Math.cos(b) * q, v + Math.sin(a) * Math.cos(b) * q, 0.18 + q * 0.62 + Math.sin(b) * q]; };
  for (let j = 0; j < L; j++) for (let i = 0; i < N; i++) M.quad([at(i + 1, j), at(i, j), at(i, j + 1), at(i + 1, j + 1)], [[0, 0], [0.3, 0], [0.3, 0.2], [0, 0.2]].map(([p, s]) => [p + i * 0.3, s + j * 0.2]), { ...o, s: 0.62 + 0.38 * j / L, up: j > 2 });
  for (let k = 0; k < 24; k++) { const a = r() * 6.28, b = r() * 1.35 - 0.1, x = u + Math.cos(a) * Math.cos(b) * q * 0.97, z = v + Math.sin(a) * Math.cos(b) * q * 0.97, y = 0.18 + q * 0.62 + Math.sin(b) * q * 0.97, s = 0.15 + 0.06 * r(), t = a + Math.PI / 2; X.put([x - Math.cos(t) * s, z - Math.sin(t) * s], [x + Math.cos(t) * s, z + Math.sin(t) * s], y - s, y + s, 2, { nx: 0.42, ny: 0.42, c: '#a9c184', s0: 0.75 }); }
}
/** a lamp of two arms, which rise from the pole's head and bend out over both roadways */
function lamp(M, u) {
  const o = { k: 'plain', c: '#8d9290' }, v = LAMP_V; M.box(u - 0.2, v - 0.2, u + 0.2, v + 0.2, 0.15, 0.36, { k: 'raw', c: '#c4c1ba', not: 'b' }); M.post(u, v, 0.3, 8.3, 0.095, o, 6, 0.055);
  for (const s of [-1, 1]) { let p = [u, v, 8.2]; for (const [d, h] of [[0.22, 9.05], [0.75, 9.65], [1.45, 9.98], [2.0, 10.08]]) { const q = [u, v + s * d, h]; M.beam(p, q, 0.06, o); p = q; } M.box(u - 0.13, v + (s < 0 ? -2.65 : 1.95), u + 0.13, v + (s < 0 ? -1.95 : 2.65), 10.0, 10.16, { k: 'plain', c: '#a9aeac', div: 50, foot: { k: 'plain', c: '#fff3d6', b: 1, s: 0.9 } }); }
}
/** weeds and litter of the first year: along the verges, on the lots nobody used */
export function weeds(M, X, stage) {
  const n = step(stage), r = dice(53); if (n > 2) return; const tint = t => `#${[t * 218, t * 226, t * 176].map(p => Math.min(255, Math.round(p)).toString(16).padStart(2, '0')).join('')}`;
  const patch = (u0, v0, u1, v1, per, h, daisies = 0.2, y = 0.13) => { const m = Math.round((u1 - u0) * (v1 - v0) * per); for (let i = 0; i < m; i++) X.tuft(u0 + r() * (u1 - u0), v0 + r() * (v1 - v0), y, 0.55 + 0.7 * r(), h * (0.5 + 0.8 * r()), r() < daisies ? 1 : 0, r() * 3, { c: tint(0.8 + 0.32 * r()) }); };
  if (n === 0) {
    for (let u = -30; u < 168; u += 5 + 6 * r()) if (u < 2 || u > 72) patch(u, 11.2, u + 1.5 + 3.5 * r(), 13.4, 2.6, 0.26, 0.1); for (let u = 3; u < 70; u += 5.6) patch(u - 1.2, 11.4, u + 1.4, 13.1, 3, 0.3, 0.1);          // (round the feet of the trees, before the kerb)
    patch(20, 42, 236, 50, 1.5, 0.95, 0.3); patch(20, 50, 236, 64, 0.8, 1.05, 0.2, 0.05); patch(20, 64, 236, 82, 0.35, 1.1, 0.1, 0.05); patch(246, 41, 398, 54, 0.8, 0.9, 0.2, 0.05); patch(-122, -4, -46, 9, 1.1, 0.8, 0.2, 0.05); patch(-44, -38, -4, 7, 0.10, 0.45, 0.1, 0.05); patch(242, -10, 398, 8, 0.25, 0.4, 0.1, 0.05); patch(-168, 39, -50, 44, 0.7, 0.4, 0.2);
    for (let i = 0; i < 90; i++) { const u = 74 + r() * 92, v = 10.5 + r() * 2.8, s = 0.06 + 0.12 * r(), a = r() * 3, c = ['#e8e6df', '#d9d3c4', '#c8453a', '#e3c34a', '#6fa3c4', '#efeeea'][Math.floor(r() * 6)]; M.quad([[u - s, v + s * 0.6, 0.152], [u + s, v + s * 0.8, 0.153], [u + s * 0.8 * Math.cos(a), v - s, 0.156 + 0.05 * r()], [u - s, v - s * 0.7, 0.152]], [[0, 0], [0.1, 0], [0.1, 0.1], [0, 0.1]], { k: 'plain', c, up: true, div: 9 }); }                   // (paper, bags)
    for (let i = 0; i < 70; i++) { const u = 74 + r() * 92, v = 12.4 + r() * 1.5, s = 0.05 + 0.10 * r(); M.box(u - s, v - s * 0.7, u + s, v + s * 0.7, 0.1, 0.15 + s * (0.6 + r()), { k: 'raw', c: ['#c4b49e', '#b9a78f', '#d0c4b2'][i % 3], not: 'b', div: 9 }); }                                                                  // (what broke off the kerb)
  }
  if (n === 1) { patch(20, 41, 236, 44, 0.5, 0.4, 0.2); patch(-88, -30, -74, 6, 0.6, 0.7, 0.2, 0.05); patch(242, 2, 398, 8, 0.5, 0.45, 0.1, 0.05); }
  if (n === 2) { patch(-88, -30, -74, 6, 0.6, 0.8, 0.2, 0.05); patch(242, 2, 398, 8, 0.5, 0.45, 0.1, 0.05); }
}
