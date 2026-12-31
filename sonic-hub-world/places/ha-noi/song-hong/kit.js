/* What a bridge is put together from, on the heap of engine/city/stuff.js: strips of roadway in the air, parapets, railings, columns, bars of steel. All in the region's metres, x and z; heights over his home's ground, as the
   ground's are (data/city/README.md: "How high the ground lies"). */
import * as THREE from 'three';
import { filesOf } from '../../../engine/glow.js';
import { stuff } from '../../../engine/city/stuff.js';
import { land } from '../../../engine/city/relief.js';

export const sheet = C => stuff(C, filesOf('ha-noi') + 'khu/');
export const ground = (x, z, side = 0) => land.rise(x, z, side);
/** what is reckoned from the ground's heights is kept only once these are there: whoever asks before (where may he walk? what stops him?) had the flat ground's answer for good, and the ramps ended two metres under the street */
export const kept = make => { const m = new Map(); return k => { if (m.has(k)) return m.get(k); const v = make(k); if (land.known) m.set(k, v); return v; }; }, once = make => { const f = kept(make); return () => f(0); };
/** from where the bridges over the river show at all: from the dyke road, Yên Phụ and all that lies beyond them, a hundred paces into the streets that run down to them, and from high up. Behind the rows of the old quarter nobody sees them, and they are a tenth of what is drawn */
const FRONT = [[1300, -2670], [1600, -2560], [2090, -2370], [2560, -2230], [2880, -2090], [3100, -2000], [3280, -1930], [3480, -1790], [3640, -1650], [3860, -1480], [4100, -1290], [4330, -1140], [4480, -1060], [4640, -880], [4800, -700], [4950, -480], [5400, 0]];
export const byRiver = ({ x, y, z }) => { if (y > 5) return true; let i = 1; while (i < FRONT.length - 1 && FRONT[i][0] < x) i++; const [a, b] = FRONT[i - 1], [c, d] = FRONT[i], f = Math.max(0, Math.min(1, (x - a) / (c - a))); return z < b + (d - b) * f + 180; };
/** a building nobody walks on: it stops him, and no place in it is one to stand at */
export const nowhere = ([x, z]) => ({ area: [{ box: [x, z, x + 0.02, z + 0.02], has: () => false }], floor: () => null });
const V = (a, b) => [b[0] - a[0], b[1] - a[1], b[2] - a[2]], len = v => Math.hypot(...v), unit = v => { const l = len(v) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }, cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const go = (p, d, k) => [p[0] + d[0] * k, p[1] + d[1] * k, p[2] + d[2] * k];
/** a line of corners [x, z, x, z, …] → [[x, z], …] */
export const pairs = l => Array.from({ length: l.length >> 1 }, (_, i) => [l[2 * i], l[2 * i + 1]]);
/** a point every so many metres along a line, with how far along it lies and which way it runs there: [x, z, s, ux, uz] */
export function along(L, step, from = 0, to = 1e9) {
  const S = [0]; for (let i = 1; i < L.length; i++) S.push(S[i - 1] + Math.hypot(L[i][0] - L[i - 1][0], L[i][1] - L[i - 1][1])); const e = Math.min(to, S[S.length - 1]), n = Math.max(1, Math.round((e - from) / step)), o = []; let k = 0;
  for (let i = 0; i <= n; i++) { const s = from + (e - from) * i / n; while (k < S.length - 2 && S[k + 1] < s) k++; const t = (s - S[k]) / (S[k + 1] - S[k] || 1), l = S[k + 1] - S[k] || 1; o.push([L[k][0] + (L[k + 1][0] - L[k][0]) * t, L[k][1] + (L[k + 1][1] - L[k][1]) * t, s, (L[k + 1][0] - L[k][0]) / l, (L[k + 1][1] - L[k][1]) / l]); } return o;
}
export function kit(S) {
  const p = S.pile().at(0, 0, 1, 0, 0), o = { p, S };
  /** a strip in the air. rows: [{ l: [x, z], r: [x, z], y }, …] as one goes along it, its left and its right edge; thick: how deep it is below; top, side, under: what each wears [picture, tone, more] */
  o.strip = (rows, thick, { top = ['concrete', '#77787a', { wide: 2 }], side = ['concrete', '#bdb9ac'], under = ['concrete', '#96938a', { sky: 0.45, sun: 0.1 }], ends = false } = {}) => {
    let s = 0; for (let i = 0; i + 1 < rows.length; i++) {
      const A = rows[i], B = rows[i + 1], l0 = [A.l[0], A.y, A.l[1]], r0 = [A.r[0], A.y, A.r[1]], l1 = [B.l[0], B.y, B.l[1]], r1 = [B.r[0], B.y, B.r[1]], d = q => [q[0], q[1] - thick, q[2]], w = Math.hypot(r0[0] - l0[0], r0[2] - l0[2]), g = Math.hypot((l1[0] + r1[0] - l0[0] - r0[0]) / 2, (l1[2] + r1[2] - l0[2] - r0[2]) / 2);
      p.wear(...top).quad(r0, r1, l1, l0, [[s, 0], [s + g, 0], [s + g, w], [s, w]]);
      if (thick) { p.wear(...side).quad(d(r0), d(r1), r1, r0, [[s, 0], [s + g, 0], [s + g, thick], [s, thick]]).quad(d(l1), d(l0), l0, l1, [[s + g, 0], [s, 0], [s, thick], [s + g, thick]]); p.wear(...under).quad(d(l0), d(l1), d(r1), d(r0), [[s, w], [s + g, w], [s + g, 0], [s, 0]]); }
      s += g;
    }
    if (ends && thick) { const E = (q, f) => { const l = [q.l[0], q.y, q.l[1]], r = [q.r[0], q.y, q.r[1]], d = v => [v[0], v[1] - thick, v[2]]; p.wear(...side); f ? p.quad(d(r), d(l), l, r) : p.quad(d(l), d(r), r, l); }; E(rows[0], false); E(rows[rows.length - 1], true); } return o;
  };
  /** a low wall along an edge: pts [[x, y, z], …], so high, so thick (to the right of the way it runs; minus: to the left) */
  o.parapet = (pts, h = 0.9, t = 0.24, wear = ['concrete', '#cbc7ba'], shut = false) => {
    const n = pts.length, N = pts.map((q, i) => { const a = pts[shut ? (i + n - 1) % n : Math.max(0, i - 1)], b = pts[shut ? (i + 1) % n : Math.min(n - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[2] - a[2]) || 1; return [-(b[2] - a[2]) / l * t, (b[0] - a[0]) / l * t]; }); let s = 0; p.wear(...wear);
    for (let i = 0; i < (shut ? n : n - 1); i++) {
      const j = (i + 1) % n, A = pts[i], B = pts[j], a = [A[0] + N[i][0], A[1], A[2] + N[i][1]], b = [B[0] + N[j][0], B[1], B[2] + N[j][1]], u = q => [q[0], q[1] + h, q[2]], g = Math.hypot(B[0] - A[0], B[2] - A[2]), uv = [[s, 0], [s + g, 0], [s + g, h], [s, h]], vu = [[s + g, 0], [s, 0], [s, h], [s + g, h]];
      if (t > 0) p.quad(a, b, u(b), u(a), uv).quad(B, A, u(A), u(B), vu).quad(u(a), u(b), u(B), u(A), [[s, 0], [s + g, 0], [s + g, t], [s, t]]); else p.quad(A, B, u(B), u(A), uv).quad(b, a, u(a), u(b), vu).quad(u(A), u(B), u(b), u(a), [[s, 0], [s + g, 0], [s + g, -t], [s, -t]]); s += g;
    } return o;
  };
  /** a railing seen through, along pts [[x, y, z], …]: its bars off the picture, a pipe on top, a post every `post` metres */
  o.railing = (pts, h = 1.05, { pic = 'rails', tone = '#c9c2a8', cut = [0.22, 1.3], pipe = 0.05, post = 2, posts = tone } = {}) => {
    let s = 0; for (let i = 0; i + 1 < pts.length; i++) { const A = pts[i], B = pts[i + 1], g = Math.hypot(B[0] - A[0], B[2] - A[2]), u = q => [q[0], q[1] + h, q[2]], uv = [[s, cut[0]], [s + g, cut[0]], [s + g, cut[1]], [s, cut[1]]]; p.wear(pic, tone).quad(A, B, u(B), u(A), uv).quad(B, A, u(A), u(B), [uv[1], uv[0], uv[3], uv[2]]); s += g; }
    p.wear('steel', posts); for (let i = 0; i + 1 < pts.length; i++) o.bar([pts[i][0], pts[i][1] + h, pts[i][2]], [pts[i + 1][0], pts[i + 1][1] + h, pts[i + 1][2]], pipe * 2, pipe * 2, 'e');
    let left = 0; for (let i = 0; i + 1 < pts.length; i++) { const A = pts[i], B = pts[i + 1], g = Math.hypot(B[0] - A[0], B[2] - A[2]); for (; left < g; left += post) { const t = left / g, q = [A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, A[2] + (B[2] - A[2]) * t]; o.bar(q, [q[0], q[1] + h, q[2]], 0.09, 0.09, 'e'); } left -= g; } return o;
  };
  /** a bar from A to B, so wide across and so deep: its four sides, and its ends unless not says e */
  o.bar = (A, B, w, d, not = '') => {
    const t = unit(V(A, B)), up = Math.abs(t[1]) > 0.95 ? [1, 0, 0] : [0, 1, 0], x = unit(cross(t, up)), y = cross(x, t), c = (q, i, j) => go(go(q, x, i * w / 2), y, j * d / 2), L = len(V(A, B));
    for (const [i, j, k, l] of [[-1, -1, 1, -1], [1, -1, 1, 1], [1, 1, -1, 1], [-1, 1, -1, -1]]) { const W = i === k ? d : w; p.quad(c(A, k, l), c(A, i, j), c(B, i, j), c(B, k, l), [[0, 0], [W, 0], [W, L], [0, L]]); }
    if (!not.includes('e')) { p.quad(c(A, 1, 1), c(A, -1, 1), c(A, -1, -1), c(A, 1, -1)); p.quad(c(B, 1, -1), c(B, -1, -1), c(B, -1, 1), c(B, 1, 1)); } return o;
  };
  /** a round column from the ground (or from y0) up to y */
  o.column = (x, z, y, r = 0.6, y0 = null, wear = ['concrete', '#bfb9a6'], n = 14) => { const b = y0 ?? ground(x, z) - 0.2; p.wear(...wear).turn(x, z, [[r, b], [r, y]], n); return o; };
  /** a block standing square to a way: middle x, z, half as long along (ux, uz), half as wide across it, from y0 to y1 */
  o.block = (x, z, ux, uz, a, b, y0, y1, wear = ['concrete', '#b3ada0'], a1 = a, b1 = b) => {
    const q = (i, j, y, f) => { const A = (f ? a1 : a) * i, B = (f ? b1 : b) * j; return [x + ux * A - uz * B, y, z + uz * A + ux * B]; }, C = [[-1, 1], [1, 1], [1, -1], [-1, -1]]; p.wear(...wear); for (let k = 0; k < 4; k++) { const [i, j] = C[k], [m, n] = C[(k + 1) % 4]; p.quad(q(i, j, y0, 0), q(m, n, y0, 0), q(m, n, y1, 1), q(i, j, y1, 1)); }
    p.quad(q(-1, 1, y1, 1), q(1, 1, y1, 1), q(1, -1, y1, 1), q(-1, -1, y1, 1)); return o;
  };
  /** all of it as one mesh, which stands in the city's light by itself (engine/city/building.js) */
  o.done = async name => { const m = await S.mesh(p, name); m.userData.lit = true; return m; }; return o;
}

const within = (R, x, z) => { let c = false; for (let i = 0, j = R.length - 1; i < R.length; j = i++) if ((R[i][1] > z) !== (R[j][1] > z) && x < R[i][0] + (z - R[i][1]) / (R[j][1] - R[i][1]) * (R[j][0] - R[i][0])) c = !c; return c; }, SOFT = [[0, 0], [0.55, 0], [-0.55, 0], [0, 0.55], [0, -0.55], [0.4, 0.4], [-0.4, 0.4], [0.4, -0.4], [-0.4, -0.4]], WIDE = SOFT.map(([a, b]) => [a * 3.4, b * 3.4]);
/** the shade of what hangs over the streets (the city's light knows its houses and its trees, not these): a dark film a hand's breadth over the ground, one for the morning's sun, one for the afternoon's, one for the evening's sky.
    pieces: [{ r: [[x, z], …], y, hole }]: outlines, how high their undersides lie, an opening in them. Who has it calls lit(h, object) in setHour */
export function shade(city, pieces, cell = 1.25) {
  const o = new THREE.Group(); o.name = 'shade'; o.userData.lit = true; const hung = new Map(), key = (i, j) => (i + 32768) * 65536 + j + 32768, tall = new Map(), g = (i, j) => { const k = key(i, j); let h = tall.get(k); if (h === undefined) tall.set(k, h = ground(i * cell, j * cell)); return h; };
  const over = (sun, soft) => { const M = new Map(), d = sun ? [sun[0] / sun[1], sun[2] / sun[1]] : [0, 0]; for (const { r, y, hole } of pieces) { const X = r.map(q => q[0]), Z = r.map(q => q[1]), mid = ground((Math.min(...X) + Math.max(...X)) / 2, (Math.min(...Z) + Math.max(...Z)) / 2), up = Math.max(0, y - mid), pad = 2.4 + 1.6 * Math.hypot(...d), box = [Math.min(...X) - d[0] * up - pad, Math.min(...Z) - d[1] * up - pad, Math.max(...X) - d[0] * up + pad, Math.max(...Z) - d[1] * up + pad].map(v => Math.round(v / cell));
    for (let i = box[0]; i <= box[2]; i++) for (let j = box[1]; j <= box[3]; j++) { const h = Math.max(0, y - g(i, j)), x = i * cell + d[0] * h, z = j * cell + d[1] * h; let n = 0; for (const [a, b] of soft) if (within(r, x + a, z + b) && !(hole && within(hole, x + a, z + b))) n++; if (n) { const k = key(i, j); M.set(k, Math.min(1, (M.get(k) || 0) + n / soft.length)); } } } return M; };
  const sky = over(null, WIDE); ['sang', 'chieu', 'toi'].forEach((hour, k) => {
    const sun = k < 2 && city.suns && city.suns[k] && city.suns[k][1] > 0.05 ? over(city.suns[k], SOFT) : new Map(), at = new Map(), P = [], C = [], I = [], dark = q => 1 - (1 - 0.4 * (sun.get(q) || 0)) * (1 - 0.2 * (sky.get(q) || 0)); const dot = (i, j) => { const q = key(i, j); if (!at.has(q)) { at.set(q, P.length / 3); P.push(i * cell, -13.4 + g(i, j) + 0.2, j * cell); C.push(0, 0, 0, dark(q)); } return at.get(q); }, cells = new Set(); for (const M of [sun, sky]) for (const q of M.keys()) { const i = Math.floor(q / 65536) - 32768, j = q % 65536 - 32768; for (const [a, b] of [[0, 0], [-1, 0], [0, -1], [-1, -1]]) cells.add(key(i + a, j + b)); }
    for (const q of cells) { const i = Math.floor(q / 65536) - 32768, j = q % 65536 - 32768, [a, b, c, d] = [dot(i, j), dot(i, j + 1), dot(i + 1, j + 1), dot(i + 1, j)]; I.push(a, b, c, a, c, d); }
    const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); G.setAttribute('color', new THREE.Float32BufferAttribute(C, 4)); G.setIndex(I); const m = new THREE.Mesh(G, film); m.name = 'shade ' + hour; m.userData.hour = hour; m.visible = false; m.renderOrder = 2; o.add(m);
  }); return o;
}
const film = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, fog: false, toneMapped: false });
/** which of its films shows at that hour */
export const lit = (hour, o) => o.traverse(q => { if (q.userData.hour) q.visible = q.userData.hour === hour; });
/** a mesh and its shade as one thing */
export const both = (mesh, film) => { const o = new THREE.Group(); o.userData.lit = true; o.add(mesh, film); return o; };
/** a strip's outline from row to row, for shade() */
export const pieces = (rows, thick = 1) => rows.slice(1).map((b, i) => { const a = rows[i]; return { r: [a.l, b.l, b.r, a.r], y: (a.y + b.y) / 2 - thick }; });
