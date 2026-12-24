/* The way from phố Vạn Bảo to nhà 222C, on foot: alley 34 (a hundred metres to the west), lane 260 (sixty to the north) and the lane before the block, with its three staircases; behind the third, the innermost, is an inside
   (places/cau-thang-3; its door is the atlas's). Shapes and light were made beforehand like the estate's (world/ha-noi/ngo.glow; places/van-bao-507/data/make: ngo.py, bake_out.py) and wear the estate's pictures.

   What it rests on: street pictures laid out squarely, those of September 2018 for the alley's two ends and lane 260, of April 2022 for the stretch between; there are no earlier ones. The end wall of 222C that looks at the estate is from the
   film of June 2013. What is a guess: README, "The way to nhà 222C".

   Whoever looks down from the estate sees the same houses plainly, out of the estate's own set (the node `beyond` of `far`); this one is fetched when he is down in the street near the alley's mouth or in the alleys,
   and drawn only from there (`near`). The city has neither ground nor houses in the outline (streets.js gives them up from the beginning). */
import { inPiece } from '../../../../engine/nav.js';
import { GROUND } from '../../walk.js';
import { roomsOf } from '../../sight.js';
import { PLOT, WAYS, SIDES, STOPS } from './ground.js';

const outline = p => { const xs = p.filter((_, i) => i % 2 === 0), zs = p.filter((_, i) => i % 2); return { rings: [p], box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }; };
/* (each asked by `has`, as a net is: so it joins the streets' own ground, engine/world/foot.js) */
const piece = p => { const o = outline(p); return { box: o.box, has: (x, z) => inPiece(o, x, z) }; };
const AREA = Object.values(WAYS).map(piece), LANE = outline(WAYS.lane260).box;
/** where a line of points [x, z, …] that runs north and south has its x at that z */
const along = (l, z) => { let i = 2; const n = l.length, up = l[1] < l[n - 1]; while (i < n - 2 && (up ? z > l[i + 1] : z < l[i + 1])) i += 2; const t = Math.max(0, Math.min(1, (z - l[i - 1]) / (l[i + 1] - l[i - 1]))); return l[i - 2] + (l[i] - l[i - 2]) * t; };
/** the ground's height: lane 260 has a footway on either side of its asphalt, a kerb of seven centimetres */
function floor(x, z) {
  if (z > 1.6 && z < 58.8 && x > LANE[0] && x < LANE[2]) { const e = along(SIDES[0], z), w = along(SIDES[1], z), t = (e - x) / (e - w); return GROUND + (t < 0.2 || t > 0.86 ? 0.12 : 0.05); }
  return GROUND + 0.045;
}
const inBox = (b, x, z, m) => x > b[0] - m && x < b[2] + m && z > b[1] - m && z < b[3] + m, ALL = outline(PLOT).box;
export const ngo34 = {
  id: 'ngo-34', name: 'Ngõ 34 phố Vạn Bảo',
  ring: PLOT, ground: true, at: [-50, 26], reach: 190,
  /* down in the street from the mouth of lane 32 on, or anywhere about the alleys but in the estate's own yard and lane */
  near: p => p.y < GROUND + 4 && (p.x > 17 ? p.x < 46 && p.z > 5 && p.z < 92 : inBox(ALL, p.x, p.z, 30) && !(p.x > -14 && p.z < 17)),
  rooms: roomsOf('ngo'),                // (cut into parts round its corners, of which only those are drawn that show from where he stands)
  glow: ['ngo'], dir: '',
  walk: { area: AREA, floor, speed: 1.6, tapRange: 26 },
  nameAt: (x, z) => (z < 3 ? (x > -78 ? 'Nhà 222C, ngõ 260 Đội Cấn' : 'Ngõ 260 Đội Cấn') : x < -73.5 && z < 58 ? 'Ngõ 260 Đội Cấn' : 'Ngõ 34 phố Vạn Bảo'),
  solids: STOPS.map(([x0, y0, z0, x1, y1, z1]) => ({ x0, y0, z0, x1, y1, z1 })),
};
export default ngo34;
