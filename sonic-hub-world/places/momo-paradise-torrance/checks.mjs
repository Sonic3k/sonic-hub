// Mo-Mo-Paradise, Torrance, the noon of 21/8/2022: the table with the pot, the drinks' corner. Run from the module's folder after a build: node places/momo-paradise-torrance/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

const [a, b] = P.HOBS, bars = P.NOOK.box.bars;
await eatery('momo-paradise-torrance', {
  words: ['DRINK GARDEN'], seats: 2,
  dots: { noi: 'Nồi lẩu hai ngăn', thit: 'Khay thịt', nuoc: 'Quầy nước', 'ra-ngoai': 'Lối ra' },
  same: [['the second cooker one place (30 inches) down the table from the first:', a.z - b.z, 0.762, 0.02], ['by coolers of 41 cm the counter is a counter\'s 36 inches high:', P.NOOK.counter, 0.914, 0.02], ['the bars of the lit box in equal bays:', bars[1] - bars[0], bars[2] - bars[1], 0.01], ['and the last:', bars[3] - bars[2], bars[2] - bars[1], 0.01]],
  moments: [['2022-08-22T01:43', 'trua']],
});
