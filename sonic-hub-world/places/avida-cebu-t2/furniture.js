/* The furniture that came with the studio and the little he brought (IMG_4521, IMG_4522, IMG_4526, IMG_4527, IMG_4523
   the first night; IMG_4532, IMG_4537 to IMG_4539, IMG_2815 later): the dark wardrobe with its two doors over two
   drawers and its bowed handles; the small brown shelf by the window and his navy suitcase beside it; the black stand
   in the corner behind the curtain, its shelves open to the left; the low white desk under the television, a wicker
   basket under it; the oval table of dark wood on two bent frames of silver tube, a shelf of slats just under its top with a
   silver box on it, the black bin under it; the white plastic chair without arms, pushed under the table's end; the
   black folding chair at the table and another folded between the bed and the wardrobe; the black chair with silver legs.
   Numbers from plan.js. */
import * as P from './plan.js';
import { rbox, soft, tube, lathe, slab, cloth, waves, hexa, shell, plate } from './shapes.js';
import { M } from '../../engine/tex.js';

const { W, SHELF, CASE, WARDROBE: WR, DESK, TABLE, STAND, FOLD, MONO, CHAIR, BIN } = P;

export function buildFurniture(b, m) {
  wardrobe(b, m); shelf(b, m); suitcase(b, m); stand(b, m); desk(b, m); basket(b, m); table(b, m); bin(b, m);
  monobloc(b, m, MONO); foldingChair(b, m, FOLD); foldedChair(b, m); blackChair(b, m, CHAIR);
}

/* the wardrobe against the left wall: two doors over two drawers on a plinth, a rounded cornice on top, two handles
   side by side at the split, bows standing out from the doors, another across each drawer */
function wardrobe(b, m) {
  const x1 = WR.x1, z0 = WR.z0, z1 = WR.z1, zm = (z0 + z1) / 2, t = 0.018, fx = x1 - t, wood = { uv: [1, 1], grain: 'y' };
  rbox(b, m.walnut, 0, 0.075, z0, fx - 0.001, WR.h, z1, 0.003, wood);
  b.solid(0, 0, z0, x1, WR.h, z1);
  rbox(b, m.walnut, 0, 0, z0 + 0.004, fx - 0.012, 0.076, z1 - 0.004, 0.003, wood);
  rbox(b, m.walnut, 0, WR.h, z0 - 0.018, x1 + 0.022, WR.h + 0.034, z1 + 0.018, 0.0165, { uv: [1, 1], grain: 'z', seg: 4 });
  for (const [za, zb, off] of [[z0 + 0.002, zm - 0.0015, 0.13], [zm + 0.0015, z1 - 0.002, 0.57]]) rbox(b, m.walnut, fx, 0.603, za, x1, WR.h - 0.004, zb, 0.002, { ...wood, uvOff: [off, off] });
  for (const [ya, yb, off] of [[0.082, 0.374, 0.3], [0.378, 0.599, 0.7]]) {
    rbox(b, m.walnut, fx, ya, z0 + 0.002, x1, yb, z1 - 0.002, 0.002, { ...wood, uvOff: [off, off] });
    const y = (ya + yb) / 2 + 0.01, zc = zm + 0.05;                                      // a bow standing out from the drawer
    tube(b, m.chrome, Array.from({ length: 9 }, (_, k) => { const t = k / 8 * 2 - 1; return [x1 - 0.002 + 0.03 * Math.pow(1 - t * t, 0.8), y - 0.004 * (1 - t * t), zc + 0.056 * t]; }), 0.0052, { smooth: true, seg: 22, radial: 9 });
  }
  for (const s of [-1, 1]) tube(b, m.chrome, Array.from({ length: 11 }, (_, k) => { const t = k / 10 * 2 - 1; return [x1 - 0.002 + 0.032 * Math.pow(1 - t * t, 0.8), 1.42 + 0.064 * t, zm + s * 0.03 + s * 0.004 * (1 - t * t)]; }), 0.0056, { smooth: true, seg: 26, radial: 9 });
}

/* the small shelf of orange-brown board, two openings, stood askew in the corner so that it faces the bed's foot
   (IMG_4537, IMG_4538) */
function shelf(b, m) {
  const S = SHELF, t = 0.015, w = S.w / 2, d = S.d / 2, o = { uv: [1, 0.5], grain: 'y' }, oh = { uv: [1, 0.5], grain: 'x' };
  b.push(S.x, 0, S.z, S.turn);
  for (const s of [-1, 1]) rbox(b, m.honey, s * w, 0, -d, s * (w - t), S.h - t, d, 0.0015, o);
  rbox(b, m.honey, -w - 0.002, S.h - t, -d, w + 0.002, S.h, d + 0.002, 0.0015, oh);
  for (const y of [0.05, 0.595]) rbox(b, m.honey, -w + t, y, -d + 0.005, w - t, y + t, d - 0.002, 0.0015, oh);
  rbox(b, m.honey, -w + t, 0, d - 0.022, w - t, 0.05, d - 0.008, 0.0015, oh);
  b.box(m.honeyBack, -w + t, 0.04, -d, w - t, S.h - t, -d + 0.004);
  b.solid(-w, 0, -d, w, S.h, d);
  b.pop();
}

/* his suitcase on its wheels beside the shelf: navy cloth over a frame, the front pocket, the zips, the grips, the
   airline's paper loop on the handle, a red ribbon, a red badge (IMG_4526, IMG_4537) */
function suitcase(b, m) {
  const C = CASE, cx = (C.x0 + C.x1) / 2, y0 = 0.06, zf = C.z1;
  soft(b, m.navy, C.x0, y0, C.z0, C.x1, C.h, zf, { r: 0.055, bulge: 0.012, crown: 0.012, step: 0.035, uv: [0.04, 0.04], wobble: 0.003, seed: 4 });
  b.solid(C.x0, 0, C.z0, C.x1, C.h, C.z1);
  soft(b, m.navy, C.x0 + 0.03, 0.12, zf - 0.03, C.x1 - 0.03, C.h - 0.1, zf + 0.034, { r: 0.028, pinch: 0.2, step: 0.03, uv: [0.04, 0.04], wobble: 0.005, seed: 9 });
  soft(b, m.navy, C.x0 + 0.05, 0.14, zf + 0.01, C.x1 - 0.05, 0.47, zf + 0.048, { r: 0.02, pinch: 0.25, step: 0.03, uv: [0.04, 0.04], wobble: 0.004, seed: 12 });
  const pipe = (xa, xb, ya, yb, z, r = 0.004, mat = m.zip) => tube(b, mat, [[xa, (ya + yb) / 2, z], [xa, yb, z], [xb, yb, z], [xb, ya, z], [xa, ya, z], [xa, (ya + yb) / 2, z]], r, { bend: 0.05, caps: false, radial: 6, step: 0.025 });
  pipe(C.x0 + 0.032, C.x1 - 0.032, 0.125, C.h - 0.104, zf + 0.006); pipe(C.x0 + 0.006, C.x1 - 0.006, y0 + 0.012, C.h - 0.004, zf - 0.018, 0.0055, m.navyPipe); pipe(C.x0 + 0.002, C.x1 - 0.002, y0 + 0.01, C.h + 0.003, C.z0 + 0.09, 0.0035);
  tube(b, m.zip, [[C.x0 + 0.07, 0.462, zf + 0.04], [cx, 0.47, zf + 0.046], [C.x1 - 0.07, 0.462, zf + 0.04]], 0.0035, { smooth: true, caps: false, radial: 6 });
  /* the grip on top, the pull handle's end in its cup, the wheels */
  const zm = (C.z0 + zf) / 2 + 0.02;
  tube(b, m.navyPipe, [[cx - 0.1, C.h + 0.004, zm], [cx - 0.06, C.h + 0.034, zm], [cx + 0.06, C.h + 0.034, zm], [cx + 0.1, C.h + 0.004, zm]], 0.0105, { smooth: true, seg: 20 });
  rbox(b, m.black, cx - 0.12, C.h - 0.006, C.z0 + 0.02, cx + 0.12, C.h + 0.022, C.z0 + 0.055, 0.01);
  for (const x of [C.x0 + 0.06, C.x1 - 0.06]) for (const z of [C.z0 + 0.05, zf - 0.05]) { rbox(b, m.black, x - 0.024, 0.04, z - 0.024, x + 0.024, y0 + 0.012, z + 0.024, 0.008); b.cyl(m.black, x - 0.011, 0.021, z, 0.021, 0.022, { rz: -90, seg: 14 }); }
  /* the paper loop, twisted; the ribbon at the corner; the label and the badge */
  cloth(b, m.tagWhite, (s, t) => { const a = s * 4.6 - 0.6, r = 0.03 + 0.03 * s; return [cx - 0.035 + (t - 0.5) * 0.045 + 0.03 * s, C.h + 0.03 + Math.sin(a) * r * 0.75, zm + Math.cos(a) * r]; }, 18, 2);
  cloth(b, m.tagWhite, (s, t) => [cx + 0.0 + s * 0.12, C.h + 0.045 + 0.018 * Math.sin(s * 3) - 0.02 * s, zm - 0.02 + (t - 0.5) * 0.05], 8, 2);
  cloth(b, m.tagRed, (s, t) => [C.x1 - 0.02 + s * 0.045 + 0.01 * Math.sin(s * 9), C.h - 0.03 - s * 0.22, zm + 0.05 + (t - 0.5) * 0.02 + 0.01 * Math.sin(s * 7)], 14, 1);
  rbox(b, m.tagWhite, cx - 0.09, C.h - 0.045, zf - 0.004, cx - 0.03, C.h - 0.015, zf + 0.002, 0.002, { rx: 12 }); rbox(b, m.tagRed, C.x1 - 0.16, 0.41, zf + 0.044, C.x1 - 0.105, 0.44, zf + 0.05, 0.002);
}

/* the black stand in the corner behind the curtain: closed towards the room, its shelves open to the left, his books
   on one; on top a flat case with a beige edge and something blue on it (IMG_4527, IMG_4537, IMG_4538) */
function stand(b, m) {
  const { x0, x1, z0, z1, h } = STAND, t = 0.018;
  for (const z of [z0, z1 - t]) rbox(b, m.black, x0, 0, z, x1, h - t, z + t, 0.002);
  rbox(b, m.black, x1 - 0.008, 0, z0, x1, h - t, z1, 0.002);
  for (const y of [0.05, 0.42, h - t]) rbox(b, m.black, x0 - (y > 0.7 ? 0.004 : 0), y, z0 - 0.002, x1, y + t, z1 + 0.002, 0.002);
  b.solid(x0, 0, z0, x1, h, z1);
  const books = [['#e9e6dd', 0.028], ['#2c4a72', 0.02], ['#eceae4', 0.032], ['#b7b2a6', 0.018], ['#7a2f2b', 0.022], ['#e4e0d4', 0.016]];
  let y = 0.438; books.forEach(([c, th], k) => { rbox(b, M.plain(c, 0.7), x0 - 0.015 + (k % 3) * 0.012, y, z0 + 0.03 + (k % 2) * 0.014, x0 + 0.155 + (k % 2) * 0.02, y + th - 0.001, z1 - 0.035 - (k % 3) * 0.012, 0.002, { ry: (k % 2 ? 3 : -2) }); y += th; });
  rbox(b, m.black, x0 - 0.05, h, z0 + 0.0, x1 - 0.02, h + 0.052, z1 + 0.012, 0.014, { seg: 3 }); tube(b, m.beige, [[x0 - 0.051, h + 0.026, z0 + 0.02], [x0 - 0.051, h + 0.026, z1 + 0.012], [x1 - 0.03, h + 0.026, z1 + 0.012]], 0.0055, { bend: 0.02, caps: false });
  soft(b, m.blueDull, x0 - 0.02, h + 0.05, z0 + 0.05, x1 - 0.05, h + 0.095, z1 - 0.05, { r: 0.018, wobble: 0.006, seed: 3, step: 0.03, ny: 3 });
}

/* the low white desk under the television: its top, a panel at each end and one between, a board low down in the window's
   half with a blue plastic bag on it (IMG_4532, IMG_4537, IMG_2815) */
function desk(b, m) {
  const { x0, x1, z0, z1, h } = DESK, t = 0.026, zm = z0 + 0.72;
  rbox(b, m.white, x0, h - t, z0, x1, h, z1, 0.002);
  b.solid(x0, 0, z0, x1, h, z1);
  for (const z of [z0 + 0.004, zm, z1 - t - 0.004]) rbox(b, m.white, x0 + 0.008, 0, z, x1 - 0.01, h - t, z + t, 0.002);
  rbox(b, m.white, x0 + 0.02, 0.055, z0 + t, x1 - 0.01, 0.08, zm, 0.002); rbox(b, m.white, x0 + 0.03, 0, z0 + t, x0 + 0.046, 0.055, zm, 0.001);
  soft(b, m.blueBag, x0 + 0.05, 0.08, z0 + 0.06, x0 + 0.33, 0.36, z0 + 0.4, { r: 0.09, crown: 0.03, bulge: 0.05, wobble: 0.03, seed: 51, step: 0.028 });
}

/* the wicker basket on the floor under the desk's near half, blue things in it (IMG_4532, IMG_2815) */
function basket(b, m) {
  const D = DESK, x0 = D.x0 + 0.05, x1 = D.x0 + 0.36, z0 = D.z1 - 0.42, z1 = D.z1 - 0.06, h = 0.19;
  const wall = (ax, az, bx, bz) => hexa(b, m.wicker, [[ax, h, az], [bx, h, bz], [bx + (bz - az) * 0.03, h, bz - (bx - ax) * 0.03], [ax + (bz - az) * 0.03, h, az - (bx - ax) * 0.03]], [[ax, 0, az], [bx, 0, bz], [bx + (bz - az) * 0.03, 0, bz - (bx - ax) * 0.03], [ax + (bz - az) * 0.03, 0, az - (bx - ax) * 0.03]], { uv: [0.12, 0.12] });
  wall(x0, z0, x0, z1); wall(x0, z1, x1, z1); wall(x1, z1, x1, z0); wall(x1, z0, x0, z0);
  b.box(m.wicker, x0, 0.004, z0, x1, 0.014, z1, { uv: [0.12, 0.12] });
  tube(b, m.wickerRim, [[x0, h, (z0 + z1) / 2], [x0, h, z1], [x1, h, z1], [x1, h, z0], [x0, h, z0], [x0, h, (z0 + z1) / 2]], 0.009, { bend: 0.02, caps: false, radial: 7 });
  soft(b, M.plain('#2a57a8', 0.5), x0 + 0.03, 0.05, z0 + 0.04, x1 - 0.08, 0.2, z1 - 0.13, { r: 0.03, wobble: 0.016, seed: 4, step: 0.03, ny: 4 }); soft(b, M.plain('#23262c', 0.7), x0 + 0.1, 0.03, z1 - 0.16, x1 - 0.03, 0.17, z1 - 0.03, { r: 0.03, wobble: 0.01, seed: 6, step: 0.03, ny: 4 });
  b.solid(x0, 0, z0, x1, h, z1);
}

/* the oval table: the top's long sides straight, its ends bowed, the edge rounded; under each end a frame of silver tube bent
   over in one piece from a leg by the wall to a leg by the room; slats across a shelf just under the top with a silver
   box on it; two rails low down from frame to frame each side, rings between them on the wall's side */
function table(b, m) {
  const { x0, x1, z0, z1, h: th } = TABLE, r = (x1 - x0) / 2, cx = (x0 + x1) / 2, e = 0.225, n = 2.35, pts = [];
  for (let k = 0; k <= 30; k++) { const a = Math.PI + Math.PI * k / 30, c = Math.cos(a), s = Math.sin(a); pts.push([cx + r * Math.sign(c) * Math.pow(Math.abs(c), 2 / n), z0 + e + e * Math.sign(s) * Math.pow(Math.abs(s), 2 / n)]); }
  for (let k = 0; k <= 30; k++) { const a = Math.PI * k / 30, c = Math.cos(a), s = Math.sin(a); pts.push([cx + r * Math.sign(c) * Math.pow(Math.abs(c), 2 / n), z1 - e + e * Math.pow(Math.abs(s), 2 / n)]); }
  slab(b, m.top, pts, th - 0.026, th, { bevel: 0.01, bseg: 4, uv: [1, 1], grain: 'z' });
  b.solid(x0, 0, z0, x1, th, z1);
  const zf = [z0 + 0.13, z1 - 0.2], xa = x0 + 0.055, xb = x1 - 0.06, tr = 0.0135, ys = 0.6, yt = th - 0.026 - tr;
  for (const z of zf) {
    tube(b, m.silver, [[xa, 0.01, z], [xa + 0.012, yt, z], [xb - 0.012, yt, z], [xb, 0.01, z]], tr, { bend: 0.085, caps: false, step: 0.018, radial: 12 });
    for (const x of [xa, xb]) b.cyl(m.black, x, 0, z, tr + 0.0025, 0.022, { seg: 12 });
    tube(b, m.silver, [[xa + 0.01, ys, z], [xb - 0.01, ys, z]], 0.008, { caps: false, seg: 1 });
  }
  for (const x of [xa + 0.012, xb - 0.012]) tube(b, m.silver, [[x, ys, zf[0]], [x, ys, zf[1]]], 0.009, { caps: false, seg: 1 });
  for (let k = 1; k < 9; k++) { const z = zf[0] + (zf[1] - zf[0]) * k / 9; rbox(b, m.silver, xa + 0.012, ys + 0.002, z - 0.006, xb - 0.012, ys + 0.007, z + 0.006, 0.002, { seg: 1 }); }
  for (const [x, rings] of [[xa + 0.002, 0], [xb - 0.002, 1]]) {
    for (const [y, r] of [[0.095, 0.0075], [0.155, 0.0115]]) tube(b, m.silver, [[x, y, zf[0]], [x, y, zf[1]]], r, { caps: false, seg: 1, radial: 12 });
    if (rings) for (const f of [0.36, 0.64]) { const zc = zf[0] + (zf[1] - zf[0]) * f, p = []; for (let j = 0; j < 16; j++) { const a = j / 16 * Math.PI * 2; p.push([x, 0.125 + Math.sin(a) * 0.018, zc + Math.cos(a) * 0.045]); } tube(b, m.silver, p, 0.003, { smooth: true, closed: true, seg: 30, radial: 6 }); }
  }
  const bz0 = zf[0] + 0.045, bz1 = bz0 + 0.33;
  rbox(b, m.silverBox, xa + 0.05, ys + 0.008, bz0, xb - 0.07, ys + 0.118, bz1, 0.004); rbox(b, m.orange, xa + 0.0485, ys + 0.099, bz0 + 0.003, xa + 0.052, ys + 0.105, bz1 - 0.003, 0.001); rbox(b, m.orange, xa + 0.053, ys + 0.099, bz1 - 0.002, xb - 0.073, ys + 0.105, bz1 + 0.0015, 0.001);
  b.cyl(m.dark, xa + 0.05, ys + 0.06, bz0 + 0.05, 0.013, 0.0016, { rz: 90, seg: 16 }); rbox(b, m.tagWhite, xa + 0.0485, ys + 0.03, bz1 - 0.06, xa + 0.051, ys + 0.055, bz1 - 0.04, 0.001);
}

/* the bin under the table: black, straight-sided and a little wider at its head, a ring to carry it by, its bag turned down
   over the rim in small creases (IMG_4538, IMG_4539) */
function bin(b, m) {
  const [x, z] = BIN, r0 = 0.082, r1 = 0.098, h = 0.265;
  lathe(b, m.black, [[0.001, 0.0], [r0 - 0.006, 0.0], [r0, 0.006], [r1, h], [r1 - 0.004, h], [r0 - 0.005, 0.012], [0.001, 0.012]], x, 0, z, { seg: 40 });
  { const a = 2.35, px = x + Math.cos(a - Math.PI) * -1 * 0, p = []; for (let j = 0; j < 16; j++) { const t = j / 16 * Math.PI * 2; p.push([x + r1 + 0.001 + 0.006 * Math.sin(t), 0.155 + Math.sin(t) * 0.027, z + 0.03 + Math.cos(t) * 0.027]); } tube(b, m.dark, p, 0.0042, { smooth: true, closed: true, seg: 36, radial: 8 }); }
  const wv = waves(91, 7), wv2 = waves(17, 9), wv3 = waves(5, 9);
  cloth(b, m.liner, (s, t) => {
    const a = s * Math.PI * 2, c = Math.cos(a), q = Math.sin(a), f = wv(c * 1.4 + t * 0.5, q * 1.4), f2 = wv2(c * 4.5 + t, q * 4.5 - t), f3 = wv3(c * 9, q * 9 + t * 2);
    if (t < 0.45) { const u = t / 0.45; return [x + c * (r1 - 0.012 - 0.02 * (1 - u) + 0.006 * f * (1 - u) + 0.0025 * f2), 0.08 + u * (h - 0.076), z + q * (r1 - 0.012 - 0.02 * (1 - u) + 0.006 * f * (1 - u) + 0.0025 * f2)]; }   // down inside it
    const u = (t - 0.45) / 0.55, th = Math.min(1, u * 4) * Math.PI, over = Math.max(0, u - 0.25) / 0.75, r = r1 - 0.012 + 0.0085 * (1 - Math.cos(th)) + (0.0035 * f2 + 0.0022 * f3) * Math.min(1, u * 3) + 0.004 * over * (1 + f);
    return [x + c * r, h + 0.004 + 0.0055 * Math.sin(th) - over * (0.055 + 0.012 * f), z + q * r];
  }, 120, 22, { flip: true });
  b.solid(x - r1, 0, z - r1, x + r1, h + 0.01, z + r1);
}

/* ── the chairs, each in its own frame: the seat over the origin, its back towards +z (so it faces −z before it is
   turned) ── */
/* white plastic, no arms: the back a wide band bent round, a broad splat down its middle and a post each side with an
   opening between; the legs flat and tapering, splayed; small holes through the seat (IMG_4526, IMG_4532, IMG_2815) */
function monobloc(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  const Q = m.plastic, sy = 0.425;
  soft(b, Q, -0.2, sy - 0.034, -0.215, 0.2, sy, 0.18, { r: 0.016, sag: 0.01, step: 0.03, ny: 4, fn: (x, y, z) => [x * (1 + 0.05 * Math.max(0, -z / 0.2)), y - Math.max(0, -z - 0.175) * 0.55, z] });
  b.solid(-0.23, 0, -0.24, 0.23, 0.8, 0.24);
  for (let i = -2; i <= 2; i++) for (let j = 0; j < 3; j++) b.cyl(m.dark, i * 0.05, sy - 0.0095 + Math.abs(i) * 0.0008, -0.06 + j * 0.055, 0.0085, 0.0006, { seg: 8, cast: false });
  /* a skirt under the seat's edge, then the legs: each a corner of two flat faces */
  for (const [ax, az, cx, cz] of [[-0.195, -0.2, 0.195, -0.2], [0.195, -0.2, 0.195, 0.17], [0.195, 0.17, -0.195, 0.17], [-0.195, 0.17, -0.195, -0.2]]) { const n = [(cz - az), -(cx - ax)], L = Math.hypot(...n), d = 0.012; hexa(b, Q, [[ax, sy - 0.02, az], [cx, sy - 0.02, cz], [cx - n[0] / L * d, sy - 0.02, cz - n[1] / L * d], [ax - n[0] / L * d, sy - 0.02, az - n[1] / L * d]], [[ax, sy - 0.062, az], [cx, sy - 0.062, cz], [cx - n[0] / L * d, sy - 0.062, cz - n[1] / L * d], [ax - n[0] / L * d, sy - 0.062, az - n[1] / L * d]]); }
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const tx = sx * 0.198, tz = sz < 0 ? -0.203 : 0.173, fx = sx * 0.222, fz = sz < 0 ? -0.232 : 0.23, wt = 0.085, wb = 0.034, d = 0.012, flip = sx * sz > 0;
    const ord = q => (flip ? q : [q[1], q[0], q[3], q[2]]);
    hexa(b, Q, ord([[tx, sy - 0.03, tz], [tx - sx * wt, sy - 0.03, tz], [tx - sx * wt, sy - 0.03, tz - sz * d], [tx, sy - 0.03, tz - sz * d]]), ord([[fx, 0, fz], [fx - sx * wb, 0, fz], [fx - sx * wb, 0, fz - sz * d], [fx, 0, fz - sz * d]]));
    hexa(b, Q, ord([[tx - sx * d, sy - 0.03, tz], [tx - sx * d, sy - 0.03, tz - sz * wt], [tx, sy - 0.03, tz - sz * wt], [tx, sy - 0.03, tz]]), ord([[fx - sx * d, 0, fz], [fx - sx * d, 0, fz - sz * wb], [fx, 0, fz - sz * wb], [fx, 0, fz]]));
  }
  /* the back on a curve; its outline: s across (−1…1), y up */
  const bow = (s, y) => { const k = (y - sy) / (0.8 - sy); return [s * (0.196 - 0.012 * k), y, 0.172 + 0.07 * k - 0.05 * s * s * (0.35 + 0.65 * k)]; }, crown = s => 0.8 - 0.045 * Math.pow(Math.abs(s), 3.2);
  shell(b, Q, (u, t) => { const s = u * 2 - 1, yb = 0.665 + 0.035 * Math.cos(s * Math.PI * 2) * -0.5 - 0.02 * Math.abs(s); return bow(s, yb + (crown(s) - yb) * t); }, 0.011, 26, 6, { rim: 0.12 });
  for (const q of [-1, 1]) shell(b, Q, (u, t) => { const y = sy - 0.02 + (0.7 - sy) * t, w = 0.17 + 0.1 * Math.pow(1 - t, 3) + 0.08 * Math.pow(t, 4); return bow(q * (1 - w * u), y); }, 0.011, 5, 12, { rim: 0.15 });
  shell(b, Q, (u, t) => { const y = sy - 0.02 + (0.7 - sy) * t, w = 0.24 + 0.1 * Math.pow(1 - t, 3) + 0.16 * Math.pow(t, 3); return bow((u * 2 - 1) * w, y); }, 0.011, 7, 12, { rim: 0.12 });
  b.pop();
}

/* black steel, folding: one tube runs from the front feet up past the seat and over the top of the back; short rear legs
   from the crossing down behind; a dished back sheet of vinyl in the tube's bend, a padded seat in a steel rim
   (IMG_4532, IMG_4538, IMG_4539) */
function foldParts(b, m, seat) {
  const F = m.black, w = 0.205, R = 0.0125;
  const zy = y => (y < 0.47 ? -0.205 + (y / 0.47) * 0.32 : 0.115 + (y - 0.47) / 0.3 * 0.085);
  tube(b, F, [[-w, 0.02, zy(0.02)], [-w, 0.47, zy(0.47)], [-w * 0.985, 0.772, zy(0.772)], [w * 0.985, 0.772, zy(0.772)], [w, 0.47, zy(0.47)], [w, 0.02, zy(0.02)]], R, { bend: [0.18, 0.15, 0.15, 0.18], step: 0.016, radial: 12, caps: false });
  for (const s of [-1, 1]) {
    tube(b, F, [[s * (w - 0.024), 0.02, 0.215], [s * (w - 0.024), 0.475, 0.12]], 0.0115, { seg: 2, radial: 10 });
    /* the rubber shoes, in line with the legs, a knob at the foot */
    for (const at of [y => [s * w, y, zy(y)], y => [s * (w - 0.024), y, 0.215 - (y - 0.02) / 0.455 * 0.095]]) tube(b, m.dark, [at(0.013), at(0.022), at(0.046)], 0.0168, { bend: 0.001, seg: 6, radial: 14, taper: t => 1 - 0.14 * Math.min(1, t * 2.5) });
    rbox(b, F, s * (w - 0.013) - 0.004, 0.405, 0.055, s * (w - 0.013) + 0.004, 0.432, 0.125, 0.002, { rx: -28 }); b.cyl(m.black, s * (w + 0.0135), 0.455, 0.106, 0.0065, 0.006, { rz: s * -90, seg: 10 });
  }
  tube(b, F, [[-w, 0.17, zy(0.17)], [w, 0.17, zy(0.17)]], 0.007, { caps: false, seg: 1 }); tube(b, F, [[-w + 0.024, 0.2, 0.182], [w - 0.024, 0.2, 0.182]], 0.007, { caps: false, seg: 1 });
  /* the back: from tube to tube, its top under the bend, hollowed for a back to lean in */
  const back = (off, w2) => (u, t) => { const s = u * 2 - 1, top = 0.77 - 0.1 * Math.pow(Math.max(0, (Math.abs(s) - 0.42) / 0.58), 2.2), bot = 0.632 - 0.052 * s * s, y = bot + (top - bot) * t, dent = (at, wd) => Math.exp(-Math.pow((s - at) / wd, 2)); return [s * w * w2, y, zy(y) + 0.026 * (1 - s * s) + off + (off < 0 ? 0.0024 * dent(0.24 + 0.16 * t * t, 0.06) * (1 - 0.8 * t) - 0.0013 * dent(0.36 + 0.16 * t * t, 0.08) * (1 - 0.7 * t) + 0.0014 * dent(-0.3 - 0.2 * t, 0.07) * t : 0)]; };          // (creased down its middle by many backs)
  shell(b, m.vinylBack, back(-0.004, 0.99), 0.022, 60, 12, { rim: 0.09, uv: [0.4, 0.4] }); shell(b, m.black, back(0.0085, 0.985), 0.004, 20, 8, { rim: 0.03 });   // (the pad before; behind it a plain black plate: IMG_4532)
  return zy;
}
function foldingChair(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  foldParts(b, m);
  /* the seat: a steel rim with round front corners, the pad on it, worn and creased */
  const D = (g, z0, z1, r, rb) => { const p = [], arc = (cx, cz, a0, a1, q) => { for (let k = 0; k <= 7; k++) { const a = a0 + (a1 - a0) * k / 7; p.push([cx + Math.cos(a) * q, cz + Math.sin(a) * q]); } }; arc(-g + r, z0 + r, Math.PI, Math.PI * 1.5, r); arc(g - r, z0 + r, Math.PI * 1.5, Math.PI * 2, r); arc(g - rb, z1 - rb, 0, Math.PI / 2, rb); arc(-g + rb, z1 - rb, Math.PI / 2, Math.PI, rb); return p; };
  slab(b, m.black, D(0.19, -0.23, 0.155, 0.07, 0.035), 0.374, 0.414, { bevel: 0.007, bseg: 3 });
  const pw = waves(63, 7);
  soft(b, m.vinylSeat, -0.182, 0.4, -0.224, 0.182, 0.432, 0.149, { r: 0.012, crown: 0.006, step: 0.02, ny: 4, uv: [0.4, 0.4], uvOff: [0.5, 0.5], fn: (x, y, z) => { const q = Math.max(0, Math.hypot(Math.max(0, Math.abs(x) - 0.115), Math.max(0, -z - 0.12)) - 0.065), l = Math.hypot(Math.max(0, Math.abs(x) - 0.115), Math.max(0, -z - 0.12)) || 1; return [x - Math.sign(x) * q * Math.max(0, Math.abs(x) - 0.115) / l, y + (y > 0 ? 0.0022 * pw(x * 9, z * 9) : 0), z + q * Math.max(0, -z - 0.12) / l]; } });
  b.solid(-0.2, 0, -0.21, 0.2, 0.77, 0.22);
  b.pop();
}

/* the second folding chair, folded flat and stood in the gap between the bed and the wardrobe, on its feet, leaning against the wardrobe's side: one leg, a
   strip of its back and of its seat look out past the wardrobe (IMG_4527, IMG_4539, which give the same heights: its bend at 0.95 m, the pad's foot at
   0.72, the seat's round front just under it, turned up, the seat's hinge at 0.31, the two rails at 0.21 and 0.17) */
function foldedChair(b, m) {
  const xc = 0.392, zf = 2.2, lean = 0.078, w = 0.205, F = m.black, at = (u, y, d = 0) => [xc + u, y, zf + lean * y + d];
  tube(b, F, [at(-w, 0.02), at(-w, 0.95), at(w, 0.95), at(w, 0.02)], 0.0125, { bend: 0.15, step: 0.018, radial: 12, caps: false });
  for (const s of [-1, 1]) { tube(b, F, [at(s * (w - 0.026), 0.04, -0.02), at(s * (w - 0.026), 0.5, -0.02)], 0.0115, { seg: 1, radial: 10 }); for (const [u, d] of [[w, 0], [w - 0.026, -0.02]]) b.cyl(m.dark, ...at(s * u, 0, d), 0.0165, 0.032, { seg: 14, r2: 0.0145 }); b.cyl(m.black, ...at(s * (w + 0.007), 0.47, 0.002), 0.0065, 0.006, { rz: s * -90, seg: 10 }); }
  tube(b, F, [at(-w, 0.212), at(w, 0.212)], 0.007, { caps: false, seg: 1 }); tube(b, F, [at(-w + 0.026, 0.172, -0.02), at(w - 0.026, 0.172, -0.02)], 0.007, { caps: false, seg: 1 });
  /* its back: a sheet of vinyl in the bend, hollowed; the seat: a steel rim round at its front, now its head, the pad on it */
  shell(b, m.vinyl, (u, t) => { const s = u * 2 - 1, top = 0.945 - 0.1 * Math.pow(Math.max(0, (Math.abs(s) - 0.42) / 0.58), 2.2), bot = 0.745 - 0.024 * s * s, y = bot + (top - bot) * t, q = at(s * w * 0.985, y); q[2] -= 0.02 * (1 - s * s); return q; }, 0.018, 20, 10, { rim: 0.09, uv: [0.4, 0.4] });
  const seat = (g, y0, y1, r, rb) => { const p = [], arc = (cx, cy, a0, q) => { for (let k = 0; k <= 7; k++) { const a = a0 + Math.PI / 2 * k / 7; p.push([xc + cx + Math.cos(a) * q, cy + Math.sin(a) * q]); } }; arc(g - r, y1 - r, 0, r); arc(-g + r, y1 - r, Math.PI / 2, r); arc(-g + rb, y0 + rb, Math.PI, rb); arc(g - rb, y0 + rb, Math.PI * 1.5, rb); return p; };
  plate(b, m.black, seat(0.185, 0.305, 0.722, 0.085, 0.03), 'z', zf - 0.006, zf + 0.014, { bevel: 0.005, lean }); plate(b, m.vinyl, seat(0.176, 0.314, 0.713, 0.08, 0.026), 'z', zf + 0.012, zf + 0.036, { bevel: 0.009, lean, uv: [0.4, 0.4] });
}

/* the black chair with silver legs: a thin moulded seat turned down at the front, the rear legs running up into the
   back, whose sheet has a slot each side where the tubes show (IMG_4526, IMG_4539) */
function blackChair(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  const S = m.silver, w = 0.188;
  for (const s of [-1, 1]) {
    tube(b, S, [[s * w, 0.012, -0.2], [s * w, 0.408, -0.185]], 0.0115, { caps: false, seg: 1, radial: 12 });
    tube(b, S, [[s * w, 0.012, 0.215], [s * w, 0.41, 0.18], [s * w * 0.99, 0.752, 0.23]], 0.0115, { bend: 0.16, radial: 12, step: 0.02 });
    tube(b, S, [[s * w, 0.402, -0.186], [s * w, 0.402, 0.178]], 0.0085, { caps: false, seg: 1 });
    for (const z of [-0.2, 0.215]) b.cyl(m.dark, s * w, 0, z, 0.013, 0.014, { seg: 12 });
  }
  for (const z of [-0.16, 0.14]) tube(b, S, [[-w, 0.402, z], [w, 0.402, z]], 0.0075, { caps: false, seg: 1 });
  shell(b, m.blackPlastic, (u, t) => { const s = u * 2 - 1, f = t < 0.16 ? Math.pow((0.16 - t) / 0.16, 1.7) : 0, z = -0.222 + t * 0.415; return [s * 0.205, 0.43 - 0.045 * f - 0.008 * (1 - s * s) * Math.sin(Math.PI * Math.min(1, t * 1.1)) + 0.006 * Math.pow(t, 6) - 0.006 * Math.pow(Math.abs(s), 8), z + 0.012 * f]; }, 0.009, 18, 22, { rim: 0.035 });
  b.solid(-0.21, 0, -0.23, 0.21, 0.77, 0.25);
  /* the back in one sheet bent round from tube to tube, a slot let in from each side with the tube bare in it */
  const back = (s, y) => [s * 0.202, y, 0.2 + (y - 0.41) * 0.145 + 0.02 * (1 - s * s) - 0.012], piece = (s0, s1, y0, y1, nu, th = 0.008) => shell(b, m.blackPlastic, (u, t) => back(s0 + (s1 - s0) * u, y0 + (y1 - y0) * t), th, nu, 4, { rim: 0.05, even: true });
  piece(-1, 1, 0.7, 0.772, 18); piece(-1, 1, 0.592, 0.668, 18); piece(-0.6, 0.6, 0.666, 0.702, 10);
  for (const s of [-1, 1]) for (const [y0, y1] of [[0.701, 0.771], [0.593, 0.667]]) tube(b, m.blackPlastic, [[s * w * 0.992, y0, 0.18 + (y0 - 0.41) * 0.145], [s * w * 0.99, y1, 0.18 + (y1 - 0.41) * 0.145]], 0.0145, { caps: false, seg: 1, radial: 12 });
  b.pop();
}
