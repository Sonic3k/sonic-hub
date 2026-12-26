/* The signals' timing, the same for the page and for anything that drives a route off it (tools/route-feel.mjs, which the
   bake runs): a junction's number is taken from its own map nodes (data/streets.py `sig`), the clock is the world's.
   Each junction's group has its own yellow (index.json `yellow`, by its approaches' posted speed: CA MUTCD Table
   4D-101.b(CA) — world.py YELLOW_BY_MPH); a group without one has the old 3.5 s. The round stays 64 s: what the yellow
   takes, the green gives. */
export const CYCLE = 64;
const GO = 29.5;                       // s: green and yellow together, each group's half of the round less 2.5 s all stopped
const YELLOW = new Map();              // junction · 2 + group → seconds of yellow
/** the yellows the bake timed: { junction: [group 0, group 1] } (index.json `yellow`) */
export function setYellows(table) {
  for (const [j, ys] of Object.entries(table || {})) (ys || []).forEach((y, g) => { if (y) YELLOW.set(+j * 2 + g, y); });
}
export function yellowOf(junction, group) { return YELLOW.get(junction * 2 + (group ? 1 : 0)) ?? 3.5; }
/** what a signal shows the traffic of one group at a time: 0 red, 1 yellow, 2 green. Every junction runs the same
 *  64 s round (green, then its yellow, to 29.5 s; 2.5 s with everyone stopped), each started at its own moment. */
export function signalState(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u < GO - yellowOf(junction, group) ? 2 : u < GO ? 1 : 0;
}
/** seconds of yellow left before that group's light turns red (0 unless it is yellow) */
export function untilRed(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u >= GO - yellowOf(junction, group) && u < GO ? GO - u : 0;
}
/** seconds that group may still go: of its green and yellow together (0 at red) */
export function untilStop(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u < GO ? GO - u : 0;
}
/** seconds until that group's light next turns green (0 while it is green) */
export function untilGreen(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u < GO - yellowOf(junction, group) ? 0 : CYCLE - u;
}
