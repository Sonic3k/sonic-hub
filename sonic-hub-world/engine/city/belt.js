/* The city beyond the squares that are built: its blocks as boxes of 50 m, high as what stands there, its groves, and its towers
   each on its own outline — for the far end of an avenue, the other shore of a lake, a gallery five floors up. All of it lies
   ready from the first; a square that is built (city.js) puts its own part of it away. Numbers: far.bin (data/city/make/far.py). */
import * as THREE from 'three';

const GROUND = -13.4, OUT = 3300, LOTS = 1600;
export async function belt(C, base) {
  const r = await fetch(base + 'far.bin'); if (!r.ok) throw new Error('far.bin ' + r.status);
  const buf = await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(buf).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), get = (k, T) => new T(buf.slice(8 + n + h.at[k][0], 8 + n + h.at[k][0] + h.at[k][1] * T.BYTES_PER_ELEMENT));
  const N = h.n, S = h.cell, LO = h.lo, share = get('share', Uint8Array), mean = get('mean', Uint8Array), high = get('high', Uint8Array), green = get('green', Uint8Array), tn = get('tn', Uint8Array), th = get('th', Uint16Array), tk = get('tk', Uint8Array), tp = get('tp', Int16Array), lay = q => Math.max(0, C.kit.mods.findIndex(m => m.n === q)), L = { town: lay('x_town'), roofs: lay('x_roofs'), grove: lay('x_grove'), flat: lay('x_flat') };
  const faces = ['o_flat', 'o_band', 'u_glass', 'o_pier'].map(q => { const i = lay(q), m = C.kit.mods[i]; return [i, m.w, m.h]; }), group = new THREE.Group(); group.name = 'belt'; group.matrixAutoUpdate = false; C.group.add(group);
  // which squares are built: a texel each, read where a corner is placed
  const B = 128, there = new Uint8Array(B * B), tT = new THREE.DataTexture(there, B, B, THREE.RedFormat); tT.minFilter = tT.magFilter = THREE.NearestFilter; tT.unpackAlignment = 1; tT.needsUpdate = true; const mark = (T, v) => { there[(T.j + 64) * B + T.i + 64] = v; tT.needsUpdate = true; }; for (const T of C.tiles.values()) if (T.built) mark(T, 255);
  const mat = new THREE.ShaderMaterial({ name: 'belt', glslVersion: THREE.GLSL3, fog: true, uniforms: { ...C.U, tThere: { value: tT } }, vertexShader: C.V_TOP + /* glsl */`
    in vec4 nor, tint; in vec2 pic; in vec4 lit, own; uniform sampler2D tThere; out vec2 vUv; out vec3 vN, vC; out vec4 vLit; flat out float vLay;
    void main() { vUv = pic; vN = nor.xyz; vC = tint.rgb * tint.rgb; vLay = floor(tint.a * 255.0 + 0.5); vLit = lit; vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mvPosition;
      ivec2 q = ivec2(own.xy * 255.0 + 0.5); if (texelFetch(tThere, q, 0).r > 0.5) gl_Position = vec4(2.0, 2.0, 2.0, 0.0);
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2DArray tSkin, tNight; in vec2 vUv; in vec3 vN, vC; in vec4 vLit; flat in float vLay; ${C.LIGHT}
    void main() { vec3 n = normalize(vN); vec4 t = texture(tSkin, vec3(vUv, vLay)), e = texture(tNight, vec3(vUv, vLay)); vec3 c = t.rgb * mix(vec3(1.0), vC, t.a) * lightOf(vLit, n); vec2 w = floor(vUv * vec2(3.0, 1.0)); float on = step(0.62, fract(sin(dot(w, vec2(12.9, 78.2)) + vLay) * 43758.5)); c += (vec3(1.0, 0.72, 0.42) * e.a * 0.35 * on + (n.y < 0.5 && vLay > ${(L.town - 0.5).toFixed(1)} ? vec3(0.05, 0.036, 0.02) * on : vec3(0.0))) * uGlow; gl_FragColor = vec4(c, 1.0); ${C.END} }` });
  const suns = C.suns, buffers = () => ({ p: [], n: [], u: [], t: [], l: [], o: [], i: [] });
  const rnd = (x, z, k) => { const q = Math.sin(x * 12.9898 + z * 78.233 + k * 37.719) * 43758.5453; return q - Math.floor(q); };
  function face(o, P, nn, uv, tint, ly, sq, sky) { const v = o.p.length / 3, s = suns.map(d => Math.max(0, nn[0] * d[0] + nn[1] * d[1] + nn[2] * d[2])); P.forEach((q, i) => { o.p.push(...q); o.n.push(nn[0] * 127, nn[1] * 127, nn[2] * 127, 0); o.u.push(...uv[i]); o.t.push(...tint, ly); o.l.push(sky * 255, s[0] * 255, s[1] * 255, 0); o.o.push(sq[0], sq[1], 0, 0); }); return v; }
  const mesh = (o, x, z) => { if (!o.i.length) return null; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(o.p), 3)); g.setAttribute('nor', new THREE.BufferAttribute(new Int8Array(o.n), 4, true)); g.setAttribute('pic', new THREE.BufferAttribute(new Float32Array(o.u), 2)); g.setAttribute('tint', new THREE.BufferAttribute(new Uint8Array(o.t), 4, true)); g.setAttribute('lit', new THREE.BufferAttribute(new Uint8Array(o.l), 4, true)); g.setAttribute('own', new THREE.BufferAttribute(new Uint8Array(o.o), 4, true)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(o.i), 1)); g.computeBoundingSphere(); const m = new THREE.Mesh(g, mat); m.matrixAutoUpdate = false; m.name = 'belt'; m.visible = false; group.add(m); return m; };
  const sqOf = (x, z) => [Math.floor(x / 200) + 64, Math.floor(z / 200) + 64], W = [255, 255, 255];
  /** the blocks and groves of one lot of 1600 m */
  function lot(a, b) {
    const o = buffers(), k = LOTS / S; for (let r = b * k; r < Math.min(N, (b + 1) * k); r++) for (let c = a * k; c < Math.min(N, (a + 1) * k); c++) {
      const q = r * N + c, s = share[q] / 255, g = green[q] / 255, x0 = LO + c * S, z0 = LO + r * S, wood = s < 0.12 && g > 0.4; if (s < 0.12 && !wood) continue; const R = rnd(c, r, 1), t = wood ? 6 + 5 * R : Math.max(3.5, mean[q] / 4 + (high[q] / 4 - mean[q] / 4) * R) * (0.55 + 0.45 * Math.min(1, s * 2)), y0 = GROUND, y1 = GROUND + t, sq = sqOf(x0 + 25, z0 + 25), pad = wood ? 0 : 3 + 5 * rnd(c, r, 2), X0 = x0 + pad, X1 = x0 + S - pad, Z0 = z0 + pad, Z1 = z0 + S - pad, u = rnd(c, r, 3), ly = wood ? L.grove : L.town, v = t / 12.5, w = (X1 - X0) / 50;
      for (const [P, nn] of [[[[X0, y0, Z1], [X1, y0, Z1], [X1, y1, Z1], [X0, y1, Z1]], [0, 0, 1]], [[[X1, y0, Z0], [X0, y0, Z0], [X0, y1, Z0], [X1, y1, Z0]], [0, 0, -1]], [[[X1, y0, Z1], [X1, y0, Z0], [X1, y1, Z0], [X1, y1, Z1]], [1, 0, 0]], [[[X0, y0, Z0], [X0, y0, Z1], [X0, y1, Z1], [X0, y1, Z0]], [-1, 0, 0]]]) { const e = face(o, P, nn, [[u, 0], [u + w, 0], [u + w, v], [u, v]], W, ly, sq, 0.6); o.i.push(e, e + 1, e + 2, e, e + 2, e + 3); }
      const e = face(o, [[X0, y1, Z1], [X1, y1, Z1], [X1, y1, Z0], [X0, y1, Z0]], [0, 1, 0], [[u, u], [u + w, u], [u + w, u + w], [u, u + w]], W, wood ? L.grove : L.roofs, sq, 0.9); o.i.push(e, e + 1, e + 2, e, e + 2, e + 3);
    } return mesh(o);
  }
  // the towers: all at once, lot by lot
  const T_ = new Map(); { let a = 0; const cool = [[207, 210, 208], [185, 195, 199], [214, 207, 191], [191, 186, 176], [176, 187, 185], [207, 198, 180]].map(c => c.map(v => Math.round(Math.sqrt(((v / 255 + 0.055) / 1.055) ** 2.4) * 255)));
    for (let i = 0; i < tn.length; i++) { const m = tn[i], P = []; let cx = 0, cz = 0; for (let k = 0; k < m; k++) { const x = tp[2 * (a + k)] / 4, z = tp[2 * (a + k) + 1] / 4; P.push([x, z]); cx += x / m; cz += z / m; } a += m; const key = Math.floor((cx - LO) / LOTS) + '_' + Math.floor((cz - LO) / LOTS); if (!T_.has(key)) T_.set(key, buffers()); const o = T_.get(key), H = th[i] / 2, sq = sqOf(cx, cz), [ly, fw, fh] = faces[tk[i] === 2 ? 1 + Math.floor(rnd(cx, cz, 4) * 3) : rnd(cx, cz, 4) < 0.75 ? 0 : 1], c = cool[Math.floor(rnd(cx, cz, 5) * cool.length)], v = Math.round(H / fh);
      for (let k = 0; k < m; k++) { const p = P[k], q = P[(k + 1) % m], len = Math.hypot(q[0] - p[0], q[1] - p[1]); if (len < 0.5) continue; const nn = [(q[1] - p[1]) / len, 0, -(q[0] - p[0]) / len], u = Math.max(1, Math.round(len / fw)), e = face(o, [[q[0], GROUND, q[1]], [p[0], GROUND, p[1]], [p[0], GROUND + H, p[1]], [q[0], GROUND + H, q[1]]], nn, [[0, 0], [u, 0], [u, v], [0, v]], c, ly, sq, 0.75); o.i.push(e, e + 1, e + 2, e, e + 2, e + 3); }
      const top = C.ears(P.flat(), null, 2), e = face(o, P.map(p => [p[0], GROUND + H, p[1]]), [0, 1, 0], P.map(p => [p[0] / 4, p[1] / 4]), [190, 186, 178], L.flat, sq, 1); for (let k = 0; k < top.length; k += 3) { const [p, q, s] = [P[top[k]], P[top[k + 1]], P[top[k + 2]]], w = (q[0] - p[0]) * (s[1] - p[1]) - (s[0] - p[0]) * (q[1] - p[1]); if (w > 0) o.i.push(e + top[k], e + top[k + 2], e + top[k + 1]); else o.i.push(e + top[k], e + top[k + 1], e + top[k + 2]); } } }
  const lots = new Map(), towers = new Map(); for (const [k, o] of T_) towers.set(k, mesh(o)); let was = null; const M = Math.ceil(N * S / LOTS);
  return {
    add(T) { mark(T, 255); }, drop(T) { mark(T, 0); },
    tick(dt, x, z) {
      if (was && Math.hypot(was[0] - x, was[1] - z) < 60) return; was = [x, z]; let made = 0; const away = (a, b) => Math.hypot(Math.max(LO + a * LOTS - x, 0, x - LO - (a + 1) * LOTS), Math.max(LO + b * LOTS - z, 0, z - LO - (b + 1) * LOTS));
      for (let a = 0; a < M; a++) for (let b = 0; b < M; b++) { const k = a + '_' + b, d = away(a, b), on = d < OUT * 0.7; if (on && !lots.has(k)) { if (made++) { was = null; continue; } lots.set(k, lot(a, b)); } const m = lots.get(k), t = towers.get(k); if (m) m.visible = on; if (t) t.visible = d < OUT * 1.6; }
    },
  };
}
