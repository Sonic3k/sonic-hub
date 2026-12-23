/* What IT Park is made of: the pictures its surfaces wear, all drawn here on canvases (no photograph is used), and the
   materials that wear them. Every material of the hand-built park is made by `mk`, which also gives it the park's own
   light (light.js): how much of the sky each spot sees, and what the lamps of the evening throw on it.
   Sizes in the comments: what one repeat of a picture stands for on the ground. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../../engine/tex.js';
import { underPark } from './light.js';

const cache = new Map(), once = (k, f) => { let v = cache.get(k); if (!v) cache.set(k, v = f()); return v; };
/** a material of the park, made once by its name */
export const mk = (name, f) => once('m ' + name, () => { const m = f(); m.name = name; if (m.transparent && m.side === THREE.DoubleSide) m.forceSinglePass = true; return m.isShaderMaterial || m.isMeshBasicMaterial ? m : underPark(m); });
const std = o => new THREE.MeshStandardMaterial({ roughness: 0.9, ...o });

/* ── drawing ── */
const grain = (g, w, h, R, n, a, light = 0.5) => { for (let i = 0; i < n; i++) { g.fillStyle = `rgba(${R() < light ? '255,255,255' : '0,0,0'},${(R() * a).toFixed(3)})`; const s = 1 + R() * 1.6; g.fillRect(R() * w, R() * h, s, s); } };
/** soft blots that run on over the picture's edges, so that it repeats */
const blots = (g, w, h, R, n, col, a, r0, r1) => {
  for (let i = 0; i < n; i++) {
    const x = R() * w, y = R() * h, r = r0 + R() * (r1 - r0), k = a * (0.4 + R() * 0.6);
    for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) {
      if (x + dx + r < 0 || x + dx - r > w || y + dy + r < 0 || y + dy - r > h) continue;
      const q = g.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, r); q.addColorStop(0, `rgba(${col},${k.toFixed(3)})`); q.addColorStop(1, `rgba(${col},0)`); g.fillStyle = q; g.fillRect(x + dx - r, y + dy - r, 2 * r, 2 * r);
    }
  }
};
const crack = (g, R, x, y, len, w, col) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(x, y); let a = R() * 6.28; for (let k = 0; k < len; k++) { a += (R() - 0.5) * 1.1; x += Math.cos(a) * 9; y += Math.sin(a) * 9; g.lineTo(x, y); } g.stroke(); };
/** streaks where the rain runs down a wall */
const streaks = (g, w, h, R, n, col, a) => { for (let i = 0; i < n; i++) { const x = R() * w, y0 = R() * h * 0.5, L = h * (0.2 + R() * 0.7), s = 1 + R() * 7, q = g.createLinearGradient(0, y0, 0, y0 + L); q.addColorStop(0, `rgba(${col},${(a * (0.3 + R() * 0.7)).toFixed(3)})`); q.addColorStop(1, `rgba(${col},0)`); g.fillStyle = q; g.fillRect(x, y0, s, L); } };
const grey = (v, k = 0) => `rgb(${Math.round(v + k)},${Math.round(v)},${Math.round(v - k)})`;

/** cladding: a sheet of nx × ny panels, each a shade of its own, dark joints with a lit edge under them */
export const panelsTex = (base, joint, nx, ny, spread, seed) => once(`panels${base}${nx}${ny}${seed}`, () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(seed), c = new THREE.Color(base), pw = w / nx, ph = h / ny, j = Math.max(1.6, Math.min(pw, ph) * 0.013);
  for (let i = 0; i < nx; i++) for (let k = 0; k < ny; k++) {
    const f = 1 + (R() - 0.5) * spread, x = i * pw, y = k * ph; g.fillStyle = `rgb(${[c.r, c.g, c.b].map(v => Math.round(255 * Math.min(1, Math.pow(v, 1 / 2.2) * f))).join(',')})`; g.fillRect(x, y, pw + 1, ph + 1);
    const q = g.createLinearGradient(x, y, x + pw * 0.4, y + ph); q.addColorStop(0, 'rgba(255,255,255,0.05)'); q.addColorStop(1, 'rgba(0,0,0,0.05)'); g.fillStyle = q; g.fillRect(x, y, pw, ph);
  }
  streaks(g, w, h, R, 60, '60,62,58', 0.035); blots(g, w, h, R, 22, '40,44,44', 0.035, 30, 140);
  g.fillStyle = joint; for (let i = 0; i <= nx; i++) g.fillRect(i * pw - j / 2, 0, j, h); for (let k = 0; k <= ny; k++) g.fillRect(0, k * ph - j / 2, w, j);
  g.fillStyle = 'rgba(255,255,255,0.16)'; for (let k = 0; k <= ny; k++) g.fillRect(0, k * ph + j / 2, w, 1); for (let i = 0; i <= nx; i++) g.fillRect(i * pw + j / 2, 0, 1, h);
}));
/** old concrete: pale, stained, pitted; cracks when asked · 1.6 m */
export const concTex = (base = '#b9b5a8', seed = 3, cracks = 5) => once('conc' + base + seed, () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  blots(g, w, h, R, 60, '255,250,236', 0.05, 30, 130); blots(g, w, h, R, 60, '84,76,60', 0.05, 24, 110); blots(g, w, h, R, 10, '60,62,48', 0.1, 6, 30);
  grain(g, w, h, R, 9000, 0.12); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(40,38,32,${(0.15 + R() * 0.3).toFixed(2)})`; g.beginPath(); g.arc(R() * w, R() * h, 0.6 + R() * 1.5, 0, 7); g.fill(); }
  for (let i = 0; i < cracks; i++) crack(g, R, R() * w, R() * h, 8 + R() * 22, 0.7 + R() * 0.8, 'rgba(48,44,36,0.55)');
}));
/** white-painted plaster that has stood in the rain: grey runs, bare spots · 2 m */
export const plasterTex = (base = '#e4e4e6', seed = 4, worn = 1) => once('plaster' + base + seed + worn, () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(seed); g.fillStyle = base; g.fillRect(0, 0, w, h);
  blots(g, w, h, R, 50, '120,124,128', 0.06 * worn, 40, 200); streaks(g, w, h, R, 150, '88,90,92', 0.085 * worn); streaks(g, w, h, R, 26, '60,58,52', 0.13 * worn); grain(g, w, h, R, 9000, 0.05);
  for (let i = 0; i < 12 * worn; i++) crack(g, R, R() * w, R() * h, 6 + R() * 16, 0.6, 'rgba(80,80,78,0.35)');
}));
/** crushed grey stone, as laid beside the low wall · 1 m */
export const gravelTex = (dark = 1) => once('gravel' + dark, () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(31); g.fillStyle = '#33363a'; g.fillRect(0, 0, w, h);
  for (let layer = 0; layer < 3; layer++) for (let i = 0; i < 2100; i++) {
    const x = R() * w, y = R() * h, r = (7 + R() * 14) * (layer === 2 ? 0.85 : 1), n = 5 + (R() * 3 | 0), a0 = R() * 6.28, v = (52 + layer * 26 + R() * 46) * dark, pts = Array.from({ length: n }, (_, k) => { const a = a0 + k / n * 6.283, q = r * (0.7 + R() * 0.4); return [Math.cos(a) * q, Math.sin(a) * q * 0.8]; });
    for (const dx of x < 40 ? [0, w] : x > w - 40 ? [0, -w] : [0]) for (const dy of y < 40 ? [0, h] : y > h - 40 ? [0, -h] : [0]) {
      const p = (o, c) => { g.fillStyle = c; g.beginPath(); pts.forEach(([a, b], k) => g[k ? 'lineTo' : 'moveTo'](x + dx + a + o, y + dy + b + o)); g.closePath(); g.fill(); };
      p(2.6, 'rgba(10,11,13,0.6)'); p(0, `rgb(${v * 0.97 | 0},${v | 0},${v * 1.05 | 0})`); g.save(); g.clip(); g.fillStyle = 'rgba(255,255,255,0.13)'; g.beginPath(); g.ellipse(x + dx - r * 0.3, y + dy - r * 0.35, r * 0.6, r * 0.4, 0.6, 0, 7); g.fill(); g.restore();
    }
  }
}));
/** a lawn cut now and then: blades, clover, yellow and thin spots · 1.5 m */
export const lawnTex = (seed = 8) => once('lawn' + seed, () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(seed); g.fillStyle = '#525730'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 50, '96,86,54', 0.35, 30, 130); blots(g, w, h, R, 40, '40,58,24', 0.4, 30, 120);
  for (let layer = 0; layer < 3; layer++) for (let i = 0; i < 9000; i++) {
    const x = R() * w, y = R() * h, a = R() * 6.28, L = 8 + R() * 17, k = 0.55 + layer * 0.2 + R() * 0.25, dry = R() < 0.13;
    g.strokeStyle = dry ? `rgba(${170 * k | 0},${156 * k | 0},${92 * k | 0},0.8)` : `rgba(${(106 + R() * 38) * k | 0},${(123 + R() * 26) * k | 0},${(64 + R() * 30) * k | 0},0.85)`; g.lineWidth = 1.4 + R() * 1.3;
    g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * L * 0.5, y + Math.sin(a) * L * 0.5 - 3, x + Math.cos(a) * L, y + Math.sin(a) * L); g.stroke();
  }
}));
/** the garden's earth: trodden, grey-brown, small stones and bits of leaf · 2 m */
export const earthTex = () => once('earth', () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(12); g.fillStyle = '#8d887b'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 90, '172,166,150', 0.2, 30, 170); blots(g, w, h, R, 90, '88,78,64', 0.2, 20, 130); grain(g, w, h, R, 26000, 0.2);
  for (let i = 0; i < 1500; i++) { const v = 90 + R() * 110; g.fillStyle = `rgba(${v | 0},${v * 0.93 | 0},${v * 0.82 | 0},0.7)`; g.beginPath(); g.ellipse(R() * w, R() * h, 1 + R() * 3.4, 1 + R() * 2.4, R() * 3, 0, 7); g.fill(); }
  for (let i = 0; i < 420; i++) { g.save(); g.translate(R() * w, R() * h); g.rotate(R() * 6.28); g.fillStyle = ['rgba(118,82,44,0.75)', 'rgba(150,112,62,0.7)', 'rgba(86,66,42,0.75)', 'rgba(96,104,52,0.6)'][R() * 4 | 0]; g.beginPath(); g.ellipse(0, 0, 4 + R() * 9, 2 + R() * 3.4, 0, 0, 7); g.fill(); g.restore(); }
}));
/** the arcade's floor: large matt grey tiles, fine joints · 2.4 m (4 × 2 tiles of 60 × 120 cm) */
export const bigTileTex = (base = '#84878a', nx = 2, ny = 4, seed = 9) => once('bigtile' + base + nx + ny, () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(seed), c = new THREE.Color(base), s = v => Math.round(255 * Math.pow(v, 1 / 2.2)), tw = w / nx, th = h / ny;
  for (let j = 0; j < ny; j++) for (let i = -1; i <= nx; i++) { const f = 0.95 + R() * 0.1; g.fillStyle = `rgb(${Math.min(255, s(c.r) * f) | 0},${Math.min(255, s(c.g) * f) | 0},${Math.min(255, s(c.b) * f) | 0})`; g.fillRect(i * tw + (j % 2 && nx > 1 && nx !== ny ? tw / 2 : 0), j * th, tw, th); }
  blots(g, w, h, R, 90, '255,255,255', 0.045, 12, 90); blots(g, w, h, R, 90, '30,32,36', 0.06, 12, 80); grain(g, w, h, R, 16000, 0.07);
  g.fillStyle = 'rgba(48,50,54,0.55)'; for (let j = 0; j < ny; j++) { g.fillRect(0, j * th - 1, w, 2); for (let i = 0; i <= nx; i++) g.fillRect(i * tw + (j % 2 && nx > 1 && nx !== ny ? tw / 2 : 0) - 1, j * th, 2, th); }
}));
/** a plastered ceiling: white, its boards' joints showing faintly, a water stain here and there · 3.6 m */
export const ceilTex = () => once('ceil', () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(17); g.fillStyle = '#dcdbd8'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 40, '150,146,138', 0.08, 50, 220); blots(g, w, h, R, 5, '130,112,82', 0.1, 14, 50); grain(g, w, h, R, 5000, 0.03);
  g.fillStyle = 'rgba(120,118,114,0.28)'; for (const [x, y, a, b] of [[0, 340, w, 2], [0, 682, w, 2], [0, 1022, w, 2], [300, 0, 2, 340], [810, 340, 2, 342], [420, 682, 2, 342]]) g.fillRect(x, y, a, b);
}));
/** a block paving of small clay-grey pavers, basket or herringbone · 0.8 m */
export const paverTex = (base = '#8d8478', seed = 6, vary = 0.3) => once('paver' + base + vary, () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(seed), c = new THREE.Color(base), s = v => 255 * Math.pow(v, 1 / 2.2), q = w / 8; g.fillStyle = '#4d483f'; g.fillRect(0, 0, w, h);
  const one = (x, y, a, b) => { const f = 1 - vary / 2 + R() * vary; for (const dx of [-w, 0, w]) for (const dy of [-h, 0, h]) { g.fillStyle = `rgb(${s(c.r) * f | 0},${s(c.g) * f | 0},${s(c.b) * f | 0})`; g.fillRect(x + dx + 1.5, y + dy + 1.5, a - 3, b - 3); } };
  for (let j = 0; j < 8; j++) for (let i = 0; i < 8; i++) { const k = ((i - j) % 4 + 4) % 4; if (k === 0) one(i * q, j * q, 2 * q, q); else if (k === 3) one(i * q, j * q, q, 2 * q); }
  grain(g, w, h, R, 9000, 0.12);
}));
/** hexagon grass pavers: concrete rings, dark earth and grass in their holes · 0.9 × 1.04 m */
export const hexTex = () => once('hex', () => canvasTex(512, 592, (g, w, h) => {
  const R = rng(21); g.fillStyle = '#9b988d'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 40, '70,66,56', 0.14, 14, 70); blots(g, w, h, R, 30, '255,252,240', 0.12, 14, 70); grain(g, w, h, R, 9000, 0.12);
  const sx = w / 4, sy = h / 4, r = sx * 0.36, hex = (x, y, q) => { g.beginPath(); for (let k = 0; k < 6; k++) { const a = Math.PI / 6 + k * Math.PI / 3; g[k ? 'lineTo' : 'moveTo'](x + Math.cos(a) * q, y + Math.sin(a) * q); } g.closePath(); };
  for (let j = 0; j <= 4; j++) for (let i = -1; i <= 4; i++) {
    const x = (i + (j % 2 ? 0.5 : 0)) * sx, y = j * sy, k = ((i + 4) % 4) * 7 + (j % 4) * 31, L = rng(k + 3); g.strokeStyle = 'rgba(70,66,58,0.6)'; g.lineWidth = 2; hex(x, y, sx * 0.565); g.stroke();
    g.save(); hex(x, y, r); g.clip(); g.fillStyle = L() < 0.45 ? '#4a4231' : '#46512a'; g.fillRect(x - r, y - r, 2 * r, 2 * r);
    for (let b = 0; b < 26; b++) { const a = L() * 6.28, d = L() * r, m = 0.6 + L() * 0.6, gr = L() < 0.72; g.strokeStyle = gr ? `rgb(${88 * m | 0},${118 * m | 0},${46 * m | 0})` : `rgb(${120 * m | 0},${104 * m | 0},${74 * m | 0})`; g.lineWidth = 1.6; const bx = x + Math.cos(a) * d, by = y + Math.sin(a) * d; g.beginPath(); g.moveTo(bx, by); g.lineTo(bx + (L() - 0.5) * 12, by + (L() - 0.5) * 12); g.stroke(); }
    g.restore(); g.strokeStyle = 'rgba(28,26,20,0.55)'; g.lineWidth = 2.4; hex(x, y, r); g.stroke();
  }
}));
/** grass blocks as they lie before Avida's lobby (IMG_5152 laid flat): octagons 19 cm apart, a square hole on its corner in each and another between every four; earth in the holes, or grass that has grown over them · 0.75 m */
export const gridTex = (grass = 0) => once('grid' + grass, () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(33 + grass), q = w / 4, dia = (x, y, r) => { g.beginPath(); g.moveTo(x, y - r); g.lineTo(x + r, y); g.lineTo(x, y + r); g.lineTo(x - r, y); g.closePath(); }; g.fillStyle = '#8f8d88'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 50, '60,56,48', 0.16, 20, 110); blots(g, w, h, R, 40, '236,234,226', 0.14, 20, 100); grain(g, w, h, R, 24000, 0.16);
  g.strokeStyle = 'rgba(48,44,36,0.8)'; g.lineWidth = 5; for (let k = 0; k <= 4; k++) { g.beginPath(); g.moveTo(k * q, 0); g.lineTo(k * q, h); g.moveTo(0, k * q); g.lineTo(w, k * q); g.stroke(); }
  for (let j = 0; j <= 4; j++) for (let i = 0; i <= 4; i++) for (const o of [0, 0.5]) {
    const x = (i + o) * q, y = (j + o) * q, r = q * (o ? 0.235 : 0.265), L = rng((i % 4) * 7 + (j % 4) * 31 + o * 50 + 3); g.save(); dia(x, y, r + 3); g.fillStyle = 'rgba(214,212,204,0.5)'; g.fill(); dia(x, y, r); g.clip(); g.fillStyle = L() < grass * 0.8 ? '#4b5429' : '#4d4334'; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.fillStyle = 'rgba(14,12,8,0.45)'; g.beginPath(); g.moveTo(x - r, y); g.lineTo(x, y - r); g.lineTo(x + r, y); g.lineTo(x, y - r * 0.55); g.closePath(); g.fill();
    for (let b = 0; b < 26; b++) { const m = 0.6 + L() * 0.6; g.fillStyle = `rgba(${132 * m | 0},${112 * m | 0},${84 * m | 0},0.6)`; g.beginPath(); g.arc(x + (L() - 0.5) * 2 * r, y + (L() - 0.5) * 2 * r, 1 + L() * 4, 0, 7); g.fill(); } g.restore(); }
  if (grass) for (let i = 0; i < 5200 * grass; i++) { const c = (R() * 4 | 0) * q + (R() < 0.5 ? 0 : q / 2), e = (R() * 4 | 0) * q, far = R() < 0.35 ? 1.5 : 0.8, a = R() * 6.28, d = R() * q * 0.3 * far, x = c + Math.cos(a) * d, y = e + (c % q ? q / 2 : 0) + Math.sin(a) * d, m = 0.5 + R() * 0.65, dry = R() < 0.24, t = R() * 6.28, l = 8 + R() * 22; g.strokeStyle = dry ? `rgba(${164 * m | 0},${146 * m | 0},${88 * m | 0},0.85)` : `rgba(${104 * m | 0},${136 * m | 0},${50 * m | 0},0.9)`; g.lineWidth = 1.8 + R() * 1.6; for (const ox of [0, w, -w]) for (const oy of [0, h, -h]) { if (x + ox < -30 || x + ox > w + 30 || y + oy < -30 || y + oy > h + 30) continue; g.beginPath(); g.moveTo(x + ox, y + oy); g.quadraticCurveTo(x + ox + Math.cos(t) * l * 0.5, y + oy + Math.sin(t) * l * 0.5 - 2, x + ox + Math.cos(t) * l, y + oy + Math.sin(t) * l); g.stroke(); } }
}));
/** small blue glass tiles, 2.5 cm · 0.4 m */
export const mosaicTex = () => once('mosaic', () => canvasTex(512, 512, (g, w, h) => { const R = rng(51), n = 16, q = w / n; g.fillStyle = '#2f4a78'; g.fillRect(0, 0, w, h); for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const v = 0.8 + R() * 0.45, k = R() < 0.16 ? [58, 104, 190] : [34, 66, 158]; g.fillStyle = `rgb(${k[0] * v | 0},${k[1] * v | 0},${Math.min(255, k[2] * v) | 0})`; g.fillRect(i * q + 1.5, j * q + 1.5, q - 3, q - 3); g.fillStyle = 'rgba(255,255,255,0.12)'; g.fillRect(i * q + 3, j * q + 3, q * 0.5, q * 0.24); } blots(g, w, h, R, 14, '210,220,230', 0.1, 20, 90); }));
/** the road: poured concrete, worn by wheels, patched with tar at its joints · 3 m */
export const roadTex = () => once('road', () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(40); g.fillStyle = '#9b9993'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 36, '70,68,62', 0.05, 90, 260); blots(g, w, h, R, 30, '222,219,208', 0.055, 80, 240); grain(g, w, h, R, 34000, 0.12);
  /* the broom's lines, drawn across the way while the concrete was soft (IMG_4820) */
  for (let i = 0; i < 300; i++) { const x = R() * w; g.strokeStyle = `rgba(${R() < 0.6 ? '52,50,46' : '226,223,214'},${(0.03 + R() * 0.07).toFixed(3)})`; g.lineWidth = 0.7 + R() * 1.6; const d = (R() - 0.5) * 8; for (const o of [-w, 0, w]) { g.beginPath(); g.moveTo(x + o, 0); g.quadraticCurveTo(x + o + d, h / 2, x + o, h); g.stroke(); } }
  for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${R() < 0.6 ? '46,44,40' : '216,212,200'},${(0.1 + R() * 0.2).toFixed(2)})`; g.beginPath(); g.arc(R() * w, R() * h, 0.6 + R() * 1.5, 0, 7); g.fill(); }
  for (let i = 0; i < 2; i++) crack(g, R, R() * w, R() * h, 30 + R() * 40, 0.9, 'rgba(40,38,34,0.42)'); blots(g, w, h, R, 4, '34,32,30', 0.16, 8, 30);
}));
/** asphalt gone grey · 2 m */
export const tarTex = () => once('tar', () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(41); g.fillStyle = '#5b5c5c'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 60, '30,30,32', 0.14, 40, 200); blots(g, w, h, R, 50, '150,148,142', 0.1, 30, 160); grain(g, w, h, R, 60000, 0.22);
  for (let i = 0; i < 4; i++) crack(g, R, R() * w, R() * h, 30 + R() * 40, 1.2, 'rgba(22,22,24,0.6)');
}));
/** boards: planks along U with their gaps · 1.2 m (six boards) */
export const boardsTex = (base = '#8a6a48', n = 6, seed = 5) => once('boards' + base + n, () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(seed), c = new THREE.Color(base), s = v => 255 * Math.pow(v, 1 / 2.2), q = h / n;
  for (let i = 0; i < n; i++) {
    const f = 0.82 + R() * 0.32; g.fillStyle = `rgb(${Math.min(255, s(c.r) * f) | 0},${Math.min(255, s(c.g) * f) | 0},${Math.min(255, s(c.b) * f) | 0})`; g.fillRect(0, i * q, w, q);
    for (let k = 0; k < 40; k++) { const y = i * q + R() * q; g.strokeStyle = `rgba(${R() < 0.7 ? '30,16,8' : '255,230,196'},${(0.05 + R() * 0.13).toFixed(3)})`; g.lineWidth = 0.6 + R() * 1.6; const x = R() * w, L = w * (0.3 + R() * 0.7); g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + L * 0.3, y + (R() - 0.5) * 6, x + L * 0.7, y + (R() - 0.5) * 6, x + L, y); g.stroke(); if (x + L > w) { g.beginPath(); g.moveTo(0, y); g.lineTo(x + L - w, y); g.stroke(); } }
    if (R() < 0.6) { const x = R() * w, y = (i + 0.5) * q; const k = g.createRadialGradient(x, y, 0, x, y, q * 0.16); k.addColorStop(0, 'rgba(40,20,10,0.7)'); k.addColorStop(1, 'rgba(40,20,10,0)'); g.fillStyle = k; g.fillRect(x - q, y - q * 0.5, 2 * q, q); }
    g.fillStyle = 'rgba(14,9,6,0.75)'; g.fillRect(0, i * q - 1.4, w, 2.8);
  }
}));
/** a weave of flat black strips, for the garden's rattan · 0.12 m */
export const weaveTex = (base = '#26272b') => once('weave' + base, () => canvasTex(128, 128, (g, w, h) => {
  const c = new THREE.Color(base), s = v => 255 * Math.pow(v, 1 / 2.2), n = 8, q = w / n; g.fillStyle = '#0a0a0c'; g.fillRect(0, 0, w, h);
  for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const over = (i + j) % 2, f = over ? 1.15 : 0.8; const k = over ? g.createLinearGradient(i * q, 0, (i + 1) * q, 0) : g.createLinearGradient(0, j * q, 0, (j + 1) * q), col = m => `rgb(${s(c.r) * f * m | 0},${s(c.g) * f * m | 0},${s(c.b) * f * m | 0})`; k.addColorStop(0, col(0.6)); k.addColorStop(0.5, col(1.35)); k.addColorStop(1, col(0.6)); g.fillStyle = k; if (over) g.fillRect(i * q, j * q + 1, q, q - 2); else g.fillRect(i * q + 1, j * q, q - 2, q); }
}));
/** a wall of brick · 1 × 0.96 m */
export const brickTex = (base = '#7a5444') => once('brick' + base, () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(14), c = new THREE.Color(base), s = v => 255 * Math.pow(v, 1 / 2.2); g.fillStyle = '#8b857b'; g.fillRect(0, 0, w, h); const nx = 4, ny = 12, bw = w / nx, bh = h / ny;
  for (let j = 0; j < ny; j++) for (let i = -1; i < nx; i++) { const f = 0.7 + R() * 0.55; g.fillStyle = `rgb(${Math.min(255, s(c.r) * f) | 0},${Math.min(255, s(c.g) * f) | 0},${Math.min(255, s(c.b) * f) | 0})`; g.fillRect(i * bw + (j % 2 ? bw / 2 : 0) + 3, j * bh + 3, bw - 6, bh - 6); }
  blots(g, w, h, R, 40, '30,24,20', 0.18, 12, 80); grain(g, w, h, R, 9000, 0.16);
}));
/** sheet metal pierced with rows of holes · 0.6 m */
export const perfoTex = () => once('perfo', () => canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#a9b0ba'; g.fillRect(0, 0, w, h); g.fillStyle = '#2b2f37'; const n = 12, q = w / n; for (let j = 0; j < n; j++) for (let i = 0; i <= n; i++) { g.beginPath(); g.arc((i + (j % 2) / 2) * q, (j + 0.5) * q, q * 0.33, 0, 7); g.fill(); } }));
/** the white cloth of a market tent: folds that run down from its ridge, the seam along the eave, the edge that hangs under it, what the rain has left on it · 3 m along; up: 0 the foot of the hanging edge, .24 the seam, 1 the ridge */
export const tentTex = () => once('tent', () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(71), S = h * 0.76, soft = (x0, y0, x1, y1, W, c, a) => { for (const o of [-w, 0, w]) for (let k = 0; k < 5; k++) { g.strokeStyle = `rgba(${c},${a})`; g.lineWidth = W * (1 - k * 0.19); g.beginPath(); g.moveTo(x0 + o, y0); g.quadraticCurveTo((x0 + x1) / 2 + o + (y1 - y0) * 0.03, (y0 + y1) / 2, x1 + o, y1); g.stroke(); } };
  g.lineCap = 'round'; g.fillStyle = '#e4e5e4'; g.fillRect(0, 0, w, h); blots(g, w, h, R, 40, '150,146,132', 0.09, 40, 190); blots(g, w, h, R, 30, '255,255,255', 0.16, 40, 200);
  for (let i = 0; i < 64; i++) { const x = R() * w, y0 = R() * S * 0.75, l = (0.15 + R() * 0.5) * S, d = (R() - 0.5) * 190; soft(x, y0, x + d, Math.min(S - 6, y0 + l), 14 + R() * 60, R() < 0.5 ? '92,98,108' : '255,255,255', R() < 0.5 ? 0.008 : 0.014); }
  for (let i = 0; i < 26; i++) { const x = i / 26 * w + R() * 18, l = 60 + R() * 190; soft(x, S - 4, x + (R() - 0.5) * 60, S - l, 9 + R() * 22, '78,84,96', 0.011); }
  streaks(g, w, S, R, 46, '116,108,90', 0.06); for (let i = 0; i < 170; i++) { g.fillStyle = `rgba(74,70,60,${(0.08 + R() * 0.16).toFixed(2)})`; g.beginPath(); g.arc(R() * w, R() * S, 0.8 + R() * 2.2, 0, 7); g.fill(); }
  const q = g.createLinearGradient(0, S, 0, h); q.addColorStop(0, 'rgba(60,66,78,0.16)'); q.addColorStop(0.18, 'rgba(255,255,255,0.1)'); q.addColorStop(1, 'rgba(96,90,78,0.26)'); g.fillStyle = q; g.fillRect(0, S, w, h - S); for (let i = 0; i < 44; i++) { const x = R() * w; soft(x, S + 6 + R() * 40, x + (R() - 0.5) * 70, h, 5 + R() * 17, R() < 0.6 ? '70,74,84' : '255,255,255', 0.02); }
  for (const [y, a] of [[S, 0.5], [S + 17, 0.2]]) { g.fillStyle = `rgba(74,80,90,${a})`; g.fillRect(0, y - 1.6, w, 3.4); g.fillStyle = 'rgba(255,255,255,0.5)'; g.fillRect(0, y + 2, w, 2); } for (let x = 0; x < w; x += 9) { g.fillStyle = 'rgba(80,84,92,0.24)'; g.fillRect(x, S + 8, 4.5, 1.6); }
}));
/** wire mesh, cut out · 0.5 m */
export const meshTex = () => once('mesh', () => canvasTex(256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.strokeStyle = '#d8dad6'; g.lineWidth = 2.6; const n = 10; for (let i = 0; i <= n; i++) { g.beginPath(); g.moveTo(i * w / n, 0); g.lineTo(i * w / n, h); g.moveTo(0, i * h / n); g.lineTo(w, i * h / n); g.stroke(); } }));

/* the height each picture stands for (light is high): the ones whose relief shows from close by */
const bumped = (map, k) => ({ map, bumpMap: map, bumpScale: k });

/** one picture for every colour of a stuff: the picture is drawn in its middle colour, and a thing's own colour is laid on its points (so all of it is drawn in one go) */
const tinted = (key, mid, make) => { const by = new Map(), m = new THREE.Color(mid); return (c = mid) => { let v = by.get(c); if (!v) { const q = new THREE.Color(c); by.set(c, v = { isPlain: true, rgb: [q.r / m.r, q.g / m.g, q.b / m.b], uuid: 'park ' + key, userData: {}, get mat() { return mk(key, make); } }); } return v; }; };
const plainPlaster = tinted('plaster', '#e6e7ea', () => std({ map: plasterTex('#e6e7ea', 4, 0.5), vertexColors: true, roughness: 0.86 })), wornPlaster = tinted('worn plaster', '#dfe0e2', () => std({ map: plasterTex('#dfe0e2', 11, 1.5), vertexColors: true, roughness: 0.88 }));
export const P = {
  /** a plain colour is painted on the vertices (kit.js `paint`): these are the shared materials it is filed under */
  matt: () => mk('matt', () => std({ vertexColors: true, roughness: 0.88 })),
  satin: () => mk('satin', () => std({ vertexColors: true, roughness: 0.48 })),
  gloss: () => mk('gloss', () => std({ vertexColors: true, roughness: 0.18 })),
  metal: () => mk('metal', () => std({ vertexColors: true, roughness: 0.34, metalness: 0.45 })),
  /** a pane that gives back the sky, tinted pane by pane; and a shining thing by day (a lit window is a lamp: kit.js) */
  mirror: () => mk('mirror', () => std({ vertexColors: true, roughness: 0.14, metalness: 0.3 })),
  enamelThin: () => mk('enamelThin', () => std({ vertexColors: true, roughness: 0.3, metalness: 0.25, side: THREE.DoubleSide })),
  enamel: () => mk('enamel', () => std({ vertexColors: true, roughness: 0.3, metalness: 0.25 })),
  /** blades and leaves: both their sides are lit as the side that looks up (a leaf lets the light through) */
  leaf: () => mk('leaf', () => { const m = std({ vertexColors: true, roughness: 0.62, side: THREE.DoubleSide }); m.onBeforeCompile = sh => { sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0', '1.0')); }; m.customProgramCacheKey = () => 'cebu blade'; return m; }),
  tent: () => mk('tent', () => std({ map: tentTex(), vertexColors: true, roughness: 0.68, side: THREE.DoubleSide })),
  cloth: () => mk('cloth', () => std({ vertexColors: true, roughness: 0.92, side: THREE.DoubleSide })),
  panelWhite: () => mk('panelWhite', () => std({ map: panelsTex('#d9dfe7', '#7a838d', 4, 6, 0.035, 3), roughness: 0.36, metalness: 0.1 })),
  panelGrey: () => mk('panelGrey', () => std({ map: panelsTex('#6d7f88', '#39434a', 6, 8, 0.1, 5), roughness: 0.4, metalness: 0.15 })),
  panelDark: () => mk('panelDark', () => std({ map: panelsTex('#4f565f', '#20242a', 2, 4, 0.05, 7), roughness: 0.42, metalness: 0.2 })),
  panelTan: () => mk('panelTan', () => std({ map: panelsTex('#8f7a62', '#4b4036', 4, 6, 0.14, 8), roughness: 0.6 })),
  panelCream: () => mk('panelCream', () => std({ map: panelsTex('#c9bfa9', '#7a7263', 3, 5, 0.06, 9), roughness: 0.7 })),
  conc: tinted('conc', '#b4b0a4', () => std({ ...bumped(concTex('#b4b0a4', 21, 5), 1.1), vertexColors: true, roughness: 0.94 })),
  slab: () => mk('slab', () => std({ ...bumped(concTex('#c9bfa9', 6, 5), 1.4), vertexColors: true, roughness: 0.95 })),
  plaster: (c, seed, worn = 1) => (worn > 0.9 ? wornPlaster : plainPlaster)(c),
  /** the shade a thing stands in: black, thinning out to nothing at its edge */
  shade: () => mk('shade', () => { const t = canvasTex(64, 64, (g, w, h) => { const d = g.createImageData(w, h); for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const f = v => { const q = Math.abs(v / 31.5 - 1); return q < 0.45 ? 1 : q >= 1 ? 0 : Math.pow(0.5 + 0.5 * Math.cos((q - 0.45) / 0.55 * Math.PI), 1.3); }, i = (y * w + x) * 4; d.data[i] = d.data[i + 1] = d.data[i + 2] = 255; d.data[i + 3] = 255 * f(x) * f(y); } g.putImageData(d, 0, 0); }, { repeat: false }), m = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, vertexColors: true, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -8 }); m.userData.noCast = true; return m; }),
  pebble: () => mk('pebble', () => std({ ...bumped(gravelTex(1.3), 2.2), color: '#f1e6d8', roughness: 0.97 })),
  gravel: () => mk('gravel', () => std({ ...bumped(gravelTex(), 3), roughness: 0.96 })),
  lawn: () => mk('lawn', () => std({ ...bumped(lawnTex(), 2), vertexColors: true, roughness: 0.97 })),
  earth: () => mk('earth', () => std({ ...bumped(earthTex(), 1.6), vertexColors: true, roughness: 0.98 })),
  courtTile: () => mk('courtTile', () => std({ map: bigTileTex('#8d8d8a', 2, 4, 23), roughness: 0.5 })),
  bigTile: () => mk('bigTile', () => std({ map: bigTileTex('#6f7070'), roughness: 0.36 })),
  shopTile: () => mk('shopTile', () => std({ map: bigTileTex('#5f5c58', 2, 2, 5), roughness: 0.34 })),
  paleTile: () => mk('paleTile', () => std({ map: bigTileTex('#b9b09e', 2, 2, 6), roughness: 0.17 })),
  ceil: () => mk('ceil', () => std({ map: ceilTex(), roughness: 0.95 })),
  paver: (c = '#8d8478') => mk('paver' + c, () => std({ ...bumped(paverTex(c), 1.5), roughness: 0.93 })),
  grid: (grass = 0) => mk('grid' + grass, () => std({ ...bumped(gridTex(grass), 2.4), roughness: 0.96 })),
  mosaic: () => mk('mosaic', () => std({ map: mosaicTex(), roughness: 0.22 })),
  calm: c => mk('calm' + c, () => std({ ...bumped(paverTex(c, 7, 0.13), 1.5), roughness: 0.93 })),
  /** black and white wound round a post: one turn and 12.5 cm a repeat */
  stripe: () => mk('stripe', () => std({ map: canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#1b1c1e'; g.fillRect(0, 0, w, h); g.fillStyle = '#e9e7df'; for (const o of [-1, 0, 1]) { g.beginPath(); g.moveTo(0, (o + 0.0) * h); g.lineTo(w, (o + 1.0) * h); g.lineTo(w, (o + 1.5) * h); g.lineTo(0, (o + 0.5) * h); g.fill(); } }), roughness: 0.5 })),
  hex: () => mk('hex', () => std({ ...bumped(hexTex(), 2.2), roughness: 0.96 })),
  road: () => mk('road', () => std({ map: roadTex(), vertexColors: true, roughness: 0.93 })),
  tar: () => mk('tar', () => std({ map: tarTex(), vertexColors: true, roughness: 0.92 })),
  boards: tinted('boards', '#8a6a48', () => std({ map: boardsTex('#8a6a48', 5), vertexColors: true, roughness: 0.7 })),
  weave: (c = '#26272b') => mk('weave' + c, () => std({ ...bumped(weaveTex(c), 1.2), roughness: 0.55 })),
  brick: (c = '#7a5444') => mk('brick' + c, () => std({ ...bumped(brickTex(c), 1.5), roughness: 0.95 })),
  perfo: () => mk('perfo', () => std({ map: perfoTex(), roughness: 0.5, metalness: 0.2 })),
  wire: () => mk('wire', () => { const m = std({ map: meshTex(), color: '#1c1d20', transparent: true, alphaTest: 0.02, depthWrite: false, side: THREE.DoubleSide, roughness: 0.6, metalness: 0.2 }); m.userData.noCast = true; m.userData.order = 2; return m; }),
  mesh: () => mk('mesh', () => { const m = std({ map: meshTex(), transparent: true, alphaTest: 0.02, depthWrite: false, side: THREE.DoubleSide, roughness: 0.6, metalness: 0.4 }); m.userData.noCast = true; m.userData.order = 2; return m; }),
  /* glass: a shop's clear pane; a frosted one; a dark one that gives back the sky and nothing else */
  glass: () => mk('glass', () => { const m = std({ color: '#cfe0e2', roughness: 0.04, metalness: 0, transparent: true, opacity: 0.13, depthWrite: false }); m.userData.noCast = true; m.userData.order = 3; return m; }),
  smoke: () => mk('smoke', () => { const m = std({ color: '#43475a', roughness: 0.1, metalness: 0.15, transparent: true, opacity: 0.7, depthWrite: false, side: THREE.DoubleSide }); m.userData.noCast = true; m.userData.order = 3; return m; }),
  frost: () => mk('frost', () => { const m = std({ color: '#d9e3e4', roughness: 0.7, transparent: true, opacity: 0.8, depthWrite: false }); m.userData.noCast = true; m.userData.order = 3; return m; }),
  /** the edge of a sheet of glass, seen: greenish; a film stuck on it, warm where the room behind is lit so, or cool; the band at the waist */
  glassEdge: () => mk('glassEdge', () => { const m = std({ color: '#b9d8d2', roughness: 0.05, transparent: true, opacity: 0.2, depthWrite: false }); m.userData.noCast = true; m.userData.order = 3; return m; }),
  film: (c, k) => mk('film' + c + k, () => { const m = std({ color: c, roughness: 0.85, transparent: true, opacity: k, depthWrite: false, side: THREE.DoubleSide }); m.userData.noCast = true; m.userData.order = 4; return m; }),
  skyGlass: () => mk('skyGlass', () => std({ color: '#53636f', roughness: 0.12, metalness: 0.66 })),
  blueGlass: () => mk('blueGlass', () => std({ color: '#4d6177', roughness: 0.14, metalness: 0.62 })),
  darkGlass: () => mk('darkGlass', () => std({ color: '#3a444d', roughness: 0.14, metalness: 0.55 })),
};
