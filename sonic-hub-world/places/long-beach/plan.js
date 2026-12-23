/* The waterfront at Shoreline Aquatic Park, Long Beach, as measured (measured.js: the U.S. Geological Survey's ground, OpenStreetMap's outlines) and as solved from his pictures (EVIDENCE.md).
   Places are written [E, N]: metres east and north of the lighthouse; the engine's axes: x = E, z = −N, y = metres in the height model (the water stands at 0.4). */
import { RELIEF, SHIP, BRIDGE, PIERS } from './measured.js';

const got = new Map();
export function grid(id) { if (!got.has(id)) { const g = RELIEF.find(r => r.id === id), s = atob(g.data), a = new Int16Array(s.length / 2); for (let i = 0; i < a.length; i++) a[i] = s.charCodeAt(2 * i) | (s.charCodeAt(2 * i + 1) << 8); got.set(id, { ...g, data: null, at: (i, j) => a[j * g.w + i] * g.unit }); } return got.get(id); }
export const inGrid = (g, E, N, m = 0) => E >= g.x + m && N >= g.n + m && E <= g.x + (g.w - 1) * g.step - m && N <= g.n + (g.h - 1) * g.step - m;
export const ground = (E, N) => { for (const id of ['park', 'town', 'port']) { const g = grid(id); if (!inGrid(g, E, N)) continue; const a = (E - g.x) / g.step, b = (N - g.n) / g.step, i = Math.min(g.w - 2, Math.floor(a)), j = Math.min(g.h - 2, Math.floor(b)), u = a - i, v = b - j; return (g.at(i, j) * (1 - u) + g.at(i + 1, j) * u) * (1 - v) + (g.at(i, j + 1) * (1 - u) + g.at(i + 1, j + 1) * u) * v; } return -1.2; };
export const SEA = 0.4;
export const near = (L, E, N) => { let d = 1e9; for (let i = 1; i < L.length; i++) { const [a, b] = L[i - 1], [c, e] = L[i], u = c - a, v = e - b, t = Math.max(0, Math.min(1, ((E - a) * u + (N - b) * v) / (u * u + v * v || 1))); d = Math.min(d, Math.hypot(E - a - t * u, N - b - t * v)); } return d; };
export const inside = (P, E, N) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > N) !== (P[j][1] > N) && E < (P[j][0] - P[i][0]) * (N - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };

export const TOWER = { foot: 12.0, high: 19 };                       // the lighthouse: its foot by the ground's model, its height by how it stands over the two benches (the map says 20)
/** where he stood on New Year's night: the liner spans 10.1 degrees there, and the water is at his feet */
export const STOOD = [-138, -37.5], EYE = 1.55;
/** the liner: from bow to stern as the map has her; along it, in metres from the bow, what IMG_3523 shows: masts, funnels, decks */
export const LINER = { bow: SHIP[0], stern: [541.8, -876.4], long: 309.6, beam: 36, masts: [[49.4, 58.4], [229.9, 57.4]], funnels: [[91.6, 46.3], [135.4, 45.1], [178.8, 42.6]] };
/** the fireworks: 1190 m off by the time between flash and bang in his three clips; their barge under the lowest of them, at 138.2 degrees */
export const FIRE = { far: 1190, az: 138.2 };
export const seen = (az, el, far) => { const a = az * Math.PI / 180; return [STOOD[0] + Math.sin(a) * far, ground(...STOOD) + EYE + Math.tan(el * Math.PI / 180) * far, -(STOOD[1] + Math.cos(a) * far)]; };
/** how far a light of the far shore is taken to be (a guess): the port's amber ones on their masts behind the park, the others at the water's edge */
export const shoreAt = (az, el, amber) => (az < 141 ? (amber ? 2100 : 950) : amber ? (el > 0.9 ? 1700 : 900) : az > 165 ? 700 : 820);
/** the bridge to the west: the middle of its deck from the park's side to the port's */
export const SPAN = [[(BRIDGE[0][0] + BRIDGE[1][0]) / 2, (BRIDGE[0][1] + BRIDGE[1][1]) / 2], [-565, -220]];

/* ── lamps: posts of 4.2 m with a round head. `src`: 'ray' along a line of sight of IMG_3541, 3544, 0235 or 1370, the distance by the post's height there · 'eye' along the path as IMG_1363–1365 and 1369 have them, 30 m apart */
export const LAMPS = [
  [38, 37.5, 'ray'], [-49.2, 32, 'ray'], [-6, 26, 'ray'], [-41, 60, 'ray'], [21, 17.5, 'ray'], [8.5, -3.8, 'ray'], [23, -12, 'ray'], [12, 30.5, 'ray'], [-14, 20, 'ray'], [-24, 30, 'ray'], [48, 26, 'ray'],
  [-236, -1, 'eye'], [-207, -9.6, 'eye'], [-178, -16.5, 'eye'], [-149, -24.5, 'eye'], [-119, -31.5, 'eye'], [-90, -37.5, 'eye'], [-60, -42, 'eye'], [-31, -45, 'eye'], [0, -46, 'eye'], [27, -42, 'eye'], [49, -26, 'eye'], [57, 8, 'eye'],
  [-60, 42, 'eye'], [-95, 24, 'eye'], [-130, 27, 'eye'], [-165, 41, 'eye'], [-190, 62, 'eye'],
].map(([E, N, src]) => ({ E, N, src }));

/** where he may walk: the park, but for the water's edge and the tower */
export const DECK = 4.4;
export function walk(E, N) { if (PIERS.some(p => inside(p, E, N))) return DECK + 0.02; if (Math.hypot(E, N) < 3.1) return null; const g = ground(E, N); return g < 3.0 || E < -240 || N > 74 || (N < 0 && g < 3.9 && E < 40) ? null : g + 0.05; }
export const BOUNDS = { x0: -238, x1: 66, z0: -73, z1: 72 };
const at = (E, N, h, p = 0, eye = EYE) => [E, +(ground(E, N) + eye).toFixed(2), -N, h, p];
export const views = () => ({
  'bo-nuoc': { name: 'Bên bờ nước', pose: at(...STOOD, 147, 5) },
  'ghe-dong': { name: 'Ghế đá phía đông', pose: at(58.6, 0.5, 270, 3, 1.2) },
  'ghe-bac': { name: 'Ghế đá phía bắc', pose: at(-27.0, 49.0, 154, 5, 1.2) },
  'loi-di': { name: 'Lối đi ven nước', pose: at(-210, -12.5, 146, 2) },
  'bai-co': { name: 'Bãi cỏ dưới hải đăng', pose: at(-22, -50, 24, 11) },
  'tren-doi': { name: 'Trên đồi', pose: at(-5, -7, 150, 2) },
});
