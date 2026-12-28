/* A rocky coast on measured ground: the land from grids of heights (a place's relief.js), the sea to the round earth's edge, the far ranges sunk as it sinks them, the stones along the water. A place hands in `L`:
   what is its own — the grids, how the ground is coloured, what is levelled in it, where the sea's sheet stands. Used by point-vicente, golden-cove and esplanade (crests 'ns': a shore that runs from north to south has the sea's ripples running so too). Places are written [E, N]: metres east and north; x = E, z = −N. */
import * as THREE from 'three';
import { canvasTex, rng } from './tex.js';

const hash = (x, y) => { const s = Math.sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
export const noise = (x, y) => { const i = Math.floor(x), j = Math.floor(y), a = x - i, b = y - j, u = a * a * (3 - 2 * a), v = b * b * (3 - 2 * b); return (hash(i, j) * (1 - u) + hash(i + 1, j) * u) * (1 - v) + (hash(i, j + 1) * (1 - u) + hash(i + 1, j + 1) * u) * v; };
export const fbm = (x, y, n = 4) => { let s = 0, a = 0.5, t = 0; for (let k = 0; k < n; k++) { s += a * noise(x, y); t += a; a *= 0.5; x = x * 2.03 + 17.1; y = y * 2.03 + 9.2; } return s / t; };
export const lin = h => { const c = new THREE.Color(h); return [c.r, c.g, c.b]; };
export const mix = (a, b, t) => { t = Math.max(0, Math.min(1, t)); return [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t]; };
export const step = (a, b, v) => { const t = Math.max(0, Math.min(1, (v - a) / (b - a))); return t * t * (3 - 2 * t); };

/** the grids of a relief.js: { grid(id): { x, n, step, w, h, at(i, j) metres }, inGrid, ground(E, N) from the finest that has it: `order` */
export function reliefOf(RELIEF, order) {
  const got = new Map();
  const grid = id => {
  if (!got.has(id)) { const g = RELIEF.find(r => r.id === id), s = atob(g.data), a = new Int16Array(s.length / 2); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(2 * i) | (s.charCodeAt(2 * i + 1) << 8); got.set(id, { ...g, data: null, at: (i, j) => a[j * g.w + i] * g.unit }); }
    return got.get(id);
  };
  const inGrid = (g, E, N, m = 0) => E >= g.x + m && N >= g.n + m && E <= g.x + (g.w - 1) * g.step - m && N <= g.n + (g.h - 1) * g.step - m;
  const lerp = (g, E, N) => { const a = (E - g.x) / g.step, b = (N - g.n) / g.step, i = Math.min(g.w - 2, Math.max(0, Math.floor(a))), j = Math.min(g.h - 2, Math.max(0, Math.floor(b))), u = a - i, v = b - j; return (g.at(i, j) * (1 - u) + g.at(i + 1, j) * u) * (1 - v) + (g.at(i, j + 1) * (1 - u) + g.at(i + 1, j + 1) * u) * v; };
  const ground = (E, N) => { for (const id of order) { const g = grid(id); if (inGrid(g, E, N)) return lerp(g, E, N); } return -2; };
  return { grid, inGrid, ground };
}

/** one grid as a mesh; what a finer grid has is left out, and the finer one's edge hangs down a little so that no gap shows */
function sheet(L, id, finer) {
  const { grid, inGrid } = L, g = grid(id), P = [], K = [], Q = [], SK = [], CV = [], at = new Int32Array(g.w * g.h).fill(-1), S = g.step, hole = finer.map(grid);
  const vert = (i, j) => {
    const k = j * g.w + i; if (at[k] >= 0) return at[k]; const E = g.x + i * S, N = g.n + j * S; let h = L.laid?.(id, E, N) ?? g.at(i, j); const a = (x, y) => g.at(Math.max(0, Math.min(g.w - 1, x)), Math.max(0, Math.min(g.h - 1, y)));
    const nx = (a(i - 1, j) - a(i + 1, j)) / (2 * S), ny = (a(i, j - 1) - a(i, j + 1)) / (2 * S), up = 1 / Math.hypot(nx, ny, 1), c = L.colour(E, N, h, up, S >= 5 && h > (L.top ?? 46)); let x = E, n = N;
    if (L.level) h = L.level(id, E, N, h);
    if (L.rough !== 0 && S <= 2 && up < 0.8 && h > 1) { const rim = Math.min(1, Math.max(0, Math.min(i, j, g.w - 1 - i, g.h - 1 - j) - (id === L.finest ? 0 : 3)) / 4), gully = 1 - 2 * Math.abs(fbm(E * 0.13 + 5, N * 0.13, 2) - 0.5) * 2, d = ((gully - 0.55) * 4.2 + (fbm(E * 0.5 + h * 0.4, N * 0.5 - h * 0.35, 3) - 0.5) * 4.0) * Math.min(1, (0.8 - up) / 0.35) * rim; x += nx * up * d; n += ny * up * d; }   // the rock's own roughness, finer than the model has it: a guess
    P.push(x, h, -n); K.push(...c); if (L.skin) SK.push(L.skin.at(id, E, N)); if (L.skin?.cover) CV.push(L.skin.cover.at(id, E, N)); return (at[k] = P.length / 3 - 1);
  };
  for (let j = 0; j < g.h - 1; j++) for (let i = 0; i < g.w - 1; i++) {
    const E = g.x + (i + 0.5) * S, N = g.n + (j + 0.5) * S; if (g.at(i, j) < 0 && g.at(i + 1, j) < 0 && g.at(i, j + 1) < 0 && g.at(i + 1, j + 1) < 0) continue; if (hole.some(q => inGrid(q, E, N, S * 0.5))) continue;
    const a = vert(i, j), b = vert(i + 1, j), c = vert(i + 1, j + 1), d = vert(i, j + 1); if ((i + j) % 2) Q.push(a, b, c, a, c, d); else Q.push(a, b, d, b, c, d);
  }
  const edge = (i, j, i2, j2, flip) => { const p = at[j * g.w + i], q = at[j2 * g.w + i2]; if (p < 0 || q < 0) return; const n = P.length / 3; for (const y of [0, 2.5 + S]) for (const v of [p, q]) { P.push(P[v * 3], P[v * 3 + 1] - y, P[v * 3 + 2]); K.push(K[v * 3], K[v * 3 + 1], K[v * 3 + 2]); if (L.skin) SK.push(SK[v]); if (L.skin?.cover) CV.push(CV[v]); } if (flip) Q.push(n, n + 1, n + 2, n + 1, n + 3, n + 2); else Q.push(n, n + 2, n + 1, n + 1, n + 2, n + 3); };   // (points of its own: with the ground's, a low sun would find the ground's rim turned to it and draw it as a bright line)
  for (let i = 0; i < g.w - 1; i++) { edge(i, 0, i + 1, 0, false); edge(i, g.h - 1, i + 1, g.h - 1, true); } for (let j = 0; j < g.h - 1; j++) { edge(0, j, 0, j + 1, true); edge(g.w - 1, j, g.w - 1, j + 1, false); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); o.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); if (L.skin) o.setAttribute('skin', new THREE.Float32BufferAttribute(SK, 1)); if (CV.length) o.setAttribute('cover', new THREE.Float32BufferAttribute(CV, 1)); o.setIndex(Q); o.computeVertexNormals(); return o;
}

/* what the ground's colour wears close to: a grey picture of grit and cracks, laid from above and from the sides */
const gritTex = () => canvasTex(512, 512, (g, w, h) => { const G = rng(5), im = g.createImageData(w, h), W = 32; const n = (x, y, s) => { const q = W / s, a = (x / 512 * q), b = (y / 512 * q), i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, H = (p, r) => hash(((p % q) + q) % q + s * 13, ((r % q) + q) % q + s * 7), uu = u * u * (3 - 2 * u), vv = v * v * (3 - 2 * v); return (H(i, j) * (1 - uu) + H(i + 1, j) * uu) * (1 - vv) + (H(i, j + 1) * (1 - uu) + H(i + 1, j + 1) * uu) * vv; }; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { let s = 0, a = 0.5; for (const k of [8, 4, 2, 1, 0.5, 0.25]) { s += a * n(x, y, k); a *= 0.62; } const c = 1, v = Math.max(0, Math.min(255, (70 + 150 * (s / 1.24) + (G() - 0.5) * 26) * c)), i = (y * w + x) * 4; im.data[i] = im.data[i + 1] = im.data[i + 2] = v; im.data[i + 3] = 255; } g.putImageData(im, 0, 0); });
/** skin (where a place has one): { map() → a picture of what lies on the ground seen from above, about as grey as the grit is; across: its width in metres; at(sheet, E, N) → 0…1, how much of it lies there; grain: 0…1, how much of the grit is seen in it from close by; cover: the same once more, for what grows close over the ground (even: true — for what was laid there by hand, with hardly any light and dark of the grit's own) } */
function landMat(skin) {
  const m = new THREE.MeshStandardMaterial({ map: gritTex(), vertexColors: true, roughness: 0.96, side: THREE.DoubleSide }); m.name = 'land'; if (skin) m.userData.skin = skin.map(); if (skin?.cover) m.userData.cover = skin.cover.map();   // (both sides: a facet the rock's roughness has folded over is still rock)
  m.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vLandP; varying vec3 vLandN;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vLandP = position; vLandN = normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vLandP; varying vec3 vLandN;')
      .replace('#include <map_fragment>', `{ vec3 w = pow(abs(normalize(vLandN)), vec3(4.0)); w /= w.x + w.y + w.z; vec3 p = vLandP;
        float a = texture2D(map, p.xz / 3.1).g * w.y + texture2D(map, vec2(p.z, p.y * 0.55) / 7.0).g * w.x + texture2D(map, vec2(p.x, p.y * 0.55) / 7.0).g * w.z;
        float b = texture2D(map, p.xz / 23.0).g * w.y + texture2D(map, vec2(p.z, p.y * 0.35) / 31.0).g * w.x + texture2D(map, vec2(p.x, p.y * 0.35) / 31.0).g * w.z;
        ${skin ? `vec3 grit = vec3((0.10 + 1.85 * a) * (0.28 + 1.55 * b)), sk = texture2D(uSkin, p.xz / ${skin.across.toFixed(2)}).rgb * 2.05${skin.grain ? ` * clamp(1.0 + ${skin.grain.toFixed(2)} * smoothstep(24.0, 4.0, length(cameraPosition - vLandP)) * (2.6 * (texture2D(map, p.xz / 0.71).g - 0.28) + 1.7 * (texture2D(map, p.zx / 2.3).g - 0.28)), 0.45, 1.7)` : ''}; float so = vSkin > 0.0 ? clamp(vSkin * 1.6 - 0.3 + (a - 0.5) * 0.9, 0.0, 1.0) : 0.0; vec3 lie = mix(grit, sk, so); ${skin.cover ? `vec3 cv = texture2D(uCover, p.xz / ${skin.cover.across.toFixed(2)}).rgb * 2.05 ${skin.cover.even ? '* (0.93 + 0.14 * b)' : '* (0.62 + 0.76 * b)'} * uCoverTone; lie = mix(lie, cv, vCover > 0.0 ? smoothstep(0.30, 0.62, vCover + (a - 0.5) * 0.55) : 0.0);` : ''} diffuseColor.rgb *= lie; }` : 'diffuseColor.rgb *= mix(1.0, (0.10 + 1.85 * a) * (0.28 + 1.55 * b), 1.0); }'}`);
    if (!skin) return; s.uniforms.uSkin = { value: m.userData.skin }; if (skin.cover) { s.uniforms.uCover = { value: m.userData.cover }; s.uniforms.uCoverTone = skin.cover.tone ?? { value: 1 }; }
    const c = !!skin.cover; s.vertexShader = s.vertexShader.replace('varying vec3 vLandP;', `attribute float skin; varying float vSkin; ${c ? 'attribute float cover; varying float vCover; ' : ''}varying vec3 vLandP;`).replace('vLandP = position;', `vLandP = position; vSkin = skin;${c ? ' vCover = cover;' : ''}`); s.fragmentShader = s.fragmentShader.replace('varying vec3 vLandP;', `uniform sampler2D uSkin; varying float vSkin; ${c ? 'uniform sampler2D uCover; uniform float uCoverTone; varying float vCover; ' : ''}varying vec3 vLandP;`);
  };
  m.customProgramCacheKey = () => 'coast-land' + (skin ? '-skin' : '') + (skin?.cover ? '-cover' + (skin.cover.even ? '-even' : '') : ''); return m;
}

/* ── the sea ── */
/** how far each spot of the water is from the land (8 bits, 4 m a cell, 0…100 m), for the white water along the stones */
function shoreTex({ shore: [X, N, w, h], ground, SEA, SKERRIES }) {
  const S = 4, d = new Float32Array(w * h); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) d[j * w + i] = ground(X + i * S, N + j * S) > SEA ? 0 : 1e3;
  for (const [E, n, r] of SKERRIES) { const i = Math.round((E - X) / S), j = Math.round((n - N) / S); if (i >= 0 && j >= 0 && i < w && j < h) d[j * w + i] = Math.min(d[j * w + i], r > 5 ? 3 : 8); }
  const go = (i, j, di, dj, c) => { const a = i + di, b = j + dj; if (a >= 0 && b >= 0 && a < w && b < h) d[j * w + i] = Math.min(d[j * w + i], d[b * w + a] + c); };
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { go(i, j, -1, 0, S); go(i, j, 0, -1, S); go(i, j, -1, -1, S * 1.414); go(i, j, 1, -1, S * 1.414); } for (let j = h - 1; j >= 0; j--) for (let i = w - 1; i >= 0; i--) { go(i, j, 1, 0, S); go(i, j, 0, 1, S); go(i, j, 1, 1, S * 1.414); go(i, j, -1, 1, S * 1.414); }
  const a = new Uint8Array(w * h * 4); for (let i = 0; i < w * h; i++) { a[i * 4] = Math.min(255, d[i] * 2.55); a[i * 4 + 3] = 255; } const t = new THREE.DataTexture(a, w, h, THREE.RGBAFormat); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return { t, box: new THREE.Vector4(X, N, w * S, h * S) };
}
function sea(L) {
  const sh = shoreTex(L), col = c => ({ value: new THREE.Color(c) });
  const m = new THREE.ShaderMaterial({ uniforms: { uT: { value: 0 }, uShore: { value: sh.t }, uBox: { value: sh.box }, uSun: { value: new THREE.Vector3(0, 1, 0) }, uSunC: col('#fff'), uDeep: col('#0c2c40'), uSky: col('#7aa6cf'), uHor: col('#c8d6de'), uFoam: col('#fff'), uDull: { value: 0 }, uSpread: { value: 1 }, uWarm: col('#000'), uRip: { value: 0 } },
    vertexShader: 'varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform float uT, uDull, uRip, uSpread; uniform sampler2D uShore; uniform vec4 uBox; uniform vec3 uSun, uSunC, uDeep, uSky, uHor, uFoam, uWarm; varying vec3 vP;
      float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
      vec3 nd(vec2 p){ vec2 i = floor(p), f = fract(p), u = f*f*(3.0-2.0*f), d = 6.0*f*(1.0-f); float a = h21(i), b = h21(i+vec2(1,0)), c = h21(i+vec2(0,1)), e = h21(i+vec2(1,1)); return vec3(a + (b-a)*u.x + (c-a)*u.y + (a-b-c+e)*u.x*u.y, d * (vec2(b-a, c-a) + (a-b-c+e)*u.yx)); }
      void main(){
        vec2 p = vec2(vP.x, vP.z), w0 = ${L.crests === 'ns' ? 'p.yx' : 'p'}; vec3 V = cameraPosition - vP; float dist = length(V); V /= dist; float foot = dist * ${L.crests === 'ns' ? '0.0009' : '0.0014'} / max(0.03, V.y);   // how much water one point of the picture covers
        vec2 g = vec2(0.0); float lost = 0.0; mat2 r = ${L.crests === 'ns' ? 'mat2(0.97, -0.24, 0.24, 0.97)' : 'mat2(0.8, -0.6, 0.6, 0.8)'}; vec2 q = w0; float L = 46.0;
        for (int i = 0; i < 6; i++) { float A = ${L.crests === 'ns' ? '0.006 + 0.015 * float(i)' : '0.022 + 0.010 * float(i)'}, k = smoothstep(L * 0.9, L * 0.12, foot); vec3 n = nd(q / L * ${L.crests === 'ns' ? 'vec2(0.62, 1.9)' : 'vec2(1.0, 1.7)'} + uT * vec2(0.10, 0.34) * (1.0 + float(i) * 0.5)); g += A * k * (n.${L.crests === 'ns' ? 'zy' : 'yz'}) * ${L.crests === 'ns' ? 'vec2(1.5, 0.8)' : 'vec2(1.0, 1.5)'}; lost += A * A * (1.0 - k); q = r * q; L *= 0.44; }
        vec3 n = normalize(vec3(-g.x, 1.0, -g.y)); float rough = 0.010 + lost * 1.1;
        float F = 0.02 + 0.98 * pow(1.0 - clamp(dot(n, V), 0.0, 1.0), 5.0); F = min(F, 0.5) * mix(1.0, 0.5, smoothstep(0.0, 0.010, lost));
        vec3 R = reflect(-V, n); float up = clamp(R.y + rough * 3.0, 0.0, 1.0); vec3 sky = mix(uHor, uSky, smoothstep(0.02, 0.42, up));
        sky += uWarm * pow(max(0.0, dot(normalize(R.xz + 1e-5), normalize(uSun.xz + 1e-5))), 6.0);   // (a low sun's own side of the sky, mirrored: nothing where a place gives none)
        float wide = nd(p / vec2(420.0, 150.0) + 3.0).x; vec3 c = mix(uDeep * (0.82 + 0.36 * wide), sky, F);
        // the sun on the water: how much of it is tilted just so (as the slopes of a sea in a light wind are spread)
        vec3 H = normalize(uSun + V); vec2 s = H.xz / max(H.y, 0.05) - n.xz / n.y; float wd = (rough * 0.75 + 0.003) * uSpread, gl = exp(-dot(s, s) / wd) / wd * 0.030; c += uSunC * min(gl, 6.0) * (0.35 + 0.65 * smoothstep(0.35, 0.75, nd(p / 1.9 + uT * 0.7).x + 0.35 * smoothstep(3.0, 30.0, foot)));
        vec2 b = (vec2(p.x, -p.y) - uBox.xy) / uBox.zw; if (b.x > 0.0 && b.y > 0.0 && b.x < 1.0 && b.y < 1.0) {
          float d = texture2D(uShore, b).r * 100.0, e = nd(p / 7.0 + uT * 0.05).x, f2 = nd(p / 1.7 - uT * 0.12).x, wob = nd(p / 47.0).x * 11.0;
          float roll = sin((d + wob) / 5.2 + uT * 0.55), crest = smoothstep(0.86, 1.0, roll) * smoothstep(46.0, 16.0, d) * smoothstep(0.35, 0.6, e);
          float wash = smoothstep(11.0, 1.0, d + (e - 0.5) * 18.0 + 2.5 * sin(uT * 0.4 + wob)) * smoothstep(0.30, 0.62, f2 * 0.6 + e * 0.5);
          c = mix(c, uDeep * 1.5 + vec3(0.02, 0.05, 0.05), smoothstep(40.0, 0.0, d) * 0.35); c = mix(c, uFoam, clamp(max(crest * 0.55 * smoothstep(0.45, 0.7, f2), wash), 0.0, 0.92));
          float kelp = smoothstep(0.62, 0.80, nd(p / vec2(38.0, 11.0) + 7.0).x) * smoothstep(24.0, 45.0, d) * smoothstep(99.0, 75.0, d); c = mix(c, vec3(0.13, 0.10, 0.06), kelp * 0.10);
        }
        if (uRip > 0.0) { float w = 0.0, k = 1.0; vec2 e = w0 + uT * vec2(1.3, 0.9); mat2 t = ${L.crests === 'ns' ? 'mat2(0.985, 0.17, -0.17, 0.985)' : 'mat2(0.86, 0.5, -0.5, 0.86)'}; L = ${L.crests === 'ns' ? '2.4' : '5.0'}; for (int i = 0; i < 4; i++) { w += (0.56 - abs(2.0 * nd(e / L * ${L.crests === 'ns' ? 'vec2(0.75, 1.7)' : 'vec2(0.8, 1.4)'}).x - 1.0)) * k * smoothstep(L * 1.6, L * 0.35, foot); e = t * e; L *= 2.2; k *= 0.72; } c *= 1.0 + uRip * w; }   // (the ripple of a calm sea seen from high up, as far out as the eye can part one from the next: nothing where a place gives none)
        c = mix(c, uHor, (1.0 - exp(-dist / 16000.0)) * 0.55);
        gl_FragColor = vec4(c, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  m.name = 'sea'; m.userData.noCast = true; const o = new THREE.Mesh(new THREE.CircleGeometry(L.HORIZON, 90).rotateX(-Math.PI / 2).translate(L.mid[0], L.SEA, -L.mid[1]), m); o.name = 'sea'; return { mesh: o, mat: m, shore: sh.t };
}

/* ── what is far: each range at its own distance, sunk as the round earth sinks it for an eye at L.eye ── */
function range(L, id, mat) {   // (mat: its haze)
  const g = L.grid(id), P = [], K = [], Q = [], S = g.step; for (let j = 0; j < g.h; j++) for (let i = 0; i < g.w; i++) { const E = g.x + i * S, N = g.n + j * S, h = g.at(i, j), d2 = (E - L.eye[0]) ** 2 + (N - L.eye[1]) ** 2, a = g.at(Math.max(0, i - 1), j) - g.at(Math.min(g.w - 1, i + 1), j), v = 0.96 + Math.max(-0.05, Math.min(0.05, -a / S * 0.12)); P.push(E, h - d2 / 14.86e6, -N); K.push(v, v, v); }
  for (let j = 0; j < g.h - 1; j++) for (let i = 0; i < g.w - 1; i++) { const a = j * g.w + i; if ([a, a + 1, a + g.w, a + g.w + 1].every(k => P[k * 3 + 1] < -20 && g.at(k % g.w, (k / g.w) | 0) < 0)) continue; Q.push(a, a + 1, a + g.w + 1, a, a + g.w + 1, a + g.w); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); o.setIndex(Q); const m = new THREE.Mesh(o, mat); m.name = id; m.renderOrder = -6; return m;
}

/* ── the stones along the water, and the rocks out in it ── */
function stones(scene, { ground, SEA, SKERRIES, stones: { e: [e0, ew], n: [n0, nw], dry, wet: few, fine = 1 }, C }) {   // (fine: how finely each is cut; 0 where they are only seen from far)
  const mat = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 0.92 }), G = rng(77), c = new THREE.Color(), M = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), v = new THREE.Vector3(), z = new THREE.Vector3(), put = [[], [], []];
  const lump = seed => { const g = new THREE.IcosahedronGeometry(1, fine), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), w = p.getZ(i), k = 0.72 + 0.5 * noise(x * 1.7 + seed * 9 + w, y * 1.7 + w * 1.3 + 20); p.setXYZ(i, x * k, y * k * 0.74, w * k); } g.computeVertexNormals(); return g; };
  let n = 0; for (let t = 0; t < 60000 && n < dry; t++) { const E = e0 + G() * ew, N = n0 + G() * nw, h = ground(E, N); if (h < 0.9 || h > 5.2 || Math.abs(ground(E + 2, N) - h) + Math.abs(ground(E, N + 2) - h) > 2.4) continue; const r = 0.35 + G() ** 3 * 1.5, w = 0.55 + 0.45 * G(); put[n % 3].push([E, h, N, r, step(3.0, 1.2, h), w]); n++; }
  // and some in the shallows, black and wet, within a dozen metres of the beach
  for (let t = 0, m = 0; t < 40000 && m < few; t++) { const E = e0 + G() * ew, N = n0 + G() * nw; if (ground(E, N) > SEA) continue; const a = G() * 6.283, l = 14 * G() ** 1.6; if (ground(E + Math.cos(a) * l, N + Math.sin(a) * l) < SEA) continue; const r = 0.5 + 1.5 * G() ** 2; put[m % 3].push([E, SEA - r * 0.25, N, r, 1, 0.6 + 0.3 * G()]); m++; }
  for (const [E, N, w] of SKERRIES) for (let k = 0, m = w > 5 ? 5 : w > 3 ? 3 : 1; k < m; k++) put[(k + (w | 0)) % 3].push([E + (m > 1 ? (k / (m - 1) - 0.5) * w * 0.7 : 0), SEA - 0.05, N + (G() - 0.5) * w * 0.3, w / (m > 1 ? m * 0.62 : 1) / 2 * (0.8 + 0.4 * G()), 1, 0.6]);
  put.forEach((L, i) => { const o = new THREE.InstancedMesh(lump(i + 1), mat, L.length); L.forEach(([E, h, N, r, wet, w], k) => { q.setFromEuler(e.set((G() - 0.5) * 0.7, G() * 6.283, (G() - 0.5) * 0.7)); M.compose(v.set(E, h, -N), q, z.set(r, r * (0.7 + 0.3 * G()), r * (0.75 + 0.4 * G()))); o.setMatrixAt(k, M); const a = mix(C.stone, C.wet, wet); o.setColorAt(k, c.setRGB(a[0] * w * 1.25, a[1] * w * 1.25, a[2] * w * 1.25)); }); o.name = 'stones'; o.frustumCulled = false; scene.add(o); });
}

/** the whole of it put into the scene: { far, dim: the ranges' materials, sea: { mesh, mat (its uniforms), shore } } */
export function buildCoast(scene, L) {
  const mat = landMat(L.skin); for (const [id, finer] of L.sheets) { const m = new THREE.Mesh(sheet(L, id, finer), mat); m.name = 'land ' + id; m.receiveShadow = true; m.castShadow = id === L.finest; scene.add(m); }
  const far = new THREE.MeshBasicMaterial({ color: '#9fb6ca', vertexColors: true, fog: false, side: THREE.DoubleSide }); far.userData.noCast = true; const dim = far.clone(); dim.userData.noCast = true; scene.add(range(L, L.far, far), range(L, L.dim, dim));
  const s = sea(L); scene.add(s.mesh); stones(scene, L); return { far, dim, sea: s, land: mat };
}
