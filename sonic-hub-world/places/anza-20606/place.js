/* His flat at 20606 Anza Ave, Torrance — number 19 of "Anza Townhomes", 28 April 2019 to 30 March 2022: the place
   as the engine sees it — where things are (plan.js), how it is lit at the South Bay world's three hours, the tour, how
   it is built. It is a place of its own (its own page) and a place entered from the world (by its door on the pool
   court): see the README's contract "A place entered from the world". Nothing is made when this file is read. */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { chord } from '../../engine/sound.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildShell, freshMats } from './shell.js';
import { buildLiving, buildDining, buildUpstairs, buildTet } from './rooms.js';
import { dateOfYear } from './things.js';
import { phaseAt } from '../../engine/dates.js';
import { card, notes, PIANO_FROM, TET } from './cards.js';

const { W, D, H, UP } = P, E = 1.52, U = UP + E;

/* The sun of the South Bay world (places/south-bay/place.js takes the hotel's): at 9:47 it stands at 119° (east-south-
   east), 36° up; at 18:20 at 263°, 8° up. The flat's glass faces north (the front: no sun) and south (the sliding door
   and his window: the morning sun slants in from the south-east). Light travels away from the sun. */
const dir = (az, alt) => { const a = az * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const SUN = { sang: dir(119, 36), chieu: dir(263, 8), toi: dir(200, 55) };

const light = {
  sun: SUN.sang,
  shadow: { center: [W / 2, 2.6, D / 2], left: -9, right: 9, top: 9, bottom: -9, near: 1, far: 70, back: 32 },
  lamps: {
    // the flush dome inside the front door; the fan's bowl over the table; the kitchen's (GUESSED); the dome over the
    // stair's head; his own room's lights are room.js's (they hang on the date); the bathroom's (GUESSED)
    living: [4.3, H - 0.2, 1.4, 9], dining: [P.FAN[0], H - 0.5, P.FAN[1], 8],
    kitchen: [4.55, H - 0.15, 8.5, 5.5], landing: [4.9, UP + H - 0.2, 5.5, 6.5], bath: [4.3, UP + 2.0, 8.9, 3.8],
  },
  hours: {
    sang: {
      sky: { top: '#7f9fc4', mid: '#b9c7d3', horizon: '#dfe2e0', ground: '#7d7a72', sun: '#fff6e0', glow: '#fff2d8', stars: 0, clouds: [0.5, '#eef0f0', '#a8adb2'] },
      sun: ['#fff1dc', 2.8], hemi: ['#d5e0ea', '#9a8f80', 1.05], room: ['#e9e6df', '#dcd8cf', '#7f7468', '#ffffff'], env: 0.5, exposure: 0.9,
      lamps: { living: ['#eef3ff', 1.6], dining: ['#fff6e8', 2.2], kitchen: ['#eef3ff', 1.0], landing: ['#eef3ff', 1.2], bath: ['#fff6e8', 0.6] },
      lit: false,
    },
    chieu: {
      dir: SUN.chieu,
      sky: { top: '#5f87c2', mid: '#b8b6c4', horizon: '#ffcf9e', ground: '#6a5f55', sun: '#fff0c8', glow: '#ffa45a', stars: 0, clouds: [0.28, '#ffe1c2', '#9a8f99'] },
      sun: ['#ffb871', 0], hemi: ['#c2c9dc', '#a08a74', 0.30], room: ['#e3d9cc', '#d8c8b4', '#6b5d50', '#ffcf98'], env: 0.17, exposure: 1.04,
      lamps: { living: ['#ffe2bf', 6.0], dining: ['#ffd9a8', 6.0], kitchen: ['#ffe9cf', 3.6], landing: ['#ffe2bf', 3.6], bath: ['#ffe9cf', 0.5] },
      lit: false,
    },
    toi: {
      dir: SUN.toi,
      sky: { top: '#0b1226', mid: '#1d2439', horizon: '#57443f', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0.55, clouds: [0.25, '#3a3540', '#16151c'] },
      sun: ['#9fb4ff', 0], hemi: ['#3c4660', '#241f1a', 0.7], room: ['#3a3530', '#2e2a26', '#1f1a15', '#ffc788'], env: 0.12, exposure: 1.12,
      lamps: { living: ['#fff1d6', 12], dining: ['#fff3da', 9], kitchen: ['#f2f6ff', 7], landing: ['#fff1d6', 7], bath: ['#fff4e2', 4.5] },
      lit: true,
    },
  },
};

/* The tour: in at the door, the living room and the television, the table, the kitchen; back past the stools to the
   stair and up it; the landing, his room — the desk under the window, the piano — the bathroom's door, and down again. */
const tour = [
  { p: [4.95, E, 0.75], h: 222, pitch: -4, t: 0.01, cut: true, label: 'Cửa vào' },
  { p: [4.95, E, 0.75], h: 222, pitch: -4, t: 2.4 },
  { p: [2.6, E, 2.4], h: 205, pitch: -6, t: 3.4, label: 'Phòng khách' },
  { p: [1.3, E, 4.4], h: 112, pitch: -8, t: 3.2 },
  { p: [1.2, E, 5.2], h: 92, pitch: -6, t: 2.4, label: 'Tivi' },
  { p: [1.0, E, 6.4], h: 165, pitch: -10, t: 2.8, label: 'Bàn ăn' },
  { p: [0.85, E, 7.3], h: 175, pitch: -10, t: 1.8 },
  { p: [0.85, E, 9.25], h: 120, pitch: -8, t: 2.4 },
  { p: [2.75, E, 9.3], h: 70, pitch: -10, t: 2.4, label: 'Bếp' },
  { p: [3.9, E, 8.6], h: 15, pitch: -12, t: 2.6 },
  { p: [2.75, E, 9.3], h: 270, pitch: -6, t: 2.0 },
  { p: [0.85, E, 9.3], h: 330, pitch: -6, t: 2.4 },
  { p: [0.85, E, 7.0], h: 10, pitch: -4, t: 2.4 },
  { p: [2.4, E, 4.0], h: 20, pitch: -4, t: 3.6 },
  { p: [3.9, E, 1.25], h: 40, pitch: -4, t: 3.4 },
  { p: [5.3, E, 0.95], h: 180, pitch: 14, t: 2.2, label: 'Cầu thang' },
  { p: [5.3, U, 4.9], h: 180, pitch: 4, t: 5.4 },
  { p: [5.3, U, 5.2], h: 260, pitch: -6, t: 1.8, label: 'Tầng trên' },
  { p: [3.6, U, 6.7], h: 262, pitch: -6, t: 2.6 },
  { p: [2.2, U, 6.75], h: 160, pitch: -8, t: 2.2, label: 'Phòng của tôi' },
  { p: [1.9, U, 7.9], h: 165, pitch: -16, t: 2.6, label: 'Bàn máy tính' },
  { p: [1.6, U, 8.4], h: 92, pitch: -14, t: 2.4, label: 'Đàn piano' },
  { p: [2.2, U, 6.75], h: 60, pitch: -6, t: 2.6 },
  { p: [3.6, U, 6.7], h: 120, pitch: -6, t: 2.2 },
  { p: [4.15, U, 7.0], h: 178, pitch: -10, t: 1.8, label: 'Nhà tắm' },
  { p: [5.3, U, 4.9], h: 350, pitch: -26, t: 3.2 },
  { p: [5.3, E, 0.95], h: 340, pitch: -12, t: 5.4 },
  { p: [4.95, E, 0.6], h: 0, pitch: 0, t: 1.8, label: 'Cửa ra sân' },
];

/* The moment asked for in the address (?at=, Vietnam's clock, as everywhere) read on the flat's own clock, to the minute: his room keeps its things by date (things.js) */
let now = null;
function asked() {
  const m = typeof location === 'undefined' ? null : /^(\d{4})-(\d\d)-(\d\d)(?:T(\d\d):(\d\d))?/.exec(new URLSearchParams(location.search).get('at') || ''); if (!m) return null;
  return new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], +(m[4] ?? 12), +(m[5] ?? 0)) + (m[4] ? meta.tz * 3600e3 : 0)).toISOString().slice(0, 16);
}
/** the day his room shows in a stretch of its days (meta.js: phases): the moment asked for when it falls in that stretch, else the stretch's first day (the one the page opens on: the year's last) */
const dayIn = id => { const a = asked(); return a && phaseAt(meta.phases, a.slice(0, 10)).id === id ? a : id === meta.start ? dateOfYear(+id.slice(0, 4)) : id; };

export default {
  meta,
  views: P.VIEWS,
  start: 'cua',
  /* how far the walker may go: the flat, a hand's breadth off its outer walls (the front door and the sliding door are
     shut: the way out is the bright dot on the front door) */
  bounds: { x0: 0.2, x1: W - 0.2, z0: 0.2, z1: D - 0.2 },
  floor: P.floor,
  speed: 1.4, tapRange: 8,
  light, tour, card: (id, o) => card(id, { ...o, ...(now && { year: +now.slice(0, 4), date: now }) }), notes,

  /** Builds the flat into the scene (and again after the world disposed it: nothing is kept from one build to the next). */
  build({ scene, shared, ctx, renderer, phase }) {
    freshMats();
    const b = new Builder(shared);
    buildShell(b); buildLiving(b, ctx); buildDining(b, ctx);
    const up = buildUpstairs(b, ctx, scene, shared, renderer);
    b.build(scene);
    const tet = buildTet(scene, shared);

    /* the clock on the dining room's west wall: its face (rooms.js) and two hands, set to the hour shown */
    const hands = [];
    for (const f of ctx.clockFaces || []) {
      scene.add(f);
      for (const [len, w] of [[0.075, 0.009], [0.11, 0.006]]) {
        const g = new THREE.BoxGeometry(0.004, len, w).translate(0, len / 2 - 0.012, 0), h = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: '#1d1c1a', roughness: 0.5 }));
        h.position.set(f.position.x + 0.004, f.position.y, f.position.z); scene.add(h); hands.push(h);
      }
    }
    const setClock = (hh, mm) => { if (hands.length < 2) return; hands[0].rotation.x = -((hh % 12) + mm / 60) / 12 * Math.PI * 2; hands[1].rotation.x = -mm / 60 * Math.PI * 2; };
    const TIME = { sang: [9, 45], chieu: [18, 20], toi: [21, 30] };
    let chords = 0;
    const show = d => { now = d; up.setDate(d); tet.visible = +d.slice(0, 4) >= TET; };
    if (phase) show(dayIn(phase));
    up.close();                                                                      // his room's walls stop the light of the flat's other lamps (engine/cell.js): once everything is there
    return {
      /** a year's last state (the tools). Behind a door of a world, whose year this is, his room goes by the day in the address, which the world writes a moment after the day has moved on */
      setYear(y) { if (!phase || !ctx.entered) return show(dateOfYear(y)); show(dayIn(phase)); queueMicrotask(() => show(dayIn(phase))); },
      setHour(hour) { setClock(...(TIME[hour] || TIME.chieu)); up.setHour(hour); if (ctx.water) ctx.water.emissiveIntensity = hour === 'toi' ? 1.2 : 0.35; },
      /** a bright dot was touched: the piano plays (from its year on); what comes back goes to the card as `extra` */
      touch(id) { if (id === 'piano' && up.play()) { chord(); return ++chords; } return undefined; },
      animate(dt, t, cam) { up.animate(dt, t, cam); },
      /** the room at a moment of its own (the standpoints of his photographs, the checks) */
      setDate(d) { now = d; up.setDate(d); }, door: up.door,
      room: { where: up.where, parts: up.parts, date: up.date },                       // (for the tools and the checks)
    };
  },
};
