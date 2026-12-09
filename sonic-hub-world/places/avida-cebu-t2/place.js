/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 — 19 November 2020 to March 2021: the place as the engine
   sees it — where things are (plan.js), how it is lit at the Cebu world's three hours, the tour, how it is built, and
   what the window looks out on (view.js). It is a place of its own (its own page) and a place entered from the world
   (by Tower 2's lobby door on I. Villa Street): see the README's contract "Adding an inside". Nothing is made when this
   file is read. */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { mats, buildShell, buildThings } from './room.js';
import { buildView, FRAME, FOG } from './view.js';
import { card, notes, sayYear } from './cards.js';

const { W, D, H, E, WIN, DOOR, TABLE, TV, BED, LAMP } = P;

/* The sun over Cebu on 5/3/2021, as the world has it (places/cebu/place.js: SUN — the checks hold the two equal): at 7:45
   at 102°, 25° up; at 17:30 at 263°, 5° up. The room's own north is its window (FRAME.axis, 22.4° on the compass), so
   each bearing is turned by that much. The window looks away from both suns: no sunlight comes in, his pictures agree. */
export const SUN_AT = { sang: [102, 25], chieu: [263, 5], toi: [200, 55] };
const dir = (az, alt) => { const a = (az - FRAME.axis) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const SUN = { sang: dir(...SUN_AT.sang), chieu: dir(...SUN_AT.chieu), toi: dir(...SUN_AT.toi) };

const light = {
  sun: SUN.sang,
  outdoor: true,
  shadow: { center: [W / 2, 1.5, D / 2], left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 70, back: 34 },
  lamps: { tran: [LAMP[0], H - 0.5, LAMP[1], 8] },
  hours: {
    sang: {
      sky: { top: '#5f95d6', mid: '#a9c5e1', horizon: '#dfe6ea', ground: '#7d7a72', sun: '#fff6e0', glow: '#fff2d8', stars: 0, clouds: [0.52, '#f7f7f4', '#a6aeb7'] },
      sun: ['#fff1dc', 2.6], hemi: ['#d8e3ee', '#a39a88', 0.62], room: ['#f1efe8', '#e6dfce', '#d5c19c', '#ffffff'], env: 0.34, exposure: 1.0,
      fog: FOG.sang, lamps: { tran: ['#fff1d6', 0] }, lit: false,
    },
    chieu: {
      dir: SUN.chieu,
      sky: { top: '#4f7fc0', mid: '#c2b8ba', horizon: '#ffcc94', ground: '#6a5f55', sun: '#fff0c8', glow: '#ff9d4f', stars: 0, clouds: [0.42, '#ffd9b0', '#8f8794'] },
      sun: ['#ffb36a', 3.2], hemi: ['#c4c8da', '#a08a74', 0.6], room: ['#e6dccd', '#dccdb6', '#c9b08a', '#ffcf98'], env: 0.34, exposure: 1.06,
      fog: FOG.chieu, lamps: { tran: ['#ffe2b8', 1.4] }, lit: false,
    },
    toi: {
      dir: SUN.toi,
      sky: { top: '#0a1124', mid: '#1b2238', horizon: '#5e4a4c', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0.35, clouds: [0.3, '#3a3540', '#16151c'] },
      sun: ['#9fb4ff', 0.1], hemi: ['#34405e', '#1c1814', 0.32], room: ['#3a3530', '#2e2a26', '#1f1a15', '#ffc788'], env: 0.12, exposure: 1.12,
      fog: FOG.toi, lamps: { tran: ['#ffe9c8', 11] }, lit: true,
    },
  },
};

/* The tour: in at the door, down the room to the window and out of it, the bed, the table he worked at, the television,
   back to the door. */
const tour = [
  { p: [(DOOR.x0 + DOOR.x1) / 2, E, D - 0.6], h: 352, pitch: -6, t: 0.01, cut: true, label: 'Cửa vào' },
  { p: [(DOOR.x0 + DOOR.x1) / 2, E, D - 0.6], h: 352, pitch: -6, t: 2.4 },
  { p: [2.45, E, 3.6], h: 352, pitch: -4, t: 4.0 },
  { p: [WIN.mid, E, 0.95], h: 0, pitch: -6, t: 3.6, label: 'Cửa sổ' },
  { p: [WIN.mid, E, 0.75], h: 18, pitch: -24, t: 3.4 },
  { p: [WIN.mid, E, 0.75], h: 330, pitch: -4, t: 3.0 },
  { p: [2.2, E, 4.15], h: 318, pitch: -16, t: 3.2, label: 'Giường' },
  { p: [P.FOLD.x - 0.5, 1.25, P.FOLD.z + 0.05], h: 92, pitch: -22, t: 3.4, label: 'Bàn làm việc' },
  { p: [1.55, E, 2.9], h: 62, pitch: -8, t: 3.0, label: 'Tivi' },
  { p: [1.9, E, 4.6], h: 190, pitch: -6, t: 3.4 },
  { p: [(DOOR.x0 + DOOR.x1) / 2, E, D - 0.6], h: 180, pitch: -4, t: 2.6, label: 'Cửa ra' },
];

export default {
  meta,
  views: P.VIEWS,
  start: 'cua',
  bounds: P.BOUNDS,
  /* the camera reaches the city's far edge (some 4 km off); its near plane a little out, for the depth of what is far */
  near: 0.08, far: 5000,
  speed: 1.3, tapRange: 7,
  light, tour, card, notes, sayYear,

  /** Builds the studio and its view into the scene (and again after the world disposed it: nothing kept between builds). */
  build({ scene, shared, ctx }) {
    const m = mats(), b = new Builder(shared);
    buildShell(b, m); buildThings(b, m, ctx);
    b.build(scene);
    const view = buildView(scene, (c, k, base, day) => ctx.lampMat(c, k, base, day));
    /* the bright dots: the door out, the window, his table, the television, the bed */
    ctx.hot.push({ id: 'ra-ngoai', pos: [(DOOR.x0 + DOOR.x1) / 2, 1.45, D + DOOR.recess - 0.08], r: 0.5 });
    ctx.hot.push({ id: 'cua-so', pos: [WIN.mid, 1.65, 0.3], r: 0.35 });
    ctx.hot.push({ id: 'ban', pos: [TABLE.x - 0.1, TABLE.h + 0.22, TABLE.z + 0.2], r: 0.3 });
    ctx.hot.push({ id: 'tivi', pos: [W - 0.12, TV.y, TV.z], r: 0.3 });
    ctx.hot.push({ id: 'giuong', pos: [(BED.x0 + BED.x1) / 2, 0.85, (BED.z0 + BED.z1) / 2], r: 0.35 });
    let hour = ctx.hour;
    const setHour = id => { hour = id; view.setHour(id, (light.hours[id] && light.hours[id].dir) || light.sun); };
    setHour(hour);
    return {
      setHour,
      animate(dt, clock, cam) { if (cam) view.animate(cam); },
      dispose() { view.dispose(); },
    };
  },
};
