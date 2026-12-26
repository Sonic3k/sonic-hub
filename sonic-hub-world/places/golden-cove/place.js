/* The lawn over Golden Cove where he watched the sun go down on 28/12/2019: the place as the engine sees it. Out of doors, on measured ground (plan.js), with what is far at its own distance (land.js), under the
   sky of three of its minutes as his pictures have it (engine/measuredsky.js). It is a place of its own, outside the baked South Bay (README: "golden-cove"). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { plantTime } from '../../engine/plants.js';
import { measuredSky, beforeCurve } from '../../engine/measuredsky.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand } from './land.js';
import { buildThings } from './build.js';
import { card, notes } from './cards.js';

/** the way light travels from a sun at `az` degrees from north, `el` over the horizon */
const from = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [-Math.sin(a) * Math.cos(e), -Math.sin(e), Math.cos(a) * Math.cos(e)]; };
/* The sun over 33.755° N, 118.415° W on 28/12/2019, bent by the air: 16:29, 16:37:30, 16:50:20 */
export const SUN = { som: [238.9, 3.7], chieu: [240.1, 2.3], lan: [241.9, 0.17] };
/* The sky, read off his pictures (IMG_3475, 3478, 3480, 3483, 3489, 3490) at each height over the horizon: beside the sun, 28 degrees off, and away from it. Behind his back no picture looks: the last column goes on there */
export const SKY = {
  som: { sun: SUN.som, side: 28, disc: [0.72, '#fffdf2'], glow: [['#ffd98c', 6, 0.42], ['#ffeaa6', 2.7, 0.9], ['#fffbe6', 1.35, 1]], rows: { '-4': ['#e8c08a', '#d8bd90', '#a4a095'], 0.6: ['#ffcc6e', '#edca8f', '#a4a095'], 2: ['#ffcb76', '#edd49e', '#bbb6a4'], 4: ['#f0c98b', '#dad5b6', '#bdc7c0'], 7: ['#d7c7a9', '#c4cdc5', '#a2bfcb'], 11: ['#c2c2bf', '#a7bbc5', '#82a8c7'], 16: ['#a5b3c4', '#92aac2', '#6b92bb'], 22: ['#8aa2bf', '#7e99b8', '#5a80ac'], 30: ['#6d86a7', '#667fa1', '#5071a1'], 50: ['#4d658c', '#4b648c', '#41608f'], 90: ['#3a5077', '#3a5077', '#3a5077'] } },
  chieu: { sun: SUN.chieu, side: 28, disc: [0.62, '#fffbe4'], glow: [['#ffc268', 6, 0.45], ['#ffe391', 2.5, 0.92], ['#fff9dc', 1.2, 1]], rows: { '-4': ['#e0ab66', '#d0ab78', '#b5a588'], 0.6: ['#ffbd61', '#efc88b', '#c7b99a'], 2: ['#fec06b', '#eace99', '#c7c3a9'], 4: ['#ebbf81', '#ded6b4', '#bec8bd'], 7: ['#ccbea4', '#c5cdc4', '#a2bac2'], 11: ['#b7b9b6', '#a8bcc5', '#84a3bb'], 16: ['#a0aebf', '#90a8bf', '#6f90b2'], 22: ['#879eba', '#7b95b3', '#5e7fa7'], 30: ['#6b84a3', '#647d9d', '#506f98'], 50: ['#4b6186', '#496086', '#405c86'], 90: ['#384c70', '#384c70', '#384c70'] } },
  lan: { sun: SUN.lan, side: 28, disc: [0.31, '#fff2ae'], glow: [['#ef8d4c', 7, 0.42], ['#fb8a34', 2.7, 0.75], ['#ffc04c', 0.85, 0.95]], rows: { '-4': ['#c87a4e', '#b98a6c', '#94857a'], 0.6: ['#ee8e4d', '#dca278', '#a9968a'], 2: ['#eea060', '#d3aa84', '#ab9d95'], 4: ['#dcb488', '#e5d6af', '#a8a6a4'], 7: ['#c3bbae', '#cfd0c4', '#929fac'], 11: ['#b4bac2', '#afbec7', '#768ca4'], 16: ['#9db0c7', '#93a8c0', '#627b9b'], 22: ['#8ba1c0', '#8098b7', '#526d91'], 30: ['#6f86a6', '#6981a2', '#465f84'], 50: ['#4c6187', '#4a5f85', '#3a5176'], 90: ['#364a6c', '#364a6c', '#364a6c'] } },
};
const EXPOSURE = { som: 1.0, chieu: 1.0, lan: 1.0 };
/* what each minute does to the far land and the water */
export const FAR = {
  som: { far: '#98a0a2', haze: '#b3b0a2', deep: '#4b5f70', sky: '#93abbe', hor: '#7f8a92', warm: '#5a4426', sun: ['#ffc048', 0.42], foam: '#c9c4b6', puff: '#d9c6a2' },
  chieu: { far: '#a8987f', haze: '#c4b190', deep: '#5b6973', sky: '#a4b2bb', hor: '#8f8e89', warm: '#6a4218', sun: ['#ffae30', 0.42], foam: '#bdb3a2', puff: '#c79c6c' },
  lan: { far: '#9b8478', haze: '#b39684', deep: '#59646c', sky: '#a3aeb7', hor: '#8c8a8a', warm: '#4a2214', sun: ['#ff6c2c', 0.13], foam: '#a99f97', puff: '#a8685f' },
};
const shadow = { center: [-10, 50, -25], left: -34, right: 34, top: 34, bottom: -34, near: 1, far: 420, back: 200, follow: 10, bias: -0.0006, normalBias: 0.06 };
const at = (id, m) => ({ dir: from(SUN[id][0], Math.max(SUN[id][1], 1.1)), lamps: {}, lit: false, exposure: EXPOSURE[id], ...m });
export const LIGHT = { sun: from(...SUN.chieu), outdoor: true, shadow, lamps: {}, hours: {
  som: at('som', { sky: { top: '#3f5f92', mid: '#7f9fc0', horizon: '#dcc49a', ground: '#5d6a74', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffc98c', 3.9], hemi: ['#b9c8dc', '#8a7a62', 1.7], room: ['#b9c6d2', '#a9a294', '#6f6656', '#ffffff'], env: 0.5, fog: ['#c3bba4', 900, 15000] }),
  chieu: at('chieu', { sky: { top: '#3d5a88', mid: '#8a9fb6', horizon: '#e2bd88', ground: '#5a6068', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ffba78', 1.9], hemi: ['#b2bfd2', '#84735e', 1.6], room: ['#b7bcc6', '#a89d90', '#6a6052', '#ffd9a8'], env: 0.45, fog: ['#c8b08c', 900, 15000] }),
  lan: at('lan', { sky: { top: '#3b5278', mid: '#929fb4', horizon: '#d09a78', ground: '#55565f', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#ff9a5c', 0.5], hemi: ['#a9b2c6', '#75665a', 1.4], room: ['#a9adb8', '#988e88', '#5c5449', '#ffb98a'], env: 0.4, fog: ['#b39684', 900, 14000] }),
} };

/* The small low clouds, where his pictures have them: [bearing, degrees up, degrees across, how thick]; the first ones over the sun, a long bank to its right, a few over Catalina. An hour's wind is not followed */
const PUFFS = [[230.2, 2.6, 3.4, 0.7], [233.6, 2.9, 3.0, 0.8], [236.4, 2.2, 2.4, 0.7], [243.2, 2.5, 3.6, 0.8], [246.2, 2.8, 1.8, 0.6], [250.6, 1.7, 8.5, 1], [256.5, 2.0, 9, 1], [263, 2.3, 8, 1], [271, 2.4, 7, 0.8], [226, 2.1, 4, 0.5], [203.5, 3.2, 5.2, 0.9], [206.8, 3.1, 2.4, 0.5], [183.4, 2.6, 2.0, 0.4], [175.2, 2.3, 2.6, 0.4], [151.6, 3.0, 2.4, 0.5], [218.6, 4.0, 3.4, 0.6]];
const puffTex = seed => canvasTex(256, 64, (g, w, h) => { const G = rng(seed); g.clearRect(0, 0, w, h); for (let i = 0; i < 54; i++) { const t = G(), x = w * (0.10 + 0.80 * t), top = Math.sin(t * Math.PI) ** 0.6, y = h * (0.64 - 0.30 * top * G()), r = 5 + 13 * top * G(), q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, 'rgba(255,255,255,0.55)'); q.addColorStop(0.6, 'rgba(240,240,244,0.25)'); q.addColorStop(1, 'rgba(230,232,240,0)'); g.fillStyle = q; g.fillRect(0, 0, w, h * 0.9); } }, { repeat: false });
const EYE = [-10, 52, -25];
function high(scene) {   // the clouds, and the thin trail of an aeroplane (IMG_3482)
  const D = 16000, mats = [5, 6, 7, 8].map(s => { const m = new THREE.MeshBasicMaterial({ map: puffTex(s), transparent: true, depthWrite: false, fog: false }); m.userData.noCast = true; return m; }), dir = (az, el) => { const a = az * Math.PI / 180, e = el * Math.PI / 180; return [EYE[0] + D * Math.sin(a) * Math.cos(e), EYE[1] + D * Math.sin(e), EYE[2] - D * Math.cos(a) * Math.cos(e)]; };
  PUFFS.forEach(([az, el, w, k], i) => { const W = 2 * D * Math.tan(w * Math.PI / 360) * 1.25, o = new THREE.Mesh(new THREE.PlaneGeometry(W, W * (w > 6 ? 0.19 : 0.2)), mats[i % 4]); o.scale.y = 0.6 + 0.4 * k; o.position.set(...dir(az, el)); o.lookAt(...EYE); o.name = 'cloud'; o.renderOrder = -5; scene.add(o); });
  const trail = new THREE.MeshBasicMaterial({ color: '#ffffff', transparent: true, opacity: 0.8, depthWrite: false, fog: false, side: THREE.DoubleSide, vertexColors: true }); trail.userData.noCast = true; const p = [], c = []; const A = [250.2, 15.7], B = [245.1, 18.4], wide = [0.03, 0.07], n = 12; for (let i = 0; i <= n; i++) { const t = i / n, az = A[0] + (B[0] - A[0]) * t, el = A[1] + (B[1] - A[1]) * t, w = wide[0] + (wide[1] - wide[0]) * t, k = 1 - 0.75 * t; for (const s of [-1, 1]) { p.push(...dir(az + s * w * 0.45, el + s * w * 0.9)); c.push(k, k, k); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(c, 3)); const ix = []; for (let i = 0; i < n; i++) ix.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); g.setIndex(ix); trail.blending = THREE.AdditiveBlending; const t = new THREE.Mesh(g, trail); t.name = 'contrail'; t.renderOrder = -5; scene.add(t); return { mats, trail: t };
}

export default {
  meta, near: 0.15, far: 120000, views: P.views(), start: 'bai-co', arrive: 'bai-co',
  bounds: P.BOUNDS, floor: (x, z) => P.walk(x, -z) ?? 999, speed: 1.6, tapRange: 30, light: LIGHT, notes, card,
  build({ scene, shared }) {
    const b = new Builder(shared), land = buildLand(scene), hall = buildThings({ b, scene, shared }); b.build(scene); const up = high(scene), sky = measuredSky(SKY, EXPOSURE), U = land.sea.mat.uniforms; scene.add(sky.mesh);
    const shine = new Set(); scene.getObjectByName('his car').traverse(m => { if (m.isMesh) shine.add(m.material); });   // (his black paint shows little but the sky: it gets more of it than the ground does)
    return {
      setYear() {}, setDate() {}, door() {}, hall,
      setHour(h) { const f = FAR[h], d = from(...SUN[h]), e = EXPOSURE[h], seen = c => new THREE.Color().setRGB(...beforeCurve(c, e)); sky.setHour(h); shine.forEach(m => { m.envMap = scene.environment; m.envMapIntensity = 1.5; m.needsUpdate = true; });
        land.far.color.copy(seen(f.far)); land.dim.color.copy(seen(f.haze)); for (const m of up.mats) m.color.copy(seen(f.puff)); up.trail.visible = h === 'chieu';
        U.uDeep.value.copy(seen(f.deep)); U.uSky.value.copy(seen(f.sky)); U.uHor.value.copy(seen(f.hor)); U.uWarm.value.set(f.warm); U.uRip.value = 0.6; U.uSunC.value.set(f.sun[0]).multiplyScalar(f.sun[1] * 2.2); U.uFoam.value.set(f.foam); U.uSun.value.set(-d[0], -d[1], -d[2]).normalize(); },
      animate(dt, clock) { U.uT.value += dt; plantTime.value = clock; },
      dispose() { land.sea.shore.dispose(); land.land.userData.skin.dispose(); sky.dispose(); },
    };
  },
};
