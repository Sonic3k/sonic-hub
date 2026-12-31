/* The flames of the candles: a small one over every wick (world/lua.json, written with the jars), each a card that turns to the eye about its own upright, with the shine it lays on the air round it. They lean and shrink a little, no two together. */
import * as THREE from 'three';
const VERT = `
attribute vec4 aAt; uniform float uT, uTall; varying vec2 vP; varying float vK;
void main() {
  vec3 c = aAt.xyz; float s = aAt.w, a = s * 61.0, w = sin(uT * 7.3 + a) * 0.5 + sin(uT * 12.7 + a * 1.7) * 0.3 + sin(uT * 2.1 + a * 0.6) * 0.6;
  vec3 e = cameraPosition - c; vec2 d = normalize(vec2(e.z, -e.x) + 1e-5); vP = position.xy; vK = 0.90 + 0.10 * w;
  float h = position.y * uTall; vec3 p = c + vec3(d.x * position.x * uTall, h, d.y * position.x * uTall); float lift = clamp((position.y + 0.1) * 2.0, 0.0, 1.0); p.xz += lift * lift * 0.0034 * vec2(sin(uT * 3.1 + a), cos(uT * 2.3 + a * 1.3));
  gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
}`;
const FRAG = `
precision highp float; uniform float uShine, uTall; varying vec2 vP; varying float vK;
void main() {
  // the flame itself: a drop 9 mm wide and 30 mm high, blue at the wick, white in its heart, orange at its rim
  vec2 q = vec2(vP.x * uTall, vP.y * uTall) * 1000.0; float H = 34.0 * vK, t = clamp((q.y + 1.0) / H, 0.0, 1.0), w = 5.4 * pow(sin(3.14159 * pow(t, 0.62)), 0.75) * (1.0 - 0.28 * t) + 0.01, r = abs(q.x) / w, in_ = (q.y > -1.0 && q.y < H) ? smoothstep(1.0, 0.55, r) : 0.0;
  vec3 c = mix(vec3(1.0, 0.52, 0.12), vec3(1.0, 0.93, 0.66), smoothstep(0.95, 0.25, r) * smoothstep(0.02, 0.30, t) * smoothstep(1.02, 0.55, t)); c = mix(vec3(0.18, 0.30, 0.75) * 0.6, c, smoothstep(0.0, 0.22, t));
  // and its shine round about
  float d = length(vec2(q.x, q.y - 13.0)); float halo = exp(-d * d / 210.0) * 0.55 + exp(-d / 13.0) * 0.30; halo *= smoothstep(52.0, 30.0, d);
  vec3 o = c * in_ * 1.25 + vec3(1.0, 0.50, 0.14) * halo * uShine * vK; if (max(o.r, o.g) < 0.004) discard; gl_FragColor = vec4(o, 1.0);
}`;
/** { mesh, ready, setHour, tick, dispose } */
export function flames(base) {
  const g = new THREE.InstancedBufferGeometry(), T = 0.056; g.setAttribute('position', new THREE.BufferAttribute(new Float32Array([-0.95, -0.72, 0, 0.95, -0.72, 0, 0.95, 1.18, 0, -0.95, 1.18, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); g.instanceCount = 0;
  const m = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: { uT: { value: 0 }, uTall: { value: T }, uShine: { value: 1 } }, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false }); m.name = 'lua-nen';
  const mesh = new THREE.Mesh(g, m); mesh.name = 'lua-nen'; mesh.frustumCulled = false; mesh.renderOrder = 6; let gone = false;
  const ready = fetch(base + 'lua.json').then(r => { if (!r.ok) throw new Error('lua.json: ' + r.status); return r.json(); }).then(L => { if (gone) return; const a = new Float32Array(L.length * 4); L.forEach(([x, y, z], i) => a.set([x, y, z, ((i * 0.618034) % 1)], i * 4)); g.setAttribute('aAt', new THREE.InstancedBufferAttribute(a, 4)); g.instanceCount = L.length; });
  return { mesh, ready, setHour(id) { m.uniforms.uShine.value = id === 'toi' ? 1.0 : 0.45; }, tick(dt) { m.uniforms.uT.value += dt; }, dispose() { gone = true; g.dispose(); m.dispose(); } };
}
