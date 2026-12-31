/* Shapes made for the flat, laid on the ground as it runs: what lines a lake's banks for a mile (its walks, its lawns, benches, lamps, who strolls there) is one file, made when all of the town lay level; here every corner of it goes up or down by as
   much as the ground does under it. A face so wide that the ground bends beneath it is cut first: an edge whose middle would lie off the ground by more than `off` metres is halved, by the same rule on both sides of it, so that no gap opens.

     drape(object, rise)     object: a Group as shapes.js makes it, in the region's metres; rise(x, z): how high the ground lies there */
import * as THREE from 'three';

const LEAST = 1.2;                                                                 // (m: no edge is cut shorter)
export function drape(o, rise, off = 0.02) {
  const lots = new Map();                                                          // (meshes that share their corners are cut together)
  o.traverse(e => { if (e.isMesh && !e.isInstancedMesh && e.geometry.attributes.position) { const k = e.geometry.attributes.position; if (!lots.has(k)) lots.set(k, []); lots.get(k).push(e); } });
  for (const [P, M] of lots) {
    const moved = new Set(); for (const e of M) for (let q = e.parent; q && q !== o.parent; q = q.parent) if (q.userData && q.userData.node) moved.add(e);
    if (moved.size) continue;                                                      // (a part that moves, a clock's hand, goes with its node: below)
    const names = Object.keys(M[0].geometry.attributes), src = names.map(n => M[0].geometry.attributes[n]), out = src.map(a => ({ a, n: a.itemSize, v: Array.from(a.array) })), at = out[names.indexOf('position')], mid = new Map();
    const y = i => at.v[3 * i + 1], cut = (i, j) => {
      const k = i < j ? i * 4294967 + j : j * 4294967 + i; let m = mid.get(k); if (m !== undefined) return m; const x0 = at.v[3 * i], z0 = at.v[3 * i + 2], x1 = at.v[3 * j], z1 = at.v[3 * j + 2], l = Math.hypot(x1 - x0, z1 - z0); m = -1;
      if (l > 2 * LEAST) { const a = rise(x0, z0), b = rise(x1, z1); let worst = 0; for (const t of [0.5, 0.25, 0.75]) worst = Math.max(worst, Math.abs(rise(x0 + (x1 - x0) * t, z0 + (z1 - z0) * t) - a - (b - a) * t)); if (worst > off) { m = at.v.length / 3; for (const q of out) for (let c = 0; c < q.n; c++) q.v.push((q.v[q.n * i + c] + q.v[q.n * j + c]) / 2); } }
      mid.set(k, m); return m;
    };
    const split = ix => {                                                          // (each face, and what it falls into, until none of its edges leaves the ground)
      const L = [], S = []; for (let i = 0; i < ix.length; i += 3) { S.push([ix[i], ix[i + 1], ix[i + 2]]); while (S.length) { const [a, b, c] = S.pop(), ab = cut(a, b), bc = cut(b, c), ca = cut(c, a), n = (ab >= 0) + (bc >= 0) + (ca >= 0);
        if (!n) L.push(a, b, c); else if (n === 3) S.push([a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]); else if (n === 1) { if (ab >= 0) S.push([a, ab, c], [ab, b, c]); else if (bc >= 0) S.push([b, bc, a], [bc, c, a]); else S.push([c, ca, b], [ca, a, b]); }
        else if (ab < 0) S.push([ca, bc, c], [a, b, bc], [a, bc, ca]); else if (bc < 0) S.push([a, ab, ca], [ab, b, c], [ab, c, ca]); else S.push([ab, b, bc], [a, ab, bc], [a, bc, c]); } }
      return L;
    };
    const faces = M.map(e => { const g = e.geometry, T = e.userData.parts; if (T) { for (const q of T) q.ix = split(q.ix); return null; } return split(g.index ? g.index.array : Uint32Array.from({ length: P.count }, (_, i) => i)); });
    const n = at.v.length / 3, I = n > 65535 ? Uint32Array : Uint16Array; for (let i = 0; i < n; i++) at.v[3 * i + 1] = y(i) + rise(at.v[3 * i], at.v[3 * i + 2]);
    const now = {}; names.forEach((k, i) => { const { a } = out[i], b = new THREE.BufferAttribute(new a.array.constructor(out[i].v), a.itemSize, a.normalized); now[k] = b; });
    M.forEach((e, i) => {
      const g = new THREE.BufferGeometry(), T = e.userData.parts; for (const k of names) g.setAttribute(k, now[k]);
      if (T) { let k = 0; for (const q of T) { q.ix = I.from(q.ix); k += q.ix.length; q.box = new THREE.Box3(); const v = new THREE.Vector3(); for (const j of q.ix) q.box.expandByPoint(v.fromArray(now.position.array, 3 * j)); } const all = new I(k); k = 0; for (const q of T) { all.set(q.ix, k); k += q.ix.length; } g.setIndex(new THREE.BufferAttribute(all, 1)); e.userData.on = T.map((_, j) => j).join(); } else g.setIndex(new THREE.BufferAttribute(I.from(faces[i]), 1));
      e.geometry.dispose(); e.geometry = g; g.computeBoundingBox(); g.computeBoundingSphere();
    });
  }
  o.traverse(e => { if (e.userData && e.userData.node) e.position.y += rise(e.position.x, e.position.z); if (e.isInstancedMesh) { const A = e.instanceMatrix.array; for (let i = 0; i < e.count; i++) A[16 * i + 13] += rise(A[16 * i + 12], A[16 * i + 14]); e.instanceMatrix.needsUpdate = true; } });
  return o;
}
