/* Phố Liễu Giai from Đội Cấn to Đào Tấn, and Đội Cấn from there to the mouth of ngõ 294, in three times:

     1996-2002   before Văn Cao was cut through (it was open for the SEA Games of December 2003): a T-junction; low houses under tiles; a wide new street with grass
                 and shrubs in its middle, young trees, the Academy of social sciences alone in a field, the embassy just built, an empty ground where Lotte came
     2003-2012   Văn Cao open; lawns, clipped hedges, beds of red leaves and two rows of royal palms, a path of small pink bricks along the kerb: his pictures of 18/8/2010
     2014        his pictures of 30/11/2013 and the street's of October 2014: the flyover of Kim Mã open in the middle of the street, kerbs in red and white
     2013        the flyover's building site in its middle, south of Phan Kế Bính

   What it rests on. The ground: the map, and pictures from the air of 30/3/2000, 5/11/2002, 9/2/2010, 30/9/2012 and 22/9/2014. The fronts of 2003-2014: the pictures taken
   from the street in October 2014 and April 2017, both sides laid flat and read house by house (width, floors, colour, what is sold; boards lettered anew, no telephone
   numbers, no trade marks). The fronts of 1996-2002: the plots from the air only, so roofs and heights are known by and large and the fronts are guessed.

   Seven plots, each fetched as he comes near; shapes and light made beforehand (data/nbn/: how). */
import * as P from '../plots.js';
import { DOTS } from './cards.js';
import { asIn } from '../../eras.js';
const OLD = [1990, 2002], MID = [2003, 2012], is = ([from, to], q) => ({ from, to, ...q });
const plot = (id, name, at, states, more = {}) => ({ id, name, at, reach: typeof matchMedia === 'function' && matchMedia('(pointer: coarse)').matches ? 150 : 330, own: true, dots: DOTS[id], asIn, states, ...more });
/** the crossing's trees, of the city's kinds: [x, z, kind (data/city/make/trees.py), how high, a throw of the dice]. Where they stand: the pictures from the air; what they are: those of 4/2017 */
const TREES = [[-371.5, -145, 4, 8.5, 0.2], [-363.2, -143.1, 3, 7.4, 0.7], [-350.8, -132.4, 3, 7, 0.4], [-349.1, -124.4, 1, 6.8, 0.1], [-347.2, -116.2, 3, 7.6, 0.9], [-362.8, -188.5, 6, 8.6, 0.3], [-360.4, -178.8, 6, 8.2, 0.8], [-315.1, -196.9, 6, 9, 0.5],
  [-313.9, -186.9, 6, 8.4, 0.1], [-304.2, -175.6, 1, 8.2, 0.6], [-305.6, -130.2, 6, 11.4, 0.4], [-304.4, -123.6, 3, 7.4, 0.2], [-297.7, -135.6, 1, 8, 0.7], [-297.5, -141.8, 3, 7.4, 0.5], [-295.5, -128.4, 1, 9, 0.3], [-293.1, -122.2, 10, 8, 0.8], [-291.9, -134.2, 1, 9.4, 0.1],
  [-291.8, -141.4, 1, 8.4, 0.9], [-288.9, -127.2, 9, 9.4, 0.4], [-286, -140.5, 1, 8, 0.6], [-285.5, -132.9, 9, 9.8, 0.2], [-282.7, -126.3, 9, 9, 0.7]];
/* From 2003 on the street is written down front by front with the others of the quarter (data/city/drawn/lieu-giai.txt, doi-can-tay.txt), and the city builds it. What is still made here for those years: the crossing with Đội Cấn, the middle
   south of Phan Kế Bính but for 2013, when the flyover's building site was in it, and the flyover. */
export const LIEU_GIAI = [
  plot('doi-can-tay', 'Phố Đội Cấn, từ ngõ 294 tới Văn Cao', [-470, -163], [is(OLD, { dark: true, ring: P.DC, glow: ['dc98'], net: 'dc98' })], { cut: P.CUT.DC }),
  plot('nga-tu-doi-can', 'Ngã tư Đội Cấn – Liễu Giai – Văn Cao', [-328, -150], [
    is(OLD, { ring: P.X, glow: ['x98'], net: 'x98', dark: true, shut: [P.VC] }), is([2003, 2013], { ring: P.X, glow: ['x10'], net: 'x10', trees: TREES }), is([2014, 2030], { ring: P.X, glow: ['x14'], net: 'x14', trees: TREES })], { cut: P.CUT.X }),
  plot('lieu-giai-bac', 'Phố Liễu Giai, đoạn đầu', [-312, -55], [is(OLD, { dark: true, ring: [P.P1W, P.P1E, P.P1M], glow: ['f198', 'm198'], net: 'l198' })], { cut: P.CUT.L1 }),
  plot('lieu-giai-giua', 'Phố Liễu Giai, đoạn giữa', [-280, 105], [is(OLD, { dark: true, ring: [P.P2W, P.P2E, P.P2M], glow: ['f298', 'm298'], net: 'l298' })], { cut: P.CUT.L2 }),
  plot('lieu-giai-nam', 'Phố Liễu Giai, đoạn cuối', [-232, 330], [
    is(OLD, { dark: true, ring: [P.P3W, P.P3E, P.P3M], glow: ['f398', 'm398'], net: 'l398', cut: P.CUT.L3 }), is(MID, { ring: P.P3M, glow: ['m310'], net: 'm310' }), is([2014, 2030], { ring: P.P3M14, glow: ['m314'], net: 'm314' })]),
  plot('cau-vuot-kim-ma', 'Cầu vượt Liễu Giai – Nguyễn Chí Thanh', [-190, 560], [
    is(OLD, { ring: P.HOARD, own: false, glow: [] }), is(MID, { ring: P.HOARD, own: false, glow: [] }), is([2014, 2030], { ring: P.FLY, glow: ['fly14'], net: 'fly14' })]),
];
