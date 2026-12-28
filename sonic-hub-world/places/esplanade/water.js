/* Where the water meets the sand at the Esplanade: the wet sand that mirrors the sky (IMG_1177, 1182, 1184), the thin sheet that runs up it and back, and the waves that break before it in lines along the shore (low ones on
   29/10/2022, IMG_1184; white and broad on 28/9/2019, IMG_2690). One sheet of its own for each day (engine/shorewater.js). */
import { ground, still, DAYS } from './plan.js';
import { shoreWater as sheet } from '../../engine/shorewater.js';

/** S: the measured sky's uniforms, shared */
export const shoreWater = (S, day) => sheet(S, { ground, still, sea: DAYS[day].sea, from: -900, to: 500 });
