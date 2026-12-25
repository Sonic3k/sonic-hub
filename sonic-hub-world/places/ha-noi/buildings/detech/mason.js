/* What the school's quarter is built with: lots of faces that wear the cells of one picture (data/skins.py: SKIN, CUT), each
   corner with its own tone, its own shade (what stands over it that the city's light knows nothing of) and what of it burns
   by night, in the city's light (engine/city/city.js, dress).

   Metres: u along the street (east), v across it (south), y up from the roadway. Whoever builds here thinks in these; the
   group that holds it is turned into the region (plan.js, FRAME). */
import * as THREE from 'three';

/** the cells of skins.webp in their order, and how many metres one is */
export const SKIN = { earth: [0, 4], grass: [1, 3], scrub: [2, 4], concrete: [3, 4], sand: [4, 4], paver: [5, 2], hex: [6, 2], rubble: [7, 4], road: [8, 4], stucco: [9, 4], plain: [10, 3], sheet: [11, 2], raw: [12, 3], brick: [13, 3.2], tile: [14, 2.8], netblack: [15, 6.4], netgreen: [16, 6.4], granite: [17, 1.5], panes: [18, 1], glass: [19, 1], asphalt: [20, 4] };
export const CUT = { blades: 0, daisies: 1, hedge: 2, pot: 3, bars: 4, hoist: 5, poles: 6, mesh: 7 };
const S = 512, N = 21, Q = 256;
/** a colour as one writes it → the square root of the light it gives back, 0..255 (what the corners carry) */
const memo = new Map();
export function tone(c) { let t = memo.get(c); if (!t) memo.set(c, t = [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16) / 255).map(v => Math.round(Math.sqrt(v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4) * 255))); return t; }
export const dice = seed => { let s = (seed * 2654435761 ^ 0x9e3779b9) >>> 0 || 1; const f = () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; f(); f(); return f; };

/** a lot of faces. o of each: k its cell, c its tone, s its shade (1: none; a number or one a corner), b what burns by night (0..1), g 1: glass, 2: it moves in the wind */
export class Lot {
  constructor() { this.p = []; this.n = []; this.t = []; this.l = []; this.c = []; this.i = []; this.m = 0; }
  corner(x, y, z, nx, ny, nz, a, b, lay, shade, burn, kind, c) { this.p.push(x, y, z); this.n.push(nx * 127, ny * 127, nz * 127, 0); this.t.push(a, b); this.l.push(lay, Math.max(0, Math.min(255, shade * 255)), burn * 255, kind); this.c.push(c[0], c[1], c[2], 255); return this.m++; }
  /** four corners [u, v, y], round as one sees them from before it (anti-clockwise), with the picture's own [a, b] at each */
  quad(P, T, o) {
    const [A, B, C, D] = P, e = [B[0] - A[0], B[2] - A[2], B[1] - A[1]], f = [D[0] - A[0], D[2] - A[2], D[1] - A[1]]; let nx = e[1] * f[2] - e[2] * f[1], ny = e[2] * f[0] - e[0] * f[2], nz = e[0] * f[1] - e[1] * f[0]; const l = Math.hypot(nx, ny, nz) || 1; nx /= l; ny /= l; nz /= l; if (o.up) { nx *= 0.2; nz *= 0.2; ny = 0.97; }
    const lay = SKIN[o.k][0], c = tone(o.c || '#ffffff'), s = Array.isArray(o.s) ? o.s : [o.s ?? 1, o.s ?? 1, o.s ?? 1, o.s ?? 1], w = Math.hypot(...e), h = Math.hypot(...f), step = o.div || 7, n = Math.max(1, Math.ceil(w / step - 0.01)), m = Math.max(1, Math.ceil(h / step - 0.01)), at = [];
    for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) { const a = i / n, b = j / m, q = k => (A[k] * (1 - a) + B[k] * a) * (1 - b) + (D[k] * (1 - a) + C[k] * a) * b, r = k => (T[0][k] * (1 - a) + T[1][k] * a) * (1 - b) + (T[3][k] * (1 - a) + T[2][k] * a) * b; at.push(this.corner(q(0), q(2), q(1), nx, ny, nz, r(0), r(1), lay, (s[0] * (1 - a) + s[1] * a) * (1 - b) + (s[3] * (1 - a) + s[2] * a) * b, o.b || 0, o.g || 0, c)); }
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const k = j * (n + 1) + i; this.i.push(at[k], at[k + 1], at[k + n + 2], at[k], at[k + n + 2], at[k + n + 1]); }
  }
  /** a wall from [u, v] to [u, v], left to right as one stands before it; lie: how far along the wall its picture begins */
  wall(a, b, y0, y1, o) { const w = Math.hypot(b[0] - a[0], b[1] - a[1]), z = SKIN[o.k][1] * (o.z || 1), t0 = (o.lie ?? 0) / z, t1 = t0 + w / z; this.quad([[...a, y0], [...b, y0], [...b, y1], [...a, y1]], [[t0, y0 / z], [t1, y0 / z], [t1, y1 / z], [t0, y1 / z]], o); }
  /** a wall that is seen from both sides: its two faces stand t apart, never in one plane; far: what the other one wears, if something else */
  thick(a, b, t, y0, y1, o, far = {}) { const w = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, e = [(b[0] - a[0]) / w * t / 2, (b[1] - a[1]) / w * t / 2], at = (p, s, k) => [p[0] + e[0] * s - e[1] * k, p[1] + e[1] * s + e[0] * k]; this.wall(at(a, -1, 1), at(b, 1, 1), y0, y1, o); this.wall(at(b, 1, -1), at(a, -1, -1), y0, y1, { ...o, ...far }); }
  /** a level face over u0 … u1, v0 … v1; down: seen from below */
  flat(u0, v0, u1, v1, y, o) { const z = SKIN[o.k][1] * (o.z || 1), P = [[u0, v1, y], [u1, v1, y], [u1, v0, y], [u0, v0, y]], T = P.map(p => (o.turn ? [p[1] / z, p[0] / z] : [p[0] / z, -p[1] / z])); if (o.down) this.quad([P[3], P[2], P[1], P[0]], [T[3], T[2], T[1], T[0]], o); else this.quad(P, T, o); }
  /** a slope: its two lower corners and its two upper ones, as one sees it from before and above; its picture runs down it. under: what its other side wears (that gets what the ground throws up: as if it looked up, by its shade) */
  slope(a, b, c, d, o) { const z = SKIN[o.k][1] * (o.z || 1), w = Math.hypot(b[0] - a[0], b[1] - a[1]), h = Math.hypot(d[0] - a[0], d[1] - a[1], d[2] - a[2]); this.quad([a, b, c, d], [[0, 0], [w / z, 0], [w / z, h / z], [0, h / z]], o); if (o.under) { const low = p => [p[0], p[1], p[2] - 0.045]; this.quad([b, a, d, c].map(low), [[w / z, 0], [0, 0], [0, h / z], [w / z, h / z]], { ...o, up: true, ...o.under, under: null }); } }
  /** a box; not: which of its sides are left out, of 'nsewtb'; top, foot: what these wear, if something else */
  box(u0, v0, u1, v1, y0, y1, o) {
    const no = o.not || ''; if (!no.includes('s')) this.wall([u0, v1], [u1, v1], y0, y1, { lie: u0, ...o }); if (!no.includes('n')) this.wall([u1, v0], [u0, v0], y0, y1, { lie: -u1, ...o }); if (!no.includes('e')) this.wall([u1, v1], [u1, v0], y0, y1, { lie: -v1, ...o }); if (!no.includes('w')) this.wall([u0, v0], [u0, v1], y0, y1, { lie: v0, ...o });
    if (!no.includes('t')) this.flat(u0, v0, u1, v1, y1, { ...o, ...o.top }); if (!no.includes('b')) this.flat(u0, v0, u1, v1, y0, { ...o, s: 0.5 * (typeof o.s === 'number' ? o.s : 1), ...o.foot, down: true });
  }
  /** a beam between two points, w wide and h high (a square one if h is left out) */
  beam(a, b, w, o, h = w) {
    const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(...d) || 1, x = d.map(v => v / l), up = Math.abs(x[2]) > 0.95 ? [1, 0, 0] : [0, 0, 1], cross = (p, q) => [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]], r = cross(x, up), k = Math.hypot(...r), R = r.map(v => v / k * w / 2), V = cross(R.map(v => v * 2 / w), x).map(v => v * h / 2), at = (p, s, t) => [p[0] + R[0] * s + V[0] * t, p[1] + R[1] * s + V[1] * t, p[2] + R[2] * s + V[2] * t], z = SKIN[o.k][1];
    for (const [s, t, s1, t1] of [[-1, -1, 1, -1], [1, -1, 1, 1], [1, 1, -1, 1], [-1, 1, -1, -1]]) this.quad([at(a, s, t), at(a, s1, t1), at(b, s1, t1), at(b, s, t)], [[0, 0], [w / z, 0], [w / z, l / z], [0, l / z]], { div: 50, ...o });
    if (o.ends) for (const [p, q] of [[a, -1], [b, 1]]) this.quad([at(p, -q, -1), at(p, q, -1), at(p, q, 1), at(p, -q, 1)].map(v => v), [[0, 0], [w / z, 0], [w / z, h / z], [0, h / z]], o);
  }
  /** a round post, n-sided */
  post(u, v, y0, y1, r, o, n = 7, r1 = r) { const z = SKIN[o.k][1], c = 2 * Math.PI / n; for (let i = 0; i < n; i++) { const a = -i * c, b = -(i + 1) * c, p = (t, q, y) => [u + Math.cos(t) * q, v + Math.sin(t) * q, y]; this.quad([p(a, r, y0), p(b, r, y0), p(b, r1, y1), p(a, r1, y1)], [[i * c * r / z, y0 / z], [(i + 1) * c * r / z, y0 / z], [(i + 1) * c * r / z, y1 / z], [i * c * r / z, y1 / z]], { div: 50, ...o }); } }
  /** an outline [u, v, …] (round clockwise as the map lies: east, then south) filled at a height */
  floor(R, y, o) { const pts = []; for (let i = 0; i < R.length; i += 2) pts.push(new THREE.Vector2(R[i], R[i + 1])); const z = SKIN[o.k][1] * (o.z || 1), c = tone(o.c || '#ffffff'), lay = SKIN[o.k][0], base = pts.map(p => this.corner(p.x, y, p.y, 0, o.down ? -1 : 1, 0, p.x / z, -p.y / z, lay, o.s ?? 1, o.b || 0, o.g || 0, c)); for (const [a, b, d] of THREE.ShapeUtils.triangulateShape(pts, [])) { const A = pts[a], B = pts[b], D = pts[d], w = (B.x - A.x) * (D.y - A.y) - (B.y - A.y) * (D.x - A.x); if ((w > 0) === !o.down) this.i.push(base[a], base[d], base[b]); else this.i.push(base[a], base[b], base[d]); } }
  /** walls round such an outline */
  round(R, y0, y1, o) { const n = R.length / 2; let l = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = [R[2 * i], R[2 * i + 1]], b = [R[2 * j], R[2 * j + 1]]; if (!(o.skip && o.skip.includes(i))) this.wall(b, a, y0, y1, { lie: -l, ...o }); l += Math.hypot(b[0] - a[0], b[1] - a[1]); } }
  /** a wall with openings in it: holes [[s0, s1, y0, y1], …] along it from its left end; deep: how far the jambs go in */
  holed(a, b, y0, y1, holes, o) {
    const w = Math.hypot(b[0] - a[0], b[1] - a[1]), U = [(b[0] - a[0]) / w, (b[1] - a[1]) / w], In = [U[1], -U[0]], at = (s, d = 0) => [a[0] + U[0] * s + In[0] * d, a[1] + U[1] * s + In[1] * d], lie = o.lie ?? 0, near = holes.filter(h => h[1] > 0 && h[0] < w && h[3] > y0 && h[2] < y1);
    const xs = [...new Set([0, w, ...near.flatMap(h => [Math.max(0, h[0]), Math.min(w, h[1])])])].sort((p, q) => p - q); let run = null;
    const put = r => this.wall(at(r[0]), at(r[1]), r[2], r[3], { ...o, lie: lie + r[0] });
    const rows = []; for (let i = 0; i + 1 < xs.length; i++) { const m = (xs[i] + xs[i + 1]) / 2, H = near.filter(h => h[0] < m && h[1] > m).sort((p, q) => p[2] - q[2]); let y = y0; const bits = []; for (const h of H) { if (h[2] > y) bits.push([y, h[2]]); y = Math.max(y, h[3]); } if (y < y1) bits.push([y, y1]); rows.push([xs[i], xs[i + 1], bits]); }
    for (const [s0, s1, bits] of rows) { const k = JSON.stringify(bits); if (run && run.k === k) run.s1 = s1; else { if (run) for (const [p, q] of run.bits) put([run.s0, run.s1, p, q]); run = { k, s0, s1, bits }; } } if (run) for (const [p, q] of run.bits) put([run.s0, run.s1, p, q]);
    const deep = o.deep ?? 0.15; if (deep) for (const [s0, s1, h0, h1] of near) { const j = { ...o, lie: 0, s: (typeof o.s === 'number' ? o.s : 1) * 0.72 }; this.wall(at(s0), at(s0, deep), h0, h1, { ...j }); this.wall(at(s1, deep), at(s1), h0, h1, { ...j }); this.quad([[...at(s0), h0], [...at(s1), h0], [...at(s1, deep), h0], [...at(s0, deep), h0]], [[0, 0], [1, 0], [1, 0.1], [0, 0.1]], o); this.quad([[...at(s0, deep), h1], [...at(s1, deep), h1], [...at(s1), h1], [...at(s0), h1]], [[0, 0], [1, 0], [1, 0.1], [0, 0.1]], { ...o, s: (typeof o.s === 'number' ? o.s : 1) * 0.45 }); }
    return { at, U, In, w };
  }
  /** one picture of the sixteen (panes) or of the four (glass), on a wall's face */
  pane(at, s0, s1, y0, y1, d, cell, o = {}) { const big = o.big, n = big ? 2 : 4, e = big ? 0.003 : 0.006, a = (cell % n) / n + e, b = 1 - (Math.floor(cell / n) + 1) / n + e, w = 1 / n - 2 * e; this.quad([[...at(s0, d), y0], [...at(s1, d), y0], [...at(s1, d), y1], [...at(s0, d), y1]], [[a, b], [a + w, b], [a + w, b + w], [a, b + w]], { k: big ? 'glass' : 'panes', g: 1, ...o }); }
  mesh(name) {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(this.p), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(this.n), 4, true)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(this.t), 2)); g.setAttribute('look', new THREE.BufferAttribute(new Uint8Array(this.l), 4)); g.setAttribute('tint', new THREE.BufferAttribute(new Uint8Array(this.c), 4, true)); g.setIndex(new THREE.BufferAttribute(this.m > 65535 ? new Uint32Array(this.i) : new Uint16Array(this.i), 1));
    const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial()); m.name = name; this.p = this.n = this.t = this.l = this.c = this.i = null; return m;
  }
}
/** a lot of cut-out things: each a quad of two sides, standing */
export class Cuts extends Lot {
  /** a standing quad from a to b [u, v], y0 … y1, with a cell of cuts.webp laid nx times along it and ny times up */
  put(a, b, y0, y1, cell, o = {}) { const c = tone(o.c || '#ffffff'), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, up = o.lit ?? 0.8, nx = -(b[1] - a[1]) / l * (1 - up), nz = (b[0] - a[0]) / l * (1 - up), nu = o.nx || 1, nv = o.ny || 1, k = o.sway ? 2 : 0, s0 = o.s0 ?? o.s ?? 1, s1 = o.s ?? 1, L = o.lean || [0, 0], v = [this.corner(a[0], y0, a[1], nx, up, nz, 0, 0, cell, s0, 0, 0, c), this.corner(b[0], y0, b[1], nx, up, nz, nu, 0, cell, s0, 0, 0, c), this.corner(b[0] + L[0], y1, b[1] + L[1], nx, up, nz, nu, nv, cell, s1, 0, k, c), this.corner(a[0] + L[0], y1, a[1] + L[1], nx, up, nz, 0, nv, cell, s1, 0, k, c)]; this.i.push(v[0], v[1], v[2], v[0], v[2], v[3]); }
  /** a tuft: two quads across one another */
  tuft(u, v, y, w, h, cell, a, o = {}) { for (const t of [a, a + 1.7]) { const x = Math.cos(t) * w / 2, z = Math.sin(t) * w / 2; this.put([u - x, v - z], [u + x, v + z], y, y + h, cell, { sway: true, s0: 0.55, ...o }); } }
  /** a level one (leaves on a hedge's top) */
  level(u0, v0, u1, v1, y, cell, o = {}) { const c = tone(o.c || '#ffffff'), n = o.nx || 1, m = o.ny || 1, s = o.s ?? 1, q = [this.corner(u0, y, v1, 0, 1, 0, 0, 0, cell, s, 0, 0, c), this.corner(u1, y, v1, 0, 1, 0, n, 0, cell, s, 0, 0, c), this.corner(u1, y, v0, 0, 1, 0, n, m, cell, s, 0, 0, c), this.corner(u0, y, v0, 0, 1, 0, 0, m, cell, s, 0, 0, c)]; this.i.push(q[0], q[1], q[2], q[0], q[2], q[3]); }
}

/* ── the pictures, fetched once ── */
const got = new Map();
async function sheet(url, size, per, n, wrap) {
  const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); const img = await createImageBitmap(await r.blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }), c = document.createElement('canvas'), out = new Uint8Array(size * size * 4 * n); c.width = size; c.height = size; const g = c.getContext('2d', { willReadFrequently: true });
  for (let k = 0; k < n; k++) { g.clearRect(0, 0, size, size); g.drawImage(img, (k % per) * size, Math.floor(k / per) * size, size, size, 0, 0, size, size); const p = g.getImageData(0, 0, size, size).data, o = k * size * size * 4; for (let y = 0; y < size; y++) out.set(p.subarray(y * size * 4, (y + 1) * size * 4), o + (size - 1 - y) * size * 4); }
  if (img.close) img.close(); const t = new THREE.DataArrayTexture(out, size, size, n); t.format = THREE.RGBAFormat; t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = wrap; t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}
export function pictures(base) { let p = got.get(base); if (!p) { p = Promise.all([sheet(base + 'detech/skins.webp', S, 5, N, THREE.RepeatWrapping), sheet(base + 'detech/cuts.webp', Q, 4, 8, THREE.RepeatWrapping)]).then(([skins, cuts]) => ({ skins, cuts })); p.catch(() => got.delete(base)); got.set(base, p); } return p; }

/* ── what they are drawn with ── */
export function paints(C, pics) {
  const head = /* glsl */`in vec4 look, lit; in vec4 tint; out vec2 vUv; out vec3 vN, vW, vT; out vec4 vL; out vec2 vS; flat out float vLay, vKind;
    void put(vec3 p) { vUv = uv; vN = mat3(modelMatrix) * normal; vT = tint.rgb * tint.rgb; vL = lit; vS = look.yz / 255.0; vLay = look.x; vKind = look.w; vec4 mvPosition = modelViewMatrix * vec4(p, 1.0); vW = (modelMatrix * vec4(p, 1.0)).xyz; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, tail = /* glsl */`in vec2 vUv; in vec3 vN, vW, vT; in vec4 vL; in vec2 vS; flat in float vLay, vKind; ${C.LIGHT}
    // (under a roof of its own no sun comes in, and of the sky what is left)
    vec4 under(vec4 l, float s) { return vec4(l.x * s, l.yz * smoothstep(0.55, 0.95, s), l.w * (0.35 + 0.65 * s)); }`;
  const solid = new THREE.ShaderMaterial({ name: 'quarter', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: { ...C.U, tSkin: { value: pics.skins } }, vertexShader: C.V_TOP + head + 'void main() { put(position); }', fragmentShader: C.F_TOP + 'uniform sampler2DArray tSkin;' + tail + /* glsl */`
    void main() { vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; vec3 c = texture(tSkin, vec3(vUv, vLay)).rgb * vT; vec4 l = under(vL, vS.x); vec3 o = c * lightOf(l, n);
      if (vKind > 0.5 && vKind < 1.5) { vec3 v = normalize(cameraPosition - vW); float f = 0.05 + 0.70 * pow(1.0 - clamp(abs(dot(v, n)), 0.0, 1.0), 3.5); o = mix(o, (uUp * 0.35 + skyOn(n) * 0.75) * uWhite * (0.25 + 0.75 * l.x), f); }
      o += c * vS.y * uGlow * 3.0 * vec3(1.0, 0.93, 0.78); gl_FragColor = vec4(o, 1.0); ${C.END} }` });
  const cut = new THREE.ShaderMaterial({ name: 'quarter cut', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: { ...C.U, tCut: { value: pics.cuts } }, vertexShader: C.V_TOP + 'uniform float uTime;' + head + /* glsl */`
    void main() { vec3 p = position; if (look.w > 1.5) { float t = dot(p.xz, vec2(0.9, 1.3)); p.x += (sin(uTime * 1.6 + t) + 0.5 * sin(uTime * 3.1 + t * 2.3)) * 0.035; p.z += sin(uTime * 1.3 + t * 1.7) * 0.03; } put(p); }`, fragmentShader: C.F_TOP + 'uniform sampler2DArray tCut;' + tail + /* glsl */`
    void main() { vec4 t = texture(tCut, vec3(vUv, vLay)); float a = t.a; ivec2 z = textureSize(tCut, 0).xy; vec2 d = fwidth(vUv) * float(z.x); a *= 1.0 + 0.28 * max(0.0, 0.5 * log2(max(dot(d, d), 1e-6))); if (a < 0.42) discard; vec3 n = normalize(vN); gl_FragColor = vec4(t.rgb * vT * lightOf(under(vL, vS.x), n), 1.0); ${C.END} }` });
  return { solid, cut };
}
