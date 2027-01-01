/* Cars, every one of them: the ones that drive (traffic.js), the ones that stand at kerbs, in drives and lots (tiles.js, the
   hand-built sites), and the hotel page's own. ONE set of shapes (A3; first drawn for the hotel of 2015): a body is its side
   profile pushed out to the car's width with the wheel arches cut in; the glasshouse above the belt narrows toward the roof;
   pillars, roof panel, mirrors, lamps, plain plates and round wheels are added. No make is copied, no badge: these are the
   shapes of a Californian street in 2015, not particular models (GUESSED from memory of such cars). */
import * as THREE from 'three';
import { mergeGeoms } from '../kit.js';
import { CAR_SHAPES, CAR_COLOURS, carKindAt, kindOf } from './carsizes.js';
import { loft, loftSize, loftLamps } from './carloft.js';
export { CAR_SHAPES, CAR_COLOURS, carKindAt, kindOf };

/* u runs along the car (+ toward the nose), y up. `top` is the outline from the front-bottom corner up over the car to
   the rear-bottom corner; the bottom edge with its arches is added. `glass` is the glasshouse (rear-bottom, front-bottom,
   roof-front, roof-rear). */
export const BODIES = {
  sedan: { L: 4.75, W: 1.82, r: 0.32, axle: [1.42, -1.38], belt: 0.95, head: 0.71, tail: 0.86, pillars: [-0.38], cpillar: 0.15,
    top: [[2.30, 0.28], [2.375, 0.45], [2.36, 0.66], [2.22, 0.79], [1.02, 0.94], [-1.58, 0.97], [-2.22, 0.99], [-2.36, 0.88], [-2.375, 0.55], [-2.30, 0.28]],
    glass: [[-1.62, 0.955], [1.06, 0.925], [0.20, 1.40], [-0.98, 1.43]] },
  suv: { L: 4.6, W: 1.86, r: 0.36, axle: [1.36, -1.30], belt: 1.12, head: 0.92, tail: 1.02, pillars: [-0.28, -1.32], cpillar: 0.1, rails: true,
    top: [[2.22, 0.36], [2.30, 0.55], [2.29, 0.85], [2.14, 1.0], [1.0, 1.12], [-2.12, 1.14], [-2.27, 1.08], [-2.30, 0.55], [-2.22, 0.36]],
    glass: [[-2.16, 1.12], [1.03, 1.10], [0.25, 1.66], [-2.08, 1.70]] },
  compact: { L: 4.35, W: 1.76, r: 0.31, axle: [1.32, -1.26], belt: 0.96, head: 0.72, tail: 0.9, pillars: [-0.42], cpillar: 0.18,
    top: [[2.10, 0.28], [2.17, 0.45], [2.15, 0.68], [1.96, 0.80], [0.96, 0.95], [-1.92, 0.99], [-2.13, 0.95], [-2.17, 0.5], [-2.10, 0.28]],
    glass: [[-2.0, 0.97], [0.99, 0.935], [0.08, 1.46], [-1.66, 1.48]] },
  minivan: { L: 5.1, W: 1.98, r: 0.34, axle: [1.58, -1.50], belt: 1.05, head: 0.86, tail: 1.02, pillars: [0.02, -1.45], cpillar: 0.12,
    top: [[2.47, 0.32], [2.55, 0.5], [2.53, 0.78], [2.28, 0.95], [1.55, 1.05], [-2.38, 1.08], [-2.52, 1.0], [-2.55, 0.5], [-2.47, 0.32]],
    glass: [[-2.48, 1.06], [1.6, 1.03], [0.55, 1.72], [-2.38, 1.76]] },
  pickup: { L: 5.7, W: 2.0, r: 0.39, axle: [1.85, -1.75], belt: 1.24, head: 1.0, tail: 1.0, pillars: [], cpillar: 0.1, bed: [-2.78, -0.48],
    top: [[2.78, 0.42], [2.85, 0.62], [2.84, 1.05], [2.66, 1.17], [1.2, 1.24], [-2.80, 1.24], [-2.85, 1.2], [-2.85, 0.6], [-2.78, 0.42]],
    glass: [[-0.40, 1.22], [1.25, 1.21], [0.55, 1.86], [-0.36, 1.88]] },
};
export const KINDS = Object.keys(BODIES);
const TUMBLE = 0.15;                           // the glasshouse leans in by this share of the half-width at the roof

/* the outline's u at height y on the nose (side +1) or the tail (side −1) */
export function faceU(B, y, side) {
  const t = B.top, pts = side > 0 ? t.slice(0, 5) : t.slice(-5).reverse();
  for (let i = 0; i < pts.length - 1; i++) { const [u0, y0] = pts[i], [u1, y1] = pts[i + 1]; if ((y - y0) * (y - y1) <= 0 && y1 !== y0) return u0 + (u1 - u0) * (y - y0) / (y1 - y0); }
  return side > 0 ? t[0][0] : t[t.length - 1][0];
}
const roofY = B => Math.max(B.glass[2][1], B.glass[3][1]);
const halfAt = (B, y, hw) => y <= B.belt ? hw : hw * (1 - TUMBLE * Math.min(1, (y - B.belt) / (roofY(B) - B.belt)));
function lean(g, B, hw) {                      // narrow everything above the belt toward the roof
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const y = p.getY(i); if (y > B.belt) p.setX(i, p.getX(i) * halfAt(B, y, 1)); }
  g.computeVertexNormals();
}
/** a side profile (u, y points) pushed out across the car's width w, centred, nose toward −z */
function extrude(pts, w, bevel) {
  const s = new THREE.Shape(pts.map(([u, y]) => new THREE.Vector2(u, y)));
  const g = new THREE.ExtrudeGeometry(s, { depth: w - 2 * bevel, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelOffset: -bevel, bevelSegments: 1, steps: 1, curveSegments: 4 });
  g.rotateY(Math.PI / 2);                      // shape x (u) → −z, extrusion → +x
  g.translate(-(w - 2 * bevel) / 2, 0, 0);
  return g;
}
const tint = (g, c) => { const col = new THREE.Color(c), n = g.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) { a[i * 3] = col.r; a[i * 3 + 1] = col.g; a[i * 3 + 2] = col.b; } g.setAttribute('color', new THREE.BufferAttribute(a, 3)); return g; };
const boxAt = (x0, y0, z0, x1, y1, z1) => { const g = new THREE.BoxGeometry(Math.abs(x1 - x0), Math.abs(y1 - y0), Math.abs(z1 - z0)); g.translate((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); return g; };
/** a thin strip from one point to another (a pillar), t thick across, d deep */
function strip(a, b, t, d) {
  const dir = new THREE.Vector3().subVectors(b, a), len = dir.length();
  const g = new THREE.BoxGeometry(d, len, t); g.translate(0, len / 2, 0);
  g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.normalize())); g.translate(a.x, a.y, a.z);
  return g;
}

const CACHE = {};
/** the three geometries of a body (paint, glass, trim) and its size */
export function bodyParts(kind) {
  if (CACHE[kind]) return CACHE[kind];
  const B = BODIES[kind], hw = B.W / 2, paint = [], glass = [], trim = [];
  // the lower body: along the bottom from the tail to the nose, arches over both wheels
  const ground = B.top[0][1], ar = B.r + 0.07, low = [B.top[B.top.length - 1]];
  const add = q => { const l = low[low.length - 1]; if (Math.abs(l[0] - q[0]) > 1e-4 || Math.abs(l[1] - q[1]) > 1e-4) low.push(q); };
  for (const c of [B.axle[1], B.axle[0]]) { add([c - ar, ground]); for (let i = 0; i <= 6; i++) { const a = Math.PI - i / 6 * Math.PI; add([c + Math.cos(a) * ar, Math.max(ground, B.r + Math.sin(a) * ar)]); } add([c + ar, ground]); }
  for (const q of B.top.slice(0, -1)) add(q);
  const body = extrude(low, B.W, 0.06); paint.push(body);
  // the glasshouse, a little inside the body at the belt, leaning in
  const gl = extrude(B.glass, B.W - 0.07, 0.03); lean(gl, B, hw); glass.push(gl);
  // the roof panel, the pillars
  const [gr, gf, rf, rr] = B.glass, ry = roofY(B);
  const roofG = extrude([[rr[0] + 0.03, ry - 0.06], [rf[0] - 0.02, ry - 0.06], [rf[0] - 0.06, ry + 0.012], [rr[0] + 0.06, ry + 0.012]], B.W - 0.06, 0.02);
  lean(roofG, B, hw); paint.push(roofG);
  for (const s of [-1, 1]) {
    const at = (u, y, k = 0.004) => new THREE.Vector3(s * (halfAt(B, y, hw - 0.035) + k), y, -u);
    paint.push(strip(at(gf[0] - 0.02, B.belt), at(rf[0], ry - 0.02), 0.05, 0.08));                    // A-pillar
    paint.push(strip(at(gr[0] + 0.02, B.belt), at(rr[0], ry - 0.02), 0.05, B.cpillar));               // C/D-pillar
    for (const u of B.pillars) { const g = boxAt(-0.04, B.belt - 0.02, -u - 0.06, 0.04, ry - 0.03, -u + 0.06); g.translate(s * (hw - 0.05), 0, 0); lean(g, B, hw); paint.push(g); }
    trim.push(tint(boxAt(s * (hw + 0.004), ground, -(B.axle[0] - ar - 0.02), s * (hw - 0.1), ground + 0.12, -(B.axle[1] + ar + 0.02)), '#1f1f1f'));   // the sill between the arches
    paint.push(boxAt(s * (hw - 0.02), B.belt + 0.04, -(gf[0] - 0.22), s * (hw + 0.16), B.belt + 0.17, -(gf[0] - 0.02)));  // mirror
    // the lamps, the plates
    const hu = faceU(B, B.head, 1), tu = faceU(B, B.tail, -1);
    trim.push(tint(boxAt(s * (hw - 0.62), B.head - 0.06, -hu + 0.07, s * (hw - 0.16), B.head + 0.06, -hu - 0.012), '#e6e4dc'));
    trim.push(tint(boxAt(s * (hw - 0.5), B.tail - 0.07, -tu - 0.07, s * (hw - 0.1), B.tail + 0.07, -tu + 0.012), '#8e1712'));
    // the wheels: tyre, rim; a dark well inside each arch
    for (const c of B.axle) {
      const ty = new THREE.CylinderGeometry(B.r, B.r, 0.22, 14); ty.rotateZ(Math.PI / 2); ty.translate(s * (hw - 0.13), B.r, -c); trim.push(tint(ty, '#141414'));
      const rim = new THREE.CylinderGeometry(B.r * 0.6, B.r * 0.6, 0.232, 12); rim.rotateZ(Math.PI / 2); rim.translate(s * (hw - 0.13), B.r, -c); trim.push(tint(rim, '#a4a6a7'));
    }
  }
  for (const c of B.axle) trim.push(tint(boxAt(-hw + 0.26, B.r - 0.05, -c - ar, hw - 0.26, B.r + ar - 0.02, -c + ar), '#0e0e0e'));
  const hu = faceU(B, B.head - 0.2, 1), tu = faceU(B, B.tail - 0.24, -1);
  trim.push(tint(boxAt(-hw + 0.55, B.head - 0.16, -hu + 0.05, hw - 0.55, B.head + 0.02, -hu - 0.012), '#1d1f20'));       // grille
  trim.push(tint(boxAt(-0.26, B.head - 0.36, -faceU(B, B.head - 0.3, 1) + 0.04, 0.26, B.head - 0.24, -faceU(B, B.head - 0.3, 1) - 0.01), '#e9e9e2'));
  trim.push(tint(boxAt(-0.26, B.tail - 0.3, -tu - 0.04, 0.26, B.tail - 0.18, -tu + 0.01), '#e9e9e2'));
  if (B.rails) for (const s of [-1, 1]) trim.push(tint(boxAt(s * (hw * 0.72) - 0.03, ry + 0.01, -(rf[0] - 0.1), s * (hw * 0.72) + 0.03, ry + 0.06, -(rr[0] + 0.1)), '#2a2a2a'));
  if (B.bed) trim.push(tint(boxAt(-hw + 0.12, B.belt - 0.004, -B.bed[1], hw - 0.12, B.belt + 0.006, -B.bed[0]), '#1b1b1b'));
  const out = { B, geo: { paint: mergeGeoms(paint), glass: mergeGeoms(glass), trim: mergeGeoms(trim) } };
  return CACHE[kind] = out;
}


/* ── the world's cars: four of the bodies, each fitted to the size a car of its kind has here ── */
const BODY_OF = ['sedan', 'compact', 'suv', 'pickup'];
const GLASS = [0.022, 0.03, 0.036], RAW = {};
/** the shape far off: the same outline with no roundings — the body, the glass band, the roof, the wheels as dark discs */
function plainParts(name, wheels) {
  const B = BODIES[name], hw = B.W / 2, ry = roofY(B), paint = [], glass = [], trim = [], low = [B.top[B.top.length - 1], ...B.top.slice(0, -1)];
  paint.push(extrude(low, B.W, 0));
  const gl = extrude(B.glass, B.W - 0.07, 0); lean(gl, B, hw); glass.push(gl);
  const [gr, , rf, rr] = B.glass, roof = extrude([[rr[0], ry - 0.05], [rf[0], ry - 0.05], [rf[0] - 0.04, ry + 0.012], [rr[0] + 0.04, ry + 0.012]], B.W - 0.06, 0); lean(roof, B, hw); paint.push(roof);
  const face = (x0, y0, x1, y1, z, c, back) => { const g = new THREE.PlaneGeometry(x1 - x0, y1 - y0); if (!back) g.rotateY(Math.PI); g.translate((x0 + x1) / 2, (y0 + y1) / 2, z); trim.push(tint(g, c)); };
  const hu = faceU(B, B.head, 1), tu = faceU(B, B.tail, -1);
  for (const s of [-1, 1]) {
    face(Math.min(s * (hw - 0.62), s * (hw - 0.16)), B.head - 0.06, Math.max(s * (hw - 0.62), s * (hw - 0.16)), B.head + 0.06, -hu - 0.012, '#e6e4dc', false);
    face(Math.min(s * (hw - 0.5), s * (hw - 0.1)), B.tail - 0.07, Math.max(s * (hw - 0.5), s * (hw - 0.1)), B.tail + 0.07, -tu + 0.012, '#8e1712', true);
    if (wheels) for (const c of B.axle) { const g = new THREE.CircleGeometry(B.r + 0.03, 12); g.rotateY(s * Math.PI / 2); g.translate(s * (hw + 0.012), B.r, -c); trim.push(tint(g, '#141414')); const q = new THREE.CircleGeometry(B.r * 0.6, 10); q.rotateY(s * Math.PI / 2); q.translate(s * (hw + 0.018), B.r, -c); trim.push(tint(q, '#a4a6a7')); }
  }
  if (B.bed) trim.push(tint(boxAt(-hw + 0.12, B.belt - 0.004, -B.bed[1], hw - 0.12, B.belt + 0.006, -B.bed[0]), '#1b1b1b'));
  void gr; return { B, geo: { paint: mergeGeoms(paint), glass: mergeGeoms(glass), trim: mergeGeoms(trim) } };
}
/** one geometry of a car of this kind — lod 0 near (its arches, pillars, mirrors, round wheels), 1 some way off, 2 far — nose to −z, on
    its wheels at y 0: `color` its own colours (white where the paint goes), `paint` 1 there and 0 elsewhere */
export function carBody(kind, lod = 0) {
  const key = kind + '_' + lod; if (RAW[key]) return RAW[key];
  if (lod < 2) {                                                                       // (carloft.js: a skin over stations along the car; nose to −z here)
    const G = loft(kind, lod === 0), [L, W, H] = loftSize(kind), [Ln, Wd, , , roof] = CAR_SHAPES[kind], sx = Wd / W, sz = Ln / L, sy = roof / H, n = G.own.length, p = new Float32Array(3 * n), m = new Float32Array(3 * n), side = Wd / 2 + 0.04;
    for (let i = 0; i < n; i++) { p[3 * i] = Math.max(-side, Math.min(side, G.position[3 * i + 2] * sx)); p[3 * i + 1] = Math.max(0, G.position[3 * i + 1] * sy); p[3 * i + 2] = -G.position[3 * i] * sz; const a = G.normal[3 * i + 2] / sx, b = G.normal[3 * i + 1] / sy, c = -G.normal[3 * i] / sz, l = Math.hypot(a, b, c) || 1; m[3 * i] = a / l; m[3 * i + 1] = b / l; m[3 * i + 2] = c / l; }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(m, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(G.color, 3)); g.setAttribute('paint', new THREE.Float32BufferAttribute(G.own, 1)); g.setIndex(G.index); return RAW[key] = g;
  }
  const name = BODY_OF[kind], { B, geo } = lod === 0 ? bodyParts(name) : plainParts(name, lod === 1), [Ln, Wd, , , roof] = CAR_SHAPES[kind], sx = Wd / B.W, sz = Ln / B.L, sy = roof / (roofY(B) + 0.012), pos = [], nor = [], col = [], own = [];
  for (const k of ['paint', 'glass', 'trim']) {
    const g = geo[k], p = g.attributes.position, n = g.attributes.normal, c = g.attributes.color, ix = g.index;
    for (let q = 0; q < (ix ? ix.count : p.count); q++) {
      const v = ix ? ix.getX(q) : q; const X = p.getX(v) * sx, side = Wd / 2 + 0.04; pos.push(Math.max(-side, Math.min(side, X)), Math.max(0, p.getY(v) * sy), p.getZ(v) * sz);   // (its mirrors folded to 4 cm: who squeezes past it touches what stops him)
      const a = n.getX(v) / sx, b = n.getY(v) / sy, d = n.getZ(v) / sz, l = Math.hypot(a, b, d) || 1; nor.push(a / l, b / l, d / l);
      if (k === 'paint') col.push(1, 1, 1); else if (k === 'glass') col.push(...GLASS); else col.push(c.getX(v), c.getY(v), c.getZ(v)); own.push(k === 'paint' ? 1 : 0);
    }
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('paint', new THREE.Float32BufferAttribute(own, 1));
  return RAW[key] = g;
}
/** a car some two hundred metres off, twenty pixels long: its body, and the glass and the roof over it (20 triangles; one for all of them, a saloon's size) */
export function carDot() {
  if (RAW.dot) return RAW.dot; const [Ln, Wd, sill, belt, roof] = CAR_SHAPES[0], w = Wd / 2, h = Ln / 2, pos = [], nor = [], col = [], own = [];
  const face = (q, n, paint) => { for (const v of [0, 1, 2, 0, 2, 3]) { pos.push(...q[v]); nor.push(...n); col.push(...(paint ? [1, 1, 1] : GLASS)); own.push(paint ? 1 : 0); } };
  const box = (x, y0, y1, z0, z1, sides) => { face([[-x, y0, z1], [x, y0, z1], [x, y1, z1], [-x, y1, z1]], [0, 0, 1], sides); face([[x, y0, z0], [-x, y0, z0], [-x, y1, z0], [x, y1, z0]], [0, 0, -1], sides); face([[x, y0, z1], [x, y0, z0], [x, y1, z0], [x, y1, z1]], [1, 0, 0], sides); face([[-x, y0, z0], [-x, y0, z1], [-x, y1, z1], [-x, y1, z0]], [-1, 0, 0], sides); face([[-x, y1, z1], [x, y1, z1], [x, y1, z0], [-x, y1, z0]], [0, 1, 0], true); };
  box(w, sill, belt, -h, h, true); box(w - 0.14, belt, roof, -0.2 * Ln, 0.37 * Ln, false);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('paint', new THREE.Float32BufferAttribute(own, 1));
  return RAW.dot = g;
}
/** where a car of this kind has its lamps: { hx, hy, hz, tx, ty, tz } (to one side; the other is its mirror) */
export function lampsOf(kind) {
  const l = loftLamps(kind), [L, W, H] = loftSize(kind), [Ln, Wd, , , roof] = CAR_SHAPES[kind], sx = Wd / W, sz = Ln / L, sy = roof / H; return { hx: l.hx * sx, hy: l.hy * sy, hz: l.hz * sz, tx: l.tx * sx, ty: l.ty * sy, tz: l.tz * sz };
}
/** the material they wear: a car's own colour tints its paint and nothing else (glass, tyres and lamps keep theirs) */
export function carMaterial(more = {}) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.30, metalness: 0.2, ...more });
  m.onBeforeCompile = sh => { sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float paint;').replace('#include <color_vertex>', `#include <color_vertex>
#ifdef USE_INSTANCING_COLOR
	vColor.xyz = color.xyz * mix( vec3( 1.0 ), instanceColor.xyz, max( paint, 0.0 ) );
#endif
	vPaint = paint;`).replace('attribute float paint;', 'attribute float paint;\nvarying float vPaint;');
    // (its glass and lamps mirror the sky as panes do, its paint as a waxed skin, its tyres not at all)
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vPaint;').replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n\troughnessFactor = vPaint < -0.5 ? 0.06 : vPaint > 0.5 ? roughness : 0.82;').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n\tmetalnessFactor *= step( 0.5, vPaint );'); };
  m.customProgramCacheKey = () => 'car paint 2';
  return m;
}
