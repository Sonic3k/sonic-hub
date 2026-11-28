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
// PROVISIONAL (engine's fixture): replaced at the merge — the flat of Vạn Bảo stands in for a place behind a door, until
// the places of this world are there (the inside of 20606 Anza, of Phở Huế Ơi)
import vanBao from '../van-bao-507/place.js';
const STAND_IN = {
  ...vanBao,
  views: { ...vanBao.views, cua: { name: 'Cửa', pose: [0.96, 1.52, 0.75, 150, -3] } },
  build(o) { const live = vanBao.build(o); o.ctx.hot.push({ id: 'ra-ngoai', pos: [0.96, 1.25, 0.12], r: 0.5 }); return live; },
  card: (id, s) => (id === 'ra-ngoai' ? { title: 'Cửa ra', body: [['p', 'Ra lại hẻm sau nhà.']] } : vanBao.card(id, s)),
};
// PROVISIONAL (engine's fixture): replaced at the merge — where he may walk behind 20606 Anza (the alley between the
// buildings' backs and the wall, his stall, the way in as far as the gate) and what stands in his way there (the wall,
// the gate, the two big bins and the carts before it), until anza.js says so itself
const ANZA_WALK = { area: [[3108.2, 8790.0, 3116.0, 8905.0], [3102.2, 8837.1, 3108.2, 8839.9], [3106.95, 8843.0, 3108.2, 8847.7]] };
const ANZA_SOLIDS = [
  { x0: 3116.15, x1: 3116.6, z0: 8790.0, z1: 8905.0, y0: 0, y1: 1.85 },
  { x0: 3106.7, x1: 3106.9, z0: 8842.75, z1: 8847.9, y0: 0, y1: 1.9 },
  { x0: 3108.5, x1: 3110.3, z0: 8843.8, z1: 8845.0, y0: 0, y1: 1.3 }, { x0: 3108.5, x1: 3110.3, z0: 8846.0, z1: 8847.2, y0: 0, y1: 1.3 },
  { x0: 3107.3, x1: 3107.9, z0: 8843.7, z1: 8846.8, y0: 0, y1: 1.05 },
];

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
    { id: 'anza-2019', at: [3250, 8820], reach: 1100, build: o => { const live = buildAnza(o); o.shared.solids.push(...ANZA_SOLIDS); return live; },   // PROVISIONAL (engine's fixture): the solids, the name and the walk — replaced at the merge
      name: 'Sau nhà 20606 Anza', walk: ANZA_WALK,
      near: { at: [3250, 8820], reach: 500, far: /^anza (ground|walls|trees)/ } },
  ],
  /* the doors that lead into a place and back (engine/world/foot.js) */
  // PROVISIONAL (engine's fixture): replaced at the merge
  interiors: [{ id: 'van-bao-507', place: STAND_IN, door: [3106.95, 1.6, 8845.6], out: [3111.6, 8845.5, 270], name: 'Nhà Vạn Bảo (đứng tạm sau cổng)' }],
  /* the tiles' streets wear the hotel place's own asphalt and sidewalk, so that a street runs on without a seam */
  paving: () => ({ road: X.asphalt('#363636', 9), walk: new THREE.MeshStandardMaterial({ map: concTex('#c6c2b8', 4, true), roughness: 0.9 }) }),
  /* his lists for the road, the one he kept longest first */
  music: { api: API, prefer: ['spotify-sonic3k-driving-1', 'spotify-sonic3k-driving-2', 'spotify-sonic3k-driving-vpop'], fallback: music },
  start: { route: 'esa-att', hour: 'sang' },
  /* on foot from the hotel's lot: the hotel place's own page */
  walk: 'esa-el-segundo-2015',
};
