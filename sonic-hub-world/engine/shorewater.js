/* Where the water meets the sand along a shore that runs north and south with the sea to its west: the wet sand that mirrors the sky, the thin sheet that runs up it and back, and the waves that break before it in lines
   along the shore. One sheet of its own, laid a hand's breadth over the sand and the still water, clear where neither is. It takes the sky from the measured one (engine/measuredsky.js). First made for the
   Esplanade (places/esplanade/water.js), whose pictures it was drawn after; the pier a mile to the north has it too. */
import * as THREE from 'three';

const ACROSS = [-36, -30, -25, -20, -15, -10, -6, -2, 2, 7, 14, 22, 32, 44, 58, 74, 92];
const NOISE = `float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float vn(vec2 p){ vec2 i = floor(p), f = fract(p), u = f*f*(3.0-2.0*f); return mix(mix(h21(i), h21(i+vec2(1,0)), u.x), mix(h21(i+vec2(0,1)), h21(i+vec2(1,1)), u.x), u.y); }`;

/** S: the measured sky's uniforms, shared. ground(E, N) metres; still(N, sea): how far east the still water's edge lies at a northing; from … to: the northings it runs between, a row every `along` metres; waves: false where the sea's own sheet (engine/chop.js, `surf`) brings the breakers in: then this one is only the wet sand and what runs up it */
export function shoreWater(S, { ground, still, sea, from: FROM, to: TO, along: ALONG = 10, fade = 60, waves = true }) {
  const P = [], D = [], Q = [], w = ACROSS.length; let r = 0;
  for (let N = FROM; N <= TO; N += ALONG, r++) { const s = still(N, sea); ACROSS.forEach((d, i) => { const E = s - d; P.push(E, Math.max(ground(E, N), sea) + 0.04, -N); D.push(d); if (r && i) { const a = (r - 1) * w + i - 1, b = a + 1, c = r * w + i - 1, e = c + 1; Q.push(a, b, c, b, e, c); } }); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('aD', new THREE.Float32BufferAttribute(D, 1)); g.setIndex(Q);
  const U = { uLut: S.uT, uSun: S.uSun, uG: S.uG, uGr: S.uGr, uDisc: S.uDisc, uR: S.uR, uTime: { value: 0 }, uWide: { value: 24 }, uRun: { value: 7 }, uPeriod: { value: 11 }, uStart: { value: 60 }, uBreak: { value: 22 }, uLace: { value: 0.35 }, uBig: { value: 1 }, uShift: { value: 0 }, uWet: { value: new THREE.Color('#444') }, uFoam: { value: new THREE.Color('#aab') }, uFace: { value: new THREE.Color('#223') }, uSea: { value: new THREE.Color('#456') } };
  const m = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4,
    vertexShader: 'attribute float aD; varying vec3 vP; varying float vD; void main(){ vP = position; vD = aD; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `uniform sampler2D uLut; uniform vec3 uSun, uDisc, uWet, uFoam, uFace, uSea; uniform vec4 uG[3]; uniform float uGr[3]; uniform float uR, uTime, uWide, uRun, uPeriod, uStart, uBreak, uLace, uBig, uShift; varying vec3 vP; varying float vD;
      ${NOISE}
      vec3 skyAt(vec3 d){ float h = degrees(asin(clamp(d.y, 0.0, 1.0))), a = degrees(acos(clamp(dot(normalize(d.xz + 1e-6), normalize(uSun.xz)), -1.0, 1.0))), v = sqrt((h + 4.0) / 94.0); vec3 c = texture2D(uLut, vec2((a / 180.0 * 47.0 + 0.5) / 48.0, (v * 95.0 + 0.5) / 96.0)).rgb;
        float r = degrees(acos(clamp(dot(d, uSun), -1.0, 1.0))); for (int i = 0; i < 3; i++) c = mix(c, uG[i].rgb, uG[i].a * exp(-r * r / (uGr[i] * uGr[i]))); return mix(c, uDisc, smoothstep(uR * 1.3, uR * 0.7, r)); }
      void main(){
        vec2 p = vec2(vP.x, -vP.z); float al = vn(vec2(p.y / 58.0, 3.0)), al2 = vn(vec2(p.y / 17.0, 8.0)), n1 = vn(p / vec2(6.0, 15.0)), n2 = vn(p / 1.9 + uTime * 0.05), n3 = vn(p / vec2(0.8, 1.4) - uTime * 0.08);
        vec3 V = normalize(cameraPosition - vP); float far = length(cameraPosition - vP), fine = 1.0 - smoothstep(60.0, 260.0, far); float D = vD;
        // the wet sand: damp first, then shining; what it mirrors is the sky low over the sea (its own small slopes show the sky lower down than a mirror would)
        float edge = -uWide * (0.86 + 0.28 * al2) + (n1 - 0.5) * 2.6, damp = smoothstep(edge - 5.0, edge + 1.0, D), wet = smoothstep(edge, edge + uWide * 0.36, D);
        vec3 R = reflect(-V, normalize(vec3((n1 - 0.5) * 0.030, 1.0, (n2 - 0.5) * 0.020))); R = normalize(vec3(R.x, abs(R.y) * 0.62, R.z)); vec3 sky = skyAt(R); float F = clamp(0.05 + 1.32 * pow(1.0 - clamp(V.y, 0.0, 1.0), 4.2), 0.0, 0.94);
        vec3 c = mix(uWet, sky, F * wet); float a = damp * mix(0.62, 1.0, wet);
        // the sheet of water that runs up and goes back: a little of the sea's own colour in it, a thin line of foam along its edge
        float ph = uTime / uPeriod + al * 1.6 + al2 * 0.3, run = uRun * (0.18 + 0.82 * pow(0.5 + 0.5 * sin(6.2832 * ph), 1.4)) * (0.72 + 0.56 * al2) + (n1 - 0.5) * 1.2, under = smoothstep(-run - 0.35, -run + 0.35, D);
        c = mix(c, mix(uSea, sky, min(0.96, F * 1.12)), under * 0.8); a = max(a, under * (1.0 - smoothstep(-1.0, 6.0, D))); a *= 1.0 - smoothstep(0.0, 9.0, D);
        float f = smoothstep(0.75, 0.05, abs(D + run - 0.3)) * (0.35 + 0.75 * n2) * 0.8;
        // the waves: three on their way in at a time, each a dark face, then its white crest once it breaks, and the lace it leaves behind it
        float dark = 0.0; ${waves ? `for (int k = 0; k < 3; k++) { float u = fract(uTime / (uPeriod * 3.0) + float(k) / 3.0 + (al - 0.5) * 0.30 + (al2 - 0.5) * 0.05 + uShift), at = uStart * (1.0 - u), x = D - at + (n1 - 0.5) * 1.6, up = smoothstep(0.05, 0.42, u) * smoothstep(0.0, 5.0, at), br = smoothstep(uBreak * 1.25, uBreak * 0.75, at + (al2 - 0.5) * uBreak * 0.7) * smoothstep(-1.0, 3.0, at);
          dark = max(dark, up * exp(-(x + 1.3 * uBig) * (x + 1.3 * uBig) / (1.9 * uBig * uBig)) * (1.0 - 0.55 * br)); f = max(f, br * smoothstep(-0.7 * uBig, 0.0, x) * smoothstep((1.4 + 2.4 * br) * uBig, 0.4 * uBig, x) * min(1.0, 0.44 + 0.18 * uBig + 0.5 * n2)); f = max(f, br * smoothstep(-0.3, 0.7, x) * exp(-max(x, 0.0) / ((3.0 + 9.0 * u) * uBig)) * smoothstep(0.34, 0.72, n2 * 0.6 + n3 * 0.4) * 0.92); }` : ''}
        f = max(f, uLace * smoothstep(uBreak * 1.1, 0.0, D) * smoothstep(-run, 1.0, D) * smoothstep(0.62 - 0.36 * uLace, 0.86 - 0.34 * uLace, n2 * 0.55 + n3 * 0.25 + n1 * 0.25)); f = clamp(f, 0.0, 1.0);
        c = mix(c, uFace, dark * 0.85); a = max(a, dark * 0.62); c = mix(c, uFoam * (0.86 + 0.24 * n3 * fine), f); a = max(a, f);
        a *= smoothstep(${FROM.toFixed(1)}, ${(FROM + fade).toFixed(1)}, p.y) * smoothstep(${TO.toFixed(1)}, ${(TO - fade).toFixed(1)}, p.y); if (a < 0.004) discard;
        gl_FragColor = vec4(c, a);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  m.name = 'shore water'; m.userData.noCast = true; const o = new THREE.Mesh(g, m); o.name = 'shore water'; o.renderOrder = 2; o.frustumCulled = false; return { mesh: o, U };
}
