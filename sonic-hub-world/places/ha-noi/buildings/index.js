/* The buildings of Hà Nội that were made one by one, each on its own plot (README: "A building at its door"; what such an
   object holds: engine/city/building.js). One line here, one folder beside this file. */
import detech from './detech/index.js';
import lotte from './lotte/index.js';
import ngo34 from './ngo-34/index.js';
import ground from './lotte/lot.js';
import nangHuong from './nang-huong/index.js';
import phanDinhPhung from './truong-phan-dinh-phung/index.js';
import baDinh from './moc-ba-dinh/index.js';
import { vanMieu, hoVan } from './van-mieu/index.js';
import { LAKE } from '../bo-ho/index.js';
import daeha from './daeha/index.js';
import school from './nguyen-ba-ngoc/index.js';
import { school as thongNhat, embassy } from './truong-thong-nhat/index.js';
import tenTen from './truong-10-10/index.js';
import { LIEU_GIAI } from './lieu-giai/index.js';
import { SONG_HONG } from '../song-hong/index.js';
import { CAU_BO_HANH } from './cau-bo-hanh.js';

export const BUILDINGS = [detech, lotte, ground, ngo34, nangHuong, phanDinhPhung, ...baDinh, vanMieu, hoVan, daeha, school, thongNhat, embassy, tenTen, ...LIEU_GIAI, ...LAKE, ...SONG_HONG, ...CAU_BO_HANH];
