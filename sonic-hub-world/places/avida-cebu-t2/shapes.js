/* The shapes the studio's things are made of — not boxes: boxes with their edges rounded, soft things (a mattress, a
   pillow, a seat's pad) that swell in the middle and pinch at the seams, tubes bent along a path (a chair's frame, a
   hanger, a tap), turned things (a kettle, a speaker, a bin), shapes cut out and bevelled (a table's top), cloth laid
   over a bed or hanging from a rod; the soft dark of where a thing meets the floor; and the normal maps that give a
   surface its weave, its creases, its quilting. Each builds a geometry and hands it to the place's Builder
   (engine/kit.js), which merges by material. Deterministic: built twice, the same. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';

const D = Math.PI / 180, clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const AX = ['x', 'y', 'z'];

/** a list of materials, each told its own name (for whoever looks into the scene) */
export const named = o => { for (const [k, m] of Object.entries(o)) if (m && m.isMaterial && !m.name) m.name = k; return o; };

/** UVs in metres from each vertex's place and normal: on each face the picture's U runs along `grain` (a world axis)
 *  where the face has it, else along the face's first axis (z on a face looking along x, x on the others); tu × tv
 *  metres a repeat, `off` added after */
export function planarUV(g, tu = 1, tv = 1, grain = 'x', off = [0, 0]) {
  const p = g.attributes.position, n = g.attributes.normal, uv = new Float32Array(p.count * 2), gi = AX.indexOf(grain);
  for (let i = 0; i < p.count; i++) {
    const c = [p.getX(i), p.getY(i), p.getZ(i)], a = [Math.abs(n.getX(i)), Math.abs(n.getY(i)), Math.abs(n.getZ(i))];
    const k = a[0] >= a[1] && a[0] >= a[2] ? 0 : a[1] >= a[2] ? 1 : 2;           // the axis the face looks along
    const plane = [0, 1, 2].filter(j => j !== k), U = plane.includes(gi) ? gi : (k === 0 ? 2 : 0), V = plane.find(j => j !== U);
    uv[i * 2] = c[U] / tu + off[0]; uv[i * 2 + 1] = c[V] / tv + off[1];
  }
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
  return g;
}

/** a geometry's UVs squeezed into a part [u0, v0, u1, v1] of a picture (a print on a sheet of several) */
export function atlasUV(g, r) {
  const uv = g.attributes.uv; if (!uv) return g;
  for (let i = 0; i < uv.count; i++) uv.setXY(i, r[0] + (r[2] - r[0]) * uv.getX(i), r[1] + (r[3] - r[1]) * uv.getY(i));
  return g;
}

/** UVs by where each point stands and which way it looks: paint(x, y, z, k) → [u, v], k the axis (0 x, 1 y, 2 z) it looks along (for a thing whose picture is its own: his wardrobe's wood) */
export function painted(g, paint) {
  const p = g.attributes.position, n = g.attributes.normal, uv = new Float32Array(p.count * 2);
  for (let i = 0; i < p.count; i++) { const a = Math.abs(n.getX(i)), b = Math.abs(n.getY(i)), c = Math.abs(n.getZ(i)), q = paint(p.getX(i), p.getY(i), p.getZ(i), a >= b && a >= c ? 0 : b >= c ? 1 : 2); uv[i * 2] = q[0]; uv[i * 2 + 1] = q[1]; }
  g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); return g;
}

/** hands a geometry to the builder; a material that takes vertex colours (shaded in its hollows) gets white where a
 *  geometry brings none */
function add(b, mat, g, o) {
  if (mat.vertexColors && !g.attributes.color) g.setAttribute('color', new THREE.Float32BufferAttribute(new Float32Array(g.attributes.position.count * 3).fill(1), 3));
  return b.geo(mat, g, o);
}

/** turned (o.rx, o.rz, then o.ry degrees, as the builder turns) about its own centre, then set at (cx, cy, cz) */
function put(g, cx, cy, cz, o) {
  if (o.rx) g.rotateX(o.rx * D); if (o.rz) g.rotateZ(o.rz * D); if (o.ry) g.rotateY(-o.ry * D);
  return g.translate(cx, cy, cz);
}

/** the vertices that stand at one place made one (an index over them), so a bent surface shades smooth across its seams */
function weld(g) {
  const p = g.attributes.position, seen = new Map(), pos = [], remap = new Int32Array(p.count);
  for (let i = 0; i < p.count; i++) {
    const x = p.getX(i), y = p.getY(i), z = p.getZ(i), key = `${Math.round(x * 1e5)},${Math.round(y * 1e5)},${Math.round(z * 1e5)}`;
    let k = seen.get(key); if (k === undefined) { k = pos.length / 3; seen.set(key, k); pos.push(x, y, z); }
    remap[i] = k;
  }
  const src = g.index ? g.index.array : null, n = src ? src.length : p.count, idx = new Array(n);
  for (let i = 0; i < n; i++) idx[i] = remap[src ? src[i] : i];
  const out = new THREE.BufferGeometry(); out.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); out.setIndex(idx);
  g.dispose(); return out;
}

/** a box w × h × d about the origin, its edges rounded by r (seg steps round each), its normals true to the rounding */
function roundedBox(w, h, d, r, seg) {
  const n = 2 * seg + 1, g = new THREE.BoxGeometry(1, 1, 1, n, n, n), p = g.attributes.position, nr = g.attributes.normal;
  const half = [w / 2, h / 2, d / 2], c = [0, 0, 0], q = [0, 0, 0];
  for (let i = 0; i < p.count; i++) {
    for (let k = 0; k < 3; k++) {
      const a = [p.getX(i), p.getY(i), p.getZ(i)][k] * n, s = Math.sign(a), e = Math.abs(a), inner = half[k] - r;
      c[k] = e <= 0.5 + 1e-6 ? a / 0.5 * inner : s * (inner + r * (e - 0.5) / seg);
      q[k] = Math.max(-inner, Math.min(inner, c[k]));
    }
    const dx = c[0] - q[0], dy = c[1] - q[1], dz = c[2] - q[2], L = Math.hypot(dx, dy, dz);
    if (L > 1e-9) { p.setXYZ(i, q[0] + dx / L * r, q[1] + dy / L * r, q[2] + dz / L * r); nr.setXYZ(i, dx / L, dy / L, dz / L); }
    else p.setXYZ(i, c[0], c[1], c[2]);
  }
  return g;
}

/** a box with rounded edges, by its two corners; o.seg how round, o.uv [tu, tv] metres a repeat, o.grain, o.uvOff */
export function rbox(b, mat, x0, y0, z0, x1, y1, z1, r, o = {}) {
  if (x1 < x0) [x0, x1] = [x1, x0]; if (y1 < y0) [y0, y1] = [y1, y0]; if (z1 < z0) [z0, z1] = [z1, z0];
  const w = x1 - x0, h = y1 - y0, d = z1 - z0;
  const g = roundedBox(w, h, d, Math.max(1e-4, Math.min(r, w / 2, h / 2, d / 2) - 1e-5), o.seg ?? 2);
  if (o.uv) planarUV(g, o.uv[0], o.uv[1], o.grain, o.uvOff); else if (o.atlas) atlasUV(g, o.atlas);
  put(g, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, o); if (o.paint) painted(g, o.paint);
  if (o.solid && !b.noSolid) b.solid(x0, y0, z0, x1, y1, z1);
  return add(b, mat, g, o);
}

/** a soft thing over the box x0…z1: its edges rounded by o.r, its top crowned (o.crown, m), its sides swelling
 *  (o.bulge), its thickness pinched towards the seams like a pillow's (o.pinch 0…1), dents in its top (o.dent: [[u, t,
 *  depth, radius], …] in -1…1 of its width and depth), its top sagging (o.sag), a little uneven (o.wobble);
 *  o.lean [x, z] metres its top leans over; o.fn(x, y, z) → [x, y, z] a last change of its own (local, centred) */
export function soft(b, mat, x0, y0, z0, x1, y1, z1, o = {}) {
  const w = x1 - x0, h = y1 - y0, d = z1 - z0, hw = w / 2, hh = h / 2, hd = d / 2, st = o.step ?? 0.045;
  const nx = o.nx ?? clamp(Math.round(w / st), 6, 48), nz = o.nz ?? clamp(Math.round(d / st), 6, 48), ny = o.ny ?? clamp(Math.round(h / st), 3, 16);
  let g = new THREE.BoxGeometry(w, h, d, nx, ny, nz);
  g = weld(g);
  const p = g.attributes.position, r = Math.min(o.r ?? Math.min(hh * 0.9, 0.05), hw, hh, hd), W = o.wobble ? waves(o.seed ?? 7, 6) : null;
  const sp = s => Math.sin(s * Math.PI / 2);                                              // more vertices near the edges
  for (let i = 0; i < p.count; i++) {
    let x = p.getX(i), y = p.getY(i), z = p.getZ(i);
    x = Math.sign(x) * hw * sp(Math.abs(x) / hw); y = Math.sign(y) * hh * sp(Math.abs(y) / hh); z = Math.sign(z) * hd * sp(Math.abs(z) / hd);
    const ix = clamp(x, -hw + r, hw - r), iy = clamp(y, -hh + r, hh - r), iz = clamp(z, -hd + r, hd - r);
    const dx = x - ix, dy = y - iy, dz = z - iz, L = Math.hypot(dx, dy, dz);
    if (L > 1e-9) { x = ix + dx / L * r; y = iy + dy / L * r; z = iz + dz / L * r; }
    const u = x / hw, t = z / hd, v = y / hh;
    const inside = Math.max(0, 1 - u * u) * Math.max(0, 1 - t * t);
    if (o.pinch) y *= (1 - o.pinch) + o.pinch * Math.pow(inside, 0.5);
    if (o.crown && v > 0) y += o.crown * inside * v;
    if (o.sag && v > 0) y -= o.sag * inside * v;
    if (o.bulge) { const k = 1 + o.bulge * (1 - v * v); x *= k; z *= k; }
    if (o.dent) for (const [du, dt, dd, dr] of o.dent) { const q = Math.hypot(u - du, t - dt) / dr; if (q < 1 && v > 0) y -= dd * (1 - q * q) * (1 - q * q) * v; }
    if (W) { const f = o.wobble; y += W(x * 3.1, z * 3.1) * f * (0.3 + 0.7 * Math.max(0, v)); x += W(z * 2.3 + 5, y * 2.3) * f * 0.5; z += W(x * 2.3, y * 2.3 + 9) * f * 0.5; }
    if (o.lean) { const k = (v + 1) / 2; x += o.lean[0] * k; z += o.lean[1] * k; }
    if (o.fn) [x, y, z] = o.fn(x, y, z);
    p.setXYZ(i, x, y, z);
  }
  g.computeVertexNormals();
  if (o.atlas) { const uv = new Float32Array(p.count * 2); for (let i = 0; i < p.count; i++) { uv[i * 2] = clamp(p.getX(i) / w + 0.5, 0, 1); uv[i * 2 + 1] = clamp(0.5 - p.getZ(i) / d, 0, 1); } g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); atlasUV(g, o.atlas); }   // (a print stretched over it, seen from above)
  else if (o.uv) planarUV(g, o.uv[0], o.uv[1], o.grain, o.uvOff); else planarUV(g, w, d, o.grain);
  put(g, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, o);
  if (o.solid && !b.noSolid) b.solid(x0, y0, z0, x1, y1, z1);
  return add(b, mat, g, o);
}

/** a six-sided solid by its corners: four of the top [[x, y, z] ×4, going round], four of the bottom under them */
export function hexa(b, mat, T, B, o = {}) {
  const P = [], quad = (p, q, r, s) => P.push(...p, ...q, ...r, ...p, ...r, ...s);
  quad(T[0], T[1], T[2], T[3]); quad(B[3], B[2], B[1], B[0]);
  for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; quad(T[j], T[i], B[i], B[j]); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals();
  if (o.uv) planarUV(g, o.uv[0], o.uv[1], o.grain); else g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2));
  return add(b, mat, g, o);
}

/** a bent sheet with a thickness: fn(s, t) → [x, y, z] its middle, for s, t in 0…1; `th` thick (a number or (s, t) → m),
 *  its rim closed and rounded a little; nu × nv cells */
export function shell(b, mat, fn, th, nu, nv, o = {}) {
  const V = (s, t) => new THREE.Vector3(...fn(s, t)), e = 1e-3, nrm = (s, t) => { const a = V(Math.min(1, s + e), t).sub(V(Math.max(0, s - e), t)), c = V(s, Math.min(1, t + e)).sub(V(s, Math.max(0, t - e))); return a.cross(c).normalize(); };
  const rim = (s, t) => { const d = Math.min(s, 1 - s, t, 1 - t), k = Math.min(1, d / (o.rim ?? 0.05)); return Math.sqrt(1 - (1 - k) * (1 - k)); };
  const pos = [], idx = [], W = nu + 1, N = W * (nv + 1);
  for (const side of [1, -1]) for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
    const sp = q => 0.5 - 0.5 * Math.cos(Math.PI * q) * (o.even ? 0 : 1) + (o.even ? q - 0.5 : 0), s = sp(i / nu), t = sp(j / nv), h = (typeof th === 'function' ? th(s, t) : th) / 2 * (0.12 + 0.88 * rim(s, t)), p = V(s, t).addScaledVector(nrm(s, t), side * h);
    pos.push(p.x, p.y, p.z);
  }
  const q = (a, c, d, f) => idx.push(a, c, d, a, d, f);
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * W + i; q(a, a + 1, a + W + 1, a + W); q(N + a, N + a + W, N + a + W + 1, N + a + 1); }
  for (let i = 0; i < nu; i++) { q(i + 1, i, N + i, N + i + 1); const a = nv * W + i; q(a, a + 1, N + a + 1, N + a); }
  for (let j = 0; j < nv; j++) { const a = j * W; q(a, a + W, N + a + W, N + a); const c = a + nu; q(c + W, c, N + c, N + c + W); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  planarUV(g, o.uv ? o.uv[0] : 1, o.uv ? o.uv[1] : 1, o.grain);
  return add(b, mat, g, o);
}

/** a thin sheet bent to a shape: fn(u, v) → [x, y, z], points on the lines `us` and `vs`, only the cells `o.keep(u, v)` lets through (asked at their middle), `th` thick, its edges square. Its normals are the
 *  shape's own, so that it stays smooth wherever something is cut out of it; o.at(u, v) moves a point of the lines (for the round corners of what is cut out) */
export function sheet(b, mat, fn, th, us, vs, o = {}) {
  const V = (u, v) => new THREE.Vector3(...fn(u, v)), e = 1e-4, W = us.length, H = vs.length, P = [], N = [], pos = [], nor = [], idx = [], c = new THREE.Vector3(), q = new THREE.Vector3();
  for (const v0 of vs) for (const u0 of us) { const [u, v] = o.at ? o.at(u0, v0) : [u0, v0]; P.push(V(u, v)); N.push(V(u + e, v).sub(V(u - e, v)).cross(V(u, v + e).sub(V(u, v - e))).normalize()); }
  const there = (i, j) => i >= 0 && j >= 0 && i < W - 1 && j < H - 1 && (!o.keep || o.keep((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2)), n = P.length;
  for (const s of [1, -1]) P.forEach((p, k) => { q.copy(p).addScaledVector(N[k], s * th / 2); pos.push(q.x, q.y, q.z); nor.push(N[k].x * s, N[k].y * s, N[k].z * s); });
  for (let j = 0; j < H - 1; j++) for (let i = 0; i < W - 1; i++) {
    if (!there(i, j)) continue; const k = [j * W + i, j * W + i + 1, (j + 1) * W + i + 1, (j + 1) * W + i]; idx.push(k[0], k[1], k[2], k[0], k[2], k[3], n + k[0], n + k[2], n + k[1], n + k[0], n + k[3], n + k[2]); c.set(0, 0, 0); for (const f of k) c.addScaledVector(P[f], 0.25);
    [[0, -1], [1, 0], [0, 1], [-1, 0]].forEach(([di, dj], f) => {
      if (there(i + di, j + dj)) return; const a = k[f], d = k[(f + 1) % 4], out = P[d].clone().sub(P[a]).cross(N[a]).normalize(); if (out.dot(q.copy(P[a]).sub(c)) < 0) out.negate(); const m = pos.length / 3;
      for (const [t, s] of [[a, 1], [d, 1], [d, -1], [a, -1]]) { q.copy(P[t]).addScaledVector(N[t], s * th / 2); pos.push(q.x, q.y, q.z); nor.push(out.x, out.y, out.z); }
      const A = new THREE.Vector3().fromArray(pos, m * 3), B = new THREE.Vector3().fromArray(pos, m * 3 + 3), C = new THREE.Vector3().fromArray(pos, m * 3 + 6); B.sub(A).cross(C.sub(A)).dot(out) > 0 ? idx.push(m, m + 1, m + 2, m, m + 2, m + 3) : idx.push(m, m + 2, m + 1, m, m + 3, m + 2);
    });
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setIndex(idx);
  planarUV(g, o.uv ? o.uv[0] : 1, o.uv ? o.uv[1] : 1, o.grain); return add(b, mat, g, o);
}

/** the lines of a grid from a to c: a `step` apart, closer within `r` of its two ends, where it is rounded off */
export function lines(a, c, step, r) {
  const f = [0, 0.08, 0.3, 0.62, 1], n = Math.max(1, Math.round((c - a - 2 * r) / step)); return [...f.map(k => a + k * r), ...Array.from({ length: n - 1 }, (_, i) => a + r + (c - a - 2 * r) * (i + 1) / n), ...f.map(k => c - k * r).reverse()];
}

/** something upholstered, seen from its front: the cells of the lines xs × ys that `o.keep(x, y)` lets through, at z, rounded off over `r` at their edges and going back to `back` (dir 1: it looks towards +z, -1: towards -z).
 *  Gives z(x, y), how far out its front stands there; o.on: such a function of another one, to lay this on that, a little over it */
export function padded(b, mat, xs, ys, z, back, r, dir = 1, o = {}) {
  const W = xs.length, H = ys.length, there = (i, j) => i >= 0 && j >= 0 && i < W - 1 && j < H - 1 && (!o.keep || o.keep((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2)), edge = [], pos = [], uv = [], idx = [], [tu, tv] = o.uv ?? [1, 1], [ou, ov] = o.uvOff ?? [0, 0];
  for (let j = 0; j < H - 1; j++) for (let i = 0; i < W - 1; i++) if (there(i, j)) { if (!there(i, j - 1)) edge.push([xs[i], ys[j], xs[i + 1], ys[j], 0, -1]); if (!there(i, j + 1)) edge.push([xs[i], ys[j + 1], xs[i + 1], ys[j + 1], 0, 1]); if (!there(i - 1, j)) edge.push([xs[i], ys[j], xs[i], ys[j + 1], -1, 0]); if (!there(i + 1, j)) edge.push([xs[i + 1], ys[j], xs[i + 1], ys[j + 1], 1, 0]); }
  const at = o.on || ((x, y) => { let d = r; for (const [x0, y0, x1, y1] of edge) d = Math.min(d, Math.hypot(Math.max(x0 - x, 0, x - x1), Math.max(y0 - y, 0, y - y1))); return z - dir * (r - Math.sqrt(Math.max(0, r * r - (r - d) ** 2))); }), up = o.on ? dir * (o.over ?? 0.0016) : 0;
  for (const y of ys) for (const x of xs) { pos.push(x, y, at(x, y) + up); uv.push(x / tu + ou, y / tv + ov); }
  for (let j = 0; j < H - 1; j++) for (let i = 0; i < W - 1; i++) if (there(i, j)) { const a = j * W + i, c = a + W; dir > 0 ? idx.push(a, a + 1, c + 1, a, c + 1, c) : idx.push(a, c + 1, a + 1, a, c, c + 1); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); add(b, mat, g, o);
  const wp = [], wn = [], wu = [], wi = []; for (const [x0, y0, x1, y1, nx, ny] of edge) { const m = wp.length / 3, z0 = at(x0, y0) + up, z1 = at(x1, y1) + up, zb = o.on ? null : back; for (const [x, y, q] of [[x0, y0, z0], [x1, y1, z1], [x1, y1, zb ?? z1 - up * 1.4], [x0, y0, zb ?? z0 - up * 1.4]]) { wp.push(x, y, q); wn.push(nx, ny, 0); wu.push((nx ? q : x) / tu + ou, (ny ? q : y) / tv + ov); } ((x1 - x0) * ny - (y1 - y0) * nx) * dir < 0 ? wi.push(m, m + 2, m + 1, m, m + 3, m + 2) : wi.push(m, m + 1, m + 2, m, m + 2, m + 3); }
  const w = new THREE.BufferGeometry(); w.setAttribute('position', new THREE.Float32BufferAttribute(wp, 3)); w.setAttribute('normal', new THREE.Float32BufferAttribute(wn, 3)); w.setAttribute('uv', new THREE.Float32BufferAttribute(wu, 2)); w.setIndex(wi); add(b, mat, w, o); return at;
}

/** a path through points with its corners bent round (radius `bend`), as a curve */
export function bentPath(pts, bend = 0.03) {
  const V = pts.map(p => new THREE.Vector3(...p)), path = new THREE.CurvePath();
  if (V.length === 2) { path.add(new THREE.LineCurve3(V[0], V[1])); return path; }
  let cur = V[0].clone();
  for (let i = 1; i < V.length - 1; i++) {
    const a = V[i - 1], c = V[i], e = V[i + 1];
    const da = a.clone().sub(c), de = e.clone().sub(c), r = Math.min(Array.isArray(bend) ? bend[i - 1] : bend, da.length() / 2.05, de.length() / 2.05);
    const p1 = c.clone().add(da.normalize().multiplyScalar(r)), p2 = c.clone().add(de.normalize().multiplyScalar(r));
    if (cur.distanceTo(p1) > 1e-6) path.add(new THREE.LineCurve3(cur, p1));
    path.add(new THREE.QuadraticBezierCurve3(p1, c.clone(), p2)); cur = p2;
  }
  path.add(new THREE.LineCurve3(cur, V[V.length - 1]));
  return path;
}

/** a round tube along points (corners bent by o.bend; o.smooth: a smooth curve through them) or along a ready curve;
 *  o.r2 its radius at the far end; o.caps false for open ends */
export function tube(b, mat, pts, r, o = {}) {
  const curve = Array.isArray(pts) ? (o.smooth ? new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), !!o.closed, 'centripetal') : bentPath(pts, o.bend ?? 0.03)) : pts;
  /* (a ring of points at least every 7 cm, however straight it runs: it is at its points that the light falls on a thin thing, and its two ends are often inside another) */
  const len = curve.getLength(), seg = o.seg ? Math.max(o.seg, Math.ceil(len / 0.07)) : clamp(Math.ceil(len / (o.step ?? 0.02)), 2, 160), rad = o.radial ?? (r > 0.01 ? 10 : 7);
  const g = new THREE.TubeGeometry(curve, seg, r, rad, !!o.closed);
  const thin = o.taper || (o.r2 !== undefined ? t => (r + (o.r2 - r) * t) / r : () => 1), flat = o.flat ?? 1;
  if (o.r2 !== undefined || o.taper || flat !== 1) {                                      // tapered: each ring drawn in towards its centre; a flat bar: lower than it is wide
    const p = g.attributes.position, per = rad + 1, c = new THREE.Vector3();
    for (let k = 0; k <= seg; k++) { const t = k / seg, s = thin(t); curve.getPointAt(Math.min(1, t), c); for (let j = 0; j < per; j++) { const i = k * per + j; p.setXYZ(i, c.x + (p.getX(i) - c.x) * s, c.y + (p.getY(i) - c.y) * s * flat, c.z + (p.getZ(i) - c.z) * s); } }
    g.computeVertexNormals();
  }
  if (o.caps !== false && !o.closed) {                                                   // round ends
    const a = curve.getPointAt(0), z = curve.getPointAt(1);
    for (const [q, t] of [[a, 0], [z, 1]]) add(b, mat, new THREE.SphereGeometry(r * thin(t), rad, 5).scale(1, flat, 1).translate(q.x, q.y, q.z), o);
  }
  return add(b, mat, g, o);
}

/** a flat ribbon `w` wide along a smooth curve through points; its width lies across the curve, square to `up` there
 *  (a vector, or one for each point) */
export function ribbon(b, mat, pts, w, up = [0, 1, 0], o = {}) {
  const c = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), false, 'centripetal'), n = o.seg ?? clamp(Math.ceil(c.getLength() / (o.step ?? 0.015)), 4, 120), per = Array.isArray(up[0]);
  const P = [], uv = [], idx = [], t = new THREE.Vector3(), q = new THREE.Vector3(), u = new THREE.Vector3(), th = o.th ?? 0.0022;
  for (let i = 0; i <= n; i++) {
    const f = i / n, k = f * (pts.length - 1), a = Math.min(pts.length - 2, Math.floor(k)); c.getPoint(f, q); c.getTangent(f, t);
    if (per) u.set(...up[a]).lerp(new THREE.Vector3(...up[a + 1]), k - a); else u.set(...up);
    const s = t.clone().cross(u).normalize().multiplyScalar(w / 2), m = s.clone().cross(t).normalize().multiplyScalar(th / 2);
    for (const [sx, sm] of [[-1, 1], [1, 1], [1, -1], [-1, -1]]) { P.push(q.x + s.x * sx + m.x * sm, q.y + s.y * sx + m.y * sm, q.z + s.z * sx + m.z * sm); uv.push((sx + 1) / 2, f); }
  }
  for (let i = 0; i < n; i++) for (let j = 0; j < 4; j++) { const a = i * 4 + j, d = i * 4 + (j + 1) % 4; idx.push(a, d, a + 4, d, d + 4, a + 4); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  const f2 = g.toNonIndexed(); f2.computeVertexNormals(); g.dispose();
  return add(b, mat, f2, o);
}

/** a turned thing: a profile [[radius, height], …] spun about the upright through (x, y, z); o.sx/o.sz to squash it,
 *  o.arc [from, length] degrees for a part of a turn (a curved panel), o.rx/o.rz/o.ry to lay it down */
export function lathe(b, mat, prof, x, y, z, o = {}) {
  /* a solid turned from axis to axis, and a cap drawn from its middle down to its rim, show their outside whichever end the outline was begun from */
  const n = prof.length, from = prof[0][0] < 0.002, to = prof[n - 1][0] < 0.002; let a = from && !to ? prof[n - 1][1] - prof[0][1] : 0; if (from && to) for (let i = 1; i < n; i++) a += prof[i - 1][0] * prof[i][1] - prof[i][0] * prof[i - 1][1];
  if (a < 0) prof = prof.slice().reverse();
  const arc = o.arc ? [o.arc[0] * D, o.arc[1] * D] : [0, Math.PI * 2];
  const g = new THREE.LatheGeometry(prof.map(([r, h]) => new THREE.Vector2(Math.max(r, 1e-4), h)), o.seg ?? 24, arc[0], arc[1]);
  if (o.sx || o.sz) g.scale(o.sx ?? 1, 1, o.sz ?? 1);
  if (o.uv) planarUV(g, o.uv[0], o.uv[1], o.grain); else if (o.atlas) atlasUV(g, o.atlas);
  if (o.rx) g.rotateX(o.rx * D); if (o.rz) g.rotateZ(o.rz * D); if (o.ry) g.rotateY(-o.ry * D);
  g.translate(x, y, z);
  return add(b, mat, g, o);
}

/** the faces of a cut board that bend round smoothly made smooth to look at: at each corner the faces that meet there at less than `deg` share their light */
function rounded(g, deg = 32) {
  g.computeVertexNormals(); const p = g.attributes.position, n = g.attributes.normal, at = new Map(), lim = Math.cos(deg * D), key = i => `${Math.round(p.getX(i) * 2e4)},${Math.round(p.getY(i) * 2e4)},${Math.round(p.getZ(i) * 2e4)}`, F = [];
  for (let i = 0; i < p.count; i += 3) { const a = [p.getX(i + 1) - p.getX(i), p.getY(i + 1) - p.getY(i), p.getZ(i + 1) - p.getZ(i)], c = [p.getX(i + 2) - p.getX(i), p.getY(i + 2) - p.getY(i), p.getZ(i + 2) - p.getZ(i)], q = [a[1] * c[2] - a[2] * c[1], a[2] * c[0] - a[0] * c[2], a[0] * c[1] - a[1] * c[0]], l = Math.hypot(...q) || 1; F.push([q[0] / l, q[1] / l, q[2] / l, l]); for (let k = 0; k < 3; k++) { const s = key(i + k); (at.get(s) || at.set(s, []).get(s)).push(F.length - 1); } }
  for (let i = 0; i < p.count; i++) { const f = F[(i / 3) | 0]; let x = 0, y = 0, z = 0; for (const k of at.get(key(i))) { const q = F[k]; if (q[0] * f[0] + q[1] * f[1] + q[2] * f[2] > lim) { x += q[0] * q[3]; y += q[1] * q[3]; z += q[2] * q[3]; } } const l = Math.hypot(x, y, z) || 1; n.setXYZ(i, x / l, y / l, z / l); }
  return g;
}

/** a flat shape (points [x, z] seen from above, with holes) cut from a board from y0 to y1, its edges bevelled by
 *  o.bevel */
export function slab(b, mat, pts, y0, y1, o = {}) {
  const sh = new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x, -z)));
  for (const hole of o.holes || []) sh.holes.push(new THREE.Path(hole.map(([x, z]) => new THREE.Vector2(x, -z))));
  const bv = Math.min(o.bevel ?? 0, (y1 - y0) / 2 - 1e-4), t = y1 - y0;
  const g = new THREE.ExtrudeGeometry(sh, { depth: Math.max(1e-4, t - 2 * bv), bevelEnabled: bv > 0, bevelThickness: bv, bevelSize: bv, bevelOffset: -bv, bevelSegments: o.bseg ?? 3, curveSegments: o.curve ?? 24 });
  g.rotateX(-Math.PI / 2); g.translate(0, y0 + bv, 0); if (!g.index) rounded(g);
  if (o.uv) planarUV(g, o.uv[0], o.uv[1], o.grain);
  return add(b, mat, g, o);
}

/** an upright shape (points [a, y]) cut from a board: axis 'z' — its face looks along z, a along x, the board from
 *  z = c0 to c1; axis 'x' — its face looks along x, a along z, from x = c0 to c1; bevelled by o.bevel; o.lean: how far it moves along
 *  z for every metre up; o.round: its bevel smooth to look at, faces that meet at less than so many degrees sharing their light */
export function plate(b, mat, pts, axis, c0, c1, o = {}) {
  const sh = new THREE.Shape(pts.map(([a, y]) => new THREE.Vector2(a, y)));
  for (const hole of o.holes || []) sh.holes.push(new THREE.Path(hole.map(([a, y]) => new THREE.Vector2(a, y))));
  const bv = Math.min(o.bevel ?? 0, (c1 - c0) / 2 - 1e-4);
  const g = new THREE.ExtrudeGeometry(sh, { depth: Math.max(1e-4, c1 - c0 - 2 * bv), bevelEnabled: bv > 0, bevelThickness: bv, bevelSize: bv, bevelOffset: -bv, bevelSegments: o.bseg ?? 2, curveSegments: o.curve ?? 16 });
  if (axis === 'x') { g.translate(0, 0, -c1 + bv); g.rotateY(-Math.PI / 2); } else g.translate(0, 0, c0 + bv);
  if (o.lean) { const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) + o.lean * p.getY(i)); }
  if (o.round) rounded(g, o.round); if (o.uv) planarUV(g, o.uv[0], o.uv[1], o.grain, o.uvOff);
  return add(b, mat, g, o);
}

/** a sheet of cloth as a surface: fn(s, t) → [x, y, z] for s, t in 0…1; nu × nv cells; UVs s·U, t·V (o.atlas to put
 *  them in a part of a picture); o.flip turns its face */
export function cloth(b, mat, fn, nu, nv, o = {}) {
  const pos = new Float32Array((nu + 1) * (nv + 1) * 3), uv = new Float32Array((nu + 1) * (nv + 1) * 2), idx = [];
  for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
    const k = j * (nu + 1) + i, p = fn(i / nu, j / nv);
    pos[k * 3] = p[0]; pos[k * 3 + 1] = p[1]; pos[k * 3 + 2] = p[2]; const q = o.uvAt ? o.uvAt(i / nu, j / nv) : null; uv[k * 2] = q ? q[0] : i / nu * (o.U ?? 1); uv[k * 2 + 1] = q ? q[1] : j / nv * (o.V ?? 1);
  }
  for (let j = 0; j < nv; j++) for (let i = 0; i < nu; i++) { const a = j * (nu + 1) + i, c = a + nu + 1; if (o.flip) idx.push(a, a + 1, c, a + 1, c + 1, c); else idx.push(a, c, a + 1, a + 1, c, c + 1); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); g.setIndex(idx);
  g.computeVertexNormals();
  if (o.atlas) atlasUV(g, o.atlas);
  if (o.ao) {                                                                            // darker down in its folds: how far a point lies under the ring round it
    const col = new Float32Array((nu + 1) * (nv + 1) * 3), up = o.aoUp ?? [0, 1, 0], ht = k => pos[k * 3] * up[0] + pos[k * 3 + 1] * up[1] + pos[k * 3 + 2] * up[2], R = o.aoR ?? 2;
    for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) {
      let s = 0, n = 0;
      for (let dj = -R; dj <= R; dj++) for (let di = -R; di <= R; di++) { if (!di && !dj) continue; let ii = i + di; const jj = j + dj; if (jj < 0 || jj > nv) continue; if (o.wrapU) ii = (ii + nu) % nu; else if (ii < 0 || ii > nu) continue; s += ht(jj * (nu + 1) + ii); n++; }
      const k = j * (nu + 1) + i, dent = n ? s / n - ht(k) : 0, v = Math.max(o.aoMin ?? 0.55, Math.min(1, 1 - dent * o.ao));
      col[k * 3] = col[k * 3 + 1] = col[k * 3 + 2] = v;
    }
    g.setAttribute('color', new THREE.BufferAttribute(col, 3));
  }
  return add(b, mat, g, o);
}

/** a flat rectangle w × h facing +z (o.back: both ways), turned by o.rx, o.rz, then o.ry degrees and set at (x, y, z);
 *  o.atlas its part of a picture */
export function card(b, mat, w, h, x, y, z, o = {}) {
  const g = new THREE.PlaneGeometry(w, h);
  if (o.atlas) atlasUV(g, o.atlas);
  return add(b, mat, put(g, x, y, z, o), { cast: false, ...o });
}

/** smooth noise in 2D, about -1…1 (a sum of a few turned waves: enough for creases and folds) */
export function waves(seed, n = 5) {
  const R = rng(seed), W = [];
  for (let i = 0; i < n; i++) { const a = R() * Math.PI * 2, f = 0.6 + R() * 2.4 * (i + 1) / n; W.push([Math.cos(a) * f, Math.sin(a) * f, R() * 6.28, 1 / (1 + i * 0.5)]); }
  const tot = W.reduce((s, w) => s + w[3], 0) * 0.62;
  return (x, y) => W.reduce((s, [a, c, ph, amp]) => s + Math.sin((x * a + y * c) * Math.PI * 2 + ph) * amp, 0) / tot;
}

/** gradient noise in 2D, about -1…1, smooth (Perlin's): for creases that wander instead of repeating */
export function perlin(seed) {
  const R = rng(seed), perm = [...Array(256).keys()], p = new Uint8Array(512), G = [];
  for (let i = 255; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [perm[i], perm[j]] = [perm[j], perm[i]]; }
  for (let i = 0; i < 512; i++) p[i] = perm[i & 255];
  for (let i = 0; i < 256; i++) { const a = R() * Math.PI * 2; G.push([Math.cos(a), Math.sin(a)]); }
  const fade = t => t * t * t * (t * (t * 6 - 15) + 10);
  return (x, y) => {
    const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi, X = xi & 255, Y = yi & 255;
    const dot = (ix, iy, dx, dy) => { const g = G[p[p[X + ix] + Y + iy]]; return g[0] * dx + g[1] * dy; };
    const u = fade(xf), v = fade(yf), a = dot(0, 0, xf, yf), b = dot(1, 0, xf - 1, yf), c = dot(0, 1, xf, yf - 1), d = dot(1, 1, xf - 1, yf - 1);
    return (a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v) * 1.41;
  };
}

/** a normal map from a height drawn on a canvas (white high, black low): its slopes, `k` steep. `h` when it is not square: then it
 *  repeats along x only; o.blur softens the height first (pixels) */
export function normalTex(w, drawHeight, k = 2, o = {}) {
  const h = o.h ?? w, wrap = o.h === undefined, c = document.createElement('canvas'); c.width = w; c.height = h;
  const g = c.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#808080'; g.fillRect(0, 0, w, h); drawHeight(g, w, h);
  const px = g.getImageData(0, 0, w, h).data; let H = new Float32Array(w * h), T = new Float32Array(w * h); for (let i = 0; i < w * h; i++) H[i] = px[i * 4] / 255;
  const yy = wrap ? y => (y + h) % h : y => Math.max(0, Math.min(h - 1, y)), r = o.blur ? Math.max(1, Math.round(o.blur)) : 0;
  for (let n = 0; n < (r ? 2 : 0); n++) {                                                  // (two running means each way: near enough a soft blur; done by hand, not every browser's canvas can)
    const d = 2 * r + 1;
    for (let y = 0; y < h; y++) { let s = 0; for (let x = -r; x <= r; x++) s += H[y * w + (x + w) % w]; for (let x = 0; x < w; x++) { T[y * w + x] = s / d; s += H[y * w + (x + r + 1) % w] - H[y * w + (x - r + w) % w]; } }
    for (let x = 0; x < w; x++) { let s = 0; for (let y = -r; y <= r; y++) s += T[yy(y) * w + x]; for (let y = 0; y < h; y++) { H[y * w + x] = s / d; s += T[yy(y + r + 1) * w + x] - T[yy(y - r) * w + x]; } }
  }
  const out = g.createImageData(w, h);
  for (let y = 0; y < h; y++) { const u = yy(y - 1) * w, d = yy(y + 1) * w, m = y * w; for (let x = 0; x < w; x++) {
    const dx = (H[m + (x + 1) % w] - H[m + (x + w - 1) % w]) * k, dy = (H[d + x] - H[u + x]) * k, L = Math.sqrt(dx * dx + dy * dy + 1), i = (m + x) * 4;
    out.data[i] = (-dx / L * 0.5 + 0.5) * 255; out.data[i + 1] = (dy / L * 0.5 + 0.5) * 255; out.data[i + 2] = (1 / L * 0.5 + 0.5) * 255; out.data[i + 3] = 255;
  } }
  return canvasTex(w, h, gg => gg.putImageData(out, 0, 0), { linear: true, ...o });
}

/** the soft dark under a thing standing on the floor (or along a wall's foot): a rectangle whose edges fade over
 *  `pad` metres, its corners round — nine pieces, so the fade keeps its width whatever the size. `mat` is a picture
 *  of a round fade; `band` [v0, v1] which row of it (rows of different strength); o.y the height; o.axis for a wall
 *  ('+x' … '-z': upright at o.at, x0…x1 along the wall, z0…z1 the heights) */
export function contact(b, mat, x0, z0, x1, z1, pad, band = [0, 1], o = {}) {
  const xs = [x0 - pad, x0 + pad, x1 - pad, x1 + pad], zs = [z0 - pad, z0 + pad, z1 - pad, z1 + pad];
  if (x1 - x0 < 2 * pad) { xs[1] = xs[2] = (x0 + x1) / 2; }
  if (z1 - z0 < 2 * pad) { zs[1] = zs[2] = (z0 + z1) / 2; }
  const us = [0, 0.5, 0.5, 1], vm = (band[0] + band[1]) / 2, vs = [band[0], vm, vm, band[1]];
  const pos = [], uv = [], idx = [], y = o.y ?? 0.003, nrm = [];
  for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) {
    const a = xs[i], c = zs[j], d = o.d ?? 0.003;
    if (!o.axis) { pos.push(a, y, c); nrm.push(0, 1, 0); }
    else if (o.axis === '+x') { pos.push(o.at + d, c, a); nrm.push(1, 0, 0); } else if (o.axis === '-x') { pos.push(o.at - d, c, a); nrm.push(-1, 0, 0); }
    else if (o.axis === '+z') { pos.push(a, c, o.at + d); nrm.push(0, 0, 1); } else { pos.push(a, c, o.at - d); nrm.push(0, 0, -1); }
    uv.push(us[i], vs[j]);
  }
  for (let j = 0; j < 3; j++) for (let i = 0; i < 3; i++) { const a = j * 4 + i; idx.push(a, a + 4, a + 1, a + 1, a + 4, a + 5); }
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nrm, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
  return b.geo(mat, g, { cast: false, recv: false });
}
