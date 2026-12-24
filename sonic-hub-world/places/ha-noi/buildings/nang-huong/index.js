/* Lane 583 Nguyễn Trãi, the compound of Nàng Hương behind it with its two towers, and the elevated railway over the street: walked from the shops at the lane's mouth
   through the gate to the lifts of tower CT1, where his family's flat is (places/nang-huong).

   What it rests on. Tower CT1's front, the court's kerbs, islands, palms, steps, the gate and the pale green house beside it: street pictures of 2/2017 and 6/2019, ten of
   them from one drive, their crossings good to a few centimetres. The mouth — the sign across it, the optician's on one corner, the yellow house with its round balcony on the other,
   the post with its nest of wires, the tea seller — street pictures of 27/10/2014. The end of CT1 toward the lane: the same, and the flat's own plan. None of these pictures is
   kept here. The houses along the lane between its two ends nobody photographed: they are drawn in the manner of those that show at either end. A shop's board says what it sells, not whose it is.

   Shapes and light were made beforehand (places/nang-huong/data/make: ngo.py, ngsan.py, ngct.py, ngtau.py). What changes with the year: the towers were cream and pink until
   2017 and white by 2019; the railway's piers stood by July 2014, its girders by that October; across the street stood a row of old trees until the first weeks of 2015 (row.js). */
import { RING, WALK, PAVED, EYES } from './ground.js';
import { strip, TREES, FELLED } from './row.js';
const G0 = -13.4, FC = [536.37, 5890.80], RY = -28.536 * Math.PI / 180, C = Math.cos(RY), S = Math.sin(RY), F1 = 1.05;
/** the region's metres → the compound's: a along the tower, o out from its front */
const own = (x, z) => { const u = x - FC[0], v = z - FC[1]; return [u * C - v * S, u * S + v * C]; };
const within = (r, x, z) => { let c = false; for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) { const zi = r[2 * i + 1], zj = r[2 * j + 1]; if ((zi > z) !== (zj > z) && x < r[2 * i] + (z - zi) / (zj - zi) * (r[2 * j] - r[2 * i])) c = !c; } return c; };
/** the three flights before CT1's doors: [from, to along the tower, how far out the lowest step lies] */
const FLIGHTS = [[-18.55, -13.2, 2.05], [-4.7, 4.5, 3.05], [10.9, 17.4, 1.95]];
function floor(x, z) {
  const [a, o] = own(x, z); if (o < 0.02 && o > -9 && a > -18.7 && a < 18.7) return G0 + F1;
  for (const [p, q, out] of FLIGHTS) if (a > p && a < q && o < out) { const i = Math.min(5, Math.floor((out - o) / 0.30)); const k = Math.min(i, Math.floor(Math.min(a - p, q - a) / 0.16)); return G0 + F1 * (k + 1) / 6; }
  for (const r of PAVED) if (within(r, a, o)) return G0 + 0.15;
  return G0 + 0.03;
}
/** how far the eye opens on this ground: what was written down at spots all over it (toward the region's four winds), those nearest him counting most */
function eye(p, d, eyes) {
  if (p.y > G0 + 5) return null; let near = 1e9, S0 = 0; const s = [0, 0, 0, 0];
  for (const [id, [x, z]] of Object.entries(EYES)) { const e = eyes[id]; if (!e) continue; const r2 = (p.x - x) ** 2 + (p.z - z) ** 2, w = 1 / (r2 + 6) ** 2; near = Math.min(near, r2); S0 += w; for (let i = 0; i < 4; i++) s[i] += w * Math.log(e[i]); }
  if (near > 260 || !S0) return null; const n = Math.hypot(d.x, d.z) || 1, x = d.x / n, z = d.z / n, w = [Math.max(0, -z) ** 2, Math.max(0, x) ** 2, Math.max(0, z) ** 2, Math.max(0, -x) ** 2]; return Math.exp(w.reduce((a, v, i) => a + v * s[i] / S0, 0));
}
/** the street's near roadway as the pavement at the mouth leaves it: the map draws it so wide that whoever rides at its edge went through the shops. along: from the lane's mouth to the north-east; into: from the kerb's line toward the houses */
const O = [461.5, 5840], U = [0.431, -0.902], N = [0.902, 0.431], EASE = [[46, 0], [30, -2.75], [-24, -2.75], [-60, -1.6], [-110, -1.6], [-140, 0]];
/** how far over the far roadway's traffic drives, so far along the street: beyond the strip of trees (row.js) the map's one road is another, that along the shops, and what drives through keeps to this side of it */
const OVER = s => { const t = Math.max(0, Math.min(1, (400 - Math.abs(s)) / 140)); return 4.6 * t * t * (3 - 2 * t); };
function ways([kind, half, name, p], T) {
  const x0 = T.i * 200, z0 = T.j * 200, at = i => { const x = p[i] + x0 - O[0], z = p[i + 1] + z0 - O[1]; return [x * U[0] + z * U[1], x * N[0] + z * N[1]]; }, put = (s, l) => [O[0] + U[0] * s + N[0] * l - x0, O[1] + U[1] * s + N[1] * l - z0], n = p.length, a = at(0), b = at(n - 2), over = ([s, l]) => (Math.abs(l + 31) < 3 ? OVER(s) : 0), rim = v => Math.abs(v) < 0.06 || Math.abs(v - 200) < 0.06;
  /* a spot of that roadway moved over: one on the edge of a square stays on the edge, where the next square's piece finds it */
  const moved = i => { const q = at(i), d = over(q); return !d ? [p[i], p[i + 1]] : rim(p[i + 1]) ? [p[i] + d / N[0], p[i + 1]] : rim(p[i]) ? [p[i], p[i + 1] + d / N[1]] : put(q[0], q[1] + d); };
  if (kind & 4 && Math.abs(half - 8.8) < 0.05 && (over(a) || over(b))) {
    const out = moved(0); for (let i = 2; i < n; i += 2) { const [s, l] = at(i - 2), [t, m] = at(i), k = Math.ceil(Math.abs(t - s) / 45); for (let e = 1; e < k; e++) { const r = s + (t - s) * e / k; out.push(...put(r, l + (m - l) * e / k + OVER(r))); } out.push(...moved(i)); }
    return [kind, 4.2, name, out];
  }
  if (!(kind & 4) && (over(a) || over(b))) return [kind, half, name, [...moved(0), ...p.slice(2, n - 2), ...moved(n - 2)]];          // what joins it
  if (name !== 'Đường Nguyễn Trãi' || !(kind & 4)) return null;
  if (p.length !== 4) return null;
  if (Math.abs(a[1]) > 2 || Math.abs(b[1]) > 2 || Math.min(a[0], b[0]) > -20 || Math.max(a[0], b[0]) < 20) return null;
  const lo = Math.min(a[0], b[0]), hi = Math.max(a[0], b[0]), mid = EASE.filter(([s]) => s > lo + 4 && s < hi - 4).map(([s, d]) => { const l = a[1] + (b[1] - a[1]) * (s - a[0]) / (b[0] - a[0]) + d; return [O[0] + U[0] * s + N[0] * l - x0, O[1] + U[1] * s + N[1] * l - z0]; }); if (a[0] < b[0]) mid.reverse();
  return [kind, 4.1, name, [p[0], p[1], ...mid.flat(), p[2], p[3]]];
}
/** the towers' paints before and after they were done over */
const PAINT = { ctcream: ['#f3efe8', '#f3f3f1'], ctpink: ['#e6c4ab', '#f1f1ef'], ctpale: ['#efdccf', '#efe6c8'] };

export default {
  id: 'nang-huong', name: 'Khu Nàng Hương, ngõ 583 Nguyễn Trãi', at: [515, 5880], reach: 380, ring: RING, bare: true,
  glow: ['nh-ngo', 'nh-san', 'nh-toa', 'nh-tau'], cells: 26, walk: { area: WALK, floor }, eye, ways,
  /** the railway over the street, first its piers, then what lies on them; and the old trees across the street with the strip they stood on, until they were felled */
  setWhen(d, o, C) {
    o.traverse(m => { if (m.isMesh && /^nh-tau/.test(m.name)) m.visible = d >= (m.material.name === 'girder' ? '2014-10' : '2014'); });
    const old = d < FELLED; if (o.userData.old === old || !C) return; o.userData.old = old; C.plant('nang-huong: the row', old ? TREES : null); const was = o.getObjectByName('strip'); if (was) { was.removeFromParent(); was.geometry.dispose(); }
    if (old) { const m = strip(); C.dress(m).then(() => { if (o.userData.old) o.add(m); else m.geometry.dispose(); }); }
  },
  away(C) { C.plant('nang-huong: the row', null); },
  setYear(y, o) {
    o.traverse(m => {
      if (!m.isMesh) return; const id = m.material.name; if (PAINT[id]) m.material.color.set(PAINT[id][y >= 2018 ? 1 : 0]);
    });
  },
};
