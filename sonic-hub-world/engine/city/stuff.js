/* What is built by hand in a quarter: walls, roofs, rails, benches, trains, written down in metres and put together here into a few
   large meshes that all wear one sheet of pictures (data/khu/stuff.py) and stand in the city's own light (city.js: four numbers a corner).

     const S = await stuff(C, base)           once a page: the sheet
     const p = S.pile()                       a heap of faces one adds to:
       p.at(x, z, ax, az, y)                  where, and which way its front runs: from here on a goes along (ax, az), b up from the street + y, d out toward whoever stands before it
       p.in(a, b, d, turn) … p.out()          a place within that place
       p.wear('aged', '#e6d2a0', { … })       what the next faces are made of: a cell of the sheet, a tone, and glow (what of it burns by night), sky and sun (its share of the light where
                                              something hangs over it), room (0..1: within a house: so much light, whatever the spot), wide (how much larger than life the picture lies)
       p.box, p.quad, p.face, p.slab, p.wall, p.turn, p.pipe, p.sign …
     await S.mesh(p)                          → one THREE.Mesh, lit
     const k = S.kind({ near, far, … })       a thing that stands in many places (a lamp, a bench): S.strew(k, rows) → { group, tick }
   Nothing here knows Hà Nội. */
import * as THREE from 'three';

export const G0 = -13.4;
const lin = h => { const c = parseInt(h.slice(1), 16); return [c >> 16, c >> 8 & 255, c & 255].map(v => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }); }, tones = new Map();
/** a tone as the city keeps it: the square root of the light it gives back */
const tone = h => { let t = tones.get(h); if (!t) tones.set(h, t = lin(h).map(v => Math.round(Math.sqrt(v) * 255))); return t; };

/** a heap of faces. L: the sheet's names → { i, w, h }; signs: name → [x0, y0, x1, y1] on the sheet of signs (0..1), and its own width to height */
export function pile(L, signs = {}, ears = null) {
  let P = new Float32Array(3 * 4096), N = new Int8Array(4 * 4096), U = new Float32Array(2 * 4096), T = new Uint8Array(4 * 4096), H = new Uint8Array(4 * 4096), I = [], v = 0;
  const more = () => { const g = (A, n) => { const B = new A.constructor(A.length * 2); B.set(A); return B; }; P = g(P); N = g(N); U = g(U); T = g(T); H = g(H); };
  let F = { x: 0, y: G0, z: 0, c: 1, s: 0 }, M = { i: 0, w: 1, h: 1, t: [255, 255, 255], glow: 0, sky: 1, sun: 1, wide: 1, ou: 0, ov: 0, paint: 0, room: 0 }; const stack = [], X = (a, d) => F.x + a * F.c - d * F.s, Z = (a, d) => F.z + a * F.s + d * F.c;
  /** a corner: place and way in the frame, u and v in metres of the picture (or, raw, in cells) */
  function dot(a, b, d, na, nb, nd, u, w, raw) {
    if ((v + 1) * 3 > P.length) more(); P[3 * v] = X(a, d); P[3 * v + 1] = F.y + b; P[3 * v + 2] = Z(a, d); const l = 127 / (Math.hypot(na, nb, nd) || 1); N[4 * v] = (na * F.c - nd * F.s) * l; N[4 * v + 1] = nb * l; N[4 * v + 2] = (na * F.s + nd * F.c) * l; N[4 * v + 3] = M.i;
    U[2 * v] = raw ? u : u / M.w / M.wide + M.ou; U[2 * v + 1] = raw ? w : w / M.h / M.wide + M.ov; T.set(M.t, 4 * v); T[4 * v + 3] = Math.round(M.glow * 255); H[4 * v] = Math.min(255, M.sky * 200); H[4 * v + 1] = Math.min(255, M.sun * 200); H[4 * v + 2] = M.paint; H[4 * v + 3] = Math.round(M.room * 255); return v++;
  }
  const o = {
    get n() { return v; }, get tris() { return I.length / 3; },
    /** how many metres a picture of the sheet covers */
    cell: name => [L[name].w, L[name].h],
    at(x, z, ax = 1, az = 0, y = 0) { const l = Math.hypot(ax, az) || 1; F = { x, y: G0 + y, z, c: ax / l, s: az / l }; return o; },
    /** the same by the way its front looks: d runs along (dx, dz) */
    facing(x, z, dx, dz, y = 0) { return o.at(x, z, dz, -dx, y); },
    in(a, b = 0, d = 0, turn = 0) { stack.push(F); const c = Math.cos(turn), s = Math.sin(turn); F = { x: X(a, d), y: F.y + b, z: Z(a, d), c: F.c * c - F.s * s, s: F.s * c + F.c * s }; return o; },
    out() { F = stack.pop(); return o; },
    wear(name, t = '#ffffff', q = {}) { const l = L[name]; if (!l) throw new Error('no such picture: ' + name); M = { i: l.i, w: l.w, h: l.h, t: tone(t), glow: q.glow || 0, sky: q.sky ?? 1, sun: q.sun ?? q.sky ?? 1, wide: q.wide || 1, ou: q.ou || 0, ov: q.ov || 0, paint: q.paint ? 255 : 0, room: q.room || 0 }; return o; },
    /** the light's share for what follows, as in `wear` */
    shade(sky, sun = sky) { M = { ...M, sky, sun }; return o; },
    /** four corners [a, b, d] as one goes round them against the clock, seen from where they look; uv: a corner each, in metres, or left out: laid square on */
    quad(A, B, C, D, uv = null, n = null) {
      const e = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], f = [D[0] - A[0], D[1] - A[1], D[2] - A[2]]; n = n || [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]]; const x = Math.abs(n[0]), y = Math.abs(n[1]), z = Math.abs(n[2]), way = y > x && y > z ? q => [q[0], q[2]] : z >= x ? q => [q[0], q[1]] : q => [q[2], q[1]];
      const k = [A, B, C, D].map((q, i) => { const [s, t] = uv ? uv[i] : way(q); return dot(q[0], q[1], q[2], n[0], n[1], n[2], s, t); }); I.push(k[0], k[1], k[2], k[0], k[2], k[3]); return o;
    },
    /** an upright face at depth d looking out, from (a0, b0) to (a1, b1); back: the other way */
    face(a0, b0, a1, b1, d = 0, back = false) { return back ? o.quad([a1, b0, d], [a0, b0, d], [a0, b1, d], [a1, b1, d]) : o.quad([a0, b0, d], [a1, b0, d], [a1, b1, d], [a0, b1, d]); },
    /** seen from both sides (a rail, a net) */
    pane(a0, b0, a1, b1, d = 0) { return o.face(a0, b0, a1, b1, d).face(a0, b0, a1, b1, d, true); },
    flat(a0, d0, a1, d1, b, under = false) { return under ? o.quad([a0, b, d0], [a1, b, d0], [a1, b, d1], [a0, b, d1]) : o.quad([a0, b, d1], [a1, b, d1], [a1, b, d0], [a0, b, d0]); },
    /** a block; not: the sides left out (f front, k back, l left, r right, t top, u under) */
    box(a0, b0, d0, a1, b1, d1, not = 'u') {
      if (!not.includes('f')) o.face(a0, b0, a1, b1, d1); if (!not.includes('k')) o.face(a0, b0, a1, b1, d0, true); if (!not.includes('l')) o.quad([a0, b0, d0], [a0, b0, d1], [a0, b1, d1], [a0, b1, d0]); if (!not.includes('r')) o.quad([a1, b0, d1], [a1, b0, d0], [a1, b1, d0], [a1, b1, d1]); if (!not.includes('t')) o.flat(a0, d0, a1, d1, b1); if (!not.includes('u')) o.flat(a0, d0, a1, d1, b0, true); return o;
    },
    /** a flat piece with corners [[a, d], …] (holes: more of them) at height b */
    plate(ring, b, under = false, holes = []) {
      const f = [...ring, ...holes.flat()].flat(), h = []; let k = ring.length; for (const q of holes) { h.push(k); k += q.length; } const t = ears(f, h.length ? h : null, 2), s = v; for (let i = 0; i < f.length; i += 2) dot(f[i], b, f[i + 1], 0, under ? -1 : 1, 0, f[i], f[i + 1]);
      for (let i = 0; i < t.length; i += 3) { const [p, q, r] = [t[i], t[i + 1], t[i + 2]], w = (f[2 * q] - f[2 * p]) * (f[2 * r + 1] - f[2 * p + 1]) - (f[2 * r] - f[2 * p]) * (f[2 * q + 1] - f[2 * p + 1]); if ((w > 0) !== under) I.push(s + p, s + r, s + q); else I.push(s + p, s + q, s + r); } return o;
    },
    /** upright walls round corners [[a, d], …], looking out (the ring's own turn does not matter); shut: is it a ring; not: indices of sides left out */
    round(ring, b0, b1, shut = true, not = []) { let A = 0; const n = ring.length; for (let i = 0; i < n; i++) { const p = ring[i], q = ring[(i + 1) % n]; A += p[0] * q[1] - q[0] * p[1]; } let run = 0; for (let i = 0; i < (shut ? n : n - 1); i++) { let p = ring[i], q = ring[(i + 1) % n]; const l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l > 0.01 && !not.includes(i)) { const u = [[run, b0], [run + l, b0], [run + l, b1], [run, b1]]; if (A > 0) o.quad([q[0], b0, q[1]], [p[0], b0, p[1]], [p[0], b1, p[1]], [q[0], b1, q[1]], [u[1], u[0], u[3], u[2]]); else o.quad([p[0], b0, p[1]], [q[0], b0, q[1]], [q[0], b1, q[1]], [p[0], b1, p[1]], u); } run += l; } return o; },
    slab(ring, b0, b1, not = 'u') { o.round(ring, b0, b1); if (!not.includes('t')) o.plate(ring, b1); if (!not.includes('u')) o.plate(ring, b0, true); return o; },
    /** a wall from (a0, b0) to (a1, b1) at depth d with openings [a0, b0, a1, b1, how much of an arch over it: 0 none, 1 half round], each let in so deep; what they are lined with is what the wall wears */
    wall(a0, b0, a1, b1, d, holes = [], deep = 0.18) {
      const ring = [[a0, b0], [a1, b0], [a1, b1], [a0, b1]], Hs = holes.map(([x0, y0, x1, y1, k = 0]) => { const r = [[x0, y0], [x1, y0]]; if (k) { const m = (x0 + x1) / 2, w = (x1 - x0) / 2, h = w * k; for (let i = 0; i <= 10; i++) { const t = i / 10 * Math.PI; r.push([m + Math.cos(t) * w, y1 - h + Math.sin(t) * h]); } } else r.push([x1, y1], [x0, y1]); return r; });
      const f = [...ring, ...Hs.flat()].flat(), h = []; let k = 4; for (const q of Hs) { h.push(k); k += q.length; } const t = ears(f, h.length ? h : null, 2), s = v; for (let i = 0; i < f.length; i += 2) dot(f[i], f[i + 1], d, 0, 0, 1, f[i], f[i + 1]);
      for (let i = 0; i < t.length; i += 3) { const [p, q, r] = [t[i], t[i + 1], t[i + 2]], w = (f[2 * q] - f[2 * p]) * (f[2 * r + 1] - f[2 * p + 1]) - (f[2 * r] - f[2 * p]) * (f[2 * q + 1] - f[2 * p + 1]); if (w > 0) I.push(s + p, s + q, s + r); else I.push(s + p, s + r, s + q); }
      const was = M; M = { ...M, sky: M.sky * 0.7, sun: M.sun * 0.5 }; for (const q of Hs) for (let i = 0; i < q.length; i++) { const p = q[i], e = q[(i + 1) % q.length]; if (Math.hypot(e[0] - p[0], e[1] - p[1]) > 0.005) o.quad([p[0], p[1], d], [e[0], e[1], d], [e[0], e[1], d - deep], [p[0], p[1], d - deep]); } M = was; return o;
    },
    /** turned on a lathe about (a, d): profile [[radius, b], …] from below up; n sides; from t0 to t1; flat: every side for itself */
    turn(a, d, profile, n = 12, t0 = 0, t1 = 2 * Math.PI, flat = false) {
      let run = 0; for (let k = 0; k + 1 < profile.length; k++) { const [r0, b0] = profile[k], [r1, b1] = profile[k + 1], l = Math.hypot(r1 - r0, b1 - b0); if (l < 1e-4) continue; const nr = (b1 - b0) / l, nb = -(r1 - r0) / l, W = (r0 + r1) / 2; for (let i = 0; i < n; i++) { const e = [i, i + 1].map(j => t0 + (t1 - t0) * j / n), m = (e[0] + e[1]) / 2, c = e.map(Math.cos), s = e.map(Math.sin), nn = flat ? [m, m] : e, u = e.map(q => q * W), q = [dot(a + c[1] * r0, b0, d + s[1] * r0, Math.cos(nn[1]) * nr, nb, Math.sin(nn[1]) * nr, -u[1], run), dot(a + c[0] * r0, b0, d + s[0] * r0, Math.cos(nn[0]) * nr, nb, Math.sin(nn[0]) * nr, -u[0], run), dot(a + c[0] * r1, b1, d + s[0] * r1, Math.cos(nn[0]) * nr, nb, Math.sin(nn[0]) * nr, -u[0], run + l), dot(a + c[1] * r1, b1, d + s[1] * r1, Math.cos(nn[1]) * nr, nb, Math.sin(nn[1]) * nr, -u[1], run + l)]; if (r0 > 1e-4) I.push(q[0], q[1], q[2]); if (r1 > 1e-4) I.push(q[0], q[2], q[3]); } run += l; } return o;
    },
    /** a pipe along points [a, b, d], so thick, n sides */
    pipe(pts, r = 0.02, n = 5) {
      const m = pts.length, R = []; let run = 0, side = null; for (let i = 0; i < m; i++) { const p = pts[Math.max(0, i - 1)], q = pts[Math.min(m - 1, i + 1)], t = new THREE.Vector3(q[0] - p[0], q[1] - p[1], q[2] - p[2]).normalize(); side = side || (Math.abs(t.y) > 0.9 ? new THREE.Vector3(1, 0, 0) : new THREE.Vector3(0, 1, 0)); const e = new THREE.Vector3().crossVectors(t, side).normalize(), f = new THREE.Vector3().crossVectors(e, t).normalize(); side = f; if (i) run += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1], pts[i][2] - pts[i - 1][2]); const c = []; for (let k = 0; k <= n; k++) { const a = k / n * 2 * Math.PI, x = Math.cos(a), y = Math.sin(a), w = [e.x * x + f.x * y, e.y * x + f.y * y, e.z * x + f.z * y]; c.push(dot(pts[i][0] + w[0] * r, pts[i][1] + w[1] * r, pts[i][2] + w[2] * r, ...w, k / n * 0.3, run)); } R.push(c); }
      for (let i = 0; i + 1 < m; i++) for (let k = 0; k < n; k++) { const [p, q, s, t] = [R[i][k], R[i][k + 1], R[i + 1][k + 1], R[i + 1][k]]; I.push(p, s, q, p, t, s); } return o;
    },
    /** a word or a board off the sheet of signs, its lower left corner at (a, b), so wide (its height by its own shape, or given) */
    sign(name, a, b, d, w, h = 0, both = false) { const q = signs[name]; if (!q) throw new Error('no such sign: ' + name); const [x0, y0, x1, y1, r] = q, was = M; M = { ...M, i: 127 }; h = h || w / r; const f = (p, m) => { const k = p.map(([x, y, u, t]) => dot(x, y, d, 0, 0, m, u, t, true)); I.push(k[0], k[1], k[2], k[0], k[2], k[3]); }; f([[a, b, x0, y1], [a + w, b, x1, y1], [a + w, b + h, x1, y0], [a, b + h, x0, y0]], 1); if (both) { d -= 0.02; f([[a + w, b, x0, y1], [a, b, x1, y1], [a, b + h, x1, y0], [a + w, b + h, x0, y0]], -1); } M = was; return o; },
    /** the same laid on any four corners [a, b, d]: lower left, lower right, upper right, upper left as one stands before it */
    signOn(name, A, B, C, D) { const q = signs[name]; if (!q) throw new Error('no such sign: ' + name); const [x0, y0, x1, y1] = q, was = M; M = { ...M, i: 127 }; const e = [B[0] - A[0], B[1] - A[1], B[2] - A[2]], f = [D[0] - A[0], D[1] - A[1], D[2] - A[2]], n = [e[1] * f[2] - e[2] * f[1], e[2] * f[0] - e[0] * f[2], e[0] * f[1] - e[1] * f[0]], k = [[A, x0, y1], [B, x1, y1], [C, x1, y0], [D, x0, y0]].map(([p, u, t]) => dot(...p, ...n, u, t, true)); I.push(k[0], k[1], k[2], k[0], k[2], k[3]); M = was; return o; },
    /** a hipped roof over a rectangle: eaves at b0, ridge at b1, along the longer side */
    hip(a0, d0, a1, d1, b0, b1, over = 0.3) { a0 -= over; d0 -= over; a1 += over; d1 += over; const w = a1 - a0, l = d1 - d0, e = Math.min(w, l) / 2, R = w >= l ? [[a0 + e, (d0 + d1) / 2], [a1 - e, (d0 + d1) / 2]] : [[(a0 + a1) / 2, d0 + e], [(a0 + a1) / 2, d1 - e]], C = [[a0, d1], [a1, d1], [a1, d0], [a0, d0]], s = Math.hypot(e, b1 - b0), n = (p, q, t) => o.quad([p[0], b0, p[1]], [q[0], b0, q[1]], [t[1][0], b1, t[1][1]], [t[0][0], b1, t[0][1]], (() => { const L_ = Math.hypot(q[0] - p[0], q[1] - p[1]), f = (r) => ((r[0] - p[0]) * (q[0] - p[0]) + (r[1] - p[1]) * (q[1] - p[1])) / L_; return [[0, 0], [L_, 0], [f(t[1]), s], [f(t[0]), s]]; })()); if (w >= l) { n(C[0], C[1], R); n(C[1], C[2], [R[1], R[1]]); n(C[2], C[3], [R[1], R[0]]); n(C[3], C[0], [R[0], R[0]]); } else { n(C[0], C[1], [R[1], R[1]]); n(C[1], C[2], [R[1], R[0]]); n(C[2], C[3], [R[0], R[0]]); n(C[3], C[0], [R[0], R[1]]); } return o; },
    done() { return { pos: P.slice(0, 3 * v), nor: N.slice(0, 4 * v), uv: U.slice(0, 2 * v), tone: T.slice(0, 4 * v), own: H.slice(0, 4 * v), idx: v > 65535 ? Uint32Array.from(I) : Uint16Array.from(I) }; },
  };
  return o;
}

async function pic(url) { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); return createImageBitmap(await r.blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }); }
const made = new Map();
/** the sheet, once a city: base: where it lies (…/khu/) */
export function stuff(C, base) { let p = made.get(C); if (!p) { p = load(C, base); made.set(C, p); p.catch(() => made.delete(C)); } return p; }
async function load(C, base) {
  const [meta, img, cut, sg, sgm] = await Promise.all([fetch(base + 'stuff.json').then(r => r.json()), pic(base + 'stuff.webp'), pic(base + 'stuff-cut.webp'), pic(base + 'signs.webp'), fetch(base + 'signs.json').then(r => r.json())]), n = meta.cells.length, per = meta.per, small = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches, size = small ? 256 : meta.cell, L = {};
  meta.cells.forEach(([name, w, h, shine], i) => { L[name] = { i, w, h, shine }; }); const data = new Uint8Array(size * size * 4 * n), c = document.createElement('canvas'); c.width = c.height = size; const g = c.getContext('2d', { willReadFrequently: true });
  for (let k = 0; k < n; k++) { const x = (k % per) * meta.cell, y = Math.floor(k / per) * meta.cell, o = k * size * size * 4, put = (im, f) => { g.clearRect(0, 0, size, size); g.drawImage(im, x + 0.5, y + 0.5, meta.cell - 1, meta.cell - 1, 0, 0, size, size); const d = g.getImageData(0, 0, size, size).data; for (let r = 0; r < size; r++) for (let q = 0; q < size; q++) { const s = 4 * (r * size + q), t = o + 4 * ((size - 1 - r) * size + q); f(t, s, d); } }; put(img, (t, s, d) => { data[t] = d[s]; data[t + 1] = d[s + 1]; data[t + 2] = d[s + 2]; }); put(cut, (t, s, d) => { data[t + 3] = d[s]; }); }
  const tS = new THREE.DataArrayTexture(data, size, size, n); tS.format = THREE.RGBAFormat; tS.colorSpace = THREE.SRGBColorSpace; tS.wrapS = tS.wrapT = THREE.RepeatWrapping; tS.minFilter = THREE.LinearMipmapLinearFilter; tS.magFilter = THREE.LinearFilter; tS.generateMipmaps = true; tS.anisotropy = 6; tS.needsUpdate = true;
  const tG = new THREE.Texture(sg); tG.colorSpace = THREE.SRGBColorSpace; tG.flipY = false; tG.minFilter = THREE.LinearMipmapLinearFilter; tG.generateMipmaps = true; tG.anisotropy = 8; tG.needsUpdate = true; const shine = new Float32Array(64); meta.cells.forEach((m, i) => { shine[i] = m[3]; });
  const U = { ...C.U, tStuff: { value: tS }, tSigns: { value: tG }, uShine: { value: shine } }, FRAG = (more = '') => C.F_TOP + /* glsl */`
    uniform sampler2DArray tStuff; uniform sampler2D tSigns; uniform float uShine[64]; in vec2 vUv; in vec3 vN, vW, vTint; in vec4 vLit; flat in float vLay; in float vGlow; ${C.LIGHT}
    void main() { ${more}
      vec4 t = vLay > 126.5 ? texture(tSigns, vUv) : texture(tStuff, vec3(vUv, vLay)); if (t.a < 0.45) discard; vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; vec3 c = t.rgb * vTint, o = c * lightOf(vLit, n); float s = vLay > 126.5 ? 0.0 : uShine[int(vLay + 0.5)];
      if (s > 0.0) { vec3 v = normalize(cameraPosition - vW); float f = s * (0.05 + 0.95 * pow(1.0 - clamp(dot(v, n), 0.0, 1.0), 4.0)); o = mix(o, (uUp * 0.35 + skyOn(reflect(-v, n)) * 0.75) * uWhite * (0.25 + 0.75 * vLit.x), f); }
      o += c * vGlow * uGlow * 9.0; gl_FragColor = vec4(o, 1.0); ${C.END} }`;
  const mat = new THREE.ShaderMaterial({ name: 'stuff', glslVersion: THREE.GLSL3, fog: true, side: THREE.FrontSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 nor, tone, lit; out vec2 vUv; out vec3 vN, vW, vTint; out vec4 vLit; flat out float vLay; out float vGlow;
    void main() { vUv = uv; vLay = floor(nor.w * 127.0 + 0.5); vN = mat3(modelMatrix) * nor.xyz; vTint = tone.rgb * tone.rgb; vGlow = tone.a; vLit = lit; vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); vW = (modelMatrix * vec4(position, 1.0)).xyz; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: FRAG() });
  /* what stands in many places: a corner's light is reckoned from the light at its spot, the way it looks, and what hangs over it in the thing itself (own) */
  const many = new THREE.ShaderMaterial({ name: 'stuff many', glslVersion: THREE.GLSL3, fog: true, side: THREE.FrontSide, uniforms: { ...U, uSa: { value: new THREE.Vector3(...C.suns[0]).normalize() }, uSb: { value: new THREE.Vector3(...C.suns[1]).normalize() } }, vertexShader: C.V_TOP + /* glsl */`
    in vec4 nor, tone, own, iA, iB, iL; uniform vec3 uSa, uSb; out vec2 vUv; out vec3 vN, vW, vTint; out vec4 vLit; flat out float vLay; out float vGlow;
    void main() { float c = cos(iA.w), s = sin(iA.w), k = iB.w; vec3 p = position * k, q = vec3(p.x * c - p.z * s + iA.x, p.y + iA.y, p.x * s + p.z * c + iA.z), n = vec3(nor.x * c - nor.z * s, nor.y, nor.x * s + nor.z * c); vUv = uv; vLay = floor(nor.w * 127.0 + 0.5); vN = n; vTint = tone.rgb * tone.rgb * (own.z > 0.5 ? iB.rgb * iB.rgb : vec3(1.0)); vGlow = tone.a;
      vec3 m = normalize(n); vLit = vec4(iL.x * own.x * 1.275 * (0.62 + 0.38 * m.y), iL.y * own.y * 1.275 * max(0.0, dot(m, uSa)) / max(0.2, uSa.y), iL.z * own.y * 1.275 * max(0.0, dot(m, uSb)) / max(0.1, uSb.y), iL.w * (0.55 + 0.45 * m.y)); vec4 mvPosition = modelViewMatrix * vec4(q, 1.0); vW = (modelMatrix * vec4(q, 1.0)).xyz; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: FRAG() });
  const shape = (d, g) => { g.setAttribute('position', new THREE.BufferAttribute(d.pos, 3)); g.setAttribute('nor', new THREE.BufferAttribute(d.nor, 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(d.uv, 2)); g.setAttribute('tone', new THREE.BufferAttribute(d.tone, 4, true)); g.setIndex(new THREE.BufferAttribute(d.idx, 1)); return g; };
  /** a heap as one mesh in the city's light */
  async function mesh(p, name = 'pile') {
    const d = p.done(), n = d.pos.length / 3, pts = new Float32Array(n * 6); for (let i = 0; i < n; i++) { pts[6 * i] = d.pos[3 * i]; pts[6 * i + 1] = d.pos[3 * i + 1]; pts[6 * i + 2] = d.pos[3 * i + 2]; pts[6 * i + 3] = d.nor[4 * i] / 127; pts[6 * i + 4] = d.nor[4 * i + 1] / 127; pts[6 * i + 5] = d.nor[4 * i + 2] / 127; }
    const { lit } = await C.ask({ do: 'light', pts }); for (let i = 0; i < n; i++) { lit[4 * i] = Math.min(255, lit[4 * i] * d.own[4 * i] / 200); lit[4 * i + 1] = lit[4 * i + 1] * d.own[4 * i + 1] / 200; lit[4 * i + 2] = lit[4 * i + 2] * d.own[4 * i + 1] / 200; if (d.own[4 * i + 3]) { lit[4 * i] = d.own[4 * i + 3]; lit[4 * i + 1] = lit[4 * i + 2] = 0; lit[4 * i + 3] = 70; } }
    const g = shape(d, new THREE.BufferGeometry()); g.setAttribute('lit', new THREE.BufferAttribute(lit, 4, true)); g.computeBoundingSphere(); const m = new THREE.Mesh(g, mat); m.name = name; m.matrixAutoUpdate = false; return m;
  }
  /** a heap that moves as one: its light is one for all of it (light(m, x, z)), taken where it is */
  function mover(p, max = 1) {
    const d = p.done(), g = shape(d, new THREE.InstancedBufferGeometry()); g.setAttribute('own', new THREE.BufferAttribute(d.own, 4, true)); const A = new THREE.InstancedBufferAttribute(new Float32Array(4 * max), 4), B = new THREE.InstancedBufferAttribute(new Float32Array(4 * max).fill(1), 4), Q = new THREE.InstancedBufferAttribute(new Float32Array(4 * max).fill(0.8), 4); for (const a of [A, B, Q]) a.setUsage(THREE.DynamicDrawUsage); g.setAttribute('iA', A); g.setAttribute('iB', B); g.setAttribute('iL', Q); g.instanceCount = 0; const m = new THREE.Mesh(g, many); m.frustumCulled = false; m.matrixAutoUpdate = false;
    m.userData = { A, B, Q, set(i, x, y, z, a, size = 1, t = null) { A.setXYZW(i, x, y, z, a); if (t) B.setXYZW(i, t[0], t[1], t[2], size); else B.setW(i, size); }, light(i, l) { if (l) Q.setXYZW(i, l[0], l[1], l[2], l[3]); }, show(n) { g.instanceCount = n; m.visible = n > 0; A.needsUpdate = B.needsUpdate = Q.needsUpdate = true; } }; return m;
  }
  /* water thrown up: ribbons along a throw, two across each other, their pattern running with the water (C.U.uTime) */
  const wet = new THREE.ShaderMaterial({ name: 'jets', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, transparent: true, depthWrite: false, uniforms: { ...U, uSprayAt: { value: L.spray ? L.spray.i : 0 } }, vertexShader: C.V_TOP + /* glsl */`in vec3 way; in float light; out vec3 vW; out vec2 vUv; out float vLight; void main() { vUv = uv; vW = way; vLight = light; vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`uniform sampler2DArray tStuff; uniform float uTime, uSprayAt; in vec3 vW; in vec2 vUv; in float vLight; ${C.LIGHT}
    void main() { float a = texture(tStuff, vec3(vUv.x, vUv.y * vW.y - uTime * vW.x, uSprayAt)).a, b = texture(tStuff, vec3(vUv.x * 0.8 + 0.1, vUv.y * vW.y * 1.7 - uTime * vW.x * 1.3 + 0.4, uSprayAt)).a; float e = 1.0 - abs(vUv.x * 2.0 - 1.0), k = clamp((a * 0.8 + b * 0.6 + 0.16) * smoothstep(0.0, 0.5, e) * (1.0 - 0.35 * vUv.y), 0.0, 0.82); if (k < 0.01) discard;
      gl_FragColor = vec4(vec3(0.88, 0.93, 0.95) * (lightOf(vec4(vLight, vLight * 0.5, vLight * 0.4, 0.5), vec3(0.0, 1.0, 0.0)) + vec3(0.6, 0.7, 0.9) * uGlow * 0.7), k); ${C.END} }` });
  /** list: [{ x, y, z: where it leaves (y over the street), dx, dz: how far it falls, h: how high it goes, w: how wide }] */
  function jets(list) {
    const P = [], T = [], W = [], Q = [], I = []; for (const j of list) for (const flat of [0, 1]) { const n = 9, l = Math.hypot(j.dx, j.dz) || 1, sx = -j.dz / l, sz = j.dx / l, v0 = P.length / 3, run = 2 * j.h + l * 0.5; for (let i = 0; i <= n; i++) { const t = i / n, x = j.x + j.dx * t, z = j.z + j.dz * t, y = G0 + j.y + 4 * j.h * t * (1 - t), w = j.w * (0.35 + 0.9 * t) / 2, dy = 4 * j.h * (1 - 2 * t), m = Math.hypot(l, dy); for (const e of [-1, 1]) { P.push(...(flat ? [x + sx * w * e, y, z + sz * w * e] : [x - j.dx / l * w * e * dy / m, y + w * e * l / m, z - j.dz / l * w * e * dy / m])); T.push((e + 1) / 2, t); W.push(1.5 / Math.max(1, run / 4), run / 2, 0); Q.push(0.95); } if (i < n) { const a = v0 + 2 * i; I.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); } } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(T, 2)); g.setAttribute('way', new THREE.Float32BufferAttribute(W, 3)); g.setAttribute('light', new THREE.Float32BufferAttribute(Q, 1)); g.setAttribute('lit', new THREE.Uint8BufferAttribute(new Uint8Array(P.length / 3 * 4), 4, true)); g.setIndex(I); g.computeBoundingSphere(); const m = new THREE.Mesh(g, wet); m.name = 'jets'; m.renderOrder = 3; return m;
  }
  const group = list => { const g = new THREE.Group(); g.userData.lit = true; for (const o of list) if (o) g.add(o); return g; };
  /** things strewn over the quarter: kinds: { name: { near: pile, far: pile | null, at: how far the near one is drawn, to: how far any is } }; rows: [name, x, y (over the street), z, angle, size, tone '#…' | null, from, to] */
  function strew(kinds, rows) {
    const group = new THREE.Group(); group.name = 'strewn'; group.matrixAutoUpdate = false; group.userData.lit = true; const K = new Map(); for (const [name, k] of Object.entries(kinds)) K.set(name, { k, rows: [], near: null, far: null });
    for (const r of rows) { const e = K.get(r[0]); if (!e) throw new Error('no such thing: ' + r[0]); e.rows.push({ x: r[1], y: G0 + (r[2] || 0), z: r[3], a: r[4] || 0, s: r[5] || 1, t: r[6] ? tone(r[6]).map(v => v / 255) : [1, 1, 1], l: null, of: null }); }
    for (const [name, e] of K) { const n = e.rows.length; if (!n) continue; e.near = mover(e.k.near, Math.min(n, e.k.max || 220)); e.near.name = name; group.add(e.near); if (e.k.far) { e.far = mover(e.k.far, Math.min(n, 1200)); e.far.name = name + ' far'; group.add(e.far); } }
    let was = null, stale = 0;
    return { group, isObject3D: false, tick(dt, clock, cam) {
      const x = cam.position.x, z = cam.position.z; stale -= dt; if (was && Math.hypot(was[0] - x, was[1] - z) < 2.5 && stale > 0) return; was = [x, z]; stale = 1.5;
      for (const e of K.values()) { if (!e.near) continue; let a = 0, b = 0; const n2 = e.k.at ** 2, f2 = (e.k.to || e.k.at) ** 2, A = e.near.userData, B = e.far && e.far.userData, ma = A.A.count, mb = B ? B.A.count : 0;
        for (const r of e.rows) { const d = (r.x - x) ** 2 + (r.z - z) ** 2; if (d > f2) continue; const near = d < n2 && a < ma; if (!near && (!B || b >= mb)) continue; const T = C.tiles.get(Math.floor(r.x / 200) + '_' + Math.floor(r.z / 200)); if (T && T.built && r.of !== T) { r.of = T; r.l = C.lightAt(r.x, r.z); } const q = near ? A : B, i = near ? a++ : b++; q.set(i, r.x, r.y, r.z, r.a, r.s, r.t); q.light(i, r.l || [0.7, 0.3, 0.3, 0]); }
        A.show(a); if (B) B.show(b); }
    } };
  }
  return { L, signs: sgm, U, mat, many, jets, group, lightAt: (x, z) => C.lightAt(x, z), pile: () => pile(L, sgm, C.ears), mesh, mover, strew, dispose() { tS.dispose(); tG.dispose(); mat.dispose(); many.dispose(); wet.dispose(); } };
}
