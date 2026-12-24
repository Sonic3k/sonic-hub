/* Where he may go round the lake above the city's own ground: over the bridge, up to the statue, under the pavilion, up into the palace. The numbers are
   those the shapes were built with (data/bo-ho/make: temple.py, big.py, fronts.py). y: 0 is the fifth floor at 32 Vạn Bảo, the street lies at G. */
import { SOLIDS } from './solids.js';

const G = -13.4, rad = d => d * Math.PI / 180;
/** a frame standing at (x, z), turned by d degrees as in kit.py: to the world and back */
const frame = (x, z, d) => { const c = Math.cos(rad(d)), s = Math.sin(rad(d)); return { out: (a, b) => [x + a * c + b * s, z - a * s + b * c], in: (X, Z) => [(X - x) * c - (Z - z) * s, (X - x) * s + (Z - z) * c] }; };
const ring = p => { const xs = p.map(q => q[0]), zs = p.map(q => q[1]); return { rings: [p.flat()], box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }; };
const box4 = (F, x0, z0, x1, z1) => ring([F.out(x0, z0), F.out(x1, z0), F.out(x1, z1), F.out(x0, z1)]);
const ramp = (v, a, b, y0, y1) => y0 + (y1 - y0) * Math.max(0, Math.min(1, (v - a) / (b - a)));

/* the bridge */
const P0 = [3505.6, -1343.2], P1 = [3458.2, -1323.3], LB = Math.hypot(P1[0] - P0[0], P1[1] - P0[1]), BR = frame(...P0, Math.atan2(-(P1[1] - P0[1]), P1[0] - P0[0]) * 180 / Math.PI);
const deck = s => 0.24 + 1.42 * Math.sin(Math.PI * Math.max(0, Math.min(1, s / LB))) ** 0.92;
/* the pavilion against the waves, the statue's steps, the bandstand */
const TB = frame(3461.2, -1287.7, 35.5), ST = frame(3804.6, -1091.8, Math.atan2(-0.962, 0.273) * 180 / Math.PI);
const PARTS = [
  { name: 'Cầu Thê Húc', area: box4(BR, -0.6, -1.36, LB + 0.6, 1.36), y: (x, z) => deck(BR.in(x, z)[0]) },
  { name: 'Đình Trấn Ba, đảo Ngọc', area: box4(TB, -5, -4.6, 5, 4.6), y: (x, z) => { const [a] = TB.in(x, z).map(Math.abs); return a > 4.55 ? 0.36 : 0.62; } },
  { name: 'Vườn hoa Lý Thái Tổ', area: box4(ST, -16.8, -8.8, 16.8, 25.4), from: '2004-10-07', y: (x, z) => { const b = ST.in(x, z)[1]; return b > 24 ? ramp(b, 25.4, 24.2, 0.145, 0.545) : b > 15.6 ? 0.545 : b > 13 ? ramp(b, 15.6, 13.4, 0.545, 1.345) : 1.345; } },
];
/* Cung Thiếu nhi: the gallery and the terrace of the second floor with two stairs up from the yard; under them the ground floor (fronts.py: palace) */
const CT = frame(3843.7, -1211.4, Math.atan2(-16.4, -47.7) * 180 / Math.PI), F2 = 3.83;
PARTS.push(
  { area: box4(CT, -9.4, -15.6, 50.6, 2.5), under: 0.14, y: () => F2 },
  { area: box4(CT, -7.5, 2.4, -5.1, 10.4), y: (x, z) => ramp(CT.in(x, z)[1], 10.2, 2.6, 0.14, F2) },
  { area: box4(CT, 29.8, 2.6, 40.2, 5.1), y: (x, z) => ramp(CT.in(x, z)[0], 30, 40, 0.14, F2) },
);
let day = null;
export const setDay = d => { day = d; };
const there = p => !p.from || !day || day >= p.from;
const inBox = (b, x, z) => x >= b[0] && x <= b[2] && z >= b[1] && z <= b[3];
function inRing(r, x, z) { let c = false; for (let i = 0, j = r.length - 2; i < r.length; j = i, i += 2) if ((r[i + 1] > z) !== (r[j + 1] > z) && x < (r[j] - r[i]) * (z - r[i + 1]) / (r[j + 1] - r[i + 1]) + r[i]) c = !c; return c; }
/** what the part of it is called where he stands */
export const nameAt = (x, z) => { const p = PARTS.find(p => there(p) && inBox(p.area.box, x, z) && inRing(p.area.rings[0], x, z)); return p ? p.name || 'Cung Thiếu nhi' : 'Hồ Gươm'; };
export const WALK = {
  area: [[3506.2, -1343.6, 3507.2, -1342.6], ...PARTS.map(p => p.area)], speed: 1.6, tapRange: 26,
  /** the highest floor there that somebody whose feet are at `feet` could step onto (a floor over another: `under`) */
  floor(x, z, feet = 0) {
    let best = null; const up = feet - G + 0.5, take = y => { if (y <= up && (best === null || y > best)) best = y; };
    for (const p of PARTS) if (there(p) && inBox(p.area.box, x, z) && inRing(p.area.rings[0], x, z)) { take(p.y(x, z)); if (p.under != null) take(p.under); }
    return G + (best === null ? 0.15 : best);
  },
};
/** the boxes one thing puts in his way; from, to: the days they stood, where they did not always */
export const solidsOf = id => (SOLIDS[id] || []).map(([x0, y0, z0, x1, y1, z1, from, to]) => ({ x0, y0, z0, x1, y1, z1, from: from || null, to: to || null }));
