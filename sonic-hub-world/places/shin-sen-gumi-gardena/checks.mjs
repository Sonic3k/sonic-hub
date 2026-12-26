// Shin-Sen-Gumi, the ramen house, Gardena, the evening of 11/4/2022. Run from the module's folder after a build: node places/shin-sen-gumi-gardena/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

await eatery('shin-sen-gumi-gardena', {
  words: [],
  dots: { mi: 'Bát ramen', nan: 'Giàn nan gỗ', 'ra-ngoai': 'Lối ra' },
  same: [['by the ceiling\'s boards of 2 by 4 ft the table is 2 ft wide:', P.TABLE.x1 - P.TABLE.x0, 0.6096, 0.02], ['the posts of the screen stand in equal bays:', P.GRILLE.posts[1] - P.GRILLE.posts[0], P.GRILLE.posts[2] - P.GRILLE.posts[1], 0.04], ['the back of the bench, its cap:', P.PANEL.h, 1.37, 0.05]],
  moments: [['2022-04-12T09:23', 'toi']],
});
