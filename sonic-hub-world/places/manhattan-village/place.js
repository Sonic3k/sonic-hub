/* The hall of a shopping mall in Manhattan Beach as he walked it on 18/9/2022: the place as the engine sees it. An inside of the atlas's South Bay with no door in the world yet
   (README: "manhattan-village"). One afternoon; the sun comes through the skylights. */
import { Builder } from '../../engine/kit.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildHall } from './hall.js';
import { card, notes } from './cards.js';

/* The sun of 18/9/2022 at 15:37 there: 40° up, from the west-south-west (245°). The hall runs towards 40° by the compass of his telephone, so the light falls forward and to his right */
const el = 40 * Math.PI / 180, off = 25 * Math.PI / 180, sun = [Math.cos(el) * Math.sin(off), -Math.sin(el), -Math.cos(el) * Math.cos(off)];
const sky = { top: '#5f86c8', mid: '#86a6da', horizon: '#c6d4ea', ground: '#8f8a82', sun: '#fff4dc', glow: '#ffe9c4', stars: 0, clouds: [0, '#ffffff', '#c0c8d0'] };
const light = {
  sun, shadow: { center: [1.4, 1.5, -14], left: -17, right: 17, top: 17, bottom: -17, near: 1, far: 60, back: 26, follow: 6, normalBias: 0.02, bias: -0.0004 }, lamps: {},
  hours: { chieu: { dir: sun, sky, sun: ['#fff3e0', 6], hemi: ['#dfe4ea', '#b9b5ae', 1.08], room: ['#b9b9b4', '#a7a59f', '#8c8880', '#ffffff'], env: 0.42, exposure: 0.95, lamps: {}, lit: true } },
};

export default {
  meta, views: P.VIEWS, start: 'cua', bounds: P.WALK, speed: 1.4, tapRange: 12, light, notes, card,
  build({ scene, shared, ctx, renderer }) {
    const b = new Builder(shared), hall = buildHall({ b, ctx, scene, shared, renderer }); b.build(scene);
    return { setYear() {}, setHour() {}, setDate() {}, door() {}, hall };
  },
};
