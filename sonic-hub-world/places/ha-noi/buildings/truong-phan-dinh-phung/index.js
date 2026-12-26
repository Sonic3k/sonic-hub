/* The Phan Đình Phùng high school as the streets round it see it: its main building and its trees over the wall, the gate on Cửa Bắc, and
   on the south side whatever stood there in the year: until the end of 2009 the ground toward Phan Đình Phùng was another school's, and so was
   the gate on that street; the board with this school's name hangs there after that. The same shapes one walks among behind the gate (places/phan-dinh-phung), without
   what is thin, small or indoors, made and lit by the same scripts (places/phan-dinh-phung/data/make/sets_out.py) in the school's own
   axes; `stand` lays those down in the region.

   Its place: the main building's south-west corner and the direction of its front, read off its outline on the map
   (OpenStreetMap, way 196922378; the school's ground is way 698018241) and held against the pictures from the air. */
const TURN = 15.106 * Math.PI / 180, C = Math.cos(TURN), S = Math.sin(TURN), AT = [1978.8, -1923.4];
/** a point of the school's own plan (metres along the main building, metres into the yard) in the region's */
export const inRegion = (u, v) => [AT[0] + u * C + v * S, AT[1] - u * S + v * C];
/** its ground, to a hand's breadth outside its walls: along Cửa Bắc these follow the street, not the yard (nhab.py: WEST, SOUTHW, SOUTHE) */
const RING = [[-7.3, -14.7], [95, -14.7], [95, 57], [76.6, 57.5], [76.6, 111.3], [49, 111.2], [8, 111.2], [0.8, 112.0], [-12.6, 112.6], [-14.1, 110.8], [-14.2, 106.6], [-13.3, 99.4], [-11.9, 90.7], [-9.9, 78.4], [-8.2, 67.6], [-7.6, 61.6], [-7.5, 57.2], [-7.3, 57]];
export default {
  id: 'truong-phan-dinh-phung', name: 'Trường THPT Phan Đình Phùng', at: inRegion(36, 40), reach: 240,
  ring: RING.flatMap(([u, v]) => inRegion(u, v)),
  /* what always stood, and on the south side whatever stood there on the day (places/phan-dinh-phung/meta.js: phases) */
  glow: ['pdp', { set: 'pdp-cu', to: '2008-03-31' }, { set: 'pdp-dang', from: '2008-04-01', to: '2009-11-30' }, { set: 'pdp-moi', from: '2009-12-01' }],
  pictures: '../phan-dinh-phung/', stand: { at: [AT[0], -13.4, AT[1]], turn: TURN }, waited: 160,
};
