/* Veterans Park at Redondo Beach, the evening of Sunday 22/8/2021. Metres: x east, z south, y up from the level the lawn lies about (15 m over the sea); the origin is 33.8375 N, 118.3895 W. Where things stand was solved from
   his own pictures of that evening beside the county's laser survey of 2016 (EVIDENCE.md); the shapes are made beforehand by data/*.py from the same numbers (data/plan.py). */
import { LAND, OPEN, BLOCKS, POSTS } from './land.js';
export const SEA = -14.0, BOUNDS = { x0: -50, x1: 83, z0: -45, z1: 119 };
/** the still water's edge along the beach, [x, z] from south to north: where the pier's own place has it (places/redondo-pier/relief.js) */
export const SHORE = [[-131.5, 538], [-118, 420], [-108, 318], [-104, 228], [-105.8, 188], [-104.4, 148], [-108.7, 108], [-114.3, 68], [-116.7, 28], [-120.7, -12], [-127.6, -52], [-139.4, -92], [-153.9, -132], [-163.6, -172], [-172.6, -212], [-181.8, -252], [-195, -300], [-217, -362], [-240, -420]];
const D = Math.PI / 180, inside = (P, x, z) => { let k = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > z) !== (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) k = !k; return k; };
/** the ground of the park, from the survey */
export function land(x, z) {
  const u = (x - LAND.x0) / LAND.c, v = (z - LAND.z0) / LAND.c, n = LAND.nx, m = LAND.y.length / n, i = Math.min(n - 2, Math.max(0, Math.floor(u))), j = Math.min(m - 2, Math.max(0, Math.floor(v))), a = Math.min(1, Math.max(0, u - i)), b = Math.min(1, Math.max(0, v - j)), Y = LAND.y, k = j * n + i;
  return ((Y[k] * (1 - a) + Y[k + 1] * a) * (1 - b) + (Y[k + n] * (1 - a) + Y[k + n + 1] * a) * b) / 100;
}
/** the bins beside the tables: [x, z] */
export const BINS = BLOCKS.filter(q => q[3] < 0.44).map(q => [q[0], q[1]]);
const blocked = BLOCKS.map(([x, z, a, w, l]) => [x, z, Math.cos(a * D), Math.sin(a * D), w + 0.16, l + 0.16]);
/** the ground under a point; null where nobody may stand: outside the park's railing and walls, in a table, a bin, a bench, a trunk */
export const walk = (x, z) => {
  if (!OPEN.some(([out, holes]) => inside(out, x, z) && !holes.some(h => inside(h, x, z)))) return null;
  if (POSTS.some(q => Math.hypot(x - q[0], z - q[1]) < q[2])) return null;
  if (blocked.some(([a, b, c, s, w, l]) => { const p = x - a, q = z - b; return Math.abs(p * c + q * s) < w && Math.abs(q * c - p * s) < l; })) return null;
  return land(x, z) + 0.03;
};
const v = (name, x, z, h, p, o = {}) => ({ name, pose: [x, (o.y ?? 1.56) + (walk(x, z) ?? 0), z, h, p], ...(o.hour ? { hour: o.hour } : {}) });
/** where he stood (heading from north, clockwise), and a few steps round about */
export const VIEWS = {
  'goc-cay': v('Dưới cây cụt cành', -16.78, 59.24, 265, 7),
  'co-thu': v('Trước cây cổ thụ', -9.3, 62.6, 358, -4),
  'hang-co': v('Trước hàng cọ', -16.2, 59.6, 91, 7),
  'thung-rac': v('Nhìn hải âu bay', -7.29, 90.22, 276, 2),
  'lan-can': v('Lối đi cạnh lan can', -29.7, 76.4, 300, -1),
  'san-choi': v('Cạnh sân chơi', 40.62, 86.24, 20, 0),
  'bai-co': v('Giữa bãi cỏ', 32, 8, 256, 3),
  'bai-xe': v('Bãi xe', 59.1, 94.6, 276, -1),
};
