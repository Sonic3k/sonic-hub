/* Days on which the streets round the lake were given to those on foot (sources: data/bo-ho/EVIDENCE.md). A day is '2010-01-01', an hour one of the page's (meta.js). */
const weekday = d => new Date(d + 'T00:00:00Z').getUTCDay();
/** the street of flowers along Đinh Tiên Hoàng, at the New Year of 2010 */
export const FLOWERS = { from: '2009-12-31', to: '2010-01-03' };
/** the ten days of the city's thousand years: no wheels round the lake then either */
export const THOUSAND = { from: '2010-10-01', to: '2010-10-10' };
export const thousand = d => !!d && d >= THOUSAND.from && d <= THOUSAND.to;
/** from 1 September 2016 (a Thursday, the eve of a holiday) the streets round the lake belonged to those on foot from seven on Friday evening till midnight on Sunday */
export const strolling = (d, h) => { if (!d || d < '2016-09-01') return false; const w = weekday(d); return w === 6 || w === 0 || d === '2016-09-02' || ((w === 5 || d === '2016-09-01') && h === 'toi'); };
/** the first days of the lunar year, 2002 (Nhâm Ngọ) and 2011 (Tân Mão): his pictures of both show the lake */
export const TET = [{ from: '2002-02-12', to: '2002-02-16' }, { from: '2011-02-03', to: '2011-02-07' }];
export const tet = d => TET.some(q => d >= q.from && d <= q.to);
/** days his own pictures show under a low white sky that throws no shadow, those of 2010 wet as well (the days about them are taken to have been alike): 'grey', 'wet' or null */
export const weather = d => (!d ? null : d >= FLOWERS.from && d <= FLOWERS.to ? 'wet' : tet(d) ? 'grey' : null);
/** the evenings of the week's end from the end of May 2017, with something played at seven places round the lake (data/bo-ho/make/evenings.py) */
export const evenings = (d, h) => h === 'toi' && d >= '2017-05-26' && strolling(d, h);
/** who is on the square before the statue of Lý Thái Tổ, from the day after it was opened: 'sang', 'chieu', 'toi', at the week's end on foot 'nghi'; nobody in particular at a feast, in the rain or while a stage stands there (data/bo-ho/make/garden.py) */
export const garden = (d, h) => (!d || d < '2004-10-08' || thousand(d) || tet(d) || weather(d) === 'wet' ? null : strolling(d, h) ? 'nghi' : h);
/** which of the rings of ground in world/city/strolls.json is closed to wheels then: 'flowers', 'weekend' or null */
export const onFoot = (d, h) => (!d ? null : d >= FLOWERS.from && d <= FLOWERS.to ? 'flowers' : strolling(d, h) || thousand(d) ? 'weekend' : null);
