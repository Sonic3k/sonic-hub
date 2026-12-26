// Tofu Village, Gardena, the noon of 10/5/2021. Run from the module's folder after a build: node places/tofu-village-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

await eatery('tofu-village-gardena', {
  words: [],
  dots: { noi: 'Nồi đậu phụ hầm', com: 'Bát đá cơm gạo tím', 'mon-kem': 'Món kèm', 'ra-ngoai': 'Lối ra' },
  same: [['by a mat of 14 by 10 inches the table is 24 inches wide:', P.TABLE.x1 - P.TABLE.x0, 0.6096, 0.02], ['and 30 inches deep:', P.TABLE.z1 - P.TABLE.z0, 0.762, 0.02], ['the mat:', P.MAT.x1 - P.MAT.x0, 0.3556, 0.006]],
  moments: [['2021-05-11T03:23', 'trua']],
});
