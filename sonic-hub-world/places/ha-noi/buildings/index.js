/* The buildings of Hà Nội that were made one by one, each on its own plot (README: "A building at its door"; what such an
   object holds: engine/city/building.js). One line here, one folder beside this file. */
import lotte from './lotte/index.js';
import { LAKE } from '../bo-ho/index.js';

export const BUILDINGS = [lotte, ...LAKE];
