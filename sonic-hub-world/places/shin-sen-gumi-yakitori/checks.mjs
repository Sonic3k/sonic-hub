// Shin-Sen-Gumi Yakitori, Gardena, the noon of 6/5/2021: a lunch outdoors. Run from the module's folder after a build: node places/shin-sen-gumi-yakitori/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

await eatery('shin-sen-gumi-yakitori', {
  words: [],
  dots: { 'cot-let': 'Cốt lết chiên xù', canh: 'Canh miso', 'ra-ngoai': 'Lối ra' },
  same: [['by a soup bowl of 12 cm the round tray is 36 cm wide:', P.TRAY.r * 2, 0.36, 0.01], ['the bowls stand on it on either side alike, the rice:', P.TRAY.at[0] - P.RICE[0], 0.11, 0.03], ['the soup:', P.SOUP[0] - P.TRAY.at[0], 0.11, 0.03]],
  moments: [['2021-05-07T03:24', 'trua']],
});
