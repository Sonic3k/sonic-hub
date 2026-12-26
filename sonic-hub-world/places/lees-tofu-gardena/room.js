/* The table he sat at, built to the measures of plan.js (EVIDENCE.md). What such rooms have in common: engine/eatery.js; what stood on the table: engine/dishes.js. */
import * as THREE from 'three';
import { M, plateTex, rng } from '../../engine/tex.js';
import { part } from '../../engine/kit.js';
import * as E from '../../engine/eatery.js';
import * as D from '../../engine/dishes.js';
import { STANDPOINTS } from './standpoints.js';
import * as P from './plan.js';

const { nc, face } = E, { TABLE: T, NEXT: X } = P, blk = (r = 0.45) => M.plain('#151517', r), std = o => new THREE.MeshStandardMaterial(o), V = a => a.map(q => new THREE.Vector2(...q)), Y = T.h;

function shell(b, S) {
  face(b, S.floor, '+y', -1.6, -1.7, 1.5, 0.7, 0, { turn: true }); for (const [q, k] of [[T, 0], [X, 1]]) { const w = q.x1 - q.x0, d = q.z1 - q.z0; b.push((q.x0 + q.x1) / 2, 0, (q.z0 + q.z1) / 2, k ? -1.6 : 0); b.box(S.wood, -w / 2, Y - 0.05, -d / 2, w / 2, Y, d / 2, { uv: [0.9, 0.36], grain: 'z' }); b.cyl(blk(0.5), 0, 0.03, 0, 0.04, Y - 0.08, { seg: 14, ...nc }); b.cyl(blk(0.5), 0, 0, 0, 0.24, 0.03, { r2: 0.20, seg: 30, ...nc }); b.pop(); }
  // across the table: a bench of dark cloth (a guess: those who sat on it are not built, and hide it in his pictures); a dark case at the right
  b.box(S.cloth, -1.5, 0.42, -1.18, 0.62, 0.95, -1.06, { uv: [0.6, 0.6], ...nc }); b.push(-0.44, 0, -0.86); E.slab(b, S.cloth, 2.12, 0.42, 0.05, 0.36, 0.46, { soft: 0.02 }); b.box(blk(0.7), -1.05, 0, -0.16, 1.05, 0.36, 0.18, nc); b.pop(); b.box(M.plain('#1c1b1c', 0.4, 0.2), 1.02, 0, -1.3, 1.5, 1.2, -0.45, nc); b.box(M.plain('#5d5f62', 0.35, 0.5), 1.0, 0.72, -1.3, 1.02, 0.76, -0.45, nc);
}
/** a dish of white china with four soft corners, a its half side */
function square(b, a, kind, seed) { D.side(b, kind, { r: a, seed, big: true }); }
/** a bowl of thin steel */
const bowl = (b, S, r = 0.061, h = 0.052) => b.geo(S.tin, new THREE.LatheGeometry(V([[0, 0.002], [0.026, 0.002], [0.030, 0.005], [r * 0.80, h * 0.34], [r * 0.97, h * 0.72], [r, h * 0.96], [r * 1.02, h], [r * 0.985, h * 0.985], [r * 0.945, h * 0.72], [r * 0.77, h * 0.36], [0.026, 0.008], [0, 0.007]]), 48), {});
/** paper with printing on it, drawn as grey bars: no word */
const sheet = (b, m, x, z, t, k = 0) => { b.push(x, Y + 0.0006 + k * 0.0005, z, t); b.quad(m, '+y', 0, 0.0004, 0, 0.3556, 0.216, nc); b.pop(); };
/** a paper sleeve with two sticks in it */
const sleeve = (b, S, x, z, t, l = 0.205) => { b.push(x, Y + 0.0025, z, t); b.rbox(M.plain('#ecebe6', 0.9), 0, 0.0015, 0, 0.026, 0.004, l, 0, nc); b.quad(S.brush, '+y', 0, 0.0038, 0.01, 0.022, l * 0.72, nc); b.pop(); };

function table(b, S) {
  const at = (x, z, t, f, up = 0) => { b.push(x, Y + up, z, t); f(b); b.pop(); }, paper = M.plain('#edece8', 0.95);
  sheet(b, S.menu, -0.008, -0.024, -1.2); sheet(b, S.menu, 0.045, -0.402, 178); sheet(b, S.menu, -0.225, -0.345, 171, 1); sheet(b, S.menu, -0.385, -0.330, 184); sheet(b, S.menu, -0.60, -0.34, 176); b.push(-0.300, Y + 0.0026, -0.395, 12); b.rbox(paper, 0, 0, 0, 0.17, 0.002, 0.13, 0, nc); b.pop(); b.push(-0.12, Y + 0.0022, -0.372, 4); b.rbox(paper, 0, 0, 0, 0.09, 0.002, 0.15, 0, nc); b.pop(); b.push(-0.405, Y + 0.0015, -0.068, 8); b.rbox(paper, 0, 0, 0, 0.12, 0.003, 0.19, 0, nc); b.pop(); b.push(0.375, Y + 0.0015, -0.105, 24); b.rbox(paper, 0, 0, 0, 0.13, 0.003, 0.16, 0, nc); b.pop();
  // his own pot with an egg in it, the spoon left in it; hers across the table; the two stone pots of rice
  at(0.016, -0.065, 38, q => D.stew(q, { r: 0.066, egg: true, seed: 5 })); at(0.045, -0.375, -6, q => D.stew(q, { r: 0.066, meat: true, seed: 11 })); { const st = M.plain('#b9bbbc', 0.22, 0.6); let p = [0.026, Y + 0.079, -0.104]; for (const q of [[0.060, Y + 0.0975, -0.076], [0.110, Y + 0.070, -0.044], [0.160, Y + 0.036, -0.012], [0.203, Y + 0.010, 0.017]]) { b.bar(st, ...p, ...q, 0.0044, { t2: 0.0026, ...nc }); p = q; } b.sphere(st, 0.203, Y + 0.010, 0.017, 0.0032, { sy: 0.5, seg: 8, ...nc }); }
  at(0.180, -0.176, -4, q => D.stoneRice(q, { r: 0.070, dark: true, band: true, n: 1100, ears: 2 })); at(0.325, -0.310, 160, q => D.stoneRice(q, { r: 0.070, dark: true, band: true, n: 1000 }));
  // the bowls of steel, the tall glass of water, another at the right edge
  at(-0.139, -0.057, 0, q => bowl(q, S)); at(0.219, -0.457, 0, q => bowl(q, S)); at(-0.520, -0.285, 0, q => bowl(q, S)); at(-0.600, -0.400, 0, q => bowl(q, S)); const glass = (q, h, lv) => { q.cyl(M.plain('#b9b4b8', 0.12), 0, 0.006, 0, 0.0290, h * lv, { r2: 0.029 + 0.013 * lv, seg: 30, ...nc }); q.cyl(E.clear('#f2eef0', 0.30, 0.06), 0, 0, 0, 0.0300, h, { r2: 0.0440, seg: 36, open: true, ...nc }); q.cyl(E.clear('#ffffff', 0.45, 0.06), 0, 0, 0, 0.030, 0.005, { seg: 30, ...nc }); q.geo(E.clear('#ffffff', 0.55, 0.05), new THREE.TorusGeometry(0.0440, 0.0012, 6, 48).rotateX(Math.PI / 2).translate(0, h, 0), nc); }; at(0.032, -0.243, 0, q => glass(q, 0.165, 0.58)); at(0.405, -0.012, 0, q => glass(q, 0.13, 0.55));
  // five small dishes: cucumber, sprouts, kimchi, slices of fish cake in chilli, seaweed
  at(-0.365, -0.252, 24, q => square(q, 0.057, 'pickle', 3)); at(-0.281, -0.170, -22, q => square(q, 0.058, 'sprouts', 4)); at(-0.153, -0.180, 12, q => square(q, 0.057, 'kimchi', 2)); at(-0.063, -0.282, -14, q => square(q, 0.056, 'cubes', 5)); at(0.375, -0.164, -26, q => square(q, 0.057, 'seaweed', 6));
  // two sleeves of sticks, the paper of a straw, a spoon and a fork of white plastic, a child's bottle
  sleeve(b, S, -0.110, -0.004, 7); sleeve(b, S, -0.310, -0.051, -27.7, 0.262); { const w = M.plain('#efeeea', 0.9); let p = [-0.120, Y + 0.004, -0.147]; for (const q of [[-0.085, Y + 0.004, -0.166], [-0.045, Y + 0.004, -0.184], [-0.026, Y + 0.008, -0.192], [-0.020, Y + 0.010, -0.207]]) { b.bar(w, ...p, ...q, 0.0075, { t2: 0.003, ...nc }); p = q; } } { const w = M.plain('#e9e9e6', 0.35); b.push(-0.335, Y + 0.006, -0.420, 40); b.sphere(w, 0, 0.004, 0, 0.020, { sy: 0.25, sz: 1.4, seg: 14, ...nc }); b.bar(w, 0, 0.003, 0.026, 0.004, 0.003, 0.135, 0.008, { t2: 0.003, ...nc }); b.pop(); b.push(-0.300, Y + 0.008, -0.425, 34); for (let i = 0; i < 4; i++) b.bar(w, -0.009 + i * 0.006, 0.004, -0.030, -0.007 + i * 0.0047, 0.003, 0.004, 0.0028, nc); b.rbox(w, 0, 0.003, 0.012, 0.020, 0.003, 0.020, 0, nc); b.bar(w, 0, 0.003, 0.02, -0.004, 0.003, 0.130, 0.008, { t2: 0.003, ...nc }); b.pop(); }
  at(-0.476, -0.425, 0, q => { q.cyl(S.flask, 0, 0, 0, 0.036, 0.155, { seg: 34 }); q.cyl(S.flask, 0, 0.155, 0, 0.036, 0.022, { r2: 0.027, seg: 34, ...nc }); q.cyl(M.plain('#2a55b0', 0.4), 0, 0.170, 0, 0.0295, 0.050, { seg: 30, ...nc }); });
}

export function buildShop({ ctx, scene, shared }) {
  const none = { solids: [] };
  const S = {
    floor: E.timber({ base: [58, 48, 43], spread: 0.3, w: 0.15, n: 5, len: 1.8, line: 'rgba(16,12,10,.8)', seed: 4, r: 0.55, grain: 0.3 }), wood: E.timber({ base: [176, 126, 74], spread: 0.10, w: 0.03, n: 12, len: 0.9, line: 'rgba(116,72,36,.35)', lw: 1, seed: 12, r: 0.42, grain: 0.14, lines: 16 }), cloth: std({ color: '#26262a', roughness: 0.9 }), tin: E.brushed({ base: [196, 196, 195], k: 0.28, r: 0.24, m: 0.22, seed: 4 }),
    brush: std({ transparent: true, alphaTest: 0.4, roughness: 0.9, map: plateTex(64, 512, (g, w, h) => { const G = rng(6); g.clearRect(0, 0, w, h); g.strokeStyle = '#26221f'; g.lineCap = 'round'; for (let i = 0; i < 9; i++) { g.lineWidth = 5 + G() * 5; g.beginPath(); const y = h * 0.52 + i * 24; g.moveTo(w * (0.24 + G() * 0.1), y); g.quadraticCurveTo(w * 0.5, y + (G() - 0.5) * 20, w * (0.62 + G() * 0.16), y + (G() - 0.5) * 14); g.stroke(); } for (let i = 0; i < 26; i++) { g.lineWidth = 2; g.beginPath(); g.moveTo(w * 0.30, h * 0.06 + i * 7); g.lineTo(w * (0.40 + G() * 0.24), h * 0.06 + i * 7); g.stroke(); } }) }),
    menu: std({ roughness: 0.85, map: plateTex(840, 510, (g, w, h) => { const G = rng(3); g.fillStyle = '#e9e9e6'; g.fillRect(0, 0, w, h); const col = (x, y, n, wa, wb) => { for (let i = 0; i < n; i++) { g.fillStyle = `rgba(70,72,76,${0.45 + G() * 0.3})`; g.fillRect(x, y + i * 15, wa * (0.5 + G() * 0.45), 4.5); g.fillRect(x + wb, y + i * 15, 24, 4.5); if (i % 3 === 0) { g.fillStyle = 'rgba(70,72,76,.3)'; g.fillRect(x + 12, y + i * 15 + 7, wa * 0.4, 2.5); } } }; for (const [x, y, n, wa, wb, c] of [[34, 60, 25, 150, 186, '#2f6a4c'], [300, 60, 7, 150, 190, '#2f6a4c'], [300, 190, 9, 150, 190, '#2f6a4c'], [300, 350, 7, 160, 190, '#2f6a4c'], [560, 60, 21, 150, 214, '#2f6a4c'], [560, 412, 4, 130, 260, '#2f6a4c']]) { g.fillStyle = c; g.fillRect(x, y - 20, 112, 10); col(x, y, n, wa, wb); } g.strokeStyle = 'rgba(60,60,64,.55)'; g.lineWidth = 1.2; g.strokeRect(292, 44, 236, 120); g.strokeRect(292, 176, 236, 156); g.strokeRect(292, 338, 236, 122); g.strokeRect(552, 44, 262, 340); g.fillStyle = 'rgba(190,40,34,.8)'; g.fillRect(60, h - 58, 170, 5); for (let i = 0; i < 260; i++) { const a = G() * 6.28, q = Math.sqrt(G()) * 27; g.fillStyle = '#3a3a3c'; g.fillRect(784 + Math.cos(a) * q, 432 + Math.sin(a) * q, 3, 3); } }) }),
    flask: std({ roughness: 0.4, map: plateTex(512, 256, (g, w, h) => { const G = rng(9); g.fillStyle = '#d3d8dc'; g.fillRect(0, 0, w, h); for (let i = 0; i < 46; i++) { const x = G() * w, y = G() * h, c = ['#2f4fa0', '#4f9a72', '#8fb0c9'][i % 3]; g.fillStyle = c; g.beginPath(); g.ellipse(x, y, 13 + G() * 7, 7 + G() * 3, G() * 0.6, 0, 7); g.fill(); g.beginPath(); g.ellipse(x + 13, y - 9, 4, 10, 0.7, 0, 7); g.fill(); g.fillRect(x - 8, y + 4, 4, 9); g.fillRect(x + 4, y + 4, 4, 9); } }) }),
  };
  part(scene, none, b => shell(b, S), 'shell'); part(scene, none, b => table(b, S), 'the table');
  const lamp = (x, y, z, c, i, r) => { const l = new THREE.PointLight(c, i, r, 2); l.position.set(x, y, z); scene.add(l); return l; }; lamp(-0.45, 2.3, -0.7, '#fff2de', 1.6, 4); lamp(0.8, 2.3, -0.2, '#fff2de', 1.4, 4);
  const dark = E.darkness(scene, STANDPOINTS); dark.see(new THREE.Vector3(...P.EYE)); ctx.hot.push({ id: 'noi', pos: [0.016, 0.85, -0.065], r: 0.08, size: 0.6 }, { id: 'com', pos: [0.180, 0.86, -0.176], r: 0.08, size: 0.6 }, { id: 'mon-kem', pos: [-0.150, 0.80, -0.180], r: 0.06, size: 0.6 }, { id: 'ra-ngoai', pos: [0.74, 0.62, -0.62], r: 0.2 });
  return { see: e => dark.see(e) };
}
