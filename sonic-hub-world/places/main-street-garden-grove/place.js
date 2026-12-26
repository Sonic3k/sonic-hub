/* Main Street in Garden Grove on his three evenings: the terrace of 9/10/2021, the walk under the lit trees on 5/12/2021, the old cars of 23/12/2022. The place as the engine sees it: out of doors, flat, a place of
   its own outside the baked South Bay (README: "main-street-garden-grove"). The evenings share the block; the sky, the lights and what stands on the pavement are the day's (build: phase; lightOf). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { lights } from '../../engine/points.js';
import meta from './meta.js';
import * as P from './plan.js';
import { ground, houses } from './shell.js';
import { buildThings, poolMesh, washMesh, frontMesh } from './build.js';
import { card, notes } from './cards.js';

const [A, B, C] = P.DAYS, down = [0.25, -1, 0.15], shadow = { center: [0, 3, 0], left: -16, right: 16, top: 16, bottom: -16, near: 1, far: 60, back: 30, follow: 6, bias: -0.0005, normalBias: 0.04 };
/* the lamps that light what is near him: the posts he walked by, the light over the car park; `a`: what the bulbs under the tea shop's cloth give together */
const LAMPS = { a: [4.7, 2.5, 25.3, 9], b: [0.68, 2.9, -1.58, 12], c: [0.91, 2.9, -7.64, 12], d: [0.88, 2.9, -15.92, 12], e: [0.97, 2.9, -25.96, 12], f: [6.16, 4.1, -20.4, 15] };
const eve = (h, k, cloth, warm = '#ffe9c6') => ({ sun: down, outdoor: true, shadow, lamps: LAMPS, hours: { toi: { lit: true, lamps: Object.fromEntries(Object.keys(LAMPS).map(q => [q, q === 'a' ? ['#ffc987', cloth] : q === 'f' ? ['#e9efff', 3.2 * k] : [warm, 11 * k]])), ...h } } });
const LIGHTS = {
  [A]: eve({ sky: { top: '#9db3cf', mid: '#ccd4dc', horizon: '#f7e4c6', ground: '#8a857d', sun: '#000000', glow: '#f3cf9c', stars: 0, bands: 0 }, sun: ['#e3e2e0', 0.7], hemi: ['#ebe5dc', '#a3937f', 1.95], room: ['#aab4c2', '#8d8a86', '#6b645b', '#ffffff'], env: 0.5, exposure: 0.95 }, 0.45, 2.5),
  [B]: eve({ sky: { top: '#181a2b', mid: '#1c1f33', horizon: '#2d2a35', ground: '#08080a', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#000000', 0], hemi: ['#7a7a84', '#64564a', 2.0], room: ['#12141f', '#15141a', '#0c0a0a', '#ffffff'], env: 0.2, exposure: 1.18 }, 1, 7),
  [C]: eve({ sky: { top: '#475d85', mid: '#6f81a1', horizon: '#aba6ad', ground: '#2c2e33', sun: '#000000', glow: '#b99b7c', stars: 0, bands: 0 }, sun: ['#8fa8cf', 0.25], hemi: ['#a8a7a8', '#706050', 1.08], room: ['#3c5274', '#3c4454', '#2a2724', '#ffffff'], env: 0.35, exposure: 1.05 }, 1.0, 0, '#ffd28e'),
};
const START = { [A]: 'hien-quan', [B]: 'via-he', [C]: 'canh-cot-den' };
let now = meta.start;
export default {
  meta, near: 0.08, far: 900, views: P.VIEWS, get start() { return START[now]; }, get arrive() { return START[now]; },
  bounds: P.BOUNDS, floor: P.ground, speed: 1.4, tapRange: 20, light: LIGHTS[meta.start], lightOf: id => LIGHTS[id], notes, card,
  build({ scene, shared, ctx, renderer, phase }) {
    now = phase || meta.start; const b = new Builder(shared), dots = [], pools = [], uPx = { value: 900 }, uMore = { value: now === A ? 0.75 : 1 }, night = now === B ? 1 : now === C ? 0.7 : 0.35;
    ground(b, now); houses(b, scene, { day: now, dots, pools }); buildThings({ b, scene, day: now, dots, pools }); b.build(scene);
    for (const p of pools) p[4] *= night; scene.add(poolMesh(pools), washMesh(now === A ? 0.12 : now === C ? 0.55 : 1), frontMesh(now, night), lights(dots, uPx, uMore, 'bulbs'));
    ctx.hot.push({ id: 'ra-ngoai', pos: [12.4, 1.3, P.Z(12)], r: 0.5 });
    const size = new THREE.Vector2(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, phase: now, bulbs: dots.length, animate(dt, clock, camera) { if (!camera) return; renderer.getDrawingBufferSize(size); uPx.value = size.y / (2 * Math.tan(camera.fov * Math.PI / 360)); } };
  },
};
