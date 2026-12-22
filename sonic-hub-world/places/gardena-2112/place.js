/* His room at 2112 W 157th St, Gardena, 30/3–29/12/2022: the place as the engine sees it. A place of its own and a place entered from the world (from the
   kerb of W 157th St). Only the room: nothing of the rest of the house is built. Its axes are the room's own (plan.js): the sun's bearings are turned a quarter. */
import { Builder } from '../../engine/kit.js';
import { chord } from '../../engine/sound.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildRoom } from './room.js';
import { OPENS } from './things.js';
import { card, notes, sayYear } from './cards.js';

const { W, L, H } = P, E = 1.52;
/** the way the light travels from a sun at a true bearing and height: this room's +z is the world's west, so a bearing of the world less 90 is one of the room */
const dir = (az, alt) => { const a = (az - 90) * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/* the sun at 9:45 as in the South Bay world; at 15:05 on 30/5 it stood at 257°, 58° up (33.89 N, 118.32 W): the hour of his photographs */
const SUN = { sang: dir(119, 36), chieu: dir(257, 58), toi: dir(200, 55) };

const light = {
  sun: SUN.chieu, shadow: { center: [W / 2 + 0.4, 1.3, L / 2 - 0.7], left: -4.6, right: 4.6, top: 4.6, bottom: -4.6, near: 1, far: 40, back: 18 }, lamps: {},
  hours: {
    sang: { dir: SUN.sang, sky: { top: '#7f9fc4', mid: '#b9c7d3', horizon: '#dfe2e0', ground: '#7d7a72', sun: '#fff6e0', glow: '#fff2d8', stars: 0, clouds: [0.5, '#eef0f0', '#a8adb2'] }, sun: ['#fff1dc', 1.6], hemi: ['#d2dbe4', '#bcb6aa', 0.72], room: ['#d9d6cd', '#cfcbc0', '#7d7a74', '#eef4fa'], env: 0.36, exposure: 0.95, lamps: {}, lit: false },
    chieu: { dir: SUN.chieu, sky: { top: '#6f98cb', mid: '#b4c8da', horizon: '#e4e8e8', ground: '#8d8a82', sun: '#fff8e6', glow: '#fff4dc', stars: 0, clouds: [0.2, '#f6f6f4', '#b4b9be'] }, sun: ['#fff3dd', 6.5], hemi: ['#dfe4e6', '#dedad0', 0.95], room: ['#e4e2da', '#dcd9cf', '#8a8780', '#ffffff'], env: 0.5, exposure: 1.0, lamps: {}, lit: false },
    toi: { dir: SUN.toi, sky: { top: '#0b1226', mid: '#1d2439', horizon: '#57443f', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0.55, clouds: [0.25, '#3a3540', '#16151c'] }, sun: ['#9fb4ff', 0], hemi: ['#55524f', '#5a5144', 0.7], room: ['#3a3530', '#2e2a26', '#1f1a15', '#ffc788'], env: 0.12, exposure: 1.1, lamps: {}, lit: true },
  },
};

const tour = [
  { p: [2.94, E, 0.62], h: 218, pitch: -10, t: 0.01, cut: true, label: 'Cửa phòng' },
  { p: [2.94, E, 0.62], h: 226, pitch: -10, t: 2.6 },
  { p: [1.9, E, 1.0], h: 170, pitch: -12, t: 3.0, label: 'Cả phòng' },
  { p: [1.95, E, 2.15], h: 135, pitch: -20, t: 3.0, label: 'Bàn máy tính' },
  { p: [2.2, E, 1.35], h: 100, pitch: -24, t: 2.8, label: 'Đàn piano' },
  { p: [2.2, E, 1.7], h: 225, pitch: -22, t: 3.0, label: 'Giường' },
  { p: [1.95, E, 1.6], h: 300, pitch: -24, t: 2.6, label: 'Bàn đỏ' },
  { p: [1.45, E, 0.75], h: 350, pitch: -10, t: 2.8, label: 'Tủ quần áo' },
  { p: [2.4, E, 0.9], h: 90, pitch: -6, t: 2.6, label: 'Cửa ra' },
];

/* the moment asked for in the address (?at=, Vietnam's clock) read on the room's own, to the minute: his things go by date (things.js). It counts for the first
   drawing only; without one, and when the year is picked, the room is as in his widest pictures. 30/3 itself counts as none: it is the day the world lands on
   when only "his time there" was asked for, and no picture of that day exists (the first is of 31/3) */
const shift = m => new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] ?? 12), +(m[5] ?? 0)) + (m[4] ? meta.tz * 3600e3 : 0)).toISOString().slice(0, 16);
function asked() {
  const m = typeof location === 'undefined' ? null : /^(\d{4})-(\d\d)-(\d\d)(?:T(\d\d):(\d\d))?/.exec(new URLSearchParams(location.search).get('at') || ''), s = m && shift(m);
  return s && s >= '2022-03-31' && s < '2022-12-30' ? s : null;
}
let now = OPENS;

export default {
  meta, views: P.VIEWS, start: 'phong',
  bounds: { x0: 0.2, x1: W - 0.2, z0: P.ROOM.niche.z0 + 0.2, z1: L - 0.2 },
  speed: 1.2, tapRange: 6, light, tour, notes, sayYear, card: (id, o) => card(id, { ...o, date: now }),
  build({ scene, shared, ctx, renderer }) {
    const b = new Builder(shared), room = buildRoom({ b, ctx, scene, shared, renderer }); b.build(scene); void H;
    let first = true, chords = 0;
    return {
      setYear() { now = (first && asked()) || OPENS; first = false; room.setDate(now); },
      setHour(h) { room.setHour(h); },
      touch(id) { if (id === 'piano' && room.play()) { chord(); return ++chords; } return undefined; },
      animate(dt, t, cam) { room.animate(dt, t, cam); },
      /** the room at a moment of its own (the standpoints of his photographs, the checks) */
      setDate(d) { now = d; room.setDate(d); }, door: room.door,
      room: { where: room.where, parts: room.parts, date: room.date },
    };
  },
};
