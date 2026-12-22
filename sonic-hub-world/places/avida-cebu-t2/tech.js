/* What he worked with at the oval table and what hung over the desk (IMG_4547 and IMG_4548 of 23/11/2020, IMG_4609 of
   12/12, IMG_2815 of 3/3/2021): his Lenovo laptop, its keys lit blue, its screen the desktop; the two speakers of black
   cloth, almond-shaped, leaning back a little on their silver rings, the red light of the right one; the mouse pad and
   the blue mouse; the leads; an iced coffee from Bánh Mì Kitchen; the café's brown napkin and the receipt, the spoon on
   them; the roll of tissue (IMG_4526); the phone on its stand; the television on its arm, its frame grey, its back deep and
   black. And the pictures they wear: a sheet of prints (lit by the room), the laptop's deck with the light of its keys,
   and a sheet of screens (giving their own light). */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, tube, lathe, card, cloth, soft, slab, hexa } from './shapes.js';
import { canvasTex, rng } from '../../engine/tex.js';

const { W, DESK, TABLE, TV } = P;

/* where each print and screen sits on its sheet (pixels of a 1024 × 1024 sheet; turned into UVs below) */
const PRINT = { pad: [0, 0, 640, 480], label: [512, 928, 1024, 1024], kraft: [640, 0, 1024, 256], receipt: [640, 256, 896, 640], micro: [0, 480, 640, 768], water: [896, 256, 1024, 384], box: [0, 768, 512, 1024], snack: [656, 648, 912, 912], fridge: [896, 384, 1024, 512] };
const SCREEN = { laptop: [0, 0, 1024, 576], phone: [0, 592, 208, 1008], router: [224, 600, 352, 616], game: [384, 592, 896, 880] };
const uvOf = ([x0, y0, x1, y1], S = 1024) => [x0 / S, 1 - y1 / S, x1 / S, 1 - y0 / S];
export const PRINTS = Object.fromEntries(Object.entries(PRINT).map(([k, v]) => [k, uvOf(v)]));
export const SCREENS = Object.fromEntries(Object.entries(SCREEN).map(([k, v]) => [k, uvOf(v)]));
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
      for (let i = 0; i < 120; i++) { let x = w * (0.5 + 0.5 * Math.sqrt(R())), y = h * R() * R(), a = R() * 6.28; g.strokeStyle = `rgba(${96 + R() * 40 | 0},${118 + R() * 40 | 0},${34 + R() * 20 | 0},${(0.14 + R() * 0.26).toFixed(2)})`; g.lineWidth = 1.5 + R() * 4; g.beginPath(); g.moveTo(x, y); const c = (R() - 0.5) * 0.9; for (let k = 0; k < 9; k++) { a += c; x += Math.cos(a) * 9; y += Math.sin(a) * 9; g.lineTo(x, y); } g.stroke(); }
      g.fillStyle = '#8a8f45'; g.font = 'bold 26px monospace'; g.fillText('R A Z E R', 58, h - 66); g.fillStyle = '#c9b9a0'; g.font = 'italic bold 32px serif'; g.fillText('Goliathus', 214, h - 42);
      g.strokeStyle = '#0d0b0a'; g.lineWidth = 14; g.strokeRect(4, 4, w - 8, h - 8); g.setLineDash([5, 4]); g.strokeStyle = 'rgba(120,110,100,0.35)'; g.lineWidth = 2; g.strokeRect(11, 11, w - 22, h - 22); g.setLineDash([]);
    });
    /* the cup's band: black on the milky coffee, the shop's name in white on two lines (IMG_4609) */
    into(g, PRINT.label, (w, h) => { g.fillStyle = '#cfa987'; g.fillRect(0, 0, w, h); g.fillStyle = '#151413'; g.fillRect(w * 0.29, 4, w * 0.42, h - 8); g.fillStyle = '#f4f1ea'; g.textAlign = 'center'; g.font = 'bold 31px sans-serif'; g.fillText('BÁNH MÌ', w / 2, h * 0.45); g.fillText('KITCHEN', w / 2, h * 0.86); });
    /* the café's napkin: brown paper, its name in dark brown round a sprig (IMG_4547) */
    into(g, PRINT.kraft, (w, h) => {
      g.fillStyle = '#b28a5e'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 3800; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '92,62,34' : '232,204,166'},${(R() * 0.16).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1 + R() * 3, 1); }
      g.save(); g.translate(w * 0.46, h * 0.56); g.rotate(-0.5); g.fillStyle = '#5a2c1c'; g.textAlign = 'center'; g.font = 'bold 48px serif'; g.fillText('Beanleaf', 0, 16); for (const [a, l] of [[-0.6, 26], [0.1, 30], [0.8, 24]]) { g.save(); g.translate(20, -34); g.rotate(a); g.beginPath(); g.ellipse(0, -l * 0.6, l * 0.28, l * 0.6, 0, 0, 7); g.fill(); g.restore(); } g.restore();
      g.strokeStyle = 'rgba(80,50,25,0.35)'; g.lineWidth = 2; g.beginPath(); g.moveTo(0, h * 0.3); g.lineTo(w, h * 0.2); g.stroke();
    });
    into(g, PRINT.receipt, (w, h) => { g.fillStyle = '#efece4'; g.fillRect(0, 0, w, h); for (let y = 20; y < h - 50; y += 12) { let x = 14; g.fillStyle = 'rgba(70,70,74,0.6)'; while (x < w - 60) { const l = 8 + R() * 34; if (R() < 0.8) g.fillRect(x, y, l, 5); x += l + 7; } if (R() < 0.6) g.fillRect(w - 52, y, 38, 5); } for (let x = 30; x < w - 30; x += 3 + R() * 4) { g.fillStyle = '#2a2a2c'; g.fillRect(x, h - 40, 1 + R() * 2.5, 28); } });
    /* the microwave's front: a black door, its window, the panel with the two dials' white marks, the maker's name (IMG_4523) */
    into(g, PRINT.micro, (w, h) => {
      g.fillStyle = '#0b0b0c'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#1b1c1e'; g.beginPath(); g.roundRect(w * 0.17, h * 0.26, w * 0.46, h * 0.44, 6); g.fill(); g.fillStyle = 'rgba(150,160,166,0.12)'; g.fillRect(w * 0.18, h * 0.28, w * 0.44, h * 0.14);
      const gr = g.createLinearGradient(w * 0.7, 0, w * 0.74, 0); gr.addColorStop(0, '#2c2d2f'); gr.addColorStop(0.5, '#8b8d90'); gr.addColorStop(1, '#191a1b'); g.fillStyle = gr; g.fillRect(w * 0.7, h * 0.05, w * 0.035, h * 0.9);
      g.fillStyle = '#d8d8d4'; g.font = 'italic bold 19px sans-serif'; g.fillText('Hanabishi', w * 0.38, h * 0.88);
      for (const y of [0.36, 0.68]) { const cx = w * 0.87, cy = h * y; g.strokeStyle = '#d9d9d6'; g.lineWidth = 2; for (let k = 0; k < 13; k++) { const a = -2.4 + k / 12 * 4.8 - Math.PI / 2; g.beginPath(); g.moveTo(cx + Math.cos(a) * 34, cy + Math.sin(a) * 34); g.lineTo(cx + Math.cos(a) * 41, cy + Math.sin(a) * 41); g.stroke(); } g.fillStyle = '#26272a'; g.beginPath(); g.arc(cx, cy, 27, 0, 7); g.fill(); g.strokeStyle = '#55575a'; g.stroke(); g.fillStyle = '#e4e4e0'; g.fillRect(cx - 2, cy - 25, 4, 15); }
      g.fillStyle = '#b9bab8'; g.font = '11px sans-serif'; g.fillText('POWER', w * 0.835, h * 0.17); g.fillText('TIMER', w * 0.84, h * 0.93);
    });
    into(g, PRINT.water, (w, h) => { g.fillStyle = '#e9eef6'; g.fillRect(0, 0, w, h); g.fillStyle = '#2f3f9c'; g.fillRect(0, h * 0.12, w, h * 0.76); g.fillStyle = '#e8eef9'; g.beginPath(); g.moveTo(w * 0.1, h * 0.7); g.lineTo(w * 0.35, h * 0.35); g.lineTo(w * 0.5, h * 0.55); g.lineTo(w * 0.66, h * 0.3); g.lineTo(w * 0.95, h * 0.7); g.fill(); g.fillStyle = '#c94a86'; g.fillRect(0, h * 0.72, w, h * 0.06); });
    into(g, PRINT.box, (w, h) => { g.fillStyle = '#26304a'; g.fillRect(0, 0, w, h); g.fillStyle = '#3d5fae'; g.fillRect(0, 0, w * 0.5, h); g.fillStyle = '#e2c22f'; g.font = 'bold 96px sans-serif'; g.fillText('1GB', w * 0.53, h * 0.6); g.fillStyle = '#c93a4b'; g.fillRect(w * 0.08, h * 0.2, w * 0.3, h * 0.2); g.fillStyle = 'rgba(255,255,255,0.7)'; g.fillRect(w * 0.08, h * 0.55, w * 0.34, 14); });
    into(g, PRINT.snack, (w, h) => { const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#e2ab1e'); gr.addColorStop(0.5, '#f0c63d'); gr.addColorStop(1, '#c9921a'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#5a2c14'; g.beginPath(); g.ellipse(w * 0.4, h * 0.42, w * 0.22, h * 0.14, -0.3, 0, 7); g.fill(); g.fillStyle = '#7c4a22'; for (let i = 0; i < 26; i++) { g.beginPath(); g.arc(w * (0.3 + R() * 0.25), h * (0.6 + R() * 0.2), 9, 0, 7); g.fill(); } g.fillStyle = '#7a1f16'; g.fillRect(w * 0.72, h * 0.12, w * 0.14, h * 0.7); });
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
  return canvasTex(1024, 720, (g, w, h) => {
    g.fillStyle = lit ? '#000' : '#333536'; g.fillRect(0, 0, w, h); const R = rng(3);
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
      g.fillStyle = '#17181a'; g.fillRect(742, 584, 188, 24); g.fillStyle = '#f0f0ee'; g.font = 'bold 15px sans-serif'; g.fillText('IdeaPad L340 Gaming', 752, 601); g.fillStyle = '#c4c9cd'; g.fillRect(742, 608, 188, 60); g.strokeStyle = '#4b5055'; g.lineWidth = 2.5; for (const x of [776, 836, 896]) { g.beginPath(); g.arc(x, 632, 13, 0, 7); g.stroke(); g.fillStyle = '#5a6066'; g.fillRect(x - 17, 652, 34, 4); }
      g.fillStyle = '#1f8fd6'; g.fillRect(944, 610, 34, 80); g.save(); g.translate(967, 682); g.rotate(-Math.PI / 2); g.fillStyle = '#eef6fc'; g.font = 'bold 17px sans-serif'; g.fillText('Lenovo', 0, 0); g.restore();
    }
  }, { repeat: false });
}

/** the sheet of screens */
export function screensTex() {
  return canvasTex(1024, 1024, (g) => {
    g.fillStyle = '#000'; g.fillRect(0, 0, 1024, 1024);
    /* the desktop: near black, two columns of icons with their names, the bar along the bottom with its search box */
    into(g, SCREEN.laptop, (w, h) => {
      const gr = g.createRadialGradient(w * 0.7, h * 0.85, 40, w * 0.6, h * 0.6, w * 0.7); gr.addColorStop(0, '#14121f'); gr.addColorStop(0.5, '#0a0a0e'); gr.addColorStop(1, '#070708'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      const icons = [['#dfe6ea', '#4a90c9'], ['#9ed04b', '#f3f3ee'], ['#c5282b', '#f6e9e9'], ['#18a5e8', '#ffffff'], ['#f07422', '#6a3bc0'], ['#f2c61f', '#4a3a08'], ['#e8483b', '#4cae50'], ['#7a8894', '#2f6fc0'], ['#eef0f2', '#8b939b'], null, ['#1b86d8', '#46c98d'], null, ['#c2442f', '#f1b13b'], null, ['#2d6fd0', '#e8e8e8'], null];
      icons.forEach((c, i) => { if (!c) return; const x = 22 + (i % 2) * 52, y = 18 + (i >> 1) * 62; g.fillStyle = c[0]; g.beginPath(); g.roundRect(x, y, 27, 27, i === 3 || i === 4 || i === 6 || i === 10 ? 13 : 4); g.fill(); g.fillStyle = c[1]; g.beginPath(); g.arc(x + 13.5, y + 13.5, 6.5, 0, 7); g.fill(); g.fillStyle = 'rgba(240,243,246,0.85)'; g.fillRect(x - 4, y + 32, 35, 3); if (i % 3 === 0) g.fillRect(x + 2, y + 38, 22, 3); });
      g.fillStyle = '#17191d'; g.fillRect(0, h - 26, w, 26); g.fillStyle = '#e9edf0'; for (const [dx, dy] of [[0, 0], [7, 0], [0, 7], [7, 7]]) g.fillRect(14 + dx, h - 20 + dy, 6, 6);
      g.fillStyle = '#eceff1'; g.fillRect(44, h - 23, 208, 20); g.fillStyle = '#7c848b'; g.font = '11px sans-serif'; g.fillText('Type here to search', 62, h - 9);
      ['#e9edf0', '#cfd6db', '#2f9be0', '#f0c65a', '#f4f4f0', '#2b7fd8'].forEach((c, i) => { g.fillStyle = c; g.fillRect(268 + i * 32, h - 20, 14, 14); }); g.fillStyle = 'rgba(235,238,241,0.9)'; g.font = '10px sans-serif'; g.fillText('10:39', w - 74, h - 15); g.fillText('23/11/2020', w - 88, h - 4);
    });
    /* the phone: a video call, somebody in red against a pale wall, a small picture in the corner (IMG_2815; no likeness) */
    into(g, SCREEN.phone, (w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#cfd3d2'); gr.addColorStop(1, '#a9a49a'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#231b18'; g.beginPath(); g.ellipse(w * 0.5, h * 0.52, 50, 74, 0, 0, 7); g.fill(); g.fillStyle = '#d3a88e'; g.beginPath(); g.ellipse(w * 0.5, h * 0.52, 31, 41, 0, 0, 7); g.fill(); g.fillStyle = '#a3262b'; g.beginPath(); g.ellipse(w * 0.5, h * 0.92, 92, 96, 0, 0, 7); g.fill(); g.fillStyle = '#3a3532'; g.fillRect(w - 62, 34, 46, 78); g.fillStyle = '#14181c'; g.beginPath(); g.roundRect(w * 0.28, -6, w * 0.44, 24, 10); g.fill(); });
    into(g, SCREEN.router, (w, h) => { for (let i = 0; i < 6; i++) { g.fillStyle = i < 4 ? '#58d36a' : '#2f8be8'; g.fillRect(6 + i * 20, 4, 8, h - 8); } });
    into(g, SCREEN.game, (w, h) => { g.fillStyle = '#08090b'; g.fillRect(0, 0, w, h); });
  }, { repeat: false });
}

/** one of the speakers: an almond in plan, drawn up and leaning back, cloth round it, a grey lid cut on the slant, on a silver ring */
function speaker(b, m, x, y, z, led) {
  b.push(x, y, z, 90);                                                                    // its face towards −x (him)
  const ring = []; for (let k = 0; k < 24; k++) { const a = k / 24 * Math.PI * 2; ring.push([Math.sin(a) * 0.054, 0.0065, -0.012 + Math.cos(a) * 0.054]); }
  tube(b, m.silver, ring, 0.0062, { smooth: true, closed: true, seg: 48, radial: 8 });
  for (const s of [-1, 1]) rbox(b, m.silver, s * 0.03 - 0.008, 0.004, 0.018, s * 0.03 + 0.008, 0.024, 0.036, 0.004);
  const hw = 0.043, H = 0.262, out = (a, k) => { const c = Math.cos(a), q = Math.sin(a), w = hw * (1 - 0.06 * k); return [c * w, q > 0 ? q * 0.02 : q * 0.034]; }, lean = v => -0.045 * v, top = (px, pz) => H + pz * -0.32;
  const at = (a, v) => { const [px, pz] = out(a, v), yy = 0.02 + (top(px, pz) - 0.02) * v; return [px, yy, pz + 0.014 + lean(v)]; };
  cloth(b, m.knit, (s, t) => at(-s * Math.PI * 2, t), 36, 8, { U: 9, V: 9 });
  const lid = []; for (let k = 0; k <= 36; k++) lid.push(at(-k / 36 * Math.PI * 2, 1));
  cloth(b, m.greyMetal, (s, t) => { const p = at(-s * Math.PI * 2, 1), c = [0, top(0, 0), 0.014 + lean(1)]; return [c[0] + (p[0] - c[0]) * (1 - t), p[1] + 0.0008 + (c[1] - p[1]) * t, c[2] + (p[2] - c[2]) * (1 - t)]; }, 36, 2, { flip: true });
  tube(b, m.greyMetal, lid, 0.0016, { smooth: true, seg: 60, radial: 5, caps: false });
  if (led) b.sphere(m.red, 0.0, 0.034, 0.0345, 0.0032, { seg: 8, cast: false });
  b.pop();
}

export function buildTech(b, m) {
  const T = TABLE, th = T.h;
  /* ── the laptop, open towards where he sat (facing the wall), in a frame of its own: x across, z towards him ── */
  const kx = 2.672, kz = 3.09, lw = 0.181, ld = 0.127;
  b.push(kx, th, kz, 90);
  rbox(b, m.laptop, -lw, 0.003, -ld, lw, 0.0205, ld, 0.006, { seg: 3 });
  card(b, m.deck, 2 * lw - 0.01, 2 * ld - 0.012, 0, 0.0209, 0.001, { rx: -90 });
  for (const s of [-1, 1]) for (const t of [-1, 1]) b.cyl(m.black, s * 0.15, 0, t * 0.1, 0.008, 0.004, { seg: 10 });
  const lean = 17, L = 0.243, ca = Math.cos(lean * Math.PI / 180), sa = Math.sin(lean * Math.PI / 180), hy = 0.018, hz = -ld + 0.004, on = (v, d) => [hy + ca * v - sa * d * -1 * 0, hz - sa * v + ca * d];
  const [ly, lz] = on(L / 2, 0); rbox(b, m.laptop, -lw, ly - L / 2, lz - 0.0035, lw, ly + L / 2, lz + 0.0035, 0.0033, { rx: -lean, seg: 3 });
  const [by, bz] = on(L / 2 + 0.002, 0.0039); card(b, m.bezel, 2 * lw - 0.006, L - 0.008, 0, by + sa * 0.0039, bz, { rx: -lean });
  const [sy, sz] = on(L / 2 + 0.008, 0.0044); card(b, m.screens, 0.342, 0.1935, 0, sy + sa * 0.0044, sz, { rx: -lean, atlas: SCREENS.laptop });
  b.cyl(m.laptop, -0.13, hy - 0.002, hz, 0.0065, 0.26, { rz: -90, seg: 12 });
  b.pop();
  /* ── the two speakers either side behind the laptop; the right one's red light ── */
  speaker(b, m, 2.865, th, 2.875, false); speaker(b, m, 2.855, th, 3.405, true);
  /* ── the pad and the blue mouse at his right hand; the leads ── */
  const px = 2.605, pz = 3.418;
  slab(b, m.black, [[px - 0.09, pz - 0.12], [px + 0.09, pz - 0.12], [px + 0.09, pz + 0.12], [px - 0.09, pz + 0.12]], th, th + 0.0028, { bevel: 0.0008 });
  card(b, m.prints, 0.24, 0.18, px, th + 0.0031, pz, { rx: -90, ry: 90, atlas: PRINTS.pad });
  mouse(b, m, px - 0.018, th + 0.003, pz - 0.026);
  const lead = (pts, r = 0.0024, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.012, radial: 6 });
  lead([[2.94, th + 0.01, 2.9], [2.985, th + 0.004, 2.96], [2.93, th + 0.003, 3.0], [2.86, th + 0.003, 2.93], [2.79, th + 0.003, 2.86], [2.7, th + 0.004, 2.855], [2.67, th + 0.011, 2.885], [2.67, th + 0.011, 2.902]]);
  lead([[2.94, th + 0.01, 3.38], [3.0, th + 0.004, 3.33], [2.99, th + 0.012, 3.22], [2.95, th + 0.004, 3.16], [3.01, th + 0.016, 3.12], [2.97, th + 0.004, 3.05], [2.98, th + 0.004, 2.96]]);
  lead([[2.76, th + 0.011, 2.9], [2.76, th + 0.011, 2.875], [2.84, th + 0.012, 2.82], [2.95, th + 0.004, 2.81], [3.04, th + 0.004, 2.84], [3.1, th - 0.02, 2.84], [3.13, 0.5, 2.8], [3.17, 0.24, 2.86], [3.18, 0.27, 2.95]], 0.0034);
  lathe(b, m.cable, [[0.001, 0], [0.007, 0.002], [0.007, 0.026], [0.001, 0.028]], 2.83, th + 0.014, 2.832, { rx: 90, ry: -60, seg: 10 });
  b.cyl(m.jackGreen, 2.67, th + 0.0115, 2.878, 0.0042, 0.024, { rx: 90, seg: 10 }); b.cyl(m.jackRed, 2.745, th + 0.0115, 2.874, 0.006, 0.006, { rx: 90, seg: 10 });
  lead([[2.8, th + 0.004, 3.29], [2.82, th + 0.004, 3.34], [2.8, th + 0.004, 3.45], [2.86, th + 0.004, 3.5]], 0.0026); rbox(b, m.black, 2.79, th, 3.262, 2.812, th + 0.009, 3.3, 0.003, { ry: -14 }); rbox(b, m.silver, 2.782, th + 0.002, 3.244, 2.796, th + 0.007, 3.263, 0.001, { ry: -14 });
  /* the socket on the wall under the table, the plugs in it, the leads down to it, the charger on the floor (IMG_4538) */
  rbox(b, m.white, W - 0.008, 0.28, 2.9, W, 0.355, 3.03, 0.003); rbox(b, m.black, W - 0.05, 0.285, 2.915, W - 0.007, 0.34, 2.955, 0.006); rbox(b, m.black, W - 0.075, 0.275, 2.965, W - 0.007, 0.35, 3.02, 0.008);
  lead([[W - 0.04, 0.285, 2.935], [W - 0.05, 0.12, 2.95], [W - 0.08, 0.006, 3.05], [W - 0.2, 0.005, 3.22], [W - 0.1, 0.005, 3.36], [W - 0.06, 0.006, 3.24], [W - 0.12, 0.03, 3.18]], 0.0032); rbox(b, m.charger, W - 0.17, 0, 3.12, W - 0.11, 0.03, 3.24, 0.006, { ry: 24 });
  /* ── the coffee: a clear cup of milky iced coffee, its band, its lid, a black straw (IMG_4609) ── */
  const cx = 2.665, cz = 2.83;
  lathe(b, m.coffee, [[0.001, 0], [0.028, 0], [0.03, 0.004], [0.0425, 0.122], [0.001, 0.123]], cx, th, cz, { seg: 28 });
  lathe(b, m.prints, [[0.0338, 0.026], [0.0412, 0.096]], cx, th, cz, { seg: 28, atlas: PRINTS.label, ry: -90 });
  lathe(b, m.lid, [[0.0435, 0.117], [0.0465, 0.12], [0.0465, 0.127], [0.043, 0.13], [0.04, 0.131], [0.036, 0.15], [0.02, 0.158], [0.001, 0.159]], cx, th, cz, { seg: 28 });
  tube(b, m.black, [[cx + 0.002, th + 0.15, cz], [cx + 0.014, th + 0.245, cz - 0.022]], 0.0036, { caps: false, seg: 1, radial: 8 });
  /* the receipt, the café's brown napkin over it, a white plastic spoon (IMG_4547) */
  cloth(b, m.prints, (s, t) => [2.805 + t * 0.17, th + 0.0015 + 0.004 * Math.sin(t * 5) * (1 - s), 3.475 + s * 0.1 - t * 0.012], 5, 8, { atlas: PRINTS.receipt, flip: true });
  cloth(b, m.prints, (s, t) => { const a = 0.45, u = (s - 0.5) * 0.165, v = (0.5 - t) * 0.115; return [2.875 + u * Math.cos(a) - v * Math.sin(a), th + 0.004 + 0.012 * Math.pow(s, 2) * Math.sin(t * 3.1) + 0.003 * Math.sin(s * 7), 3.505 + u * Math.sin(a) + v * Math.cos(a)]; }, 9, 7, { atlas: PRINTS.kraft, flip: true });
  tube(b, m.spoon, [[2.825, th + 0.011, 3.487], [2.875, th + 0.013, 3.512], [2.925, th + 0.012, 3.53]], 0.003, { smooth: true, radial: 6 }); b.sphere(m.spoon, 2.805, th + 0.0115, 3.478, 0.018, { sx: 1.25, sy: 0.22, sz: 0.8, seg: 12 });
  /* the roll of tissue, its paper printed with small waves (IMG_4526) */
  lathe(b, m.tissue, [[0.019, 0], [0.053, 0], [0.0555, 0.003], [0.0555, 0.099], [0.053, 0.102], [0.019, 0.102], [0.019, 0.0]], 3.0, th, 3.14, { seg: 30 }); lathe(b, m.kraft, [[0.019, 0.001], [0.019, 0.101], [0.0175, 0.101], [0.0175, 0.001]], 3.0, th, 3.14, { seg: 18 });
  cloth(b, m.tissue, (s, t) => [3.0 - 0.0557 - 0.004 * t * t, th + 0.101 - t * 0.14 + (t > 0.72 ? (t - 0.72) * 0.14 : 0), 3.14 - 0.03 + (s - 0.5) * 0.001 - 0.02 + s * 0.1 * 0], 1, 1);
  /* the phone on its little stand beside the screen (IMG_2815) */
  const qx = 2.815, qz = 3.305;
  for (const s of [-0.026, 0.026]) tube(b, m.black, [[qx + 0.055, th + 0.003, qz + s], [qx - 0.012, th + 0.003, qz + s], [qx + 0.02, th + 0.075, qz + s]], 0.003, { bend: 0.008 });
  rbox(b, m.phone, qx + 0.003, th + 0.008, qz - 0.036, qx + 0.011, th + 0.152, qz + 0.036, 0.0038, { rz: -20, seg: 3 }); card(b, m.screens, 0.066, 0.137, qx + 0.0028, th + 0.0815, qz, { rx: -20, ry: 90, atlas: SCREENS.phone });

  /* ── the television: its plate on the wall, the arm, the deep black back with its edges cut away, the grey frame, the
     dark glass; its leads down to the desk (IMG_4526, IMG_4532, IMG_4538) ── */
  const mz = TV.z + 0.03; rbox(b, m.black, W - 0.012, TV.y - 0.055, mz - 0.035, W, TV.y + 0.1, mz + 0.035, 0.003);
  b.push(TV.x, TV.y, TV.z, 90 - TV.turn);
  const w2 = TV.w / 2, h2 = TV.h / 2, d0 = -0.02, d1 = -0.085;
  hexa(b, m.tvBack, [[-w2 + 0.004, h2 - 0.004, d0], [w2 - 0.004, h2 - 0.004, d0], [w2 - 0.075, h2 - 0.06, d1], [-w2 + 0.075, h2 - 0.06, d1]], [[-w2 + 0.004, -h2 + 0.004, d0], [w2 - 0.004, -h2 + 0.004, d0], [w2 - 0.075, -h2 + 0.02, d1], [-w2 + 0.075, -h2 + 0.02, d1]]);
  for (const [xa, ya, xb, yb] of [[-w2, h2 - 0.019, w2, h2], [-w2, -h2, w2, -h2 + 0.028], [-w2, -h2, -w2 + 0.019, h2], [w2 - 0.019, -h2, w2, h2]]) rbox(b, m.tvFrame, xa, ya, d0 - 0.002, xb, yb, 0, 0.005, { seg: 2 });
  rbox(b, m.tvGlass, -w2 + 0.016, -h2 + 0.024, -0.012, w2 - 0.016, h2 - 0.016, -0.005, 0.001); b.cyl(m.greyMetal, 0, -h2 + 0.013, 0.0005, 0.006, 0.001, { rx: 90, seg: 14, cast: false });
  b.pop();
  tube(b, m.black, [[W - 0.01, TV.y + 0.03, mz], [W - 0.05, TV.y + 0.03, mz + 0.03], [TV.x + 0.08, TV.y + 0.03, mz + 0.06]], 0.012, { bend: 0.02, caps: false }); b.cyl(m.black, W - 0.03, TV.y - 0.01, mz + 0.012, 0.016, 0.08, { seg: 12 });
  lead([[TV.x + 0.07, TV.y - 0.06, TV.z + 0.22], [W - 0.02, TV.y - 0.12, TV.z + 0.24], [W - 0.03, TV.y - 0.26, TV.z + 0.24], [W - 0.022, 0.72, TV.z + 0.2], [W - 0.04, DESK.h + 0.01, TV.z + 0.17]], 0.0038); lead([[TV.x + 0.05, TV.y - 0.2, TV.z + 0.1], [W - 0.07, TV.y - 0.27, TV.z + 0.12], [W - 0.05, 0.72, TV.z + 0.13], [W - 0.07, DESK.h + 0.01, TV.z + 0.14]], 0.0022);
}

/* the blue mouse, long and high-shouldered, grey along its flank, a dark wheel (a Logitech of the M330 kind) */
function mouse(b, m, x, y, z) {
  b.push(x, y, z, 90);
  const prof = (u, v) => { const w = 0.033 + 0.004 * Math.cos(v * 2.2 - 0.6) - 0.006 * Math.pow(Math.abs(v), 3), h = 0.036 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(v * 0.98 + 0.06), 2.6)), 0.55) * (1 - 0.14 * Math.max(0, -v)); return [w, h]; };
  cloth(b, m.blue, (s, t) => { const v = t * 2 - 1, a = Math.PI * s, [w, h] = prof(0, v); return [Math.cos(a) * w * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(v), 6)), 0.5), 0.004 + Math.pow(Math.sin(a), 0.75) * h, v * 0.053]; }, 22, 26, { flip: false });
  cloth(b, m.mouseGrey, (s, t) => { const v = t * 1.7 - 0.85, [w, h] = prof(0, v), a = Math.PI * (0.985 - s * 0.17); return [Math.cos(a) * (w + 0.0006), 0.0045 + Math.pow(Math.sin(a), 0.75) * h + 0.0004, v * 0.053]; }, 5, 18);
  b.cyl(m.black, 0.003, 0.033, -0.027, 0.007, 0.006, { rz: 90, seg: 14 });
  b.pop();
}
