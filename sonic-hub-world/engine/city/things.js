/* What stands along the streets, for city.js: the trees (their own shapes near by, a picture of each from the side further
   off), the concrete poles with their wires, the tall lamps. Each thing is told of a square when it stands and when it goes. */
import * as THREE from 'three';

const TOUCH = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches, GROUND = -13.4, TREE_NEAR = TOUCH ? 28 : 46, TREE_SUM = TOUCH ? 1.8e5 : 2.4e5, GROVE_SUM = 1e5;
/* (nearer than TREE_NEAR a tree is a shape of some ten thousand triangles, beyond it a picture; a telephone's screen is small enough for less. Where many stand close, as round Hồ Gươm, only as many of the nearest are shapes as come to TREE_SUM triangles; in the courts of a building that planted its own, as Văn Miếu, where halls and steles stand between them, to GROVE_SUM) */
async function unzip(url) { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); const buf = await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), n = new DataView(buf).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), at = 8 + n;
  // (packed: every column by itself, each number as its step from the one before, the low bytes first, then the high ones: make/trees.py, pack)
  if (h.v === 2) { const u = new Uint8Array(buf); return (k, C) => { const [o, m, c] = h.at[k], two = C.BYTES_PER_ELEMENT > 1, out = new C(m * c); for (let i = 0, p = at + o; i < c; i++, p += two ? 2 * m : m) for (let r = 0, v = 0; r < m; r++) { const z = two ? u[p + r] | u[p + m + r] << 8 : u[p + r]; v = v + (z >>> 1 ^ -(z & 1)) & 65535; out[r * c + i] = v; } return out; }; }
  return (k, C) => new C(buf.slice(at + h.at[k][0], at + h.at[k][0] + h.at[k][1] * C.BYTES_PER_ELEMENT)); }
async function pic(url, alpha = true) { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); const t = new THREE.Texture(await createImageBitmap(await r.blob(), { premultiplyAlpha: 'none', colorSpaceConversion: 'none' })); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t; }
const inst = (a, n) => new THREE.InstancedBufferAttribute(a, n);

export async function trees(C, base) {
  const meta = await fetch(base + 'trees.json').then(r => r.json()), [get, side, leaf, bark] = await Promise.all([unzip(base + 'trees.bin'), pic(base + 'trees.webp'), pic(base + 'trees-leaves.webp'), C.pictures(base + 'trees-bark.webp', 512, 4, 16, 8)]), n = meta.trees.length, rows = Math.ceil(n / meta.per);
  leaf.wrapS = leaf.wrapT = THREE.ClampToEdgeWrapping; const group = new THREE.Group(); group.name = 'trees'; group.matrixAutoUpdate = false; C.group.add(group);
  const U = { ...C.U, tSide: { value: side }, tLeaf: { value: leaf }, tBark: { value: bark }, uKind: { value: 0 }, uEye: { value: new THREE.Vector3() }, uNear2: { value: TREE_NEAR * TREE_NEAR }, uBloom: { value: 1 } };                                 // (uBloom: flame trees and crape myrtles in flower, or not)
  const LIT = /* glsl */`
    /* deep in a grove (l.z over 1: how deep, 0..7) the foot of a tree stands in the others' shade, its crown does not; up: how high on it, 0..1 */
    vec3 inGrove(vec3 l, float up) { float g = floor(l.z) / 7.0, k = mix(1.0 - 0.80 * g, 1.0, smoothstep(0.22, 0.72, up)); return vec3(l.x * mix(1.0 - 0.62 * g, 1.0, smoothstep(0.22, 0.72, up)), l.y * k * k, fract(l.z)); }
    /** l: the sky, the sun, the lamps where the tree stands; n: out of the crown there; o: how much light finds its way in to that spot; v: from the eye to it */
    vec3 treeLight(vec3 l, vec3 n, float o, vec3 v) {
      vec2 w = uSunA.r > 0.0 ? uLeafWayA : uLeafWayB; vec3 to = normalize(vec3(-w.x, 1.0, -w.y)), sky = (skyOn(n) * 0.55 + (uUp + uN + uE + uS + uW) * 0.09) * openTo(l.x, 0.5) * o, sun = uSunA + uSunB; float d = dot(n, to), back = max(0.0, dot(v, to));
      return (sky + sun * l.y * (0.62 * smoothstep(-0.25, 1.0, d) * mix(0.35, 1.0, o) + 0.05 * o) + sun * l.y * vec3(0.86, 1.0, 0.38) * (0.08 + 0.34 * back * back) * o + uLamp * l.z * 0.8 * o) * uWhite;
    }
    /** how much of a point of the picture a leaf fills: near by its own edge, from afar as much as it does on the average, never two sprays the same way (id) */
    float covers(float a, vec2 at, vec2 size, float id) {
      vec2 x = dFdx(at) * size, y = dFdy(at) * size; float lod = max(0.0, 0.5 * log2(max(dot(x, x), dot(y, y)))), h = fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))) + id);
      return mix(clamp((a - 0.45) / max(fwidth(a), 0.02) + 0.5, 0.0, 1.0), clamp(a * 1.12 + (h - 0.5) * 0.5 * (1.0 - abs(2.0 * a - 1.0)), 0.0, 1.0), smoothstep(0.2, 1.4, lod));
    }`;
  const far = new THREE.ShaderMaterial({ name: 'trees far', glslVersion: THREE.GLSL3, fog: true, alphaToCoverage: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 iA, iB; uniform vec3 uEye; uniform float uNear2; out vec2 vUv; out vec3 vL, vN, vV; out float vHue; uniform vec4 uCell[${n}];
    void main() {
      int k = int(iA.z + 0.5); vec4 q = uCell[k]; float s = iA.w / q.z; vec3 w = onGround(vec3(iA.x, ${GROUND.toFixed(1)}, iA.y)); vec3 d = cameraPosition - (modelMatrix * vec4(w, 1.0)).xyz; float D = length(d.xz); vec2 f = D > 0.001 ? d.xz / D : vec2(0.0, 1.0); vec3 right = vec3(f.y, 0.0, -f.x); float flip = iB.x > 0.5 ? -1.0 : 1.0;
      vec3 p = w + right * position.x * q.x * s * flip + vec3(0.0, (position.y * q.x + q.y) * s, 0.0); vUv = vec2(q.w + position.x + 0.5, position.y); vL = iB.yzw; vHue = fract(iB.x * 7.31); vN = normalize(vec3(f.x, 0.55, f.y) + right * position.x * 1.2);
      vV = (modelMatrix * vec4(p, 1.0)).xyz - cameraPosition; vec4 mvPosition = modelViewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * mvPosition; vec3 e = (modelMatrix * vec4(w, 1.0)).xyz - uEye; if (dot(e.xz, e.xz) < uNear2) gl_Position = vec4(2.0, 2.0, 2.0, 0.0);
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tSide; uniform float uBloom; in vec2 vUv; in vec3 vL, vN, vV; in float vHue; ${C.LIGHT} ${LIT}
    void main() { float k = floor(vUv.x), u = fract(vUv.x); vec2 q = vec2((mod(k, ${meta.per.toFixed(1)}) + clamp(u, 0.004, 0.996)) / ${meta.per.toFixed(1)}, (floor(k / ${meta.per.toFixed(1)}) + 1.0 - clamp(vUv.y, 0.004, 0.996)) / ${rows.toFixed(1)}); vec4 t = texture(tSide, q); t.a = covers(t.a, q, vec2(textureSize(tSide, 0)), vHue); if (t.a < 0.13) discard; if (uBloom < 0.5 && (t.b > t.g * 1.12 || t.r > t.g * 1.7)) t.rgb = vec3(0.66, 0.90, 0.38) * dot(t.rgb, vec3(0.32, 0.45, 0.23)); vec3 c = mix(vec3(dot(t.rgb, vec3(0.30, 0.59, 0.11))), t.rgb, 0.84) * mix(vec3(0.84, 0.84, 0.78), vec3(1.02, 0.92, 0.88), vHue); gl_FragColor = vec4(c * treeLight(inGrove(vL, vUv.y), normalize(vN), 0.9, normalize(vV)), t.a); ${C.END} }` });
  U.uCell = { value: meta.trees.map((t, i) => new THREE.Vector4(t.w, t.y0, t.h, i)) };
  // the shapes: one geometry a tree, all on the same numbers
  const A = { pos: get('pos', Int16Array), nor: get('nor', Int8Array), uv: get('uv', Int16Array), col: get('col', Uint8Array), idx: get('idx', Uint16Array) };
  const near = new THREE.ShaderMaterial({ name: 'trees near', glslVersion: THREE.GLSL3, fog: true, alphaToCoverage: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec3 p; in vec4 nor, col; in vec2 pic; in vec4 iA, iB; uniform float uTime; const float uTall = 14.0; out vec2 vUv; out vec3 vL, vN, vC, vP, vV; out float vO, vUp; flat out float vK, vWash, vFoot;
    void main() { vec3 foot = onGround(vec3(iA.x, ${GROUND.toFixed(1)}, iA.y)); vFoot = foot.y;
      vUp = p.y / 1000.0 / uTall; vWash = iA.w > 1.5 ? 0.6 : iA.w > 0.5 ? fract(iB.x * 13.73) : 1.0; float a = iB.x * 6.2832, c = cos(a), s = sin(a), k = iA.z; vec3 q = p / 1000.0 * k, m = nor.xyz; q = vec3(q.x * c + q.z * s, q.y, q.z * c - q.x * s); vN = vec3(m.x * c + m.z * s, m.y, m.z * c - m.x * s); vK = floor(nor.w * 127.0 + 0.5);
      if (vK > 0.5) { float t = dot(q, vec3(1.3, 0.7, 1.9)) + iA.x; q += vec3(sin(uTime * 1.1 + t), 0.5 * sin(uTime * 1.7 + t * 1.3), sin(uTime * 0.9 + t * 1.1)) * 0.035 * smoothstep(1.0, 6.0, q.y); }
      vUv = pic / 4096.0; vC = col.rgb * col.rgb * mix(vec3(0.86, 0.92, 0.80), vec3(1.12, 1.06, 1.0), fract(iB.x * 7.31)); vO = col.a * col.a; vL = iB.yzw; vec4 mvPosition = modelViewMatrix * vec4(q + foot, 1.0); vP = mvPosition.xyz; vV = (modelMatrix * vec4(q + foot, 1.0)).xyz - cameraPosition; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`
    uniform sampler2D tLeaf; uniform sampler2DArray tBark; uniform float uBloom, uKind; in vec2 vUv; in vec3 vL, vN, vC, vP, vV; in float vO, vUp; flat in float vK, vWash, vFoot; ${C.LIGHT} ${LIT}
    void main() {
      if (uBloom < 0.5 && vK > 2.5) discard; vec4 t; vec3 n = normalize(vN), v = normalize(vV);
      if (vK > 0.5) { vec2 q = vec2(vUv.x, 1.0 - vUv.y); t = texture(tLeaf, q); t.a = covers(t.a, q, vec2(2048.0, 1024.0), dot(vN, vec3(7.3, 11.9, 5.1)) + dot(vC, vec3(31.7, 17.3, 23.9))) * smoothstep(0.03, 0.22, abs(dot(normalize(cross(dFdx(vP), dFdy(vP))), normalize(vP)))); if (t.a < 0.13) discard; t.rgb = mix(vec3(dot(t.rgb, vec3(0.30, 0.59, 0.11))), t.rgb, 0.80) * vec3(1.00, 0.90, 0.80); }                      // (a spray seen along its own flat would be a streak)
      else { t = vec4(texture(tBark, vec3(vUv, vK < -0.5 ? 15.0 : uKind)).rgb, 1.0); if (!gl_FrontFacing) n = -n; }      // (its own bark: make/barks.py; the stakes' wood)
      vec3 c = t.rgb * vC;
      if (vK < 0.5) {                                                          // bark, a little grey with the street's dust; those street.js names are limewashed to a metre up, every third with a red line above it
        c = mix(c, vec3(dot(c, vec3(0.33))), 0.14) * 0.86; float y = vV.y + cameraPosition.y - vFoot, e = 1.02 + 0.03 * sin(vUv.x * 31.0);
        if (vWash < 0.999) { c = mix(c, vec3(0.50, 0.49, 0.45) * (0.55 + 0.9 * t.g), smoothstep(e + 0.02, e - 0.02, y) * (0.55 + 0.4 * smoothstep(0.1, 0.5, y))); if (vWash < 0.33) c = mix(c, vec3(0.30, 0.045, 0.03), 0.8 * smoothstep(0.07, 0.05, abs(y - e - 0.06))); }
      }
      vec3 l_ = inGrove(vL, vUp); if (vK < 0.5) l_.y *= 0.25 + 0.75 * vO;      // (the trunk stands in its own crown's shade)
      gl_FragColor = vec4(c * treeLight(l_, n, vO, v), t.a); ${C.END} }` });
  const bg = { p: new THREE.BufferAttribute(A.pos, 3), nor: new THREE.BufferAttribute(A.nor, 4, true), pic: new THREE.BufferAttribute(A.uv, 2), col: new THREE.BufferAttribute(A.col, 4, true) }, MAX = 48;
  const shapes = meta.trees.map((t, i) => { const [v0, nv, i0, ni] = t.at, g = new THREE.InstancedBufferGeometry(); for (const [k, s, C_, nrm] of [['p', 3, A.pos, false], ['nor', 4, A.nor, true], ['pic', 2, A.uv, false], ['col', 4, A.col, true]]) g.setAttribute(k, new THREE.BufferAttribute(C_.subarray(v0 * s, (v0 + nv) * s), s, nrm)); g.setIndex(new THREE.BufferAttribute(A.idx.subarray(i0, i0 + ni), 1)); const a = new Float32Array(MAX * 4), b = new Float32Array(MAX * 4); g.setAttribute('iA', inst(a, 4)); g.setAttribute('iB', inst(b, 4)); g.instanceCount = 0; const m = new THREE.Mesh(g, near); m.frustumCulled = false; m.visible = false; m.matrixAutoUpdate = false; m.name = 'tree'; m.onBeforeRender = () => { U.uKind.value = t.k === 15 ? 0 : t.k; near.uniformsNeedUpdate = true; }; group.add(m); return { m, g, a, b, h: t.h, n: ni / 3 }; });
  const quad = new THREE.PlaneGeometry(1, 1).translate(0, 0.5, 0); let was = null, dirty = true;
  const of = []; meta.trees.forEach((t, i) => { (of[t.k] = of[t.k] || []).push(i); }); const variant = (k, u) => { const q = of[k] || of[1]; return q[Math.min(q.length - 1, Math.floor(u * 5.3 % 1 * q.length))]; }, own = new Map();    // (own: what a building planted on its own ground (city.js: plant): one more lot, that lies at no square)
  function sow() { for (const [id, t] of C.planted || []) if (!own.has(id) || own.get(id).rows !== t) { fell(id); own.set(id, { rows: t, far: afar(t, group) }); dirty = true; if (C.shade) C.shade.stale(); } for (const id of [...own.keys()]) if (!C.planted.has(id)) fell(id); }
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
    add(T) { T.treeRows = T.items.trees; T.treeFar = afar(T.treeRows, T.g); dirty = true; if (C.shade) C.shade.stale(); },
    drop(T) { if (T.treeFar) T.treeFar.geometry.dispose(); T.treeRows = null; dirty = true; if (C.shade) C.shade.stale(); },
    /** every crown within r of a point: put(x, z, kind, height, radius) (shade.js) */
    crowns(x, z, r, put) {
      const lot = (t, ox, oz) => { for (let i = 0; i < t.length; i += 8) { const X = t[i] + ox, Z = t[i + 1] + oz; if (Math.abs(X - x) > r || Math.abs(Z - z) > r) continue; const q = meta.trees[variant(t[i + 2], t[i + 4])]; if (q) put(X, Z, t[i + 2], t[i + 3], q.r * t[i + 3] / q.h); } };
      for (const T of C.tiles.values()) { const t = T.treeRows, ox = T.i * 200, oz = T.j * 200; if (t && !(x < ox - r || x > ox + 200 + r || z < oz - r || z > oz + 200 + r)) lot(t, ox, oz); } for (const q of own.values()) lot(q.rows, 0, 0);
    },
    tick(dt, x, z) {
      sow(); for (const T of C.tiles.values()) if (T.limed && T.limed !== T.limedAs) { T.limedAs = T.limed; dirty = true; }      // (street.js says a little later which trunks are white)
      if (!dirty && was && Math.hypot(was[0] - x, was[1] - z) < 1.5) return; was = [x, z]; dirty = false; const c = shapes.map(() => 0), all = [];
      const lot = (t, ox, oz, limed, mine = false) => { for (let i = 0; i < t.length; i += 8) { const X = t[i] + ox, Z = t[i + 1] + oz, d = (X - x) ** 2 + (Z - z) ** 2, q = d < TREE_NEAR * TREE_NEAR ? variant(t[i + 2], t[i + 4]) : -1; if (shapes[q]) all.push([d, q, t, i, X, Z, limed ? limed[i / 8] : 0, mine]); } };
      for (const T of C.tiles.values()) { const t = T.treeRows, ox = T.i * 200, oz = T.j * 200; if (t && !(x < ox - TREE_NEAR || x > ox + 200 + TREE_NEAR || z < oz - TREE_NEAR || z > oz + 200 + TREE_NEAR)) lot(t, ox, oz, T.limed); } for (const q of own.values()) lot(q.rows, 0, 0, null, true);
      const most = all.reduce((n, a) => n + (a[7] && a[0] < 900 ? 1 : 0), 0) > 3 ? GROVE_SUM : TREE_SUM;      // (a[7]: a building planted it)
      all.sort((a, b) => a[0] - b[0]); let sum = 0, near2 = TREE_NEAR * TREE_NEAR; for (const [d, q, t, i, X, Z, lime] of all) { const S = shapes[q], k = c[q]; sum += S.n; if (k >= MAX || (sum > most && d > 64)) { near2 = d - 1e-3; break; } c[q]++; S.a.set([X, Z, t[i + 3] / S.h, lime], 4 * k); S.b.set([t[i + 4], t[i + 5], t[i + 6], t[i + 7]], 4 * k); }
      U.uEye.value.set(x, 0, z); U.uNear2.value = near2;
      shapes.forEach((S, i) => { S.g.instanceCount = c[i]; S.m.visible = c[i] > 0; if (c[i]) { S.g.getAttribute('iA').needsUpdate = true; S.g.getAttribute('iB').needsUpdate = true; } });
    },
  };
}

/** poles, wires, lamps: shapes of a few boxes, one lot a square */
export function poles(C) {
  const box = (o, x0, y0, z0, x1, y1, z1, c, k = 0) => { const P = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]]; for (const [a, b, d, e, n] of [[1, 0, 3, 2, [0, 0, -1]], [4, 5, 6, 7, [0, 0, 1]], [0, 4, 7, 3, [-1, 0, 0]], [5, 1, 2, 6, [1, 0, 0]], [3, 7, 6, 2, [0, 1, 0]], [0, 1, 5, 4, [0, -1, 0]]]) { const v = o.p.length / 3; for (const i of [a, b, d, e]) { o.p.push(...P[i]); o.n.push(...n); o.c.push(...c, k); } o.i.push(v, v + 1, v + 2, v, v + 2, v + 3); } };
  // (an arm points the way the pole looks: toward −z here, turned with it)
  /** a bar from one point to another, four-sided, so thick here and so thick there */
  const bar = (o, A, B, ra, rb, c, k = 0) => {
    const d = [0, 1, 2].map(i => B[i] - A[i]), L = Math.hypot(...d), u = d.map(v => v / L), h = Math.abs(u[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], s = [u[1] * h[2] - u[2] * h[1], u[2] * h[0] - u[0] * h[2], u[0] * h[1] - u[1] * h[0]], l = Math.hypot(...s), a = s.map(v => v / l), b = [u[1] * a[2] - u[2] * a[1], u[2] * a[0] - u[0] * a[2], u[0] * a[1] - u[1] * a[0]];
    const at = (P, r, i) => { const [p, q] = [[1, 1], [-1, 1], [-1, -1], [1, -1]][i % 4]; return P.map((v, k) => v + (a[k] * p + b[k] * q) * r * 0.7071); };
    for (let i = 0; i < 4; i++) { const v = o.p.length / 3, n = [0, 1, 2].map(k => [b, a, b, a][i][k] * [1, -1, -1, 1][i]); for (const q of [at(A, ra, i), at(A, ra, i + 1), at(B, rb, i + 1), at(B, rb, i)]) { o.p.push(...q); o.n.push(...n); o.c.push(...c, k); } o.i.push(v, v + 1, v + 2, v, v + 2, v + 3); }
  };
  const lot = () => ({ p: [], n: [], c: [], i: [] }), small = lot(), ladder = lot(), tall = lot(), arm = lot(), two = lot(), globe = lot(), slope = lot(), mast = lot(), cem = [0.165, 0.158, 0.143], steel = [0.36, 0.37, 0.38], grey = [0.32, 0.34, 0.35], blk = [0.03, 0.03, 0.03], dullish = [0.22, 0.25, 0.24];
  /** what every concrete pole carries: the cross-arms with their white insulators, the boxes of the meters, a black sleeve where the bundles are tied, the arm with its bulb (iA.w), and at a man's height what was glued on it */
  const gear = o => {
    box(o, -0.8, 7.6, -0.05, 0.8, 7.7, 0.05, steel); box(o, -0.55, 6.5, -0.05, 0.55, 6.58, 0.05, steel); for (const x of [-0.7, -0.25, 0.25, 0.7]) box(o, x - 0.035, 7.7, -0.035, x + 0.035, 7.84, 0.035, [0.62, 0.60, 0.55]); for (const x of [-0.45, 0.1, 0.45]) box(o, x - 0.03, 6.58, -0.03, x + 0.03, 6.70, 0.03, [0.40, 0.22, 0.14]);
    box(o, -0.26, 2.55, -0.34, 0.24, 3.25, -0.11, [0.44, 0.46, 0.46]); box(o, -0.20, 2.72, -0.345, 0.18, 3.05, -0.34, [0.13, 0.15, 0.16]); box(o, -0.17, 3.40, -0.28, 0.14, 3.85, -0.11, grey); box(o, -0.13, 3.50, -0.285, 0.10, 3.72, -0.28, [0.16, 0.18, 0.19]); box(o, 0.12, 2.9, -0.12, 0.32, 3.35, 0.10, [0.50, 0.49, 0.44]); box(o, -0.02, 3.85, -0.17, 0.03, 5.9, -0.12, blk);
    box(o, -0.21, 5.85, -0.15, 0.21, 6.42, 0.15, blk); box(o, -0.18, 5.10, -0.13, 0.19, 5.36, 0.14, blk); box(o, -0.03, 6.35, -1.3, 0.03, 6.41, -0.08, steel, 0.25); box(o, -0.09, 6.27, -1.5, 0.09, 6.36, -1.15, steel, 0.25); box(o, -0.07, 6.24, -1.46, 0.07, 6.27, -1.19, [0.8, 0.75, 0.6], 1);
    for (const [x, y, w, h, c] of [[-0.09, 1.10, 0.15, 0.21, [0.70, 0.68, 0.60]], [-0.07, 1.42, 0.17, 0.12, [0.72, 0.60, 0.22]], [-0.10, 0.78, 0.12, 0.17, [0.60, 0.61, 0.62]], [0.0, 1.66, 0.10, 0.15, [0.66, 0.64, 0.58]]]) { box(o, x, y, -0.128, x + w, y + h, -0.122, c); box(o, x, y + 0.24, 0.122, x + w, y + h + 0.24, 0.128, c); }
  };
  box(small, -0.13, 0, -0.12, 0.13, 3, 0.12, cem); box(small, -0.11, 3, -0.10, 0.11, 8.4, 0.10, cem); gear(small);
  // (a steel lamp from afar: its post, its arm, its head with the glass under it)
  const slim = lot(); box(slim, -0.10, 0, -0.10, 0.10, 8.6, 0.10, dullish); box(slim, -0.04, 8.5, -2.2, 0.04, 8.6, 0.1, dullish); box(slim, -0.13, 8.48, -2.7, 0.13, 8.62, -2.05, dullish); box(slim, -0.10, 8.44, -2.62, 0.10, 8.48, -2.15, [0.9, 0.85, 0.7], 1);
  // (either sort from a square away: the shaft, its cross-arms, its largest box, the bulb on its arm)
  const plain = lot(); box(plain, -0.12, 0, -0.11, 0.12, 8.4, 0.11, cem); box(plain, -0.8, 7.6, -0.05, 0.8, 7.7, 0.05, steel); box(plain, -0.55, 6.5, -0.05, 0.55, 6.58, 0.05, steel); box(plain, -0.26, 2.55, -0.34, 0.24, 3.25, -0.11, [0.44, 0.46, 0.46]); box(plain, -0.21, 5.85, -0.15, 0.21, 6.42, 0.15, blk); box(plain, -0.09, 6.27, -1.5, 0.09, 6.36, -0.08, steel, 0.25); box(plain, -0.07, 6.24, -1.46, 0.07, 6.27, -1.19, [0.8, 0.75, 0.6], 1);
  // (the other sort, cast like a ladder: two legs with a web between them that is open in fields)
  for (const s of [-1, 1]) { box(ladder, s < 0 ? -0.155 : 0.085, 0, -0.12, s < 0 ? -0.085 : 0.155, 4, 0.12, cem); box(ladder, s < 0 ? -0.135 : 0.075, 4, -0.10, s < 0 ? -0.075 : 0.135, 8.6, 0.10, cem); } box(ladder, -0.085, 0, -0.05, 0.085, 1.5, 0.05, cem); for (let y = 1.95; y < 8.5; y += 0.62) box(ladder, -0.085, y, -0.045, 0.085, y + 0.2, 0.045, cem); gear(ladder);
  box(tall, -0.16, 0, -0.16, 0.16, 0.5, 0.16, steel); box(tall, -0.09, 0.5, -0.09, 0.09, 5, 0.09, steel); box(tall, -0.06, 5, -0.06, 0.06, 9.4, 0.06, steel); box(tall, -0.035, 9.4, -2.2, 0.035, 9.47, 0.06, steel); box(tall, -0.13, 9.36, -2.7, 0.13, 9.5, -2.05, grey); box(tall, -0.10, 9.33, -2.62, 0.10, 9.36, -2.15, [0.9, 0.85, 0.7], 1);
  /** a lamp's head at the end of an arm: its housing, and the glass under it */
  const head = (o, y, z, c) => { bar(o, [0, y, z], [0, y + 0.07, z - 0.62], 0.15, 0.10, c); box(o, -0.085, y - 0.09, z - 0.55, 0.085, y - 0.055, z - 0.10, [0.9, 0.85, 0.7], 1); };
  const dull = [0.15, 0.16, 0.165], green = [0.17, 0.25, 0.20];
  // one long arm bent over the roadway (Vạn Phúc, Đội Cấn): dark grey steel
  box(arm, -0.17, 0, -0.17, 0.17, 0.08, 0.17, dull); bar(arm, [0, 0.08, 0], [0, 6.6, 0], 0.125, 0.075, dull); { let q = [0, 6.6, 0]; for (let k = 1; k <= 6; k++) { const a = k / 6 * 1.36, n = [0, 6.6 + 2.0 * Math.sin(a), -2.3 * (1 - Math.cos(a))]; bar(arm, q, n, 0.07 - k * 0.003, 0.067 - k * 0.003, dull); q = n; } head(arm, q[1] - 0.02, q[2] + 0.05, dull); }
  // two straight arms in a V, the longer one over the roadway (Vạn Bảo, Kim Mã): green steel
  box(two, -0.16, 0, -0.16, 0.16, 0.08, 0.16, green); bar(two, [0, 0.08, 0], [0, 7.6, 0], 0.115, 0.065, green); bar(two, [0, 7.0, 0], [0, 8.5, -2.1], 0.045, 0.035, green); bar(two, [0, 7.45, 0], [0, 8.42, -1.75], 0.03, 0.025, green); bar(two, [0, 7.3, 0], [0, 8.3, 0.95], 0.04, 0.032, green); head(two, 8.46, -2.0, dull); bar(two, [0, 8.26, 0.88], [0, 8.33, 1.45], 0.14, 0.10, dull); box(two, -0.08, 8.18, 0.98, 0.08, 8.21, 1.36, [0.9, 0.85, 0.7], 1);
  // one long arm slanting up over the roadway (Vạn Bảo, Kim Mã): grey below, green above
  box(slope, -0.16, 0, -0.16, 0.16, 0.08, 0.16, dull); bar(slope, [0, 0.08, 0], [0, 3.2, 0], 0.12, 0.10, [0.20, 0.21, 0.21]); bar(slope, [0, 3.2, 0], [0, 8.0, 0], 0.10, 0.06, green); bar(slope, [0, 7.2, 0], [0, 8.9, -2.3], 0.05, 0.035, green); bar(slope, [0, 7.75, 0], [0, 8.72, -1.7], 0.022, 0.02, green); head(slope, 8.86, -2.2, dull);
  // a mast with a ring of floodlights, at the great crossings
  box(mast, -0.24, 0, -0.24, 0.24, 0.12, 0.24, dull); bar(mast, [0, 0.12, 0], [0, 8, 0], 0.20, 0.13, [0.20, 0.21, 0.21]); bar(mast, [0, 8, 0], [0, 15, 0], 0.13, 0.08, [0.20, 0.21, 0.21]); for (let k = 0; k < 6; k++) { const a = k / 6 * 6.283, c = Math.cos(a), s = Math.sin(a), b = (k + 1) / 6 * 6.283; bar(mast, [c * 0.75, 14.6, s * 0.75], [Math.cos(b) * 0.75, 14.6, Math.sin(b) * 0.75], 0.04, 0.04, dull); bar(mast, [0, 14.2, 0], [c * 0.75, 14.6, s * 0.75], 0.03, 0.03, dull); bar(mast, [c * 0.78, 14.55, s * 0.78], [c * 1.10, 14.32, s * 1.10], 0.20, 0.23, dull); bar(mast, [c * 1.10, 14.32, s * 1.10], [c * 1.13, 14.30, s * 1.13], 0.19, 0.19, [0.9, 0.88, 0.8], 1); }
  // globes on a low iron post
  box(globe, -0.15, 0, -0.15, 0.15, 0.5, 0.15, dull); bar(globe, [0, 0.5, 0], [0, 3.5, 0], 0.07, 0.05, dull); for (const x of [-0.38, 0.38]) { bar(globe, [0, 3.2, 0], [x, 3.38, 0], 0.03, 0.03, dull); for (const [a, b] of [[0.10, 0.17], [0.17, 0.13]]) box(globe, x - b, 3.40 + (a - 0.1) * 0.9, -b, x + b, 3.58 + (a - 0.1) * 1.6, b, [0.86, 0.84, 0.76], 1); }
  box(tall, -0.16, 0, -0.16, 0.16, 0.5, 0.16, steel); box(tall, -0.09, 0.5, -0.09, 0.09, 5, 0.09, steel); box(tall, -0.06, 5, -0.06, 0.06, 9.4, 0.06, steel); box(tall, -0.035, 9.4, -2.2, 0.035, 9.47, 0.06, steel); box(tall, -0.13, 9.36, -2.7, 0.13, 9.5, -2.05, grey); box(tall, -0.10, 9.33, -2.62, 0.10, 9.36, -2.15, [0.9, 0.85, 0.7], 1);
  const U = C.U, mat = new THREE.ShaderMaterial({ name: 'poles', glslVersion: THREE.GLSL3, fog: true, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 tone; in vec4 iA, iB; out vec3 vN, vL, vC, vO; out float vG; void main() { float c = cos(iA.z), s = sin(iA.z); vec3 q = vec3(position.x * c - position.z * s, position.y, position.x * s + position.z * c); vN = vec3(normal.x * c - normal.z * s, normal.y, normal.x * s + normal.z * c); if (tone.a > 0.1 && iA.w < 0.5) q *= 0.0; vC = tone.rgb; vO = position + vec3(iA.x, 0.0, iA.y) * 0.37; vG = tone.a > 0.9 ? 1.0 : 0.0; vL = iB.xyz; vec4 mvPosition = modelViewMatrix * vec4(q + onGround(vec3(iA.x, ${GROUND.toFixed(1)}, iA.y)), 1.0); gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`in vec3 vN, vL, vC, vO; in float vG; ${C.LIGHT} void main() { vec3 n = normalize(vN); float g = sin(vO.y * 1.7 + vO.x * 3.1) * 0.5 + sin(vO.y * 4.3 - vO.z * 5.0 + vO.x) * 0.3 + sin((vO.x + vO.z) * 61.0 + sin(vO.y * 2.1) * 2.0) * 0.2, rot = (1.0 + 0.14 * g) * mix(0.62, 1.0, smoothstep(0.0, 0.5, vO.y));                // (rain and dust on it; dark at the foot)
      vec3 l = lightOf(vec4(vL.x, vL.y * max(n.y, 0.4), 0.0, vL.z * max(n.y, 0.22)), n); gl_FragColor = vec4(vC * rot * l + vG * vec3(1.0, 0.70, 0.36) * uGlow * 14.0, 1.0); ${C.END} }` });
  const wire = new THREE.ShaderMaterial({ name: 'wires', glslVersion: THREE.GLSL3, fog: true, side: THREE.DoubleSide, uniforms: U, vertexShader: C.V_TOP + /* glsl */`
    in vec4 way; out float vS, vK; void main() { vS = sign(way.w); vK = length(way.xyz); vec4 w = modelMatrix * vec4(position, 1.0); vec3 v = cameraPosition - w.xyz; float D = length(v); vec3 s = normalize(cross(way.xyz, v)); w.xyz += s * way.w * max(1.0, D * 0.00045 / abs(way.w)); vec4 mvPosition = viewMatrix * w; gl_Position = projectionMatrix * mvPosition;
      #include <fog_vertex>
    }`, fragmentShader: C.F_TOP + /* glsl */`in float vS, vK; ${C.LIGHT} void main() { gl_FragColor = vec4(vec3(0.017) * vK * vK * (1.35 - 1.05 * vS * vS) * lightOf(vec4(0.7, 0.0, 0.0, 0.2), vec3(0.0, 1.0, 0.0)), 1.0); ${C.END} }` });      // (vK: each its own black; vS: round, so dark at its edges)
  /** the bundles of telephone and television hung under the power lines, each at its own slack: how high, how far to the side, how thick, how deep it sags */
  const slack = u => {      // (one run in seven carries a whole bundle: some seventeen tied into one rope as thick as an arm, the rest hanging loose about it)
    const o = [], full = u > 0.86, n = full ? 25 : 6 + Math.floor(u * 9);
    for (let k = 0; k < n; k++) { const q = (u * 97.3 + k * 0.618) % 1, e = (u * 41.7 + k * 0.382) % 1, r = 0.021 * Math.sqrt(k + 0.4); o.push(full && k < 17 ? [5.32 + r * Math.sin(k * 2.4), r * Math.cos(k * 2.4), 0.008 + 0.009 * ((q * 3.7) % 1), 1.3 + 0.06 * e] : [5.55 - 0.55 * q, (e - 0.5) * 0.34, 0.009 + 0.010 * ((q * 3.7) % 1), 0.9 + 1.5 * e * e + 0.5 * q]); } return o;
  };
  const geoOf = o => ({ position: new THREE.BufferAttribute(new Float32Array(o.p), 3), normal: new THREE.BufferAttribute(new Float32Array(o.n), 3), tone: new THREE.BufferAttribute(new Float32Array(o.c), 4), index: new THREE.BufferAttribute(new Uint16Array(o.i), 1) }), G = [small, tall, arm, two, globe, small, ladder, ladder, slope, mast, plain, slim].map(geoOf), LIT = [1, 1, 1, 1, 1, 0, 1, 0, 1, 1], CAST = [0, 5, 6, 7], STEEL = [1, 2, 3, 8], OFF = 40, AWAY = 110, sort = r => { const k = r[2], q = Math.abs(Math.sin(r[0] * 3.1 + r[1] * 7.7) * 43758.5) % 1; return (k === 0 || k === 5) && q < 0.55 ? (k ? 7 : 6) : k; };   // (0 a concrete pole with a bulb, 5 one without, 6 and 7 the same cast like a ladder; 1 to 4 and 8, 9 steel lamps)
  return {
    add(T) {
      const s = T.items.poles, m = s.length / 8; T.poleM = []; for (let k = 0; k < G.length; k++) { const a = [], b = []; for (let i = 0; i < m; i++) { const r = s.subarray(8 * i, 8 * i + 8), q = sort(r); if (k < 10 ? q !== k : !(k === 10 ? CAST : STEEL).includes(q)) continue; a.push(r[0], r[1], r[3], LIT[q]); b.push(r[5], r[6], r[7], 0); } if (!a.length) continue; const g = new THREE.InstancedBufferGeometry(); for (const n of ['position', 'normal', 'tone']) g.setAttribute(n, G[k][n]); g.setIndex(G[k].index); g.setAttribute('iA', inst(new Float32Array(a), 4)); g.setAttribute('iB', inst(new Float32Array(b), 4)); g.instanceCount = a.length / 4; g.boundingSphere = new THREE.Sphere(new THREE.Vector3(100, GROUND + 5, 100), 150); const e = new THREE.Mesh(g, mat); e.matrixAutoUpdate = false; e.name = 'poles'; e.userData.far = k === 9 || k === 11 ? 1e9 : k === 4 ? 160 : k === 10 ? 330 : CAST.includes(k) ? OFF : AWAY; e.userData.from = k === 10 ? OFF : k === 11 ? AWAY : 0; T.g.add(e); e.updateMatrixWorld(true); T.poleM.push(e); }
      const w = T.items.wires || [], drops = T.drops || []; if (!w.length && !drops.length) return; const p = [], d = [], ix = [], N = 7, up = (x, z) => (C.rise ? C.rise(T.i * 200 + x, T.j * 200 + z) : 0);
      for (let i = 0; i < w.length; i += 5) { const [x0, z0, x1, z1, u] = w.subarray(i, i + 5), dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz), nx = -dz / L, nz = dx / L, h0 = up(x0, z0), h1 = up(x1, z1); for (const [y, o, t, g] of [[7.72, -0.7, 0.008, 0.5], [7.72, 0.7, 0.008, 0.55], [6.62, -0.45, 0.016, 0.7], [6.62, 0.1, 0.03, 0.85 + u * 0.4], [6.35, 0.0, 0.045, 1.0 + u * 0.5], [6.1, 0.12, 0.022, 1.2], ...slack(u)]) { const b = p.length / 3, K = 0.72 + 0.75 * ((b * 0.137 + u) % 1); for (let k = 0; k <= N; k++) { const f = k / N, sag = 4 * f * (1 - f) * g * L / 28; for (const e of [1, -1]) { p.push(x0 + dx * f + nx * o, y - sag + GROUND + h0 + (h1 - h0) * f, z0 + dz * f + nz * o); d.push(dx / L * K, -4 * (1 - 2 * f) * g / 28 * K, dz / L * K, t * e); } if (k < N) ix.push(b + 2 * k, b + 2 * k + 1, b + 2 * k + 2, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2); } } }
      // from a pole to the houses about it: two or three thin ones side by side
      for (const [x0, z0, x1, z1, y0, y1] of drops) { const dx = x1 - x0, dz = z1 - z0, L = Math.hypot(dx, dz) || 1, nx = -dz / L, nz = dx / L, q = Math.abs(Math.sin(x0 * 5.1 + z1 * 9.7) * 43758.5) % 1, h0 = up(x0, z0), h1 = up(x1, z1); for (let c = 0; c < 1 + Math.floor(q * 3); c++) { const b = p.length / 3, o = 0.09 * (c - 0.5), g = 0.25 + 0.22 * ((q * 5 + c * 0.4) % 1); for (let k = 0; k <= 5; k++) { const f = k / 5, y = (y0 - 0.12 * c) * (1 - f) + (y1 - 0.05 * c) * f - 4 * f * (1 - f) * g; for (const e of [1, -1]) { p.push(x0 + dx * f + nx * o * (1 + 2 * f), y + GROUND + h0 + (h1 - h0) * f, z0 + dz * f + nz * o * (1 + 2 * f)); d.push(dx / L, (y1 - y0) / L, dz / L, 0.009 * e); } if (k < 5) ix.push(b + 2 * k, b + 2 * k + 1, b + 2 * k + 2, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2); } } }
      // what is too long is coiled and hung on the pole
      for (let i = 0; i < m; i++) { if (s[8 * i + 2] !== 0 && s[8 * i + 2] !== 5) continue; const X = s[8 * i], Z = s[8 * i + 1], a = s[8 * i + 3], q = Math.abs(Math.sin(X * 12.9 + Z * 78.2) * 43758.5) % 1; for (let e = 0; e < Math.floor(q * 4); e++) { const R = 0.20 + 0.13 * ((q * 7 + e * 0.37) % 1), y = 4.7 - e * 0.23 - R, h = a + (e % 2 ? 1.2 : -0.3) + q, ux = Math.cos(h), uz = Math.sin(h), cx = X - uz * 0.16, cz = Z + ux * 0.16, h_ = up(X, Z); for (let w_ = 0; w_ < 3; w_++) { const b = p.length / 3, r_ = R * (1 + w_ * 0.09), M = 11; for (let k = 0; k <= M; k++) { const f = k / M * Math.PI * 2, c_ = Math.cos(f), n_ = Math.sin(f); for (const g_ of [1, -1]) { p.push(cx + ux * c_ * r_, y + n_ * r_ * 1.15 + GROUND + h_, cz + uz * c_ * r_); d.push(-ux * n_, c_, -uz * n_, 0.013 * g_); } if (k < M) ix.push(b + 2 * k, b + 2 * k + 1, b + 2 * k + 2, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2); } } } }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(p), 3)); g.setAttribute('way', new THREE.BufferAttribute(new Float32Array(d), 4)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(ix), 1)); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(100, GROUND + 6, 100), 170); const e = new THREE.Mesh(g, wire); e.matrixAutoUpdate = false; e.name = 'wires'; e.userData.far = 170; T.g.add(e); e.updateMatrixWorld(true); T.poleM.push(e);
    },
    drop(T) { for (const e of T.poleM || []) e.geometry.dispose(); },
    /** wires and the thin poles are drawn as far as they can be made out; the tall lamps from anywhere */
    tick(dt, x, z) { for (const T of C.tiles.values()) if (T.poleM) { const d = Math.hypot(Math.max(T.i * 200 - x, 0, x - (T.i + 1) * 200), Math.max(T.j * 200 - z, 0, z - (T.j + 1) * 200)); for (const e of T.poleM) e.visible = d < e.userData.far && d >= (e.userData.from || 0); } },
  };
}
