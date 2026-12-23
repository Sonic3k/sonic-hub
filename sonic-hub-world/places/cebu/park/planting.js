/* What grows in the park: the trees where the map has them, palms, hedges, strap-leaved beds, ferns, pots, tufts of grass
   and the leaves that have fallen. The leaves are the engine's (engine/plants.js: sprays on cards, one sheet of drawn
   pictures, a little wind); the strap leaves, the fans of the travellers' palms and the grass are bent strips made here. */
import * as THREE from 'three';
import { rng } from '../../../engine/tex.js';
import { plantMaterial, treeUnit, treeAt, palmHead, palmAt, shrubAt } from '../../../engine/plants.js';
import { swarm, thing, paint } from './kit.js';
import { P, mk } from './mat.js';
import { feathery, broadleaved, spreading, tall, canopy, crown, through, SIZE, open, tiered } from './trees.js';
import { clipped, clippedMat, ball, sphere } from './hedges.js';
import { height, toE } from './lay.js';

/** a green drawn towards grey, as his pictures measure it (what is no leaf stays nearly as it is) */
const dull = own => (sh, r) => { own(sh, r); sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n\t{ float leafy = smoothstep( 0.02, 0.2, ( diffuseColor.g - max( diffuseColor.r, diffuseColor.b ) ) / max( diffuseColor.g, 0.001 ) ); diffuseColor.rgb = mix( diffuseColor.rgb, mix( vec3( dot( diffuseColor.rgb, vec3( 0.2126, 0.7152, 0.0722 ) ) ), diffuseColor.rgb, 0.72 ) * 0.62, leafy ); }'); };
/** the engine's leaves under the park's own light */
export const leaves = () => mk('leaves', () => { const p = plantMaterial(), m = p.clone(); m.color.set('#ffffff'); m.onBeforeCompile = dull(through(p)); m.customProgramCacheKey = () => 'cebu leaves, dull'; m.userData = { ...m.userData, plants: true }; return m; });

const _c = new THREE.Color(), lin = c => { _c.set(c); return [_c.r, _c.g, _c.b]; }, green = c => { const [r, g, b] = lin(c); return [r * 0.82, g * 0.66, b * 1.35 + 0.006]; };          // (green: a leaf's colour as his pictures measure them, duller than one draws it)
/** bent strips as one geometry, each { p: [[x, y, z], …] its middle line, w(t) its half width, s: [x, y, z] the way across, c: [r, g, b] foot, c2 tip, fold: how far its edges stand over its middle } */
export function strips(list) {
  const pos = [], col = [], idx = [];
  for (const L of list) { const n = L.p.length, s0 = pos.length / 3; L.p.forEach((q, i) => { const t = i / (n - 1), w = L.w(t), c = [0, 1, 2].map(k => L.c[k] + ((L.c2 || L.c)[k] - L.c[k]) * t), f = (L.fold || 0) * w; for (const e of [-1, 0, 1]) { pos.push(q[0] + L.s[0] * w * e, q[1] + L.s[1] * w * e + (e ? f : 0), q[2] + L.s[2] * w * e); const m = e ? 1 : 0.82; col.push(c[0] * m, c[1] * m, c[2] * m); } }); for (let i = 0; i + 1 < n; i++) for (const e of [0, 1]) { const a = s0 + i * 3 + e, b = a + 3; idx.push(a, a + 1, b, a + 1, b + 1, b); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals();
  const N = g.attributes.normal; for (let i = 0; i < N.count; i++) { const f = N.getY(i) < 0 ? -1 : 1, x = N.getX(i) * f, y = N.getY(i) * f + 0.55, z = N.getZ(i) * f, l = Math.hypot(x, y, z); N.setXYZ(i, x / l, y / l, z / l); } return g;                              // (lit from above, whichever way a strip was wound)
}
const arch = (az, out, up, droop, n = 6, x = 0, z = 0) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n, r = out * (t * 0.45 + t * t * 0.55), y = up * Math.sin(t * Math.PI * 0.62) - droop * t * t * t; return [x + Math.cos(az) * r, Math.max(0.005, y), z + Math.sin(az) * r]; });
const cache = new Map(), once = (k, f) => { let v = cache.get(k); if (!v) cache.set(k, v = f()); return v; };

/** a clump of strap leaves (spider lily and its kin): h tall, r wide */
export const strapClump = (seed = 1, tint = '#4f7a2e') => once('strap' + seed + tint, () => { const R = rng(seed), a = green(tint), n = 17; return strips(Array.from({ length: n }, (_, i) => {
  /* each rises nearly straight out of the common foot, the inner ones steeper, and bends over towards its tip; an old one here and there lies low */
  const az = i * 2.39996 + R(), old = i >= n - 3, L = 0.72 * (0.75 + R() * 0.45), e0 = old ? 0.6 : 1.45 - 0.75 * i / n - R() * 0.12, bend = (old ? 1.5 : 0.35 + R() * 0.6), l = 0.62 + R() * 0.5, p = [[Math.cos(az) * 0.03, 0.005, Math.sin(az) * 0.03]], N = 4; for (let k = 0; k < N; k++) { const t = (k + 0.5) / N, e = e0 - bend * t * t, q = p[k]; p.push([q[0] + Math.cos(az) * Math.cos(e) * L / N, Math.max(0.01, q[1] + Math.sin(e) * L / N), q[2] + Math.sin(az) * Math.cos(e) * L / N]); }
  return { p, w: t => 0.021 * (0.7 + 0.6 * Math.sin(t * 2.4)) * (1 - Math.pow(t, 3.4) * 0.97), s: [-Math.sin(az), 0, Math.cos(az)], c: a.map(v => v * l * 0.5), c2: a.map(v => v * l * 1.3), fold: 0.5 }; })); });
/** a tuft of grass */
export const tuft = (seed = 1, tint = '#6f8238') => once('tuft' + seed + tint, () => {
  const R = rng(seed + 40), a = green(tint), pos = [], col = [], idx = []; for (let i = 0; i < 13; i++) { const az = i * 2.39996 + R(), l = 0.6 + R() * 0.7, c = Math.cos(az), s = Math.sin(az), h = 0.05 + R() * 0.06, o = 0.03 + R() * 0.05, x = (R() - 0.5) * 0.13, z = (R() - 0.5) * 0.13, w = 0.0032, k = pos.length / 3; pos.push(x - s * w, 0, z + c * w, x + s * w, 0, z - c * w, x + c * o * 0.4, h * 0.72, z + s * o * 0.4, x + c * o, h * 0.86, z + s * o); for (const f of [0.55, 0.55, 1, 1.35]) col.push(...a.map(v => v * l * f)); idx.push(k, k + 1, k + 2, k, k + 2, k + 3); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setAttribute('normal', new THREE.Float32BufferAttribute(Array.from({ length: pos.length / 3 }, () => [0, 1, 0]).flat(), 3)); g.setIndex(idx); return g;
});
/** fronds of a fern: a midrib with leaflets that shorten to its tip */
export const fernGeo = (seed = 1, tint = '#4c7d33') => once('fern' + seed, () => {
  const R = rng(seed + 9), a = green(tint), out = []; for (let i = 0; i < 15; i++) { const az = i * 2.39996 + R(), p = arch(az, 0.5 + R() * 0.16, 0.42 + R() * 0.16, 0.36, 9), l = 0.6 + R() * 0.6, s = [-Math.sin(az), 0, Math.cos(az)], f = [Math.cos(az), 0, Math.sin(az)]; out.push({ p, w: () => 0.004, s, c: a.map(v => v * 0.4) }); for (let k = 1; k < 9; k++) for (const e of [-1, 1]) { const q = p[k], w = 0.11 * Math.sin((k / 9.6) * Math.PI * 0.86 + 0.5); out.push({ p: [q, [q[0] + s[0] * e * w + f[0] * 0.03, q[1] - 0.012, q[2] + s[2] * e * w + f[2] * 0.03]], w: t => 0.017 * (1 - t * 0.85), s: f, c: a.map(v => v * l), c2: a.map(v => v * l * 1.25) }); } } return strips(out);
});
/** a travellers' palm: a fan of great leaves in one plane (along x), torn at their edges */
export const travellers = (seed = 1) => once('trav' + seed, () => {
  const R = rng(seed + 70), a = green('#6b963f'), st = green('#b8c070'), out = []; for (let i = 0; i < 13; i++) { const an = (i / 12 - 0.5) * 2.5, sx = Math.sin(an), cy = Math.cos(an), L = 1.7 + R() * 0.35, tip = 1.35 + R() * 0.4, z = (R() - 0.5) * 0.12, P0 = [sx * 0.1, 1.0, z], P1 = [sx * L, 1.0 + cy * L, z], pts = Array.from({ length: 8 }, (_, k) => { const t = k / 7; return [P1[0] + sx * tip * t, P1[1] + cy * tip * t - 0.5 * t * t * Math.abs(sx), z + (R() - 0.5) * 0.06 + 0.1 * t * t]; }), l = 0.7 + R() * 0.5;
    out.push({ p: [P0, [(P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2, z], P1], w: () => 0.032, s: [cy, -sx, 0], c: st }); out.push({ p: pts, w: t => 0.3 * Math.pow(Math.sin(Math.min(1, t * 1.02 + 0.06) * Math.PI), 0.55) + 0.01, s: [cy * 0.92, -sx * 0.92, 0.38 * (i % 2 ? 1 : -1)], c: a.map(v => v * l * 0.8), c2: a.map(v => v * l * 1.2), fold: 0.12 }); } return strips(out);
});
/** upright spears (mother-in-law's tongue): 70 cm */
export const spearsGeo = (seed = 1) => once('spears' + seed, () => { const R = rng(seed + 90), a = green('#6f8f55'), out = []; for (let i = 0; i < 9; i++) { const az = i * 2.39996 + R(), o = 0.03 + R() * 0.09, H = 0.42 + R() * 0.3, ln = 0.05 + R() * 0.12, tw = R() * 6.28, l = 0.7 + R() * 0.5; out.push({ p: Array.from({ length: 6 }, (_, k) => { const t = k / 5; return [Math.cos(az) * (o + ln * t * t), H * t, Math.sin(az) * (o + ln * t * t)]; }), w: t => 0.026 * Math.sin(Math.min(1, 0.32 + t * 0.7) * Math.PI) + 0.003, s: [Math.cos(tw), 0, Math.sin(tw)], c: a.map(v => v * l * 0.7), c2: a.map(v => v * l * 1.25), fold: 0.5 }); } return strips(out); });
/** a small plant of paddle leaves for a pot or a jar */
export const paddles = (seed = 1, tint = '#4a7f3a') => once('pad' + seed + tint, () => { const R = rng(seed + 20), a = green(tint), out = []; for (let i = 0; i < 13; i++) { const az = i * 2.39996 + R(), p = arch(az, 0.24 + R() * 0.16, 0.5 + R() * 0.4, 0.1, 6), l = 0.7 + R() * 0.6, s = [-Math.sin(az), 0, Math.cos(az)]; out.push({ p: p.slice(0, 4), w: () => 0.006, s, c: a.map(v => v * 0.7) }); out.push({ p: p.slice(3), w: t => 0.055 * Math.sin(Math.min(1, t + 0.05) * Math.PI) + 0.002, s, c: a.map(v => v * l), c2: a.map(v => v * l * 1.2), fold: 0.25 }); } return strips(out); });

/* ── the trees ── */
/** each kind's shape and size as it is drawn (its crown's radius, its height), a few shapes a kind; and what it wears */
const KIND = {
  fig: { r: SIZE.fig[0], h: SIZE.fig[1], of: [() => spreading(1), () => spreading(2)], mat: canopy }, glossy: { r: SIZE.broad[0], h: SIZE.broad[1], of: [() => broadleaved(3)], mat: canopy }, round: { r: 1, h: 2.05, of: [() => treeAt('round', { h: 2.05, r: 1, tint: '#6b7759', cards: 70, seed: 7 })], mat: leaves },
  tiered: { r: SIZE.tiered[0], h: SIZE.tiered[1], of: [() => tiered(1), () => tiered(2)], mat: canopy },
  open: { r: SIZE.open[0], h: SIZE.open[1], of: [() => open(1), () => open(2), () => open(3)], mat: canopy },
  tall: { r: SIZE.tall[0], h: SIZE.tall[1], of: [() => tall(1), () => tall(2)], mat: canopy },
  rain: { r: SIZE.rain[0], h: SIZE.rain[1], of: [() => feathery(1), () => feathery(2)], mat: canopy }, broad: { r: SIZE.broad[0], h: SIZE.broad[1], of: [() => broadleaved(1), () => broadleaved(2)], mat: canopy },
};
/** the trees of a list [[x, z, r, h, kind], …], instanced by kind and shape, each on the ground under it */
export function trees(parent, list, name, walk) {
  const by = new Map(), R = rng(17); list.forEach((t, i) => { const K = KIND[t[4]], k = t[4] + (i % K.of.length); if (!by.has(k)) by.set(k, [K, i % K.of.length, []]); by.get(k)[2].push(t); });
  const M4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), p = new THREE.Vector3(), s = new THREE.Vector3();
  for (const [k, [K, i0, l]] of by) {
    const m = new THREE.InstancedMesh(once('unit ' + k, K.of[i0]), K.mat(), l.length); m.name = name + ' ' + k; m.castShadow = true; m.receiveShadow = false; m.matrixAutoUpdate = false;
    l.forEach(([x, z, r, h], i) => { q.setFromAxisAngle(up, R() * 6.283); M4.compose(p.set(x, height(x, z) + 0.03, z), q, s.set(r / K.r, h / K.h, r / K.r)); m.setMatrixAt(i, M4); const f = 0.84 + R() * 0.3; m.setColorAt(i, _c.setRGB(f * (0.96 + R() * 0.1), f, f * (0.9 + R() * 0.1))); if (walk) walk.turned.push([7, x, z, 1, 0, 0, 0, Math.min(0.55, 0.05 + r * 0.04), height(x, z), height(x, z) + 3]); });
    m.computeBoundingSphere(); m.computeBoundingBox(); parent.add(m);
  }
}
/* ── palms ── */
const royal = (h, slim, old = false) => thing(b => {
  const k = paint(slim ? '#8f8c82' : '#a9a598'), g = paint('#78905c', 'satin'), r = slim ? 0.11 : 0.2, prof = []; for (let i = 0; i <= 14; i++) { const t = i / 14; prof.push([r * (1.25 - 0.45 * t + 0.22 * Math.sin(t * 3)), h * t]); } b.lathe(k, prof, 0, 0, 0, { seg: 12 });
  for (let i = 1; i < h / 0.24; i++) { const y = i * 0.24, t = y / h, q = r * (1.25 - 0.45 * t + 0.22 * Math.sin(t * 3)); b.cyl(paint('#8b877b'), 0, y, 0, q * 1.03, 0.016, { seg: 12, open: true }); } b.lathe(g, [[r * 0.86, h - 0.02], [r * 0.98, h + 0.25], [r * 0.7, h + 0.9], [r * 0.45, h + 1.3], [0, h + 1.35]], 0, 0, 0, { seg: 12 });
  b.put(canopy(), crown(slim), 0, h + (slim ? 0.72 : 1.15), 0);
  /* last year's leaves, dry, hanging down the trunk (IMG_5132) */
  if (old) { const R = rng(77), c = lin('#97836d'), out = []; for (let i = 0; i < 9; i++) { const a = i * 2.39996, o = r * 0.8 + R() * 0.08, l = 1.0 + R() * 1.1; out.push({ p: Array.from({ length: 6 }, (_, k) => { const t = k / 5; return [Math.cos(a) * (o + 0.16 * Math.sin(t * 2.6)), h + 0.55 - l * t, Math.sin(a) * (o + 0.16 * Math.sin(t * 2.6))]; }), w: t => 0.11 * (1 - 0.6 * t), s: [-Math.sin(a), 0, Math.cos(a)], c, c2: c.map(v => v * 0.75), fold: 0.4 }); } b.put(P.leaf(), strips(out)); }
});
/** royal palms (ringed grey trunks, a green shaft under the fronds) and slim foxtails: at [[x, z, h?, last year's leaves on it?], …] */
export function palms(parent, list, name, walk, slim = false) { const h = slim ? 4.2 : 6.6, u = once('royal' + slim, () => royal(h, slim)), R = rng(slim ? 5 : 6); const turn = list.map(() => R() * 360); swarm(parent, u, list.filter(p => !p[3]).map(([x, z, H]) => [x, height(x, z) + 0.05, z, R() * 360, (H || h) / h * (0.95 + R() * 0.1)]), name); if (list.some(p => p[3])) swarm(parent, once('royal old', () => royal(h, slim, true)), list.filter(p => p[3]).map(([x, z, H], i) => [x, height(x, z) + 0.05, z, turn[i], (H || h) / h]), name); if (walk) for (const [x, z] of list) walk.turned.push([8, x, z, 1, 0, 0, 0, slim ? 0.15 : 0.25, height(x, z), height(x, z) + 3]); }
/** a foxtail as they stand round Avida's pool (IMG_4636, 5152): a slim grey trunk ringed close, a long smooth shaft, green or with a sheath of last year's bark peeling off it, plumes that hang */
const foxtail = peel => thing(b => {
  const h = 2.8, r = 0.105, k = paint('#8c867b'), at = t => r * (1.24 - 0.5 * t + 0.16 * Math.sin(t * 3)), prof = Array.from({ length: 13 }, (_, i) => [at(i / 12), h * i / 12]); b.lathe(k, prof, 0, 0, 0, { seg: 14 }); for (let y = 0.09, i = 0; y < h; y += 0.075 + (i++ * 7 % 5) * 0.012) b.cyl(paint(i % 3 ? '#5f594f' : '#6f695e'), 0, y, 0, at(y / h) * 1.035, 0.013, { seg: 14, open: true, cast: false });
  if (peel) { b.lathe(paint('#c8a98c', 'satin'), [[0.088, h - 0.02], [0.108, h + 0.16], [0.1, h + 0.62], [0.082, h + 1.0]], 0, 0, 0, { seg: 14 }); b.lathe(paint('#5b4636'), [[0.084, h + 0.98], [0.1, h + 1.06], [0.088, h + 1.2], [0.05, h + 1.34], [0, h + 1.36]], 0, 0, 0, { seg: 12 }); for (const [a, l] of [[0.6, 0.55], [2.9, 0.4]]) b.bar(paint('#b8987a', 'cloth'), Math.cos(a) * 0.1, h + 0.95, Math.sin(a) * 0.1, Math.cos(a) * 0.2, h + 0.95 - l, Math.sin(a) * 0.2, 0.07, { t2: 0.006 }); }
  else { b.lathe(paint('#8d9c79', 'satin'), [[0.08, h - 0.02], [0.105, h + 0.12], [0.1, h + 0.5], [0.078, h + 1.0], [0.05, h + 1.32], [0, h + 1.36]], 0, 0, 0, { seg: 14 }); b.cyl(paint('#4d3b2e'), 0, h + 1.1, 0, 0.085, 0.12, { r2: 0.075, seg: 12 }); }
  b.put(canopy(), crown(true, peel ? 5 : 3), 0, h + 1.16, 0, 0, 1.2);
});
/** foxtails at [[x, z, trunk's height, y of the ground, peeling?], …] */
export function foxtails(parent, list, name, walk) { const R = rng(12); for (const q of [0, 1]) swarm(parent, once('foxtail' + q, () => foxtail(q)), list.filter(p => !!p[4] === !!q).map(([x, z, h, y]) => [x, y + h - 2.8, z, R() * 360, 1]), name); if (walk) for (const [x, z, , y] of list) walk.turned.push([8, x, z, 1, 0, 0, 0, 0.15, y, y + 3]); }
/** a fan palm (engine/plants.js palmAt) */
export const fan = (b, x, z, h, seed = 1) => { b.geo(leaves(), palmAt({ h, seed, at: [x, height(x, z), z], s: 0.8 })); b.post(x, z, 0.24, height(x, z), height(x, z) + 3); };

/* ── what the park's builders ask for ── */
export const plants = {
  fern(b, x, y, zs, size) { zs.forEach((z, i) => b.put(P.leaf(), fernGeo(1 + i % 3), x + ((i * 7) % 5 - 2) * 0.05, y, z, i * 67, size * (0.85 + (i * 3 % 4) * 0.1))); },
  pot(b, x, y, z, h, seed = 1) { for (const q of potOf()) b.put(q.mat, q.geo, x, y, z); b.put(P.leaf(), paddles(1 + seed % 4), x, y + 0.3, z, seed * 40, h / 1.1); b.post(x, z, 0.2, y, y + 1); },
  sprig(b, x, y, z, s) { b.put(P.leaf(), paddles(2), x, y, z, 30, s / 0.8); },
  /** a clipped hedge along x in the current frame */
  hedge(b, x0, z0, x1, z1, y, h, tint = '#8b9a3c', seed = 3) { const lx = Math.abs(x1 - x0) >= Math.abs(z1 - z0), w = Math.min(Math.abs(x1 - x0), Math.abs(z1 - z0)); b.geo(clippedMat(), clipped(lx ? [[x0, z0], [x1, z0], [x1, z1], [x0, z1]] : [[x0, z0], [x1, z0], [x1, z1], [x0, z1]], y, h, { tint, seed, inset: w * 0.24, long: lx })); b.solid(Math.min(x0, x1), y, Math.min(z0, z1), Math.max(x0, x1), y + h, Math.max(z0, z1)); },
  /** clipped greenery on any outline; a round bush */
  mass(b, ring, y, h, o = {}) { b.geo(clippedMat(), clipped(ring, y, h, o)); },
  bush(b, x, y, z, r, tint = '#7d8f3a', seed = 1) { b.put(clippedMat(), ball(r, { tint, seed }), x, y, z, seed * 47); b.post(x, z, r * 0.8, y, y + 2 * r); },
  /** a clump of long arching leaves; a stand of stiff upright spears, grey-green with yellowish edges */
  strap(b, x, y, z, ry, s = 1, seed = 0) { b.put(P.leaf(), strapClump(1 + seed % 2, '#6f8f3a'), x, y, z, ry, s * 1.15); },
  spears(b, x, y, z, ry, s = 0.6) { b.put(P.leaf(), spearsGeo(1 + (ry | 0) % 3), x, y, z, ry, s / 0.7); },
  /** a ball shorn smooth, as the gardeners keep them before Avida: y its foot */
  topiary(b, x, y, z, r, tint = '#8a9a4a', seed = 1) { b.put(clippedMat(), sphere(r, { tint, seed }), x, y, z, seed * 47); b.post(x, z, r * 0.85, 0, y + 2 * r); },
  shrub(b, x, y, z, r, tint = '#5d7a35', seed = 1) { b.geo(leaves(), shrubAt({ r, tint, seed, at: [x, y, z] })); },
};
let POT = null; const potOf = () => POT || (POT = thing(b => { b.lathe(paint('#dcdad2', 'satin'), [[0.13, 0], [0.19, 0.3], [0.21, 0.32], [0.21, 0.36], [0.18, 0.36], [0.17, 0.3], [0, 0.3]], 0, 0, 0, { seg: 18 }); }));

/** strap-leaved clumps, tufts, fallen leaves: many small things at [[x, z, scale?], …], each on the ground */
export function clumps(parent, list, name, tint = '#4f7a2e', y = 0.1) { const R = rng(list.length + 3), by = [[], []]; list.forEach(([x, z, s = 1], i) => by[i % 2].push([x, height(x, z) + y, z, R() * 360, [s * (0.85 + R() * 0.3), s * (0.8 + R() * 0.4), s * (0.85 + R() * 0.3)]])); by.forEach((l, k) => swarm(parent, [{ geo: strapClump(1 + k, tint), mat: P.leaf(), cast: false }], l, name)); }
export const tuftsAt = (parent, at, k = 0, name = 'yard grass') => swarm(parent, [{ geo: tuft(k + 1, ['#86a03a', '#9aa24c', '#708c34'][k]), mat: P.leaf(), cast: false }], at, name);
export function tufts(parent, list, name, y = 0.1) { const R = rng(list.length + 9), by = [[], [], []], C = ['#86a03a', '#98a34a', '#6b8a30']; list.forEach(([x, z, s = 1], i) => by[i % 3].push([x, height(x, z) + y, z, R() * 360, s * (0.7 + R() * 0.7)])); by.forEach((l, k) => swarm(parent, [{ geo: tuft(k + 1, C[k]), mat: P.leaf(), cast: false }], l, name)); }
const deadLeaf = k => once('dead' + k, () => { const c = [lin('#9c7a52'), lin('#b89c6c'), lin('#7a5c3e')][k]; return strips([{ p: [[-0.07, 0.012, 0], [-0.05, 0.006, 0.002], [-0.025, 0.004, 0.003], [0, 0.007, 0.002], [0.025, 0.014, 0], [0.048, 0.024, -0.002], [0.07, 0.036, -0.005]], w: t => 0.03 * Math.pow(Math.sin(Math.min(1, t * 1.02 + 0.02) * Math.PI), 0.75) * (1.12 - 0.4 * t), s: [0, 0, 1], c, c2: c.map(v => v * 1.2), fold: 0.3 }]); });
export function litter(parent, list, name, y = 0.13) { const R = rng(list.length + 1), by = [[], [], []]; list.forEach(([x, z, s = 1], i) => by[i % 3].push([x, height(x, z) + y, z, R() * 360, s * (0.7 + R() * 0.8)])); by.forEach((l, k) => swarm(parent, [{ geo: deadLeaf(k), mat: P.leaf(), cast: false }], l, name)); }
/** a dry leaf as long as a hand, cupped and rolled at its edges; three of them */
const greatLeaf = k => once('great' + k, () => {
  const R = rng(k + 610), c = [lin('#c09a74'), lin('#a07a5a'), lin('#d3b48c')][k], n = 7, m = 4, pos = [], col = [], idx = [], roll = [1.5, 2.3, 1.1][k], up = [0.035, 0.05, 0.02][k];
  for (let i = 0; i <= n; i++) { const t = i / n, w = 0.062 * Math.pow(Math.sin(Math.min(1, t * 0.96 + 0.05) * Math.PI), 0.7) * (1.15 - 0.4 * t) + 0.001; for (let j = -m / 2; j <= m / 2; j++) { const u = j / (m / 2), a = u * roll * 0.5, q = w / Math.max(0.3, roll * 0.5); pos.push((t - 0.5) * 0.17, 0.008 + up * Math.pow(Math.abs(t - 0.5) * 2, 1.6) + q * (1 - Math.cos(a)) + (R() - 0.5) * 0.004, Math.sin(a) * q); const f = (0.8 + 0.3 * R()) * (j ? 1 : 1.22) * (Math.abs(u) === 1 ? 0.82 : 1); col.push(c[0] * f, c[1] * f, c[2] * f); } }
  for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * (m + 1) + j; idx.push(a, a + 1, a + m + 1, a + 1, a + m + 2, a + m + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(col, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); const N = g.attributes.normal; for (let i = 0; i < N.count; i++) if (N.getY(i) < 0) N.setXYZ(i, -N.getX(i), -N.getY(i), -N.getZ(i)); return g;
});
export function greatLeaves(parent, list, name, y = 0.135) { const R = rng(list.length + 4), by = [[], [], []]; list.forEach(([x, z, s = 1], i) => by[i % 3].push([x, height(x, z) + y, z, R() * 360, s * (0.85 + R() * 0.65)])); by.forEach((l, k) => swarm(parent, [{ geo: greatLeaf(k), mat: P.leaf(), cast: false }], l, name)); }
export { toE };
