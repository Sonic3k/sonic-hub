/* A choppy sea seen from close over it (a pier, a boat): short waves with real shape round the eye, their slopes going on finer and finer in the picture, each facet mirroring the measured sky (engine/measuredsky.js) or
   letting the water's own dark through, the sun broken up on them. Farther out than the eye can part one wave from the next, the same slopes only make the mirror rough. Along a beach the swell comes in as lines
   (`surf`): each stands up with a dark steep face, breaks, and leaves its foam behind it as a net that wears thin. First made for Redondo Beach's pier, whose pictures look down on it from nine metres. */
import * as THREE from 'three';

/** the longer waves, that lift the surface: length, height and the way they run (degrees from the wind's) */
const W = [[23, 0.150, -4], [15.6, 0.120, 19], [11.0, 0.098, -31], [8.1, 0.076, 42], [6.2, 0.062, 4], [4.75, 0.050, -52], [3.65, 0.042, 58], [2.85, 0.034, 14]], LIFT = 8;
/** the short seas on them, that only tilt it: size, steepness, turn: sharp ridges broken along their length, no two alike */
const RIDGES = [[2.3, 0.100, 9], [1.25, 0.150, -19], [0.70, 0.21, 25], [0.40, 0.27, -11], [0.22, 0.29, 33], [0.12, 0.22, -28]];
const f = (v, n = 4) => { const s = (+v).toFixed(n); return s.includes('.') ? s : s + '.0'; };

/** S: the measured sky's uniforms, shared. at: [east, north] the middle of the fine part; sea: the still level; wind: the bearing the waves run to; edge: [[east, north] …] the shore's still line from south to north (sea to its west), along which they die down; far: where the sheet ends;
 *  its own uniforms: uDeep, uFace, uHaze, uFoam, uSilt the water's colours; uSunC, uGlint the sun on it; uPale how much of the haze's colour the facets mirror in place of the clear sky; uShy how much darker it lies under the sun, as a camera turned to the sun has it (below 0: brighter);
 *  uMirror how strongly the facets mirror; uSteep how steep the short seas are; uGrain how much the waves too fine to part still show, out to the sky's edge;
 *  surf: { start: how far out a line begins to rise, breaks: how far out it breaks (metres from the still line), period: seconds from one to the next, shift: where they stand at the first moment, tall: metres, lace: how much foam lies about between them, 0 … 1 } */
export function chop(S, { at: [E0, N0], sea, wind = 100, edge = null, far = 6000, height = 1, surf = null }) {
  const seg = 176, R = [0]; let r = 0; while (r < far) { r += r < 44 ? 1.3 : r < 420 ? r * 0.04 : r * 0.18; R.push(Math.min(r, far)); }
  const P = [], Q = []; P.push(0, 0, 0); for (let i = 1; i < R.length; i++) for (let j = 0; j < seg; j++) { const a = (j + (i % 2) * 0.5) / seg * 2 * Math.PI; P.push(Math.sin(a) * R[i], 0, Math.cos(a) * R[i]); }
  for (let j = 0; j < seg; j++) Q.push(0, 1 + j, 1 + (j + 1) % seg); for (let i = 2; i < R.length; i++) for (let j = 0; j < seg; j++) { const a = 1 + (i - 2) * seg, c = a + seg, k = (j + 1) % seg; if (i % 2) Q.push(a + j, c + j, a + k, c + j, c + k, a + k); else Q.push(a + j, c + j, c + k, a + j, c + k, a + k); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(Q);
  const K = 26, line = new Array(K).fill(0), n0 = edge ? edge[0][1] : 0, n1 = edge ? edge[edge.length - 1][1] : 1; if (edge) for (let i = 0; i < K; i++) { const N = n0 + (n1 - n0) * i / (K - 1); let k = 1; while (k < edge.length - 1 && edge[k][1] < N) k++; const [a, p] = edge[k - 1], [c, q] = edge[k]; line[i] = a + (c - a) * Math.max(0, Math.min(1, (N - p) / (q - p))); } else line.fill(1e5);
  const col = c => ({ value: new THREE.Color(c) }), U = { uLut: S.uT, uSun: S.uSun, uG: S.uG, uGr: S.uGr, uT: { value: 0 }, uEdge: { value: line }, uDeep: col('#0d2630'), uFace: col('#1c4a4c'), uHaze: col('#8fa3ad'), uSunC: col('#ffe0a8'), uGlint: { value: 1 }, uMirror: { value: 1 }, uPix: { value: 0.0011 }, uPale: { value: 0 }, uShy: { value: 0 }, uSteep: { value: 1 }, uGrain: { value: 0 }, uFoam: col('#c8d4de'), uSilt: col('#4d6068') };
  const waves = W.map(([l, a, d]) => { const k = 2 * Math.PI / l, b = (wind + d) * Math.PI / 180; return { x: Math.sin(b) * k, z: -Math.cos(b) * k, a: a * height, w: Math.sqrt(9.81 * k), l, k }; });
  const sum = (from, to, body) => waves.slice(from, to).map((q, i) => body(q, from + i)).join('\n');
  const common = `uniform float uT; uniform float uEdge[${K}];
    float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
    vec3 nd(vec2 p){ vec2 i = floor(p), f = fract(p), u = f*f*(3.0-2.0*f), d = 6.0*f*(1.0-f); float a = h21(i), b = h21(i+vec2(1,0)), c = h21(i+vec2(0,1)), e = h21(i+vec2(1,1)); return vec3(a + (b-a)*u.x + (c-a)*u.y + (a-b-c+e)*u.x*u.y, d * (vec2(b-a, c-a) + (a-b-c+e)*u.yx)); }
    float off(vec2 p){ float t = clamp((-p.y - ${f(n0, 1)}) / ${f(n1 - n0, 1)}, 0.0, 1.0) * ${f(K - 1, 1)}; int i = int(min(floor(t), ${f(K - 2, 1)})); return mix(uEdge[i], uEdge[i + 1], t - float(i)) - p.x; }   // metres out from the shore
    vec2 warp(vec2 p){ return p + 3.4 * vec2(nd(p / 31.0 + 3.0).x, nd(p / 27.0 + 9.0).x) + 1.5 * vec2(nd(p / 9.0 + 5.0).x, nd(p / 8.0 + 1.0).x); }
${surf ? `
    // the k-th line of swell on its way in: [where its crest stands, how far it has risen, how far it has broken]
    vec3 line(int k, float al){ float w1 = nd(vec2(al / 61.0, 3.0)).x - 0.5, w2 = nd(vec2(al / 15.0, 8.0)).x - 0.5, u = fract(uT / ${f(surf.period * 3)} + float(k) / 3.0 + ${f(surf.shift)} + w1 * 0.05 + w2 * 0.016), at = ${f(surf.start)} * (1.0 - u); return vec3(at, smoothstep(0.04, 0.45, u) * smoothstep(0.0, 9.0, at), smoothstep(${f(surf.breaks + 1.6)}, ${f(surf.breaks - 1.6)}, at + w2 * 5.0)); }
    // its shape across: steep on the side of the shore, long behind; [height, slope outward]
    vec2 rise(float x, vec3 L){ float H = ${f(surf.tall)} * L.y * (1.0 - 0.45 * L.z), w = x < 0.0 ? 1.25 : 3.4, h = H * exp(-x * x / (w * w)); return vec2(h, -2.0 * x / (w * w) * h); }` : ''}
    float crowd(vec2 p, float l){ float c = nd(p / (l * 2.7) + l * 1.7 + uT * vec2(0.012, 0.018) * 6.0 / l).x; return 0.18 + 1.75 * c * c * (3.0 - 2.0 * c) ; }`;
  const m = new THREE.ShaderMaterial({ uniforms: U,
    vertexShader: `varying vec3 vP; varying float vH; ${common}
      void main(){ vec3 p = position + vec3(${f(E0, 2)}, 0.0, ${f(-N0, 2)}); vec2 q = warp(p.xz); float far = length(position.xz), k = smoothstep(260.0, 120.0, far) * smoothstep(8.0, 64.0, off(p.xz)); float h = 0.0;
        if (k > 0.0) { float s, c1 = crowd(p.xz, 15.0), c2 = crowd(p.xz, 5.0); ${sum(0, LIFT, (w, i) => `s = dot(q, vec2(${f(w.x)}, ${f(w.z)})) - uT * ${f(w.w)}; h += ${f(w.a)} * ${i < 4 ? 'c1' : 'c2'} * (1.55 * exp(sin(s) - 1.0) - 0.72);`)} }
        h *= k; ${surf ? `float D = off(p.xz); if (D > 0.0 && D < ${f(surf.start + 12)}) for (int i = 0; i < 3; i++) { vec3 L = line(i, -p.z); h += rise(D - L.x, L).x; }` : ''}
        vH = h; vP = vec3(p.x, vH, p.z); vP.y += ${f(sea, 3)}; gl_Position = projectionMatrix * viewMatrix * vec4(vP, 1.0); }`,
    fragmentShader: `uniform sampler2D uLut; uniform vec3 uSun, uDeep, uFace, uHaze, uSunC; uniform vec4 uG[3]; uniform float uGr[3]; uniform float uGlint, uMirror, uPix, uPale, uShy, uSteep, uGrain; uniform vec3 uFoam, uSilt; varying vec3 vP; varying float vH; ${common}
${surf ? `      // foam as it lies on water: a net of threads where rafts of bubbles meet; w: how thick they are
      float net(vec2 p, float w){ vec2 i = floor(p), f = fract(p); float a = 9.0, b = 9.0; for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++) { vec2 g = vec2(float(x), float(y)); float h = h21(i + g), k = h21(i + g + 31.7); vec2 r = g + 0.5 + 0.40 * vec2(sin(6.283 * h + uT * 0.31), cos(6.283 * k + uT * 0.27)) - f; float d = dot(r, r); if (d < a) { b = a; a = d; } else if (d < b) b = d; } return smoothstep(w, w * 0.62, sqrt(b) - sqrt(a)); }` : ''}
      vec3 skyAt(vec3 d){ float h = degrees(asin(clamp(d.y, 0.0, 1.0))), a = degrees(acos(clamp(dot(normalize(d.xz + 1e-6), normalize(uSun.xz)), -1.0, 1.0))), v = sqrt((h + 4.0) / 94.0); vec3 c = texture2D(uLut, vec2((a / 180.0 * 47.0 + 0.5) / 48.0, (v * 95.0 + 0.5) / 96.0)).rgb; float r = degrees(acos(clamp(dot(d, uSun), -1.0, 1.0))); for (int i = 0; i < 2; i++) c = mix(c, uG[i].rgb, uG[i].a * exp(-r * r / (uGr[i] * uGr[i]))); return c; }
      void main(){
        vec2 p = vP.xz, q = warp(p); vec3 V = cameraPosition - vP; float dist = length(V); V /= dist; float foot = dist * uPix / max(0.02, V.y), calm = smoothstep(3.0, 26.0, off(p)) * 0.6 + 0.4;   // (foot: how much water one point of the picture covers, along the line of sight)
        vec2 g = vec2(0.0); float lost = 0.0, s, e, k, A, c1 = crowd(p, 15.0), c2 = crowd(p, 5.0);
        ${sum(0, W.length, (w, i) => `k = smoothstep(${f(w.l * 0.8)}, ${f(w.l * 0.24)}, foot); A = ${f(w.a * w.k * 1.7)}; if (k > 0.0) { s = dot(q, vec2(${f(w.x)}, ${f(w.z)})) - uT * ${f(w.w)}; e = exp(sin(s) - 1.0) * cos(s) * A * ${i < 4 ? 'c1' : 'c2'} * k; g += e * vec2(${f(w.x / w.k)}, ${f(w.z / w.k)}); } lost += A * A * 0.16 * (1.0 - k);`)}
        // the short seas
        vec2 w1 = nd(p / 1.9 + 7.0).yz * 0.30, w2 = nd(p / 0.63 + 3.0).yz * 0.30; float b1 = 0.35 + 1.3 * nd(p / 8.3 + 2.0).x, b2 = 0.35 + 1.3 * nd(p / 2.7 + 5.0).x;
        ${RIDGES.map(([l, st, d], i) => { const b = (wind + d) * Math.PI / 180, x = Math.sin(b), z = -Math.cos(b), v = Math.sqrt(9.81 * l / 6.2832) * 0.8; return `k = smoothstep(${f(l * 0.95)}, ${f(l * 0.26)}, foot); if (k > 0.0) { vec2 u = vec2(dot(p, vec2(${f(x)}, ${f(z)})) - uT * ${f(v)}, dot(p, vec2(${f(-z)}, ${f(x)})) * 0.58) / ${f(l)}; vec3 m = nd(u${i < 2 ? ' + w1' : i < 4 ? ' + w2' : ''}); float t = 2.0 * m.x - 1.0, q1 = sqrt(t * t + 0.05), r = max(1.0 - q1, 0.0); vec2 q2 = -2.0 * t / q1 * m.yz * (0.45 + 1.2 * r) * vec2(1.0, 0.58) * (${f(st)} * k * ${i < 2 ? 'b1' : 'b2'}); g += q2.x * vec2(${f(x)}, ${f(z)}) + q2.y * vec2(${f(-z)}, ${f(x)}); } lost += ${f(st * st * 0.75)} * (1.0 - k);`; }).join('\n        ')}
        g *= calm * uSteep; lost *= calm * calm * uSteep * uSteep;
${surf ? `        float D = off(p), thick = 0.0, silt = 0.0, froth = 0.0, face = 0.0, lump2 = 0.0, crest = 0.0; if (D > -3.0 && D < ${f(surf.start + 12)}) {
          float al = -p.y, lump = nd(p / vec2(2.3, 3.4) + 7.0).x, big = nd(p / vec2(7.0, 12.0) - uT * vec2(0.02, 0.01)).x, e2 = off(p + vec2(0.0, 1.5)) - off(p - vec2(0.0, 1.5)); vec2 out2 = normalize(vec2(-1.0, e2 / 3.0));
          lump2 = nd(p / vec2(1.5, 4.2) + 3.0 - uT * vec2(0.25, 0.0)).x; silt = smoothstep(${f(surf.breaks * 1.25)}, ${f(surf.breaks * 0.45)}, D + (big - 0.5) * 9.0); float seen = smoothstep(${f(surf.breaks + 1.4)}, ${f(surf.breaks - 1.0)}, D + (lump - 0.5) * 2.2); thick = ${f(surf.lace)} * seen * (0.35 + 1.3 * big) * (0.72 + 0.56 * lump);
          for (int i = 0; i < 3; i++) { vec3 L = line(i, al); float x = D - L.x + (lump - 0.5) * 1.1 * L.z; vec2 r = rise(x, L); g += out2 * r.y * (1.0 - 0.35 * L.z) * (0.45 + 1.1 * lump2); { float q = L.y * exp(-(x + 1.0) * (x + 1.0) / 1.7); if (q > face) { face = q; crest = x; } } thick = max(thick, seen * L.z * smoothstep(-5.0, -0.3, x) * (0.40 + 0.75 * lump) * exp(-max(x, 0.0) / 9.0)); froth = max(froth, L.z * smoothstep(-0.75, -0.25, x) * smoothstep(0.55, 0.05, x) * smoothstep(0.30, 0.62, lump)); }
          // the threads run every way: the water carries them about; up a face they are drawn long
          vec2 y = p + 1.7 * (vec2(nd(p / 3.1 + 4.0).x, nd(p / 2.7 + 2.0).x) - 0.5) + 0.50 * (vec2(nd(p / 0.82 + 1.0).x, nd(p / 0.75 + 6.0).x) - 0.5) - out2 * uT * 0.10; y -= out2 * crest * 0.6 * face; float mean = clamp(thick * 0.66, 0.0, 0.9), sharp = smoothstep(1.1, 0.3, foot), tiny = smoothstep(0.20, 0.05, foot), rag = 0.35 + 1.3 * nd(p / 2.1 + 12.0).x;
          if (sharp > 0.0 && thick > 0.02) { float one = net(y / vec2(1.25, 1.8), (0.04 + thick * 0.44) * rag), two = net(y / vec2(0.50, 0.66) + 5.0, (0.04 + thick * 0.55) * rag); mean = mix(mean, clamp(max(one, mix(thick * 0.42, two, tiny) * (0.20 + 0.80 * thick)) * smoothstep(0.03, 0.22, thick), 0.0, 1.0), sharp); }
          thick = max(mean, froth * 0.94); }` : ''}
        vec3 n = normalize(vec3(-g.x, 1.0, -g.y)); float rough = sqrt(lost), cosv = dot(n, V);
        // the mirror: what a facet shows of the sky. Where many facets lie in one point of the picture, those turned to the eye are the ones it sees: they look higher into the sky, and give less back, than a flat sea would;
        // a facet that looks along the water sees the next wave, not the sky
        vec3 R = reflect(-V, n); float low = 1.0 - V.y; R.y = abs(R.y) + rough * 2.1 * low * low; R = normalize(R); float F = 0.02 + 0.98 * pow(1.0 - clamp(max(cosv, 0.02) + rough * 0.48 * low, 0.0, 1.0), 5.0); float shy = 1.0 - uShy * smoothstep(75.0, 12.0, degrees(acos(clamp(dot(normalize(-V.xz), normalize(uSun.xz)), -1.0, 1.0)))); F *= uMirror; vec3 sky = mix(uDeep * 1.6, mix(skyAt(R), uHaze, uPale), smoothstep(-0.02, 0.17, R.y));
        // the water itself: dark looking down, greener where a wave stands up between the eye and the light
        float up = clamp(vH * 1.6 + 0.35, 0.0, 1.0), thin = pow(clamp(1.0 - cosv, 0.0, 1.0), 2.0) * up; vec3 c = uDeep * (0.78 + 0.44 * nd(p / vec2(61.0, 47.0) + 3.0).x); c = mix(c, uFace, clamp(0.10 + 0.55 * thin, 0.0, 0.7)); ${surf ? 'c = mix(c, uFace, face * (0.25 + 0.65 * lump2)); c = mix(c, uSilt, silt * 0.72 * (1.0 - 0.6 * face));' : ''} c = mix(c, sky, clamp(F, 0.0, 0.96)) * shy;
        // the sun on it
        vec3 H = normalize(uSun + V); vec2 d = H.xz / max(H.y, 0.05) - n.xz / n.y; float wd = lost * 0.42 + 0.0015, gl = exp(-dot(d, d) / wd) / wd * mix(0.0110, 0.0620, smoothstep(0.0, 0.045, lost)); c += uSunC * min(gl, 7.0) * uGlint * (0.34 + 0.66 * clamp(F * 1.8, 0.0, 1.0));
${surf ? '        c = mix(c, uFoam * (0.80 + 0.30 * nd(p * vec2(2.1, 2.6)).x + 0.12 * n.y), thick);' : ''}
        // past where single waves can be told apart the sea is still not smooth: their groups, as fine as the picture shows them, all the way to the sky's edge (told by the angles from the middle of the fine part, so that they lie still when he turns or walks)
        float far = smoothstep(0.10, 0.60, foot) * uGrain * mix(1.0, 0.62, smoothstep(250.0, 1400.0, dist)); if (far > 0.0) { vec2 o = p - vec2(${f(E0)}, ${f(-N0)}), y = vec2(atan(o.y, -o.x) / (uPix * 3.4), 8.0 / length(o) / (uPix * 1.5)); c *= exp(far * (0.95 * nd(mat2(0.80, 0.60, -0.60, 0.80) * y + uT * vec2(0.11, -0.35)).x + 0.75 * nd(mat2(1.33, -0.93, 1.10, 1.21) * y + uT * vec2(-0.23, 0.19) + 9.0).x + 0.55 * nd(mat2(0.33, 0.52, -0.41, 0.42) * y - uT * vec2(0.07, 0.09) + 21.0).x - 1.125)); }
        c = mix(c, uHaze, (1.0 - exp(-dist / 15000.0)) * 0.6); gl_FragColor = vec4(c, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  m.name = 'chop'; m.userData.noCast = true; const o = new THREE.Mesh(g, m); o.name = 'chop'; o.frustumCulled = false; return { mesh: o, U };
}
