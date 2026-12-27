/* A street by night, lit by many small lamps. The engine's own lamps are few and dear; here every lamp of a place — a flood on a lawn, a string of bulbs, a porch light, a lit window — is reckoned once, when the place is built, onto the corners of what stands
   round it (`glow`, light that falls on the spot, in linear red, green, blue), and a material that asks for it (`lit`) adds that light to its own as light from all sides. Nothing moves, so nothing is reckoned again. What is to show a pool of light must be cut
   fine enough for it: Soup cuts its faces to `cell` metres.
     lamp: { p: [x, y, z], c: [r, g, b] how strong, r: how far it reaches, dir, cone: the cosine of half its opening (none: every way), size: how near its light stops growing;
       a street lamp's own: bat — it throws the more the further from straight down (its strength over the cosine to that power, `top` times at most), so that the road is as light between two lamps as under one; down: how much of it reaches what stands upright } */
import * as THREE from 'three';

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
/** lamps sorted into squares of 8 m, so that a corner asks only those that reach it; most: what the strongest light comes to however many lamps meet (a telephone's picture by night holds its lights back, colour kept) — 0: no such ceiling */
export function lampsOf(list, most = 0) {
  const S = 8, G = new Map(); for (const l of list) { const r = l.r ?? 8, q = l.dir ? Math.hypot(...l.dir) : 1, o = { ...l, r, size: l.size ?? 0.35, dir: l.dir ? l.dir.map(v => v / q) : null, cone: l.cone ?? -2, soft: l.soft ?? 0.22 }; for (let i = Math.floor((l.p[0] - r) / S); i <= Math.floor((l.p[0] + r) / S); i++) for (let j = Math.floor((l.p[2] - r) / S); j <= Math.floor((l.p[2] + r) / S); j++) { const k = i * 4096 + j; if (!G.has(k)) G.set(k, []); G.get(k).push(o); } }
  /** the light on a spot turned towards n; wrap: how far round its edge light comes (leaves: 0.6) */
  return (x, y, z, nx, ny, nz, wrap = 0.06) => { let r = 0, g = 0, b = 0; for (const l of G.get(Math.floor(x / S) * 4096 + Math.floor(z / S)) || []) { const dx = l.p[0] - x, dy = l.p[1] - y, dz = l.p[2] - z, d2 = dx * dx + dy * dy + dz * dz; if (d2 > l.r * l.r) continue; const d = Math.sqrt(d2) || 1e-4, c = (dx * nx + dy * ny + dz * nz) / d; let k = (c + wrap) / (1 + wrap); if (k <= 0) continue; if (l.dir) { const a = -(dx * l.dir[0] + dy * l.dir[1] + dz * l.dir[2]) / d; k *= clamp((a - l.cone) / l.soft); if (k <= 0) continue; if (l.bat) k *= Math.min(l.top ?? 12, Math.pow(Math.max(0.05, a), -l.bat)); } if (l.down !== undefined) k *= l.down + (1 - l.down) * Math.max(0, ny); const e = 1 - d2 / (l.r * l.r); k *= e * e / (d2 + l.size * l.size); r += l.c[0] * k; g += l.c[1] * k; b += l.c[2] * k; } if (most) { const f = 1 / Math.sqrt(1 + (Math.max(r, g, b) / most) ** 2); return [r * f, g * f, b * f]; } return [r, g, b]; };
}
/** writes a geometry's `glow`; from: light(…) as lampsOf gives it */
export function shine(geo, from, wrap) { const p = geo.attributes.position, n = geo.attributes.normal, o = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const c = from(p.getX(i), p.getY(i), p.getZ(i), n.getX(i), n.getY(i), n.getZ(i), wrap); o[3 * i] = c[0]; o[3 * i + 1] = c[1]; o[3 * i + 2] = c[2]; } geo.setAttribute('glow', new THREE.BufferAttribute(o, 3)); return geo; }
/** another of the same material, with the changes it makes to its own program (a plant's wind) */
export const twin = m => { const c = m.clone(); c.userData = m.userData; if (m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile) { c.onBeforeCompile = m.onBeforeCompile; c.customProgramCacheKey = m.customProgramCacheKey; } return c; };
/** a material that takes the light its corners were given */
export function lit(m) {
  const own = m.onBeforeCompile !== THREE.Material.prototype.onBeforeCompile ? m.onBeforeCompile : null, key = own ? m.customProgramCacheKey.bind(m) : () => '';
  m.onBeforeCompile = (s, r) => { if (own) own.call(m, s, r); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 glow; varying vec3 vGlow;').replace('#include <begin_vertex>', '#include <begin_vertex>\n\tvGlow = glow;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vGlow;').replace('#include <lights_fragment_maps>', '#include <lights_fragment_maps>\n\tirradiance += vGlow;'); };
  m.customProgramCacheKey = () => 'lit ' + key(); return m;
}

/** faces gathered for one material, cut to `cell` metres, each corner with its colour */
export class Soup {
  constructor(cell = 0.7) { this.cell = cell; this.p = []; this.n = []; this.u = []; this.c = []; this.i = []; }
  v(p, n, u, c) { const k = this.p.length / 3; this.p.push(p[0], p[1], p[2]); this.n.push(n[0], n[1], n[2]); this.u.push(u[0], u[1]); this.c.push(c[0], c[1], c[2]); return k; }
  /** four corners a b c d going round (seen from its front: against the clock); o: { col, u0, v0, us, vs: its picture's metres to one, cell, n } — the picture runs along a → b and up a → d */
  quad(a, b, c, d, o = {}) {
    const S = o.cell ?? this.cell, ab = Math.hypot(b[0] - a[0], b[1] - a[1], b[2] - a[2]), ad = Math.hypot(d[0] - a[0], d[1] - a[1], d[2] - a[2]), dc = Math.hypot(c[0] - d[0], c[1] - d[1], c[2] - d[2]), bc = Math.hypot(c[0] - b[0], c[1] - b[1], c[2] - b[2]), I = Math.max(1, Math.ceil(Math.max(ab, dc) / S)), J = Math.max(1, Math.ceil(Math.max(ad, bc) / S)), col = o.col || [1, 1, 1], us = o.us ?? 1, vs = o.vs ?? us;
    let n = o.n; if (!n) { const e = [c[0] - a[0], c[1] - a[1], c[2] - a[2]], f = [d[0] - b[0], d[1] - b[1], d[2] - b[2]], m = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]], l = Math.hypot(...m) || 1; n = m.map(v => v / l); }
    const at = (s, t) => [0, 1, 2].map(k => (a[k] * (1 - s) + b[k] * s) * (1 - t) + (d[k] * (1 - s) + c[k] * s) * t), base = this.p.length / 3; for (let j = 0; j <= J; j++) for (let i = 0; i <= I; i++) this.v(at(i / I, j / J), n, [(o.u0 || 0) + ab * i / I / us, (o.v0 || 0) + ad * j / J / vs], col);
    for (let j = 0; j < J; j++) for (let i = 0; i < I; i++) { const q = base + j * (I + 1) + i; this.i.push(q, q + 1, q + I + 2, q, q + I + 2, q + I + 1); } return this;
  }
  /** a flat many-sided piece: corners, its triangles */
  poly(P, T, n, uv, col = [1, 1, 1]) { const b = this.p.length / 3; P.forEach((p, k) => this.v(p, n, uv(p), col)); for (const t of T) this.i.push(b + t[0], b + t[1], b + t[2]); return this; }
  /** a box: its middle's foot, half as wide, half as deep, how high, turned (degrees, as a heading), without its underside */
  box(x, y, z, w, d, h, turn = 0, o = {}) { const a = -turn * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), P = (u, v, t) => [x + u * c + v * s, y + t, z - u * s + v * c], q = [[-w, d], [w, d], [w, -d], [-w, -d]]; for (let k = 0; k < 4; k++) { const [e, f] = [q[k], q[(k + 1) % 4]]; this.quad(P(...e, 0), P(...f, 0), P(...f, h), P(...e, h), o); } this.quad(P(...q[0], h), P(...q[1], h), P(...q[2], h), P(...q[3], h), o.top ? { ...o, col: o.top } : o); if (o.under) this.quad(P(...q[3], 0), P(...q[2], 0), P(...q[1], 0), P(...q[0], 0), o); return this; }
  /** a round bar from a to b, ra and rb thick */
  bar(a, b, ra, rb = ra, seg = 6, o = {}) { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(...d) || 1, w = d.map(v => v / l), e = Math.abs(w[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0]; let u = [w[1] * e[2] - w[2] * e[1], w[2] * e[0] - w[0] * e[2], w[0] * e[1] - w[1] * e[0]]; const ul = Math.hypot(...u); u = u.map(v => v / ul); const v = [w[1] * u[2] - w[2] * u[1], w[2] * u[0] - w[0] * u[2], w[0] * u[1] - w[1] * u[0]], J = Math.max(1, Math.ceil(l / (o.cell ?? 1.2))), base = this.p.length / 3, col = o.col || [1, 1, 1];
    for (let j = 0; j <= J; j++) for (let i = 0; i <= seg; i++) { const t = j / J, q = i / seg * 6.28319, r = ra + (rb - ra) * t, n = [0, 1, 2].map(k => u[k] * Math.cos(q) + v[k] * Math.sin(q)); this.v([0, 1, 2].map(k => a[k] + d[k] * t + n[k] * r), n, [i / seg * (o.us ?? 1), l * t / (o.vs ?? 1)], col); }
    for (let j = 0; j < J; j++) for (let i = 0; i < seg; i++) { const q = base + j * (seg + 1) + i; this.i.push(q, q + seg + 2, q + 1, q, q + seg + 1, q + seg + 2); } return this; }
  /** a ball, squashed: middle, half as wide each way */
  ball(p, r, seg = 10, o = {}) { const R = Array.isArray(r) ? r : [r, r, r], J = Math.max(4, Math.round(seg * 0.7)), base = this.p.length / 3, col = o.col || [1, 1, 1]; for (let j = 0; j <= J; j++) for (let i = 0; i <= seg; i++) { const a = i / seg * 6.28319, b = j / J * Math.PI, rib = o.rib ? 1 - o.rib * Math.pow(Math.abs(Math.sin(a * (o.ribs || 5))), 0.5) * Math.sin(b) + o.rib : 1, n = [Math.sin(b) * Math.cos(a), Math.cos(b), Math.sin(b) * Math.sin(a)]; this.v([p[0] + n[0] * R[0] * rib, p[1] + n[1] * R[1], p[2] + n[2] * R[2] * rib], n, [i / seg, 1 - j / J], o.shade ? col.map(v => v * (1 - o.shade * (1 - (rib - 1 + (o.rib || 0)) / (o.rib || 1)))) : col); } for (let j = 0; j < J; j++) for (let i = 0; i < seg; i++) { const q = base + j * (seg + 1) + i; this.i.push(q, q + 1, q + seg + 2, q, q + seg + 2, q + seg + 1); } return this; }
  get empty() { return !this.i.length; }
  /** → the geometry, lit by `from` (lampsOf) */
  geo(from, wrap) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(this.p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(this.n, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(this.u, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(this.c, 3)); g.setIndex(this.i); return from ? shine(g, from, wrap) : g; }
}
