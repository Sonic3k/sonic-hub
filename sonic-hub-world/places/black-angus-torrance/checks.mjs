// Black Angus Steakhouse, Torrance, the evening of 28/5/2022: one seat, five looks at the table by the clock. Run from the module's folder after a build: node places/black-angus-torrance/checks.mjs  (what holds for all of them: tools/eatery-checks.mjs)
import { eatery } from '../../tools/eatery-checks.mjs';
import * as P from './plan.js';

const eve = ['h1759', 'h1802', 'h1806', 'h1827', 'h1900'], pic = P.ROOM.pictures;
await eatery('black-angus-torrance', {
  words: [],
  dots: { dia: 'Đĩa trống', 'banh-mi': 'Bánh mì', tuong: 'Cuối phòng', 'ra-ngoai': 'Lối ra' },
  gone: { dia: ['h1802'], 'banh-mi': ['h1759', 'h1827', 'h1900'] },
  shows: Object.fromEntries(eve.map(h => [h, h])),
  black: { IMG_0418: 0.16 },                                      // (a dark house: 11 % of his own picture is as black)
  same: [['by a salt cellar of 11.7 cm the table is a table\'s height:', P.TABLE.h, 0.75, 0.02], ['the three framed pictures hang in one line:', pic[0][1], pic[2][1], 0.03], ['and as far from one another:', pic[1][0] - pic[0][0], pic[2][0] - pic[1][0], 0.08]],
  moments: [['2022-05-29T07:59', 'h1759'], ['2022-05-29T08:02', 'h1802'], ['2022-05-29T08:06', 'h1806'], ['2022-05-29T08:27', 'h1827'], ['2022-05-29T09:00', 'h1900']],
});
