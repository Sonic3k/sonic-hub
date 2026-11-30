/* South Bay, the country of his American years, as a world (engine/world): too wide to build at once, so its ground
   comes 500 m at a time as the car moves. What stands in it so far:
     · the tiles (world/, written by data/world.py from OpenStreetMap): the streets, buildings and lots of El Segundo
       for a kilometre round the first route;
     · three sites built by hand: the hotel of 2015 with the streets round it (places/esa-el-segundo-2015), held whole,
       the parking structure at 940 N Nash St where he left the car on working days (garage.js), and round home at
       20606 Anza Ave in Torrance: the alley behind it, the church's grounds on Emerald, the kerb on Spencer (anza.js);
     · two routes, there and back: Extended Stay ↔ level 3 of that parking structure, by the AT&T campus (DirecTV in
       2015) on Imperial Highway.
   The brief, what his photographs and papers say, and what is still guessed: claude/south-bay-de-bai.md and
   claude/south-bay-lai-xe-thiet-ke.md in the Project. */
import * as THREE from 'three';
import meta from './meta.js';
import esa from '../esa-el-segundo-2015/place.js';
import { X, concTex } from '../esa-el-segundo-2015/mat.js';
import { API } from '../../engine/hub.js';
import music from './music.js';
import { buildGarage } from './garage.js';
import { buildAnza } from './anza.js';
import G from './garage.json';
import AZ from './anza.json';
// PROVISIONAL (until the inside of his flat is merged: places/anza-20606): the flat of Vạn Bảo stands in behind his door
import vanBao from '../van-bao-507/place.js';
const STAND_IN = {
  ...vanBao,
  views: { ...vanBao.views, cua: { name: 'Cửa', pose: [0.96, 1.52, 0.75, 150, -3] } },
  build(o) { const live = vanBao.build(o); o.ctx.hot.push({ id: 'ra-ngoai', pos: [0.96, 1.25, 0.12], r: 0.5 }); return live; },
  card: (id, s) => (id === 'ra-ngoai' ? { title: 'Cửa ra', body: [['p', 'Ra lại sân trong.']] } : vanBao.card(id, s)),
};

export default {
  meta,
  far: 1500,
  /* the sky and sun of the hotel place: the same mornings and evenings over the same streets */
  light: esa.light,
  data: '../world/south-bay/',
  sites: [
    /* the hotel place whole: its streets and the buildings along them show from a kilometre off; the hotel itself, its
       lot, the cars in it and the room only from within 700 m */
    { id: 'esa-el-segundo-2015', at: [250, -10], reach: 1250, build: o => esa.build(o),
      near: { at: [10, 20], reach: 700, far: /^(ground|greenery|buildings|shops|metro|street )/ } },
    /* the parking structure: its shell and decks are a landmark of the campus from afar; what is inside (beams, lines,
       lamps, the cars in the stalls, the gates and their signs) only from within 300 m */
    { id: 'garage-940-nash', at: [(G.x0 + G.x1) / 2, (G.z0 + G.z1) / 2], reach: 950, build: o => buildGarage(o),
      near: { at: [(G.x0 + G.x1) / 2, (G.z0 + G.z1) / 2], reach: 300, far: /^garage shell/ } },
    /* round home: the wall, the buildings' backs and the trees show from a kilometre off; the gates, the bins, the poles'
       wires, the cars in the carports and the lamps only from within 500 m */
    { id: 'anza-2019', at: [3250, 8820], reach: 1100, build: o => buildAnza(o),
      near: { at: [3250, 8820], reach: 500, far: /^anza (ground|walls|trees)/ },
      /* on foot: the alley by the way in, the slab and the carport behind it, the passage to the court, the court (anza.json: house.walk) */
      name: 'Sau nhà 20606 Anza', walk: AZ.house.walk },
  ],
  /* the doors that lead into a place and back (engine/world/foot.js) */
  // PROVISIONAL: his own flat's door on the court (which door is GUESSED), the stand-in behind it — replaced when places/anza-20606 is merged
  interiors: [{ id: 'van-bao-507', place: STAND_IN, door: [3056.05, 1.6, 8835.62], out: [3056.05, 8834.35, 180], name: 'Nhà Vạn Bảo (đứng tạm sau cửa căn hộ)' }],
  /* the tiles' streets wear the hotel place's own asphalt and sidewalk, so that a street runs on without a seam */
  paving: () => ({ road: X.asphalt('#363636', 9), walk: new THREE.MeshStandardMaterial({ map: concTex('#c6c2b8', 4, true), roughness: 0.9 }) }),
  /* his lists for the road, the one he kept longest first */
  music: { api: API, prefer: ['spotify-sonic3k-driving-1', 'spotify-sonic3k-driving-2', 'spotify-sonic3k-driving-vpop'], fallback: music },
  start: { route: 'esa-att', hour: 'sang' },
  /* on foot from the hotel's lot: the hotel place's own page */
  walk: 'esa-el-segundo-2015',
};
