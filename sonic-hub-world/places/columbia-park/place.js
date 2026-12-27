/* Columbia Park, Torrance, on his two days there: the lawn under the pines and the community garden at sunset on 13/2/2022, the barbecue at the tables on 27/3/2022. The place as the engine sees it: out of doors, on measured ground (plan.js), under the
   sky each of his pictures has (sky.js). Within the baked South Bay the park is a park like any other; this is the place inside it (README: "columbia-park"). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { plantTime } from '../../engine/plants.js';
import { measuredSky } from '../../engine/measuredsky.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand } from './land.js';
import { buildTrees, buildGrass } from './grow.js';
import { buildLines } from './lines.js';
import { buildTown } from './town.js';
import { buildGarden } from './garden.js';
import { buildPicnic } from './picnic.js';
import { buildPlay } from './play.js';
import { SUN, SKY } from './sky.js';
import { card, notes } from './cards.js';
export { SUN, SKY };

/** the way light travels from a sun at `az` degrees from north, `el` over the horizon */
const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const EXPOSURE = { thong: 1.0, vuon: 1.0, nuong: 1.0, an: 1.0 };
const shadow = { center: [0, 2, 0], left: -30, right: 30, top: 30, bottom: -30, near: 1, far: 320, back: 150, follow: 8, bias: -0.0005, normalBias: 0.045 };
const at = (id, m) => ({ dir: from(...SUN[id]), lamps: {}, lit: false, exposure: EXPOSURE[id], ...m });
export const LIGHT = { sun: from(...SUN.vuon), outdoor: true, shadow, lamps: {}, hours: {
  thong: at('thong', { sky: { top: '#2f5fb6', mid: '#609df6', horizon: '#bfe6fb', ground: '#7f8468', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffe9c4', 3.7], hemi: ['#a9c9f0', '#8a8560', 1.35], room: ['#a9bccf', '#a9a08e', '#6b6454', '#ffffff'], env: 0.5, fog: ['#bcd6e6', 260, 3600] }),
  vuon: at('vuon', { sky: { top: '#3f5f92', mid: '#95b4cc', horizon: '#dcd0a4', ground: '#4c4a3c', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffb45e', 3.6], hemi: ['#c9d0d4', '#928c80', 3.9], room: ['#8ba0b8', '#8a8178', '#4c4844', '#ffffff'], env: 0.32, fog: ['#c3b893', 200, 2600] }),
  nuong: at('nuong', { sky: { top: '#3a7fd2', mid: '#7db8f1', horizon: '#c2d9ec', ground: '#7f8468', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#fff6e4', 4.3], hemi: ['#b4d2f2', '#8f8a62', 1.35], room: ['#b9c8d6', '#aaa694', '#746c5a', '#ffffff'], env: 0.5, fog: ['#c6dbe8', 260, 4200] }),
  an: at('an', { sky: { top: '#3463b8', mid: '#6997e6', horizon: '#b5cfe9', ground: '#7f8468', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#fff4de', 4.3], hemi: ['#a9c6ee', '#8f8a62', 1.3], room: ['#b9c8d6', '#aaa694', '#746c5a', '#ffffff'], env: 0.5, fog: ['#bccfe2', 260, 4200] }),
} };
/** how dark the wires and the steel stand against each sky */
const WIRE = { thong: '#4a5a70', vuon: '#23262b', nuong: '#56687e', an: '#4c5f80' };

/** what stops a walker: a box round each thing */
function solids(b, S) {
  const y = (E, N) => P.ground(E, N), box = (E, N, r, h = 1.8) => b.solid(E - r, y(E, N) - 0.5, -N - r, E + r, y(E, N) + h, -N + r);
  for (const L of S) for (const [E, N, r] of L) if (r > 0) box(E, N, r);
  const g = P.PLOT, w = (e0, n0, e1, n1, h = 1.3) => b.solid(g.e0 + e0, y(g.e0, g.n0) - 0.5, -(g.n0 + n1), g.e0 + e1, y(g.e0, g.n0) + h, -(g.n0 + n0));
  w(0, 6.0, 6.2, 6.2); w(6.85, 0, 7.05, 6.2); w(0, -0.1, 7, 0.1); w(-0.1, 0, 0.1, 6.2); for (const k in P.BEDS) { const [a, c, d, e] = P.BEDS[k]; w(a + 0.1, c + 0.1, d - 0.1, e - 0.1); } w(4.3, 0, 6.8, 0.85); w(0.2, 0.9, 1.0, 2.8);
  for (const q of P.PLOTS) b.solid(q.e0, -3, -q.n1, q.e1, 3, -q.n0);
  for (const k of ['west', 'east']) { const L = [...P.GARDEN[k].ring, P.GARDEN[k].ring[0]]; for (const [E, N] of P.points(L, 0.6)) if (Math.hypot(E - 44, N - 158) > 2.6 && Math.hypot(E - 137, N - 158) > 3) b.solid(E - 0.3, -3, -N - 0.3, E + 0.3, 3, -N + 0.3); }
}

export default {
  meta, near: 0.12, far: 6000, views: P.VIEWS, start: 'vuon', arrive: 'vuon',
  bounds: P.BOUNDS, floor: (x, z) => P.ground(x, -z) + 0.03, speed: 1.7, tapRange: 28, light: LIGHT, notes, card,
  build({ scene, shared, ctx, phase }) {
    const day = P.DAYS.includes(phase) ? phase : meta.start, b = new Builder(shared); buildLand({ b, scene, day });
    const trees = buildTrees(scene), grass = buildGrass(scene, day), lines = buildLines(scene, [30, 195]), town = buildTown(scene, day), garden = buildGarden({ b, scene, day }), picnic = buildPicnic({ b, scene, shared, day }), play = buildPlay({ b, scene });
    solids(b, [trees.stems, town.lamps, garden.solids, picnic.solids, play.solids]); b.build(scene);
    const sky = measuredSky(SKY, EXPOSURE); scene.add(sky.mesh); ctx.hot.push({ id: 'ra-ngoai', pos: [-6.4, P.ground(-6.4, -113.6) + 1.35, 113.6], r: 0.5 });
    return {
      setYear() {}, setDate() {}, door() {}, hall: { trees: trees.trees, grass, cars: town.cars, houses: town.houses, wires: lines.spans, cards: garden.cards },
      setHour(h) { sky.setHour(h); lines.wires.uC.value.set(WIRE[h] || WIRE.vuon); if (picnic.hours) { picnic.hours.nuong.visible = h !== 'an'; picnic.hours.an.visible = h === 'an'; } },
      animate(dt, clock) { plantTime.value = clock; },
      dispose() { sky.dispose(); },
    };
  },
};
