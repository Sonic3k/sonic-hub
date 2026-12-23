/* Cebu, the country of his onsite stay of October 2020 to March 2021, as a world (engine/world) walked on foot: no
   car and no route — he went everywhere on foot. What stands in it:
     · the tiles (world/, written by data/bake.py from OpenStreetMap): the streets, walks, medians, buildings, lots,
       trees and lamps of the city for some 2.5 km round Cebu IT Park, as they stood in 2021 where the map is of later;
     · one site built by hand (itpark.js): Avida Towers Cebu where he lived, eBloc 3 where he worked, Sugbo Mercado, The
       Pyramid, the cranes on Avida Riala, the hills behind the city; he may walk all over IT Park and the streets that
       edge it (itpark.json: walk);
     · one door: Tower 2's lobby, which leads up to his studio on the 23rd floor (places/avida-cebu-t2).
   What rests on what, and what is guessed: README "cebu: what it rests on". */
import * as THREE from 'three';
import meta from './meta.js';
import { concTex } from '../esa-el-segundo-2015/mat.js';
import { roadTex } from './park/mat.js';
import { buildItPark, walk } from './itpark.js';
import studio from '../avida-cebu-t2/place.js';
import { placesOf } from '../../engine/atlas.js';

/* the scenes an inside of this region may be: an ordinary place each (README: "What a place is") */
const SCENES = { 'avida-cebu-t2': studio };

/* The sun over Cebu (10.33° N, 123.91° E; UTC+8) on 5/3/2021, the day of his walk in IT Park: at 7:45 it stood at 102°
   (east by south), 25° up; at 17:30 at 263°, 5° up, behind the towers along I. Villa Street. Light travels away from the sun. */
const dir = (az, alt) => { const a = az * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
export const SUN = { sang: dir(102, 25), chieu: dir(263, 5), toi: dir(200, 55) };

const lin = (r, g, b) => new THREE.Color(r, g, b);          // a colour of light, linear, brighter than white if need be
const light = {
  sun: SUN.sang,
  outdoor: true,
  shadow: { center: [60, 3, -120], left: -70, right: 70, top: 70, bottom: -70, near: 1, far: 520, back: 240, follow: 24, bias: -0.0004, normalBias: 0.03 },
  lamps: {},
  hours: {
    sang: {
      sky: { top: '#5f95d6', mid: '#a9c5e1', horizon: '#dfe6ea', ground: '#7d7a72', sun: '#fff6e0', glow: '#fff2d8', stars: 0, clouds: [0.52, '#f7f7f4', '#a6aeb7'] },
      sun: ['#fff1dc', 2.7], hemi: ['#d2e0ee', '#9c9486', 1.4], room: ['#c4bdb1', '#bdb3a2', '#6f6a62', '#ffffff'], env: 0.55, exposure: 1.0,
      fog: ['#d3dde3', 220, 1350],
      lamps: {}, lit: false,
    },
    /* the colours of this sky are those of his pictures of 5/3/2021, 17:27–17:31, taken back through the camera's own way with light:
       clear and blue to the east over Central Bloc (IMG_5131, 5132), white round the low sun behind eBloc 3 (IMG_5140, 5141) */
    chieu: {
      dir: SUN.chieu,
      sky: { top: lin(0.108, 0.225, 0.72), mid: lin(0.155, 0.42, 1.35), horizon: lin(0.42, 0.72, 1.35), ground: '#6a675f', sun: '#fff0c8', glow: lin(1.12, 1.12, 1.24), stars: 0 },
      sun: ['#ffdcb4', 1.05], hemi: ['#d4e4f3', '#94918b', 1.95], room: ['#c9bfb6', '#c0b2a4', '#8d8a84', '#ffcf98'], env: 0.32, exposure: 1.06,
      fog: ['#bcd2f0', 260, 1500],
      lamps: {}, lit: false,
    },
    /* the evening's: an overcast sky the city lights from below, darkest and bluest overhead (IMG_4820, 22/1/2021 at 21:00) */
    toi: {
      dir: SUN.toi,
      sky: { top: '#242a38', mid: '#2a303f', horizon: '#3a3a42', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0 },
      sun: ['#9fb4ff', 0.16], hemi: ['#4c586e', '#2e2a24', 1.15], room: ['#2e2a28', '#262220', '#1b1612', '#ffc788'], env: 0.18, exposure: 1.14,
      fog: ['#2a2e3a', 160, 1100],
      lamps: {}, lit: true,
    },
  },
};

export default {
  meta,
  far: 1500,
  flat: 220,          // (he walks here, he never sees the city from above but from his own window: a square's roads and kerbs from no further than this)
  light,
  data: '../world/cebu/',
  sites: [
    /* IT Park by hand: the towers, the cranes and the hills show from anywhere in it; the tents, the signs, the door's
       glass and the bulbs only from within 700 m */
    { id: 'cebu-itpark', name: 'Cebu IT Park', at: [60, -120], reach: 4000, build: o => buildItPark(o, SUN), walk,
      near: { at: [0, -80], reach: 700, far: /^itpark (towers|cranes|hills)/ } },
  ],
  /* the doors that lead into a place of its own (engine/world/foot.js), all from the atlas (atlas/atlas.json: a place's
     `inside`); here only which module builds each scene */
  interiors: placesOf('cebu').flatMap(p => (p.inside || []).filter(i => i.door && SCENES[i.scene]).map(i => ({
    id: i.scene, place: SCENES[i.scene], door: i.door, out: i.out, name: i.name, from: i.from, to: i.to, of: p.id }))),
  /* the streets round IT Park are poured concrete, a warm grey (his pictures of I. Villa Street; the satellite's of the others) */
  paving: () => ({ road: new THREE.MeshStandardMaterial({ map: roadTex(), roughness: 0.93 }), walk: new THREE.MeshStandardMaterial({ map: concTex('#c9c5bb', 4, true), roughness: 0.9 }) }),
  /* no car of his here: no music for the road */
  music: null,
  /* he went on foot: no route; he starts at the first place of the moment (the atlas: Avida Towers Cebu), at half past five */
  start: { route: null, hour: 'chieu' },
};
