/* A sky as it was measured: what the day's pictures show at each height over the horizon, straight under and over the sun, some way to its side, and away from it. engine/light.js paints a sky by rule for every
   place; at sunset that rule is too plain, and where he took pictures of the sky itself it can be laid down as they have it. Drawn over the ruled sky, behind everything else, round the eye.

   An hour is { sun: [bearing, height], rows: { height in degrees: [colour toward the sun, colour `side` degrees off, colour away] }, side, disc: [radius of the sun's disc in degrees, its colour, how many times brighter than white it stands in the mirrors (none: 1)],
   glow: [colour, radius in degrees, strength][] }. The colours are what the screen shall show: they are carried back through the picture's own curve (ACES, the hour's exposure), so that the page's materials
   and this sky meet at the same exposure. An hour whose exposure is null is painted as it is told, without a curve (a place whose light was made beforehand has a curve of its own: engine/glow.js, film). */
import * as THREE from 'three';

const inv3 = m => { const [a, b, c, d, e, f, g, h, i] = m, A = e * i - f * h, B = f * g - d * i, C = d * h - e * g, D = a * A + b * B + c * C; return [A, c * h - b * i, b * f - c * e, B, a * i - c * g, c * d - a * f, C, b * g - a * h, a * e - b * d].map(v => v / D); };
const mul3 = (m, v) => [m[0] * v[0] + m[1] * v[1] + m[2] * v[2], m[3] * v[0] + m[4] * v[1] + m[5] * v[2], m[6] * v[0] + m[7] * v[1] + m[8] * v[2]];
const IN = inv3([0.59719, 0.35458, 0.04823, 0.07600, 0.90834, 0.01566, 0.02840, 0.13383, 0.83777]), OUT = inv3([1.60475, -0.53108, -0.07367, -0.10208, 1.10813, -0.00605, -0.00327, -0.07276, 1.07602]);
/** the light that the curve (three's ACESFilmicToneMapping) turns into this colour of the screen, at an exposure */
export function beforeCurve(hex, exposure) {
  const c = new THREE.Color(hex), v = mul3(OUT, [c.r, c.g, c.b].map(q => Math.min(0.96, Math.max(0.0005, q)))).map(q => { const y = Math.min(0.985, Math.max(0.0002, q)), a = 1 - 0.983729 * y, b = 0.0245786 - 0.4329510 * y, d = -0.000090537 - 0.238081 * y; return (-b + Math.sqrt(Math.max(0, b * b - 4 * a * d))) / (2 * a); });
  return mul3(IN, v).map(q => Math.max(0, q) * 0.6 / exposure);
}
const before = (hex, e) => (e == null ? new THREE.Color(hex).toArray() : beforeCurve(hex, e));
const W = 48, H = 96, HI = 90, LO = -4, hOf = v => LO + (HI - LO) * v * v, smooth = t => t * t * (3 - 2 * t);
function table(hr, exposure) {
  const hs = Object.keys(hr.rows).map(Number).sort((a, b) => a - b), rows = hs.map(h => hr.rows[h].map(c => before(c, exposure))), d = new Uint16Array(W * H * 4), mix = (a, b, t) => a.map((q, i) => q + (b[i] - q) * t);
  // (between two heights the colour runs in a curve through both, so that no height shows as an edge across the sky)
  const at = (k, q, i) => rows[k][q][i], slope = (k, q, i) => { if (k === 0 || k === hs.length - 1) return 0; const a = (at(k, q, i) - at(k - 1, q, i)) / (hs[k] - hs[k - 1]), b = (at(k + 1, q, i) - at(k, q, i)) / (hs[k + 1] - hs[k]); return a * b <= 0 ? 0 : 2 * a * b / (a + b); };
  const curve = (k, t, q) => [0, 1, 2].map(i => { const l = hs[k + 1] - hs[k], t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * at(k, q, i) + (t3 - 2 * t2 + t) * l * slope(k, q, i) + (3 * t2 - 2 * t3) * at(k + 1, q, i) + (t3 - t2) * l * slope(k + 1, q, i); });
  for (let j = 0; j < H; j++) {
    const h = hOf(j / (H - 1)); let k = 0; while (k < hs.length - 2 && h > hs[k + 1]) k++; const t = Math.max(0, Math.min(1, (h - hs[k]) / (hs[k + 1] - hs[k]))), row = [0, 1, 2].map(q => curve(k, t, q));
    for (let i = 0; i < W; i++) { const a = 180 * i / (W - 1), c = a < hr.side ? mix(row[0], row[1], smooth(a / hr.side)) : mix(row[1], row[2], smooth(Math.min(1, (a - hr.side) / (hr.away ?? 60)))), o = (j * W + i) * 4; for (let q = 0; q < 3; q++) d[o + q] = THREE.DataUtils.toHalfFloat(c[q]); d[o + 3] = THREE.DataUtils.toHalfFloat(1); }
  }
  const t = new THREE.DataTexture(d, W, H, THREE.RGBAFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t;
}

/** hours: { id: hour as above }, exposures: { id: the hour's exposure } → { mesh (put it in the scene), setHour(id), open(k), dispose() } */
export function measuredSky(hours, exposures) {
  const T = {}; for (const id in hours) T[id] = table(hours[id], exposures[id]);
  const U = { uT: { value: null }, uSun: { value: new THREE.Vector3(0, 0, -1) }, uDisc: { value: new THREE.Color() }, uR: { value: 0.3 }, uG: { value: [0, 1, 2].map(() => new THREE.Vector4()) }, uGr: { value: [1, 1, 1] }, uOpen: { value: 1 } };
  const m = new THREE.ShaderMaterial({ uniforms: U, side: THREE.BackSide, depthWrite: false, fog: false,
    vertexShader: 'varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.0); gl_Position = p.xyww; }',
    fragmentShader: `uniform sampler2D uT; uniform vec3 uSun, uDisc; uniform float uR; uniform vec4 uG[3]; uniform float uGr[3], uOpen; varying vec3 vD;
      float h2(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
      void main(){
        vec3 d = normalize(vD); float h = degrees(asin(clamp(d.y, -1.0, 1.0))), a = degrees(acos(clamp(dot(normalize(d.xz + 1e-6), normalize(uSun.xz)), -1.0, 1.0)));
        float v = sqrt(clamp((h - (${LO.toFixed(1)})) / ${(HI - LO).toFixed(1)}, 0.0, 1.0)); vec3 c = texture2D(uT, vec2((a / 180.0 * ${W - 1}.0 + 0.5) / ${W}.0, (v * ${H - 1}.0 + 0.5) / ${H}.0)).rgb;
        float r = degrees(acos(clamp(dot(d, uSun), -1.0, 1.0)));
        for (int i = 0; i < 3; i++) c = mix(c, uG[i].rgb, uG[i].a * exp(-r * r / (uGr[i] * uGr[i])));
        c = mix(c, uDisc, smoothstep(uR * 1.12, uR * 0.94, r));
        c *= 1.0 + (h2(gl_FragCoord.xy) - 0.5) * 0.012;                                   // (a grain finer than the screen's own steps: a wide even sky would else show them as bands)
        gl_FragColor = vec4(c * uOpen, 1.0);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }` });
  m.name = 'measured sky'; m.userData.noCast = true; const o = new THREE.Mesh(new THREE.SphereGeometry(10, 40, 24), m); o.name = 'measured-sky'; o.frustumCulled = false; o.renderOrder = -9;
  return { mesh: o,
    setHour(id) { const q = hours[id], e = exposures[id], [az, el] = q.sun.map(v => v * Math.PI / 180); U.uT.value = T[id]; U.uSun.value.set(Math.sin(az) * Math.cos(el), Math.sin(el), -Math.cos(az) * Math.cos(el)); U.uR.value = q.disc[0]; U.uDisc.value.setRGB(...before(q.disc[1], e)); if (q.disc[2]) U.uDisc.value.multiplyScalar(q.disc[2]); m.toneMapped = e != null; m.needsUpdate = true; for (let i = 0; i < 3; i++) { const g = (q.glow || [])[i]; U.uG.value[i].set(...(g ? [...before(g[0], e), g[2]] : [0, 0, 0, 0])); U.uGr.value[i] = g ? g[1] : 1; } },
    /** how far the eye is open (1: as measured): for a sky painted without a curve, where the page's exposure moves with where one looks */
    open(k) { U.uOpen.value = k; },
    dispose() { for (const id in T) T[id].dispose(); } };
}
