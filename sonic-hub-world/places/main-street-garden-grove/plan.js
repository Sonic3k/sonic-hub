/* Main Street in Garden Grove, the block between Garden Grove Boulevard and Acacia Parkway, as measured: the houses' outlines of OpenStreetMap, the rows of trees off a public-domain aerial picture, and what stands
   on the pavement solved from his pictures all at once (EVIDENCE.md: 150 readings of nine pictures, each met to a few of their pixels; a metre and less). Places are written [E, N]: metres east and north of
   33.7750, -117.9409. The engine's axes: x = E, z = −N, y up from the asphalt, taken as flat. */
export const X = E => E, Z = N => -N;
/** the two kerbs, the walks' top, how far the block runs; where the east walk reaches out into the street, at the two ends of the crossing */
export const KERB = { e: -0.4, w: -12.0, y: 0.13, n: [-84, 94] }, OUT = { e: -1.65, n: [[4.9, 8.44], [15.56, 19.4]] };
/** the way out of the car park, laid with square stones right over the street's edge; the car park itself */
export const TABLE = { n: [8.44, 15.56], e: [-6.2, 5.4] }, LOT = { e: [5.4, 44], n: [2.4, 22.2] };
/** the terrace before the tea shop: its rail (one corner of it in his picture), the edge of its floor, the beam its cloth hangs from, how far north the cloth goes */
export const TERRACE = { rail: 2.3, floor: 4.3, beam: 3.55, n: [-30.2, -22.3], cloth: -20.6 };
/** the houses along the street: [N from, to], E of the front, depth, height (a guess but where a picture has it), its face */
export const HOUSES = [
  { s: 'e', n: [-83.2, -68.8], x: 7.7, d: 34, h: 5.6, c: '#c9bda6', awn: '#5b3a2a', src: 'map' }, { s: 'e', n: [-68, -60.3], x: 6.95, d: 34, h: 5.0, c: '#b9a58a', awn: '#2f4a3c', src: 'map' }, { s: 'e', n: [-59.9, -44.9], x: 6.7, d: 34, h: 5.8, c: '#d2c7b2', bays: 3, awn: '#7a2a26', src: 'map' },
  { s: 'e', n: [-44.5, -38.3], x: 6.85, d: 24, h: 4.8, c: '#a98a6e', awn: '#33363a', src: 'map' }, { s: 'e', n: [-38.2, -30.5], x: 6.35, d: 26, h: 5.6, c: '#8d5b45', brick: true, awn: '#1d1f22', src: 'map' }, { s: 'e', n: [-30.4, -22.3], x: 6.35, d: 26, h: 5.6, c: '#5d4a40', porch: 2.4, src: 'IMG_8213' },
  { s: 'e', n: [-22, -14.3], x: 6.15, d: 28, h: 5.0, c: '#bfae92', awn: '#2f4a3c', src: 'map' }, { s: 'e', n: [-14.2, -7.2], x: 5.85, d: 28, h: 5.2, c: '#c4b59c', awn: '#30443a', src: 'map' }, { s: 'e', n: [-7.2, 0.6], x: 5.85, d: 28, h: 5.4, c: '#9d5a44', brick: true, awn: '#1b1c20', src: 'map' },
  { s: 'e', n: [22.6, 31.1], x: 4.85, d: 13.2, h: 4.75, c: '#e6e3da', white: true, awn: '#17181b', src: 'IMG_8604 to 8609' }, { s: 'e', n: [31.2, 46.3], x: 5.1, d: 34, h: 4.9, c: '#57504b', blue: true, bays: 4, awn: '#17181b', eave: true, src: 'IMG_8607, 8609' },
  { s: 'e', n: [47.7, 54.2], x: 3.75, d: 10.3, h: 4.5, c: '#dcd8cd', awn: '#6a2c2a', src: 'IMG_8609' }, { s: 'e', n: [56.6, 66], x: 5.55, d: 13, h: 5.0, c: '#bfae94', bays: 2, awn: '#2c3c4c', src: 'map' }, { s: 'e', n: [68.6, 75], x: 5.1, d: 34, h: 4.6, c: '#d8cfbd', awn: '#30443a', src: 'map' }, { s: 'e', n: [77.2, 91.8], x: 5.1, d: 34, h: 5.6, c: '#b59a80', bays: 3, awn: '#5b3a2a', src: 'map' },
  { s: 'w', n: [-79.5, -68.2], x: -16, d: 37, h: 6.0, c: '#c7b79c', bays: 2, awn: '#2f3c49', src: 'map' }, { s: 'w', n: [-67, -52], x: -16.4, d: 37, h: 6.0, c: '#cfc6b4', bays: 3, awn: '#44342b', src: 'map' }, { s: 'w', n: [-52, -37.1], x: -16.4, d: 37, h: 5.2, c: '#a8917a', bays: 3, awn: '#30443a', src: 'map' },
  { s: 'w', n: [-36.8, -29.6], x: -16, d: 37, h: 5.4, c: '#7d4b3a', brick: true, neon: true, awn: '#2a2320', src: 'IMG_8598' }, { s: 'w', n: [-29.5, -22.45], x: -16, d: 37, h: 5.2, c: '#e4e0d5', bays: 2, awn: '#a3231f', src: 'IMG_8213, 8597' }, { s: 'w', n: [-22.4, -14.95], x: -16.05, d: 26, h: 5.05, c: '#d8d2c0', bays: 2, src: 'IMG_8213, 8597' }, { s: 'w', n: [-14.9, -7.55], x: -16.2, d: 26, h: 6.7, c: '#ded9cc', iron: true, bays: 2, src: 'IMG_8213' },
  { s: 'w', n: [-7.5, 7.75], x: -16.65, d: 26, h: 4.9, c: '#d6c79f', bays: 4, tiles: true, src: 'IMG_8213, 1434' }, { s: 'w', n: [7.85, 23.1], x: -16.85, d: 30, h: 5.7, c: '#b98f4c', two: true, src: 'IMG_1434' }, { s: 'w', n: [23.2, 37.5], x: -17.2, d: 19, h: 4.6, c: '#ddd3b8', bays: 5, lamps: true, src: 'IMG_1434, 8604' },
  { s: 'w', n: [60.9, 68.4], x: -17.8, d: 24, h: 4.6, c: '#c4b8a2', awn: '#33363a', src: 'map' },
];
/** what stands behind and beyond, plain: [E0, N0, E1, N1, height, colour] */
export const BEYOND = [[4, 141, 38, 165, 9, '#b9a68c'], [13, 189, 33, 204, 18.7, '#a99f92'], [-57, 126, -25, 150, 8, '#c0b49c'], [-45, -118, -20, -132, 5, '#a59c8c'], [48, -40, 80, -60, 6, '#a9a08f'], [54, 120, 66, 200, 6, '#b6ab98'], [-70, 60, -110, 90, 7, '#a59c8c'], [-75, -30, -110, 20, 6, '#aaa18f'], [60, 40, 118, 68, 3.2, '#8f8a80']];
/** he walks the pavement of the east side and the street, as far as the houses */
export const BOUNDS = { x0: -16, x1: 13, z0: Z(48), z1: Z(-47) };
/** the ground under a point */
const inside = (n, [a, b]) => n > a && n < b;
export const ground = (x, z) => { const n = -z; if (x < KERB.w) return KERB.y; if (x > KERB.e) return inside(n, TABLE.n) || (x > 5.6 && inside(n, LOT.n)) ? 0.02 : KERB.y; return x > OUT.e && OUT.n.some(q => inside(n, q)) ? KERB.y : x > TABLE.e[0] && inside(n, TABLE.n) ? 0.02 : 0; };
export const DAYS = ['2021-10-09', '2021-12-05', '2022-12-23'];
const at = (E, N, h, p = 0, eye = 1.5) => [E, +(eye + ground(E, -N)).toFixed(2), Z(N), h, p];
export const VIEWS = {
  'via-he': { name: 'Trên vỉa hè', pose: at(2.05, 1.95, 359, 1) },
  'loi-bai-xe': { name: 'Trước lối bãi xe', pose: at(1.88, 9.2, 3, 2) },
  'canh-cot-den': { name: 'Cạnh cột đèn', pose: at(2.95, -0.5, 317, 2) },
  'hien-quan': { name: 'Hiên quán trà', pose: at(6.55, -25.7, 294, 0) },
  'goc-trang': { name: 'Góc nhà trắng', pose: at(2.07, 18.45, 355, 3) },
  'giua-pho': { name: 'Giữa phố', pose: at(-6.2, -30, 2, 3) },
};
