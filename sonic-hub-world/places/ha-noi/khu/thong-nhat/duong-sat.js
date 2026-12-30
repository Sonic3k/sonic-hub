/* The line to the south along Lê Duẩn: one track on its bed of stones beside the roadway, a low wall and a crash rail between them, houses close on the other side; at the crossings red and white gates on wheels that a keeper
   pushes across, leaf by leaf, his yellow hut, a pair of red lamps (street pictures of January and February 2017). A train goes by every few minutes; whoever drives waits before the gates. What is guessed: that wall and rail stood there before 2006. */
import { lower, overs, rails, running, SEAM, way } from '../tau.js';
import { WORKS } from './kim-lien.js';
const along = (l, f) => { for (let i = 0; i + 3 < l.length; i += 2) { const dx = l[i + 2] - l[i], dz = l[i + 3] - l[i + 1], w = Math.hypot(dx, dz); if (w > 0.05) f(l[i], l[i + 1], dx, dz, w); } };
/** (von: where the station's track ends, on the far side of the street at which this one begins) */
export const track = (S, D, when) => rails(S, [[...(D.lines.von || []), ...D.lines.sat]], 'the line to the south', overs(D, when));
export function wall(S, D, when) {
  const p = S.pile(); for (const l of D.lines.go) { let rest = 0; along(l, (x, z, dx, dz, w) => { p.at(x, z, dx, dz); p.wear('washed', '#bdb6a8').box(0, 0, -0.13, w, 0.46, 0.13, 'u'); if (when >= 2006) { p.wear('steel', '#b4babd').box(0, 0.66, -0.05, w, 0.78, 0.07, '').box(0, 0.80, -0.05, w, 0.93, 0.07, ''); for (let a = rest; a < w; a += 4) p.wear('steel', '#9aa1a4').box(a - 0.06, 0.4, -0.08, a + 0.06, 0.95, 0.04, 'u'); rest = (rest - w) % 4; if (rest < 0) rest += 4; } }); }
  return S.mesh(p, 'the wall by the line');
}
/** the crossings: { x, z, dx, dz: their middle, the way along the track, gates, hut, lamps }, by the roadways as they lie (data/khu/refresh.py: crossings) */
export const keepers = D => D.lines.ngang;
/** the keepers' huts, the posts with their lamps */
export function huts(S, D) {
  const p = S.pile(); for (const q of keepers(D)) {
    if (q.hut) { p.at(q.hut[0], q.hut[1], -q.dx, -q.dz).wear('plaster', '#e2c272').wall(-1.6, 0, 1.6, 2.7, 1.3, [[-0.95, 0.95, 0.95, 2.1, 0]], 0.1).wear('window', '#ffffff', { glow: 0.4 }).face(-0.95, 0.95, 0.95, 2.1, 1.2).wear('plaster', '#e2c272').box(-1.6, 0, -1.3, 1.6, 2.7, 1.3, 'uf').wear('clay', '#d9a08c').hip(-1.6, -1.3, 1.6, 1.3, 2.7, 3.5, 0.4); }
    for (const l of q.lamps) { if (!l) continue; p.at(l[0], l[1], q.dx, q.dz); for (let k = 0; k < 6; k++) p.wear('steel', k % 2 ? '#e8e4d8' : '#b8322a').turn(0, 0, [[0.06, k * 0.45], [0.06, (k + 1) * 0.45]], 7); p.wear('steel', '#26282a').box(-0.42, 2.35, -0.06, 0.42, 2.65, 0.06, '').wear('plain', '#ffffff').sign('chuy', -0.55, 1.85, 0.08, 1.1, 0, true).sign('dungtau', -0.45, 2.75, 0.08, 0.9, 0, true); }
  }
  return S.mesh(p, 'the keepers\' huts');
}
function leaf(S, l) { const p = S.pile().at(0, 0, 1, 0, 13.4), n = Math.max(4, Math.round(l / 0.7)); for (const b of [0.16, 0.62, 1.1]) for (let i = 0; i < n; i++) p.wear('steel', i % 2 ? '#efece2' : '#c22f26').box(i * l / n, b, -0.03, (i + 1) * l / n, b + 0.07, 0.03, 'lr'); for (let a = 0; a <= l; a += 0.35) p.wear('steel', '#e6e2d6').box(a - 0.012, 0.16, -0.012, a + 0.012, 1.16, 0.012, 'ut'); p.wear('steel', '#2c2c2c'); for (const a of [0.5, l / 2, l - 0.5]) p.box(a - 0.1, 0, -0.05, a + 0.1, 0.16, 0.05, 'u'); return p; }
/* A gate: leaves of three metres on wheels. Shut, they stand side by side from kerb to kerb; open, they are pushed together on either side, one behind the other, off the roadway. */
const LEAF = 3, ASIDE = 0.35;
const shutBy = (q, when) => (q.wide && when < WORKS ? q.wide : q.gates), leaves = (q, when) => shutBy(q, when).flatMap(g => g.flatMap(([o, a, b]) => { const m = (a + b) / 2, h = (b - a) / 2 + ASIDE, n = Math.ceil(h / LEAF), L = []; for (const s of [-1, 1]) for (let k = 0; k < n; k++) L.push({ o: o + Math.sign(o) * 0.13 * k, shut: m + s * (k + 0.5) * h / n - LEAF / 2, open: s > 0 ? b + ASIDE : a - ASIDE - LEAF }); return L; }));
/** gates and trains together: { group, tick, setHour }; o.C.bars: where, whether shut (engine/city/traffic.js looks there) */
export function line(o) {
  const { S, D, C, when } = o, K = keepers(D), W = way(D.lines.sat), V = D.lines.von, back = V ? Math.hypot(V[0] - D.lines.sat[0], V[1] - D.lines.sat[1]) : 0, deep = lower(overs(D, when).get(0)), T = running(S, C, when, { id: 'thong-nhat', line: D.lines.sat, to: c => W.L - c, from: s => W.L - s, mine: c => c < SEAM, low: s => deep(s + back) }), G0 = -13.4, sets = K.map(q => ({ q, L: leaves(q, when), k: 0, s: 0, stale: 0 })), N = sets.reduce((n, e) => n + e.L.length, 0), all = S.mover(leaf(S, LEAF), N), g = S.group([T.group, all]);
  for (const e of sets) { let b = 0, bd = 1e9; for (let s = 0; s < W.L; s += 3) { const [x, z] = W.at(s), d = Math.hypot(x - e.q.x, z - e.q.z); if (d < bd) { bd = d; b = s; } } e.s = W.L - b; } const red = S.mover(S.pile().at(0, 0, 1, 0, 13.4).wear('plain', '#ff3a22', { glow: 1 }).box(-0.12, 2.4, -0.09, 0.12, 2.6, 0.09, ''), K.length * 2); g.add(red);
  const bars = C.bars = K.flatMap((q, i) => shutBy(q, when).map(g => { const a = Math.min(...g.map(v => v[1])), b = Math.max(...g.map(v => v[2])), m = (a + b) / 2; return { i, x: q.x + q.dx * m, z: q.z + q.dz * m, dx: q.dx, dz: q.dz, r: (b - a) / 2 + 1, shut: false }; })); let clock = 0;
  return { group: g, train: T, setHour(h) { T.setHour(h); }, tick(dt, now, cam) {
    T.tick(dt, now, cam); clock += dt; const h = T.head; let n = 0, j = 0; sets.forEach((e, i) => { const want = h !== null && (h - e.s) * T.dir > -150 && (h - e.s) * T.dir < T.len + 6; for (const b of bars) if (b.i === i) b.shut = want; e.k = Math.max(0, Math.min(1, e.k + (want ? dt / 5 : -dt / 6))); const { q } = e, t = e.k * e.k * (3 - 2 * e.k), lit = e.stale <= 0;
      for (const l of e.L) { const a = l.open + (l.shut - l.open) * t, x = q.x + q.dx * a - q.dz * l.o, z = q.z + q.dz * a + q.dx * l.o; all.userData.set(j, x, G0 + 0.02, z, Math.atan2(q.dz, q.dx)); if (lit) all.userData.light(j, S.lightAt(x + q.dx * LEAF / 2, z + q.dz * LEAF / 2)); j++; } e.stale = lit ? 2 : e.stale - dt;
      if (want) q.lamps.forEach((l, k) => { if (l && (clock * 1.4 + k * 0.5) % 1 < 0.5) red.userData.set(n++, l[0], G0, l[1], Math.atan2(q.dz, q.dx)); }); }); all.userData.show(N); red.userData.show(n);
  } };
}
