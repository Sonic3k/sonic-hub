/* Emerald Street by the park, Torrance, the night of 14/12/2022: he sits at the wheel of his parked car, the dials lit, the street lamp in the smears of the windscreen. A seat (engine/nav.js: he looks round and does not walk). Out of doors on measured
   ground (plan.js); every lamp is reckoned onto what stands round it once (engine/nightlight.js); the cabin is the South Bay drives' own (cabin.js). README: "emerald-park". */
import * as THREE from 'three';
import { plantTime } from '../../engine/plants.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { lights } from '../../engine/points.js';
import { Soup, lampsOf, lit, shine } from '../../engine/nightlight.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildGround, TEX, drawParkway, drawLane } from './ground.js';
import { buildStreet, setCar, cars, drawSign, drawNoParking } from './street.js';
import { buildHouses } from './houses.js';
import { buildTrees, barkTex } from './trees.js';
import { buildTruck } from './truck.js';
import { buildCabin } from './cabin.js';
import { buildSky } from './sky.js';
import { buildPasser } from './passer.js';
import { card, notes } from './cards.js';

const shadow = { center: [0, 2, 0], left: -10, right: 10, top: 10, bottom: -10, near: 1, far: 60, back: 30, follow: 8, bias: -0.0005, normalBias: 0.045 };
export const LIGHT = { sun: [0.2, -1, 0.1], outdoor: true, shadow, lamps: {}, hours: { toi: { dir: [0.2, -1, 0.1], lamps: {}, lit: true, sky: { top: '#0b1020', mid: '#1b2541', horizon: '#25365c', ground: '#060606', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#000000', 0], hemi: ['#56607a', '#2a2622', 0.8], room: ['#14161b', '#101113', '#090909', '#ffffff'], env: 0.05, exposure: 1.0, fog: ['#171c2b', 60, 900] } } };

const std = o => new THREE.MeshStandardMaterial({ vertexColors: true, ...o });
/** what each kind of face wears; env: the night a shining face throws back */
function materials(env) {
  const G = rng(8), noise = (base, a, b, n) => canvasTex(256, 256, (g, w, h) => { g.fillStyle = base; g.fillRect(0, 0, w, h); for (let i = 0; i < n; i++) { const v = a + G() * (b - a) | 0; g.fillStyle = `rgba(${v},${v},${v},0.6)`; g.fillRect(G() * w, G() * h, 1 + G() * 2, 1 + G() * 2); } });
  const block = () => canvasTex(512, 256, (g, w, h) => { g.fillStyle = '#c9c9c9'; g.fillRect(0, 0, w, h); for (let j = 0; j < 4; j++) for (let i = -1; i < 4; i++) { const v = 186 + G() * 40 | 0, x = (i + (j % 2) * 0.5) * w / 4, y = j * h / 4; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x + 2, y + 2, w / 4 - 4, h / 4 - 4); g.fillStyle = 'rgba(0,0,0,0.33)'; g.fillRect(x, y, w / 4, 2.4); g.fillRect(x, y, 2.4, h / 4); } for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(0,0,0,${0.12 * G()})`; g.fillRect(G() * w, G() * h, 2, 2); } }),
    boards = () => canvasTex(128, 256, (g, w, h) => { g.fillStyle = '#dadada'; g.fillRect(0, 0, w, h); for (let j = 0; j < 8; j++) { const y = j * h / 8; g.fillStyle = `rgba(0,0,0,${0.03 + G() * 0.05})`; g.fillRect(0, y, w, h / 8); g.fillStyle = 'rgba(0,0,0,0.42)'; g.fillRect(0, y, w, 3); g.fillStyle = 'rgba(255,255,255,0.25)'; g.fillRect(0, y + 3, w, 3); } }),
    shingles = () => canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#8c8c8c'; g.fillRect(0, 0, w, h); for (let j = 0; j < 14; j++) for (let i = -1; i < 11; i++) { const v = 110 + G() * 80 | 0, x = (i + (j % 2) * 0.5 + (G() - 0.5) * 0.2) * w / 10, y = j * h / 14; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x, y, w / 10 - 2, h / 14 - 2); g.fillStyle = 'rgba(0,0,0,0.4)'; g.fillRect(x, y + h / 14 - 4, w / 10, 4); } }),
    curtain = () => canvasTex(128, 128, (g, w, h) => { const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, '#fff6e6'); r.addColorStop(1, '#d8b98c'); g.fillStyle = r; g.fillRect(0, 0, w, h); for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(90,50,10,${0.05 + 0.12 * G()})`; g.fillRect(i * w / 26, 0, 2 + G() * 3, h); } });
  const m = { asphalt: std({ map: TEX.asphalt(), roughness: 0.92 }), concrete: std({ map: TEX.concrete(), roughness: 0.94 }), lawn: std({ map: TEX.lawn(), roughness: 1 }), earth: std({ map: TEX.earth(), roughness: 1 }), parkway: std({ map: canvasTex(2048, 256, drawParkway, { repeat: false }), roughness: 1 }), lane: std({ map: canvasTex(2048, 512, drawLane, { repeat: false }), roughness: 0.95, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), blade: std({ roughness: 1, side: THREE.DoubleSide }), bark: std({ map: barkTex(), roughness: 1 }), block: std({ map: block(), roughness: 1 }), plaster: std({ map: noise('#e2e2e2', 190, 250, 7000), roughness: 1 }), siding: std({ map: boards(), roughness: 1 }), shingle: std({ map: shingles(), roughness: 1, side: THREE.DoubleSide }), wood: std({ roughness: 1 }), metal: std({ roughness: 0.6 }), paint: std({ roughness: 0.6 }), cloth: std({ roughness: 1, side: THREE.DoubleSide }), red: std({ roughness: 0.3, envMap: env, envMapIntensity: 0.8 }), body: std({ roughness: 0.26, metalness: 0.1, envMap: env, envMapIntensity: 1.0, side: THREE.DoubleSide }), chrome: std({ roughness: 0.18, metalness: 0.75, envMap: env, envMapIntensity: 1.6, side: THREE.DoubleSide }), glass: std({ roughness: 0.08, metalness: 0.1, envMap: env, envMapIntensity: 0.9, side: THREE.DoubleSide }) };
  for (const k in m) { m[k].name = k; lit(m[k]); }
  m.lamplit = new THREE.MeshBasicMaterial({ map: curtain(), vertexColors: true }); m.glow = new THREE.MeshBasicMaterial({ vertexColors: true }); m.shine = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, map: canvasTex(64, 64, (g, w) => { const r = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); r.addColorStop(0, '#ffffff'); r.addColorStop(0.3, '#8c8c8c'); r.addColorStop(1, '#000000'); g.fillStyle = r; g.fillRect(0, 0, w, w); }) }); m.shine.userData.noCast = true; m.sign = new THREE.MeshBasicMaterial({ map: canvasTex(512, 512, drawSign), vertexColors: true, color: '#dcdccf' }); m.board = lit(std({ map: canvasTex(256, 384, drawNoParking), roughness: 0.5, emissive: '#ffffff', emissiveIntensity: 0.30 })); m.board.emissiveMap = m.board.map; return m;
}
/** what a shining face throws back: a dark blue sky, a street lit brown, the lamps where they stand */
function nightAround(renderer) {
  const s = new THREE.Scene(), add = (g, c, p) => { const o = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); if (p) o.position.set(...p); s.add(o); return o; }; add(new THREE.SphereGeometry(90, 24, 16), new THREE.Color(0.010, 0.014, 0.030));
  const f = add(new THREE.CircleGeometry(60, 24), new THREE.Color(0.10, 0.075, 0.045), [0, -1.4, 0]); f.rotation.x = -Math.PI / 2; add(new THREE.BoxGeometry(80, 3, 0.5), new THREE.Color(0.07, 0.06, 0.045), [-20, 0.2, 20]); for (const [p, r, k] of [[P.LAMP.p, 0.9, 90], [[46, 9.8, 12.6], 1.0, 90], [[-26, 4.2, 15], 1.3, 3]]) add(new THREE.SphereGeometry(r, 12, 8), new THREE.Color(k, k * 0.85, k * 0.6), p);
  const g = new THREE.PMREMGenerator(renderer), t = g.fromScene(s, 0.006, 0.1, 200); g.dispose(); s.traverse(o => { if (o.isMesh) { o.geometry.dispose(); o.material.dispose(); } }); return t;
}

export default {
  meta, near: 0.05, far: 1500, views: P.VIEWS, start: 'tay-lai', arrive: 'tay-lai', bounds: { x0: -0.6, x1: 0.4, z0: 0.1, z1: 0.6 }, floor: () => 0, light: LIGHT, notes, card,
  build({ scene, ctx, renderer }) {
    const night = nightAround(renderer), env = night.texture, M = materials(env), S = Object.fromEntries(Object.keys(M).map(k => [k, new Soup()])), lamps = [], dots = [], uPx = { value: 900 }, uMore = { value: 1 };
    buildGround(S); const { bushes } = buildStreet({ S, scene, lamps, dots }), H = buildHouses({ S, lamps, dots }); buildTruck(S);
    const light = lampsOf(lamps, 7), T = buildTrees({ S, scene, light, bushes }); let tris = T.tris;
    const C = cars(); for (const c of [...P.CARS, ...P.ALONG]) setCar(C, c); for (const [k, m] of [['paint', 'body'], ['glass', 'glass'], ['trim', 'metal']]) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(C[k].p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(C[k].n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C[k].c, 3)); shine(g, light); const o = new THREE.Mesh(g, M[m]); o.name = 'cars ' + k; scene.add(o); tris += C[k].p.length / 9; }
    for (const k in S) if (!S[k].empty) { const g = S[k].geo(M[k].onBeforeCompile === THREE.Material.prototype.onBeforeCompile ? null : light), o = new THREE.Mesh(g, M[k]); o.name = k; scene.add(o); tris += g.index.count / 3; }
    scene.add(lights(dots.map(d => [d[0], d[1], d[2], new THREE.Color(d[4], d[5], d[6]), d[3] * 2, d[7] * 1.6]), uPx, uMore, 'bulbs')); scene.add(buildSky()); const cab = buildCabin({ light, env }); scene.add(cab.group);
    const by = buildPasser({ scene, M, uPx, uMore }); ctx.hot.push({ id: 'ra-ngoai', pos: P.ofCar([-0.74, 0.93, -0.12]), r: 0.12 }); scene.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; const m = o.material; if (m.isMeshStandardMaterial && m.userData.sheen === undefined) m.userData = { ...m.userData, sheen: 0.12 }; } });   // (black cloth and dark leaves stay dark in the animated look too)
    let seen = false; const size = new THREE.Vector2(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, cab, by, hall: { trees: T.trees, houses: H, lamps: lamps.length, bulbs: dots.length, tris }, animate(dt, clock, camera) { if (!seen) { seen = true; by.car.visible = false; cab.mirror.see(renderer, scene); } by.go(clock); plantTime.value = clock * 0.35; if (!camera) return; renderer.getDrawingBufferSize(size); uPx.value = size.y / (2 * Math.tan(camera.fov * Math.PI / 360)); }, dispose() { night.dispose(); cab.dispose(); } };
  },
};
