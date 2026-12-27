/* The ground of the two streets: roadway, gutters, kerbs, walks and lawns, cut out of one net along how far each spot lies from the kerb (plan.js `street`), so that every corner is round and every edge clean; the drives, the paths and the lanes behind the
   houses laid into it. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { fbm } from '../../engine/coast.js';
import { near } from '../../engine/laid.js';
import { street, ground, raw, KERB, WALK, GUTTER, LANES, AREA } from './plan.js';
import { DRIVES, PATHS } from './lots.js';

const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), step = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
const grit = (seed, base, specks, n, size, k, more) => canvasTex(size, size, (g, w, h) => { const G = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < 46; i++) { g.globalAlpha = 0.07; g.fillStyle = specks[i % specks.length]; g.beginPath(); g.ellipse(G() * w, G() * h, 20 + G() * 80, 12 + G() * 44, G() * 3, 0, 7); g.fill(); } g.globalAlpha = 0.5; for (let i = 0; i < n; i++) { g.fillStyle = specks[i % specks.length]; const s = 0.6 + G() * k; g.fillRect(G() * w, G() * h, s, s); } g.globalAlpha = 1; more && more(g, w, h, G); });
export const TEX = {
  asphalt: () => grit(11, '#5d5b58', ['#33322f', '#83807b', '#4a4845', '#716e69'], 26000, 512, 1.7, (g, w, h, G) => { g.strokeStyle = 'rgba(30,29,27,0.5)'; for (let i = 0; i < 5; i++) { g.lineWidth = 1 + G() * 1.2; g.beginPath(); let x = G() * w, y = G() * h; g.moveTo(x, y); for (let k = 0; k < 14; k++) { x += (G() - 0.5) * 40; y += 10 + G() * 18; g.lineTo(x, y); } g.stroke(); } }),
  concrete: () => grit(12, '#aaa59a', ['#8b867b', '#c1bcb1', '#979287'], 12000, 512, 1.6, (g, w, h) => { g.strokeStyle = 'rgba(70,66,60,0.75)'; g.lineWidth = 3; g.strokeRect(0, 0, w, h); }),
  brick: () => canvasTex(512, 512, (g, w, h) => { const G = rng(5), a = 64, b = 32; g.fillStyle = '#5b5048'; g.fillRect(0, 0, w, h); for (let j = 0; j < h / b; j++) for (let i = -1; i < w / a; i++) { const v = 120 + G() * 50, x = i * a + (j % 2) * a / 2; g.fillStyle = `rgb(${v * 0.98 | 0},${v * 0.80 | 0},${v * 0.68 | 0})`; g.fillRect(x + 2, j * b + 2, a - 4, b - 4); } }),
  lawn: () => canvasTex(512, 512, (g, w, h) => { const G = rng(31); g.fillStyle = '#6c6c62'; g.fillRect(0, 0, w, h); for (let k = 0; k < 4; k++) for (let i = 0; i < 5200; i++) { const x = G() * w, y = G() * h, a = G() * 6.283, l = 5 + 12 * G(), v = 60 + 44 * k + 52 * G() | 0; g.strokeStyle = `rgb(${v * 0.94 | 0},${v},${v * 0.80 | 0})`; g.lineWidth = 0.9 + 1.1 * G(); for (const [dx, dy] of [[0, 0], [x < 20 ? w : x > w - 20 ? -w : 0, y < 20 ? h : y > h - 20 ? -h : 0]]) { g.beginPath(); g.moveTo(x + dx, y + dy); g.lineTo(x + dx + Math.cos(a) * l, y + dy + Math.sin(a) * l); g.stroke(); } } }),
};
/** the drives and lanes: how far outside the nearest one's edge a spot lies */
const strips = [...DRIVES.map(d => ({ w: d.w, L: d.line, k: d.brick || 'drive' })), ...LANES.map(([w, L]) => ({ w, L, k: 'drive' })), ...PATHS.map(p => ({ w: p.w, L: p.line, k: p.brick || 'drive', path: true }))].map(s => { const e = s.L.map(p => p[0]), n = s.L.map(p => p[1]), m = s.w / 2 + 2; return { ...s, box: [Math.min(...e) - m, Math.max(...e) + m, Math.min(...n) - m, Math.max(...n) + m] }; });
export function laid(E, N, paths = true) { let b = 9, k = null; for (const s of strips) { if (s.path && !paths) continue; if (E < s.box[0] || E > s.box[1] || N < s.box[2] || N > s.box[3]) continue; const d = near(s.L, E, N) - s.w / 2; if (d < b) { b = d; k = s.k; } } return [b, k]; }
/** the ground as it is walked on: over the roadway the walks and lawns stand a kerb's height higher, and come down to it where a drive crosses */
export const kerbAt = (E, N, s) => (s <= 0 ? 0 : KERB * (s > 2.4 ? 1 : 1 - (1 - step(0.0, 0.9, laid(E, N, false)[0])) * (1 - step(0.5, 2.2, s))));
export const floorAt = (E, N) => { const s = street(E, N).s; return ground(E, N) + kerbAt(E, N, s); };

export function buildLand(S, day) {
  const G = [0.080, 0.140, 0.042], c = 0.75, bands = [[-1e9, -GUTTER, 'asphalt'], [-GUTTER, 0, 'gutter'], [0, WALK, 'walk'], [WALK, 1e9, 'lawn']];
  /** a many-sided piece cut by a field at a value: the side where the field is over it (sg 1) or under it (−1); a corner: [E, N, field, field 2] */
  const cut = (P, f, at, sg) => { const o = []; for (let i = 0; i < P.length; i++) { const a = P[i], b = P[(i + 1) % P.length], u = sg * (a[f] - at), v = sg * (b[f] - at); if (u >= 0) o.push(a); if ((u > 0 && v < 0) || (u < 0 && v > 0)) { const t = u / (u - v); o.push(a.map((q, k) => q + (b[k] - q) * t)); } } return o; };
  const nor = (E, N) => { const e = 0.5, x = ground(E - e, N) - ground(E + e, N), z = ground(E, N + e) - ground(E, N - e), l = Math.hypot(x, 1, z); return [x / l, 1 / l, z / l]; }, U = { asphalt: 3.2, gutter: 1.52, walk: 1.52, lawn: 1.5, drive: 1.6, brick: 1.25, cobble: 1.7 };
  const lay = (k, P, s) => { if (P.length < 3) return; const soup = S[k === 'gutter' || k === 'walk' || k === 'drive' ? 'concrete' : k === 'cobble' ? 'brick' : k], u = U[k], b = soup.p.length / 3; for (const [E, N] of P) { const q = street(E, N).s, h = ground(E, N) + (k === 'asphalt' || k === 'gutter' ? 0 : kerbAt(E, N, Math.max(q, 0.01))), t = fbm(E * 0.07 + 5, N * 0.07), v = k === 'lawn' ? G.map((x, i) => x * (0.72 + 0.7 * t) * (i === 0 ? 0.9 + 0.5 * fbm(E * 0.2, N * 0.2 + 30) : 1) * 2.4) : k === 'gutter' ? [0.62, 0.61, 0.58] : k === 'walk' ? [0.72, 0.70, 0.66] : k === 'drive' ? [0.66, 0.64, 0.60] : k === 'cobble' ? [0.62, 0.70, 0.74].map(v => v * (0.85 + 0.35 * t)) : [0.72 + 0.4 * t, 0.72 + 0.4 * t, 0.72 + 0.4 * t]; soup.v([E, h, -N], nor(E, N), [E / u, N / u], v); } for (let i = 1; i + 1 < P.length; i++) soup.i.push(b, b + i, b + i + 1); };
  const cells = (e0, e1, n0, n1, c, fine) => { for (let N = n0; N < n1 - 1e-6; N += c) for (let E = e0; E < e1 - 1e-6; E += c) { const m = street(E + c / 2, N + c / 2).s, isNear = m < 15; if (isNear !== fine) continue;
    const q = [[E, N], [E + c, N], [E + c, N + c], [E, N + c]].map(p => { const g = laid(...p); return [...p, street(...p).s, g[0], g[1]]; }), kind = q.map(p => p[4]).find(k => k) || 'drive', Q = q.map(p => p.slice(0, 4));
    for (const [a, b, k] of bands) { if (Q.every(p => p[2] < a) || Q.every(p => p[2] > b)) continue; let P = a > -1e8 ? cut(Q, 2, a, 1) : Q; if (b < 1e8) P = cut(P, 2, b, -1); if (P.length < 3) continue;
      if (k === 'lawn' && P.some(p => p[3] < 0)) { lay(kind, cut(P, 3, 0, -1)); lay('lawn', cut(P, 3, 0, 1)); } else lay(k, P); }
    /* the kerb's face */
    if (Q.some(p => p[2] < 0) && Q.some(p => p[2] > 0)) { const X = []; for (let i = 0; i < 4; i++) { const a = Q[i], b = Q[(i + 1) % 4]; if ((a[2] < 0) !== (b[2] < 0)) { const t = a[2] / (a[2] - b[2]); X.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } } if (X.length === 2) { let [a, b] = X; const g = (e, n) => street(e, n).s, mx = (a[0] + b[0]) / 2, mn = (a[1] + b[1]) / 2, ge = g(mx + 0.2, mn) - g(mx - 0.2, mn), gn = g(mx, mn + 0.2) - g(mx, mn - 0.2), l = Math.hypot(ge, gn) || 1, n = [-ge / l, 0, gn / l]; if ((b[0] - a[0]) * -gn + (b[1] - a[1]) * ge > 0) [a, b] = [b, a]; const y = p => ground(...p), k = p => kerbAt(p[0], p[1], 0.02); S.concrete.quad([a[0], y(a) - 0.02, -a[1]], [b[0], y(b) - 0.02, -b[1]], [b[0], y(b) + k(b), -b[1]], [a[0], y(a) + k(a), -a[1]], { n, col: [0.66, 0.65, 0.62], us: 1.52 }); } }
  } };
  const e0 = -150, n0 = -168; cells(e0, e0 + 3 * 90, n0, n0 + 3 * 111, c, true); cells(e0, e0 + 3 * 90, n0, n0 + 3 * 111, 3, false);
  /* beyond what is laid, the same height run on into the dark */
  const e1 = e0 + 270, n1 = n0 + 333, rim = []; for (let E = e0; E < e1; E += 9) rim.push([E, n0]); for (let N = n0; N < n1; N += 9) rim.push([e1, N]); for (let E = e1; E > e0; E -= 9) rim.push([E, n1]); for (let N = n1; N > n0; N -= 9) rim.push([e0, N]);
  const F = S['far ground'], mid = [(e0 + e1) / 2, (n0 + n1) / 2], at = (p, k) => [mid[0] + (p[0] - mid[0]) * k, ground(...p) - 0.02 * (k > 1 ? 1 : 0), -(mid[1] + (p[1] - mid[1]) * k)]; rim.forEach((p, i) => { const q = rim[(i + 1) % rim.length]; F.quad(at(p, 1), at(p, 4.6), at(q, 4.6), at(q, 1), { n: [0, 1, 0], col: [0.030, 0.036, 0.022], cell: 999 }); });
}
