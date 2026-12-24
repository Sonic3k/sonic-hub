/* Shapes made beforehand for a building of its own in the city's streets (engine/city/building.js): a .glow file's shapes without its light
   (engine/glow.js: the same file; data/make/shapeset.py writes it), as ordinary meshes in ordinary materials, which the city then dresses in its
   own light. How much of the sky each corner sees past the building's own parts is in its tint already.

     const o = await shapes(base, 'thap-rua');       a Group; what stood there only for a time (nodes of the kind 'only', with `since` and `until`) is some of the triangles of its meshes
     showAt(o, '2010-01-01');                        … shown or not on a day                                                                      */
import * as THREE from 'three';
import { open, read, unstep, tips, picture } from '../glow.js';

const pics = new Map();
const pic = (url, opt) => { if (!pics.has(url)) pics.set(url, picture(url, opt)); return pics.get(url); };
/** base: folder of the file; o.pictures: folder of its pictures (default: the same) */
export async function shapes(base, name, o = {}) {
  const { head: h, buf, at } = read(await open(base + name + '.glow')), group = new THREE.Group(); group.name = name;
  const of = (q, k, T, c, n = q.nv) => ((q.z || '').includes(k) ? unstep(buf, at + q[k], T, n, c) : new T(buf, at + q[k], n * c));
  /* a part that only came and went (kind 'only') lies in the same mesh as what stood there always, and is left out of it on the other days; a part that moves (the hands of a clock) is a node of its own */
  const nodes = [], own = (h.nodes || []).map(n => { if (n.kind === 'only') return null; const g = new THREE.Group(); g.name = n.name; g.position.set(...n.at); g.userData.node = n; group.add(g); nodes.push(g); return g; });
  /* what wears the same picture in the same way is one mesh, whatever its colour and however large the picture lies on it: the colour goes into its corners, the size into their uv */
  const wear = h.mats.map(d => JSON.stringify([d.map || 0, d.clamp || 0, d.two || 0, d.alpha || 0, d.opacity ?? 0, d.depth || 0, d.emi || 0, d.flood || 0])), mats = new Map(), sets = new Map();
  await Promise.all(h.mats.map(async (d, i) => {
    if (mats.has(wear[i])) return; const m = new THREE.MeshStandardMaterial({ side: d.two ? THREE.DoubleSide : THREE.FrontSide, vertexColors: true }); mats.set(wear[i], m); m.name = d.id; if (d.emi) { m.emissive.setRGB(...d.emi); m.emissiveIntensity = 1; }
    if (d.alpha === 'cut') m.alphaTest = 0.5; else if (d.alpha === 'blend' || d.opacity != null) { m.transparent = true; m.opacity = d.opacity ?? 1; m.depthWrite = !!d.depth; }
    if (d.map) { m.map = await pic((o.pictures || base) + d.map + '.webp', { repeat: !d.clamp }); if (d.flood) m.emissiveMap = m.map; }
  }));
  for (const q of h.meshes) {
    const d = h.mats[q.mat], [tu, tv] = d.map && d.tile || [1, 1], C = d.color || [1, 1, 1], P = new Float32Array(q.nv * 3), p = of(q, 'p', Uint16Array, 3), [x0, y0, z0, x1, y1, z1] = q.box, s = [(x1 - x0) / 65535, (y1 - y0) / 65535, (z1 - z0) / 65535], node = q.node >= 0 ? h.nodes[q.node] : null, g = node && own[q.node], [ax, ay, az] = node && !g ? node.at : [0, 0, 0];
    for (let i = 0; i < P.length; i += 3) { P[i] = ax + x0 + p[i] * s[0]; P[i + 1] = ay + y0 + p[i + 1] * s[1]; P[i + 2] = az + z0 + p[i + 2] * s[2]; }
    const uv = new Float32Array(q.nv * 2), u = of(q, 'u', Uint16Array, 2), [u0, v0, u1, v1] = q.uvb; for (let i = 0; i < uv.length; i += 2) { uv[i] = (u0 + u[i] / 65535 * (u1 - u0)) / tu; uv[i + 1] = (v0 + u[i + 1] / 65535 * (v1 - v0)) / tv; }
    const N = of(q, 'n', Int8Array, 4), n3 = new Float32Array(q.nv * 3); for (let i = 0; i < q.nv; i++) for (let c = 0; c < 3; c++) n3[3 * i + c] = N[4 * i + c] / 127;
    const k = q.k != null ? of(q, 'k', Uint8Array, 3) : null, c = new Uint16Array(q.nv * 3); for (let i = 0; i < c.length; i++) c[i] = Math.min(65535, Math.round(C[i % 3] * (k ? k[i] * k[i] / 65025 : 1) * 65535));      // (a tint is written down as its root)
    const ix = of(q, 'i', q.nv > 65535 ? Uint32Array : Uint16Array, 1, q.ni); tips(n3, 3, 1, P, ix); const key = (g ? q.node : '') + wear[q.mat]; if (!sets.has(key)) sets.set(key, { to: g || group, m: mats.get(wear[q.mat]), all: [] }); sets.get(key).all.push({ P, uv, n3, c, ix, since: node && !g && node.since || '', until: node && !g && node.until || '' });
  }
  for (const { to, m, all } of sets.values()) {
    const one = (k, T) => { if (all.length === 1) return all[0][k]; const a = new T(all.reduce((n, q) => n + q[k].length, 0)); let i = 0; for (const q of all) { a.set(q[k], i); i += q[k].length; } return a; }, P = one('P', Float32Array), n = P.length / 3, I = n > 65535 ? Uint32Array : Uint16Array;
    const at = { position: new THREE.BufferAttribute(P, 3), normal: new THREE.BufferAttribute(one('n3', Float32Array), 3), uv: new THREE.BufferAttribute(one('uv', Float32Array), 2), color: new THREE.BufferAttribute(one('c', Uint16Array), 3, true) };
    const parts = new Map(); let v = 0; for (const q of all) { const k = q.since + '|' + q.until; if (!parts.has(k)) parts.set(k, { since: q.since, until: q.until, ix: [] }); const L = parts.get(k).ix; for (let i = 0; i < q.ix.length; i++) L.push(q.ix[i] + v); v += q.P.length / 3; }
    for (const lot of apart(P, [...parts.values()])) {
      const g = new THREE.BufferGeometry(); for (const k in at) g.setAttribute(k, at[k]); const T = lot.map(q => ({ since: q.since, until: q.until, ix: I.from(q.ix), box: boxOf(P, q.ix) })); g.setIndex(new THREE.BufferAttribute(new I(T.reduce((k, q) => k + q.ix.length, 0)), 1));
      const e = new THREE.Mesh(g, m); e.name = `${name} ${m.name}`; e.castShadow = e.receiveShadow = false; if (m.transparent) e.renderOrder = 2; e.userData.parts = T; fill(e, null); to.add(e);
    }
  }
  group.userData.nodes = nodes; return group;
}
const boxOf = (P, ix) => { const b = new THREE.Box3(), v = new THREE.Vector3(); for (const i of ix) b.expandByPoint(v.fromArray(P, 3 * i)); return b; };
/* a mesh of very many triangles that lie far apart (those who look on along a whole street) is several, so that only those he looks towards are drawn. They share their corners */
const MANY = 12000 * 3, WIDE = 45;
function apart(P, parts) {
  const n = parts.reduce((k, q) => k + q.ix.length, 0), b = new THREE.Box3(); for (const q of parts) b.union(boxOf(P, q.ix)); const s = b.getSize(new THREE.Vector3()), a = s.x > s.z ? 0 : 2; if (n <= MANY || Math.max(s.x, s.z) < WIDE) return [parts];
  const mid = (ix, i) => P[3 * ix[i] + a] + P[3 * ix[i + 1] + a] + P[3 * ix[i + 2] + a], all = []; for (const q of parts) for (let i = 0; i < q.ix.length; i += 3) all.push(mid(q.ix, i)); all.sort((x, y) => x - y); const cut = all[all.length >> 1];
  const [A, B] = [q => q < cut, q => q >= cut].map(f => parts.map(q => { const ix = []; for (let i = 0; i < q.ix.length; i += 3) if (f(mid(q.ix, i))) ix.push(q.ix[i], q.ix[i + 1], q.ix[i + 2]); return { ...q, ix }; }).filter(q => q.ix.length));
  return A.length && B.length ? [...apart(P, A), ...apart(P, B)] : [parts];
}
/** the triangles of a mesh that stood there on a day (null: all of them) */
function fill(e, day) {
  const T = e.userData.parts, on = day == null ? T : T.filter(q => !(q.since && day < q.since) && !(q.until && day > q.until)), k = on.map(q => T.indexOf(q)).join(); if (e.userData.on === k) return; e.userData.on = k;
  const g = e.geometry, I = g.index, b = new THREE.Box3(); let n = 0; for (const q of on) { I.array.set(q.ix, n); n += q.ix.length; b.union(q.box); } g.setDrawRange(0, n); I.needsUpdate = true; e.visible = n > 0; g.boundingBox = b; g.boundingSphere = b.getBoundingSphere(new THREE.Sphere());
}
/** the parts that stood there on a day */
export function showAt(o, day) { o.traverse(e => { if (e.userData.parts && e.userData.parts.some(q => q.since || q.until)) fill(e, day); }); }
