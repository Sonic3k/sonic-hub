/* What he worked with at the oval table and what hung over the desk (IMG_4547 and IMG_4548 of 23/11/2020, IMG_4609 of
   12/12, IMG_2815 of 3/3/2021): his Lenovo laptop, its keys lit blue, its screen the desktop; the two speakers of black
   cloth, almond-shaped, leaning back a little on their silver rings, the red light of the right one; the mouse pad and
   the blue mouse; the leads; an iced coffee from Bánh Mì Kitchen; the café's brown napkin and the receipt, the spoon on
   them; the roll of tissue (IMG_4526); the phone on its stand; the television on its arm, its frame grey, its back deep and
   black. And the pictures they wear: a sheet of prints (lit by the room), the laptop's deck with the light of its keys,
   and a sheet of screens (giving their own light). */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, tube, lathe, card, cloth, soft, slab, hexa, plate } from './shapes.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { part } from '../../engine/kit.js';
import { tissueRoll, lenovo, coffee, tableLate, lockScreen, lockWords, whitePage, chessCall } from './tables.js';

const { W, DESK, TABLE } = P;

/* where each print and screen sits on its sheet (pixels of a 1024 × 1024 sheet; turned into UVs below) */
const PRINT = { pad: [0, 0, 640, 480], label: [512, 928, 1024, 1024], kraft: [640, 0, 1024, 256], receipt: [640, 256, 896, 640], micro: [0, 480, 640, 768], water: [896, 256, 1024, 384], keys: [896, 512, 1024, 640], tea: [512, 768, 656, 928], box: [0, 768, 512, 1024], snack: [656, 648, 912, 912], fridge: [896, 384, 1024, 512], bars: [916, 644, 1024, 924] };
const SCREEN = { laptop: [0, 0, 1024, 576], phone: [0, 592, 208, 1008], router: [224, 600, 352, 616], think: [224, 624, 928, 1020] };
const uvOf = ([x0, y0, x1, y1], S = 1024) => [x0 / S, 1 - y1 / S, x1 / S, 1 - y0 / S];
export const PRINTS = Object.fromEntries(Object.entries(PRINT).map(([k, v]) => [k, uvOf(v)]));
export const SCREENS = Object.fromEntries(Object.entries(SCREEN).map(([k, v]) => [k, uvOf(v)]));
/* the ThinkPad's keyboard, row by row from him: what each key says and how many keys wide it is; the three rows of small ones apart (the arrows) */
const KEYS = [
  [['Fn', 1], ['Ctrl', 1], ['\u229e', 1], ['Alt', 1], ['', 5], ['Alt', 1], ['Prt', 1], ['Ctrl', 1]],
  [['Shift', 2.25], ...[...'ZXCVBNM,./'].map(k => [k, 1]), ['Shift', 2.75]],
  [['Caps', 1.75], ...[..."ASDFGHJKL;'"].map(k => [k, 1]), ['Enter', 2.25]],
  [['Tab', 1.5], ...[...'QWERTYUIOP[]'].map(k => [k, 1]), ['\\', 1.5]],
  [...[...'`1234567890-='].map(k => [k, 1]), ['Back', 2]],
  [['Esc', 1], ...Array.from({ length: 12 }, (_, i) => ['F' + (i + 1), 0.86]), ['Home', 0.92], ['End', 0.92], ['Ins', 0.92], ['Del', 0.92]],
];
const GLYPHS = [...new Set(KEYS.flat().map(k => k[0]).filter(Boolean))];
/** what has been drawn in a part of the sheet, a little out of focus */
const soften = (g, r, px) => { g.filter = `blur(${px}px)`; g.drawImage(g.canvas, r[0], r[1], r[2] - r[0], r[3] - r[1], 0, 0, r[2] - r[0], r[3] - r[1]); g.filter = 'none'; };
const into = (g, r, f) => { g.save(); g.beginPath(); g.rect(r[0], r[1], r[2] - r[0], r[3] - r[1]); g.clip(); g.translate(r[0], r[1]); f(r[2] - r[0], r[3] - r[1]); g.restore(); };

/** the sheet of prints */
export function printsTex() {
  return canvasTex(1024, 1024, (g) => {
    g.fillStyle = '#808080'; g.fillRect(0, 0, 1024, 1024); const R = rng(13);
    /* the pad: brown-black cloth worn at the edges, a green scrollwork over its far right, the name low on the left */
    into(g, PRINT.pad, (w, h) => {
      g.fillStyle = '#1d1815'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '0,0,0' : '120,100,85'},${(R() * 0.16).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 1.4); }
      g.lineCap = 'round';
      /* (scrollwork the width of a thumb: olive discs and leaves printed thin, dark spirals drawn in them; thickest in the far right corner, a second lot below it) */
      const spot = () => { if (R() < 0.68) return [w * (0.6 + 0.38 * Math.pow(R(), 0.8)), h * 0.42 * Math.pow(R(), 1.1)]; const a = R() * 6.28, r = Math.sqrt(R()); return [w * (0.71 + 0.13 * r * Math.cos(a)), h * (0.5 + 0.15 * r * Math.sin(a))]; };
      for (let i = 0; i < 74; i++) { const [x, y] = spot(), r = 11 + R() * 21, near = Math.min(1, Math.max(0.25, 1.15 - Math.hypot((x / w - 0.86) / 0.34, (y / h - 0.16) / 0.42) * 0.7)); g.fillStyle = `rgba(${116 + R() * 18 | 0},${122 + R() * 18 | 0},${58 + R() * 12 | 0},${(near * (0.26 + R() * 0.3)).toFixed(3)})`; g.beginPath(); g.ellipse(x, y, r, r * (0.75 + R() * 0.25), R() * 3, 0, 7); g.fill(); for (let k = 0; k < 2; k++) { const a = R() * 6.28; g.beginPath(); g.ellipse(x + Math.cos(a) * r * 1.25, y + Math.sin(a) * r * 1.25, r * 0.55, r * 0.2, a + 0.9, 0, 7); g.fill(); } }
      for (let i = 0; i < 46; i++) { const [x, y] = spot(), r = 10 + R() * 17, a0 = R() * 6.28, dir = R() < 0.5 ? 1 : -1, n = 40; g.strokeStyle = `rgba(22,22,14,${(0.5 + R() * 0.35).toFixed(2)})`; g.lineWidth = 1.8 + R() * 1.6; g.beginPath(); for (let k = 0; k <= n; k++) { const t = k / n, q = r * (1.15 - 0.95 * t), a = a0 + dir * t * 8.2; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.stroke(); }
      for (let i = 0; i < 4200; i++) { g.fillStyle = `rgba(24,20,17,${(R() * 0.34).toFixed(2)})`; g.fillRect(w * (0.5 + 0.5 * R()), h * 0.72 * R(), 2, 1.6); }
      /* (its maker's name, too small to read in either picture: a row of pale marks, an orange flourish under it) */
      g.fillStyle = 'rgba(150,150,140,0.6)'; g.beginPath(); g.arc(58, h - 96, 7, 0.3, 5.6); g.lineWidth = 2; g.strokeStyle = g.fillStyle; g.stroke(); for (let k = 0; k < 8; k++) g.fillRect(82 + k * 17, h - 103, 6 + (k * 5) % 4, 2.4 + (k % 3) * 4); g.strokeStyle = 'rgba(176,118,84,0.75)'; g.lineWidth = 3; g.beginPath(); for (let k = 0; k <= 60; k++) g.lineTo(186 + k * 1.75, h - 62 + Math.sin(k * 0.95) * 6 * (k < 8 ? 1.6 : 1) - k * 0.05); g.stroke();
      g.strokeStyle = '#0d0b0a'; g.lineWidth = 14; g.strokeRect(4, 4, w - 8, h - 8); g.setLineDash([5, 4]); g.strokeStyle = 'rgba(120,110,100,0.35)'; g.lineWidth = 2; g.strokeRect(11, 11, w - 22, h - 22); g.setLineDash([]);
    });
    /* the cup's patch: black, a loaf drawn in one line, a bar, two lines of white letters (IMG_4609 has a shop's own name there; not these words) */
    into(g, PRINT.label, (w, h) => { g.fillStyle = '#121313'; g.fillRect(0, 0, w, h); g.strokeStyle = g.fillStyle = '#cfc8ba'; g.lineWidth = 3; g.lineCap = 'round'; g.beginPath(); g.ellipse(w * 0.125, h * 0.5, w * 0.085, h * 0.2, -0.25, 0, 7); g.stroke(); for (let k = -1; k <= 1; k++) { g.beginPath(); g.moveTo(w * (0.125 + k * 0.045) - 5, h * 0.42); g.quadraticCurveTo(w * (0.125 + k * 0.045) + 5, h * 0.46, w * (0.125 + k * 0.045) + 1, h * 0.58); g.stroke(); } g.fillRect(w * 0.255, h * 0.14, 3, h * 0.72); g.font = `bold ${Math.round(h * 0.36)}px sans-serif`; g.fillText('BÁNH MÌ', w * 0.29, h * 0.46, w * 0.68); g.fillText('CÀ PHÊ', w * 0.29, h * 0.86, w * 0.6); });
    /* the café's napkin: brown paper, a line of dark brown letters round a sprig (IMG_4547) */
    into(g, PRINT.kraft, (w, h) => {
      g.fillStyle = '#b28a5e'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 3800; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '92,62,34' : '232,204,166'},${(R() * 0.16).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1 + R() * 3, 1); }
      g.save(); g.translate(w * 0.46, h * 0.56); g.rotate(-0.5); g.fillStyle = '#5a2c1c'; g.textAlign = 'center'; g.font = 'bold 36px serif'; g.fillText('coffee & tea', 0, 14); for (const [a, l] of [[-0.6, 26], [0.1, 30], [0.8, 24]]) { g.save(); g.translate(20, -34); g.rotate(a); g.beginPath(); g.ellipse(0, -l * 0.6, l * 0.28, l * 0.6, 0, 0, 7); g.fill(); g.restore(); } g.restore();
      g.strokeStyle = 'rgba(80,50,25,0.35)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, h * 0.3); g.lineTo(w, h * 0.2); g.stroke();
    });
    /* a till's long slip: grey print, line under line, a bar code at its head */
    into(g, PRINT.receipt, (w, h) => { g.fillStyle = '#dedcd6'; g.fillRect(0, 0, w, h); for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '120,118,112' : '255,255,252'},${(R() * 0.1).toFixed(3)})`; g.fillRect(R() * w, R() * h, 3 + R() * 9, 1 + R() * 2); }
      for (let y = 44; y < h - 8; y += 6.2) { if (R() < 0.12) continue; let x = R() < 0.25 ? 46 : 14; g.fillStyle = `rgba(74,74,80,${(0.42 + R() * 0.22).toFixed(2)})`; const end = R() < 0.35 ? w * 0.5 : w - 66; while (x < end) { const l = 5 + R() * 22; g.fillRect(x, y, l, 2.6); x += l + 4; } if (R() < 0.7) g.fillRect(w - 50, y, 36, 2.6); }
      for (let x = 60; x < w - 60;) { const l = 1 + R() * 3.4; g.fillStyle = 'rgba(40,40,46,0.75)'; g.fillRect(x, 10, l, 22); x += l + 1 + R() * 3; } });
    /* the microwave's front: a black door, its window, the panel with the two dials' white marks, the maker's name as pale strokes (IMG_4523) */
    into(g, PRINT.micro, (w, h) => {
      g.fillStyle = '#0b0b0c'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#1b1c1e'; g.beginPath(); g.roundRect(w * 0.17, h * 0.26, w * 0.46, h * 0.44, 6); g.fill(); g.fillStyle = 'rgba(150,160,166,0.12)'; g.fillRect(w * 0.18, h * 0.28, w * 0.44, h * 0.14);
      const gr = g.createLinearGradient(w * 0.7, 0, w * 0.74, 0); gr.addColorStop(0, '#2c2d2f'); gr.addColorStop(0.5, '#8b8d90'); gr.addColorStop(1, '#191a1b'); g.fillStyle = gr; g.fillRect(w * 0.7, h * 0.05, w * 0.035, h * 0.9);
      g.fillStyle = '#d8d8d4'; for (let k = 0; k < 9; k++) { g.save(); g.translate(w * 0.38 + k * 9.6, h * 0.88); g.transform(1, 0, -0.22, 1, 0, 0); g.fillRect(0, -(9 + (k * 7 % 3) * 2), 2.6, 9 + (k * 7 % 3) * 2); if (k % 2) g.fillRect(0, -5, 6, 2.4); g.restore(); }
      for (const y of [0.36, 0.68]) { const cx = w * 0.87, cy = h * y; g.strokeStyle = '#d9d9d6'; g.lineWidth = 2; for (let k = 0; k < 13; k++) { const a = -2.4 + k / 12 * 4.8 - Math.PI / 2; g.beginPath(); g.moveTo(cx + Math.cos(a) * 34, cy + Math.sin(a) * 34); g.lineTo(cx + Math.cos(a) * 41, cy + Math.sin(a) * 41); g.stroke(); } g.fillStyle = '#26272a'; g.beginPath(); g.arc(cx, cy, 27, 0, 7); g.fill(); g.strokeStyle = '#55575a'; g.stroke(); g.fillStyle = '#e4e4e0'; g.fillRect(cx - 2, cy - 25, 4, 15); }
      g.fillStyle = '#b9bab8'; g.font = '11px sans-serif'; g.fillText('POWER', w * 0.835, h * 0.17); g.fillText('TIMER', w * 0.84, h * 0.93);
    });
    /* what is written on the keys, small and pale, eleven to a row (keys: KEYS) */
    into(g, PRINT.keys, (w, h) => { g.fillStyle = '#1b1c1e'; g.fillRect(0, 0, w, h); g.fillStyle = '#c9ccd0'; const c = w / 11; GLYPHS.forEach((t, i) => { g.font = `${t.length > 2 ? 4.4 : t.length > 1 ? 6 : 8.6}px sans-serif`; g.fillText(t, (i % 11) * c + 1.6, Math.floor(i / 11) * c + (t.length > 1 ? 7 : 8.6)); }); });
    /* the label of a bottle of cold tea: greens, some pale letters, a lemon's yellow (IMG_4538 has its edge) */
    into(g, PRINT.tea, (w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#3f9a2c'); gr.addColorStop(0.5, '#4cae2f'); gr.addColorStop(1, '#1f7a34'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#e7f3d8'; for (const x of [10, 82]) { g.font = 'bold 20px sans-serif'; g.fillText('GREEN', x, h * 0.42); g.fillText('TEA', x + 8, h * 0.58); g.fillStyle = '#e9d63b'; g.beginPath(); g.ellipse(x + 26, h * 0.76, 17, 12, -0.4, 0, 7); g.fill(); g.fillStyle = '#e7f3d8'; } });
    into(g, PRINT.water, (w, h) => { g.fillStyle = '#e9eef6'; g.fillRect(0, 0, w, h); g.fillStyle = '#2f3f9c'; g.fillRect(0, h * 0.12, w, h * 0.76); g.fillStyle = '#e8eef9'; g.beginPath(); g.moveTo(w * 0.1, h * 0.7); g.lineTo(w * 0.35, h * 0.35); g.lineTo(w * 0.5, h * 0.55); g.lineTo(w * 0.66, h * 0.3); g.lineTo(w * 0.95, h * 0.7); g.fill(); g.fillStyle = '#c94a86'; g.fillRect(0, h * 0.72, w, h * 0.06); });
    into(g, PRINT.box, (w, h) => { g.fillStyle = '#232c42'; g.fillRect(0, 0, w, h); g.fillStyle = '#4b2338'; g.fillRect(0, 0, w * 0.34, h); g.fillStyle = '#343e6a'; g.fillRect(w * 0.34, 0, w * 0.2, h); g.fillStyle = '#c9ad3a'; g.font = 'bold 108px sans-serif'; g.fillText('1GB', w * 0.58, h * 0.66); g.fillStyle = 'rgba(201,173,58,0.75)'; g.font = 'bold 60px sans-serif'; g.fillText('III', w * 0.09, h * 0.52); g.fillRect(w * 0.37, h * 0.32, w * 0.13, h * 0.12); g.fillStyle = 'rgba(210,214,224,0.5)'; g.fillRect(w * 0.06, h * 0.78, w * 0.8, 12); });
    into(g, PRINT.snack, (w, h) => {                                                          // (ochre foil, a cream label with a bean on it, a yellow band, some dark brushwork: IMG_4538)
      const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#b98a26'); gr.addColorStop(0.35, '#dcab3c'); gr.addColorStop(0.6, '#cb9a30'); gr.addColorStop(1, '#a8781f'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 60; i++) { g.strokeStyle = `rgba(${R() < 0.5 ? '255,232,170' : '70,44,8'},${(R() * 0.28).toFixed(2)})`; g.lineWidth = 1 + R() * 5; g.beginPath(); const x = R() * w, y = R() * h; g.moveTo(x, y); g.lineTo(x + (R() - 0.3) * 90, y + (R() - 0.5) * 60); g.stroke(); }
      g.save(); g.translate(w * 0.43, h * 0.52); g.rotate(0.05); g.fillStyle = '#d9cdb4'; g.fillRect(-w * 0.27, -h * 0.3, w * 0.44, h * 0.62); g.fillStyle = '#d8b13a'; g.fillRect(w * 0.12, -h * 0.3, w * 0.09, h * 0.62); g.fillStyle = '#6b3f22'; g.beginPath(); g.ellipse(-w * 0.17, h * 0.02, w * 0.06, h * 0.12, -0.5, 0, 7); g.fill(); g.fillStyle = '#7d6a4e'; for (let k = 0; k < 7; k++) g.fillRect(-w * 0.06, -h * 0.2 + k * h * 0.06, w * (0.1 + R() * 0.06), 5); g.restore();
      /* (black brushwork across its one end, loops run together as in a word written with a brush: no word) */
      g.strokeStyle = '#1f1811'; g.lineCap = g.lineJoin = 'round'; const X = (a, y) => [w * (0.84 + 0.055 * a), h * y];
      for (const [t, q] of [[11, [[0.9, 0.13], [-0.9, 0.17], [-0.7, 0.24], [0.5, 0.25], [0.7, 0.3], [-0.6, 0.33]]], [9, [[0.3, 0.38], [-0.5, 0.36], [-0.7, 0.42], [0.1, 0.45], [0.5, 0.4], [0.2, 0.37]]], [9, [[0.4, 0.49], [-0.5, 0.47], [-0.6, 0.54], [0.2, 0.55], [0.4, 0.5]]], [11, [[1.1, 0.6], [-0.7, 0.62], [-0.5, 0.67], [0.3, 0.66]]], [9, [[0.5, 0.72], [-0.6, 0.73], [-0.4, 0.79], [0.5, 0.8], [-1.3, 0.86]]]]) { g.lineWidth = t; g.beginPath(); g.moveTo(...X(...q[0])); for (let i = 1; i < q.length - 1; i++) { const [x, y] = X(...q[i]), [x2, y2] = X(...q[i + 1]); g.quadraticCurveTo(x, y, (x + x2) / 2, (y + y2) / 2); } g.lineTo(...X(...q[q.length - 1])); g.stroke(); }
    });
    /* a label's or a luggage strip's bar code: white, dark bars across it, some lines of small print (no letters) */
    into(g, PRINT.bars, (w, h) => { g.fillStyle = '#e6e5e1'; g.fillRect(0, 0, w, h); g.fillStyle = '#3a3b40'; for (let y = 16; y < h * 0.62;) { const l = 2 + (R() * 3 | 0) * 2; g.fillRect(12, y, w - 24, l); y += l + 2 + R() * 5; } g.fillStyle = 'rgba(60,62,70,0.6)'; for (let y = h * 0.7; y < h - 12; y += 11) g.fillRect(14, y, (w - 28) * (0.4 + R() * 0.6), 4); });
    into(g, PRINT.fridge, (w, h) => {                                                         // (a round magnet: a grey tower before blue, a dull red ribbon across, pale below)
      const gr = g.createLinearGradient(0, h * 0.1, 0, h * 0.5); gr.addColorStop(0, '#3c5478'); gr.addColorStop(1, '#8fa9cc'); g.fillStyle = gr; g.fillRect(0, 0, w, h * 0.5); g.fillStyle = '#c4c8c0'; g.fillRect(0, h * 0.5, w, h * 0.5);
      g.fillStyle = '#e6ecf4'; for (const [x, y, r] of [[0.7, 0.36, 0.07], [0.27, 0.4, 0.06], [0.78, 0.42, 0.06]]) { g.beginPath(); g.ellipse(w * x, h * y, w * r * 1.5, h * r * 0.6, 0, 0, 7); g.fill(); }
      g.fillStyle = '#8f9284'; g.beginPath(); g.moveTo(w * 0.38, h * 0.46); g.lineTo(w * 0.42, h * 0.16); g.lineTo(w * 0.48, h * 0.08); g.lineTo(w * 0.55, h * 0.16); g.lineTo(w * 0.58, h * 0.46); g.fill(); g.fillStyle = '#5d6157'; g.fillRect(w * 0.45, h * 0.24, w * 0.06, h * 0.2);
      g.fillStyle = '#8d5a55'; g.fillRect(0, h * 0.45, w, h * 0.115); g.fillStyle = '#c9a29b'; g.fillRect(w * 0.1, h * 0.49, w * 0.8, h * 0.025); g.fillStyle = 'rgba(90,92,84,0.5)'; g.fillRect(w * 0.32, h * 0.66, w * 0.36, h * 0.03); g.fillRect(w * 0.38, h * 0.73, w * 0.24, h * 0.025);
    });
  });
}

/** the laptop's deck, seen from above (the far edge at the top): dark grey, the keys, the pad, the stickers; and the
 *  light its keys give (IMG_4547) */
export function deckTex(lit) {
  const w = 1024, h = 720, k = lit ? 0.625 : 1;                                                          // (a glow has no sharp edges)
  return canvasTex(w * k, h * k, g => {
    g.scale(k, k); g.fillStyle = lit ? '#000' : '#333536'; g.fillRect(0, 0, w, h); const R = rng(3);
    if (!lit) { for (let i = 0; i < 6000; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '0,0,0' : '255,255,255'},${(R() * 0.035).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 1); } }
    const X0 = 66, X1 = w - 58, Y0 = 74, KH = 56, rows = [
      [['Esc', 1], ...['F1', 'F2', 'F3', 'F4', 'F5', 'F6', 'F7', 'F8', 'F9', 'F10', 'F11', 'F12'].map(k => [k, 0.86]), ['Ins', 0.86], ['Del', 0.86], ['', 1], ['', 1], ['', 1], ['', 1]],
      [...'`1234567890-='].map(k => [k, 1]).concat([['Backspace', 1.9], ['Num', 1], ['/', 1], ['*', 1], ['-', 1]]),
      [['Tab', 1.45], ...[...'QWERTYUIOP[]'].map(k => [k, 1]), ['\\', 1.45], ['7', 1], ['8', 1], ['9', 1], ['+', 1]],
      [['Caps', 1.7], ...[...'ASDFGHJKL;\''].map(k => [k, 1]), ['Enter', 2.2], ['4', 1], ['5', 1], ['6', 1], ['', 1]],
      [['Shift', 2.2], ...[...'ZXCVBNM,./'].map(k => [k, 1]), ['Shift', 2.7], ['1', 1], ['2', 1], ['3', 1], ['Ent', 1]],
      [['Ctrl', 1.2], ['Fn', 1], ['\u229e', 1], ['Alt', 1], ['', 5.3], ['Alt', 1], ['Ctrl', 1], ['<', 1], ['v', 1], ['>', 1.35], ['0', 2], ['.', 1], ['', 1]]];
    rows.forEach((row, r) => {
      const tot = row.reduce((s, k) => s + k[1], 0), u = (X1 - X0) / tot, y = Y0 + (r ? 34 + (r - 1) * KH : 0), kh = r ? KH - 7 : 27; let x = X0;
      for (const [t, k] of row) {
        const ww = u * k - 6;
        if (lit) { g.strokeStyle = 'rgba(30,140,255,0.95)'; g.lineWidth = 4.5; g.beginPath(); g.roundRect(x - 0.5, y + 1.5, ww + 1, kh + 1.5, 5); g.stroke(); g.fillStyle = '#030406'; g.beginPath(); g.roundRect(x, y, ww, kh, 5); g.fill(); g.fillStyle = 'rgba(120,205,255,0.85)'; }
        else { g.fillStyle = '#0c0d0e'; g.beginPath(); g.roundRect(x - 1.5, y - 1.5, ww + 3, kh + 4, 6); g.fill(); g.fillStyle = '#1b1c1e'; g.beginPath(); g.roundRect(x, y, ww, kh, 5); g.fill(); g.fillStyle = 'rgba(200,225,240,0.85)'; }
        g.font = `${r ? (t.length > 1 ? 13 : 19) : 11}px sans-serif`; g.fillText(t, x + 6, y + (r ? (t.length > 1 ? kh - 9 : 21) : 17)); x += u * k;
      }
    });
    if (!lit) {
      g.fillStyle = '#26282a'; g.fillRect(110, 10, w - 220, 40); g.fillStyle = '#3fd0a4'; g.fillRect(w * 0.72, 22, 92, 20);
      g.strokeStyle = 'rgba(12,12,13,0.8)'; g.lineWidth = 3; g.beginPath(); g.roundRect(292, 452, 312, 214, 8); g.stroke(); g.fillStyle = '#303233'; g.fill();
      g.fillStyle = '#ececea'; g.fillRect(70, 560, 40, 40); g.fillStyle = '#2f7fd0'; g.beginPath(); g.roundRect(62, 622, 58, 48, 5); g.fill(); g.fillStyle = '#dfe9f4'; g.fillRect(68, 628, 46, 26); g.fillStyle = '#6fb52c'; g.fillRect(132, 622, 52, 22); g.fillStyle = '#191a1b'; g.fillRect(132, 644, 52, 26);
      g.fillStyle = '#17181a'; g.fillRect(742, 584, 188, 24); g.fillStyle = '#f0f0ee'; for (let k = 0; k < 17; k++) if (k !== 7 && k !== 12) g.fillRect(752 + k * 9.6, 592, 6.5, k % 3 ? 7 : 10); g.fillStyle = '#c4c9cd'; g.fillRect(742, 608, 188, 60); g.strokeStyle = '#4b5055'; g.lineWidth = 2.5; for (const x of [776, 836, 896]) { g.beginPath(); g.arc(x, 632, 13, 0, 7); g.stroke(); g.fillStyle = '#5a6066'; g.fillRect(x - 17, 652, 34, 4); }
      g.fillStyle = '#1f8fd6'; g.fillRect(944, 610, 34, 80); g.save(); g.translate(967, 682); g.rotate(-Math.PI / 2); g.fillStyle = '#eef6fc'; for (let k = 0; k < 6; k++) g.fillRect(4 + k * 10, -12, 6.5, k ? 8 : 12); g.restore();
    }
  }, { repeat: false });
}

/** the sheet of screens */
export function screensTex(now) {
  return canvasTex(1024, 1024, (g) => {
    g.fillStyle = '#000'; g.fillRect(0, 0, 1024, 1024);
    if (now.table === 'winter') { into(g, SCREEN.laptop, (w, h) => { lockScreen(g, w, h); soften(g, SCREEN.laptop, 1.6); lockWords(g, w, h); }); into(g, SCREEN.think, (w, h) => chessCall(g, w, h)); }
    else if (now.table === 'late') into(g, SCREEN.laptop, (w, h) => whitePage(g, w, h));
    else          // the desktop: near black, two columns of icons with their names, the bar along the bottom with its search box
    into(g, SCREEN.laptop, (w, h) => {
      const gr = g.createRadialGradient(w * 0.7, h * 0.85, 40, w * 0.6, h * 0.6, w * 0.7); gr.addColorStop(0, '#14121f'); gr.addColorStop(0.5, '#0a0a0e'); gr.addColorStop(1, '#070708'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      const icons = [['#dfe6ea', '#4a90c9'], ['#9ed04b', '#f3f3ee'], ['#c5282b', '#f6e9e9'], ['#18a5e8', '#ffffff'], ['#f07422', '#6a3bc0'], ['#f2c61f', '#4a3a08'], ['#e8483b', '#4cae50'], ['#7a8894', '#2f6fc0'], ['#eef0f2', '#8b939b'], null, ['#1b86d8', '#46c98d'], null, ['#c2442f', '#f1b13b'], null, ['#2d6fd0', '#e8e8e8'], null];
      icons.forEach((c, i) => { if (!c) return; const x = 22 + (i % 2) * 52, y = 18 + (i >> 1) * 62; g.fillStyle = c[0]; g.beginPath(); g.roundRect(x, y, 27, 27, i === 3 || i === 4 || i === 6 || i === 10 ? 13 : 4); g.fill(); g.fillStyle = c[1]; g.beginPath(); g.arc(x + 13.5, y + 13.5, 6.5, 0, 7); g.fill(); g.fillStyle = 'rgba(240,243,246,0.85)'; g.fillRect(x - 4, y + 32, 35, 3); if (i % 3 === 0) g.fillRect(x + 2, y + 38, 22, 3); });
      g.fillStyle = '#17191d'; g.fillRect(0, h - 26, w, 26); g.fillStyle = '#e9edf0'; for (const [dx, dy] of [[0, 0], [7, 0], [0, 7], [7, 7]]) g.fillRect(14 + dx, h - 20 + dy, 6, 6);
      g.fillStyle = '#eceff1'; g.fillRect(44, h - 23, 208, 20); g.fillStyle = '#7c848b'; g.font = '11px sans-serif'; g.fillText('Type here to search', 62, h - 9);
      ['#e9edf0', '#cfd6db', '#2f9be0', '#f0c65a', '#f4f4f0', '#2b7fd8'].forEach((c, i) => { g.fillStyle = c; g.fillRect(268 + i * 32, h - 20, 14, 14); }); g.fillStyle = 'rgba(235,238,241,0.9)'; g.font = '10px sans-serif'; g.fillText('10:39', w - 74, h - 15); g.fillText('23/11/2020', w - 88, h - 4);
    });
    /* the phone: a video call, somebody in red against a pale wall, a small picture in the corner (IMG_2815; no likeness) */
    into(g, SCREEN.phone, (w, h) => {
      const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#d6d8d6'); gr.addColorStop(1, '#a59f95'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#8f8a82'; g.fillRect(0, h * 0.3, w * 0.22, h); const e = (c, x, y, a, b) => { g.fillStyle = c; g.beginPath(); g.ellipse(w * x, h * y, a, b, 0, 0, 7); g.fill(); };
      e('#8a2529', 0.52, 0.98, 104, 118); e('#7a2024', 0.36, 1.0, 40, 96); e('#c59a80', 0.51, 0.7, 20, 34); e('#231b18', 0.5, 0.51, 47, 66); e('#cfa389', 0.51, 0.55, 33, 45); e('#231b18', 0.5, 0.42, 40, 25); soften(g, SCREEN.phone, 9); g.fillStyle = '#3a3532'; g.fillRect(w - 62, 34, 46, 78); g.fillStyle = '#c9a48c'; g.beginPath(); g.ellipse(w - 39, 76, 9, 12, 0, 0, 7); g.fill(); soften(g, SCREEN.phone, 2.5); g.fillStyle = '#14181c'; g.beginPath(); g.roundRect(w * 0.28, -6, w * 0.44, 24, 10); g.fill(); g.fillStyle = 'rgba(255,255,255,0.9)'; g.fillRect(w * 0.34, h - 10, w * 0.32, 4);
    });
    into(g, SCREEN.router, (w, h) => { for (let i = 0; i < 6; i++) { g.fillStyle = i < 4 ? '#58d36a' : '#2f8be8'; g.fillRect(6 + i * 20, 4, 8, h - 8); } });
  }, { repeat: false });
}

/** one of the speakers: a drop in plan, round towards him and drawn to an edge at its back, a column of black cloth cut square at both ends and
    leaning back, a grey lid with a thin bright rim, on a silver foot of the same outline, that on a flat silver ring. x, z: the middle of the
    column's foot; turn: how far its back is turned from the wall (IMG_4538, IMG_4539: both agree within a pixel) */
function speaker(b, m, x, y, z, turn) {
  b.push(x, y, z, 90 + turn);                                                             // its face towards −x (him)
  const drop = (a, k = 1) => [k * 0.0534 * Math.sin(a) * Math.pow(Math.abs(Math.sin(a / 2)), 1.37), -k * 0.0383 * Math.cos(a)], S = 0.154, y0 = 0.0196, H = 0.2348;
  const at = (a, v, k = 1, d = 0) => { const [px, pz] = drop(a, k); return [px, y0 + H * v + pz * S + d, pz - 0.0361 * v]; };
  cloth(b, m.knit, (s, t) => at(s * Math.PI * 2, t), 56, 8, { U: 9, V: 9 });
  const disc = (v, k, d, mat, up) => cloth(b, mat, (s, t) => { const p = at(s * Math.PI * 2, v, k, d), c = [0, y0 + H * v + d, -0.0361 * v]; return [c[0] + (p[0] - c[0]) * (1 - t), p[1] + (c[1] - p[1]) * t, c[2] + (p[2] - c[2]) * (1 - t)]; }, 56, 2, { flip: !up });
  disc(1, 0.985, 0.0006, m.lidGrey, true);
  const rim = []; for (let k = 0; k < 56; k++) rim.push(at(k / 56 * Math.PI * 2, 1, 0.985, 0.0008)); tube(b, m.silver, rim, 0.0011, { smooth: true, closed: true, seg: 80, radial: 5 });
  /* (the foot: a silver band under the cloth, drawn in below) */
  const foot = [[1.0, -0.0004], [1.0, -0.0034], [0.88, -0.0085], [0.8, -0.014]];
  cloth(b, m.silver, (s, t) => { const q = t * (foot.length - 1), i = Math.min(foot.length - 2, q | 0), u = q - i, k = foot[i][0] + (foot[i + 1][0] - foot[i][0]) * u, d = foot[i][1] + (foot[i + 1][1] - foot[i][1]) * u, p = at(s * Math.PI * 2, 0, k, d); p[1] = Math.max(0.0015, p[1]); return p; }, 56, 6, {});
  lathe(b, m.silver, [[0.0465, 0], [0.0588, 0], [0.0588, 0.0086], [0.058, 0.0095], [0.0473, 0.0095], [0.0465, 0.0086], [0.0465, 0]], -0.003, 0, -0.033, { seg: 56 });
  b.pop();
}

/** the things on the table, by the phase (now.table: phases.js; tables.js has those of the other seasons): in the first days the morning of 22/11 by day (IMG_4538, IMG_4539) and that of 23/11 at night, its laptop's keys
    lit (IMG_4547, IMG_4548); in December and January the ThinkPad, and at night the Lenovo with the coffee of 12/12 (IMG_4609) — a touch on the table, and it is two in the morning of 18/1 (IMG_4816) */
/* what stands on the table was laid down about its middle at 2.8945, 3.082 (out of IMG_4538 and IMG_4539), before its height and length were found better (EVIDENCE.md): it moves with that middle */
const SET = [(TABLE.x0 + TABLE.x1) / 2 - 2.8945, 0, (TABLE.z0 + TABLE.z1) / 2 - 3.082, 0], about = (b, f) => { b.push(...SET); f(); b.pop(); };
export function buildTech(b, m, scene, now) {
  wall(b, m, now); const K = now.table, still = { setHour() {} };
  if (K === 'bare') { tissueRoll(b, m, 2.901, 3.128, TABLE.h, 200); tissueRoll(b, m, 2.896, 3.043, TABLE.h, 150); return still; }
  if (K === 'late') { tableLate(b, m, { speaker, mouse, SCREENS, lead }); return still; }
  const winter = K === 'winter', day = part(scene, null, q => about(q, () => tableByDay(q, m, winter)), 'by day'), night = part(scene, null, q => (winter ? about(q, () => tableOfDecember(q, m)) : tableAtNight(q, m)), 'at night');
  const call = winter && part(scene, null, q => about(q, () => { q.push(2.7805, TABLE.h, 3.0455, 90); lidOf(q, m, true); q.pop(); speakerOn(q, m); }), 'the call'); let hour = 'sang', chess = false, told = false;
  const show = () => { const n = hour === 'toi' && !(winter && chess); night.visible = n; day.visible = !n; if (call) call.visible = hour === 'toi' && chess; };
  about(b, () => table(b, m, winter));
  return { setHour(id) { hour = id; show(); }, turn: winter ? () => { if (hour !== 'toi') return undefined; if (told) chess = !chess; told = true; show(); return chess ? 'chess' : 'coffee'; } : null };          // (the first touch tells of what is there, the next turns it)
}

const lead = (b, m, pts, r = 0.0024, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.012, radial: 6 });

/** at any hour: the two speakers either side behind the laptop, the right one's red light; the pad and the blue mouse at his right hand (`bare`: no pad and mouse in IMG_4816: farther right than the picture goes) */
function table(b, m, winter) {
  const th = TABLE.h, px = 2.7565, pz = 3.3555;
  speaker(b, m, 3.0029, th, 2.7372, 16); speaker(b, m, 2.981, th, 3.289, -1.6);
  /* (the pad: thin cloth, its corners round, a stitched edge standing up all round it, its two ends no longer quite flat) */
  const hx = 0.0955, hz = 0.121, lift = (x, z) => 0.0016 + 0.0036 * Math.max(0, x / hx) ** 6 * (0.6 + 0.4 * z / hz) + 0.0022 * Math.max(0, z / hz) ** 8 * Math.max(0, -x / hx) ** 2, R = 0.011;
  cloth(b, m.padCloth, (s, t) => { let x = (t * 2 - 1) * hx, z = (s * 2 - 1) * hz; const dx = Math.abs(x) - (hx - R), dz = Math.abs(z) - (hz - R); if (dx > 0 && dz > 0) { const l = Math.hypot(dx, dz), k = Math.max(dx, dz) / l; x = Math.sign(x) * (hx - R + dx * k); z = Math.sign(z) * (hz - R + dz * k); } return [px + x, th + 0.0008 + lift(x, z), pz + z]; }, 36, 30, { atlas: PRINTS.pad, flip: true });
  tube(b, m.knit, roundRect(-hx, -hz, hx, hz, R, 6).flatMap(([x, z], i, a) => { const [u, w] = a[(i + 1) % a.length], l = Math.hypot(u - x, w - z), n = l > 0.05 ? 5 : 1; return Array.from({ length: n }, (_, k) => [x + (u - x) * k / n, z + (w - z) * k / n]); }).map(([x, z]) => [px + x, th + 0.0004 + lift(x, z), pz + z]), 0.0017, { smooth: true, closed: true, seg: 150, radial: 7 });
  mouse(b, m, 2.7395, th + 0.0032, 3.3395, 86);
}

/** a rectangle with round corners, seen from above */
function roundRect(x0, z0, x1, z1, r, n = 4) { const p = []; for (const [x, z, a0] of [[x1 - r, z0 + r, -90], [x1 - r, z1 - r, 0], [x0 + r, z1 - r, 90], [x0 + r, z0 + r, 180]]) for (let k = 0; k <= n; k++) { const a = (a0 + 90 * k / n) * Math.PI / 180; p.push([x + r * Math.cos(a), z + r * Math.sin(a)]); } return p; }

/** a key: flat, its sides drawn in a little, its lower corners rounder than the upper ones, the middle of its top a hair lower; from (x0, z0) to (x1, z1), z towards him */
function key(b, mat, x0, z0, x1, z1, y0, y1) {
  const P = [], e = 0.0007, lo = Math.min(0.0036, (z1 - z0) * 0.3), hi = Math.min(0.0014, (z1 - z0) * 0.2); for (const [x, z, a0, r] of [[x1, z0, -90, hi], [x1, z1, 0, lo], [x0, z1, 90, lo], [x0, z0, 180, hi]]) { const cx = x + (x === x1 ? -r : r), cz = z + (z === z1 ? -r : r); for (let k = 0; k < 3; k++) { const a = (a0 + 45 * k) * Math.PI / 180; P.push([cx + r * Math.cos(a), cz + r * Math.sin(a), Math.cos(a), Math.sin(a)]); } }
  const n = P.length, pos = [], nor = [], uv = [], ix = [], ring = (y, d, ny, nh) => { for (const [x, z, a, c] of P) { pos.push(x - a * d, y, z - c * d); nor.push(a * nh, ny, c * nh); uv.push(0, 0); } }, q = Math.SQRT1_2;
  ring(y0, -0.0002, 0.1, 0.995); ring(y1 - e, 0, 0.1, 0.995); ring(y1 - e, 0, q, q); ring(y1, e, q, q); ring(y1, e, 1, 0); pos.push((x0 + x1) / 2, y1 - 0.00025, (z0 + z1) / 2); nor.push(0, 1, 0); uv.push(0, 0);
  for (const r of [0, 2]) for (let k = 0; k < n; k++) { const j = (k + 1) % n, a = r * n + k, c = r * n + j; ix.push(a, a + n, c, c, a + n, c + n); } for (let k = 0; k < n; k++) ix.push(5 * n, 4 * n + (k + 1) % n, 4 * n + k);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); b.geo(mat, g, { cast: false });
}

/** the ThinkPad, as it lies flat out of IMG_4538 and IMG_4539: the well with its keys, the red point, the pad and its three buttons, a long round hinge, the dark glass of
    its lid (it was asleep: the window and the roofs lie in it, as in the television) */
function thinkpad(b, m, x, y, z) {
  const hw = 0.181, hd = 0.1232, h = 0.0184, X0 = -0.1602, X1 = 0.1463, Z0 = -0.0945, Z1 = 0.0325, u = (X1 - X0 - 0.0075) / 15, r = 0.0192, k0 = X0 + 0.0042;
  b.push(x, y, z, 90);
  rbox(b, m.shell, -hw, 0.0042, -hd, hw, 0.0135, hd, 0.004, { seg: 3 }); for (const s of [-1, 1]) { rbox(b, m.black, s * 0.14 - 0.02, 0, -hd + 0.012, s * 0.14 + 0.02, 0.005, -hd + 0.02, 0.0015); rbox(b, m.black, s * 0.15 - 0.011, 0, hd - 0.022, s * 0.15 + 0.011, 0.005, hd - 0.015, 0.0015); }
  slab(b, m.deckGrey, roundRect(-hw, -hd, hw, hd, 0.006), 0.0125, h, { bevel: 0.0011, bseg: 2, holes: [roundRect(X0, Z0, X1, Z1, 0.0025).reverse()] }); b.box(m.well, X0 - 0.002, 0.0132, Z0 - 0.002, X1 + 0.002, h - 0.0026, Z1 + 0.002, { cast: false });
  const y0 = h - 0.0026, y1 = h + 0.0001, C = [PRINT.keys[0], PRINT.keys[1]], cell = 128 / 11, put = (t, xa, za, xb, zb) => {
    key(b, m.key, xa, za, xb, zb, y0, y1); const i = t ? GLYPHS.indexOf(t) : -1; if (i < 0) return; const q = Math.min(0.0078, zb - za - 0.003), X = C[0] + (i % 11) * cell, Y = C[1] + Math.floor(i / 11) * cell; card(b, m.prints, q, q, xa + 0.0021 + q / 2, y1 + 0.0002, za + 0.0012 + q / 2, { rx: -90, atlas: uvOf([X, Y, X + cell, Y + cell]), cast: false });
  };
  KEYS.forEach((row, j) => { let at = k0; const zb = j < 5 ? 0.0186 - j * r : 0.0186 - 5 * r + 0.0004, za = zb - (j < 5 ? r - 0.0031 : 0.0118); for (const [t, w] of row) { put(t, at + 0.0013, za, at + w * u - 0.0013, zb); at += w * u; } });
  for (const [j, i, t] of [[0, 0], [0, 1], [0, 2], [1, 0], [1, 1], [1, 2]]) { const xa = k0 + (12 + i) * u, zb = j ? 0.0258 : 0.0128; put(t, xa + 0.0013, zb - 0.0104, xa + u - 0.0013, zb); }
  b.sphere(m.pointRed, -0.0185, h + 0.0006, -0.0185, 0.0038, { sy: 0.55, seg: 12, cast: false });
  /* the pad and the three buttons over it, the reader, the sticker, the light of its switch */
  slab(b, m.pad, roundRect(-0.0665, 0.0432, 0.0425, 0.1118, 0.002), h - 0.0004, h + 0.0003, { bevel: 0.0003, bseg: 1 }); for (const [a, c] of [[-0.0665, -0.0295], [-0.0285, 0.0055], [0.0065, 0.0425]]) slab(b, m.pad, roundRect(a, 0.0285, c, 0.0418, 0.0015), h - 0.0004, h + 0.0009, { bevel: 0.0004, bseg: 1 });
  slab(b, m.sticker, roundRect(-0.1665, 0.0955, -0.1485, 0.1125, 0.001), h - 0.0002, h + 0.0002, { bevel: 0.0001, bseg: 1 }); b.cyl(m.greyMetal, 0.1625, h - 0.0008, -0.0845, 0.0058, 0.0014, { seg: 20, cast: false }); rbox(b, m.leadGrey, 0.158, h - 0.0002, 0.004, 0.169, h + 0.0002, 0.0065, 0.0001);
  /* the hinge, round, nearly as long as the keyboard; the lid */
  b.cyl(m.hinge, -0.157, h - 0.004, -0.1192, 0.0072, 0.297, { rz: -90, seg: 20 });
  lidOf(b, m, false);
  b.pop();
}
/** its lid, in the laptop's own frame; `call`: only the picture on its screen */
function lidOf(b, m, call) {
  const hw = 0.181, hd = 0.1232, L = 0.2455; b.push(0, 0.0105, -hd - 0.0012); b.stack[b.stack.length - 1].multiply(new THREE.Matrix4().makeRotationX(-11.6 * Math.PI / 180));
  if (call) { card(b, m.screens, 0.346, 0.1946, 0, 0.0305 + 0.1006, 0.0009, { atlas: SCREENS.think }); b.pop(); return; }
  rbox(b, m.shell, -hw, 0, -0.0058, hw, L, -0.0008, 0.0024, { seg: 3 }); rbox(b, m.deckGrey, -hw + 0.0008, 0.0008, -0.0012, hw - 0.0008, L - 0.0008, 0, 0.0005);
  card(b, m.tvGlass, 0.35, 0.2012, 0, 0.0305 + 0.1006, 0.0004); for (const q of [-0.004, 0.006]) b.sphere(m.black, q, L - 0.0062, 0.0002, 0.0016, { sz: 0.3, seg: 10, cast: false });
  b.pop();
}

/** the morning of 22/11: the ThinkPad, its power and one more lead, a small outside disk on a short one, a till's long slip, the speakers' plugs, a bottle of tea (`winter`: without that slip and that bottle) */
function tableByDay(b, m, winter) {
  const th = TABLE.h, go = (...a) => lead(b, m, ...a);
  thinkpad(b, m, 2.7805, th, 3.0455);
  go([[2.99, th + 0.003, 2.8], [2.923, th + 0.006, 2.782], [2.877, th + 0.012, 2.765], [2.851, th + 0.014, 2.714], [2.806, th + 0.014, 2.701], [2.779, th + 0.012, 2.73], [2.768, th + 0.0105, 2.772], [2.773, th + 0.0105, 2.808]], 0.0027); rbox(b, m.silver, 2.7695, th + 0.0075, 2.806, 2.7785, th + 0.0135, 2.842, 0.0015); rbox(b, m.black, 2.7705, th + 0.0082, 2.842, 2.7775, th + 0.0128, 2.866, 0.0012);
  go([[2.905, 0.437, 2.662], [2.866, 0.45, 2.622], [2.842, 0.49, 2.596], [2.83, th - 0.2, 2.585], [2.836, th - 0.06, 2.592], [2.843, th + 0.0065, 2.622], [2.855, th + 0.0095, 2.691], [2.861, th + 0.011, 2.746], [2.869, th + 0.0115, 2.79], [2.8675, th + 0.0105, 2.822]], 0.0022); b.push(2.853, th + 0.0092, 2.684, -8.5); b.cyl(m.cable, 0, 0, 0, 0.0072, 0.03, { rx: 90, seg: 16 }); for (const s of [-1, 1]) b.cyl(m.silver, 0, 0, s * 0.0155, 0.0068, 0.0015, { rx: 90, seg: 16 }); b.pop();
  tube(b, m.tagRed, [[2.8645, th + 0.0145, 2.779], [2.871, th + 0.0155, 2.782], [2.8745, th + 0.0115, 2.784], [2.869, th + 0.008, 2.785], [2.8635, th + 0.0105, 2.782]], 0.0017, { smooth: true, closed: true, radial: 6 }); rbox(b, m.leadWhite, 2.864, th + 0.0075, 2.822, 2.8725, th + 0.0135, 2.866, 0.0012);
  /* the disk (dark, a red eye through one corner to hang it by), its short lead from the laptop's side */
  rbox(b, m.silver, 2.8475, th + 0.0068, 3.224, 2.8635, th + 0.0135, 3.2435, 0.0015); rbox(b, m.greyMetal, 2.8505, th + 0.0074, 3.2435, 2.8615, th + 0.0129, 3.271, 0.0012);
  go([[2.856, th + 0.01, 3.27], [2.857, th + 0.0075, 3.29], [2.862, th + 0.0045, 3.312], [2.876, th + 0.0032, 3.333], [2.897, th + 0.0034, 3.3475], [2.917, th + 0.0045, 3.356]], 0.0021);
  b.push(2.987, th, 3.3745, 14); slab(b, m.diskGrey, roundRect(-0.0475, -0.0252, 0.0475, 0.0252, 0.011, 6), 0.0004, 0.0092, { bevel: 0.0024, bseg: 3 }); slab(b, m.diskEye, roundRect(0.0225, 0.0065, 0.0415, 0.0172, 0.0052, 5), 0.0085, 0.0095, { bevel: 0.0002, bseg: 1, cast: false }); slab(b, m.tagRed, roundRect(0.0245, 0.0083, 0.0395, 0.0154, 0.0034, 5), 0.0094, 0.0096, { cast: false }); rbox(b, m.leadGrey, -0.004, 0.0091, -0.009, -0.0024, 0.0095, 0.004, 0.0001);
  rbox(b, m.black, -0.0725, 0.0012, -0.0052, -0.0515, 0.0078, 0.0052, 0.0018); rbox(b, m.silver, -0.0525, 0.0025, -0.0042, -0.046, 0.0058, 0.0042, 0.001); b.pop();
  /* the till's slip, longer than the table is deep there, its end up a little */
  if (!winter) cloth(b, m.prints, (s, t) => { const x = 2.8885 + t * 0.262, z = 3.3985 + t * 0.0345, a = s * 0.0845; return [x - a * 0.27 * (1 - t), th + 0.0009 + 0.0035 * Math.pow(Math.max(0, 1 - t / 0.13), 2) * (0.4 + 0.6 * s) + 0.0016 * Math.sin(t * 9 + s * 1.4) ** 2, z + a * (1 - 0.02 * t)]; }, 8, 30, { atlas: PRINTS.receipt, flip: true });
  /* the speakers' leads: two plugs, pale green and olive, loops of thin black wire behind the right one, one from the left */
  for (const [c, x0, z0, x1, z1] of [[m.jackPale, 3.077, 3.155, 3.106, 3.173], [m.jackOlive, 3.061, 3.196, 3.087, 3.21]]) { const a = Math.atan2(z1 - z0, x1 - x0) * 180 / Math.PI, l = Math.hypot(x1 - x0, z1 - z0); b.push((x0 + x1) / 2, th, (z0 + z1) / 2, a); rbox(b, c, -l / 2, 0.0006, -0.0058, l / 2, 0.0108, 0.0058, 0.0028, { seg: 2 }); b.cyl(m.silver, l / 2 + 0.003, 0.0055, 0, 0.0018, 0.007, { rz: 90, seg: 8 }); b.pop(); }
  go([[3.045, th + 0.006, 3.14], [3.115, th + 0.003, 3.078], [3.146, th + 0.005, 3.037], [3.172, th + 0.008, 2.994], [3.189, th + 0.014, 2.95], [3.183, th + 0.009, 2.93], [3.13, th + 0.004, 2.93], [3.06, th + 0.003, 2.95]], 0.0016);
  go([[3.06, th + 0.007, 3.02], [3.127, th + 0.006, 3.052], [3.126, th + 0.007, 3.099], [3.122, th + 0.005, 3.143], [3.127, th + 0.003, 3.161], [3.137, th + 0.014, 3.145], [3.142, th + 0.022, 3.143], [3.146, th + 0.02, 3.15], [3.143, th + 0.009, 3.161], [3.122, th + 0.003, 3.176], [3.106, th + 0.0055, 3.174]], 0.0021);
  go([[3.05, th + 0.008, 3.11], [3.09, th + 0.007, 3.13], [3.1, th + 0.007, 3.138], [3.115, th + 0.005, 3.161], [3.127, th + 0.0065, 3.167], [3.147, th + 0.003, 3.147], [3.162, th + 0.003, 3.148], [3.173, th + 0.003, 3.18], [3.18, th + 0.003, 3.25]], 0.0018);
  go([[3.03, th + 0.012, 3.255], [3.063, th + 0.008, 3.242], [3.087, th + 0.0055, 3.221], [3.115, th + 0.003, 3.209], [3.127, th + 0.003, 3.221], [3.15, th + 0.003, 3.23], [3.18, th + 0.003, 3.25]], 0.0022); go([[3.087, th + 0.0055, 3.21], [3.094, th + 0.003, 3.22], [3.106, th + 0.003, 3.231], [3.139, th + 0.0045, 3.224], [3.165, th + 0.003, 3.21]], 0.0018);
  go([[3.0, th + 0.006, 2.88], [3.035, th + 0.007, 2.887], [3.044, th + 0.007, 2.897], [3.036, th + 0.005, 2.93], [2.999, th + 0.004, 3.003], [2.998, th + 0.004, 3.022], [3.04, th + 0.004, 3.016], [3.08, th + 0.004, 3.03], [3.09, th + 0.004, 3.08]], 0.0028); go([[3.03, th + 0.02, 2.77], [3.073, th + 0.016, 2.79], [3.085, th + 0.007, 2.812], [3.109, th + 0.003, 2.842], [3.14, th + 0.003, 2.9], [3.15, th + 0.003, 2.98]], 0.0018);
  /* the bottle: its label, a neck of clear green, a white cap (only its edge is in the picture) */
  if (winter) return;
  const bx = 3.103, bz = 3.387, body = [[0.001, 0.002], [0.024, 0.0005], [0.0305, 0.004], [0.0318, 0.012], [0.0312, 0.02], [0.0318, 0.03], [0.0318, 0.118], [0.031, 0.13], [0.026, 0.152], [0.0165, 0.178], [0.0132, 0.188], [0.0132, 0.2]]; lathe(b, m.teaGreen, body, bx, th, bz, { seg: 28 }); lathe(b, m.prints2, [[0.0322, 0.029], [0.0322, 0.119]], bx, th, bz, { seg: 28, atlas: PRINTS.tea, ry: 40 }); lathe(b, m.leadWhite, [[0.0146, 0.196], [0.0148, 0.198], [0.0148, 0.211], [0.0138, 0.2125], [0.001, 0.2128]], bx, th, bz, { seg: 20 });
}

/** the right speaker's red light: it is on (IMG_4609, IMG_4816) */
const speakerOn = (b, m) => { b.push(2.981, TABLE.h, 3.289, 88.4); b.sphere(m.red, -0.014, 0.032, 0.0335, 0.0026, { seg: 8, cast: false }); b.pop(); };

/** the night of 23/11: the Lenovo with its keys lit, a till's slip, the café's napkin and spoon (IMG_4547, IMG_4548) */
function tableAtNight(b, m) {
  const T = TABLE, th = T.h, go = (...a) => lead(b, m, ...a); about(b, () => speakerOn(b, m));
  b.push((T.x0 + T.x1) / 2 - 2.785, 0, (T.z0 + T.z1) / 2 - 3.18, 0);                       // (what stands on the table was set down about its middle at 2.785, 3.18)
  lenovo(b, m, m.screens, SCREENS.laptop, 2.672, 3.09);
  /* ── the leads ── */
  go([[2.94, th + 0.01, 2.9], [2.985, th + 0.004, 2.96], [2.93, th + 0.003, 3.0], [2.86, th + 0.003, 2.93], [2.79, th + 0.003, 2.86], [2.7, th + 0.004, 2.855], [2.67, th + 0.011, 2.885], [2.67, th + 0.011, 2.902]]);
  go([[2.94, th + 0.01, 3.38], [3.0, th + 0.004, 3.33], [2.99, th + 0.012, 3.22], [2.95, th + 0.004, 3.16], [3.01, th + 0.016, 3.12], [2.97, th + 0.004, 3.05], [2.98, th + 0.004, 2.96]]);
  go([[2.76, th + 0.011, 2.9], [2.76, th + 0.011, 2.875], [2.84, th + 0.012, 2.82], [2.95, th + 0.004, 2.81], [3.03, th + 0.004, 2.84], [3.066, th - 0.03, 2.84], [3.08, 0.5, 2.9], [3.075, 0.34, 3.02], [3.055, 0.29, 3.065]], 0.0034);
  lathe(b, m.cable, [[0.001, 0], [0.007, 0.002], [0.007, 0.026], [0.001, 0.028]], 2.83, th + 0.014, 2.832, { rx: 90, ry: -60, seg: 10 });
  b.cyl(m.jackGreen, 2.67, th + 0.0115, 2.878, 0.0042, 0.024, { rx: 90, seg: 10 }); b.cyl(m.jackRed, 2.745, th + 0.0115, 2.874, 0.006, 0.006, { rx: 90, seg: 10 });
  go([[2.8, th + 0.004, 3.29], [2.82, th + 0.004, 3.34], [2.8, th + 0.004, 3.45], [2.86, th + 0.004, 3.5]], 0.0026); rbox(b, m.black, 2.79, th, 3.262, 2.812, th + 0.009, 3.3, 0.003, { ry: -14 }); rbox(b, m.silver, 2.782, th + 0.002, 3.244, 2.796, th + 0.007, 3.263, 0.001, { ry: -14 });
  /* the receipt, the café's brown napkin over it, a white plastic spoon (IMG_4547) */
  cloth(b, m.prints, (s, t) => [2.805 + t * 0.17, th + 0.0015 + 0.004 * Math.sin(t * 5) * (1 - s), 3.475 + s * 0.1 - t * 0.012], 5, 8, { atlas: PRINTS.receipt, flip: true });
  cloth(b, m.prints, (s, t) => { const a = 0.45, u = (s - 0.5) * 0.165, v = (0.5 - t) * 0.115; return [2.875 + u * Math.cos(a) - v * Math.sin(a), th + 0.004 + 0.012 * Math.pow(s, 2) * Math.sin(t * 3.1) + 0.003 * Math.sin(s * 7), 3.505 + u * Math.sin(a) + v * Math.cos(a)]; }, 9, 7, { atlas: PRINTS.kraft, flip: true });
  tube(b, m.spoon, [[2.825, th + 0.011, 3.487], [2.875, th + 0.013, 3.512], [2.925, th + 0.012, 3.53]], 0.003, { smooth: true, radial: 6 }); b.sphere(m.spoon, 2.805, th + 0.0115, 3.478, 0.018, { sx: 1.25, sy: 0.22, sz: 0.8, seg: 12 });
  b.pop();
}

/** the evening of 12/12: the Lenovo, locked, a coast on its screen; before it the coffee, the ring its wet foot left beside it (IMG_4609) */
function tableOfDecember(b, m) {
  const th = TABLE.h, go = (...a) => lead(b, m, ...a), kx = 2.846, kz = 3.02; speakerOn(b, m); lenovo(b, m, m.screens, SCREENS.laptop, kx, kz); coffee(b, m, m.prints, PRINTS.label, 2.652, 3.055, 78);
  /* (its power at the back, the speakers' lead at its left side, a mouse's small plug; where they went is not in the picture) */
  go([[2.972, th + 0.01, 2.9], [2.995, th + 0.008, 2.885], [3.03, th + 0.004, 2.86], [3.08, th + 0.004, 2.84], [3.15, th + 0.004, 2.85], [3.182, th - 0.02, 2.88], [3.188, 0.6, 2.92], [3.188, 0.33, 2.98]], 0.0032); lathe(b, m.cable, [[0.001, 0], [0.007, 0.002], [0.007, 0.026], [0.001, 0.028]], 3.04, th + 0.0075, 2.857, { rx: 90, ry: -72, seg: 10 });
  go([[2.8, th + 0.0095, 2.826], [2.803, th + 0.008, 2.802], [2.83, th + 0.004, 2.775], [2.88, th + 0.003, 2.768], [2.94, th + 0.004, 2.8]], 0.0022); b.cyl(m.jackPale, 2.8, th + 0.0098, 2.828, 0.0044, 0.024, { rx: 90, seg: 10 });
  go([[3.06, th + 0.004, 3.24], [3.09, th + 0.004, 3.18], [3.06, th + 0.01, 3.12], [3.1, th + 0.004, 3.08], [3.15, th + 0.005, 3.12], [3.17, th + 0.004, 3.2], [3.13, th + 0.004, 3.26], [3.16, th + 0.004, 3.33]], 0.0021);
  cloth(b, m.film, (s, t) => { const a = s * 5.4 + 0.3, r = 0.0325 + 0.0016 * t; return [2.6935 + Math.cos(a) * r, th + 0.0007, 3.1 + Math.sin(a) * r]; }, 40, 1);
}

/** on the wall: the sockets under the table with what is plugged in, the television on its arm */
function wall(b, m, now) {
  const go = (...a) => lead(b, m, ...a);
  /* the socket on the wall under the table, a plug in it and the black block of a charger on that, the leads down to the floor (IMG_4538); a second one like it
     towards the desk (IMG_4532) */
  for (const z of [2.892, 2.511]) rbox(b, m.white, W - 0.008, 0.256, z, W, 0.32, z + 0.123, 0.003);
  if (now.table === 'bare') for (const z of [2.922, 2.985]) for (const [y, r] of [[0.298, 0.0026], [0.279, 0.0032]]) b.cyl(m.dark, W - 0.0086, y, z, r, 0.0012, { rz: 90, seg: 10, cast: false });
  else {
    /* (the nearer block small and close to the plate, the other bigger, beside it and farther out, a turn of its lead over its shoulder: both out of IMG_4538, that one out of IMG_4539 as well) */
    rbox(b, m.black, W - 0.042, 0.262, 2.962, W - 0.007, 0.318, 3.004, 0.005); rbox(b, m.black, W - 0.092, 0.247, 2.908, W - 0.04, 0.327, 2.962, 0.006); rbox(b, m.black, W - 0.045, 0.27, 2.916, W - 0.007, 0.304, 2.948, 0.004);
    go([[W - 0.05, 0.262, 2.966], [W - 0.046, 0.3, 2.972], [W - 0.05, 0.337, 2.962], [W - 0.053, 0.345, 2.944], [W - 0.054, 0.336, 2.93]], 0.0032);
  }
  if (now.table === 'late') {
    /* one down to the floor and along it, then up the table's leg, round before its foot and close behind it to the top; a short one with a small plug beside it (IMG_2815, point by point by its camera) */
    go([[W - 0.05, 0.268, 2.995], [W - 0.05, 0.2, 3.02], [W - 0.07, 0.11, 3.1], [W - 0.1, 0.03, 3.16], [W - 0.108, 0.004, 3.2], [3.089, 0.0038, 3.247], [3.088, 0.0038, 3.275], [3.09, 0.0038, 3.311], [3.097, 0.0038, 3.335], [3.104, 0.0038, 3.35], [3.106, 0.0038, 3.379], [3.103, 0.0038, 3.408], [3.093, 0.0038, 3.432], [3.084, 0.004, 3.443], [3.086, 0.007, 3.4525], [3.098, 0.005, 3.4525], [3.117, 0.004, 3.455], [3.133, 0.016, 3.487], [3.119, 0.078, 3.552], [3.09, 0.158, 3.604], [3.0835, 0.205, 3.617], [3.082, 0.238, 3.631], [3.0905, 0.267, 3.6455], [3.1, 0.288, 3.6465], [3.0945, 0.333, 3.6462], [3.0945, 0.368, 3.6462], [3.0965, 0.404, 3.6462], [3.103, 0.426, 3.647], [3.1085, 0.449, 3.643], [3.116, 0.5, 3.633], [3.117, 0.62, 3.624], [3.128, 0.736, 3.6]], 0.0019);
    go([[3.087, 0.004, 3.386], [3.0715, 0.0045, 3.395], [3.063, 0.0045, 3.4075], [3.0595, 0.004, 3.4235], [3.065, 0.004, 3.4385], [3.0785, 0.004, 3.446], [3.09, 0.004, 3.4475]], 0.0024); b.push(3.0735, 0, 3.3935, 57); rbox(b, m.black, -0.0045, 0.0008, -0.0125, 0.0045, 0.0085, 0.0125, 0.0022); rbox(b, m.steelDull, -0.0032, 0.0025, -0.018, 0.0032, 0.0062, -0.012, 0.0005); b.pop();
  }
  else if (now.table !== 'bare') {
    /* a lead from the adapters straight down; a thinner one that comes along the wall from the table's near end down to the floor; its slack in a flat loop by the table's foot (IMG_4538, IMG_4539) */
    go([[W - 0.05, 0.262, 2.99], [W - 0.05, 0.237, 3.012], [W - 0.05, 0.141, 2.99], [W - 0.05, 0.094, 2.986], [W - 0.05, 0.045, 3.03], [W - 0.053, 0.006, 3.066], [W - 0.079, 0.003, 3.086], [W - 0.105, 0.003, 3.138], [W - 0.132, 0.003, 3.154], [W - 0.151, 0.003, 3.124], [W - 0.142, 0.003, 3.078], [W - 0.1, 0.003, 3.009], [W - 0.065, 0.003, 2.976], [W - 0.03, 0.003, 2.985], [W - 0.012, 0.004, 3.05], [W - 0.004, 0.015, 3.014], [W - 0.004, 0.072, 3.029], [W - 0.004, 0.134, 3.083], [W - 0.004, 0.168, 3.088], [W - 0.004, 0.242, 3.146], [W - 0.004, 0.326, 3.207], [W - 0.004, 0.5, 3.33], [W - 0.004, 0.74, 3.43]], 0.0017);
  }
  /* ── the television: the thin silver frame round its dark glass, the black body behind it, as deep at its foot as at the middle and cut away
     towards its head; it stands out from the wall on a black arm of two bars between two pins, with a hand's breadth of wall to be seen behind
     it; its leads down to the desk (IMG_4526, IMG_4538, IMG_4539) ── */
  const mz = P.TV.z - 0.01, my = P.TV.y + 0.021, TV = { ...P.TV, ...now.tv };          // (the plate on the wall stays where it is; the arm lets the screen be drawn out and turned: phases.js)
  rbox(b, m.black, W - 0.007, my - 0.071, mz - 0.024, W, my + 0.042, mz + 0.024, 0.002); for (const y of [-0.058, 0.03]) b.cyl(m.greyMetal, W - 0.009, my + y, mz, 0.005, 0.002, { rz: 90, seg: 10, cast: false });
  b.push(TV.x, TV.y, TV.z, 90 - TV.turn); b.stack[b.stack.length - 1].multiply(new THREE.Matrix4().makeRotationZ(TV.tilt * Math.PI / 180));          // (it hangs a finger lower on the side of the table)
  const w2 = TV.w / 2, h2 = TV.h / 2, d1 = -0.047;
  plate(b, m.tvBack, [[-0.005, h2 - 0.0015], [-0.014, h2 - 0.0015], [d1, h2 - 0.068], [d1, -h2 + 0.052], [d1 + 0.005, -h2 + 0.048], [d1 + 0.005, -h2 + 0.0015], [-0.005, -h2 + 0.0015]], 'x', -w2 + 0.0015, w2 - 0.0015, { bevel: 0.0015 });
  for (const [xa, ya, xb, yb] of [[-w2, h2 - 0.014, w2, h2], [-w2, -h2, w2, -h2 + 0.021], [-w2, -h2, -w2 + 0.015, h2], [w2 - 0.015, -h2, w2, h2]]) rbox(b, m.tvFrame, xa, ya, -0.007, xb, yb, 0, 0.0025, { seg: 2 });
  card(b, m.tvGlass, TV.w - 0.028, TV.h - 0.033, 0, 0.0035, -0.0035); b.cyl(m.greyMetal, 0, -h2 + 0.0105, 0.0002, 0.0055, 0.0008, { rx: 90, seg: 14, cast: false });
  b.pop();
  /* (the arm: a pin before the wall's plate, two flat bars to a second pin, the plate on the back) */
  const xa = W - 0.02, xb = TV.x - d1 + 0.017, zb = mz - 0.012; b.cyl(m.black, xa, my - 0.034, mz, 0.0085, 0.066, { seg: 12 }); b.cyl(m.black, xb, my - 0.034, zb, 0.0075, 0.066, { seg: 12 }); rbox(b, m.black, TV.x - d1 - 0.001, my - 0.05, zb - 0.05, TV.x - d1 + 0.005, my + 0.05, zb + 0.05, 0.002); rbox(b, m.black, TV.x - d1 + 0.004, my - 0.03, zb - 0.012, xb, my + 0.03, zb + 0.012, 0.002);
  for (const y of [my + 0.024, my - 0.029]) { const four = h => [[xb, h, zb + 0.01], [xa, h, mz + 0.01], [xa, h, mz - 0.01], [xb, h, zb - 0.01]]; hexa(b, m.black, four(y + 0.006), four(y)); }
  go([[TV.x + 0.05, TV.y - 0.017, TV.z + 0.06], [TV.x + 0.085, TV.y - 0.029, TV.z + 0.06], [TV.x + 0.112, TV.y - 0.08, TV.z + 0.07], [TV.x + 0.11, 0.94, TV.z + 0.085], [TV.x + 0.1, 0.79, TV.z + 0.07], [W - 0.04, DESK.h + 0.01, TV.z + 0.06]], 0.0038); go([[TV.x + 0.05, TV.y - 0.2, TV.z + 0.1], [W - 0.07, TV.y - 0.27, TV.z + 0.12], [W - 0.05, 0.72, TV.z + 0.13], [W - 0.07, DESK.h + 0.01, TV.z + 0.14]], 0.0022);
}

/* the blue mouse, long and high-shouldered, grey along its flank, a dark wheel (a Logitech of the M330 kind) */
function mouse(b, m, x, y, z, turn = 90) {
  b.push(x, y, z, turn);                                                                   // (its front towards −z of its own frame; v: −1 its front, 1 where the palm lies)
  const L = 0.053, S = 0.94, at = (a, v, d = 0) => { const q = v - 0.22, e = Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(v), v < 0 ? 7 : 4.5))), low = v > 0.62 ? 0.0095 * (1 - Math.sqrt(Math.max(0, 1 - ((v - 0.62) / 0.38) ** 2))) : 0, h = (0.043 * (q < 0 ? 1 - 0.62 * Math.pow(-q / 1.22, 1.75) : 1 - 0.62 * Math.pow(q / 0.78, 1.45)) - low) * (v < 0 ? e : Math.sqrt(Math.max(0, 1 - Math.max(0, (v - 0.8) / 0.2) ** 2))), w = S * (0.0335 + 0.0042 * v - 0.0022 * Math.cos(v * 2.6)) * e, c = Math.cos(a), s = Math.sin(a), waist = c < 0 ? 1 - 0.12 * Math.exp(-(((v + 0.1) / 0.45) ** 2)) * Math.min(1, s * 2) : 1; return [Math.sign(c) * Math.pow(Math.abs(c), 0.72) * w * waist + c * d, 0.0035 + (low + Math.pow(s, 0.82) * h) * S + s * d, v * L]; };          // (its tail slopes down in one line and ends in an edge a finger's breadth above the pad: IMG_4538, IMG_4539)
  cloth(b, m.blue, (s, t) => at(Math.PI * s, t * 2 - 1), 30, 34, { flip: true });
  for (const [a0, a1, v0, v1] of [[0.012, 0.15, -0.9, 0.34], [0.988, 0.8, -0.74, 0.62]]) cloth(b, m.mouseGrey, (s, t) => at(Math.PI * (a0 + (a1 - a0) * s * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, t * 0.96 + 0.02))), 0.55)), v0 + (v1 - v0) * t, 0.0004), 8, 26, { flip: a0 < 0.5 });          // (grey where the thumb and the ring finger hold it)
  b.cyl(m.black, -0.0033, 0.0252, -0.0315, 0.0083, 0.0066, { rz: -90, seg: 18 }); for (const v of [-0.94]) cloth(b, m.bezel, (s, t) => { const p = at(Math.PI * 0.5 + (s - 0.5) * 0.05, v + t * 0.62, 0.0004); return p; }, 2, 14, { flip: true });
  b.pop();
}
