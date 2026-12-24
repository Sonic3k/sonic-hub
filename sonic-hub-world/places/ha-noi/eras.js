/* What the city's own numbers, which are those of June 2013, are taken for in an earlier year (engine/city/work.js: high; engine/city/belt.js: the far houses). Who drives in a year is the traffic's own to say (engine/city/traffic.js: YEARS).
   Made anew for other years: the school, Đội Cấn before it and Liễu Giai (buildings/nguyen-ba-ngoc, buildings/lieu-giai), Văn Miếu and the streets round it (buildings/van-mieu, fronts.js), toà Detech and its street
   (buildings/detech), and the four streets round the Phan Đình Phùng school, house by house (data/city/drawn). Of the rest of the city nothing more is said here than this: before 2003 its houses were lower, and few stood higher than eight floors. A guess. */
/** the flyover at the end of Liễu Giai was opened in October 2013: from then on the street is as in 2014 (his pictures of 30/11/2013) */
export const asIn = (y, date) => (y === 2013 && date && date >= '2013-10-10' ? 2014 : y);
/** where that does not hold: Daewoo and Daeha (1996-98) at the end of Liễu Giai; Văn Miếu, and the four streets round the Phan Đình Phùng school, known by themselves: [x, z, metres round it] (the far houses mind the first alone) */
const THERE = [[-290, 610, 120], [2030, -270, 330], [1900, -1500, 1210]];
/** near Liễu Giai, what came later: the raw house behind the corner (2009), the glass one beside it (2013), the two towers behind the Academy (2009) */
const RAW = [-380.3, -112.7, 26], GLASS = [-371, -96, 20], BACK = [-201, -105, 24];
const OLD = { low: 0.6, top: 27, keep: THERE, gone: [RAW, GLASS, BACK] };
/** what holds on a day ('2013-06-09'): null, all as the numbers have it. cranes: those over what was going up in June 2013 */
export function eraOf(day) {
  const y = asIn(+day.slice(0, 4), day); return y < 2003 ? OLD : y === 2013 ? null : { gone: [...(y < 2009 ? [RAW, BACK] : []), ...(y < 2013 ? [GLASS] : [])], cranes: y === 2012 };
}
