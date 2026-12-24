/* Days on which the streets round the lake were given to those on foot (sources: data/bo-ho/EVIDENCE.md). A day is '2010-01-01', an hour one of the page's (meta.js). */
const weekday = d => new Date(d + 'T00:00:00Z').getUTCDay();
/** the street of flowers along Đinh Tiên Hoàng, at the New Year of 2010 */
export const FLOWERS = { from: '2009-12-31', to: '2010-01-03' };
/** the ten days of the city's thousand years */
export const THOUSAND = { from: '2010-10-01', to: '2010-10-10' };
/** from 1 September 2016 (a Thursday, the eve of a holiday) the streets round the lake belonged to those on foot from seven on Friday evening till midnight on Sunday */
export const strolling = (d, h) => { if (!d || d < '2016-09-01') return false; const w = weekday(d); return w === 6 || w === 0 || d === '2016-09-02' || ((w === 5 || d === '2016-09-01') && h === 'toi'); };
/** which of the rings of ground in world/city/strolls.json is closed to wheels then: 'flowers', 'weekend' or null */
export const onFoot = (d, h) => (d && d >= FLOWERS.from && d <= FLOWERS.to ? 'flowers' : strolling(d, h) ? 'weekend' : null);
