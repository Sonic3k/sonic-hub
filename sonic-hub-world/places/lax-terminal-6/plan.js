/* Los Angeles airport, the lower level of World Way before Terminal 6, the evening of 30/3/2022, 22:31: he sits at the wheel in the queue of cars that come to fetch somebody. Everything as measured off his three pictures (IMG_9869–9871) and the aerial picture
   of 2022 (EVIDENCE.md). Places are written [s, t]: metres ahead of the middle of his car, metres to its right; the engine's axes are x = −s, y = metres over the lower roadway, z = −t (the car looks along −x, as the one on Emerald Street does, whose
   cabin this is). */
export const DAY = '2022-03-30';
/** in the South Bay world (x east, z south): the middle of his car, the way the road runs there (east, a little north), and the feet of the lamps on the upper roadway's parapet as the aerial picture of 2022 has them */
export const WHERE = { car: [-699.1, -2228.4], along: [0.9924, -0.1229], lamps: [[-703.7, -2225.0], [-684.7, -2227.3], [-665.2, -2229.8], [-648.3, -2231.8], [-631.4, -2233.9]], further: [-602, -587, -551.5] };
/** a spot of the road → the place's axes */
export const P = (s, t, y = 0) => [-s, y, -t];
/** a point of the car (x to its right, y up, z to its back) → the place's axes */
export const ofCar = ([x, y, z]) => [z, y, -x];

/* ── the lower roadway ── */
export const ROAD = { l: -11.3, r: 6.75, lines: [-8.15, -4.95, -1.75, 1.75], from: -75, to: 300 };       // its kerbs, the lines between its lanes: his is the one in the middle
export const ISLAND = { a: 6.75, b: 10.4 };                                                               // the walk under the deck where people wait
export const INNER = { a: 10.4, b: 15.6 };                                                                // the covered lane behind it
export const WALK = { a: 15.6, b: 21.4 };                                                                 // the walk before the terminal; its glass front stands at b
export const KERB = 0.15;

/* ── the upper roadway, that goes over the right-hand lanes: its edge from the parapet's top down and in under it, [t, y] ── */
export const EDGE = [[[2.61, 7.21], [2.91, 6.64], [3.21, 6.07]], [[3.23, 6.02], [3.33, 5.83], [3.43, 5.64], [3.60, 5.47], [3.685, 5.4135], [3.77, 5.363], [3.855, 5.318], [3.94, 5.28], [4.025, 5.247], [4.11, 5.22], [4.31, 5.167], [4.51, 5.12], [4.81, 5.06], [5.11, 5.012], [5.51, 4.97], [5.95, 4.95]]];   // the leaning parapet down to its groove; from there the panels that turn in under the roadway like a boat's belly
export const SEAM_AT = [3, 9];                                                                             // the points of the second line where one panel ends and the next begins
export const SOFFIT = 5.40;                                                                               // the concrete over the walk
export const SEAMS = 3.05;                                                                                // a joint between two panels every … metres
/** where its edge leaves the road, turning left over it, and where it comes back: two ramps, the middle of each, [s, t] */
export const RAMPS = [[[55, 7.4], [64, 6.4], [72, 3.6], [79, -1.0], [85, -7.5], [89, -15.5], [91.5, -25], [92.5, -42]], [[146, 7.4], [136, 6.2], [127, 3.2], [119.5, -1.5], [113, -8.5], [108.5, -17], [105.5, -27], [103, -42]]];
export const RAMPW = 4.2, FALL = 0.075;                                                                                 // half as wide as either is
/** the forked lamps on its parapet: how far ahead they stand */
export const LAMPS = [-43.1, -24.1, -4.7, 14.4, 33.9, 50.8, 67.7, 97, 112.4, 147.9, 166.9, 182.9, 201.9, 220.9, 239.9];
export const LAMP = { t: 2.82, foot: 6.9, fork: 12.1, arm: [3.17, 3.21], tip: [13.98, 14.6] };                    // (its left limb and its right one)
/** the lit numbers that stand out from its edge */
export const SIXES = [30.8, 51.9, 73.0, 94.2], SIX = { t: [2.34, 3.01], y: 5.73, h: 1.03 };

/* ── under it ── */
export const COLUMNS = { t: 8.06, r: 0.66, s: [[-50.1, '6A'], [-29.0, '6B'], [-7.9, '6C'], [13.2, '6D'], [34.3, '6E'], [55.4, '6F'], [76.5, '6G'], [97.5, ''], [118.6, ''], [139.7, ''], [160.8, ''], [181.9, '']] };
export const BOLLARDS = { t: 7.15, r: 0.15, h: 1.05, from: -29.2, to: 72, step: 2.75 };
export const DUCT = { t: 10.45, y: 4.16, r: 0.31, from: -60, to: 150 };                                    // the round duct along the walk's far side
export const PICKUP = [-16.5, -3, 10.5, 24, 37.5, 51, 64.5, 78];                                          // the lit signs on it
export const STRIPS = { t: 10.1, y: 4.70, from: -58, to: 178, step: 3.2, len: 2.7 };                       // the lit bars over it
export const NOWAIT = [11.36, 6.13, 2.52];                                                                 // the sign that hangs before the column: ahead, right, its middle's height

/* ── the far side ── */
export const PALMS = [[32.8, -12.2, 8.6], [38.2, -12.3, 7.9], [43.0, -12.5, 8.2], [49.5, -12.4, 7.7], [56.2, -12.6, 8.1], [63.5, -12.5, 7.8], [25.4, -12.3, 8.0], [18.6, -12.4, 7.6], [8.8, -12.3, 8.3], [-3.5, -12.4, 7.8], [-14, -12.3, 8.1], [-27, -12.4, 7.7], [70.5, -12.7, 7.6]];   // [s, t, how high the crown stands]
export const WALLS = [[-60, 74, -15.6, 4.9]];                                                              // the pale wall behind them: from, to, where, how high
export const BLOCKS = [[-55, -18, -21, -44, 9.5], [-12, 14, -19.5, -40, 8.4], [18, 40, -20, -46, 7.8], [44, 66, -20.5, -48, 8.6], [108, 232, -18.5, -84, 7.4]];   // the buildings and the parking structure behind it: from, to, near side, far side, height
export const TOWER = { s: 109, t: -13.92, w: 6.9, d: 7.2, top: 13.25 };                                      // the parking structure's stair tower, a lit line round its top
export const GUIDE = { s: 76, t: -12.6, w: 2.3, y: [3.2, 7.1] };                                           // the blue pylon
export const SIGNALS = [[162, -18.3], [163, -8.3], [163, 3.1]];

/* ── the queue: [ahead of the middle of his car the car's own middle, right, kind, colour, does it brake] — the four nearest are built one by one (near.js) ── */
export const NEAR = { white: [13.98, -3.22], dark: [14.17, -0.10], black: [19.31, 3.84], wagon: [22.6, -3.28] };
export const QUEUE = [[31.0, -3.1, 'compact', '#8a1f22', 1], [38.6, 0.0, 'minivan', '#23262a', 1], [40.2, -3.2, 'sedan', '#b9bcc0', 1], [46.4, 0.1, 'sedan', '#25272b', 1], [58.6, 3.8, 'compact', '#e6e6e2', 1], [53.5, -3.1, 'suv', '#2b2e33', 1], [54.0, 0.0, 'compact', '#6d7178', 1], [66.5, 3.7, 'suv', '#101113', 1], [63, -3.0, 'sedan', '#d8d8d4', 1], [64, 0.1, 'minivan', '#101113', 1], [73, 0.0, 'sedan', '#8f9296', 1], [74, -3.2, 'suv', '#e9e9e6', 1], [84, -3.1, 'sedan', '#1b1c1f', 1], [84, 0.1, 'suv', '#3d4a43', 1], [97, 0.0, 'sedan', '#b9bcc0', 1], [99, -3.1, 'compact', '#243f6e', 1], [112, -0.1, 'suv', '#1b1c1f', 1], [118, -3.0, 'sedan', '#6d7178', 1], [131, 0.0, 'sedan', '#101113', 1], [141, -3.2, 'minivan', '#d8d8d4', 1], [152, 0.0, 'suv', '#8f9296', 1],
  [62, -6.5, 'suv', '#1d1f23', 0], [90, -6.5, 'compact', '#b9bcc0', 0]];
/** the cars behind him: their lamps look at him (which, guessed) */
export const BEHIND = [[-7.6, 0.05, 'suv', '#2a2c30'], [-6.6, -3.2, 'sedan', '#a3a7ab'], [-9.4, 3.8, 'sedan', '#17181b'], [-15.5, 0, 'compact', '#7c8086'], [-14.6, -3.1, 'suv', '#e2e2de'], [-24.0, 0.1, 'sedan', '#101113'], [-25.4, 3.8, 'minivan', '#5e6268'], [-24.5, -6.5, 'suv', '#22252a']];
export const BUS = [44.5, 3.45];                                                                          // a rental firm's shuttle: its middle

/* ── where he sat ── */
/** his telephone (IMG_9870), held over the dashboard; his own eyes */
export const PHONE = [-0.04, 1.11, -0.47], EYE = [-0.36, 1.20, -0.08];
const seat = (h, pitch, p = EYE) => [...ofCar(p), h, pitch];
export const VIEWS = {
  'nhu-anh': { name: 'Như trong ảnh', pose: seat(276.4, -6.0, PHONE) },
  'tay-lai': { name: 'Nhìn thẳng', pose: seat(272, -5) },
  'via-he-cho': { name: 'Nhìn sang vỉa hè đón khách', pose: seat(326, 0) },
  'hang-co': { name: 'Nhìn sang hàng cọ', pose: seat(228, 5) },
};
