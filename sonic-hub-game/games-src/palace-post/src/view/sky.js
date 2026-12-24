/* What is overhead: the colour of the hour, the sun, and clouds painted once from many soft puffs. */
import * as THREE from 'three';
import { ENV } from './mats.js';
import { rand } from './geo.js';

export function skyDome() {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, uniforms: { sA: ENV.skyA, sB: ENV.skyB, sC: ENV.skyC, uSunDir: ENV.sunDir, uSunCol: ENV.sunCol, uAirSun: ENV.airSun, uT: ENV.T, uNoise: ENV.noise, disc: { value: 1 }, stars: { value: 0 }, band: { value: 0.16 } },
    vertexShader: 'varying vec3 v; void main(){ v = position; vec4 p = projectionMatrix*mat4(mat3(viewMatrix))*vec4(position, 1.); gl_Position = p.xyww; }',
    fragmentShader: `varying vec3 v; uniform vec3 sA, sB, sC, uSunDir, uSunCol, uAirSun; uniform float uT, disc, stars, band; uniform sampler2D uNoise; float hs(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5); }
      void main(){ vec3 d = normalize(v); float h = d.y; vec3 c = mix(mix(sC, sB, smoothstep(-.02, band, h)), sA, smoothstep(band*.6, band*2.6, h)); float s = max(dot(d, uSunDir), 0.); c += uAirSun*(pow(s, 6.)*.18 + pow(s, 60.)*.25); c = mix(c, uSunCol*3.2, smoothstep(.99935, .99965, s)*disc);
        if (stars > 0.) { vec2 q = vec2(atan(d.x, -d.z)*60., h*64.); vec2 id = floor(q); float r = hs(id); vec2 f = fract(q) - .5 - (vec2(hs(id + 3.), hs(id + 7.)) - .5)*.6; float tw = .6 + .4*sin(uT*(1. + r*3.) + r*40.); c += vec3(.9,.95,1.)*step(.80, r)*smoothstep(.10*r, .0, length(f))*tw*stars*smoothstep(-.02, .16, h); }
        gl_FragColor = vec4(c, 1.); }` });
  const g = new THREE.SphereGeometry(400, 32, 24), s = new THREE.Mesh(g, m); s.frustumCulled = false; s.renderOrder = -10; return s;
}

let puffs = null;
/** four clouds, lit from the upper left: r light, g shade, a how much of it there is */
function cloudSheet() {
  if (puffs) return puffs; const W = 256, H = 128, d = new Uint8Array(W * 2 * H * 2 * 4);
  for (let k = 0; k < 4; k++) {
    const R = rand(k * 31 + 5), b = [], n = 15 + k * 3; for (let i = 0; i < n; i++) { const u = i / (n - 1) * 2 - 1, e = 1 - u * u; b.push([W * (0.5 + u * 0.36 + (R() - 0.5) * 0.05), H * (0.30 + R() * 0.42 * e), W * (0.045 + 0.075 * e * (0.55 + R() * 0.6))]); }
    const fb = (x, y) => { let s = 0, a = 0.5; for (let o = 0; o < 3; o++) { s += a * Math.sin(x * 0.07 * (1 << o) + Math.sin(y * 0.09 * (1 << o) + k) * 1.7 + o * 2.1) * Math.cos(y * 0.08 * (1 << o) + Math.sin(x * 0.05 * (1 << o)) * 1.3); a *= 0.55; } return s; };
    const dens = new Float32Array(W * H), hgt = new Float32Array(W * H);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let m = 0, z = 0; const q = fb(x, y) * 4.2, yy = y + (y < H * 0.34 ? (H * 0.34 - y) * 1.5 : 0) * -1; for (const c of b) { const dx = x - c[0], dy = (y - c[1]) * (y < c[1] ? 1.25 : 1), r = c[2] + q, t = 1 - (dx * dx + dy * dy) / (r * r); if (t > 0) { m = Math.max(m, Math.min(1, t * 2.4)); z = Math.max(z, Math.sqrt(t) * r); } } void yy; const base = Math.min(1, Math.max(0, (y - H * 0.16 - q * 0.6) / (H * 0.12))); dens[y * W + x] = m * base; hgt[y * W + x] = z * base; }
    { const tmp = new Float32Array(W * H); for (let pass = 0; pass < 3; pass++) { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let s = 0, c = 0; for (let u = -2; u <= 2; u++) { const X = x + u; if (X >= 0 && X < W) { s += hgt[y * W + X]; c++; } } tmp[y * W + x] = s / c; } for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { let s = 0, c = 0; for (let u = -2; u <= 2; u++) { const Y = y + u; if (Y >= 0 && Y < H) { s += tmp[Y * W + x]; c++; } } hgt[y * W + x] = s / c; } } }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, X = Math.min(W - 2, Math.max(1, x)), Y = Math.min(H - 2, Math.max(1, y)), gx = hgt[Y * W + X - 1] - hgt[Y * W + X + 1], gy = hgt[(Y - 1) * W + X] - hgt[(Y + 1) * W + X], nz = 1.35, l = Math.hypot(gx, gy, nz); const lit = (-0.42 * gx / l + 0.78 * gy / l + 0.46 * nz / l), o = (((k >> 1) * H + y) * W * 2 + (k & 1) * W + x) * 4; d[o] = Math.max(0, Math.min(255, (0.5 + lit * 0.55 + (y / H - 0.5) * 0.34) * 255)); d[o + 1] = Math.min(255, hgt[i] * 5); d[o + 2] = 255; d[o + 3] = dens[i] * 255; }
  }
  const t = new THREE.DataTexture(d, W * 2, H * 2, THREE.RGBAFormat); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return puffs = t;
}
/** o: { n, x0, x1, y: [lo, hi], z: [near, far], s: [small, big], lit, shade, a } */
export function clouds(o) {
  const g = new THREE.PlaneGeometry(1, 1), n = o.n, R = rand(o.seed || 9), pos = new Float32Array(n * 4), inf = new Float32Array(n * 4);
  const L = []; for (let i = 0; i < n; i++) L.push({ z: o.z[0] + (o.z[1] - o.z[0]) * Math.pow(R(), 0.8), x: o.x0 + (o.x1 - o.x0) * ((i + R()) / n), y: R(), s: R() }); L.sort((a, b) => a.z - b.z);
  L.forEach((c, i) => { const f = (c.z - o.z[0]) / (o.z[1] - o.z[0] || 1), s = (o.s[0] + (o.s[1] - o.s[0]) * c.s) * (0.5 + 0.5 * f + 0.2); pos.set([c.x, o.y[0] + (o.y[1] - o.y[0]) * c.y, c.z, s], i * 4); inf.set([i % 4, c.s * 0.5 + 0.35, R() < 0.5 ? -1 : 1, o.x1 - o.x0], i * 4); });
  const ig = new THREE.InstancedBufferGeometry(); ig.index = g.index; ig.setAttribute('position', g.attributes.position); ig.setAttribute('uv', g.attributes.uv); ig.setAttribute('at', new THREE.InstancedBufferAttribute(pos, 4)); ig.setAttribute('inf', new THREE.InstancedBufferAttribute(inf, 4)); ig.instanceCount = n;
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, fog: false, uniforms: { t: { value: cloudSheet() }, uT: ENV.T, lit: { value: new THREE.Color(o.lit || '#ffffff') }, shade: { value: new THREE.Color(o.shade || '#9fc0dc') }, al: { value: o.a ?? 0.95 }, air: ENV.air, fg: { value: o.fog ?? 0.35 }, x0: { value: o.x0 }, sp: { value: o.sp ?? 0.35 } },
    vertexShader: 'attribute vec4 at, inf; varying vec2 q; varying float k; uniform float uT, x0, sp; void main(){ vec2 c = vec2(mod(inf.x, 2.), floor(inf.x/2.)); vec2 u = uv; if (inf.z < 0.) u.x = 1. - u.x; q = (c + u*.98 + .01)*.5; k = inf.y; vec3 p = at.xyz; p.x = x0 + mod(p.x - x0 + uT*sp*(.6 + k), inf.w); vec4 w = vec4(p + vec3(position.x*at.w*2., position.y*at.w, 0.), 1.); gl_Position = projectionMatrix*viewMatrix*w; }',
    fragmentShader: 'uniform sampler2D t; uniform vec3 lit, shade, air; uniform float al, fg; varying vec2 q; varying float k; void main(){ vec4 c = texture2D(t, q); vec3 o = mix(shade, lit, smoothstep(.16, .86, c.r)); o = mix(o, air, fg*(1.1 - k)); gl_FragColor = vec4(o, c.a*al); if (c.a < .01) discard; }' });
  const mesh = new THREE.Mesh(ig, m); mesh.frustumCulled = false; mesh.renderOrder = o.order ?? -5; return mesh;
}
/** a small picture of the sky for shiny things to look into */
let sky = null;
/** the light of the whole sky, as everything shiny sees it. Give it back with dispose() */
export function skyEnv(renderer) {
  if (!sky) {
    const s = new THREE.Scene(), d = skyDome(); d.material = d.material.clone(); d.material.uniforms = { ...d.material.uniforms, sA: { value: ENV.skyA.value }, sB: { value: ENV.skyB.value }, sC: { value: ENV.skyC.value }, uSunDir: ENV.sunDir, uSunCol: { value: new THREE.Color() }, uAirSun: ENV.airSun, uT: ENV.T, uNoise: ENV.noise, disc: { value: 1 }, stars: { value: 0 }, band: { value: 0.3 } };
    d.material.vertexShader = 'varying vec3 v; void main(){ v = position; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }'; d.scale.setScalar(0.02); s.add(d);
    const fl = new THREE.Mesh(new THREE.CircleGeometry(7, 24), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide })); fl.rotation.x = -Math.PI / 2; fl.position.y = -1.4; s.add(fl); sky = { s, d, fl, p: new THREE.PMREMGenerator(renderer) };
  }
  sky.d.material.uniforms.uSunCol.value.copy(ENV.sunCol.value).multiplyScalar(2.5); sky.fl.material.color.copy(ENV.airLow.value).multiplyScalar(0.55); return sky.p.fromScene(sky.s, 0.02, 0.1, 60);
}
