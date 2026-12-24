/* What stands along the streets, for city.js: the trees (their own shapes near by, a picture of each from the side further
   off), the concrete poles with their wires, the tall lamps. Each thing is told of a square when it stands and when it goes. */
import * as THREE from 'three';

const GROUND = -13.4, TREE_NEAR = 46;
async function unzip(url) { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); const buf = await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(buf).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), at = 8 + n; return (k, C) => new C(buf.slice(at + h.at[k][0], at + h.at[k][0] + h.at[k][1] * C.BYTES_PER_ELEMENT)); }
async function pic(url, alpha = true) { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); const t = new THREE.Texture(await createImageBitmap(await r.blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' })); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t; }
const inst = (a, n) => new THREE.InstancedBufferAttribute(a, n);

export async function trees(C, base) {
  const meta = await fetch(base + 'trees.json').then(r => r.json()), [get, side, leaf] = await Promise.all([unzip(base + 'trees.bin'), pic(base + 'trees.webp'), pic(base + 'trees-leaves.webp')]), n = meta.trees.length, rows = Math.ceil(n / meta.per);
  leaf.wrapS = leaf.wrapT = THREE.ClampToEdgeWrapping; const group = new THREE.Group(); group.name = 'trees'; group.matrixAutoUpdate = false; C.group.add(group);
  const U = { ...C.U, tSide: { value: side }, tLeaf: { value: leaf }, uEye: { value: new THREE.Vector3() }, uBloom: { value: 1 } };                                 // (uBloom: flame trees and crape myrtles in flower, or not)
  const LIT = /* glsl */`
    /* deep in a grove (l.z over 1: how deep, 0..7) the foot of a tree stands in the others' shade, its crown does not; up: how high on it, 0..1 */
    vec3 inGrove(vec3 l, float up) { float g = floor(l.z) / 7.0, k = mix(1.0 - 0.80 * g, 1.0, smoothstep(0.22, 0.72, up)); return vec3(l.x * mix(1.0 - 0.62 * g, 1.0, smoothstep(0.22, 0.72, up)), l.y * k * k, fract(l.z)); }
    vec3 treeLight(vec3 l, vec3 n) { vec3 s = (skyOn(n) + uUp * 0.5 + (uN + uE + uS + uW) * 0.125) * 0.5; return (s * openTo(l.x, 0.5) + (uSunA + uSunB) * (l.y * 0.75 + 0.03) + uLamp * l.z * 0.8) * uWhite; }`;
  const far = new THREE.ShaderMaterial({ name: 'trees far', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 iA, iB; uniform vec3 uEye; out vec2 vUv; out vec3 vL, vN; out float vHue; uniform vec4 uCell[${n}];
    void main() {
      int k = int(iA.z + 0.5); vec4 q = uCell[k]; float s = iA.w / q.z; vec3 w = vec3(iA.x, ${GROUND.toFixed(1)}, iA.y); vec3 d = cameraPosition - (modelMatrix * vec4(w, 1.0)).xyz; float D = length(d.xz); vec2 f = D > 0.001 ? d.xz / D : vec2(0.0, 1.0); vec3 right = vec3(f.y, 0.0, -f.x); float flip = iB.x > 0.5 ? -1.0 : 1.0;
      vec3 p = w + right * position.x * q.x * s * flip + vec3(0.0, (position.y * q.x + q.y) * s, 0.0); vUv = vec2(q.w + position.x + 0.5, position.y); vL = iB.yzw; vHue = fract(iB.x * 7.31); vN = normalize(vec3(f.x, 0.55, f.y) + right * position.x * 1.2);
      vec4 mvPosition = modelViewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * mvPosition; vec3 e = (modelMatrix * vec4(w, 1.0)).xyz - uEye; if (dot(e.xz, e.xz) < ${(TREE_NEAR * TREE_NEAR).toFixed(1)}) gl_Position = vec4(2.0, 2.0, 2.0, 0.0);
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tSide; uniform float uBloom; in vec2 vUv; in vec3 vL, vN; in float vHue; ${C.LIGHT} ${LIT}
    void main() { float k = floor(vUv.x), u = fract(vUv.x); vec2 q = vec2((mod(k, ${meta.per.toFixed(1)}) + clamp(u, 0.004, 0.996)) / ${meta.per.toFixed(1)}, (floor(k / ${meta.per.toFixed(1)}) + 1.0 - clamp(vUv.y, 0.004, 0.996)) / ${rows.toFixed(1)}); vec4 t = texture(tSide, q); if (t.a < 0.42) discard; if (uBloom < 0.5 && (t.b > t.g * 1.12 || t.r > t.g * 1.7)) t.rgb = vec3(0.66, 0.90, 0.38) * dot(t.rgb, vec3(0.32, 0.45, 0.23)); vec3 c = t.rgb * mix(vec3(0.86, 0.92, 0.80), vec3(1.12, 1.06, 1.0), vHue); gl_FragColor = vec4(c * treeLight(inGrove(vL, vUv.y), normalize(vN)), 1.0); ${C.END} }` });
  U.uCell = { value: meta.trees.map((t, i) => new THREE.Vector4(t.w, t.y0, t.h, i)) };
  // the shapes: one geometry a tree, all on the same numbers
  const A = { pos: get('pos', Int16Array), nor: get('nor', Int8Array), uv: get('uv', Int16Array), col: get('col', Uint8Array), idx: get('idx', Uint16Array) };
  const near = new THREE.ShaderMaterial({ name: 'trees near', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec3 p; in vec4 nor, col; in vec2 pic; in vec4 iA, iB; uniform float uTime; const float uTall = 14.0; out vec2 vUv; out vec3 vL, vN, vC, vP; out float vO, vUp; flat out float vK;
    void main() {
      vUp = p.y / 1000.0 / uTall; float a = iB.x * 6.2832, c = cos(a), s = sin(a), k = iA.z; vec3 q = p / 1000.0 * k, m = nor.xyz; q = vec3(q.x * c + q.z * s, q.y, q.z * c - q.x * s); vN = vec3(m.x * c + m.z * s, m.y, m.z * c - m.x * s); vK = floor(nor.w * 127.0 + 0.5);
      if (vK > 0.5) { float t = dot(q, vec3(1.3, 0.7, 1.9)) + iA.x; q += vec3(sin(uTime * 1.1 + t), 0.5 * sin(uTime * 1.7 + t * 1.3), sin(uTime * 0.9 + t * 1.1)) * 0.035 * smoothstep(1.0, 6.0, q.y); }
      vUv = pic / 4096.0; vC = col.rgb * col.rgb * mix(vec3(0.86, 0.92, 0.80), vec3(1.12, 1.06, 1.0), fract(iB.x * 7.31)); vO = col.a * col.a; vL = iB.yzw; vec4 mvPosition = modelViewMatrix * vec4(q + vec3(iA.x, ${GROUND.toFixed(1)}, iA.y), 1.0); vP = mvPosition.xyz; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tLeaf; uniform float uBloom; in vec2 vUv; in vec3 vL, vN, vC, vP; in float vO, vUp; flat in float vK; ${C.LIGHT} ${LIT}
    void main() { if (uBloom < 0.5 && vK > 0.5 && (vC.b > vC.g * 1.12 || vC.r > vC.g * 1.7)) discard; vec4 t; if (vK > 2.5) t = texture(tLeaf, vec2(0.5 + 0.5 * vUv.x, 0.5 * (1.0 - vUv.y))); else if (vK > 1.5) t = texture(tLeaf, vec2(0.5 * vUv.x, 0.5 + 0.25 * (1.0 - vUv.y))); else if (vK > 0.5) t = texture(tLeaf, vec2(0.5 * vUv.x, 0.5 * (1.0 - vUv.y))); else { const vec2 s = vec2(0.496, 0.246); t = vec4(textureGrad(tLeaf, vec2(0.002, 0.752) + s * fract(vUv), dFdx(vUv) * s, dFdy(vUv) * s).rgb, 1.0); } if (vK > 0.5) t.a *= smoothstep(0.05, 0.32, abs(dot(normalize(cross(dFdx(vP), dFdy(vP))), normalize(vP)))); /* (a spray seen along its own flat would be a streak) */ if (t.a < 0.42) discard; vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; gl_FragColor = vec4(t.rgb * vC * treeLight(inGrove(vL, vUp), n) * vO, 1.0); ${C.END} }` });
  const bg = { p: new THREE.BufferAttribute(A.pos, 3), nor: new THREE.BufferAttribute(A.nor, 4, true), pic: new THREE.BufferAttribute(A.uv, 2), col: new THREE.BufferAttribute(A.col, 4, true) }, MAX = 48;
  const shapes = meta.trees.map((t, i) => { const [v0, nv, i0, ni] = t.at, g = new THREE.InstancedBufferGeometry(); for (const [k, s, C_, nrm] of [['p', 3, A.pos, false], ['nor', 4, A.nor, true], ['pic', 2, A.uv, false], ['col', 4, A.col, true]]) g.setAttribute(k, new THREE.BufferAttribute(C_.subarray(v0 * s, (v0 + nv) * s), s, nrm)); g.setIndex(new THREE.BufferAttribute(A.idx.subarray(i0, i0 + ni), 1)); const a = new Float32Array(MAX * 4), b = new Float32Array(MAX * 4); g.setAttribute('iA', inst(a, 4)); g.setAttribute('iB', inst(b, 4)); g.instanceCount = 0; const m = new THREE.Mesh(g, near); m.frustumCulled = false; m.visible = false; m.matrixAutoUpdate = false; m.name = 'tree'; group.add(m); return { m, g, a, b, h: t.h }; });
  const quad = new THREE.PlaneGeometry(1, 1).translate(0, 0.5, 0); let was = null, dirty = true;
  const variant = (k, u) => k * 2 + (u * 5.3 % 1 < 0.5 ? 0 : 1), own = new Map();    // (own: what a building planted on its own ground (city.js: plant): one more lot, that lies at no square)
  function sow() { for (const [id, t] of C.planted || []) if (!own.has(id) || own.get(id).rows !== t) { fell(id); own.set(id, { rows: t, far: afar(t, group) }); dirty = true; } for (const id of [...own.keys()]) if (!C.planted.has(id)) fell(id); }
  function fell(id) { const q = own.get(id); if (!q) return; own.delete(id); if (q.far) { q.far.removeFromParent(); q.far.geometry.dispose(); } dirty = true; }
  /** the pictures of a lot of them, as they show from farther off */
  function afar(t, to) {
      const m = t.length / 8; if (!m) return null; const a = new Float32Array(m * 4), b = new Float32Array(m * 4);
      for (let i = 0; i < m; i++) { const [x, z, k, h, u, s, d, l] = t.subarray(8 * i, 8 * i + 8); a.set([x, z, variant(k, u), h], 4 * i); b.set([u, s, d, l], 4 * i); }
      const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', quad.getAttribute('position')); g.setIndex(quad.getIndex()); g.setAttribute('iA', inst(a, 4)); g.setAttribute('iB', inst(b, 4)); g.instanceCount = m; let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9; for (let i = 0; i < m; i++) { x0 = Math.min(x0, t[8 * i]); x1 = Math.max(x1, t[8 * i]); z0 = Math.min(z0, t[8 * i + 1]); z1 = Math.max(z1, t[8 * i + 1]); }
      g.boundingSphere = to === group ? new THREE.Sphere(new THREE.Vector3((x0 + x1) / 2, GROUND + 8, (z0 + z1) / 2), Math.hypot(x1 - x0, z1 - z0) / 2 + 20) : new THREE.Sphere(new THREE.Vector3(100, GROUND + 8, 100), 160); const e = new THREE.Mesh(g, far); e.name = 'trees far'; e.matrixAutoUpdate = false; to.add(e); e.updateMatrixWorld(true); return e;
  }
  return {
    /** in flower: May to July */
    bloom(on) { U.uBloom.value = on ? 1 : 0; },
    add(T) { T.treeRows = T.items.trees; T.treeFar = afar(T.treeRows, T.g); dirty = true; },
    drop(T) { if (T.treeFar) T.treeFar.geometry.dispose(); T.treeRows = null; dirty = true; },
    tick(dt, x, z) {
      sow(); U.uEye.value.set(x, 0, z); if (!dirty && was && Math.hypot(was[0] - x, was[1] - z) < 1.5) return; was = [x, z]; dirty = false; const c = shapes.map(() => 0);
      const lot = (t, ox, oz) => { for (let i = 0; i < t.length; i += 8) { const X = t[i] + ox, Z = t[i + 1] + oz; if ((X - x) ** 2 + (Z - z) ** 2 >= TREE_NEAR * TREE_NEAR) continue; const q = variant(t[i + 2], t[i + 4]), S = shapes[q], k = c[q]; if (!S || k >= MAX) continue; c[q]++; S.a.set([X, Z, t[i + 3] / S.h, 0], 4 * k); S.b.set([t[i + 4], t[i + 5], t[i + 6], t[i + 7]], 4 * k); } };
      for (const T of C.tiles.values()) { const t = T.treeRows, ox = T.i * 200, oz = T.j * 200; if (t && !(x < ox - TREE_NEAR || x > ox + 200 + TREE_NEAR || z < oz - TREE_NEAR || z > oz + 200 + TREE_NEAR)) lot(t, ox, oz); } for (const q of own.values()) lot(q.rows, 0, 0);
      shapes.forEach((S, i) => { S.g.instanceCount = c[i]; S.m.visible = c[i] > 0; if (c[i]) { S.g.getAttribute('iA').needsUpdate = true; S.g.getAttribute('iB').needsUpdate = true; } });
    },
  };
}

/** poles, wires, lamps: shapes of a few boxes, one lot a square */
export function poles(C) {
  const box = (o, x0, y0, z0, x1, y1, z1, c, k = 0) => { const P = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]; for (const [a, b, d, e, n] of [[1, 0, 3, 2, [0, 0, -1]], [4, 5, 6, 7, [0, 0, 1]], [0, 4, 7, 3, [-1, 0, 0]], [5, 1, 2, 6, [1, 0, 0]], [3, 7, 6, 2, [0, 1, 0]], [0, 1, 5, 4, [0, -1, 0]]]) { const v = o.p.length / 3; for (const i of [a, b, d, e]) { o.p.push(...P[i]); o.n.push(...n); o.c.push(...c, k); } o.i.push(v, v + 1, v + 2, v, v + 2, v + 3); } };
  // (an arm points the way the pole looks: toward −z here, turned with it)
  const small = { p: [], n: [], c: [], i: [] }, tall = { p: [], n: [], c: [], i: [] }, cem = [0.33, 0.32, 0.295], steel = [0.42, 0.43, 0.44], grey = [0.36, 0.38, 0.40], blk = [0.03, 0.03, 0.03];
  box(small, -0.13, 0, -0.10, 0.13, 3, 0.10, cem); box(small, -0.11, 3, -0.085, 0.11, 8.4, 0.085, cem); box(small, -0.8, 7.6, -0.05, 0.8, 7.7, 0.05, steel); box(small, -0.55, 6.5, -0.05, 0.55, 6.58, 0.05, steel); box(small, -0.24, 2.5, -0.30, 0.24, 3.3, -0.10, grey); box(small, -0.17, 3.4, -0.26, 0.14, 3.85, -0.10, grey); box(small, -0.20, 5.9, -0.14, 0.20, 6.45, 0.14, blk); box(small, -0.03, 6.35, -1.3, 0.03, 6.41, -0.08, steel, 0.25); box(small, -0.09, 6.27, -1.5, 0.09, 6.36, -1.15, steel, 0.25); box(small, -0.07, 6.24, -1.46, 0.07, 6.27, -1.19, [0.8, 0.75, 0.6], 1);
  box(tall, -0.16, 0, -0.16, 0.16, 0.5, 0.16, steel); box(tall, -0.09, 0.5, -0.09, 0.09, 5, 0.09, steel); box(tall, -0.06, 5, -0.06, 0.06, 9.4, 0.06, steel); box(tall, -0.035, 9.4, -2.2, 0.035, 9.47, 0.06, steel); box(tall, -0.13, 9.36, -2.7, 0.13, 9.5, -2.05, grey); box(tall, -0.10, 9.33, -2.62, 0.10, 9.36, -2.15, [0.9, 0.85, 0.7], 1);
  const U = C.U, mat = new THREE.ShaderMaterial({ name: 'poles', glslVersion: THREE.GLSL3, fog: true, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 tone; in vec4 iA, iB; out vec3 vN, vL, vC, vO; out float vG; void main() { float c = cos(iA.z), s = sin(iA.z); vec3 q = vec3(position.x * c - position.z * s, position.y, position.x * s + position.z * c); vN = vec3(normal.x * c - normal.z * s, normal.y, normal.x * s + normal.z * c); if (tone.a > 0.1 && iA.w < 0.5) q *= 0.0; vC = tone.rgb; vO = position + vec3(iA.x, 0.0, iA.y) * 0.37; vG = tone.a > 0.9 ? 1.0 : 0.0; vL = iB.xyz; vec4 mvPosition = modelViewMatrix * vec4(q + vec3(iA.x, ${GROUND.toFixed(1)}, iA.y), 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`in vec3 vN, vL, vC, vO; in float vG; ${C.LIGHT} void main() { vec3 n = normalize(vN); float g = sin(vO.y * 1.7 + vO.x * 3.1) * 0.5 + sin(vO.y * 4.3 - vO.z * 5.0 + vO.x) * 0.3 + sin((vO.x + vO.z) * 61.0 + sin(vO.y * 2.1) * 2.0) * 0.2, rot = (1.0 + 0.14 * g) * mix(0.62, 1.0, smoothstep(0.0, 0.5, vO.y));                // (rain and dust on it; dark at the foot)
      vec3 l = lightOf(vec4(vL.x, vL.y * max(n.y, 0.4), 0.0, vL.z * max(n.y, 0.22)), n); gl_FragColor = vec4(vC * rot * l + vG * vec3(1.0, 0.70, 0.36) * uGlow * 14.0, 1.0); ${C.END} }` });
  const wire = new THREE.ShaderMaterial({ name: 'wires', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 way; void main() { vec4 w = modelMatrix * vec4(position, 1.0); vec3 v = cameraPosition - w.xyz; float D = length(v); vec3 s = normalize(cross(way.xyz, v)); w.xyz += s * way.w * max(1.0, D * 0.00045 / abs(way.w)); vec4 mvPosition = viewMatrix * w; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`${C.LIGHT} void main() { gl_FragColor = vec4(vec3(0.016) * lightOf(vec4(0.7, 0.0, 0.0, 0.2), vec3(0.0, 1.0, 0.0)), 1.0); ${C.END} }` });
  const geoOf = o => ({ position: new THREE.BufferAttribute(new Float32Array(o.p), 3), normal: new THREE.BufferAttribute(new Float32Array(o.n), 3), tone: new THREE.BufferAttribute(new Float32Array(o.c), 4), index: new THREE.BufferAttribute(new Uint16Array(o.i), 1) }), G = [geoOf(small), geoOf(tall)];
  return {
    add(T) {
      const s = T.items.poles, m = s.length / 8; T.poleM = []; for (const k of [0, 1]) { const a = [], b = []; for (let i = 0; i < m; i++) { const r = s.subarray(8 * i, 8 * i + 8); if (r[2] !== k) continue; a.push(r[0], r[1], r[3], 1); b.push(r[5], r[6], r[7], 0); } if (!a.length) continue; const g = new THREE.InstancedBufferGeometry(); for (const n of ['position', 'normal', 'tone']) g.setAttribute(n, G[k][n]); g.setIndex(G[k].index); g.setAttribute('iA', inst(new Float32Array(a), 4)); g.setAttribute('iB', inst(new Float32Array(b), 4)); g.instanceCount = a.length / 4; g.boundingSphere = new THREE.Sphere(new THREE.Vector3(100, GROUND + 5, 100), 150); const e = new THREE.Mesh(g, mat); e.matrixAutoUpdate = false; e.name = 'poles'; e.userData.far = k ? 1e9 : 330; T.g.add(e); e.updateMatrixWorld(true); T.poleM.push(e); }
      const w = T.items.wires; if (!w || !w.length) return; const p = [], d = [], ix = [], N = 7;
      for (let i = 0; i < w.length; i += 5) { const [x0, z0, x1, z1, u] = w.subarray(i, i + 5), dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz), nx = -dz / L, nz = dx / L; for (const [y, o, t, g] of [[7.72, -0.7, 0.008, 0.5], [7.72, 0.7, 0.008, 0.55], [6.62, -0.45, 0.016, 0.7], [6.62, 0.1, 0.03, 0.85 + u * 0.4], [6.35, 0.0, 0.045, 1.0 + u * 0.5], [6.1, 0.12, 0.022, 1.2]]) { const b = p.length / 3; for (let k = 0; k <= N; k++) { const f = k / N, sag = 4 * f * (1 - f) * g * L / 28; for (const e of [1, -1]) { p.push(x0 + dx * f + nx * o, y - sag + GROUND, z0 + dz * f + nz * o); d.push(dx / L, -4 * (1 - 2 * f) * g / 28, dz / L, t * e); } if (k < N) ix.push(b + 2 * k, b + 2 * k + 1, b + 2 * k + 2, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2); } } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(p), 3)); g.setAttribute('way', new THREE.BufferAttribute(new Float32Array(d), 4)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(ix), 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(100, GROUND + 6, 100), 170); const e = new THREE.Mesh(g, wire); e.matrixAutoUpdate = false; e.name = 'wires'; e.userData.far = 220; T.g.add(e); e.updateMatrixWorld(true); T.poleM.push(e);
    },
    drop(T) { for (const e of T.poleM || []) e.geometry.dispose(); },
    /** wires and the thin poles are drawn as far as they can be made out; the tall lamps from anywhere */
    tick(dt, x, z) { for (const T of C.tiles.values()) if (T.poleM) { const d = Math.hypot(Math.max(T.i * 200 - x, 0, x - (T.i + 1) * 200), Math.max(T.j * 200 - z, 0, z - (T.j + 1) * 200)); for (const e of T.poleM) e.visible = d < e.userData.far; } },
  };
}
