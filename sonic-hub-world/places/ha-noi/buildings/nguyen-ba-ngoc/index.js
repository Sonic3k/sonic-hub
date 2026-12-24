/* Trường Tiểu học Nguyễn Bá Ngọc as it stood at 18 ngõ 294 Đội Cấn, with the lane that leads to it, from 1996 to 2014.

   What it rests on. 2014: his eleven pictures of 1/3/2014 (the way in from Đội Cấn, both stretches of the lane, the gate, the yard, the block and its rows), what they
   show measured by their own lenses, laid on the pictures from the air of 2012 and 2014 and, for the lane's fronts, on those taken from the street in 2018. The years
   1996-2002: the class pictures of 1997 to 2001 (the block with its hoop railings and its stair, the row under pink sheets, the bàng trees, the stage, the galleries'
   cement tiles, the drum) and the pictures from the air of 30/3/2000 and 5/11/2002. Of the lane in those years no picture is known: the same plots, lower and older,
   are a guess. Between 2003 and 2007 the yard may have changed more than once; from 2008 on the air shows it as in 2014. No face and no name of a pupil is here.

   Shapes and light were made beforehand (data/nbn/: how), one set for each of the two states; nets of what one may walk on lie beside them: the stair leads to the gallery
   upstairs, the class-rooms are open. */
import { NBN, CUT } from '../plots.js';
import { DOTS } from './cards.js';
export default {
  id: 'truong-nguyen-ba-ngoc', name: 'Trường Tiểu học Nguyễn Bá Ngọc (cơ sở cũ)', at: [-546, -92], reach: 230, own: true, ring: NBN, cut: CUT.NBN, dots: DOTS,
  states: [
    { from: 1990, to: 2002, glow: ['nbn98'], net: 'nbn98' },
    { from: 2003, to: 2030, glow: ['nbn14'], net: 'nbn14' },
  ],
};
