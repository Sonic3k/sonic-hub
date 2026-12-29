/* Los Angeles airport, the lower level of World Way before Terminal 6, the evening of 30/3/2022, 22:31: he sits at the wheel in the queue of cars that come to fetch somebody, the upper roadway's polished edge beside him with the brake lamps in it, the lit sixes one behind another, the forked
   lamps, the palms (IMG_9869–9871). A seat (engine/nav.js: he looks round and does not walk). Every lamp is reckoned onto what stands round it once (engine/nightlight.js); the edge's panels throw the red lamps back by a small shader of their own (`panels`); the cabin is the one of
   places/emerald-park, his car. README: "lax-terminal-6". */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { lights } from '../../engine/points.js';
import { Soup, lampsOf, lit, shine } from '../../engine/nightlight.js';
import { buildCabin } from '../emerald-park/cabin.js';
import meta from './meta.js';
import * as P from './plan.js';
import { buildRoad, TEX } from './road.js';
import { buildDeck } from './deck.js';
import { buildSide, buildPalms, buildQueue, buildBus } from './side.js';
import { buildNear } from './near.js';
import { buildSky } from './sky.js';
import { buildPasser } from './passer.js';
import { card, notes } from './cards.js';
import { buildDash } from './dash.js';

const shadow = { center: [0, 2, 0], left: -10, right: 10, top: 10, bottom: -10, near: 1, far: 60, back: 30, follow: 8, bias: -0.0005, normalBias: 0.045 };
export const LIGHT = { sun: [0.2, -1, 0.1], outdoor: true, shadow, lamps: {}, hours: { toi: { dir: [0.2, -1, 0.1], lamps: {}, lit: true, sky: { top: '#1c1e19', mid: '#2b2a24', horizon: '#4b322c', ground: '#060606', sun: '#000000', glow: '#000000', stars: 0, bands: 0 }, sun: ['#000000', 0], hemi: ['#5c574e', '#2c2622', 0.62], room: ['#161412', '#121110', '#0a0909', '#ffffff'], env: 0.05, exposure: 1.0, fog: ['#38231f', 55, 620] } } };

const std = o => new THREE.MeshStandardMaterial({ vertexColors: true, ...o }), glow = (map, o = {}) => new THREE.MeshBasicMaterial({ map, vertexColors: true, toneMapped: false, ...o });
const SANS = 'Arial, Helvetica, sans-serif';
const seam = i => (1 + P.SEAM_AT[i] / (P.EDGE[1].length - 1)).toFixed(4);
/** the panels: they throw the red lamps back in long soft streaks — along the road sharp, across the bend wide —, a joint between each two, a slight wave in the metal */
function panels(m, list) {
  const N = list.length, own = m.onBeforeCompile, key = m.customProgramCacheKey.bind(m); m.onBeforeCompile = (s, r) => {
    own.call(m, s, r); s.uniforms.uLp = { value: list.map(l => new THREE.Vector3(...l[0])) }; s.uniforms.uLc = { value: list.map(l => new THREE.Vector3(...l[1])) };
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vAt, vN; varying vec2 vS;').replace('#include <begin_vertex>', '#include <begin_vertex>\n\tvAt = position; vN = normal; vS = uv;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vAt, vN; varying vec2 vS; uniform vec3 uLp[${N}], uLc[${N}];
float hp(float n){ return fract(sin(n * 91.7) * 4375.5); }
float hn(float n){ float i = floor(n), f = n - i; return mix(hp(i), hp(i + 1.0), f * f * (3.0 - 2.0 * f)); }`).replace('#include <color_fragment>', `#include <color_fragment>
	{ float a = abs(fract(vS.x + 0.5) - 0.5) * ${P.SEAMS.toFixed(3)}, w = fwidth(vS.x) * ${P.SEAMS.toFixed(3)}; diffuseColor.rgb *= 1.0 - 0.72 * (1.0 - smoothstep(0.004, 0.012 + w, a)) * min(1.0, 0.018 / max(w, 0.004)); float b = min(min(abs(vS.y - 1.0), abs(vS.y - ${seam(0)})), abs(vS.y - ${seam(1)})), v = fwidth(vS.y); diffuseColor.rgb *= 1.0 - 0.62 * (1.0 - smoothstep(0.003, 0.008 + v, b)); diffuseColor.rgb *= 0.93 + 0.14 * hp(floor(vS.x) + 17.0 * floor(vS.y * 3.67)); }`).replace('#include <opaque_fragment>', `{ vec3 e = normalize(vAt - cameraPosition), n = normalize(vN + vec3(0.020 * sin(vS.x * 9.1 + vS.y * 5.0) + 0.060 * (hp(floor(vS.x)) - 0.5), 0.02 * sin(vS.x * 5.3), 0.09 * (hp(floor(vS.x) + 40.0) - 0.5))), R = reflect(e, n), sum = vec3(0.0);
	for (int i = 0; i < ${N}; i++) { vec3 L = uLp[i] - vAt; float d = length(L); L /= d; float a = (R.x - L.x) / 0.045, k = acos(clamp(dot(normalize(R.yz + 1e-5), normalize(L.yz + 1e-5)), -1.0, 1.0)) / 0.24; sum += uLc[i] * exp(-a * a - k * k) * 0.62 / (1.0 + 0.055 * d); }
	outgoingLight += sum * (0.20 + 0.80 * pow(1.0 - abs(dot(e, n)), 2.0)) * 0.62 * (0.30 + 1.25 * hp(floor(vS.x) + 3.0)) * (0.62 + 0.76 * hn(vS.x * 2.6 + 11.0)) * (1.0 - 0.72 * smoothstep(${seam(1)}, ${(+seam(1) + 0.10).toFixed(4)}, vS.y));
	/* the leaning face and the strip under its groove look out over the road: the lamps across it lie in them as pale upright streaks, a little different in every panel */
	float up = 1.0 - smoothstep(${(+seam(0) - 0.09).toFixed(3)}, ${seam(0)}, vS.y), low = smoothstep(0.98, 1.02, vS.y), far = 1.0 / (1.0 + 14.0 * fwidth(vS.x)), k = 0.86 + far * (0.62 * (hn(vS.x * 1.15) - 0.5) + 0.42 * (hn(vS.x * 3.3 + 7.0) - 0.5) + 0.16 * (hn(vS.x * 9.0 + 3.0) - 0.5));
	outgoingLight += up * k * mix(vec3(0.050, 0.043, 0.034), vec3(0.082, 0.071, 0.056), low) * (1.0 - 0.6 * (1.0 - smoothstep(0.003, 0.008 + fwidth(vS.y), abs(vS.y - 1.0)))); }\n#include <opaque_fragment>`);
  }; m.customProgramCacheKey = () => 'panels ' + N + ' ' + key(); return m;
}
function materials(env, mirrored) {
  const txt = (w, h, f, o) => canvasTex(w, h, f, o), six = blur => txt(256, 384, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#ffffff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `700 ${h * 1.26}px ${SANS}`; if (blur) g.filter = `blur(${blur}px)`; g.fillText('6', w / 2, h * 0.545); });
  const names = txt(256, 1024, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#23262a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `700 ${h / 8 * 0.98}px ${SANS}`; P.COLUMNS.s.forEach(([, n], i) => { if (n && i < 8) g.fillText(n, w / 2, (i + 0.54) * h / 8); }); });
  const pick = txt(512, 104, (g, w, h) => { const k = g.createLinearGradient(0, 0, 0, h); k.addColorStop(0, '#bfeef2'); k.addColorStop(1, '#93d9e2'); g.fillStyle = k; g.fillRect(0, 0, w, h); g.fillStyle = '#173a44'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `500 ${h * 0.52}px ${SANS}`; g.fillText('Passenger Pickup', w / 2, h * 0.53); });
  const board = txt(1024, 512, (g, w, h) => { [['Arrivals', 0], ['Baggage Claim', 1]].forEach(([t, i]) => { const y = i ? 0 : h / 2; g.fillStyle = '#0a1420'; g.fillRect(0, y, w, h / 2); g.fillStyle = '#e9edf2'; g.textBaseline = 'middle'; g.textAlign = 'left'; g.font = `700 ${h * 0.34}px ${SANS}`; g.fillText('6', w * 0.05, y + h * 0.265); g.font = `500 ${h * 0.19}px ${SANS}`; g.fillText(t, w * 0.23, y + h * 0.262); }); });
  const sign = txt(276, 396, (g, w, h) => { g.fillStyle = '#e8e8e4'; g.fillRect(0, 0, w, h); g.fillStyle = '#8a2420'; g.fillRect(0, h * 0.64, w, h * 0.36); g.strokeStyle = '#1b1c1e'; g.lineWidth = 5; g.strokeRect(6, 6, w - 12, h - 12); g.fillStyle = '#17181a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `700 ${h * 0.40}px ${SANS}`; g.fillText('P', w * 0.51, h * 0.335); g.strokeStyle = '#a5231d'; g.lineWidth = 17; g.beginPath(); g.arc(w / 2, h * 0.32, w * 0.37, 0, 7); g.moveTo(w * 0.24, h * 0.14); g.lineTo(w * 0.76, h * 0.50); g.stroke(); g.fillStyle = '#efece6'; g.font = `700 ${h * 0.105}px ${SANS}`; g.fillText('NO WAITING', w / 2, h * 0.745); g.fillText('TOW-AWAY', w / 2, h * 0.885); });
  const p7 = txt(512, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#4b4d4c'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `700 ${h * 0.86}px ${SANS}`; g.fillText('P7', w / 2, h * 0.54); });
  const inside = txt(2048, 320, (g, w, h) => { /* the hall behind the glass: a pale ceiling with rows of lamps, columns, belts and counters, doors standing open, all soft */
    const G = rng(9), k = g.createLinearGradient(0, 0, 0, h); for (const [t, c] of [[0, '#8d8f86'], [0.20, '#b4b6aa'], [0.24, '#77786f'], [0.62, '#5d5d56'], [0.70, '#7d7a70'], [1, '#6a665c']]) k.addColorStop(t, c); g.fillStyle = k; g.fillRect(0, 0, w, h); g.filter = 'blur(2.5px)';
    for (let r = 0; r < 3; r++) for (let x = (r % 2) * 22; x < w; x += 64) { g.fillStyle = `rgba(255,255,244,${0.95 - 0.2 * r})`; g.fillRect(x, h * (0.045 + 0.055 * r), 34 - 7 * r, 4.5 - r); }
    for (let x = 40; x < w; x += 172) { const c = g.createLinearGradient(x, 0, x + 34, 0); c.addColorStop(0, '#6f6e66'); c.addColorStop(0.4, '#b9b7aa'); c.addColorStop(1, '#5a5953'); g.fillStyle = c; g.fillRect(x, h * 0.18, 34, h * 0.82); }
    for (let i = 0; i < 12; i++) { const x = (i + 0.3 + 0.4 * G()) * w / 12, a = 70 + 60 * G(), y = h * 0.66; g.fillStyle = '#3b3c3c'; g.fillRect(x, y, a, h * 0.13); g.fillStyle = '#8b8d8e'; g.fillRect(x, y, a, 4); if (G() < 0.5) { g.fillStyle = 'rgba(38,66,104,0.75)'; g.fillRect(x + 8, h * 0.29, a * 0.7, h * 0.085); g.fillStyle = 'rgba(222,232,240,0.8)'; g.fillRect(x + 14, h * 0.32, a * 0.4, 5); } }
    for (let i = 0; i < 26; i++) { const x = G() * w; g.fillStyle = `rgba(28,28,28,${0.35 + 0.3 * G()})`; g.fillRect(x, h * (0.70 + 0.1 * G()), 12 + 16 * G(), h * 0.2); } g.fillStyle = 'rgba(0,0,0,0.16)'; for (let x = 0; x < w; x += 7) g.fillRect(x, 0, 1, h); }, { repeat: true });
  const m = { asphalt: std({ map: TEX.asphalt(), color: '#7d7a76', roughness: 0.78, envMap: env, envMapIntensity: 0.10 }), concrete: std({ map: TEX.concrete(), color: '#e2ddd4', roughness: 0.95 }), paint: std({ roughness: 0.75 }), metal: std({ roughness: 0.34, metalness: 0.35, envMap: env, envMapIntensity: 0.55, side: THREE.DoubleSide }), metal2: std({ roughness: 0.55 }), steel: std({ color: '#6b6b69', roughness: 0.24, metalness: 0.9, envMap: env, envMapIntensity: 4.2 }), white: std({ roughness: 0.5, emissive: '#a3a79c', emissiveIntensity: 0.30 }), trim: std({ roughness: 0.55 }), bark: std({ roughness: 1 }), leaf: std({ roughness: 1 }), car: std({ roughness: 0.35, envMap: env, envMapIntensity: 0.6 }),
    body: std({ roughness: 0.22, metalness: 0.10, envMap: env, envMapIntensity: 1.0, side: THREE.DoubleSide }), glass: std({ roughness: 0.08, metalness: 0.1, envMap: env, envMapIntensity: 1.1, side: THREE.DoubleSide }), rubber: std({ roughness: 0.5, envMap: env, envMapIntensity: 0.25, side: THREE.DoubleSide }), lens: std({ roughness: 0.16, envMap: env, envMapIntensity: 0.9, side: THREE.DoubleSide }), frond: std({ roughness: 0.9, side: THREE.DoubleSide }) };
  for (const k in m) { m[k].name = k; lit(m[k]); } panels(m.metal, mirrored);
  m.names = lit(std({ map: names, roughness: 0.8, transparent: true, polygonOffset: true, polygonOffsetFactor: -2 })); m.sign = lit(std({ map: sign, roughness: 0.6 })); m.p7 = lit(std({ map: p7, roughness: 0.8, transparent: true, polygonOffset: true, polygonOffsetFactor: -2 }));
  m.pick = glow(pick); m.board = glow(board, { color: '#8f949c' }); m.inside = glow(inside, { color: '#a2a598' }); m.six = glow(six(0), { transparent: true, alphaTest: 0.35 }); m.ghost = glow(six(20), { transparent: true, depthWrite: false, opacity: 0.30, blending: THREE.AdditiveBlending, color: '#cfd0c4' }); m.glow = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide }); for (const k of ['names', 'sign', 'p7', 'pick', 'board', 'inside', 'six', 'ghost', 'glow']) m[k].name = k; m.ghost.userData.noCast = true; return m;
}
/** what a shining face throws back: brown cloud, a red-lit road ahead, the bars of light under the deck, the lamps on their masts */
function nightAround(renderer) {
  const s = new THREE.Scene(), add = (g, c, p) => { const o = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: c, side: THREE.DoubleSide })); if (p) o.position.set(...p); s.add(o); return o; }, C = (r, g, b) => new THREE.Color(r, g, b);
  add(new THREE.SphereGeometry(90, 24, 16), C(0.034, 0.031, 0.026)); const f = add(new THREE.CircleGeometry(60, 24), C(0.045, 0.030, 0.026), [0, -1.2, 0]); f.rotation.x = -Math.PI / 2; add(new THREE.BoxGeometry(120, 0.4, 14), C(0.13, 0.125, 0.115), [0, 5.0, -14]); add(new THREE.BoxGeometry(110, 0.12, 0.16), C(5.5, 5.8, 5.2), [0, 3.4, -10]); add(new THREE.BoxGeometry(120, 3, 0.4), C(0.35, 0.35, 0.32), [0, 1.0, -21]);
  for (const [x, z, r, k] of [[-10, 0.9, 0.35, 1], [-10, -0.9, 0.35, 1], [-10, 3.9, 0.35, 1], [-15, -4.6, 0.5, 1.4], [-18, -2.8, 0.5, 1.4], [-30, 0, 2.2, 0.35]]) add(new THREE.SphereGeometry(r, 8, 6), C(3.2 * k, 0.14 * k, 0.06 * k), [x, 0.1, z]); for (const x of [-32, -12.5, 6.6, 26, -49]) for (const z of [0, -6]) add(new THREE.BoxGeometry(0.25, 0.25, 2), C(5, 5.1, 4.2), [x, 12.5, z]); for (const z of [0.8, -0.8, 4, 2.4]) add(new THREE.SphereGeometry(0.22, 8, 6), C(9, 8.6, 7.6), [9, 0, z]);
  const g = new THREE.PMREMGenerator(renderer), t = g.fromScene(s, 0.004, 0.1, 200); g.dispose(); s.traverse(o => { if (o.isMesh) { o.geometry.dispose(); o.material.dispose(); } }); return t;
}
/** what lies on his windscreen: the red of the lamps ahead in the glass, low down, dust and the wipers' tracks (IMG_9871) */
const haze = (g, w, h) => {
  const G = rng(21); g.clearRect(0, 0, w, h); { const k = g.createLinearGradient(0, h, 0, h * 0.35); k.addColorStop(0, 'rgba(120,22,16,0.03)'); k.addColorStop(0.16, 'rgba(120,22,16,0.06)'); k.addColorStop(0.36, 'rgba(150,28,20,0.17)'); k.addColorStop(0.62, 'rgba(130,34,26,0.09)'); k.addColorStop(1, 'rgba(120,40,30,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h); }
  for (const [x, y, r, a] of [[0.50, 0.74, 0.24, 0.24], [0.27, 0.72, 0.22, 0.24], [0.74, 0.73, 0.16, 0.16], [0.40, 0.70, 0.30, 0.08]]) { const k = g.createRadialGradient(x * w, y * h, 0, x * w, y * h, r * w); k.addColorStop(0, `rgba(210,34,22,${a})`); k.addColorStop(1, 'rgba(200,30,20,0)'); g.fillStyle = k; g.fillRect(0, 0, w, h); }
  g.fillStyle = 'rgba(190,186,176,0.018)'; g.fillRect(0, 0, w, h); for (let i = 0; i < 26; i++) { const x = G() * w, y = G() * h, r = 30 + 90 * G(), k = g.createRadialGradient(x, y, 0, x, y, r); k.addColorStop(0, `rgba(196,192,184,${0.012 + 0.022 * G()})`); k.addColorStop(1, 'rgba(196,192,184,0)'); g.fillStyle = k; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  g.lineCap = 'round'; for (const [cx, R] of [[0.30, 0.74], [0.30, 0.62], [0.70, 0.70]]) for (let a = 200; a < 338; a += 1.1) { if (G() < 0.72) continue; const t = a * Math.PI / 180, e = (a + 1.3) * Math.PI / 180; g.strokeStyle = `rgba(214,208,198,${0.02 + 0.05 * G()})`; g.lineWidth = 1 + 1.2 * G(); g.beginPath(); g.moveTo(cx * w + Math.cos(t) * R * h, h * 1.04 + Math.sin(t) * R * h); g.lineTo(cx * w + Math.cos(e) * R * h, h * 1.04 + Math.sin(e) * R * h); g.stroke(); }
  for (let i = 0; i < 700; i++) { g.fillStyle = `rgba(230,224,212,${0.05 + 0.16 * G() ** 3})`; g.beginPath(); g.arc(G() * w, G() * h, 0.4 + 0.9 * G(), 0, 7); g.fill(); }
};

export default {
  meta, near: 0.05, far: 1500, views: P.VIEWS, start: 'nhu-anh', arrive: 'nhu-anh', bounds: { x0: -0.6, x1: 0.4, z0: -0.1, z1: 0.6 }, floor: () => 0, light: LIGHT, notes, card,
  build({ scene, renderer }) {
    const night = nightAround(renderer), env = night.texture, lamps = [], dots = [], mirrored = [], uPx = { value: 900 }, uMore = { value: 1 }, list = () => ({ p: [], n: [], c: [] }), C = { paint: list(), glass: list(), trim: list(), lamp: list(), red: list() };
    buildNear(C, lamps, dots, mirrored); buildQueue(C, lamps, dots, mirrored); const NAMES = ['asphalt', 'concrete', 'paint', 'metal', 'metal2', 'steel', 'white', 'trim', 'bark', 'leaf', 'car', 'names', 'sign', 'p7', 'pick', 'board', 'inside', 'six', 'ghost', 'glow'], S = Object.fromEntries(NAMES.map(k => [k, new Soup()]));
    buildRoad(S, lamps, dots); buildDeck(S, lamps, dots); buildSide(S, lamps, dots); buildBus(S, lamps, dots, mirrored); const fronds = buildPalms(S);
    /* the town's glow from above; his own lamps on the car before him and on the road */
    lamps.push({ p: [-30, 120, 60], c: [560, 510, 430], r: 700, size: 1 }); for (const z of [-0.62, 0.62]) { lamps.push({ p: [-2.36, 0.66, z], c: [13, 12.6, 11.4], r: 24, dir: [-1, -0.045, 0], cone: 0.965, soft: 0.03, size: 1.2 }); lamps.push({ p: [-2.36, 0.66, z], c: [50, 70, 86], r: 17, dir: [-9.44, -0.17, 3.25 - z], cone: 0.991, soft: 0.008, size: 1.2 }); }
    /* what comes into his car: red through the windscreen from the lamps ahead, white over the back seat from the car behind */
    lamps.push({ p: P.ofCar([0.05, 1.22, -0.95]), c: [0.95, 0.085, 0.05], r: 2.6, size: 0.45 }, { p: P.ofCar([0.10, 1.20, 1.30]), c: [6.4, 6.0, 5.2], r: 3.2, size: 0.4 }, { p: P.ofCar([-0.45, 1.20, 0.55]), c: [2.2, 2.05, 1.8], r: 2.4, size: 0.4 });
    const light = lampsOf(lamps, 3.4), M = materials(env, mirrored.slice(0, 26)); let tris = 0; const put = (g, m, name) => { const o = new THREE.Mesh(g, m); o.name = name; scene.add(o); tris += (g.index ? g.index.count : g.attributes.position.count) / 3; };
    for (const k in S) if (!S[k].empty) put(S[k].geo(M[k].onBeforeCompile === THREE.Material.prototype.onBeforeCompile ? null : light), M[k], k);
    for (const [k, m] of [['paint', 'body'], ['glass', 'glass'], ['trim', 'rubber'], ['red', 'lens'], ['lamp', 'glow']]) { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(C[k].p, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(C[k].n, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C[k].c, 3)); put(m === 'glow' ? g : shine(g, light, 0.12), M[m], 'cars ' + k); }
    put(shine(fronds, light, 0.6), M.frond, 'fronds'); scene.add(lights(dots.map(d => [d[0], d[1], d[2], new THREE.Color(d[4], d[5], d[6]), d[3] * 2, d[7] * 1.6]), uPx, uMore, 'bulbs')); scene.add(buildSky());
    const cab = buildCabin({ light, env, eye: P.EYE, lamp: null, glass: haze, clock: [1, 5, 0], turn: -0.12, on: false, cradle: false, dim: 0.5, gear: 'D', outside: '--' }); buildDash(cab.group, env); cab.mirror.glass.uniforms.k.value = 0.5; cab.mirror.glass.uniforms.f.value = 0.2; scene.add(cab.group); scene.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; const m = o.material; if (m.isMeshStandardMaterial && m.userData.sheen === undefined) m.userData = { ...m.userData, sheen: 0.12 }; } });
    const by = buildPasser({ scene, M, uPx, uMore }); let seen = false; const size = new THREE.Vector2(); return { setYear() {}, setHour() {}, setDate() {}, door() {}, cab, by, hall: { lamps: lamps.length, bulbs: dots.length, red: mirrored.length, tris }, animate(dt, clock, camera) { if (!seen) { seen = true; cab.mirror.see(renderer, scene); } by.go(clock); if (!camera) return; renderer.getDrawingBufferSize(size); uPx.value = size.y / (2 * Math.tan(camera.fov * Math.PI / 360)); }, dispose() { night.dispose(); cab.dispose(); } };
  },
};
