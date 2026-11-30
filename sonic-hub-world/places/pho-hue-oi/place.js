/* The dining room of Phở Huế Ơi (4051 Inglewood Ave #101, Redondo Beach) as he sat in it on 14/8/2021: the place as the
   engine sees it — where things are (plan.js), how it is lit at three hours of a day, how it is built. It stands on
   its own page, and the South Bay world leads into it through the shop's door (see README: a place entered from a
   world): `views.cua` is where he then stands, the bright dot `ra-ngoai` on the door takes him out again. */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildRoom } from './room.js';
import { buildTables } from './tables.js';
import { buildOutside } from './outside.js';
import { card, notes, sayYear } from './cards.js';

const { ROOM, COUNTER, PASS, OUT } = P, W = ROOM.w, D = ROOM.d;

/* The sun of 14 August 2021 over Redondo Beach (33.89 N): at 11:00 PDT it stood at 120° (east-south-east), 57° up; at
   14:40, when he took his pictures, at 235° (south-west), 60° up. Light travels away from the sun. The arcade over the
   walk keeps it off the glass at both hours: what came in was the glare of the lot. */
const dir = (az, alt) => { const a = az * Math.PI / 180, e = alt * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const SUN = { sang: dir(119.5, 56.7), chieu: dir(235, 59.5) };
const EX = P.PENDANTS.east[0][0];

const light = {
  sun: SUN.chieu,
  shadow: { center: [W / 2, 1.5, D + 3], left: -24, right: 24, top: 22, bottom: -22, near: 1, far: 140, back: 60, bias: -0.0005, normalBias: 0.03 },
  lamps: {
    /* daylight thrown in by the glass (two, just inside it), the lamps over the east row and the middle of the room,
       the counter, the kitchen behind the pass, the passage to the toilets, the lot's lamps */
    glass1: [2.6, 1.7, D - 1.2, 10], glass2: [6.6, 1.7, D - 1.2, 10],
    east1: [EX + 0.2, 2.0, 3.0, 6.5], east2: [EX + 0.2, 2.0, 6.2, 6.5], mid1: [3.4, 2.7, 2.9, 8], mid2: [3.4, 2.7, 6.0, 8],
    counter: [2.2, 1.95, COUNTER.z0 + 0.2, 5.5], kitchen: [(PASS.x0 + PASS.x1) / 2, 1.9, -1.2, 4.5], arcade: [4.5, 2.8, OUT.arcade - 1.2, 9], lot: [18, 7.2, (OUT.islands[1][1] + OUT.islands[1][3]) / 2, 40],
  },
  hours: {
    sang: {
      sky: { top: '#5f8fd0', mid: '#a9c4e0', horizon: '#dfe6e8', ground: '#77746c', sun: '#fff6e0', glow: '#fff0d0', stars: 0, clouds: [0.2, '#f4f5f4', '#aeb3b8'] },
      dir: SUN.sang, sun: ['#fff3e0', 3.0], hemi: ['#dfe6ee', '#8f8676', 0.62], room: ['#3a3836', '#9a8f80', '#77736c', '#ffffff'], env: 0.5, exposure: 1.0,
      lamps: { glass1: ['#f1f5fb', 14], glass2: ['#f1f5fb', 14], east1: ['#ffe9d0', 1.2], east2: ['#ffe9d0', 1.2], mid1: ['#eef2f8', 5], mid2: ['#eef2f8', 6], counter: ['#ffe2bd', 2.2], kitchen: ['#f2f6ff', 3] },
      lit: false,
    },
    chieu: {
      sky: { top: '#4f86cf', mid: '#a3c0e2', horizon: '#e6e2d6', ground: '#7a756a', sun: '#fff6dc', glow: '#ffe9bf', stars: 0, clouds: [0.08, '#f8f4ec', '#b3b0ac'] },
      dir: SUN.chieu, sun: ['#fff0d2', 3.4], hemi: ['#e2e6ea', '#958a78', 0.66], room: ['#3a3836', '#a39682', '#7a756c', '#fff6e6'], env: 0.52, exposure: 1.0,
      lamps: { glass1: ['#fff6e8', 16], glass2: ['#fff6e8', 16], east1: ['#ffe9d0', 1.2], east2: ['#ffe9d0', 1.2], mid1: ['#f4f2ec', 5.5], mid2: ['#f4f2ec', 6.5], counter: ['#ffe2bd', 2.2], kitchen: ['#f2f6ff', 3] },
      lit: false,
    },
    toi: {
      sky: { top: '#0a1124', mid: '#1b2238', horizon: '#4f3f3d', ground: '#0c0b0d', sun: '#000000', glow: '#000000', stars: 0.5, clouds: [0.2, '#38333e', '#15141b'] },
      dir: dir(200, 55), sun: ['#9fb4ff', 0.06], hemi: ['#2c3550', '#161210', 0.16], room: ['#201f1e', '#3a322a', '#2a2622', '#ffc98a'], env: 0.12, exposure: 1.12,
      lamps: { glass1: ['#ffdcae', 5], glass2: ['#ffdcae', 5], east1: ['#ffcf92', 19], east2: ['#ffcf92', 19], mid1: ['#ffdcae', 24], mid2: ['#ffdcae', 24], counter: ['#ffcf92', 10], kitchen: ['#f2f6ff', 4.5], arcade: ['#ffe0b0', 6], lot: ['#ffc070', 90] },
      lit: true,
    },
  },
};

export default {
  meta,
  views: P.VIEWS,
  start: 'ca-phong',
  far: 400,
  /* how far the walker may go: the dining room, short of the counter's back and the passage to the toilets */
  bounds: { x0: 0.22, x1: W - 0.22, z0: 0.24, z1: D - 0.22 },
  light, card, notes, sayYear,

  /** Builds the room into the scene. Everything is made here (nothing when the module is read), and it can be built
   *  again after its scene was thrown away: the world builds it each time he walks in. */
  build({ scene, shared, ctx }) {
    const b = new Builder(shared);
    buildRoom(b, ctx);
    buildTables(b, ctx);
    const outside = buildOutside(b, scene, ctx);
    b.build(scene);
    return {
      setHour() { /* the lamps and the sky are the engine's; nothing else in the room changes with the hour */ },
      animate: (dt, clock) => outside.animate(dt, clock),
    };
  },
};
