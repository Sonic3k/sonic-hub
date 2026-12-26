// Tea Station, Gardena, the evening of 28/12/2019. Run from the module's folder after a build: node places/tea-station-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

const y = P.SHELF.y;
await eatery('tea-station-gardena', {
  words: ['Tea Station'],
  dots: { coc: 'Cốc trà', hu: 'Kệ hũ trà', 'ra-ngoai': 'Lối ra' },
  same: [['by a table of 75 cm the ceiling hangs at 9 ft:', P.H, 2.743, 0.03], ['the boards of the shelf stand one foot apart:', (y[4] - y[0]) / 4, 0.3048, 0.01], ['the case of cakes, 4 ft high:', P.CASE.h, 1.219, 0.02]],
  moments: [['2019-12-29T08:24', 'toi']],
});
