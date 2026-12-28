/* Avenue H and Doris Way on Halloween, 31/10/2021, 19:56 to 20:15: the street he walked with his pictures' twenty stops, from the crossing by the school to the bend of Doris Way. Everything as measured: the ground and the houses' outlines and heights
   (town.js), the streets' middles by where the survey's car drove and by the asphalt the aerial picture shows between the crowns; where he stood solved from his own pictures (EVIDENCE.md). Places are written [E, N]: metres east and north of
   33.818626 N, 118.373890 W — the South Bay world's (1950, 11530) — ; the engine's axes are x = E, z = −N, y = metres over 19.00 m above the sea. */
import { RELIEF, HOUSES as LIST, CROWNS } from './town.js';
import { reliefOf } from '../../engine/coast.js';
import { every, near, inside } from '../../engine/laid.js';
export { CROWNS };
export const DAY = '2021-10-31';
const R = reliefOf(RELIEF, ['pho']); export const raw = R.ground, AREA = { e0: -170, e1: 170, n0: -178, n1: 180 };
/** a point of the South Bay world, as this place writes it */
export const at = (x, z) => [+(x - 1950).toFixed(2), +(11530 - z).toFixed(2)];
const line = L => L.map(p => at(...p)), clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), step = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };

/* ── the streets ── */
/** each: from kerb to kerb, its middle */
export const STREETS = {
  chinh: { w: 11, line: line([[1700, 11406.5], [1760, 11411.5], [1812, 11416], [1850, 11419], [1890, 11421.5], [1930, 11423.8], [1955, 11425.6], [1975, 11428], [1990, 11431.5], [2003, 11436.5], [2015, 11443.5], [2027, 11453], [2037, 11464], [2045, 11476], [2051, 11490], [2056, 11507], [2059, 11525], [2060, 11545], [2059, 11562], [2055, 11578], [2048, 11594], [2038, 11609], [2026, 11622], [2012, 11633], [1997, 11640.5], [1982, 11645.5], [1968, 11649.5], [1957, 11655], [1950.5, 11667], [1947.5, 11684], [1947, 11712]]) },
  khuyu: { w: 14, line: line([[1953.4, 11649.6], [1960, 11648.6]]) },   // (the bend's outer corner, wide as a turning place)
  sharynne: { w: 11, line: line([[1948.6, 11426], [1950.5, 11404], [1953, 11386], [1957, 11379], [1966, 11377], [2100, 11378]]) },
  massena: { w: 10, line: line([[1816.6, 11416.5], [1819, 11445], [1819.5, 11480], [1819, 11540]]) },
  reese: { w: 10, line: line([[2047, 11484], [2080, 11483.5], [2124, 11484]]) },
  carol: { w: 10, line: line([[2050, 11587], [2080, 11586], [2124, 11586]]) },
  carolnam: { w: 9, line: line([[2076, 11587], [2084, 11606], [2094, 11630], [2108, 11664]]) },
};
/** the narrow lanes to the ball fields behind the houses, of old concrete */
export const LANES = [[4.2, line([[1946.6, 11430], [1946.6, 11478]])], [4.2, line([[1966.8, 11647], [1965.6, 11640], [1963.4, 11631], [1960.4, 11620], [1958.2, 11610], [1955.5, 11590]])], [4.0, line([[2047, 11487], [2030, 11496], [2006, 11507]])], [4.4, line([[2050, 11591], [2030, 11581], [2003, 11567]])]];

const pts = Object.values(STREETS).map(s => { const P = every(s.line, 3); let y = P.map(p => R.ground(p[0], p[1])); for (let k = 0; k < 3; k++) y = y.map((_, i) => { let a = 0, n = 0; for (let j = Math.max(0, i - 2); j <= Math.min(y.length - 1, i + 2); j++) { a += y[j]; n++; } return a / n; }); return { hw: s.w / 2, P, y }; });
const apart = (E, N, P, i) => { const [a, c] = P[i - 1], u = P[i][0] - a, v = P[i][1] - c, t = clamp(((E - a) * u + (N - c) * v) / (u * u + v * v)); return [Math.hypot(E - a - t * u, N - c - t * v), t]; };
/** the ground in squares of 12 m, each with those pieces of each street that can be the nearest to a spot in it (asked for the first time, then kept) */
const SQ = 12, squares = new Map(), square = (E, N) => { const i = Math.floor(E / SQ), j = Math.floor(N / SQ), k = i * 4096 + j; let q = squares.get(k); if (!q) { const e = (i + 0.5) * SQ, n = (j + 0.5) * SQ; q = pts.map(({ P }) => { const d = P.map((_, m) => (m ? apart(e, n, P, m)[0] : 1e9)), least = Math.min(...d) + SQ * 1.4143; return d.flatMap((v, m) => (v <= least ? [m] : [])); }); squares.set(k, q); } return q; };
const known = new Map();
/** how far outside the kerb of the nearest street a spot lies (below nought: on the roadway), the corners between two streets rounded, and how high that street's middle is there */
export function street(E, N) {
  const key = Math.round(E * 1000) * 1000003 + Math.round(N * 1000), was = known.get(key); if (was) return was;
  let s = 1e9, y = 0; const D = [], Q = square(E, N);
  for (let m = 0; m < pts.length; m++) { const { hw, P, y: Y } = pts[m], q = Q[m]; let b = 1e18, h = 0; for (let j = 0; j < q.length; j++) { const i = q[j], a = P[i - 1], p = P[i], u = p[0] - a[0], v = p[1] - a[1], e = E - a[0], n = N - a[1]; let t = (e * u + n * v) / (u * u + v * v); t = t < 0 ? 0 : t > 1 ? 1 : t; const x = e - t * u, z = n - t * v, d = x * x + z * z; if (d < b) { b = d; h = Y[i - 1] + (Y[i] - Y[i - 1]) * t; } } b = Math.sqrt(b); D.push([b - hw, h, b]); }
  D.sort((a, b) => a[0] - b[0]); s = D[0][0]; y = D[0][1]; const o = D[1][0], k = 6.5; if (o < k && s > -k) { const h = Math.max(0, k - Math.abs(o - s)) / k; s -= h * h * k * 0.25; const w = clamp(0.5 - (o - D[0][0]) / 8, 0, 0.5); y = y * (1 - w) + D[1][1] * w; } const r = { s, y, d: D[0][2] }; if (known.size < 400000) known.set(key, r); return r;
}
/* ── the ground ── */
const memo = new Map();
/** how high the ground is, without the kerb's step: the measured ground; on a street the street's own, a little lower at its gutters */
export function ground(E, N) {
  const k = Math.round(E * 20) * 100003 + Math.round(N * 20); let v = memo.get(k); if (v !== undefined) return v; const q = street(E, N), y = R.ground(E, N);
  if (q.s > 6) v = y; else { const r = q.y - 0.016 * Math.min(q.d, 5.5) + (q.s > 0 ? 0.02 * Math.min(q.s, 1.5) : 0); v = q.s < 1.6 ? r : r + (Math.max(y, r - 0.4) - r) * step(1.6, 6, q.s); } memo.set(k, v); return v;
}
export const KERB = 0.14, WALK = 1.45, GUTTER = 0.5;

/* ── the houses ── */
/** [which, how high its roof over its floor, its floor, built in, outline, the boxes its roof stands on] → objects by name */
export const HOUSES = LIST.map(([id, h, base, year, ring, boxes]) => ({ id, h, base, year, ring: Array.from({ length: ring.length / 2 }, (_, i) => [ring[2 * i], ring[2 * i + 1]]), boxes }));
export const HOUSE = Object.fromEntries(HOUSES.map(h => [h.id, h]));

/* ── where he stood ── */
export const EYE = 1.56;
const stand = (E, N, h, pitch) => [E, ground(E, N) + EYE + (street(E, N).s > 0 ? KERB : 0), -N, h, pitch];
export const VIEWS = {
  'dau-pho': { name: 'Đầu Avenue H', pose: stand(...at(1818.2, 11422.3), 92, 3) },
  'nha-tim': { name: 'Trước nhà đèn tím', pose: stand(...at(1851.6, 11424.6), 16, 6) },
  'nha-trang': { name: 'Nhà trắng', pose: stand(...at(1954.6, 11435.6), 158, 6) },
  'bi-ngo': { name: 'Cửa sổ bí ngô', pose: stand(...at(2008.8, 11444.6), 210.6, 0) },
  'bo-xuong': { name: 'Bãi cỏ bộ xương', pose: stand(...at(2015.8, 11452.4), 176, 0) },
  'cuoi-duong': { name: 'Khúc quanh, đèn đỏ', pose: stand(...at(1968.8, 11645.2), 296, 7) },
};
export const BOUNDS = { x0: -148, x1: 122, z0: -125, z1: 158 };
export const isIn = inside, nearTo = near, points = every;
