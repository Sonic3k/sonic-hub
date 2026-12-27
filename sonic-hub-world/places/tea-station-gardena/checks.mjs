// Tea Station, Gardena, the evenings of 28/12/2019 and 9/2/2020. Run from the module's folder after a build: node places/tea-station-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';
import { CUP } from './cup.js';

const y = P.SHELF.y, L = P.MIRROR.lamps, x = P.MIRROR.small.x;
await eatery('tea-station-gardena', {
  words: ['Tea Station'],
  dots: { coc: 'Cốc trà', hu: 'Kệ hũ trà', kinh: 'Cửa kính', 'ra-ngoai': 'Lối ra' },
  gone: { hu: ['muon'], kinh: ['toi'] },
  same: [['by a table of 75 cm the ceiling hangs at 9 ft:', P.H, 2.743, 0.03], ['the boards of the shelf stand one foot apart:', (y[4] - y[0]) / 4, 0.3048, 0.01], ['the case of cakes, 4 ft high:', P.CASE.h, 1.219, 0.02],
    ['the cup is one of 32 ounces, across its rim:', CUP.r1 * 2, 0.107, 0.002], ['by the cup of the second evening the table by the pane is 30 inches:', P.TABLE2.w, 0.762, 0.005],
    ['the lamps the pane gives back hang as high as on the first evening:', L.y, 2.98, 0.02], ['its strip of light runs as far off as the shop is wide:', P.PANE.z - P.MIRROR.strip[2], P.WALL - P.WEST, 0.9], ['the small lamps stand evenly:', (x[3] - x[0]) / 3, 1.35, 0.03]],
  moments: [['2019-12-29T08:24', 'toi', '2019-12-28'], ['2020-02-10T11:36', 'muon', '2020-02-09'], ['2020-01-20T10:00', 'toi', '2019-12-28']],
});
