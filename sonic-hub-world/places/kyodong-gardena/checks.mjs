// KyoDong Noodles, Gardena, 2/5 and 27/5/2021: a tray each. Run from the module's folder after a build: node places/kyodong-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

await eatery('kyodong-gardena', {
  words: [],
  dots: { mon: 'Hộp cơm', 'cu-cai': 'Củ cải vàng', 'ra-ngoai': 'Lối ra' },
  same: [['the tray, 16 by 12 inches:', P.SIZE[0], 0.4064, 0.005], ['by it the lunch box is a common one, 8 3/4 inches:', P.BOX.w, 0.222, 0.006], ['by 6 1/2:', P.BOX.d, 0.165, 0.004]],
  moments: [['2021-05-03T04:28', 'chieu', '2021-05-02'], ['2021-05-28T08:59', 'toi', '2021-05-27'], ['2021-05-27T23:47', 'toi', '2021-05-27']],
});
