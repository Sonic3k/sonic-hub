/* The asphalt of the streets out of doors.

   How light: about half of the concrete beside it. In his pictures of Hawthorne Boulevard (30/8/2015, IMG_0922, 0936) the
   roadway gives back 0.46 to 0.49 of what the gutter and the walk do, in the aerial picture of 2022 0.44 there and 0.39 to
   0.77 on the other streets he drove; in the sun of 6/10/2019 (IMG_2708, 2720) it is a warm grey, a fifth of the white rubber
   standing on it. (It was a sixteenth of the walk's concrete until 28/12/2026, near black.)
   What it is made of, by the same pictures: pale and dark stones of about a centimetre in a darker binder; here and there a
   net of cracks, the longest along the road; now and then a patch where something was dug up; faint smudges.
   Which street is cracked where, and where the patches lie: GUESSED.

   It is laid by the world's own metres (a road's uv is metres / 4), so that it runs on from one square of the map to the next. */
import * as THREE from 'three';

export const TONE = [0.204, 0.200, 0.191];              // how light it is on the average (linear); the vertex colours are shares of it
const STONE = 2, WEAR = 11;                             // the metres one picture covers: the stones', the wear's
let made = null;
function sheets() {
  if (made) return made;
  let s = 5; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  /* the stones: every point belongs to the stone whose middle is nearest, or to the binder between two */
  const S = 512, N = 160, cx = new Float32Array(N * N), cy = new Float32Array(N * N), cv = new Float32Array(N * N), v = new Float32Array(S * S); let m = 0;
  for (let i = 0; i < N * N; i++) { cx[i] = 0.15 + 0.7 * R(); cy[i] = 0.15 + 0.7 * R(); const k = R(); cv[i] = k < 0.17 ? 1.3 + 0.55 * R() : k < 0.34 ? 0.62 + 0.16 * R() : 0.82 + 0.34 * R(); }
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const a = x / S * N, b = y / S * N, i = Math.floor(a), j = Math.floor(b); let d1 = 9, d2 = 9, w = 0;
    for (let q = -1; q < 2; q++) for (let p = -1; p < 2; p++) { const k = ((j + q + N) % N) * N + (i + p + N) % N, dx = i + p + cx[k] - a, dy = j + q + cy[k] - b, d = dx * dx + dy * dy; if (d < d1) { d2 = d1; d1 = d; w = cv[k]; } else if (d < d2) d2 = d; }
    const gap = Math.sqrt(d2) - Math.sqrt(d1); m += v[y * S + x] = gap < 0.16 ? 0.66 + (w - 0.66) * gap / 0.16 : w;
  }
  m /= S * S; const st = new Uint8Array(4 * S * S), enc = c => 255 * (c <= 0.0031308 ? 12.92 * c : 1.055 * c ** (1 / 2.4) - 0.055);
  for (let i = 0; i < S * S; i++) { const k = v[i] / m; for (let c = 0; c < 3; c++) st[4 * i + c] = Math.min(255, enc(TONE[c] * k) + 0.5); st[4 * i + 3] = 255; }
  const tex = (d, n, slant = 16) => { const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = slant; t.needsUpdate = true; return t; };
  const stones = tex(st, S); stones.colorSpace = THREE.SRGBColorSpace; stones.name = 'asphalt'; stones.repeat.set(4 / STONE, 4 / STONE);

  /* the wear: red the net of cracks, alpha the cracks poured full of tar, green smudges a hand to a stride wide, blue a slow change of tone */
  const W = 1024, PX = W / WEAR, line = (draw) => { const c = document.createElement('canvas'); c.width = c.height = W; const g = c.getContext('2d', { willReadFrequently: true }); g.fillStyle = '#000'; g.fillRect(0, 0, W, W); g.lineCap = g.lineJoin = 'round'; draw(g); return g.getImageData(0, 0, W, W).data; };
  const crack = (g, x, y, dir, len, w, wild) => {                                     // a line that wanders about its way, drawn over the picture's edges
    const P = [[x, y]]; let a = dir; for (let l = 0; l < len;) { const d = (0.05 + 0.13 * R()) * PX; a += (dir - a) * 0.45 + (R() - 0.5) * wild; x += Math.cos(a) * d; y += Math.sin(a) * d; P.push([x, y]); l += d / PX; }
    const xs = P.map(p => p[0]), ys = P.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    for (let ox = Math.floor(x0 / W) * -W; ox >= -Math.floor(x1 / W) * W; ox -= W) for (let oy = Math.floor(y0 / W) * -W; oy >= -Math.floor(y1 / W) * W; oy -= W) for (let i = 1; i < P.length; i++) { g.lineWidth = w * (0.6 + 0.8 * ((i * 0.618) % 1)); g.beginPath(); g.moveTo(P[i - 1][0] + ox, P[i - 1][1] + oy); g.lineTo(P[i][0] + ox, P[i][1] + oy); g.stroke(); }
    return P;
  };
  const net = line(g => {
    const Q = Math.PI / 2;
    for (const [d, n] of [[0, 7], [Q, 7]]) for (let i = 0; i < n; i++) { const o = (i + 0.25 + 0.5 * R()) / n * W, P = []; g.strokeStyle = `rgba(255,255,255,${0.55 + 0.45 * R()})`; P.push(...crack(g, d ? o : R() * W, d ? R() * W : o, d + (R() - 0.5) * 0.24, 1.6 + 4.2 * R(), 1.7, 0.95)); for (let k = 3; k < P.length; k += 3 + (R() * 8 | 0)) { g.strokeStyle = `rgba(255,255,255,${0.35 + 0.5 * R()})`; crack(g, P[k][0], P[k][1], d + (R() < 0.5 ? Q : -Q) + (R() - 0.5) * 0.8, 0.25 + 1.2 * R(), 1.15, 1.1); } }
    for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(255,255,255,${0.2 + 0.45 * R()})`; crack(g, R() * W, R() * W, R() * 6.283, 0.3 + 0.9 * R(), 0.95, 1.3); }
  });
  const tar = line(g => { for (let i = 0; i < 4; i++) { const up = i % 2; g.strokeStyle = 'rgba(255,255,255,0.95)'; const P = crack(g, R() * W, R() * W, up ? Math.PI / 2 : 0, 6 + 6 * R(), 4.6, 0.5); if (P.length > 30) crack(g, P[20][0], P[20][1], (up ? 0 : Math.PI / 2) + 0.3, 1 + 2 * R(), 4.0, 0.6); } });
  const cell = n => { const t = Float32Array.from({ length: n * n }, R), w = new Float32Array(W), at = new Int32Array(W); for (let i = 0; i < W; i++) { const a = i / W * n, f = a - Math.floor(a); at[i] = Math.floor(a); w[i] = f * f * (3 - 2 * f); } return (x, y) => { const i = at[x], j = at[y], u = w[x], q = w[y], i1 = (i + 1) % n, j1 = (j + 1) % n; return (t[j * n + i] * (1 - u) + t[j * n + i1] * u) * (1 - q) + (t[j1 * n + i] * (1 - u) + t[j1 * n + i1] * u) * q; }; };
  const F = [cell(9), cell(23), cell(61)], B = [cell(4), cell(9), cell(21)], d = new Uint8Array(4 * W * W);
  for (let y = 0; y < W; y++) for (let x = 0; x < W; x++) { const i = 4 * (y * W + x); d[i] = net[i]; d[i + 1] = 255 * (0.42 * F[0](x, y) + 0.36 * F[1](x, y) + 0.22 * F[2](x, y)); d[i + 2] = 255 * (0.52 * B[0](x, y) + 0.3 * B[1](x, y) + 0.18 * B[2](x, y)); d[i + 3] = tar[i]; }
  const wear = tex(d, W, 4); wear.name = 'asphalt’s wear';
  return (made = { stones, wear });
}

/** the streets' asphalt. o.tone: how light, of the average's · o.offset: drawn over the ground it lies on (a polygon's offset) */
export function asphalt({ tone = 1, offset = 0 } = {}) {
  const { stones, wear } = sheets(), m = new THREE.MeshStandardMaterial({ map: stones, roughness: 0.93 });
  if (tone !== 1) m.color.setRGB(tone, tone, tone);
  if (offset) { m.polygonOffset = true; m.polygonOffsetFactor = offset; m.polygonOffsetUnits = offset; }
  m.onBeforeCompile = sh => {
    sh.uniforms.uWear = { value: wear };
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D uWear;').replace('#include <color_fragment>', `#include <color_fragment>
  {
    vec2 w = vMapUv * ${STONE.toFixed(1)}, near = fwidth( w );
    vec4 a = texture2D( uWear, w / ${WEAR.toFixed(1)} ), b = texture2D( uWear, w.yx / 47.0 + 0.31 ), c = texture2D( uWear, w / 211.0 + 0.67 );
    vec4 f = texture2D( uWear, mat2( 0.121, 0.993, -0.993, 0.121 ) * w / 17.3 + 0.19 );
    float slow = 0.55 * b.b + 0.45 * c.b, age = texture2D( uWear, w.yx / 131.0 + 0.13 ).b, old = smoothstep( 0.47, 0.56, 0.6 * age + 0.4 * b.b ), older = smoothstep( 0.50, 0.60, 0.5 * age + 0.5 * c.b ), mended = smoothstep( 0.52, 0.58, texture2D( uWear, w / 167.0 + 0.41 ).b );
    float net = max( a.r * old, f.r * older );
    float k = ( 1.0 + 0.44 * ( slow - 0.5 ) ) * ( 1.0 + 0.22 * ( a.g - 0.5 ) + 0.16 * ( b.g - 0.5 ) );
    /* a patch now and then: long and narrow over a pipe, or a square, darker or paler than what is round it */
    vec2 g = w / vec2( 29.0, 23.0 ), id = floor( g ), h = fract( sin( vec2( dot( id, vec2( 12.7, 31.1 ) ), dot( id, vec2( 26.9, 18.3 ) ) ) ) * 4375.85 );
    vec2 half_ = h.x < 0.34 ? vec2( 0.45 + 0.5 * h.y, 2.0 + 4.0 * h.y ) : h.x < 0.6 ? vec2( 1.8 + 5.0 * h.y, 0.5 + 0.4 * h.y ) : vec2( 0.0 ), q = abs( ( g - id - 0.32 - 0.36 * h.yx ) * vec2( 29.0, 23.0 ) ) - half_;
    float d = max( q.x, q.y ), e = max( max( near.x, near.y ), 0.012 ), in_ = half_.x > 0.0 ? 1.0 - smoothstep( -e, e, d ) : 0.0, rim = half_.x > 0.0 ? ( 1.0 - smoothstep( 0.02, 0.03 + e, abs( d ) ) ) * min( 1.0, 0.03 / e ) : 0.0;
    k *= mix( 1.0, h.y < 0.6 ? 0.80 : 1.10, in_ * 0.9 ) * ( 1.0 - 0.45 * rim );
    #ifdef TOON
      k = mix( 1.0, k, 0.6 ); net *= 0.6;
    #endif
    k *= 1.0 - 0.62 * net * ( 1.0 - in_ );
    k *= 1.0 - 0.60 * a.a * mended * ( 1.0 - in_ );
    diffuseColor.rgb *= k;
  }`);
  };
  m.customProgramCacheKey = () => 'asphalt'; return m;
}

/** what the traffic has left on the lanes (tilework.js `worn`): the ground under it darkened, most along a lane's middle, by patches. Colour red its share, green where across the strip (0 to 1); drawn over the ground by multiplying */
export function worn() {
  const { wear } = sheets(), m = new THREE.MeshBasicMaterial({ vertexColors: true, map: wear, transparent: true, depthWrite: false, toneMapped: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.ZeroFactor, blendDst: THREE.SrcColorFactor, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 });
  m.onBeforeCompile = sh => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <map_fragment>', '').replace('#include <color_fragment>', `
  {
    vec2 w = vMapUv * 4.0; float u = ( vColor.g - 0.5 ) * 3.0, far = 1.0 - smoothstep( 70.0, 150.0, 1.0 / max( gl_FragCoord.w, 1e-6 ) );
    float n = texture2D( map, w / 23.0 ).b + 0.6 * texture2D( map, w.yx / 7.0 + 0.4 ).g - 0.3;
    float k = vColor.r * ( exp( - u * u / 0.62 ) - 0.026 ) * clamp( 0.35 + 1.3 * n, 0.3, 1.5 ) * far;
    diffuseColor = vec4( vec3( 1.0 - clamp( k, 0.0, 0.6 ) ), 1.0 );
  }`);
  };
  m.customProgramCacheKey = () => 'worn'; return m;
}
