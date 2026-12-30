/* 15th Street in Manhattan Beach, just west of N Valley Drive, on Sunday 6/10/2019, when it was closed for the town's fair and six old cars with wooden bodies stood with their backs to its north kerb. Measured on OpenStreetMap (the street's
   line, the walks, the outlines and heights of the houses) and, for what stands where, by eye on his own pictures IMG_2707–2727 (14:20 to 14:22). Places are [x, z]: metres east and south of 33.888082 N, 118.409637 W. Along the street they
   are given as s, metres east from the way into the post office's car park, and t, metres north of the street's middle. No picture is used on the page. */
export const O = [-14.9, 7.6], U = [0.9332, -0.3594];
export const at = (s, t) => [O[0] + U[0] * s + U[1] * t, O[1] + U[1] * s - U[0] * t];
export const st = (x, z) => { const a = x - O[0], b = z - O[1]; return [a * U[0] + b * U[1], a * U[1] - b * U[0]]; };
/** which way a car's nose looks when its back is to the north kerb: radians from east towards south */
export const NOSE = Math.atan2(U[0], -U[1]);
export const KERB = 8.2, KERB_S = -8.2, STRIP = 9.7, WALK = 11.9, WALK_S = -11.2, UP = 0.14;

/** the cars, from west to east: which (row.js), how far along, how far from the middle of the street, how much it stands askew (degrees) */
export const CARS = [['plum', 7.6, 4.9, 2], ['grey', 11.5, 4.85, -2], ['green', 18.6, 4.8, 1.5], ['blue', 22.1, 4.9, -1], ['teal', 25.9, 4.85, 1], ['maroon', 29.7, 4.75, -6]];
export const HALF = [2.80, 1.0];

/** the houses: outline, height over the street, how it is walled and roofed */
export const POST = { P: [[-17.1, -30.7], [-18.6, -33.9], [-11.6, -37.1], [-10.1, -33.8], [-0.7, -38.1], [3.9, -28.1], [-5.5, -23.8], [-2.6, -17.6], [-17.5, -10.9], [-16.9, -9.6], [-19.0, -8.6], [-19.6, -9.8], [-20.8, -9.3], [-29.9, -29.1]], h: 4.1 };
export const HALL = { P: [[13.6, 11.6], [12.9, 11.0], [15.7, 7.3], [17.7, 8.8], [19.7, 6.1], [24.0, 9.3], [27.2, 5.0], [38.2, 13.2], [37.7, 13.9], [34.4, 18.2], [35.2, 17.7], [39.2, 20.7], [36.6, 24.2], [37.9, 25.2], [31.5, 33.8], [16.1, 53.9], [-6.0, 47.7], [-5.0, 41.6], [-2.6, 37.2], [-3.3, 34.2]], h: 8.8 };
export const HOUSES = [
  { P: [[-24.7, -1.7], [-25.2, -0.2], [-31.4, 2.1], [-42.0, -20.9], [-35.4, -23.7], [-31.0, -14.9]], h: 9.0, c: '#e2bf72', r: 'tile' },
  { P: [[-33.5, 1.5], [-33.2, 2.6], [-40.0, 6.5], [-48.8, -14.5], [-42.7, -19.7]], h: 9.4, c: '#b9b4a6', r: 'flat' }, { P: [[-51.4, 2.3], [-46.0, -3.5], [-41.3, 6.7], [-48.6, 10.2]], h: 9.1, c: '#ddd8cc', r: 'flat' },
  { P: [[-49.3, 10.5], [-57.6, 14.0], [-61.6, 1.0], [-54.3, -0.5]], h: 9.9, c: '#8f9396', r: 'gable' }, { P: [[-57.8, 13.9], [-64.7, 16.9], [-69.1, 6.9], [-61.8, 5.0]], h: 6.5, c: '#d9cfb6', r: 'flat' },
  { P: [[-72.4, 4.2], [-67.8, 14.0], [-66.3, 17.1], [-74.9, 19.0], [-78, 8]], h: 7.3, c: '#cbb58f', r: 'tile' }, { P: [[-78, 9], [-74.9, 20.5], [-88, 26], [-92, 14]], h: 7.6, c: '#c9c6bd', r: 'flat' }, { P: [[-93, 16], [-89, 27], [-103, 33], [-107, 21]], h: 8.2, c: '#d8c39a', r: 'tile' },
  { P: [[-47.4, -7.4], [-54.6, -4.2], [-59.3, -14.4], [-52.1, -17.6]], h: 6.6, c: '#c7bfae', r: 'flat' },
  /* up the hill, past the two avenues: rows of houses close together, two and three floors, white and sand (IMG_2725); which stands where is a guess */
  ...(() => { let q = 11; const R = () => (q = (q * 16807) % 2147483647) / 2147483647, C = ['#e6e1d6', '#d9d2c2', '#efece4', '#cfc6b4', '#e0d8c6', '#bdb7a9', '#d5cbb6', '#c9ccc9', '#dcc9a8'], out = [];
    [107, 127, 148, 171].forEach((s0, k) => { for (let t = -122 + k * 4; t < 122; t += 11.5 + R() * 3) { const w = 9 + R() * 2.4, d = 8.5 + R() * 3, h = 6 + R() * 3.4, s = s0 + (R() - 0.5) * 4, c = C[(R() * C.length) | 0], r = R() < 0.55 ? 'flat' : R() < 0.75 ? 'tile' : 'gable'; if (Math.abs(t - 31) < 10 || R() < 0.08) continue; out.push({ P: [at(s - d / 2, t - w / 2), at(s + d / 2, t - w / 2), at(s + d / 2, t + w / 2), at(s - d / 2, t + w / 2)], h, c, r, up: 1 }); } }); return out; })(),
];
/** how high the land lies: level round the crossing, up the hill to the east, down to the sea in the west */
export const land = (x, z) => { const [s] = st(x, z); return s > 97 ? Math.min(14, (s - 97) * 0.19) : s < -60 ? Math.max(-14, (s + 60) * 0.045) : 0; };

/** trees: s, t, height, the crown's reach, kind, its leaves' colour (seen: the two dark ones behind the cars, the pair before the hall; the rest by eye) */
export const TREES = [[16.4, 8.95, 6.6, 3.0, 'round', '#4a5f33'], [23.7, 9.0, 7.4, 3.5, 'round', '#475c31'], [30.8, 9.1, 7.0, 3.2, 'round', '#4a5f33'], [9.0, 9.05, 6.4, 2.9, 'round', '#4d6235'], [2.6, 9.6, 6.6, 3.0, 'round', '#4a5f33'], [-5.4, 9.4, 7.0, 3.3, 'round', '#465a2e'], [-17, 9.2, 5.6, 2.6, 'round', '#4a5f31'], [-31, 8.9, 5.2, 2.4, 'round', '#465c30'], [-48, 8.6, 5.4, 2.4, 'round', '#4b6033'], [-66, 8.4, 5.0, 2.2, 'round', '#47602f'],
  [14.6, -10.6, 5.0, 2.3, 'round', '#63704a'], [22.4, -10.8, 4.8, 2.3, 'round', '#5f6c46'], [5.4, -10.4, 5.0, 2.2, 'round', '#5a6843'], [-9, -10.6, 5.2, 2.3, 'round', '#5d6b46'], [-22, -10.6, 5.0, 2.2, 'round', '#5a6942'], [-38, -10.4, 5.2, 2.3, 'round', '#5e6c47']];
/** the crossing, measured on the map (s, t): N Valley Drive close by, 15th Street bending away over it to N Ardmore Avenue, one roadway of all of it; the strip of green between the two avenues, the park with the fair north of it */
export const CROSS = [[41, 8.2], [36.1, 8.7], [38.9, 12.3], [40.2, 20], [39.4, 30], [37.6, 46], [37.0, 62], [50.4, 62], [51.2, 46], [53.4, 31], [57.4, 22.4], [59.6, 16.6], [62.6, 13.6], [68.0, 15.0], [73.0, 19.8], [77.6, 26], [79.6, 34], [79.0, 62], [91.0, 62], [91.4, 40.6], [93.6, 36.4], [97.4, 34.9], [150, 36], [150, 27], [99.7, 25.9], [94.4, 24.2], [92.7, 20], [93.6, 6], [95.6, -13], [95.8, -25], [97.2, -61], [102, -140], [93.4, -140], [88.6, -60], [87.4, -23], [86.2, -13.3], [84.8, -8.2], [82.3, -3.8], [78.4, -1.0], [75.2, -0.6], [66.4, -5.2], [63.4, -9.6], [60.8, -10.8], [60.4, -14], [64.6, -33], [69.2, -59], [84, -140], [72, -140], [58.2, -59], [53.2, -33], [50.4, -14.5], [49.0, -11.6], [46.0, -9.4], [42.3, -8.6], [41, -8.2]];
export const GREEN = [[[63.8, -11.4], [66.8, -6.8], [75.3, -2.2], [78.6, -2.6], [81.4, -5.2], [83.4, -9], [84.6, -13.6], [85.8, -23.2], [87, -60], [91.8, -140], [85.6, -140], [70.8, -59], [66.2, -33], [62.2, -15]], [[55.2, 31], [59.0, 23.4], [61.2, 17.8], [63.0, 15.4], [67.2, 16.6], [71.6, 20.8], [76.0, 26.8], [78.0, 34.4], [77.4, 140], [50, 140], [52.0, 62], [52.8, 46]]];
/** the trees about the crossing, by [s, t, height, reach, kind]: the green between the avenues thick with round ones, open at its north end so that the houses on the slope show (IMG_2725, 2726); the park round the fair; the foot of the slope */
export const PARK = [[66.5, -14.5, 8.6, 4.4, 'round'], [70, -21, 9.2, 4.9, 'round'], [77, -17.5, 8.8, 4.5, 'round'], [66, -27, 8.4, 4.4, 'round'], [72, -31, 9.4, 4.9, 'round'], [80, -28, 9.0, 4.6, 'round'], [70, -41, 9.0, 4.7, 'round'], [79, -40, 9.6, 4.9, 'pine'], [76, -52, 9.2, 4.8, 'round'], [85, -52, 9, 4.4, 'round'], [80, -66, 9.4, 4.8, 'round'], [84, -84, 9.4, 4.8, 'round'],
  [57, 38, 9, 4.2, 'pine'], [73, 33, 7.4, 3.6, 'round'], [55, 72, 10, 4.4, 'round'], [70, 66, 11, 4.8, 'pine'], [62, 82, 11, 4.6, 'pine'], [74, 88, 11, 4.8, 'round'], [54, 96, 12, 5, 'round'], [68, 104, 11, 5, 'pine'], [57, 118, 11, 5, 'round'], [73, 122, 11, 4.8, 'round'], [28, 74, 9, 4, 'round'], [18, 88, 8, 3.8, 'round'], [4, 84, 8, 3.8, 'round'], [-14, 76, 7, 3.4, 'round'],
  [99, 14, 7.5, 3.8, 'round'], [102, -20, 8, 4.0, 'pine'], [100, -38, 8, 4.2, 'round'], [104, 42, 8, 4.2, 'round'], [101, 58, 9, 4, 'pine'], [101, 76, 9, 4.4, 'round'], [104, 94, 10, 4.6, 'pine'], [100, 112, 10, 4.8, 'round'], [118, 2, 7, 3.8, 'round'], [122, 20, 8, 4, 'pine'], [120, -28, 8, 4, 'round'], [118, 60, 9, 4.2, 'round'], [134, 40, 9, 4.2, 'round'], [140, -8, 9, 4.2, 'round'], [146, 72, 10, 4.6, 'pine'], [138, -50, 9, 4.2, 'round']];
/** palms: s, t, height; low bushes on the slope's foot: s, t, reach */
export const PALMS = [[97.5, 2, 9.0], [104, 30, 10], [98, -52, 9], [57, 52, 9.5]];
export const BUSHES = [[98, 9, 1.8], [98.6, -4, 2.0], [98.4, -9, 1.6], [99, -14, 1.9], [97.8, 20, 1.7], [64.8, -13, 1.2]];
/** a hedge along the green's north end (IMG_2725), one along the far avenue: from … to [s, t], how high */
export const HEDGE = [[[67.4, -8.0], [81.0, -7.2], 1.0], [[96.6, -12], [94.9, 6], 1.2], [[98.0, -60], [96.8, -26], 1.3]];
/** the fair's roofs: [x, z, half width, foot of the roof, top, colours of its panels] */
export const TENTS = [[21, -62, 5.2, 2.6, 6.8, ['#f6f5f0']], [30, -60, 5.2, 2.6, 6.6, ['#f6f5f0']], [27, -72, 5.0, 2.6, 6.8, ['#f3f2ee']], [38.6, -58, 2.9, 2.4, 5.2, ['#d8262c', '#f4f2ee']], [37.4, -53.5, 2.7, 2.2, 3.7, ['#1f3f9a']], [16.4, -50, 1.7, 2.2, 3.2, ['#c8202a']], [19.8, -52, 1.7, 2.2, 3.2, ['#c8202a']], [44, -60, 2.9, 2.3, 4.6, ['#f3f2ee', '#c8202a']], [33.4, -50.5, 1.7, 2.2, 3.2, ['#f4f3ef']]];

/** where he can go: the street between the barriers, both walks; not through a car, a trunk, a post. Its height, or null */
export const walk = (x, z) => { const [s, t] = st(x, z); if (s < -14 || s > 33.2 || t > WALK || t < WALK_S) return null; for (const [, cs, ct, a] of CARS) { const r = a * Math.PI / 180, u = s - cs, v = t - ct, p = -v * Math.cos(r) - u * Math.sin(r), q = u * Math.cos(r) - v * Math.sin(r); if (Math.abs(p) < HALF[0] + 0.24 && Math.abs(q) < HALF[1] + 0.22) return null; } for (const [ts, tt] of TREES) if (Math.hypot(s - ts, t - tt) < 0.55) return null; for (const [ps, pt, r] of POSTS) if (Math.hypot(s - ps, t - pt) < r + 0.2) return null; return t > KERB || t < KERB_S ? UP : 0; };
/** posts and the like on the walks: s, t, how thick */
export const POSTS = [[20.6, 8.75, 0.10], [13.6, 8.7, 0.05], [27.6, 8.8, 0.05], [32.6, 9.2, 0.10], [-3.4, 9.0, 0.06], [3.6, -9.0, 0.10], [32.4, -9.4, 0.16]];
export const BOUNDS = (() => { const c = [[-14, 12], [34, 12], [34, -12], [-14, -12]].map(([s, t]) => at(s, t)); return { x0: Math.min(...c.map(p => p[0])), x1: Math.max(...c.map(p => p[0])), z0: Math.min(...c.map(p => p[1])), z1: Math.max(...c.map(p => p[1])) }; })();
/** where he stood: [s, t, heading, pitch, name] */
export const STANDS = { 'xe-xanh': [16.6, 0.6, 16, -9, 'Xe xanh lá'], 'xe-xam': [14.6, 2.3, 278, -8, 'Xe xám'], 'xe-canh-buom': [23.8, 1.0, 20, -10, 'Xe xanh sẫm'], 'xe-mui-tran': [27.6, 5.4, 88, -6, 'Xe mui trần'] };
export const views = () => Object.fromEntries(Object.entries(STANDS).map(([id, [s, t, h, p, name]]) => { const [x, z] = at(s, t); return [id, { name, pose: [x, (walk(x, z) ?? 0) + 1.6, z, h, p] }]; }));
