/* What he worked with at the oval table and what stood on the desk (IMG_4547 and IMG_4548 of 23/11/2020, IMG_4609
   of 12/12, IMG_2815 of 3/3/2021): his Lenovo laptop, its keys lit blue, its screen the desktop; the two tall speakers
   on their silver feet, the red light of the right one; the black mouse pad and the blue mouse; the leads across the
   top and down to the socket; an iced coffee from Bánh Mì Kitchen; the brown paper bag and its receipt; the roll of
   tissue (IMG_4521); the television on its arm over the desk, the router by it. And the pictures they wear: one sheet
   of prints (lit by the room) and one of screens (giving their own light). */
import * as P from './plan.js';
import { rbox, tube, lathe, card, cloth } from './shapes.js';
import { canvasTex, rng } from '../../engine/tex.js';

const { W, DESK, TABLE, TV } = P;

/* where each print and screen sits on its sheet (pixels of a 1024 × 1024 sheet; turned into UVs below) */
const PRINT = { pad: [0, 0, 512, 384], label: [512, 0, 1024, 96], kraft: [512, 96, 768, 352], receipt: [768, 96, 1024, 352], sticker: [512, 352, 640, 416], micro: [0, 384, 512, 672], blue: [640, 352, 704, 416] };
const SCREEN = { laptop: [0, 0, 512, 288], keys: [512, 0, 1024, 192], phone: [0, 320, 112, 512], router: [512, 200, 576, 216] };
const uvOf = ([x0, y0, x1, y1], S = 1024) => [x0 / S, 1 - y1 / S, x1 / S, 1 - y0 / S];
export const PRINTS = Object.fromEntries(Object.entries(PRINT).map(([k, v]) => [k, uvOf(v)]));
export const SCREENS = Object.fromEntries(Object.entries(SCREEN).map(([k, v]) => [k, uvOf(v)]));

/** the sheet of prints: the mouse pad, the cup's band, the paper bag's stamp, the receipt, the laptop's sticker, the
 *  microwave's front */
export function printsTex() {
  return canvasTex(1024, 1024, (g) => {
    g.fillStyle = '#808080'; g.fillRect(0, 0, 1024, 1024);
    const R = rng(13), at = (r, f) => { g.save(); g.beginPath(); g.rect(r[0], r[1], r[2] - r[0], r[3] - r[1]); g.clip(); g.translate(r[0], r[1]); f(r[2] - r[0], r[3] - r[1]); g.restore(); };
    /* the pad: black cloth, a green rune pattern across its far half, the name small in a corner (IMG_4547) */
    at(PRINT.pad, (w, h) => {
      g.fillStyle = '#111312'; g.fillRect(0, 0, w, h);
      g.strokeStyle = 'rgba(95,140,55,0.55)'; g.lineWidth = 3;
      for (let i = 0; i < 26; i++) { g.beginPath(); const x = w * (0.45 + R() * 0.6), y = R() * h; g.moveTo(x, y); for (let k = 0; k < 4; k++) g.lineTo(x + (R() - 0.5) * 90, y + (R() - 0.5) * 90); g.stroke(); }
      g.fillStyle = 'rgba(140,190,80,0.85)'; g.font = 'italic bold 30px sans-serif'; g.fillText('Goliathus', 22, h - 26);
      g.fillStyle = 'rgba(120,170,70,0.6)'; g.font = 'bold 16px sans-serif'; g.fillText('RAZER', 24, h - 64);
    });
    /* the cup's band: black, the shop's name in white on two lines (IMG_4609) */
    at(PRINT.label, (w, h) => {
      g.fillStyle = '#e8dcc4'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#151413'; g.fillRect(w * 0.3, 6, w * 0.4, h - 12);
      g.fillStyle = '#f4f1ea'; g.textAlign = 'center'; g.font = 'bold 30px sans-serif'; g.fillText('BÁNH MÌ', w / 2, h * 0.45); g.fillText('KITCHEN', w / 2, h * 0.85); g.textAlign = 'left';
    });
    /* the paper bag: brown kraft, a dark round stamp */
    at(PRINT.kraft, (w, h) => {
      g.fillStyle = '#b48a5c'; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 900; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '90,60,30' : '230,200,160'},${(R() * 0.12).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 2); }
      g.strokeStyle = 'rgba(80,30,25,0.85)'; g.lineWidth = 6; g.beginPath(); g.arc(w * 0.5, h * 0.42, 52, 0, 7); g.stroke();
      g.fillStyle = 'rgba(80,30,25,0.85)'; for (let k = 0; k < 4; k++) g.fillRect(w * 0.5 - 36 + R() * 6, h * 0.36 + k * 9, 60 + R() * 12, 4);
      g.fillStyle = 'rgba(80,30,25,0.6)'; g.fillRect(w * 0.25, h * 0.74, w * 0.5, 5);
    });
    /* the receipt: white paper, grey lines of print */
    at(PRINT.receipt, (w, h) => {
      g.fillStyle = '#f2f0ea'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(60,60,60,0.55)';
      for (let y = 18; y < h - 10; y += 11) { const l = 40 + R() * (w - 80); g.fillRect(16, y, l, 4); if (R() < 0.6) g.fillRect(w - 60, y, 40, 4); }
    });
    /* the laptop's sticker on its palm rest */
    at(PRINT.sticker, (w, h) => { g.fillStyle = '#eceae4'; g.fillRect(0, 0, w, h); g.fillStyle = '#5d6066'; g.font = 'bold 13px sans-serif'; g.fillText('IdeaPad L340', 8, 22); g.fillText('Gaming', 8, 40); g.fillStyle = '#2d7fd2'; g.fillRect(w - 26, 10, 16, 16); g.fillStyle = '#7fb341'; g.fillRect(w - 26, 34, 16, 16); });
    at(PRINT.blue, (w, h) => { g.fillStyle = '#2a73d2'; g.fillRect(0, 0, w, h); });
    /* the microwave's front: its dark door and window, the panel and two knobs, the name (IMG_4523) */
    at(PRINT.micro, (w, h) => {
      g.fillStyle = '#121213'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#1d2023'; g.fillRect(22, 24, w * 0.64, h - 52); g.fillStyle = 'rgba(130,140,146,0.16)'; g.fillRect(34, 36, w * 0.3, h - 76);
      g.fillStyle = '#2a2c2e'; g.fillRect(w * 0.64 + 26, 18, 5, h - 40);
      g.fillStyle = '#d8d8d4'; g.font = '16px sans-serif'; g.fillText('Hanabishi', 30, h - 12);
      for (const y of [0.34, 0.68]) { g.fillStyle = '#48494b'; g.beginPath(); g.arc(w * 0.84, h * y, 26, 0, 7); g.fill(); g.fillStyle = '#c9c9c6'; g.fillRect(w * 0.84 - 2.5, h * y - 22, 5, 17); }
    });
  });
}

/** the sheet of screens: the laptop's desktop, its lit keys, the phone, the router's lights */
export function screensTex() {
  return canvasTex(1024, 1024, (g) => {
    g.fillStyle = '#000'; g.fillRect(0, 0, 1024, 1024);
    const at = (r, f) => { g.save(); g.beginPath(); g.rect(r[0], r[1], r[2] - r[0], r[3] - r[1]); g.clip(); g.translate(r[0], r[1]); f(r[2] - r[0], r[3] - r[1]); g.restore(); };
    /* the desktop: black, a column of icons down the left, the bar along the bottom with its search box (IMG_4547) */
    at(SCREEN.laptop, (w, h) => {
      g.fillStyle = '#050608'; g.fillRect(0, 0, w, h);
      const C = ['#7fb3e8', '#e8c35a', '#4fa3e0', '#e05a4f', '#5ac46b', '#e8e8e8', '#4f7fe0', '#f2a03c', '#9a6fe0'];
      C.forEach((c, i) => { g.fillStyle = c; g.fillRect(9, 8 + i * 27, 14, 14); g.fillStyle = 'rgba(230,235,240,0.75)'; g.fillRect(6, 25 + i * 27, 20, 2); });
      g.fillStyle = '#16181c'; g.fillRect(0, h - 15, w, 15);
      g.fillStyle = '#3a8ee6'; g.fillRect(4, h - 12, 9, 9); g.fillStyle = '#2b2e33'; g.fillRect(18, h - 12, 110, 9); g.fillStyle = 'rgba(200,205,210,0.5)'; g.fillRect(22, h - 9, 50, 3);
      for (let i = 0; i < 6; i++) { g.fillStyle = ['#e8c35a', '#4fa3e0', '#e05a4f', '#5ac46b', '#e8e8e8', '#9a6fe0'][i]; g.fillRect(140 + i * 16, h - 12, 9, 9); }
      g.fillStyle = 'rgba(220,225,230,0.8)'; g.fillRect(w - 40, h - 11, 30, 3); g.fillRect(w - 36, h - 6, 22, 2);
    });
    /* the keys: dark, each lit blue at its letters and round its edge */
    at(SCREEN.keys, (w, h) => {
      g.fillStyle = '#101113'; g.fillRect(0, 0, w, h);
      const rows = [15, 15, 14, 13, 10], kw = w / 15.6, kh = h / 5.4;
      rows.forEach((n, r) => { let x = 4 + (15 - n) * kw * 0.25; for (let c = 0; c < n; c++) { const ww = r === 4 && c === 4 ? kw * 5 : kw * 0.88; g.fillStyle = 'rgba(60,150,255,0.55)'; g.fillRect(x - 1, 4 + r * kh - 1, ww + 2, kh * 0.84 + 2); g.fillStyle = '#26292e'; g.fillRect(x, 4 + r * kh, ww, kh * 0.84); g.fillStyle = 'rgba(110,200,255,0.95)'; g.fillRect(x + ww * 0.3, 4 + r * kh + kh * 0.3, ww * 0.3, kh * 0.22); x += r === 4 && c === 4 ? kw * 5.1 : kw; } });
    });
    /* the phone on its stand: a call, a face in the middle (IMG_2815) */
    at(SCREEN.phone, (w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#3a3f4a'); gr.addColorStop(1, '#1b1e24'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#c9a28a'; g.beginPath(); g.ellipse(w / 2, h * 0.42, 22, 28, 0, 0, 7); g.fill(); g.fillStyle = '#2a211c'; g.beginPath(); g.ellipse(w / 2, h * 0.33, 24, 16, 0, Math.PI, 0); g.fill(); g.fillStyle = '#e04848'; g.beginPath(); g.arc(w / 2, h * 0.88, 9, 0, 7); g.fill(); });
    at(SCREEN.router, (w, h) => { for (let i = 0; i < 6; i++) { g.fillStyle = i < 4 ? '#58d36a' : '#2f8be8'; g.fillRect(4 + i * 10, 4, 5, h - 8); } });
  }, { repeat: false });
}

export function buildTech(b, m) {
  const T = TABLE, th = T.h;
  /* ── the laptop, open towards where he sat (facing the wall), in a frame of its own: x across, z towards him ── */
  const kx = T.x0 + 0.2, kz = (T.z0 + T.z1) / 2 - 0.04;
  b.push(kx, th, kz, 90);
  rbox(b, m.laptop, -0.181, 0, -0.127, 0.181, 0.021, 0.127, 0.007, { seg: 2 });
  card(b, m.screens, 0.31, 0.112, 0, 0.0215, -0.035, { rx: -90, atlas: SCREENS.keys });
  rbox(b, m.laptopPad, -0.053, 0.0205, 0.045, 0.053, 0.0215, 0.115, 0.004);
  card(b, m.prints, 0.045, 0.024, 0.115, 0.0216, 0.1, { rx: -90, atlas: PRINTS.sticker });
  card(b, m.prints, 0.004, 0.06, 0.1815, 0.011, 0.0, { ry: -90, atlas: PRINTS.blue });
  const lean = 16, L = 0.238, ca = Math.cos(lean * Math.PI / 180), sa = Math.sin(lean * Math.PI / 180);
  rbox(b, m.laptop, -0.181, 0.021 + ca * L / 2 - L / 2, -0.127 - sa * L / 2 - 0.004, 0.181, 0.021 + ca * L / 2 + L / 2, -0.127 - sa * L / 2 + 0.004, 0.006, { rx: -lean });
  card(b, m.screens, 0.337, 0.19, 0, 0.021 + ca * (L / 2 + 0.012), -0.127 - sa * (L / 2 + 0.012) + 0.0046 * ca, { rx: -lean, atlas: SCREENS.laptop });
  b.pop();
  /* ── the two tall speakers on their silver feet, either side behind the laptop; the right one's red light ── */
  const sx = T.x1 - 0.12;
  for (const [z, led] of [[T.z0 + 0.19, false], [T.z1 - 0.19, true]]) {
    lathe(b, m.silver, [[0.001, 0], [0.058, 0], [0.06, 0.004], [0.058, 0.009], [0.03, 0.012], [0.022, 0.02], [0.001, 0.02]], sx, th, z, { seg: 28 });
    const prof = []; for (let k = 0; k <= 6; k++) prof.push([0.037, 0.02 + 0.215 * k / 6]); for (let k = 1; k <= 8; k++) { const a = k / 8 * Math.PI / 2; prof.push([0.037 * Math.cos(a), 0.235 + 0.037 * Math.sin(a)]); }
    prof.unshift([0.001, 0.02], [0.034, 0.02]);
    lathe(b, m.knit, prof, sx, th, z, { seg: 22, uv: [0.03, 0.03], grain: 'y' });
    if (led) b.sphere(m.red, sx - 0.05, th + 0.007, z, 0.0035, { seg: 6, cast: false });
  }
  /* ── the pad and the blue mouse at his right hand; the leads ── */
  const px = T.x0 + 0.2, pz = T.z1 - 0.22;
  rbox(b, m.black, px - 0.135, th, pz - 0.105, px + 0.135, th + 0.003, pz + 0.105, 0.0015, { ry: 4 });
  card(b, m.prints, 0.27, 0.21, px, th + 0.0032, pz, { rx: -90, ry: 94, atlas: PRINTS.pad });
  b.sphere(m.blue, px - 0.02, th + 0.006, pz + 0.01, 0.055, { sx: 1, sy: 0.37, sz: 0.6, seg: 16, seg2: 10 });
  b.sphere(m.mouseGrey, px - 0.02, th + 0.006, pz + 0.01, 0.0545, { sx: 1.002, sy: 0.12, sz: 0.602, seg: 16, seg2: 6 });
  b.cyl(m.black, px + 0.012, th + 0.021, pz + 0.008, 0.0055, 0.004, { rx: 90, seg: 10 });
  const lead = (pts, r = 0.0026, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.02, radial: 5 });
  lead([[sx - 0.02, th + 0.006, T.z0 + 0.22], [sx - 0.1, th + 0.003, T.z0 + 0.3], [kx + 0.06, th + 0.003, T.z0 + 0.33], [kx + 0.02, th + 0.01, kz - 0.183], [kx, th + 0.012, kz - 0.182]]);
  lead([[sx - 0.02, th + 0.006, T.z1 - 0.22], [sx - 0.12, th + 0.003, T.z1 - 0.26], [kx + 0.1, th + 0.003, T.z1 - 0.3], [kx + 0.08, th + 0.003, kz + 0.2], [kx + 0.05, th + 0.012, kz + 0.183]]);
  for (const [x, z, c] of [[kx + 0.02, kz - 0.19, m.jackGreen], [kx + 0.05, kz + 0.19, m.jackRed]]) b.cyl(c, x, th + 0.012, z, 0.004, 0.012, { rx: 90, seg: 8 });
  lead([[kx + 0.07, th + 0.011, kz - 0.183], [kx + 0.12, th + 0.003, T.z0 + 0.22], [T.x1 - 0.05, th + 0.003, T.z0 + 0.12], [T.x1 - 0.02, th - 0.01, T.z0 + 0.1], [T.x1 - 0.015, 0.3, T.z0 + 0.12], [T.x1 - 0.01, 0.02, T.z0 + 0.2], [T.x1 - 0.05, 0.004, T.z0 + 0.5]], 0.0032);
  rbox(b, m.charger, T.x1 - 0.18, 0.0, T.z0 + 0.48, T.x1 - 0.06, 0.03, T.z0 + 0.54, 0.006, { ry: 20 });
  /* ── the coffee at his left hand: a clear cup of milky iced coffee, its domed lid, a black straw (IMG_4609) ── */
  const cx = T.x0 + 0.13, cz = T.z0 + 0.3;
  lathe(b, m.coffee, [[0.001, 0], [0.029, 0], [0.031, 0.004], [0.044, 0.128], [0.001, 0.128]], cx, th, cz, { seg: 20 });
  lathe(b, m.prints, [[0.0346, 0.03], [0.0418, 0.098]], cx, th, cz, { seg: 24, atlas: PRINTS.label, ry: -90 });
  lathe(b, m.lid, [[0.047, 0.126], [0.047, 0.132], [0.042, 0.134], [0.035, 0.152], [0.012, 0.162], [0.001, 0.163]], cx, th, cz, { seg: 20 });
  tube(b, m.black, [[cx + 0.004, th + 0.02, cz - 0.002], [cx + 0.012, th + 0.27, cz - 0.03]], 0.0032, { caps: false, radial: 6 });
  /* the brown paper bag laid flat and the receipt on it, a white plastic spoon (IMG_4547) */
  const bx = T.x1 - 0.2, bz = T.z1 - 0.07;
  rbox(b, m.kraft, bx - 0.09, th, bz - 0.13, bx + 0.09, th + 0.006, bz + 0.03, 0.002, { ry: -18 });
  card(b, m.prints, 0.16, 0.14, bx - 0.005, th + 0.0065, bz - 0.06, { rx: -90, ry: 72, atlas: PRINTS.kraft });
  cloth(b, m.prints, (s, t) => [bx - 0.12 + s * 0.08, th + 0.008 + 0.012 * Math.sin(s * Math.PI) * (0.6 + 0.4 * t), bz - 0.16 + t * 0.14], 6, 6, { atlas: PRINTS.receipt });
  tube(b, m.spoon, [[bx - 0.05, th + 0.009, bz - 0.13], [bx - 0.02, th + 0.01, bz - 0.04]], 0.003, { radial: 5 });
  b.sphere(m.spoon, bx - 0.055, th + 0.009, bz - 0.15, 0.016, { sx: 0.7, sy: 0.2, sz: 1, seg: 10 });
  /* the roll of tissue at the back (IMG_4521, IMG_4527) */
  lathe(b, m.tissue, [[0.019, 0], [0.056, 0], [0.058, 0.004], [0.058, 0.098], [0.056, 0.102], [0.019, 0.102], [0.019, 0.0]], T.x1 - 0.13, th, T.z0 + 0.42, { seg: 22 });
  /* the phone on its little stand beside the laptop (IMG_2815) */
  const qx = T.x1 - 0.2, qz = kz + 0.25;
  tube(b, m.black, [[qx + 0.03, th + 0.003, qz - 0.03], [qx - 0.02, th + 0.003, qz - 0.03], [qx + 0.015, th + 0.075, qz - 0.03]], 0.004, { bend: 0.01 });
  tube(b, m.black, [[qx + 0.03, th + 0.003, qz + 0.03], [qx - 0.02, th + 0.003, qz + 0.03], [qx + 0.015, th + 0.075, qz + 0.03]], 0.004, { bend: 0.01 });
  rbox(b, m.phone, qx + 0.002, th + 0.012, qz - 0.036, qx + 0.011, th + 0.158, qz + 0.036, 0.006, { rz: -18 });
  card(b, m.screens, 0.064, 0.136, qx + 0.001, th + 0.086, qz, { rx: -18, ry: 90, atlas: SCREENS.phone });

  /* ── the television on its swing arm over the desk, turned a little towards the bed (IMG_4532) ── */
  rbox(b, m.black, W - 0.014, TV.y - 0.1, TV.z - 0.065, W + 0.002, TV.y + 0.1, TV.z + 0.065, 0.004);
  const tvx = W - 0.3, a = 90 - TV.turn;
  tube(b, m.black, [[W - 0.012, TV.y, TV.z], [W - 0.12, TV.y, TV.z - 0.05], [tvx + 0.09, TV.y, TV.z - 0.02]], 0.014, { bend: 0.03 });
  for (const [x, z] of [[W - 0.012, TV.z], [W - 0.12, TV.z - 0.05]]) b.cyl(m.black, x, TV.y - 0.025, z, 0.02, 0.05, { seg: 12 });
  b.push(tvx, TV.y, TV.z, a);
  rbox(b, m.tvFrame, -TV.w / 2, -TV.h / 2, -0.04, TV.w / 2, TV.h / 2, 0.0, 0.01, { seg: 3 });
  rbox(b, m.tvGlass, -TV.w / 2 + 0.02, -TV.h / 2 + 0.024, -0.006, TV.w / 2 - 0.02, TV.h / 2 - 0.018, 0.002, 0.002);
  rbox(b, m.black, -0.16, -0.14, -0.075, 0.16, 0.12, -0.038, 0.02);
  b.cyl(m.tvFrame, 0, -TV.h / 2 + 0.008, 0.001, 0.009, 0.003, { rx: 90, seg: 10 });
  b.pop();

  /* ── on the desk: the router and its two aerials, its lights; a bottle of water ── */
  const D = DESK, rx = W - 0.14, rz = D.z1 - 0.2;
  rbox(b, m.black, rx - 0.065, D.h, rz - 0.1, rx + 0.065, D.h + 0.032, rz + 0.1, 0.012);
  card(b, m.screens, 0.06, 0.008, rx - 0.066, D.h + 0.02, rz, { ry: 90, atlas: SCREENS.router });
  for (const z of [rz - 0.08, rz + 0.08]) { b.cyl(m.black, rx + 0.05, D.h + 0.02, z, 0.007, 0.015, { seg: 8 }); tube(b, m.black, [[rx + 0.05, D.h + 0.03, z], [rx + 0.06, D.h + 0.18, z + (z < rz ? -0.01 : 0.01)]], 0.0065, { r2: 0.005, radial: 7 }); }
  tube(b, m.cable, [[rx + 0.06, D.h + 0.01, rz], [W - 0.03, D.h + 0.005, rz + 0.02], [W - 0.02, D.h - 0.1, rz + 0.06], [W - 0.015, 0.3, rz + 0.12]], 0.0025, { smooth: true, radial: 5 });
  const wx = D.x0 + 0.1, wz = D.z0 + 0.52;
  lathe(b, m.bottle, [[0.001, 0], [0.032, 0], [0.035, 0.006], [0.035, 0.03], [0.032, 0.04], [0.035, 0.05], [0.035, 0.17], [0.026, 0.2], [0.014, 0.215], [0.014, 0.225], [0.001, 0.225]], wx, D.h, wz, { seg: 18 });
  b.cyl(m.cap, wx, D.h + 0.222, wz, 0.016, 0.02, { seg: 12 });
}
