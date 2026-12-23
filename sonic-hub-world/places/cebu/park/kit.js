/* The tools IT Park is built with: the engine's Builder (boxes, cylinders, quads laid down in turned frames, merged by
   material) with what a park needs besides:
     · colours painted on the vertices, so that a hundred plain things are one mesh (`paint`);
     · solids that stand at any angle (the park runs 27° off the map's axes), floors at any height, stairs, and the
       pieces of ground a walker may enter under a building's outline (`solid`, `floor`, `open`);
     · letters cut out of a font and given thickness (`letters`); signs, posters and labels from one sheet (`Sheet`);
     · the same thing set down many times (`swarm`). */
import * as THREE from 'three';
import { Builder } from '../../../engine/kit.js';
import { P, mk } from './mat.js';

const D = Math.PI / 180, _c = new THREE.Color(), _p = new THREE.Vector3();
const plains = new Map();
/** a plain colour: sheen 'matt' | 'satin' | 'gloss' | 'metal' | 'leaf' (two-sided) | 'cloth' (two-sided) */
export function paint(c, sheen = 'matt') {
  const k = c + sheen; let m = plains.get(k);
  if (!m) { _c.set(c); plains.set(k, m = { isPlain: true, rgb: [_c.r, _c.g, _c.b], uuid: 'park ' + sheen, userData: {}, get mat() { return P[sheen](); } }); }
  return m;
}
/** the same colour, a little lighter or darker (f: 1 as it is) */
export function tone(c, f, sheen = 'matt') { _c.set(c).multiplyScalar(f); return paint('#' + _c.getHexString(), sheen); }

/** what a site tells the walker: solids at any angle (engine/world/solids.js), floors, and more ground to walk on */
export function makeWalk() {
  const turned = [], floors = [], area = [];
  return { turned, floors, area,
    /** the height underfoot at (x, z) for one whose feet are at y: the highest floor he can step on to, else `base` */
    floorAt(x, z, y, base) {
      let best = base;
      for (const f of floors) {                                                                        // (deep: below the ground, for one who has gone down to it)
        const dx = x - f.x, dz = z - f.z; if (dx * dx + dz * dz > f.r2) continue; const u = dx * f.c + dz * f.s, v = -dx * f.s + dz * f.c; if (u < f.x0 || u > f.x1 || v < f.z0 || v > f.z1) continue;
        const h = f.y0 + (f.y1 - f.y0) * (f.along === 'z' ? (v - f.z0) / (f.z1 - f.z0) : (u - f.x0) / (f.x1 - f.x0)); if (f.deep) { if (y != null && Math.abs(y - h) < 0.9) return h; continue; } if (f.under ? true : h > best && (y == null || h <= y + 0.55)) best = h;
        if (f.under) return h;
      }
      return best;
    } };
}

export class Park extends Builder {
  constructor(walk) { super(null); this.walk = walk; this.lampList = []; this.dayShare = 1; this.marks = []; }
  /** darkens the ground a thing stands on: hw × hd half its size in the current frame, k how dark, y the ground's height there */
  contact(x, z, hw, hd, k = 0.5, y = 0, ry = 0) { _p.set(x, y, z).applyMatrix4(this.m); const [c, s] = this.way(), a = Math.atan2(s, c) + ry * D; this.marks.push([_p.x, _p.y, _p.z, a, hw, hd, k]); return this; }
  geo(mat, g, o = {}) { if (this.casts != null && (o.cast !== false) !== this.casts) o = { ...o, cast: this.casts }; if (!mat.isPlain && mat.vertexColors && !g.attributes.color) tint(g, o.tint); return super.geo(mat, g, o); }
  /** works in a frame at (x, y, z) whose x runs `deg` degrees clockwise (seen from above) from east */
  frame(x, z, deg, fn, y = 0) { this.push(x, y, z, deg); fn(this); this.pop(); return this; }
  way() { const e = this.m.elements, l = Math.hypot(e[0], e[2]) || 1; return [e[0] / l, e[2] / l]; }
  /** a box nobody walks through, in the current frame (kept at its own angle) */
  solid(x0, y0, z0, x1, y1, z1, kind = 11) {
    if (this.noSolid || !this.walk) return this; const [c, s] = this.way(); _p.set((x0 + x1) / 2, 0, (z0 + z1) / 2).applyMatrix4(this.m);
    this.walk.turned.push([kind, _p.x, _p.z, c, s, Math.abs(x1 - x0) / 2, Math.abs(z1 - z0) / 2, 0, y0 + _p.y, y1 + _p.y]); return this;
  }
  /** a round one */
  post(x, z, r, y0 = 0, y1 = 3, kind = 11) { if (this.walk) { _p.set(x, 0, z).applyMatrix4(this.m); this.walk.turned.push([kind, _p.x, _p.z, 1, 0, 0, 0, r, y0 + _p.y, y1 + _p.y]); } return this; }
  /** a floor at a height, or a ramp from y0 to y1 along x (or `along` 'z') */
  floor(x0, z0, x1, z1, y0, y1 = y0, o = {}) {
    if (!this.walk) return this; const [c, s] = this.way(); _p.set(0, 0, 0).applyMatrix4(this.m); const ox = _p.x, oz = _p.z, cy = _p.y, mx = (x0 + x1) / 2, mz = (z0 + z1) / 2;
    this.walk.floors.push({ x: ox + mx * c - mz * s, z: oz + mx * s + mz * c, c, s, x0: x0 - mx, x1: x1 - mx, z0: z0 - mz, z1: z1 - mz, y0: y0 + cy, y1: y1 + cy, along: o.along || 'x', under: !!o.under, deep: !!o.deep, r2: (Math.hypot(x1 - x0, z1 - z0) / 2 + 0.1) ** 2 }); return this;
  }
  /** ground he may walk on that the map counts as a building's */
  open(x0, z0, x1, z1) {
    if (!this.walk) return this; const pts = [[x0, z0], [x1, z0], [x1, z1], [x0, z1]].map(([x, z]) => { _p.set(x, 0, z).applyMatrix4(this.m); return [_p.x, _p.z]; }), xs = pts.map(p => p[0]), zs = pts.map(p => p[1]);
    this.walk.area.push({ rings: [pts.flat()], box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }); return this;
  }
  /** a lamp for the evening's light (data/light): where, colour, how strong (candela or so), which way it is shaded (0 all round, 1 down only), whether it burns by day too (a shop's: 1; out of doors: 0; left out: as its part has it) */
  lamp(x, y, z, c, k, down = 0, day = this.dayShare) { _p.set(x, y, z).applyMatrix4(this.m); _c.set(c); this.lampList.push([_p.x, _p.y, _p.z, _c.r * k, _c.g * k, _c.b * k, down, day]); return this; }

  /* ── shapes ── */
  /** a box with its edges rounded (r) or cut (a frame, a sofa, a counter) */
  rounded(mat, x0, y0, z0, x1, y1, z1, r = 0.02, seg = 2, o = {}) {
    if (x1 < x0) [x0, x1] = [x1, x0]; if (z1 < z0) [z0, z1] = [z1, z0]; const w = x1 - x0, h = y1 - y0, d = z1 - z0; r = Math.min(r, w / 2 - 1e-4, h / 2 - 1e-4, d / 2 - 1e-4);
    const g = new THREE.BoxGeometry(1, 1, 1, 2 * seg + 1, 2 * seg + 1, 2 * seg + 1), p = g.attributes.position, n = g.attributes.normal, H = [w / 2, h / 2, d / 2];
    const cut = Array.from({ length: seg + 1 }, (_, i) => Math.tan(i / seg * Math.PI / 4)), at = [...Array.from({ length: seg + 1 }, (_, i) => [-1, cut[seg - i]]), ...Array.from({ length: seg + 1 }, (_, i) => [1, cut[i]])];   // where the k-th line of points lies: the side, and how far into the round
    for (let i = 0; i < p.count; i++) {
      const v = [0, 1, 2].map(k => { const q = at[Math.round((p.getComponent(i, k) + 0.5) * (2 * seg + 1))]; return q[0] * q[1]; }), L = Math.hypot(...v) || 1;
      for (let k = 0; k < 3; k++) { const s = Math.sign(v[k]) || at[Math.round((p.getComponent(i, k) + 0.5) * (2 * seg + 1))][0]; p.setComponent(i, k, s * (H[k] - r) + v[k] / L * r); n.setComponent(i, k, v[k] / L); }
    }
    if (o.uv) { const uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { const a = [Math.abs(n.getX(i)), Math.abs(n.getY(i)), Math.abs(n.getZ(i))], u = a[0] >= a[1] && a[0] >= a[2] ? [p.getZ(i), p.getY(i)] : a[1] >= a[2] ? [p.getX(i), p.getZ(i)] : [p.getX(i), p.getY(i)]; uv.setXY(i, u[0] / o.uv[0], u[1] / o.uv[1]); } }
    g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); if (o.solid) this.solid(x0, y0, z0, x1, y1, z1); return this.geo(mat, g, o);
  }
  /** a flat shape by its outline [[x, z], …] (its holes too), from y0 up to y1; open below; uv in metres a repeat */
  slab(mat, pts, y0, y1, o = {}) {
    const flip = pts.reduce((s, p, i) => { const q = pts[(i + 1) % pts.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) < 0, ring = flip ? pts.slice().reverse() : pts, holes = o.holes || [];
    const V = p => new THREE.Vector2(p[0], p[1]), tris = THREE.ShapeUtils.triangulateShape(ring.map(V), holes.map(h => h.map(V))), all = [...ring, ...holes.flat()], pos = [], nor = [], uv = [], idx = [], [tu, tv] = o.uv || [1, 1];
    if (!o.noTop) { for (const p of all) { pos.push(p[0], y1, p[1]); nor.push(0, 1, 0); uv.push(p[0] / tu, p[1] / tv); } for (const [a, b, c] of tris) { const A = all[a], B = all[b], C = all[c], cr = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]); if (cr > 0) idx.push(a, c, b); else idx.push(a, b, c); } }
    if (o.bottom) { const s = pos.length / 3; for (const p of all) { pos.push(p[0], y0, p[1]); nor.push(0, -1, 0); uv.push(p[0] / tu, p[1] / tv); } for (const [a, b, c] of tris) { const A = all[a], B = all[b], C = all[c], cr = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]); if (cr > 0) idx.push(s + a, s + b, s + c); else idx.push(s + a, s + c, s + b); } }
    if (y1 - y0 > 1e-4) for (const [r, out] of [[ring, 1], ...holes.map(h => [h.reduce((s, p, i) => { const q = h[(i + 1) % h.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) > 0 ? h.slice().reverse() : h, 1])]) {
      let run = 0; for (let i = 0; i < r.length; i++) {
        const a = r[i], b = r[(i + 1) % r.length], L = Math.hypot(b[0] - a[0], b[1] - a[1]); if (L < 1e-4) continue; const nx = (b[1] - a[1]) / L * out, nz = -(b[0] - a[0]) / L * out, s = pos.length / 3;
        for (const [q, y, u] of [[a, y0, run], [b, y0, run + L], [b, y1, run + L], [a, y1, run]]) { pos.push(q[0], y, q[1]); nor.push(nx, 0, nz); uv.push(u / tu, y / tv); } idx.push(s, s + 2, s + 1, s, s + 3, s + 2); run += L;
      }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); return this.geo(mat, g, o);
  }
  /** any flat face by its corners in order round it (3 or more), seen from the side they run anticlockwise on; uv: [[u, v], …] or metres a repeat [tu, tv] along (corner 0 → 1) and across */
  face(mat, pts, o = {}) {
    const a = new THREE.Vector3(...pts[0]), b = new THREE.Vector3(...pts[1]), c = new THREE.Vector3(...pts[pts.length - 1]), ux = b.clone().sub(a).normalize(), n = new THREE.Vector3().crossVectors(ux, c.clone().sub(a)).normalize(), vy = new THREE.Vector3().crossVectors(n, ux);
    const f = pts.map(p => { const d = new THREE.Vector3(...p).sub(a); return [d.dot(ux), d.dot(vy)]; }), rows = [f, ...(o.holes || []).map(h => h.map(p => { const d = new THREE.Vector3(...p).sub(a); return [d.dot(ux), d.dot(vy)]; }))], all = rows.flat(), P3 = [...pts, ...(o.holes || []).flat()];
    const tris = THREE.ShapeUtils.triangulateShape(rows[0].map(p => new THREE.Vector2(...p)), rows.slice(1).map(h => h.map(p => new THREE.Vector2(...p)))), g = new THREE.BufferGeometry(), t = o.uv || [1, 1];
    g.setAttribute('position', new THREE.Float32BufferAttribute(P3.flat(), 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(P3.flatMap(() => [n.x, n.y, n.z]), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(Array.isArray(t[0]) ? t.flat() : all.flatMap(p => [p[0] / t[0], p[1] / t[1]]), 2));
    g.setIndex(tris.flatMap(([i, j, k]) => { const A = all[i], B = all[j], C = all[k]; return (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0]) > 0 ? [i, j, k] : [i, k, j]; }));
    return this.geo(mat, g, o);
  }
  /** an upright wall in the plane z, facing −z, x0 … x1 and y0 … y1, with holes [[x0, y0, x1, y1], …] whose sides (o.deep into the wall) wear o.reveal; uv metres a repeat */
  wall(mat, x0, x1, y0, y1, z, holes = [], o = {}) {
    const ring = [[x1, y0, z], [x0, y0, z], [x0, y1, z], [x1, y1, z]], hs = holes.map(([a, c, d, e]) => [[a, c, z], [d, c, z], [d, e, z], [a, e, z]]); this.face(mat, ring, { ...o, holes: hs });
    const d = o.deep || 0, m = o.reveal || mat; if (d) for (const [a, c, e, f] of holes) { this.face(m, [[e, c, z], [a, c, z], [a, c, z + d], [e, c, z + d]], {}); this.face(m, [[e, f, z + d], [a, f, z + d], [a, f, z], [e, f, z]], {}); this.face(m, [[a, c, z], [a, f, z], [a, f, z + d], [a, c, z + d]], {}); this.face(m, [[e, c, z + d], [e, f, z + d], [e, f, z], [e, c, z]], {}); }
    return this;
  }
  /** a window's leaves in the plane z, facing −z: nx × ny panes in frames `t` wide; each pane a shade of its own; o: glass (a colour for the mirror, or a material), frame, R (chances), lit: [share, material] panes that shine in the evening */
  panes(x0, x1, y0, y1, z, nx, ny, o = {}) {
    const t = o.t ?? 0.06, dp = o.dp ?? 0.08, f = o.frame || paint('#2a2e31', 'satin'), R = o.R || (() => 0.5), w = (x1 - x0) / nx, h = (y1 - y0) / ny, gm = o.glass && o.glass.isMaterial ? o.glass : null;
    for (let i = 0; i <= nx; i++) { const x = x0 + i * w, a = i === 0 ? 0 : i === nx ? -t : -t / 2; this.box(f, x + a, y0, z - dp / 2, x + a + t, y1, z + dp / 2, { cast: false }); }
    for (let j = 0; j <= ny; j++) { const y = y0 + j * h, a = j === 0 ? 0 : j === ny ? -t : -t / 2; this.box(f, x0, y + a, z - dp / 2 + 0.004, x1, y + a + t, z + dp / 2 - 0.004, { cast: false }); }
    if (gm) this.quad(gm, '-z', (x0 + x1) / 2, (y0 + y1) / 2, z, x1 - x0, y1 - y0, { cast: false });
    else for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) {
      const q = R(), lit = o.lit && q < o.lit[0]; if (lit) this.quad(o.lit[1], '-z', x0 + (i + 0.5) * w, y0 + (j + 0.5) * h, z + 0.004, w - 0.01, h - 0.01, { cast: false });
      else this.quad(tone(o.glass || '#5f7482', 1 + (o.vary ?? 0.22) * (2 * R() - 1), 'mirror'), '-z', x0 + (i + 0.5) * w, y0 + (j + 0.5) * h, z, w, h, { cast: false });
    }
    return this;
  }
  /** a round bar along a path of points; r a number or a function of 0…1 */
  tube(mat, pts, r, o = {}) {
    const n = o.seg ?? 7, m = pts.length, R = typeof r === 'function' ? r : () => r, pos = [], nor = [], uv = [], idx = [], T = new THREE.Vector3(), S = new THREE.Vector3(0, 0, 0), B = new THREE.Vector3(), q = pts.map(p => new THREE.Vector3(...p));
    for (let i = 0; i < m; i++) {
      T.copy(q[Math.min(m - 1, i + 1)]).sub(q[Math.max(0, i - 1)]).normalize(); if (i === 0) S.crossVectors(Math.abs(T.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0), T).normalize(); else S.addScaledVector(T, -S.dot(T)).normalize(); B.crossVectors(T, S); const w = R(i / (m - 1));
      for (let k = 0; k <= n; k++) { const a = k / n * 6.28318531, c = Math.cos(a), s = Math.sin(a), nx = S.x * c + B.x * s, ny = S.y * c + B.y * s, nz = S.z * c + B.z * s; pos.push(q[i].x + nx * w, q[i].y + ny * w, q[i].z + nz * w); nor.push(nx, ny, nz); uv.push(k / n * (o.uv ? o.uv[0] : 1), i / (m - 1) * (o.uv ? o.uv[1] : 1)); }
      if (i) for (let k = 0; k < n; k++) { const a = (i - 1) * (n + 1) + k, b = a + n + 1; idx.push(a, a + 1, b, a + 1, b + 1, b); }
    }
    if (o.caps !== false) for (const [i, d] of [[0, -1], [m - 1, 1]]) { const c = pos.length / 3; T.copy(q[Math.min(m - 1, i + 1)]).sub(q[Math.max(0, i - 1)]).normalize().multiplyScalar(d); pos.push(q[i].x, q[i].y, q[i].z); nor.push(T.x, T.y, T.z); uv.push(0.5, 0.5); const s = pos.length / 3; for (let k = 0; k <= n; k++) { const a = (i * (n + 1) + k) * 3; pos.push(pos[a], pos[a + 1], pos[a + 2]); nor.push(T.x, T.y, T.z); uv.push(0.5, 0.5); } for (let k = 0; k < n; k++) d > 0 ? idx.push(c, s + k, s + k + 1) : idx.push(c, s + k + 1, s + k); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(idx); return this.geo(mat, g, o);
  }
  /** a turned thing: profile [[r, y], …] from its foot up, standing at (x, y, z) */
  lathe(mat, prof, x, y, z, o = {}) { const g = new THREE.LatheGeometry(prof.map(p => new THREE.Vector2(Math.max(1e-4, p[0]), p[1])), o.seg ?? 16); if (o.rx) g.rotateX(o.rx * D); if (o.rz) g.rotateZ(o.rz * D); g.translate(x, y, z); return this.geo(mat, g, o); }
  /** a low wall along x from 0 to L in the plane z, 20 cm thick, its top `h` over a line that climbs from y0 to y1 */
  slabWall(mat, z, L, y0, y1, h = 0.45) { const g = new THREE.BoxGeometry(L, 1, 0.2, Math.max(1, Math.round(L)), 1, 1), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { const x = p.getX(i) + L / 2, y = y0 + (y1 - y0) * x / L + (p.getY(i) > 0 ? h : -0.8); p.setXYZ(i, x, y, p.getZ(i) + z); uv.setXY(i, x / 2, y / 2); } g.computeVertexNormals(); return this.geo(mat, g); }
  /** a ready geometry set down at (x, y, z), turned ry, made s times as large */
  put(mat, g, x = 0, y = 0, z = 0, ry = 0, s = 1, o = {}) { const q = g.clone(); if (s !== 1) q.scale(s, s, s); if (ry) q.rotateY(-ry * D); q.translate(x, y, z); return this.geo(mat, q, o); }
  /** a sign off the sheet: r what Sheet.add gave, w × h metres (h by the picture when left out), its middle at (x, y, z), turned ry (0: it looks along −z) */
  sign(sheet, r, x, y, z, w, h = 0, ry = 0, o = {}) {
    const g = new THREE.PlaneGeometry(w, h || w * r.h / r.w), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, r.u0 + (r.u1 - r.u0) * uv.getX(i), r.v0 + (r.v1 - r.v0) * uv.getY(i)); if (o.rx) g.rotateX(o.rx * D); g.rotateY(Math.PI - ry * D); g.translate(x, y, z); return this.geo(o.lit ? sheet.litMat : sheet.mat, g, { cast: false, ...o });
  }
  /** words in thick letters, their middle at (x, y foot, z), h tall, turned ry (0: they look along −z) */
  words(mat, text, x, y, z, h, depth, ry = 0, o = {}) { const g = letters(text, o).clone(); const k = h, sx = o.width ? o.width / g.userData.w : k; g.scale(sx, k, depth); g.rotateY(Math.PI - ry * D); g.translate(x, y, z); return this.geo(mat, g, o); }
}
/** a colour on every vertex of a geometry whose material mixes one in (the ground's lighter and darker spots) */
export function tint(g, f) { const p = g.attributes.position, a = new Float32Array(p.count * 3); for (let i = 0; i < p.count; i++) { const v = typeof f === 'function' ? f(p.getX(i), p.getY(i), p.getZ(i)) : f ?? 1; if (Array.isArray(v)) a.set(v, i * 3); else a.fill(v, i * 3, i * 3 + 3); } g.setAttribute('color', new THREE.BufferAttribute(a, 3)); return g; }

/* ── letters with thickness: the outline of what the browser's own font draws, followed round and cut out ── */
const cut = new Map();
/** o: font (CSS weight and family), gap (letter spacing, a share of the height) → a geometry 1 high (capitals), `depth` 1, its middle at x 0, its foot at y 0, its face at z .5 */
export function letters(text, o = {}) {
  const font = o.font || '900 {} Arial, Helvetica, sans-serif', key = text + '|' + font + '|' + (o.gap || 0); if (cut.has(key)) return cut.get(key);
  const H = 96, c = document.createElement('canvas'), g = c.getContext('2d', { willReadFrequently: true }), css = font.replace('{}', H + 'px'); g.font = css; const cap = g.measureText('H').actualBoundingBoxAscent || H * 0.72;
  const shapes = []; let pen = 0;
  for (const ch of text) {
    g.font = css; const w = g.measureText(ch).width; if (ch.trim()) {
      const W = Math.ceil(w) + 24, Hh = Math.ceil(H * 1.5); c.width = W; c.height = Hh; g.font = css; g.fillStyle = '#fff'; g.fillText(ch, 12, H * 1.12); const d = g.getImageData(0, 0, W, Hh).data, a = (x, y) => (x < 0 || y < 0 || x >= W || y >= Hh ? 0 : d[(y * W + x) * 4 + 3] / 255);
      const loops = contour(a, W, Hh).map(l => simplify(l, 0.42)).filter(l => l.length > 2).map(l => l.map(([x, y]) => [(pen + x - 12) / cap, (H * 1.12 - y) / cap])), area = l => l.reduce((s, p, i) => { const q = l[(i + 1) % l.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0) / 2;
      const outer = loops.filter(l => area(l) > 0), inner = loops.filter(l => area(l) < 0), inside = (p, l) => { let r = false; for (let i = 0, j = l.length - 1; i < l.length; j = i++) if ((l[i][1] > p[1]) !== (l[j][1] > p[1]) && p[0] < (l[j][0] - l[i][0]) * (p[1] - l[i][1]) / (l[j][1] - l[i][1]) + l[i][0]) r = !r; return r; };
      for (const l of outer) { const s = new THREE.Shape(l.map(p => new THREE.Vector2(...p))); for (const h of inner) if (inside(h[0], l)) s.holes.push(new THREE.Path(h.map(p => new THREE.Vector2(...p)))); shapes.push(s); }
    }
    pen += w + (o.gap || 0) * cap;
  }
  const geo = new THREE.ExtrudeGeometry(shapes, { depth: 1, bevelEnabled: false, curveSegments: 1 }); geo.computeBoundingBox(); const b = geo.boundingBox; geo.translate(-(b.min.x + b.max.x) / 2, 0, -0.5); geo.userData.w = b.max.x - b.min.x;
  const i = geo.index; if (!i) { const n = geo.attributes.position.count; geo.setIndex([...Array(n).keys()]); } cut.set(key, geo); return geo;
}
/** the lines where a picture's cover crosses one half (marching squares), as closed loops; what is covered lies to their left */
function contour(a, W, H) {
  const seg = new Map(), key = p => (Math.round(p[0] * 512)) * 1048576 + Math.round(p[1] * 512), put = (p, q) => { const k = key(p); if (!seg.has(k)) seg.set(k, []); seg.get(k).push([p, q]); };
  for (let y = -1; y < H; y++) for (let x = -1; x < W; x++) {
    const v = [a(x, y), a(x + 1, y), a(x + 1, y + 1), a(x, y + 1)], c = v.reduce((s, t, i) => s | (t > 0.5 ? 1 << i : 0), 0); if (c === 0 || c === 15) continue;
    const L = (p, q) => (0.5 - p) / (q - p || 1e-6), T = () => [x + L(v[0], v[1]), y], R = () => [x + 1, y + L(v[1], v[2])], B = () => [x + L(v[3], v[2]), y + 1], F = () => [x, y + L(v[0], v[3])];
    const E = { 1: [[F, T]], 2: [[T, R]], 3: [[F, R]], 4: [[R, B]], 5: [[F, T], [R, B]], 6: [[T, B]], 7: [[F, B]], 8: [[B, F]], 9: [[B, T]], 10: [[T, R], [B, F]], 11: [[B, R]], 12: [[R, F]], 13: [[R, T]], 14: [[T, F]] }[c];
    for (const [p, q] of E) put(p(), q());
  }
  const out = []; for (const [k0, list] of seg) while (list.length) { const loop = []; let [p, q] = list.pop(); loop.push(p); let g = 0; while (key(q) !== k0 && g++ < 20000) { loop.push(q); const n = seg.get(key(q)); if (!n || !n.length) break; [p, q] = n.pop(); } out.push(loop); }
  return out;
}
function simplify(l, tol) {
  const keep = new Uint8Array(l.length); let far = 0, fd = -1; for (let i = 1; i < l.length; i++) { const d = Math.hypot(l[i][0] - l[0][0], l[i][1] - l[0][1]); if (d > fd) { fd = d; far = i; } } keep[0] = keep[far] = 1;
  const go = (a, b) => { const P0 = l[a], P1 = l[b % l.length], dx = P1[0] - P0[0], dy = P1[1] - P0[1], L = Math.hypot(dx, dy) || 1e-9; let m = 0, k = -1; for (let i = a + 1; i < b; i++) { const d = Math.abs((l[i][0] - P0[0]) * dy - (l[i][1] - P0[1]) * dx) / L; if (d > m) { m = d; k = i; } } if (m > tol) { keep[k] = 1; go(a, k); go(k, b); } };
  go(0, far); go(far, l.length); return l.filter((_, i) => keep[i]);
}

/* ── the sheet: every board, poster, label and notice of a part of the park on one picture ── */
export class Sheet {
  constructor(name, size = 2048) { this.name = name; this.size = size; this.c = document.createElement('canvas'); this.c.width = this.c.height = size; this.g = this.c.getContext('2d'); this.x = 2; this.y = 2; this.row = 0; this.known = new Map(); this.g.fillStyle = '#808080'; this.g.fillRect(0, 0, size, size); }
  /** draws a picture w × h pixels by draw(g, w, h) → where it lies ({ u0, v0, u1, v1, w, h }); the same key is drawn once */
  add(key, w, h, draw) {
    if (this.known.has(key)) return this.known.get(key); const S = this.size; if (this.x + w + 4 > S) { this.x = 2; this.y += this.row + 6; this.row = 0; } if (this.y + h + 4 > S) { console.error('sheet ' + this.name + ' is full: ' + key); this.y = 2; }
    const { g, x, y } = this; g.save(); g.beginPath(); g.rect(x - 1, y - 1, w + 2, h + 2); g.clip(); g.translate(x, y); draw(g, w, h); g.restore(); this.x += w + 6; this.row = Math.max(this.row, h); if (this.t) this.t.needsUpdate = true;
    const r = { u0: (x + 0.5) / S, u1: (x + w - 0.5) / S, v0: 1 - (y + h - 0.5) / S, v1: 1 - (y + 0.5) / S, w, h }; this.known.set(key, r); return r;
  }
  /** a plain board of words: lines [[text, size, colour, weight, y share], …] on a ground */
  board(key, w, h, bg, lines, o = {}) {
    return this.add(key, w, h, (g, W, H) => { g.fillStyle = bg; g.fillRect(-1, -1, W + 2, H + 2); if (o.edge) { g.strokeStyle = o.edge; g.lineWidth = o.ew || 4; g.strokeRect(3, 3, W - 6, H - 6); } g.textAlign = o.align || 'center'; g.textBaseline = 'middle';
      lines.forEach(([t, s, c, wt = 'bold', y = 0.5], i) => { g.font = `${wt} ${s}px ${o.family || 'Arial, Helvetica, sans-serif'}`; g.fillStyle = c; g.fillText(t, o.align === 'left' ? W * 0.05 : W / 2, y * H, W * 0.92); }); if (o.more) o.more(g, W, H); });
  }
  get tex() { if (!this.t) { const t = this.t = new THREE.CanvasTexture(this.c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; } return this.t; }
  get mat() { return mk('sheet ' + this.name, () => new THREE.MeshStandardMaterial({ map: this.tex, roughness: 0.6 })); }
  get litMat() { return this.lm || (this.lm = mk('sheet lit ' + this.name, () => { const m = new THREE.MeshStandardMaterial({ map: this.tex, emissiveMap: this.tex, emissive: '#ffffff', emissiveIntensity: 0.35, roughness: 0.6 }); m.userData.noCast = true; m.userData.sheetLit = true; return m; })); }
}

/* ── the same thing many times ── */
/** at: [[x, y, z, ry, s, colour?], …] in the map's metres; the parts of a thing (one geometry a material) each an instanced mesh; o.stand: [half width, half depth, how dark] of the shade it stands in, o.ground: (x, z) → the ground's height where that is not level */
export function swarm(parent, parts, at, name = '', o = {}) {
  const M4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), e = new THREE.Vector3(), v = new THREE.Vector3(), out = []; if (!at.length) return out;
  for (const { geo, mat, cast = true, coloured = false } of parts) {
    const m = new THREE.InstancedMesh(geo, mat, at.length); m.name = name; m.castShadow = cast && !mat.userData.noCast; m.receiveShadow = true;
    at.forEach(([x, y, z, ry = 0, s = 1, c], i) => { q.setFromAxisAngle(up, -ry * D); Array.isArray(s) ? v.set(...s) : v.setScalar(s); M4.compose(e.set(x, y, z), q, v); m.setMatrixAt(i, M4); if (coloured) m.setColorAt(i, _c.set(c || '#ffffff')); });
    m.computeBoundingSphere(); m.computeBoundingBox(); m.matrixAutoUpdate = false; if (o.order) m.renderOrder = o.order; parent.add(m); out.push(m);
  }
  if (o.stand) { const l = parent.userData.marks || (parent.userData.marks = []); for (const [x, y, z, ry = 0, s = 1] of at) { const q = Array.isArray(s) ? s : [s, s, s]; l.push([x, y, z, ry * D, o.stand[0] * q[0], o.stand[1] * q[2], o.stand[2], o.ground]); } }
  return out;
}
/** the shade under what stands on the ground, all of a part's in one mesh: soft-edged dark patches laid a hair over the ground */
export function shades(marks) {
  const n = marks.length, pos = new Float32Array(n * 12), uv = new Float32Array(n * 8), col = new Float32Array(n * 16), idx = []; marks.forEach(([x, y, z, a, hw, hd, k, g], i) => { const c = Math.cos(a), s = Math.sin(a), w = hw * 1.5 + 0.05, d = hd * 1.5 + 0.05; [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(([u, v], j) => { const X = x + c * u * w - s * v * d, Z = z + s * u * w + c * v * d; pos.set([X, (g ? y + g(X, Z) - g(x, z) : y) + 0.007, Z], (i * 4 + j) * 3); uv.set([(u + 1) / 2, (v + 1) / 2], (i * 4 + j) * 2); col.set([0, 0, 0, k], (i * 4 + j) * 4); }); idx.push(i * 4, i * 4 + 2, i * 4 + 1, i * 4, i * 4 + 3, i * 4 + 2); });
  const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.BufferAttribute(pos, 3)); q.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); q.setAttribute('color', new THREE.BufferAttribute(col, 4)); q.setIndex(idx); const m = new THREE.Mesh(q, P.shade()); m.name = 'shade'; m.renderOrder = 1; m.matrixAutoUpdate = false; return m;
}
/** builds a thing on its own (at the origin) → its parts, for `swarm` and for setting down with others: fn(b) */
export function thing(fn) {
  const b = new Park(null), g = new THREE.Group(); fn(b); const ms = b.build(g); return ms.map(m => ({ geo: m.geometry, mat: m.material, cast: m.castShadow }));
}
/** a whole number's worth of steps from a to b, about `step` apart */
export const spread = (a, b, step) => { const n = Math.max(1, Math.round((b - a) / step)); return Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n); };
