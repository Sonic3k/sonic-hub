/* The buildings of Hà Nội that were made one by one, each on its own plot (README: "A building at its door"; what such an
   object holds: engine/city/building.js). One line here, one folder beside this file. */
import detech from './detech/index.js';
import lotte from './lotte/index.js';
import phanDinhPhung from './truong-phan-dinh-phung/index.js';
import { vanMieu, hoVan } from './van-mieu/index.js';

export const BUILDINGS = [detech, lotte, phanDinhPhung, vanMieu, hoVan];
