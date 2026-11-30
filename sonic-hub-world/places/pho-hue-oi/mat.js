/* The surfaces of the dining room, drawn on canvases like everything in Nơi chốn (no image is loaded; no logo is
   drawn). Colours are taken off his pictures of 14/8/2021. Nothing here is made when the module is read: each is made
   the first time the room is built, and kept (the world carries this module and builds the room when he walks in). */
import * as THREE from 'three';
import { canvasTex, plateTex, rng, shade, M, concreteTex } from '../../engine/tex.js';

const cache = new Map();
const once = (k, f) => { let v = cache.get(k); if (!v) cache.set(k, v = f()); return v; };
const std = o => new THREE.MeshStandardMaterial(o);

/* ── the wall of old barn planks ── rows 0.13 m high, lengths as they came, greys, browns, a few bleached and a few
   nearly black (7751, 7752, 7756). One repeat is 4.16 m long and 2.08 m high: sixteen rows. */
export const BARN = { w: 4.16, h: 2.08, rows: 16 };
const PLANK = [['#6f6962', 3], ['#857f76', 3], ['#5c5750', 3], ['#9a948a', 2], ['#5f4d3f', 3], ['#6e5a48', 3], ['#544234', 2], ['#7d6b58', 2],
  ['#aea697', 1], ['#bcb4a4', 1], ['#40392f', 2], ['#4a3c30', 2], ['#332e29', 1], ['#7a5a40', 1], ['#86705a', 1]];
/** rough-sawn grain as a strip of streaks, laid over each board (multiplied in): made once, cheap to stamp */
function streaks(R) {
  const c = document.createElement('canvas'); c.width = 512; c.height = 64; const g = c.getContext('2d'), im = g.createImageData(512, 64), d = im.data;
  for (let y = 0; y < 64; y++) { let v = 0.5 + R() * 0.4; for (let x = 0; x < 512; x++) { if (R() < 0.035) v = 0.35 + R() * 0.65; const n = Math.max(0, Math.min(1, v + (R() - 0.5) * 0.3)), k = (y * 512 + x) * 4, q = 120 + n * 135; d[k] = q; d[k + 1] = q - 4; d[k + 2] = q - 10; d[k + 3] = 255; } }
  g.putImageData(im, 0, 0); return c;
}
const barnTex = () => once('barn', () => canvasTex(2048, 1024, (g, w, h) => {
  const R = rng(7751), rh = h / BARN.rows, pm = w / BARN.w, total = PLANK.reduce((a, p) => a + p[1], 0);
  const pick = () => { let k = R() * total; for (const [c, n] of PLANK) { k -= n; if (k <= 0) return c; } return PLANK[0][0]; };
  g.fillStyle = '#2c2621'; g.fillRect(0, 0, w, h);
  let last = ''; const rough = streaks(R);
  const plank = (x, y, len, c, seed) => {
    const Q = rng(seed);
    g.save(); g.beginPath(); g.rect(x + 0.8, y + 0.6, len - 1.6, rh - 1.2); g.clip();
    g.fillStyle = c; g.fillRect(x, y, len, rh);
    g.globalCompositeOperation = 'multiply'; g.globalAlpha = 0.55 + Q() * 0.4; g.drawImage(rough, (Q() * 200) | 0, (Q() * 30) | 0, 200 + ((Q() * 110) | 0), 30, x, y, len, rh); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    // the board's own weather: lighter and darker stretches along it
    for (let i = 0; i < 5; i++) { const xx = x + Q() * len, ww = len * (0.15 + Q() * 0.5), gr = g.createLinearGradient(xx, 0, xx + ww, 0), a = 0.05 + Q() * 0.11, k = Q() < 0.5 ? '0,0,0' : '255,240,215'; gr.addColorStop(0, `rgba(${k},0)`); gr.addColorStop(0.5, `rgba(${k},${a})`); gr.addColorStop(1, `rgba(${k},0)`); g.fillStyle = gr; g.fillRect(xx, y, ww, rh); }
    // the grain: long lines along the board, drifting a little
    const n = 70 + (Q() * 60 | 0);
    for (let i = 0; i < n; i++) {
      const yy = y + Q() * rh, ll = len * (0.3 + Q() * 0.9), xx = x + Q() * len - ll * 0.3, dark = Q() < 0.68;
      g.strokeStyle = (dark ? 'rgba(24,14,8,' : 'rgba(255,238,214,') + (0.03 + Q() * Q() * (dark ? 0.3 : 0.2)).toFixed(3) + ')'; g.lineWidth = 0.5 + Q() * 1.5;
      g.beginPath(); g.moveTo(xx, yy); g.bezierCurveTo(xx + ll * 0.3, yy + (Q() - 0.5) * 5, xx + ll * 0.65, yy + (Q() - 0.5) * 5, xx + ll, yy + (Q() - 0.5) * 3); g.stroke();
    }
    // a cathedral or two where the saw crossed the rings
    if (Q() < 0.55) { const cx = x + len * (0.2 + Q() * 0.6), cy = y + rh * (0.3 + Q() * 0.4); for (let k = 1; k <= 5; k++) { g.strokeStyle = `rgba(30,18,10,${(0.1 + Q() * 0.1).toFixed(3)})`; g.lineWidth = 1; g.beginPath(); g.ellipse(cx, cy, k * (16 + Q() * 9), k * 2.6, 0, 0, 7); g.stroke(); } }
    // knots
    if (Q() < 0.5) { const kx = x + 20 + Q() * (len - 40), ky = y + rh * (0.25 + Q() * 0.5), kr = 3 + Q() * 5; g.fillStyle = 'rgba(28,17,10,0.75)'; g.beginPath(); g.ellipse(kx, ky, kr * 1.3, kr, Q(), 0, 7); g.fill(); for (let k = 1; k <= 3; k++) { g.strokeStyle = 'rgba(28,17,10,0.2)'; g.lineWidth = 1; g.beginPath(); g.ellipse(kx, ky, kr * 1.3 + k * 3.2, kr + k * 2, Q(), 0, 7); g.stroke(); } }
    // the marks of a circular saw across some boards
    if (Q() < 0.16) for (let xx = x + Q() * 9; xx < x + len; xx += 9 + Q() * 8) { g.strokeStyle = `rgba(20,12,8,${(0.02 + Q() * 0.035).toFixed(3)})`; g.lineWidth = 1; g.beginPath(); g.moveTo(xx, y); g.quadraticCurveTo(xx + 5, y + rh / 2, xx - 1, y + rh); g.stroke(); }
    // a nail at either end
    g.fillStyle = 'rgba(15,10,8,0.7)'; for (const nx of [x + 9, x + len - 9]) { g.beginPath(); g.arc(nx, y + rh * (0.25 + Q() * 0.5), 1.3, 0, 7); g.fill(); }
    // grit
    for (let i = 0; i < len * 0.5; i++) { g.fillStyle = `rgba(${Q() < 0.6 ? '0,0,0' : '255,245,225'},${(Q() * 0.09).toFixed(3)})`; g.fillRect(x + Q() * len, y + Q() * rh, 1 + Q() * 2, 1); }
    // a board's upper edge catches the light, its lower edge lies in the next one's shadow
    // weather: grey bloom in patches, darker ends
    for (let i = 0; i < 4; i++) { const xx = x + Q() * len, yy = y + Q() * rh, rr = 20 + Q() * 70, gr = g.createRadialGradient(xx, yy, 2, xx, yy, rr), k = Q() < 0.55 ? '150,146,138' : '40,30,22', a = 0.1 + Q() * 0.16; gr.addColorStop(0, `rgba(${k},${a})`); gr.addColorStop(1, `rgba(${k},0)`); g.fillStyle = gr; g.fillRect(xx - rr, y, rr * 2, rh); }
    g.fillStyle = 'rgba(255,245,225,0.09)'; g.fillRect(x, y + 0.6, len, 1.2); g.fillStyle = 'rgba(0,0,0,0.2)'; g.fillRect(x, y + rh - 3.2, len, 2.6);
    g.restore();
  };
  for (let r = 0; r < BARN.rows; r++) {
    let x = -R() * 1.2 * pm; const y = r * rh;
    while (x < w) {
      const len = (0.45 + R() * R() * 1.5 + R() * 0.25) * pm; let c = pick(); if (c === last) c = pick(); last = c;
      const f = (R() - 0.5) * 0.16, col = shade(c, f), seed = (R() * 1e9) | 0;
      plank(x, y, len, col, seed); if (x + len > w) plank(x - w, y, len, col, seed); if (x < 0) plank(x + w, y, len, col, seed);
      x += len;
    }
  }
}, { aniso: 8 }));

/* ── the tables' tops: a grey-brown "driftwood" laminate, its grain dark and close (7750: grain along the long side) · 1 m ── */
const driftTex = () => once('drift', () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(7750); g.fillStyle = '#625b54'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 26; i++) { const y = R() * h, hh = 10 + R() * 60, gr = g.createLinearGradient(0, y, 0, y + hh), c = R() < 0.55 ? '20,16,12' : '205,196,180', a = 0.05 + R() * 0.1; gr.addColorStop(0, `rgba(${c},0)`); gr.addColorStop(0.5, `rgba(${c},${a})`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.fillRect(0, y, w, hh); }
  for (let i = 0; i < 420; i++) {
    const yy = R() * h, len = w * (0.2 + R() * 0.9), xx = R() * w - len * 0.3, dark = R() < 0.7;
    g.strokeStyle = (dark ? 'rgba(26,22,18,' : 'rgba(190,182,168,') + (0.08 + R() * (dark ? 0.3 : 0.18)).toFixed(3) + ')'; g.lineWidth = 0.5 + R() * 1.6;
    g.beginPath(); g.moveTo(xx, yy); g.bezierCurveTo(xx + len * 0.3, yy + (R() - 0.5) * 6, xx + len * 0.65, yy + (R() - 0.5) * 6, xx + len, yy + (R() - 0.5) * 4); g.stroke();
  }
  for (let k = 0; k < 5; k++) { const cx = R() * w, cy = R() * h; for (let j = 1; j <= 6; j++) { g.strokeStyle = `rgba(24,20,16,${(0.07 + R() * 0.1).toFixed(3)})`; g.lineWidth = 1; g.beginPath(); g.ellipse(cx, cy, j * (22 + R() * 10), j * 3, 0, 0, 7); g.stroke(); } }
  for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.06).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1 + R() * 3, 1); }
}));

/* ── the arcade's piers: split-face block, tan, in courses of 20 cm, half-bond [sv]; "stone-faced" in 7779 · 1.6 m ── */
const blockTex = () => once('block', () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(3203), C = ['#c2a983', '#b59c76', '#cdb58f', '#a88f6a', '#bba27c'], rows = 8, cols = 4, rh = h / rows, cw = w / cols;
  g.fillStyle = '#8d7a5e'; g.fillRect(0, 0, w, h);
  for (let r = 0; r < rows; r++) for (let c = -1; c < cols; c++) {
    const x = c * cw + (r % 2 ? cw / 2 : 0), y = r * rh, col = shade(C[(R() * C.length) | 0], (R() - 0.5) * 0.12);
    g.fillStyle = col; g.fillRect(x + 2, y + 2, cw - 4, rh - 4);
    for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(${R() < 0.55 ? '40,30,18' : '255,246,226'},${(R() * 0.16).toFixed(3)})`; g.fillRect(x + 2 + R() * (cw - 6), y + 2 + R() * (rh - 6), 1 + R() * 4, 1 + R() * 3); }
    const gr = g.createLinearGradient(0, y, 0, y + rh); gr.addColorStop(0, 'rgba(255,245,225,0.14)'); gr.addColorStop(1, 'rgba(0,0,0,0.16)'); g.fillStyle = gr; g.fillRect(x + 2, y + 2, cw - 4, rh - 4);
  }
}));

/* ── words: plain letters, no trade mark ── */
const FACE = '"Helvetica Neue", Helvetica, Arial, "Liberation Sans", "DejaVu Sans", sans-serif';
/** letters cut out and stood off a wall: the canvas is clear but for the letters. The word fills the canvas from side
    to side and its capitals stand `LETTERS.cap` of the canvas's height (on the wall the word is eight times as wide
    as its letters are tall: 7756). A plain face, drawn a little fat: not the shop's own lettering. */
export const LETTERS = { w: 1024, h: 160, cap: 0.8 };
const lettersTex = (text, colour, key) => once('letters' + key, () => plateTex(LETTERS.w, LETTERS.h, (g, w, h) => {
  g.clearRect(0, 0, w, h); g.fillStyle = g.strokeStyle = colour; g.textBaseline = 'alphabetic'; g.lineWidth = 5; g.lineJoin = 'round';
  const px = Math.round(h * LETTERS.cap / 0.716); g.font = `bold ${px}px ${FACE}`;
  const ws = [...text].map(c => g.measureText(c).width), sum = ws.reduce((a, b) => a + b, 0), gap = 5, sx = Math.min(1, (w - 12 - gap * (text.length - 1)) / sum);
  let x = 6; const y = h - (h - h * LETTERS.cap) / 2;
  [...text].forEach((c, i) => { g.save(); g.translate(x, y); g.scale(sx, 1); g.fillText(c, 0, 0); g.strokeText(c, 0, 0); g.restore(); x += ws[i] * sx + gap; });
}));
/** a black board with a heading and a list, as hangs over the counter of such a shop */
const boardTex = (i, head, lines) => once('board' + i, () => plateTex(512, 340, (g, w, h) => {
  g.fillStyle = '#161514'; g.fillRect(0, 0, w, h); g.strokeStyle = '#3a3835'; g.lineWidth = 6; g.strokeRect(3, 3, w - 6, h - 6);
  g.fillStyle = '#e8402f'; g.font = `bold 40px ${FACE}`; g.textBaseline = 'top'; g.fillText(head, 26, 20);
  g.fillStyle = '#efe9dc'; g.font = `24px ${FACE}`; let y = 76; for (const l of lines) { if (l === '') { y += 10; continue; } if (l.startsWith('#')) { g.fillStyle = '#e8402f'; g.font = `bold 28px ${FACE}`; g.fillText(l.slice(1), 26, y + 2); g.fillStyle = '#efe9dc'; g.font = `24px ${FACE}`; y += 36; continue; } g.fillText(l, 26, y); y += 29; }
}));
/** a small plate with a word on it (the toilets' door, the shop across the lot) */
const wordTex = (text, fg, bg, w = 256, h = 64, px = 40) => once(`word${text}${fg}${bg}${w}x${h}`, () => plateTex(w, h, (g, ww, hh) => {
  g.clearRect(0, 0, ww, hh); if (bg) { g.fillStyle = bg; g.fillRect(0, 0, ww, hh); }
  g.fillStyle = fg; g.font = `bold ${px}px ${FACE}`; g.textAlign = 'center'; g.textBaseline = 'middle';
  const lines = text.split('|'), lh = px * 1.25; lines.forEach((l, i) => { const sx = Math.min(1, (ww * 0.9) / g.measureText(l).width); g.save(); g.translate(ww / 2, hh / 2 + 2 + (i - (lines.length - 1) / 2) * lh); g.scale(sx, 1); g.fillText(l, 0, 0); g.restore(); });
}));
/** a word bent in neon tube: the glow round it, the tube's bright core */
const neonTex = text => once('neon' + text, () => plateTex(256, 96, (g, w, h) => {
  g.clearRect(0, 0, w, h); g.font = `bold 62px ${FACE}`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
  g.shadowColor = 'rgba(255,40,30,0.9)'; g.shadowBlur = 14; g.strokeStyle = '#ff3a2a'; g.lineWidth = 7; g.strokeText(text, w / 2, h / 2 + 3);
  g.shadowBlur = 0; g.strokeStyle = '#ffd2c8'; g.lineWidth = 2.5; g.strokeText(text, w / 2, h / 2 + 3);
}));
/** a bowl of phở seen from above: broth, the noodles under it, slices of beef, onion, scallion, coriander */
const phoTex = seed => once('pho' + seed, () => plateTex(256, 256, (g, w, h) => {
  const R = rng(seed * 31 + 5), c = w / 2; g.clearRect(0, 0, w, h);
  g.save(); g.beginPath(); g.arc(c, c, c - 1, 0, 7); g.clip();
  const gr = g.createRadialGradient(c, c, 10, c, c, c); gr.addColorStop(0, '#a8793c'); gr.addColorStop(1, '#7c5424'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.lineCap = 'round';
  for (let i = 0; i < 46; i++) { g.strokeStyle = `rgba(240,230,205,${(0.5 + R() * 0.4).toFixed(2)})`; g.lineWidth = 5 + R() * 2; const a = R() * 7, r0 = R() * c * 0.7, x = c + Math.cos(a) * r0, y = c + Math.sin(a) * r0; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + (R() - 0.5) * 120, y + (R() - 0.5) * 120, x + (R() - 0.5) * 120, y + (R() - 0.5) * 120, x + (R() - 0.5) * 150, y + (R() - 0.5) * 150); g.stroke(); }
  for (let i = 0; i < 7; i++) { const a = R() * 7, r0 = R() * c * 0.55; g.save(); g.translate(c + Math.cos(a) * r0, c + Math.sin(a) * r0); g.rotate(R() * 7); g.fillStyle = shade('#9a6a58', (R() - 0.5) * 0.25); g.beginPath(); g.ellipse(0, 0, 30 + R() * 14, 15 + R() * 6, 0, 0, 7); g.fill(); g.fillStyle = 'rgba(190,120,110,0.5)'; g.beginPath(); g.ellipse(4, 2, 16, 7, 0, 0, 7); g.fill(); g.restore(); }
  for (let i = 0; i < 9; i++) { g.strokeStyle = 'rgba(250,245,232,0.85)'; g.lineWidth = 3; const a = R() * 7, r0 = R() * c * 0.7; g.beginPath(); g.arc(c + Math.cos(a) * r0, c + Math.sin(a) * r0, 9 + R() * 8, R() * 7, R() * 7 + 2.4); g.stroke(); }
  for (let i = 0; i < 60; i++) { g.fillStyle = shade(R() < 0.5 ? '#4f8a35' : '#6aa646', (R() - 0.5) * 0.3); const a = R() * 7, r0 = R() * c * 0.8; g.beginPath(); g.ellipse(c + Math.cos(a) * r0, c + Math.sin(a) * r0, 2 + R() * 3.5, 1.5 + R() * 2, R() * 7, 0, 7); g.fill(); }
  for (let i = 0; i < 14; i++) { g.fillStyle = `rgba(255,236,190,${(0.06 + R() * 0.1).toFixed(3)})`; const a = R() * 7, r0 = R() * c * 0.8; g.beginPath(); g.arc(c + Math.cos(a) * r0, c + Math.sin(a) * r0, 5 + R() * 12, 0, 7); g.fill(); }
  g.restore();
}));

export const X = {
  barn: () => once('m-barn', () => std({ map: barnTex(), roughness: 0.92 })),
  drift: () => once('m-drift', () => std({ map: driftTex(), roughness: 0.7 })),
  /** the floor: sealed grey concrete (a guess: no picture shows the floor well) */
  floor: () => once('m-floor', () => std({ map: concreteTex('#a29e97', 14, 0.6), roughness: 0.8 })),
  block: () => once('m-block', () => std({ map: blockTex(), roughness: 0.95 })),
  red: () => M.plain('#a81c24', 0.55), redDark: () => M.plain('#8f1820', 0.5), black: () => M.plain('#151516', 0.62), blackMatt: () => M.plain('#1b1b1c', 0.9),
  bronze: () => M.plain('#2b2622', 0.5, 0.4), steel: () => M.plain('#c3c6c8', 0.3, 0.9), steelDull: () => M.plain('#9da1a3', 0.45, 0.6),
  wall: () => M.paint('#d9d4c8'), wallDark: () => M.paint('#3a3836'), ceiling: () => M.plain('#1e1e20', 0.95),
  letters: (text, colour = '#b3190f') => once('m-letters' + text, () => { const m = std({ map: lettersTex(text, colour, text), alphaTest: 0.5, roughness: 0.6, side: THREE.DoubleSide }); m.userData.noCast = true; return m; }),
  board: (i, head, lines) => once('m-board' + i, () => std({ map: boardTex(i, head, lines), roughness: 0.8 })),
  word: (text, fg = '#f2efe8', bg = '#2a2a2c', w, h, px) => once(`m-word${text}${fg}${bg}${w}x${h}`, () => { const m = std({ map: wordTex(text, fg, bg, w, h, px), roughness: 0.7, alphaTest: bg ? 0 : 0.5 }); if (!bg) m.userData.noCast = true; return m; }),
  /** the red neon OPEN in the transom: drawn unlit, it burns at every hour the shop is open */
  neon: text => once('m-neon' + text, () => { const m = new THREE.MeshBasicMaterial({ map: neonTex(text), transparent: true, depthWrite: false, side: THREE.DoubleSide, color: new THREE.Color('#ffffff').multiplyScalar(1.6) }); m.userData.noCast = true; return m; }),
  pho: seed => once('m-pho' + seed, () => { const m = std({ map: phoTex(seed), roughness: 0.18, transparent: false, alphaTest: 0.5 }); m.userData.noCast = true; return m; }),
};
