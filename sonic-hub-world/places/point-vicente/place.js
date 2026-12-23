/* The bluff at Point Vicente where he watched the lighthouse, on 28/12/2019 and on 3/7/2021: the place as the engine sees it. Out of doors, on measured ground (plan.js), with what is far at its own
   distance (land.js). It is a place of its own, outside the baked South Bay (README: "point-vicente"). The two days share the ground; each has its own sky (lightOf). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { plantTime } from '../../engine/plants.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand } from './land.js';
import { buildThings } from './build.js';
import { card, notes } from './cards.js';

/** the way light travels from a sun at `az` degrees from north, `el` over the horizon */
const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/* The sun over 33.745° N, 118.41° W: 28/12/2019 15:38 at 231°, 12.1° up (his picture of that minute has it there); 16:40 at 241°, 1.5° up; 3/7/2021 18:42 at 287°, 15.6° up; 20:00 at 298°, 0.8° up */
export const SUN = { '2019-12-28': { chieu: [231, 12.1], 'hoang-hon': [240.7, 1.6] }, '2021-07-03': { chieu: [287, 15.6], 'hoang-hon': [297.4, 1.2] } };
/* what each sky does to the far land and the water */
export const FAR = {
  '2019-12-28': { chieu: { far: '#8fadcb', deep: '#17384c', sky: '#5686bb', hor: '#b2c9d8', sun: ['#ffe6bf', 1], foam: '#e6e9e6', puff: ['#ffffff', 1] }, 'hoang-hon': { far: '#8a7f8f', deep: '#1a2c40', sky: '#6d7fa6', hor: '#f0b27c', sun: ['#ff9a4a', 0.9], foam: '#d8b9a4', puff: ['#ffb98a', 0.95] } },
  '2021-07-03': { chieu: { far: '#9aa6b0', deep: '#2a4452', sky: '#93a6b6', hor: '#cfd6d8', sun: ['#fff0cf', 0.55], foam: '#e2e4e2', puff: ['#ffffff', 0] }, 'hoang-hon': { far: '#8b7f88', deep: '#26323e', sky: '#75798c', hor: '#e8b48c', sun: ['#ffa35c', 0.5], foam: '#cdb6a6', puff: ['#ffc09a', 0] } },
};
const shadow = { center: [-60, 43, -260], left: -34, right: 34, top: 34, bottom: -34, near: 1, far: 320, back: 150, follow: 10, bias: -0.0005, normalBias: 0.05 };
const day = (id, H) => ({ sun: from(...SUN[id].chieu), outdoor: true, shadow, lamps: {}, hours: Object.fromEntries(Object.entries(H).map(([h, m]) => [h, { dir: from(...SUN[id][h]), lamps: {}, lit: false, ...m }])) });
const LIGHTS = {
  '2019-12-28': day('2019-12-28', {
    chieu: { sky: { top: '#2a5ba4', mid: '#5b93d0', horizon: '#b9d5e6', ground: '#5d7486', sun: '#fff3d8', glow: '#7d7258', stars: 0, bands: 0 }, sun: ['#ffd9a6', 4.2], hemi: ['#b4c9e4', '#9a866a', 1.45], room: ['#b9c6d2', '#a9a294', '#7d705c', '#ffffff'], env: 0.5, exposure: 0.98, fog: ['#bccbd6', 900, 14000] },
    'hoang-hon': { sky: { top: '#33527f', mid: '#8f8fa6', horizon: '#f6b57c', ground: '#5e5560', sun: '#ffd9a0', glow: '#d9783c', stars: 0, bands: 0.4 }, sun: ['#ff9d5a', 2.3], hemi: ['#9aa3c4', '#8a6a58', 0.85], room: ['#b7a9a8', '#a48f80', '#6d5d50', '#ffcf98'], env: 0.42, exposure: 1.02, fog: ['#d9ab8c', 900, 12000] },
  }),
  '2021-07-03': day('2021-07-03', {
    chieu: { sky: { top: '#4f86cc', mid: '#86a9cf', horizon: '#c5cfd6', ground: '#6b7a84', sun: '#fff6e2', glow: '#ffeccb', stars: 0, clouds: [0.6, '#f0efec', '#8d97a5'], bands: 0 }, sun: ['#ffe9c8', 2.1], hemi: ['#cfd8e2', '#93826a', 1.35], room: ['#c4c8cb', '#aaa498', '#7d705c', '#ffffff'], env: 0.6, exposure: 1.0, fog: ['#cbd2d5', 700, 12000] },
    'hoang-hon': { sky: { top: '#5a6a8c', mid: '#a79aa2', horizon: '#eeb48a', ground: '#5e5560', sun: '#ffdcb0', glow: '#ff9d5c', stars: 0, clouds: [0.62, '#e8b79c', '#777485'] }, sun: ['#ffa76a', 1.3], hemi: ['#a8a8bd', '#85695a', 0.95], room: ['#b7a9a8', '#a48f80', '#6d5d50', '#ffcf98'], env: 0.45, exposure: 1.04, fog: ['#cfa98f', 700, 11000] },
  }),
};

/* The small clouds of 28/12/2019, where IMG_3467 has them: [bearing, degrees up, degrees across]; the last three from IMG_3465 and 3468. Two and a half hours of wind are not followed: they stand */
const PUFFS = [[154.4, 8.9, 8.6], [144.3, 6.5, 3.8], [148, 5.4, 3.6], [149.6, 3.1, 2.9], [165.5, 5.1, 1.8], [168.3, 4.7, 3.6], [176.7, 6.7, 2.9], [170, 7.9, 1.4], [179.9, 2.8, 2.6], [185.6, 3.9, 4.8], [187.4, 2.4, 7.2], [189.8, 5.3, 0.9], [194.3, 3, 3.6], [199.4, 2.6, 4.1], [204, 2.2, 4.3], [207.1, 2, 1.4], [212, 2.4, 5], [221, 2.3, 4.5], [236.5, 8.4, 2.6]];
const puffTex = seed => canvasTex(256, 128, (g, w, h) => { const G = rng(seed); g.clearRect(0, 0, w, h); for (let i = 0; i < 46; i++) { const t = G(), x = w * (0.14 + 0.72 * t), top = Math.sin(t * Math.PI) ** 0.7, y = h * (0.72 - 0.42 * top * G()), r = 9 + 20 * top * G(), q = g.createRadialGradient(x, y - r * 0.2, 0, x, y, r); q.addColorStop(0, `rgba(255,255,255,${0.5})`); q.addColorStop(0.6, 'rgba(250,250,252,0.26)'); q.addColorStop(1, 'rgba(240,243,248,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h * 0.86); } }, { repeat: false });
function clouds(scene) { const mats = [5, 6, 7, 8, 9, 10].map(s => { const m = new THREE.MeshBasicMaterial({ map: puffTex(s), transparent: true, depthWrite: false, fog: false }); m.userData.noCast = true; return m; }), D = 16000; PUFFS.forEach(([az, el, w], i) => { const a = az * Math.PI / 180, W = 2 * D * Math.tan(w * Math.PI / 360) * 1.35, o = new THREE.Mesh(new THREE.PlaneGeometry(W, W * 0.42), mats[i % 6]); if (i % 2) o.scale.x = 1.12; o.position.set(-110 + Math.sin(a) * D, 42 + D * Math.tan(el * Math.PI / 180), -303 - Math.cos(a) * D); o.lookAt(-110, 42, -303); o.name = 'cloud'; o.renderOrder = -5; scene.add(o); }); return mats; }

let now = meta.start;                                               // the day the place stands in: it says where he stands when he comes at a moment
const VIEWS = P.views();
export default {
  meta, near: 0.15, far: 120000, views: VIEWS, get start() { return now === '2021-07-03' ? 'san' : 'cua'; }, get arrive() { return now === '2021-07-03' ? 'san' : 'cua'; },
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.6, tapRange: 26, light: LIGHTS[meta.start], lightOf: id => LIGHTS[id], notes, card,
  build({ scene, shared, ctx, phase }) {
    now = phase || meta.start; const b = new Builder(shared), land = buildLand(scene), hall = buildThings({ b, scene, shared }); b.build(scene); const puffs = clouds(scene), U = land.sea.mat.uniforms;
    ctx.hot.push({ id: 'ra-ngoai', pos: [-110.9, +(P.ground(-110.9, 352.2) + 1.25).toFixed(2), -352.2], r: 0.5 });
    return {
      setYear() {}, setDate() {}, door() {}, hall, phase: now,
      setHour(h) { const f = FAR[now][h], d = from(...SUN[now][h]); land.far.color.set(f.far); land.dim.color.set(f.far).lerp(new THREE.Color(f.hor), 0.72); land.far.visible = land.dim.visible = now === meta.start;   // (in 2021 the haze had them: his pictures show none)
        U.uDeep.value.set(f.deep); U.uSky.value.set(f.sky); U.uHor.value.set(f.hor); U.uSunC.value.set(f.sun[0]).multiplyScalar(f.sun[1] * 2.2); U.uFoam.value.set(f.foam); U.uSun.value.set(-d[0], -d[1], -d[2]).normalize(); for (const m of puffs) { m.color.set(f.puff[0]); m.opacity = f.puff[1]; m.visible = f.puff[1] > 0; } },
      animate(dt, clock) { U.uT.value += dt; plantTime.value = clock; },
      dispose() { land.sea.shore.dispose(); },
    };
  },
};
