/* The ground at the Esplanade: the bank under the walk with what covers it, the sand, the town behind, the headland to the south and the mountains to the north, made from the measured ground (relief.js) when the place is
   built (engine/coast.js). Coloured by rule from his pictures (EVIDENCE.md): the bank dull green and dry brown (IMG_1174, 1178), the sand grey-brown, combed in long lines by the beach's tractor (IMG_1176, 2690). */
import { fbm, lin, mix, step, buildCoast } from '../../engine/coast.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { eastAt } from '../../engine/laid.js';
import { grid, inGrid, ground, HORIZON, SEA, STRAND, TOP, WALL, onStrand, onTop, onRamp, onStairs, onApron, still } from './plan.js';

const C = { green: lin('#62664b'), green2: lin('#727459'), lush: lin('#6d7238'), brown: lin('#6c604e'), dry: lin('#8b7d63'), earth: lin('#c3b8a4'), sand: lin('#a3937a'), sand2: lin('#94856d'), damp: lin('#7d6f5b'), stone: lin('#8d887e'), wet: lin('#4a463f'), roof: lin('#8f887c'), roof2: lin('#76706a'), tree: lin('#4b5538'), asphalt: lin('#6d6b67') };
/* the sand of each day: tan under the cloud (IMG_2690); under a low clear sun grey, its small crests throwing shade, and golden where it goes down to the water (IMG_1174, 1176) */
const SANDS = { '2019-09-28': { sand: lin('#988a6c'), sand2: lin('#8b7d62'), damp: lin('#756853'), face: lin('#8f8165') }, '2022-10-29': { sand: lin('#787671'), sand2: lin('#6e6d68'), damp: lin('#7d6f5b'), face: lin('#b8a37c') } };
/** how green the bank is: grey and brown with dead stems by the seat (IMG_1178), thick and olive green by the long flight (IMG_1174, 1176) and, as the aerial picture has it, on to the south */
const lush = N => step(60, -20, N);
const strandE = N => eastAt(STRAND.line, Math.max(-615, Math.min(278, N))), topE = N => eastAt(TOP.line, Math.max(-614, Math.min(249, N)));

/** how dark what lies close on the bank stands against the sand (place.js sets it for each minute) */
export const TONE = { value: 1 };
/** how far below the top of the bank and above its foot: 1 sand, 0 none */
const sandy = (E, N, h) => (N > 285 || N < -616 ? (h > 0.05 && h < 5.4 && E < strandE(N) + 6 ? 1 : 0) : E < strandE(N) - STRAND.w / 2 + 0.4 ? 1 : 0);
function colour(E, N, h, up, far) {
  const big = fbm(E * 0.035, N * 0.035), fine = fbm(E * 0.35 + 40, N * 0.35), mid = fbm(E * 0.12 + 7, N * 0.12);
  if (sandy(E, N, h)) { const down = still(N, SEA) + 24 - E; let c = mix(C.sand, C.sand2, step(0.4, 0.65, big)); c = mix(c, C.face, step(-9, -4, down + (mid - 0.5) * 5)); c = mix(c, C.damp, step(0, 8, down + (mid - 0.5) * 6) * 0.75); const k = 0.93 + 0.14 * fine; return [c[0] * k, c[1] * k, c[2] * k]; }
  if (far || N > 285 || N < -616 || E > topE(N) + TOP.w / 2 + 21) { const r = fbm(E * 0.045 + 3, N * 0.045, 2), t = fbm(E * 0.021 + 9, N * 0.021 + 4, 3); let c = mix(C.roof, C.roof2, step(0.35, 0.65, r)); c = mix(c, C.tree, step(0.5, 0.62, t)); return c; }
  if (E > topE(N) - TOP.w / 2) return C.asphalt;
  // the bank: patches of green, of dry stems and of bare earth, bare along the low wall and by the ramps
  const l = lush(N); let c = mix(C.green, C.green2, step(0.35, 0.65, mid)); c = mix(c, C.lush, l * 0.8); c = mix(c, C.brown, step(0.50 + 0.12 * l, 0.68 + 0.12 * l, fbm(E * 0.16 + 21, N * 0.09 + 3))); c = mix(c, C.dry, step(0.56 + 0.06 * l, 0.72 + 0.06 * l, fbm(E * 0.3 + 2, N * 0.22 + 8)) * 0.8); c = mix(c, C.earth, step(2.3, 0.8, topE(N) - WALL.off - E + (fine - 0.5) * 1.6));
  const k = 0.74 + 0.5 * fine; return [c[0] * k, c[1] * k, c[2] * k];
}
/** under what is laid on it the measured ground lies a little lower, so that it comes through nowhere */
const level = (id, E, N, h) => { if (id === 'pho') return h; if (id === 'cat') return h - (['bac', 'nam', 'giua'].some(k => inGrid(grid(k), E, N, 0.01)) ? 0.22 : onStrand(E, N, 2.5) ? 0.16 : 0); return h - (onStairs(E, N, 0.35) ? 0.75 : onApron(E, N, 0.4) || onTop(E, N) || onStrand(E, N, 0.75) || onRamp(E, N, 0.6) ? 0.14 : 0); };

/** the sand from above, twelve metres of it: long combed lines along the shore, the tractor's; feet have crossed them */
export const sandTex = deep => canvasTex(1024, 1024, (g, w, h) => {   // (deep: how strongly the light brings its lines out: 1 under cloud)
  const G = rng(41); g.fillStyle = '#b9b9b9'; g.fillRect(0, 0, w, h); const wrap = (f) => { for (const d of [-h, 0, h]) { g.save(); g.translate(0, d); f(); g.restore(); } };
  for (let i = 0; i < 128; i++) { const x = (i + 0.5) * w / 128, a = 2 + 3 * G(), p = G() * 6.283, v = i % 2 ? 226 : 132, k = (0.16 + 0.24 * G()) * deep; g.strokeStyle = `rgba(${v},${v},${v},${k.toFixed(2)})`; g.lineWidth = 2.4 + 2.2 * G(); g.beginPath(); for (let y = 0; y <= h; y += 16) { const q = x + a * Math.sin(p + y / h * 6.283) + 1.5 * Math.sin(p * 3 + y / h * 6.283 * 5); if (y) g.lineTo(q, y); else g.moveTo(q, y); } g.stroke(); }
  for (let i = 0; i < 22; i++) { const x = (i + 0.2 + 0.6 * G()) * w / 22, a = 5 + 9 * G(), p = G() * 6.283, y0 = G() * h, l = h * (0.35 + 0.65 * G()); wrap(() => { g.strokeStyle = `rgba(74,74,74,${(0.20 + 0.22 * G()).toFixed(2)})`; g.lineWidth = 3.5 + 4.5 * G(); g.beginPath(); for (let y = 0; y <= l; y += 20) { const q = x + a * Math.sin(p + (y0 + y) / h * 6.283); if (y) g.lineTo(q, y0 + y); else g.moveTo(q, y0 + y); } g.stroke(); }); }
  for (let i = 0; i < 700; i++) { const x = G() * w, y = G() * h, r = 5 + 6 * G(), t = G() * 6.283; wrap(() => { g.save(); g.translate(x, y); g.rotate(t); g.fillStyle = `rgba(92,92,92,${(0.30 * deep).toFixed(2)})`; g.beginPath(); g.ellipse(0, 0, r, r * 0.55, 0, 0, 7); g.fill(); g.fillStyle = `rgba(238,238,238,${(0.28 * deep).toFixed(2)})`; g.beginPath(); g.ellipse(r * 0.5, r * 0.45, r * 0.8, r * 0.35, 0, 0, 7); g.fill(); g.restore(); }); }
  for (let i = 0; i < 26000; i++) { const v = 128 + 118 * G() | 0; g.fillStyle = `rgba(${v},${v},${v},0.22)`; g.fillRect(G() * w, G() * h, 1 + G() * 1.6, 1 + G() * 1.6); }
  /* the small crests the wind and the feet have left, each lit on the side to the sea and dark behind: what a low sun picks out (IMG_1174, 1176) */
  if (deep > 1) for (let i = 0; i < 1500; i++) { const x = G() * w, y = G() * h, l = 24 + 80 * G(), r = 2.6 + 4 * G(), n = 5, p = G() * 6.283, k = 0.10 + 0.20 * G(); wrap(() => { g.lineCap = 'round'; g.lineWidth = r; for (const [dx, c] of [[r * 1.15, `rgba(34,34,36,${k.toFixed(2)})`], [0, `rgba(255,255,255,${(k * 1.25).toFixed(2)})`]]) { g.strokeStyle = c; g.beginPath(); for (let j = 0; j <= n; j++) { const f = j / n, u = x + dx + r * 1.6 * Math.sin(p + f * 4.2), v = y + l * f; if (j) g.lineTo(u, v); else g.moveTo(u, v); } g.stroke(); } }); }
  if (deep > 1) for (let i = 0; i < 9000; i++) { const x = G() * w, y = G() * h, l = 4 + 13 * G(), a = 1.57 + (G() - 0.5) * 1.5, r = 1.2 + 1.6 * G(), c = Math.cos(a) * l, q = Math.sin(a) * l; g.lineWidth = r; g.lineCap = 'round'; g.strokeStyle = 'rgba(255,255,255,0.42)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + c, y + q); g.stroke(); g.strokeStyle = 'rgba(52,52,52,0.42)'; g.beginPath(); g.moveTo(x + r * 1.3, y); g.lineTo(x + c + r * 1.3, y + q); g.stroke(); }
});

/** ice plant close over the ground, from above, two and a half metres of it: rosettes of fat fingers, dark between them, their tips light */
const matTex = () => canvasTex(1024, 1024, (g, w, h) => {
  const G = rng(43); g.fillStyle = '#2c2c2a'; g.fillRect(0, 0, w, h); const wrap = f => { for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { g.save(); g.translate(dx, dy); f(); g.restore(); } };
  for (let i = 0; i < 1500; i++) { const x = G() * w, y = G() * h, n = 5 + (G() * 5 | 0), t = G() * 6.283, k = 0.55 + 0.55 * G(), dry = G() < 0.18, F = []; for (let j = 0; j < n; j++) F.push([t + j * 6.283 / n + (G() - 0.5) * 0.7, 15 + 21 * G(), 4.5 + 3 * G()]);
    const near = x > 45 && x < w - 45 && y > 45 && y < h - 45, draw = () => { g.lineCap = 'round'; for (const [a, l, r] of F) { const c = Math.cos(a), s = Math.sin(a), q = (v, m) => `rgb(${Math.min(255, v * k * m[0]) | 0},${Math.min(255, v * k * m[1]) | 0},${Math.min(255, v * k * m[2]) | 0})`, m = dry ? [1.12, 0.98, 0.84] : [0.97, 1.03, 0.92]; g.strokeStyle = 'rgba(12,12,11,0.55)'; g.lineWidth = r + 3; g.beginPath(); g.moveTo(x + 2, y + 3); g.lineTo(x + c * l + 2, y + s * l + 3); g.stroke(); g.strokeStyle = q(104, m); g.lineWidth = r; g.beginPath(); g.moveTo(x, y); g.lineTo(x + c * l, y + s * l); g.stroke(); g.strokeStyle = q(196, m); g.lineWidth = r * 0.42; g.beginPath(); g.moveTo(x + c * l * 0.35 - s, y + s * l * 0.35 + c); g.lineTo(x + c * l * 0.96 - s, y + s * l * 0.96 + c); g.stroke(); } }; if (near) draw(); else wrap(draw); }
});
/** where it grows: over the whole bank but for the bare strip under the low wall and the brown places */
const grown = (id, E, N) => { if (id === 'pho' || id === 'cat' || sandy(E, N, 1) || E > topE(N) - TOP.w / 2) return 0; const bare = step(0.7, 1.8, topE(N) - WALL.off - E + (fbm(E * 0.35 + 40, N * 0.35) - 0.5) * 1.8), brown = step(0.62, 0.50, fbm(E * 0.3 + 2, N * 0.22 + 8)), k = 0.35 + 0.35 * lush(N); return bare * (k + (1 - k) * brown); };

export const buildLand = (scene, day) => { const deep = day === '2022-10-29' ? 2.2 : 1; Object.assign(C, SANDS[day]); return buildCoast(scene, { rough: 0, crests: 'ns', skin: { map: () => sandTex(deep), across: 12, grain: 0.85, at: (id, E, N) => (id === 'pho' ? 0 : sandy(E, N, 1)), cover: { map: matTex, across: 2.4, at: grown, tone: TONE } }, grid, inGrid, ground, SEA, HORIZON, SKERRIES: [], C, colour, level, finest: 'bac', top: 60,
  sheets: [['bac', []], ['nam', []], ['giua', []], ['cat', ['bac', 'nam', 'giua']], ['pho', ['cat']]], far: 'pv', dim: 'monica', eye: [-3, 112], mid: [-60, 20], shore: [1e6, 1e6, 2, 2], stones: { e: [0, 0.1], n: [0, 0.1], dry: 0, wet: 0, fine: 0 } }); };
