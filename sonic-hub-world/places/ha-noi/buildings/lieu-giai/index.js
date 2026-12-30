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
/* From 2003 on the street is written down front by front with the others of the quarter (data/city/drawn/lieu-giai.txt, doi-can-tay.txt, nga-tu-lieu-giai.txt), and the city builds it, its roadways, its kerbs and the green in its middle too. What is still made here
   for those years: the flyover and its ramp. (Until 30/12/2026 the whole breadth of the street south of Phan Kế Bính was made here as well, 2003 to 2012 and from 2014 on: a bluish roadway with straight edges that ran over the measured kerbs on both sides.) */
/** the ramp's set (m314) without the roadway beside it, and without the lines on that: the city lays both. [x, z, x, z]: along its middle */
const RAMP = [-255.8, 223.5, -224.8, 384.5], rampOnly = (id, P, I) => {
  if (id !== 'asphalt' && id !== 'pl') return I; const [x0, z0, x1, z1] = RAMP, l = Math.hypot(x1 - x0, z1 - z0), out = [];
  for (let i = 0; i < I.length; i += 3) { const q = [I[i], I[i + 1], I[i + 2]]; if (Math.max(...q.map(k => P[3 * k + 1])) < -13.38) { if (id === 'asphalt' || q.some(k => Math.abs((P[3 * k] - x0) * (z1 - z0) - (P[3 * k + 2] - z0) * (x1 - x0)) / l > 9.3)) continue; for (const k of q) P[3 * k + 1] = -13.379; } out.push(...q); }
  return I.constructor.from(out);
};
export const LIEU_GIAI = [
  plot('doi-can-tay', 'Phố Đội Cấn, từ ngõ 294 tới Văn Cao', [-470, -163], [is(OLD, { dark: true, ring: P.DC, glow: ['dc98'], net: 'dc98' })], { cut: P.CUT.DC }),
  plot('nga-tu-doi-can', 'Ngã tư Đội Cấn – Liễu Giai – Văn Cao', [-328, -150], [is(OLD, { ring: P.X, glow: ['x98'], net: 'x98', dark: true, shut: [P.VC] })], { cut: P.CUT.X }),
  plot('lieu-giai-bac', 'Phố Liễu Giai, đoạn đầu', [-312, -55], [is(OLD, { dark: true, ring: [P.P1W, P.P1E, P.P1M], glow: ['f198', 'm198'], net: 'l198' })], { cut: P.CUT.L1 }),
  plot('lieu-giai-giua', 'Phố Liễu Giai, đoạn giữa', [-280, 105], [is(OLD, { dark: true, ring: [P.P2W, P.P2E, P.P2M], glow: ['f298', 'm298'], net: 'l298' })], { cut: P.CUT.L2 }),
  plot('lieu-giai-nam', 'Phố Liễu Giai, đoạn cuối', [-232, 330], [
    is(OLD, { dark: true, ring: [P.P3W, P.P3E, P.P3M], glow: ['f398', 'm398'], net: 'l398', cut: P.CUT.L3 }), is(MID, { ring: P.HOARD, own: false, glow: [] }), is([2014, 2030], { ring: P.P3D14, own: false, glow: ['m314'], net: 'm314', trim: rampOnly })]),
  plot('cau-vuot-kim-ma', 'Cầu vượt Liễu Giai – Nguyễn Chí Thanh', [-190, 560], [
    is(OLD, { ring: P.HOARD, own: false, glow: [] }), is(MID, { ring: P.HOARD, own: false, glow: [] }), is([2014, 2030], { ring: P.FLY, own: false, glow: ['fly14'], net: 'fly14' })]),
];
