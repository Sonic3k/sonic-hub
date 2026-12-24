/* Shapes made beforehand for a building of its own in the city's streets (engine/city/building.js): a .glow file's shapes without its light
   (engine/glow.js: the same file; data/make/shapeset.py writes it), as ordinary meshes in ordinary materials, which the city then dresses in its
   own light. How much of the sky each corner sees past the building's own parts is in its tint already.

     const o = await shapes(base, 'thap-rua');       a Group; parts that stood there only for a time are nodes with `since` and `until`
     showAt(o, '2010-01-01');                        … shown or not on a day                                                                      */
import * as THREE from 'three';
import { open, read, unstep, tips, picture } from '../glow.js';

const pics = new Map();
const pic = (url, opt) => { if (!pics.has(url)) pics.set(url, picture(url, opt)); return pics.get(url); };
/** base: folder of the file; o.pictures: folder of its pictures (default: the same) */
export async function shapes(base, name, o = {}) {
  const { head: h, buf, at } = read(await open(base + name + '.glow')), group = new THREE.Group(); group.name = name;
  const of = (q, k, T, c, n = q.nv) => ((q.z || '').includes(k) ? unstep(buf, at + q[k], T, n, c) : new T(buf, at + q[k], n * c));
  const nodes = (h.nodes || []).map(n => { const g = new THREE.Group(); g.name = n.name; g.position.set(...n.at); g.userData.node = n; group.add(g); return g; });
  const mats = await Promise.all(h.mats.map(async d => {
    const m = new THREE.MeshStandardMaterial({ side: d.two ? THREE.DoubleSide : THREE.FrontSide, vertexColors: !!d.tint }), t = d.tile || [1, 1]; m.name = d.id; m.color.setRGB(...(d.color || [1, 1, 1])); if (d.emi) { m.emissive.setRGB(...d.emi); m.emissiveIntensity = 1; }
    if (d.alpha === 'cut') m.alphaTest = 0.5; else if (d.alpha === 'blend' || d.opacity != null) { m.transparent = true; m.opacity = d.opacity ?? 1; m.depthWrite = !!d.depth; }
    if (d.map) { let x = await pic((o.pictures || base) + d.map + '.webp', { repeat: !d.clamp }); if (t[0] !== 1 || t[1] !== 1) { x = x.clone(); x.repeat.set(1 / t[0], 1 / t[1]); x.needsUpdate = true; } m.map = x; if (d.flood) m.emissiveMap = x; }
    return m;
  }));
  for (const q of h.meshes) {
    const g = new THREE.BufferGeometry(), P = new Float32Array(q.nv * 3), p = of(q, 'p', Uint16Array, 3), [x0, y0, z0, x1, y1, z1] = q.box, s = [(x1 - x0) / 65535, (y1 - y0) / 65535, (z1 - z0) / 65535];
    for (let i = 0; i < P.length; i += 3) { P[i] = x0 + p[i] * s[0]; P[i + 1] = y0 + p[i + 1] * s[1]; P[i + 2] = z0 + p[i + 2] * s[2]; }
    const uv = new Float32Array(q.nv * 2), u = of(q, 'u', Uint16Array, 2), [u0, v0, u1, v1] = q.uvb; for (let i = 0; i < uv.length; i += 2) { uv[i] = u0 + u[i] / 65535 * (u1 - u0); uv[i + 1] = v0 + u[i + 1] / 65535 * (v1 - v0); }
    const N = of(q, 'n', Int8Array, 4), n3 = new Float32Array(q.nv * 3); for (let i = 0; i < q.nv; i++) for (let c = 0; c < 3; c++) n3[3 * i + c] = N[4 * i + c] / 127;
    g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n3, 3)); g.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    if (q.k != null) { const k = of(q, 'k', Uint8Array, 3), c = new Uint16Array(q.nv * 3); for (let i = 0; i < c.length; i++) c[i] = k[i] * k[i]; for (let i = 0; i < c.length; i++) c[i] = Math.min(65535, Math.round(c[i] * 65535 / 65025)); g.setAttribute('color', new THREE.BufferAttribute(c, 3, true)); }      // (a tint is written down as its root)
    g.setIndex(new THREE.BufferAttribute(of(q, 'i', q.nv > 65535 ? Uint32Array : Uint16Array, 1, q.ni), 1)); tips(n3, 3, 1, P, g.index.array); g.computeBoundingSphere();
    const m = new THREE.Mesh(g, mats[q.mat]); m.name = `${name} ${h.mats[q.mat].id}`; m.castShadow = m.receiveShadow = false; if (mats[q.mat].transparent) m.renderOrder = 2; (q.node >= 0 ? nodes[q.node] : group).add(m);
  }
  group.userData.nodes = nodes; return group;
}
/** the parts that stood there on a day */
export function showAt(o, day) { for (const g of o.userData.nodes || []) { const n = g.userData.node; g.visible = !(n.since && day < n.since) && !(n.until && day > n.until); } }
