/* The line to the south along Lê Duẩn: one track on its bed of stones beside the roadway, a low wall and a crash rail between them, houses close on the other side; at the crossings red and white gates on wheels that a keeper
   pushes across, his yellow hut, a pair of red lamps (street pictures of January and February 2017). A train goes by every few minutes; whoever drives waits before the gates. What is guessed: that wall and rail stood there before 2006. */
import { rails, running, SEAM, way } from '../tau.js';
const along = (l, f) => { for (let i = 0; i + 3 < l.length; i += 2) { const dx = l[i + 2] - l[i], dz = l[i + 3] - l[i + 1], w = Math.hypot(dx, dz); if (w > 0.05) f(l[i], l[i + 1], dx, dz, w); } };
export const track = (S, D) => rails(S, [D.lines.sat], 'the line to the south');
export function wall(S, D, when) {
  const p = S.pile(); for (const l of D.lines.go) { let rest = 0; along(l, (x, z, dx, dz, w) => { p.at(x, z, dx, dz); p.wear('washed', '#bdb6a8').box(0, 0, -0.13, w, 0.46, 0.13, 'u'); if (when >= 2006) { p.wear('steel', '#b4babd').box(0, 0.66, -0.05, w, 0.78, 0.07, '').box(0, 0.80, -0.05, w, 0.93, 0.07, ''); for (let a = rest; a < w; a += 4) p.wear('steel', '#9aa1a4').box(a - 0.06, 0.4, -0.08, a + 0.06, 0.95, 0.04, 'u'); rest = (rest - w) % 4; if (rest < 0) rest += 4; } }); }
  return S.mesh(p, 'the wall by the line');
}
const spot = (D, i) => { const [x, z, r] = D.lines.chan[i], l = D.lines.sat; let b = null, bd = 1e9; for (let k = 0; k + 3 < l.length; k += 2) { const ax = l[k], az = l[k + 1], dx = l[k + 2] - ax, dz = l[k + 3] - az, w = Math.hypot(dx, dz) || 1, t = Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / (w * w))), d = Math.hypot(ax + dx * t - x, az + dz * t - z); if (d < bd) { bd = d; b = [dx / w, dz / w]; } } return { x, z, r, dx: b[0], dz: b[1] }; };
export const keepers = D => D.lines.chan.map((_, i) => spot(D, i));
/** the keepers' huts, the posts with their lamps */
export function huts(S, D) {
  const p = S.pile(); for (const [i, q] of keepers(D).entries()) {
    const s = i === 0 || i > 2 ? 1 : -1; p.at(q.x + q.dx * s * (q.r + 3.2) - q.dz * 5.2, q.z + q.dz * s * (q.r + 3.2) + q.dx * 5.2, -q.dx, -q.dz); if (i !== 4) { p.wear('plaster', '#e2c272').wall(-1.6, 0, 1.6, 2.7, 1.3, [[-0.95, 0.95, 0.95, 2.1, 0]], 0.1).wear('window', '#ffffff', { glow: 0.4 }).face(-0.95, 0.95, 0.95, 2.1, 1.2).wear('plaster', '#e2c272').box(-1.6, 0, -1.3, 1.6, 2.7, 1.3, 'uf').wear('clay', '#d9a08c').hip(-1.6, -1.3, 1.6, 1.3, 2.7, 3.5, 0.4); }
    for (const [a, d] of [[-1, 1], [1, -1]]) { const x = q.x + q.dx * a * (q.r + 0.8) - q.dz * d * 3.6, z = q.z + q.dz * a * (q.r + 0.8) + q.dx * d * 3.6; p.at(x, z, q.dx, q.dz); for (let k = 0; k < 6; k++) p.wear('steel', k % 2 ? '#e8e4d8' : '#b8322a').turn(0, 0, [[0.06, k * 0.45], [0.06, (k + 1) * 0.45]], 7); p.wear('steel', '#26282a').box(-0.42, 2.35, -0.06, 0.42, 2.65, 0.06, '').wear('plain', '#ffffff').sign('chuy', -0.55, 1.85, 0.08, 1.1, 0, true).sign('dungtau', -0.45, 2.75, 0.08, 0.9, 0, true); }
  }
  return S.mesh(p, 'the keepers\' huts');
}
function leaf(S, l) { const p = S.pile().at(0, 0, 1, 0, 13.4), n = Math.max(4, Math.round(l / 0.7)); for (const b of [0.16, 0.62, 1.1]) for (let i = 0; i < n; i++) p.wear('steel', i % 2 ? '#efece2' : '#c22f26').box(i * l / n, b, -0.03, (i + 1) * l / n, b + 0.07, 0.03, 'lr'); for (let a = 0; a <= l; a += 0.35) p.wear('steel', '#e6e2d6').box(a - 0.012, 0.16, -0.012, a + 0.012, 1.16, 0.012, 'ut'); p.wear('steel', '#2c2c2c'); for (const a of [0.5, l / 2, l - 0.5]) p.box(a - 0.1, 0, -0.05, a + 0.1, 0.16, 0.05, 'u'); return p; }
/** gates and trains together: { group, tick, setHour }; o.C.bars: where, whether shut (engine/city/traffic.js looks there) */
export function line(o) {
  const { S, D, C, when } = o, K = keepers(D), W = way(D.lines.sat), T = running(S, C, when, { id: 'thong-nhat', line: D.lines.sat, to: c => W.L - c, from: s => W.L - s, mine: c => c < SEAM }), G0 = -13.4, sets = K.map(q => ({ q, m: S.mover(leaf(S, 2 * q.r + 1), 2), k: 0, s: 0 })), g = S.group([T.group, ...sets.map(e => e.m)]);
  for (const e of sets) { let b = 0, bd = 1e9; for (let s = 0; s < W.L; s += 3) { const [x, z] = W.at(s), d = Math.hypot(x - e.q.x, z - e.q.z); if (d < bd) { bd = d; b = s; } } e.s = W.L - b; e.stale = 0; } const red = S.mover(S.pile().at(0, 0, 1, 0, 13.4).wear('plain', '#ff3a22', { glow: 1 }).box(-0.12, 2.4, -0.09, 0.12, 2.6, 0.09, ''), K.length * 2); g.add(red);
  const bars = C.bars = K.map(q => ({ x: q.x, z: q.z, dx: q.dx, dz: q.dz, r: q.r + 1.5, shut: false })); let clock = 0;
  return { group: g, train: T, setHour(h) { T.setHour(h); }, tick(dt, now, cam) {
    T.tick(dt, now, cam); clock += dt; const h = T.head; let n = 0; sets.forEach((e, i) => { const want = h !== null && (h - e.s) * T.dir > -150 && (h - e.s) * T.dir < T.len + 6; bars[i].shut = want; e.k = Math.max(0, Math.min(1, e.k + (want ? dt / 5 : -dt / 6))); const { q } = e, l = 2 * q.r + 1, off = (1 - e.k * e.k * (3 - 2 * e.k)) * (l + 0.6);
      for (const [j, d] of [[0, 2.7], [1, -2.7]]) { const sg = j ? 1 : -1, a0 = -q.r - 0.5 + sg * off; e.m.userData.set(j, q.x + q.dx * a0 - q.dz * d, G0 + 0.02, q.z + q.dz * a0 + q.dx * d, Math.atan2(q.dz, q.dx)); if (e.stale <= 0) e.m.userData.light(j, S.lightAt(q.x - q.dz * d, q.z + q.dx * d)); if (want && (clock * 1.4 + j * 0.5) % 1 < 0.5) red.userData.set(n++, q.x + q.dx * sg * (q.r + 0.8) - q.dz * d * 1.333, G0, q.z + q.dz * sg * (q.r + 0.8) + q.dx * d * 1.333, Math.atan2(q.dz, q.dx)); } e.stale = e.stale <= 0 ? 2 : e.stale - dt; e.m.userData.show(2); }); red.userData.show(n);
  } };
}
