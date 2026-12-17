/* The kitchenette at the end of the room, as IMG_4523 shows it (19/11/2020, from the window end): white cupboards under
   a black top in an L — back along the left wall from the corner, the corner cupboard with its two doors on the slant
   and the sink sunk in the top over it, one cupboard of a drawer and a door along the end wall — the little dark grey
   fridge of two doors after it, the microwave in an open shelf over the fridge; white wall cupboards over both runs,
   the slim black hood over the cooker; a black table leaf hanging down from the counter's end by the wardrobe; bar
   handles of steel. On the counters what he had there: the blue dish rack with its plates and bowls, the knife block
   and a green board, the black kettle and the white rice cooker, the cooker's black glass; and his lunch from outside
   by the sink one noon — a foam box of rice, egg and meat in its plastic bag, a cup of soup, the blue bottle of
   dish soap, a sponge, a small white bowl (IMG_4549, 23/11). Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, soft, tube, lathe, slab, card } from './shapes.js';
import { M } from '../../engine/tex.js';
import { PRINTS } from './tech.js';

const { DK, KITCHEN: K } = P;

/** a point of a frame turned ry degrees (as the builder turns) about (x, z), at (lx, lz) in it */
const turn = (x, z, ry, lx, lz) => { const a = -ry * Math.PI / 180, c = Math.cos(a), s = Math.sin(a); return [x + c * lx + s * lz, z - s * lx + c * lz]; };

export function buildKitchen(b, prints) {
  const m = {
    white: M.plain('#f1f0eb', 0.42), seam: M.plain('#c9c7c0', 0.6), counter: M.plain('#151515', 0.24), edge: M.plain('#d9d7d1', 0.4), plinth: M.plain('#dcd9d1', 0.6),
    steel: M.plain('#d6d8d9', 0.3, 0.85), sink: M.plain('#9ea3a6', 0.3, 0.7), sinkWall: M.plain('#6f7478', 0.35, 0.6), sinkDark: M.plain('#4a4e51', 0.4, 0.5), dark: M.plain('#2a2c2d', 0.3, 0.6),
    fridge: M.plain('#56595d', 0.34, 0.5), fridgeDark: M.plain('#2a2b2d', 0.4, 0.4), hood: M.plain('#1f2022', 0.4, 0.4), leaf: M.plain('#18181a', 0.42),
    rack: M.plain('#2d7cc6', 0.45), plate: M.plain('#f3f3f0', 0.28), bowlBlue: M.plain('#9fc7df', 0.3), green: M.plain('#86bd3f', 0.45), block: M.wood('#b98a55', 0.5, 3),
    knife: M.plain('#151515', 0.4), kettle: M.plain('#1b1b1d', 0.25, 0.2), rice: M.plain('#efeee9', 0.32), grey: M.plain('#8e8f8c', 0.4), glass: M.plain('#0c0c0d', 0.08),
    cord: M.plain('#151515', 0.6), foam: M.plain('#f4f3ee', 0.85), rice2: M.plain('#f2efe6', 0.9), egg: M.plain('#f6f0dc', 0.6), yolk: M.plain('#f2b632', 0.5), meat: M.plain('#5a2a17', 0.7),
    cup: M.plain('#f1efe9', 0.7), soup: M.plain('#c4612d', 0.4), soap: M.plain('#2753b8', 0.2), soapCap: M.plain('#e9e9e6', 0.4), sponge: M.plain('#e2d33a', 0.9), spongeGreen: M.plain('#3f8f3a', 0.9),
    clearBag: (() => { const c = new THREE.MeshStandardMaterial({ color: '#f2f4f6', roughness: 0.25, transparent: true, opacity: 0.45, depthWrite: false, side: THREE.DoubleSide }); c.userData.noCast = true; c.userData.order = 2; return c; })(),
  };
  const top = K.top, ct = 0.03, d = K.depth, rx = K.retX, cz = DK - K.corner, cx = K.corner, rz = K.ret;
  /** an upright prism over a footprint of (x, z) points, from y0 to y1 */
  const prism = (mat, pts, y0, y1, o = {}) => {
    const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x, z))), { depth: y1 - y0, bevelEnabled: false });
    g.rotateX(Math.PI / 2); g.translate(0, y1, 0); b.geo(mat, g, o);
  };
  /** a bar handle: a steel bar on two short legs out from a door, from a to b (points on the door), standing off by
   *  `out` (a vector) */
  const bar = (a, c, out = [0, 0, 0.03]) => {
    const A = [a[0] + out[0], a[1] + out[1], a[2] + out[2]], C = [c[0] + out[0], c[1] + out[1], c[2] + out[2]];
    tube(b, m.steel, [a, A, C, c], 0.0055, { bend: 0.008, radial: 8, step: 0.02 });
  };
  /* the carcasses: back along the left wall, the corner, the end wall's run; their plinths set back */
  b.box(m.white, 0, 0.1, rz, rx - 0.03, top - ct, cz);
  prism(m.white, [[0, cz], [rx - 0.03, cz], [cx, DK - d + 0.02], [cx, DK], [0, DK]], 0.1, top - ct);
  b.box(m.white, cx, 0.1, DK - d + 0.02, K.run, top - ct, DK);
  b.solid(0, 0, rz, rx, top, DK); b.solid(0, 0, DK - d, K.run, top, DK);
  b.box(m.plinth, 0, 0, rz + 0.02, rx - 0.08, 0.1, cz, { cast: false }); b.box(m.plinth, cx - 0.02, 0, DK - d + 0.07, K.run - 0.02, 0.1, DK, { cast: false });
  prism(m.plinth, [[0, cz], [rx - 0.08, cz], [cx - 0.02, DK - d + 0.07], [cx - 0.02, DK], [0, DK]], 0, 0.1, { cast: false });
  /* the doors, edges rounded, a hair apart: on the return a door, then the cupboard behind the hanging leaf; the
     corner's two doors on the slant; along the end wall a drawer over a door */
  const dt = 0.019, fx = rx - 0.03;
  rbox(b, m.white, fx, 0.105, K.leaf[1] + 0.004, fx + dt, top - ct - 0.006, cz - 0.004, 0.003);
  rbox(b, m.white, fx, 0.105, rz + 0.004, fx + dt, top - ct - 0.006, K.leaf[1] - 0.004, 0.003);
  bar([fx + dt, 0.5, K.leaf[1] + 0.06], [fx + dt, 0.72, K.leaf[1] + 0.06], [0.03, 0, 0]);
  const slant = Math.atan2(DK - d - cz, cx - rx) * 180 / Math.PI, sl = Math.hypot(cx - rx, DK - d - cz), scx = (rx + cx) / 2, scz = (cz + DK - d) / 2;
  const ux = Math.cos(slant * Math.PI / 180), uz = Math.sin(slant * Math.PI / 180), ox = uz, oz = -ux;    // along the slant; out of it
  b.push(scx + ox * 0.01, (0.105 + top - ct - 0.006) / 2, scz + oz * 0.01, slant);
  for (const s of [-1, 1]) rbox(b, m.white, s < 0 ? -sl / 2 + 0.003 : 0.002, -(top - ct - 0.111) / 2, -dt / 2, s < 0 ? -0.002 : sl / 2 - 0.003, (top - ct - 0.111) / 2, dt / 2, 0.003);
  b.pop();
  for (const s of [-0.035, 0.035]) bar([scx + ux * s + ox * 0.02, 0.52, scz + uz * s + oz * 0.02], [scx + ux * s + ox * 0.02, 0.72, scz + uz * s + oz * 0.02], [ox * 0.03, 0, oz * 0.03]);
  const fz = DK - d + 0.02;
  rbox(b, m.white, cx + 0.004, top - ct - 0.17, fz - dt, K.run - 0.004, top - ct - 0.006, fz, 0.003);
  rbox(b, m.white, cx + 0.004, 0.105, fz - dt, K.run - 0.004, top - ct - 0.176, fz, 0.003);
  bar([(cx + K.run) / 2 - 0.08, top - ct - 0.09, fz - dt], [(cx + K.run) / 2 + 0.08, top - ct - 0.09, fz - dt], [0, 0, -0.03]);
  bar([K.run - 0.07, 0.42, fz - dt], [K.run - 0.07, 0.62, fz - dt], [0, 0, -0.03]);

  /* the black top in an L, its front on the slant at the corner, its edges eased, a hole for the sink; a pale strip
     along the walls behind it */
  const S = { x: 0.53, z: DK - 0.5, ry: slant, w: 0.42, d: 0.34 };
  const hole = [[-S.w / 2, -S.d / 2], [S.w / 2, -S.d / 2], [S.w / 2, S.d / 2], [-S.w / 2, S.d / 2]].map(([a, c]) => turn(S.x, S.z, S.ry, a, c));
  slab(b, m.counter, [[0, rz], [rx, rz], [rx, cz], [cx, DK - d], [K.run + 0.01, DK - d], [K.run + 0.01, DK], [0, DK]], top - ct, top, { bevel: 0.004, holes: [hole] });
  b.box(m.edge, 0.002, top, rz, 0.014, top + 0.05, DK - 0.012, { cast: false }); b.box(m.edge, 0.002, top, DK - 0.014, K.run + 0.01, top + 0.05, DK - 0.002, { cast: false });
  /* the leaf, down: a black board hanging from the counter's front by the wardrobe, on two steel brackets */
  rbox(b, m.leaf, rx + 0.003, 0.4, K.leaf[0], rx + 0.023, top - ct - 0.006, K.leaf[1], 0.003);
  for (const z of [K.leaf[0] + 0.06, K.leaf[1] - 0.06]) b.box(m.steel, rx - 0.01, top - ct - 0.04, z - 0.02, rx + 0.004, top - ct - 0.005, z + 0.02, { cast: false });

  /* the sink: a steel rim round a deep basin, the drain at its bottom; the swan-neck tap behind it */
  b.push(S.x, top, S.z, S.ry);
  const rw = S.w / 2 + 0.03, rd = S.d / 2 + 0.03, iw = S.w / 2, id = S.d / 2;
  slab(b, m.sink, [[-rw, -rd], [rw, -rd], [rw, rd], [-rw, rd]], 0, 0.004, { holes: [[[-iw, -id], [iw, -id], [iw, id], [-iw, id]]], bevel: 0.0015 });
  const bh = 0.17;
  rbox(b, m.sinkDark, -iw, -bh, -id, iw, -bh + 0.006, id, 0.002);
  for (const [a0, c0, a1, c1] of [[-iw, -id, iw, -id + 0.004], [-iw, id - 0.004, iw, id], [-iw, -id, -iw + 0.004, id], [iw - 0.004, -id, iw, id]]) rbox(b, m.sinkWall, a0, -bh, c0, a1, 0.001, c1, 0.0015);
  b.cyl(m.dark, 0.06, -bh + 0.006, 0.02, 0.035, 0.002, { seg: 18, cast: false });
  b.pop();
  const [tx, tz] = turn(S.x, S.z, S.ry, 0, S.d / 2 + 0.07), [sx, sz] = turn(S.x, S.z, S.ry, 0, 0.03);
  b.cyl(m.steel, tx, top, tz, 0.024, 0.05, { seg: 14 });
  tube(b, m.steel, [[tx, top + 0.04, tz], [tx, top + 0.3, tz], [(tx + sx) / 2, top + 0.37, (tz + sz) / 2], [sx, top + 0.3, sz], [sx, top + 0.24, sz]], 0.011, { smooth: true, seg: 24, radial: 10 });
  const [hx, hz] = turn(S.x, S.z, S.ry, 0.04, S.d / 2 + 0.07);
  tube(b, m.steel, [[tx, top + 0.1, tz], [hx, top + 0.16, hz]], 0.007, { radial: 7 });

  /* the dish rack: a blue tray, its bars, plates on edge in it, bowls, a pan lid (IMG_4523) */
  const R0 = 0.98, R1 = 1.36, Z0 = DK - 0.3, Z1 = DK - 0.04;
  rbox(b, m.rack, R0, top, Z0, R1, top + 0.03, Z1, 0.01);
  for (let k = 0; k <= 8; k++) { const x = R0 + 0.01 + (R1 - R0 - 0.02) * k / 8; tube(b, m.rack, [[x, top + 0.03, Z0 + 0.005], [x, top + 0.14, Z0 + 0.005], [x, top + 0.14, Z1 - 0.005], [x, top + 0.03, Z1 - 0.005]], 0.0035, { bend: 0.01, radial: 5, caps: false }); }
  for (const z of [Z0 + 0.005, Z1 - 0.005]) tube(b, m.rack, [[R0 + 0.01, top + 0.14, z], [R1 - 0.01, top + 0.14, z]], 0.004, { radial: 5 });
  for (let k = 0; k < 5; k++) lathe(b, m.plate, [[0.001, 0], [0.07, 0.002], [0.1, 0.012], [0.102, 0.016], [0.07, 0.006], [0.001, 0.004]], 1.03 + k * 0.042, top + 0.115, DK - 0.17, { seg: 22, rz: 82 });
  lathe(b, m.bowlBlue, [[0.001, 0], [0.04, 0], [0.07, 0.05], [0.074, 0.055], [0.068, 0.054], [0.036, 0.006], [0.001, 0.006]], 1.3, top + 0.06, DK - 0.12, { seg: 20, rz: 25 });
  lathe(b, m.bowlBlue, [[0.001, 0], [0.04, 0], [0.07, 0.05], [0.074, 0.055], [0.068, 0.054], [0.036, 0.006], [0.001, 0.006]], 1.26, top + 0.08, DK - 0.11, { seg: 20, rz: 25 });
  lathe(b, m.steel, [[0.001, 0.02], [0.05, 0.016], [0.11, 0.004], [0.115, 0]], 1.08, top + 0.15, DK - 0.07, { seg: 22, rx: 70 });
  /* the green board on edge against the wall, the knife block with its knives */
  rbox(b, m.green, 1.24, top, DK - 0.065, 1.43, top + 0.27, DK - 0.052, 0.012, { rx: -6 });
  rbox(b, m.block, 1.42, top, DK - 0.18, 1.52, top + 0.2, DK - 0.06, 0.01, { rx: -12 });
  for (let k = 0; k < 4; k++) rbox(b, m.knife, 1.432 + k * 0.022, top + 0.19, DK - 0.165, 1.447 + k * 0.022, top + 0.31, DK - 0.14, 0.004, { rx: -12 });

  /* the black kettle on its stand, the white rice cooker, back along the left wall; the cooker's black glass */
  const kx = 0.22, kz = rz + 0.17;
  lathe(b, m.kettle, [[0.001, 0], [0.085, 0], [0.086, 0.018], [0.001, 0.018]], kx, top, kz, { seg: 24 });
  lathe(b, m.kettle, [[0.001, 0.018], [0.075, 0.018], [0.078, 0.03], [0.07, 0.16], [0.062, 0.2], [0.05, 0.215], [0.001, 0.218]], kx, top, kz, { seg: 24 });
  tube(b, m.kettle, [[kx + 0.065, top + 0.05, kz], [kx + 0.12, top + 0.08, kz], [kx + 0.12, top + 0.18, kz], [kx + 0.055, top + 0.2, kz]], 0.012, { smooth: true, seg: 16 });
  rbox(b, m.kettle, kx - 0.1, top + 0.17, kz - 0.02, kx - 0.06, top + 0.2, kz + 0.02, 0.008, { rz: -20 });
  const ix = 0.27, iz = rz + 0.43;
  lathe(b, m.rice, [[0.001, 0], [0.105, 0], [0.12, 0.02], [0.125, 0.13], [0.12, 0.165], [0.001, 0.168]], ix, top, iz, { seg: 28 });
  lathe(b, m.rice, [[0.001, 0.165], [0.118, 0.165], [0.11, 0.2], [0.07, 0.225], [0.001, 0.23]], ix, top, iz, { seg: 28 });
  rbox(b, m.grey, ix + 0.105, top + 0.05, iz - 0.035, ix + 0.135, top + 0.11, iz + 0.035, 0.008);
  tube(b, m.grey, [[ix - 0.03, top + 0.226, iz], [ix, top + 0.25, iz], [ix + 0.03, top + 0.226, iz]], 0.008, { smooth: true });
  rbox(b, m.glass, 0.07, top, K.cook[0], 0.52, top + 0.01, K.cook[1], 0.006);
  for (const z of [K.cook[0] + 0.1, K.cook[1] - 0.1]) b.cyl(m.grey, 0.28, top + 0.0105, z, 0.09, 0.0005, { seg: 28, open: true, cast: false });
  rbox(b, m.grey, 0.46, top + 0.01, K.cook[0] + 0.12, 0.49, top + 0.0115, K.cook[1] - 0.12, 0.001);

  /* his lunch by the sink (IMG_4549): the foam box open in its clear bag — rice, a fried egg, the meat — a cup of soup,
     the soap, the sponge, a small white bowl */
  const lx = 0.33, lz = rz + 1.02;
  soft(b, m.clearBag, lx - 0.15, top, lz - 0.13, lx + 0.15, top + 0.04, lz + 0.13, { r: 0.02, wobble: 0.015, seed: 61, step: 0.03, ny: 3 });
  rbox(b, m.foam, lx - 0.1, top + 0.005, lz - 0.09, lx + 0.1, top + 0.06, lz + 0.09, 0.012);
  rbox(b, m.foam, lx - 0.1, top + 0.06, lz - 0.115, lx + 0.1, top + 0.064, lz - 0.09, 0.002);
  rbox(b, m.foam, lx - 0.1, top + 0.065, lz - 0.11, lx + 0.1, top + 0.115, lz - 0.098, 0.008);
  soft(b, m.rice2, lx - 0.085, top + 0.04, lz - 0.075, lx + 0.02, top + 0.075, lz + 0.075, { r: 0.015, crown: 0.01, wobble: 0.004, seed: 2, step: 0.02, ny: 3 });
  soft(b, m.meat, lx - 0.0, top + 0.045, lz - 0.08, lx + 0.09, top + 0.07, lz + 0.0, { r: 0.01, wobble: 0.006, seed: 7, step: 0.02, ny: 3 });
  soft(b, m.egg, lx - 0.02, top + 0.06, lz - 0.01, lx + 0.07, top + 0.072, lz + 0.075, { r: 0.006, wobble: 0.004, seed: 5, step: 0.02, ny: 2 });
  b.sphere(m.yolk, lx + 0.02, top + 0.071, lz + 0.035, 0.016, { sy: 0.45, seg: 10 });
  const qx = 0.45, qz = rz + 1.2;
  lathe(b, m.cup, [[0.001, 0], [0.045, 0], [0.058, 0.09], [0.06, 0.094], [0.001, 0.094]], qx, top, qz, { seg: 22 });
  lathe(b, m.soup, [[0.001, 0.088], [0.055, 0.088], [0.001, 0.089]], qx, top, qz, { seg: 22 });
  const [px, pz] = turn(S.x, S.z, S.ry, -0.14, S.d / 2 + 0.06);
  soft(b, m.soap, px - 0.035, top, pz - 0.02, px + 0.035, top + 0.17, pz + 0.02, { r: 0.016, step: 0.02, ny: 6, fn: (x, y, z) => [x * (1 - 0.25 * Math.max(0, y / 0.085 - 0.5)), y, z] });
  b.cyl(m.soapCap, px, top + 0.165, pz, 0.011, 0.025, { seg: 10 });
  const [gx, gz] = turn(S.x, S.z, S.ry, 0.15, S.d / 2 + 0.055);
  rbox(b, m.sponge, gx - 0.05, top + 0.004, gz - 0.035, gx + 0.05, top + 0.03, gz + 0.035, 0.008, { ry: S.ry });
  rbox(b, m.spongeGreen, gx - 0.05, top + 0.03, gz - 0.035, gx + 0.05, top + 0.04, gz + 0.035, 0.004, { ry: S.ry });
  lathe(b, m.plate, [[0.001, 0], [0.035, 0], [0.06, 0.045], [0.063, 0.05], [0.057, 0.05], [0.032, 0.005], [0.001, 0.005]], 0.16, top, rz + 1.27, { seg: 20 });

  /* the wall cupboards: along the end wall, the microwave's open shelf at their right over the fridge; back along the
     left wall to over the leaf; the hood under them over the cooker; long bar handles */
  const [u0, u1] = K.upper, ud = K.upperD, nx0 = K.fridge.x0, nx1 = K.fridge.x1 + 0.01, wz = DK - ud;
  b.box(m.white, 0, u0, wz + 0.02, nx0, u1, DK);
  b.box(m.white, nx0, u0 + 0.3, wz, nx1, u1, DK); b.box(m.white, nx0, u0, wz, nx1, u0 + 0.018, DK); b.box(m.white, nx1 - 0.018, u0, wz, nx1, u0 + 0.3, DK); b.box(m.white, nx0, u0, DK - 0.01, nx1, u0 + 0.3, DK);
  b.box(m.white, 0, u0, K.leftUpper, ud - 0.02, u1, wz);
  const dw = (nx0 - ud) / 4, lw = (wz - K.leftUpper) / 4;
  for (let k = 0; k < 4; k++) rbox(b, m.white, ud + k * dw + 0.002, u0 + 0.004, wz, ud + (k + 1) * dw - 0.002, u1 - 0.004, wz + 0.02, 0.003);
  rbox(b, m.white, 0.004, u0 + 0.004, wz, ud - 0.002, u1 - 0.004, wz + 0.02, 0.003);
  for (let k = 0; k < 4; k++) rbox(b, m.white, ud - 0.02, u0 + 0.004, K.leftUpper + k * lw + 0.002, ud, u1 - 0.004, K.leftUpper + (k + 1) * lw - 0.002, 0.003);
  for (const k of [1, 3]) for (const s of [-0.04, 0.04]) { const x = ud + k * dw + s; bar([x, u0 + 0.04, wz], [x, u0 + 0.24, wz], [0, 0, -0.028]); }
  bar([nx0 + 0.046, u0 + 0.34, wz], [nx0 + 0.046, u0 + 0.5, wz], [0, 0, -0.028]);
  for (const k of [1, 3]) for (const s of [-0.04, 0.04]) { const z = K.leftUpper + k * lw + s; bar([ud, u0 + 0.04, z], [ud, u0 + 0.24, z], [0.028, 0, 0]); }
  rbox(b, m.hood, 0, u0 - 0.07, K.cook[0] - 0.04, 0.5, u0, K.cook[1] + 0.1, 0.006);
  rbox(b, m.dark, 0.36, u0 - 0.076, K.cook[0] - 0.02, 0.5, u0 - 0.064, K.cook[1] + 0.08, 0.003);
  /* the microwave on its shelf (its front a print: the door, its window, the dials), its cord down behind the fridge */
  rbox(b, m.fridgeDark, nx0 + 0.025, u0 + 0.018, wz + 0.02, nx1 - 0.03, u0 + 0.272, DK - 0.02, 0.008);
  card(b, prints, nx1 - nx0 - 0.065, 0.244, (nx0 + nx1) / 2 - 0.002, u0 + 0.145, wz + 0.0185, { ry: 180, atlas: PRINTS.micro });
  b.bar(m.cord, nx1 - 0.08, u0, DK - 0.015, nx1 - 0.06, K.fridge.h + 0.03, DK - 0.012, 0.008, { round: true });
  /* the fridge of two doors: the freezer over the fridge, a grip between, the maker's badge; little feet */
  const F = K.fridge, fz0 = DK - F.d;
  rbox(b, m.fridge, F.x0, 0.03, fz0 + 0.03, F.x1, F.h, DK - 0.01, 0.01, { solid: true });
  rbox(b, m.fridge, F.x0 + 0.004, F.h - 0.27, fz0, F.x1 - 0.004, F.h - 0.004, fz0 + 0.034, 0.008);
  rbox(b, m.fridge, F.x0 + 0.004, 0.036, fz0, F.x1 - 0.004, F.h - 0.288, fz0 + 0.034, 0.008);
  rbox(b, m.fridgeDark, F.x0 + 0.03, F.h - 0.288, fz0 + 0.005, F.x1 - 0.03, F.h - 0.27, fz0 + 0.03, 0.004);
  b.cyl(m.plate, F.x1 - 0.12, F.h - 0.12, fz0, 0.03, 0.002, { rx: -90, seg: 16, cast: false });
  for (const x of [F.x0 + 0.04, F.x1 - 0.04]) b.cyl(m.dark, x, 0, fz0 + 0.07, 0.015, 0.03, { seg: 8 });
}
