/* Where flat 507 stands on the earth, and which way its drawing is turned: the one place that says so (the flat's sun,
   the Ba Đình world and its scenes all read it). Worked out from block K4's outline on the map (OSM way 1292544279,
   72.1 × 11.4 m: its long side runs 13.73° south of east) and from the 2013 videos (the end wall with the loggia and the
   big room's window faces WNW — the evening sun comes straight in at 3:06 of MVI_3109 — and the gallery runs along the
   NNE side). See places/ba-dinh/data/city.py, "THE FRAME".

   The drawing's frame: x along the end wall, z along the gallery, y up from the fifth floor. Its north (−z) lies TURN
   degrees clockwise of true north (ESE); its origin, the living room's inner north-west corner, stands over the
   point (LAT, LON), GROUND metres below the fifth floor. */
import { sunAt, turnDir } from '../../engine/sun.js';

export const LAT = 21.0342227, LON = 105.8161668, TZ = 7;
export const TURN = 103.73, GROUND = -13.4;
const a = TURN * Math.PI / 180, C = Math.cos(a), S = Math.sin(a);
/** a point of the drawing (x, z) on the ground of the world (x east, z south, metres from the same origin) */
export const toWorld = (x, z) => [x * C - z * S, x * S + z * C];
/** and back */
export const fromWorld = (x, z) => [x * C + z * S, -x * S + z * C];
/** the way the sunlight travels at a moment (2013-06-15T18:05, Hanoi's clock), in the drawing's frame */
export const sunIn = local => turnDir(sunAt(local, TZ, LAT, LON).dir, TURN).map(v => +v.toFixed(4));
/** the moments the flat's hours stand for: a June day, as the videos were (June 2013) */
export const MOMENTS = { sang: '2013-06-15T06:45', chieu: '2013-06-15T18:05', toi: '2013-06-15T21:00' };
