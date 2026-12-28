/* The power lines over Columbia Park: the steel towers of the two 220 kV lines and of the 66 kV one, its wooden frames and poles, the wires between them all; the radio station's two guyed masts; the flood lights of the fields.
   Where each stands is the map's; how high, solved from his pictures (EVIDENCE.md). */
import * as THREE from 'three';
import { TOWERS, SPANS, FRAMES, POLES, MASTS, FLOODS, ground } from './plan.js';

const D = Math.PI / 180;
/** bars gathered into one mesh: each a square rod from one point to another */
class Rods {
  constructor() { this.p = []; this.i = []; this.c = []; }
  add(a, b, w, col) { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(...d) || 1, u = d.map(v => v / l), s = Math.abs(u[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], x = [u[1] * s[2] - u[2] * s[1], u[2] * s[0] - u[0] * s[2], u[0] * s[1] - u[1] * s[0]], lx = Math.hypot(...x), X = x.map(v => v / lx * w / 2), Y = [u[1] * X[2] - u[2] * X[1], u[2] * X[0] - u[0] * X[2], u[0] * X[1] - u[1] * X[0]], n = this.p.length / 3;
    for (const q of [a, b]) for (const [i, j] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { this.p.push(q[0] + X[0] * i + Y[0] * j, q[1] + X[1] * i + Y[1] * j, q[2] + X[2] * i + Y[2] * j); this.c.push(...col); } for (let k = 0; k < 4; k++) { const m = (k + 1) % 4; this.i.push(n + k, n + m, n + 4 + m, n + k, n + 4 + m, n + 4 + k); } }
  mesh(name, mat) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setIndex(this.i); g.computeVertexNormals(); const m = new THREE.Mesh(g, mat); m.name = name; m.frustumCulled = false; return m; }
}
const STEEL = [0.34, 0.35, 0.35], STEEL2 = [0.27, 0.28, 0.28], WOOD = [0.16, 0.115, 0.08], GLASS = [0.20, 0.13, 0.10];
/** three pairs of arms on a straight tower, one over the other: how high (of its height), how far out */
const ARMS = [[0.90, 5.4], [0.735, 5.6], [0.57, 5.8]];
/** where a tower's wires hang: [side, tier] → a point */
export function hangs(t) { const [E, N] = t.at, y0 = ground(E, N), a = t.arm * D, k = t.kind === 'small' ? 0.62 : 1; return [-1, 1].flatMap(s => ARMS.map(([f, o]) => [E + Math.sin(a) * o * k * s, y0 + t.h * f - (t.kind === 'corner' ? 0.4 : 2.6 * k), -(N + Math.cos(a) * o * k * s)])); }
const cap = t => { const [E, N] = t.at; return [E, ground(E, N) + t.h, -N]; };

function tower(R, t, near) {
  const [E, N] = t.at, y0 = ground(E, N) - 0.3, a = t.arm * D, ux = Math.sin(a), uz = -Math.cos(a), vx = uz, vz = -ux, H = t.h, corner = t.kind === 'corner', k = t.kind === 'small' ? 0.62 : 1;   // (u: along the arms; v: along the line)
  const half = f => { const foot = (corner ? 4.9 : 4.1) * k, waist = (corner ? 1.75 : 1.05) * k; return f < 0.52 ? foot + (waist - foot) * (f / 0.52) ** 0.86 : waist - (f > 0.92 && !corner ? (f - 0.92) / 0.08 * waist * 0.98 : 0) - (corner ? 0.35 * Math.max(0, f - 0.52) : 0.25 * k * Math.max(0, f - 0.52)); }, P = (f, i, j) => { const h = half(f); return [E + (ux * i + vx * j) * h, y0 + H * f, -N + (uz * i + vz * j) * h]; }, C = [[-1, -1], [1, -1], [1, 1], [-1, 1]], thick = near ? 0.17 : 0.22, thin = near ? 0.085 : 0.12;
  const F = [0, 0.13, 0.26, 0.37, 0.46, 0.53, 0.60, 0.67, 0.74, 0.81, 0.88, 0.945, 1];
  for (let n = 1; n < F.length; n++) for (let q = 0; q < 4; q++) { const [i, j] = C[q], [m, o] = C[(q + 1) % 4], a0 = P(F[n - 1], i, j), a1 = P(F[n], i, j), b0 = P(F[n - 1], m, o), b1 = P(F[n], m, o); R.add(a0, a1, thick, STEEL); R.add(a0, b1, thin, STEEL2); R.add(b0, a1, thin, STEEL2); if (n % 2 === 0 || n > 4) R.add(a1, b1, thin, STEEL2); }
  for (const s of [-1, 1]) for (const [f, out] of ARMS) { const o = out * k, y = y0 + H * f, tip = [E + ux * o * s, y, -N + uz * o * s], h = half(f); for (const j of [-1, 1]) { const r0 = [E + ux * h * s + vx * j * h, y, -N + uz * h * s + vz * j * h], r1 = [r0[0], y + 2.0 * k, r0[2]]; R.add(r0, tip, thin * 1.15, STEEL); R.add(r1, tip, thin, STEEL2); for (const q of [0.35, 0.68]) R.add([r0[0] + (tip[0] - r0[0]) * q, y, r0[2] + (tip[2] - r0[2]) * q], [r1[0] + (tip[0] - r1[0]) * q, r1[1] + (y - r1[1]) * q, r1[2] + (tip[2] - r1[2]) * q], thin * 0.8, STEEL2); }
    if (corner) for (const j of [-1, 1]) R.add(tip, [tip[0] + vx * j * 2.2, y - 0.5, tip[2] + vz * j * 2.2], 0.15, GLASS); else R.add([tip[0], y, tip[2]], [tip[0], y - 2.5 * k, tip[2]], 0.14, GLASS); }
  if (corner) { const y = y0 + H; for (const j of [-1, 1]) R.add([E - ux * 1.9 + vx * j, y, -N - uz * 1.9 + vz * j], [E + ux * 1.9 + vx * j, y, -N + uz * 1.9 + vz * j], thin, STEEL); }
}

export function buildLines(scene, spot) {
  const mat = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.7, metalness: 0.25 }), wood = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }), T = new Rods(), W = new Rods(), V = [], near = ([E, N]) => Math.hypot(E - spot[0], N - spot[1]) < 230;
  for (const t of TOWERS) tower(T, t, near(t.at));
  /* the wires: each hangs in a parabola between two towers; two to a bundle, 0.4 m apart, and the thin one from top to top */
  const seg = (a, b, sag, w) => { const n = 18; let p = null; for (let i = 0; i <= n; i++) { const f = i / n, q = [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - 4 * sag * f * (1 - f), a[2] + (b[2] - a[2]) * f]; if (p) V.push(p, q, w); p = q; } };
  const span = (s, t) => { const A = hangs(s), B = hangs(t), l = Math.hypot(s.at[0] - t.at[0], s.at[1] - t.at[1]), d = [t.at[0] - s.at[0], t.at[1] - s.at[1]]; let near_ = Math.hypot(A[0][0] - B[0][0], A[0][2] - B[0][2]) + Math.hypot(A[3][0] - B[3][0], A[3][2] - B[3][2]) <= Math.hypot(A[0][0] - B[3][0], A[0][2] - B[3][2]) + Math.hypot(A[3][0] - B[0][0], A[3][2] - B[0][2]); for (let i = 0; i < 6; i++) { const b = B[near_ ? i : (i + 3) % 6]; for (const o of [-0.2, 0.2]) { const x = -d[1] / l * o, z = -d[0] / l * o; seg([A[i][0] + x, A[i][1], A[i][2] + z], [b[0] + x, b[1], b[2] + z], l * l / 5200, 1); } } seg(cap(s), cap(t), l * l / 7600, 0.55); };
  for (const [i, j] of SPANS) span(TOWERS[i], TOWERS[j]);
  // beyond the last ones the lines go on: a tower further than the map's rows here is only a wire's end
  const on = (t, dx, dn) => span(t, { ...t, at: [t.at[0] + dx, t.at[1] + dn], h: t.h }); on(TOWERS[6], 170, 0); on(TOWERS[7], 170, 0); on(TOWERS[12], 0, -160); on(TOWERS[13], 0, -160);
  /* the wooden frames: two tall poles, two beams across them, a cross of braces, six strings of insulators; their six wires */
  const FR = FRAMES.map(f => { const [[e0, n0], [e1, n1]] = f.at, y = ground(e0, n0), H = f.h, d = [e1 - e0, n1 - n0], l = Math.hypot(...d), u = [d[0] / l, d[1] / l], at = (s, h) => [e0 + u[0] * s, y + h, -(n0 + u[1] * s)], out = []; for (const s of [0, l]) { const a = at(s, -0.4), b = at(s, H); W.add(a, b, 0.44, WOOD); }
    for (const [h, a, b] of [[H - 0.7, -1.2, l + 1.6], [H - 2.9, -1.4, l + 2.2]]) { W.add(at(a, h), at(b, h), 0.24, WOOD); for (const s of [a + 0.15, l / 2, b - 0.15]) { W.add(at(s, h - 0.12), at(s, h - 1.35), 0.17, GLASS); out.push(at(s, h - 1.4)); } } W.add(at(0, H - 6.4), at(l, H - 3.2), 0.14, WOOD); W.add(at(l, H - 6.0), at(0, H - 3.6), 0.14, WOOD); return out; });
  const link = (A, B, sag, w) => A.forEach((a, i) => seg(a, B[i % B.length], sag, w)); for (let i = 1; i < FR.length; i++) link(FR[i], FR[i - 1], 2.6, 0.8); { const last = FR[FR.length - 1]; link(last, last.map(p => [p[0] + 150, p[1], p[2]]), 2.4, 0.8); } { const S = [14, 15].map(i => hangs(TOWERS[i])); link(FR[0], S[1].slice(0, 6), 2.4, 0.8); }
  /* the single poles southward, three short arms each */
  const PO = POLES.map(([E, N, h], i) => { const y = ground(E, N); W.add([E, y - 0.4, -N], [E, y + h, -N], 0.4, WOOD); return [0.95, 0.86, 0.77].flatMap(f => [-1, 1].map(s => { const p = [E + s * 1.35, y + h * f, -N]; W.add([E, y + h * f, -N], p, 0.13, WOOD); W.add(p, [p[0], p[1] + 0.35, p[2]], 0.1, GLASS); return [p[0], p[1] + 0.4, p[2]]; })); });
  link(PO[0], PO[2], 2, 0.7); link(PO[2], PO[3], 2, 0.7); link(PO[1], PO[4], 4.6, 0.7); link(PO[0], hangs(TOWERS[14]), 1.6, 0.7); link(PO[1], hangs(TOWERS[15]), 1.6, 0.7);
  for (const p of [PO[3], PO[4]]) link(p, p.map(q => [q[0], q[1], q[2] + 120]), 2, 0.7);
  /* the radio masts: a thin lattice, its guys */
  for (const { at: [E, N], h } of MASTS) { const y = ground(E, N), c = [0.42, 0.36, 0.34]; for (const [i, j] of [[-1, -0.6], [1, -0.6], [0, 1.1]]) T.add([E + i * 0.42, y, -N + j * 0.42], [E + i * 0.42, y + h, -N + j * 0.42], 0.13, c); for (let q = 0; q < h; q += 2.6) T.add([E - 0.42, y + q, -N - 0.25], [E + 0.42, y + q + 2.6, -N - 0.25], 0.09, c); for (let k = 0; k < 3; k++) for (const f of [0.33, 0.66, 0.97]) { const a = k * 2.094 + 0.5; seg([E, y + h * f, -N], [E + Math.cos(a) * 78, y + 0.5, -N + Math.sin(a) * 78], 1.2, 0.35); } }
  /* the flood lights: a pole, two rows of round lamps */
  for (const [E, N, h] of FLOODS) { const y = ground(E, N), g = [0.30, 0.30, 0.30]; T.add([E, y, -N], [E, y + h, -N], 0.26, g); for (const f of [0, 0.9]) { T.add([E - 1.3, y + h - f, -N], [E + 1.3, y + h - f, -N], 0.10, g); for (const s of [-1.1, -0.37, 0.37, 1.1]) T.add([E + s, y + h - f - 0.3, -N], [E + s, y + h - f + 0.32, -N], 0.5, g); } }
  /* the wires as ribbons that always face the eye, never thinner than they are seen */
  const n = V.length / 3, pos = new Float32Array(n * 12), oth = new Float32Array(n * 12), side = new Float32Array(n * 8), ix = new Uint32Array(n * 6); for (let k = 0; k < n; k++) { const a = V[k * 3], b = V[k * 3 + 1], w = V[k * 3 + 2]; [[a, b, 1], [a, b, -1], [b, a, -1], [b, a, 1]].forEach(([p, q, s], j) => { pos.set(p, (k * 4 + j) * 3); oth.set(q, (k * 4 + j) * 3); side.set([s, w], (k * 4 + j) * 2); }); ix.set([k * 4, k * 4 + 1, k * 4 + 2, k * 4 + 1, k * 4 + 3, k * 4 + 2], k * 6); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('other', new THREE.BufferAttribute(oth, 3)); g.setAttribute('side', new THREE.BufferAttribute(side, 2)); g.setIndex(new THREE.BufferAttribute(ix, 1));
  const U = { uC: { value: new THREE.Color('#2a2d33') }, uPx: { value: 0.0011 } }, wm = new THREE.ShaderMaterial({ uniforms: U, side: THREE.DoubleSide, transparent: true, depthWrite: false,
    vertexShader: `attribute vec3 other; attribute vec2 side; uniform float uPx; varying float vA; void main(){ vec4 p = viewMatrix * vec4(position, 1.0), q = viewMatrix * vec4(other, 1.0); vec3 d = normalize(q.xyz - p.xyz), n = normalize(cross(d, normalize(p.xyz))); float z = max(1.0, -p.z), w = 0.030 * side.y, least = z * uPx; vA = clamp(w / least, 0.16, 1.0); p.xyz += n * side.x * max(w, least) * 0.5; gl_Position = projectionMatrix * p; }`,
    fragmentShader: `uniform vec3 uC; varying float vA; void main(){ gl_FragColor = vec4(uC, vA);
      #include <colorspace_fragment>
    }` }); wm.userData.noCast = true; const wires = new THREE.Mesh(g, wm); wires.name = 'wires'; wires.frustumCulled = false; wires.renderOrder = 2; scene.add(wires);
  const steel = T.mesh('towers', mat), poles = W.mesh('wooden poles', wood); steel.castShadow = false; poles.castShadow = true; scene.add(steel, poles); return { wires: U, steel: mat, wood, spans: n };
}
