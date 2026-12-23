/* What stands on the shelves: packets, tins, bottles, jars, fruit, cartons — of no make: their fronts are drawn here, plain
   words and plain shapes (goods.js `LABELS`), so that a shelf is a shelf and not a row of coloured boxes. */
import * as THREE from 'three';
import { rng } from '../../../engine/tex.js';
import { Sheet, paint } from './kit.js';

const WORDS = [['CRACKERS', '#d8402c', '#fff6df'], ['DRIED MANGO', '#f2a51e', '#7a2a10'], ['GREEN TEA', '#3c8a45', '#f4f7e4'], ['NOODLES', '#e9b52a', '#a01818'], ['CORN CHIPS', '#c9301f', '#ffe27a'], ['COFFEE', '#3a2216', '#f0d9ae'], ['OAT MILK', '#e8e2d2', '#5a7a94'], ['COOKIES', '#2f5fa8', '#fff4d8'],
  ['RICE', '#f0ede2', '#2d6a3c'], ['SOY SAUCE', '#251713', '#e8c25a'], ['SARDINES', '#b42a2a', '#f7e8c8'], ['TUNA', '#1e5f9a', '#ffffff'], ['PEANUTS', '#b8782c', '#fff0cc'], ['CHOCOLATE', '#4a2413', '#e9c98a'], ['SOAP', '#8fd0d8', '#1d4e66'], ['SHAMPOO', '#5a3f8c', '#f2e9ff'],
  ['TISSUE', '#dfeaf2', '#3b78a8'], ['CEREAL', '#f0c12e', '#a3341c'], ['HONEY', '#e0a02a', '#4a2a08'], ['VINEGAR', '#f2efe2', '#9a5a1c'], ['BANANA CHIPS', '#f4d24a', '#4c7a2c'], ['CALAMANSI', '#a9c83a', '#23521c'], ['WAFER', '#c7793a', '#fff2dc'], ['BREAD', '#d9a25c', '#5c3414'],
  ['UBE JAM', '#6b3f98', '#f5e6ff'], ['WATER', '#cfe8f4', '#1f6fa8'], ['LEMON TEA', '#f2d23c', '#8a4a12'], ['PASTA', '#2c4f9e', '#f8d84a'], ['TOMATO', '#c4281c', '#fbf3dc'], ['SPRING ROLL', '#f3e6c4', '#b03a1c'], ['MILK', '#f4f6f8', '#2a62a8'], ['DETERGENT', '#2f8ad0', '#ffef5a']];
let sheet = null; const LAB = [];
/** the sheet of labels: one picture for every packet in the park */
export function labels() {
  if (sheet) return sheet; sheet = new Sheet('goods', 1024); const R = rng(77);
  WORDS.forEach(([w, bg, fg], i) => LAB.push(sheet.add(w, 120, 118, (g, W, H) => {
    const q = g.createLinearGradient(0, 0, W, H); q.addColorStop(0, bg); q.addColorStop(1, shadeOf(bg, 0.78)); g.fillStyle = q; g.fillRect(-1, -1, W + 2, H + 2); g.fillStyle = fg; g.globalAlpha = 0.9;
    const k = i % 5; if (k === 0) { g.beginPath(); g.arc(W / 2, H * 0.66, W * 0.25, 0, 7); g.fill(); } else if (k === 1) { g.fillRect(0, H * 0.52, W, H * 0.1); g.fillRect(0, H * 0.68, W, H * 0.05); } else if (k === 2) { g.beginPath(); g.moveTo(W * 0.2, H * 0.94); g.lineTo(W * 0.5, H * 0.46); g.lineTo(W * 0.8, H * 0.94); g.fill(); } else if (k === 3) { for (let j = 0; j < 7; j++) { g.beginPath(); g.ellipse(W * (0.18 + R() * 0.64), H * (0.55 + R() * 0.33), 8 + R() * 7, 6 + R() * 5, R() * 3, 0, 7); g.fill(); } } else { g.beginPath(); g.ellipse(W / 2, H * 0.68, W * 0.36, H * 0.17, -0.3, 0, 7); g.fill(); }
    g.globalAlpha = 1; g.font = `900 ${w.length > 9 ? 17 : w.length > 6 ? 21 : 27}px Arial, Helvetica, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineWidth = 4; g.strokeStyle = bg; g.strokeText(w, W / 2, H * 0.27, W * 0.94); g.fillText(w, W / 2, H * 0.27, W * 0.94); g.fillStyle = 'rgba(255,255,255,0.14)'; g.fillRect(0, 0, W * 0.12, H);
  })));
  return sheet;
}
function shadeOf(c, f) { const n = parseInt(c.slice(1), 16); return `rgb(${(n >> 16 & 255) * f | 0},${(n >> 8 & 255) * f | 0},${(n & 255) * f | 0})`; }
const tint = i => WORDS[i % WORDS.length][1];

/** a row of packets along x from x0 to x1, their fronts at z (facing −z, or +z when `back`), standing on y: kind 'box' | 'bag' | 'tin' | 'bottle' | 'jar' | 'mix'; h the room above */
export function row(b, x0, x1, y, z, kind, R, o = {}) {
  const S = labels(), sg = o.back ? 1 : -1, H = o.h || 0.3; let x = x0, i = (R() * 997) | 0;
  while (x < x1 - 0.05) {
    const k = kind === 'mix' ? ['box', 'bag', 'tin', 'bottle', 'jar', 'box'][(R() * 6) | 0] : kind, n = 2 + (R() * 3 | 0); i = (R() * WORDS.length) | 0;
    for (let q = 0; q < n && x < x1 - 0.05; q++) {
      if (R() < 0.05) { x += 0.08; continue; } const L = LAB[i % LAB.length], c = tint(i);
      if (k === 'box' || k === 'bag') { const w = (k === 'box' ? 0.1 : 0.14) + R() * 0.03, h = Math.min(H - 0.03, (k === 'box' ? 0.17 : 0.2) + (i % 4) * 0.025), d = k === 'box' ? 0.2 : 0.16; b.box(paint(c, 'satin'), x, y, z, x + w, y + h, z - sg * d); b.sign(S, L, x + w / 2, y + h / 2, z + sg * 0.002, w * 0.98, h * 0.98, o.back ? 180 : 0); x += w + 0.008; }
      else if (k === 'tin') { const r = 0.036; b.cyl(paint('#c9ccce', 'metal'), x + r, y, z - sg * r, r, 0.1, { seg: 10 }); wrap(b, S, L, x + r, y + 0.008, z - sg * r, r + 0.001, 0.084, sg); if (R() < 0.6) { b.cyl(paint('#c9ccce', 'metal'), x + r, y + 0.1, z - sg * r, r, 0.1, { seg: 10 }); wrap(b, S, L, x + r, y + 0.108, z - sg * r, r + 0.001, 0.084, sg); } x += 2 * r + 0.006; }
      else if (k === 'bottle') { const r = 0.034, col = o.drink ? ['#4f8f3a', '#c9a23a', '#7a2a18', '#d9e6ea', '#d8772a', '#3b74b4'][i % 6] : c; b.lathe(paint(col, 'gloss'), [[0, 0], [r, 0.004], [r, 0.15], [r * 0.45, 0.2], [r * 0.4, 0.222], [0, 0.222]], x + r, y, z - sg * r, { seg: 9 }); b.cyl(paint(['#e9e9e6', '#c9301f', '#2f6fb0', '#2f7d3a'][i % 4], 'satin'), x + r, y + 0.21, z - sg * r, r * 0.46, 0.022, { seg: 8 }); wrap(b, S, L, x + r, y + 0.05, z - sg * r, r + 0.001, 0.07, sg); x += 2 * r + 0.007; }
      else { const r = 0.04; b.cyl(paint(c, 'gloss'), x + r, y, z - sg * r, r, 0.12, { seg: 10 }); b.cyl(paint('#d8b23a', 'metal'), x + r, y + 0.12, z - sg * r, r * 0.94, 0.022, { seg: 10 }); wrap(b, S, L, x + r, y + 0.02, z - sg * r, r + 0.001, 0.08, sg); x += 2 * r + 0.008; }
    }
    x += 0.012;
  }
}
/** a label round the front half of a tin or a bottle */
function wrap(b, S, L, x, y, z, r, h, sg) {
  const g = new THREE.CylinderGeometry(r, r, h, 8, 1, true, sg < 0 ? Math.PI * 0.62 : -Math.PI * 0.38, Math.PI * 0.76), uv = g.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, L.u0 + (L.u1 - L.u0) * uv.getX(i), L.v0 + (L.v1 - L.v0) * uv.getY(i)); g.translate(x, y + h / 2, z); b.geo(S.mat, g, { cast: false });
}
/** a double-sided shelf of steel along x: boards at each height, stocked on both sides */
export function gondola(b, x0, x1, z, R, o = {}) {
  const lv = o.levels || [0.12, 0.5, 0.86, 1.2], kinds = o.kinds || ['bag', 'box', 'tin', 'mix'], c = paint('#e2e3e0', 'satin'), d = o.deep || 0.38, top = lv[lv.length - 1] + 0.3;
  b.box(c, x0, 0, z - 0.02, x1, top, z + 0.02); b.solid(x0, 0, z - d - 0.03, x1, top, z + d + 0.03); for (const x of [x0, x1 - 0.03]) b.box(c, x, 0, z - d, x + 0.03, top, z + d);
  lv.forEach((y, i) => { b.box(c, x0, y - 0.03, z - d, x1, y, z + d); for (const s of [-1, 1]) { b.box(paint('#d9432f', 'satin'), x0, y - 0.045, z + s * d - (s > 0 ? 0 : 0.012), x1, y - 0.005, z + s * d + (s > 0 ? 0.012 : 0)); if (s < 0 || !o.oneSide) row(b, x0 + 0.05, x1 - 0.05, y, z + s * (d - 0.03), kinds[(i + (s > 0 ? 1 : 0)) % kinds.length], R, { back: s > 0, h: (lv[i + 1] || top) - y }); } });
}
/** upright coolers with glass doors along x, their fronts at z facing −z: n doors, lit within */
export function coolers(b, x0, n, z, env, R, o = {}) {
  const w = 0.72, H = 2.05, dk = paint('#2a2c2f', 'satin'), x1 = x0 + n * w; b.box(dk, x0, 0, z + 0.62, x1, H + 0.25, z + 0.7); b.box(paint('#e9ebec', 'satin'), x0, H, z, x1, H + 0.25, z + 0.62); b.box(dk, x0, 0, z, x1, 0.14, z + 0.62); b.solid(x0, 0, z - 0.03, x1, H, z + 0.7);
  for (let i = 0; i <= n; i++) b.box(dk, x0 + i * w - 0.025, 0.14, z, x0 + i * w + 0.025, H, i % n ? z + 0.05 : z + 0.62); b.quad(env.lamp('#eef6ff', 1.25, 0.8, 0.85), '-z', (x0 + x1) / 2, 1.1, z + 0.6, x1 - x0, 1.86, { cast: false });
  for (let i = 0; i < n; i++) { const a = x0 + i * w; for (let j = 0; j < 5; j++) { const y = 0.2 + j * 0.36; b.box(paint('#c9cdd0', 'satin'), a + 0.03, y - 0.012, z + 0.09, a + w - 0.03, y, z + 0.55); row(b, a + 0.05, a + w - 0.05, y, z + 0.12, o.kind || 'bottle', R, { h: 0.32, drink: true }); } b.box(paint('#c3c7c9', 'metal'), a + w - 0.075, 0.7, z - 0.035, a + w - 0.055, 1.5, z - 0.015); }
  b.quad(env.glass, '-z', (x0 + x1) / 2, 1.08, z + 0.01, x1 - x0, 1.9, { cast: false });
}
