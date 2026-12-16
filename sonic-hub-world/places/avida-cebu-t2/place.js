/* His studio on the 23rd storey of Avida Towers Cebu, Tower 2 — 19 November 2020 to 6 March 2021: the place as the
   engine sees it — where things are (plan.js), how it is lit at the Cebu world's three hours, the tour, how it is
   built (room.js: the shell; things.js: the kitchenette, the bed, the furniture, what he worked with and what says he
   lived there, made of the shapes in shapes.js), and what the window looks out on (view.js). It is
   a place of its own (its own page) and a place entered from the world (by Tower 2's lobby door on I. Villa Street):
   see the README's contract "Adding an inside". Nothing is made when this file is read. */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { mats, buildShell } from './room.js';
import { buildThings } from './things.js';
import { buildView, FRAME, FOG } from './view.js';
import { card, notes, sayYear } from './cards.js';

const { W, H, DK, DD, CORR, WIN, DOOR, TABLE, TV, BED, LAMP, FLUSH, KITCHEN } = P;

/* The sun over Cebu on 5/3/2021, as the world has it (places/cebu/place.js: SUN — the checks hold the two equal): at 7:45
   at 102°, 25° up; at 17:30 at 263°, 5° up. The room's own north is its window (FRAME.axis, 22.4° on the compass), so
   each bearing is turned by that much. The window looks away from both suns: no sunlight comes in, his pictures agree. */
export const SUN_AT = { sang: [102, 25], chieu: [263, 5], toi: [200, 55] };
const dir = (az, alt) => { const a = (az - FRAME.axis) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const SUN = { sang: dir(...SUN_AT.sang), chieu: dir(...SUN_AT.chieu), toi: dir(...SUN_AT.toi) };

const light = {
  sun: SUN.sang,
  outdoor: true,
  shadow: { center: [W / 2, 1.5, DD / 2], left: -7, right: 7, top: 7, bottom: -7, near: 1, far: 70, back: 34 },
  /* the lamp of woven shades, the round light by the kitchenette, the corridor's */
  lamps: { tran: [LAMP[0], H - 0.5, LAMP[1], 8], den: [FLUSH[0], H - 0.15, FLUSH[1], 6], hanh: [2.65, CORR.h - 0.1, 6.05, 3.5], ngay: [(WIN.x0 + WIN.x1) / 2, 1.45, -1.3, 14] },
  hours: {
    sang: {
      sky: { top: '#5f95d6', mid: '#a9c5e1', horizon: '#dfe6ea', ground: '#7d7a72', sun: '#fff6e0', glow: '#fff2d8', stars: 0, clouds: [0.52, '#f7f7f4', '#a6aeb7'] },
      sun: ['#fff1dc', 2.6], hemi: ['#e2e6e8', '#b8b0a0', 0.62], room: ['#f1efe8', '#e6dfce', '#d5c19c', '#ffffff'], env: 0.34, exposure: 1.0,
      fog: FOG.sang, lamps: { tran: ['#fff1d6', 0], den: ['#f4f6ff', 0], hanh: ['#fff1d6', 0], ngay: ['#eef2f8', 40] }, lit: false,
    },
    chieu: {
      dir: SUN.chieu,
      sky: { top: '#4f7fc0', mid: '#c2b8ba', horizon: '#ffcc94', ground: '#6a5f55', sun: '#fff0c8', glow: '#ff9d4f', stars: 0, clouds: [0.42, '#ffd9b0', '#8f8794'] },
      sun: ['#ffb36a', 3.2], hemi: ['#c4c8da', '#a08a74', 0.6], room: ['#e6dccd', '#dccdb6', '#c9b08a', '#ffcf98'], env: 0.34, exposure: 1.06,
      fog: FOG.chieu, lamps: { tran: ['#ffe2b8', 1.4], den: ['#f4f6ff', 0], hanh: ['#ffe2b8', 0.4], ngay: ['#ffdcb4', 26] }, lit: false,
    },
    toi: {
      dir: SUN.toi,
      sky: { top: '#0a1124', mid: '#1b2238', horizon: '#5e4a4c', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0.35, clouds: [0.3, '#3a3540', '#16151c'] },
      sun: ['#9fb4ff', 0.1], hemi: ['#575a64', '#463d31', 0.56], room: ['#3a3530', '#2e2a26', '#1f1a15', '#ffc788'], env: 0.12, exposure: 1.12,
      fog: FOG.toi, lamps: { tran: ['#ffe2bc', 9], den: ['#eef1ff', 16], hanh: ['#ffe9c8', 2.4], ngay: ['#8090b0', 0] }, lit: true,
    },
  },
};

/* The tour: in at the door, down the corridor into the room and to the window, out of it, the bed, the table he worked
   at, the television, the kitchenette, back to the door. */
const V = P.VIEWS;
const tour = [
  { p: V.cua.pose.slice(0, 3), h: V.cua.pose[3], pitch: V.cua.pose[4], t: 0.01, cut: true, label: 'Cửa vào' },
  { p: V.cua.pose.slice(0, 3), h: V.cua.pose[3], pitch: V.cua.pose[4], t: 2.4 },
  { p: [2.55, P.E, 4.6], h: 345, pitch: -5, t: 3.6 },
  { p: [2.4, P.E, 2.2], h: 352, pitch: -4, t: 3.6 },
  { p: V['cua-so'].pose.slice(0, 3), h: V['cua-so'].pose[3], pitch: V['cua-so'].pose[4], t: 2.8, label: 'Cửa sổ' },
  { p: [2.3, P.E, 0.75], h: 8, pitch: -22, t: 3.4 },
  { p: [2.3, P.E, 0.75], h: 300, pitch: -12, t: 3.0 },
  { p: V.giuong.pose.slice(0, 3), h: V.giuong.pose[3], pitch: V.giuong.pose[4], t: 3.2, label: 'Giường' },
  { p: V.ban.pose.slice(0, 3), h: V.ban.pose[3], pitch: V.ban.pose[4], t: 3.4, label: 'Bàn làm việc' },
  { p: V.tivi.pose.slice(0, 3), h: V.tivi.pose[3], pitch: V.tivi.pose[4], t: 3.0, label: 'Tivi' },
  { p: [1.6, P.E, 3.4], h: 215, pitch: -14, t: 3.4, label: 'Bếp' },
  { p: [2.62, P.E, 4.9], h: 180, pitch: -4, t: 3.2 },
  { p: [2.64, P.E, 6.25], h: 180, pitch: -4, t: 2.6, label: 'Cửa ra' },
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
    buildShell(b, m, ctx);
    const life = buildThings(b, scene, shared);
    b.build(scene);
    const view = buildView(scene, (c, k, base, day) => ctx.lampMat(c, k, base, day));
    /* the bright dots: the door out, the window, his table, the television, the bed, the kitchenette */
    ctx.hot.push({ id: 'ra-ngoai', pos: [(DOOR.x0 + DOOR.x1) / 2, 1.45, DD - 0.08], r: 0.5 });
    ctx.hot.push({ id: 'cua-so', pos: [WIN.mid, 1.65, 0.3], r: 0.35 });
    ctx.hot.push({ id: 'ban', pos: [TABLE.x0 + 0.25, TABLE.h + 0.25, (TABLE.z0 + TABLE.z1) / 2], r: 0.3 });
    ctx.hot.push({ id: 'tivi', pos: [W - 0.32, TV.y, TV.z], r: 0.3 });
    ctx.hot.push({ id: 'giuong', pos: [(BED.x0 + BED.x1) / 2 + 0.2, 0.85, (BED.z0 + BED.z1) / 2], r: 0.35 });
    ctx.hot.push({ id: 'bep', pos: [0.5, KITCHEN.top + 0.35, DK - 0.55], r: 0.3 });
    let hour = ctx.hour;
    const setHour = id => { hour = id; view.setHour(id, (light.hours[id] && light.hours[id].dir) || light.sun); life.setHour(id); };
    setHour(hour);
    return {
      setHour,
      animate(dt, clock, cam) { if (cam) view.animate(cam); life.animate(dt); },
      dispose() { view.dispose(); },
    };
  },
};
