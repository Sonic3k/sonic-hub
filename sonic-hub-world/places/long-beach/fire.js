/* The lights that are points (the far shore, the liner's strings and decks, the bridge, windows), and the fireworks with their glow and smoke. The shells are the rows of fireworks.js; every spark's place is worked out on the card
   from the one clock of the loop, so nothing is moved here from frame to frame. */
import * as THREE from 'three';
import { rng } from '../../engine/tex.js';
import { FIRE, seen, STOOD } from './plan.js';
import { SHELLS, LOOP } from './fireworks.js';

const DOT = 'vec2 q = gl_PointCoord - 0.5; float r2 = dot(q, q) * 4.0; if (r2 > 1.0) discard;';
/** steady lights: rows of [x, y, z, colour, size in metres, strength] */
export function lights(rows, uPx, uMore, name) {
  const P = [], C = [], S = [], c = new THREE.Color(); for (const [x, y, z, col, s, k] of rows) { P.push(x, y, z); c.set(col); C.push(c.r * k, c.g * k, c.b * k); S.push(s); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aC', new THREE.Float32BufferAttribute(C, 3)); g.setAttribute('aS', new THREE.Float32BufferAttribute(S, 1));
  const m = new THREE.ShaderMaterial({ uniforms: { uPx, uMore }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: 'attribute vec3 aC; attribute float aS; uniform float uPx, uMore; varying vec3 vC; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * p; float s = aS * uPx / -p.z * 3.6, m = max(s, 3.6); vC = aC * uMore * min(1.0, s * s / (m * m) + 0.12); gl_PointSize = min(m, 90.0); }',
    fragmentShader: `varying vec3 vC; void main(){ ${DOT} float k = exp(-r2 * 16.0) + 0.09 * (1.0 - r2) * (1.0 - r2) * (1.0 - r2); gl_FragColor = vec4(vC * k, 1.0);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
  m.name = name; m.userData.noCast = true; const o = new THREE.Points(g, m); o.name = name; o.frustumCulled = false; o.renderOrder = 4; o.layers.enable(1); return o;
}

const KIND = { ball: [150, 4, 3.0], turn: [150, 3, 3.0], gold: [92, 8, 2.6], willow: [80, 10, 2.6], big: [46, 5, 6.4], streak: [40, 9, 4.6], streak2: [130, 1, 3.0], low: [40, 3, 1.7], flash: [26, 1, 6] };
/** does a spark's climb show before the shell opens? (as the clips have it: from the seventeenth second of the first, all through the second, not in the finale) */
const climbs = r => r[6] !== 'low' && r[6] !== 'flash' && r[0] > 17 && r[0] < 118;
export function fireworks(uPx, uT) {
  const D = FIRE.far, A = { position: [], aO: [], aT: [], aA: [], aB: [], aK: [] }, G = rng(2020), ca = new THREE.Color(), cb = new THREE.Color(), base = seen(FIRE.az, 0.1, D);
  const star = (o, d, t0, life, tail, R, col, last, size, fall, mode) => { A.position.push(...d); A.aO.push(...o); A.aT.push(t0, life, tail, R); A.aA.push(col.r, col.g, col.b); A.aB.push(last.r, last.g, last.b); A.aK.push(size, fall, mode, G()); };
  for (const r of SHELLS) {
    const [t0, az, el, rad, a, b, kind, life] = r, [n, tail, size] = KIND[kind], o = seen(az, el, D), R = Math.tan(rad * Math.PI / 180) * D, fall = kind === 'willow' ? 6.5 : kind === 'low' ? 5 : 3.6, mode = kind === 'turn' ? 1 : kind === 'flash' ? 2 : 0; ca.set(a); cb.set(b);
    for (let i = 0; i < n; i++) { const y = 1 - 2 * (i + 0.5) / n, w = Math.sqrt(1 - y * y), p = i * 2.39996 + G() * 0.35, k = kind === 'low' ? 0.35 + 0.75 * G() : 0.93 + 0.1 * G(), d = [Math.cos(p) * w * k, y * k, Math.sin(p) * w * k]; for (let j = 0; j < tail; j++) star(o, d, t0, life * (0.86 + 0.2 * G()), j * (kind === 'big' ? 0.05 : kind === 'ball' || kind === 'turn' || kind === 'low' ? 0.035 : 0.055), R, ca, cb, size * (j ? 0.75 : 1), fall, mode); }
    if (kind === 'streak2') { const go = new THREE.Color('#ffb060'); for (let i = 0; i < 9; i++) { const p = i / 9 * 6.283 + G(), y = (G() - 0.35) * 1.1, d = [Math.cos(p) * 0.85, y, Math.sin(p) * 0.85]; for (let j = 0; j < 11; j++) star(o, d, t0, life, j * 0.08, R * 0.9, go, go, 3.2, 9, 0); } }
    if (climbs(r)) { const c = new THREE.Color('#ffd9b0'); for (let j = 0; j < 16; j++) star(base, [o[0] - base[0], o[1] - base[1], o[2] - base[2]], t0 - 1.75, 1.75, j * 0.035, 1, c, c, 3.4 - j * 0.12, 0, 3); }
  }
  const g = new THREE.BufferGeometry(); for (const [k, n] of [['position', 3], ['aO', 3], ['aT', 4], ['aA', 3], ['aB', 3], ['aK', 4]]) g.setAttribute(k, new THREE.Float32BufferAttribute(A[k], n));
  const m = new THREE.ShaderMaterial({ uniforms: { uPx, uT }, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    vertexShader: `attribute vec3 aO, aA, aB; attribute vec4 aT, aK; uniform float uPx, uT; varying vec3 vC;
      void main(){
        float age = mod(uT - aT.x + ${LOOP.toFixed(2)}, ${LOOP.toFixed(2)}), a = age - aT.z; if (a < 0.0 || age > aT.y) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); gl_PointSize = 0.0; vC = vec3(0.0); return; }
        float u = age / aT.y; vec3 p; vec3 c; float k;
        if (aK.z > 2.5) { float s = a / aT.y; p = aO + position * (1.0 - (1.0 - s) * (1.0 - s)); p.x += sin(s * 5.0 + aK.w) * 1.5; c = aA; k = (1.0 - aT.z / 0.58) * 1.5; }
        else {
          float open = (1.0 - exp(-a * 2.3)); p = aO + position * aT.w * open; p.y -= aK.y * a * (1.0 - exp(-a * 0.9)); float w = aK.z > 0.5 && aK.z < 1.5 ? smoothstep(0.20, 0.36, u) : smoothstep(0.35, 0.75, u); c = mix(aA, aB, w); c = mix(c, vec3(1.0, 0.95, 0.85), 0.8 * exp(-age * 5.0));
          k = (1.0 - smoothstep(0.62, 1.0, u)) * (1.0 - 0.62 * min(1.0, aT.z * 2.2)); if (u > 0.5 && aT.z < 0.01) k *= 0.55 + 0.75 * fract(aK.w * 13.0 + floor(age * 11.0) * 0.618); k *= 1.0 + 3.0 * exp(-age * 6.0); if (aK.z > 1.5) k *= 4.0;
        }
        vec4 v = modelViewMatrix * vec4(p, 1.0); gl_Position = projectionMatrix * v; float s = aK.x * uPx / -v.z, q = max(s, 1.7); vC = c * k * 1.35 * min(1.0, s * s / (q * q) + 0.25); gl_PointSize = min(q * 1.7, 64.0);
      }`,
    fragmentShader: `varying vec3 vC; void main(){ ${DOT} gl_FragColor = vec4(vC * exp(-r2 * 3.2), 1.0);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
  m.name = 'fireworks'; m.userData.noCast = true; const o = new THREE.Points(g, m); o.name = 'fireworks'; o.frustumCulled = false; o.renderOrder = 5; o.layers.enable(1); return o;
}

/* ── glow and smoke: cards that face him. Each high shell leaves smoke where it opened; it drifts to his right (west-south-west) at 7 m/s, 0.34 degrees a second as the first clip has it, and thins ── */
export function smoke(uT, uFlash) {
  const G = rng(77), Q = [], D = FIRE.far; for (const r of SHELLS) { if (r[6] === 'flash' && r[3] < 1) continue; const low = r[6] === 'low', o = seen(r[1], r[2], D), R = Math.tan(r[3] * Math.PI / 180) * D; for (let i = 0; i < (low ? 1 : 5); i++) { const p = G() * 6.283, d = low ? 0 : R * (0.25 + 0.6 * G()); Q.push([o[0] + Math.cos(p) * d * 0.74, o[1] + Math.sin(p) * d * 0.8, o[2] + Math.cos(p) * d * 0.67, r[0] + 0.4, low ? 16 : 11 + 13 * G(), G(), low ? 26 : 84 + 40 * G()]); } }
  const g = new THREE.InstancedBufferGeometry(), b = new THREE.PlaneGeometry(1, 1); g.index = b.index; g.setAttribute('position', b.attributes.position); g.setAttribute('uv', b.attributes.uv); g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(Q.flatMap(q => q.slice(0, 4))), 4)); g.setAttribute('aS', new THREE.InstancedBufferAttribute(new Float32Array(Q.flatMap(q => q.slice(4))), 3)); g.instanceCount = Q.length;
  const m = new THREE.ShaderMaterial({ uniforms: { uT, uFlash }, transparent: true, depthWrite: false, side: THREE.DoubleSide,
    vertexShader: `attribute vec4 aP; attribute vec3 aS; uniform float uT; varying vec2 vU; varying float vA, vG, vR;
      void main(){ float a = mod(uT - aP.w + ${LOOP.toFixed(2)}, ${LOOP.toFixed(2)}), u = a / aS.z; if (u > 1.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; } vec3 c = aP.xyz + vec3(-0.743, 0.06, 0.669) * 7.0 * a; float s = aS.x * (1.0 + 1.9 * u); vec4 p = viewMatrix * vec4(c, 1.0); float t = aS.y * 6.283 + u * 0.5; vec2 q = mat2(cos(t), sin(t), -sin(t), cos(t)) * position.xy; q.x *= 1.0 + 1.6 * u; p.xy += q * s; vU = uv; vR = aS.y; vA = smoothstep(0.0, 0.03, u) * (1.0 - u); vG = clamp((c.x * -0.743 + c.z * 0.669 + 190.0) / 900.0, 0.0, 1.0); gl_Position = projectionMatrix * p; }`,
    fragmentShader: `uniform vec3 uFlash; varying vec2 vU; varying float vA, vG, vR; float h(vec2 p){ return fract(sin(dot(p, vec2(12.99, 78.23))) * 43758.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f); return mix(mix(h(i), h(i+vec2(1,0)), f.x), mix(h(i+vec2(0,1)), h(i+vec2(1,1)), f.x), f.y); }
      void main(){ vec2 p = vU - 0.5; float r = length(p) * 2.0, f = n(vU * 4.0 + vR * 50.0) * 0.5 + n(vU * 9.0 + vR * 90.0) * 0.3 + n(vU * 21.0 + vR * 70.0) * 0.2, a = smoothstep(0.95, 0.25, r + (f - 0.5) * 2.2) * vA; vec3 c = mix(vec3(0.115, 0.10, 0.085), vec3(0.21, 0.135, 0.06), vG) * (0.35 + 1.3 * f) + uFlash * 0.05; gl_FragColor = vec4(c, a * 0.42);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}` });
  m.name = 'smoke'; m.userData.noCast = true; const o = new THREE.Mesh(g, m); o.name = 'smoke'; o.frustumCulled = false; o.renderOrder = 3; o.layers.enable(1); return o;
}
/** glows: the port's amber over the far shore, and (moved each frame) the light a shell throws on the haze */
export function glows(rows) {
  const g = new THREE.InstancedBufferGeometry(), b = new THREE.PlaneGeometry(2, 2); g.index = b.index; g.setAttribute('position', b.attributes.position); const P = new THREE.InstancedBufferAttribute(new Float32Array(rows.flatMap(r => r.slice(0, 5))), 5), C = new THREE.InstancedBufferAttribute(new Float32Array(rows.flatMap(r => r[5])), 3); g.setAttribute('aP', new THREE.InstancedBufferAttribute(new Float32Array(rows.flatMap(r => r.slice(0, 3))), 3)); g.setAttribute('aS', new THREE.InstancedBufferAttribute(new Float32Array(rows.flatMap(r => r.slice(3, 5))), 2)); g.setAttribute('aC', C); void P; g.instanceCount = rows.length;
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: true, blending: THREE.AdditiveBlending, side: THREE.DoubleSide, vertexShader: 'attribute vec3 aP, aC; attribute vec2 aS; varying vec2 vU; varying vec3 vC; void main(){ vU = position.xy; vC = aC; vec4 p = viewMatrix * vec4(aP, 1.0); p.xy += position.xy * aS; gl_Position = projectionMatrix * p; }',
    fragmentShader: 'varying vec2 vU; varying vec3 vC; void main(){ float r = dot(vU, vU); if (r > 1.0) discard; gl_FragColor = vec4(vC * (1.0 - r) * (1.0 - r), 1.0);\n#include <tonemapping_fragment>\n#include <colorspace_fragment>\n}' }); m.name = 'glow'; m.userData.noCast = true;
  const o = new THREE.Mesh(g, m); o.name = 'glow'; o.frustumCulled = false; o.renderOrder = 1; o.layers.enable(1); return { mesh: o, set(i, p, s, c) { g.attributes.aP.setXYZ(i, ...p); g.attributes.aS.setXY(i, s, s); g.attributes.aC.setXYZ(i, ...c); g.attributes.aP.needsUpdate = g.attributes.aS.needsUpdate = g.attributes.aC.needsUpdate = true; } };
}
const COL = SHELLS.map(r => [new THREE.Color(r[4]), new THREE.Color(r[5])]);
/** the shells that give light at a moment of the loop, the strongest first: [strength, middle, colour] */
export function burning(t) { const L = []; SHELLS.forEach((r, i) => { const a = ((t - r[0]) % LOOP + LOOP) % LOOP; if (a > r[7]) return; const u = a / r[7], k = (r[6] === 'flash' ? 9 : r[6] === 'low' ? 0.35 : 1) * Math.min(1.6, r[3] / 2.6) * (Math.exp(-a * 1.1) * (1 - u) * 1.5), c = COL[i][0].clone().lerp(COL[i][1], Math.min(1, Math.max(0, (u - 0.25) / 0.3))); if (k > 0.02) L.push([k, seen(r[1], r[2], FIRE.far), c]); }); return L.sort((a, b) => b[0] - a[0]); }
export { STOOD };
