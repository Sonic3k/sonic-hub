/* The railway's viaduct from Long Biên bridge through the old quarter (1902, with the bridge): 780 m of rough stone with an arch every five and a half metres, all of them walled up, along Phố Gầm Cầu and the western side of Phố Phùng
   Hưng; over five streets a bridge of riveted steel, its two trusses to either side of the track. Behind Cửa Đông it is a wall without arches, lower and lower, and at Trần Phú the track lies in the street.
   Seen: from the air on 13/6/2013 (its line, its width, the streets that go through); all-round pictures of 9 and 10/2014 and of 2017 to 2024 (the arches, the stone, the railing, the trusses' bracing, how high they are over the street).
   Guessed: how high the track lies along it (from the streets' noted heights and the pictures: 3.3 to 3.6 m clear under the bridges); that the arches were all closed (some were opened and painted in 2018). The line from Trần Phú to the
   station is not built. */
import { kit, sheet, ground, kept, nowhere, pairs, along, shade, lit, both } from './kit.js';
import { VIA, VIA_OPEN } from './lines.js';

const LINE = pairs(VIA), HALF = 2.6, PITCH = 5.6, A = 2.12, RING = 0.36, G = -13.4, END = along(LINE, 4).pop()[2];
const between = (P, s) => { let i = 0; while (i < P.length - 2 && P[i + 1][0] < s) i++; const f = Math.max(0, Math.min(1, (s - P[i][0]) / (P[i + 1][0] - P[i][0]))); return P[i][1] + (P[i + 1][1] - P[i][1]) * f; };
/** how high the track lies, s metres from the bank of Long Biên bridge */
const track = s => between([[0, 8.5], [180, 8.6], [292, 8.5], [482, 8.6], [782, 7.35], [1190, 3.75], [1240, 3.35], [END, 3.12]], s);
/* where the middle is and which way the west lies, smoothly round every bend */
const NODES = LINE.map((p, i) => { const a = LINE[Math.max(0, i - 1)], b = LINE[Math.min(LINE.length - 1, i + 1)], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [p[0], p[1], -(b[1] - a[1]) / l, (b[0] - a[0]) / l]; }), STEP = END / (LINE.length - 1);
const at = (s, v) => { const k = Math.max(0, Math.min(NODES.length - 1.001, s / STEP)), i = Math.floor(k), f = k - i, [a, b] = [NODES[i], NODES[i + 1]], n = [a[2] + (b[2] - a[2]) * f, a[3] + (b[3] - a[3]) * f]; return [a[0] + (b[0] - a[0]) * f + n[0] * v, a[1] + (b[1] - a[1]) * f + n[1] * v]; }, on = (s, v, y) => { const q = at(s, v); return [q[0], y, q[1]]; };
const low = (s, v) => ground(...at(s, v)), steps = (a, b, d) => { const n = Math.max(1, Math.round((b - a) / d)); return Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n); };
/* its pieces: from opening to opening; the bridge that follows on it goes with it */
const PIECES = [[0, VIA_OPEN[0]], ...VIA_OPEN.map((o, i) => [o[1], VIA_OPEN[i + 1] || null])].map(([a, o]) => ({ a, b: o ? o[0] : END, over: o })), STONE = ['rubble', '#a8a49b', { wide: 0.62 }], CUT = ['slabs', '#b3ac9d', { wide: 0.5 }], BLOCKS = ['rubble', '#b0aa9c', { wide: 1.1 }], STEEL = '#bcc0b2';

/** what of a piece hangs over a street: outlines and how high their undersides lie */
const hangs = ({ over }) => (over ? steps(over[0] - 0.5, over[1] + 0.5, 6).slice(1).map((t, i, L) => { const s = i ? L[i - 1] : over[0] - 0.5; return { r: [at(s, -HALF), at(t, -HALF), at(t, HALF), at(s, HALF)], y: track((s + t) / 2) - 0.78 }; }) : []);
async function make(city, { a, b, over }) {
  const S = await sheet(city), K = kit(S), p = K.p, T = steps(a, b, 4), top = s => track(s) - 0.05, tall = s => top(s) - Math.min(low(s, -HALF), low(s, HALF));
  /** a face's quad: from s to t along it, side by side of the middle, so far proud of the wall */
  const quad = (side, s, t, y0s, y0t, y1s, y1t, d = 0) => { const v = side * (HALF + d), [q, r] = side < 0 ? [t, s] : [s, t], [f0, f1, g0, g1] = side < 0 ? [y0t, y1t, y0s, y1s] : [y0s, y1s, y0t, y1t]; p.quad(on(q, v, f0), on(r, v, g0), on(r, v, g1), on(q, v, f1), [[q, f0], [r, g0], [r, g1], [q, f1]]); };
  for (const side of [-1, 1]) for (let i = 0; i + 1 < T.length; i++) {
    const [s, t] = [T[i], T[i + 1]], v = side * HALF, h = Math.min(top(s) - low(s, v), top(t) - low(t, v)); p.wear(...STONE); quad(side, s, t, low(s, v) - 0.4, low(t, v) - 0.4, top(s), top(t)); if (h < 0.8) continue;
    // the course of cut stone that ends it, and its shadow side
    p.wear(...CUT); quad(side, s, t, top(s) - 0.34, top(t) - 0.34, top(s) + 0.02, top(t) + 0.02, 0.13); const u = side * (HALF + 0.13), w = side * (HALF - 0.32), flat = (y, v0, v1, up) => { const e = [on(s, v0, y(s)), on(t, v0, y(t)), on(t, v1, y(t)), on(s, v1, y(s))]; p.quad(...(up === side > 0 ? [e[0], e[1], e[2], e[3]] : [e[3], e[2], e[1], e[0]]), [[s, 0], [t, 0], [t, 0.45], [s, 0.45]]); }; flat(q => top(q) + 0.02, u, w, true); p.wear('slabs', '#a79f8e', { room: 0.3 }); flat(q => top(q) - 0.34, u, side * HALF, false);
  }
  // the arches: a ring of cut stone, and what they were walled up with. Where it is lower than a man can stand under there are none, nor on its western side where the houses stand against it
  if (b < 800) { const n = Math.floor((b - a - 1.6) / PITCH), s0 = (a + b - (n - 1) * PITCH) / 2; for (let k = 0; k < n; k++) for (const side of [-1, 1]) {
    const m = s0 + k * PITCH, v = side * HALF, g = low(m, v); if (tall(m) < 2.9 || (side > 0 && a > 480)) continue; const crown = top(m) - 0.92, rise = Math.min(A, crown - g - 0.55), y0 = crown - rise, N = 10, arc = (r, i) => { const q = Math.PI * i / N; return [m - Math.cos(q) * (A + r), y0 + Math.sin(q) * (rise + r)]; };
    p.wear('rubble', k % 3 ? '#968e80' : '#a29684', { wide: 0.45, ou: (k * 0.37) % 1 }); for (let i = 0; i < N; i++) { const [x0, h0] = arc(0, i), [x1, h1] = arc(0, i + 1); quad(side, x0, x1, low(x0, v) - 0.4, low(x1, v) - 0.4, h0, h1, 0.015); }
    p.wear(...CUT); for (let i = 0; i < N; i++) { const [x0, h0] = arc(0, i), [x1, h1] = arc(0, i + 1), [X0, H0] = arc(RING, i), [X1, H1] = arc(RING, i + 1), d = side * (HALF + 0.06), c = [on(x0, d, h0), on(x1, d, h1), on(X1, d, H1), on(X0, d, H0)], uv = [[i * 0.6, 0], [i * 0.6 + 0.6, 0], [i * 0.6 + 0.6, RING], [i * 0.6, RING]]; side < 0 ? p.quad(c[1], c[0], c[3], c[2], uv) : p.quad(...c, uv); }
    for (const e of [-1, 1]) { const x0 = m + e * A, x1 = m + e * (A + RING), [x, X] = e > 0 ? [x0, x1] : [x1, x0]; quad(side, x, X, low(x, v) - 0.4, low(X, v) - 0.4, y0, y0, 0.06); }
  } }
  // on top: ballast, the track, a railing of iron along either edge
  const row = (s, v0, v1, h = 0) => ({ l: at(s, v0), r: at(s, v1), y: track(s) + h }); K.strip(T.map(s => row(s, -HALF, HALF, -0.04)), 0, { top: ['ballast', '#b7afa4'] }); K.strip(T.map(s => row(s, -1.2, 1.2, 0)), 0, { top: ['track', '#d8cfc2'] }); p.wear('steel', '#8f8378'); for (const v of [-0.53, 0.53]) for (let i = 0; i + 1 < T.length; i++) K.bar(on(T[i], v, track(T[i]) + 0.07), on(T[i + 1], v, track(T[i + 1]) + 0.07), 0.07, 0.13, 'e');
  const R = T.filter(s => tall(s) > 1.3); if (R.length > 1) for (const side of [-1, 1]) K.railing(R.map(s => on(s, side * (HALF - 0.1), top(s) + 0.02)), 0.95, { pic: 'mesh', tone: '#b3b2a6', cut: [0.05, 0.33], pipe: 0.025, post: 2.4, posts: '#a3a297' });
  // its ends at the streets: cut stone, a pillar at either corner under the bridge's bearings
  const end = (s, dir) => { const g = Math.min(low(s, -HALF), low(s, HALF)) - 0.4, y = track(s) - 0.02, [l, r] = dir > 0 ? [HALF, -HALF] : [-HALF, HALF]; if (y - g < 1.4) return; p.wear(...BLOCKS).quad(on(s, l, g), on(s, r, g), on(s, r, y), on(s, l, y), [[0, g], [2 * HALF, g], [2 * HALF, y], [0, y]]); const d = at(s + 0.5, 0), e = at(s - 0.5, 0), ux = d[0] - e[0], uz = d[1] - e[1]; for (const v of [-HALF + 0.35, HALF - 0.35]) { const q = at(s - dir * 0.3, v); K.block(q[0], q[1], ux, uz, 0.42, 0.52, g, y + 0.02, BLOCKS); } };
  if (a > 1) end(a, -1); if (over) end(b, 1);
  if (over) {
    const [s0, s1] = [over[0] - 0.5, over[1] + 0.5], n = Math.max(4, Math.round((s1 - s0) / 1.8)), Q = steps(s0, s1, (s1 - s0) / n), lo = -0.66, hi = 0.92; for (const v of [-HALF + 0.25, HALF - 0.25]) {
      p.wear('steel', STEEL); for (let i = 0; i < n; i++) { const [s, t] = [Q[i], Q[i + 1]], y = track(s), z = track(t); K.bar(on(s, v, y + lo), on(t, v, z + lo), 0.3, 0.24, 'e'); K.bar(on(s, v, y + hi), on(t, v, z + hi), 0.3, 0.2, 'e'); K.bar(on(s, v, y + lo), on(s, v, y + hi), 0.2, 0.12, 'e'); if (i % 2 === 0 || n < 7) { K.bar(on(s, v - 0.03, y + lo), on(t, v - 0.03, z + hi), 0.05, 0.12, 'e'); K.bar(on(s, v + 0.03, y + hi), on(t, v + 0.03, z + lo), 0.05, 0.12, 'e'); } else { K.bar(on(s, v, y + lo), on(t, v, z + hi), 0.05, 0.12, 'e'); K.bar(on(s, v, y + hi), on(t, v, z + lo), 0.05, 0.12, 'e'); } }
      K.bar(on(s1, v, track(s1) + lo), on(s1, v, track(s1) + hi), 0.2, 0.12, 'e');
    }
    p.wear('steel', '#a9ac9e'); for (const s of Q) K.bar(on(s, -HALF + 0.3, track(s) - 0.52), on(s, HALF - 0.3, track(s) - 0.52), 0.18, 0.36, 'e'); for (const v of [-0.55, 0.55]) K.bar(on(s0, v, track(s0) - 0.28), on(s1, v, track(s1) - 0.28), 0.2, 0.3, 'e');
    K.strip(steps(s0, s1, 4).map(s => row(s, -1.2, 1.2, 0)), 0.1, { top: ['track', '#d8cfc2'], under: ['wood', '#8b7a66', { room: 0.26 }], side: ['wood', '#6b5a48'] }); for (const v of [-2, 2]) K.strip(steps(s0, s1, 4).map(s => row(s, v - 0.5, v + 0.5, -0.02)), 0.05, { top: ['sheet', '#9c978b'], under: ['steel', '#a3a698', { room: 0.27 }] }); p.wear('steel', '#8f8378'); for (const v of [-0.53, 0.53]) K.bar(on(s0, v, track(s0) + 0.07), on(s1, v, track(s1) + 0.07), 0.07, 0.13, 'e');
  }
  const m = await K.done('viaduct'); return over ? both(m, shade(city, hangs({ over }), 0.9)) : m;
}
/* the ground it stands on, in lengths of some twenty metres, as far as it stands higher than a step */
const bands = new Map(), stands = q => { if (!bands.has(q)) { const o = [], S = steps(q.a, q.b, 20); for (let i = 0; i + 1 < S.length; i++) { const [s, t] = [S[i], S[i + 1]], m = (s + t) / 2; if (m > 1130) break; const P = steps(s, t, 5); o.push({ ring: [...P.map(u => at(u, -HALF)), ...P.reverse().map(u => at(u, HALF))].flat(), s, t }); } bands.set(q, o); } return bands.get(q); };
const mass = kept(q => stands(q).map(({ ring, s, t }) => ({ ring, h: Math.max(0.5, track((s + t) / 2) - ground(...at((s + t) / 2, 0))) }))), solid = q => () => mass(q);
const box = (q, r, y0, y1) => ({ x0: q[0] - r, y0: G + y0, z0: q[1] - r, x1: q[0] + r, y1: G + y1, z1: q[1] + r }), reckon = kept(q => { const o = []; for (const s of steps(q.a, q.b, 0.8)) { const h = track(s) - low(s, 0); if (h < 0.6) continue; for (const v of [-HALF + 0.38, HALF - 0.38]) o.push(box(at(s, v), 0.42, low(s, v) - 0.5, track(s) + 1)); } for (const s of [q.a, q.b]) if (track(s) - low(s, 0) > 0.6) for (const v of [-1.6, -0.8, 0, 0.8, 1.6]) o.push(box(at(s === q.a ? s + 0.4 : s - 0.4, v), 0.42, low(s, v) - 0.5, track(s) - 0.3)); return o; }), solids = q => () => reckon(q);
export const CAU_CAN = PIECES.filter(q => q.b - q.a > 3).map((q, i) => { const m = at((q.a + q.b) / 2, 0); return { id: 'cau-can-' + (i + 1), name: 'Cầu cạn đường sắt', at: m, reach: (q.b - q.a) / 2 + 380, level: 0, ring: stands(q).map(b => b.ring), solid: solid(q), make: ({ city }) => make(city, q), setHour: lit, solids: solids(q), feet: () => stands(q).map(b => b.ring), hangs: () => hangs(q), walk: nowhere(m) }; });
