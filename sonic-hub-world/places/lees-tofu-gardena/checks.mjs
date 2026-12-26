// Lee's Tofu, Gardena, the evening of 17/4/2022. Run from the module's folder after a build: node places/lees-tofu-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

const { TABLE: T, NEXT: N } = P;
await eatery('lees-tofu-gardena', {
  words: [],
  dots: { noi: 'Nồi đậu phụ hầm', com: 'Bát đá cơm trắng', 'mon-kem': 'Món kèm', 'ra-ngoai': 'Lối ra' },
  same: [['the table pushed against his is of the same make, 30 inches:', N.x1 - N.x0, T.x1 - T.x0, 0.01], ['by 24:', N.z1 - N.z0, T.z1 - T.z0, 0.01], ['a finger\'s breadth between them:', T.x0 - N.x1, 0.02, 0.012]],
  moments: [['2022-04-18T09:56', 'toi']],
});
