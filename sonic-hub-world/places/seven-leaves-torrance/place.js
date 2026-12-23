/* The back room of a tea café in Torrance, July 2020 and May 2021: the place as the engine sees it. A place of its own page, an inside of the atlas's
   South Bay with no door in the world yet (README: "seven-leaves-torrance"). Its axes are the room's own (plan.js); which way it looks is not known, so there is no sun in it. */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildRoom } from './room.js';
import { DAY } from './things.js';
import { card, notes, sayYear } from './cards.js';

const { W, L, SEEN } = P, E = 1.52;
/* the one light that throws shadows stands for all that comes from above; how strong it is, and every other light, is the room's (room.js: LIGHT) */
const sky = { top: '#2a2a2c', mid: '#2a2a2c', horizon: '#2a2a2c', ground: '#1c1c1c', sun: '#000000', glow: '#000000', stars: 0, clouds: [0, '#2a2a2c', '#2a2a2c'] }, down = [0.12, -1, -0.22];
const light = {
  sun: down, shadow: { center: [W / 2, 0.6, L / 2], left: -4.4, right: 4.4, top: 4.4, bottom: -4.4, near: 0.05, far: 6, back: 1.9 }, lamps: {},
  hours: {
    chieu: { dir: down, sky, sun: ['#f2f3f2', 0.5], hemi: ['#cfd6dc', '#8a857c', 1], room: ['#8f8c85', '#b9bab8', '#8a8478', '#e9f0f6'], env: 0.5, exposure: 1, lamps: {}, lit: false },
    toi: { dir: down, sky, sun: ['#ffe9c8', 1], hemi: ['#c9b48e', '#8c7a5a', 0.75], room: ['#5f5848', '#8d8068', '#5f5542', '#ffd9a0'], env: 0.18, exposure: 1, lamps: {}, lit: true },
  },
};
const tour = [
  { p: [0.4, E, 4.32], h: 62, pitch: -3, t: 0.01, cut: true, label: 'Cả phòng' },
  { p: [0.55, E, 4.3], h: 74, pitch: -3, t: 3.0 },
  { p: [1.0, E, 4.05], h: 30, pitch: -6, t: 3.0, label: 'Kệ sách' },
  { p: [1.6, E, 4.05], h: 72, pitch: 0, t: 3.0, label: 'Tường gạch' },
  { p: [1.3, E, 4.05], h: 316, pitch: -2, t: 3.0, label: 'Tranh trên tường' },
  { p: [0.7, E, 4.1], h: 92, pitch: -12, t: 3.0, label: 'Hai chiếc bàn' },
];
/* a moment asked for in the address (?at=, Vietnam's clock) read on the café's own: it counts for the first drawing; else each year opens on its widest picture */
const shift = m => new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] ?? 12), +(m[5] ?? 0)) + (m[4] ? meta.tz * 3600e3 : 0)).toISOString().slice(0, 16);
function asked() {
  const m = typeof location === 'undefined' ? null : /^(\d{4})-(\d\d)-(\d\d)(?:T(\d\d):(\d\d))?/.exec(new URLSearchParams(location.search).get('at') || ''), s = m && shift(m);
  return s && s >= '2020-07-12' && s < '2021-12-31' ? s : null;
}
let now = DAY[2021];

export default {
  meta, views: P.VIEWS, start: 'phong', arrive: 'cua',   // (its own page opens on the whole room; come at a moment (?at=: "Tới đó"), or by a door one day, he stands where he stood)
  bounds: { x0: 0.2, x1: W - 0.2, z0: 0.2, z1: SEEN }, speed: 1.2, tapRange: 6, light, tour, notes, sayYear, card: (id, o) => card(id, { ...o, date: now }),
  build({ scene, shared, ctx, renderer }) {
    const b = new Builder(shared), room = buildRoom({ b, ctx, scene, shared, renderer }); b.build(scene); let first = true;
    return {
      setYear(y) { const a = first && asked(); now = a && +a.slice(0, 4) === y ? a : DAY[y] ?? DAY[2021]; first = false; room.setDate(now); },
      setHour(h) { room.setHour(h); },
      /** the room at a moment of its own (the standpoints of his photographs, the checks) */
      setDate(d) { now = d; room.setDate(d); }, door() {}, room,
    };
  },
};
