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
import { slabTex } from './concrete.js';
import * as HP from '../esa-el-segundo-2015/plan.js';
import { API } from '../../engine/hub.js';
import { asphalt } from '../../engine/world/asphalt.js';
import music from './music.js';
import { buildGarage, walkFloor } from './garage.js';
import { buildOffice, officeWalk, officeAt } from './att-office.js';
import { buildAirfield } from './airfield.js';
import { buildAnza } from './anza.js';
import { buildGardenaStreets } from './gardena-streets.js';
import { buildAtt } from './att.js';
import { buildImperial } from './imperial.js';
import { buildAmie, amieFloor } from './amie.js';
import { buildEdge } from './edge.js';
import EDGE from './edge.json';
import AM from './amie.json';
import { buildHueOi } from './hueoi.js';
import HUEOI from './hueoi.json';
import G from './garage.json';
import AZ from './anza.json';
import WEATHER from './weather.json';
import anza20606 from '../anza-20606/place.js';
import gardena2112 from '../gardena-2112/place.js';
import phoHueOi from '../pho-hue-oi/place.js';
import { placesOf } from '../../engine/atlas.js';
import { LAYERS } from './layers.js';

/* the scenes an inside of this region may be: an ordinary place each (README: "What a place is") */
const SCENES = { 'anza-20606': anza20606, 'gardena-2112': gardena2112, 'pho-hue-oi': phoHueOi, 'esa-el-segundo-2015': esa };

/* rectangles less holes: each rectangle a hole touches is cut into what lies round it (pieces thinner than 30 cm go) */
function cut(rects, holes) {
  let out = rects;
  for (const h of holes) out = out.flatMap(r => {
    if (h[0] >= r[2] || h[2] <= r[0] || h[1] >= r[3] || h[3] <= r[1]) return [r];
    const x0 = Math.max(r[0], h[0]), x1 = Math.min(r[2], h[2]);
    return [[r[0], r[1], h[0], r[3]], [h[2], r[1], r[2], r[3]], [x0, r[1], x1, h[1]], [x0, h[3], x1, r[3]]].filter(q => q[2] - q[0] >= 0.3 && q[3] - q[1] >= 0.3);
  });
  return out.map(q => q.map(v => +v.toFixed(2)));
}
/* where he may walk at the hotel, from its plan (plan.js: LOT, WINGS, TOWER): its lot and the ground walkways round the
   three wings, up to their front walls; the stair towers are left out, so that the floor above is reached by the bright
   dot at the foot of the stair nearest his room of 2015 (the atlas: the room is an inside, there that year only) */
function hotelWalk() {
  const L = HP.LOT, N = HP.WINGS.north, M = HP.WINGS.main, F = HP.FRONT - 0.02;
  const area = [
    [L.fenceKerb, L.southKerb, N.x0 + F, HP.WINGS.south.z1],                      // west of the two long wings: the stalls, the drive, the walkway
    [N.x1 - F, L.southKerb, L.eastEdge, HP.WINGS.south.z1],                        // east of them, to the boundary's trees
    [N.x0, N.z1, N.x1, HP.WINGS.south.z0],                                         // between them
    [L.westDrive[0], M.z1 - F, L.eastEdge, L.southTail],                           // south of the main wing
    [L.westDrive[0], L.northEdge, L.eastEdge, M.z0 + F],                           // north of it
    [L.westDrive[0], L.northEdge, M.x0, L.southTail],                              // round its west end
    [M.x1 - 0.2, L.northEdge, L.eastEdge, L.southTail],                            // the forecourt and the drive east of the lobby
    [L.drive[0], L.walk, L.drive[1], L.northEdge],                                 // the way in, to Mariposa's walk
  ];
  const T = HP.TOWER, holes = [];
  for (const w of Object.values(HP.WINGS)) for (const t of w.towers) {
    const m = (t.a0 + t.a1) / 2, a = [m - T.w / 2, m + T.w / 2], k = HP.KERB + 0.05;
    if (w.axis === 'z') holes.push(t.side === 'A' ? [w.x0 - T.out, a[0], w.x0 + k, a[1]] : [w.x1 - k, a[0], w.x1 + T.out, a[1]]);
    else holes.push(t.side === 'A' ? [a[0], w.z0 - T.out, a[1], w.z0 + k] : [a[0], w.z1 - k, a[1], w.z1 + T.out]);
  }
  return { area: cut(area, holes), floor: (x, z, y) => HP.floorAt(x, z, y), holes };
}
/* the parking structure (A2: whole, from the mouths on Nash up the runs to his stall on the third floor and on): what is drawn there
   is what he walks — garage.js walkFloor and walkSolids; the height he stands at says which of its floors he is on */
const garageWalk = { area: [[G.x0, G.z0, G.x1, G.zc - 0.5], [G.x0, G.zc - 0.5, G.x1, G.zc + 0.5], [G.x0, G.zc + 0.5, G.x1, G.z1]], floor: walkFloor, wheels: true, nameAt: y => (Math.round(y / G.floor) + 1 === G.park.level ? 'Nhà để xe 940 N Nash · tầng 3' : null) };   // (nameAt: its name is its third floor's; on the others the atlas's for the place)
/* a piece of a street's walk where a spot stands on it (the walk 0.12 m over the street, as the tiles lay it): no site
   builds anything there; the entry only says where he may go on foot (no draw call) */
const walkOnly = (id, name, area) => ({ id, name, at: [(area[0][0] + area[0][2]) / 2, (area[0][1] + area[0][3]) / 2], reach: 0, build: () => ({}), walk: { area, floor: () => 0.12 } });

/* the days whose weather his pictures show to have been another than the hours' own (weather.json): the hour's light, with what was other that day laid over it */
/* the air of a wide country: a haze that thickens evenly from the eye on, the colour of the sky's rim — a third of a thing's colour is lost at a kilometre in the morning, a quarter in the
   evening light, and what is farther off shows through it (engine/world/far.js). The hotel's own page keeps its short white air: nothing of it lies farther than its fence. And few stars show over the lights of the basin */
const AIR = { sang: -0.00036, chieu: -0.00026, toi: -0.0002 };
const HOURS = Object.fromEntries(Object.entries(esa.light.hours).map(([k, h]) => [k, { ...h, sky: { ...h.sky, stars: h.sky.stars * 0.3 }, fog: [h.sky.horizon, AIR[k], 1] }]));
const DAYS = WEATHER.days.map(w => ({ ...w, sky: { ...HOURS[w.hour], ...w.light } }));

export default {
  woods: true,                                                                    // its streets' trees and palms are grown beforehand (data/woods.py, engine/world/woods.js)
  sparks: true,                                                                   // after dark the signals' lamps and the other cars' are bright points from however far (engine/world/tiles.js)
  traffic: true,                                                                  // (A3) other cars on its streets: its tiles hold their lanes (data/traffic.py)
  zones: true,                                                                    // (run 10) this world has a walk zone: world/zones.json, a list (data/walkzone.py); engine/world/app.js fetches it only when a place says so
  meta,
  far: 70000, walkFar: 70000,                                                     // (the mountains north of the basin are the farthest thing seen: some 60 km)
  /* the sky and sun of the hotel place: the same mornings and evenings over the same streets */
  light: { ...esa.light, hours: HOURS },
  weather: (when, hour) => DAYS.find(w => w.when === when && w.hour === hour) || null,   // (a day whose weather was another: engine/world/app.js)
  data: '../world/south-bay/',
  /* what stands beyond the squares held (engine/world/far.js; data/far.py wrote it): the city, the Palos Verdes hills at the end of his road home, the mountains north of the basin, the skylines. high: how thick the haze lies (GUESSED, by the look of the
     hills in his pictures: their tops clearer than their feet), near, rim: how much of the streets' haze lies before those hills and out to the mountains; hill: their colour in the sun and in the shade, by eye; city: how bright its lamps and its windows are after dark */
  beyond: { dir: 'far/', reach: 4200, air: {
    sang: { high: 130, near: 0.6, rim: 1.1, hill: ['#fff1dc', '#a9b8c8'], sun: 0.55, sky: 0.36 },
    chieu: { high: 150, near: 0.55, rim: 0.55, hill: ['#ffb27a', '#7f8ab0'], sun: 0.6, sky: 0.3 },
    toi: { high: 160, near: 0.8, rim: 0.9, hill: ['#9fb4ff', '#2a3146'], sun: 0.03, sky: 0.16, city: [1, 0.55] },
  }, stands: [[(G.x0 + G.x1) / 2, (G.z0 + G.z1) / 2, G.x1 - G.x0, G.z1 - G.z0, 0, G.floor * 4, '#b7b3a8', '#a9a69d'], ...Object.values(HP.WINGS).map(w => [(w.x0 + w.x1) / 2, (w.z0 + w.z1) / 2, w.x1 - w.x0, w.z1 - w.z0, 0, 8, '#cdbb98', '#8c8579'])] },
  layers: LAYERS,                                                                 // (what of the ground stood there on some dates only: 2015's, along his walk)
  sites: [
    /* the hotel place whole: its streets and the buildings along them show from a kilometre off; the hotel itself, its
       lot, the cars in it and the room only from within 700 m */
    { id: 'esa-el-segundo-2015', name: 'Extended Stay America', at: [250, -10], reach: 1250, build: o => esa.build(o), walk: hotelWalk(),
      near: { at: [10, 20], reach: 700, far: /^(ground|greenery|buildings|shops|metro|street )/ } },
    /* the parking structure: its shell and decks are a landmark of the campus from afar; what is inside (beams, lines,
       lamps, the cars in the stalls, the gates and their signs) only from within 300 m */
    { id: 'garage-940-nash', name: 'Nhà để xe 940 N Nash · tầng 3', at: [(G.x0 + G.x1) / 2, (G.z0 + G.z1) / 2], reach: 950, build: o => buildGarage(o), walk: garageWalk,
      near: { at: [(G.x0 + G.x1) / 2, (G.z0 + G.z1) / 2], reach: 300, far: /^garage shell/ } },
    /* the two dark towers of the campus on Imperial Highway: their glass, their feet, the ground before them as it was on
       the date shown (a building site to the spring of 2020, finished after): the towers from afar, the rest from within 420 m */
    { id: 'att-imperial', at: [790, -840], reach: 1400, stands: true, build: o => buildAtt(o), near: { at: [790, -850], reach: 420, far: /^att towers/ } },
    /* the same campus and its neighbours as the freeway sees them: the floors' pale lines, the names on the roofs' edges, the windows lit after dark, the red lamps (29/12/2022, from the I-105) */
    { id: 'imperial-row', at: [880, -840], reach: 1700, build: o => buildImperial(o) },
    /* the airport's south side, as his window showed it: aircraft on their stands, the white hall of 1929 */
    { id: 'airfield', at: [870, -1130], reach: 2300, build: o => buildAirfield(o) },
    /* the floor he worked on, up in the east tower: only drawn while he is in it */
    { id: 'att-office', name: 'Văn phòng · tầng 4', at: officeAt, reach: 75, build: o => buildOffice(o), walk: officeWalk },
    /* the row of places to eat on N Douglas St where he ate in the court behind its hedges (27 and 29/4/2021): its ground, walls and
       trees from afar, the tables, the umbrellas, the lamps' glass and the stalls' paint only from within 260 m; he can walk there */
    { id: 'douglas-831', name: '831 N Douglas', at: [1035, -515], reach: 1100, build: o => buildEdge(o), walk: { area: EDGE.walk.area, floor: () => EDGE.paving.y },
      near: { at: [1045, -505], reach: 260, far: /^edge (ground|walls|trees)/ } },
    /* the jacarandas of the two streets by his home in Gardena, in flower in their weeks (gardena-streets.json) */
    { id: 'gardena-jacarandas', at: [7300, 3530], reach: 900, build: o => buildGardenaStreets(o) },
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
    { id: 'amie-20710', name: 'Emerald Victoria · 20710 Amie Ave', at: [4270, 8960], reach: 1100, build: o => buildAmie(o), walk: { area: AM.walk.area, floor: amieFloor, outs: AM.walk.outs, streets: AM.walk.streets },   // (run 10: its ways out and the streets' walks, for the checks)
      near: { at: [4270, 8960], reach: 450, far: /^amie (ground|walls|trees)/ } },
    /* the centre of shops on Inglewood Ave (Vons, Phở Huế Ơi): its ground, its buildings and its trees show from a kilometre
       off; the painted stalls, the cars in them, the lamps, the tables and the frames of the glass only from within 320 m */
    { id: 'hueoi-2021', name: 'Khu Vons · Phở Huế Ơi', at: [3025, 3290], reach: 1100, build: o => buildHueOi(o), walk: HUEOI.walk,
      near: { at: [3040, 3270], reach: 320, far: /^hueoi (ground|walls|trees)/ } },
    /* pieces of the streets' walks where a spot of the atlas stands (the walk's band as the tiles lay it, measured there):
       by the parking structure on Nash St (on foot in 2015), and at the two kerbs by home where he parked */
    walkOnly('walk-imperial', null, [[920.0, -872.4, 940.0, -870.7]]),   // (A2f: before the DirecTV tower of 2015, on Imperial Hwy's south walk — z −873.1…−870.1 there on the tiles)
    walkOnly('walk-parkview', null, [[891.5, -485.0, 892.9, -465.0]]),   // (A2: before the FPT office; its walk x 891.3…893.1 on the tiles)
    walkOnly('walk-spencer', 'Spencer St', [[3364.0, 8625.25, 3388.0, 8626.45]]),
    walkOnly('walk-emerald', 'Emerald St', [[3281.0, 9006.25, 3305.0, 9007.45]]),
  ],
  /* doors that lead into a place of its own (engine/world/foot.js): the bright dot on the door outside, where he stands
     when he comes back out, its name and the years it is there — all from the atlas (atlas/atlas.json: a place's `inside`).
     Here only which module builds each scene. */
  interiors: placesOf('south-bay').flatMap(p => (p.inside || []).filter(i => i.door && (SCENES[i.scene] || i.stand)).map(i => ({
    id: i.scene, place: SCENES[i.scene], stand: i.stand, door: i.door, out: i.out, name: i.name, from: i.from, to: i.to, of: p.id }))),
  /* what the tiles' streets wear: the asphalt of engine/world/asphalt.js and the hotel place's own sidewalk, so that a walk runs on without a seam */
  paving: () => ({ road: asphalt(), walk: new THREE.MeshStandardMaterial({ map: slabTex('#c6c2b8', 4, true), roughness: 0.9 }), grain: true }),
  /* his lists for the road, the one he kept longest first */
  music: { api: API, prefer: ['spotify-sonic3k-driving-1', 'spotify-sonic3k-driving-2', 'spotify-sonic3k-driving-vpop'], fallback: music },
  start: { route: 'esa-att', hour: 'sang' },
};
