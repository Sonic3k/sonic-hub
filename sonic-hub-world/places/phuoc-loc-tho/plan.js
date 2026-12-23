/* The forecourt of Phước Lộc Thọ, Westminster, as measured: outlines of OpenStreetMap, the lines of the car park read off a public-domain aerial picture, heights and his own places solved from his
   pictures (EVIDENCE.md). Places are written [E, N]: metres east and north of 33.7446, -117.9697. The engine's axes: x = E − 96, z = −(N + 20), y up from the asphalt, which is taken as flat (the
   height model has it within a metre from end to end). */
export const X = E => E - 96, Z = N => -(N + 20);
/** the front: two gabled wings, the glass wall set back between them, the gate before it */
export const FRONT = { wings: [[111.7, 121.7], [71.8, 82.2]], face: -49.6, eave: 9.4, peak: 11.7, wall: -54, glass: 6.5, band: 8.1, ridge: 10.4, south: -90 };
export const GATE = { at: 95.75, n: -49.8, cols: [104.6, 102.1, 90.4, 88.2], colTop: 8.6, side: { w: 7.8, d: 5.0, eave: 8.9, ridge: 10.2 }, top: { w: 21.0, d: 5.4, eave: 11.2, ridge: 13.5, ridgeW: 11.4 } };
export const NAME = { text: 'PHƯỚC LỘC THỌ', from: 100.9, to: 91.6, y0: 6.78, y1: 7.72 };          // where his picture has it, on the band over the glass
/** rows of stalls: [E from, E to, N where a car's tail or nose is at the kerb, N of the lane, slant of the lines in metres] */
export const STALLS = [{ id: 'bac', e0: 78, e1: 111, k: 9.2, l: 4.4, slant: 1.4 }, { id: 'giua-bac', e0: 86, e1: 114, k: -8.7, l: -4.0, slant: 1.6 }, { id: 'giua-nam', e0: 86, e1: 114, k: -10.4, l: -15.2, slant: 0 }, { id: 'nam', e0: 85, e1: 113, k: -27.2, l: -22.0, slant: 0 }];
/** the stalls that stood empty before him when he took IMG_0821 */
export const EMPTY = [103.2, 110, -8.7, -4];
export const EAST = { e: 137.4, l: 132.4, n0: -36, n1: -1.5 };                       // the stalls along the hedge, their lines running east and west
export const PITCH = 2.65;
export const LIONS = [[117.1, 5.5], [133, 6.2]];
export const HEDGE = { row: [84.5, 118, -9.55], east: 138.6, tall: [3.3, 6.9, 3.9], h: 2.3 };
export const BOARD = { e: 139.4, n0: -7.4, n1: 0, y0: 5.4, y1: 9.25 };
export const ROAD = { s: 13.5, n: 41.5, median: [[20, 111, 30.2, 1.3], [140, 230, 26.4, 2.6]], cross: [111.6, 115.8] };
/** the tents of 30/1/2022: [E0, N0, E1, N1], the side that is open, what is known of it */
export const TENTS = [
  { id: 'bac', r: [77, 3.7, 112.9, 9.7], open: 's', src: 'ray', seen: 'IMG_8937, 8938, 8942, 8943' },
  { id: 'giua', r: [87, -8.7, 114, -3.6], open: 'n', src: 'eye', seen: 'IMG_8930, 8931, 8934, 8935, 8939, 8940, 8941', guess: 'on which row of stalls it stood: from the light, which falls towards him' },
  { id: 'tay', r: [72.4, -14, 78.4, 1], open: 'e', src: 'eye', seen: 'IMG_8946, 8947, 8948, 8949, 8950', guess: 'its place: from the light and the tall sign seen over it' },
  { id: 'nam', r: [84, -27.4, 114, -21.2], open: 'n', free: 0, src: 'eye', seen: 'IMG_8951, 8952, 8953, 8954, 8955, 8956, 8957, 8958, 8959, 8960, 8961', guess: 'its place: the green roof of the front stands behind its west end (IMG_8951)' },
  { id: 'dong', r: [133.5, -31, 137.5, -1.9], open: 'w', src: 'ray', seen: 'IMG_8962, 8963, 8964, 8965, 8966' },
];
/** what stands round about, from the map: outline, height (a guess but for the corner across the street), colour */
export const AROUND = [
  { p: [[28.1, -15.6], [28.3, -34.1], [71, -33.8], [70.8, -12.6], [61.7, -12.7], [61.7, -15.4]], h: 6.5, c: '#b9b2a2' }, { p: [[152.4, -9.3], [152.9, -32.4], [199.5, -31.3], [198.8, -0.9], [176, -1.6], [175.8, 5.6], [155.5, 5], [155.8, -9.2]], h: 5.0, c: '#cbb88f', roof: '#3f9a83' },
  { p: [[140.3, -68.8], [140.2, -53.8], [199.2, -53.4], [199.3, -68.4]], h: 4.2, c: '#cfc09c', roof: '#4a9c86' }, { p: [[145.1, 71], [145.2, 53.2], [166.3, 53.3], [166.2, 71]], h: 9.2, c: '#cbbd98', roof: '#4c9c86' }, { p: [[149.4, 71], [166.2, 71], [165, 140], [148.8, 140]], h: 8.4, c: '#c9bd9f' },
  { p: [[166.2, 71], [205.6, 71.2], [205.5, 90.9], [166, 90.6]], h: 5.2, c: '#dcdad2' }, { p: [[226.3, 90.7], [226.1, 73.2], [259.8, 74.2], [266.8, 70.1], [266.5, 90.8]], h: 6.0, c: '#a5835c' }, { p: [[28.1, 117.5], [29.3, 52.3], [43.6, 52.8], [43.2, 80.7], [49.6, 88.6], [93.2, 89.1], [92.9, 118.1]], h: 7.0, c: '#cfc6b2' },
  { p: [[8.7, 51.9], [29.3, 52.3], [28.4, 93.2], [7.8, 95.7]], h: 6.0, c: '#bfb49c' }, { p: [[-5.4, 86.7], [-4.4, 53.1], [-35, 52.2], [-36, 85.9]], h: 6.0, c: '#c6bba6' }, { p: [[-34.7, -11.5], [-34.7, -33.6], [7.8, -33.4], [7.8, -11.4]], h: 6.0, c: '#c4b79d' },
];
export const BOUNDS = { x0: X(72.2), x1: X(137.8), z0: Z(8.8), z1: Z(-46.8) };
const at = (E, N, h, p = 0, eye = 1.55) => [+X(E).toFixed(2), eye, +Z(N).toFixed(2), h, p];
export const VIEWS = {
  'bai-xe': { name: 'Giữa bãi xe', pose: at(107.3, -2.5, 193, 5) },
  'cong': { name: 'Trước cổng', pose: at(96.5, -34.5, 181, 14) },
  'tuong-da': { name: 'Bên tượng đá', pose: at(110.5, -1.5, 18.6, -4) },
  'goc-tay': { name: 'Góc phía tây', pose: at(82.6, -17.9, 138, -2) },
  'loi-nam': { name: 'Lối phía nam', pose: at(100, -17.6, 176, 0) },
  'loi-vao': { name: 'Lối xe vào', pose: at(130, -13.2, 19.5, 0) },
};
