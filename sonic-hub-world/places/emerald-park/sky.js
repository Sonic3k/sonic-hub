/* The sky over Torrance at 22:38 on 14/12/2022, as his telephone drew it out of the dark: a deep blue, a little lighter low down, thin cloud lit by the town (IMG_1311). No moon: it came up some minutes later, behind him. */
import * as THREE from 'three';
export function buildSky() {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color('#141d33') }, b: { value: new THREE.Color('#273450') }, c: { value: new THREE.Color('#263a62') }, d: { value: new THREE.Color('#525c74') } },
    vertexShader: 'varying vec3 v; void main(){ v = position; vec4 p = projectionMatrix * vec4(mat3(modelViewMatrix) * position, 1.0); gl_Position = p.xyww; }',
    fragmentShader: `varying vec3 v; uniform vec3 a, b, c, d;
float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
float f(vec2 p){ float s = 0.0, k = 0.5; for (int i = 0; i < 5; i++) { s += k * n(p); p = p * 2.03 + 7.1; k *= 0.5; } return s; }
void main(){ vec3 q = normalize(v); float e = q.y, u = 1.0 / max(0.06, e + 0.06); vec2 p = q.xz * u;
  vec3 k = mix(c, b, smoothstep(0.02, 0.40, e)); k = mix(k, a, smoothstep(0.35, 0.95, e)); float g = smoothstep(0.46, 0.80, f(p * vec2(0.55, 1.1) + 3.7)) * 0.55 + smoothstep(0.5, 0.9, f(p * 2.1 + 9.0)) * 0.12; k = mix(k, d, 0.55 * g * smoothstep(0.02, 0.22, e) * (1.0 - 0.55 * smoothstep(0.4, 1.0, e)));
  float w = smoothstep(-0.80, 0.30, normalize(q.xz + 1e-4).y * -1.0) ; k *= mix(1.0, 0.12, w); k = mix(k, vec3(dot(k, vec3(0.3, 0.5, 0.2))), 0.30 * w);   /* darker and greyer toward the north, away from the town (IMG_1308, 1309) */
  k = mix(k, vec3(0.055, 0.050, 0.055), smoothstep(0.035, -0.02, e) * 0.55); gl_FragColor = vec4(k, 1.0);\n#include <colorspace_fragment>\n}` });
  m.toneMapped = false; m.userData.noCast = true; const o = new THREE.Mesh(new THREE.SphereGeometry(500, 32, 20), m); o.name = 'measured-sky'; o.frustumCulled = false; o.renderOrder = -9; return o;
}
