/* Where his pictures of 31/10/2021 were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=doris-way node tools/standpoints.mjs <out dir> renders the place from each. `taken` is the clock his telephone showed. */
import { at, EYE } from './plan.js';
import { floorAt } from './land.js';
/** what stands in each picture: where it stands (x, z of the South Bay world, metres over the ground there) and where in the picture (0 … 1 across, 0 … 1 down); checks.mjs holds the place to them */
const MARKS = {
  IMG_8301: { 'cot-dien-dinh': [[1829.3, 11422.9, 7.6], [0.493, 0.045]], 'bien-tren-cot': [[1829.1, 11422.9, 3.2], [0.464, 0.448]], 'bien-hinh-thoi': [[1826, 11426, 2.72], [0.786, 0.429]] },
  IMG_8303: { 'cay-trai-goc': [[1848.2, 11411.6, 0], [0.108, 0.729]], 'cay-trai-chac': [[1847.55, 11411.6, 4.75], [0.07, 0.365]], 'cay-phai-than': [[1855.1, 11412, 1], [0.517, 0.636]], 'cay-phai-chac': [[1854.4, 11412, 4.8], [0.464, 0.35]] },
  IMG_8306: { 'goc-mai': [[1864.8, 11402.4, 2.95], [0.483, 0.314]], 'cua-so': [[1867.07, 11400.7, 2.03], [0.618, 0.348]], 'tay-vin': [[1872.6, 11409.6, 0], [0.688, 0.715]] },
  IMG_8307: { 'bi-ngo': [[1882.17, 11412.44, 0.6], [0.151, 0.776]], 'cua-ga-ra': [[1887.75, 11406.2, 2.06], [0.286, 0.311]], 'ghe-den': [[1883.9, 11410.64, 0.45], [0.252, 0.598]] },
  IMG_8310: { 'vom-ga-ra': [[1961.28, 11444.59, 2.17], [0.173, 0.452]], 'cot-trai': [[1959.71, 11446.41, 1.49], [0.416, 0.539]], 'cot-phai': [[1957.23, 11446.96, 1.48], [0.606, 0.532]], 'den-vach': [[1956.08, 11447.6, 1.88], [0.697, 0.486]] },
  IMG_8311: { 'cua-vang': [[2004.62, 11454.94, 1.1], [0.392, 0.503]], 'mat-bi-ngo': [[2001.5, 11452.98, 1.44], [0.64, 0.48]], 'cua-so-trai': [[2006.76, 11456.29, 1.45], [0.216, 0.47]], 'ong-khoi': [[1995.3, 11455.1, 7.43], [0.795, 0.127]] },
  IMG_8314: { 'hoi-nha': [[2019.15, 11467.17, 3.66], [0.392, 0.308]], 'bo-xuong-truoc': [[2014.45, 11456.2, 0.9], [0.824, 0.644]], 'bo-xuong-giua': [[2015.7, 11458.6, 0.8], [0.568, 0.598]], 'ma-vai': [[2019.05, 11461.2, 0.8], [0.284, 0.553]], 'chac-cay': [[2021.55, 11461, 2.75], [0.068, 0.371]] },
  IMG_8315: { 'cay-trai-goc': [[1948.8, 11638.7, 0], [0.392, 0.721]], 'cay-phai-goc': [[1957.1, 11633.5, 0], [0.759, 0.759]], 'cua-so-vom': [[1944.95, 11627.11, 5.77], [0.647, 0.517]], 'cua-vom-phai': [[1951.41, 11624.43, 2.15], [0.86, 0.636]], 'xe-trang': [[1961.9, 11644.25, 0.95], [0.241, 0.752]] },
};
const s = (id, taken, x, z, h, pitch, shows, o = {}) => { const [E, N] = at(x, z); return { id, taken: '2021-10-31T' + taken, pose: [E, +(floorAt(E, N) + (o.eye ?? EYE)).toFixed(2), -N, h, pitch, o.roll ?? 0], mm: 26, year: 2021, phase: '2021-10-31', hour: 'toi', from: 'solve', shows, marks: MARKS[id], ...o }; };
export const STANDPOINTS = [
  s('IMG_8301', '19:56', 1818.2, 11422.3, 94.5, 4.7, 'the crossing by the school, the pole, the fence with its orange lights'),
  s('IMG_8303', '19:57', 1851.6, 11424.6, 13.6, 8, 'the garden of lights under the tea trees, the flat-roofed house in blue'),
  s('IMG_8306', '19:58', 1874.7, 11414.9, 323.5, 0, 'the flat-roofed house, its steps under a net and strings of blue lights'),
  s('IMG_8307', '19:58', 1880.7, 11414.9, 55, -3.5, 'the forecourt of the grey house, a pumpkin, a table'),
  s('IMG_8310', '20:05', 1959.5, 11438.5, 186, 2.6, 'the white house, its round tower, its court'),
  s('IMG_8311', '20:07', 2008.8, 11444.6, 210.6, 0, 'the brick house, a face in its window'),
  s('IMG_8314', '20:08', 2015.8, 11452.4, 175.6, -1.1, 'the lawn with the skeletons'),
  s('IMG_8315', '20:14', 1968.8, 11645.2, 296.3, 9, 'the corner house in red light, two trees, a chain on posts'),
];
