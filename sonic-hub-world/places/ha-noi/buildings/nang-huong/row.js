/* Across the street from the lane, until the first weeks of 2015: a paved strip between the roadway and the road along the shops, and on it a row of old xà cừ, some three kilometres of them,
   felled for the elevated railway. They stand in the street pictures of 27/10/2014 and, lit from below, in his own photographs from the balcony (14/7/2014); by mid-February 2015 the papers
   count them out. Here a stretch either side of the lane. How close they stand and how high is after those pictures; which tree stands where is not. The map draws roadway, strip and side road
   as one: the strip lies down its middle, a little out, and the traffic keeps to the near half (index.js: ways). */
import * as THREE from 'three';
export const FELLED = '2015-02-01';
const G = -13.4, HALF = 1.9, OUT = 1.6, REACH = 430;
/** the middle of the far roadway as the map has it, south-west to north-east, the region's metres */
export const FAR = [[173.6, 6400], [257.8, 6200], [320.3, 6063], [350.5, 6000], [388.9, 5920.4], [408.5, 5878.6], [446.1, 5800], [541.7, 5600], [600, 5478], [637.3, 5400]];
const S = [0]; for (let i = 1; i < FAR.length; i++) S.push(S[i - 1] + Math.hypot(FAR[i][0] - FAR[i - 1][0], FAR[i][1] - FAR[i - 1][1]));
/** how far along it lies the spot across from the lane's mouth */
const HERE = S[5] + 43;
/** the spot so far along from the lane (north-east: more), so far out from the strip's middle; and the way the street runs there */
function at(s, o = 0) {
  const q = HERE + s; let i = 0; while (i < FAR.length - 2 && S[i + 1] < q) i++; const [ax, az] = FAR[i], [bx, bz] = FAR[i + 1], l = S[i + 1] - S[i], u = [(bx - ax) / l, (bz - az) / l], t = q - S[i], w = OUT + o;
  return [ax + u[0] * t + u[1] * w, az + u[1] * t - u[0] * w];                       // (out: away from the lane)
}
/** where the strip is open for whoever turns */
const GAPS = [[-REACH - 1, -REACH], [-211, -199], [-118, -108], [-18, -9], [36, 46], [131, 141], [246, 256], [REACH, REACH + 1]];
let seed = 583; const dice = () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
/** the trees: [x, z, kind (0: xà cừ), height, a throw of the dice] */
export const TREES = []; const FEET = [];
for (let g = 0; g + 1 < GAPS.length; g++) for (let s = GAPS[g][1] + 2.5; s < GAPS[g + 1][0] - 2; s += 6.2 + 3.2 * dice()) { const p = at(s, -0.35 + 0.7 * dice()), h = 13.5 + 4.2 * dice(), u = dice(); if (dice() < 0.07) continue; TREES.push([...p, 0, h, u]); FEET.push([s, g]); }

/** the strip itself, in ordinary shapes: city.dress() gives them the light */
export function strip() {
  const P = [], N = [], C = [], I = [], c = h => new THREE.Color(h), pave = c('#8f877c'), kerb = c('#a8a49a'), side = c('#77736a'), soil = c('#4d3d30'), black = c('#2f2c2a');
  const quad = (a, b, d, e, n, k) => { const i = P.length / 3; for (const [q, y] of [a, b, d, e]) P.push(q[0], y, q[1]); for (let j = 0; j < 4; j++) { N.push(...n); C.push(k.r, k.g, k.b); } I.push(i, i + 1, i + 2, i, i + 2, i + 3); };
  const Y = G + 0.16, up = [0, 1, 0];
  for (let g = 0; g + 1 < GAPS.length; g++) {
    const s0 = GAPS[g][1], s1 = GAPS[g + 1][0], n = Math.max(1, Math.round((s1 - s0) / 2.4));
    for (let i = 0; i < n; i++) {
      const a = s0 + (s1 - s0) * i / n, b = s0 + (s1 - s0) * (i + 1) / n, t = 0.86 + 0.26 * dice(), k = pave.clone().multiplyScalar(t), v = at(a), w = at(b), l = Math.hypot(w[0] - v[0], w[1] - v[1]), out = [(w[1] - v[1]) / l, -(w[0] - v[0]) / l];
      quad([at(a, -HALF + 0.2), Y], [at(b, -HALF + 0.2), Y], [at(b, HALF - 0.2), Y], [at(a, HALF - 0.2), Y], up, k);
      for (const e of [-1, 1]) { const x = e * HALF, y = e * (HALF - 0.2); quad([at(a, x), Y], [at(b, x), Y], [at(b, y), Y], [at(a, y), Y], up, kerb); quad([at(a, x), G], [at(b, x), G], [at(b, x), Y], [at(a, x), Y], [out[0] * e, 0, out[1] * e], side); }
    }
    for (const [s, e] of [[s0, -1], [s1, 1]]) { const v = at(s), w = at(s + 0.5), l = Math.hypot(w[0] - v[0], w[1] - v[1]); quad([at(s, -HALF), G], [at(s, HALF), G], [at(s, HALF), Y], [at(s, -HALF), Y], [e * (w[0] - v[0]) / l, 0, e * (w[1] - v[1]) / l], side); }
  }
  for (const [s] of FEET) { const h = 0.75; quad([at(s - h - 0.09, -h - 0.09), Y + 0.006], [at(s + h + 0.09, -h - 0.09), Y + 0.006], [at(s + h + 0.09, h + 0.09), Y + 0.006], [at(s - h - 0.09, h + 0.09), Y + 0.006], up, black); quad([at(s - h, -h), Y + 0.012], [at(s + h, -h), Y + 0.012], [at(s + h, h), Y + 0.012], [at(s - h, h), Y + 0.012], up, soil); }
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); o.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); o.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); o.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(P.length / 3 * 2), 2)); o.setIndex(I);
  const m = new THREE.Mesh(o, new THREE.MeshStandardMaterial({ name: 'strip', vertexColors: true, side: THREE.DoubleSide, roughness: 1 })); m.name = 'strip'; return m;
}
