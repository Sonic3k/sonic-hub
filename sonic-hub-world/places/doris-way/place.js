/* Halloween on Avenue H and Doris Way, 31/10/2021: the street by night as his twenty pictures have it, from the crossing by the school to the bend. Out of doors, on measured ground (plan.js), under a covered sky lit by the town; every lamp, bulb and lit window
   is reckoned onto what stands round it once (engine/nightlight.js). README: "doris-way". */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { plantTime } from '../../engine/plants.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { lights } from '../../engine/points.js';
import { Soup, lampsOf, lit } from '../../engine/nightlight.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildLand, floorAt, TEX } from './land.js';
import { buildHouses } from './houses.js';
import { buildTrees } from './trees.js';
import { buildScenes } from './scenes.js';
import { buildStreet } from './street.js';
import { card, notes } from './cards.js';

const shadow = { center: [0, 2, 0], left: -20, right: 20, top: 20, bottom: -20, near: 1, far: 80, back: 40, follow: 8, bias: -0.0005, normalBias: 0.045 };
export const LIGHT = { sun: [0.2, -1, 0.1], outdoor: true, shadow, lamps: {}, hours: { toi: { dir: [0.2, -1, 0.1], lamps: {}, lit: true, sky: { top: '#26282e', mid: '#403f43', horizon: '#665e53', ground: '#0a0a0a', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#000000', 0], hemi: ['#74767c', '#3a352e', 1.35], room: ['#14161b', '#101113', '#090909', '#ffffff'], env: 0.12, exposure: 1.05, fog: ['#33343a', 60, 420] } } };

const std = o => new THREE.MeshStandardMaterial({ vertexColors: true, ...o });
/** what each kind of face wears */
function materials() {
  const G = rng(8), shingles = () => canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#8c8c8c'; g.fillRect(0, 0, w, h); for (let j = 0; j < 16; j++) for (let i = -1; i < 11; i++) { const v = 110 + G() * 70 | 0, x = (i + (j % 2) * 0.5 + (G() - 0.5) * 0.2) * w / 10; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(x, j * h / 16, w / 10 - 1.5, h / 16); g.fillStyle = 'rgba(0,0,0,0.45)'; g.fillRect(x, (j + 1) * h / 16 - 3, w / 10, 3); } }),
    tiles = () => canvasTex(256, 256, (g, w, h) => { for (let i = 0; i < 8; i++) { const r = g.createLinearGradient(i * w / 8, 0, (i + 1) * w / 8, 0); r.addColorStop(0, '#4a4a4a'); r.addColorStop(0.5, '#c8c8c8'); r.addColorStop(1, '#555'); g.fillStyle = r; g.fillRect(i * w / 8, 0, w / 8, h); } for (let j = 0; j < 4; j++) { g.fillStyle = 'rgba(0,0,0,0.4)'; g.fillRect(0, (j + 1) * h / 4 - 5, w, 5); for (let i = 0; i < 8; i++) { g.fillStyle = `rgba(${G() < 0.5 ? '0,0,0' : '255,255,255'},${G() * 0.16})`; g.fillRect(i * w / 8, j * h / 4, w / 8, h / 4); } } }),
    stucco = () => canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#cfcfcf'; g.fillRect(0, 0, w, h); for (let i = 0; i < 9000; i++) { const v = 176 + G() * 66 | 0; g.fillStyle = `rgb(${v},${v},${v})`; g.fillRect(G() * w, G() * h, 1 + G() * 2, 1 + G() * 2); } }),
    boards = () => canvasTex(128, 256, (g, w, h) => { g.fillStyle = '#d4d4d4'; g.fillRect(0, 0, w, h); for (let j = 0; j < 6; j++) { const y = j * h / 6; g.fillStyle = `rgba(0,0,0,${0.03 + G() * 0.05})`; g.fillRect(0, y, w, h / 6); g.fillStyle = 'rgba(0,0,0,0.4)'; g.fillRect(0, y + h / 6 - 3, w, 3); } }),
    curtain = () => canvasTex(128, 128, (g, w, h) => { const r = g.createLinearGradient(0, 0, 0, h); r.addColorStop(0, '#fff6e6'); r.addColorStop(1, '#d8b98c'); g.fillStyle = r; g.fillRect(0, 0, w, h); for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(90,50,10,${0.03 + G() * 0.1})`; g.fillRect(i * w / 26 + G() * 2, 0, w / 60 + G() * 2, h); } }),
    panel = () => canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#d6d6d6'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(0,0,0,0.5)'; g.lineWidth = 3; g.strokeRect(0, 0, w, h); g.strokeStyle = 'rgba(0,0,0,0.28)'; g.lineWidth = 2; g.strokeRect(12, 16, w - 24, h - 32); }),
    brickwall = () => canvasTex(512, 512, (g, w, h) => { const a = 64, b = 25.6; g.fillStyle = '#9b9186'; g.fillRect(0, 0, w, h); for (let j = 0; j < h / b; j++) for (let i = -1; i < w / a; i++) { const v = 0.65 + G() * 0.5, x = i * a + (j % 2) * a / 2, q = G(); g.fillStyle = q < 0.12 ? `rgb(${200 * v | 0},${186 * v | 0},${170 * v | 0})` : `rgb(${168 * v | 0},${98 * v | 0},${74 * v | 0})`; g.fillRect(x + 2, j * b + 2, a - 4, b - 4); } });
  const m = { asphalt: std({ map: TEX.asphalt(), roughness: 0.86 }), concrete: std({ map: TEX.concrete(), roughness: 0.9 }), brick: std({ map: TEX.brick(), roughness: 0.85 }), lawn: std({ map: TEX.lawn(), roughness: 1 }), wall: std({ map: stucco(), roughness: 0.95 }), siding: std({ map: boards(), roughness: 0.85 }), bricks: std({ map: brickwall(), roughness: 0.92 }), roof: std({ map: shingles(), roughness: 0.96, side: THREE.DoubleSide }), tile: std({ map: tiles(), roughness: 0.85, side: THREE.DoubleSide }), trim: std({ roughness: 0.8 }), door: std({ map: panel(), roughness: 0.75 }), wood: std({ roughness: 0.9 }), metal: std({ roughness: 0.45, metalness: 0.5 }), cloth: std({ roughness: 0.98, side: THREE.DoubleSide }), bone: std({ roughness: 0.8 }), leaf: std({ roughness: 0.95, side: THREE.DoubleSide }) };
  m['far ground'] = std({ roughness: 1, side: THREE.DoubleSide });
  for (const k in m) { m[k].name = k; lit(m[k]); } m.glass = std({ color: '#0b0d10', roughness: 0.08, metalness: 0.0 }); m.lamplit = new THREE.MeshBasicMaterial({ map: curtain(), vertexColors: true }); m.glow = new THREE.MeshBasicMaterial({ vertexColors: true }); m.haze = new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }); return m;
}

export default {
  meta, near: 0.08, far: 900, views: P.VIEWS, start: 'dau-pho', arrive: 'dau-pho', bounds: P.BOUNDS, floor: (x, z) => floorAt(x, -z) + 0.02, speed: 1.5, tapRange: 24, light: LIGHT, notes, card,
  build({ scene, shared, ctx, renderer }) {
    const M = materials(), S = Object.fromEntries(Object.keys(M).map(k => [k, new Soup()])), lamps = [], dots = [], own = [], b = new Builder(shared), uPx = { value: 900 }, uMore = { value: 1 };
    buildLand(S); const sills = buildHouses(S, own); const { cars, park } = buildStreet({ S, scene, lamps, dots, sills }); const solids = buildScenes({ S, lamps, dots, own }); const light = lampsOf(lamps, 6.5), trees = buildTrees(scene, light); park(light);
    let tris = 0; for (const k in S) if (!S[k].empty) { const g = S[k].geo(M[k].onBeforeCompile === THREE.Material.prototype.onBeforeCompile ? null : light), o = new THREE.Mesh(g, M[k]); o.name = k; scene.add(o); tris += g.index.count / 3; }
    if (dots.length) scene.add(lights(dots.map(d => [d[0], d[1], d[2], new THREE.Color(d[4], d[5], d[6]), d[3] * 2, d[7] * 1.6]), uPx, uMore, 'bulbs'));   // (kept as [x, y, z, half its width, its colour, how bright])
    for (const h of P.HOUSES) for (const [E, N, w, d, t] of h.boxes) if (P.street(E, N).s < 60) { const a = t * Math.PI / 180, c = Math.abs(Math.cos(a)), s = Math.abs(Math.sin(a)), n = Math.max(1, Math.ceil(Math.max(w, d) / 2.2)); if (c > 0.985 || s > 0.985) { const X = (w * c + d * s) / 2, Z = (w * s + d * c) / 2; b.solid(E - X, -3, -N - Z, E + X, 9, -N + Z); } else for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) { if (i && j && i < n && j < n) continue; const u = (i / n - 0.5) * (w - 0.8), v = (j / n - 0.5) * (d - 0.8), x = E + u * Math.cos(a) - v * Math.sin(a), y = N + u * Math.sin(a) + v * Math.cos(a); b.solid(x - 0.75, -3, -y - 0.75, x + 0.75, 9, -y + 0.75); } }
    for (const [E, N, h] of cars) { const a = h * Math.PI / 180; for (const t of [-1.5, 0, 1.5]) b.solid(E + Math.sin(a) * t - 0.85, -3, -(N + Math.cos(a) * t) - 0.85, E + Math.sin(a) * t + 0.85, 9, -(N + Math.cos(a) * t) + 0.85); }
    for (const [E, N, r] of [...trees.stems, ...solids]) b.solid(E - r, -3, -N - r, E + r, 9, -N + r); b.build(scene);
    ctx.hot.push({ id: 'ra-ngoai', pos: [P.at(1806, 11424)[0], P.ground(...P.at(1806, 11424)) + 1.4, -P.at(1806, 11424)[1]], r: 0.5 });
    const size = new THREE.Vector2(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, hall: { trees: trees.near, far: trees.far, lamps: lamps.length, bulbs: dots.length, tris }, animate(dt, clock, camera) { plantTime.value = clock * 0.4; if (!camera) return; renderer.getDrawingBufferSize(size); uPx.value = size.y / (2 * Math.tan(camera.fov * Math.PI / 360)); } };
  },
};
