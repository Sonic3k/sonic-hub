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
import { buildAmie, amieFloor } from './amie.js';
import AM from './amie.json';
import { buildHueOi } from './hueoi.js';
import HUEOI from './hueoi.json';
import G from './garage.json';
import AZ from './anza.json';
import anza20606 from '../anza-20606/place.js';
import phoHueOi from '../pho-hue-oi/place.js';
import { placesOf } from '../../engine/atlas.js';

/* the scenes an inside of this region may be: an ordinary place each (README: "What a place is") */
const SCENES = { 'anza-20606': anza20606, 'pho-hue-oi': phoHueOi };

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
    /* 20710 Amie Ave ("Emerald Victoria"), where he stayed for a time in 2019: the house and its roofs, the lot and the palms
       from afar; windows, rails, the pool, the cars under the carports and the lamps only from within 450 m. He can
       walk there: from the stall through the house to the court and its pool, and along the two streets; its floor stands
       a metre over the street (amieFloor: the steps between) */
    { id: 'amie-20710', name: 'Emerald Victoria · 20710 Amie Ave', at: [4270, 8960], reach: 1100, build: o => buildAmie(o), walk: { area: AM.walk.area, floor: amieFloor },
      near: { at: [4270, 8960], reach: 450, far: /^amie (ground|walls|trees)/ } },
    /* the centre of shops on Inglewood Ave (Vons, Phở Huế Ơi): its ground, its buildings and its trees show from a kilometre
       off; the painted stalls, the cars in them, the lamps, the tables and the frames of the glass only from within 320 m */
    { id: 'hueoi-2021', name: 'Khu Vons · Phở Huế Ơi', at: [3025, 3290], reach: 1100, build: o => buildHueOi(o), walk: HUEOI.walk,
      near: { at: [3040, 3270], reach: 320, far: /^hueoi (ground|walls|trees)/ } },
  ],
  /* doors that lead into a place of its own (engine/world/foot.js): the bright dot on the door outside, where he stands
     when he comes back out, its name and the years it is there — all from the atlas (atlas/atlas.json: a place's `inside`).
     Here only which module builds each scene. */
  interiors: placesOf('south-bay').flatMap(p => (p.inside || []).filter(i => i.door && SCENES[i.scene]).map(i => ({
    id: i.scene, place: SCENES[i.scene], door: i.door, out: i.out, name: i.name, from: i.from, to: i.to, of: p.id }))),
  /* the tiles' streets wear the hotel place's own asphalt and sidewalk, so that a street runs on without a seam */
  paving: () => ({ road: X.asphalt('#363636', 9), walk: new THREE.MeshStandardMaterial({ map: concTex('#c6c2b8', 4, true), roughness: 0.9 }) }),
  /* his lists for the road, the one he kept longest first */
  music: { api: API, prefer: ['spotify-sonic3k-driving-1', 'spotify-sonic3k-driving-2', 'spotify-sonic3k-driving-vpop'], fallback: music },
  start: { route: 'esa-att', hour: 'sang' },
  /* on foot from the hotel's lot: the hotel place's own page */
  walk: 'esa-el-segundo-2015',
};
