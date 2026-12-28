/* The sky over the car park at its three hours, by his pictures: low cloud, grey-violet, at 20:29; deep blue at 20:41, the cloud still to be seen; after nine the dark, the smoke of the fireworks lit by the town, and lit from within by each burst (the
   colour of the smoke through the clip is measured: GLOW in show.js). No moon: it rose at three in the morning. */
import * as THREE from 'three';
import { FIRE } from './plan.js';
const D = Math.PI / 180, C = h => new THREE.Color(h);
/** top, middle, low down, the cloud's lighter parts, how much of them */
const HOURS = { chieu: ['#a9b1c4', '#a7abb9', '#a6a9b6', '#bcc0ca', 0.55], toi: ['#2a334f', '#272e46', '#3e4154', '#333c57', 0.42], dem: ['#0a0a0c', '#1b1c1b', '#35322a', '#34342c', 0.6] };
/** the noise that clouds and smoke are drawn with (GLSL): f(p), nought to one */
export const SMOKE = 'float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(h(i), h(i + vec2(1, 0)), f.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), f.x), f.y); } float f(vec2 p){ float s = 0.0, q = 0.5; for (int i = 0; i < 5; i++) { s += q * n(p); p = mat2(1.62, 1.18, -1.18, 1.62) * p + 7.1; q *= 0.5; } return s; }';
export function buildSky(uT, uGlow) {
  const u = { a: { value: C('#000') }, b: { value: C('#000') }, c: { value: C('#000') }, d: { value: C('#000') }, k: { value: 0 }, fire: { value: 0 }, uT, uGlow, at: { value: new THREE.Vector3(Math.sin(112 * D) * Math.cos(41 * D), Math.sin(41 * D), -Math.cos(112 * D) * Math.cos(41 * D)) }, foot: { value: new THREE.Vector3(Math.sin((FIRE.az + 1) * D), 0.13, -Math.cos((FIRE.az + 1) * D)).normalize() } };
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: u, vertexShader: 'varying vec3 v; void main(){ v = position; vec4 p = projectionMatrix * vec4(mat3(modelViewMatrix) * position, 1.0); gl_Position = p.xyww; }',
    fragmentShader: `varying vec3 v; uniform vec3 a, b, c, d, at, foot, uGlow; uniform float k, fire, uT;
${SMOKE}
/* the light that the picture's curve (three's ACES, exposure 1) turns into this colour of the screen: so the sky comes out as measured whichever way the frame gets there (engine/measuredsky.js beforeCurve) */
vec3 before(vec3 c){ mat3 O = inverse(mat3(1.60475, -0.10208, -0.00327, -0.53108, 1.10813, -0.07276, -0.07367, -0.00605, 1.07602)), I = inverse(mat3(0.59719, 0.07600, 0.02840, 0.35458, 0.90834, 0.13383, 0.04823, 0.01566, 0.83777)); vec3 y = clamp(O * clamp(c, 0.0005, 0.96), 0.0002, 0.985), a = 1.0 - 0.983729 * y, b = 0.0245786 - 0.4329510 * y, d = -0.000090537 - 0.238081 * y; return max(I * ((-b + sqrt(max(b * b - 4.0 * a * d, 0.0))) / (2.0 * a)), 0.0) * 0.6; }
void main(){ vec3 q = normalize(v); float e = q.y, u = 1.0 / max(0.09, e + 0.09); vec2 p = q.xz * u;
  vec3 g = mix(c, b, smoothstep(0.0, 0.30, e)); g = mix(g, a, smoothstep(0.30, 0.90, e)); float w = smoothstep(0.38, 0.72, f(p * vec2(0.8, 1.3) + 3.7)) * 0.75 + smoothstep(0.42, 0.8, f(p * 2.6 + 9.0)) * 0.25; g = mix(g, d, k * w * smoothstep(0.0, 0.16, e));
  if (fire > 0.0) {   /* the smoke: a great ball of it where the shells opened, a cloud over the ground where they left it */
    vec3 r = normalize(cross(vec3(0, 1, 0), at)), t = cross(at, r); vec2 s = vec2(dot(q, r), dot(q, t)) / max(0.2, dot(q, at)); float o = length(s * vec2(1.0, 0.92)), z = f(s * 6.0 + vec2(uT * 0.05, -uT * 0.03)), y = f(s * 15.0 + vec2(uT * 0.09, uT * 0.02) + 4.0), ball = dot(q, at) > 0.0 ? exp(-pow(o / 0.31, 2.4)) : 0.0;
    float far = dot(q, at) * 0.5 + 0.5; g += uGlow * (ball * (0.45 + 0.95 * z + 0.45 * (y - 0.5)) + 0.030 * far * far * far) * fire;
    vec2 l = vec2(dot(q, normalize(cross(vec3(0, 1, 0), foot))), q.y - foot.y); float col = dot(q, foot) > 0.0 ? smoothstep(0.17, 0.02, length(l * vec2(1.0, 0.85)) + 0.12 * (f(l * 22.0 + vec2(0.0, -uT * 0.12)) - 0.5)) : 0.0; float puff = 0.55 + 0.9 * (f(l * 30.0 + vec2(uT * 0.05, -uT * 0.15)) - 0.4); g = mix(g, g * 0.6 + (uGlow * vec3(1.35, 3.0, 2.6) + vec3(0.060, 0.044, 0.036)) * puff, col * 0.85 * fire); }
  gl_FragColor = vec4(before(g), 1.0);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
  m.userData.noCast = true; const o = new THREE.Mesh(new THREE.SphereGeometry(500, 40, 24), m); o.name = 'measured-sky'; o.frustumCulled = false; o.renderOrder = -9;
  return { mesh: o, hour(id) { const [a, b, c, d, k] = HOURS[id]; u.a.value.set(a); u.b.value.set(b); u.c.value.set(c); u.d.value.set(d); u.k.value = k; u.fire.value = id === 'dem' ? 1 : 0; } };
}
