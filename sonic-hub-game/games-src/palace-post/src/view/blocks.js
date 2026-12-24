/* Blocks, coins, spikes, pipes, posts and platforms. In his drawings a block is a square with a sign in it; here every
   one of them is a parcel, and the sign is its label. Indoors the palace has its own set, as it has in the drawings. */
import * as THREE from 'three';
import { T, BELOW } from '../sim/const.js';
import { Pile, tint, place, rbox, ball, egg, turned, tube, V3, rand, lerp } from './geo.js';
import { paint, ENV } from './mats.js';

export const FACE = "'Caprasimo', Georgia, serif";
export function tex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); draw(g, w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t;
}
const spots = (g, n, a, seed, w = 256, h = 256) => { const R = rand(seed); for (let i = 0; i < n; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '70,44,20' : '255,248,230'},${a * R()})`; g.beginPath(); g.ellipse(R() * w, R() * h, 1 + R() * 9, 0.6 + R() * 1.6, R() * 3, 0, 7); g.fill(); } };
function star(g, x, y, r, k = 0.48, n = 5) { g.beginPath(); for (let i = 0; i < n * 2; i++) { const a = -Math.PI / 2 + i * Math.PI / n, q = i % 2 ? r * k : r; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); }
function round(g, x, y, w, h, r) { g.beginPath(); g.roundRect(x, y, w, h, r); }

/** a parcel's face: paper, the striped edge of air mail, the label and its sign */
function parcel(o) {
  return tex(256, 256, g => {
    g.fillStyle = o.paper || '#d9a566'; g.fillRect(0, 0, 256, 256); spots(g, 260, 0.13, 3); const m = 16, b = 27;
    g.save(); round(g, m, m, 256 - 2 * m, 256 - 2 * m, 20); g.clip(); g.fillStyle = '#fbf6ea'; g.fillRect(0, 0, 256, 256);
    const cs = ['#cf3f36', '#fbf6ea', '#2b5d9f', '#fbf6ea']; for (let i = -14; i < 40; i++) { g.fillStyle = cs[((i % 4) + 4) % 4]; g.beginPath(); g.moveTo(i * 17, 0); g.lineTo(i * 17 + 17, 0); g.lineTo(i * 17 + 17 - 200, 256); g.lineTo(i * 17 - 200, 256); g.fill(); } g.restore();
    round(g, m + b, m + b, 256 - 2 * (m + b), 256 - 2 * (m + b), 11); const q = g.createLinearGradient(0, 40, 0, 216); q.addColorStop(0, o.a); q.addColorStop(1, o.b || o.a); g.fillStyle = q; g.fill(); g.lineWidth = 3; g.strokeStyle = 'rgba(40,24,8,.28)'; g.stroke();
    o.sign(g); spots(g, 60, 0.07, 9); g.lineWidth = 5; g.strokeStyle = 'rgba(80,46,14,.34)'; round(g, 4, 4, 248, 248, 24); g.stroke();
  });
}
const word = (s, size, c, dy = 0, sh = 'rgba(255,255,255,.5)') => g => { g.font = `${size}px ${FACE}`; g.textAlign = 'center'; g.textBaseline = 'middle'; const m = g.measureText(s), y = 128 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2 + dy; g.textBaseline = 'alphabetic'; g.fillStyle = sh; g.fillText(s, 128, y + 4); g.fillStyle = c; g.fillText(s, 128, y); };
const framed = (inner, o = {}) => tex(256, 256, g => { // the palace's: a gilt frame round a dark picture
  const q = g.createLinearGradient(0, 0, 256, 256); q.addColorStop(0, o.f || '#f0cf83'); q.addColorStop(0.5, o.f2 || '#b98436'); q.addColorStop(1, o.f || '#e9c273'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); g.strokeStyle = 'rgba(60,34,8,.55)'; g.lineWidth = 4; round(g, 14, 14, 228, 228, 8); g.stroke(); g.strokeStyle = 'rgba(255,240,200,.6)'; g.lineWidth = 3; round(g, 20, 20, 216, 216, 7); g.stroke();
  for (const [x, y] of [[0, 0], [256, 0], [0, 256], [256, 256]]) { g.fillStyle = 'rgba(110,66,16,.5)'; g.beginPath(); g.arc(x, y, 34, 0, 7); g.fill(); }
  round(g, 38, 38, 180, 180, 5); g.fillStyle = o.in || '#23335a'; g.fill(); g.strokeStyle = 'rgba(30,16,2,.6)'; g.lineWidth = 6; g.stroke(); inner(g); spots(g, 40, 0.08, 5); });
const coinSign = g => { g.fillStyle = '#b8741a'; g.beginPath(); g.ellipse(128, 132, 44, 60, 0, 0, 7); g.fill(); const q = g.createLinearGradient(90, 70, 160, 190); q.addColorStop(0, '#ffe58a'); q.addColorStop(1, '#eda62c'); g.fillStyle = q; g.beginPath(); g.ellipse(128, 126, 42, 58, 0, 0, 7); g.fill(); g.strokeStyle = '#c98620'; g.lineWidth = 6; g.beginPath(); g.ellipse(128, 126, 30, 45, 0, 0, 7); g.stroke(); g.fillStyle = '#b8741a'; round(g, 120, 98, 16, 56, 8); g.fill(); };
const noteSign = c => g => { g.fillStyle = c; g.strokeStyle = c; g.lineWidth = 13; g.lineCap = 'round'; for (const x of [98, 158]) { g.beginPath(); g.ellipse(x - 12, 166 - (x > 100 ? 12 : 0), 22, 16, -0.35, 0, 7); g.fill(); } g.beginPath(); g.moveTo(103, 164); g.lineTo(103, 88); g.moveTo(163, 152); g.lineTo(163, 76); g.stroke(); g.beginPath(); g.moveTo(97, 82); g.lineTo(169, 68); g.lineTo(169, 94); g.lineTo(97, 108); g.fill(); };
const starSign = c => g => { star(g, 128, 134, 66); g.fillStyle = c; g.fill(); g.lineWidth = 6; g.lineJoin = 'round'; g.strokeStyle = 'rgba(255,255,255,.45)'; g.stroke(); };

let SET = null;
/** shapes and stuffs, made once for the whole game */
export function blockSet() {
  if (SET) return SET; const box = rbox(0.96, 0.96, 0.96, 0.1, 2), S = {}, P = (o) => paint({ vc: false, map: parcel(o), noise: [0.3, 0.05], rim: 0.3, key: 'parcel' }), F = (i, o) => paint({ vc: false, map: framed(i, o), gloss: 0.42, metal: 0.25, env: 0.7, noise: [0.3, 0.05], key: 'framed' }), ink = '#23335a';
  S.q = { g: box, m: P({ a: '#fff2cf', b: '#ffdc93', sign: word('?', 168, ink) }) }; S.C = { g: box, m: P({ a: '#fff4d8', b: '#f7dfae', sign: coinSign }) }; S.U = { g: box, m: P({ a: '#d8f0bf', b: '#a6d584', sign: word('UP', 94, '#1f5a36') }) };
  S['*'] = { g: box, m: P({ a: '#35518f', b: '#22366b', sign: starSign('#ffd355') }) }; S.L = { g: box, m: P({ a: '#e6f6c6', b: '#bfe28d', sign: word('L', 158, '#2f7a3d') }) }; S.S = { g: box, m: P({ a: '#d5f1fb', b: '#9fd8ef', sign: word('S', 158, '#1f5f93') }) };
  S['!'] = { g: box, m: P({ a: '#ffd98a', b: '#ff9f4c', sign: word('!', 178, '#a32d1c') }) };
  { const p = new Pile(); p.add(rbox(0.96, 0.5, 0.96, 0.09, 2), '#8a5a3a', '#b98454'); place(p.l[0], 0, -0.23, 0); S.PB = { g: p.geo(), m: paint({ noise: [0.3, 0.2], key: 'wood' }) }; S.P = { g: box, m: P({ a: '#fff2cf', b: '#f4dcae', sign: g => { g.fillStyle = '#8c2a22'; round(g, 62, 158, 132, 30, 8); g.fill(); const q = g.createRadialGradient(110, 100, 8, 128, 130, 80); q.addColorStop(0, '#ff8d77'); q.addColorStop(1, '#cf3f36'); g.fillStyle = q; g.beginPath(); g.moveTo(74, 160); g.bezierCurveTo(74, 60, 182, 60, 182, 160); g.closePath(); g.fill(); word('P', 88, '#fff6e2', 4, 'rgba(90,10,10,.45)')(g); } }) }; }
  S.used = { g: rbox(0.94, 0.94, 0.94, 0.07, 2), m: paint({ vc: false, noise: [0.3, 0.08], key: 'parcel', map: tex(256, 256, g => { g.fillStyle = '#b08a5f'; g.fillRect(0, 0, 256, 256); spots(g, 320, 0.16, 4); g.fillStyle = 'rgba(228,205,160,.55)'; g.fillRect(104, 0, 48, 256); g.strokeStyle = 'rgba(70,40,14,.4)'; g.lineWidth = 4; g.strokeRect(6, 6, 244, 244); g.beginPath(); g.moveTo(128, 0); g.lineTo(128, 256); g.stroke(); g.save(); g.translate(128, 128); g.rotate(-0.3); g.strokeStyle = 'rgba(60,46,70,.42)'; g.lineWidth = 6; g.beginPath(); g.arc(0, 0, 56, 0, 7); g.stroke(); g.beginPath(); g.arc(0, 0, 42, 0, 7); g.stroke(); for (let i = -1; i < 2; i++) { g.beginPath(); g.moveTo(-104, i * 16); g.quadraticCurveTo(-78, i * 16 - 9, -58, i * 16); g.stroke(); } g.restore(); }) }) };
  { const p = new Pile(), c = ['#c9694a', '#bd5b40', '#d27a55', '#b9583c']; [[-0.24, 0.24, 0.47], [0.24, 0.24, 0.47], [-0.36, -0.24, 0.235], [0, -0.24, 0.47], [0.36, -0.24, 0.235]].forEach(([x, y, w], i) => p.add(place(rbox(w - 0.02, 0.45, 0.93, 0.05, 1), x, y, 0), c[i % 4], ['#dd8a62', '#d07a55'][i % 2])); p.add(rbox(0.92, 0.92, 0.86, 0.02, 1), '#e4cfa9'); S.brick = { g: p.geo(), m: paint({ noise: [0.6, 0.35], key: 'brick' }) }; }
  { const p = new Pile(); const g = rbox(0.985, 0.985, 0.985, 0.085, 3); p.add(g, '#8f8a86', '#c9c3b6'); for (const [x, y] of [[-0.1, 0.04], [0.1, 0.1]]) p.add(place(rbox(0.045, 0.2, 0.03, 0.012, 1), x, y, 0.495, 0, 0, -0.6), '#6f6a68'); S.stone = { g: p.geo(), m: paint({ noise: [0.45, 0.5], key: 'stone' }) }; }
  { const p = new Pile(), a = '#a46f3e', b = '#d9a463', f = 0.15; p.add(rbox(0.86, 0.86, 0.86, 0.02, 1), '#8a5a30', '#b07a45'); for (const z of [-1, 1]) for (const s of [-1, 1]) { p.add(place(rbox(0.98, f, 0.1, 0.025, 1), 0, s * 0.415, z * 0.44), a, b); p.add(place(rbox(f, 0.7, 0.1, 0.025, 1), s * 0.415, 0, z * 0.44), a, b); } for (const s of [-1, 1]) for (const z of [-1, 1]) { p.add(place(rbox(0.1, f, 0.8, 0.025, 1), s * 0.44, z * 0.415, 0), a, b); p.add(place(rbox(0.98, 0.1, 0.24, 0.02, 1), 0, s * 0.44, z * 0.25), a, b); } for (const z of [-1, 1]) p.add(place(rbox(0.92, 0.14, 0.06, 0.02, 1), 0, 0, z * 0.45, 0, 0, z * 0.78), b, '#eab878'); S.crate = { g: p.geo(), m: paint({ noise: [0.5, 0.35], key: 'wood' }) }; }
  { const p = new Pile(); p.add(turnedSquare(0.47, 0.7), '#2b5d9f', '#3f7cc4'); p.add(place(rbox(0.99, 0.15, 0.99, 0.07, 2), 0, -0.41, 0), '#d8a44a', '#f0cb7a'); p.add(place(rbox(0.99, 0.2, 0.99, 0.09, 2), 0, 0.38, 0), '#fff6e6'); S.N = { g: p.geo(), m: paint({ noise: [0.3, 0.12], key: 'brick' }) }; S.Nf = { g: place(new THREE.PlaneGeometry(0.62, 0.62), 0, -0.02, 0.485), m: paint({ vc: false, alpha: true, noise: [1, 0], rim: 0, map: tex(256, 256, noteSign('#fff3d2')) }) }; }
  { const p = new Pile(); p.add(place(new THREE.CylinderGeometry(0.33, 0.33, 0.075, 28), 0, 0, 0, Math.PI / 2), '#ffcf4a'); p.add(place(new THREE.TorusGeometry(0.33, 0.052, 10, 30), 0, 0, 0), '#ffb62e'); for (const s of [-1, 1]) p.add(place(rbox(0.09, 0.34, 0.05, 0.022, 1), 0, 0, s * 0.045), '#ffe9a0'); const g = p.geo(); g.scale(0.92, 1.1, 1); S.coin = { g, m: paint({ gloss: 0.24, metal: 0.55, env: 1.5, glow: '#7a4600', power: 0.55, noise: [1, 0], rim: 0.8 }) }; }
  { const p = new Pile(); for (const [x, z, h] of [[-0.27, 0.12, 0.72], [0.02, -0.12, 0.8], [0.3, 0.14, 0.7], [-0.1, 0.34, 0.6], [0.16, -0.36, 0.64]]) p.add(place(new THREE.ConeGeometry(0.15, h, 9), x, h / 2 - 0.02, z), '#6d7480', '#eef3f7'); p.add(place(rbox(0.98, 0.12, 0.98, 0.04, 1), 0, 0.02, 0), '#4b505a'); const g = p.geo(); g.translate(0, -0.5, 0); S.spike = { g, m: paint({ gloss: 0.35, metal: 0.6, noise: [0.5, 0.2] }) }; const d = g.clone(); d.rotateX(Math.PI); S.spiked = { g: d, m: S.spike.m }; }
  // the palace
  { const p = new Pile(), lead = '#3b4358'; for (const s of [-1, 1]) { p.add(place(rbox(0.98, 0.1, 0.98, 0.03, 1), 0, s * 0.44, 0), '#d8c9a4', '#f1e6c6'); p.add(place(rbox(0.1, 0.98, 0.98, 0.03, 1), s * 0.44, 0, 0), '#d8c9a4', '#f1e6c6'); } p.add(place(rbox(0.06, 0.84, 0.9, 0.02, 1), 0, 0, 0), lead); p.add(place(rbox(0.84, 0.06, 0.9, 0.02, 1), 0, 0, 0), lead); S.pane = { g: p.geo(), m: paint({ noise: [0.4, 0.2], key: 'brick' }) }; const q = new Pile(); [['#6fb6c9', -0.2, 0.2], ['#e6b45c', 0.2, 0.2], ['#c96f63', -0.2, -0.2], ['#7fae78', 0.2, -0.2]].forEach(([c, x, y]) => q.add(place(rbox(0.36, 0.36, 0.72, 0.03, 1), x, y, 0), c)); S.paneg = { g: q.geo(), m: paint({ gloss: 0.12, env: 1.6, noise: [0.7, 0.2], glow: '#1c2a30', power: 0.8, rim: 0.6 }) }; }
  S.qp = { g: box, m: F(word('?', 142, '#ffe6a6', 0, 'rgba(0,0,0,.5)')) }; S.Cp = { g: box, m: F(coinSign) }; S.Up = { g: box, m: F(word('UP', 84, '#bdf09a', 0, 'rgba(0,0,0,.5)'), { in: '#1f4a34' }) }; S['*p'] = { g: box, m: F(g => { star(g, 128, 128, 74, 0.36, 4); g.fillStyle = '#fff1b8'; g.fill(); }, { in: '#3a2a66' }) }; S.Lp = { g: box, m: F(word('L', 140, '#d9f59b', 0, 'rgba(0,0,0,.5)'), { in: '#24523a' }) }; S.Sp = { g: box, m: F(word('S', 140, '#bdebff', 0, 'rgba(0,0,0,.5)'), { in: '#1f4a73' }) }; S.Pp = { g: box, m: F(word('P', 140, '#ffd2c2', 0, 'rgba(0,0,0,.5)'), { in: '#8c2a22' }) };
  S.usedp = { g: rbox(0.94, 0.94, 0.94, 0.05, 2), m: paint({ vc: false, noise: [0.3, 0.1], key: 'parcel', map: framed(() => {}, { in: '#6b6357', f: '#a08c66', f2: '#7d6a48' }) }) };
  S['!p'] = { g: box, m: paint({ vc: false, noise: [0.3, 0.1], key: 'parcel', map: tex(256, 256, g => { const q = g.createLinearGradient(0, 0, 0, 256); q.addColorStop(0, '#efe6d2'); q.addColorStop(1, '#cbbd9d'); g.fillStyle = q; g.fillRect(0, 0, 256, 256); spots(g, 160, 0.1, 6); g.fillStyle = 'rgba(120,92,52,.35)'; g.fillRect(0, 28, 256, 10); g.fillRect(0, 218, 256, 10); g.strokeStyle = '#5b4730'; g.lineWidth = 9; g.lineJoin = 'round'; g.beginPath(); [[140, 40], [112, 78], [142, 104], [104, 142], [138, 168], [118, 216]].forEach(p => g.lineTo(...p)); g.stroke(); g.lineWidth = 5; g.beginPath(); g.moveTo(142, 104); g.lineTo(196, 88); g.moveTo(104, 142); g.lineTo(52, 160); g.stroke(); }) }) };
  { const p = new Pile(); p.add(place(rbox(1, 0.13, 0.98, 0.045, 2), 0, 0.435, 0), '#c98e3a', '#ffe09a'); p.add(place(rbox(1, 0.13, 0.98, 0.045, 2), 0, -0.435, 0), '#c98e3a', '#ffe09a'); for (const z of [-0.36, 0.36]) for (const x of [-0.22, 0.22]) for (const s of [-1, 1]) p.add(place(rbox(0.075, 0.82, 0.07, 0.025, 1), x, 0, z + s * 0.035, 0, 0, s * 0.52), '#5b6b86', '#a9bad2'); S.spring = { g: p.geo(), m: paint({ gloss: 0.36, metal: 0.5, noise: [0.6, 0.2] }) }; }
  { const p = new Pile(); p.add(rbox(0.985, 0.985, 0.985, 0.06, 2), '#b9c4cc', '#f0f3ee'); p.add(place(rbox(1.16, 0.045, 0.02, 0.008, 1), 0, 0, 0.492, 0, 0, -0.78), '#8b98a5'); S.marble = { g: p.geo(), m: paint({ gloss: 0.34, env: 0.6, noise: [0.12, 0.35] }) }; }
  { const p = new Pile(); for (const s of [-1, 1]) p.add(place(new THREE.CapsuleGeometry(0.06, 1.0, 3, 8), s * 0.36, 0, 0), '#9a6a3a', '#c99a5e'); for (const y of [-0.25, 0.25]) p.add(place(new THREE.CapsuleGeometry(0.05, 0.66, 3, 8), 0, y, 0.02, 0, 0, Math.PI / 2), '#b9854c', '#e0b276'); S.rung = { g: p.geo(), m: paint({ noise: [0.5, 0.3], key: 'wood' }) }; }
  { const p = new Pile(); p.add(rbox(0.98, 0.98, 0.98, 0.12, 2), '#4b5a6e', '#8495a8'); for (const s of [-1, 1]) { p.add(place(new THREE.TorusGeometry(0.3, 0.085, 10, 24), s * 0.49, 0, 0, 0, Math.PI / 2), '#c98e3a', '#ffdf92'); p.add(place(new THREE.CircleGeometry(0.28, 20), s * 0.53, 0, 0, 0, s * Math.PI / 2), '#10131c'); } p.add(place(rbox(0.62, 0.62, 0.06, 0.05, 1), 0, 0, 0.48), '#c98e3a', '#ffdf92'); p.add(place(rbox(0.5, 0.5, 0.05, 0.03, 1), 0, 0, 0.5), '#1b2130'); p.add(place(rbox(0.07, 0.5, 0.06, 0.02, 1), 0, 0, 0.515), '#c98e3a', '#ffdf92'); p.add(place(rbox(0.5, 0.07, 0.06, 0.02, 1), 0, 0, 0.515), '#c98e3a', '#ffdf92'); S.gun = { g: p.geo(), m: paint({ gloss: 0.45, metal: 0.35, noise: [0.5, 0.25] }) }; }
  return SET = S;
}
function turnedSquare(w, h) { const g = rbox(w * 2 - 0.08, h, w * 2 - 0.08, 0.08, 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = 1 + 0.07 * (1 - Math.pow(p.getY(i) / (h / 2), 2)); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); } g.computeVertexNormals(); return g; }

const SIGN = { coin: 'q', power: 'q', coins: 'C', up: 'U', star: '*', leaf: 'L', shield: 'S' }, CAP = 260;
/** Draws whatever the grid holds near the camera, afresh each frame: what the level says is what is seen. */
export class Blocks {
  constructor(L, inside) {
    this.L = L; this.inside = inside; this.g = new THREE.Group(); this.m = {}; this.hop = []; this.seen = new Map(); const S = blockSet();
    for (const k of Object.keys(S)) { const im = new THREE.InstancedMesh(S[k].g, S[k].m, k === 'coin' ? 420 : CAP); im.count = 0; im.castShadow = k !== 'Nf'; im.receiveShadow = true; im.frustumCulled = false; im.visible = false; im.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.m[k] = im; this.g.add(im); }
    this.o = new THREE.Object3D(); this.sign = new Map(L.content);
  }
  put(k, x, y, sx = 1, sy = 1, rz = 0, ry = 0, z = 0) { const im = this.m[k]; if (im.count >= im.instanceMatrix.count) return; const o = this.o; o.position.set(x, y, z); o.rotation.set(0, ry, rz); o.scale.set(sx, sy, sx); o.updateMatrix(); im.setMatrixAt(im.count++, o.matrix); }
  bump(x, y, c) { this.hop.push({ x, y, t: 0, c }); }
  shake(x, y) { this.hop.push({ x, y, t: 0, c: -1 }); }
  update(w, x0, x1, t, dt) {
    for (const k in this.m) this.m[k].count = 0; const L = this.L; for (const h of this.hop) h.t += dt; this.hop = this.hop.filter(h => h.t < (h.c === -1 ? 0.7 : 0.3));
    const a = Math.max(0, Math.floor(x0)), b = Math.min(L.w - 1, Math.ceil(x1)), spin = t * 2.6;
    for (let x = a; x <= b; x++) { const pal = this.inside(x); for (let y = -BELOW; y < L.top; y++) {
      const c = w.tiles[(y + BELOW) * L.w + x]; if (!c || c === T.GROUND || c === T.PIPE || c === T.SEMI) continue; let X = x + 0.5, Y = y + 0.5, sx = 1, sy = 1, rz = 0;
      if (c === T.COIN) { this.put('coin', X, Y + Math.sin(t * 2.2 + x * 0.6) * 0.05, 1, 1, 0, spin + x * 0.32); continue; }
      for (const h of this.hop) if (h.x === x && h.y === y) { if (h.c === -1) { X += Math.sin(h.t * 74) * 0.035; rz = Math.sin(h.t * 61) * 0.03; Y -= Math.min(0.05, h.t * 0.2); } else if (h.c === T.BOUNCE) { const u = h.t / 0.3; sy = 1 - Math.sin(u * Math.PI) * 0.34; Y -= (1 - sy) * 0.5; sx = 1 + (1 - sy) * 0.3; } else { const u = h.t / 0.3; Y += Math.sin(u * Math.PI) * 0.34; sx = 1 + Math.sin(u * Math.PI) * 0.09; sy = 1 - Math.sin(u * 2 * Math.PI) * 0.07; } }
      const what = w.content.get((y + BELOW) * L.w + x);
      switch (c) {
        case T.BRICK: if (pal) { this.put('pane', X, Y, sx, sy, rz); this.put('paneg', X, Y, sx, sy, rz); } else this.put('brick', X, Y, sx, sy, rz); break;
        case T.PRIZE: this.put((SIGN[what] || 'q') + (pal ? 'p' : ''), X, Y, sx, sy, rz); break;
        case T.USED: this.put(pal ? 'usedp' : 'used', X, Y, sx, sy, rz); break;
        case T.BUTTON: this.put(pal ? 'Pp' : 'P', X, Y, sx, sy, rz); break;
        case T.FRAGILE: this.put(pal ? '!p' : '!', X, Y, sx, sy, rz); break;
        case T.BOUNCE: if (pal) this.put('spring', X, Y, sx, sy, rz); else { this.put('N', X, Y, sx, sy, rz); this.put('Nf', X, Y, sx, sy, rz); } break;
        case T.CRATE: this.put('crate', X, Y, sx, sy, rz); break;
        case T.STONE: if (L.box && x === L.box.x && y === L.box.y) break; this.put(pal ? 'marble' : 'stone', X, Y); break;
        case T.GUN: this.put('gun', X, Y, sx, sy, rz); break;
        case T.SPIKE: this.put('spike', X, Y); break; case T.SPIKE_DOWN: this.put('spiked', X, Y); break;
        case T.LADDER: this.put('rung', X, Y, 1, 1, 0, 0, -0.1); break;
      }
    } }
    for (const k in this.m) { const im = this.m[k]; im.visible = im.count > 0; if (im.count) im.instanceMatrix.needsUpdate = true; }
  }
}

/* ── pipes: brass tubes of the old pneumatic post ── */
export function pipeMesh(p, mats) {
  const g = new Pile(), len = p.dir === 'u' ? p.y - p.base : p.dir === 'd' ? p.base - p.y : p.len, B = Math.max(0.2, len - 0.8), en = ['#2b5d9f', '#b8433a', '#2f7a5a', '#6b4a8f'][p.col % 4];
  g.add(turned([[0.80, 0], [0.80, B]], 28, false), '#8f5a2a', '#d99a55'); for (let y = 0.5; y < B - 0.3; y += 2) g.add(place(new THREE.TorusGeometry(0.815, 0.045, 8, 28), 0, y, 0, Math.PI / 2), '#f0c27a');
  g.add(place(turned([[0.80, 0], [0.95, 0.06], [0.985, 0.2], [0.985, 0.58], [0.95, 0.74], [0.86, 0.8], [0.7, 0.8], [0.66, 0.72]], 32), 0, len - 0.8, 0), '#b97a3c', '#ffd793'); g.add(place(turned([[0.99, 0], [1.0, 0.02], [1.0, 0.2], [0.99, 0.22]], 32, false), 0, len - 0.56, 0), en); for (let i = 0; i < 10; i++) { const a = i / 10 * 6.283; g.add(place(ball(0.042, 7, 5), Math.cos(a) * 1.0, len - 0.45, Math.sin(a) * 1.0), '#ffe3a8'); }
  const m = g.build(mats.brass), hole = new THREE.Mesh(new THREE.CircleGeometry(0.7, 28), new THREE.MeshBasicMaterial({ color: '#07060c' })); hole.rotation.x = -Math.PI / 2; hole.position.y = len - 0.09; const G = new THREE.Group(); G.add(m);
  if (p.shut) { const q = new Pile(); q.add(place(turned([[0, 0.12], [0.4, 0.1], [0.68, 0], [0.7, -0.06]], 28), 0, len - 0.02, 0), '#7c8694', '#c9d3dd'); q.add(place(rbox(0.8, 0.09, 0.2, 0.04, 1), 0, len + 0.1, 0), '#39414d'); G.add(q.build(mats.steel)); const f = new Pile(); f.add(place(rbox(0.6, 0.13, 0.05, 0.03, 1), 0, len - 0.45, 1.0), '#fff1cf'); G.add(f.build(mats.steel)); } else G.add(hole);
  if (p.dir === 'u') G.position.set(p.x + 1, p.base, -0.02); else if (p.dir === 'd') { G.rotation.z = Math.PI; G.position.set(p.x + 1, p.base, -0.02); } else if (p.dir === 'l') { G.rotation.z = Math.PI / 2; G.position.set(p.x + p.len, p.y + 1, -0.02); } else { G.rotation.z = -Math.PI / 2; G.position.set(p.x, p.y + 1, -0.02); } G.scale.setScalar(1); return G;
}

/* ── the numbered box a level ends with ── */
export function postBox(n, mats) {
  const G = new THREE.Group(), p = new Pile(); p.add(rbox(1.06, 1.1, 0.96, 0.16, 3), '#1f4a86', '#3a78c4'); p.add(place(rbox(1.16, 0.2, 1.04, 0.09, 2), 0, 0.5, 0), '#c98e3a', '#ffdf92'); p.add(place(rbox(0.8, 0.1, 0.06, 0.03, 1), 0, 0.27, 0.49), '#0c1424'); p.add(place(rbox(0.88, 0.045, 0.09, 0.02, 1), 0, 0.345, 0.5), '#ffdf92'); G.add(p.build(mats.enamel));
  const f = new THREE.Mesh(new THREE.PlaneGeometry(0.76, 0.58), paint({ vc: false, noise: [1, 0], rim: 0, map: tex(256, 196, g => { g.fillStyle = '#fff4d8'; round(g, 4, 4, 248, 188, 22); g.fill(); g.lineWidth = 9; g.strokeStyle = '#c98e3a'; round(g, 9, 9, 238, 178, 18); g.stroke(); g.font = `138px ${FACE}`; g.textAlign = 'center'; g.fillStyle = '#23335a'; g.textBaseline = 'alphabetic'; const m = g.measureText(String(n)); g.fillText(String(n), 128, 98 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2); }), alpha: true })); f.position.set(0, -0.13, 0.486); G.add(f); return G;
}
/** a post with a bell half way: its pennant goes up when it is passed */
export function checkPost(mats) {
  const G = new THREE.Group(), p = new Pile(); p.add(turned([[0.2, 0], [0.17, 0.12], [0.075, 0.2], [0.065, 2.3], [0.1, 2.36], [0.0, 2.52]], 14), '#6e4a2c', '#c99a5e'); G.add(p.build(mats.wood)); const b = new Pile(); b.add(turned([[0.0, 0.3], [0.09, 0.27], [0.14, 0.12], [0.2, 0.0], [0.17, -0.01]], 18), '#c98e3a', '#ffe09a'); b.add(place(ball(0.05, 8, 6), 0, -0.03, 0), '#8f5a2a'); const bell = b.build(mats.brass); const arm = new Pile(); arm.add(tube([[0, 2.2, 0, 0.03], [0.2, 2.3, 0, 0.028], [0.36, 2.18, 0, 0.026]], 7, 8), '#6e4a2c', '#a87a48'); G.add(arm.build(mats.wood)); const hang = new THREE.Group(); hang.position.set(0.36, 2.18, 0); bell.position.y = -0.32; hang.add(bell); G.add(hang);
  const fl = new THREE.PlaneGeometry(0.95, 0.5, 10, 1); fl.translate(-0.475, 0, 0); const flag = new THREE.Mesh(fl, paint({ vc: false, side: THREE.DoubleSide, noise: [1, 0], rim: 0.1, map: airmail(256, 128), vert: 'transformed.z += sin(uT*6. + position.x*6.)*.07*min(1., -position.x*2.); transformed.y *= 1. + position.x*.55;' })); flag.castShadow = true; flag.position.set(-0.06, 0.7, 0); G.add(flag); G.userData = { hang, flag, on: 0 }; return G;
}
export function airmail(w = 256, h = 64) { return tex(w, h, g => { const c = ['#cf3f36', '#fbf6ea', '#2b5d9f', '#fbf6ea'], s = h / 2.6; for (let i = -6; i < w / s + 8; i++) { g.fillStyle = c[((i % 4) + 4) % 4]; g.beginPath(); g.moveTo(i * s, 0); g.lineTo(i * s + s, 0); g.lineTo(i * s + s - h * 0.6, h); g.lineTo(i * s - h * 0.6, h); g.fill(); } }); }

/* ── platforms ── */
export function platMesh(p, mats, pal) {
  const G = new THREE.Group(), q = new Pile(), w = p.w;
  if (p.k === 'hover') { q.add(place(rbox(w, 0.2, 1.5, 0.07, 2), 0, -0.1, 0), '#b9814a', '#edc489'); q.add(place(rbox(w + 0.06, 0.07, 1.56, 0.03, 1), 0, -0.03, 0), '#2b5d9f', '#4a86cc'); const s = new THREE.Shape(); s.moveTo(-w * 0.44, 0); s.lineTo(w * 0.44, 0); s.lineTo(0, -0.8); s.closePath(); const e = new THREE.ExtrudeGeometry(s, { depth: 0.5, bevelEnabled: true, bevelSize: 0.04, bevelThickness: 0.04, bevelSegments: 2 }); q.add(place(e, 0, -0.2, -0.25), '#c98e3a', '#f7d28a'); G.add(q.build(mats.wood)); const f = new Pile(); f.add(place(new THREE.TorusGeometry(0.24, 0.05, 8, 24), 0, 0, 0), '#5a3a1c'); for (let i = 0; i < 3; i++) f.add(place(egg(0.05, 0.17, 0.03, 8, 6), Math.sin(i * 2.094) * 0.1, Math.cos(i * 2.094) * 0.1, 0, 0, 0, -i * 2.094), '#fff1cf'); const fan = f.build(mats.wood); fan.position.set(0, -0.42, 0.32); G.add(fan); G.userData.fan = fan; }
  else if (p.k === 'up' || p.k === 'down') { const s = new THREE.Shape(), d = p.k === 'up' ? 1 : -1; if (d > 0) { s.moveTo(-0.47, -0.94); s.lineTo(0.47, -0.94); s.lineTo(0.47, -0.2); s.lineTo(0, 0); s.lineTo(-0.47, -0.2); } else { s.moveTo(-0.47, 0); s.lineTo(0.47, 0); s.lineTo(0.47, -0.66); s.lineTo(0, -0.96); s.lineTo(-0.47, -0.66); } s.closePath(); q.add(place(new THREE.ExtrudeGeometry(s, { depth: 0.8, bevelEnabled: true, bevelSize: 0.03, bevelThickness: 0.05, bevelSegments: 2 }), 0, 0, -0.4), d > 0 ? '#5c9a7a' : '#9a5c62', d > 0 ? '#b9ecc9' : '#f0bfae'); const a = new THREE.Shape(); a.moveTo(-0.2, 0); a.lineTo(0, d * 0.28); a.lineTo(0.2, 0); a.lineTo(0.08, 0); a.lineTo(0.08, -d * 0.24); a.lineTo(-0.08, -d * 0.24); a.lineTo(-0.08, 0); q.add(place(new THREE.ExtrudeGeometry(a, { depth: 0.04, bevelEnabled: false }), 0, -0.5, 0.44), '#fffbe8'); G.add(q.build(mats.enamel)); }
  else if (p.k === 'fall') { const S = blockSet(), k = pal ? '!p' : '!', m = new THREE.Mesh(S[k].g, S[k].m); m.castShadow = true; m.position.y = -0.5; G.add(m); }
  else { const a = pal ? ['#c2b48f', '#f4ead0'] : ['#a46f3e', '#e2b173'], b = pal ? ['#8e7a4e', '#e6c67e'] : ['#6e4a2c', '#a87a48']; for (let i = 0; i < w; i++) q.add(place(rbox(0.985, 0.3, 1.5, 0.06, 2), i - w / 2 + 0.5, -0.16, 0), a[0], a[1]); q.add(place(rbox(w + 0.08, 0.13, 1.6, 0.05, 1), 0, -0.36, 0), b[0], b[1]); for (const s of [-1, 1]) q.add(place(rbox(0.1, 0.42, 1.62, 0.04, 1), s * (w / 2), -0.2, 0), '#c98e3a', '#ffe09a'); if (p.spike) for (let i = 0; i < w * 2; i++) for (const z of [-0.4, 0.05, 0.5]) q.add(place(new THREE.ConeGeometry(0.15, 0.62, 8), i * 0.5 - w / 2 + 0.25, p.spike === 'u' ? 0.3 : -0.72, z, p.spike === 'u' ? 0 : Math.PI), '#6d7480', '#eef3f7'); G.add(q.build(p.spike ? mats.steel : mats.wood)); }
  return G;
}
export function blockMats() { return { wood: paint({ noise: [0.5, 0.32], key: 'wood' }), brass: paint({ gloss: 0.33, metal: 0.62, env: 1.25, noise: [0.4, 0.22], rim: 0.4 }), steel: paint({ gloss: 0.38, metal: 0.55, noise: [0.5, 0.2] }), enamel: paint({ gloss: 0.28, metal: 0.05, env: 0.8, noise: [0.4, 0.1] }), rope: paint({ noise: [2, 0.4], rim: 0 }) }; }
export { T, V3, tint, lerp, ENV };
