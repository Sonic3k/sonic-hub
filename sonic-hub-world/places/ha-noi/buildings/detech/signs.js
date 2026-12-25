/* What is written there, in plain letters: on the roof's edge, on the canopy, the cloth hung over the porch when the fourth
   class came in (autumn 2008), later across the front. No sign's own drawing is copied. */
import * as THREE from 'three';
import { drill, step } from './plan.js';
import { PORCH } from './school.js';

const FACE = '"Liberation Sans", Arial, Helvetica, sans-serif', W = 2048, H = 1024;
let sheet = null;
/** one picture for all of it: each with the box it lies in */
function pictures() {
  if (sheet) return sheet; const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'), at = {}; g.textBaseline = 'alphabetic';
  const words = (id, text, x, y, w, h, fill, o = {}) => { g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.font = `${o.weight || 900} ${o.size || h * 0.72}px ${FACE}`; g.fillStyle = fill; const l = g.measureText(text).width, k = (w - 8) / l; g.translate(x + 4, y + h * (o.base || 0.93)); g.scale(o.fit === false ? Math.min(1, k) : k, 1); if (o.edge) { g.lineWidth = o.edge[1]; g.strokeStyle = o.edge[0]; g.lineJoin = 'round'; g.strokeText(text, 0, 0); } g.fillText(text, 0, 0); g.restore(); at[id] = [x / W, 1 - (y + h) / H, w / W, h / H]; };
  words('roof', 'TOÀ NHÀ DETECH', 0, 0, 2048, 216, '#fff'); words('school', 'TRƯỜNG ĐẠI HỌC FPT', 0, 224, 2048, 216, '#fff', { base: 0.80, size: 140 }); words('small', 'DETECH', 0, 448, 256, 64, '#fff', { size: 58 }); words('cafe', 'CÀ PHÊ', 0, 760, 640, 100, '#fff', { size: 78, base: 0.9 });
  // the cloth: red, two lines in dark blue edged with white
  { const x = 0, y = 520, w = 1536, h = 224; g.fillStyle = '#d8402f'; g.fillRect(x, y, w, h); for (let i = 0; i < 60; i++) { g.fillStyle = i % 2 ? 'rgba(255,180,150,0.10)' : 'rgba(90,0,0,0.10)'; g.fillRect(x + i * 26 + 8 * Math.sin(i * 2.1), y, 10 + 7 * Math.sin(i * 1.7), h); } at.cloth = [x / W, 1 - (y + h) / H, w / W, h / H]; const line = (t, yy, s) => { g.font = `700 ${s}px ${FACE}`; const l = g.measureText(t).width, k = Math.min(1, (w - 90) / l); g.save(); g.translate(x + w / 2 - l * k / 2, yy); g.scale(k, 1); g.lineWidth = 9; g.strokeStyle = '#f7f2ec'; g.lineJoin = 'round'; g.strokeText(t, 0, 0); g.fillStyle = '#1e2f6b'; g.fillText(t, 0, 0); g.restore(); }; line('Chào mừng các bạn tân sinh viên khóa IV', y + 96, 80); line('về nhập trường', y + 190, 80); }
  { const x = 1552, y = 520, w = 320, h = 224; g.fillStyle = '#eef3ee'; g.fillRect(x, y, w, h); g.fillStyle = '#2f7d52'; g.fillRect(x, y, w, 16); g.fillRect(x, y + h - 44, w, 44); g.font = `700 30px ${FACE}`; g.fillStyle = '#2f5d46'; g.fillText('CỬA TOÀ NHÀ', x + 24, y + 76); g.fillText('CỔNG VÀO', x + 24, y + 122); g.fillStyle = '#f2f5f2'; g.font = `700 28px ${FACE}`; g.fillText('FPT UNIVERSITY', x + 24, y + h - 13); at.board = [x / W, 1 - (y + h) / H, w / W, h / H]; }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; sheet = { t, at }; return sheet;
}
export function signs(stage) {
  const n = step(stage), { t, at } = pictures(), P = [], T = [], N = [], C = [], I = [], red = [0.115, 0.016, 0.022], blue = [0.028, 0.085, 0.30], sky = [0.045, 0.13, 0.38];
  const put = (id, a, b, y0, y1, c, up = [0, 0]) => { const [x, y, w, h] = at[id], v = P.length / 3, l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = -(b[1] - a[1]) / l, nz = (b[0] - a[0]) / l; P.push(a[0], y0, a[1], b[0], y0, b[1], b[0] + up[0], y1, b[1] + up[1], a[0] + up[0], y1, a[1] + up[1]); T.push(x, y, x + w, y, x + w, y + h, x, y + h); for (let i = 0; i < 4; i++) { N.push(nx, 0, nz); C.push(...c); } I.push(v, v + 1, v + 2, v, v + 2, v + 3); };
  /** letters with a body: the same cut, one behind the other */
  const thick = (id, a, b, y0, y1, c, deep, k = 6) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]), nx = -(b[1] - a[1]) / l, nz = (b[0] - a[0]) / l; for (let i = k - 1; i >= 0; i--) { const d = -deep * i / (k - 1), s = i ? 0.45 : 1; put(id, [a[0] + nx * d, a[1] + nz * d], [b[0] + nx * d, b[1] + nz * d], y0, y1, c.map(q => q * s)); } };
  const big = n >= 3 ? blue : red; thick('roof', [19.95, 0.5], [52.25, 0.5], 13.4, 16.86, big, 0.24, 7);
  thick('school', [PORCH.u0 + 0.9, PORCH.face + 3.22], [PORCH.u1 - 0.9, PORCH.face + 3.22], 5.34, 6.12, sky, 0.07, 4); put('small', [65.1, 0.02], [67.3, 0.02], 17.1, 17.6, [0.42, 0.03, 0.03]);
  if (n >= 5) thick('school', [20.05, 0.32], [47.4, 0.32], 8.13, 10.5, blue, 0.12, 4);                                    // (on the ledge under the third floor)
  if (n >= 3) put('cafe', [-3.4, 6.93], [3.4, 6.93], 3.86, 4.92, [0.12, 0.02, 0.02]);
  if (drill(stage)) { const a = PORCH.o0 - 1.35, b = PORCH.o1 + 1.35, f = PORCH.face + 0.03; put('cloth', [a, f], [b, f], 3.42, 4.62, [1, 1, 1], [0, 0.03]); }
  put('board', [27.1, 0.95], [28.5, 1.4], 0.98, 1.96, [1, 1, 1]);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(N), 3)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(T), 2)); g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(C), 3)); g.setIndex(I);
  const m = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ map: t, alphaTest: 0.5, side: THREE.DoubleSide, vertexColors: true, name: 'signs' })); m.name = 'quarter signs'; return m;
}
