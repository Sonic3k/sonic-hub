/* The heights of the ground, where they were measured (data/city/make/heights.py; README there: "How high the ground lies"). A wide net of 8 m over the whole piece of town; and where that would not do — a dyke's flanks, a lane that climbs, two
   roads beside each other — pages of 64 m with a net of 2 m. A page a wall runs through has three nets: the ground on the wall's upper side, on its lower side, and how far beyond the wall's face each knot lies.
   What stands on the ground is lifted by whichever side it stands on. The squares' own shapes are lifted as they are made (work.js), what is set out by the thousand where it is drawn (RISE, for every vertex shader), whoever walks or drives by rise. */
import * as THREE from 'three';
import { take } from '../ahead.js';
import { PIECE, riser, unpackRelief } from './heights.js';
export { riser };

/** how high the ground lies now, for what is built apart from the streets (building.js, plot.js): the city says so as soon as it has read it */
export const land = { rise: () => 0, known: false };
/** relief.bin → what heights.js unpacks; null where a place has none */
export async function readRelief(url) {
  const r = await take(url).catch(() => null); if (!r || !r.ok) return null;
  return unpackRelief(await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
}
/** the same nets as pictures for the shaders */
export function riseUniforms(R) {
  const half = (src, n) => { const a = new Uint16Array(n); if (R) for (let i = 0; i < Math.min(n, src.length); i++) a[i] = THREE.DataUtils.toHalfFloat(src[i] * R.q); return a; }, picture = (a, w, h, format, type, filter) => { const t = new THREE.DataTexture(a, w, h, format, type); t.minFilter = t.magFilter = filter; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.needsUpdate = true; return t; };
  const w = R ? R.w : 1, h = R ? R.h : 1, pw = R ? R.pw : 1, ph = R ? R.ph : 1, n = R ? R.n : 1, across = Math.max(1, Math.min(60, Math.ceil(Math.sqrt(n)))), down = Math.max(1, Math.ceil(n / across)), P = PIECE, sheet = new Int16Array(across * down * P * P), at = new Float32Array(4 * pw * ph);
  if (R) { for (let k = 0; k < n; k++) for (let r = 0; r < P; r++) sheet.set(R.F.subarray((k * P + r) * P, (k * P + r + 1) * P), ((Math.floor(k / across) * P + r) * across + k % across) * P); for (let i = 0; i < pw * ph; i++) for (let k = 0; k < 3; k++) at[4 * i + k] = R.T[3 * i + k]; }
  return {
    tRise: { value: picture(half(R ? R.B : [0], w * h), w, h, THREE.RedFormat, THREE.HalfFloatType, THREE.LinearFilter) }, tRiseAt: { value: picture(at, pw, ph, THREE.RGBAFormat, THREE.FloatType, THREE.NearestFilter) }, tRiseIn: { value: picture(half(sheet, sheet.length), across * P, down * P, THREE.RedFormat, THREE.HalfFloatType, THREE.LinearFilter) },
    uRise: { value: R ? new THREE.Vector4(R.x0 - R.s / 2, R.z0 - R.s / 2, 1 / (R.s * w), 1 / (R.s * h)) : new THREE.Vector4() }, uRisePage: { value: R ? new THREE.Vector4(R.x0, R.z0, 1 / R.pg, across) : new THREE.Vector4() }, uRiseSize: { value: R ? new THREE.Vector4(pw, ph, 1 / (across * P), 1 / (down * P)) : new THREE.Vector4() },
  };
}
/** GLSL: rise(where: x and z in the world) */
export const RISE = /* glsl */`
  uniform highp sampler2D tRise, tRiseAt, tRiseIn; uniform highp vec4 uRise, uRisePage, uRiseSize;
  float risePage(float k, vec2 f) { k -= 1.0; float r = floor(k / uRisePage.w + 0.001); return textureLod(tRiseIn, (vec2(k - r * uRisePage.w, r) * ${PIECE}.0 + 0.5 + f * ${PIECE - 1}.0) * uRiseSize.zw, 0.0).r; }
  float rise(vec2 at) {
    vec2 p = (at - uRisePage.xy) * uRisePage.z; if (p.x < 0.0 || p.y < 0.0 || p.x >= uRiseSize.x || p.y >= uRiseSize.y) return 0.0;
    vec3 t = texelFetch(tRiseAt, ivec2(p), 0).rgb; if (t.x < 0.5) return textureLod(tRise, (at - uRise.xy) * uRise.zw, 0.0).r;
    vec2 f = fract(p); return t.z > 0.5 && risePage(t.z, f) <= 0.0 ? risePage(t.y, f) : risePage(t.x, f);
  }
  vec3 onGround(vec3 p) { vec3 w = (modelMatrix * vec4(p, 1.0)).xyz; return vec3(p.x, p.y + rise(w.xz), p.z); }      // (a point given over the flat ground, in the mesh's own metres, lifted by the ground under itself)
`;
