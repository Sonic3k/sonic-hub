/* Dust, sparks, splashes, bubbles, embers, the bits of a broken brick, and the little signs that float up. */
import * as THREE from 'three';
import { ENV, paint } from './mats.js';
import { tex, FACE } from './blocks.js';
import { rbox } from './geo.js';

const N = 520, R = Math.random, C = new THREE.Color();
export class Fx {
  constructor(scene) {
    this.p = []; const g = new THREE.InstancedBufferGeometry(), q = new THREE.PlaneGeometry(1, 1); g.index = q.index; g.setAttribute('position', q.attributes.position); g.setAttribute('uv', q.attributes.uv);
    this.a = new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4).setUsage(THREE.DynamicDrawUsage); this.c = new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4).setUsage(THREE.DynamicDrawUsage); this.k = new THREE.InstancedBufferAttribute(new Float32Array(N * 4), 4).setUsage(THREE.DynamicDrawUsage); g.setAttribute('at', this.a); g.setAttribute('co', this.c); g.setAttribute('kd', this.k); g.instanceCount = 0; this.g = g;
    const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { uNoise: ENV.noise }, vertexShader: 'attribute vec4 at, co, kd; varying vec2 u; varying vec4 c; varying vec2 k; void main(){ u = uv*2. - 1.; c = co; k = kd.xy; float s = sin(kd.z), d = cos(kd.z); vec2 p = position.xy*2.*at.w; p.y *= kd.w; p = vec2(p.x*d - p.y*s, p.x*s + p.y*d); vec4 v = viewMatrix*vec4(at.xyz, 1.); v.xy += p; gl_Position = projectionMatrix*v; }',
      fragmentShader: `varying vec2 u; varying vec4 c; varying vec2 k; uniform sampler2D uNoise; void main(){ float r = length(u), a = 0., add = 0.; vec3 o = c.rgb;
        if (k.x < .5) { a = smoothstep(1., .55, r); o *= .9 + .25*u.y; }                                               // a soft drop
        else if (k.x < 1.5) { float s = max(0., 1. - pow(abs(u.x), .55) - pow(abs(u.y), .55)); a = smoothstep(0., .25, s); add = 1.; o *= 1. + s*2.; } // a glint
        else if (k.x < 2.5) { float n = texture2D(uNoise, u*.16 + k.y).r; float e = 1. - r + (n - .5)*.9; a = smoothstep(.05, .42, e); o *= .82 + .3*smoothstep(-.6, .8, u.y + (n-.5)); } // a puff
        else if (k.x < 3.5) { float d = max(abs(u.x)*1.6 + abs(u.y)*.5, abs(u.y)); a = step(d, .8); o *= .8 + .3*u.x; }     // a leaf, a shard
        else if (k.x < 4.5) { a = smoothstep(.16, .0, abs(r - .8)); add = .4; }                                         // a ring
        else if (k.x < 5.5) { a = smoothstep(1., .82, r)*(.16 + .84*smoothstep(.55, .95, r)); a += smoothstep(.3, .05, length(u - vec2(-.35,.4))); } // a bubble
        else { a = exp(-r*r*3.5); add = 1.; }                                                                          // a glow
        a *= c.a; if (a < .004) discard; gl_FragColor = vec4(o*a, a*(1. - add)); }` });
    this.m = new THREE.Mesh(g, m); this.m.frustumCulled = false; this.m.renderOrder = 8; scene.add(this.m);
    this.bits = []; this.bm = new THREE.InstancedMesh(rbox(1, 1, 1, 0.16, 1), paint({ vc: false, noise: [0.6, 0.3] }), 90); this.bm.count = 0; this.bm.castShadow = true; this.bm.frustumCulled = false; this.bm.setColorAt(0, C.set('#fff')); scene.add(this.bm); this.o = new THREE.Object3D();
    this.words = []; this.scene = scene; this.wt = {};
  }
  /** o: x y z vx vy s (size) g (gravity) life c (colour) a k (kind) grow drag spin flat */
  add(o) { if (this.p.length >= N) this.p.shift(); C.set(o.c || '#ffffff'); this.p.push({ x: o.x, y: o.y, z: o.z ?? 0.7, vx: o.vx || 0, vy: o.vy || 0, vz: o.vz || 0, s: o.s ?? 0.1, g: o.g || 0, t: 0, life: o.life ?? 0.6, r: C.r * (o.b || 1), gg: C.g * (o.b || 1), b: C.b * (o.b || 1), a: o.a ?? 1, k: o.k || 0, grow: o.grow || 0, drag: o.drag || 0, w: o.w ?? R() * 6.28, sp: o.sp || 0, seed: R(), fl: o.fl || 1, up: o.up || 0, sway: o.sway || 0 }); }
  burst(n, f) { for (let i = 0; i < n; i++) this.add(f(i, n)); }
  bit(x, y, c, s = 0.3, o = {}) { if (this.bits.length > 88) this.bits.shift(); this.bits.push({ x, y, z: o.z ?? (R() - 0.3) * 0.8, vx: o.vx ?? (R() - 0.5) * 9, vy: o.vy ?? 6 + R() * 8, vz: (R() - 0.2) * 4, rx: R() * 6, ry: R() * 6, sx: (R() - 0.5) * 16, sy: (R() - 0.5) * 16, s, c, t: 0, sz: o.sz || [1, 0.7, 0.8] }); }
  word(x, y, s, c = '#ffffff') { const key = s + c; if (!this.wt[key]) this.wt[key] = tex(256, 128, g => { let f = 84; do { g.font = `${f}px ${FACE}`; f -= 6; } while (g.measureText(s).width > 226); g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 16; g.strokeStyle = '#23335a'; g.strokeText(s, 128, 66); g.fillStyle = c; g.fillText(s, 128, 66); }); const m = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.wt[key], transparent: true, depthTest: false, fog: false })); m.scale.set(1.9, 0.95, 1); m.position.set(x, y, 2); m.renderOrder = 20; this.scene.add(m); this.words.push({ m, t: 0, y }); }
  update(dt) {
    const P = this.p, a = this.a.array, c = this.c.array, k = this.k.array; let n = 0;
    for (let i = P.length - 1; i >= 0; i--) { const p = P[i]; p.t += dt; if (p.t >= p.life) { P[i] = P[P.length - 1]; P.pop(); continue; } p.vy -= p.g * dt; if (p.drag) { const d = Math.exp(-p.drag * dt); p.vx *= d; p.vy *= d; p.vz *= d; } p.vy += p.up * dt; p.x += (p.vx + (p.sway ? Math.sin(p.t * 3 + p.seed * 9) * p.sway : 0)) * dt; p.y += p.vy * dt; p.z += p.vz * dt; p.w += p.sp * dt; }
    P.sort((p, q) => p.z - q.z); for (const p of P) { const u = p.t / p.life, f = Math.min(1, (1 - u) * 2.2) * Math.min(1, p.t * 24 + 0.2), i = n * 4; a[i] = p.x; a[i + 1] = p.y; a[i + 2] = p.z; a[i + 3] = Math.max(0.001, p.s * (1 + p.grow * u)); c[i] = p.r; c[i + 1] = p.gg; c[i + 2] = p.b; c[i + 3] = p.a * f; k[i] = p.k; k[i + 1] = p.seed; k[i + 2] = p.w; k[i + 3] = p.fl; n++; }
    this.g.instanceCount = n; this.m.visible = n > 0; if (n) this.a.needsUpdate = this.c.needsUpdate = this.k.needsUpdate = true;
    const B = this.bits, o = this.o; let m = 0; for (let i = B.length - 1; i >= 0; i--) { const b = B[i]; b.t += dt; if (b.t > 1.6) { B.splice(i, 1); continue; } b.vy -= 34 * dt; b.x += b.vx * dt; b.y += b.vy * dt; b.z += b.vz * dt; b.rx += b.sx * dt; b.ry += b.sy * dt; o.position.set(b.x, b.y, b.z); o.rotation.set(b.rx, b.ry, 0); o.scale.set(b.s * b.sz[0], b.s * b.sz[1], b.s * b.sz[2]); o.updateMatrix(); this.bm.setMatrixAt(m, o.matrix); this.bm.setColorAt(m, C.set(b.c)); m++; } this.bm.count = m; if (m) { this.bm.instanceMatrix.needsUpdate = true; this.bm.instanceColor.needsUpdate = true; }
    for (let i = this.words.length - 1; i >= 0; i--) { const w = this.words[i]; w.t += dt; w.m.position.y = w.y + Math.sin(Math.min(1, w.t * 1.4) * 1.57) * 1.5; const s = Math.min(1, w.t * 9); w.m.scale.set(1.9 * s, 0.95 * s, 1); w.m.material.opacity = Math.min(1, (1.25 - w.t) * 4); if (w.t > 1.25) { this.scene.remove(w.m); w.m.material.dispose(); this.words.splice(i, 1); } }
  }
}
