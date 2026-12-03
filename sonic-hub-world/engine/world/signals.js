/* The signals' timing, the same for the page and for anything that drives a route off it (tools/route-feel.mjs, which the
   bake runs): a junction's number is taken from its own map nodes (data/streets.py `sig`), the clock is the world's. */
export const CYCLE = 64;
/** what a signal shows the traffic of one group at a time: 0 red, 1 yellow, 2 green. Every junction runs the same
 *  64 s round (26 s green, 3.5 s yellow, 2.5 s with everyone stopped), each started at its own moment. */
export function signalState(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u < 26 ? 2 : u < 29.5 ? 1 : 0;
}
/** seconds of yellow left before that group's light turns red (0 unless it is yellow) */
export function untilRed(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u >= 26 && u < 29.5 ? 29.5 - u : 0;
}
/** seconds until that group's light next turns green (0 while it is green) */
export function untilGreen(junction, group, time) {
  const t = (((time + junction * 17.3) % CYCLE) + CYCLE) % CYCLE, u = group ? (t + CYCLE / 2) % CYCLE : t;
  return u < 26 ? 0 : CYCLE - u;
}
