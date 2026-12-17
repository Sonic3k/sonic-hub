/* The furniture that came with the studio and the little he brought (IMG_4521, IMG_4527 and IMG_4523 the first night;
   IMG_4532, IMG_4537 to IMG_4539, IMG_2815 later): the dark wardrobe with its two doors over two drawers and its
   curved chrome handles; the honey-wood shelf by the window and his navy suitcase beside it; the black stand in the
   corner and the white desk under the television, a wicker basket under it; the oval table of dark wood on silver
   tube legs, a wire shelf just under its top with a silver box on it, the black bin under it; the white plastic chair
   without arms, its back open in the middle; the padded black folding chair at the table and another folded in the
   gap between the bed and the wardrobe; the black chair with the silver legs by the bed. Numbers from plan.js. */
import * as P from './plan.js';
import { rbox, soft, tube, lathe, slab, plate, cloth, waves } from './shapes.js';
import { M } from '../../engine/tex.js';

const { W, SHELF, CASE, WARDROBE: WR, DESK, TABLE, FOLD, MONO, CHAIR, BIN } = P;

export function buildFurniture(b, m) {
  wardrobe(b, m); shelf(b, m); suitcase(b, m); stand(b, m); desk(b, m); basket(b, m); table(b, m); bin(b, m);
  monobloc(b, m, MONO.x, MONO.z, 180);
  foldingChair(b, m, FOLD.x, FOLD.z, 90);
  foldedChair(b, m);
  blackChair(b, m, CHAIR.x, CHAIR.z, 180);
}

/* the wardrobe against the left wall, its front to the room: walnut, two doors over two drawers, a cornice on top */
function wardrobe(b, m) {
  const x1 = WR.x1, z0 = WR.z0, z1 = WR.z1, zm = (z0 + z1) / 2, t = 0.018, fx = x1 - t, wood = { uv: [0.7, 0.7], grain: 'y' };
  rbox(b, m.walnut, 0, 0.055, z0, fx, WR.h, z1, 0.004, wood);
  b.solid(0, 0, z0, x1, WR.h, z1);
  rbox(b, m.walnut, 0, WR.h, z0 - 0.014, x1 + 0.016, WR.h + 0.03, z1 + 0.014, 0.012, { uv: [0.7, 0.7], grain: 'z', seg: 3 });
  b.box(m.walnutDark, 0.02, 0, z0 + 0.03, fx - 0.04, 0.056, z1 - 0.03, { cast: false });
  /* the doors, a hair apart; the drawers under them */
  for (const [za, zb] of [[z0 + 0.003, zm - 0.002], [zm + 0.002, z1 - 0.003]]) rbox(b, m.walnut, fx, 0.648, za, x1, WR.h - 0.006, zb, 0.003, wood);
  for (const [ya, yb] of [[0.068, 0.352], [0.358, 0.642]]) {
    rbox(b, m.walnut, fx, ya, z0 + 0.003, x1, yb, z1 - 0.003, 0.003, { uv: [0.7, 0.7], grain: 'z' });
    const y = (ya + yb) / 2;                                                              // a bow handle across each drawer
    tube(b, m.chrome, [[x1, y, zm - 0.075], [x1 + 0.02, y, zm - 0.062], [x1 + 0.026, y, zm], [x1 + 0.02, y, zm + 0.062], [x1, y, zm + 0.075]], 0.0055, { smooth: true, seg: 18, radial: 8 });
  }
  /* the two curved handles back to back by the doors' meeting, a bracket each way: ( ) */
  for (const s of [-1, 1]) {
    const zc = zm + s * 0.035, y = 1.2;
    tube(b, m.chrome, [[x1, y + 0.095, zc], [x1 + 0.02, y + 0.08, zc + s * 0.01], [x1 + 0.026, y, zc + s * 0.024], [x1 + 0.02, y - 0.08, zc + s * 0.01], [x1, y - 0.095, zc]], 0.006, { smooth: true, seg: 20, radial: 8 });
  }
}

/* the open shelf of honey wood, its back on the window wall (IMG_4527) */
function shelf(b, m) {
  const S = SHELF, t = 0.017, o = { uv: [0.6, 0.6], grain: 'y' }, oh = { uv: [0.6, 0.6], grain: 'x' };
  rbox(b, m.honey, S.x0, 0, S.z0, S.x0 + t, S.h, S.z1, 0.003, o); rbox(b, m.honey, S.x1 - t, 0, S.z0, S.x1, S.h, S.z1, 0.003, o);
  rbox(b, m.honey, S.x0 - 0.004, S.h - t, S.z0, S.x1 + 0.004, S.h, S.z1 + 0.006, 0.003, oh);
  for (const y of [0.045, 0.44]) rbox(b, m.honey, S.x0 + t, y, S.z0 + 0.008, S.x1 - t, y + t, S.z1 - 0.004, 0.002, oh);
  rbox(b, m.honey, S.x0 + t, 0, S.z1 - 0.03, S.x1 - t, 0.045, S.z1 - 0.012, 0.002, oh);
  b.box(m.honeyBack, S.x0 + t, 0.04, S.z0, S.x1 - t, S.h - t, S.z0 + 0.006, { cast: false });
  b.solid(S.x0, 0, S.z0, S.x1, S.h, S.z1);
}

/* his suitcase, standing on its wheels beside the shelf: navy cloth, the front pocket's zips, the grips, a white tag
   on the handle and a red one on the front (IMG_4521, IMG_4526, IMG_4537) */
function suitcase(b, m) {
  const C = CASE, cx = (C.x0 + C.x1) / 2, y0 = 0.075;
  soft(b, m.navy, C.x0, y0, C.z0, C.x1, C.h, C.z1, { r: 0.05, bulge: 0.012, crown: 0.008, step: 0.06, uv: [0.04, 0.04] });
  b.solid(C.x0, 0, C.z0, C.x1, C.h, C.z1);
  soft(b, m.navy, C.x0 + 0.035, 0.13, C.z1 - 0.02, C.x1 - 0.035, C.h - 0.07, C.z1 + 0.028, { r: 0.02, pinch: 0.35, step: 0.05, uv: [0.04, 0.04] });
  /* the zips round the pocket and round the case */
  const zipRect = (xa, xb, ya, yb, z) => tube(b, m.zip, [[xa, ya + 0.04, z], [xa, yb, z], [xb, yb, z], [xb, ya, z], [xa, ya, z], [xa, ya + 0.04, z]], 0.0035, { bend: 0.035, caps: false, radial: 5, step: 0.03 });
  zipRect(C.x0 + 0.05, C.x1 - 0.05, 0.145, C.h - 0.085, C.z1 + 0.03);
  for (const z of [C.z0 + 0.09, C.z1 - 0.05]) zipRect(C.x0 - 0.002, C.x1 + 0.002, y0 + 0.03, C.h + 0.004, z);
  /* the carrying handle on top, the pull handle's grip down in its sleeve, the wheels */
  tube(b, m.black, [[cx - 0.075, C.h - 0.004, (C.z0 + C.z1) / 2], [cx - 0.05, C.h + 0.032, (C.z0 + C.z1) / 2], [cx + 0.05, C.h + 0.032, (C.z0 + C.z1) / 2], [cx + 0.075, C.h - 0.004, (C.z0 + C.z1) / 2]], 0.011, { smooth: true, seg: 16 });
  rbox(b, m.black, cx - 0.15, C.h - 0.01, C.z0 + 0.02, cx + 0.15, C.h + 0.03, C.z0 + 0.065, 0.012);
  for (const x of [C.x0 + 0.05, C.x1 - 0.05]) for (const z of [C.z0 + 0.05, C.z1 - 0.05]) {
    rbox(b, m.black, x - 0.025, 0.045, z - 0.025, x + 0.025, y0 + 0.01, z + 0.025, 0.008);
    b.cyl(m.black, x - 0.012, 0.024, z, 0.023, 0.024, { rz: 90, seg: 12 });
  }
  rbox(b, m.tagWhite, cx - 0.03, C.h - 0.085, (C.z0 + C.z1) / 2 + 0.035, cx + 0.022, C.h + 0.0, (C.z0 + C.z1) / 2 + 0.038, 0.002, { rz: 8 });
  tube(b, m.tagWhite, [[cx - 0.02, C.h + 0.03, (C.z0 + C.z1) / 2], [cx - 0.005, C.h + 0.005, (C.z0 + C.z1) / 2 + 0.035]], 0.0025, { caps: false, radial: 4 });
  rbox(b, m.tagRed, C.x1 - 0.13, 0.48, C.z1 + 0.026, C.x1 - 0.08, 0.53, C.z1 + 0.034, 0.003);
}

/* the black stand in the corner by the window: two shelves, his books and papers on them (IMG_4537) */
function stand(b, m) {
  const x0 = W - 0.3, x1 = W - 0.015, z0 = 0.2, z1 = 0.54, t = 0.018;
  for (const z of [z0, z1 - t]) rbox(b, m.black, x0, 0.02, z, x1, 0.84, z + t, 0.003);
  rbox(b, m.black, x0, 0.02, z0, x0 + t, 0.84, z1, 0.003); rbox(b, m.black, x0, 0.42, z0, x1, 0.42 + t, z1, 0.002);
  rbox(b, m.black, x0 - 0.006, 0.84, z0 - 0.006, x1, 0.858, z1 + 0.006, 0.004);
  b.solid(x0, 0, z0, x1, 0.86, z1);
  const books = ['#c43d32', '#2b5fae', '#e0b23a', '#3f8a4c', '#ece9df', '#6c4a8e'];
  books.forEach((c, k) => rbox(b, M.plain(c, 0.75), x0 + 0.03, 0.438 + k * 0.021, z0 + 0.05 + (k % 2) * 0.012, x0 + 0.27 - (k % 3) * 0.012, 0.457 + k * 0.021, z1 - 0.06 - (k % 3) * 0.01, 0.002, { ry: (k % 2 ? 2 : -3) }));
  rbox(b, m.paper, x0 + 0.04, 0.858, z0 + 0.05, x0 + 0.25, 0.866, z0 + 0.3, 0.002, { ry: 4 });
  rbox(b, m.blueBox, x0 + 0.07, 0.866, z0 + 0.12, x0 + 0.23, 0.9, z0 + 0.28, 0.006, { ry: -6 });
}

/* the white desk under the television: its top on an apron, two square legs at the window's end, a side panel at the
   other (IMG_4532, IMG_4538, IMG_2815) */
function desk(b, m) {
  const D = DESK, dt = 0.025, lg = 0.045;
  rbox(b, m.white, D.x0, D.h - dt, D.z0, D.x1, D.h, D.z1, 0.004);
  b.solid(D.x0, 0, D.z0, D.x1, D.h, D.z1);
  for (const x of [D.x0 + 0.01, D.x1 - 0.02 - lg]) rbox(b, m.white, x, 0, D.z0 + 0.01, x + lg, D.h - dt, D.z0 + 0.01 + lg, 0.003);
  rbox(b, m.white, D.x0 + 0.01, 0, D.z1 - 0.028, D.x1 - 0.02, D.h - dt, D.z1 - 0.01, 0.003);
  rbox(b, m.white, D.x0 + 0.012, D.h - dt - 0.07, D.z0 + 0.055, D.x0 + 0.03, D.h - dt, D.z1 - 0.03, 0.002);
  rbox(b, m.white, D.x1 - 0.04, D.h - dt - 0.07, D.z0 + 0.055, D.x1 - 0.022, D.h - dt, D.z1 - 0.03, 0.002);
}

/* the wicker basket on the floor under the desk, something blue in it (IMG_4532, IMG_2815) */
function basket(b, m) {
  const D = DESK, x0 = D.x0 + 0.08, x1 = D.x0 + 0.38, z0 = D.z0 + 0.1, z1 = D.z0 + 0.42, h = 0.2;
  soft(b, m.wicker, x0, 0, z0, x1, h, z1, { r: 0.02, step: 0.04, uv: [0.12, 0.12], ny: 4, fn: (x, y, z) => [x * (1 + 0.06 * (y / h + 0.5)), y, z * (1 + 0.06 * (y / h + 0.5))] });
  rbox(b, m.wicker, x0 - 0.004, h - 0.01, z0 - 0.004, x1 + 0.004, h + 0.014, z1 + 0.004, 0.01, { uv: [0.12, 0.12] });
  soft(b, M.plain('#2f62b8', 0.6), x0 + 0.05, h - 0.06, z0 + 0.05, x1 - 0.1, h + 0.03, z1 - 0.08, { r: 0.02, wobble: 0.01, seed: 4, step: 0.04, ny: 3 });
  b.solid(x0, 0, z0, x1, h, z1);
}

/* the oval table: a top of dark wood, round at both ends, its long side to the wall; four silver tube legs that bend in
   under the top, a wire shelf just under it with a silver box on it, rails near the floor (IMG_4532, IMG_4538,
   IMG_2815) */
function table(b, m) {
  const T = TABLE, th = T.h, r = (T.x1 - T.x0) / 2, cx = (T.x0 + T.x1) / 2, za = T.z0 + r, zb = T.z1 - r, pts = [];
  for (let k = 0; k <= 24; k++) { const a = Math.PI + Math.PI * k / 24; pts.push([cx + Math.cos(a) * r, za + Math.sin(a) * r]); }
  for (let k = 0; k <= 24; k++) { const a = Math.PI * k / 24; pts.push([cx + Math.cos(a) * r, zb + Math.sin(a) * r]); }
  slab(b, m.top, pts, th - 0.024, th, { bevel: 0.007, uv: [0.8, 0.8], grain: 'z', curve: 40 });
  b.solid(T.x0, 0, T.z0, T.x1, th, T.z1);
  const lx = [T.x0 + 0.08, T.x1 - 0.07], lz = [T.z0 + 0.24, T.z1 - 0.24], tr = 0.012, ys = 0.6;
  for (const x of lx) for (const [z, s] of [[lz[0], 1], [lz[1], -1]]) {
    tube(b, m.silver, [[x, 0.012, z], [x, th - 0.1, z], [x, th - 0.03, z + s * 0.09]], tr, { bend: 0.06, caps: false, step: 0.03 });
    b.cyl(m.black, x, 0, z, tr + 0.002, 0.014, { seg: 10 });
  }
  /* the wire shelf: a frame from leg to leg, wires across it; the rails low down along both sides and across the ends */
  tube(b, m.silver, [[lx[0], ys, lz[0]], [lx[1], ys, lz[0]], [lx[1], ys, lz[1]], [lx[0], ys, lz[1]], [lx[0], ys, lz[0]], [lx[1], ys, lz[0]]], 0.008, { bend: 0.0001, caps: false, step: 0.05 });
  for (let k = 1; k < 12; k++) { const z = lz[0] + (lz[1] - lz[0]) * k / 12; tube(b, m.silver, [[lx[0], ys + 0.004, z], [lx[1], ys + 0.004, z]], 0.0026, { caps: false, seg: 1, radial: 4 }); }
  for (const x of lx) tube(b, m.silver, [[x, 0.09, lz[0]], [x, 0.09, lz[1]]], 0.0095, { caps: false, seg: 2 });
  for (const z of lz) tube(b, m.silver, [[lx[0], 0.13, z], [lx[1], 0.13, z]], 0.0085, { caps: false, seg: 2 });
  /* the silver box on the shelf, an orange line along it (IMG_4532) */
  const bz0 = lz[0] + 0.03, bz1 = bz0 + 0.34;
  rbox(b, m.silverBox, lx[0] + 0.05, ys + 0.008, bz0, lx[1] - 0.06, ys + 0.125, bz1, 0.008);
  rbox(b, m.orange, lx[0] + 0.048, ys + 0.1, bz0 + 0.02, lx[0] + 0.052, ys + 0.106, bz1 - 0.02, 0.001);
  b.cyl(m.dark, lx[0] + 0.12, ys + 0.06, bz1, 0.012, 0.002, { rx: 90, seg: 12 });
}

/* the bin under the table: black, a black bag folded over its rim */
function bin(b, m) {
  const [x, z] = BIN;
  lathe(b, m.black, [[0.001, 0.0], [0.12, 0.0], [0.125, 0.01], [0.145, 0.31], [0.15, 0.33], [0.143, 0.33], [0.118, 0.012], [0.001, 0.012]], x, 0, z, { seg: 28 });
  const wv = waves(91, 5);
  cloth(b, m.liner, (s, t) => { const a = s * Math.PI * 2, r = 0.152 + 0.006 * wv(Math.cos(a), Math.sin(a)) + 0.004 * t, y = 0.336 - t * 0.06 + 0.012 * wv(a * 1.3, t) * t; return [x + Math.cos(a) * r, y, z + Math.sin(a) * r]; }, 40, 4, { flip: true });
  lathe(b, m.liner, [[0.144, 0.33], [0.152, 0.337], [0.155, 0.336]], x, 0, z, { seg: 28 });
  b.solid(x - 0.15, 0, z - 0.15, x + 0.15, 0.33, z + 0.15);
}

/* the chairs, each in its own frame: the seat over the origin, its back towards +z (so it faces −z before it is turned) */
function monobloc(b, m, x, z, h) {
  b.push(x, 0, z, h);
  const P = m.plastic, sy = 0.43;
  /* the seat, dished, its front edge rolled down; an apron under its edges */
  soft(b, P, -0.225, sy - 0.03, -0.22, 0.225, sy, 0.2, { r: 0.015, sag: 0.012, step: 0.04, ny: 3, fn: (px, py, pz) => [px, py - Math.max(0, -pz - 0.17) * 0.5, pz] });
  b.solid(-0.25, 0, -0.25, 0.25, 0.86, 0.27);
  /* four legs, splayed and tapering */
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const tx = sx * 0.2, tz = sz === -1 ? -0.19 : 0.17, bx = sx * 0.245, bz = sz === -1 ? -0.25 : 0.25;
    tube(b, P, [[tx, sy - 0.02, tz], [bx, 0.012, bz]], 0.026, { r2: 0.019, caps: false, seg: 3 });
    lathe(b, P, [[0.001, 0], [0.021, 0], [0.022, 0.012], [0.001, 0.012]], bx, 0, bz, { seg: 10 });
  }
  /* the back, curved round the sitter and open in the middle: a broad band along the top, a post down each side to the
     seat, a low rail over the seat (IMG_2815) */
  const R = 0.38, cz = -0.14, half = 40, rim = (y0, y1, a0, a1) => lathe(b, P, [[R, y0], [R + 0.016, y0 + 0.004], [R + 0.018, y1 - 0.004], [R + 0.002, y1], [R, y0]], 0, 0, cz, { seg: 16, arc: [a0, a1 - a0] });
  rim(0.73, 0.89, -half, half);
  for (const s of [-1, 1]) rim(0.44, 0.74, s < 0 ? -half : half - 11, s < 0 ? -half + 11 : half);
  rim(0.44, 0.5, -half, half);
  lathe(b, P, [[R - 0.004, 0.885], [R + 0.022, 0.888], [R + 0.024, 0.9], [R - 0.004, 0.902]], 0, 0, cz, { seg: 16, arc: [-half, 2 * half] });
  b.pop();
}

function foldingChair(b, m, x, z, h) {
  b.push(x, 0, z, h);
  const F = m.black;
  /* from the side an X under the seat: the front legs run on up behind the seat into the back's posts; the rear legs
     come up to the seat's front */
  for (const sx of [-0.2, 0.2]) {
    tube(b, F, [[sx, 0.01, -0.2], [sx, 0.44, 0.16], [sx * 0.97, 0.9, 0.24]], 0.0105, { bend: 0.05 });
    tube(b, F, [[sx * 0.93, 0.01, 0.27], [sx * 0.93, 0.43, -0.13]], 0.0095);
    b.cyl(m.dark, sx, 0, -0.2, 0.013, 0.012, { seg: 8 }); b.cyl(m.dark, sx * 0.93, 0, 0.27, 0.013, 0.012, { seg: 8 });
  }
  tube(b, F, [[-0.2, 0.12, -0.103], [0.2, 0.12, -0.103]], 0.007, { caps: false }); tube(b, F, [[-0.186, 0.12, 0.165], [0.186, 0.12, 0.165]], 0.007, { caps: false });
  tube(b, F, [[-0.19, 0.415, -0.14], [0.19, 0.415, -0.14]], 0.008, { caps: false });
  /* the padded seat, and the back: a broad pad curved a little round the sitter, its corners round (IMG_4532, IMG_4538) */
  soft(b, m.vinyl, -0.205, 0.43, -0.2, 0.205, 0.485, 0.18, { r: 0.022, crown: 0.012, bulge: 0.01, step: 0.035, uv: [0.1, 0.1] });
  b.solid(-0.22, 0, -0.22, 0.22, 0.48, 0.28);
  soft(b, m.vinyl, -0.2, 0.62, 0.205, 0.2, 0.88, 0.245, { r: 0.02, rx: -8, step: 0.035, uv: [0.1, 0.1], fn: (x, y, z) => [x, y, z - x * x * 0.5] });
  b.pop();
}

/* the second folding chair, folded flat and stood in the gap between the bed's head and the wall at the room's end of
   it, leaning on the wall, its top over the pillows (IMG_4521, IMG_4522, IMG_4527, IMG_4539) */
function foldedChair(b, m) {
  /* its plane along the wall: u along the wall, d out from the frame's plane; its top against the wall, its feet out */
  const zc = P.BED.z1 - 0.21, lean = 0.075, xAt = (y, d = 0) => 0.016 + (0.86 - y) * lean + d, at = (u, y, d = 0) => [xAt(y, d), y, zc + u];
  const F = m.black;
  /* the frame: the front legs run up into the back's posts and round over the top; the rear legs folded flat beside
     them, a bar across low down */
  tube(b, F, [at(-0.17, 0.01), at(-0.17, 0.79), at(0, 0.86), at(0.17, 0.79), at(0.17, 0.01)], 0.0105, { bend: [0.09, 0.35, 0.09], step: 0.025 });
  for (const u of [-0.155, 0.155]) tube(b, F, [at(u, 0.01, 0.028), at(u, 0.47, 0.028)], 0.0095);
  tube(b, F, [at(-0.155, 0.12, 0.028), at(0.155, 0.12, 0.028)], 0.007, { caps: false });
  for (const u of [-0.17, 0.17]) b.cyl(m.dark, ...at(u, 0), 0.012, 0.012, { seg: 8 });
  /* the padded back between the posts, and the seat folded up flat in front of it */
  const pad = (y0, y1, d, t) => soft(b, m.vinyl, xAt(y0, d) - t / 2, y0, zc - 0.185, xAt(y0, d) + t / 2, y1, zc + 0.185, { r: Math.min(0.016, t / 2), step: 0.04, uv: [0.1, 0.1], lean: [xAt(y1) - xAt(y0), 0] });
  pad(0.62, 0.84, 0.004, 0.03);
  pad(0.3, 0.7, 0.052, 0.04);
}

function blackChair(b, m, x, z, h) {
  b.push(x, 0, z, h);
  const S = m.silver;
  /* silver tube legs: the front two straight, the back two running on up into the back's posts */
  for (const sx of [-0.185, 0.185]) {
    tube(b, S, [[sx, 0.012, -0.19], [sx, 0.425, -0.18]], 0.0105, { caps: false, seg: 2 });
    tube(b, S, [[sx, 0.012, 0.2], [sx, 0.425, 0.175], [sx * 1.01, 0.84, 0.215]], 0.0105, { bend: 0.06 });
    for (const zz of [-0.19, 0.2]) b.cyl(m.dark, sx, 0, zz, 0.012, 0.012, { seg: 8 });
  }
  tube(b, S, [[-0.185, 0.41, -0.175], [-0.185, 0.41, 0.17], [0.185, 0.41, 0.17], [0.185, 0.41, -0.175], [-0.185, 0.41, -0.175]], 0.008, { bend: 0.02, caps: false });
  /* the seat: thin black plastic, its front edge rolled under */
  soft(b, m.blackPlastic, -0.205, 0.418, -0.215, 0.205, 0.442, 0.19, { r: 0.01, sag: 0.006, step: 0.035, ny: 3, fn: (px, py, pz) => [px, py - Math.max(0, -pz - 0.17) * 0.55, pz] });
  b.solid(-0.21, 0, -0.22, 0.21, 0.45, 0.23);
  /* the back: a curved black panel round the posts near their top, a hand-hold cut across it */
  plate(b, m.blackPlastic, [[-0.205, 0.66], [0.205, 0.66], [0.205, 0.83], [-0.205, 0.83]], 'z', 0.2, 0.218, { bevel: 0.004, holes: [[[-0.06, 0.785], [-0.06, 0.805], [0.06, 0.805], [0.06, 0.785]].reverse()] });
  b.pop();
}
