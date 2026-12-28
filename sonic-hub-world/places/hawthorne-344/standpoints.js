/* Where his pictures of 30/8/2015 were taken from, in the engine's axes: [x, y, z, heading, pitch, roll] (heading from north, clockwise). PLACE=hawthorne-344 node tools/standpoints.mjs <out dir> renders the place from each. `taken` is the
   hub's clock less the fourteen hours the camera was ahead (it was left on Vietnam's). `hub`: those hours, for tools/memories.mjs. `from`: 'solve' the solve of EVIDENCE.md. `sun`: where the sun's middle stands in the picture, as parts of its width and height; `marks`: things in it,
   [where they are, where the picture has them]. `mm`: the lens as a full-frame one's. */
const s = (id, taken, hour, pose, mm, shows, o = {}) => ({ id, taken: '2015-08-30T' + taken, hub: 14, pose, mm, year: 2015, phase: '2015-08-30', hour, from: 'solve', shows, ...o }), px = (x, y) => [+(x / 1600).toFixed(4), +(y / 1200).toFixed(4)], f = F => +(F / 2000 * 43.27).toFixed(2);
const S1 = [11.3, 27.48, 110], S1b = [12.3, 27.48, 110], S1c = [12.73, 27.48, 110], S2 = [-10.3, 30.12, -92.85];
const TOWER = { south: [-119.7, 78, 6], bend: [-91.3, 78, -6.2], east: [-70.2, 78, -30.4] }, at = (o, P) => Object.fromEntries(Object.entries(P).map(([k, [x, y]]) => [k, [o[k], px(x, y)]]));
/** things whose place and height the plan has: the mast by the stop and its arm, the post of 344, the hydrant, two plates by the walk, the far arm and masts at Del Amo Circle */
const T = { ...TOWER, bow: [-122.8, 47.6, 88.5], bowEnd: [-91.5, 47.6, 10.6], stopping: [10.47, 28.3, 101.7], limit: [8.92, 28.85, 87.1], mastTop: [14.2, 35.74, 128.15], armBase: [14.2, 30.29, 128.15], armTip: [-0.36, 32.27, 130.2], post: [12.32, 28.53, 114.53], hydrant: [13.02, 26.43, 117.22], dark: [65, 51, 891], hotelS: [-189.2, 67.5, -172.7], hotelN: [-181.4, 65.1, -229.9], farArm: [-33.64, 34.93, -116.36], mastA: [-66.1, 28.46, -119.9], mastB: [-61.8, 28.66, -123.7], lamp: [-98, 36.25, -95] };
export const STANDPOINTS = [
  s('IMG_0922', '18:31', 'cho', [...S1c, 326.54, 4.58, 0.76], f(1394), 'the bank\'s tower, the walk to the north, the strip of bare earth', { marks: at(T, { south: [348.4, 271.8], bend: [608, 260.2], east: [872, 286.9], stopping: [1242.5, 595], limit: [1408.5, 652] }) }),
  s('IMG_0927', '18:32', 'cho', [...S1, 190.5, 4.2, 0], f(1240), 'line 344\'s post, Carson Street, the hills to the south', { marks: at(T, { mastTop: [384, 113], armBase: [377, 491], armTip: [1232, 421], post: [279, 386], hydrant: [238, 865], dark: [487, 653] }) }),
  s('IMG_0931', '18:35', 'cho', [...S1b, 301.44, 5.45, 0.45], f(1240), 'the round houses, the low curved house, the tower', { marks: at(T, { south: [944, 350.4], bend: [1173, 307.8], east: [1445, 296.2], bow: [309, 508], bowEnd: [1068, 536] }) }),
  s('IMG_0930', '18:32', 'cho', [...S1, 173.94, 1.6, 0], f(19500), 'the dark tower to the south, the hills behind it', {}),
  s('IMG_0936', '19:12', 'lan', [...S2, 293.03, 5.9, 0.79], f(1234), 'the sun going down behind the flats, the hotel', { marks: at(T, { hotelS: [822, 503], hotelN: [1141, 534], farArm: [1307, 549], lamp: [310, 617] }) }),
  s('IMG_0937', '19:13', 'lan', [...S2, 292.0, 1.91, -0.2], f(2122), 'the hotel, the light at Del Amo Circle', { marks: at(T, { hotelS: [873, 277], hotelN: [1431, 326], mastA: [941, 730], mastB: [1134, 724] }) }),
  s('IMG_0940', '19:13', 'lan', [...S2, 281.4, 0.6, 0], f(4290), 'the sun behind the little tower of the flats', {}),
];
