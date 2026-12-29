/* The sky over the airport at 22:31 on 30/3/2022: low cloud, brown-grey with the town's light, a little redder low down (IMG_9870). */
import * as THREE from 'three';
export function buildSky() {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new THREE.Color('#1c1e19') }, b: { value: new THREE.Color('#2b2a24') }, c: { value: new THREE.Color('#4b322c') } },
    vertexShader: 'varying vec3 v; void main(){ v = position; vec4 p = projectionMatrix * vec4(mat3(modelViewMatrix) * position, 1.0); gl_Position = p.xyww; }',
    fragmentShader: `varying vec3 v; uniform vec3 a, b, c;
float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); }
float f(vec2 p){ float s = 0.0, k = 0.5; for (int i = 0; i < 5; i++) { s += k * n(p); p = p * 2.03 + 7.1; k *= 0.5; } return s; }
void main(){ vec3 q = normalize(v); float e = q.y, u = 1.0 / max(0.10, e + 0.10); vec2 p = q.xz * u; vec3 k = mix(c, b, smoothstep(0.0, 0.22, e)); k = mix(k, a, smoothstep(0.15, 0.8, e)); k *= 0.86 + 0.30 * f(p * 0.9 + 2.0); gl_FragColor = vec4(k, 1.0);\n#include <colorspace_fragment>\n}` });
  m.toneMapped = false; m.userData.noCast = true; const o = new THREE.Mesh(new THREE.SphereGeometry(600, 32, 20), m); o.name = 'measured-sky'; o.frustumCulled = false; o.renderOrder = -9; return o;
}
