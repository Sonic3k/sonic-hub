/* The grass he and the others sat on, near enough to see its blades: eight sheets one over the other, each with where the blades pass through it; from above and from the side they join into blades. Only the strip between the walk and the kerb. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { shine } from '../../engine/nightlight.js';
import { fbm } from '../../engine/coast.js';
import { LAWN_W, over } from './plan.js';

export const SHEETS = 8, STEP = 0.0068, TILE = 0.62;
/** the sheets' pictures: every blade is drawn a piece at a time, each piece in the sheet at its height, leaning over as it climbs */
export function bladeSheets() {
  const n = 512, G = rng(77), B = [], k = n / TILE; for (let i = 0; i < 4600; i++) { const h = 0.022 + 0.040 * G() ** 1.3, a = G() * 6.28319; B.push([G() * n, G() * n, a, (0.012 + 0.052 * G()) * k, h, (0.0021 + 0.0019 * G()) * k, G()]); }
  return Array.from({ length: SHEETS }, (_, j) => canvasTex(n, n, g => {
    g.clearRect(0, 0, n, n); g.lineCap = 'round'; const z = (j + 1) * STEP;
    for (const [x, y, a, l, h, w, v] of B) { const t0 = (z - STEP * 0.8) / h, t1 = (z + STEP * 0.8) / h; if (t0 > 1) continue; const at = t => [x + Math.cos(a) * l * t ** 1.7, y + Math.sin(a) * l * t ** 1.7], p = at(Math.max(0, t0)), q = at(Math.min(1, t1)), e = 0.34 + 0.72 * Math.min(1, z / 0.045), d = v < 0.10, c = d ? [196, 176, 112] : [104 + 78 * v, 138 + 60 * v, 44 + 30 * v]; g.strokeStyle = `rgb(${c.map(s => Math.min(255, s * e) | 0)})`; g.lineWidth = w * (1 - 0.55 * Math.min(1, t1)); for (const dx of [0, n, -n]) for (const dy of [0, n, -n]) { if (Math.abs(p[0] + dx - n / 2) > n * 0.62 || Math.abs(p[1] + dy - n / 2) > n * 0.62) continue; g.beginPath(); g.moveTo(p[0] + dx, p[1] + dy); g.lineTo(q[0] + dx, q[1] + dy); g.stroke(); } }
  }));
}
/** one sheet's shape: the strip from `s` to `n`, in squares, a little less even than the ground under it */
export function sheetGeo(j, light, s = -9, n = 13) {
  const c = 0.42, I = Math.round((LAWN_W.e - LAWN_W.w) / c), J = Math.round((n - s) / c), P = [], N = [], U = [], C = [], T = []; for (let b = 0; b <= J; b++) for (let a = 0; a <= I; a++) { const E = LAWN_W.w + (LAWN_W.e - LAWN_W.w) * a / I, M = s + (n - s) * b / J, v = 0.80 + 0.5 * fbm(E / 0.9, M / 0.9, 3), t = Math.max(0, Math.min(1, 1.7 * fbm(E / 2.6 + 7, M / 2.6, 3) - 0.42)); P.push(E, over(E, M) + 0.018 + (j + 1) * STEP, -M); N.push(0, 1, 0); U.push(E / TILE, M / TILE); C.push(v * (0.34 + 0.14 * t), v * (0.42 + 0.03 * t), v * (0.40 + 0.03 * t)); }
  for (let b = 0; b < J; b++) for (let a = 0; a < I; a++) { const q = b * (I + 1) + a; T.push(q, q + 1, q + I + 2, q, q + I + 2, q + I + 1); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(T); return shine(g, light);
}
