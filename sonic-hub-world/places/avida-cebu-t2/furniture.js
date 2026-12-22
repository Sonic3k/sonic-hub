/* The furniture that came with the studio and the little he brought (IMG_4521, IMG_4522, IMG_4526, IMG_4527, IMG_4523
   the first night; IMG_4532, IMG_4537 to IMG_4539, IMG_2815 later): the dark wardrobe with its two doors over two
   drawers and its bowed handles; the small brown shelf by the window and his navy suitcase beside it; the black stand
   in the corner behind the curtain, its shelves open to the left; the low white desk under the television, a wicker
   basket under it; the oval table of dark wood on two bent frames of silver tube, a shelf of slats just under its top with a
   silver box on it, the black bin under it; the white plastic chair without arms, pushed under the table's end; the
   black folding chair at the table and another folded between the bed and the wardrobe; the black chair with silver legs.
   Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, soft, tube, lathe, slab, cloth, card, waves, hexa, shell, plate, perlin, sheet } from './shapes.js';
import { M } from '../../engine/tex.js';
import { PRINTS } from './tech.js';

const { W, LEFT, SHELF, CASE, WARDROBE: WR, DESK, TABLE, STAND } = P, BOARD = 0.0745;          // (BOARD: how high the desk's low board is)

/** now: what stood where in the phase the room is in (phases.js) */
export function buildFurniture(b, m, scene, now) {
  wardrobe(b, m, scene); shelf(b, m); stand(b, m, now.stand); desk(b, m, now); if (now.basket) basket(b, m, now); { const cx = (TABLE.x0 + TABLE.x1) / 2, cz = (TABLE.z0 + TABLE.z1) / 2, [dx, dz, a = 0] = now.tableOff; b.push(cx + dx, 0, cz + dz, a); b.push(-cx, 0, -cz, 0); table(b, m); b.pop(); b.pop(); } bin(b, m, now.bin, now.table === 'late');
  { const { x, z, h } = now.case; b.push(x, 0, z, h); b.push(-(CASE.x0 + CASE.x1) / 2, 0, -(CASE.z0 + CASE.z1) / 2); suitcase(b, m); b.pop(); b.pop(); }
  monobloc(b, m, now.mono); foldingChair(b, m, now.fold); foldedChair(b, m); blackChair(b, m, now.chair);
}

/* the wardrobe by the left wall: two doors over two drawers, its sides down to the floor, between them a plinth set back; a rounded cornice on top; two handles side by
   side at the split, bows standing out from the doors, another across each drawer. The door on the kitchenette's side hangs a little proud at its upper corner: seen from the window the
   split is a black wedge (IMG_4523), from the other side there is none (IMG_4527). Its wood is its own: world/avida-cebu-t2/wardrobe.webp, out of the pictures (data/wood) */
export const WOOD = { front: 0.784, side: 0.433, h: 1.785 };                              // what the picture shows: the front from the kitchenette's side to the bed's, the kitchenette's side from the back; metres
function wardrobe(b, m, scene) {
  const { x0, x1, z0, z1, h, drawers: [d0, d1, d2] } = WR, zm = (z0 + z1) / 2, t = 0.018, fx = x1 - t, A = WOOD.front + WOOD.side;
  const paint = (x, y, z, k) => [(k === 0 ? Math.min(WOOD.front, Math.max(0, z1 - z)) : k === 2 ? WOOD.front + 0.001 + Math.min(WOOD.side - 0.002, Math.max(0, x - x0)) : 0.02 + Math.max(0, x - x0)) / A, Math.max(0.002, y) / WOOD.h], own = { paint }, along = { uv: [1, 1], grain: 'z' };
  /* the box: its two sides to the floor, between them the plinth, a finger's breadth farther back than the sides are */
  rbox(b, m.wardrobe, x0, d0 + 0.002, z0 + 0.016, fx - 0.001, h, z1 - 0.016, 0.001, own); for (const [a, c] of [[z0, z0 + 0.0175], [z1 - 0.0175, z1]]) rbox(b, m.wardrobe, x0, 0, a, fx + 0.0002, h, c, 0.0004, own);
  rbox(b, m.wardrobe, x0 + 0.02, 0, z0 + 0.0175, x1 - 0.029, d0 + 0.004, z1 - 0.0175, 0.001, own); b.solid(LEFT, 0, z0, x1, h, z1);
  rbox(b, m.walnut, x0 - 0.004, h, z0 - 0.021, x1 + 0.023, h + 0.034, z1 + 0.019, 0.0165, { ...along, seg: 4 });
  for (const [za, zb, ya] of [[z0 + 0.001, zm - 0.001, d2 + 0.0022], [zm + 0.001, z1 - 0.001, d2 + 0.0008]]) rbox(b, m.wardrobe, fx, ya, za, x1, h - 0.004, zb, 0.0015, own);
  for (const [ya, yb, y] of [[d0, d1 - 0.0008, 0.247], [d1 + 0.0008, d2 - 0.0008, 0.483]]) {
    rbox(b, m.wardrobe, fx, ya, z0 + 0.001, x1, yb, z1 - 0.001, 0.0015, own);
    const zc = zm + 0.052;                                                               // a bow standing out from the drawer
    tube(b, m.chrome, Array.from({ length: 9 }, (_, k) => { const t = k / 8 * 2 - 1; return [x1 - 0.002 + 0.03 * Math.pow(1 - t * t, 0.8), y - 0.004 * (1 - t * t), zc + 0.056 * t]; }), 0.0052, { smooth: true, seg: 22, radial: 9 });
  }
  for (const s of [-1, 1]) tube(b, m.chrome, Array.from({ length: 11 }, (_, k) => { const t = k / 10 * 2 - 1; return [x1 - 0.002 + 0.032 * Math.pow(1 - t * t, 0.8), 1.413 + 0.056 * t, zm + s * 0.024 + s * 0.004 * (1 - t * t)]; }), 0.0056, { smooth: true, seg: 26, radial: 9 });
  b.cyl(m.brass, x0 + 0.011, 1.186, z1, 0.0055, 0.0016, { rx: 90, seg: 12, cast: false });          // (the cap of a screw at the back of its side: IMG_4527)
  /* the door that stands proud: over its flat front a skin that bends out towards the split, more the higher (its light is the flat front's: lit.js, `near`), and its edge, in the dark */
  const NZ = 10, NY = 16, P = [], N = [], U = [], I = [], ya = d2 + 0.0008, yb = h - 0.004, wide = 0.26, out = (s, y) => 0.0008 + (0.001 + 0.0125 * Math.pow(Math.max(0, y - ya) / (yb - ya), 1.15)) * s * s;
  for (let j = 0; j <= NY; j++) for (let i = 0; i <= NZ; i++) { const s = i / NZ, y = ya + (yb - ya) * j / NY, z = zm + 0.001 + wide * (1 - s), e = 1e-3, dz = (out(Math.min(1, s + e), y) - out(Math.max(0, s - e), y)) / ((Math.min(1, s + e) - Math.max(0, s - e)) * -wide), dy = (out(s, y + e) - out(s, y - e)) / (2 * e), L = Math.hypot(1, dy, dz); P.push(x1 + (i ? out(s, y) : 0.0002), y, z); N.push(1 / L, -dy / L, -dz / L); U.push(...paint(x1, y, z, 0)); if (i < NZ && j < NY) { const a = j * (NZ + 1) + i, c = a + NZ + 1; I.push(a, a + 1, c, a + 1, c + 1, c); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I); const o = new THREE.Mesh(g, m.wardrobe); o.name = 'door ajar'; o.userData.near = 0.016; o.receiveShadow = true; scene.add(o);
  const top = x1 + out(1, yb), low = x1 + out(1, ya); hexa(b, m.shadeEdge, [[x1 - 0.001, yb, zm + 0.0016], [top - 0.0004, yb, zm + 0.0016], [top - 0.0004, yb, zm + 0.0009], [x1 - 0.001, yb, zm + 0.0009]], [[x1 - 0.001, ya, zm + 0.0016], [low - 0.0004, ya, zm + 0.0016], [low - 0.0004, ya, zm + 0.0009], [x1 - 0.001, ya, zm + 0.0009]]);
}

/* the small shelf of orange-brown board, two openings, stood askew in the corner so that it faces the bed's foot
   (IMG_4537, IMG_4538) */
function shelf(b, m) {
  const S = SHELF, t = 0.015, w = S.w / 2, d = S.d / 2, o = { uv: [1, 0.5], grain: 'y' }, oh = { uv: [1, 0.5], grain: 'x' };
  b.push(S.x, 0, S.z, S.turn);
  for (const s of [-1, 1]) rbox(b, m.honey, s * w, 0, -d, s * (w - t), S.h - t, d, 0.0015, o);
  rbox(b, m.honey, -w - 0.002, S.h - t, -d, w + 0.002, S.h, d + 0.002, 0.0015, oh);
  for (const y of [0.05, S.mid]) rbox(b, m.honey, -w + t, y, -d + 0.005, w - t, y + t, d - 0.002, 0.0015, oh);
  rbox(b, m.honey, -w + t, 0, d - 0.022, w - t, 0.05, d - 0.008, 0.0015, oh);
  b.box(m.honeyBack, -w + t, 0.04, -d, w - t, S.h - t, -d + 0.004);
  b.solid(-w, 0, -d, w, S.h, d);
  b.pop();
}

/* his suitcase on its wheels, its front as IMG_4537 and IMG_4538 have it: navy cloth over a frame, one pouch over the front with round upper corners and a piped edge,
   a flap over the upper part of it that hangs over a deep fold, a small plate of metal low on the right; its top as it was right before him the evening he came (IMG_4521, IMG_4522 and
   IMG_4526 at once): a panel between two seams, on it the grip, broad where it is sewn down and narrow in the hand, the airline's paper wound round it, its end with the bar code standing
   out to the front; behind it the lid over the pull handle, a zip round it; a small red label, a white one by the front edge; ribs of the zips by which it can be let out; a crimson
   ribbon at the far corner, a crimson strap down its right side. (Its own frame is CASE's, as it stood by the window) */
function suitcase(b, m) {
  const C = CASE, cx = (C.x0 + C.x1) / 2, y0 = 0.06, zf = C.z1, o = { uv: [0.04, 0.04] };
  soft(b, m.navy, C.x0, y0, C.z0, C.x1, C.h, zf, { ...o, r: 0.042, bulge: 0.01, crown: 0.01, step: 0.03, wobble: 0.002, seed: 4 });
  b.solid(C.x0, 0, C.z0, C.x1, C.h, C.z1);
  /* its two narrow sides: black cloth in a frame of piping, their upper corners round (IMG_4522, IMG_4526) */
  for (const s of [-1, 1]) {
    const x = s < 0 ? C.x0 : C.x1, ya = 0.1, yb = C.h - 0.026, za = C.z0 + 0.012, zb = zf - 0.012, hy = (yb - ya) / 2, hz = (zb - za) / 2, R = 0.062;
    soft(b, m.caseBlack, Math.min(x - s * 0.02, x + s * 0.0095), ya, za, Math.max(x - s * 0.02, x + s * 0.0095), yb, zb, { r: 0.009, step: 0.026, ny: 22, wobble: 0.0018, seed: 16 + s, uv: [0.04, 0.04], fn: (u, y, z) => { const dy = Math.abs(y) - (hy - R), dz = Math.abs(z) - (hz - R); if (dy > 0 && dz > 0) { const l = Math.hypot(dy, dz), k = Math.max(dy, dz) / l; y = Math.sign(y) * (hy - R + dy * k); z = Math.sign(z) * (hz - R + dz * k); } return [u, y, z]; } });
    const p = []; for (const [cy, cz, a0] of [[yb - R, zb - R, 0], [yb - R, za + R, 90], [ya + R, za + R, 180], [ya + R, zb - R, 270]]) for (let k = 0; k <= 6; k++) { const a = (a0 + k * 15) * Math.PI / 180; p.push([x + s * 0.0085, cy + Math.sin(a) * (R + 0.0012), cz + Math.cos(a) * (R + 0.0012)]); } tube(b, m.navyPipe, p, 0.0036, { smooth: true, closed: true, seg: 150, radial: 7 });
  }
  /* the pouch: its upper corners round, the flap, the fold under it pulled in at its right end, the lower part, a seam across it */
  const xa = C.x0 + 0.016, xb = C.x1 - 0.018, R = 0.05, hx = (xb - xa) / 2, head = (hh, sag = 0) => (x, y, z) => { const dx = Math.abs(x) - (hx - R), dy = y - (hh - R); if (dx > 0 && dy > 0) { const L = Math.hypot(dx, dy), k = Math.max(dx, dy) / L; x = Math.sign(x) * (hx - R + dx * k); y = hh - R + dy * k; } if (sag && z > 0) z += sag * Math.sin(x * 23 + 1) * Math.cos(y * 40); return [x, y, z]; };
  soft(b, m.navy, xa, 0.725, zf - 0.05, xb, 0.8, zf + 0.03, { ...o, r: 0.022, bulge: 0.01, step: 0.022, ny: 8, wobble: 0.002, seed: 9, fn: head(0.0375, 0.0025) });
  soft(b, m.navy, xa, 0.12, zf - 0.05, xb, 0.722, zf + 0.018, { ...o, r: 0.016, bulge: 0.006, step: 0.03, ny: 14, wobble: 0.0035, seed: 12, fn: (x, y, z) => (z > 0 ? [x, y, z + 0.005 * Math.sin(x * 11 - y * 7) * Math.max(0, 1 - (y / 0.3) ** 4)] : [x, y, z]) });
  const edge = (d, z, r, mat) => { const p = [[xa - d, 0.14, z], [xa - d, 0.8 - R, z]]; for (let k = 1; k <= 6; k++) { const a = Math.PI * (1 - k / 12); p.push([xa + R + Math.cos(a) * (R + d), 0.8 - R + Math.sin(a) * (R + d), z]); } for (let k = 6; k <= 11; k++) { const a = Math.PI * (1 - k / 12); p.push([xb - R + Math.cos(a) * (R + d), 0.8 - R + Math.sin(a) * (R + d), z]); } p.push([xb + d, 0.8 - R, z], [xb + d, 0.14, z]); tube(b, mat, p, r, { smooth: true, caps: false, radial: 6, seg: 120 }); };
  edge(0.002, zf + 0.012, 0.0032, m.navyPipe); edge(0.013, zf - 0.004, 0.0028, m.navyPipe);
  tube(b, m.zip, [[xa + 0.004, 0.7225, zf + 0.0135], [cx, 0.7205, zf + 0.0185], [xb - 0.02, 0.7225, zf + 0.0165], [xb - 0.006, 0.728, zf + 0.012]], 0.0042, { smooth: true, caps: false, radial: 6 });
  tube(b, m.zip, [[xa + 0.004, 0.566, zf + 0.019], [cx, 0.562, zf + 0.022], [xb - 0.09, 0.565, zf + 0.022], [xb - 0.005, 0.578, zf + 0.018]], 0.0012, { smooth: true, caps: false, radial: 5 });
  rbox(b, m.steelDull, 1.11, 0.64, zf + 0.018, 1.16, 0.65, zf + 0.0245, 0.0025, { seg: 2 });
  /* the piping round its back, the grip on two lugs, the pull handle's end in its cup, the wheels */
  const zm = (C.z0 + zf) / 2 + 0.012, T = C.h + 0.008; { const p = [[C.x1, 0.1, C.z0 + 0.05], [C.x1, C.h - 0.03, C.z0 + 0.05], [C.x1 - 0.03, C.h + 0.001, C.z0 + 0.05], [C.x0 + 0.03, C.h + 0.001, C.z0 + 0.05], [C.x0, C.h - 0.03, C.z0 + 0.05], [C.x0, 0.1, C.z0 + 0.05]]; tube(b, m.navyPipe, p, 0.0032, { bend: 0.03, caps: false, radial: 6, step: 0.025 }); }
  { const x0 = 0.918, x1 = 1.112, zg = 0.166, wide = u => 0.0185 + 0.066 * Math.pow(Math.abs(u * 2 - 1), 3.2), high = u => T - 0.0035 + 0.036 * Math.pow(Math.max(0, 1 - Math.pow(Math.abs(u * 2 - 1), 2.4)), 0.8), on = (u, v) => [x0 + (x1 - x0) * u, high(u) + 0.002 * (1 - (v * 2 - 1) ** 2), zg + (v - 0.5) * wide(u)];
    shell(b, m.navy, (s, t) => on(s, t), 0.0055, 34, 8, { rim: 0.05, uv: [0.04, 0.04] }); for (const v of [0, 1]) tube(b, m.navyPipe, Array.from({ length: 25 }, (_, k) => { const p = on(k / 24, v); p[1] += 0.0006; return p; }), 0.0026, { smooth: true, caps: false, radial: 6 });
    for (const z of [0.122, 0.21]) tube(b, m.navyPipe, [[0.86, T - 0.0066, z], [0.93, T - 0.0036, z], [1.03, T - 0.0024, z], [1.13, T - 0.0036, z], [1.185, T - 0.006, z]], 0.0021, { smooth: true, caps: false, radial: 6 });
    /* the lid over the pull handle, a little proud, its zip in a long U and the zip's tab */
    soft(b, m.navy, 0.845, C.h - 0.012, 0.0585, 1.1, C.h + 0.0085, 0.0985, { r: 0.0085, step: 0.02, ny: 3, uv: [0.04, 0.04], fn: (x, y, z) => [x, y - 0.011 * Math.max(0, -z / 0.02) ** 2.5, z] });
    tube(b, m.zip, [[0.828, T - 0.0165, 0.058], [0.86, T - 0.0085, 0.074], [0.9, T - 0.0025, 0.0925], [0.956, T - 0.001, 0.101], [1.03, T - 0.0008, 0.102], [1.078, T - 0.001, 0.1], [1.102, T - 0.002, 0.091], [1.108, T - 0.005, 0.076], [1.1, T - 0.0105, 0.0635], [1.05, T - 0.015, 0.057], [0.95, T - 0.016, 0.056], [0.86, T - 0.0165, 0.0565]], 0.0034, { smooth: true, seg: 70, radial: 7 });
    rbox(b, m.steelDull, 1.074, T + 0.0005, 0.1, 1.098, T + 0.004, 0.1075, 0.0015, { ry: 24 });
    /* the zips along the front edge by which it can be let out */
    for (const [z, y, r] of [[0.2765, T - 0.0062, 0.0036], [0.2875, T - 0.0104, 0.0041], [0.2985, T - 0.0172, 0.0044]]) tube(b, m.zip, [[C.x0 - 0.0005, 0.14, z], [C.x0 - 0.0005, 0.5, z], [C.x0 - 0.0005, C.h - 0.055, z], [C.x0 + 0.0125, C.h - 0.012, z], [C.x0 + 0.05, y - 0.001, z], [C.x0 + 0.1, y, z], [C.x1 - 0.1, y, z], [C.x1 - 0.05, y - 0.001, z], [C.x1 - 0.0125, C.h - 0.012, z], [C.x1 + 0.0005, C.h - 0.055, z], [C.x1 + 0.0005, 0.5, z], [C.x1 + 0.0005, 0.14, z]], r, { smooth: true, caps: false, radial: 6, seg: 130 });
    /* (under the grip the cloth is let in, dark: a hole on either side of it) */
    for (const s of [-1, 1]) cloth(b, m.caseBlack, (u, t) => { const a = u * Math.PI, w = 0.0085 + 0.026 * Math.sin(a) ** 0.7; return [0.94 + 0.15 * u, T - 0.0016 + 0.0004 * t, 0.166 + s * (0.0125 + t * w)]; }, 18, 3, { flip: s > 0, cast: false }); }
  for (const x of [C.x0 + 0.06, C.x1 - 0.06]) for (const z of [C.z0 + 0.05, zf - 0.05]) { rbox(b, m.black, x - 0.024, 0.04, z - 0.024, x + 0.024, y0 + 0.012, z + 0.024, 0.008); b.cyl(m.black, x - 0.011, 0.021, z, 0.021, 0.022, { rz: -90, seg: 14 }); }
  /* the label; the airline's paper: a loop close round the grip, its two ends stuck together standing up behind it */
  rbox(b, m.tagWhite, 0.904, T - 0.0035, 0.2285, 0.965, T + 0.0005, 0.2605, 0.001, { ry: -6 }); b.push(0.9345, T + 0.0009, 0.2445, 6); card(b, m.prints, 0.052, 0.02, 0, 0, 0.002, { rx: -90, atlas: PRINTS.bars }); b.pop();
  rbox(b, m.tagRed, 0.825, T - 0.0055, 0.1495, 0.855, T - 0.0018, 0.1735, 0.0012); for (const [x, l] of [[0.833, 0.014], [0.84, 0.016], [0.847, 0.012]]) b.box(m.tagWhite, x - 0.0018, T - 0.0019, 0.1615 - l / 2, x + 0.0018, T - 0.0013, 0.1615 + l / 2, { cast: false });
  { const print = { atlas: PRINTS.bars }, gx = 1.012, gz = 0.166, gy = T + 0.0305;                          // (once and a half round the grip, then out to the front, flat, a hand's breadth)
    cloth(b, m.tagWhite, (s, t) => { const a = -2.4 + s * 6.6, r = 0.0145 + 0.0055 * s; return [gx + t * 0.052 + 0.003 * Math.sin(a * 1.3), gy + Math.sin(a) * r * 0.86, gz + Math.cos(a) * r]; }, 34, 2);
    const tail = (s, t) => [gx + 0.004 + t * 0.052 + 0.014 * s, gy + 0.017 + 0.012 * Math.sin(s * 2.1) + 0.012 * t - 0.004 * s, gz - 0.012 + s * 0.086 + 0.004 * Math.sin(t * 3)];
    cloth(b, m.prints, tail, 12, 3, { ...print, flip: true }); cloth(b, m.tagWhite, (s, t) => { const p = tail(s, t); p[1] -= 0.0007; return p; }, 12, 3); }
  /* the ribbon, the strap */
  cloth(b, m.tagRed, (s, t) => { const a = s * Math.PI; return [1.138 + s * 0.042 + 0.004 * t, T - 0.004 + Math.sin(a) * 0.03 * (1 - 0.3 * t), 0.15 + t * 0.03 + 0.008 * Math.cos(a)]; }, 14, 2); cloth(b, m.tagWhite, (s, t) => [1.136 + s * 0.036, T + 0.002 + 0.006 * Math.sin(s * 3.1), 0.176 + t * 0.012], 6, 1);
  cloth(b, m.tagRed, (s, t) => [C.x1 + 0.0145 + 0.018 * s * s + 0.004 * Math.sin(s * 5), 0.765 - s * 0.185, 0.095 - 0.02 * s + (t - 0.5) * (0.012 + 0.016 * s)], 14, 2);
}

/* the black stand in the corner by the curtain, measured in the same pictures: a board of it shut in front (a small hole by its right edge), under that an open place with two
   books lying in it, shut again below; on top a black hard case with round corners, its two halves met in a beige zip, a gold cord over it, and a blue pouch behind */
function stand(b, m, full) {
  const { x0, x1, z0, z1, h } = STAND, t = 0.016;
  for (const x of [x0, x1 - t]) rbox(b, m.blackBoard, x, 0, z0, x + t, h, z1, 0.0015);
  b.box(m.blackBoard, x0 + t, 0, z0, x1 - t, h - t, z0 + 0.008); rbox(b, m.blackBoard, x0, h - t, z0, x1, h, z1, 0.0015);
  rbox(b, m.blackBoard, x0 + 0.002, 0.599, z1 - t, x1 - 0.002, h - 0.001, z1 + 0.001, 0.0015); b.cyl(m.dark, 3.12, 0.672, z1 + 0.0005, 0.0045, 0.0014, { rx: 90, seg: 14, cast: false }); b.cyl(m.greyMetal, 3.12, 0.672, z1 + 0.0012, 0.0024, 0.0009, { rx: 90, seg: 10, cast: false });
  rbox(b, m.blackBoard, x0 + t, 0.471, z0 + 0.008, x1 - t, 0.511, z1 - 0.002, 0.0015); rbox(b, m.blackBoard, x0 + 0.002, 0.03, z1 - t, x1 - 0.002, 0.47, z1 + 0.001, 0.0015);
  b.solid(x0, 0, z0, x1, h, z1); if (!full) return;                                       // (the evening he came there was nothing on it: IMG_4522, IMG_4526)
  for (const [xa, za, y, th, ry, cover] of [[3.041, 0.156, 0.511, 0.015, 1, m.bookBlue], [3.035, 0.158, 0.5265, 0.0185, -1.5, m.bookCover]]) { b.push(xa, y, za, ry); rbox(b, m.pages, 0.002, 0.0012, 0.002, 0.13, th - 0.0012, 0.14, 0.0008); rbox(b, cover, 0, th - 0.0014, 0, 0.132, th, 0.143, 0.0005); rbox(b, m.pages, 0, 0, 0, 0.132, 0.0013, 0.143, 0.0005); rbox(b, m.pages, 0, 0, 0.1412, 0.132, th, 0.143, 0.0006); b.pop(); }
  const half = (y0, y1) => slab(b, m.caseBlack, round4(2.905, 0.035, 3.157, 0.31, 0.034), y0, y1, { bevel: 0.0085, bseg: 3 });
  half(h, h + 0.0145); half(h + 0.0265, h + 0.052); slab(b, m.beige, round4(2.9065, 0.0365, 3.1555, 0.3085, 0.033), h + 0.0135, h + 0.0275, { bevel: 0.002 });
  { const p = round4(2.9055, 0.0355, 3.1565, 0.3095, 0.034).map(([x, z]) => [x, h + 0.0205, z]); tube(b, m.beigeDark, p, 0.0013, { smooth: true, closed: true, seg: 110, radial: 5 }); }
  tube(b, m.brass, [[2.935, h + 0.0525, 0.216], [3.0, h + 0.0535, 0.222], [3.05, h + 0.0535, 0.227], [3.1, h + 0.0535, 0.236], [3.145, h + 0.0525, 0.247]], 0.0011, { smooth: true, radial: 5 }); b.sphere(m.brass, 3.05, h + 0.054, 0.227, 0.0036, { sx: 1.7, sy: 0.6, seg: 8, cast: false });
  soft(b, m.blueDull, 2.955, h + 0.0525, 0.06, 3.126, h + 0.09, 0.172, { r: 0.018, bulge: 0.02, crown: 0.003, step: 0.016, ny: 6, wobble: 0.0015, seed: 3 }); card(b, m.tagWhite, 0.014, 0.0022, 3.042, h + 0.0745, 0.1745, { rx: -8, rz: 16 });
}
const round4 = (x0, z0, x1, z1, r) => { const p = []; for (const [cx, cz, a0] of [[x1 - r, z0 + r, -90], [x1 - r, z1 - r, 0], [x0 + r, z1 - r, 90], [x0 + r, z0 + r, 180]]) for (let k = 0; k <= 6; k++) { const a = (a0 + k * 15) * Math.PI / 180; p.push([cx + Math.cos(a) * r, cz + Math.sin(a) * r]); } return p; };

/* the low white desk under the television: a top of 2 cm; under it boards of 19 mm, one at each end and one between, their front edges a thumb's breadth behind the top's, a strip under the top flush with them;
   low down a board from end to end on a plinth, both farther back still, a big bag of clear plastic on it in the window's half. It stands a little aslant, its near end 3 cm farther out from the wall
   (IMG_2815, IMG_4532, IMG_4537, IMG_4538, each by its own camera: EVIDENCE.md) */
function desk(b, m, now) {
  const { x0, x1, z0, z1, h, turn } = DESK, t = 0.019, ht = h - 0.021, xp = x0 + 0.02, xb = x0 + 0.038, xe = x1 - 0.006, za = z0 + 0.004 + t, ze = z1 - 0.004 - t, zm = 1.692, yb = BOARD, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2;
  b.push(cx, 0, cz, turn); b.push(-cx, 0, -cz);
  rbox(b, m.desk, x0, ht, z0, x1, h, z1, 0.0016);
  for (const z of [za - t, ze]) rbox(b, m.desk, xp, 0, z, xe, ht, z + t, 0.0012);
  rbox(b, m.desk, xp, yb, zm, xe, ht - 0.02, zm + t, 0.0012); rbox(b, m.desk, xp + 0.019, ht - 0.021, zm, xe, ht, zm + t, 0.0008);
  rbox(b, m.desk, xp, ht - 0.02, za, xp + 0.019, ht, ze, 0.0012);
  rbox(b, m.desk, xb, yb - t, za, xe, yb, ze, 0.0012); rbox(b, m.desk, xb, 0, za, xb + 0.016, yb - t, ze, 0.0008);
  b.solid(x0, 0, z0, x1, h, z1);
  /* the big bag of clear plastic on that board, tall and gathered towards its head, standing out over the board's edge; in it dark cloth, a pale green packet low by the window end, a black lead
     (IMG_4537: the first days; that it was not there yet the evening he came is GUESSED, no picture looks under the desk then) */
  if (now.basket) {
  soft(b, m.dark, x0 + 0.12, yb + 0.002, z0 + 0.17, x0 + 0.33, 0.265, z0 + 0.44, { r: 0.06, wobble: 0.02, seed: 31, step: 0.04 }); soft(b, m.boxBlue, x0 + 0.09, 0.115, z0 + 0.2, x0 + 0.2, 0.195, z0 + 0.34, { r: 0.03, wobble: 0.012, seed: 33, step: 0.03, ry: 18 }); soft(b, m.greenPack, x0 + 0.075, yb + 0.003, z0 + 0.09, x0 + 0.17, 0.115, z0 + 0.22, { r: 0.014, pinch: 0.4, wobble: 0.008, seed: 34, step: 0.025, ry: -14 });
  tube(b, m.black, [[x0 + 0.09, 0.125, z0 + 0.3], [x0 + 0.075, 0.155, z0 + 0.24], [x0 + 0.09, 0.195, z0 + 0.2], [x0 + 0.14, 0.205, z0 + 0.17]], 0.0035, { smooth: true, radial: 6 });
  const w1 = waves(51, 9), w2 = waves(77, 12); cloth(b, m.blueBag, (s, t) => { const a = s * Math.PI * 2, c = Math.cos(a), q = Math.sin(a), e = Math.pow(Math.pow(Math.abs(c), 2.8) + Math.pow(Math.abs(q), 2.8), -1 / 2.8), k = (0.9 + 0.35 * Math.min(1, t * 5) * (1 - t * 0.2)) * (1 - 0.62 * Math.pow(t, 1.7)), f = 0.014 * w1(c * 2.2 + t, q * 2.2 - t * 1.5) + 0.007 * w2(c * 5, q * 5 + t * 5) + 0.008 * t * Math.sin(a * 13 + 4 * t); return [x0 + 0.2 + c * e * 0.135 * k + c * f, yb + 0.002 + 0.43 * t + 0.012 * w1(q * 2, c * 2) * t, z0 + 0.27 + q * e * 0.165 * k + q * f]; }, 84, 22, { U: 3, V: 3 });
  }
  b.pop(); b.pop();
}

/* the wicker basket on that board in the desk's near half, close-woven, a slot for the hand through each of its ends. In November it was pushed in to the wall, a narrow blue packet with a white label stood in it
   (IMG_4532); in March it was drawn out over the board's edge, the blue packet deeper in it, a thin black lead hung in loops on its corner (IMG_2815). One basket: both pictures agree to a centimetre, its depth GUESSED */
function basket(b, m, now) {
  const out = now.basket === 'out', w = 0.226, d = 0.325, H = 0.197, r = 0.015, hx = d / 2 - r, hz = w / 2 - r, q = r * Math.PI / 2, L = 4 * (hx + hz + q), top = 0.153, low = 0.126, half = 0.071;
  /* round it from the middle of the end he sees, towards the kitchenette: a place on its skin `o` out from it, and how high */
  const at = (l, o) => { l = ((l % L) + L) % L; const R = r + o; for (const [cx, cz, a0, run] of [[-hx, hz, Math.PI, hz], [hx, hz, Math.PI / 2, 2 * hx], [hx, -hz, 0, 2 * hz], [-hx, -hz, -Math.PI / 2, 2 * hx]]) { const ca = Math.cos(a0), sa = Math.sin(a0); if (l <= run) return [cx + ca * R - sa * (run - l), cz + sa * R + ca * (run - l)]; l -= run; if (l <= q) { const a = a0 - l / r; return [cx + Math.cos(a) * R, cz + Math.sin(a) * R]; } l -= q; } return [-hx - R, -hz + l]; };
  const band = (l0, l1, y0, y1, nu, nv) => { for (const [o, flip] of [[0, true], [-0.0075, false]]) cloth(b, m.wicker, (s, t) => { const l = l0 + (l1 - l0) * s, y = y0 + (y1 - y0) * t, [x, z] = at(l, o + 0.0009 * Math.sin(y * 1256)); return [x, y, z]; }, nu, nv, { flip, uvAt: (s, t) => [(l0 + (l1 - l0) * s) / 0.12, (y0 + (y1 - y0) * t) / 0.12] }); };
  if (out) b.push(2.9097, BOARD + 0.0004, 1.8724, -3.2); else b.push(3.0155, BOARD + 0.0004, 1.888, 1.35);
  band(0, L, 0, low, 88, 9); band(0, L, top, H, 88, 4); band(half, L / 2 - half, low, top, 34, 3); band(L / 2 + half, L - half, low, top, 34, 3);
  for (const l of [0, L / 2]) { const p = []; for (const [a, c] of [[-1, 0], [-1, 1], [0, 1], [1, 1], [1, 0], [1, -1], [0, -1], [-1, -1]]) { const [x, z] = at(l + a * half * (c ? 0.97 : 1), -0.0037); p.push([x, (low + top) / 2 + c * (top - low) / 2, z]); } tube(b, m.wickerRim, p, 0.0046, { smooth: true, closed: true, seg: 60, radial: 7 }); }
  b.box(m.wicker, -d / 2 + 0.004, 0.0004, -w / 2 + 0.004, d / 2 - 0.004, 0.008, w / 2 - 0.004, { uv: [0.12, 0.12] });
  /* (its rim: a flat plait turned over the edge) */
  cloth(b, m.wickerRim, (s, t) => { const a = Math.PI * (1.25 * t - 0.125), [x, z] = at(s * L, -0.0037 + 0.0075 * Math.cos(a) + 0.0006 * Math.sin(s * L * 785)); return [x, H - 0.011 + 0.0125 * Math.sin(a), z]; }, 220, 8, { flip: true });
  if (out) {
    rbox(b, m.blueDull, -0.122, 0.006, -0.104, 0.03, 0.183, -0.078, 0.007, { seg: 3 }); for (let k = 0; k < 8; k++) if (k !== 5) b.box(m.tagWhite, -0.1125, 0.082 + k * 0.0112, -0.0783, -0.1125 + [0.006, 0.0045, 0.006, 0.005, 0.006, 0, 0.0055, 0.006][k], 0.082 + k * 0.0112 + 0.0072, -0.0776, { cast: false });
    soft(b, m.dark, -0.13, 0.006, -0.06, 0.08, 0.07, 0.095, { r: 0.025, wobble: 0.008, seed: 6, step: 0.03, ny: 4 });
    const p = []; for (let k = 0; k <= 44; k++) { const a = -0.6 + k / 44 * Math.PI * 2 * 2.6, g = 1 + 0.16 * Math.sin(k * 0.7), [x, z] = at(-hz - 0.008, 0.004 + 0.002 * Math.sin(k)); p.push([x - 0.0015 + 0.004 * Math.max(0, Math.sin(a)), H - 0.016 + Math.sin(a) * 0.031 * g - 0.012, z - 0.028 + Math.cos(a) * 0.045 * g]); } tube(b, m.cable, p, 0.0015, { smooth: true, seg: 220, radial: 6 });
  } else {
    rbox(b, m.blueDull, 0.024, 0.008, -0.057, 0.081, 0.254, -0.008, 0.004, { seg: 3, rz: -3 }); b.push(0.024, 0, -0.0325, 0); b.stack[b.stack.length - 1].multiply(new THREE.Matrix4().makeRotationZ(-3 * Math.PI / 180)); b.box(m.tagWhite, -0.0006, 0.135, -0.0195, 0.0002, 0.245, 0.0195, { cast: false }); for (let k = 0; k < 9; k++) b.box(m.greyMetal, -0.0009, 0.143 + k * 0.011, -0.016, -0.0002, 0.1475 + k * 0.011, -0.016 + [0.03, 0.024, 0.031, 0.018, 0.028, 0.031, 0.022, 0.029, 0.014][k], { cast: false }); b.pop();
    soft(b, m.dark, -0.12, 0.006, -0.09, 0.13, 0.12, 0.09, { r: 0.03, wobble: 0.012, seed: 6, step: 0.03, ny: 4 });
  }
  b.solid(-d / 2, 0, -w / 2, d / 2, H, w / 2); b.pop();
}

/* the oval table: the top's long sides straight, its ends arcs of a circle that meet them in a slight corner, the edge rounded (its outline off IMG_4538 and
   IMG_4539 at once); under each end a frame of silver tube bent over in one piece from a leg by the wall to a leg by the room, the top looking out further
   over the one by the window; between them two rails under the top with five bars across their middle, a grey box standing on those; each side two rails low down from frame to frame, a ring
   between them in the middle and a thin rod near each end (IMG_4532, IMG_2815) */
function table(b, m) {
  const { x0, x1, z0, z1, h: th } = TABLE, r = (x1 - x0) / 2, cx = (x0 + x1) / 2, e = TABLE.sag, R = (r * r + e * e) / (2 * e), q = Math.asin(r / R), pts = [];
  for (let k = 0; k <= 36; k++) { const a = q * (k / 18 - 1); pts.push([cx + R * Math.sin(a), z0 + R - R * Math.cos(a)]); }
  for (let k = 0; k <= 36; k++) { const a = q * (1 - k / 18); pts.push([cx + R * Math.sin(a), z1 - R + R * Math.cos(a)]); }
  slab(b, m.top, pts, th - 0.026, th, { bevel: 0.01, bseg: 4, uv: [1, 1], grain: 'z' });
  b.solid(x0, 0, z0, x1, th, z1);
  /* (its two frames: where IMG_4532, from the side, and IMG_2815 have them under the top) */
  const zf = [z0 + 0.18, z1 - 0.168], xa = x0 + 0.066, xb = x1 - 0.08, tr = 0.0135, ys = 0.608, yt = th - 0.026 - tr;
  for (const z of zf) {
    tube(b, m.frame, [[xa, 0.01, z], [xa + 0.012, yt, z], [xb - 0.012, yt, z], [xb, 0.01, z]], tr, { bend: 0.085, caps: false, step: 0.018, radial: 12 });
    for (const x of [xa, xb]) { b.cyl(m.frame, x, 0, z, tr + 0.0008, 0.012, { seg: 14 }); const o = z === zf[1] ? 1 : -1; for (const y of [ys, 0.152, 0.084]) { b.cyl(m.frame, x + (x < cx ? 0.004 : -0.004), y, z + o * (tr - 0.0006), 0.0062, 0.0016, { rx: 90, seg: 14, cast: false }); b.sphere(m.chrome, x + (x < cx ? 0.004 : -0.004), y, z + o * (tr + 0.001), 0.0032, { sz: 0.5, seg: 10, cast: false }); } }          // (each rail's screw shows on the leg, in a small dish: IMG_4521, IMG_4538)
  }
  for (const x of [xa + 0.003, xb - 0.003]) tube(b, m.frame, [[x, ys, zf[0]], [x, ys, zf[1]]], 0.0095, { caps: false, seg: 14, radial: 12 });
  for (let k = -2; k <= 2; k++) { const z = (zf[0] + zf[1]) / 2 + k * 0.069; tube(b, m.frame, [[xa + 0.004, ys + 0.004, z], [xb - 0.004, ys + 0.004, z]], 0.006, { caps: false, seg: 10, radial: 10 }); }
  for (const x of [xa + 0.002, xb - 0.002]) {
    for (const y of [0.084, 0.152]) tube(b, m.frame, [[x, y, zf[0]], [x, y, zf[1]]], 0.0095, { caps: false, seg: 14, radial: 12 });
    { const zc = (zf[0] + zf[1]) / 2, p = []; for (let j = 0; j < 16; j++) { const a = j / 16 * Math.PI * 2; p.push([x, 0.118 + Math.sin(a) * 0.0235, zc + Math.cos(a) * 0.045]); } tube(b, m.chrome, p, 0.003, { smooth: true, closed: true, seg: 34, radial: 7 }); }
    for (const z of [zf[0] + 0.045, zf[1] - 0.045]) tube(b, m.chrome, [[x, 0.086, z], [x, 0.15, z]], 0.0026, { caps: false, seg: 1, radial: 7 });
  }
  const bz0 = z0 + 0.33, bz1 = bz0 + 0.235, bx = xa + 0.4;
  rbox(b, m.silverBox, xa + 0.05, ys + 0.0105, bz0, bx, ys + 0.116, bz1, 0.004); rbox(b, m.orange, xa + 0.0485, ys + 0.099, bz0 + 0.003, xa + 0.052, ys + 0.105, bz1 - 0.003, 0.001); rbox(b, m.orange, xa + 0.053, ys + 0.099, bz1 - 0.002, bx - 0.003, ys + 0.105, bz1 + 0.0015, 0.001);
  b.cyl(m.dark, xa + 0.05, ys + 0.06, bz0 + 0.05, 0.013, 0.0016, { rz: 90, seg: 16 }); rbox(b, m.tagWhite, xa + 0.0485, ys + 0.03, bz1 - 0.06, xa + 0.051, ys + 0.055, bz1 - 0.04, 0.001);
}

/* the bin under the table: black, straight-sided and a little wider at its head, two rings to carry it by, its bag turned down
   over the rim in small creases (IMG_4538, IMG_4539); in March the bag was another way on it: `late`, below. Its size out of three pictures: 20 cm across its head, 24 cm high */
const PAIL = { r0: 0.0855, r1: 0.101, h: 0.24 };
function bin(b, m, [x, z], late) {
  const { r0, r1, h } = PAIL;
  const up = k => [r0 + (r1 - r0) * k, 0.006 + (h - 0.006) * k]; lathe(b, m.bin, [[0.001, 0.0], [r0 - 0.006, 0.0], up(0), up(0.12), up(0.26), up(0.42), up(0.58), up(0.72), up(0.84), up(0.93), up(1), [r1 - 0.0035, h], [r1 - 0.0046, h - 0.012], [r1 - 0.0065, h * 0.8], [r1 - 0.0092, h * 0.6], [r0 - 0.0015, h * 0.34], [r0 - 0.005, 0.012], [0.001, 0.012]], x, 0, z, { seg: 48 });
  /* its two rings to carry it by, one on each side, thin and pale, each hanging from a lug under the rim (IMG_4532 has one, IMG_4539 the other; in March the bag hid them) */
  for (const s of [-1, 1]) { const dx = (late ? -0.85 : 0.66) * s, dz = (late ? 0.527 : 0.751) * s, R = r1 - 0.003, p = []; for (let j = 0; j < 20; j++) { const t = j / 20 * Math.PI * 2, u = Math.sin(t) * 0.032; p.push([x + dx * (R + 0.006 - 0.1 * (0.032 - 0.032 * Math.cos(t)) * 0.4) - dz * u, 0.176 + Math.cos(t) * 0.032, z + dz * (R + 0.006 - 0.1 * (0.032 - 0.032 * Math.cos(t)) * 0.4) + dx * u]); } tube(b, m.ringGrey, p, 0.0022, { smooth: true, closed: true, seg: 48, radial: 7 }); b.sphere(m.black, x + dx * (R + 0.006), 0.209, z + dz * (R + 0.006), 0.0076, { seg: 10 }); }
  b.solid(x - r1, 0, z - r1, x + r1, h + 0.01, z + r1);
  if (late) return linerLate(b, m, x, z);
  /* its bag: thin black film in sharp creases, hanging slack inside and drawn over the rim, its hem low here and high there (IMG_4538, IMG_4539) */
  const K = [31, 47, 59, 83].map(q => perlin(q)), sharp = v => 1 - 2.7 * Math.abs(v), nu = 200, inner = 20;
  cloth(b, m.liner, (s, t) => {
    const a = s * Math.PI * 2, c = Math.cos(a), q = Math.sin(a), j = Math.round(t * 36), f = (i, u, v) => K[i](c * u + 3, q * u + v), top = h + 0.0045, cut = 0.012;
    if (j <= inner) {
      const v = j / inner, y = 0.05 + (top - 0.05) * v, in1 = Math.sin(Math.PI * Math.min(1, v * 1.02)) * (0.011 + 0.012 * Math.max(0, f(0, 1.1, v * 0.9))), e = 0.0055 * sharp(f(1, 3.1, v * 2.2)) + 0.0035 * sharp(f(2, 6.2, v * 4.5 + s * 3)) + 0.0016 * sharp(f(3, 13, v * 9)), r = r1 - cut - 0.013 * (1 - y / h) - in1 - (e + 0.004) * Math.min(1, (1 - v) * 7 + 0.18);
      return [x + c * r, y + 0.006 * f(0, 2.4, v * 2) * v, z + q * r]; }
    const u = (j - inner) / (36 - inner), th = Math.min(1, u * 3) * Math.PI, over = Math.max(0, u - 0.33) / 0.67, r = r1 - 0.012 + 0.0078 * (1 - Math.cos(th)) + over * (0.0032 * sharp(f(1, 3.4, over * 1.3 + 7)) + 0.0022 * sharp(f(2, 7, over * 2.4 + 5)) + 0.004) + 0.0012 * sharp(f(3, 15, u * 5)) * Math.min(1, u * 5);
    return [x + c * r, h + 0.0045 + 0.0055 * Math.sin(th) + 0.0014 * sharp(f(2, 8, 1)) * Math.sin(th) - over * (0.034 + 0.03 * f(0, 1.3, 4) + 0.012 * f(1, 4, 6)), z + q * r];
  }, nu, 36, { flip: true, U: 3, V: 1.2 });
  soft(b, m.orange, x - 0.06, 0.13, z + 0.02, x - 0.028, 0.142, z + 0.05, { r: 0.004, step: 0.01, ny: 3, wobble: 0.006, seed: 3, rz: 24, ry: 30 });          // (an orange wrapper in it)
}
/* the bag as it was on 3/3/2021: too big for the bin, hanging loose a hand's breadth down its near side, standing off it in a fold like an ear towards the bed, and slid off the rim on the side towards the
   window, where the bin's own bare edge shows. Read off IMG_2815 round the bin, the way one looks from its middle in degrees (0: to the wall, 90: to the kitchenette, 180: to the bed): how far out it bellies
   and at what height, how far out and how high its hem hangs, where inside the bin its head lies (over the rim where that is 0.245), where it folds down into the dark */
const BAG = {
  at: [-180, -160, -142, -127, -112, -100, -73, -50, -32, -15, 0, 12, 24, 40, 53, 75, 90, 110, 130, 150, 166],
  belly: [0.115, 0.123, 0.132, 0.12, 0.109, 0.103, 0.101, 0.101, 0.101, 0.101, 0.101, 0.101, 0.104, 0.108, 0.111, 0.109, 0.108, 0.11, 0.112, 0.113, 0.113],
  hemR: [0.108, 0.105, 0.102, 0.101, 0.101, 0.101, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.101, 0.102, 0.101, 0.103, 0.105, 0.107, 0.109, 0.11, 0.11],
  hemY: [0.126, 0.112, 0.1, 0.108, 0.14, 0.19, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.19, 0.166, 0.156, 0.158, 0.16, 0.15, 0.137, 0.135, 0.134],
  head: [0.245, 0.245, 0.245, 0.245, 0.245, 0.239, 0.206, 0.193, 0.184, 0.194, 0.201, 0.222, 0.243, 0.245, 0.245, 0.245, 0.245, 0.245, 0.245, 0.245, 0.245],
  foldR: [0.09, 0.087, 0.083, 0.068, 0.057, 0.051, 0.046, 0.046, 0.055, 0.069, 0.08, 0.085, 0.088, 0.089, 0.09, 0.091, 0.092, 0.092, 0.093, 0.091, 0.09],
  foldY: [0.23, 0.229, 0.227, 0.224, 0.218, 0.212, 0.203, 0.19, 0.176, 0.178, 0.186, 0.206, 0.228, 0.232, 0.233, 0.234, 0.235, 0.235, 0.235, 0.233, 0.231],
};
function linerLate(b, m, x, z) {
  const { r0, r1, h } = PAIL, K = [31, 47, 59, 83, 97].map(q => perlin(q)), sharp = v => 1 - 2.7 * Math.abs(v), A = BAG.at, n = A.length, nu = 264, rows = [20, 26, 34, 56];
  const round = (q, a) => { let i = n - 1; while (i > 0 && A[i] > a) i--; const g = k => q[((k % n) + n) % n], p = k => A[((k % n) + n) % n] + 360 * Math.floor(k / n), t = (a - p(i)) / (p(i + 1) - p(i)), m0 = (g(i + 1) - g(i - 1)) / (p(i + 1) - p(i - 1)) * (p(i + 1) - p(i)), m1 = (g(i + 2) - g(i)) / (p(i + 2) - p(i)) * (p(i + 1) - p(i)), t2 = t * t, t3 = t2 * t; return g(i) * (2 * t3 - 3 * t2 + 1) + m0 * (t3 - 2 * t2 + t) + g(i + 1) * (3 * t2 - 2 * t3) + m1 * (t3 - t2); };
  const ease = t => t * t * (3 - 2 * t), inside = y => r0 + (r1 - r0) * y / h - 0.0062;
  const film = (mat, from, to) => cloth(b, mat, (s, t) => {
    const deg = s * 360 - 180, a = deg * Math.PI / 180, c = Math.cos(a), q = Math.sin(a), j = from + Math.round(t * (to - from)), f = (i, u, v) => K[i](c * u + 3, q * u + v), g = k => round(BAG[k], deg);
    const head = g('head'), foldR = g('foldR') + 0.004 * f(0, 2.6, 1), foldY = g('foldY') + 0.004 * f(1, 2.2, 3), slid = ease(Math.max(0, Math.min(1, (0.2445 - head) / 0.02))), HR = r1 - 0.0055 + (inside(head) - r1 + 0.0055) * slid;
    const lift = (0.0036 * f(0, 2.1, 12) + 0.0011 * f(3, 6, 2)) * (1 - slid), sway = 0.0026 * f(3, 3.1, 4) * (1 - slid), ear = Math.exp(-(((deg + 142) / 7) ** 2)), near = Math.exp(-(((deg - 150) / 42) ** 2)) + Math.exp(-(((deg + 210) / 42) ** 2)), wall = Math.exp(-(((deg - 25) / 34) ** 2));
    let r, y;
    if (j <= rows[0]) {          // (from the dark up to where it folds: hanging slack, in long upright creases on the wall's side)
      const v = j / rows[0], w = Math.sin(Math.PI * Math.min(1, v * 0.98 + 0.02)); y = 0.05 + (foldY - 0.05) * v; r = 0.062 + (foldR - 0.062) * Math.pow(v, 0.55) - w * (0.006 + 0.012 * Math.max(0, f(0, 1.3, v * 0.9))) - (0.0055 * sharp(f(1, 3.1, v * 1.6)) + 0.003 * sharp(f(2, 6.4, v * 3)) + wall * 0.0045 * sharp(f(4, 9, v * 0.7))) * Math.min(1, (1 - v) * 5);
      r = Math.min(r, inside(y) - 0.001) - 0.0006 * v; y -= 0.0012 * v;
    } else if (j <= rows[1]) {          // (from there to its head, on the rim or below it)
      const v = (j - rows[0]) / (rows[1] - rows[0]), e = ease(v); r = foldR + (HR - foldR) * v; y = foldY + (head - foldY) * (0.25 * v + 0.75 * e * v) + 0.0018 * sharp(f(2, 7, v * 2)) * Math.sin(Math.PI * v) * (1 + near) + lift * v * v; r = Math.min(r + sway * v * v, slid > 0.5 ? inside(y) - 0.0004 : 9);
    } else {
      const u = Math.min(1, (j - rows[1]) / (rows[2] - rows[1])), v = Math.max(0, (j - rows[2]) / (rows[3] - rows[2])), belly = g('belly') + 0.0022 * f(0, 2.2, 6), hemY = g('hemY') + 0.007 * f(1, 3.2, 8) + 0.003 * f(2, 8, 2), hemR = g('hemR') + 0.0018 * f(1, 5, 4), crisp = (0.0011 + 0.0038 * near) * Math.exp(-(((v - 0.12) / 0.2) ** 2));
      if (!v) { const th = u * Math.PI; r = r1 - 0.0055 + 0.0062 * (1 - Math.cos(th)) + sway + 0.003 * near * sharp(f(4, 5.5, 2 + u * 1.5)) * Math.sin(th); y = h + 0.003 + lift + (0.004 + 0.0016 * f(1, 4.4, 9)) * Math.sin(th) + (0.0008 + 0.0042 * near) * sharp(f(2, 6.5, 1 + u)) * Math.sin(th); }
      else { const out = r1 + 0.0069, k = v < 0.34 ? ease(v / 0.34) : 1 - ease((v - 0.34) / 0.66); r = (v < 0.34 ? out + (belly - out) * k : hemR + (belly - hemR) * k) + crisp * sharp(f(2, 7.5, v * 4 + 5)) + 0.0016 * sharp(f(1, 3.6, v * 1.7 + 7)) * Math.min(1, v * 6) + 0.0045 * ear * Math.sin(Math.PI * Math.min(1, v * 1.4)) + sway * (1 - v) ** 2; y = h + 0.003 + (hemY - h - 0.003) * v + lift * (1 - v) ** 3; }
      const back = inside(head) - 0.0006, k = slid; r += (back - 0.0012 * u - r) * k; y += (head - 0.003 * u - 0.004 * v - y) * k;
    }
    return [x + c * r, y, z + q * r];
  }, nu, to - from, { flip: true, U: 3, V: 1.6 * (to - from) / rows[3] });
  film(m.linerDeep, 0, rows[0]); film(m.liner, rows[0], rows[3]);          // (what lies under its fold is in the dark)
}

/* ── the chairs, each in its own frame: the seat over the origin, its back towards +z (so it faces −z before it is
   turned) ── */
/* white plastic, no arms, moulded in one: a hollowed seat whose edge turns down into a skirt, the skirt arching between four broad legs that are bent
   round its corners, taper and splay; the back an arch of the same shell, wide at its crest, leaning and bent round a back, a ribbed splat down its
   middle and a long opening each side of it (IMG_4526, IMG_4532, IMG_2815) */
function monobloc(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  const Q = m.plastic, sy = 0.433, re = 0.018;
  b.solid(-0.2, 0, -0.19, 0.2, 0.78, 0.28);
  /* the seat's edge, seen from above: wider at its front than at its back by a third, its corners round; by its length, from the middle of the rear round by the left. (Its sizes, its legs' and its back's: fitted to
     thirty-odd edges in six pictures at once, IMG_4521, 4526, 4532, 4538, 4539 and 2815, to a few millimetres: EVIDENCE.md) */
  const zf = 0.154, zr = 0.2013, hf = 0.1905, hr = 0.1317, ring = [[0, zr]], mid = [];
  { const V = [[-hr, zr], [-hf, -zf], [hf, -zf], [hr, zr]], U = (a, c) => { const l = Math.hypot(c[0] - a[0], c[1] - a[1]); return [(c[0] - a[0]) / l, (c[1] - a[1]) / l]; }, go = (x, z, n) => { const [px, pz] = ring[ring.length - 1]; for (let k = 1; k <= n; k++) ring.push([px + (x - px) * k / n, pz + (z - pz) * k / n]); };
    V.forEach((v, k) => { const p = k ? V[k - 1] : [0, zr], q = k < 3 ? V[k + 1] : [0, zr], a = U(v, p), c = U(v, q), r = 0.054, half = Math.acos(a[0] * c[0] + a[1] * c[1]) / 2, l = r / Math.tan(half), m0 = [a[0] + c[0], a[1] + c[1]], lm = Math.hypot(...m0), o = [v[0] + m0[0] / lm * r / Math.sin(half), v[1] + m0[1] / lm * r / Math.sin(half)];
      const s0 = [v[0] + a[0] * l, v[1] + a[1] * l], s1 = [v[0] + c[0] * l, v[1] + c[1] * l], a0 = Math.atan2(s0[1] - o[1], s0[0] - o[0]); let da = Math.atan2(s1[1] - o[1], s1[0] - o[0]) - a0; if (da > Math.PI) da -= 2 * Math.PI; if (da < -Math.PI) da += 2 * Math.PI;
      go(...s0, 20); for (let e = 1; e <= 24; e++) { ring.push([o[0] + r * Math.cos(a0 + da * e / 24), o[1] + r * Math.sin(a0 + da * e / 24)]); if (e === 12) mid.push(ring.length - 1); } }); go(0, zr, 20); }
  const N = ring.length - 1, len = [0]; for (let k = 1; k <= N; k++) len.push(len[k - 1] + Math.hypot(ring[k][0] - ring[k - 1][0], ring[k][1] - ring[k - 1][1])); const L = len[N];
  const edge = s => { let d = ((s % 1) + 1) % 1 * L, i = 0, j = N; while (j - i > 1) { const h = (i + j) >> 1; if (len[h] <= d) i = h; else j = h; } const f = (d - len[i]) / Math.max(1e-9, len[j] - len[i]), p = ring[i], q = ring[j], tx = q[0] - p[0], tz = q[1] - p[1], n = Math.hypot(tx, tz) || 1; return [p[0] + tx * f, p[1] + tz * f, tz / n, -tx / n]; };
  const corner = mid.map(k => len[k] / L);          // (the middles of its corners: behind left, before left, before right, behind right)
  /* the skirt and the legs, one sheet round the seat. A leg goes round its corner: how far along the edge either side of the corner's middle, at its head and on the floor (before that middle, after it, going round); how far its foot stands out */
  const hem = 0.376, ra = 0.032, REAR = [0.0457, 0.0304], BACK = [0.0586, 0.0173], SIDE = [0.0345, 0.0099], FORE = [0.0427, 0.0295], LEG = [[REAR, BACK, -0.0064, 0.0257], [SIDE, FORE, -0.0071, -0.0315], [FORE, SIDE, 0.0071, -0.0315], [BACK, REAR, 0.0064, 0.0257]];
  const near = s => { let k = 0, d = 9; corner.forEach((c, i) => { const q = (((s - c) % 1 + 1.5) % 1 - 0.5) * L; if (Math.abs(q) < Math.abs(d)) { d = q; k = i; } }); return [k, d]; }, wide = w => w[1] + (w[0] - w[1]) * (hem - ra) / hem;
  const low = (d, [k0, w1]) => { const w0 = wide([k0, w1]); return d >= w0 + ra ? hem : d >= w0 ? hem - ra * (1 - Math.sqrt(Math.max(0, 1 - ((w0 + ra - d) / ra) ** 2))) : d > w1 ? (hem - ra) * Math.pow((d - w1) / (w0 - w1), 0.96) : 0; };
  const at = [0]; for (let k = 0; k < 4; k++) { const c = corner[k], ds = w => { const w0 = wide(w), w1 = w[1]; return [w1 * 0.33, w1 * 0.66, w1, w1 + (w0 - w1) * 0.2, w1 + (w0 - w1) * 0.45, w1 + (w0 - w1) * 0.7, w1 + (w0 - w1) * 0.88, w0, w0 + ra * 0.07, w0 + ra * 0.22, w0 + ra * 0.45, w0 + ra * 0.72, w0 + ra]; }, B0 = ds(LEG[k][0]), A0 = ds(LEG[k][1]);
    for (const d of B0.slice().reverse()) at.push(c - d / L); at.push(c); for (const d of A0) at.push(c + d / L); const e = k < 3 ? corner[k + 1] - (wide(LEG[k + 1][0]) + ra) / L : 1, f = c + A0[A0.length - 1] / L; for (let q = 1; q < 4; q++) at.push(f + (e - f) * q / 4); } at.push(1);
  const M = at.length - 1, along = u => { const x = Math.min(M - 1e-6, Math.max(0, u) * M), i = Math.floor(x); return at[i] + (at[i + 1] - at[i]) * (x - i); };
  shell(b, Q, (u, t) => { const s = along(u), [x, z, nx, nz] = edge(s), [k, d] = near(s), G = LEG[k], y = sy - re + (low(Math.abs(d), d < 0 ? G[0] : G[1]) - sy + re) * t, f = Math.max(0, (hem - y) / hem), o = -0.0022; return [x + nx * o + G[2] * f, y, z + nz * o + G[3] * f]; }, 0.0045, M, 12, { rim: 0.002, even: true });
  /* the seat: hollowed, a low rim before its edge, round over it into the skirt */
  const zc = 0.024, seat = (u, t) => { const [x, z] = edge(u), f = 1 - re / 0.17, Z = z - zc; if (t < 0.76) { const k = 0.02 + (f - 0.02) * t / 0.76, r = k / f; return [x * k, sy - 0.02 * (1 - r ** 2.6) + 0.0025 * Math.exp(-(((r - 0.93) / 0.05) ** 2)), zc + Z * k]; } const a = (t - 0.76) / 0.24 * Math.PI / 2; return [x * (f + (1 - f) * Math.sin(a)), sy - re * (1 - Math.cos(a)), zc + Z * (f + (1 - f) * Math.sin(a))]; };
  cloth(b, Q, seat, 120, 25, { flip: true }); b.cyl(Q, 0, sy - 0.0212, zc, 0.006, 0.0012, { seg: 10 });
  /* five rows of five square holes in it, a raised lip round each; on the skirt before it the maker's plate (IMG_4521, IMG_4526) */
  for (let i = -2; i <= 2; i++) for (let j = 0; j < 5; j++) {
    const z = -0.105 + j * 0.046, x = i * (0.0495 - 0.002 * j), r = Math.min(1, Math.hypot(x / (0.165 - 0.165 * z), (z - zc) / 0.178) / 0.894), y = sy - 0.02 * (1 - r ** 2.6), e = 0.0062;
    b.box(m.dark, x - e, y - 0.001, z - e, x + e, y + 0.0006, z + e, { cast: false }); for (const [a, c, w, d] of [[0, -e - 0.0007, e + 0.0014, 0.0007], [0, e + 0.0007, e + 0.0014, 0.0007], [-e - 0.0007, 0, 0.0007, e], [e + 0.0007, 0, 0.0007, e]]) b.box(Q, x + a - w, y - 0.002, z + c - d, x + a + w, y + 0.0016, z + c + d, { cast: false });
  }
  rbox(b, Q, 0.018, hem + 0.012, -zf - 0.003, 0.074, hem + 0.029, -zf + 0.002, 0.0015, { cast: false });
  /* the back on its curve: x across, y up; the arch between two bows, the splat */
  /* (at its foot it is bent round the seat's rear corners, so that each post stands on the seat's side; its crest curls back: IMG_4532) */
  const bow = (x, y) => { const k = (y - 0.41) / 0.378, low = Math.max(0, 1 - (y - 0.41) / 0.2), h = x / (0.2 * (1 - 0.24 * Math.pow(low, 1.4))); return [x, y, 0.127 + 0.1205 * k + 0.05 * Math.pow(low, 1.6) - (0.026 + 0.03 * k + 0.09 * Math.pow(low, 1.4)) * h * h + 0.034 * Math.max(0, (y - 0.716) / 0.07) ** 2.2]; };
  const arch = (u, w, h, cx, cy) => { const v = 1 - Math.abs(u * 2 - 1), s = u < 0.5 ? 1 : -1, q = v < 0.56 ? [w, (h - cy) * v / 0.56] : v < 0.86 ? (e => [w - cx + cx * Math.cos(e), h - cy + cy * Math.sin(e)])((v - 0.56) / 0.3 * Math.PI / 2) : [(w - cx) * (1 - v) / 0.14, h], y = 0.41 + q[1]; return [s * q[0] * (1 - 0.24 * Math.pow(Math.max(0, 1 - (y - 0.41) / 0.2), 1.4)), y]; };                                          // (its posts drawn in at their foot, to the seat)
  const foot = y => Math.max(0, (0.475 - y) / 0.065) ** 2;                                // (at their feet the posts and the splat widen into one another, so that each opening ends round)
  shell(b, Q, (u, t) => { const [xi, yi] = arch(u, 0.155, 0.3015, 0.052, 0.075), [xo, yo] = arch(u, 0.198, 0.376, 0.0785, 0.0825), side = u < 0.5 ? 1 : -1, y = yi + (yo - yi) * t - 0.006 * foot(yi), xa = xi - side * 0.03 * foot(yi), xb = xo + side * 0.004 * foot(yo), p = bow(xa + (xb - xa) * t, y); p[2] += (0.008 * (1 - t) - 0.04 * t * t) * Math.max(0, (0.505 - yo) / 0.095) ** 2; return p; }, 0.0085, 64, 8, { rim: 0.09, even: true });          // (at their feet they widen forward, into the seat's rim)
  shell(b, Q, (u, t) => { const x = (u * 2 - 1) * 0.117, h = 0.434 + 0.03 * Math.min(1.4, Math.abs((Math.abs(x) - 0.068) / 0.03)) ** 4 * (Math.abs(x) < 0.1 && Math.abs(x) > 0.036 ? 1 : 0.75), p = bow(x, 0.398 + (h - 0.398) * t); p[2] -= 0.0004; return p; }, 0.0078, 44, 5, { rim: 0.06, even: true });
  shell(b, Q, (u, t) => { const y = 0.405 + 0.3125 * t, w = 0.0435 + 0.0265 * Math.max(0, (y - 0.6915) / 0.02) ** 2.4 + 0.022 * Math.max(0, (0.47 - y) / 0.06) ** 2, x = (u * 2 - 1) * w, p = bow(x, y); p[2] += 0.0013 * Math.cos(x * 330) * Math.min(1, Math.max(0, (0.655 - y) / 0.05)) + 0.0006; return p; }, 0.0075, 22, 18, { rim: 0.05, even: true });
  /* (two long slots down the splat, closing on one another towards the seat: IMG_4532, IMG_2815) */
  for (const g of [-1, 1]) for (const f of [-1, 1]) cloth(b, m.slot, (s, t) => { const y = 0.468 + 0.2 * t, e = 0.0018 * Math.min(1, 14 * Math.min(t, 1 - t)) ** 0.5, x = g * (0.0155 + 0.0105 * t) + (s * 2 - 1) * e, p = bow(x, y); p[2] += 0.0006 + 0.0013 * Math.cos(x * 330) * Math.min(1, Math.max(0, (0.655 - y) / 0.05)) + f * 0.0042; return p; }, 1, 14, { flip: f > 0, cast: false });
  b.pop();
}

/* black steel, folding, measured in IMG_4538 and IMG_4539 at once (they agree to half a centimetre): one tube runs straight from the front feet up past the
   seat and round over the back, leaning all the way; the rear legs, a little splayed, end just behind it with a round cap over the seat, a short flat bar tying
   each to the tube; a cross bar low between each pair; a dished back of vinyl in a black steel tray within the tube's bend, a padded seat in a steel rim */
function foldParts(b, m) {
  const F = m.enamel, R = 0.0122, wy = y => 0.214 - 0.0155 * y, zy = y => -0.2105 + 0.606 * y, rw = y => 0.2177 - 0.0277 * y, rz = y => 0.2218 - 0.1853 * y, T = 0.774;
  tube(b, F, [[-wy(0.02), 0.02, zy(0.02)], [-wy(T), T, zy(T)], [wy(T), T, zy(T)], [wy(0.02), 0.02, zy(0.02)]], R, { bend: 0.13, step: 0.016, radial: 12, caps: false });
  for (const s of [-1, 1]) {
    tube(b, F, [[s * rw(0.02), 0.02, rz(0.02)], [s * rw(0.507), 0.507, rz(0.507)]], 0.0115, { seg: 2, radial: 12 });
    /* the rubber shoes, in line with the legs, a knob at the foot */
    for (const at of [y => [s * wy(y), y, zy(y)], y => [s * rw(y), y, rz(y)]]) tube(b, m.dark, [at(0.013), at(0.022), at(0.046)], 0.0168, { bend: 0.001, seg: 6, radial: 14, taper: t => 1 - 0.14 * Math.min(1, t * 2.5) });
    /* the bar that ties them, its rivet; the pins the seat hangs on */
    hexa(b, F, [[s * 0.2035 - 0.0022, 0.487, 0.129], [s * 0.2035 + 0.0022, 0.487, 0.129], [s * 0.2065 + 0.0022, 0.463, 0.072], [s * 0.2065 - 0.0022, 0.463, 0.072]], [[s * 0.2035 - 0.0022, 0.474, 0.133], [s * 0.2035 + 0.0022, 0.474, 0.133], [s * 0.2065 + 0.0022, 0.45, 0.064], [s * 0.2065 - 0.0022, 0.45, 0.064]]);
    b.cyl(m.greyMetal, s * (rw(0.49) + 0.0108), 0.493, rz(0.49), 0.0034, 0.003, { rz: s * -90, seg: 10, cast: false });
    for (const [w, y, z] of [[rw(0.379), 0.379, rz(0.379)], [wy(0.375), 0.375, zy(0.375)]]) { b.cyl(F, s * 0.186, y, z, 0.0055, w - 0.186, { rz: s * -90, seg: 8, cast: false }); b.cyl(m.greyMetal, s * (w + 0.0112), y, z, 0.005, 0.0032, { rz: s * -90, seg: 12, cast: false }); }
  }
  tube(b, F, [[-wy(0.176), 0.176, zy(0.176)], [wy(0.176), 0.176, zy(0.176)]], 0.007, { caps: false, seg: 1, radial: 10 }); tube(b, F, [[-rw(0.2), 0.2, rz(0.2)], [rw(0.2), 0.2, rz(0.2)]], 0.007, { caps: false, seg: 1, radial: 10 });
  /* the back: a pad laid over the tubes from the front, its edge on their middle line, round at its head, hollowed for a back to lean in, its foot on a low arch;
     creased near its middle by many backs; behind it, between the tubes, a plain black sheet (IMG_4532) */
  const top = s => 0.64 + 0.141 * Math.pow(Math.max(0, 1 - Math.pow(Math.max(0, (s - 0.35) / 0.65), 2.3)), 1 / 2.3);
  const back = (off, w, k) => (u, t) => { const v = u * 2 - 1, s = Math.sin(v * Math.PI / 2) * 0.55 + v * 0.45, a = Math.abs(s), y0 = 0.629 - 0.0135 * s * s, y = y0 + (0.64 + (top(a) - 0.64) * k - y0) * t, dent = (at, wd) => Math.exp(-Math.pow((s - at) / wd, 2)); return [s * w, y, zy(y) + 0.022 * (1 - s * s) * (1 - 0.75 * t * t) + off + (off < 0 ? 0.0017 * dent(0.12 - 0.1 * t, 0.07) * (1 - 0.8 * t) - 0.001 * dent(0.25 - 0.08 * t, 0.09) * (1 - 0.7 * t) + 0.0012 * dent(-0.3 - 0.2 * t, 0.08) * t : 0)]; };
  shell(b, m.vinylBack, back(-0.0095, 0.201, 1), 0.0175, 64, 14, { rim: 0.07, uv: [0.4, 0.4] }); shell(b, F, back(0.004, 0.199, 0.97), 0.004, 40, 10, { rim: 0.03 });
}
function foldingChair(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  foldParts(b, m);
  /* the seat: a steel rim with round front corners, its front a little higher than its back (IMG_4538 and IMG_4539 solved at once), the pad in it, worn
     and creased (its creases off IMG_4538: data/cloth/seat.py) */
  const D = (g, z0, z1, r, rb) => { const p = [], arc = (cx, cz, a0, a1, q) => { for (let k = 0; k <= 7; k++) { const a = a0 + (a1 - a0) * k / 7; p.push([cx + Math.cos(a) * q, cz + Math.sin(a) * q]); } }; arc(-g + r, z0 + r, Math.PI, Math.PI * 1.5, r); arc(g - r, z0 + r, Math.PI * 1.5, Math.PI * 2, r); arc(g - rb, z1 - rb, 0, Math.PI / 2, rb); arc(-g + rb, z1 - rb, Math.PI / 2, Math.PI, rb); return p; };
  b.push(-0.0062, 0.421, -0.0045, -1.6); b.stack[b.stack.length - 1].multiply(new THREE.Matrix4().makeRotationX(6.5 * Math.PI / 180));
  slab(b, m.enamel, D(0.187, -0.193, 0.192, 0.07, 0.035), -0.044, -0.004, { bevel: 0.007, bseg: 3 });
  const pw = waves(63, 7);
  soft(b, m.vinylSeat, -0.1785, -0.018, -0.185, 0.1785, 0.009, 0.185, { r: 0.011, crown: 0.005, step: 0.02, ny: 4, uv: [0.4, 0.4], uvOff: [0.5, 0.5], fn: (x, y, z) => { const q = Math.max(0, Math.hypot(Math.max(0, Math.abs(x) - 0.115), Math.max(0, -z - 0.12)) - 0.065), l = Math.hypot(Math.max(0, Math.abs(x) - 0.115), Math.max(0, -z - 0.12)) || 1; return [x - Math.sign(x) * q * Math.max(0, Math.abs(x) - 0.115) / l, y + (y > 0 ? 0.0016 * pw(x * 9, z * 9) : 0), z + q * Math.max(0, -z - 0.12) / l]; } });
  b.pop();
  b.solid(-0.16, 0, -0.16, 0.16, 0.77, 0.18);                                              // (less than it is: between the two chairs one goes sideways, brushing past them)
  b.pop();
}

/* the second folding chair, folded flat and stood in the gap between the bed and the wardrobe, on its feet, leaning against the wardrobe's side: one leg, a
   strip of its back and of its seat look out past the wardrobe (IMG_4527, IMG_4539, which give the same heights: its bend at 0.95 m, the pad's foot at
   0.72, the seat's round front just under it, turned up, the seat's hinge at 0.31, the two rails at 0.21 and 0.17) */
function foldedChair(b, m) {
  const xc = 0.402, zf = 2.352, lean = 0.1, w = 0.205, F = m.enamel, at = (u, y, d = 0) => [xc + u, y, zf + lean * y + d];
  tube(b, F, [at(-w, 0.02), at(-w, 0.95), at(w, 0.95), at(w, 0.02)], 0.0125, { bend: 0.15, step: 0.018, radial: 12, caps: false });
  for (const s of [-1, 1]) { tube(b, F, [at(s * (w - 0.026), 0.04, -0.02), at(s * (w - 0.026), 0.5, -0.02)], 0.0115, { seg: 1, radial: 10 }); for (const [u, d] of [[w, 0], [w - 0.026, -0.02]]) b.cyl(m.dark, ...at(s * u, 0, d), 0.0165, 0.032, { seg: 14, r2: 0.0145 }); b.cyl(m.black, ...at(s * (w + 0.007), 0.47, 0.002), 0.0065, 0.006, { rz: s * -90, seg: 10 }); }
  tube(b, F, [at(-w, 0.212), at(w, 0.212)], 0.007, { caps: false, seg: 1 }); tube(b, F, [at(-w + 0.026, 0.172, -0.02), at(w - 0.026, 0.172, -0.02)], 0.007, { caps: false, seg: 1 });
  /* its back: a sheet of vinyl in the bend, hollowed; the seat: a steel rim round at its front, now its head, the pad on it */
  shell(b, m.vinyl, (u, t) => { const s = u * 2 - 1, top = 0.945 - 0.1 * Math.pow(Math.max(0, (Math.abs(s) - 0.42) / 0.58), 2.2), bot = 0.745 - 0.024 * s * s, y = bot + (top - bot) * t, q = at(s * w * 0.985, y); q[2] -= 0.02 * (1 - s * s); return q; }, 0.018, 20, 10, { rim: 0.09, uv: [0.4, 0.4] });
  const seat = (g, y0, y1, r, rb) => { const p = [], arc = (cx, cy, a0, q) => { for (let k = 0; k <= 7; k++) { const a = a0 + Math.PI / 2 * k / 7; p.push([xc + cx + Math.cos(a) * q, cy + Math.sin(a) * q]); } }; arc(g - r, y1 - r, 0, r); arc(-g + r, y1 - r, Math.PI / 2, r); arc(-g + rb, y0 + rb, Math.PI, rb); arc(g - rb, y0 + rb, Math.PI * 1.5, rb); return p; };
  plate(b, m.enamel, seat(0.185, 0.305, 0.722, 0.085, 0.03), 'z', zf - 0.006, zf + 0.014, { bevel: 0.005, lean }); plate(b, m.vinyl, seat(0.176, 0.314, 0.713, 0.08, 0.026), 'z', zf + 0.012, zf + 0.036, { bevel: 0.009, lean, uv: [0.4, 0.4] });
}

/* the black chair with silver legs, measured in IMG_4539 (its two sides agree to a few millimetres) and set beside IMG_4522, IMG_4526 and IMG_4527: the rear tubes run straight from the floor to a hand's breadth over the
   seat, leaning forward, and bend back there into the back; the seat one moulded sheet, a little higher in front, a flange down its sides, its front rolled down between the front legs, a cast bracket under each rear corner; the
   back one sheet too, hollowed, drawn round the tubes at its sides, a slot let into it from each side with the tube bare in it */
function blackChair(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  const S = m.silver, B = m.blackPlastic, w = 0.196, post = y => y < 0.527 ? 0.222 - 0.0825 * y : 0.1785 + (y - 0.527) * 0.25;
  for (const s of [-1, 1]) {
    tube(b, S, [[s * w, 0.004, -0.2215], [s * w, 0.42, -0.1935]], 0.0115, { caps: false, seg: 1, radial: 14 });
    tube(b, S, [[s * w, 0.004, 0.2217], [s * w, 0.527, 0.1785], [s * w, 0.758, post(0.758)]], 0.0115, { bend: 0.032, radial: 14, step: 0.02, caps: false });
    tube(b, B, [[s * w, 0.7535, post(0.7535)], [s * w, 0.7625, post(0.7625)]], 0.0142, { seg: 1, radial: 16, flat: 0.12 });          // (the sleeve shut at its head)
    for (const z of [-0.2218, 0.222]) b.cyl(m.dark, s * w, 0, z, 0.0108, 0.0045, { seg: 14 });
    rbox(b, S, s * w - (s > 0 ? 0.034 : -0.006), 0.4, 0.142, s * w + (s > 0 ? -0.006 : 0.034), 0.423, 0.184, 0.005, { seg: 2 });
  }
  /* the seat: along it (from behind, over the front and down), across it (up one flange, over, down the other) */
  const HW = 0.2, FL = 0.019, r = 0.008, R = 0.042, path = q => { if (q < 0.336) { const z = 0.176 - q, k = q / 0.336; return [z, 0.4295 + 0.0755 * q * (1 - 0.1 * k), 0, 1]; } const a = Math.min(Math.PI / 2, (q - 0.336) / R), d = Math.max(0, q - 0.336 - R * Math.PI / 2), y0 = 0.4295 + 0.0755 * 0.336 * 0.9; return [-0.16 - R * Math.sin(a), y0 - R * (1 - Math.cos(a)) - d, -Math.sin(a), Math.cos(a)]; };
  const over = q => { const t = Math.abs(q) - (HW - r), g = Math.sign(q); if (t <= 0) return [q, 0]; const a = Math.min(Math.PI / 2, t / r); return [g * (HW - r + r * Math.sin(a)), r * (1 - Math.cos(a)) + Math.max(0, t - r * Math.PI / 2)]; }, end = HW - r + r * Math.PI / 2 + FL - r;
  const half = [0.05, 0.1, 0.145, 0.175, HW - r, HW - r + 0.0042, HW - r + 0.0084, HW - r + r * Math.PI / 2, HW - r + r * Math.PI / 2 + 0.005, end], us = [...half.map(k => -k).reverse(), 0, ...half], vs = [0, 0.004, 0.03, 0.07, 0.115, 0.16, 0.205, 0.25, 0.29, 0.318, 0.336, ...[1, 2, 3, 4, 5, 6].map(k => 0.336 + R * Math.PI / 12 * k), 0.336 + R * Math.PI / 2 + 0.0105];
  sheet(b, B, (u, v) => { const [z, y, nz, ny] = path(v), [x, d] = over(u), k = d + 0.0055 * (1 - (x / HW) ** 2) * Math.min(1, v / 0.06, Math.max(0, (0.37 - v) / 0.12)); return [x, y - ny * k, z - nz * k]; }, 0.0038, us, vs);
  b.solid(-0.16, 0, -0.17, 0.16, 0.77, 0.18);
  /* the back: across it as far as the tubes and round them, up it from edge to edge; the slots' inner corners round */
  const q0 = 0.1945, Y0 = 0.604, Y1 = 0.7645, N0 = 0.667, N1 = 0.704, XS = 0.128, rn = 0.009, rs = 0.0146, ys = [Y0, Y0 + 0.003, 0.622, 0.642, 0.658, N0, ...[0.0012, 0.0035, 0.007, 0.0105].map(k => N0 + k), (N0 + N1) / 2, ...[0.0105, 0.007, 0.0035, 0.0012].map(k => N1 - k), N1, 0.713, 0.73, 0.748, Y1 - 0.003, Y1], xh = [0.03, 0.06, 0.09, 0.112, XS, XS + rn + 0.004, 0.158, 0.176, q0, ...[1, 2, 3, 4, 5, 6, 7, 8].map(k => q0 + rs * k * 0.5)], xs = [...xh.map(k => -k).reverse(), 0, ...xh];
  sheet(b, B, (u, y) => { const a = Math.abs(u), g = Math.sign(u), z = post(y); if (a <= q0) { const k = Math.min(1, a / 0.186); return [u, y, z - rs + 0.035 * (1 - k * k) ** 1.25]; } const t = (a - q0) / rs; return [g * (q0 + rs * Math.sin(t)), y, z - rs * Math.cos(t)]; }, 0.0042, xs, ys,
    { keep: (u, y) => !(Math.abs(u) > XS && y > N0 && y < N1), at: (u, y) => { if (y < N0 || y > N1 || Math.abs(Math.abs(u) - XS) > 1e-6) return [u, y]; const d = Math.min(y - N0, N1 - y); return [Math.sign(u) * (XS + (d < rn ? rn - Math.sqrt(rn * rn - (rn - d) ** 2) : 0)), y]; } });
  b.pop();
}
