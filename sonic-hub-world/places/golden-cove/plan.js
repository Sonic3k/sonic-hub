/* The lawn over Golden Cove, Rancho Palos Verdes, as measured: the height model of the U.S. Geological Survey (relief.js); the road, the car park, the walk, the trails and the belts of shrubs from the public
   aerial picture and OpenStreetMap; where he stood, solved from his pictures (EVIDENCE.md). Here places are written [E, N]: metres east and north of 33.7548 N, 118.4146 W; the engine's own axes are
   x = E, z = −N, y = metres above the sea. */
import { RELIEF } from './relief.js';
import { reliefOf } from '../../engine/coast.js';

/* ── the ground ── */
export const { grid, inGrid, ground } = reliefOf(RELIEF, ['near', 'south', 'north', 'coast', 'hills']);
export const SEA = 0.95;                                             // the water's level in the same heights
export const HORIZON = 13800;                                        // where the sea ends for an eye 51 m over it (the flat sheet stops there: its edge stands as low as the round earth's)
export const inside = (P, E, N) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > N) !== (P[j][1] > N) && E < (P[j][0] - P[i][0]) * (N - P[i][1]) / (P[j][1] - P[i][1]) + P[i][0]) c = !c; return c; };
export const near = (L, E, N) => { let d = 1e9; for (let i = 1; i < L.length; i++) { const [a, b] = L[i - 1], [c, e] = L[i], u = c - a, v = e - b, t = Math.max(0, Math.min(1, ((E - a) * u + (N - b) * v) / (u * u + v * v || 1))); d = Math.min(d, Math.hypot(E - a - t * u, N - b - t * v)); } return d; };

const BOX = new WeakMap();
/** the same, but no farther than `m`: a line whose whole box lies farther off is not looked at piece by piece */
export const nearBy = (L, E, N, m) => { let b = BOX.get(L); if (!b) BOX.set(L, b = [Math.min(...L.map(p => p[0])), Math.min(...L.map(p => p[1])), Math.max(...L.map(p => p[0])), Math.max(...L.map(p => p[1]))]); return E < b[0] - m || N < b[1] - m || E > b[2] + m || N > b[3] + m ? m : Math.min(m, near(L, E, N)); };
/** a closed outline as a line */
export const ring = P => { if (!RING.has(P)) RING.set(P, [...P, P[0]]); return RING.get(P); }; const RING = new WeakMap();

/* ── the road, the half-round car park and the walk ── */
export const ROAD = { w: 7.6, line: [[96, -22], [75, -15], [60, -9.5], [45, -4], [37.5, -0.5], [30, 4], [22, 9.5], [14, 15.5], [7, 22], [0, 29.5], [-6, 37], [-11, 45], [-15, 53], [-18.5, 62], [-21.5, 71], [-24, 80], [-25.6, 90], [-26, 100], [-25.6, 110], [-24, 120], [-21.3, 130], [-17.5, 140], [-12.3, 150], [-2.6, 162], [10, 174], [32, 194], [60, 217], [98, 249]] };
/** the kerb at the heads of the stalls, from its south end round to its north end */
export const RIM = [[-45.5, 62], [-50, 65.5], [-53, 69], [-55.5, 73], [-57.5, 77], [-59.3, 82], [-60.5, 87], [-61.2, 93], [-61.6, 99], [-61.4, 105], [-60.8, 110], [-59.5, 115], [-57.5, 120], [-55, 124.5], [-52.5, 127.5]];
export const PARK = [...RIM, [-49, 127], [-46.5, 129.5], [-45.5, 131.5], [-46.4, 134.5], [-47, 138], [-42, 138], [-41, 136.6], [-37, 136.2], [-29.3, 136.6], [-26.4, 128], [-31, 127.8], [-37.5, 127.5], [-41.5, 124.5], [-44.5, 119.5], [-46.8, 113.5], [-48.2, 107], [-48.6, 101], [-48.4, 95], [-47.3, 89], [-45.3, 83], [-42.3, 77.5], [-39, 73.8], [-35, 72], [-30.5, 72.6], [-26.6, 73.6], [-23.6, 63.2], [-27, 63.7], [-38.5, 62.3], [-39.5, 57.6], [-44.6, 59.6]];
export const ISLAND = [[-31.6, 127], [-37.3, 126.8], [-41, 124], [-44, 119.2], [-46.2, 113.3], [-47.6, 107], [-48, 101], [-47.8, 95], [-46.7, 89.2], [-44.8, 83.3], [-41.9, 78], [-38.7, 74.5], [-35, 72.7], [-31, 73.2], [-31, 76], [-33.3, 82], [-34.6, 89], [-35.4, 96], [-35.6, 103], [-35.1, 110], [-34.1, 117], [-32.6, 124]];
/** the concrete walk: along the road south of the car park, and along the island */
export const WALKS = [[[62, -17.6], [52, -13.4], [45, -10.5], [40, -8], [35, -5.5], [30, -3], [25, 0], [20, 3], [15, 6.3], [10, 10], [5, 14.3], [0, 19], [-4.5, 24], [-9, 29.5], [-13, 35], [-17, 41], [-20, 47], [-22.5, 54], [-24.6, 60.5], [-25.4, 63.6]], [[-28.6, 73.4], [-29.8, 77], [-31.6, 82.5], [-32.9, 89], [-33.7, 96], [-33.9, 103], [-33.5, 110], [-32.4, 117], [-31, 124], [-30, 128.4]]];
export const WALK = 2.3;
/** the low clipped hedge between the walk and the road (IMG_3476), in short lengths with gaps */
export const HEDGE = [[-22, 57.3], [-20, 51.5], [-17.5, 46], [-14, 40.5], [-10, 35], [-5.5, 29.5], [0, 23.2], [5, 17.5], [10, 12.5], [15, 8], [20, 4.2], [25, 1], [30, -2], [35, -4.4], [40, -6.8], [45, -9]];
export const HEDGE2 = [[-27, 74.6], [-29.5, 82], [-31, 89], [-31.8, 96], [-32, 103], [-31.7, 110], [-30.8, 117], [-29.6, 124]];

/* ── the stalls ── */
export const STALL = { pitch: 2.75, long: 5.2, gap: 0.42 };          // two white lines between one stall and the next (IMG_3491, 3492)
/** his car, and the two beside it as IMG_3492 has them: its middle, the way its nose points (from north, clockwise) */
export const CARS = [
  { id: 'xe-anh', at: [-49.6, 67.5], turn: 226.3 }, { id: 'xe-trai', at: [-47.45, 65.2], turn: 223.5, kind: 2, colour: '#d9dad8' }, { id: 'xe-phai', at: [-51.45, 70.25], turn: 229, kind: 0, colour: '#17191c' },
];
/** the rail between the path and the shrubs: two pipes on posts; open where the trail to the edge goes through */
export const RAILS = [[[-47.4, 60.1], [-52.2, 64.4], [-55.7, 69], [-58.2, 73.5], [-60.2, 78.3], [-61.6, 82.8]], [[-62.3, 86.2], [-62.9, 90], [-63.3, 96], [-63.4, 102], [-63.1, 108], [-62.1, 113.4], [-60.4, 118.7], [-58.1, 124], [-55, 128.9], [-51.4, 132.2]]];

/* ── what grows ── */
/** the belts of dense shrubs: the big one south of the stalls, the one west of them, the one by the walk where he looked at Catalina */
export const BELTS = {
  nam: [[-28.2, 43.3], [-28.6, 37.7], [-33.8, 34.8], [-40, 37.3], [-51.3, 45.4], [-61.3, 54.2], [-67.3, 61.5], [-68.2, 71.5], [-67.8, 80], [-62.6, 81.2], [-60.6, 77.6], [-58.7, 73.2], [-56.2, 68.7], [-52.6, 63.9], [-47.6, 59.2], [-40.6, 57], [-37.4, 53.4]],
  tay: [[-72.5, 108.5], [-70.5, 114], [-66.3, 118.5], [-65.5, 126], [-65, 142], [-49, 142], [-49, 135.4], [-51.2, 133], [-55.4, 129.4], [-58.6, 124.2], [-60.9, 118.9], [-62.6, 113.5], [-63.6, 108], [-63.9, 102], [-63.8, 96], [-63.4, 90], [-63, 87.4], [-70.5, 88], [-72.3, 94], [-72.8, 101]],
  dong: [[5.6, 1.2], [6.8, 4.0], [8.6, 4.4], [12, 1.2], [17, -2.2], [22, -4.8], [28, -7.2], [35, -10.2], [46, -15.5], [58, -21.5], [58, -27], [34, -25.5], [24, -21.5], [16, -15.8], [11, -10], [6.8, -5]],
};
/** the shrubs' height over the ground, belt by belt: over the one west of the stalls he looked out to sea, its heads all under that line (IMG_3485, 3486), a little higher at its north end (IMG_3475); the big one stands
    against the sky from the stalls (IMG_3492); the one by the walk is at the left of IMG_3480 */
export const shrubHeight = (id, N) => (id === 'dong' ? 1.05 : id === 'tay' && N > 122 ? 0.95 : 0.8);
/** the grass, green in December; bare earth on the trails (IMG_3478 to 3490) */
export const LAWNS = [[[-31.5, 62], [-27, 63], [-24, 53], [-20.6, 45.4], [-23, 43.8], [-27.5, 51], [-31.6, 59]], ISLAND, [[-25, 42], [-20, 36.6], [-14, 30], [-9, 23.6], [-4, 17.6], [0, 13], [5, 8.4], [6, 1], [7, -5], [11, -10], [16, -16], [4, -17.4], [-6, -16.8], [-10, -11.6], [-13, -10], [-11.4, -4.5], [-12, 0], [-20, 7.6], [-23, 9.5], [-23, 15.4], [-30.6, 18.2], [-33, 22.6], [-34, 31], [-28.4, 35.6]],
  [[-38.3, 62], [-31.5, 61.9], [-31.6, 59], [-27.5, 51], [-23, 43.8], [-25, 42], [-30, 46.5], [-36.5, 54]], [[4, 12.4], [10, 6.9], [16, 3.2], [24, -2], [34, -6.4], [45, -11.8], [45, -14.4], [30, -9], [20, -3.6], [12, 0.6], [7, 4.8], [5, 8.4]]];
export const TRAILS = [[[-46.4, 60.9], [-51.2, 64.9], [-54.4, 69], [-56.9, 73.3], [-58.9, 77.7], [-60.6, 83], [-61.8, 90], [-62.3, 96], [-62.4, 102], [-62, 108], [-61, 113.5], [-59.2, 118.7], [-56.6, 124], [-53.4, 128.8]], [[-38, 57], [-33, 50], [-27, 43.5], [-20, 36], [-14, 29.5], [-9, 23], [-4, 17], [0, 12.5], [5, 8], [10, 4.5], [15, 1.5], [20, -2], [25, -5], [35, -9], [45, -14]], [[-27, 41], [-30, 36], [-35, 33.4], [-41, 35.6], [-49, 41], [-58, 48.6], [-65, 55], [-70, 62], [-70.6, 72], [-71, 80], [-75, 88], [-76, 96], [-73.6, 107], [-69, 117.5], [-67.4, 126], [-67, 134]], [[-62, 84.4], [-66, 84], [-71, 82]], [[-35, 33.4], [-33, 24], [-29, 18.5], [-22, 13.4], [-19, 8], [-12, 0.6]], [[-37, 127], [-37.4, 118], [-40, 110], [-43.6, 101], [-42, 92], [-38, 82], [-34.5, 73]]];
/** two tufts of dry grass on the lawn before him: where IMG_3478 and IMG_3483, taken from two places, see them */
export const TUFTS = [[-21.3, 19.7, 0.44], [-21.3, 21, 0.4]];
/** flat stones lying in the grass: where IMG_3489 sees them */
export const STONES = [[-32.2, 27.1, 0.24], [-35.8, 28.2, 0.3], [-36.4, 29.9, 0.32], [-29.7, 33.8, 0.3], [-29, 34.1, 0.22], [-34.5, 29.1, 0.2]];
/** the tall weed among dry stalks at the walk's edge: IMG_3479 */
export const WEED = [-8.3, 25.6, 1.4];
/** thin stakes at the edge, each where lines of sight put it: from IMG_3480 and 3490, from IMG_3479, from IMG_3478 and 3483 */
export const STAKES = [[-6.3, -8.3], [-14.5, 6.8], [-25, 19.1]];
/** the park's board: IMG_3476 and 3477 (left blank) */
export const BOARD = { at: [-30, 62.3], turn: 157 };

/** rocks out in the water, each found where the line of sight of IMG_3480 or IMG_3475 meets the sea: [E, N, across] */
export const SKERRIES = [[6.8, -776, 12.2], [-135.5, -351.6, 8.6], [-93.9, -316.7, 16], [-75.4, -369.5, 3.4], [-77.3, -353.5, 2.5], [-95.7, -373.2, 2.6], [-19.6, -323, 14], [-35.3, -318.7, 16], [-54.1, -332.8, 14], [-67.8, -334.1, 7.8], [-328.2, 280.3, 7.6], [-325, 298.2, 4.9], [-249.1, 194.8, 9.6], [-254.7, 163.3, 5.9], [-257.6, 188.4, 4.7], [-348.7, 354.1, 12], [-311.9, 354, 12], [-309.3, 387.5, 11]];

/* ── where he may walk: the car park, the walk, the lawns, the trails to the edge; not into the shrubs, over the rail, out on the road or over the cliff ── */
/** the high ground: along the road's side by the hedge, along the sea's side a metre back from where the measured ground drops */
export const HIGH = [[44, -8.3], [35, -4], [30, -1.6], [25, 1.4], [20, 4.6], [15, 8.3], [10, 12.8], [5, 17.8], [0, 23.5], [-5.5, 29.8], [-10, 35.3], [-14, 40.8], [-17.5, 46.3], [-20, 51.8], [-22, 57.6], [-23.4, 63], [-26.4, 74], [-29, 82], [-30.6, 89], [-31.4, 96], [-31.6, 103], [-31.3, 110], [-30.4, 117], [-29.2, 124], [-28.4, 130], [-29.6, 136], [-41, 136], [-42.6, 137.4], [-46.4, 137.4], [-46, 134], [-47.6, 132.6], [-51.4, 133.4], [-66.2, 134], [-67.2, 125], [-69.4, 118.4], [-74.4, 113], [-76.2, 107], [-76, 103], [-79.4, 96], [-78.6, 90], [-74.6, 85.6], [-73.6, 82], [-72, 78], [-72.4, 73.6], [-70.8, 69], [-70.4, 62.6], [-68, 58.6], [-66.4, 53.8], [-62.2, 48.4], [-54.6, 41.2], [-50.8, 36], [-46.4, 35], [-41.4, 34.6], [-38.2, 31.6], [-37.6, 28.4], [-35, 25], [-34, 22], [-31.4, 18.4], [-24.2, 15.4], [-24, 9.4], [-20.4, 7.2], [-12.7, 0.2], [-12.2, -5], [-13.6, -10.4], [-10.4, -12], [-5.8, -17.2], [4, -18], [12.4, -16.2], [17, -16.8], [24, -22.6], [34, -26], [44, -30]];
const park = (E, N) => inside(PARK, E, N), paved = (E, N) => park(E, N) || WALKS.some(w => nearBy(w, E, N, 4) < WALK / 2);
/** nearer than this to a car's middle line he does not come */
const car = (E, N) => CARS.some(({ at, turn, kind }) => { const a = turn * Math.PI / 180, x = E - at[0], y = N - at[1], l = x * Math.sin(a) + y * Math.cos(a), s = x * Math.cos(a) - y * Math.sin(a); return Math.abs(l) < 2.42 + (kind === 2 ? 0.05 : 0) + 0.3 && Math.abs(s) < 0.92 + 0.3; });
export const LIFT = 0.05;                                            // the paved ground lies this much over the measured one
/** the height he stands at, or null where he may not go */
export function walk(E, N) {
  if (!inside(HIGH, E, N)) return null;
  for (const k in BELTS) if (inside(BELTS[k], E, N) || nearBy(ring(BELTS[k]), E, N, 2) < 0.2) return null;
  if (RAILS.some(r => nearBy(r, E, N, 2) < 0.4) || car(E, N) || Math.hypot(E - BOARD.at[0], N - BOARD.at[1]) < 0.75) return null;
  return ground(E, N) + (paved(E, N) ? LIFT : 0);
}
export const isPaved = paved;
export const BOUNDS = { x0: -80, x1: 44, z0: -138, z1: 30 };

const E0 = 1.55, on = (E, N, eye = E0) => +((walk(E, N) ?? ground(E, N)) + eye).toFixed(2), at = (E, N, h, p, eye) => [E, on(E, N, eye), -N, h, p];
/** the places he can be put (made when asked for: the ground is read then) */
export const views = () => ({
  'bai-co': { name: 'Bãi cỏ', pose: at(-10, 25, 238.8, 1.4) },
  'catalina': { name: 'Nhìn ra Catalina', pose: at(4, 8, 188.7, 1.5) },
  'lan-can': { name: 'Bên lan can', pose: at(-62.95, 100, 239.8, -1) },
  'vach-bac': { name: 'Vách đá phía bắc', pose: at(-53.3, 129.9, 309.3, 3) },
  'xe': { name: 'Chỗ đậu xe', pose: at(-46.0, 70.35, 236.6, -6.9, 1.5) },
});
