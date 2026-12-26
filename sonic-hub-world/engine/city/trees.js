/* The trees of the streets, for city.js: near by each in its own shape, farther off a picture of it from the side. Both carry the same light: what the crown lets through to
   each of its points (data/city/make/trees: four numbers a point), so that the side toward the sun is bright, the other side and the inside dark, whatever way the tree was turned. */
import * as THREE from 'three';
import { take } from '../ahead.js';

const COARSE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches, GROUND = -13.4, NEAR = COARSE ? 32 : 46, FEW = COARSE ? 18 : 25, SUM = COARSE ? 1.4e5 : 2.4e5, MAX = 72;
/* (nearer than NEAR metres a tree is a shape of some thousand triangles, from FEW on of fewer, beyond NEAR a picture; a telephone's screen is small enough for less. Where many stand close, as round Hồ Gươm, only as many of the nearest are shapes as come to SUM triangles: `reach` says how far that is) */
async function unzip(url) { const r = await take(url); if (!r.ok) throw new Error(url + ' ' + r.status); const buf = await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(buf).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), at = 8 + n; return (k, C) => new C(buf.slice(at + h.at[k][0], at + h.at[k][0] + h.at[k][1] * C.BYTES_PER_ELEMENT)); }
async function pic(url, { half = false, light = false } = {}) {
  const r = await take(url); if (!r.ok) throw new Error(url + ' ' + r.status); const way = { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }; let b = await createImageBitmap(await r.blob(), way); if (half) try { b = await createImageBitmap(b, { ...way, resizeWidth: b.width >> 1, resizeHeight: b.height >> 1, resizeQuality: 'medium' }); } catch { /* (whole, then) */ }
  const t = new THREE.Texture(b); t.colorSpace = light ? THREE.NoColorSpace : THREE.SRGBColorSpace; t.flipY = false; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}
const inst = (a, n) => new THREE.InstancedBufferAttribute(a, n), dir = v => new THREE.Vector3(...v).normalize();
// leaves cover as much of a dot as there is of them in it (alpha to coverage); the page's own alpha stays whole
const CUT = { alphaToCoverage: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor };

/** numbers written down as the step from each to the next */
export function steps(d) { const a = new Uint16Array(d.length); let v = 0; for (let i = 0; i < d.length; i++) a[i] = v = (v + d[i]) & 65535; return a; }
const CELLS = [[0, 1], [1, 1], [1, 0], [0, 0]];
/** the shapes as they are drawn: [{ p, nor, uv, col, vis, idx, lite }], a tree each. Wood and the dark insides of the lumps are written down corner by corner; of a spray of leaves only its middle, two half sides, the way it faces the light,
    its cell, colour and light: its four corners are made here. lite: the same without the boughs inside the crown and without every third spray (their corners' fourth number is 1: they fade out before) */
function grown(meta, get) {
  const S = { pos: get('pos', Int16Array), nor: get('nor', Int8Array), uv: get('uv', Int16Array), col: get('col', Uint8Array), vis: get('vis', Int8Array), idx: get('idx', Int16Array), mid: get('mid', Int16Array), lay: get('lay', Int8Array), hue: get('hue', Uint8Array), see: get('see', Int8Array) }, idx = steps(S.idx);
  return meta.trees.map(({ at: [v0, nv, i0, ni, big], cards: [c0, nc] }) => {
    const n = nv + 4 * nc, p = new Int16Array(4 * n), nor = new Int8Array(4 * n), uv = new Int16Array(2 * n), col = new Uint8Array(4 * n), vis = new Int8Array(4 * n), full = new Uint16Array(ni + 6 * nc), lite = new Uint16Array(big + 6 * (nc - Math.floor(nc / 3)));
    for (let i = 0; i < nv; i++) { for (let k = 0; k < 3; k++) p[4 * i + k] = S.pos[3 * (v0 + i) + k]; } nor.set(S.nor.subarray(4 * v0, 4 * (v0 + nv))); uv.set(S.uv.subarray(2 * v0, 2 * (v0 + nv))); col.set(S.col.subarray(4 * v0, 4 * (v0 + nv))); vis.set(S.vis.subarray(4 * v0, 4 * (v0 + nv)));
    full.set(idx.subarray(i0, i0 + ni)); lite.set(full.subarray(0, big)); for (let i = big; i < ni; i++) p[4 * full[i] + 3] = 1; let f = ni, l = big;
    for (let c = 0; c < nc; c++) {
      const m = 3 * (c0 + c), q = 10 * (c0 + c), L = S.lay, u = [L[q] / 90, L[q + 1] / 90, L[q + 2] / 90], v = [L[q + 3] / 90, L[q + 4] / 90, L[q + 5] / 90], h = Math.hypot(...u) || 1e-3, w = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], wl = Math.hypot(...w) || 1, cell = L[q + 9] & 15, turned = L[q + 9] & 16, thin = c % 3 === 2 ? 1 : 0, o = nv + 4 * c;
      for (let k = 0; k < 4; k++) {
        const a = k === 1 || k === 2 ? 1 : -1, b = k > 1 ? 1 : -1, e = k % 2 ? 0 : 0.3 * h / wl, i = o + k, N = [0, 0, 0]; let r = 0;      // (a card is a little bent along one diagonal)
        for (let j = 0; j < 3; j++) { const d = a * u[j] + b * v[j] - e * w[j]; p[4 * i + j] = Math.round(S.mid[m + j] + 1000 * d); N[j] = L[q + 6 + j] / 127 + d / (2 * h) * 0.34; r += N[j] * N[j]; } r = 127 / (Math.sqrt(r) || 1); for (let j = 0; j < 3; j++) nor[4 * i + j] = Math.round(N[j] * r); nor[4 * i + 3] = 1; p[4 * i + 3] = thin;
        const x = CELLS[k][0] * 0.984 + 0.008; uv[2 * i] = Math.round((cell % 4 + (turned ? 1 - x : x)) * 512); uv[2 * i + 1] = Math.round(((cell >> 2) + CELLS[k][1] * 0.984 + 0.008) * 512); for (let j = 0; j < 4; j++) { col[4 * i + j] = S.hue[4 * (c0 + c) + j]; vis[4 * i + j] = S.see[4 * (c0 + c) + j]; }
      }
      for (const t of [0, 1, 3, 1, 2, 3]) { full[f++] = o + t; if (!thin) lite[l++] = o + t; }
    }
    return { p, nor, uv, col, vis, full, lite };
  });
}

export async function trees(C, base) {
  const meta = await take(base + 'trees.json').then(r => r.json()), [get, side, lit, leaf, bark] = await Promise.all([unzip(base + 'trees.bin'), pic(base + 'trees.webp'), pic(base + 'trees-side.webp', { light: true }), pic(base + 'trees-leaves.webp', { half: COARSE }), C.pictures(base + 'trees-bark.webp', 512, 4, 16, 8)]), n = meta.trees.length, [SW, SH] = meta.size;
  const group = new THREE.Group(); group.name = 'trees'; group.matrixAutoUpdate = false; C.group.add(group);
  const U = { ...C.U, tSide: { value: side }, tLit: { value: lit }, tLeaf: { value: leaf }, tBark: { value: bark }, uBark: { value: 0 }, uGrey: { value: new THREE.Vector3(1, 1, 1) }, uEye: { value: new THREE.Vector3() }, uReach: { value: NEAR }, uBloom: { value: 1 }, uSa: { value: dir(C.suns[0]) }, uSb: { value: dir(C.suns[1]) } };                                 // (uBloom: flame trees and crape myrtles in flower, or not)
  /* how wide a crown is toward `way` (over the ground, one metre long) where it stands before a wall (work.js: roomFor): toward the wall so many twelfths less, on its other sides as much less, or hardly less where its sort leans out over the roadway */
  const ROOMY = /* glsl */`
    float roomy(vec2 way, int more) { float less = float(more & 7) / 12.0, a = float((more >> 3) & 31) / 16.0 * 3.14159265, on = more > 255 ? less * 0.35 : less; return 1.0 - mix(on, less, max(0.0, dot(way, vec2(cos(a), sin(a))))); }`;
  const LIT = /* glsl */`
    uniform vec3 uSa, uSb;
    /* deep in a grove (l.z over 1: how deep, 0..7) the foot of a tree stands in the others' shade, its crown does not; up: how high on it, 0..1 */
    vec3 inGrove(vec3 l, float up) { float g = floor(l.z) / 7.0, k = mix(1.0 - 0.80 * g, 1.0, smoothstep(0.22, 0.72, up)); return vec3(l.x * mix(1.0 - 0.62 * g, 1.0, smoothstep(0.22, 0.72, up)), l.y * k * k, fract(l.z)); }
    /* sky: how much of the sky's light the crown lets through to here; sun: how much of either sun's; leaf: 1 leaves (they lie every way, and glow when the sun is behind them), 0 wood; v: the way to the eye */
    vec3 treeLight(vec3 l, vec3 n, float sky, vec2 sun, float leaf, vec3 v, float up) {
      vec2 low = clamp(vec2(uSa.y, uSb.y) * 2.2, 0.0, 1.0); sun *= mix(vec2(0.22) + 0.78 * low, vec2(1.0), smoothstep(0.16, 0.62, up));       /* (a sun near the horizon has walls and other trees before it: it reaches the crown, hardly the foot) */
      vec3 s = mix(skyOn(n), uUp * 0.5 + (uN + uE + uS + uW) * 0.125, 0.45), a = vec3(dot(n, uSa), dot(n, uSb), 0.0); vec2 f = mix(max(a.xy, 0.0), 0.36 + 0.40 * max(a.xy, 0.0) + 0.10 * a.xy, leaf), t = leaf * 0.55 * pow(max(vec2(dot(v, -uSa), dot(v, -uSb)), 0.0), vec2(3.0)); float o = 0.35 + 0.65 * sqrt(sky), k = mix(sky, sqrt(sky), 0.5 * leaf), y = min(1.0, l.y * 1.9);     /* (l.y: as it falls on level ground; light goes from leaf to leaf and through them, green and a little yellow, so a crown seen from below is not black. Beside 24 pictures of three streets its leaves are still a third darker than theirs, which are exposed for the shade) */
      return (s * openTo(l.x, 0.5) * k + (uSunA * sun.x * f.x + uSunB * sun.y * f.y) * y * o + (uSunA * sun.x * t.x + uSunB * sun.y * t.y) * y * vec3(1.00, 1.05, 0.50) + (uSunA + uSunB) * y * (0.05 * k + leaf * 0.15 * sqrt(k) * vec3(1.10, 1.08, 0.62)) + uLamp * l.z * 0.8 * (0.4 + 0.6 * k)) * uWhite;
    }
    /* the trunks along some streets are limewashed to a metre up, every third with a red line above it (a street's own trees, written down, without it: street.js). Old lime: cream where the last coat still holds, grey where it has gone, the bark's cracks dark through both, a ragged edge (his pictures of 23/11/2010).
       y: metres over the ground; w: 0 without, else a throw of the dice; g, h: the bark's own grain near by and in the large, about 1 */
    vec3 limed(vec3 c, float y, float w, float g, float h, float u) {
      if (w <= 0.0) return c; float e = 1.02 + 0.014 * sin(u * 9.0) + 0.006 * sin(u * 23.0), v = y + 0.30 * (1.0 - h), coat = smoothstep(0.86, 1.16, 0.62 * g + 0.38 * h + 0.10 * (h - 1.0)), open_ = smoothstep(0.42, 0.70, g);
      c = mix(c, mix(vec3(0.130, 0.129, 0.123), vec3(0.40, 0.39, 0.345), coat) * (0.72 + 0.28 * smoothstep(0.0, 0.35, y)), smoothstep(e + 0.03, e - 0.03, v) * (0.25 + 0.75 * open_));
      return w < 0.33 ? mix(c, vec3(0.30, 0.045, 0.03), 0.8 * smoothstep(0.07, 0.05, abs(y - e - 0.06))) : c;
    }`;
  const far = new THREE.ShaderMaterial({ name: 'trees far', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, ...CUT, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 iA, iB; uniform vec3 uEye; uniform float uReach; out vec2 vUv, vAt; out vec3 vL, vR, vF; out float vHue, vIn, vHigh; flat out float vLime; uniform vec4 uCell[${n}], uPic[${n}];
    ${ROOMY}
    void main() {
      int k = int(iA.z + 0.5), more = k / 2048; k -= more * 2048; vLime = 0.0; if (k > 1023) { k -= 1024; vLime = 2.0; } else if (k > 511) { k -= 512; vLime = 1.0; } vec4 q = uCell[k], b = uPic[k]; float s = iA.w / q.z; vHigh = (position.y * q.w + q.y) * s; vLime = vLime > 1.5 ? 0.6 : vLime * (0.001 + fract(iB.x * 13.73)); vec3 w = onGround(vec3(iA.x, ${GROUND.toFixed(1)}, iA.y)); vec3 d = cameraPosition - (modelMatrix * vec4(w, 1.0)).xyz; float D = length(d.xz); vec2 f = D > 0.001 ? d.xz / D : vec2(0.0, 1.0); vec3 right = vec3(f.y, 0.0, -f.x) * (iB.x > 0.5 ? -1.0 : 1.0);
      vec3 p = w + right * position.x * q.x * s * roomy(right.xz * sign(position.x), more) + vec3(0.0, (position.y * q.w + q.y) * s, 0.0); vAt = position.xy; vUv = b.xy + vec2(position.x + 0.5, 1.0 - position.y) * b.zw; vL = iB.yzw; vHue = fract(iB.x * 7.31); vR = right; vF = vec3(f.x, 0.0, f.y);
      vec4 mvPosition = modelViewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * mvPosition; float e = distance((modelMatrix * vec4(w, 1.0)).xz, uEye.xz); vIn = smoothstep(uReach - 6.0, uReach - 3.0, e); if (vIn <= 0.0) gl_Position = vec4(2.0, 2.0, 2.0, 0.0);
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tSide, tLit; uniform float uBloom; in vec2 vUv, vAt; in vec3 vL, vR, vF; in float vHue, vIn, vHigh; flat in float vLime; ${C.LIGHT} ${LIT}
    void main() {
      vec4 t = texture(tSide, vUv, -0.6); float e = max(fwidth(t.a), 0.02), a = clamp((t.a - 0.36 - 0.66 * (1.0 - vIn)) / e + 0.5, 0.0, 1.0); if (a < 0.02) discard;
      if (uBloom < 0.5 && (t.b > t.g * 1.12 || t.r > t.g * 1.7)) t.rgb = vec3(0.66, 0.90, 0.38) * dot(t.rgb, vec3(0.32, 0.45, 0.23)); vec4 q = (texture(tLit, vUv) - vec4(0.5, 0.5, 0.5, 0.2)) / vec4(0.4, 0.4, 0.4, 0.7); vec3 b = vR * q.x + vec3(0.0, q.y, 0.0) + vF * q.z; float m = length(b), sky = clamp(SKY0 + SKY1 * q.a + SKY2 * q.y + SKY3 * m, 0.03, 1.0);
      float leaf = smoothstep(1.0, 1.25, t.g / max(t.r, 0.001)); vec3 c = t.rgb * mix(vec3(0.90 + 0.18 * vHue), mix(vec3(0.86, 0.92, 0.80), vec3(1.12, 1.06, 1.0), vHue), leaf); if (leaf < 0.5) c = limed(c, vHigh, vLime, 1.0, 1.0, vAt.x * 3.0);
      gl_FragColor = vec4(c * treeLight(inGrove(vL, vAt.y), normalize(b + vec3(0.0, 0.12, 0.0) + vF * 0.05), sky, clamp(q.a + vec2(dot(b, uSa), dot(b, uSb)), 0.0, 1.0), leaf, vF, vAt.y), 1.0); ${C.END} gl_FragColor.a = a;
    }`.replace(/SKY(\d)/g, (_, i) => meta.sky[i].toFixed(3)) });
  U.uCell = { value: meta.trees.map(t => new THREE.Vector4(t.w, t.y0, t.h, t.w * t.pic[3] / t.pic[2])) }; U.uPic = { value: meta.trees.map(({ pic: [x, y, w, h] }) => new THREE.Vector4(x / SW, y / SH, w / SW, h / SH)) };
  const A = grown(meta, get);
  const near = new THREE.ShaderMaterial({ name: 'trees near', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, ...CUT, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 p, nor, col, vis; in vec2 pic; in vec4 iA, iB; uniform vec3 uEye, uSa, uSb; uniform float uTime, uReach; const float uTall = 14.0; out vec2 vUv, vSun; out vec3 vL, vN, vC, vP, vQ, vV; out float vO, vUp, vIn; flat out float vK, vLime;
    ${ROOMY}
    void main() {
      vUp = p.y / 1000.0 / uTall; int more = int(iA.w + 0.5) / 4; float li = iA.w - 4.0 * float(more); vLime = li > 1.5 ? 0.6 : li > 0.5 ? 0.001 + fract(iB.x * 13.73) : 0.0; float a = iB.x * 6.2832, c = cos(a), s = sin(a), k = iA.z; vec3 q = p.xyz / 1000.0 * k, m = nor.xyz; vec3 b = vis.xyz * (127.0 / 80.0); q = vec3(q.x * c + q.z * s, q.y, q.z * c - q.x * s); if (more > 0) q.xz *= mix(1.0, roomy(q.xz / max(length(q.xz), 0.001), more), smoothstep(1.0, 5.0, q.y)); /* (a crown that has no room is narrower, its foot is not) */ vN = vec3(m.x * c + m.z * s, m.y, m.z * c - m.x * s); b = vec3(b.x * c + b.z * s, b.y, b.z * c - b.x * s); vK = floor(nor.w * 127.0 + 0.5); vQ = q;
      vSun = clamp(vis.w * 1.27 + vec2(dot(b, uSa), dot(b, uSb)), 0.0, 1.0); bool wood = vK < 0.5 || (vK > 1.5 && vK < 2.5);
      if (!wood) { float t = dot(q, vec3(1.3, 0.7, 1.9)) + iA.x; q += vec3(sin(uTime * 1.1 + t), 0.5 * sin(uTime * 1.7 + t * 1.3), sin(uTime * 0.9 + t * 1.1)) * 0.035 * smoothstep(1.0, 6.0, q.y); }
      vUv = pic / 2048.0 + (wood ? vec2(iB.x * 3.7, iB.x * 5.3) : vec2(0.0)); vC = col.rgb * col.rgb * (wood ? vec3(0.90 + 0.18 * fract(iB.x * 7.31)) : mix(vec3(0.86, 0.92, 0.80), vec3(1.12, 1.06, 1.0), fract(iB.x * 7.31))); vO = col.a * col.a; vL = iB.yzw; vec3 w = q + onGround(vec3(iA.x, ${GROUND.toFixed(1)}, iA.y)); vV = cameraPosition - (modelMatrix * vec4(w, 1.0)).xyz; float D = distance(iA.xy, uEye.xz); vIn = 1.0 - (p.w > 0.5 ? smoothstep(${(FEW - 5).toFixed(1)}, ${FEW.toFixed(1)}, D) : smoothstep(uReach - 3.0, uReach, D)); vec4 mvPosition = modelViewMatrix * vec4(w, 1.0); vP = mvPosition.xyz; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tLeaf; uniform sampler2DArray tBark; uniform float uBloom, uBark; uniform vec3 uGrey; in vec2 vUv, vSun; in vec3 vL, vN, vC, vP, vQ, vV; in float vO, vUp, vIn; flat in float vK, vLime; ${C.LIGHT} ${LIT}
    // (a cell of the sheet that repeats: o its corner, s its size)
    vec3 tiled(vec2 f, vec2 dx, vec2 dy, vec2 o, vec2 s) { return textureGrad(tLeaf, o + s * (fract(f) * 0.992 + 0.004), dx * s, dy * s).rgb; }
    void main() {
      vec4 t; float leaf = 1.0, a = 1.0; vec3 n = normalize(vN), qx = dFdx(vQ), qy = dFdy(vQ); vec2 ux = dFdx(vUv), uy = dFdy(vUv);
      if (vK > 3.5) { vec3 m = abs(n); const float T = 1.0 / 1.5; vec2 f = m.y > max(m.x, m.z) ? vQ.xz : m.x > m.z ? vQ.zy : vQ.xy, fx = m.y > max(m.x, m.z) ? qx.xz : m.x > m.z ? qx.zy : qx.xy, fy = m.y > max(m.x, m.z) ? qy.xz : m.x > m.z ? qy.zy : qy.xy; t = vec4(tiled(f * vec2(T, -T), fx * T * 0.55, fy * T * 0.55, vec2(0.25, 0.75), vec2(0.25)), 1.0); }
      else if (vK < 0.5 || vK > 1.5) { leaf = 0.0; t = vec4(texture(tBark, vec3(vUv.x, vUv.y * 1.5, uBark)).rgb / uGrey, 1.0); }      // (the bark of its kind: make/barks.py. Its own colour is the shape's: trees.py)
      else {
        if (uBloom < 0.5 && (vC.b > vC.g * 1.12 || vC.r > vC.g * 1.7)) discard; t = texture(tLeaf, vUv, -0.7); vec2 d = vec2(textureSize(tLeaf, 0)); float lod = 0.5 * log2(max(dot(ux * d, ux * d), dot(uy * d, uy * d))) - 0.7;
        a = t.a * (1.0 + 0.22 * max(0.0, lod)) * smoothstep(0.04, 0.30, abs(dot(normalize(cross(dFdx(vP), dFdy(vP))), normalize(vP)))); /* (a spray seen along its own flat would be a streak) */ a = clamp((a - 0.42 - 0.70 * (1.0 - vIn)) / max(fwidth(a), 0.04) + 0.5, 0.0, 1.0);      /* (what goes does not grow clear, its leaves dwindle) */
      }
      if (a < 0.02 || (vIn < 0.5 && vK != 1.0)) discard; vec3 c = t.rgb * vC; if (leaf < 0.5) c = limed(c, vQ.y, vLime, t.g, vLime > 0.0 && vQ.y < 1.6 ? texture(tBark, vec3(vUv * vec2(0.37, 0.52) + 0.31, uBark)).g / uGrey.g : 1.0, vUv.x);
      gl_FragColor = vec4(c * treeLight(inGrove(vL, vUp), n, vO, vSun, leaf, normalize(vV), vUp), 1.0); ${C.END} gl_FragColor.a = a;
    }` });
  // two draws a shape: all of it near by, from FEW metres on what is left of it
  const shapes = meta.trees.map((t, i) => {
    const T = A[i], of = { p: new THREE.BufferAttribute(T.p, 4), nor: new THREE.BufferAttribute(T.nor, 4, true), pic: new THREE.BufferAttribute(T.uv, 2), col: new THREE.BufferAttribute(T.col, 4, true), vis: new THREE.BufferAttribute(T.vis, 4, true) };
    return { h: t.h, of, lots: [T.full, T.lite].map(ix => { const g = new THREE.InstancedBufferGeometry(); for (const [k, a] of Object.entries(of)) g.setAttribute(k, a); g.setIndex(new THREE.BufferAttribute(ix, 1)); const a = new Float32Array(MAX * 4), b = new Float32Array(MAX * 4); g.setAttribute('iA', inst(a, 4)); g.setAttribute('iB', inst(b, 4)); g.instanceCount = 0; const m = new THREE.Mesh(g, near); m.frustumCulled = false; m.visible = false; m.matrixAutoUpdate = false; m.name = 'tree'; m.onBeforeRender = () => { const [k, r, v, w] = meta.barks[t.k]; U.uBark.value = k; U.uGrey.value.set(r, v, w); near.uniformsNeedUpdate = true; }; group.add(m); return { m, g, a, b, n: 0, size: ix.length / 3 }; }) };
  }), lots = shapes.flatMap(S => S.lots);
  const quad = new THREE.PlaneGeometry(1, 1, 2, 1).translate(0, 0.5, 0);                    /* (two halves: one side of a crown may be narrower than the other) */ let was = null, dirty = true, reach = NEAR, aim = NEAR;
  const of = []; meta.trees.forEach((t, i) => { (of[t.k] = of[t.k] || []).push(i); }); const variant = (k, u) => { const q = of[k & 31] || of[1]; return q[Math.min(q.length - 1, Math.floor(u * 5.3 % 1 * q.length))]; }, own = new Map(), stale = T => { dirty = true; if (C.shade) C.shade.stale(T && [T.i * 200, T.j * 200, T.i * 200 + 200, T.j * 200 + 200]); };    // (own: what a building planted on its own ground (city.js: plant): one more lot, that lies at no square)
  function sow() { for (const [id, t] of C.planted || []) if (!own.has(id) || own.get(id).rows !== t) { fell(id); own.set(id, { rows: t, far: afar(t, group) }); stale(); } for (const id of [...own.keys()]) if (!C.planted.has(id)) fell(id); }
  function fell(id) { const q = own.get(id); if (!q) return; own.delete(id); if (q.far) { q.far.removeFromParent(); q.far.geometry.dispose(); } stale(); }
  /** the pictures of a lot of them, as they show from farther off */
  function afar(t, to) {
      const m = t.length / 8; if (!m) return null; const a = new Float32Array(m * 4), b = new Float32Array(m * 4);
      for (let i = 0; i < m; i++) { const [x, z, k, h, u, s, d, l] = t.subarray(8 * i, 8 * i + 8); a.set([x, z, variant(k, u) + 2048 * (k >> 5), h], 4 * i); b.set([u, s, d, l], 4 * i); }
      const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', quad.getAttribute('position')); g.setIndex(quad.getIndex()); g.setAttribute('iA', inst(a, 4)); g.setAttribute('iB', inst(b, 4)); g.instanceCount = m; let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let i = 0; i < m; i++) { x0 = Math.min(x0, t[8 * i]); x1 = Math.max(x1, t[8 * i]); z0 = Math.min(z0, t[8 * i + 1]); z1 = Math.max(z1, t[8 * i + 1]); }
      g.boundingSphere = to === group ? new THREE.Sphere(new THREE.Vector3((x0 + x1) / 2, GROUND + 8, (z0 + z1) / 2), Math.hypot(x1 - x0, z1 - z0) / 2 + 20) : new THREE.Sphere(new THREE.Vector3(100, GROUND + 8, 100), 160); const e = new THREE.Mesh(g, far); e.name = 'trees far'; e.matrixAutoUpdate = false; to.add(e); e.updateMatrixWorld(true); return e;
  }
  return {
    /** for their shade (shade.js): each shape's corners and faces, all of them and the fewer; the sheet of leaves; how a crown is narrowed. And where they stand: put(shape, x, z, how large, how it is narrowed, its turn, height, radius, kind) for every one within r */
    casters: { shapes: shapes.map(S => ({ of: S.of, full: S.lots[0].g.index, lite: S.lots[1].g.index })), leaf, ROOMY },
    cast(x, z, r, put) {
      const lot = (t, ox, oz) => { for (let i = 0; i < t.length; i += 8) { const X = t[i] + ox, Z = t[i + 1] + oz; if (Math.abs(X - x) > r || Math.abs(Z - z) > r) continue; const v = variant(t[i + 2], t[i + 4]), q = meta.trees[v]; if (q) put(v, X, Z, t[i + 3] / q.h, t[i + 2] >> 5, t[i + 4], t[i + 3], q.r * t[i + 3] / q.h, t[i + 2] & 31); } };
      for (const T of C.tiles.values()) { const t = T.treeRows, ox = T.i * 200, oz = T.j * 200; if (t && !(x < ox - r || x > ox + 200 + r || z < oz - r || z > oz + 200 + r)) lot(t, ox, oz); } for (const q of own.values()) lot(q.rows, 0, 0);
    },
    /** only their pictures, however near they stand (in the water's mirror) */
    plain(on) { if (on) { U.uEye.value.x += 1e6; for (const L of lots) L.m.visible = false; } else { U.uEye.value.x -= 1e6; for (const L of lots) L.m.visible = L.n > 0; } },
    /** in flower: May to July */
    bloom(on) { U.uBloom.value = on ? 1 : 0; },
    add(T) { T.treeRows = T.items.trees; T.treeFar = afar(T.treeRows, T.g); T.treeLime = null; stale(T); },
    drop(T) { if (T.treeFar) T.treeFar.geometry.dispose(); T.treeRows = null; stale(T); },
    /** every crown within r of a point: put(x, z, kind, height, radius) (shade.js) */
    crowns(x, z, r, put) {
      const lot = (t, ox, oz) => { for (let i = 0; i < t.length; i += 8) { const X = t[i] + ox, Z = t[i + 1] + oz; if (Math.abs(X - x) > r || Math.abs(Z - z) > r) continue; const q = meta.trees[variant(t[i + 2], t[i + 4])]; if (!q) continue; const k = t[i + 2] | 0, less = (k >> 5 & 7) / 12, on = k & 8192 ? less * 0.35 : less, wide = q.r * t[i + 3] / q.h, a = (k >> 8 & 31) / 16 * Math.PI, out = wide * (less - on) / 2; put(X - Math.cos(a) * out, Z - Math.sin(a) * out, k & 31, t[i + 3], wide * (1 - (less + on) / 2)); } };
      for (const T of C.tiles.values()) { const t = T.treeRows, ox = T.i * 200, oz = T.j * 200; if (t && !(x < ox - r || x > ox + 200 + r || z < oz - r || z > oz + 200 + r)) lot(t, ox, oz); } for (const q of own.values()) lot(q.rows, 0, 0);
    },
    tick(dt, x, z) {
      sow(); U.uEye.value.set(x, 0, z); if (reach !== aim) { const d = Math.min(1, Math.max(0, dt)) * 8; reach = aim > reach ? Math.min(aim, reach + d) : Math.max(aim, reach - d); U.uReach.value = reach; if (reach === aim) dirty = true; }
      for (const T of C.tiles.values()) if (T.limed && T.treeFar && T.treeLime !== T.limed) { const q = T.treeFar.geometry.getAttribute('iA'); T.treeLime = T.limed; dirty = true; for (let i = 0; i < T.limed.length; i++) if (T.limed[i]) { const v = q.array[4 * i + 2]; q.array[4 * i + 2] = v - v % 2048 + v % 512 + 512 * T.limed[i]; } q.needsUpdate = true; }                        // (street.js says which wear it once it has looked the square over)
      const gone = was ? Math.hypot(was[0] - x, was[1] - z) : 1e9; if (!dirty && gone < 1.5) return; was = [x, z]; dirty = false; const all = [], R = NEAR + 1.6;
      const lot = (t, ox, oz, lime) => { for (let i = 0; i < t.length; i += 8) { const X = t[i] + ox, Z = t[i + 1] + oz, d = Math.hypot(X - x, Z - z), S = d < R && shapes[variant(t[i + 2], t[i + 4])]; if (S) all.push([d, S, X, Z, t, i, lime ? lime[i >> 3] : 0]); } };
      for (const T of C.tiles.values()) { const t = T.treeRows, ox = T.i * 200, oz = T.j * 200; if (t && !(x < ox - R || x > ox + 200 + R || z < oz - R || z > oz + 200 + R)) lot(t, ox, oz, T.limed); } for (const q of own.values()) lot(q.rows, 0, 0);
      all.sort((a, b) => a[0] - b[0]); let sum = 0; aim = NEAR; for (const [d, S] of all) { sum += S.lots[d > FEW ? 1 : 0].size; if (sum > SUM && d > 12) { aim = Math.min(NEAR, d); break; } } if (gone > 30) U.uReach.value = reach = aim;
      for (const L of lots) L.n = 0; const last = Math.max(reach, aim) + 1.6;
      for (const [d, S, X, Z, t, i, lime] of all) { if (d > last) break; const L = S.lots[d > FEW + 1.6 ? 1 : 0], k = L.n; if (k >= MAX) continue; L.n++; L.a.set([X, Z, t[i + 3] / S.h, lime + 4 * (t[i + 2] >> 5)], 4 * k); L.b.set([t[i + 4], t[i + 5], t[i + 6], t[i + 7]], 4 * k); }
      for (const L of lots) { L.g.instanceCount = L.n; L.m.visible = L.n > 0; if (L.n) { L.g.getAttribute('iA').needsUpdate = true; L.g.getAttribute('iB').needsUpdate = true; } }
    },
  };
}

