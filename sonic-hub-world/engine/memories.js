/* His memories at the places of the atlas (atlas/memories.json, written by tools/memories.mjs): which event, episode or album of Sonic Hub was at which built place, and at what moment.
   Ids and dates only; what a memory is called is asked of the hub when it is shown. README: "Memories". */
import MEMORIES from '../atlas/memories.json' with { type: 'json' };
import { place, whenOf } from './atlas.js';

/** the tied memories (of one region, or all), oldest first, one for each occasion: a row that says `of` is already told by another. A place that is gone from the atlas takes its rows with it */
export const memoriesOf = (regionId = null, M = MEMORIES) => M.rows.filter(r => { const p = place(r.place); return !r.of && p && p.level >= 1 && ((p.spots || []).length || (p.inside || []).length || p.at) && (!regionId || p.region === regionId); });
/** the day of a tied memory where it happened: "2021-08-14" (its moment is written on Vietnam's clock) */
export const memoryDay = m => (whenOf(m.at, m.tz || 0) || { when: m.at.slice(0, 10) }).when;
