/* What stood in the studio while he lived there (his pictures of 19/11/2020 to 3/3/2021): the bed with its black metal
   headboard, the narrow shelf and his suitcase by the window, the dark wardrobe; on the right wall the white desk under
   the television on its arm, the black stand in the corner, the white plastic chair, the oval black table he worked at
   with the laptop, the two tall speakers and the blue mouse, the bin under it; the black folding chair at the table,
   the black chair by the bed, a backpack. Numbers from plan.js. */
import { M, canvasTex, rng } from '../../engine/tex.js';
import * as P from './plan.js';

const { W, BED, SHELF, CASE, WARDROBE: WR, DESK, TV, TABLE, FOLD, MONO, CHAIR, BIN } = P;

export function buildThings(b) {
  const tex = {
    /* the bed's base: a cream cloth quilted in squares and long panels (IMG_4527) */
    quilt: canvasTex(256, 128, (g, w, h) => {
      g.fillStyle = '#e8dfc9'; g.fillRect(0, 0, w, h); const R = rng(12);
      g.strokeStyle = 'rgba(150,135,105,0.55)'; g.lineWidth = 2;
      for (let x = 0; x < w; x += 64) { g.strokeRect(x + 6, 14, 52, 46); g.strokeRect(x + 22, 72, 34, 44); g.strokeRect(x + 6, 72, 12, 44); }
      for (let i = 0; i < 1400; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '90,70,40' : '255,255,255'},${(R() * 0.06).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 2); }
    }),
    /* the sheets: a pale blue cotton, wrinkled */
    sheet: canvasTex(256, 256, (g, w, h) => {
      g.fillStyle = '#a1c3dc'; g.fillRect(0, 0, w, h); const R = rng(9);
      for (let i = 0; i < 80; i++) { g.strokeStyle = `rgba(${R() < 0.6 ? '50,85,120' : '235,245,255'},${(R() * 0.14).toFixed(3)})`; g.lineWidth = 1 + R() * 4; g.beginPath(); const x = R() * w, y = R() * h; g.moveTo(x, y); g.bezierCurveTo(x + 30, y + R() * 40 - 20, x + 60, y + R() * 40 - 20, x + 100, y + R() * 30 - 15); g.stroke(); }
    }),
    /* the laptop's screen: the desktop of his Lenovo, icons down the left and the bar along the bottom (IMG_4547) */
    screen: canvasTex(256, 160, (g, w, h) => {
      const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#1b3d62'); gr.addColorStop(0.6, '#0e1b2c'); gr.addColorStop(1, '#071019'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
      g.fillStyle = 'rgba(80,150,220,0.25)'; g.beginPath(); g.ellipse(w * 0.62, h * 0.42, 60, 34, -0.3, 0, 7); g.fill();
      const C = ['#f2c94c', '#56ccf2', '#eb5757', '#6fcf97', '#bb6bd9', '#f2994a']; for (let i = 0; i < 6; i++) { g.fillStyle = C[i]; g.fillRect(6, 6 + i * 18, 11, 11); g.fillStyle = 'rgba(255,255,255,0.6)'; g.fillRect(4, 19 + i * 18, 15, 2); }
      g.fillStyle = '#161a20'; g.fillRect(0, h - 11, w, 11); g.fillStyle = '#3d8fe0'; g.fillRect(3, h - 9, 7, 7); for (let i = 0; i < 6; i++) { g.fillStyle = 'rgba(220,230,240,0.55)'; g.fillRect(40 + i * 12, h - 8, 7, 5); }
    }, { repeat: false }),
    /* its keys, lit blue */
    keys: canvasTex(128, 64, (g, w, h) => {
      g.fillStyle = '#1d1f22'; g.fillRect(0, 0, w, h);
      for (let r = 0; r < 5; r++) for (let c = 0; c < 15; c++) { g.fillStyle = '#2c3036'; g.fillRect(3 + c * 8.2, 4 + r * 11.5, 7, 10); g.fillStyle = 'rgba(70,170,255,0.75)'; g.fillRect(3 + c * 8.2, 4 + r * 11.5, 7, 1); g.fillRect(5 + c * 8.2, 8 + r * 11.5, 3, 2); }
    }, { repeat: false }),
    /* the mouse pad: black with a green pattern */
    pad: canvasTex(128, 96, (g, w, h) => {
      g.fillStyle = '#141614'; g.fillRect(0, 0, w, h); const R = rng(5);
      g.strokeStyle = 'rgba(120,170,60,0.7)'; g.lineWidth = 2; for (let i = 0; i < 16; i++) { g.beginPath(); g.arc(w * 0.7 + R() * 40, h * 0.6 + R() * 30, 6 + R() * 26, R() * 6, R() * 6 + 2); g.stroke(); }
      g.fillStyle = 'rgba(150,190,90,0.8)'; g.font = 'bold 9px sans-serif'; g.fillText('GOLIATHUS', 8, h - 8);
    }, { repeat: false }),
  };
  const m = {
    quilt: M.cloth(tex.quilt, 0.95), sheet: M.cloth(tex.sheet, 0.92), pillow: M.plain('#a6c9e2', 0.92), flat: M.plain('#9cc0dc', 0.92), towel: M.plain('#f4f2ec', 0.95),
    iron: M.plain('#151516', 0.45, 0.5), honey: M.wood('#a8763f', 0.4, 5), walnut: M.wood('#4d3b2e', 0.45, 4), walnutDark: M.plain('#2e231b', 0.6), chrome: M.plain('#d4d6d8', 0.25, 0.9),
    navy: M.plain('#1d2635', 0.75), navyDark: M.plain('#121822', 0.7), tag: M.plain('#f1f1ee', 0.7), black: M.plain('#1b1b1d', 0.45), soft: M.plain('#24262a', 0.8), grey: M.plain('#8f9396', 0.35, 0.7),
    white: M.plain('#f1f0ec', 0.55), tvFrame: M.plain('#9fa3a6', 0.35, 0.6), tvGlass: M.plain('#0b0c0d', 0.15), top: M.wood('#241c17', 0.55, 6), metal: M.plain('#8d9296', 0.35, 0.75),
    plastic: M.plain('#e7dfc6', 0.5), screen: M.screen(tex.screen), keys: M.screen(tex.keys), pad: M.cloth(tex.pad, 0.9), blue: M.plain('#2d58c8', 0.35), red: M.glow('#ff3020', 1.2),
    bag: M.plain('#eef1f2', 0.3), bottle: M.plain('#cfe5ee', 0.15), cap: M.plain('#2f6fd6', 0.4), paper: M.plain('#f5f4ef', 0.9), box: M.plain('#d9d7d0', 0.5), pack: M.plain('#2b3340', 0.8), strap: M.plain('#3b5aa8', 0.7),
  };

  /* ── the bed: its head on the left wall ─────────────────────────────────────────────────────────────────────── */
  const bx0 = BED.x0 + 0.03, bx1 = BED.x1, z0 = BED.z0, z1 = BED.z1;
  for (const x of [bx0, bx1 - 0.07]) for (const z of [z0, z1 - 0.07]) b.box(m.quilt, x, 0, z, x + 0.07, BED.base, z + 0.07, { uv: [0.25, 0.25] });
  b.box(m.quilt, bx0 + 0.01, 0.035, z0 + 0.01, bx1 - 0.005, 0.245, z1 - 0.015, { uv: [0.6, 0.3], uvw: true });
  b.solid(BED.x0, 0, z0, bx1, BED.top, z1);
  for (const x of [bx0 + 0.25, bx1 - 0.3]) b.cyl(m.soft, x, 0, z1 - 0.06, 0.02, 0.035, { seg: 8 });
  b.box(m.sheet, bx0, 0.24, z0, bx1, BED.base, z1, { uv: [1.2, 1.2], uvw: true });
  b.box(m.sheet, bx0 + 0.02, BED.base, z0 + 0.015, bx1 - 0.01, BED.top - 0.03, z1 - 0.015, { uv: [1.2, 1.2], uvw: true });
  b.box(m.sheet, bx0 + 0.035, BED.top - 0.03, z0 + 0.03, bx1 - 0.025, BED.top, z1 - 0.03, { uv: [1.2, 1.2], uvw: true });
  /* the top sheet over the lower part, hanging down at the foot */
  b.box(m.flat, 0.62, BED.top, z0 + 0.02, bx1 + 0.012, BED.top + 0.012, z1 - 0.02);
  b.box(m.flat, bx1 + 0.002, 0.3, z0 + 0.02, bx1 + 0.014, BED.top + 0.012, z1 - 0.02);
  /* four pillows, two to a side, and the folded towels */
  /* a pillow: a soft block with a full belly, its long side across the bed */
  const pil = (x, y, z, ry) => { b.push(x, y, z, ry); b.rbox(m.pillow, 0, 0.05, 0, 0.44, 0.09, 0.64); b.sphere(m.pillow, 0, 0.075, 0, 0.5, { sx: 0.46, sy: 0.15, sz: 0.68, seg: 16 }); for (const s of [-1, 1]) b.sphere(m.pillow, 0, 0.06, s * 0.29, 0.5, { sx: 0.42, sy: 0.11, sz: 0.12, seg: 10 }); b.pop(); };
  for (const zc of [z0 + 0.39, z1 - 0.39]) { pil(bx0 + 0.32, BED.top - 0.02, zc, 0); pil(bx0 + 0.3, BED.top + 0.11, zc + 0.02, 6); }
  b.box(m.towel, 0.9, BED.top + 0.012, 0.9, 1.18, BED.top + 0.05, 1.1); b.box(m.towel, 0.92, BED.top + 0.05, 0.92, 1.15, BED.top + 0.085, 1.08);
  b.box(m.towel, 0.84, BED.top + 0.012, 1.18, 1.1, BED.top + 0.045, 1.38);
  /* the headboard: black tube, an arched top between two posts, two rails and bars between them */
  const hx = BED.x0 + 0.01, hz0 = z0 + 0.03, hz1 = z1 - 0.03;
  for (const z of [hz0, hz1]) b.cyl(m.iron, hx, 0, z, 0.016, BED.head - 0.05, { seg: 10 });
  let prev = null;
  for (let k = 0; k <= 12; k++) { const t = k / 12, z = hz0 + (hz1 - hz0) * t, y = BED.head - 0.07 + 0.07 * Math.sin(Math.PI * t); if (prev) b.bar(m.iron, hx, prev[0], prev[1], hx, y, z, 0.026, { round: true }); prev = [y, z]; }
  for (const y of [0.46, 0.66]) b.bar(m.iron, hx, y, hz0, hx, y, hz1, 0.022, { round: true });
  for (let k = 1; k < 8; k++) { const z = hz0 + (hz1 - hz0) * k / 8; b.bar(m.iron, hx, 0.46, z, hx, 0.66, z, 0.014, { round: true }); }
  b.solid(BED.x0, 0, hz0 - 0.02, BED.x0 + 0.05, BED.head, hz1 + 0.02);

  /* ── the narrow shelf of honey wood, its back on the window wall, and his suitcase beside it ───────────────── */
  const S = SHELF, t = 0.018;
  b.box(m.honey, S.x0, 0, S.z0, S.x0 + t, S.h, S.z1, { solid: true, grain: 'y' }); b.box(m.honey, S.x1 - t, 0, S.z0, S.x1, S.h, S.z1, { grain: 'y' });
  for (const y of [0.04, S.h / 2 - 0.01, S.h - t]) b.box(m.honey, S.x0 + t, y, S.z0, S.x1 - t, y + t, S.z1);
  b.box(m.honey, S.x0 + t, 0, S.z1 - 0.03, S.x1 - t, 0.04, S.z1 - 0.012); b.box(m.honey, S.x0 + t, 0, S.z0, S.x1 - t, S.h, S.z0 + 0.006);
  const C = CASE;
  b.box(m.navy, C.x0, 0.06, C.z0, C.x1, C.h, C.z1, { solid: true });
  b.box(m.navyDark, C.x0 + 0.04, 0.14, C.z1, C.x1 - 0.04, C.h - 0.08, C.z1 + 0.025);
  b.box(m.soft, C.x0 - 0.002, 0.3, C.z0 + 0.12, C.x1 + 0.002, 0.31, C.z0 + 0.13, { cast: false });
  for (const x of [C.x0 + 0.05, C.x1 - 0.05]) for (const z of [C.z0 + 0.05, C.z1 - 0.05]) b.cyl(m.soft, x, 0, z, 0.028, 0.06, { seg: 10 });
  for (const x of [C.x0 + 0.13, C.x1 - 0.13]) b.box(m.grey, x - 0.01, C.h, C.z0 + 0.05, x + 0.01, C.h + 0.04, C.z0 + 0.07);
  b.box(m.soft, C.x0 + 0.11, C.h + 0.04, C.z0 + 0.04, C.x1 - 0.11, C.h + 0.065, C.z0 + 0.08);
  b.box(m.tag, (C.x0 + C.x1) / 2 - 0.06, C.h, C.z0 + 0.12, (C.x0 + C.x1) / 2 + 0.05, C.h + 0.03, C.z0 + 0.2);

  /* ── the dark wardrobe: two doors over two drawers, a rounded cornice ───────────────────────────────────────── */
  const wx = WR.x1, wz0 = WR.z0, wz1 = WR.z1, wzm = (wz0 + wz1) / 2;
  b.box(m.walnut, 0, 0.06, wz0, wx - 0.02, WR.h, wz1, { grain: 'y', uv: [0.8, 0.8] });
  b.solid(0, 0, wz0, wx, WR.h, wz1);
  b.box(m.walnutDark, 0.02, 0, wz0 + 0.03, wx - 0.05, 0.06, wz1 - 0.03, { cast: false });
  b.box(m.walnut, 0, WR.h, wz0 - 0.01, wx - 0.015, WR.h + 0.025, wz1 + 0.01, { grain: 'z' }); b.bar(m.walnut, wx - 0.015, WR.h + 0.012, wz0 - 0.01, wx - 0.015, WR.h + 0.012, wz1 + 0.01, 0.03, { round: true, seg: 10 });
  for (const [za, zb] of [[wz0 + 0.004, wzm - 0.003], [wzm + 0.003, wz1 - 0.004]]) b.box(m.walnut, wx - 0.02, 0.645, za, wx, WR.h - 0.01, zb, { grain: 'y', uv: [0.8, 0.8], cast: false });
  for (const [ya, yb] of [[0.075, 0.345], [0.355, 0.625]]) { b.box(m.walnut, wx - 0.02, ya, wz0 + 0.004, wx, yb, wz1 - 0.004, { grain: 'z', uv: [0.8, 0.8], cast: false }); b.bar(m.chrome, wx + 0.012, (ya + yb) / 2, wzm - 0.07, wx + 0.012, (ya + yb) / 2, wzm + 0.07, 0.012, { round: true }); for (const s of [-0.07, 0.07]) b.bar(m.chrome, wx, (ya + yb) / 2, wzm + s, wx + 0.014, (ya + yb) / 2, wzm + s, 0.01, { round: true }); }
  for (const s of [-1, 1]) {
    const zc = wzm + s * 0.035; let p = null;
    for (let k = 0; k <= 6; k++) { const a = -Math.PI / 2 + Math.PI * k / 6, y = 1.19 + Math.sin(a) * 0.085, x = wx + 0.006 + Math.cos(a) * 0.026, z = zc + s * Math.cos(a) * 0.012; if (p) b.bar(m.chrome, p[0], p[1], p[2], x, y, z, 0.011, { round: true }); p = [x, y, z]; }
  }

  /* ── the right wall: the black stand in the corner, the white desk, the television on its arm ──────────────────── */
  const sx0 = W - 0.3, sz0 = 0.2, sz1 = 0.54;
  b.box(m.black, sx0, 0.02, sz0, W - 0.02, 0.84, sz0 + 0.02, { solid: true }); b.box(m.black, sx0, 0.02, sz1 - 0.02, W - 0.02, 0.84, sz1);
  b.box(m.black, sx0, 0.02, sz0, sx0 + 0.02, 0.84, sz1); b.box(m.black, sx0, 0.42, sz0, W - 0.02, 0.44, sz1);
  b.box(m.plastic, sx0 - 0.005, 0.84, sz0 - 0.005, W - 0.015, 0.86, sz1 + 0.005);
  b.box(m.blue, sx0 + 0.06, 0.86, sz0 + 0.12, sx0 + 0.25, 0.89, sz0 + 0.3);
  for (let k = 0; k < 5; k++) b.box(M.plain(['#c43d32', '#2b5fae', '#e0b23a', '#3f8a4c', '#e9e6dc'][k], 0.8), sx0 + 0.04, 0.44 + k * 0.022, sz0 + 0.06, sx0 + 0.3, 0.462 + k * 0.022, sz0 + 0.34 - k * 0.01);
  const D = DESK, dt = 0.025;
  b.box(m.white, D.x0, D.h - dt, D.z0, D.x1, D.h, D.z1, { solid: true });
  for (const z of [D.z0, D.z1 - 0.02]) b.box(m.white, D.x0 + 0.02, 0, z, D.x1 - 0.01, D.h - dt, z + 0.02);
  b.box(m.white, D.x0 + 0.02, 0.18, D.z0 + 0.02, D.x1 - 0.01, 0.2, D.z1 - 0.02); b.box(m.white, D.x1 - 0.03, 0.2, D.z0 + 0.02, D.x1 - 0.01, D.h - dt, D.z1 - 0.02);
  /* on it: a shopping bag of odds and ends, a bottle of water, the router with its two aerials, cables */
  b.push(D.x0 + 0.2, D.h, D.z0 + 0.3, 20);
  b.box(m.bag, -0.1, 0, -0.07, 0.1, 0.12, 0.07); b.sphere(m.bag, 0, 0.12, 0, 0.11, { sx: 1, sy: 0.7, sz: 0.68, seg: 10 }); b.sphere(m.bag, 0.04, 0.17, 0.02, 0.06, { seg: 8 });
  for (const x of [-0.06, 0.06]) { b.bar(m.bag, x, 0.17, 0, x * 0.6, 0.27, 0, 0.012); }
  b.bar(m.bag, -0.036, 0.27, 0, 0.036, 0.27, 0, 0.012);
  b.pop();
  b.cyl(m.bottle, D.x0 + 0.12, D.h, D.z0 + 0.55, 0.035, 0.22, { seg: 12 }); b.cyl(m.cap, D.x0 + 0.12, D.h + 0.22, D.z0 + 0.55, 0.016, 0.025, { seg: 10 });
  b.box(m.black, W - 0.2, D.h, D.z1 - 0.3, W - 0.06, D.h + 0.035, D.z1 - 0.1); for (const z of [D.z1 - 0.27, D.z1 - 0.13]) b.cyl(m.black, W - 0.07, D.h + 0.03, z, 0.006, 0.15, { seg: 6 });
  b.bar(m.black, W - 0.05, D.h + 0.005, D.z1 - 0.2, W - 0.02, 0.32, D.z1 + 0.05, 0.008, { round: true });
  /* the television on its swing arm, turned towards the bed */
  b.box(m.black, W - 0.012, TV.y - 0.1, TV.z - 0.06, W, TV.y + 0.1, TV.z + 0.06);
  const tvx = W - 0.3, a = (90 - TV.turn);
  b.bar(m.black, W - 0.01, TV.y, TV.z, tvx + 0.06, TV.y, TV.z - 0.04, 0.03, { t2: 0.05 });
  b.push(tvx, TV.y, TV.z, a);
  b.box(m.tvFrame, -TV.w / 2, -TV.h / 2, -0.045, TV.w / 2, TV.h / 2, 0.0);
  b.box(m.tvGlass, -TV.w / 2 + 0.018, -TV.h / 2 + 0.018, 0.0, TV.w / 2 - 0.018, TV.h / 2 - 0.018, 0.003, { cast: false });
  b.box(m.black, -0.12, -0.12, -0.075, 0.12, 0.1, -0.045);
  b.pop();

  /* ── the white plastic chair; the oval black table with what was on it; the bin under it ───────────────────────── */
  monobloc(b, m, MONO.x, MONO.z, 180);
  const T = TABLE, tr = (T.x1 - T.x0) / 2, tcx = (T.x0 + T.x1) / 2, th = T.h, tt = 0.025;
  b.box(m.top, T.x0, th - tt, T.z0 + tr, T.x1, th, T.z1 - tr, { grain: 'z' });
  for (const z of [T.z0 + tr, T.z1 - tr]) b.cyl(m.top, tcx, th - tt, z, tr, tt, { seg: 28 });
  b.solid(T.x0, 0, T.z0, T.x1, th, T.z1);
  const lx = [T.x0 + 0.1, T.x1 - 0.08], lz = [T.z0 + 0.2, T.z1 - 0.2];
  for (const x of lx) for (const z of lz) b.cyl(m.metal, x, 0, z, 0.013, th - tt, { seg: 8 });
  for (const x of lx) { b.bar(m.metal, x, th - 0.05, lz[0], x, th - 0.05, lz[1], 0.016, { round: true }); b.bar(m.metal, x, 0.22, lz[0], x, 0.22, lz[1], 0.014, { round: true }); }
  for (const z of lz) b.bar(m.metal, lx[0], 0.22, z, lx[1], 0.22, z, 0.014, { round: true });
  for (let k = 1; k < 6; k++) { const z = lz[0] + (lz[1] - lz[0]) * k / 6; b.bar(m.metal, lx[0], 0.222, z, lx[1], 0.222, z, 0.006, { round: true }); }
  b.box(m.box, lx[0] + 0.06, 0.23, lz[0] + 0.05, lx[1] - 0.04, 0.33, lz[0] + 0.33);
  /* the laptop, open towards the room; the two tall speakers either side behind it; the pad and the blue mouse at his
     right hand; a receipt */
  const kx = T.x0 + 0.22, kz = (T.z0 + T.z1) / 2 - 0.03, kw = 0.36, kd = 0.25;
  b.box(m.soft, kx - kd / 2, th, kz - kw / 2, kx + kd / 2, th + 0.02, kz + kw / 2);
  b.quad(m.keys, '+y', kx - 0.02, th + 0.0205, kz, 0.29, 0.13, { uvr: [1, 1], cast: false, ry: 90 });
  b.push(kx + kd / 2, th + 0.02, kz, 0);
  b.rbox(m.soft, 0.03, 0.115, 0, 0.012, 0.235, kw, 0, { rz: -16 }); b.rbox(m.screen, 0.022, 0.118, 0, 0.002, 0.205, kw - 0.03, 0, { rz: -16, cast: false });
  b.pop();
  for (const z of [T.z0 + 0.19, T.z1 - 0.19]) { b.cyl(m.chrome, T.x1 - 0.12, th, z, 0.058, 0.012, { seg: 18 }); b.cyl(m.soft, T.x1 - 0.12, th + 0.012, z, 0.042, 0.25, { seg: 18 }); b.box(m.red, T.x1 - 0.165, th + 0.05, z - 0.006, T.x1 - 0.16, th + 0.056, z + 0.006, { cast: false }); }
  b.quad(m.pad, '+y', T.x0 + 0.17, th + 0.003, T.z1 - 0.3, 0.2, 0.25, { cast: false, ry: 90 });
  b.sphere(m.blue, T.x0 + 0.17, th + 0.02, T.z1 - 0.3, 0.032, { sx: 0.9, sy: 0.55, sz: 1.5, seg: 12 });
  b.box(m.paper, T.x0 + 0.08, th, T.z0 + 0.32, T.x0 + 0.2, th + 0.002, T.z0 + 0.5, { cast: false });
  b.cyl(m.black, BIN[0], 0, BIN[1], 0.13, 0.33, { seg: 16, r2: 0.15, open: true }); b.cyl(m.black, BIN[0], 0, BIN[1], 0.13, 0.01, { seg: 16 });
  b.cyl(m.soft, BIN[0], 0.31, BIN[1], 0.155, 0.04, { seg: 16, open: true, cast: false }); b.solid(BIN[0] - 0.15, 0, BIN[1] - 0.15, BIN[0] + 0.15, 0.33, BIN[1] + 0.15);

  /* ── the chairs; the backpack by the desk ─────────────────────────────────────────────────────────────────────── */
  foldingChair(b, m, FOLD.x, FOLD.z, 90);
  blackChair(b, m, CHAIR.x, CHAIR.z, 180);
  b.push(W - 0.2, 0, DESK.z1 + 0.12, 12);
  b.box(m.pack, -0.16, 0, -0.1, 0.16, 0.36, 0.1, {}); b.sphere(m.pack, 0, 0.36, 0, 0.16, { sy: 0.45, sz: 0.62, seg: 12 }); b.box(m.strap, -0.12, 0.05, -0.115, 0.12, 0.2, -0.1, { cast: false });
  b.pop();
}

/* chairs, each in its own frame: the seat over the origin, its back towards +z (so it faces −z before it is turned) */
function foldingChair(b, m, x, z, h) {
  b.push(x, 0, z, h);
  b.box(m.soft, -0.21, 0.43, -0.21, 0.21, 0.48, 0.19, { solid: true });
  b.rbox(m.soft, 0, 0.74, 0.215, 0.41, 0.22, 0.035, 0, { rx: -8 });
  for (const sx of [-0.2, 0.2]) { b.bar(m.black, sx, 0, 0.26, sx, 0.88, 0.2, 0.02); b.bar(m.black, sx, 0, -0.24, sx, 0.47, 0.12, 0.018); }
  b.bar(m.black, -0.2, 0.2, -0.17, 0.2, 0.2, -0.17, 0.014);
  b.pop();
}
function monobloc(b, m, x, z, h) {
  b.push(x, 0, z, h);
  b.box(m.plastic, -0.215, 0.41, -0.22, 0.215, 0.44, 0.2, { solid: true });
  b.bar(m.plastic, -0.215, 0.425, -0.22, 0.215, 0.425, -0.22, 0.03, { round: true });
  for (let k = 0; k < 4; k++) { const y = 0.5 + k * 0.1; b.rbox(m.plastic, 0, y, 0.215 + k * 0.012, 0.42 - k * 0.012, 0.06, 0.025, 0, { rx: -9 }); }
  for (const sx of [-0.19, 0.19]) b.bar(m.plastic, sx, 0.44, 0.2, sx * 1.05, 0.88, 0.26, 0.05, { t2: 0.03 });
  for (const sx of [-0.19, 0.19]) for (const sz of [-0.19, 0.17]) b.cyl(m.plastic, sx * 1.08, 0, sz * 1.1, 0.03, 0.42, { seg: 8, r2: 0.022 });
  b.pop();
}
function blackChair(b, m, x, z, h) {
  b.push(x, 0, z, h);
  b.box(m.black, -0.2, 0.44, -0.2, 0.2, 0.47, 0.18, { solid: true });
  for (const sx of [-0.18, 0.18]) for (const sz of [-0.17, 0.16]) b.cyl(m.chrome, sx, 0, sz, 0.011, 0.44, { seg: 8 });
  for (const sx of [-0.18, 0.18]) b.bar(m.chrome, sx, 0.47, 0.16, sx, 0.82, 0.2, 0.022, { round: true });
  b.rbox(m.black, 0, 0.785, 0.2, 0.4, 0.08, 0.02, 0, { rx: -6 }); b.rbox(m.black, 0, 0.68, 0.188, 0.4, 0.06, 0.02, 0, { rx: -6 });
  b.pop();
}
