/* The city's ground is flat but for where it was measured: a net of heights (data/city/make/relief.py), two of them at every
   knot, the ground on the upper side of a wall and the ground on its lower side, and how far beyond the wall's face the knot
   lies. What stands on the ground is lifted by whichever side it stands on. The squares' own shapes are lifted as they are made
   (work.js), what is set out by the thousand where it is drawn (RISE, for every vertex shader), whoever walks or drives by rise. */
import * as THREE from 'three';
import { take } from '../ahead.js';

/** relief.bin → { x0, z0, s, w, h, U, L, D }: metres, D metres too; null where a place has none */
export async function readRelief(url) {
  const r = await take(url).catch(() => null); if (!r || !r.ok) return null;
  const b = await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(), h = new Int32Array(b, 0, 6), [x0, z0, cm, w, n] = h, N = w * n, q = new Int16Array(b, 24), of = (k, by) => { const o = new Float32Array(N); for (let r_ = 0; r_ < n; r_++) for (let c = 0, v = 0; c < w; c++) { v += q[k * N + r_ * w + c]; o[r_ * w + c] = v * by; } return o; };
  return { x0, z0, s: cm / 100, w, h: n, U: of(0, 0.001), L: of(1, 0.001), D: of(2, 0.01) };
}
/** how much higher than the flat the ground lies at (x, z): on the side of the wall where that is, or on the side one asks for (1 the upper, -1 the lower) */
export function riser(R) {
  if (!R) return () => 0; const { x0, z0, s, w, h, U, L, D } = R;
  return (x, z, side = 0) => { const a = (x - x0) / s, b = (z - z0) / s, c = Math.floor(a), r = Math.floor(b); if (c < 0 || r < 0 || c >= w - 1 || r >= h - 1) return 0; const u = a - c, v = b - r, i = r * w + c, mix = q => (q[i] * (1 - u) + q[i + 1] * u) * (1 - v) + (q[i + w] * (1 - u) + q[i + w + 1] * u) * v; return mix((side || mix(D)) > 0 ? U : L); };
}
/** the same net as a picture for the shaders: { tRise, uRise } */
export function riseUniforms(R) {
  const w = R ? R.w : 1, h = R ? R.h : 1, d = new Float32Array(4 * w * h); if (R) for (let i = 0; i < w * h; i++) { d[4 * i] = R.U[i]; d[4 * i + 1] = R.L[i]; d[4 * i + 2] = R.D[i]; }
  const a = new Uint16Array(d.length); for (let i = 0; i < a.length; i++) a[i] = THREE.DataUtils.toHalfFloat(d[i]);
  const t = new THREE.DataTexture(a, w, h, THREE.RGBAFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.needsUpdate = true;
  return { tRise: { value: t }, uRise: { value: R ? new THREE.Vector4(R.x0 - R.s / 2, R.z0 - R.s / 2, 1 / (R.s * w), 1 / (R.s * h)) : new THREE.Vector4(1e6, 1e6, 1, 1) } };
}
/** GLSL: rise(where: x and z in the world) */
export const RISE = /* glsl */`
  uniform sampler2D tRise; uniform vec4 uRise;
  float rise(vec2 at) { vec2 q = (at - uRise.xy) * uRise.zw; if (q.x < 0.0 || q.y < 0.0 || q.x > 1.0 || q.y > 1.0) return 0.0; vec3 e = textureLod(tRise, q, 0.0).rgb; return e.b > 0.0 ? e.r : e.g; }
  vec3 onGround(vec3 p) { vec3 w = (modelMatrix * vec4(p, 1.0)).xyz; return vec3(p.x, p.y + rise(w.xz), p.z); }      // (a point given over the flat ground, in the mesh's own metres, lifted by the ground under itself)
`;
