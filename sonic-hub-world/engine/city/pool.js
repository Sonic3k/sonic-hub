/* A swimming pool in what is made beforehand (engine/glow.js): clear water over tiles. Of the basin nothing is built. Whoever looks at a point of the water looks two ways from there. Down, along the ray as water bends it, until it meets the floor or a side: a box whose floor slopes from one end to the other, tiled with
   the material's own picture, its lanes painted on it, in the light that lies on the water at that point (the set's own). Up, along the ray it turns back, into a picture of what stands round the pool, drawn once an hour from over the middle of the water and laid on the pillars at its rim. How much of either: the flatter one
   looks, the more of the second. Both rays lean with the waves, so the lanes break and the pillars wobble; there is no second drawing of the scene in any frame.

     const w = pool(set, spec, { renderer, there, hide })   →  { tick(dt, cam), dispose(), faces } or null: the set has no such water

   spec, in the set's own axes and metres:
     mat     the name of the water's material: a flat face at `level`, its picture the tiles (`tile`: how many metres one picture covers)
     box     [x0, z0, x1, z1] of the basin; level: where the water stands; deep: [at x0, at x1], how deep it is
     lanes   { at: [z, …] (four), end: how far from the end walls a lane's line stops, in a bar across it }
     round   { eye: [x, y, z], lo, hi }: from where what stands round it is seen, and the box that picture is laid on
     stir    how the water moves when nobody is in it (0: glass, 1: a class of children), stirred: the same while the set `by` stands there
     over    the names of what hangs over the water (a ceiling): the light the waves throw up wanders over it, `cast` of it by the hour: { sang: 0.2, … }
     under   the picture of who is in it: above, seen from over the pool, what of them is under water; below, where they beat it white. It is drawn while the set `by` stands there
   there(name): does that set of the building stand there now; hide(): what is not to be seen in the water */
import * as THREE from 'three';

const COARSE = typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches;
let waves_ = null;
/** a square of water that goes on without a seam: how it leans (red, green, in steps of its own middling lean, five of them to either side), the light it gathers on a floor (blue: a quarter of it), once a page */
function waves(n = 256) {
  if (waves_) return waves_; let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647, X = new Float32Array(n * n), Y = new Float32Array(n * n), C = new Float32Array(n * n);
  for (let i = 0; i < 46; i++) {                                            // (waves of every way, two to eleven of them across the square: the long ones carry most)
    const a = r() * 6.2832, k = 2 + 9 * r() ** 1.5, p = Math.round(k * Math.cos(a)), q = Math.round(k * Math.sin(a)); if (!p && !q) continue; const l = Math.hypot(p, q), w = Math.exp(-((l - 3.2) ** 2) / 26), f = r() * 6.2832, g = 6.2832 / n;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const c = Math.cos((p * x + q * y) * g + f) * w; X[y * n + x] += c * p / l; Y[y * n + x] += c * q / l; }
  }
  let v = 0; for (let i = 0; i < n * n; i++) v += X[i] * X[i] + Y[i] * Y[i]; v = Math.sqrt(v / (2 * n * n)); for (let i = 0; i < n * n; i++) { X[i] /= v; Y[i] /= v; }
  const far = n * 0.026; for (let y = 0; y < n; y += 0.5) for (let x = 0; x < n; x += 0.5) {      // (each ray of light bent by the lean where it goes in, and counted where it comes down)
    const i = (y | 0) * n + (x | 0), u = ((x - X[i] * far) % n + n) % n, w = ((y - Y[i] * far) % n + n) % n, a = u | 0, b = w | 0, c = u - a, d = w - b, a1 = (a + 1) % n, b1 = (b + 1) % n; C[b * n + a] += (1 - c) * (1 - d) / 4; C[b * n + a1] += c * (1 - d) / 4; C[b1 * n + a] += (1 - c) * d / 4; C[b1 * n + a1] += c * d / 4;
  }
  const B = new Float32Array(n * n); for (let k = 0; k < 2; k++) { for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { let t = 0; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) t += C[((y + j + n) % n) * n + (x + i + n) % n] * (i && j ? 1 : i || j ? 2 : 4); B[y * n + x] = t / 16; } C.set(B); }
  const D = new Uint8Array(4 * n * n), e = q => Math.max(0, Math.min(255, Math.round(127.5 + q * 25.5))); for (let i = 0; i < n * n; i++) { D[4 * i] = e(X[i]); D[4 * i + 1] = e(Y[i]); D[4 * i + 2] = Math.min(255, Math.round(C[i] * 63.75)); D[4 * i + 3] = 255; }
  const t = new THREE.DataTexture(D, n, n); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = COARSE ? 2 : 8; t.needsUpdate = true; return waves_ = t;
}
const HEAD = `
varying vec3 vOwn, vOwnEye; uniform sampler2D tWaves, tUnder; uniform samplerCube tRound; uniform vec4 uBasin, uLane; uniform vec3 uDeep, uEyeR, uLoR, uHiR; uniform float uPoolT, uStir, uTileM, uUnder, uRoundOn, uLaneEnd;
vec2 lean(vec2 p) {
  vec2 a = texture2D(tWaves, p * 0.192 + uPoolT * vec2(0.021, 0.034), -0.5).xy - 0.5, b = texture2D(tWaves, vec2(p.y, -p.x) * 0.271 + uPoolT * vec2(-0.043, 0.018), -0.5).xy - 0.5, c = texture2D(tWaves, vec2(p.x + p.y, p.y - p.x) * 0.41 + uPoolT * vec2(0.057, -0.071), -0.3).xy - 0.5;
  return (a + vec2(-b.y, b.x)) * 5.0 * (0.016 + 0.062 * uStir) + vec2(c.x - c.y, c.x + c.y) * 3.5 * 0.050 * uStir;
}
/** the tiles where the bent ray comes to: way 0 the floor, 1 an end, 2 a side */
vec3 tiled(vec3 h, float way) {
  vec3 a = texture2D(map, (way < 0.5 ? h.xz : way < 1.5 ? h.zy : h.xy) / uTileM).rgb;
  if (way < 0.5) {
    vec4 q = abs(vec4(h.z) - uLane); float n = min(min(q.x, q.y), min(q.z, q.w)), e = min(h.x - uBasin.x, uBasin.z - h.x) - uLaneEnd, w = clamp(fwidth(h.z), 0.004, 0.09), v = clamp(fwidth(h.x), 0.004, 0.09), in_ = smoothstep(-v, v, e);
    a = mix(a, a * vec3(0.10, 0.23, 0.50), in_ * max(1.0 - smoothstep(-w, w, n - 0.125), (1.0 - smoothstep(-w, w, n - 0.5)) * (1.0 - smoothstep(-v, v, e - 0.22))));
  }
  return a;
}
`;
const BODY = `
{
  vec3 V = normalize(vOwn - vOwnEye); vec2 s = lean(vOwn.xz); vec3 N = normalize(vec3(-s.x, 1.0, -s.y)), lit = irradiance * RECIPROCAL_PI; float c = max(dot(-V, N), 0.03), F = 0.02 + 0.98 * pow(1.0 - c, 5.0);
  // down: the floor, or a side before it
  vec3 R = refract(V, N, 0.7502); float fall = (uDeep.z - uDeep.y) / (uBasin.z - uBasin.x), here = uDeep.y + fall * (vOwn.x - uBasin.x), tf = here / max(-(R.y + fall * R.x), 0.04); vec2 to = (mix(uBasin.xy, uBasin.zw, step(vec2(0.0), R.xz)) - vOwn.xz) / (R.xz + (step(vec2(0.0), R.xz) * 2.0 - 1.0) * 1e-4);
  float t = min(tf, min(to.x, to.y)), way = tf <= min(to.x, to.y) ? 0.0 : to.x < to.y ? 1.0 : 2.0; vec3 h = vOwn + R * t; float deep = uDeep.x - h.y;
  vec3 got = tiled(h, way); float gather = 4.0 * min(texture2D(tWaves, h.xz * 0.31 + uPoolT * vec2(0.031, 0.022)).b, texture2D(tWaves, h.zx * vec2(0.27, -0.27) + uPoolT * vec2(-0.026, 0.029)).b);
  got *= lit * mix(1.0, 0.45 + 0.95 * gather, (0.22 + 0.30 * uStir) * (way < 0.5 ? 1.0 : 0.5));
  if (uUnder > 0.0) {                                                       // who is in it: their shade on the floor, what of them is a forearm under the face
    vec2 k = vec2(1.0, 0.5) / (uBasin.zw - uBasin.xy), m = (vOwn.xz + R.xz * (0.24 / max(-R.y, 0.2)) - uBasin.xy) * k, f = (h.xz - uBasin.xy) * k; got *= 1.0 - 0.40 * uUnder * texture2D(tUnder, vec2(f.x, 1.0 - clamp(f.y, 0.0, 0.497)), 4.0).a;
    vec4 b = texture2D(tUnder, vec2(m.x, 1.0 - clamp(m.y, 0.001, 0.499)), 1.0); got = mix(got, b.rgb * lit * vec3(0.80, 0.95, 0.95), b.a * 0.86 * uUnder);
  }
  vec3 dim = exp(-vec3(0.42, 0.040, 0.026) * (deep + t)); got = got * dim * 0.92 + lit * vec3(0.012, 0.080, 0.100) * (1.0 - exp(-0.55 * t));
  // up: what stands round it
  vec3 r = reflect(V, N); r.y = max(r.y, 0.015); vec3 g = max((uHiR - vOwn) / (r + 1e-5), (uLoR - vOwn) / (r + 1e-5)); vec3 way3 = vOwn + r * min(min(g.x, g.y), g.z) - uEyeR; vec3 up = mix(lit * 0.55, min(textureCube(tRound, way3, 0.4 + 0.9 * uStir).rgb, vec3(12.0)), uRoundOn);
  vec3 all_ = mix(got, up, F);
  if (uUnder > 0.0) {                                                       // where feet beat it
    vec2 p = (vOwn.xz - uBasin.xy) * vec2(1.0, 0.5) / (uBasin.zw - uBasin.xy); float w = texture2D(tUnder, vec2(p.x, 0.5 - clamp(p.y, 0.003, 0.497)), 0.5).g, n = texture2D(tWaves, vOwn.xz * 1.9 + uPoolT * vec2(0.31, -0.23)).x + texture2D(tWaves, vOwn.zx * 2.7 - uPoolT * vec2(0.27, 0.35)).y - 1.0;
    all_ = mix(all_, lit * vec3(0.80, 0.90, 0.91), uUnder * smoothstep(0.42, 0.92, w + n * 0.85) * 0.9);
  }
  outgoingLight = all_;
}
#include <opaque_fragment>`;
/* what hangs over it: brighter where the waves gather the light they turn back, dimmer between, and the more so the more the water moves */
const OVER = `
{ vec2 p = vOwn.xz * 0.105; float a = min(texture2D(tWaves, p + uPoolT * vec2(0.012, 0.017), 0.6).b, texture2D(tWaves, vec2(p.y, -p.x) * 1.23 + uPoolT * vec2(-0.015, 0.011), 0.6).b) * 4.0; outgoingLight *= 1.0 + (0.45 + 0.55 * uStir) * uCast * (a - 0.72); }
#include <opaque_fragment>`;
export function pool(set, P, { renderer, there = () => false, hide = () => [] } = {}) {
  const mats = set.mats.filter(m => m.name === P.mat); if (!mats.length) return null; const water = []; set.group.traverse(o => { if (o.isMesh && mats.includes(o.material)) water.push(o); });
  const v3 = a => new THREE.Vector3(...a), L = P.lanes || { at: [], end: 2 }, U = { tWaves: { value: waves() }, tUnder: { value: null }, tRound: { value: null }, uBasin: { value: new THREE.Vector4(...P.box) }, uLane: { value: new THREE.Vector4(...[0, 1, 2, 3].map(i => L.at[i] ?? 1e6)) }, uDeep: { value: new THREE.Vector3(P.level, ...P.deep) },
    uEyeR: { value: v3(P.round.eye) }, uLoR: { value: v3(P.round.lo) }, uHiR: { value: v3(P.round.hi) }, uPoolT: { value: 0 }, uStir: { value: P.stir ?? 0.2 }, uTileM: { value: P.tile || 1 }, uUnder: { value: 0 }, uRoundOn: { value: 0 }, uLaneEnd: { value: L.end }, uCast: { value: 0 } };
  for (const m of mats) {
    const was = m.onBeforeCompile, key = m.customProgramCacheKey;
    m.onBeforeCompile = (sh, r) => {
      was.call(m, sh, r); Object.assign(sh.uniforms, U);
      sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOwn, vOwnEye;').replace('#include <project_vertex>', '#include <project_vertex>\nvOwn = transformed; vOwnEye = (inverse(modelMatrix) * vec4(cameraPosition, 1.0)).xyz;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <map_pars_fragment>', '#include <map_pars_fragment>' + HEAD).replace('#include <opaque_fragment>', BODY);
    };
    m.customProgramCacheKey = () => key.call(m) + ' pool'; m.needsUpdate = true;
  }
  for (const m of set.mats) if ((P.over || []).includes(m.name)) {
    const was = m.onBeforeCompile, key = m.customProgramCacheKey;
    m.onBeforeCompile = (sh, r) => {
      was.call(m, sh, r); for (const k of ['tWaves', 'uPoolT', 'uStir', 'uCast']) sh.uniforms[k] = U[k]; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOwn;').replace('#include <project_vertex>', '#include <project_vertex>\nvOwn = transformed;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vOwn; uniform sampler2D tWaves; uniform float uPoolT, uStir, uCast;').replace('#include <opaque_fragment>', OVER);
    };
    m.customProgramCacheKey = () => key.call(m) + ' over'; m.needsUpdate = true;
  }
  /* what stands round it, seen from over its middle: one of the six sides a frame, and all of them at once put in the old one's place */
  const N = COARSE ? 192 : 320, target = () => new THREE.WebGLCubeRenderTarget(N, { type: THREE.HalfFloatType, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }), eye = new THREE.CubeCamera(0.05, 500, target()); eye.position.copy(U.uEyeR.value); set.group.add(eye);
  let next = eye.renderTarget, now = null, side = -1, of = '', times = 0, wait = 0.4, dead = false; const at = new THREE.Vector3();
  function look() {
    let top = set.group; while (top.parent) top = top.parent; const off = [...water, ...hide()].filter(o => o && o.visible), to = renderer.getRenderTarget(), tone = renderer.toneMapping, sh = renderer.shadowMap.autoUpdate; for (const o of off) o.visible = false; renderer.toneMapping = THREE.NoToneMapping; renderer.shadowMap.autoUpdate = false;
    if (eye.coordinateSystem !== renderer.coordinateSystem) { eye.coordinateSystem = renderer.coordinateSystem; eye.updateCoordinateSystem(); } eye.updateWorldMatrix(true, true); next.texture.generateMipmaps = side === 5; renderer.setRenderTarget(next, side); if (renderer.autoClear === false) renderer.clear(); renderer.render(top, eye.children[side]);
    renderer.setRenderTarget(to); renderer.toneMapping = tone; renderer.shadowMap.autoUpdate = sh; for (const o of off) o.visible = true;
  }
  return {
    faces: water, uniforms: U,
    tick(dt, cam) {
      U.uPoolT.value = (U.uPoolT.value + dt) % 4000; const on = !!P.by && there(P.by) && !!U.tUnder.value, k = Math.min(1, dt * 1.5); U.uUnder.value = on ? 1 : 0; U.uStir.value += ((on ? P.stirred ?? 1 : P.stir ?? 0.2) - U.uStir.value) * k; U.uCast.value = (P.cast || {})[set.hour] || 0; if (dead || !cam || !renderer) return;
      if (P.by && there(P.by) && !U.tUnder.value && P.under && !this.asked) { this.asked = true; P.under().then(t => { if (dead) return t.dispose(); U.tUnder.value = t; }, () => { this.asked = false; }); }
      if (side < 0) { const h = set.hour || ''; if (h !== of) { of = h; times = 0; wait = 0.4; } wait -= dt; at.copy(U.uEyeR.value).applyMatrix4(set.group.matrixWorld); if (!h || wait > 0 || times > 2 || at.distanceTo(cam.position) > 60) return; side = 0; next = next || target(); }      // (three times: what stands farther off may still have been on its way)
      look(); if (++side < 6) return; side = -1; times++; wait = 5 * times; U.tRound.value = next.texture; U.uRoundOn.value = 1; const was = now; now = next; next = was;
    },
    dispose() { dead = true; eye.removeFromParent(); for (const t of [now, next]) if (t) t.dispose(); if (U.tUnder.value) U.tUnder.value.dispose(); },
  };
}
