/* The fireworks, drawn on the card from one clock: every spark a streak from where it is back to where it was a moment ago, the hair of smoke each leaves behind, the glare of a burst. Rows in show.js. */
import * as THREE from 'three';
import { rng } from '../../engine/tex.js';
import { FIRE, seen, ground } from './plan.js';
import { SHELLS, COMETS, GLOW, LOOP, CLIP } from './show.js';

const D = Math.PI / 180, lin = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
/** of each kind: how many sparks, how long a streak (seconds of its way), how wide (m), how fast it slows, how it falls, how strong */
const KIND = { peony: [96, 0.075, 0.42, 2.3, 2.6, 1.3], dust: [120, 0.05, 0.26, 1.9, 2.4, 0.5], mum: [84, 0.30, 0.26, 2.6, 2.0, 1.2], streak: [40, 0.17, 0.52, 1.5, 2.8, 1.7], palm: [15, 0.42, 1.0, 1.9, 5.5, 1.6], willow: [64, 0.62, 0.30, 1.5, 6.5, 0.8], burst: [110, 0.12, 0.55, 3.0, 1.5, 3.0], blast: [170, 0.14, 0.8, 3.2, 1.5, 6.0], tips: [30, 0.20, 0.60, 0.85, 2.2, 1.8], flash: [14, 0.1, 0.4, 3.0, 1.0, 2.6] };
const GLARE = { peony: [0.55, 0.5], dust: [0, 0], mum: [0.5, 0.4], streak: [0.35, 0.4], palm: [0.6, 0.5], willow: [0.2, 0.3], burst: [2.6, 1.15], blast: [7.0, 2.0], tips: [0.2, 0.3], flash: [3.4, 1.8] };
/** the glow of the smoke at a second of the loop */
export function glowAt(t, out) { if (t >= CLIP) return out.setRGB(0.012, 0.011, 0.008); const x = t * 4, i = Math.min(GLOW.length - 1, Math.floor(x)), j = Math.min(GLOW.length - 1, i + 1), f = x - i, a = GLOW[i], b = GLOW[j], q = k => Math.max(0, a[k] + (b[k] - a[k]) * f - [0.028, 0.027, 0.020][k]); return out.setRGB(q(0), q(1), q(2)); }

const QUAD = () => { const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([0, -1, 0, 1, -1, 0, 1, 1, 0, 0, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); return g; };
const put = (g, A, n) => { for (const k in A) g.setAttribute(k, new THREE.InstancedBufferAttribute(new Float32Array(A[k]), A[k].length / n)); g.instanceCount = n; g.boundingSphere = new THREE.Sphere(new THREE.Vector3(), 1e5); return g; };
/* a streak from a to b, w wide and never thinner than a point of the picture, on the screen */
const STREAK = `vec4 A = projectionMatrix * viewMatrix * vec4(a, 1.0), B = projectionMatrix * viewMatrix * vec4(b, 1.0); vec2 s = uSize, d = (A.xy / A.w - B.xy / B.w) * s; float l = max(length(d), 1e-3); d /= l; float px = max(w * uPx / max(A.w, 0.1), 1.25), thin = min(1.0, w * uPx / max(A.w, 0.1) / 1.25); vec4 P = mix(A, B, position.x); vec2 o = vec2(-d.y, d.x) * position.y * px + d * (position.x < 0.5 ? px : -px * 0.4); P.xy += o / s * P.w; gl_Position = (A.w < 0.2 || B.w < 0.2) ? vec4(2.0, 2.0, 2.0, 1.0) : P;`;
const add = (u, vs, fs, name) => { const m = new THREE.ShaderMaterial({ uniforms: u, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: vs, fragmentShader: fs }); m.toneMapped = false; m.userData.noCast = true; m.name = name; return m; };

export function fireworks(uT, uPx, uSize, uGlow) {
  const G = rng(74), S = { aO: [], aD: [], aT: [], aA: [], aB: [], aK: [] }, H = { aO: [], aD: [], aT: [], aS: [] }, F = { aO: [], aT: [], aA: [] }; let n = 0, m = 0, q = 0;
  for (const [t0, az, el, rad, c0, c1, kind, life] of SHELLS) {
    const [count, lag, wide, slow, fall, k] = KIND[kind], far = FIRE.far / Math.cos(el * D) * (0.96 + 0.1 * G()), p = seen(az, el, far * Math.cos(el * D)), R = Math.tan(rad * D) * far, a = lin(c0), b = lin(c1), [gs, gr] = GLARE[kind];
    for (let i = 0; i < count; i++) { const y = 1 - 2 * (i + 0.5) / count, w = Math.sqrt(1 - y * y), f = i * 2.39996 + 0.5 * G(), z = kind === 'burst' || kind === 'blast' ? 0.25 + 0.8 * G() : kind === 'dust' ? 0.7 + 0.45 * G() : kind === 'streak' || kind === 'tips' ? 0.75 + 0.4 * G() : 0.92 + 0.14 * G(), v = [Math.cos(f) * w * z * R, y * z * R, Math.sin(f) * w * z * R], L = life * (0.82 + 0.3 * G());
      S.aO.push(...p); S.aD.push(...v); S.aT.push(t0, L, lag * (0.8 + 0.4 * G()), slow); S.aA.push(...a); S.aB.push(...b); S.aK.push(wide * (0.8 + 0.5 * G()), fall, G(), k); n++;
      if ((kind === 'peony' || kind === 'streak' || kind === 'palm' || kind === 'mum' && rad > 5 || kind === 'tips') && (i % 2 === 0 || kind === 'palm')) for (let j = 0; j < 4; j++) { H.aO.push(...p); H.aD.push(...v); H.aT.push(t0, L, j, G()); H.aS.push(slow, fall, 0.05 + 0.05 * G(), kind === 'palm' ? 0.75 : 0.42); m++; } }
    if (gs) { F.aO.push(...p); F.aT.push(t0, kind === 'flash' ? 0.3 : kind === 'blast' ? 0.95 : life * 0.55, gr * R + 2.5, gs); F.aA.push(...a.map(v => 0.35 + 0.65 * v)); q++; }
  }
  /* comets: from the ground up to where each goes out */
  for (const [t0, az, el, k, life] of COMETS) { const top = seen(az, el, FIRE.far), foot = seen(FIRE.az + 0.6 * (G() - 0.5), 0, FIRE.far), y0 = ground(foot[0], -foot[2]) + 1; foot[1] = y0; S.aO.push(...foot); S.aD.push(top[0] - foot[0], top[1] - foot[1], top[2] - foot[2]); S.aT.push(t0, life, 0.62, -1); S.aA.push(1, 0.96, 0.88); S.aB.push(0.92, 0.95, 1); S.aK.push(0.62, 0, G(), 1.7 * k); n++; for (let j = 0; j < 14; j++) { S.aO.push(...foot); S.aD.push(top[0] - foot[0], top[1] - foot[1], top[2] - foot[2]); S.aT.push(t0 + 0.05 + 0.055 * j, life, 0.03, -2 - G()); S.aA.push(1, 0.94, 0.82); S.aB.push(0.9, 0.9, 1); S.aK.push(0.3, 0, G(), 0.9 * k * (1 - j / 16)); n++; } }
  const U = { uT, uPx, uSize, uGlow }, WAY = 'float way(float t, float s, float L){ return s < 0.0 ? 1.0 - pow(1.0 - clamp(t / L, 0.0, 1.0), 1.7) : (1.0 - exp(-s * t)) / (1.0 - exp(-s * L)); }';
  const sparks = new THREE.Mesh(put(QUAD(), S, n), add(U, `attribute vec3 aO, aD, aA, aB; attribute vec4 aT, aK; uniform float uT, uPx; uniform vec2 uSize; varying vec3 c; varying vec2 q; ${WAY}
vec3 at(float t){ vec3 p = aO + aD * way(t, aT.w, aT.y); p.y -= 0.5 * aK.y * t * t; if (aT.w < -1.5) { float r = fract(-aT.w), g = aK.z * 6.283; p += vec3(cos(g), 0.0, sin(g)) * r * 2.4 * smoothstep(0.0, 1.0, t); p.y -= 2.0 * t * t; } return p; }
void main(){ float t = uT - aT.x; if (t < 0.0) t += ${LOOP.toFixed(1)}; float L = aT.y, u = clamp(t, 0.0, L); if (t > L + aT.z) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec3 a = at(u), b = at(max(0.0, t - aT.z)); float w = aK.x; ${STREAK} float k = t / L, fl = 0.62 + 0.38 * sin(t * (34.0 + 30.0 * aK.z) + aK.z * 40.0); c = mix(aA, aB, smoothstep(0.30, 0.85, k)) * aK.w * (1.0 + 3.2 * exp(-t * 7.0)) * (1.0 - smoothstep(0.62, 1.04, k)) * mix(1.0, fl, smoothstep(0.35, 0.8, k)) * mix(0.35, 1.0, thin); q = position.xy; }`,
    'varying vec3 c; varying vec2 q; void main(){ float r = 1.0 - q.y * q.y, h = pow(1.0 - q.x, 1.35); float w = smoothstep(0.55, 1.0, r) * h; gl_FragColor = vec4(c * r * r * h + vec3(1.0) * w * 0.55 * max(c.r, max(c.g, c.b)), 1.0);\n#include <colorspace_fragment>\n}', 'sparks')); sparks.name = 'sparks';
  /* the hair of smoke each spark leaves: thin, crooked, lit by what burns now */
  const hair = new THREE.Mesh(put(QUAD(), H, m), add(U, `attribute vec3 aO, aD; attribute vec4 aT, aS; uniform float uT, uPx; uniform vec2 uSize; uniform vec3 uGlow; varying vec3 c; varying vec2 q; ${WAY}
vec3 at(float r, float t){ vec3 p = aO + aD * r; float z = aT.w * 40.0 + r * 9.0; p.y -= 0.35 * aS.y * r * r; float l = length(aD) * aS.z * (0.35 + 0.55 * t); return p + l * vec3(sin(z + t), cos(z * 1.7), sin(z * 2.3 + 1.0)); }
void main(){ float t = uT - aT.x; if (t < 0.0) t += ${LOOP.toFixed(1)}; float s = aT.z, r0 = 0.20 + 0.2 * s, r1 = r0 + 0.2, g = way(min(t, aT.y), aS.x, aT.y); if (t > 3.0 || g < r0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec3 a = at(min(r1, g), t), b = at(r0, t); float w = 0.12 + 0.10 * t; ${STREAK} c = (uGlow * 0.9 + 0.012) * aS.w * smoothstep(0.0, 0.25, t) * (1.0 - smoothstep(1.0, 3.0, t)) * (0.5 + 0.5 * thin); q = position.xy; }`,
    'varying vec3 c; varying vec2 q; void main(){ gl_FragColor = vec4(c * (1.0 - q.y * q.y), 1.0);\n#include <colorspace_fragment>\n}', 'hair')); hair.name = 'hair';
  const glare = new THREE.Mesh(put(QUAD(), F, q), add(U, `attribute vec3 aO, aA; attribute vec4 aT; uniform float uT; varying vec3 c; varying vec2 q; void main(){ float t = uT - aT.x; if (t < 0.0) t += ${LOOP.toFixed(1)}; if (t > aT.y) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; } q = vec2(position.x * 2.0 - 1.0, position.y); vec4 p = viewMatrix * vec4(aO, 1.0); p.xy += q * aT.z * (0.7 + 0.5 * t / aT.y); gl_Position = projectionMatrix * p; float k = t / aT.y; c = aA * aT.w * (1.0 - k) * (1.0 - k) * smoothstep(0.0, 0.05, t + 0.02); }`,
    'varying vec3 c; varying vec2 q; void main(){ float r = length(q); if (r > 1.0) discard; float k = exp(-r * r * 5.5) - 0.0041; gl_FragColor = vec4(c * k, 1.0);\n#include <colorspace_fragment>\n}', 'glare')); glare.name = 'glare';
  const L = [hair, glare, sparks]; L.forEach((o, i) => { o.frustumCulled = false; o.renderOrder = 3 + i; }); return { meshes: L, sparks: n, hairs: m };
}
