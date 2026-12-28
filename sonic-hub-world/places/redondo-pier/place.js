/* Redondo Beach's pier, where he watched the sun go down on 31/7/2021 and stood on the sand beside it on 15/7/2022: the place as the engine sees it. Out of doors, on measured ground (plan.js), with what is far at its own
   distance (land.js), under the sky of each minute as his pictures have it (sky.js). A place of its own, outside the baked South Bay (README: "redondo-pier"). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { plantTime } from '../../engine/plants.js';
import { measuredSky, beforeCurve } from '../../engine/measuredsky.js';
import { shoreWater } from '../../engine/shorewater.js';
import { chop } from '../../engine/chop.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand, LID } from './land.js';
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
  xe: { far: '#7f8780', haze: '#a9b7bd', homes: '#dcd6c6', deep: '#123340', green: '#285557', veil: '#a9bfcc', pale: 0.50, mirror: 1.55, grain: 0.7, steep: 0.8, sun: ['#ffe2a8', 1.0], foam: '#9cbbdc', silt: '#50687f', face: '#17404a', wet: '#5f6468', film: '#6f8da3' },
  goc: { far: '#666c6c', haze: '#c9b48c', homes: '#bdb6a5', deep: '#11252e', green: '#204045', veil: '#a4b3bc', pale: 0.55, shy: 0.60, mirror: 2.4, grain: 1.1, slab: [1.26, 1.06, 0.90], sun: ['#ffcb74', 1.3], foam: '#9fb1c4', silt: '#3c5262', face: '#173c42', wet: '#625d57', film: '#7b8f98' },
  lan: { far: '#4a4a50', haze: '#a37d6c', homes: '#7d726c', deep: '#0d1218', green: '#182228', veil: '#a29f98', pale: 0.65, shy: -0.7, mirror: 1.35, grain: 1.2, sun: ['#ff9a58', 0.10], foam: '#808694', silt: '#2b3742', face: '#18262e', wet: '#4b443c', film: '#6d7078' },
  cat: { far: '#7b8894', haze: '#8f9ba8', homes: '#87929d', deep: '#4b5957', green: '#566863', veil: '#95a3ad', pale: 0.7, shy: 0, mirror: 1.1, grain: 0.45, sun: ['#000000', 0], foam: '#b4bec4', silt: '#667071', face: '#4a5b5e', wet: '#746a5e', film: '#7f8a8e' },
};
/* the water of each day. sheet: how wide the wet sand lies, how far the water runs up it. surf (engine/chop.js): on 31/7/2021 a line had broken 24.5 m out from the still water's edge, straight along the shore, foam as a net from it to the
   sand, the next ones standing dark 29 and 48–61 m out (IMG_7557, set on the sea by its own pose); low lines on the grey day (IMG_0881) */
const SURF = { '2021-07-31': { sheet: { uWide: 9, uRun: 6, uPeriod: 9.0, uLace: 0 }, surf: { start: 74, breaks: 26.5, period: 9, shift: 0.669, tall: 0.70, lace: 0.50 } }, '2022-07-15': { sheet: { uWide: 1.0, uRun: 0.8, uPeriod: 10.5, uLace: 0 }, surf: { start: 66, breaks: 17, period: 10.5, shift: 0.60, tall: 0.55, lace: 0.46 } } };
const shadow = { center: [20, 8, -80], left: -46, right: 46, top: 46, bottom: -46, near: 1, far: 460, back: 220, follow: 14, bias: -0.0006, normalBias: 0.07 };
const at = (id, m) => ({ dir: from(SUN[id][0], Math.max(SUN[id][1], 1.6)), lamps: {}, lit: false, exposure: EXPOSURE[id], ...m });
export const LIGHT = { sun: from(...SUN.goc), outdoor: true, shadow, lamps: {}, hours: {
  xe: at('xe', { sky: { top: '#4a78b4', mid: '#83a9d9', horizon: '#dfe0cb', ground: '#5d6a74', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffd7a0', 4.3], hemi: ['#9dbbdf', '#827b70', 1.36], room: ['#b3c9e0', '#b0a896', '#6e685a', '#ffffff'], env: 0.55, fog: ['#b8c6c6', 1500, 19000] }),
  goc: at('goc', { sky: { top: '#3d5c7f', mid: '#7893ab', horizon: '#d6c79c', ground: '#5d6a74', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffc98c', 3.9], hemi: ['#98b4d6', '#7d766b', 1.9], room: ['#a4b7cb', '#a59b89', '#625c50', '#ffffff'], env: 0.5, fog: ['#b7b7a6', 1500, 18000] }),
  lan: at('lan', { sky: { top: '#43526c', mid: '#7d8a9d', horizon: '#c5956e', ground: '#40454e', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ff9f60', 0.75], hemi: ['#a3a9b8', '#5f5650', 1.35], room: ['#9298a8', '#8d8178', '#4e4844', '#ffffff'], env: 0.42, fog: ['#a68a7a', 1500, 17000] }),
  cat: at('cat', { sky: { top: '#c0ccdb', mid: '#b2bfcf', horizon: '#909dab', ground: '#6a6e70', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#dfe6ee', 0.55], hemi: ['#d3dbe5', '#8f867a', 2.35], room: ['#c9d1db', '#aaa59c', '#6e6a63', '#ffffff'], env: 0.6, fog: ['#93a0ad', 300, 7500] }),
} };

export default {
  meta, near: 0.12, far: 120000, views: P.views(), start: 'goc', arrive: 'goc',
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.9, tapRange: 34, light: LIGHT, notes, card,
  build({ scene, shared, phase }) {
    const day = P.DAYS[phase] ? phase : meta.start, sea = P.DAYS[day].sea; P.setDay(day);
    const b = new Builder(shared), land = buildLand(scene, day), S = materials(), W = paints(); scene.remove(land.sea.mesh); land.sea.mesh.geometry.dispose();
    buildDeck({ b, scene, S, sea }); buildFittings({ b, scene, S }); buildRow({ b, scene, W, S }); buildPark({ b, scene, S, W }); const birds = buildAround({ b, scene, S, W, day, sea, land }); b.build(scene);
    const sky = measuredSky(Object.fromEntries(Object.entries(SKY).filter(([k]) => meta.phases.find(p => p.id === day).hours.includes(k))), EXPOSURE), shore = shoreWater(sky.mesh.material.uniforms, { ground: P.ground, still: P.still, sea, from: day === '2021-07-31' ? -420 : -760, to: 158, fade: 40, waves: false }), Q = shore.U, water = chop(sky.mesh.material.uniforms, { at: [-14, 104], sea, wind: 98, edge: P.EDGE.map(([, N]) => [P.still(N, sea), N]), far: P.HORIZON, height: day === '2021-07-31' ? 1 : 0.85, surf: SURF[day].surf }), C = water.U; scene.add(sky.mesh, shore.mesh, water.mesh); for (const [k, v] of Object.entries(SURF[day].sheet)) Q[k].value = v;
    scene.traverse(o => { if (o.name === 'land gan' || day === '2022-07-15') o.castShadow = false; });   // (under the grey lid nothing throws a shadow; the ground throws none that is seen)
    const over = day === '2021-07-31' ? [early(), late()] : [lid()]; for (const o of over) scene.add(o.mesh);
    return {
      setYear() {}, setDate() {}, door() {}, shore, S, W,
      setHour(h) { const f = FAR[h]; if (!f || !SKY[h] || !meta.phases.find(p => p.id === day).hours.includes(h)) return; const d = from(...SUN[h]), e = EXPOSURE[h], seen = c => new THREE.Color().setRGB(...beforeCurve(c, e)); sky.setHour(h); for (const o of over) o.setHour(h); land.far.color.copy(seen(f.far)); land.dim.color.copy(seen(f.haze)); land.homes.material.color.copy(seen(f.homes));
        C.uDeep.value.copy(seen(f.deep)); C.uFace.value.copy(seen(f.green)); C.uFoam.value.copy(seen(f.foam)); C.uSilt.value.copy(seen(f.silt)); C.uHaze.value.copy(seen(f.veil)); C.uSunC.value.set(f.sun[0]); C.uGlint.value = f.sun[1]; C.uPale.value = f.pale ?? 0; C.uShy.value = f.shy ?? 0; C.uMirror.value = f.mirror ?? 1; C.uGrain.value = f.grain ?? 0; C.uSteep.value = f.steep ?? 1; S.slab.color.setRGB(...(f.slab ?? [1, 1, 1])); land.far.vertexColors = h !== 'cat'; land.far.needsUpdate = true; LID.uHi.value = h === 'cat' ? 215 : 0; LID.uLo.value = 40; LID.uC.value.copy(seen('#93a0ad'));
        Q.uFoam.value.copy(seen(f.foam)); Q.uFace.value.copy(seen(f.face)); Q.uWet.value.copy(seen(f.wet)); Q.uSea.value.copy(seen(f.film)); S.lamp.emissiveIntensity = h === 'lan' ? 0.5 : 0; W.glow.emissiveIntensity = h === 'lan' ? 1.1 : h === 'cat' ? 0.5 : 0.35; },
      animate(dt, clock) { C.uT.value += dt; Q.uTime.value += dt; if (birds) birds.uT.value += dt; for (const o of over) if (o.U) o.U.uT.value += dt; plantTime.value = clock; },
      dispose() { land.sea.shore.dispose(); land.land.userData.skin.dispose(); sky.dispose(); },
    };
  },
};
