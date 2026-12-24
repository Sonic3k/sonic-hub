/* Shapes. Everything in the game is built here out of numbers: rounded boxes, turned shapes, soft tubes that bend while
   they are looked at, and a bag (Pile) that melts many of them into one. */
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

export const V3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export const col = c => new THREE.Color(c);
export const rand = seed => { let s = (seed * 9301 + 49297) >>> 0 || 1; return () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; }; };
export const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), lerp = (a, b, t) => a + (b - a) * t, smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };

/** gives a shape one colour, or two from its foot to its head */
export function tint(g, a, b, axis = 'y') {
  const p = g.attributes.position, n = p.count, c = new Float32Array(n * 3), A = col(a), B = col(b || a), t = new THREE.Color(); g.computeBoundingBox(); const lo = g.boundingBox.min[axis], hi = g.boundingBox.max[axis], get = { x: 'getX', y: 'getY', z: 'getZ' }[axis];
  for (let i = 0; i < n; i++) { t.copy(A); if (b) t.lerp(B, (p[get](i) - lo) / (hi - lo || 1)); c[i * 3] = t.r; c[i * 3 + 1] = t.g; c[i * 3 + 2] = t.b; }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); return g;
}
export function place(g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) { g.applyMatrix4(new THREE.Matrix4().compose(V3(x, y, z), new THREE.Quaternion().setFromEuler(new THREE.Euler(rx, ry, rz)), V3(sx, sy, sz))); return g; }

export function rbox(w, h, d, r = 0.08, seg = 3) {
  const g = new THREE.BoxGeometry(1, 1, 1, seg * 2 + 1, seg * 2 + 1, seg * 2 + 1), p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv, H = [w / 2, h / 2, d / 2], v = V3(), c = V3(), N = seg * 2 + 1;
  // the outer rows of the grid make the round, the middle one the flat
  const at = (t, half) => { const i = Math.round((t + 0.5) * N); return i <= seg ? [-half + r, i / seg - 1] : [half - r, (i - seg - 1) / seg]; };
  for (let i = 0; i < p.count; i++) {
    const q = [p.getX(i), p.getY(i), p.getZ(i)], b = [], e = []; for (let k = 0; k < 3; k++) { const [m, o] = at(q[k], H[k]); b.push(m); e.push(o); }
    c.set(b[0], b[1], b[2]); v.set(e[0], e[1], e[2]); const face = [Math.abs(q[0]) > 0.4999, Math.abs(q[1]) > 0.4999, Math.abs(q[2]) > 0.4999];
    v.set(Math.sin(e[0] * Math.PI / 4) * 1.414, Math.sin(e[1] * Math.PI / 4) * 1.414, Math.sin(e[2] * Math.PI / 4) * 1.414); if (face[0]) v.x = Math.sign(q[0]) * 1; if (face[1]) v.y = Math.sign(q[1]) * 1; if (face[2]) v.z = Math.sign(q[2]) * 1; v.normalize();
    n.setXYZ(i, v.x, v.y, v.z); p.setXYZ(i, c.x + v.x * r, c.y + v.y * r, c.z + v.z * r);
    const nx = i % 1; void nx; const P = [p.getX(i) / w + 0.5, p.getY(i) / h + 0.5, p.getZ(i) / d + 0.5]; if (face[2]) uv.setXY(i, q[2] > 0 ? P[0] : 1 - P[0], P[1]); else if (face[0]) uv.setXY(i, q[0] > 0 ? 1 - P[2] : P[2], P[1]); else uv.setXY(i, P[0], q[1] > 0 ? 1 - P[2] : P[2]);
  }
  return g;
}
export const ball = (r = 0.5, a = 20, b = 14) => new THREE.SphereGeometry(r, a, b);
export const egg = (rx, ry, rz, a = 20, b = 14) => { const g = new THREE.SphereGeometry(1, a, b); g.scale(rx, ry, rz); g.computeVertexNormals(); return g; };
export const pill = (r, l, a = 5, b = 12) => new THREE.CapsuleGeometry(r, l, a, b);
/** a shape turned on a wheel: [radius, height] from the foot up */
export function turned(pts, seg = 24, round = true) { let P = pts.map(p => new THREE.Vector2(p[0], p[1])); if (round) P = new THREE.SplineCurve(P).getPoints(pts.length * 4); const g = new THREE.LatheGeometry(P, seg); return g; }
/** a tube along points [x, y, z, r] */
export function tube(pts, seg = 10, rings = pts.length * 4, flat = 1) {
  const c = new THREE.CatmullRomCurve3(pts.map(p => V3(p[0], p[1], p[2] || 0))), pos = [], nor = [], uv = [], idx = [], fr = c.computeFrenetFrames(rings, false), t = V3();
  for (let i = 0; i <= rings; i++) { const u = i / rings, P = c.getPointAt(u), k = c.getUtoTmapping(u) * (pts.length - 1), a = Math.min(pts.length - 2, Math.floor(k)), f = k - a, r = lerp(pts[a][3], pts[a + 1][3], f * f * (3 - 2 * f)); for (let j = 0; j <= seg; j++) { const w = j / seg * Math.PI * 2; t.copy(fr.normals[i]).multiplyScalar(Math.cos(w)).addScaledVector(fr.binormals[i], Math.sin(w) * flat); pos.push(P.x + t.x * r, P.y + t.y * r, P.z + t.z * r); t.normalize(); nor.push(t.x, t.y, t.z); uv.push(j / seg, u); if (i < rings && j < seg) { const q = i * (seg + 1) + j; idx.push(q, q + 1, q + seg + 1, q + 1, q + seg + 2, q + seg + 1); } } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); return g;
}

/** many shapes melted into one: add(shape, colour…) then build(material) */
export class Pile {
  constructor() { this.l = []; }
  add(g, a, b) { if (a !== undefined) tint(g, a, b); else if (!g.attributes.color) tint(g, '#ffffff'); if (!g.index) { const n = g.attributes.position.count; g.setIndex([...Array(n).keys()]); } if (!g.attributes.uv) g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(g.attributes.position.count * 2), 2)); for (const k of Object.keys(g.attributes)) if (!['position', 'normal', 'uv', 'color'].includes(k)) g.deleteAttribute(k); this.l.push(g); return this; }
  get empty() { return !this.l.length; }
  geo() { const g = mergeGeometries(this.l, false); this.l.forEach(x => x.dispose()); this.l = []; return g; }
  /** the same for shapes that already carry everything they need (land) */
  geo2() { const g = mergeGeometries(this.l, false); this.l.forEach(x => x.dispose()); this.l = []; return g; }
  build(mat, o = {}) { const m = new THREE.Mesh(this.geo(), mat); m.castShadow = o.cast !== false; m.receiveShadow = o.receive !== false; return m; }
}

/** An arm, a leg, a neck: a tube through three points that is bent anew each time set() is called. */
export class Limb {
  constructor(mat, color, r0, r1, seg = 9, rings = 9) {
    this.seg = seg; this.rings = rings; this.r0 = r0; this.r1 = r1; const n = (seg + 1) * (rings + 1), idx = [], c = new Float32Array(n * 3), A = col(color[0] || color), B = col(color[1] || color[0] || color), t = new THREE.Color();
    for (let i = 0; i <= rings; i++) for (let j = 0; j <= seg; j++) { const q = i * (seg + 1) + j; t.copy(A).lerp(B, i / rings); c[q * 3] = t.r; c[q * 3 + 1] = t.g; c[q * 3 + 2] = t.b; if (i < rings && j < seg) idx.push(q, q + 1, q + seg + 1, q + 1, q + seg + 2, q + seg + 1); }
    const g = this.g = new THREE.BufferGeometry(); this.p = new Float32Array(n * 3); this.n = new Float32Array(n * 3); g.setAttribute('position', new THREE.BufferAttribute(this.p, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('normal', new THREE.BufferAttribute(this.n, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('color', new THREE.BufferAttribute(c, 3)); g.setIndex(idx);
    this.mesh = new THREE.Mesh(g, mat); this.mesh.castShadow = true; this.mesh.receiveShadow = true; this.mesh.frustumCulled = false; this.k = 1;
  }
  set(a, m, b) {
    const { seg, rings, p, n } = this; let q = 0; const sx = 0.0001;
    for (let i = 0; i <= rings; i++) {
      const t = i / rings, s = 1 - t, x = s * s * a.x + 2 * s * t * m.x + t * t * b.x, y = s * s * a.y + 2 * s * t * m.y + t * t * b.y, z = s * s * a.z + 2 * s * t * m.z + t * t * b.z;
      let dx = 2 * s * (m.x - a.x) + 2 * t * (b.x - m.x), dy = 2 * s * (m.y - a.y) + 2 * t * (b.y - m.y), dz = 2 * s * (m.z - a.z) + 2 * t * (b.z - m.z), l = Math.hypot(dx, dy, dz) || 1; dx /= l; dy /= l; dz /= l;
      // two directions across the tube: one as near to the viewer as it goes
      let ux = -dz * dx, uy = -dz * dy, uz = 1 - dz * dz; l = Math.hypot(ux, uy, uz); if (l < sx) { ux = 1; uy = 0; uz = 0; l = 1; } ux /= l; uy /= l; uz /= l; const vx = dy * uz - dz * uy, vy = dz * ux - dx * uz, vz = dx * uy - dy * ux;
      const end = i === 0 || i === rings ? 0.62 : i === 1 || i === rings - 1 ? 0.92 : 1, r = lerp(this.r0, this.r1, t) * end * this.k;
      for (let j = 0; j <= seg; j++, q += 3) { const w = j / seg * Math.PI * 2, c = Math.cos(w), d = Math.sin(w), nx = ux * c + vx * d, ny = uy * c + vy * d, nz = uz * c + vz * d; n[q] = nx; n[q + 1] = ny; n[q + 2] = nz; p[q] = x + nx * r; p[q + 1] = y + ny * r; p[q + 2] = z + nz * r; }
    }
    this.g.attributes.position.needsUpdate = true; this.g.attributes.normal.needsUpdate = true;
  }
}
