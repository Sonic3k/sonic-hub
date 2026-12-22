/* Rows of things with the dates they stood there (from, to; a day or a day and an hour): read by the rooms that are shown by date (room.js) and, in Node, by
   their checks. Data only: nothing is imported here. */
/** is a row there at a moment ('2021-07-12', '2021-05-23T19:44')? */
export const there = (t, at) => (!t.from || at >= t.from) && (!t.to || at < t.to);
/** the moments at which something in a room changes, in order: between two of them it is one state */
export const changesOf = rows => [...new Set(rows.flatMap(t => [t.from, t.to]).filter(Boolean))].sort();
/** a place that looked otherwise in one stretch of days than in the next names its stretches (its meta's `phases`: [{ id, from, to, … }], days, oldest first): the one a day falls in —
    the last that had begun by then, before all of them the first */
export const phaseAt = (phases, day) => phases.reduce((got, p) => (day >= p.from ? p : got), phases[0]);
