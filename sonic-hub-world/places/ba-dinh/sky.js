/* The light of the Ba Đình scenes out of doors and on the stairs: the same three moments as the flat (frame.js:
   15 June, 6:45, 18:05 and 21:00), the sun where it stood (engine/sun.js), a haze over the city that hides where the
   loaded squares end. One sky for the street, the same sky turned into the block's frame for the stairs. */
import { sunAt } from '../../engine/sun.js';
import { LAT, LON, TZ, MOMENTS, sunIn } from '../van-bao-507/frame.js';

const world = id => sunAt(MOMENTS[id], TZ, LAT, LON).dir.map(v => +v.toFixed(4));

const HOURS = {
  sang: {
    sky: { top: '#6c93c8', mid: '#bccbd9', horizon: '#ead8c0', ground: '#6b6660', sun: '#fff4dc', glow: '#ffd39a', stars: 0, clouds: [0.25, '#f4f0ea', '#b9bcc4'] },
    sun: ['#ffe4bf', 3.6], hemi: ['#cad6ea', '#8d877b', 0.95], room: ['#d9dde2', '#c9c2b6', '#77736a', '#fff0d8'], env: 0.6, exposure: 1.0, fog: ['#c8cfd6', 70, 460],
  },
  chieu: {
    sky: { top: '#5d86c4', mid: '#c9b9c0', horizon: '#ffc98f', ground: '#6a6058', sun: '#fff1c8', glow: '#ff9a4a', stars: 0, clouds: [0.2, '#ffe2c4', '#9c8f94'] },
    sun: ['#ffb066', 4.2], hemi: ['#c3cee4', '#9d8f7f', 0.85], room: ['#e8d8c8', '#d6c2ac', '#7a6a5a', '#ffd9a8'], env: 0.55, exposure: 1.0, fog: ['#dcc3a8', 70, 460],
  },
  toi: {
    sky: { top: '#0a1024', mid: '#141a33', horizon: '#3a2c3a', ground: '#0b0b10', sun: '#000000', glow: '#000000', stars: 0.6 },
    // the street lamps' warm light, as a glow over everything (one light per lamp would cost too much)
    sun: ['#8fa6ff', 0], hemi: ['#56597a', '#5a4630', 0.95], room: ['#2a2622', '#24201c', '#1a1714', '#ffcf9a'], env: 0.2, exposure: 1.2, fog: ['#1d1f2a', 40, 320], lit: true,
  },
};

/** the street: the world's frame, a shadow box that follows the walker */
export function streetLight() {
  const hours = {};
  for (const [id, h] of Object.entries(HOURS)) hours[id] = { ...h, dir: world(id === 'toi' ? 'chieu' : id), lamps: {} };
  return { sun: world('chieu'), outdoor: true, lamps: {}, hours, shadow: { center: [0, 0, 0], left: -55, right: 55, top: 55, bottom: -55, near: 1, far: 420, back: 200, follow: 24, bias: -0.0012, normalBias: 0.16 } };
}

/** the stairs: the block's frame (the fifth floor at y 0); a bulb on each landing, lit at night */
export function stairLight() {
  const lamps = {}, on = {}, off = {};
  for (let f = 1; f <= 5; f++) { const y = (f - 5) * 3.2; lamps['f' + f] = [-1.6, y + 2.75, -10, 7]; on['f' + f] = ['#ffd9a0', 5]; off['f' + f] = ['#ffffff', 0]; }
  const hours = {};
  for (const [id, h] of Object.entries(HOURS)) hours[id] = { ...h, outdoor: undefined, dir: sunIn(MOMENTS[id === 'toi' ? 'chieu' : id]), lamps: h.lit ? on : off };
  return { sun: sunIn(MOMENTS.chieu), outdoor: true, lamps, hours, shadow: { center: [-1, -6, -9], left: -16, right: 16, top: 14, bottom: -14, near: 1, far: 140, back: 60, bias: -0.0008, normalBias: 0.04 } };
}
