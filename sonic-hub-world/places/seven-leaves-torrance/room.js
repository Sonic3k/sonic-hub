/* The café's back room, built: its shell (plan.js), what hangs on its walls and from its ceiling, one function per kind of thing (KINDS), the rows of things.js by
   date, and its light by the picture it was taken from (LIGHT, MOODS). */
import * as THREE from 'three';
import { M, canvasTex, plateTex, rng } from '../../engine/tex.js';
import { part } from '../../engine/kit.js';
import * as P from './plan.js';
import { THINGS, MOODS, there } from './things.js';

const { W, H, L, T, GRID, SHELF, DOOR, PRINTS, BOARDS, LAMPS, SHADE, ROUNDS, SQUARES, RAILS } = P, nc = { cast: false }, std = o => new THREE.MeshStandardMaterial(o), black = () => M.plain('#19191a', 0.6), CHAIR_H = 0.47;
const mix = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t), css = (c, a = 1) => `rgba(${c.map(Math.round)},${a})`;
/** cloudy noise, about 0…1: a grid of chances smoothed and laid over itself finer and finer (x, y in metres times a frequency) */
const cloud = (seed, oct = 5) => { const G = rng(seed), N = 64, v = Float32Array.from({ length: N * N }, () => G()), at = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = x - i, w = y - j, a = u * u * (3 - 2 * u), b = w * w * (3 - 2 * w), q = (p, r) => v[((r % N + N) % N) * N + (p % N + N) % N]; return (q(i, j) * (1 - a) + q(i + 1, j) * a) * (1 - b) + (q(i, j + 1) * (1 - a) + q(i + 1, j + 1) * a) * b; }; return (x, y) => { let s = 0, k = 0.5, t = 0; for (let o = 0; o < oct; o++) { s += k * at(x + o * 17.3, y + o * 9.1); t += k; k *= 0.56; x *= 2.07; y *= 2.07; } return s / t; }; };
const step = (a, b, x) => { const t = Math.max(0, Math.min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

/* ── surfaces ── */
/** thin bricks, 0.19 m by a course of 0.067 m, no two of one tone, in wide grey joints; the same drawing gives the relief */
const BRICK = { w: 1.52, h: 0.804 };
const brickTex = bump => canvasTex(1024, 540, (g, w, h) => {
  const G = rng(31), cw = w / 8, ch = h / 12; g.fillStyle = bump ? '#3c3c3c' : '#7f8896'; g.fillRect(0, 0, w, h); if (!bump) for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${G() < 0.5 ? '60,62,66' : '190,192,194'},0.18)`; g.fillRect(G() * w, G() * h, 3, 2); }
  const C = [[208, 176, 124], [198, 166, 116], [216, 186, 136], [178, 156, 122], [148, 138, 126], [170, 148, 112], [128, 123, 120]];
  for (let j = 0; j < 12; j++) for (let i = 0; i < 8; i++) {
    const x = (i + (j % 2) / 2) * cw + 5 + G() * 3, y = j * ch + 4 + G() * 1.6, bw = cw - 11 - G() * 5, bh = ch - 9 - G() * 2.4, c = C[Math.floor(G() ** 1.25 * 7)], k = 0.9 + G() * 0.18, r = () => (G() - 0.5) * 3.4;
    for (const dx of x + bw > w ? [0, -w] : [0]) { g.beginPath(); g.moveTo(x + dx + 3, y + 1); g.lineTo(x + dx + bw * 0.4, y + 1.2); g.lineTo(x + dx + bw - 3, y + 0.8); g.lineTo(x + dx + bw, y + 4); g.lineTo(x + dx + bw - 0.8, y + bh - 3); g.lineTo(x + dx + bw - 5, y + bh); g.lineTo(x + dx + bw * 0.5, y + bh - 0.8); g.lineTo(x + dx + 4, y + bh); g.lineTo(x + dx, y + bh - 4); g.closePath(); g.fillStyle = bump ? '#c8c8c8' : css(c.map(v => v * k)); g.fill(); }
    g.strokeStyle = bump ? 'rgba(90,90,90,0.6)' : 'rgba(58,46,34,0.38)'; g.lineWidth = 1.6; g.beginPath(); g.moveTo(x + 2, y + bh - 1); g.lineTo(x + bw - 3, y + bh - 1); g.lineTo(x + bw - 1, y + 4); g.stroke(); for (let q = 0; q < 34; q++) { const px = x + 4 + G() * (bw - 10), py = y + 3 + G() * (bh - 6); g.fillStyle = bump ? `rgba(${G() < 0.5 ? '90,90,90' : '235,235,235'},0.4)` : `rgba(${G() < 0.55 ? '70,58,44' : '228,204,160'},${0.1 + G() * 0.16})`; g.fillRect(px % w, py, 2 + G() * 11, 1 + G() * 4); } void r;
  }
});
/** the ceiling in one piece: grey-brown tiles of 2 by 4 feet pitted all over, the metal grid between them painted the same */
const ceilTex = () => canvasTex(1024, 1512, (g, w, h) => {
  const G = rng(7), px = w / W, pz = h / L; g.fillStyle = '#7b776d'; g.fillRect(0, 0, w, h);
  const xs = [], zs = []; for (let x = GRID.x - 4 * GRID.w; x < W; x += GRID.w) xs.push(x); for (let z = GRID.z - 2 * GRID.l; z < L; z += GRID.l) zs.push(z);
  for (const x of xs) for (const z of zs) { g.fillStyle = `rgba(${G() < 0.5 ? '0,0,0' : '255,250,235'},${G() * 0.045})`; g.fillRect(x * px, z * pz, GRID.w * px, GRID.l * pz); }
  for (let i = 0; i < 90000; i++) { g.fillStyle = `rgba(${G() < 0.7 ? '40,37,31' : '176,170,156'},${0.06 + G() * 0.16})`; g.fillRect(G() * w, G() * h, 0.7 + G() * 1.5, 0.7 + G() * 0.9); }
  g.fillStyle = '#848075'; for (const x of xs) g.fillRect(x * px - 2.4, 0, 4.8, h); for (const z of zs) g.fillRect(0, z * pz - 2.4, w, 4.8); g.fillStyle = 'rgba(20,18,14,0.55)'; for (const x of xs) g.fillRect(x * px + 2.4, 0, 1.3, h); for (const z of zs) g.fillRect(0, z * pz + 2.4, w, 1.3);
}, { repeat: false });
/** the bare concrete floor in one piece: dark, stained and scraped up to the seam, paler beyond it */
const floorTex = () => canvasTex(1024, 1512, (g, w, h) => {
  const im = g.createImageData(w, h), a = cloud(3), b = cloud(8), c = cloud(21, 4), G = rng(5);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const x = i / w * W, z = j / h * L, seam = P.FLOOR_SEAM + 0.10 * (a(x * 1.3, 4) - 0.5), t = step(seam - 0.015, seam + 0.015, z), n = a(x * 1.1, z * 1.1), m = b(x * 3.1 + n, z * 2.4), f = c(x * 11, z * 11), scr = c(x * 3 + 40, z * 26);
    const dark = step(0.44, 0.60, 0.62 * n + 0.38 * m), scab = step(0.60, 0.70, 0.5 * m + 0.5 * f), old = mix(mix([124, 116, 98], [70, 66, 57], dark), [44, 41, 36], scab * 0.65), pale = mix([160, 151, 131], [126, 118, 101], step(0.40, 0.66, 0.6 * n + 0.4 * f)), k = 0.86 + 0.22 * f + 0.08 * (scr - 0.5) + (G() - 0.5) * 0.05 - (Math.abs(z - seam) < 0.011 ? 0.2 : 0), col = mix(old, pale, t), o = (j * w + i) * 4;
    for (let q = 0; q < 3; q++) im.data[o + q] = col[q] * k; im.data[o + 3] = 255;
  }
  g.putImageData(im, 0, 0); for (let i = 0; i < 150; i++) { const x = G() * w, y = G() * h, r = 1 + G() ** 3 * 7; g.fillStyle = `rgba(40,36,30,${0.12 + G() * 0.3})`; g.beginPath(); g.ellipse(x, y, r * (1 + G()), r * 0.6, G() * 3, 0, 7); g.fill(); }
}, { repeat: false });
/** a table top of five boards the long way, a board across at one end */
const topTex = (tone, seed) => canvasTex(2048, 720, (g, w, h) => {
  const G = rng(seed), base = tone === 'pale' ? [116, 100, 81] : [66, 55, 44]; g.fillStyle = css(base); g.fillRect(0, 0, w, h);
  const board = (x, y, bw, bh, across) => { const k = 0.9 + G() * 0.18; g.save(); g.beginPath(); g.rect(x, y, bw, bh); g.clip(); g.fillStyle = css(base.map(v => v * k)); g.fillRect(x, y, bw, bh); for (let i = 0; i < (across ? 200 : 420); i++) { g.strokeStyle = G() < 0.62 ? `rgba(30,20,12,${0.04 + G() * 0.12})` : `rgba(240,220,190,${0.04 + G() * 0.08})`; g.lineWidth = 0.4 + G() * 0.9; g.beginPath(); if (across) { const q = x + G() * bw; g.moveTo(q, y); g.bezierCurveTo(q + (G() - 0.5) * 9, y + bh * 0.3, q + (G() - 0.5) * 9, y + bh * 0.7, q, y + bh); } else { const q = y + G() * bh, u = x - 60 + G() * bw, l = 60 + G() * 300; g.moveTo(u, q); g.bezierCurveTo(u + l * 0.3, q + (G() - 0.5) * 5, u + l * 0.7, q + (G() - 0.5) * 5, u + l, q); } g.stroke(); } g.restore(); };
  const e = tone === 'pale' ? 0.19 * w : 0.355 * w, x0 = tone === 'pale' ? 0 : w - e; board(x0, 0, e, h, false); for (let i = 0; i < 5; i++) board(tone === 'pale' ? e : 0, i * h / 5, w - e, h / 5, false);
  g.fillStyle = 'rgba(18,12,8,0.7)'; for (let i = 1; i < 5; i++) g.fillRect(0, i * h / 5 - 1.2, w, 2.4); g.fillRect(tone === 'pale' ? e - 2 : w - e - 2, 0, 4, h); for (let i = 0; i < 26; i++) { g.fillStyle = 'rgba(236,222,200,0.2)'; g.fillRect(G() * w, G() * h, 1 + G() * 5, 1); }
}, { repeat: false });

/* ── pictures drawn by code: no name, no mark, no word on any of them ── */
const cup = (g, x, y, s, c, top) => { g.save(); g.translate(x, y); g.scale(s, s); g.fillStyle = 'rgba(20,14,8,0.35)'; g.beginPath(); g.ellipse(4, 101, 34, 7, 0, 0, 7); g.fill(); const q = g.createLinearGradient(-30, 0, 30, 0); q.addColorStop(0, css(c.map(v => v * 0.8))); q.addColorStop(0.35, css(mix(c, [255, 255, 255], 0.25))); q.addColorStop(1, css(c.map(v => v * 0.75))); g.fillStyle = q; g.beginPath(); g.moveTo(-31, 0); g.lineTo(31, 0); g.lineTo(23, 100); g.quadraticCurveTo(0, 106, -23, 100); g.closePath(); g.fill(); g.fillStyle = 'rgba(244,244,242,0.92)'; g.beginPath(); g.moveTo(-28.6, 30); g.lineTo(28.6, 30); g.lineTo(25, 76); g.lineTo(-25, 76); g.closePath(); g.fill(); g.fillStyle = css(top); g.beginPath(); g.ellipse(0, 0, 32, 9, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(-3, -6, 21, 9, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(255,255,255,0.35)'; g.beginPath(); g.ellipse(-8, -8, 9, 3, 0, 0, 7); g.fill(); g.restore(); };
const plank = (g, x, y, w, h, G) => { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.fillStyle = '#1f1a18'; g.fillRect(x, y, w, h); g.fillStyle = '#4c4238'; g.beginPath(); g.ellipse(x + w * 0.7, y + h * 0.2, w * 0.6, h * 0.16, 0, 0, 7); g.fill(); const q = g.createLinearGradient(0, y + h * 0.45, 0, y + h); q.addColorStop(0, '#77614a'); q.addColorStop(1, '#b0987a'); g.fillStyle = q; g.fillRect(x, y + h * 0.46, w, h * 0.54); for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(60,42,28,${G() * 0.2})`; g.fillRect(x, y + h * (0.47 + G() * 0.53), w, 1 + G() * 2); } for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(38,24,14,${0.4 + G() * 0.5})`; g.beginPath(); g.ellipse(x + w * (0.12 + G() * 0.8), y + h * (0.86 + G() * 0.12), 2 + G() * 4, 1.4 + G() * 2.4, G() * 3, 0, 7); g.fill(); } g.restore(); };
const bigBoard = () => plateTex(1280, 770, (g, w, h) => {
  const G = rng(17), cw = [0.19, 0.19, 0.4, 0.22], rh = h / 3, X = [0, 0.18 * w, 0.37 * w, 0.78 * w, w], cream = [246, 240, 228]; g.fillStyle = '#1b1614'; g.fillRect(0, 0, w, h); void cw;
  for (let j = 0; j < 3; j++) for (const i of j < 2 ? [0, 1, 3] : [0, 1, 3]) plank(g, X[i], j * rh, X[i + 1] - X[i], rh, G); plank(g, X[2], 2 * rh, w * 0.2, rh, G); plank(g, X[2] + w * 0.2, 2 * rh, w * 0.21, rh, G);
  g.fillStyle = '#241c17'; g.fillRect(X[2], 0, X[3] - X[2], 2 * rh); g.fillStyle = '#9a7a55'; g.beginPath(); g.moveTo(X[2] + w * 0.15, h * 0.28); g.lineTo(X[2] + w * 0.27, h * 0.22); g.lineTo(X[2] + w * 0.34, h * 0.62); g.lineTo(X[2] + w * 0.2, h * 0.66); g.fill();
  const bowl = (x, y, r, rim, c, dots) => { g.fillStyle = rim; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.fillStyle = c; g.beginPath(); g.arc(x, y, r * 0.86, 0, 7); g.fill(); for (let i = 0; i < 260; i++) { const a = G() * 6.3, q = Math.sqrt(G()) * r * 0.8; g.fillStyle = dots[Math.floor(G() * dots.length)]; g.beginPath(); g.ellipse(x + Math.cos(a) * q, y + Math.sin(a) * q, 5, 3.4, G() * 3, 0, 7); g.fill(); } };
  bowl(X[2] + w * 0.09, h * 0.2, h * 0.16, '#6d4329', '#c2802c', ['#d99c3f', '#c98426', '#e6b45c', '#a9681d']); bowl(X[2] + w * 0.31, h * 0.25, h * 0.17, '#8b8378', '#c08a2a', ['#cf9a3a', '#b57d22', '#d8a94e']); bowl(X[2] + w * 0.32, h * 0.56, h * 0.13, '#3e4a44', '#26382d', ['#2c4234', '#22332a']); bowl(X[2] + w * 0.05, h * 0.52, h * 0.09, '#55504a', '#2a2522', ['#322c28']);
  const s = rh / 150; for (const [i, j, c, t, dx] of [[0, 0, [196, 176, 150], cream, 0.32], [1, 0, [70, 42, 32], cream, 0.36], [3, 0, [92, 56, 40], [226, 196, 160], 0.36], [0, 1, [98, 44, 34], [222, 130, 52], 0.32], [1, 1, [216, 152, 84], cream, 0.62], [3, 1, [206, 180, 152], [236, 226, 210], 0.36], [0, 2, [206, 74, 88], [232, 150, 160], 0.34], [1, 2, [176, 204, 150], [226, 236, 214], 0.66], [3, 2, [240, 168, 46], [246, 194, 70], 0.34]]) cup(g, X[i] + (X[i + 1] - X[i]) * dx, j * rh + rh * 0.22, s, c, t);
  cup(g, X[2] + w * 0.145, 2 * rh + rh * 0.22, s, [206, 178, 206], [226, 208, 226]); cup(g, X[2] + w * 0.35, 2 * rh + rh * 0.22, s, [168, 196, 140], [226, 236, 214]);
});
const smallBoard = () => plateTex(512, 652, (g, w, h) => { const G = rng(4); g.fillStyle = '#2a211d'; g.fillRect(0, 0, w, h); g.fillStyle = '#8a6c56'; g.beginPath(); g.ellipse(w * 0.4, h * 0.02, w * 0.5, h * 0.22, 0.4, 0, 7); g.fill(); g.fillStyle = '#c9c6c0'; for (let i = 0; i < 7; i++) { g.save(); g.translate(w * 0.13, h * 0.8); g.rotate(-0.5 + i * 0.13); g.fillRect(-3, -h * 0.17, 5, h * 0.3); g.restore(); } g.save(); g.translate(w * 0.62, h * 0.33); g.rotate(-0.06); g.scale(3.9, 3.9); const q = g.createLinearGradient(-34, 0, 34, 0); q.addColorStop(0, '#a8421a'); q.addColorStop(0.4, '#e2742e'); q.addColorStop(1, '#9c3d18'); g.fillStyle = q; g.beginPath(); g.moveTo(-37, 10); g.lineTo(37, 10); g.lineTo(27, 100); g.lineTo(-27, 100); g.fill(); g.fillStyle = '#e9e6da'; g.beginPath(); g.ellipse(0, 6, 39, 34, 0, 0, 7); g.fill(); g.fillStyle = '#dcdccc'; g.beginPath(); g.ellipse(0, 4, 33, 28, 0, 0, 7); g.fill(); for (let i = 0; i < 260; i++) { const a = G() * 6.3, r = Math.sqrt(G()); g.fillStyle = `rgba(70,104,52,${0.2 + G() * 0.5})`; g.fillRect(Math.cos(a) * r * 32, 4 + Math.sin(a) * r * 27, 1.3, 1); } g.fillStyle = '#3f6b2c'; for (let i = 0; i < 6; i++) { g.beginPath(); g.ellipse(-6 + G() * 12, -2 + G() * 10, 5, 2, G() * 3, 0, 7); g.fill(); } g.restore(); });
/** the three framed prints: a sprig of long leaves, a dark flower on a stalk, thin blades with one bud */
const print = n => plateTex(320, 416, (g, w, h) => {
  g.fillStyle = '#f4f2ea'; g.fillRect(0, 0, w, h); g.fillStyle = '#eceae1'; g.fillRect(w * 0.1, h * 0.08, w * 0.8, h * 0.84); g.lineCap = 'round'; const G = rng(n + 3), leaf = (x, y, a, l, b, c) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = c; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(l * 0.5, -b, l, 0); g.quadraticCurveTo(l * 0.5, b, 0, 0); g.fill(); g.strokeStyle = 'rgba(60,40,20,0.35)'; g.lineWidth = 1; g.beginPath(); g.moveTo(0, 0); g.lineTo(l * 0.92, 0); g.stroke(); g.restore(); }, stem = (c, wd, ...p) => { g.strokeStyle = c; g.lineWidth = wd; g.beginPath(); g.moveTo(p[0], p[1]); g.quadraticCurveTo(...p.slice(2)); g.stroke(); };
  if (n === 0) { stem('#7a6236', 3, w * 0.52, h * 0.88, w * 0.44, h * 0.55, w * 0.6, h * 0.2); for (let i = 0; i < 8; i++) leaf(w * (0.5 - 0.02 * i + 0.004 * i * i), h * (0.82 - i * 0.075), 3.5 + i * 0.1, 92, 17, ['#a98d55', '#96793f', '#b89a62'][i % 3]); leaf(w * 0.58, h * 0.3, -1.0, 70, 13, '#a8935c'); g.fillStyle = '#2f2b3c'; for (let i = 0; i < 5; i++) { g.beginPath(); g.arc(w * 0.66, h * (0.3 + i * 0.075), 5, 0, 7); g.fill(); } }
  if (n === 1) { stem('#a9ad92', 3, w * 0.55, h * 0.86, w * 0.52, h * 0.6, w * 0.52, h * 0.44); for (let i = 0; i < 11; i++) leaf(w * 0.5, h * 0.4, i * 0.571 + G() * 0.2, 62 + G() * 20, 21, ['#4c3f66', '#5d4f7a', '#3d3354'][i % 3]); leaf(w * 0.5, h * 0.42, 2.2, 66, 14, '#7d7396'); }
  if (n === 2) { for (const [a, b, c] of [[0.42, 0.5, 0.3], [0.62, 0.42, 0.36], [0.5, 0.52, 0.26]]) stem('#8b8a5e', 4, w * 0.52, h * 0.86, w * b, h * 0.6, w * a, h * c); stem('#a89f72', 2, w * 0.52, h * 0.86, w * 0.55, h * 0.5, w * 0.52, h * 0.24); leaf(w * 0.52, h * 0.24, -2.2, 24, 6, '#6b6f86'); leaf(w * 0.52, h * 0.24, -0.9, 24, 6, '#6b6f86'); }
});

/* ── the kinds of thing ── */
const mesh = (b, m, pos, idx, o = {}) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(o.uv ?? new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(m, g, o); };
/** the shell of a chair from the front edge of its seat up to the top of its back: [z, y, half the width] */
const SHELL = [[0.215, 0.422, 0.13], [0.212, 0.436, 0.175], [0.19, 0.447, 0.205], [0.13, 0.448, 0.222], [0.04, 0.440, 0.230], [-0.06, 0.437, 0.232], [-0.14, 0.446, 0.230], [-0.195, 0.475, 0.226], [-0.225, 0.525, 0.216], [-0.242, 0.595, 0.202], [-0.254, 0.670, 0.178], [-0.262, 0.735, 0.143], [-0.265, 0.766, 0.108], [-0.267, 0.782, 0.066], [-0.267, 0.787, 0.02]];
const LEATHER = '#64442e';
export const KINDS = {
  /** a one-piece chair in brown leather, black beneath, on four splayed legs of pale wood. `up`: turned over, its seat on a table top */
  chair(b, t) {
    const f = t.up ? (x, y, z) => [x, CHAIR_H - y, -z] : (x, y, z) => [x, y, z], n = 12, R = SHELL.length, top = [], und = [], iT = [], iB = [], iK = [], hide = M.plain(t.tone ?? LEATHER, 0.55), wood = M.plain('#b8946a', 0.6);
    for (let j = 0; j < R; j++) { const [z, y, w] = SHELL[j], back = Math.max(0, Math.min(1, (y - 0.46) / 0.1)); for (let i = 0; i <= n; i++) { const u = i / n * 2 - 1, c = Math.abs(u) ** 2.4 * Math.min(1, w / 0.2) ** 2, X = u * w, Y = y + (1 - back) * 0.034 * c, Z = z + back * 0.062 * c; top.push(...f(X, Y, Z)); und.push(...f(X * 0.985, Y - (1 - back) * 0.02, Z - back * 0.018)); } }
    for (let j = 0; j < R - 1; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; iT.push(a, a + 1, q, a + 1, q + 1, q); (j < 6 && i > 0 && i < n - 1 ? iK : iB).push(a, q, a + 1, a + 1, q, q + 1); }
    mesh(b, hide, top, iT); mesh(b, hide, und.slice(), iB); mesh(b, M.plain('#1b1a1b', 0.9), und.slice(), iK);
    const bar = (p, q, w, o) => b.bar(wood, ...f(...p), ...f(...q), w, o); for (const sx of [-1, 1]) for (const sz of [-1, 1]) { bar([sx * 0.115, 0.418, sz * 0.11], [sx * 0.205, 0.006, sz * 0.2], 0.026, { round: true, seg: 8 }); b.bar(M.plain('#222', 0.7), ...f(sx * 0.2055, 0.008, sz * 0.2005), ...f(sx * 0.2065, 0, sz * 0.2015), 0.024, { round: true, seg: 8, cast: false }); } bar([-0.135, 0.414, -0.13], [0.135, 0.414, 0.13], 0.03, { t2: 0.018, cast: false }); bar([-0.135, 0.414, 0.13], [0.135, 0.414, -0.13], 0.03, { t2: 0.018, cast: false });
  },
  /** a long table: a thick top of boards on two turned posts painted grey-blue, a foot under each, a rail between */
  table(b, t, x) {
    const [w, h, d] = t.size, m = x.once('top' + t.tone, () => std({ map: topTex(t.tone, t.tone === 'pale' ? 12 : 40), roughness: t.tone === 'pale' ? 0.62 : 0.42 })), edge = M.plain(t.tone === 'pale' ? '#8d887b' : '#4a3a2c', 0.6), post = M.plain(t.tone === 'pale' ? '#4b4e4b' : '#35322f', 0.6);
    b.box(edge, -w / 2, h - 0.052, -d / 2, w / 2, h - 0.001, d / 2, {}); b.quad(m, '+y', 0, h, 0, w, d, nc);
    for (const s of [-1, 1]) { b.push(s * w * 0.3, 0, 0); b.box(post, -0.06, 0, -d * 0.36, 0.06, 0.07, d * 0.36, {}); b.box(post, -0.05, h - 0.115, -d * 0.38, 0.05, h - 0.052, d * 0.38, {}); b.box(post, -0.10, 0.07, -0.10, 0.10, 0.17, 0.10, {}); b.cyl(post, 0, 0.17, 0, 0.055, 0.1, { r2: 0.085, seg: 16 }); b.cyl(post, 0, 0.27, 0, 0.085, 0.14, { r2: 0.065, seg: 16 }); b.cyl(post, 0, 0.41, 0, 0.065, 0.1, { r2: 0.085, seg: 16 }); b.box(post, -0.09, 0.51, -0.09, 0.09, h - 0.115, 0.09, {}); b.pop(); }
    b.box(post, -w * 0.3, 0.17, -0.025, w * 0.3, 0.25, 0.025, {});
  },
  /** what the shelves hold, bay by bay from the top left (SHELVES) */
  shelfThings(b, t) {
    const S = SHELF, bw = (S.x1 - S.x0) / S.bays, rows = S.rows.slice().reverse(), G = rng(77); b.push(-t.at[0], 0, -t.at[1]);
    SHELVES[t.state].forEach((line, j) => line.split(' ').forEach((cell, i) => {
      if (cell === '-') return; const y = rows[j + 1] + 0.01, x0 = S.x0 + i * bw + 0.03, w = bw - 0.06; let x = x0 + 0.02 + G() * 0.05;
      for (const q of cell.split('+')) {
        const k = q[0], col = q.slice(1).split('').map(c => INK[c]), z = 0.15 + G() * 0.03;
        if (k === 's') { let Y = y; const l = 0.16 + G() * 0.05; for (const c of col) { const e = 0.018 + G() * 0.016; b.rbox(M.plain(c, 0.7), x + l / 2, Y + e / 2, z, l * (0.9 + G() * 0.15), e, 0.14, (G() - 0.5) * 9, nc); Y += e; } x += l + 0.02; }
        else if (k === 'b') { for (const c of col) { const e = 0.02 + G() * 0.018, h = 0.17 + G() * 0.06; b.rbox(M.plain(c, 0.7), x + e / 2, y + h / 2, z, e, h, 0.14, 0, nc); x += e + 0.002; } x += 0.02; }
        else if (k === 'l') { for (const c of col) { const e = 0.024, h = 0.2; b.rbox(M.plain(c, 0.7), x + 0.045, y + h / 2 - 0.004, z, e, h, 0.14, 0, { rz: 17, cast: false }); x += e + 0.006; } x += 0.075; }
        else if (k === 'f') { b.rbox(M.plain(col[0], 0.6), x + 0.075, y + 0.105, z, 0.15, 0.21, 0.02, 0, { rx: -8, cast: false }); b.rbox(M.plain('#d8c9b4', 0.7), x + 0.075, y + 0.14, z + 0.0125, 0.09, 0.05, 0.002, 0, { rx: -8, cast: false }); x += 0.17; }
        else if (k === 'p') { b.cyl(M.plain('#2b2320', 0.6), x + 0.045, y, z, 0.032, 0.06, { r2: 0.042, seg: 12, cast: false }); for (let a = 0; a < 11; a++) { const r = a * 2.4; b.bar(M.plain(a % 2 ? '#5d7c45' : '#769355', 0.7), x + 0.045, y + 0.055, z, x + 0.045 + Math.cos(r) * 0.04, y + 0.10 + (a % 4) * 0.012, z + Math.sin(r) * 0.04, 0.013, { t2: 0.007, cast: false }); } x += 0.11; }
        else if (k === 'n') { b.rbox(M.plain('#d9d9d4', 0.5), x + 0.095, y + 0.105, z, 0.19, 0.2, 0.014, 0, { rx: -6, cast: false }); b.rbox(M.plain('#17171a', 0.8), x + 0.095, y + 0.105, z + 0.0085, 0.166, 0.176, 0.003, 0, { rx: -6, cast: false }); x += 0.21; }   // a letter board: left without its words
        else if (k === 'c') { b.cyl(M.glass('#2a2320', 0.62), x + 0.06, y + 0.045, z, 0.052, 0.09, { r2: 0.036, seg: 16, cast: false }); b.cyl(black(), x + 0.06, y + 0.135, z, 0.038, 0.022, { seg: 14, cast: false }); b.bar(black(), x + 0.1, y + 0.13, z, x + 0.128, y + 0.065, z, 0.012, nc); x += 0.15; }
        else if (k === 'v') { b.cyl(M.plain(col[0], 0.5), x + 0.05, y, z, 0.035, 0.06, { r2: 0.052, seg: 16, cast: false }); b.cyl(M.plain(col[0], 0.5), x + 0.05, y + 0.06, z, 0.052, 0.05, { r2: 0.022, seg: 16, cast: false }); x += 0.12; }
        else if (k === 'm') { b.cyl(M.plain(col[0], 0.4, 0.3), x + 0.045, y, z, 0.036, 0.09, { seg: 16, cast: false }); x += 0.11; }
        else if (k === 'r') { b.cyl(M.plain(col[0], 0.6), x + 0.05, y, z, 0.045, 0.19, { seg: 16, cast: false }); x += 0.12; }
      }
    })); b.pop();
  },
  napkins(b) { for (let i = 0; i < 3; i++) b.rbox(M.plain(['#b38d62', '#c09a6d', '#ab855b'][i], 0.95), i * 0.012, 0.002 + i * 0.002, i * 0.02, 0.19, 0.002, 0.16, i * 14, nc); },
  cable(b) { const m = M.plain('#e8eaec', 0.5); let p = [0, 0.004, 0]; for (let i = 1; i < 26; i++) { const a = i * 0.62, r = 0.045 + 0.018 * Math.sin(i * 1.7), q = [Math.cos(a) * r, 0.004 + (i % 4) * 0.0015, Math.sin(a) * r * 0.8]; b.bar(m, ...p, ...q, 0.004, nc); p = q; } b.bar(M.plain('#2742a8', 0.5), 0.05, 0.006, 0.09, 0.19, 0.006, 0.05, 0.011, nc); },
  printer(b, t) { const [w, h, d] = t.size, m = M.plain('#dadbd8', 0.55); b.box(m, -w / 2, 0.01, -d / 2, w / 2, h * 0.7, d / 2, {}); b.box(M.plain('#c6c8c6', 0.55), -w / 2 + 0.01, h * 0.7, -d / 2 + 0.03, w / 2 - 0.01, h, d / 2 - 0.05, {}); b.box(M.plain('#33353a', 0.6), -w * 0.36, h * 0.3, d / 2 - 0.002, w * 0.36, h * 0.52, d / 2 + 0.004, nc); b.rbox(m, 0, h * 0.27, d / 2 + 0.05, w * 0.62, 0.008, 0.12, 0, { rx: 8, cast: false }); let p = [-w / 2, 0.05, -0.1]; for (let i = 1; i < 14; i++) { const q = [-w / 2 - 0.02 * i, 0.006, -0.1 + 0.07 * Math.sin(i * 0.8)]; b.bar(M.plain('#17171a', 0.7), ...p, ...q, 0.007, nc); p = q; } },
  stand(b, t) { const [w, h, d] = t.size; b.box(M.glass('#cfe0f0', 0.45), -w / 2, 0, -d / 2, w / 2, 0.018, d / 2, nc); b.rbox(M.plain(t.colour, 0.45), 0, h / 2 + 0.01, 0, w, h, 0.003, 0, { rx: -4, cast: false }); },
  tent(b, t) { const [w, h, d] = t.size; for (const s of [-1, 1]) b.rbox(M.plain(t.colour, 0.8), 0, h / 2, s * d * 0.24, w, h * 1.1, 0.002, 0, { rx: s * -32, cast: false }); },
  paper(b, t) { const [w, h, d] = t.size; b.box(M.plain(t.colour, 0.9), -w / 2, 0.0005, -d / 2, w / 2, h, d / 2, nc); },
  /** his cup: a tall clear one, a pale plain sleeve, tea with milk and ice */
  cup(b) { b.cyl(M.plain('#bfa889', 0.35), 0, 0.004, 0, 0.030, 0.128, { r2: 0.043, seg: 32 }); b.cyl(M.plain('#cbbca2', 0.6), 0, 0.132, 0, 0.0432, 0.016, { r2: 0.045, seg: 32, cast: false }); for (let i = 0; i < 9; i++) { const a = i * 2.3; b.rbox(M.plain('#8d765c', 0.5), Math.cos(a) * 0.0405, 0.112 + (i % 4) * 0.008, Math.sin(a) * 0.0415, 0.003, 0.010, 0.004, a * 57, { rz: 24, cast: false }); }; b.cyl(M.plain('#dfe3e6', 0.6), 0, 0.034, 0, 0.0348, 0.070, { r2: 0.0418, seg: 24, open: true, cast: false }); b.cyl(M.glass('#eef2f3', 0.3), 0, 0, 0, 0.032, 0.16, { r2: 0.0475, seg: 24, cast: false }); b.cyl(M.glass('#f4f6f6', 0.5), 0, 0.16, 0, 0.050, 0.006, { seg: 24, cast: false }); },
};
/** s flat pile · b standing · l leaning · f a book facing out · p plant · n letter board · c coffee pot · v vase · m mug · r roll; then its colours */
const INK = { r: '#8f3a3c', p: '#a9606a', b: '#345878', d: '#26272c', y: '#b39a45', o: '#ab6a40', w: '#d3d0c6', g: '#5f7466', t: '#3a7480', n: '#6f553f', k: '#4a4238', c: '#d8c6a4', s: '#b9b9b4' };
const SHELVES = {
  july: ['rw - swb - s+ly ld bd+sd - ms', 'bdkn - p srd p+n skn+c sr sr+bb sdk', 'sow+brb sw sorr sw bd+sbw spr sr lys+sg scw', 'sbr skd+ld sgw bdk by+so sro+sw syg ld+sbw sb', 'spr sdb bw+sw - so sdg sb bd+p -', 'bt+srn vk+sw skb sbk sw sdkr sbg - sw', 'sw - sdk - so - sb - -'],
  may: ['bc - ssg fc - sby sbw+sg - ms', 'bdw+sw sdk fc boo lt+br skc bdk sr+bb sdk', 'bdb+p - bo+so srr n+p br bddk+sr lys+sg scw', 'sk bddk+c fr sg bdc+bd syb sg ld+sbw sb', 'bk+sw mw+bb bt+sw bddk sw sbd+sr sb bd+p -', 'sn sw bdk sbk - sdkr sbg - sw', 'sw - sdk - so - sb - -'],
};

/* ── the shell and what never moves ── */
function shell(b, S) {
  const { grey, brick, birch } = S;
  b.box(grey, -T, 0, -T, 0, H, L + T, { solid: true }); b.box(grey, 0, 0, -T, W, H, 0, { solid: true }); b.box(brick, W, 0, -T, W + T, H, L + T, { uv: [BRICK.w, BRICK.h], solid: true });
  b.box(grey, 0, 0, L, W, H, L + T, { solid: true });                                                                          // NOT SEEN: a plain wall where his pictures end (plan.js)
  b.quad(S.ceil, '-y', W / 2, H, L / 2, W, L, nc); b.quad(S.floor, '+y', W / 2, 0, L / 2, W, L, nc);
  for (const [z0, z1] of [[0.02, L]]) b.box(black(), 0, 0, z0, 0.012, 0.10, z1, nc); b.box(black(), 0, 0, 0, DOOR.x0 - 0.05, 0.1, 0.012, nc);
  // the door in the shelf wall: shut, slate grey, a small dark plate on it (its words left out)
  { const c = M.plain('#4d525a', 0.6), f = M.plain('#3c4148', 0.6), { x0, x1, h } = DOOR; b.box(c, x0 + 0.05, 0.01, 0, x1 - 0.05, h - 0.05, 0.02, nc); b.box(f, x0, 0, 0, x0 + 0.05, h, 0.04, nc); b.box(f, x1 - 0.05, 0, 0, x1, h, 0.04, nc); b.box(f, x0, h - 0.05, 0, x1, h, 0.04, nc); b.box(black(), 0.42, 1.52, 0.02, 0.62, 1.58, 0.024, nc); b.cyl(M.plain('#2a2a2c', 0.4, 0.6), 0.88, 0.98, 0.02, 0.026, 0.05, { rx: 90, seg: 14, cast: false }); b.bar(M.plain('#2a2a2c', 0.4, 0.6), 0.88, 0.98, 0.065, 0.78, 0.98, 0.065, 0.018, { round: true, cast: false }); }
  // the shelves
  { const s = SHELF, bw = (s.x1 - s.x0) / s.bays, e = 0.019; for (let i = 0; i <= s.bays; i++) { const x = Math.min(s.x1 - e, s.x0 + i * bw - (i ? e / 2 : 0)); b.box(birch, x, 0, 0.012, x + e, s.h, s.d, { grain: 'y', uv: [0.6, 1.2] }); if (i && i < s.bays) b.box(birch, x - e, 0, 0.012, x, s.h, s.d, { grain: 'y', uv: [0.6, 1.2] }); } for (const y of s.rows) b.box(birch, s.x0, y - e / 2, 0.012, s.x1 - 0.002, y + e / 2, s.d - 0.003, { grain: 'x', uv: [1.2, 0.6] }); b.box(birch, s.x0, 0, 0.004, s.x1 - 0.002, s.h, 0.012, { grain: 'y', uv: [0.9, 1.2] }); b.solid(s.x0, 0, 0, s.x1, s.h, s.d); }
  // the prints on the grey wall
  PRINTS.forEach((q, i) => { const m = std({ map: print(i), roughness: 0.35 }), k = black(), z0 = q.a, z1 = q.b, f = 0.035; b.box(k, 0, q.y0, z0, 0.025, q.y0 + f, z1, nc); b.box(k, 0, q.y1 - f, z0, 0.025, q.y1, z1, nc); b.box(k, 0, q.y0, z0, 0.025, q.y1, z0 + f, nc); b.box(k, 0, q.y0, z1 - f, 0.025, q.y1, z1, nc); b.quad(m, '+x', 0.012, (q.y0 + q.y1) / 2, (z0 + z1) / 2, z1 - z0 - 2 * f, q.y1 - q.y0 - 2 * f, nc); });
  // the boards on the brick
  const board = (q, m, e = 0.045) => { b.box(M.plain('#cfc8b6', 0.8), W - e, q.y0, q.a, W, q.y1, q.b, {}); b.quad(m, '-x', W - e - 0.0015, (q.y0 + q.y1) / 2, (q.a + q.b) / 2, q.b - q.a, q.y1 - q.y0, nc); }; board(BOARDS.big, std({ map: bigBoard(), roughness: 0.55 })); board(BOARDS.small, std({ map: smallBoard(), roughness: 0.55 }));
  { const q = BOARDS.cork, k = black(), f = 0.035; b.box(k, W - 0.03, q.y0, q.a, W, q.y1, q.b, {}); b.quad(std({ map: canvasTex(256, 176, (g, w, h) => { const G = rng(9); g.fillStyle = '#a5804f'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5200; i++) { g.fillStyle = `rgba(${G() < 0.5 ? '70,46,24' : '214,176,120'},${G() * 0.4})`; g.fillRect(G() * w, G() * h, 1 + G() * 2, 1 + G() * 2); } }, { repeat: false }), roughness: 1 }), '-x', W - 0.0315, (q.y0 + q.y1) / 2, (q.a + q.b) / 2, q.b - q.a - 2 * f, q.y1 - q.y0 - 2 * f, nc); for (const [z, y, w, h, c] of [[5.58, 1.905, 0.24, 0.07, '#d9d8d2'], [5.86, 1.905, 0.19, 0.065, '#d9d8d2'], [6.06, 1.62, 0.07, 0.045, '#20242c'], [5.52, 1.468, 0.12, 0.03, '#d7d2c6'], [5.72, 1.468, 0.07, 0.025, '#b98a92']]) b.box(M.plain(c, 0.9), W - 0.036, y - h / 2, z - w / 2, W - 0.031, y + h / 2, z + w / 2, nc); }
  // the emergency light over the big board, a small pale box over the small one, two outlets on the grey wall
  { const w = M.plain('#cfcdc4', 0.6); b.box(w, W - 0.09, 2.43, 4.03, W, 2.52, 4.24, nc); for (const z of [4.01, 4.26]) { b.box(w, W - 0.11, 2.45, z - 0.045, W - 0.03, 2.55, z + 0.045, nc); b.box(M.glass('#eef2f2', 0.6), W - 0.114, 2.46, z - 0.038, W - 0.11, 2.54, z + 0.038, nc); } b.box(w, W - 0.05, 2.40, 1.68, W, 2.50, 1.75, nc); }
  for (const [y, z] of [[0.28, 1.80], [0.44, 1.50]]) { b.box(M.plain('#d9d8d2', 0.5), 0, y - 0.06, z - 0.036, 0.006, y + 0.06, z + 0.036, nc); }
  // the rails with their small black lamps (turned to the walls; none of his pictures shows one lit)
  { const k = black(), y = RAILS.y; for (const [x0, z0, x1, z1] of RAILS.runs) b.bar(k, x0, y, z0, x1, y, z1, 0.034, { t2: 0.02 }); for (const [x, z] of RAILS.drops) b.bar(k, x, y, z, x, H, z, 0.02, nc); for (const [x, z] of RAILS.heads) { const e = z < 1 ? [0, -1] : [1, 0]; b.bar(k, x, y, z, x, y - 0.05, z, 0.018, nc); b.bar(k, x - e[0] * 0.03, y - 0.055, z - e[1] * 0.03, x + e[0] * 0.05, y - 0.15, z + e[1] * 0.05, 0.058, { round: true, seg: 12, cast: false }); } }
  // the ceiling's two white squares
  SQUARES.forEach(([x, z], i) => { const m = M.plain('#d8d3c4', 0.8); b.box(m, x - 0.29, H - 0.012, z - 0.29, x + 0.29, H - 0.002, z + 0.29, nc); b.box(M.plain('#c3beb0', 0.8), x - 0.16, H - 0.02, z - 0.16, x + 0.16, H - 0.012, z + 0.16, nc); void i; });
}

/* ── the light of each picture ──
   day: 12/7/2020 15:38, no lamp lit, grey light from the unseen front · night: 25/7/2020 20:14, every lamp lit · late: 9/5/2021 17:26, the lamps lit and daylight besides.
   edge: how dark the walls fall off under the ceiling · glow: what the lamps throw back off the pale shelves (9/5/2021, where his are golden) · shade: how bright the cloth of the lamps is · round: the round lights · lamp, down: what they give · front: the daylight of the unseen front, set behind the plain wall so that the wall itself shows no light of a window · sky, ground: the light all round */
export const LIGHT = {
  day: { edge: 0, glow: 0, shade: ['#dfe3e6', 0.16], round: ['#8d8d88', 0.25], lamp: 0, down: 0, front: ['#e6eef6', 24], sky: ['#d3dae0', 1.1], ground: '#b9b8b4', env: 0.5, sun: 0.4, exposure: 1 },
  night: { edge: 0.48, glow: 0, shade: ['#ffe8c2', 1.25], round: ['#fff6e2', 2.2], lamp: 2.6, down: 1.0, front: ['#fff0d6', 4], sky: ['#cfc3a8', 0.95], ground: '#e2d6bb', env: 0.22, sun: 0.5, exposure: 1 },
  late: { edge: 0.03, glow: 1.4, shade: ['#ffd68a', 0.95], round: ['#fff0cf', 2.0], lamp: 1.9, down: 0.9, front: ['#cfe0fb', 30], sky: ['#c6cedb', 0.75], ground: '#77746d', env: 0.32, sun: 0.4, exposure: 1 },
};

export function buildRoom({ b, ctx, scene, shared, renderer }) {
  const bag = new Map(), once = (k, f) => { if (!bag.has(k)) bag.set(k, f()); return bag.get(k); }, x = { once };
  const S = { grey: std({ color: '#a9abac', roughness: 0.92 }), brick: std({ map: brickTex(false), bumpMap: brickTex(true), bumpScale: 2.2, roughness: 0.92 }), birch: M.wood('#d8c194', 0.25, 5), ceil: std({ map: ceilTex(), roughness: 1 }), floor: std({ map: floorTex(), roughness: 0.7 }) };
  shell(b, S);
  /* lamps: a brass plate, a black cord, a four-sided shade of white cloth wider below, a pale disc inside; round lights in the ceiling */
  const cloth = std({ color: '#e9e6de', roughness: 0.9, side: THREE.DoubleSide, emissive: '#ffffff', emissiveIntensity: 0, emissiveMap: canvasTex(128, 128, (g, w, h) => { for (let i = 0; i < w; i++) for (let j = 0; j < h; j += 2) { const u = Math.abs(i / (w - 1) * 2 - 1), v = j / h, k = (0.97 - 0.10 * (1 - u) * 0 - 0.13 * u ** 4) * (0.66 + 0.34 * Math.sin(Math.min(1, 0.25 + v * 0.95) * 1.57)); g.fillStyle = `rgb(${255 * k | 0},${255 * k * (0.93 + 0.07 * v) | 0},${255 * k * (0.80 + 0.2 * v) | 0})`; g.fillRect(i, j, 1, 2); } }) }), disc = std({ color: '#d9d7d0', roughness: 0.7, emissive: '#ffffff', emissiveIntensity: 0 }); cloth.userData.noCast = disc.userData.noCast = true;
  LAMPS.forEach(([lx, lz], i) => { b.push(lx, 0, lz, [24, 31, 18, 27][i]); b.cyl(M.plain('#b08d4e', 0.35, 0.7), 0, H - 0.022, 0, 0.065, 0.022, { seg: 24, cast: false }); b.bar(black(), 0, SHADE.y1 - 0.02, 0, 0, H - 0.02, 0, 0.006, nc); b.cyl(M.plain('#b08d4e', 0.35, 0.7), 0, SHADE.y1, 0, 0.012, 0.05, { seg: 10, cast: false });
    const m = 40, R = 6, pos = [], idx = [], uv = []; for (let j = 0; j <= R; j++) { const s = SHADE.a + (SHADE.b - SHADE.a) * j / R, y = SHADE.y0 + (SHADE.y1 - SHADE.y0) * j / R; for (let q = 0; q <= m; q++) { const a = q / m * 6.2832, c = Math.cos(a), e = Math.sin(a), r = 1 / (Math.abs(c) ** 7 + Math.abs(e) ** 7) ** (1 / 7); pos.push(c * r * s / 2, y, e * r * s / 2); uv.push(q / m * 4 + 0.5, j / R); } } for (let j = 0; j < R; j++) for (let q = 0; q < m; q++) { const a = j * (m + 1) + q, c = a + 1; idx.push(a, a + m + 1, c, c, a + m + 1, c + m + 1); } mesh(b, cloth, pos, idx, { ...nc, uv }); b.box(cloth, -SHADE.b * 0.44, SHADE.y1 - 0.004, -SHADE.b * 0.44, SHADE.b * 0.44, SHADE.y1 - 0.001, SHADE.b * 0.44, nc); b.pop(); });
  for (const [rx, rz] of ROUNDS) { b.cyl(M.plain('#d5d1c4', 0.6), rx, H - 0.012, rz, 0.098, 0.012, { seg: 28, cast: false }); b.cyl(disc, rx, H - 0.016, rz, 0.078, 0.006, { seg: 28, cast: false }); }

  /* the things: a group per stretch of dates, shown or not as a whole with its solids; under each the soft dark it throws where it stands */
  const spans = new Map(); for (const t of THINGS) { const k = `${t.from ?? ''}…${t.to ?? ''}`; if (!spans.has(k)) spans.set(k, []); spans.get(k).push(t); }
  const soft = once('soft', () => canvasTex(128, 128, (g, w, h) => { const im = g.createImageData(w, h); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const d = Math.max(0, Math.hypot(Math.max(0, Math.abs(i / 63.5 - 1) - 0.45), Math.max(0, Math.abs(j / 63.5 - 1) - 0.45)) / 0.55), o = (j * w + i) * 4; im.data[o] = 16; im.data[o + 1] = 12; im.data[o + 2] = 9; im.data[o + 3] = 255 * Math.max(0, 1 - d) ** 1.6; } g.putImageData(im, 0, 0); }, { repeat: false }));
  const shadow = a => once('sh' + a, () => { const m = new THREE.MeshBasicMaterial({ map: soft, transparent: true, opacity: a, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); m.userData.noCast = true; m.userData.order = 1; return m; });
  const contact = (q, t) => { const o = { cast: false, recv: false }, y = 0.0025; if (t.kind === 'table') { q.quad(shadow(0.5), '+y', 0, y, 0, t.size[0] * 1.06, t.size[2] * 1.2, o); for (const s of [-1, 1]) q.quad(shadow(0.55), '+y', s * t.size[0] * 0.3, y + 0.0006, 0, 0.26, t.size[2] * 0.9, o); } else if (t.kind === 'chair' && !t.up) { q.quad(shadow(0.36), '+y', 0, y + 0.0004, 0, 0.62, 0.62, o); for (const a of [-1, 1]) for (const c of [-1, 1]) q.quad(shadow(0.45), '+y', a * 0.206, y + 0.001, c * 0.201, 0.09, 0.09, o); } else if (t.kind === 'chair') q.quad(shadow(0.42), '+y', 0, 0.0016, -0.01, 0.54, 0.5, o); else if (t.size && t.y && t.kind !== 'paper') q.quad(shadow(0.35), '+y', 0, 0.0008, 0, t.size[0] * 1.35, t.size[2] * 1.5, o); };
  const where = {}, groups = [];
  for (const [key, rows] of spans) { const from = shared.solids.length, g = part(scene, shared, q => { for (const t of rows) { q.push(t.at[0], t.y ?? 0, t.at[1], t.turn ?? 0); const box = [9, 9, 9, -9, -9, -9], put = q.geo; q.geo = function (m, h, o) { put.call(this, m, h, o); const a = h.attributes.position.array; for (let i = 0; i < a.length; i += 3) for (let k = 0; k < 3; k++) { box[k] = Math.min(box[k], a[i + k]); box[k + 3] = Math.max(box[k + 3], a[i + k]); } return this; }; KINDS[t.kind](q, t, x); delete q.geo; where[t.id] = box; contact(q, t); if (t.solid) q.solid(-t.size[0] / 2, 0, -t.size[2] / 2, t.size[0] / 2, t.size[1], t.size[2] / 2); q.pop(); } }, 'room ' + key); groups.push({ g, rows, so: shared.solids.slice(from).map(s => ({ s, y0: s.y0, y1: s.y1 })) }); }
  // a tone where the walls meet the ceiling, the floor and each other
  { const m = once('edge', () => { const t = canvasTex(4, 64, (g, w, h) => { const q = g.createLinearGradient(0, h, 0, 0); for (let i = 0; i <= 8; i++) q.addColorStop(i / 8, `rgba(14,11,8,${0.34 * (1 - i / 8) ** 2})`); g.clearRect(0, 0, w, h); g.fillStyle = q; g.fillRect(0, 0, w, h); }, { repeat: false }), k = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); k.userData.noCast = true; k.userData.order = 1; return k; }), o = { cast: false, recv: false }, e = 0.3; b.quad(m, '+x', 0.004, e / 2, L / 2, L, e, o); b.quad(m, '-x', W - 0.004, e / 2, L / 2, L, e, o); b.quad(m, '-z', W / 2, e / 2, L - 0.004, W, e, o); }
  // and under the ceiling, over the shelves and the door: how far it darkens is the hour's (LIGHT: edge)
  const brow = new THREE.MeshBasicMaterial({ map: canvasTex(4, 64, (g, w, h) => { const q = g.createLinearGradient(0, 0, 0, h); for (let i = 0; i <= 8; i++) q.addColorStop(i / 8, `rgba(20,16,10,${(1 - i / 8) ** 1.3})`); g.clearRect(0, 0, w, h); g.fillStyle = q; g.fillRect(0, 0, w, h); }, { repeat: false }), transparent: true, opacity: 0, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); brow.userData.noCast = true; brow.userData.order = 1;
  { const o = { cast: false, recv: false }, e = 1.5; b.quad(brow, '+z', W / 2, H - e / 2, 0.004, W, e, o); b.quad(brow, '+x', 0.004, H - e / 2, L / 2, L, e, o); }

  /* the lights */
  const point = (r, px, py, pz) => { const l = new THREE.PointLight('#ffffff', 0, r, 2); l.position.set(px, py, pz); scene.add(l); return l; };
  const lamps = LAMPS.map(([lx, lz]) => point(6, lx, 1.72, lz)), downs = ROUNDS.map(([rx, rz]) => { const l = new THREE.SpotLight('#ffeccb', 0, 5, 1.05, 0.9, 2); l.position.set(rx, H - 0.03, rz); l.target.position.set(rx, 0, rz); scene.add(l, l.target); return l; }), front = point(16, W / 2, 1.9, L + 1.1), glow = point(3.2, 2.7, 1.75, 1.25); glow.color.set('#ffc36b');
  let date = THINGS[0].to, hour = 'chieu', sun = null, hemi = null;
  const mood = () => { const m = MOODS.find(q => there(q, date)) ?? MOODS[MOODS.length - 1]; return m[hour] ?? m.chieu; };
  const settle = () => {
    const q = LIGHT[mood()]; cloth.color.set(q.lamp ? '#4a4438' : '#e9e6de'); cloth.emissive.set(q.shade[0]); cloth.emissiveIntensity = q.shade[1]; disc.emissive.set(q.round[0]); disc.emissiveIntensity = q.round[1]; for (const l of lamps) { l.color.set(q === LIGHT.late ? '#ffc87e' : '#ffe9c6'); l.intensity = q.lamp; } for (const l of downs) l.intensity = q.down * 4; front.color.set(q.front[0]); front.intensity = q.front[1]; glow.intensity = q.glow; brow.opacity = q.edge;
    if (!sun) scene.traverse(o => { if (o.isDirectionalLight) sun = o; else if (o.isHemisphereLight) hemi = o; }); if (sun) sun.intensity = q.sun; if (hemi) { hemi.color.set(q.sky[0]); hemi.intensity = q.sky[1]; hemi.groundColor.set(q.ground); scene.environmentIntensity = q.env; } if (renderer) { renderer.toneMappingExposure = q.exposure; renderer.shadowMap.needsUpdate = true; }
  };
  ctx.hot.push({ id: 'ra-ngoai', pos: [0.85, 1.2, L - 0.05], r: 0.5 }, { id: 'ke', pos: [2.9, 1.3, 0.3], r: 0.4 }, { id: 'bang', pos: [W - 0.06, 1.7, 3.6], r: 0.4 }, { id: 'ban', pos: [2.2, 0.98, 2.62], r: 0.35 }, { id: 'tranh', pos: [0.05, 1.58, 1.89], r: 0.35 }, { id: 'cho-ngoi', pos: [3.62, 0.95, 5.2], r: 0.3 });
  return {
    setDate(d) { date = d; for (const { g, rows, so } of groups) { const v = there(rows[0], d); g.visible = v; for (const q of so) { q.s.y0 = v ? q.y0 : -2; q.s.y1 = v ? q.y1 : -1; } } settle(); },
    setHour(h) { hour = h; settle(); }, date: () => date, mood, where, parts: { cloth, disc, lamps, downs, front },
  };
}
