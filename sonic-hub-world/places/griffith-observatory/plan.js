/* The hill of the observatory at Los Angeles, 19/9/2015. Metres: x east, z south, y up from the lawn before the building (346.75 m over the sea); the origin is 34.11842 N, 118.30035 W. Where things stand was measured in
   the county's laser survey of 2016 and in his own pictures (EVIDENCE.md); the shapes are made beforehand by data/*.py from the same numbers (data/plan.py). */
import { LAND, EDGE, CLOSED, BEDS } from './land.js';
export const AX = -0.97, ROOF = 7.62, TERR = 1.60, PROM = 2.20, DOOR = 1.59, PLAT = 1.05, DOME = [28.47, 5.62], GREAT = [-1.0, 34.47], RING = [-1, -53.9];
/** how far his camera opened where he stood, against the picture of the lawns from the roof (IMG_1593): [x, z, heading, pitch, how much more light] of each of standpoints.js (the pictures' own time, aperture and speed) */
export const EYE = [[-29.3, -151.3, 165, 7, 0.64], [28.8, 23.9, 340, 19, 0.51], [27.8, 21.8, 253, 22, 1.25], [26.4, 22.9, 323, 2, 0.51], [19.5, -0.3, 338, -8, 1.0], [17.1, 1.3, 312, -2, 2.0], [-25.8, 1.6, 308, -3, 1.6], [-24.9, -0.1, 7, -8, 1.0], [-22, 1.4, 311, 5, 1.0], [-22.7, 0.5, 311, 0, 2.0], [18.4, 8.3, 214, 5, 2.5], [8.6, 8.9, 137, 3, 1.0], [18.4, 7.7, 201, 4, 1.02]];
export const BOUNDS = { x0: -52, x1: 40, z0: -175, z1: 56 };
const D = Math.PI / 180, mix = (t, T, Y) => { let i = 1; while (i < T.length - 1 && t > T[i]) i++; const k = Math.min(1, Math.max(0, (t - T[i - 1]) / (T[i] - T[i - 1]))); return Y[i - 1] + (Y[i] - Y[i - 1]) * k; };
export const bearing = (c, x, z) => (Math.atan2(x - c[0], c[1] - z) / D + 360) % 360;
const inside = (P, x, z) => { let k = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > z) !== (P[j][1] > z) && x < (P[j][0] - P[i][0]) * (z - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) k = !k; return k; };
/** the ground of the hill, from the survey */
export function land(x, z) {
  const u = (x - LAND.x0) / LAND.c, v = (z - LAND.z0) / LAND.c, n = LAND.nx, m = LAND.y.length / n, i = Math.min(n - 2, Math.max(0, Math.floor(u))), j = Math.min(m - 2, Math.max(0, Math.floor(v))), a = Math.min(1, Math.max(0, u - i)), b = Math.min(1, Math.max(0, v - j)), Y = LAND.y, k = j * n + i;
  return ((Y[k] * (1 - a) + Y[k + 1] * a) * (1 - b) + (Y[k + n] * (1 - a) + Y[k + n + 1] * a) * b) / 100;
}
/* what stands in the way: [x, z, how far round it] */
const POSTS = [[-1, -53.9, 4.4], [-1, -47.6, 0.75], [-42.02, -14.25, 2.75], [-9.2, -50.6, 1.1], [-17.6, -35.2, 0.4], [-17.6, -53.4, 0.4], [-17.6, -71.5, 0.4], [15.5, -37.2, 0.4], [15.5, -61.0, 0.4], [18.1, -36.7, 0.25], [-41.1, -39.3, 0.55], [-40.7, -40.6, 0.55], [4.9, -9.75, 0.35], [-44.8, -32.4, 0.35], [-47, -29.4, 0.35], [-38.2, -158.6, 0.5], [-33.2, -149.6, 0.5], [-28.45, -140.3, 0.5]];
/* on the roof, one wing told, the other its picture in a glass: the boxes for air against the parapets [x, north or south], the coin telescopes [x, z, how far round] */
const AIRBOX = [[11.7, 0], [18.1, 0], [15.2, 1], [21.6, 1]], SCOPES = [[12.65, 10.57, 0.5], [10.85, 10.8, 0.4], [11.6, 10.8, 0.4], [18.35, 10.8, 0.4], [19.1, 10.8, 0.4]];
const PAD = [[16.7, -27.6], [17.0, -25.3], [19.3, -25.6], [19.3, -21.9], [18.6, -21.0], [16.7, -20.6]];                                // the cement pad where the hill's trail begins
const STAIR = [14, 166], FOOT = [[24, 60, 105, 150, 178], [0.42, 0.72, 1.02, 1.45, TERR]];
/** the floor under a point: the hill's paving and lawns, the flights before the doors, the terraces, the walk round the great dome, the stairs round the two small ones, the roof; null where nobody may stand */
export const walk = (x, z) => {
  const w = x < AX, X = w ? 2 * AX - x : x, r = Math.hypot(X - DOME[0], z - DOME[1]), b = bearing(DOME, X, z);                       // the building is alike on either side of its middle
  if (X > 29.45 && X < 30.2 && z > -2.65 && z < 0 && (r > 6.60 || b < STAIR[0])) return r < 5.45 ? null : mix(z, [-2.65, -1.25], [0.40, 1.0]);                 // the few steps before its stairs
  if (r < 7.95) {                                                                                                                      // round a small dome
    if (r < 5.45) return null;
    if (b >= STAIR[0] && b <= STAIR[1]) { if (r < 6.60) return 1.0 + (ROOF - 1.0) * (b - STAIR[0]) / (STAIR[1] - STAIR[0]); if (r < 7.20) return null; if (b > 24) return r < (b > 38 && b < 162 ? 7.65 : 7.93) ? mix(b, ...FOOT) : null; }
    if (b > STAIR[1] && b < 200) return r < 6.60 ? ROOF : r > 7.3 && b < 178 ? TERR : z > 12.2 ? TERR : null;
    if (b >= 200 && b < 322 && r < 7.3) return ROOF;
    if (b >= 322 && r < 6.1) return ROOF;
    else if (b < STAIR[0] && r < 7.2) return null;
  }
  if (r < 8.62 && b > 38 && b < 162) return null;                                                                                      // the low wall of the walk round its foot
  if (X < 24.8 && X > 9.9 && z > -0.05 && z < 11.22) return AIRBOX.some(q => Math.abs(X - q[0]) < 1.05 && (q[1] ? z > 10.72 : z < 0.45)) || (w && x > -27.1 && x < -24.9 && z < 0.45) || SCOPES.some(q => Math.hypot(X - q[0], z - q[1]) < q[2]) ? null : ROOF;                                                                      // the wings' roof
  if (X < 8.4 && z > 14.0 && Math.hypot(x - GREAT[0], z - GREAT[1]) > 13.75 && z < GREAT[1] - 8) return ROOF;                         // between the hall and the great dome
  if (X > 6.55 && z > -0.05 && (X < 8.4 ? z <= 14.0 : X <= 9.9 && z < 11.22)) return ROOF;                                                 // beside the hall, on to the great dome
  if (X > 15.45 && X < (w ? 34.6 : 29.05) && z > 12.45 && z < 25.9) { const s = !w && X < 16.35 && z < 21.2 ? mix(z, [13.4, 21.2], [PROM, TERR]) : TERR; return !w && Math.abs(X - 16.55) < 0.2 && z < 21.2 ? null : s; }      // the terraces; the slope beside the middle block
  if (w && X >= 34.6 && X < 36.4 && z > 13.2 && z < 19.9) return mix(X, [34.9, 36.2], [TERR, 0.36]);                                   // the west terrace's steps
  if (z >= 25.9 && z < 33.0 && X < 17.75 && (X > 15.4 || z > 26.4) && Math.hypot(x - GREAT[0], z - GREAT[1]) > 15.72 && X > 12.2) return X < 17.55 - 0.18 * Math.max(0, z - 30) ? mix(z, [26.1, 30.2], [TERR, PROM]) : null;                            // from the terrace to the walk round the great dome
  { const R = Math.hypot(x - GREAT[0], z - GREAT[1]), Q = bearing(GREAT, x, z), q = Math.min(Q, 360 - Q); if (q > 50 && q <= 66 && z > 25.4 && R < 15.90) return q > 59.6 && R > 13.55 && R < 14.60 ? PROM : null; if (q > 66) { if (R > 13.55 && R < 14.60) return PROM; if (R >= 14.6 && R < 17.4 && (Math.abs(Q - 90) < 6.4 || Math.abs(Q - 270) < 6.4)) return PROM; if (R < 18.4) return null; } }          // the walk round the great dome, its two broad landings
  if (z > -11.6 && z < -1.45 && x > -10.4 && x < 8.5) {                                                                                // before the doors
    if (z < -8.5) return x > -6.8 && x < 4.4 ? mix(z, [-11.5, -8.5], [0.02, PLAT]) : null;
    if (z < -4.95) return PLAT; return x > -6.0 && x < 3.8 ? mix(z, [-4.95, -3.35], [PLAT, DOOR]) : null;
  }
  if (z > -8.3 && X < (z < -1.3 ? 27.9 : 30.55) && z < 26.5) return null;                                                                                   // the building, the planting at its foot
  if (X > 30.55 && r > 7.2 && r < 8.7 && b < 27 && z > -1.3) return land(x, z);
  if (inside(PAD, x, z)) return land(x, z);
  if (x > 14.4 && x < 16.05 && z > -40.3 && z < -38.25) return -0.34;                                                                  // the head of the stair to the lower terrace
  if (z > 20 || !inside(EDGE, x, z) || inside(CLOSED, x, z)) return null;
  if (BEDS.some(q => x > q[0] - 0.2 && x < q[2] + 0.2 && z > q[1] - 0.2 && z < q[3] + 0.2)) return null;
  if (POSTS.some(q => Math.hypot(x - q[0], z - q[1]) < q[2])) return null;
  if ((x < -16.9 && x > -22.2 && z < -137) || (x > -8.2 && x < -2.9 && z < -123)) return null;                                         // the parked cars
  return land(x, z);
};
const v = (name, x, z, h, p, o = {}) => ({ name, pose: [x, (o.y ?? 1.56) + (walk(x, z) ?? 0), z, h, p], ...(o.hour ? { hour: o.hour } : {}) });
/** where he stood (heading from north, clockwise) */
export const VIEWS = {
  'bai-co': v('Lối giữa bãi cỏ', -1.15, -67.5, 180, 4),
  'dai-ngam': v('Đài ngắm', -29.3, -151.3, 165, 6),
  'thap': v('Tháp các nhà thiên văn', 5.2, -41.2, 333, 12),
  'san-dong': v('Sân phía đông', 26.4, 22.9, 323, 6),
  'mai-dong': v('Mái cánh đông', 19.7, 0.3, 338, -7),
  'mai-tay': v('Mái cánh tây', -21.6, 0.3, 336, -6),
  'loi-vom': v('Lối quanh vòm lớn', -1.0, 48.6, 180, -4),
  'cau-thang': v('Cầu thang quanh vòm đông', 33.6, 2.3, 20, 0),
};
