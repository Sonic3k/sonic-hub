/* Redondo Beach's pier, where he watched the sun go down on 31/7/2021 and stood on the sand beside it on 15/7/2022: the place as the engine sees it. Out of doors, on measured ground (plan.js), with what is far at its own
   distance (land.js), under the sky of each minute as his pictures have it (sky.js). A place of its own, outside the baked South Bay (README: "redondo-pier"). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { plantTime } from '../../engine/plants.js';
import { measuredSky, beforeCurve } from '../../engine/measuredsky.js';
import { shoreWater } from '../../engine/shorewater.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand } from './land.js';
import { materials, buildDeck, buildFittings } from './deck.js';
import { paints, buildRow } from './row.js';
import { buildPark } from './park.js';
import { buildAround } from './around.js';
import { SUN, SKY, early, late, lid } from './sky.js';
import { card, notes } from './cards.js';
export { SUN, SKY };

/** the way light travels from a sun at `az` degrees from north, `el` over the horizon */
const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const EXPOSURE = { xe: 1.0, goc: 1.0, lan: 1.0, cat: 1.0 };
/** what each minute does to the far land, its houses, and the water (read off IMG_7557, 7558, 7560, 0881) */
export const FAR = {
  xe: { far: '#7a837d', haze: '#a9b7bd', homes: '#d8d2c2', deep: '#16374a', sky: '#5b86a6', hor: '#66849c', warm: '#1c180f', sun: ['#ffe2a8', 0.45], foam: '#cfdbe6', face: '#17404a', wet: '#7a6f5c', film: '#6f8da3', rip: 0.5, spread: 1.0 },
  goc: { far: '#62696a', haze: '#a6aca9', homes: '#bdb6a5', deep: '#173540', sky: '#4a6c7b', hor: '#5d7681', warm: '#3a2e1a', sun: ['#ffdc98', 0.62], foam: '#cdd3cf', face: '#173c42', wet: '#6f6350', film: '#7b8f98', rip: 1.2, spread: 1.3 },
  lan: { far: '#4a4a50', haze: '#a37d6c', homes: '#7d726c', deep: '#1d2a36', sky: '#4a5462', hor: '#7b706c', warm: '#4a2812', sun: ['#ff9a4a', 0.10], foam: '#8d8f96', face: '#18262e', wet: '#4b443c', film: '#6d7078', rip: 1.2, spread: 3.2 },
  cat: { far: '#7b8894', haze: '#8f9ba8', homes: '#8b96a1', deep: '#4b5c66', sky: '#7f8d99', hor: '#84919c', warm: '#000000', sun: ['#000000', 0], foam: '#d5dbdf', face: '#54666c', wet: '#82776a', film: '#8b979f', rip: 0.7, spread: 1 },
};
/* the waves of each day: how wide the wet sand lies, how far the water runs up it, how far out the waves rise and where they break, how much lace they leave: inside the horseshoe a broad white surf (IMG_7557), low lines on the grey day (IMG_0881) */
const SURF = { '2021-07-31': { uWide: 9, uRun: 6, uPeriod: 9.0, uStart: 74, uBreak: 40, uLace: 0.5, uBig: 2.0, uShift: 0.07 }, '2022-07-15': { uWide: 8, uRun: 5, uPeriod: 10.5, uStart: 66, uBreak: 30, uLace: 0.42, uBig: 2.0, uShift: 0.03 } };
const shadow = { center: [20, 8, -80], left: -46, right: 46, top: 46, bottom: -46, near: 1, far: 460, back: 220, follow: 14, bias: -0.0006, normalBias: 0.07 };
const at = (id, m) => ({ dir: from(SUN[id][0], Math.max(SUN[id][1], 1.6)), lamps: {}, lit: false, exposure: EXPOSURE[id], ...m });
export const LIGHT = { sun: from(...SUN.goc), outdoor: true, shadow, lamps: {}, hours: {
  xe: at('xe', { sky: { top: '#4a78b4', mid: '#83a9d9', horizon: '#dfe0cb', ground: '#5d6a74', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffd7a0', 4.3], hemi: ['#a9c4e4', '#8a8070', 1.45], room: ['#b3c9e0', '#b0a896', '#6e685a', '#ffffff'], env: 0.55, fog: ['#b8c6c6', 1500, 19000] }),
  goc: at('goc', { sky: { top: '#3d5c7f', mid: '#7893ab', horizon: '#d6c79c', ground: '#5d6a74', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffc98c', 3.7], hemi: ['#96aecb', '#7f7565', 1.25], room: ['#a4b7cb', '#a59b89', '#625c50', '#ffffff'], env: 0.5, fog: ['#b7b7a6', 1500, 18000] }),
  lan: at('lan', { sky: { top: '#43526c', mid: '#7d8a9d', horizon: '#c5956e', ground: '#40454e', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ff9f60', 0.75], hemi: ['#a3a9b8', '#5f5650', 1.35], room: ['#9298a8', '#8d8178', '#4e4844', '#ffffff'], env: 0.42, fog: ['#a68a7a', 1500, 17000] }),
  cat: at('cat', { sky: { top: '#c0ccdb', mid: '#b2bfcf', horizon: '#909dab', ground: '#6a6e70', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#dfe6ee', 0.55], hemi: ['#d3dbe5', '#8f867a', 2.35], room: ['#c9d1db', '#aaa59c', '#6e6a63', '#ffffff'], env: 0.6, fog: ['#93a0ad', 300, 7500] }),
} };

export default {
  meta, near: 0.12, far: 120000, views: P.views(), start: 'goc', arrive: 'goc',
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.9, tapRange: 34, light: LIGHT, notes, card,
  build({ scene, shared, phase }) {
    const day = P.DAYS[phase] ? phase : meta.start, sea = P.DAYS[day].sea; P.setDay(day);
    const b = new Builder(shared), land = buildLand(scene, day), S = materials(), W = paints(); land.sea.mesh.position.y = sea - P.SEA;
    buildDeck({ b, scene, S, sea }); buildFittings({ b, scene, S }); buildRow({ b, scene, W, S }); buildPark({ b, scene, S, W }); const birds = buildAround({ b, scene, S, W, day, sea }); b.build(scene);
    const sky = measuredSky(Object.fromEntries(Object.entries(SKY).filter(([k]) => meta.phases.find(p => p.id === day).hours.includes(k))), EXPOSURE), U = land.sea.mat.uniforms, shore = shoreWater(sky.mesh.material.uniforms, { ground: P.ground, still: P.still, sea, from: day === '2021-07-31' ? -420 : -760, to: 158, fade: 40 }), Q = shore.U; scene.add(sky.mesh, shore.mesh); for (const [k, v] of Object.entries(SURF[day])) Q[k].value = v;
    const over = day === '2021-07-31' ? [early(), late()] : [lid()]; for (const o of over) scene.add(o.mesh);
    return {
      setYear() {}, setDate() {}, door() {}, shore, S, W,
      setHour(h) { const f = FAR[h]; if (!f || !SKY[h] || !meta.phases.find(p => p.id === day).hours.includes(h)) return; const d = from(...SUN[h]), e = EXPOSURE[h], seen = c => new THREE.Color().setRGB(...beforeCurve(c, e)); sky.setHour(h); for (const o of over) o.setHour(h); land.far.color.copy(seen(f.far)); land.dim.color.copy(seen(f.haze)); land.homes.material.color.copy(seen(f.homes));
        U.uDeep.value.copy(seen(f.deep)); U.uSky.value.copy(seen(f.sky)); U.uHor.value.copy(seen(f.hor)); U.uWarm.value.set(f.warm); U.uRip.value = f.rip; U.uSpread.value = f.spread; U.uSunC.value.set(f.sun[0]).multiplyScalar(f.sun[1] * 2.2); U.uFoam.value.set(f.foam); U.uSun.value.set(-d[0], -d[1], -d[2]).normalize();
        Q.uFoam.value.copy(seen(f.foam)); Q.uFace.value.copy(seen(f.face)); Q.uWet.value.copy(seen(f.wet)); Q.uSea.value.copy(seen(f.film)); S.lamp.emissiveIntensity = h === 'lan' ? 0.5 : 0; W.glow.emissiveIntensity = h === 'lan' ? 1.1 : h === 'cat' ? 0.5 : 0.35; },
      animate(dt, clock) { U.uT.value += dt; Q.uTime.value += dt; if (birds) birds.uT.value += dt; for (const o of over) if (o.U) o.U.uT.value += dt; plantTime.value = clock; },
      dispose() { land.sea.shore.dispose(); land.land.userData.skin.dispose(); sky.dispose(); },
    };
  },
};
