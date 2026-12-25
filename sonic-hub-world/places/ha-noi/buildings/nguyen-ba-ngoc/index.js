/* Trường Tiểu học Nguyễn Bá Ngọc as it stood at 18 ngõ 294 Đội Cấn, with the lane that leads to it and with what shares its ground: đình làng Kim Mã Thượng at the yard's
   northern side, the shrine of the Mothers by the gate, the keeper's house with the drum between the two.

   What it rests on. Where things stand: one ground plan in which hang the pictures from the air of 2000 to 2021 (some forty; the lean of the sharpest taken out), his four
   pictures of the gate of 1/3/2014, his class pictures of 1997 to 2001 and those of 20/11/2001, and press pictures of 3/2011, 10/2016 and 1/2020, each camera solved; what is
   seen in several of them lies within a third of a metre of its place. The lane before the gate, house by house: six pictures of that day solved together, the gate square
   with the lane, fronts, canopies and balconies within a hand's breadth near the gate, some 0.3 m toward the bend. The lane from the street to the bend: his first four pictures
   of that day, laid on two pictures from the air that lean opposite ways and on two street panoramas of 2017; what a picture shows stands within 0.1 to 0.3 m, the houses set
   back from the street within about a metre. How things look, by time:
     to 2001     the class pictures: the block with its hoop railings and its straight stair, the southern row under pink sheets, two bàng trees and a bauhinia, the stage before
                 the block, the galleries' cement tiles, the horn. The lane, the gate, the hall's front and the shrine's ground of those years are in no picture: guessed
     2002-2011   from the air: a red roof on the block, a light roof on red posts in the middle of the yard, the shrine (all there on 5/11/2002, none on 30/3/2000), the stage
                 under a canopy at the northern end; the gate and the shrine as photographed in 3/2011. The lane as in 2014: no picture is known
     from 2012   his pictures of 1/3/2014 through the gate; the keeper's house, the shrine and its posts measured from the press pictures; the shade cloth and the trees from the air
   Never seen in any picture, and so a guess at all times: the inside of the hall and the middle of its front, the front of the eastern row, the insides of the class-rooms.
   No face and no name of a pupil is here.

   Shapes and light were made beforehand (data/nbn/: how), one set for each of the three times; nets of what one may walk on lie beside them: the stair leads to the gallery
   upstairs and on to the terrace, the class-rooms and the hall are open. */
import { NBN, NBN03, CUT } from '../plots.js';
import { DOTS } from './cards.js';
const state = (from, to, n) => ({ from, to, glow: [n], net: n, ...(from >= 2003 ? { ring: NBN03, lift: 0.012 } : {}) });      // (up to 2002 Đội Cấn before it is a plot of its own, edge to edge; from 2003 on the city draws it, and its ground runs in under this one's)
export default {
  id: 'truong-nguyen-ba-ngoc', name: 'Trường Tiểu học Nguyễn Bá Ngọc (cơ sở cũ)', at: [-546, -92], reach: 230, own: true, ring: NBN, cut: CUT.NBN, dots: DOTS,
  states: [state(1990, 2001, 'nbn98'), state(2002, 2002, 'nbn11'), state(2003, 2011, 'nbn11'), state(2012, 2030, 'nbn14')],
};
