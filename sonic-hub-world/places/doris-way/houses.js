/* The houses along the two streets: each on its own outline and at its own height, floor and age (town.js: OpenStreetMap), a low roof over the boxes its outline is made of, a door, a garage door where its drive ends, windows towards the street. Those his pictures
   show close by have their own row (OWN); of the others the windows and which of them are lit are the machine's. */
import { rng } from '../../engine/tex.js';
import { near } from '../../engine/laid.js';
import { lin } from '../../engine/coast.js';
import { HOUSES, street, ground, STREETS } from './plan.js';
import { DRIVES } from './lots.js';

const WALLS = ['#c9bda6', '#b9b4aa', '#d3cbbb', '#a9b0b4', '#c4b295', '#b7aa93', '#cfd0cb', '#9ea59f'].map(lin), ROOFS = ['#4b4a4b', '#5a5450', '#474c52', '#5f564c'].map(lin), TILE = lin('#a5583c'), WHITE = lin('#dcd9d0'), DOORS = ['#5a2f26', '#2f3d4a', '#d9d4c6', '#3d4a3c'].map(lin);
/** each house his pictures show: what it is made of */
export const OWN = {
  w2401: { wall: '#c9c6bd', roof: '#4d4742', gable: true, dark: 0.5 },                    // 1059 Avenue H: the garden of lights
  w2614: { whole: true },                                      // the flat-roofed one beside it
  w2553: { whole: true },                  // the grey one of two floors with the white stairs
  D23011: { whole: true }, D23017: { wall: '#b39a78', roof: '#6a5a4a', dark: 0.7 }, D23027: { wall: '#d8d2c2', roof: '#2f2c2b', own: true, eave: 2.72 }, D23033: { wall: '#a9aa9c', roof: '#2d2c2d', own: true, eave: 2.7 }, D23043: { wall: '#b9ab94', roof: '#4a4642', dark: 0.9 }, D23135: { wall: '#c9a678', tile: true, own: true }, D23131: { wall: '#d2ccbd', roof: '#6b6256' }, D23139: { wall: '#a3a4a6', roof: '#4a4a4c', own: true },
};

/** a hip roof on a box: eave height y, half as long, half as deep, its slope; fine: how much coarser it is cut (what no lamp but the street's lights needs few corners) */
export function hip(S, [E, N, w, d, t], y, k, col, over = 0.5, mat = 'roof', gable = false, fine = 1) {
  const a = t * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); let W = w / 2 + over, D = d / 2 + over, turn = false; if (D > W) { [W, D] = [D, W]; turn = true; }
  const P = (u, v, h) => { if (turn) [u, v] = [-v, u]; return [E + u * c - v * s, y + h, -(N + u * s + v * c)]; }, H = D * k, r = gable ? W : Math.max(0, W - D), o = { col, us: 1.6, vs: 1.6, cell: 1.4 * fine }, q = S[mat];
  q.quad(P(-W, -D, 0), P(W, -D, 0), P(r, 0, H), P(-r, 0, H), o); q.quad(P(W, D, 0), P(-W, D, 0), P(-r, 0, H), P(r, 0, H), o);
  if (!gable) { q.quad(P(W, -D, 0), P(W, D, 0), P(r, 0, H), P(r, 0, H), o); q.quad(P(-W, D, 0), P(-W, -D, 0), P(-r, 0, H), P(-r, 0, H), o); } else for (const g of [1, -1]) S.siding.quad(P(g * (W - over), -g * (D - over), 0), P(g * (W - over), g * (D - over), 0), P(g * (W - over), 0, (D - over) * k), P(g * (W - over), 0, (D - over) * k), { col: WHITE, us: 1, vs: 1, cell: 0.8 });
  const f = 0.16, e = { col: WHITE, cell: 1.2 * fine }; for (const [u, v, m, n] of [[-W, -D, W, -D], [W, -D, W, D], [W, D, -W, D], [-W, D, -W, -D]]) S.trim.quad(P(u, v, -f), P(m, n, -f), P(m, n, 0.02), P(u, v, 0.02), e);
  S.trim.quad(P(-W, D, -f), P(W, D, -f), P(W, -D, -f), P(-W, -D, -f), { col: WHITE.map(v => v * 0.8), cell: 1.2 * fine });                         // (its eaves from below)
}
/** a wall's frame of reference: A → B seen from outside with A at the left; put(u, y, out) → a point */
export function wallOf(A, B, base) { const l = Math.hypot(B[0] - A[0], B[1] - A[1]), ux = (B[0] - A[0]) / l, uy = (B[1] - A[1]) / l, nx = uy, ny = -ux; return { l, ux, uy, nx, ny, turn: Math.atan2(nx, ny) * 180 / Math.PI, put: (u, y, o = 0) => [A[0] + ux * u + nx * o, base + y, -(A[1] + uy * u + ny * o)] }; }
/** a window: its left end along the wall, its sill, how wide, how high, how many panes across; lit: the light behind its curtain (null: dark) */
export function pane(S, w, u, y, W, H, o = {}) {
  const f = o.frame || WHITE, m = o.panes || (W > 1.7 ? 3 : 2), d = 0.05, F = (a, b, c, e, z = d, col = f) => S.trim.quad(w.put(a, c, z), w.put(b, c, z), w.put(b, e, z), w.put(a, e, z), { col: col || f, cell: 1 });
  (o.lit ? S.lamplit : S.glass).quad(w.put(u, y, 0.02), w.put(u + W, y, 0.02), w.put(u + W, y + H, 0.02), w.put(u, y + H, 0.02), { col: o.lit || [1, 1, 1], us: W, vs: H, cell: 9 });
  const t = o.thick || 0.07; F(u - t, u + W + t, y + H, y + H + t); F(u - t, u + W + t, y - t, y); F(u - t, u, y, y + H); F(u + W, u + W + t, y, y + H); for (let i = 1; i < m; i++) F(u + W * i / m - 0.03, u + W * i / m + 0.03, y, y + H, d, o.bars); if (o.sash !== false && H > 0.9) F(u, u + W, y + H * 0.5 - 0.02, y + H * 0.5 + 0.02, d, o.bars);
}
export function door(S, w, u, y, W, H, col, o = {}) { S.trim.quad(w.put(u - 0.09, y, 0.04), w.put(u + W + 0.09, y, 0.04), w.put(u + W + 0.09, y + H + 0.09, 0.04), w.put(u - 0.09, y + H + 0.09, 0.04), { col: o.frame || WHITE, cell: 1 }); S.trim.quad(w.put(u, y, 0.06), w.put(u + W, y, 0.06), w.put(u + W, y + H, 0.06), w.put(u, y + H, 0.06), { col, cell: 0.5 }); }
/** a garage door of four rows of panels, a row of small panes on top */
export function garage(S, w, u, y, W, H, col = WHITE, lights = false) { S.trim.quad(w.put(u - 0.12, y, 0.03), w.put(u + W + 0.12, y, 0.03), w.put(u + W + 0.12, y + H + 0.12, 0.03), w.put(u - 0.12, y + H + 0.12, 0.03), { col: WHITE, cell: 1 }); S.door.quad(w.put(u, y, 0.05), w.put(u + W, y, 0.05), w.put(u + W, y + H, 0.05), w.put(u, y + H, 0.05), { col, us: W / Math.round(W / 0.62), vs: H / 4, cell: 0.7 }); if (lights) { const n = Math.round(W / 1.2); for (let i = 0; i < n; i++) S.glass.quad(w.put(u + W * (i + 0.14) / n, y + H * 0.8, 0.065), w.put(u + W * (i + 0.86) / n, y + H * 0.8, 0.065), w.put(u + W * (i + 0.86) / n, y + H * 0.95, 0.065), w.put(u + W * (i + 0.14) / n, y + H * 0.95, 0.065), { cell: 9 }); } }

/** → [[house, its street side's walls…]]; each wall { …wallOf, i } */
export const fronts = h => { const n = h.ring.length, O = []; for (let i = 0; i < n; i++) { const A = h.ring[i], B = h.ring[(i + 1) % n], w = wallOf(A, B, h.base), m = [(A[0] + B[0]) / 2, (A[1] + B[1]) / 2]; w.i = i; const a = street(m[0] + w.nx * 2, m[1] + w.ny * 2).s, b = street(m[0], m[1]).s; w.s = b; w.face = (b - a) / 2; O.push(w); } return O; };
export const WARM = [[1.0, 0.62, 0.26], [1.0, 0.70, 0.36], [0.95, 0.78, 0.52], [0.72, 0.78, 0.85]];

export function buildHouses(S, extra) {
  const sills = [];
  for (const h of HOUSES) {
    const o = OWN[h.id] || {}, s0 = Math.min(...h.ring.map(p => street(...p).s)); let hash = 0; for (const c of h.id) hash = (hash * 31 + c.charCodeAt(0)) >>> 0; const G = rng(hash % 9973 + 3); if (s0 > 95 || o.whole) continue;   // (whole: drawn from the ground up in scenes.js)
    const wall = o.wall ? lin(o.wall) : WALLS[G() * WALLS.length | 0], roof = o.roof ? lin(o.roof) : ROOFS[G() * ROOFS.length | 0], two = h.h > 6.3, k = o.tile ? 0.36 : 0.34, D = Math.max(...h.boxes.map(b => Math.min(b[2], b[3]) / 2 + 0.5), 1), eave = o.eave ?? Math.max(two ? 5.0 : 2.55, Math.min(two ? 6.0 : 3.0, h.h - D * k)), foot = Math.min(...h.ring.map(p => ground(...p))) - h.base - 0.5, far = s0 > 34, fine = OWN[h.id] ? 1 : far ? 5 : 2.4;
    const W = fronts(h), mat = o.shingle ? S.siding : S.wall;
    for (const w of W) mat.quad(w.put(0, foot), w.put(w.l, foot), w.put(w.l, eave), w.put(0, eave), { col: wall, us: 2, vs: o.shingle ? 0.9 : 2, cell: far ? 5 : OWN[h.id] ? 0.8 : 1.3 });
    for (const b of h.boxes) hip(S, b, h.base + eave, k, o.tile ? TILE : roof, 0.5, o.tile ? 'tile' : 'roof', o.gable && b === h.boxes[0], fine);
    if (o.own) { extra.push([h, W, eave, wall]); continue; } if (far) continue;
    /* its street side */
    let hasDoor = false; const drives = DRIVES.map(d => d.line[d.line.length - 1]);
    for (const w of W.filter(w => w.face > 0.55 && w.l > 1.7).sort((a, b) => a.s - b.s)) {
      const M = [w.put(w.l / 2, 0)[0], -w.put(w.l / 2, 0)[2]], g = drives.find(p => { const dx = p[0] - M[0], dy = p[1] - M[1], u = dx * w.ux + dy * w.uy, v = dx * w.nx + dy * w.ny; return Math.abs(u) < w.l / 2 && v > -3 && v < 4.5; });
      const light = () => (G() < (o.dark ?? 0.42) ? null : WARM[G() * 4 | 0].map(v => v * (0.55 + 0.7 * G())));
      if (g && w.l > 4) { const gw = Math.min(4.9, w.l - 0.8), u = Math.max(0.4, Math.min(w.l - gw - 0.4, (g[0] - M[0]) * w.ux + (g[1] - M[1]) * w.uy + w.l / 2 - gw / 2)); garage(S, w, u, 0.0, gw, 2.15, G() < 0.7 ? WHITE : wall.map(v => v * 0.8)); if (two) pane(S, w, w.l / 2 - 0.9, 3.6, 1.8, 1.2, { lit: light() }); continue; }
      const m = Math.max(1, Math.floor(w.l / 3.1)); for (let j = 0; j < m; j++) { const c = w.l * (j + 0.5) / m; if (!hasDoor && w.l > 2.4 && j === (m >> 1)) { door(S, w, c - 0.46, 0.05, 0.92, 2.08, DOORS[G() * 4 | 0]); hasDoor = true; sills.push([w.put(c + 0.8, 2.05, 0.12), G() < 0.75]); if (w.l > 4.2) pane(S, w, c + 1.15, 0.9, Math.min(1.5, w.l - c - 1.5), 1.2, { lit: light() }); } else { const W_ = Math.min(w.l - 0.7, 1.1 + 0.9 * G()); if (W_ > 0.5) pane(S, w, c - W_ / 2, 0.9, W_, 1.2, { lit: light() }); } if (two) { const W_ = Math.min(w.l - 0.7, 1.0 + 0.7 * G()); if (W_ > 0.5) pane(S, w, c - W_ / 2, 3.6, W_, 1.15, { lit: light() }); } }
    }
  }
  return sills;
}
