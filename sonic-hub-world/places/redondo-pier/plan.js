/* Redondo Beach's pier as measured: the ground from the height model of the U.S. Geological Survey (relief.js), the decks and what stands on them from OpenStreetMap and the public aerial picture, and where he stood,
   how high each roof, mast and lamp is, solved from his own pictures of 31/7/2021 and 15/7/2022 (EVIDENCE.md). Places are written [E, N]: metres east and north of 33.8395 N, 118.3925 W; the engine's own axes are
   x = E, z = −N, y = metres above the sea's zero (NAVD88). The far land is the Esplanade's, a mile to the south: its point lies at OFF from this one. */
import { RELIEF as OWN, EDGE as NEAR } from './relief.js';
import { RELIEF as THEIRS } from '../esplanade/relief.js';
import { reliefOf } from '../../engine/coast.js';
import { inside, near, eastAt } from '../../engine/laid.js';
import { rng } from '../../engine/tex.js';
/** the water's edge at 0.9 m from south to north: relief.js's, and past its south end what the wider model of the coast gives */
const EDGE = [[143, -800], [146.2, -760], [147.8, -720], [152.5, -680], [158, -640], [165.8, -600], [171.8, -560], [176.8, -520], [177, -500], ...NEAR];
export { EDGE, inside, near, eastAt };

export const OFF = [212.9, -1475.3];
const moved = THEIRS.filter(g => ['pho', 'pv', 'monica'].includes(g.id)).map(g => ({ ...g, x: g.x + OFF[0], n: g.n + OFF[1] }));
const model = reliefOf([...OWN, ...moved], ['gan', 'cang', 'pho', 'pv']); export const { grid, inGrid } = model;
let day = '2021-07-31';
/** the beach south of the pier as it lay on 15/7/2022: the sand's crest and the feet of the flags stand six metres farther out than the height model has them (IMG_0878, 0881) */
const outAt = N => (day === '2022-07-15' ? 6 * Math.max(0, Math.min(1, (-62 - N) / 14, (N + 480) / 80)) : 0); export const out = (E, N) => (E > 90 && E < 176 ? outAt(N) * Math.min(1, (176 - E) / 22) : 0);
/** how high the ground lies there */
export const ground = (E, N) => model.ground(E + out(E, N), N);
/** the two days, and how high the water stood at his minutes (measured at Santa Monica by NOAA) */
export const DAYS = { '2021-07-31': { sea: 1.0 }, '2022-07-15': { sea: 0.7 } };
export const SEA = 1.0, HORIZON = 5900;                               // (the flat sheet ends where its edge stands as low as the round earth's, for an eye 9 to 11 m over it)

/* ── the decks ── */
export const TOP = 7.5, ROOT = 5.8, PARK = 9.62, LIFT = 0.05;
/** the concrete deck: the terrace round the restaurant, the north arm, the wide corner, the south-west leg */
export const CONC = [[13.2, 156], [20.2, 145], [13.2, 127.5], [10.7, 128], [7.2, 128.5], [3.7, 126.5], [0.7, 120], [-5.76, 118.04], [-13.92, 97.88], [-10.4, 92], [-12.3, 84], [-10.8, 81], [-6.8, 79], [-8.3, 73], [-10.8, 71.5], [-12.3, 64], [-13.3, 60], [-15.5, 58.5], [-17.5, 51], [-24.3, 30], [-35.5, 10.2], [-16, 2], [-13, -10.7], [-9.6, -22.7], [-11, -23.7], [-9, -31], [-7.3, -31.7], [-4, -45.3], [-0.3, -56], [0.7, -63.3], [4, -70], [7.7, -83.3], [8.7, -88.7], [20.7, -84.6], [15.4, -69.3], [12.7, -62], [10, -49.3], [8, -36], [5.4, -30], [3.7, -20], [2, -19.3], [1.7, -15.3], [3.4, -12], [5.4, -6.3], [13, -9.7], [18.4, 0.7], [7.7, 5], [-5.3, 36], [-6.3, 40], [-6.1, 45], [-3.8, 46], [-0.3, 59], [2.7, 67], [5.7, 77], [9.7, 87], [13.7, 96], [18.2, 106], [20.7, 115], [23.7, 123], [30, 124.5], [35.7, 111.3], [73.75, 126.05], [67.35, 140.2], [68.8, 140.7], [68.5, 144.0], [65.65, 143.9], [53.4, 171], [48.7, 171]].reverse();
/** the two older arms that lead back to the land, and the platform they start from: [edge on one side, edge on the other] and the deck's height along them */
export const MID = { n: [[18.4, 0.7], [18.7, 3.3], [26, 0.3], [25.7, -2.3], [32.7, -5.0], [37, -6.2], [66, -15.4], [69.5, -14.5], [81.5, -19.0], [88, -20.6], [96.6, -24.0], [108, -28.4]], s: [[13, -9.7], [12.7, -12.3], [19.4, -15.3], [20.4, -12.7], [27.4, -15.7], [27.7, -17.7], [34, -20.7], [43.4, -22.7], [41.7, -29.3], [62.7, -37], [73.1, -41.5], [92.5, -47.7], [104, -52]] };
export const SUD = { n: [[15.4, -69.3], [17.3, -70], [40, -63.5], [73.1, -53.8], [92.5, -47.7], [104, -44]], s: [[20.7, -84.6], [62.7, -72.7], [71.5, -70.8], [80, -68], [104, -61]] };
export const PLAT = [[104, -28], [131, -30], [133, -36], [148, -33], [167, -31], [173, -43], [178, -64], [110, -83], [108.5, -78.2], [80.5, -85.6], [78, -84], [72.3, -67.7], [90, -62], [104, -58]];
const line = (L, e) => { let p = L[0], q = L[1]; for (let i = 1; i < L.length; i++) { p = L[i - 1]; q = L[i]; if (e <= q[0]) break; } return p[1] + (q[1] - p[1]) * Math.max(0, Math.min(1, (e - p[0]) / ((q[0] - p[0]) || 1e-9))); };
/** the older arms lie lower: from the concrete they come down to the land's level (his picture of 19:20 has their floors at 5.6 m to 5.9 m) */
export const midY = E => (E < 17 ? TOP : E > 40 ? ROOT - 0.1 : TOP - (TOP - ROOT + 0.1) * (E - 17) / 23);
export const sudY = E => (E < 22 ? TOP : E > 78 ? ROOT : TOP - (TOP - ROOT) * (E - 22) / 56);
export const onMid = (E, N) => E >= 13 && E <= 108 && N < line(MID.n, E) && N > line(MID.s, E);
export const onSud = (E, N) => E >= 15.4 && E <= 104 && N < line(SUD.n, E) && N > line(SUD.s, E);
export { line as northOf };

/* ── the car park over the beach, and the walk below it ── */
/** its west rail: a line through R0 at this bearing; he stood 1.5 m inside it at 19:20. Posts, timber posts and the steel drum along it, metres from R0 toward the south-east, as IMG_7557 has them */
const B = 156.19 * Math.PI / 180; export const RAIL = { at: [76.77, 129.58], u: [Math.sin(B), Math.cos(B)], from: -40, to: 82, kerb: 10.0, h: 0.69, bay: 1.77 };
export const rail = (d, off = 0) => [RAIL.at[0] + RAIL.u[0] * d - RAIL.u[1] * off, RAIL.at[1] + RAIL.u[1] * d + RAIL.u[0] * off];   // (off: to the land's side)
export const offRail = (E, N) => { const x = E - RAIL.at[0], y = N - RAIL.at[1]; return [x * RAIL.u[0] + y * RAIL.u[1], -(x * RAIL.u[1] - y * RAIL.u[0])]; };
/** the flat top: from the rail to the marina side, from its north end to the shops */
export const DECK = [rail(-38, 0.2), rail(80, 0.2), [128, 62], [135, 96], [131, 100], [96.5, 171.5], [80.5, 164.5], [79.5, 167]];
/** wooden steps from the lower walk up to it: seven, a landing, five (the map) */
export const STEPS = { w: 1.7, foot: [67.9, 142.4], turn: [71.4, 141.2], head: [73.6, 137.4], rise: PARK - 7.52 };
/** the lower walk along the car park's foot, from the terrace to the land's end of the pier: its middle and its width */
export const WALK = { w: 3.4, line: [[72.6, 129.5], [77, 121], [81.2, 112], [85.4, 102], [89.2, 92.6], [93.6, 82], [97.6, 72.4], [101.6, 62.6], [105.8, 52.6], [110.2, 42.6], [114.4, 33], [118.8, 23], [123, 13], [127.2, 3.4], [131.4, -6.6], [135.4, -16], [139, -24], [141, -32]] };
export const walkY = N => { const L = [[130, 7.5], [122, 7.35], [114, 7.05], [105, 6.6], [92, 6.3], [80, 6.1], [60, 6.05], [20, 6.0], [-20, 5.9], [-34, 5.8]]; let i = 1; while (i < L.length - 1 && N < L[i][0]) i++; const [a, y] = L[i - 1], [c, e] = L[i]; return y + (e - y) * Math.max(0, Math.min(1, (a - N) / (a - c))); };

/* ── on the pier ── */
/** lamps: those on the wide corner and its south side as IMG_7557 has them, those on the sea's side from the aerial picture; the rest set in the same step */
export const LAMPS = [[6.5, 7.1], [3.0, 15.4], [-1.0, 24.8], [-5.0, 34.4], [-7.0, 43.2], [-9, -0.8], [-17.8, 3.2], [-24.8, 6.3], [-34.7, 10.4], [-28.9, 19.4], [-23.5, 31.0], [-18.9, 44.8], [-10.0, 91.7], [-10.9, 104.6], [-8.2, 111], [-5.4, -37.6], [-1.0, -52.3], [2.9, -66.6], [8.9, -87.8], [9.6, -48.5], [5.0, -29], [14.8, -69], [33.3, -5.8], [43, -23.4], [92, -46.9], [36.9, 112.6], [72.46, 125.9, 0.4], [63.3, 122.75, 0.4], [50, 169], [15, 154.4]];
/** and along the lower walk: the first two as IMG_7557 has them */
export const LOW_LAMPS = [[79.0, 113.4], [82.9, 105.0], [90.4, 85.6], [98.4, 66.8], [106.6, 47.4], [114.8, 28], [123, 9], [131, -10]];
/** the sails, in pairs side by side: [middle, half length along the deck, half width, bearing of its long side, which of the two stands high at the near end] */
export const SAILS = [[[15.6, 107], 3.9, 3.0, 22, 0], [[10.6, 91], 4.6, 3.0, 22, 0], [[-0.6, 65.5], 4.6, 3.2, 21, 0], [[-5.0, 52.2], 3.9, 3.0, 21, 0], [[-9.6, 67.6], 4.6, 2.2, 21, 1], [[-15.2, 55], 3.9, 2.2, 21, 1], [[0.9, -23.4], 3.6, 3.0, -15, 0], [[3.3, -37.4], 3.9, 2.6, -15, 0], [[-8.4, -27.4], 3.8, 1.8, -15, 1], [[-2.6, -8], 5.2, 4.4, -15, 0]];
/** benches and round tables that the aerial picture has as dots on the deck: [E, N], and the way a bench looks */
export const TABLES = [[7.7, 116], [5.7, 109], [2.7, 103], [-0.3, 96], [-3.3, 88.5]];
export const BENCHES = [[5.7, 124, 200], [-4.3, 114, 290], [-6.8, 107, 290], [-9.3, 100, 290], [-8.8, 83, 290], [-9.3, 69, 290], [-14.3, 54.5, 290], [-12.8, 45, 290], [-19.3, 34, 290], [-22.6, 27, 290], [-9.3, 35, 110], [-5.3, 26, 110], [-1.3, 17, 110], [2.7, 8, 110], [-6.9, -20, 250], [3.4, -52, 70], [6.2, -62, 70]];
/** groups of old timber posts standing up through the rail: at the corner by which he stood on 31/7/2021 (IMG_7559), and along the sails */
export const POSTS = [[[-13.88, 97.84], 'fir'], [[-13.68, 97.37], 'fir'], [[-13.99, 97.50], 'fir'], [[-12.50, 96.87], 'grey'], [[-33.5, 9.6], 'grey'], [[-32.8, 9.2], 'grey'], [[8.4, -88.2], 'grey'], [[9.2, -88.2], 'grey'], [[-2.9, 48.0], 'grey'], [[-2.7, 48.7], 'grey'], [[0.4, 59.4], 'grey'], [[0.7, 60.1], 'grey'], [[2.7, 68.4], 'grey'], [[3.0, 69.1], 'grey'], [[6.4, 78.4], 'grey'], [[6.7, 79.1], 'grey'], [[13.0, 94.2], 'grey'], [[13.3, 94.9], 'grey'], [[18.0, 105.4], 'grey'], [[36.3, 111.9], 'white'], [[36.9, 112.2], 'white'], [[64.8, 123.3], 'white'], [[63.7, 123.0], 'white'], [[69.05, 124.55], 'grey'], [[68.68, 124.41], 'grey'], [[68.24, 124.22], 'grey'], [[73.6, 126.32], 'grey'], [[73.24, 126.2], 'grey'], [[72.88, 126.05], 'grey'], [[72.06, 125.75], 'grey'], [[71.77, 125.62], 'grey']];

/* ── the buildings on it ── */
/** the restaurant by the pier's north end: the map's outline, its height from the map */
export const HOUSE = { y: TOP, h: 7.6, P: [[65.4, 127.5], [36.4, 114.9], [34, 120], [31.6, 119], [25.6, 132.3], [27.8, 133.4], [26.3, 136.8], [32.8, 139.9], [30.7, 144.7], [40.7, 149.2], [41, 151], [46, 154], [53.5, 153.9], [56.2, 148.1], [57.8, 148.7], [60, 143.6], [61.4, 144], [64, 138], [65.5, 132], [63.8, 131.2]] };
/** the row along the middle arm, west to east, on its north face: from E to E, how deep it goes, and what stands on it (heights read off IMG_7557) */
export const ROW = { a: [36.0, -6.9], b: [96.4, -25.3] };
export const face = (E, back = 0) => { const [a, n] = ROW.a, [c, e] = ROW.b, l = Math.hypot(c - a, e - n), t = (E - a) / (c - a); return [E + (e - n) / l * back, n + (e - n) * t - (c - a) / l * back]; };   // (back: metres behind the face, to the south)
/** the tower with the eight-sided roof */
export const TOWER = { at: [83.0, -26.4], r: 6.9, eave: 14.0, glass: [12.0, 13.9], skirt: [10.2, 12.0], cap: 16.18, top: 17.14 };
/** what else stands there: [outline, foot, head, kind]; the map's outlines (heights: the map's, or what his picture has) */
export const TUDOR = [[80, -37], [99, -43.2], [105.4, -49.6], [103.4, -56.6], [96, -52.6], [92.8, -47.2], [75.2, -40.6], [76.8, -36.4]];
export const SHOPS = [[[46.7, -24.3], [44.6, -29.9], [73.2, -40.3], [75.4, -34.4]], [[17.6, -72], [17, -80], [78.2, -62], [75.4, -54.2]], [[78.6, -55.0], [80.8, -61.0], [100, -55.4], [98.4, -49.6]]];
export const BLOCKS = [[[72.6, -70], [79.2, -85], [102.6, -78.3], [103.2, -80.2], [110.8, -78], [107.4, -68], [102.4, -69.6], [100, -62]], [[107, -36], [109, -32], [128.6, -26.2], [133.4, -36.4], [117, -43], [104.6, -39.6]]];
/** the long house on the beach's edge south of the pier's root, by which he stood on 15/7/2022: its south face from its west end to the land (IMG_0878: seven posts 4.7 m apart, then a second part set back a little;
    heights read off that clip, those of its north side off IMG_7557) */
export const LONG = { a: [116.9, -82.8], u: [0.9631, 0.2695], bay: 4.71, bays: 12, back: 7, deep: 21.9, floor: 5.66, mid: 8.32, roof: 11.4, upper: 15.4, wall: 5 };   // (wall: from this post on it stands on the white concrete wall, before it on piles; back: from this one on it is set back)
export const long = (s, off = 0) => [LONG.a[0] + LONG.u[0] * s + LONG.u[1] * off, LONG.a[1] + LONG.u[1] * s - LONG.u[0] * off];           // (off: out from the face, to the south)

/** the restaurant at the south-west corner of the pier's root, on piles over the water: a wall of dark posts and glass under a flat roof with deep eaves. Its south face from the west corner to the east one, how deep it goes
    (the aerial picture's roof, its leaning taken out), its floor, the wall's head, the roof's top and how far the eaves stand out: south and west, east (IMG_0878) */
export const RESTO = { a: [84.2, -95.4], turn: 15.1, long: 28, deep: 10, floor: 5.15, head: 8.1, roof: 8.72, over: [2.2, 1.3] };
const restoAt = (x, z) => { const t = RESTO.turn * Math.PI / 180; return [RESTO.a[0] + x * Math.cos(t) - z * Math.sin(t), RESTO.a[1] + x * Math.sin(t) + z * Math.cos(t)]; };   // (x along the face to the east, z behind it to the north)

/** the paved way behind the sand, from the pier's root south along the bank's foot (the aerial picture; the height model has it level at 6 m): its middle line, and how wide it is */
export const STRAND = { w: 8, line: [[172.5, -40], [178, -52], [184.5, -62], [185.5, -72], [185.5, -92], [187.5, -102], [190, -112], [192, -130], [193, -150], [196, -180], [199, -220], [204, -300], [208, -345]] };
/** how far east its middle lies at a northing */
export const strandAt = N => { const L = STRAND.line; if (N >= L[0][1]) return L[0][0]; for (let i = 1; i < L.length; i++) if (N >= L[i][1]) { const [a, n] = L[i - 1], [c, e] = L[i]; return a + (c - a) * (n - N) / (n - e); } return L[L.length - 1][0]; };

/** the ground round the timbers of the pier's root meets them level, and rises to its own height over the next few metres (east of them the lane under the terrace's wall climbs, the model's slope there taken for that wall) */
export const atRoot = (E, N, h) => { if (E < 150 || N > -26 || N < -72 || h < ROOT - 0.02) return h; if (E > 174 && E < 194 && N > -44) h = Math.min(h, 6.2 + (E - 174) * 0.09); const d = near([...PLAT, PLAT[0]], E, N), t = Math.max(0, Math.min(1, (d - 1.5) / 6)); return ROOT - 0.02 + (h - ROOT + 0.02) * t; };

/* ── the harbour ── */
/** the rocks: middle line, half width at the water, height; the beacon on the breakwater's end */
export const ROCKS = [{ w: 9.5, h: 4.6, line: [[-247.5, 161.5], [-257, 173], [-283, 193], [-331, 230], [-420, 299], [-535, 387], [-655, 480], [-746, 700], [-839, 924], [-849, 990], [-846, 1040]] }, { w: 8.5, h: 3.6, line: [[-160, 266], [-125, 249], [-92, 230], [-50, 207], [-18, 193], [8, 193], [32, 196]] }, { w: 5.5, h: 3.4, line: [[30, 199], [36, 182], [45, 171]] }, { w: 4.6, h: 1.9, line: [[-6, -850], [92, -845], [125, -839], [143, -839]] }];   // (the last: the jetty at the beach's far end, as the map has it)
export const BEACON = [-247.9, 165.6, 7.4];
/** what stands off the north arm, each on the line of sight his pictures have it on and as far as its waterline says (IMG_7558 and 7560, from the corner): from(bearing, metres) */
const from = (az, d) => { const a = az * Math.PI / 180; return [-10.9 + d * Math.sin(a), 102.6 + d * Math.cos(a)]; };
/** boats at their buoys behind the breakwater: a motor yacht of 18 m, a cruiser bow on, the long low barge, two farther off: [E, N, heading, length, kind] */
export const BOATS = [[...from(303.5, 520), 212, 18, 0], [...from(305.1, 645), 140, 11, 0], [...from(307.75, 615), 218, 22, 3], [...from(309.05, 760), 200, 12, 0], [...from(313.2, 560), 230, 9, 1]];
/** mooring buoys and floats, small and dark */
export const FLOATS = [[293.0, 248], [300.85, 229], [310.1, 216], [300.6, 411], [301.5, 456], [302.2, 489], [304.5, 627], [305.8, 640], [307.4, 557], [308.2, 500], [309.9, 461]].map(p => from(...p));
/** the inner mole's end: a block of concrete, a post with a board on it; dark birds along its back */
export const MARK = [...from(318.35, 215), 4.1, 6.6];
/** the point across the harbour's mouth: a restaurant under a broad hipped roof, another behind it with a green awning; palms and trees by their bearing in IMG_7560: [bearing, metres, height of the head] */
export const POINT = { inn: [[-367.8, 495.5], [-328.8, 507.4], [-334.8, 527.7], [-374.3, 517.2]], shed: [[-304.1, 506.2], [-269.4, 513.4], [-278.2, 539.4], [-310.2, 529.7]],
  palms: [[317.7, 506, 14.2], [317.95, 512, 13.0], [318.3, 520, 8.6], [318.5, 512, 13.2], [318.75, 516, 12.9], [318.98, 511, 12.4], [319.1, 519, 13.4], [319.8, 562, 12.2], [320.35, 560, 12.9], [320.95, 562, 12.3], [323.2, 512, 13.6], [323.45, 520, 11.8], [325.0, 535, 15.2], [325.3, 530, 15.8], [325.65, 528, 16.4], [326.6, 540, 14.6], [327.4, 545, 15.4]].map(([a, d, h]) => [...from(a, d), h]),
  trees: [[321.1, 520, 8.6, 4.6], [321.45, 527, 9.6, 4.4], [321.95, 520, 11.4, 4.6], [322.4, 526, 10.2, 4.2], [322.9, 519, 10.0, 4.0], [323.5, 528, 9.4, 4.2], [324.2, 556, 11.4, 5.4], [325.1, 552, 11.0, 5.0], [325.6, 548, 10.2, 4.8], [326.4, 552, 10.6, 5.0]].map(([a, d, h, r]) => [...from(a, d), h, r]) };
/** a tanker at anchor on the horizon, off El Segundo (IMG_7558 and 7560: bearing 303.4 to 304.4) */
export const TANKER = [...from(303.9, 11200), 200, 214];

/* ── the beach to the south, on 15/7/2022 ── */
const by = (az, d) => { const a = az * Math.PI / 180; return [153.7 + d * Math.sin(a), -84.6 + d * Math.cos(a)]; };   // (from where he stood)
/** the flags on the wet sand's edge: one by the long house, then two with a pair of crossed ones and a red board between them; the barrels in a row down the beach, some in a blue dress (IMG_0881; IMG_0878 has the first flag) */
export const FLAGS = [[122.5, -81.6], by(205.59, 37.7), by(216.6, 32)], CROSSED = by(212.67, 34.5), BOARD = by(211.48, 34.8);
export const BINS = [by(227.5, 4.1), [151.3, -96.3], [153.1, -100.4, 1], [155.6, -110.6], [157.4, -120.9, 1], [159.9, -129.3], [161.8, -135.9]];
export const still = (N, sea) => eastAt(EDGE, N) - (0.9 - sea) * (day === '2022-07-15' ? 8.5 : 18) - outAt(N);

/* ── where he may walk ── */
export const poly = (P, E, N) => inside(P, E, N);
const hole = P => { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9; for (const [x, y] of P) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); } return (E, N, m) => E > x0 - m && E < x1 + m && N > y0 - m && N < y1 + m && (inside(P, E, N) || near([...P, P[0]], E, N) < m); };
const rowHole = hole([face(35.6, -0.3), face(108, -0.3), face(104, 9.2), face(64, 8), face(36, 6.9)]), towerHole = (E, N, m) => Math.hypot(E - TOWER.at[0], N - TOWER.at[1]) < TOWER.r - 0.4 + m;
const solid = [hole(HOUSE.P), rowHole, towerHole, hole(TUDOR), ...SHOPS.map(hole), ...BLOCKS.map(hole), hole([restoAt(0, 0), restoAt(RESTO.long, 0), restoAt(RESTO.long, RESTO.deep), restoAt(0, RESTO.deep)]), hole([long(0, 0), long(57, 0), long(57, -LONG.deep), long(0, -LONG.deep)])];
const small = [...LAMPS.map(p => [p, 0.24]), ...LOW_LAMPS.map(p => [p, 0.2]), ...POSTS.map(([p]) => [p, 0.28]), ...TABLES.map(p => [p, 1.0]), ...BENCHES.map(([E, N]) => [[E, N], 0.62]), ...SAILS.flatMap(s => sailPosts(s).map(p => [p, 0.2]))];
/** the four corners of a pair of sails: posts stand there */
export function sailPosts([[E, N], a, b, deg]) { const t = deg * Math.PI / 180, u = [Math.sin(t), Math.cos(t)], v = [Math.cos(t), -Math.sin(t)]; return [[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([p, q]) => [E + u[0] * a * p + v[0] * b * q, N + u[1] * a * p + v[1] * b * q]); }
const EYE = 1.6, M = 0.32, rim = (P, E, N) => near([...P, P[0]], E, N);
const CONC2 = CONC, seaRim = (E, N) => { const d = rim(CONC2, E, N); if (d > 0.45) return true; return onMid(E, N) || onSud(E, N) || onMid(E + 0.6, N) || onSud(E + 0.6, N) || near(WALK.line, E, N) < WALK.w / 2 || (E > 50 && N > 140); };   // (at its edge there is the rail, but for where another deck goes on)
/** the cars on the car park's top: [along the rail, in from it, turned about?, colour, which], two rows; the black one beside him is where IMG_7557 has its nose, the rest a guess */
export const CARS = (() => { const G = rng(31), L = [[0.45, 2.7, 0, '#17191c', 'his']], COL = ['#d6d7d6', '#17191c', '#8d9196', '#4d535a', '#22344f', '#7d2a26', '#c3c4c0', '#31363b']; for (let i = -13; i < 29; i++) { const d = i * 2.62 + 2.95; if (Math.abs(d + 1.2) >= 5.2 && G() < 0.5) L.push([d, 3.3 + 0.3 * G(), G() < 0.8 ? 0 : 180, COL[G() * 8 | 0], [0, 1, 2, 2, 3][G() * 5 | 0]]); if (G() < 0.42) L.push([d, 27.2, G() < 0.5 ? 0 : 180, COL[G() * 8 | 0], [0, 1, 2, 2, 3][G() * 5 | 0]]); } return L.filter(([d, o]) => inside(DECK, ...rail(d, o))); })();
/** which step of the wooden stairs, or null */
export function stairAt(E, N) { const S = STEPS, seg = (a, b, y0, y1, k) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / l, uy = (b[1] - a[1]) / l, s = (E - a[0]) * ux + (N - a[1]) * uy, d = Math.abs((E - a[0]) * uy - (N - a[1]) * ux); if (s < -0.05 || s > l + 0.05 || d > S.w / 2 - 0.12) return null; return y0 + (y1 - y0) * Math.min(k, Math.floor(s / l * k) + 1) / k; }; const y0 = walkY(136), one = S.rise / 12; return seg(S.foot, S.turn, y0, y0 + one * 7, 7) ?? seg(S.turn, S.head, y0 + one * 7, y0 + one * 12, 5) ?? (Math.hypot(E - S.turn[0], N - S.turn[1]) < S.w / 2 ? y0 + one * 7 : null); }
let sea = SEA; export const setDay = d => { day = d; sea = DAYS[d].sea; };
/** what he stands on at [E, N], or null where he may not go */
export function walk(E, N) {
  const st = stairAt(E, N); if (st !== null) return st;
  for (const [p, r] of small) if (Math.abs(E - p[0]) < r && Math.abs(N - p[1]) < r) return null;
  const [d, off] = offRail(E, N); if (off > 0.42 && d > -37 && d < 79 && inside(DECK, E, N) && rim(DECK, E, N) > 0.35) return CARS.some(c => Math.abs(d - c[0]) < 1.12 && Math.abs(off - c[1]) < 2.55) ? null : PARK;   // the car park's top
  if (solid.some(h => h(E, N, M))) return null;
  if (near(WALK.line, E, N) < WALK.w / 2 - 0.25 && N < 131) return walkY(N) + LIFT;
  if (inside(CONC, E, N) && seaRim(E, N)) return TOP;
  if (onMid(E, N) && (N < line(MID.n, E) - 0.4) && (N > line(MID.s, E) + 0.4)) return midY(E);
  if (onSud(E, N) && (N < line(SUD.n, E) - 0.4) && (N > line(SUD.s, E) + 0.4)) return sudY(E);
  if (inside(PLAT, E, N) && (rim(PLAT, E, N) > 0.45 || E < 106 || (E > 166 && N < -42))) return ROOT;
  // the way from the pier's root down behind the sand, and the sand
  if (N < -39 && N > -332 && near(STRAND.line, E, N) < STRAND.w / 2 - 0.1 && (E < 174.1 || N < -41.4 + (E - 175) * 0.289)) return atRoot(E, N, ground(E, N)) + 0.02;
  if (N < -70 && N > -330) { const s = long(0, 0), t = (E - s[0]) * LONG.u[0] + (N - s[1]) * LONG.u[1], q = (E - s[0]) * LONG.u[1] - (N - s[1]) * LONG.u[0]; if (t < 58 && q < 0.4) return null; if (E > still(N, sea) + 1.2 && E < strandAt(N) - 3 && N < -83.5 + (E - 120) * 0.27) { if (day === '2022-07-15' && [...FLAGS, CROSSED, BOARD, ...BINS].some(p => Math.hypot(E - p[0], N - p[1]) < 0.5)) return null; return ground(E, N); } }
  return null;
}
export const BOUNDS = { x0: -40, x1: 210, z0: -176, z1: 335 };

const on = (E, N, eye = EYE) => +((walk(E, N) ?? ground(E, N)) + eye).toFixed(2), at = (E, N, h, p, eye) => [E, on(E, N, eye), -N, h, p];
/** the places he can be put (made when asked for: the ground is read then) */
export const views = () => ({
  'goc-cau': { name: 'Góc cầu nhìn ra biển', pose: at(-11.25, 102.75, 284, 0.5), phase: '2021-07-31' },
  'bai-xe': { name: 'Bãi đậu xe tầng trên', pose: at(76.78, 133.28, 199.1, 0.5, 1.58), phase: '2021-07-31' },
  'mui-cau': { name: 'Mũi cầu phía tây', pose: at(-29, 14, 70, -1), phase: '2021-07-31' },
  'day-quan': { name: 'Dãy quán trên cầu', pose: at(40, -21, 100, 2), phase: '2021-07-31' },
  'bai-cat': { name: 'Bãi cát cạnh cầu', pose: at(153, -85.4, 286, 2), phase: '2022-07-15' },
});
