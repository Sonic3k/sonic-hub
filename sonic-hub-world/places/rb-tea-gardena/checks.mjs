// R&B Tea, Gardena, the noon of 6/4/2022. Run from the module's folder after a build: node places/rb-tea-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';
import { STANDPOINTS as SP } from './standpoints.js';

await eatery('rb-tea-gardena', {
  words: ['R  B', '&', 'TEA'],
  dots: { la: 'Bức tường lá', lan: 'Chậu lan trắng', quay: 'Quầy', 'ra-ngoai': 'Lối ra' },
  same: [['the shelf along the panes, a bar\'s 42 inches:', P.BAR.y, 1.067, 0.03], ['the low table, a table\'s 29 to 30 inches:', P.TABLE.h, 0.75, 0.02], ['the wall of leaves, 5 ft 3 in high:', P.LEAF.y1 - P.LEAF.y0, 1.60, 0.03], ['his telephone, the second time against the first:', SP[1].pose[1], SP[0].pose[1], 0.06]],
  walk: {
    from: [0, 0], to: { 'the leaves': [-0.5, -4.7], 'the shelf by the panes': [-1.15, -2.6], 'the counter': [0.55, -3.9] }, never: { 'behind the counter': [1.6, -4.2], 'on the black table': [1.05, -1.0], 'outside the panes': [-2.1, -2.5] },
    stops: [[[0, 1.5, -1.0, 0, 0], 2, -4.95, -1], [[0, 1.5, -1.0, 90, 0], 0, 0.62, 1], [[0, 1.5, -2.0, 270, 0], 0, -1.22, -1]],
  },
  stand: { la: [-0.5, 1.5, -2.6], lan: [0.35, 1.5, -0.4], quay: [0.1, 1.5, -2.6], 'ra-ngoai': [0, 1.5, -0.8] },
});
