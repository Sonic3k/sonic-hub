// Gong Cha, S Western Ave, Gardena, the evening sun of 5/4/2022. Run from the module's folder after a build: node places/gong-cha-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';
import { STANDPOINTS as SP } from './standpoints.js';

/** where the sun stood over a place at a moment (UTC): [azimuth from north, clockwise; height], degrees (NOAA's short formulas; good to a tenth or two) */
function sunAt(iso, lat, lon) {
  const D = Math.PI / 180, d = (Date.parse(iso) - Date.UTC(2000, 0, 1, 12)) / 864e5, g = (357.529 + 0.98560028 * d) * D, q = 280.459 + 0.98564736 * d, L = (q + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)) * D, e = (23.439 - 3.6e-7 * d) * D, ra = Math.atan2(Math.cos(e) * Math.sin(L), Math.cos(L)), dec = Math.asin(Math.sin(e) * Math.sin(L));
  const H = ((18.697374558 + 24.06570982441908 * d) % 24 * 15 + lon) * D - ra, h = Math.asin(Math.sin(lat * D) * Math.sin(dec) + Math.cos(lat * D) * Math.cos(dec) * Math.cos(H)), az = Math.atan2(-Math.sin(H), Math.tan(dec) * Math.cos(lat * D) - Math.sin(lat * D) * Math.cos(H)); return [(az / D + 360) % 360, h / D];
}
// the shop's −z is south: its +x west. The sun as built, against the sun of that minute (18:18:45 in California, UTC −7) over 33.864 N 118.309 W
const [az, up] = sunAt('2022-04-06T01:18:45Z', 33.864, -118.309), [sx, sy, sz] = P.SUN, built = [(Math.atan2(-sx, sz) * 180 / Math.PI + 180 + 360) % 360, Math.atan2(-sy, Math.hypot(sx, sz)) * 180 / Math.PI];

await eatery('gong-cha-gardena', {
  words: ['Gong Cha', 'GARDENA', 'Gong cha'],
  dots: { hoa: 'Bức tường hoa hồng', nang: 'Vệt nắng trên sàn', quay: 'Quầy', 'ra-ngoai': 'Lối ra' },
  same: [['the wall of roses is square, 8 ft 6 in:', P.ROSES.x1 - P.ROSES.x0, 2.591, 0.02], ['and as high:', P.ROSES.y1 - P.ROSES.y0, 2.591, 0.02], ['his telephone, the second time against the first:', SP[1].pose[1], SP[0].pose[1], 0.06], ['(degrees/100) the sun stands where it stood that minute, its height:', built[1] / 100, up / 100, 0.012], ['its bearing:', built[0] / 100, az / 100, 0.03]],
  walk: {
    from: [0, 0], to: { 'the roses': [-0.9, -4.3], 'the end of the counter': [-1.4, -2.9], 'the stools': [-0.2, -3.9] }, never: { 'behind the counter': [-2.9, -2.0], 'on a stool': [0.21, -4.55], 'outside the front': [1.6, -2.0] },
    stops: [[[-0.9, 1.59, -1.6, 0, 0], 2, -4.55, -1], [[-0.4, 1.59, -2.4, 270, 0], 0, -1.62, -1]],
  },
  stand: { hoa: [-0.9, 1.59, -1.8], nang: [-0.3, 1.59, -0.3], quay: [-0.4, 1.59, -1.6], 'ra-ngoai': [-0.6, 1.59, -1.6] },
});
