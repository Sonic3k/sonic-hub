/* The kitchenette at the end of the room, as IMG_4523 shows it (19/11/2020, from the window end): white cupboards under
   a black top in an L — back along the left wall from the corner, the corner cupboard with its two doors on the slant
   and the sink over it, one cupboard of a drawer and a door along the end wall — the black little fridge of two doors
   after it, the microwave in an open shelf over the fridge; white wall cupboards over both runs, the slim black hood
   over the cooker; a black table leaf hanging down from the counter's end by the wardrobe. On the counters what he
   had there: the blue dish rack, the knife block and a green board, the kettle and the rice cooker, the cooker's
   black glass. Numbers from plan.js. */
import * as THREE from 'three';
import { M, canvasTex } from '../../engine/tex.js';
import * as P from './plan.js';

const { DK, KITCHEN: K } = P;

export function buildKitchen(b) {
  const m = {
    white: M.plain('#f1f0eb', 0.45), seam: M.plain('#c9c7c0', 0.6), counter: M.plain('#141414', 0.22), edge: M.plain('#d9d7d1', 0.4), plinth: M.plain('#e2e0da', 0.6),
    steel: M.plain('#d6d8d9', 0.35, 0.5), sink: M.plain('#aeb3b6', 0.22, 0.9), dark: M.plain('#2a2c2d', 0.3, 0.6), fridge: M.plain('#1d1e1f', 0.32, 0.3), hood: M.plain('#242526', 0.4, 0.5),
    leaf: M.plain('#18181a', 0.42), rack: M.plain('#2d7cc6', 0.5), plate: M.plain('#f3f3f0', 0.3), green: M.plain('#86bd3f', 0.5), block: M.wood('#b98a55', 0.5, 3),
    knife: M.plain('#151515', 0.4), kettle: M.plain('#1b1b1d', 0.28, 0.2), rice: M.plain('#efeee9', 0.35), grey: M.plain('#8e8f8c', 0.4), glass: M.plain('#0c0c0d', 0.1),
    cord: M.plain('#151515', 0.6), mw: M.cloth(canvasTex(256, 144, (g, w, h) => {
      g.fillStyle = '#121213'; g.fillRect(0, 0, w, h);
      g.fillStyle = '#1f2224'; g.fillRect(14, 16, w * 0.62, h - 34); g.fillStyle = 'rgba(120,130,135,0.18)'; g.fillRect(20, 22, w * 0.3, h - 46);
      g.fillStyle = '#d8d8d4'; g.font = '9px sans-serif'; g.fillText('Hanabishi', 18, h - 8);
      for (const y of [0.36, 0.7]) { g.fillStyle = '#4a4b4c'; g.beginPath(); g.arc(w * 0.84, h * y, 14, 0, 7); g.fill(); g.fillStyle = '#c9c9c6'; g.fillRect(w * 0.84 - 1.5, h * y - 12, 3, 10); }
    }, { repeat: false }), 0.35),
  };
  const top = K.top, ct = 0.03, d = K.depth, rx = K.retX, cz = DK - K.corner, cx = K.corner, rz = K.ret;
  /* the carcasses: back along the left wall, the corner, the end wall's run; their plinths set back */
  /** an upright prism over a footprint of (x, z) points, from y0 to y1 */
  const prism = (mat, pts, y0, y1, o = {}) => {
    const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x, z))), { depth: y1 - y0, bevelEnabled: false });
    g.rotateX(Math.PI / 2); g.translate(0, y1, 0); b.geo(mat, g, o);
  };
  b.box(m.white, 0, 0.1, rz, rx - 0.03, top - ct, cz);
  prism(m.white, [[0, cz], [rx - 0.03, cz], [cx, DK - d + 0.02], [cx, DK], [0, DK]], 0.1, top - ct);
  b.box(m.white, cx, 0.1, DK - d + 0.02, K.run, top - ct, DK);
  b.solid(0, 0, rz, rx, top, DK); b.solid(0, 0, DK - d, K.run, top, DK);
  b.box(m.plinth, 0, 0, rz + 0.02, rx - 0.08, 0.1, cz, { cast: false }); b.box(m.plinth, cx - 0.02, 0, DK - d + 0.07, K.run - 0.02, 0.1, DK, { cast: false });
  prism(m.plinth, [[0, cz], [rx - 0.08, cz], [cx - 0.02, DK - d + 0.07], [cx - 0.02, DK], [0, DK]], 0, 0.1, { cast: false });
  /* the doors and their bar handles: on the return a door, then the cupboard behind the hanging leaf; the corner's two
     doors on the slant; along the end wall a drawer over a door */
  const handle = (x, y0, z, len, along = 'y') => { if (along === 'y') b.box(m.steel, x, y0, z - 0.006, x + 0.022, y0 + len, z + 0.006); else b.box(m.steel, x - len / 2, y0, z, x + len / 2, y0 + 0.012, z - 0.022); };
  b.box(m.white, rx - 0.03, 0.11, K.leaf[1] + 0.005, rx - 0.012, top - ct - 0.01, cz - 0.005, { cast: false });
  handle(rx - 0.012, 0.52, K.leaf[1] + 0.06, 0.2);
  b.box(m.white, rx - 0.03, 0.11, rz + 0.005, rx - 0.012, top - ct - 0.01, K.leaf[1] - 0.005, { cast: false });
  b.box(m.seam, rx - 0.012, 0.11, K.leaf[1] - 0.004, rx - 0.009, top - ct - 0.01, K.leaf[1] + 0.004, { cast: false });
  const slant = Math.atan2(DK - d - cz, cx - rx) * 180 / Math.PI, sl = Math.hypot(cx - rx, DK - d - cz), scx = (rx + cx) / 2, scz = (cz + DK - d) / 2;
  b.rbox(m.white, scx, (0.11 + top - ct) / 2, scz, sl, top - ct - 0.12, 0.02, slant, { cast: false });
  b.rbox(m.seam, scx, (0.11 + top - ct) / 2, scz, 0.006, top - ct - 0.13, 0.024, slant, { cast: false });
  const ux = Math.cos(slant * Math.PI / 180), uz = Math.sin(slant * Math.PI / 180);      // along the slant; out of it is (uz, −ux)
  for (const s of [-0.04, 0.04]) b.rbox(m.steel, scx + ux * s + uz * 0.022, 0.62, scz + uz * s - ux * 0.022, 0.012, 0.2, 0.012, slant);
  const fz = DK - d + 0.02;
  b.box(m.white, cx + 0.005, top - ct - 0.17, fz - 0.02, K.run - 0.005, top - ct - 0.01, fz, { cast: false });
  b.box(m.white, cx + 0.005, 0.11, fz - 0.02, K.run - 0.005, top - ct - 0.18, fz, { cast: false });
  handle((cx + K.run) / 2, top - ct - 0.1, fz - 0.02, 0.2, 'x'); handle(K.run - 0.07, 0.42, fz - 0.03, 0.2);
  /* the black top in an L, its front on the slant at the corner, a pale edge along its front */
  prism(m.counter, [[0, rz], [rx, rz], [rx, cz], [cx, DK - d], [K.run + 0.01, DK - d], [K.run + 0.01, DK], [0, DK]], top - ct, top);
  b.box(m.edge, rx - 0.004, top - ct, rz, rx + 0.002, top - 0.012, cz, { cast: false });
  b.rbox(m.edge, scx + 0.003, top - ct / 2 - 0.006, scz - 0.003, sl, 0.018, 0.006, slant, { cast: false });
  b.box(m.edge, cx, top - ct, DK - d - 0.002, K.run + 0.01, top - 0.012, DK - d + 0.004, { cast: false });
  b.box(m.edge, 0, top - ct, rz - 0.004, rx, top - 0.012, rz + 0.002, { cast: false });
  /* the leaf, down: a black board hanging from the counter's front by the wardrobe */
  b.box(m.leaf, rx + 0.002, 0.4, K.leaf[0], rx + 0.022, top - ct - 0.005, K.leaf[1], { cast: true });
  for (const z of [K.leaf[0] + 0.06, K.leaf[1] - 0.06]) b.box(m.steel, rx - 0.01, top - ct - 0.04, z - 0.02, rx + 0.004, top - ct - 0.005, z + 0.02, { cast: false });
  /* the sink in the corner on the slant, its tap behind; the dish rack, the knife block and a green board along the end
     wall; the kettle, the rice cooker and the cooker's black glass back along the left wall */
  b.push(0.53, top, DK - 0.5, slant + 0);
  b.box(m.sink, -0.24, 0.0, -0.2, 0.24, 0.006, 0.2, { cast: false }); b.box(m.dark, -0.2, 0.001, -0.16, 0.2, 0.007, 0.15, { cast: false });
  b.pop();
  b.cyl(m.steel, 0.3, top, DK - 0.27, 0.022, 0.06, { seg: 10 }); b.bar(m.steel, 0.3, top + 0.05, DK - 0.27, 0.3, top + 0.32, DK - 0.27, 0.018, { round: true });
  b.bar(m.steel, 0.3, top + 0.32, DK - 0.27, 0.4, top + 0.3, DK - 0.37, 0.016, { round: true }); b.bar(m.steel, 0.4, top + 0.3, DK - 0.37, 0.42, top + 0.2, DK - 0.39, 0.014, { round: true });
  /* the dish rack: a blue tray, open bars round it, plates on edge and a bowl in it */
  b.box(m.rack, 0.98, top, DK - 0.3, 1.36, top + 0.035, DK - 0.04);
  for (const z of [DK - 0.3, DK - 0.045]) b.box(m.rack, 0.98, top + 0.035, z, 1.36, top + 0.13, z + 0.008, { cast: false });
  for (const x of [0.98, 1.352]) b.box(m.rack, x, top + 0.035, DK - 0.3, x + 0.008, top + 0.13, DK - 0.04, { cast: false });
  for (let k = 0; k < 6; k++) b.cyl(m.plate, 1.03 + k * 0.045, top + 0.035, DK - 0.17, 0.1, 0.008, { rx: 90, rz: 8, seg: 16 });
  b.cyl(m.plate, 1.29, top + 0.035, DK - 0.12, 0.05, 0.07, { r2: 0.085, seg: 14 });
  b.box(m.green, 1.24, top, DK - 0.06, 1.42, top + 0.27, DK - 0.045);
  b.rbox(m.block, 1.47, top + 0.1, DK - 0.12, 0.1, 0.2, 0.12, 0, { rx: -12 }); for (let k = 0; k < 4; k++) b.box(m.knife, 1.435 + k * 0.022, top + 0.2, DK - 0.16, 1.449 + k * 0.022, top + 0.31, DK - 0.13);
  b.cyl(m.kettle, 0.24, top, rz + 0.17, 0.075, 0.2, { seg: 16, r2: 0.065 }); b.box(m.kettle, 0.23, top + 0.06, rz + 0.07, 0.25, top + 0.19, rz + 0.1);
  b.cyl(m.rice, 0.27, top, rz + 0.42, 0.12, 0.17, { seg: 18, r2: 0.11 }); b.sphere(m.rice, 0.27, top + 0.17, rz + 0.42, 0.11, { sy: 0.35, seg: 16 }); b.box(m.grey, 0.36, top + 0.06, rz + 0.39, 0.395, top + 0.11, rz + 0.45);
  b.box(m.glass, 0.08, top, K.cook[0], 0.5, top + 0.055, K.cook[1]); b.box(m.grey, 0.44, top + 0.055, K.cook[0] + 0.1, 0.49, top + 0.057, K.cook[1] - 0.1, { cast: false });
  /* the wall cupboards: along the end wall, the microwave's open shelf at their right over the fridge; back along the left
     wall to over the leaf; the hood under them over the cooker; long bar handles */
  const [u0, u1] = K.upper, ud = K.upperD, nx0 = K.fridge.x0, nx1 = K.fridge.x1 + 0.01;
  b.box(m.white, 0, u0, DK - ud, nx0, u1, DK);
  b.box(m.white, nx0, u0 + 0.3, DK - ud, nx1, u1, DK); b.box(m.white, nx0, u0, DK - ud, nx1, u0 + 0.018, DK); b.box(m.white, nx1 - 0.018, u0, DK - ud, nx1, u0 + 0.3, DK); b.box(m.white, nx0, u0, DK - 0.01, nx1, u0 + 0.3, DK);
  b.box(m.white, 0, u0, K.leftUpper, ud, u1, DK - ud);
  const dw = (nx0 - ud) / 4, lw = (DK - ud - K.leftUpper) / 4;
  for (let k = 1; k < 4; k++) b.box(m.seam, ud + k * dw - 0.003, u0 + 0.01, DK - ud - 0.004, ud + k * dw + 0.003, u1 - 0.01, DK - ud, { cast: false });
  b.box(m.seam, nx0 - 0.003, u0 + 0.01, DK - ud - 0.004, nx0 + 0.003, u1 - 0.01, DK - ud, { cast: false });
  b.box(m.seam, nx0 + 0.005, u0 + 0.3 - 0.004, DK - ud - 0.004, nx1 - 0.005, u0 + 0.302, DK - ud, { cast: false });
  for (let k = 1; k < 4; k++) b.box(m.seam, ud, u0 + 0.01, K.leftUpper + k * lw - 0.003, ud + 0.004, u1 - 0.01, K.leftUpper + k * lw + 0.003, { cast: false });
  for (const k of [1, 3]) for (const s of [-0.04, 0.04]) { const x = ud + k * dw + s; b.box(m.steel, x - 0.006, u0 + 0.04, DK - ud - 0.024, x + 0.006, u0 + 0.24, DK - ud - 0.002); }
  b.box(m.steel, nx0 + 0.04, u0 + 0.34, DK - ud - 0.024, nx0 + 0.052, u0 + 0.5, DK - ud - 0.002);
  for (const k of [1, 3]) for (const s of [-0.04, 0.04]) { const z = K.leftUpper + k * lw + s; b.box(m.steel, ud + 0.002, u0 + 0.04, z - 0.006, ud + 0.024, u0 + 0.24, z + 0.006); }
  b.box(m.hood, 0, u0 - 0.07, K.cook[0] - 0.04, 0.5, u0, K.cook[1] + 0.1); b.box(m.dark, 0.36, u0 - 0.075, K.cook[0] - 0.02, 0.5, u0 - 0.065, K.cook[1] + 0.08, { cast: false });
  /* the microwave on its shelf, its cord down behind the fridge */
  b.box(m.fridge, nx0 + 0.025, u0 + 0.018, DK - ud + 0.02, nx1 - 0.03, u0 + 0.272, DK - 0.02);
  b.quad(m.mw, '-z', (nx0 + nx1) / 2 - 0.002, u0 + 0.145, DK - ud + 0.018, nx1 - nx0 - 0.06, 0.25, { cast: false });
  b.bar(m.cord, nx1 - 0.08, u0, DK - 0.015, nx1 - 0.06, K.fridge.h + 0.03, DK - 0.012, 0.008, { round: true });
  /* the black little fridge of two doors: the freezer over the fridge, a silver grip between, its sticker */
  const F = K.fridge, fz0 = DK - F.d;
  b.box(m.fridge, F.x0, 0.03, fz0 + 0.03, F.x1, F.h, DK - 0.01, { solid: true });
  b.box(m.fridge, F.x0 + 0.005, F.h - 0.27, fz0, F.x1 - 0.005, F.h - 0.005, fz0 + 0.03); b.box(m.fridge, F.x0 + 0.005, 0.04, fz0, F.x1 - 0.005, F.h - 0.29, fz0 + 0.03);
  b.box(m.steel, F.x0 + 0.03, F.h - 0.295, fz0 - 0.008, F.x1 - 0.03, F.h - 0.275, fz0 + 0.002);
  b.cyl(m.plate, F.x1 - 0.12, F.h - 0.12, fz0, 0.035, 0.002, { rx: -90, seg: 14, cast: false });
  for (const x of [F.x0 + 0.04, F.x1 - 0.04]) b.cyl(m.dark, x, 0, fz0 + 0.07, 0.015, 0.03, { seg: 8 });
}
