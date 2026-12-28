/* The ground round the pier: the sand inside the horseshoe and south of it, the rocks laid under the car park, the harbour's mole and breakwater, the town behind, the headland to the south and the mountains to the north,
   made from the measured ground (relief.js) when the place is built (engine/coast.js). Coloured by rule from his pictures (EVIDENCE.md): the sand pale and trodden on 15/7/2022 (IMG_0878), the headland dull green with
   white houses in rows (IMG_7557). */
import * as THREE from 'three';
import { fbm, lin, mix, step, buildCoast, noise } from '../../engine/coast.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { grid, inGrid, ground, HORIZON, SEA, DECK, WALK, walkY, ROCKS, PLAT, inside, near, still, OFF, STEPS } from './plan.js';

const C = { sand: lin('#a99c8b'), sand2: lin('#9b8f80'), damp: lin('#7d705e'), rock: lin('#8a857b'), rock2: lin('#6b665e'), wet: lin('#45423c'), stone: lin('#8d887e'), paved: lin('#a5a099'), asphalt: lin('#6f6d69'), roof: lin('#8f887c'), roof2: lin('#76706a'), tree: lin('#4b5538'), grass: lin('#66713f') };
const SANDS = { '2021-07-31': { sand: lin('#8e8371'), sand2: lin('#82786a'), damp: lin('#6b6153') }, '2022-07-15': { sand: lin('#aca091'), sand2: lin('#a09485'), damp: lin('#82766a') } };
/** the terrace the shops stand on, south of the car park, one level with it: its outline as the map has it */
export const TERRACE = [[97.5, 84.4], [139, -11.2], [141.5, -10.1], [142.9, -13.4], [140.7, -16.2], [148.1, -31.9], [153.2, -32.8], [163.1, -27.7], [172.9, -31.7], [175, -40.5], [188.5, -36.6], [191.6, -34.5], [188.1, -21.9], [209.5, -16.1], [262.1, -0.6], [239.6, 40.8], [211, 107.6], [199.2, 133.7], [155.8, 114.9], [148.2, 110.8], [145, 118.2], [125.1, 114.5], [131.2, 98.9], [116.9, 93], [110.4, 95.5], [104.5, 93.5], [101.9, 86.3]];
const upper = (E, N) => inside(DECK, E, N) || inside(TERRACE, E, N), rim = (E, N) => Math.min(near([...DECK, DECK[0]], E, N), near(TERRACE.slice(0, 11), E, N));
const walkE = N => { const L = WALK.line; if (N > L[0][1]) return L[0][0] - (N - L[0][1]) * 0.44; for (let i = 1; i < L.length; i++) if (N >= L[i][1]) { const [a, n] = L[i - 1], [c, e] = L[i]; return a + (c - a) * (n - N) / (n - e); } return 141; };
/** the bank of rocks between the walk and the sand (the aerial picture) */
export const rocky = (E, N) => { if (N > 172 || N < -30) return 0; const d = walkE(N) - WALK.w / 2 - E; return d > -0.6 && ground(E, N) > 1.35 + 0.5 * fbm(E * 0.2, N * 0.2) ? 1 : 0; };
const mole = (E, N) => ROCKS.some(r => near(r.line, E, N) < r.w * 1.6);
const beachN = (E, N) => N <= 172 && N >= -36 && E < walkE(N) - 1, beachS = (E, N, h) => N < -36 && N > -900 && h < 4.7 && E < 200 - 0.02 * (N + 90) + Math.max(0, (-320 - N) * 0.02) && E < 215;
const sandy = (E, N, h) => (beachN(E, N) ? (rocky(E, N) ? 0 : 1) : beachS(E, N, h) ? 1 : 0);
let sea = SEA; const CRESTS = 'ew';
function colour(E, N, h, up, far) {
  const big = fbm(E * 0.035, N * 0.035), fine = fbm(E * 0.35 + 40, N * 0.35), mid = fbm(E * 0.12 + 7, N * 0.12);
  if (sandy(E, N, h) && h < 5.2) { const wet = still(N, sea) + 9 - E; let c = mix(C.sand, C.sand2, step(0.4, 0.65, big)); c = mix(c, C.damp, step(-4, 6, wet + (mid - 0.5) * 6) * 0.85); const k = 0.94 + 0.12 * fine; return [c[0] * k, c[1] * k, c[2] * k]; }
  if (rocky(E, N) || mole(E, N)) { let c = mix(C.rock2, C.rock, step(0.3, 0.7, fine)); c = mix(c, C.wet, step(2.2, 1.2, h)); return c; }
  if (upper(E, N) || (E > 40 && E < 205 && N > -110 && N < 178)) { const c = mix(C.paved, C.asphalt, step(0.45, 0.6, big) * (N < -36 ? 0.7 : 0.25)); const k = 0.94 + 0.12 * fine; return [c[0] * k, c[1] * k, c[2] * k]; }
  const r = fbm(E * 0.045 + 3, N * 0.045, 2), t = fbm(E * 0.021 + 9, N * 0.021 + 4, 3); let c = mix(C.roof, C.roof2, step(0.35, 0.65, r)); c = mix(c, C.asphalt, step(0.55, 0.7, big) * 0.7); c = mix(c, C.tree, step(0.5, 0.62, t)); if (h < 4.5 && E < 60) c = mix(c, C.paved, 0.6); return c;
}
/** what is laid on the ground: the model has the car park's top and the shops' terrace as ground, their edges a slope a metre or two wide; the walls stand there, and the ground beside them lies at the lower walk's height */
const level = (id, E, N, h) => {
  if (id !== 'gan') return inGrid(grid('gan'), E, N, 0.01) ? h - 0.6 : h;
  const low = walkY(N) - 0.16, d = rim(E, N);
  if (upper(E, N)) return d < 1.6 ? Math.min(h, low) : Math.min(h, inside(DECK, E, N) ? 9.4 : h - 0.1);
  if (d < 4.5 && E < 150) return Math.min(h, N < 131 ? low : 7.3);
  if (near(WALK.line, E, N) < WALK.w / 2 + 0.5) return Math.min(h, low);
  if (inside(PLAT, E, N)) return Math.min(h, 5.45); if (N < 176 && N > 126 && E > 44 && E < 72) return Math.min(h, 7.3);
  if (Math.abs(E - STEPS.turn[0]) < 4 && Math.abs(N - STEPS.turn[1]) < 6) return Math.min(h, 7.2); return h;
};

/** the sand from above, twelve metres of it: trodden all over by feet and wheels, no line in it (IMG_0878) */
const sandTex = () => canvasTex(1024, 1024, (g, w, h) => {
  const G = rng(47); g.fillStyle = '#bcbcbc'; g.fillRect(0, 0, w, h); const wrap = f => { for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { g.save(); g.translate(dx, dy); f(); g.restore(); } };
  for (let i = 0; i < 26; i++) { const x = G() * w, y = G() * h, r = 60 + 130 * G(), v = G() < 0.5 ? '255,255,255' : '96,96,96'; wrap(() => { const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, `rgba(${v},0.12)`); q.addColorStop(1, `rgba(${v},0)`); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); }); }
  for (let i = 0; i < 4200; i++) { const x = G() * w, y = G() * h, r = 5 + 8 * G(), t = G() * 6.283, k = 0.16 + 0.20 * G(), edge = x < 30 || y < 30 || x > w - 30 || y > h - 30, f = () => { g.save(); g.translate(x, y); g.rotate(t); g.fillStyle = `rgba(80,80,80,${k.toFixed(2)})`; g.beginPath(); g.ellipse(0, 0, r, r * 0.6, 0, 0, 7); g.fill(); g.fillStyle = `rgba(250,250,250,${(k * 0.95).toFixed(2)})`; g.beginPath(); g.ellipse(r * 0.55, r * 0.45, r * 0.85, r * 0.36, 0, 0, 7); g.fill(); g.restore(); }; if (edge) wrap(f); else f(); }
  for (let i = 0; i < 26000; i++) { const v = 128 + 118 * G() | 0; g.fillStyle = `rgba(${v},${v},${v},0.22)`; g.fillRect(G() * w, G() * h, 1 + G() * 1.6, 1 + G() * 1.6); }
});

/** how what is far away stands at each minute: the colour of the headland's houses against it */
export function buildLand(scene, day) {
  Object.assign(C, SANDS[day]); sea = day === '2021-07-31' ? 1.0 : 0.7;
  const L = buildCoast(scene, { rough: 0, crests: CRESTS, skin: { map: sandTex, across: 12, grain: 0.8, at: (id, E, N) => (id === 'pho' ? 0 : sandy(E, N, ground(E, N))) }, grid, inGrid, ground, SEA, HORIZON, SKERRIES: [], C, colour, level, finest: 'gan', top: 60,
    sheets: [['gan', []], ['cang', ['gan']], ['pho', ['cang']]], far: 'pv', dim: 'monica', eye: [40, 110], mid: [-200, 100], shore: [-420, 120, 130, 120], stones: { e: [0, 0.1], n: [0, 0.1], dry: 0, wet: 0, fine: 0 } });
  /* the headland's own colours: dark trees in the folds, dry grass on the open slopes, bare brown cliffs at the sea (IMG_7557, 7559) */
  scene.traverse(o => { if (o.name !== 'pv') return; const p = o.geometry.attributes.position, c = o.geometry.attributes.color; for (let i = 0; i < p.count; i++) { const E = p.getX(i), h = p.getY(i), N = -p.getZ(i), t = fbm(E * 0.0042 + 3, N * 0.0042 + 1, 4), f = fbm(E * 0.0011 + 8, N * 0.0011, 3), v = c.getX(i), low = step(75, 20, h + 40 * (t - 0.5)); let k = mix([0.74, 0.86, 0.80], [1.10, 1.06, 0.92], step(0.40, 0.64, t * 0.7 + f * 0.3)); k = mix(k, [1.34, 1.06, 0.84], low); c.setXYZ(i, v * k[0], v * k[1], v * k[2]); } c.needsUpdate = true; });
  L.homes = homes(scene); return L;
}
/** the houses on the headland, seen from the pier: rows of pale walls among trees (IMG_7557). Which house stands where is a guess: how thick they stand at each height is the picture's */
function homes(scene) {
  const G = rng(91), g = grid('pv'), L = [], T = []; const at = (E, N) => { const i = (E - g.x) / g.step, j = (N - g.n) / g.step; if (i < 1 || j < 1 || i > g.w - 2 || j > g.h - 2) return -1; return ground(E, N); };
  for (let k = 0; k < 26000 && L.length < 2600; k++) { const E = -7600 + 8800 * G(), N = -10500 + 7400 * G(), h = at(E, N); if (h < 28 || h > 330) continue; const toward = at(E, N + 90) < h - 3 || at(E + 60, N + 60) < h - 3; if (!toward) continue; const row = noise(h * 0.075 + 3, E * 0.0016), patch = fbm(E * 0.0016 + 5, N * 0.0016 + 2, 3); if (patch < 0.40 + 0.0004 * h || row < 0.34) continue; L.push([E, h, N, 9 + 8 * G(), 4.5 + 3 * G(), G()]); }
  const m = new THREE.MeshBasicMaterial({ color: '#ffffff', fog: false }); m.userData.noCast = true; const o = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), m, L.length), M = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
  L.forEach(([E, h, N, w, t, r], i) => { const d2 = (E - 40) ** 2 + (N - 110) ** 2; o.setMatrixAt(i, M.compose(new THREE.Vector3(E, h - d2 / 14.86e6 + t * 0.4, -N), q.setFromAxisAngle(up, r * 3), new THREE.Vector3(w, t, w * 0.7))); const v = 0.62 + 0.38 * r; o.setColorAt(i, c.setRGB(v, v * 0.985, v * 0.95)); }); o.name = 'homes'; o.frustumCulled = false; o.renderOrder = -5; scene.add(o); void T; void OFF; return o;
}
