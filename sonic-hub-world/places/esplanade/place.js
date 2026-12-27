/* The Esplanade over the beach at Redondo Beach, where he watched the sun go down on 28/9/2019 and on 29/10/2022: the place as the engine sees it. Out of doors, on measured ground (plan.js), with what is far at its own
   distance (land.js), under the sky of each evening as his pictures have it (sky.js), the water's edge its own (water.js). A place of its own, outside the baked South Bay (README: "esplanade"). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { plantTime } from '../../engine/plants.js';
import { measuredSky, beforeCurve } from '../../engine/measuredsky.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand, TONE } from './land.js';
import { buildThings } from './build.js';
import { shoreWater } from './water.js';
import { SUN, SKY, deck, wisps } from './sky.js';
import { card, notes } from './cards.js';
export { SUN, SKY };

/** the way light travels from a sun at `az` degrees from north, `el` over the horizon */
const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
const EXPOSURE = { khe: 1.0, bien: 1.0, thang: 1.0, ngoi: 1.0 };
/* what each minute does to the far land and the water */
export const FAR = {
  khe: { far: '#525b66', haze: '#8f8794', deep: '#2d3f48', sky: '#4a5861', hor: '#3e4b56', warm: '#1a100a', sun: ['#ffb060', 0.0], foam: '#c6ced4', face: '#4c5f62', wet: '#6c5f4c', film: '#66727a' },
  bien: { far: '#4c5460', haze: '#8a7f8c', deep: '#2f424c', sky: '#4f5d66', hor: '#434f5a', warm: '#2a130c', sun: ['#ff7a3c', 0.018], foam: '#b9c2c9', face: '#435558', wet: '#5f5444', film: '#5b666f' },
  thang: { far: '#575c55', haze: '#a5aba8', deep: '#30434e', sky: '#506471', hor: '#566672', warm: '#3a2e1a', sun: ['#ffd890', 0.55], foam: '#d9d5c8', face: '#3e4d57', wet: '#6f6350', film: '#7b8794' },
  ngoi: { far: '#1d242c', haze: '#76798a', deep: '#304152', sky: '#5d7083', hor: '#55687c', warm: '#33200f', sun: ['#ffc070', 0.16], foam: '#75849c', face: '#26323f', wet: '#3f3d3c', film: '#5f6f86' },
};
/** how dark the plants of the bank stand at each minute, and what lies close on it: in the last light between IMG_1177, set for the sky (the bank next to black), and IMG_1178 of the same minute, turned down on it */
const DARK = { khe: 0.66, bien: 0.66, thang: 0.85, ngoi: 0.85 }, MAT = { khe: 0.66, bien: 0.66, thang: 0.85, ngoi: 1.3 };
/* the waves of each day: how wide the wet sand lies, how far the water runs up it, how far out the waves rise and where they break, how much lace they leave */
const SURF = { '2019-09-28': { uWide: 7, uRun: 5, uPeriod: 9.5, uStart: 74, uBreak: 40, uLace: 0.9, uBig: 3.4, uShift: 0.03 }, '2022-10-29': { uWide: 25, uRun: 7, uPeriod: 11.5, uStart: 62, uBreak: 20, uLace: 0.22, uBig: 2, uShift: 0.08 } };
const shadow = { center: [-10, 20, -60], left: -34, right: 34, top: 34, bottom: -34, near: 1, far: 420, back: 200, follow: 10, bias: -0.0006, normalBias: 0.06 };
const at = (id, m) => ({ dir: from(SUN[id][0], Math.max(SUN[id][1], 1.6)), lamps: {}, lit: false, exposure: EXPOSURE[id], ...m });
const grey = { top: '#7f90a8', mid: '#8f9db2', horizon: '#a89a98', ground: '#54585c', sun: '#000000', glow: '#000000', stars: 0, bands: 0 };
export const LIGHT = { sun: from(...SUN.ngoi), outdoor: true, shadow, lamps: {}, hours: {
  khe: at('khe', { sky: grey, sun: ['#ffcf9c', 0.12], hemi: ['#b6c2d6', '#77706a', 2.0], room: ['#aab6c8', '#97928e', '#5f5a54', '#ffffff'], env: 0.45, fog: ['#8f8c98', 1500, 16000] }),
  bien: at('bien', { sky: { ...grey, top: '#74859d', horizon: '#a08c8c' }, sun: ['#ff9a5c', 0.28], hemi: ['#a9b5c9', '#6e6862', 1.75], room: ['#9fabbd', '#8f8987', '#57524d', '#ffffff'], env: 0.42, fog: ['#8a828c', 1500, 16000] }),
  thang: at('thang', { sky: { top: '#2f4f7d', mid: '#7d9ab8', horizon: '#d6c79c', ground: '#5d6a74', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffd09a', 3.9], hemi: ['#9cb2d2', '#837a66', 1.2], room: ['#a9bccf', '#a9a08e', '#6b6454', '#ffffff'], env: 0.5, fog: ['#b9b9a6', 1500, 17000] }),
  ngoi: at('ngoi', { sky: { top: '#2c4b7b', mid: '#7493b5', horizon: '#c59b7c', ground: '#40454e', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffa566', 0.5], hemi: ['#9cb4cc', '#5a5450', 1.75], room: ['#8ba0c0', '#8a8188', '#4c4844', '#ffffff'], env: 0.4, fog: ['#8a8390', 1500, 16000] }),
} };

export default {
  meta, near: 0.15, far: 120000, views: P.views(), start: 'ngoi', arrive: 'ngoi',
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.7, tapRange: 30, light: LIGHT, notes, card,
  build({ scene, shared, phase }) {
    const day = P.DAYS[phase] ? phase : meta.start, sea = P.DAYS[day].sea; P.setDay(day);
    const b = new Builder(shared), land = buildLand(scene, day); land.sea.mesh.position.y = sea - P.SEA; const hall = buildThings({ b, scene, shared, day }); b.build(scene);
    const sky = measuredSky(SKY, EXPOSURE), U = land.sea.mat.uniforms, shore = shoreWater(sky.mesh.material.uniforms, day), W = shore.U; scene.add(sky.mesh, shore.mesh); for (const [k, v] of Object.entries(SURF[day])) W[k].value = v;
    const over = day === '2019-09-28' ? deck(1.0) : wisps(); scene.add(over.mesh);
    return {
      setYear() {}, setDate() {}, door() {}, hall, shore,
      setHour(h) { const f = FAR[h]; if (!f) return; const d = from(...SUN[h]), e = EXPOSURE[h], seen = c => new THREE.Color().setRGB(...beforeCurve(c, e)); sky.setHour(h); over.setHour(h); land.far.color.copy(seen(f.far)); land.dim.color.copy(seen(f.haze));
        U.uDeep.value.copy(seen(f.deep)); U.uSky.value.copy(seen(f.sky)); U.uHor.value.copy(seen(f.hor)); U.uWarm.value.set(f.warm); U.uRip.value = day === '2019-09-28' ? 0.6 : 1.2; U.uSpread.value = h === 'ngoi' ? 4.5 : 1; U.uSunC.value.set(f.sun[0]).multiplyScalar(f.sun[1] * 2.2); U.uFoam.value.set(f.foam); U.uSun.value.set(-d[0], -d[1], -d[2]).normalize();
        W.uFoam.value.copy(seen(f.foam)); W.uFace.value.copy(seen(f.face)); W.uWet.value.copy(seen(f.wet)); W.uSea.value.copy(seen(f.film)); hall.S.lamp.emissiveIntensity = h === 'thang' ? 0 : 1.2; TONE.value = MAT[h]; for (const m of hall.grown.mats) m.color.setScalar(DARK[h]); hall.grown.dry.color.setScalar(h === 'thang' ? 0.5 : h === 'ngoi' ? 0.7 : 0.8); },
      animate(dt, clock) { U.uT.value += dt; W.uTime.value += dt; if (over.U) over.U.uT.value += dt; plantTime.value = clock; },
      dispose() { land.sea.shore.dispose(); land.land.userData.skin.dispose(); sky.dispose(); },
    };
  },
};
