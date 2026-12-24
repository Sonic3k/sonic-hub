/* What shows from where he stands, on foot down in the street before the estate, in its yard or in the alleys: worked out beforehand with rays from every three metres of that ground (sight-table.js, written by
   data/city/make/sight.py).
   roomsOf(set) → { of: (x, z) → the room of the set that lies there, -1: always drawn, seen: ({ x, y, z }) → [true, false, …]: which rooms show from there }: a set of the estate's surroundings, cut into its rooms
     (engine/glow.js: `rooms`), draws no more than what can be seen from there, whichever way he looks
   sees(id) → ({ x, y, z }) → whether that piece of the city, one with shapes of its own for other years (engine/city/plot.js), shows from there at all; null: the table does not know it
   Where the table has nothing to say, all of it shows. */
import { GROUND } from './walk.js';
import { TABLE as T } from './sight-table.js';

const [X0, Z0, X1, Z1] = T.box, W = Math.round((X1 - X0) / T.square), H = Math.round((Z1 - Z0) / T.square), VW = Math.round((X1 - X0) / T.step), VH = Math.round((Z1 - Z0) / T.step), at = c => T.letters.indexOf(c);
/** what one row of the table says of the step of ground he stands on: a number whose bits are what shows, -1: nothing is said */
function from(row, { x, y, z }) {
  const i = Math.floor((x - X0) / T.step), j = Math.floor((z - Z0) / T.step); if (Math.abs(y - GROUND - 1.52) > 0.6 || i < 0 || j < 0 || i >= VW || j >= VH) return -1;
  const k = 2 * (j * VW + i); return row[k] === '.' ? -1 : at(row[k]) * 64 + at(row[k + 1]);
}
export function roomsOf(set) {
  const t = T[set], all = Array(t.rooms).fill(true), made = new Map([[-1, all]]);
  return {
    of(x, z) { const i = Math.floor((x - X0) / T.square), j = Math.floor((z - Z0) / T.square); return i < 0 || j < 0 || i >= W || j >= H ? -1 : at(t.of[j * W + i]); },
    seen(p) { const m = from(t.from, p); if (!made.has(m)) made.set(m, all.map((_, k) => !!(m >> k & 1))); return made.get(m); },
  };
}
export function sees(id) { const k = T.plots.ids.indexOf(id); return k < 0 ? null : p => !!(from(T.plots.from, p) >> k & 1); }
