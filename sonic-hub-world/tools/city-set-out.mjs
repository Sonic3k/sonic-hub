// What the page itself sets out on a square, in Node: its own street.js run as it is over the Worker's answer (tools/city-ground.mjs), without a browser. Every stool, bench, railing, hedge, bin, post, light, table with the spot it is drawn on
// and the outline of its foot (what of its shape is lower than 1.3 m), so that a check asks the thing itself and not a list of what somebody knew of.
import fs from 'fs';
import path from 'path';
import zlib from 'zlib';
import { fileURLToPath } from 'url';
import { handed } from '../engine/city/handed.js';
const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url))), TS = 200;
/** what street.js wants of a browser: files, a canvas to write names on, pictures */
function browser() {
  const pen = () => new Proxy({}, { get: (o, k) => (k in o ? o[k] : k === 'measureText' ? () => ({ width: 10 }) : k === 'getImageData' ? (x, y, w, h) => ({ data: new Uint8ClampedArray(w * h * 4) }) : () => {}), set: (o, k, v) => { o[k] = v; return true; } });
  globalThis.document ??= { createElement: () => ({ getContext: pen }) }; globalThis.createImageBitmap ??= async () => ({ width: 4, height: 4, close() {} });
  const real = globalThis.fetch; if (!real.ofFiles) { globalThis.fetch = Object.assign(async (u, ...a) => (String(u).startsWith('disk:') ? new Response(fs.readFileSync(String(u).slice(5))) : real(u, ...a)), { ofFiles: true }); }
}
/** what lies flat (street.js: lie) hangs on the answer as `flat`: [{ kind (0 a crossing, 1 a line, 2 a picture: cells 3 to 6 are arrows), cell, x, z, a, w: across, l: along }].
    C: cityOf()'s; → async (i, j, r) → [{ name, x, z, y, a, size, along, rep, when, box }] of the square (its own metres); box: [x0, z0, x1, z1] of the foot of one piece, in its own metres before size and along */
export async function setterOut(C, day) {
  browser(); const THREE = await import('three'), { street } = await import('../engine/city/street.js'), base = 'disk:' + C.base, rules = { ...(await import('../places/ha-noi/rules.js')).RULES, divided: (await import('../places/ha-noi/fronts.js')).DIVIDED };      // (as places/ha-noi/streets.js hands them on)
  const c = { group: new THREE.Group(), kit: C.kit, rules: { ...rules, keep: [], most: 0 }, suns: [[0.5, 0.6, 0.2], [-0.5, 0.4, 0.2]], U: new Proxy({}, { get: (o, k) => o[k] ?? (typeof k === 'string' ? { value: new THREE.Vector3() } : undefined), ownKeys: () => [], getOwnPropertyDescriptor: () => undefined }), V_TOP: '', F_TOP: '', END: '', LIGHT: '', tiles: new Map(), guests: new Map(), company: () => [], mine: () => false, hour: 'sang', day, walk: { free: () => false, floor: () => 0 }, standing: () => false };
  c.U = { uTime: { value: 0 }, uUp: { value: new THREE.Vector3() }, uGlow: { value: 0 } }; const S = await street(c, base), foot = feet(C.base);
  return async (i, j, r) => {
    const q = r.ground, at = (n, a, s) => new THREE.BufferAttribute(a, s), far = new THREE.BufferGeometry(); far.setAttribute('at', at('at', r.far.pos, 4)); far.setAttribute('col', at('col', r.far.col, 4)); far.setAttribute('nor', at('nor', r.far.nor, 4));
    const T = { i, j, ways: r.ways, asMapped: r.ways, main: r.far.main, ...handed(r), far: { geometry: far }, walk: q.walk.slice(), hole: q.hole, road: q.road, light: q.light, ground: { material: { uniforms: { tSpill: { value: { image: { data: q.spill } } } } } }, built: true, near: true }; c.tiles.clear(); c.tiles.set(i + '_' + j, T); S.add(T); S.tick(0, (i + 0.5) * TS, (j + 0.5) * TS);
    const o = T.street, L = []; L.flat = []; if (!o) return L; for (let k = 0; k < o.ff.length / 7; k++) { const f = o.ff, e = 7 * k; L.flat.push({ kind: o.fu[3 * k] & 15, cell: o.fu[3 * k] >>> 4 & 15, x: f[e] - i * TS, z: f[e + 1] - j * TS, a: f[e + 3], w: f[e + 4], l: f[e + 5], when: f[e + 6] }); } for (let k = 0; k < o.n; k++) { const f = o.f, e = 8 * k; L.push({ name: o.s[k].name, x: f[e] - i * TS, z: f[e + 1] - j * TS, y: f[e + 2], a: f[e + 3], size: f[e + 4], along: f[e + 5], rep: f[e + 6], when: f[e + 7], foot: foot(o.s[k].name) }); } return L;
  };
}
/** the foot of a shape of the street's kit: the outline (a ring of points round it) of what of it is lower than 1.3 m */
function feet(base) {
  const meta = JSON.parse(fs.readFileSync(base + 'street.json')), b0 = zlib.gunzipSync(fs.readFileSync(base + 'street-kit.bin')), b = b0.buffer.slice(b0.byteOffset, b0.byteOffset + b0.byteLength), n0 = new DataView(b).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, n0)));
  const row = k => { const [at, n, c, wide, step] = h.at[k], B = new Uint8Array(b, 8 + n0 + at), a = new Int32Array(n * c); for (let q = 0; q < c; q++) { const p = q * n * (wide ? 2 : 1); let v = 0; for (let i = 0; i < n; i++) { let u = B[p + i]; if (wide) u |= B[p + n + i] << 8; if (step) u = v = (v + ((u >>> 1) ^ -(u & 1))) & 65535; a[i * c + q] = u; } } return a; };
  const pos = row('pos'), idx = row('idx'), s16 = v => (v << 16) >> 16, had = new Map();
  return name => { if (had.has(name)) return had.get(name); const s = meta.shapes[name], P = []; if (s) { const [v0, , i0, solid, cut] = s.at[0]; for (let k = i0; k + 2 < i0 + solid + cut; k += 3) { const t = [0, 1, 2].map(q => { const v = v0 + idx[k + q]; return [s16(pos[3 * v]) / 1000, s16(pos[3 * v + 1]) / 1000, s16(pos[3 * v + 2]) / 1000]; }); if (Math.min(...t.map(p => p[1])) > 1.3 || Math.max(...t.map(p => p[1])) < 0.1) continue; for (let q = 0; q < 3; q++) { const [a, c] = [t[q], t[(q + 1) % 3]], n = 1 + Math.floor(Math.hypot(c[0] - a[0], c[2] - a[2]) / 0.25); for (let e = 0; e < n; e++) { const f = e / n, y = a[1] + (c[1] - a[1]) * f; if (y < 1.3) P.push([a[0] + (c[0] - a[0]) * f, a[2] + (c[2] - a[2]) * f]); } } } }
    // (its hull: enough for what stands on the ground; `low` on it: the points themselves, for what stands on legs across a way in)
    P.sort((a, c) => a[0] - c[0] || a[1] - c[1]); const half = L => { const o = []; for (const p of L) { while (o.length > 1 && (o.at(-1)[0] - o.at(-2)[0]) * (p[1] - o.at(-2)[1]) - (o.at(-1)[1] - o.at(-2)[1]) * (p[0] - o.at(-2)[0]) <= 0) o.pop(); o.push(p); } o.pop(); return o; }, H = P.length > 2 ? [...half(P), ...half(P.slice().reverse())] : P; H.low = [...new Map(P.map(p => [p.map(v => Math.round(v * 8)).join(), p])).values()]; had.set(name, H); return H; };
}
/** where the corners of a thing's foot stand, piece by piece (what runs along a line comes in `rep` pieces) */
export const stands = q => { const o = [], c = Math.cos(q.a), s = Math.sin(q.a); for (let k = 0; k < q.rep; k++) { const m = (k - (q.rep - 1) / 2) * 2 * q.along * q.size, X = q.x + c * m, Z = q.z + s * m; o.push(q.foot.map(([x, z]) => { const u = x * q.size * q.along, v = z * q.size; return [X + u * c - v * s, Z + u * s + v * c]; })); } return o; };
