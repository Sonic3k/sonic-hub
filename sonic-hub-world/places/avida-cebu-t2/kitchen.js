/* The kitchenette at the end of the room, as IMG_4523 shows it (19/11/2020, from the window end), its parts measured on
   that picture: cream-white cupboards under a black top in an L. Along the end wall a drawer over a door; across the
   corner, on the slant, two doors under the steel sink; back along the left wall two narrow doors, then a black table
   leaf on hinges before a plain panel to the floor. The kickboards are flush with the doors. The top is polished black
   with a pale edge under it on the straight runs, a thick rounded black edge on the slant, and an aluminium strip along
   the walls. Over it: a cupboard with the microwave on an open shelf under its one short door, two tall doors, one on
   the slant, one on the left wall, and a cupboard of two doors a little proud over the slim black hood, whose front
   slopes; above them the wall itself goes on to the ceiling. The little dark grey fridge of two doors stands at the end of the run, a round magnet on it. On the counters
   what he had there: a blue basket in the corner behind the tap with a steel pot, a black pan and a turquoise one in
   it, a green board standing behind it across the corner, the knife block, the black kettle, the white rice cooker by a
   black cooker; and round the sink what one noon's picture shows (IMG_4549, 23/11): his lunch from outside at its left —
   a foam box of rice, a fried egg and meat in its white bag, the cup of soup before the basin — a big bottle of water, a
   white bowl, the violet hand wash, a yellow sponge, the blue dish soap. Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { rbox, soft, tube, lathe, slab, card, cloth, hexa, normalTex, atlasUV, named } from './shapes.js';
import { M, canvasTex, rng } from '../../engine/tex.js';
import { PRINTS } from './tech.js';

const { DK, KITCHEN: K } = P;
const D = Math.PI / 180;

/** a point of a frame turned ry degrees (as the builder turns) about (x, z), at (lx, lz) in it */
const turn = (x, z, ry, lx, lz) => { const a = -ry * D, c = Math.cos(a), s = Math.sin(a); return [x + c * lx + s * lz, z - s * lx + c * lz]; };

/** the blue basket's side: slots in rows · 0.3 m × 0.115 m */
function basketTex() {
  return canvasTex(256, 96, (g, w, h) => {
    g.fillStyle = '#1f86bd'; g.fillRect(0, 0, w, h); const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(255,255,255,0.14)'); gr.addColorStop(1, 'rgba(0,0,0,0.2)'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#0d3148'; for (const y of [20, 56]) for (let x = 6; x < w - 6; x += 9) g.fillRect(x, y, 4.6, 27);
    g.fillStyle = '#2b9ad2'; g.fillRect(0, 0, w, 9); g.fillRect(0, 49, w, 4);
  });
}

/** the table leaf at the counter's end: it hung down the evening he came (IMG_4523, IMG_4527); from the first days on it stood up on its bracket, a table by the
 *  counter (IMG_4535, 21/11; IMG_4539, 22/11; IMG_5119 to IMG_5121, 4/3) */
export const LEAF = { x0: K.retX + 0.022, x1: K.retX + 0.56, y: K.top - 0.01, z0: K.leaf[0], z1: K.leaf[1] };
export function buildLeaf(b, up) {
  const wood = M.plain('#242523', 0.42), steel = M.plain('#c9cbcc', 0.28, 0.9), rx = K.retX, fx = rx - 0.012, { y, z0, z1, x1: far } = LEAF, z = (z0 + z1) / 2;
  if (!up) {                                                                               // (hanging, it is in nobody's way: a hand's breadth off the counter)
    const black = M.plain('#17191d', 0.42), pale = M.plain('#efece4', 0.45), slot = M.plain('#1c1a18', 0.8), scuff = M.plain('#54534f', 0.8), face = rx + 0.0463;
    rbox(b, black, rx + 0.003, 0.199, z0, rx + 0.046, 0.808, z1, 0.004);
    /* the two white hinge blocks it hangs from, under the worktop's edge, a slot in each; the scratches on it, most of them running one way (IMG_4521, IMG_4527) */
    for (const q of [3.71, 3.358]) { rbox(b, pale, rx - 0.02, 0.804, q - 0.017, rx + 0.013, 0.8225, q + 0.017, 0.002); b.box(slot, rx + 0.0125, 0.8145, q - 0.0085, rx + 0.0134, 0.8205, q + 0.0085, { cast: false }); }
    for (const [a, h, c, k, r] of [[3.655, 0.585, 3.612, 0.628, 0.0007], [3.6, 0.6, 3.578, 0.618, 0.0011], [3.607, 0.607, 3.59, 0.622, 0.0009], [3.572, 0.588, 3.56, 0.6, 0.0008], [3.628, 0.497, 3.6, 0.511, 0.0017], [3.618, 0.488, 3.606, 0.495, 0.0014], [3.664, 0.478, 3.655, 0.486, 0.0012], [3.628, 0.452, 3.605, 0.466, 0.0008], [3.635, 0.628, 3.627, 0.638, 0.0007], [3.618, 0.783, 3.616, 0.785, 0.0016], [3.43, 0.667, 3.4285, 0.669, 0.0014]]) tube(b, scuff, [[face - 0.0002, h, a], [face - 0.0002, k, c]], r * 0.8, { seg: 1, radial: 5, flat: 1, cast: false });
    return;
  }
  rbox(b, wood, rx + 0.022, y - 0.044, z0, far, y, z1, 0.004, { rz: -1.5 }); for (const s of [-0.17, 0.17]) { rbox(b, steel, rx + 0.03, y - 0.052, z + s - 0.01, rx + 0.4, y - 0.0445, z + s + 0.01, 0.002); tube(b, steel, [[fx + 0.006, 0.5, z + s], [rx + 0.37, y - 0.055, z + s]], 0.007, { seg: 1, radial: 8 }); }
  b.solid(rx, y - 0.052, z0, far, y, z1);
}
const std_ = o => new THREE.MeshStandardMaterial(o);

/** the round magnet on the fridge's door, a ribbon across it wider than it is (IMG_4523) · 6.6 cm */
function badge(b, prints, x, y, z) {
  const R = 0.031, w = 0.036, y0 = -0.0045, y1 = 0.0035, s = new THREE.Shape(), a0 = Math.asin(y0 / R), a1 = Math.asin(y1 / R);
  s.moveTo(w, y1); s.lineTo(R * Math.cos(a1), y1); s.absarc(0, 0, R, a1, Math.PI - a1, false); s.lineTo(-w, y1); s.lineTo(-w, y0); s.lineTo(-R * Math.cos(a0), y0); s.absarc(0, 0, R, Math.PI - a0, Math.PI * 2 + a0, false); s.lineTo(w, y0); s.closePath();
  const g = new THREE.ShapeGeometry(s, 20), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, 0.5 + p.getX(i) / 0.074, 0.5 + p.getY(i) / 0.074);
  atlasUV(g, PRINTS.fridge); g.rotateY(Math.PI); g.translate(x, y, z); b.geo(prints, g, { cast: false });
}

/** now.food: what stood by the sink in the phase the room is in (phases.js) */
export function buildKitchen(b, prints, now) {
  const std = std_;
  const pebble = normalTex(128, (g, w, h) => { const R = rng(33); for (let i = 0; i < 1500; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '255,255,255' : '0,0,0'},0.45)`; g.beginPath(); g.arc(R() * w, R() * h, 0.8 + R() * 1.4, 0, 7); g.fill(); } }, 1.0, { blur: 1 });
  const m = named({
    white: M.plain('#f1ede5', 0.4), kick: M.plain('#c6ba9a', 0.55), kickPale: M.plain('#dbd4c4', 0.5), side: M.plain('#cbc6b2', 0.6), gap: M.plain('#6d675c', 0.8), counter: std({ color: '#161718', roughness: 0.09 }), slope: std({ color: '#222324', roughness: 0.36, normalMap: pebble, normalScale: new THREE.Vector2(0.35, 0.35) }), edge: M.plain('#e9e4d8', 0.45),
    alu: M.plain('#a4a8aa', 0.35, 0.6), aluLight: M.plain('#dcdedd', 0.35, 0.4), steel: M.plain('#c9cbcc', 0.28, 0.9), bar: M.plain('#bdb7ab', 0.36, 0.45), sink: M.plain('#b7babb', 0.3, 0.75), sinkWall: M.plain('#8b8f91', 0.32, 0.7), dark: M.plain('#2a2c2d', 0.35, 0.5),
    fridge: M.plain('#6a6965', 0.34, 0.4), fridgeSide: M.plain('#3a3b3a', 0.5, 0.2), fridgeTrim: M.plain('#8d8f8d', 0.32, 0.6), fridgeTop: M.plain('#9a9c9e', 0.4, 0.2), grip: M.plain('#232424', 0.5), hood: M.plain('#242528', 0.32, 0.2), hoodFace: std({ color: '#3c3e41', roughness: 0.16, metalness: 0.4 }),
    basket: std({ map: basketTex(), roughness: 0.42 }), basketRim: M.plain('#1b77ab', 0.42), pan: M.plain('#28282a', 0.3), turq: M.plain('#62c4c6', 0.28), pot: M.plain('#c3c5c6', 0.24, 0.85), green: M.plain('#8fb82a', 0.45), block: M.wood('#b07a42', 0.5, 3),
    knife: M.plain('#262626', 0.38), kettle: M.plain('#242426', 0.22, 0.1), rice: M.plain('#dfe0df', 0.3), grey: M.plain('#8e8f8c', 0.4), key: M.plain('#2f3032', 0.4), glass: M.plain('#0c0c0d', 0.12), plate: M.plain('#f3f3f0', 0.28),
    cord: M.plain('#262626', 0.6), foam: M.plain('#f4f3ee', 0.85), rice2: M.plain('#f2efe6', 0.9), egg: M.plain('#f6f0dc', 0.6), yolk: M.plain('#f2b632', 0.5), meat: M.plain('#5a2a17', 0.7), meatPale: M.plain('#a98a68', 0.75),
    cup: M.plain('#ece8de', 0.6), soup: M.plain('#b5562a', 0.3), soap: M.plain('#1f6fb8', 0.2), soapCap: M.plain('#e9e9e6', 0.4), sponge: M.plain('#e3d420', 0.9), spongeBlue: M.plain('#2a7f9c', 0.9), wash: M.plain('#4a4392', 0.25), washLabel: M.plain('#3b2d6a', 0.4), washPale: M.plain('#d9cfe9', 0.5),
    tissue: M.plain('#f4f3ef', 0.95), pet: std({ color: '#dfe9ee', roughness: 0.08, transparent: true, opacity: 0.3, depthWrite: false }), bag: std({ color: '#f3f5f6', roughness: 0.4, transparent: true, opacity: 0.72, side: THREE.DoubleSide }), petCap: M.plain('#2e58b8', 0.4),
    clearBag: (() => { const c = std({ color: '#f2f4f6', roughness: 0.25, transparent: true, opacity: 0.45, depthWrite: false, side: THREE.DoubleSide }); c.userData.noCast = true; c.userData.order = 2; c.userData.noBake = true; return c; })(),
  });
  const top = K.top, d = K.depth, wx = K.wall, rx = K.retX, rz = K.ret, [cz, cx] = K.slant, ck = K.kick, dt = 0.018, th = 0.038;
  const fz = DK - d + 0.012, fx = rx - 0.012;                                             // the faces of the doors: on the end run, on the return
  /** an upright prism over a footprint of (x, z) points, from y0 to y1 */
  const prism = (mat, pts, y0, y1, o = {}) => {
    const g = new THREE.ExtrudeGeometry(new THREE.Shape(pts.map(([x, z]) => new THREE.Vector2(x, z))), { depth: y1 - y0, bevelEnabled: false });
    g.rotateX(Math.PI / 2); g.translate(0, y1, 0); b.geo(mat, g, o);
  };
  /** a bar handle: a steel bar standing off a door on two posts set in from its ends, from a to c (points on the door),
   *  off by `out` (a vector) */
  const bar = (a, c, out) => {
    const at = (t, k) => [0, 1, 2].map(i => a[i] + (c[i] - a[i]) * t + out[i] * k);
    tube(b, m.bar, [at(0, 1), at(1, 1)], 0.0052, { seg: 1, radial: 10 });
    for (const t of [0.17, 0.83]) tube(b, m.bar, [at(t, 0), at(t, 1)], 0.0038, { seg: 1, radial: 7, caps: false });
  };
  const ty = top - th - 0.004;                                                              // the doors' heads
  /* the carcasses, a dark gap showing between the doors; the plain end towards the window, grey-beige */
  b.box(m.gap, 0.002, 0.004, rz + 0.012, fx - dt, top - th, cz);
  prism(m.gap, [[0.002, cz], [fx - dt, cz], [cx - 0.004, fz + dt], [cx, DK], [0.002, DK]], 0.004, top - th);
  b.box(m.gap, cx, 0.004, fz + dt, K.run - 0.012, top - th, DK);
  b.box(m.side, 0, 0, rz, fx - dt, top - th, rz + 0.016); b.box(m.side, K.run - 0.016, 0, fz + dt, K.run, top - th, DK);
  b.solid(0, 0, rz, rx, top, DK); b.solid(0, 0, DK - d, K.run, top, DK);
  /* the end run: a drawer over a door, the kickboard */
  rbox(b, m.white, cx + 0.001, K.drawer + 0.002, fz, K.run - 0.002, ty, fz + dt, 0.0015); rbox(b, m.white, cx + 0.001, ck + 0.002, fz, K.run - 0.002, K.drawer - 0.002, fz + dt, 0.0015);
  rbox(b, m.kick, cx + 0.002, 0.002, fz + 0.004, K.run - 0.002, ck - 0.001, fz + 0.018, 0.001);
  { const mx = (cx + K.run) / 2; bar([mx - 0.076, 0.73, fz], [mx + 0.076, 0.73, fz], [0, 0, -0.032]); } bar([cx + 0.036, 0.455, fz], [cx + 0.036, 0.604, fz], [0, 0, -0.032]);
  /* the slant: two doors side by side, their handles together */
  const A = [fx, cz], C = [cx, fz], sl = Math.hypot(C[0] - A[0], C[1] - A[1]), slant = Math.atan2(C[1] - A[1], C[0] - A[0]) / D, ux = Math.cos(slant * D), uz = Math.sin(slant * D);
  b.push(A[0], 0, A[1], slant);                                                            // local x along the slant from the return, local −z out into the room
  rbox(b, m.white, 0.001, ck + 0.002, 0, sl / 2 - 0.001, ty, dt, 0.0015); rbox(b, m.white, sl / 2 + 0.001, ck + 0.002, 0, sl - 0.001, ty, dt, 0.0015);
  rbox(b, m.kick, 0.0, 0.002, 0.004, sl + 0.002, ck - 0.001, 0.018, 0.001);
  for (const s of [-0.036, 0.036]) bar([sl / 2 + s, 0.625, 0], [sl / 2 + s, 0.79, 0], [0, 0, -0.032]);
  b.pop();
  /* the return: two narrow doors, then the plain panel down to the floor, on it the hinges of the leaf (buildLeaf) */
  const zs = (K.panel + cz) / 2;
  rbox(b, m.white, fx - dt, ck + 0.002, zs + 0.001, fx, ty, cz - 0.001, 0.0015); rbox(b, m.white, fx - dt, ck + 0.002, K.panel + 0.003, fx, ty, zs - 0.0015, 0.0015);
  rbox(b, m.kickPale, fx - 0.018, 0.002, K.panel + 0.002, fx - 0.004, ck - 0.001, cz - 0.002, 0.001);          // (this one paler than the other two: IMG_4523)
  rbox(b, m.white, fx - dt, 0.002, rz + 0.002, fx, ty, K.panel - 0.001, 0.0015);
  for (const s of [-0.041, 0.041]) bar([fx, 0.631, zs + s], [fx, 0.785, zs + s], [0.032, 0, 0]);
  for (const z of [K.leaf[0] + 0.04, K.leaf[1] - 0.04]) { rbox(b, m.steel, rx - 0.012, top - 0.062, z - 0.018, rx + 0.012, top - 0.04, z + 0.018, 0.002); }

  /* the top: on the straight runs polished black with the pale board under it; on the slant matt and pebbled, with a thick
     round nose; a hole for the sink; the aluminium strip along the walls */
  const N = [-uz, ux], mid = sl * 0.48, S = { x: A[0] + ux * mid + N[0] * 0.305, z: A[1] + uz * mid + N[1] * 0.305, ry: slant, w: 0.39, d: 0.34 };   // the basin's middle, 0.3 m in from the slant's front
  const hole = [[-S.w / 2, -S.d / 2], [S.w / 2, -S.d / 2], [S.w / 2, S.d / 2], [-S.w / 2, S.d / 2]].map(([a, c]) => turn(S.x, S.z, S.ry, a, c));
  slab(b, m.counter, [[0, rz], [rx, rz], [rx, cz], [0, cz]], top - 0.012, top, { bevel: 0.002, bseg: 2 });
  slab(b, m.counter, [[cx, DK - d], [K.run + 0.004, DK - d], [K.run + 0.004, DK], [cx, DK]], top - 0.012, top, { bevel: 0.002, bseg: 2 });
  slab(b, m.slope, [[0, cz + 0.001], [rx, cz + 0.001], [cx - 0.001, DK - d], [cx - 0.001, DK], [0, DK]], top - 0.012, top - 0.0005, { holes: [hole], uv: [0.06, 0.06] });
  rbox(b, m.edge, fx - 0.03, top - th, rz + 0.001, rx - 0.003, top - 0.0125, cz, 0.002); rbox(b, m.edge, cx, top - th, DK - d + 0.003, K.run + 0.002, top - 0.0125, fz + 0.03, 0.002); rbox(b, m.edge, 0, top - th, rz + 0.001, fx, top - 0.0125, rz + 0.02, 0.002);
  tube(b, m.slope, [[rx - 0.001, top - 0.02, cz + 0.001], [cx - 0.002, top - 0.02, DK - d + 0.001]], 0.0195, { seg: 1, radial: 16 });
  rbox(b, m.alu, wx, top, rz + 0.01, wx + 0.014, top + 0.032, DK, 0.002); rbox(b, m.alu, 0, top, DK - 0.014, K.run, top + 0.032, DK, 0.002);
  b.box(m.aluLight, wx + 0.0142, top + 0.004, rz + 0.01, wx + 0.0148, top + 0.011, DK - 0.014, { cast: false }); b.box(m.aluLight, 1.1, top + 0.001, DK - 0.03, K.run, top + 0.024, DK - 0.0135, { cast: false });

  /* the sink: a steel sheet round a basin with round corners, a ledge behind it for the tap; the tap with its swan's
     neck, a plain lever (local: x along the slant towards the end wall, z into the corner) */
  b.push(S.x, top, S.z, S.ry);
  const iw = S.w / 2, id = S.d / 2, rr = (w, dd, r, c = 0) => { const p = []; for (const [sx, sz, a0] of [[1, 1, 0], [-1, 1, 90], [-1, -1, 180], [1, -1, 270]]) for (let k = 0; k <= 5; k++) { const a = (a0 + k * 18) * D; p.push([sx * (w - r) + Math.cos(a) * r, c + sz * (dd - r) + Math.sin(a) * r]); } return p; };
  const deep = 0.155, wall = rr(iw - 0.004, id - 0.004, 0.055), floor = rr(iw - 0.028, id - 0.028, 0.05), n = wall.length;
  slab(b, m.sink, rr(iw + 0.035, id + 0.075, 0.03, 0.04), 0.0, 0.0032, { holes: [wall.slice().reverse()], bevel: 0.0013 });
  cloth(b, m.sinkWall, (s, t) => { const k = Math.round(s * n) % n, w = wall[k], e = floor[k], a = Math.pow(t, 3.2); return [w[0] + (e[0] - w[0]) * a, 0.002 - deep * (1 - Math.pow(1 - t, 1.35)), w[1] + (e[1] - w[1]) * a]; }, n, 9, {});
  slab(b, m.sinkWall, floor, -deep - 0.003, -deep + 0.0012, {});
  lathe(b, m.steel, [[0.055, 0.002], [0.052, 0.005], [0.034, 0.004], [0.03, 0.0015], [0.001, 0.0015]], 0.05, -deep + 0.001, -0.08, { seg: 24 }); b.cyl(m.dark, 0.05, -deep + 0.0028, -0.08, 0.028, 0.0008, { seg: 18, cast: false });
  const tz = id + 0.072;
  lathe(b, m.steel, [[0.001, 0.016], [0.02, 0.015], [0.026, 0.008], [0.029, 0.0]], 0.0, 0.003, tz, { seg: 20 }); b.cyl(m.steel, 0.0, 0.012, tz, 0.0145, 0.066, { seg: 16 });
  tube(b, m.steel, [[0.0, 0.07, tz], [0.0, 0.24, tz], [0.004, 0.292, tz - 0.02], [0.012, 0.302, tz - 0.055], [0.018, 0.272, tz - 0.082], [0.02, 0.236, tz - 0.088]], 0.0088, { smooth: true, seg: 30, radial: 12 }); b.cyl(m.steel, 0.02, 0.205, tz - 0.088, 0.0125, 0.034, { seg: 14 });
  tube(b, m.steel, [[0.0, 0.055, tz], [0.036, 0.072, tz + 0.002], [0.064, 0.084, tz + 0.004]], 0.0055, { radial: 8 });
  if (now.food) {          // (the evening he came none of it was there yet: IMG_4523)
  /* on its ledge: the violet hand wash, the yellow sponge by the tap, the blue dish soap behind it */
  soft(b, m.wash, 0.115, 0.004, id + 0.022, 0.19, 0.155, id + 0.07, { r: 0.018, step: 0.016, ny: 7, fn: (x, y, z) => [x * (1 - 0.32 * Math.pow(Math.max(0, y / 0.0755), 3)), y, z * (1 - 0.2 * Math.pow(Math.max(0, y / 0.0755), 3))] });
  rbox(b, m.washLabel, 0.126, 0.055, id + 0.0208, 0.179, 0.118, id + 0.024, 0.001); b.sphere(m.washPale, 0.152, 0.074, id + 0.0212, 0.012, { sz: 0.12, seg: 10 }); b.box(m.washPale, 0.134, 0.1, id + 0.0203, 0.171, 0.108, id + 0.0212, { cast: false });
  b.cyl(m.soapCap, 0.152, 0.152, id + 0.046, 0.012, 0.022, { seg: 14 }); tube(b, m.soapCap, [[0.152, 0.17, id + 0.046], [0.152, 0.193, id + 0.046], [0.152, 0.193, id + 0.018]], 0.0052, { bend: 0.006, radial: 8 });
  rbox(b, m.spongeBlue, -0.098, 0.005, tz - 0.026, -0.022, 0.012, tz + 0.022, 0.003); rbox(b, m.sponge, -0.098, 0.012, tz - 0.026, -0.022, 0.038, tz + 0.022, 0.005);
  soft(b, m.soap, -0.185, 0, tz + 0.026, -0.115, 0.165, tz + 0.066, { r: 0.016, step: 0.02, ny: 6, fn: (x, y, z) => [x * (1 - 0.3 * Math.max(0, y / 0.08 - 0.5)), y, z] }); b.cyl(m.soapCap, -0.15, 0.162, tz + 0.046, 0.011, 0.024, { seg: 12 });
  }

  /* the corner behind the tap: the blue basket set across it, its sides slotted, in it a black pan, a steel pot on its
     side and a turquoise pan upside down; the green board standing behind it from wall to wall */
  b.pop();
  const [Bx, Bz] = turn(S.x, S.z, S.ry, -0.06, 0.55);
  b.push(Bx, top, Bz, slant);
  const bw = 0.2, bd = 0.118, bh = 0.115, tp = (x, z, y) => [x * (0.9 + 0.1 * y / bh), 0.004 + y, z * (0.86 + 0.14 * y / bh)];
  for (const [ax, az, ex, ez, u] of [[-bw, -bd, bw, -bd, 1.33], [bw, -bd, bw, bd, 0.78], [bw, bd, -bw, bd, 1.33], [-bw, bd, -bw, -bd, 0.78]]) for (const k of [1, 0.982]) cloth(b, m.basket, (s, t) => { const p = tp(ax + (ex - ax) * s, az + (ez - az) * s, t * bh); return [p[0] * k, p[1], p[2] * k]; }, 6, 1, { U: u, flip: k === 1 });
  b.box(m.basketRim, -bw * 0.9, 0.002, -bd * 0.86, bw * 0.9, 0.01, bd * 0.86);
  tube(b, m.basketRim, [[0, bh + 0.004, -bd], [bw, bh + 0.004, -bd], [bw, bh + 0.004, bd], [-bw, bh + 0.004, bd], [-bw, bh + 0.004, -bd], [0, bh + 0.004, -bd]], 0.0055, { bend: 0.03, caps: false, radial: 7 });
  lathe(b, m.pan, [[0.001, 0.0], [0.1, 0.0], [0.13, 0.032], [0.134, 0.034], [0.13, 0.026], [0.1, -0.006], [0.001, -0.006]], 0.03, bh + 0.002, 0.0, { seg: 34, rx: -9, rz: 5 });
  lathe(b, m.turq, [[0.001, 0.056], [0.062, 0.054], [0.1, 0.04], [0.13, 0.012], [0.136, 0.0], [0.131, 0.0], [0.09, 0.034], [0.001, 0.046]], -0.04, bh + 0.03, 0.012, { seg: 38, rx: -10, rz: 11 }); tube(b, m.pan, [[-0.165, bh + 0.055, 0.012], [-0.205, bh + 0.065, 0.014]], 0.007, { r2: 0.0085 });
  lathe(b, m.pot, [[0.001, 0.0], [0.082, 0.0], [0.088, 0.006], [0.09, 0.1], [0.095, 0.104], [0.09, 0.105], [0.085, 0.1], [0.084, 0.01], [0.001, 0.006]], 0.115, bh + 0.035, 0.045, { seg: 36, rx: 58, rz: 34 });
  b.pop();
  {
    /* the board, its slot near its head; both its edges on the walls */
    const gap = 0.115, s2 = gap * (Math.abs(ux / uz) + Math.abs(uz / ux)) / 2, bc = [wx + s2 * ux, DK - s2 * uz], hw = 0.118, H2 = 0.325, r = 0.02;
    b.push(bc[0] + 0.02, top, bc[1] - 0.012, slant);
    const sh = new THREE.Shape(); sh.moveTo(-hw + r, 0); sh.lineTo(hw - r, 0); sh.quadraticCurveTo(hw, 0, hw, r); sh.lineTo(hw, H2 - r); sh.quadraticCurveTo(hw, H2, hw - r, H2); sh.lineTo(-hw + r, H2); sh.quadraticCurveTo(-hw, H2, -hw, H2 - r); sh.lineTo(-hw, r); sh.quadraticCurveTo(-hw, 0, -hw + r, 0);
    const sl2 = new THREE.Path(), sy = H2 - 0.045, sw = 0.05, sr = 0.0125; sl2.absarc(-sw, sy, sr, Math.PI / 2, Math.PI * 1.5, false); sl2.absarc(sw, sy, sr, -Math.PI / 2, Math.PI / 2, false); sl2.closePath(); sh.holes.push(sl2);
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.007, bevelEnabled: true, bevelThickness: 0.0015, bevelSize: 0.0015, bevelOffset: -0.0015, bevelSegments: 2, curveSegments: 8 }); g.translate(0, 0.002, -0.005); b.geo(m.green, g);
    b.pop();
  }
  /* the knife block, wider at its foot, its knives' handles standing out of it; */
  b.push(wx + 0.09, top, 4.925, 84);
  { const g = new THREE.BoxGeometry(0.1, 0.2, 0.13, 1, 1, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = (p.getY(i) + 0.1) / 0.2; p.setXYZ(i, p.getX(i) * (1.16 - 0.3 * k), p.getY(i) + 0.1 + (p.getZ(i) < 0 ? -0.02 * k : 0.012 * k), p.getZ(i) * (1.05 - 0.25 * k) + 0.02 * k); } g.computeVertexNormals(); b.geo(m.block, g); }
  for (const [x, z, l, w] of [[-0.03, -0.022, 0.125, 0.016], [-0.009, -0.024, 0.13, 0.017], [0.012, -0.022, 0.13, 0.016], [0.031, -0.018, 0.12, 0.014], [-0.02, 0.022, 0.12, 0.014], [0.002, 0.024, 0.125, 0.015], [0.024, 0.024, 0.11, 0.014]]) { rbox(b, m.knife, x - w / 2, 0.185, z - 0.009 + 0.012, x + w / 2, 0.195 + l, z + 0.009 + 0.012, 0.005, { rx: 5 }); b.cyl(m.steel, x, 0.198 + l * 0.35, z + 0.0015, 0.0022, 0.002, { rx: -90, seg: 8, cast: false }); }
  b.pop();

  /* the black kettle on its stand, spout towards the corner, its lead in a coil; the white rice cooker, its black rim, the
     panel on its front; the black cooker at the counter's end */
  const kx = 0.33, kz = 4.14;
  lathe(b, m.kettle, [[0.001, 0], [0.083, 0], [0.085, 0.014], [0.001, 0.016]], kx, top, kz, { seg: 30 });
  lathe(b, m.kettle, [[0.001, 0.016], [0.076, 0.016], [0.079, 0.026], [0.072, 0.12], [0.067, 0.2], [0.064, 0.216], [0.052, 0.236], [0.03, 0.246], [0.001, 0.249]], kx, top, kz, { seg: 32 });
  { const g = new THREE.ConeGeometry(0.03, 0.075, 4, 1); g.rotateZ(Math.PI); g.rotateY(Math.PI / 4); g.translate(0, 0.176, 0.055); b.push(kx, top, kz, 0); b.geo(m.kettle, g); b.pop(); }
  tube(b, m.kettle, [[kx + 0.012, top + 0.226, kz - 0.05], [kx + 0.012, top + 0.232, kz - 0.095], [kx + 0.012, top + 0.19, kz - 0.118], [kx + 0.012, top + 0.1, kz - 0.112], [kx + 0.012, top + 0.045, kz - 0.078]], 0.0125, { smooth: true, seg: 22, radial: 10 });
  tube(b, m.cord, [[kx - 0.07, top + 0.006, kz + 0.04], [kx + 0.03, top + 0.004, kz + 0.115], [kx + 0.12, top + 0.004, kz + 0.1], [kx + 0.13, top + 0.004, kz + 0.05], [kx + 0.09, top + 0.01, kz + 0.07], [kx + 0.14, top + 0.004, kz + 0.115], [kx + 0.02, top + 0.004, kz + 0.16], [kx - 0.13, top + 0.004, kz + 0.17], [wx + 0.02, top + 0.05, kz + 0.14]], 0.0034, { smooth: true, seg: 60, radial: 6 });
  const ix = 0.307, iz = 3.855, iy = top + (now.hob ? 0 : 0.045), q = ([r, h]) => [r * 0.966, h * 0.885], jar = (mat, prof, o = {}) => lathe(b, mat, prof.map(q), ix, iy, iz, { seg: 36, ...o });
  jar(m.rice, [[0.001, 0.008], [0.1, 0.008], [0.113, 0.02], [0.118, 0.06], [0.118, 0.158], [0.116, 0.164], [0.001, 0.166]]);
  jar(m.pan, [[0.1165, 0.158], [0.121, 0.162], [0.12, 0.172], [0.112, 0.173]]); jar(m.glass, [[0.113, 0.171], [0.1, 0.186], [0.06, 0.2], [0.001, 0.206]], { seg: 32 }); jar(m.pan, [[0.001, 0.231], [0.011, 0.231], [0.014, 0.221], [0.01, 0.207], [0.012, 0.203]], { seg: 16 });
  for (const z of [-1, 1]) rbox(b, m.rice, ix - 0.032, iy + 0.105, iz + z * 0.113 - 0.012, ix + 0.032, iy + 0.118, iz + z * 0.113 + 0.022 * z, 0.006);
  b.push(ix, iy, iz, 4); rbox(b, m.grey, 0.107, 0.035, -0.023, 0.123, 0.101, 0.023, 0.007); b.cyl(m.pan, 0.1225, 0.078, 0.003, 0.0095, 0.003, { rz: -90, seg: 12, cast: false }); rbox(b, m.pan, 0.122, 0.046, -0.007, 0.1255, 0.064, 0.013, 0.002); b.pop();
  if (now.hob) {
    /* the evening he came the cooker lay by itself at the counter's end: a sheet of black glass behind the panel with its keys, the body under it drawn in like a dish, on four feet; its own lead wound up on it (IMG_4521, IMG_4527: how far it reaches to the wall, and that the
       rice cooker stood beside it, is GUESSED) */
    const { x, z, h } = now.hob, A = 0.183, C = 0.1345; b.push(x, top, z, h);
    hexa(b, m.pan, [[-A + 0.006, 0.0375, C - 0.006], [A - 0.006, 0.0375, C - 0.006], [A - 0.006, 0.0375, -C + 0.006], [-A + 0.006, 0.0375, -C + 0.006]], [[-A + 0.045, 0.0085, C - 0.04], [A - 0.045, 0.0085, C - 0.04], [A - 0.045, 0.0085, -C + 0.04], [-A + 0.045, 0.0085, -C + 0.04]]);
    for (const s of [-1, 1]) for (const t of [-1, 1]) b.cyl(m.pan, s * (A - 0.062), 0, t * (C - 0.05), 0.012, 0.0095, { seg: 14 });
    rbox(b, m.pan, -A, 0.0365, -C, A, 0.0455, C, 0.0042); rbox(b, m.glass, -A + 0.007, 0.0445, -C + 0.006, A - 0.1, 0.0488, C - 0.006, 0.0018); rbox(b, m.glass, A - 0.098, 0.0445, -C + 0.006, A - 0.008, 0.0468, C - 0.006, 0.0012);
    for (let k = 0; k < 5; k++) b.cyl(m.key, A - 0.042, 0.0467, -0.08 + k * 0.04, 0.0052, 0.0003, { seg: 16, cast: false }); rbox(b, m.pan, A - 0.083, 0.0465, -0.03, A - 0.06, 0.0472, 0.03, 0.0003, { cast: false });
    const o = 0.0525, lead = (pts, r = 0.0034) => tube(b, m.cord, pts.map(([X, Y, Z]) => [X, o + Y, Z]), r, { smooth: true, step: 0.008, radial: 7 });
    lead([[-0.05, 0.004, 0.075], [-0.128, 0.006, 0.02], [-0.158, 0.007, -0.075], [-0.126, 0.009, -0.112], [-0.046, 0.007, -0.107], [0.01, 0.003, -0.092], [0.028, 0.001, -0.05], [0.036, 0.001, 0.01], [-0.008, 0.006, 0.052], [-0.052, 0.008, 0.066]]);
    lead([[-0.052, 0.012, 0.068], [-0.112, 0.02, 0.038], [-0.144, 0.022, -0.03], [-0.108, 0.017, -0.048], [-0.05, 0.007, -0.02], [-0.03, 0.002, 0.03], [0.006, 0.001, 0.074], [-0.012, 0.001, 0.1], [-0.044, 0.003, 0.094], [-0.052, 0.008, 0.072]]);
    lead([[-0.056, 0.009, 0.074], [-0.125, 0.012, 0.03], [-0.15, 0.013, -0.05], [-0.12, 0.014, -0.095], [-0.05, 0.012, -0.095], [0.002, 0.008, -0.07], [0.018, 0.006, -0.02], [0.012, 0.007, 0.03], [-0.04, 0.012, 0.07]]);
    b.push(-0.052, o + 0.006, 0.077, 24); rbox(b, m.cord, -0.013, -0.004, -0.02, 0.013, 0.016, 0.02, 0.006); for (const s of [-1, 1]) b.box(m.steel, s * 0.0065 - 0.0032, 0.0045, 0.019, s * 0.0065 + 0.0032, 0.006, 0.037, { cast: false }); rbox(b, m.cord, -0.011, 0.0, -0.036, 0.011, 0.012, -0.018, 0.005); b.pop(); b.pop();
  } else {
    /* (under it the cooker: a flat black glass on a black body, a steel edge round it) */
    rbox(b, m.pan, wx + 0.02, top, K.cook[0] + 0.02, 0.38, top + 0.014, K.cook[1] - 0.02, 0.004); rbox(b, m.steel, wx + 0.008, top + 0.012, K.cook[0], 0.396, top + 0.024, K.cook[1], 0.003); rbox(b, m.glass, wx + 0.01, top + 0.024, K.cook[0] + 0.002, 0.394, iy, K.cook[1] - 0.002, 0.005);
  }

  if (now.food === 'lunch') {
  /* his lunch by the sink, on its left as one stands before it (IMG_4549): the foam box open in its white bag, the meat, the
     egg over it, the rice; the cup of soup under its clear lid before the basin; behind, the big bottle of water, the
     white bowl, a tissue crumpled up */
  const [lx, lz] = turn(S.x, S.z, S.ry, 0.36, -0.135);
  b.push(lx, top, lz, slant);
  cloth(b, m.bag, (s, t) => { const a = s * Math.PI * 2, c = Math.cos(a), q = Math.sin(a), r = Math.pow(Math.pow(Math.abs(c), 5) + Math.pow(Math.abs(q), 5), -0.2), w = 1 + 0.16 * Math.sin(a * 5 + 0.6) + 0.1 * Math.sin(a * 11 + 1) + 0.07 * Math.sin(a * 23 + 4 * t), k = Math.sin(Math.PI * Math.min(1, Math.pow(t, 0.8) * 1.02)); return [c * r * (0.088 + 0.088 * t * w), 0.003 + 0.05 * Math.pow(Math.max(0, k), 0.8) * w * (0.75 + 0.35 * Math.sin(a * 3 + 2)), q * r * (0.068 + 0.092 * t * w)]; }, 96, 16, {});
  /* (a tray of foam: its four walls on a slope and its floor; `at` lays it down, or stands it up as the lid) */
  const tray = at => { const q = rr(0.1, 0.08, 0.02), q2 = rr(0.09, 0.07, 0.018), nn = q.length, wall2 = (off, flip) => cloth(b, m.foam, (s, t) => { const k = Math.round(s * nn) % nn; return at([(q2[k][0] + (q[k][0] - q2[k][0]) * t) * off, 0.004 + 0.046 * t, (q2[k][1] + (q[k][1] - q2[k][1]) * t) * off]); }, nn, 3, { flip }); wall2(1, true); wall2(0.955, false); cloth(b, m.foam, (s, t) => { const k = Math.round(s * nn) % nn, o2 = 0.955 + 0.045 * t; return at([q[k][0] * o2, 0.05, q[k][1] * o2]); }, nn, 1, { flip: true });
    const c = (x, y, z) => at([x, y, z]); hexa(b, m.foam, [c(-0.09, 0.009, 0.07), c(0.09, 0.009, 0.07), c(0.09, 0.009, -0.07), c(-0.09, 0.009, -0.07)], [c(-0.09, 0.004, 0.07), c(0.09, 0.004, 0.07), c(0.09, 0.004, -0.07), c(-0.09, 0.004, -0.07)]); };
  tray(p => p);
  { const o = 104 * D, sn = Math.sin(o), cs = Math.cos(o); tray(([x, y, z]) => { const dy = 0.05 - y, dz = z - 0.08; return [-x, 0.052 - dz * sn + dy * cs, 0.082 + dz * cs + dy * sn]; }); }
  soft(b, m.rice2, -0.09, 0.008, -0.068, 0.012, 0.046, 0.068, { r: 0.014, crown: 0.012, wobble: 0.006, seed: 2, step: 0.012, ny: 4 });
  soft(b, m.meat, -0.004, 0.02, -0.074, 0.098, 0.05, 0.03, { r: 0.012, wobble: 0.013, seed: 7, step: 0.012, ny: 4 }); soft(b, m.meat, -0.03, 0.03, 0.01, 0.075, 0.056, 0.07, { r: 0.01, wobble: 0.012, seed: 17, step: 0.012, ny: 4 });
  soft(b, m.egg, -0.055, 0.045, -0.04, 0.05, 0.062, 0.05, { r: 0.007, wobble: 0.007, seed: 5, step: 0.012, ny: 3, ry: 20, fn: (x, y, z) => [x * (1 + 0.15 * Math.sin(z * 60)), y - 0.4 * Math.max(0, Math.hypot(x, z) - 0.03), z] }); b.sphere(m.yolk, -0.018, 0.063, -0.012, 0.015, { sy: 0.42, seg: 14 });
  b.pop();
  const [qx, qz] = turn(S.x, S.z, S.ry, -0.03, -0.248);
  lathe(b, m.cup, [[0.001, 0], [0.043, 0], [0.045, 0.003], [0.056, 0.082], [0.059, 0.085], [0.055, 0.086], [0.052, 0.078]], qx, top, qz, { seg: 34 }); lathe(b, m.soup, [[0.0525, 0.078], [0.03, 0.0784], [0.001, 0.0785]], qx, top, qz, { seg: 30, cast: false }); lathe(b, m.pet, [[0.06, 0.083], [0.058, 0.087], [0.05, 0.092], [0.034, 0.093], [0.03, 0.09], [0.001, 0.089]], qx, top, qz, { seg: 30, cast: false });
  }
  if (now.food) {
  const [vx, vz] = turn(S.x, S.z, S.ry, 0.47, 0.055), [ox, oz] = turn(S.x, S.z, S.ry, 0.315, 0.12);
  lathe(b, m.pet, [[0.001, 0.002], [0.07, 0.002], [0.082, 0.012], [0.084, 0.03], [0.079, 0.036], [0.084, 0.044], [0.084, 0.09], [0.079, 0.096], [0.084, 0.104], [0.084, 0.23], [0.074, 0.262], [0.036, 0.296], [0.022, 0.302], [0.022, 0.32]], vx, top, vz, { seg: 36, cast: false }); lathe(b, prints, [[0.0846, 0.112], [0.0846, 0.216]], vx, top, vz, { seg: 36, atlas: PRINTS.water, ry: 150 }); b.cyl(m.petCap, vx, top + 0.312, vz, 0.026, 0.024, { seg: 22 });
  lathe(b, m.plate, [[0.001, 0.004], [0.03, 0.004], [0.032, 0.0], [0.036, 0.0], [0.04, 0.008], [0.06, 0.024], [0.0655, 0.036], [0.0655, 0.056], [0.0635, 0.058], [0.061, 0.054], [0.058, 0.03], [0.034, 0.013], [0.001, 0.011]], ox, top, oz, { seg: 36 });
  soft(b, m.tissue, ox - 0.03, top, oz - 0.125, ox + 0.035, top + 0.026, oz - 0.075, { r: 0.012, wobble: 0.017, seed: 71, step: 0.009, ny: 5, ry: slant });
  }
  if (now.food === 'quesadilla') quesadilla(b, m, S, top, slant);
  if (now.food === 'congee') congee(b, m, S, top, slant);

  /* ── over the counters ── the cupboards' carcasses, the doors a hair apart, the grey-beige end towards the window */
  const [u0, u1] = K.upper, wz2 = DK - K.upperD, [d0, d1, d2, nx1] = K.doors, F = K.fridge, ux1 = K.upperX, [czU, cxU] = K.cornerUpper, dz0 = wz2, my = 1.832;
  b.box(m.gap, d0, u0 + 0.003, wz2 + dt, d2, u1 - 0.003, DK); prism(m.gap, [[0, czU], [ux1 - dt, czU], [cxU, wz2 + dt], [cxU, DK], [0, DK]], u0 + 0.003, u1 - 0.003); b.box(m.gap, 0, u0 + 0.003, K.leftSplit, ux1 - dt, u1 - 0.003, czU);
  const under = [[0, K.leftSplit], [ux1, K.leftSplit], [ux1, czU], [cxU, wz2], [d2, wz2], [d2, DK], [0, DK]]; prism(m.white, under, u0, u0 + 0.012); prism(m.white, under, u1 - 0.012, u1);
  rbox(b, m.white, d1 + 0.0008, u0 + 0.002, dz0, d2 - 0.0008, u1 - 0.002, dz0 + dt, 0.0015); rbox(b, m.white, d0 + 0.0008, u0 + 0.002, dz0, d1 - 0.0008, u1 - 0.002, dz0 + dt, 0.0015);
  const ua = [ux1, czU], ub = [cxU, wz2], ul = Math.hypot(ub[0] - ua[0], ub[1] - ua[1]), ur = Math.atan2(ub[1] - ua[1], ub[0] - ua[0]) / D;
  b.push(ua[0], 0, ua[1], ur); rbox(b, m.white, 0.0008, u0 + 0.002, 0, ul - 0.0008, u1 - 0.002, dt, 0.0015); bar([ul - 0.034, u0 + 0.012, 0], [ul - 0.034, u0 + 0.196, 0], [0, 0, -0.032]); b.pop();
  rbox(b, m.white, ux1 - dt, u0 + 0.002, K.leftSplit + 0.003, ux1, u1 - 0.002, czU - 0.0008, 0.0015);
  bar([d2 - 0.042, u0 + 0.005, dz0], [d2 - 0.042, u0 + 0.188, dz0], [0, 0, -0.032]); bar([d0 + 0.05, u0 + 0.029, dz0], [d0 + 0.05, u0 + 0.188, dz0], [0, 0, -0.032]); bar([ux1, u0 + 0.042, K.leftSplit + 0.046], [ux1, u0 + 0.208, K.leftSplit + 0.046], [0.032, 0, 0]);
  /* the cupboard over the hood: two doors, a little higher and prouder than the rest */
  const [h0, h1] = K.hood, hx = ux1 + 0.012, hm = K.hoodDoors;
  b.box(m.gap, 0, h0 + 0.002, K.leftUpper + 0.016, hx - dt, h1 - 0.012, K.leftSplit - 0.002); rbox(b, m.side, 0, h0, K.leftUpper, hx - dt - 0.001, h1, K.leftUpper + 0.016, 0.001); rbox(b, m.side, 0, h0, K.leftSplit - 0.016, hx - dt - 0.001, h1, K.leftSplit, 0.001); b.box(m.white, 0, h1 - 0.014, K.leftUpper, hx - dt, h1, K.leftSplit);
  rbox(b, m.white, hx - dt, h0 + 0.002, K.leftUpper + 0.001, hx, h1 - 0.001, hm - 0.0015, 0.0015); rbox(b, m.white, hx - dt, h0 + 0.002, hm + 0.0015, hx, h1 - 0.001, K.leftSplit - 0.002, 0.0015);
  for (const s of [-0.041, 0.041]) bar([hx, h0 + 0.037, hm + s], [hx, h0 + 0.198, hm + s], [0.032, 0, 0]);
  /* the hood: black, its front a long slope with a dark glass and its switches, a round lip */
  { const z0 = K.leftUpper + 0.004, z1 = K.leftSplit - 0.02, prof = [[0, 1.41], [0.555, 1.41], [0.575, 1.422], [0.575, 1.442], [0.415, 1.552], [0.0, 1.555]], g = new THREE.ExtrudeGeometry(new THREE.Shape(prof.map(([x, y]) => new THREE.Vector2(x, y))), { depth: z1 - z0, bevelEnabled: true, bevelThickness: 0.002, bevelSize: 0.002, bevelOffset: -0.002, bevelSegments: 2 }); g.translate(0, 0, z0); b.geo(m.hood, g);
    const a = Math.atan2(0.11, -0.16), nx = Math.sin(a), ny = -Math.cos(a), L = Math.hypot(0.16, 0.11), on = (t, k) => [0.575 - 0.16 * t + Math.abs(nx) * k, 1.442 + 0.11 * t + Math.abs(ny) * k];
    const face = (mat, za, zb, ta, tb, k) => { const p = on((ta + tb) / 2, k), g2 = new THREE.PlaneGeometry(zb - za, L * (tb - ta)); g2.rotateX(-Math.PI / 2 + Math.PI / 2 - 0); g2.rotateY(Math.PI / 2); const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(1, 0, 0), new THREE.Vector3(Math.abs(nx), Math.abs(ny), 0).normalize()); g2.applyQuaternion(q); g2.translate(p[0], p[1], (za + zb) / 2); b.geo(mat, g2, { cast: false }); };
    face(m.hoodFace, z0 + 0.012, z1 - 0.012, 0.04, 0.97, 0.0012); face(m.glass, z0 + 0.2, z1 - 0.13, 0.55, 0.8, 0.002); face(m.pan, z0 + 0.16, z1 - 0.09, 0.2, 0.48, 0.002); face(m.grip, (z0 + z1) / 2 - 0.02, (z0 + z1) / 2 + 0.03, 0.3, 0.42, 0.0032); }

  /* the microwave on its shelf under the short door, its front a print; its lead down the wall to behind the fridge */
  rbox(b, m.white, d2 + 0.0008, my, dz0, nx1 - 0.001, u1 - 0.002, dz0 + dt, 0.0015); b.box(m.gap, d2 + 0.004, my + 0.012, dz0 + dt, nx1 - 0.004, u1 - 0.003, DK); bar([d2 + 0.045, my + 0.005, dz0], [d2 + 0.045, my + 0.188, dz0], [0, 0, -0.032]);
  for (const [xa, xb, ya, yb] of [[d2, nx1, u0, u0 + 0.016], [d2, d2 + 0.016, u0, my], [nx1 - 0.016, nx1, u0, u1], [d2, nx1, my - 0.002, my + 0.014]]) rbox(b, m.white, xa, ya, dz0 + 0.002, xb, yb, DK, 0.001); b.box(m.gap, d2 + 0.01, u0 + 0.01, DK - 0.012, nx1 - 0.01, my, DK);
  rbox(b, m.fridgeSide, d2 + 0.028, u0 + 0.025, dz0 + 0.02, nx1 - 0.052, my - 0.04, DK - 0.03, 0.006); card(b, prints, nx1 - d2 - 0.087, my - u0 - 0.072, (d2 + 0.028 + nx1 - 0.052) / 2, (u0 + 0.025 + my - 0.04) / 2, dz0 + 0.0185, { ry: 180, atlas: PRINTS.micro });
  tube(b, m.cord, [[1.7, u0 - 0.016, DK - 0.06], [1.695, u0 - 0.1, DK - 0.012], [1.725, 1.3, DK - 0.008], [1.75, 1.12, DK - 0.01], [1.77, 0.98, DK - 0.02], [1.735, 0.89, DK - 0.05], [1.735, 0.85, DK - 0.12], [1.715, F.h + 0.012, DK - 0.24], [1.735, F.h + 0.01, DK - 0.36], [1.765, F.h + 0.006, DK - 0.24], [1.785, F.h + 0.004, DK - 0.12]], 0.0034, { smooth: true, seg: 90, radial: 6 });
  /* the fridge of two doors, its worktop grey, a bright strip between the doors with a scooped grip each side, the mountain's
     sticker, the maker's small name, little feet */
  const fz0 = DK - F.d;
  rbox(b, m.fridgeSide, F.x0 + 0.004, 0.02, fz0 + 0.045, F.x1 - 0.004, F.h - 0.02, DK - 0.04, 0.004, { solid: true }); rbox(b, m.fridgeTop, F.x0 + 0.002, F.h - 0.022, fz0 + 0.02, F.x1 - 0.002, F.h, DK - 0.04, 0.005);
  rbox(b, m.fridge, F.x0, 0.574, fz0, F.x1, F.h - 0.024, fz0 + 0.044, 0.005, { seg: 3 }); rbox(b, m.fridge, F.x0, 0.03, fz0, F.x1, 0.538, fz0 + 0.044, 0.005, { seg: 3 }); rbox(b, m.fridgeTrim, F.x0 + 0.001, 0.54, fz0 + 0.004, F.x1 - 0.001, 0.572, fz0 + 0.042, 0.003);
  for (const s of [-1, 1]) { const c = s < 0 ? F.x0 + 0.075 : F.x1 - 0.085; b.sphere(m.grip, c, 0.545, fz0 + 0.006, 0.07, { sx: 1, sy: 0.17, sz: 0.12, seg: 20 }); }
  badge(b, prints, F.x0 + 0.06, 0.745, fz0 - 0.0012); b.box(m.fridgeTrim, F.x0 + 0.21, 0.742, fz0 - 0.0008, F.x0 + 0.265, 0.753, fz0, { cast: false });
  for (const x of [F.x0 + 0.04, F.x1 - 0.04]) b.cyl(m.dark, x, 0, fz0 + 0.07, 0.015, 0.03, { seg: 8 });
}

/* 6/12, half past seven in the evening (IMG_4599 to IMG_4602): a flat box of brown board by the sink, its lid printed with what was in it, three small boxes to tick, a number in thick pen
   across a corner, a strip of white tape over its side. (The shop's name is left out. Which way it lay is GUESSED: the picture has the sink's edge, the bowl and the bottle beside it) */
const lidTex = () => canvasTex(640, 320, (g, w, h) => {
  g.fillStyle = '#b8936a'; g.fillRect(0, 0, w, h); const R = rng(61); for (let i = 0; i < 5200; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '104,74,44' : '226,196,156'},${(R() * 0.13).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1 + R() * 4, 1); }
  g.fillStyle = '#2a221c'; g.font = 'bold 86px Georgia, serif'; g.save(); g.translate(28, h - 74); g.scale(0.86, 1.25); g.fillText('Quesadilla', 0, 0); g.restore();
  g.font = '19px sans-serif'; for (const [k, t] of ['Steak', 'Chicken', 'Cheese'].entries()) { g.lineWidth = 2; g.strokeStyle = '#2a221c'; g.strokeRect(40 + k * 118, h - 44, 13, 13); g.fillText(t, 60 + k * 118, h - 31); }
  g.lineCap = 'round'; g.lineWidth = 5; g.beginPath(); g.moveTo(158, h - 40); g.lineTo(166, h - 30); g.lineTo(196, h - 66); g.stroke(); g.lineWidth = 8; g.beginPath(); g.moveTo(520, 40); g.lineTo(498, 92); g.moveTo(544, 44); g.lineTo(520, 96); g.moveTo(490, 62); g.lineTo(552, 60); g.moveTo(560, 52); g.quadraticCurveTo(594, 34, 588, 62); g.lineTo(562, 92); g.lineTo(598, 90); g.stroke();
}, { repeat: false });
function quesadilla(b, m, S, top, slant) {
  const lid = std_({ map: lidTex(), roughness: 0.85 }), board = M.plain('#b08a60', 0.88), [x, z] = turn(S.x, S.z, S.ry, 0.36, -0.05); lid.name = 'lid';
  b.push(x, top, z, slant + 24); rbox(b, m.plate, -0.14, 0, -0.07, 0.14, 0.03, 0.07, 0.002); rbox(b, board, -0.143, 0.012, -0.0735, 0.143, 0.0415, 0.0735, 0.0025); card(b, lid, 0.284, 0.145, 0, 0.0419, 0, { rx: -90 });
  rbox(b, m.tissue, 0.03, 0.006, -0.0745, 0.062, 0.0424, -0.05, 0.0008); b.pop();
}

/* 15/2, a quarter past seven in the evening (IMG_5030): a bowl of brown paper with chicken congee, an egg's yolk, spring onion and flakes of fried dough on it, on the bag it came in; behind it its clear
   lid, a fork wrapped in a paper napkin, the top of a paper bag */
function congee(b, m, S, top, slant) {
  const kraft = M.plain('#b48d62', 0.85), white = M.plain('#e9e5d8', 0.45), [x, z] = turn(S.x, S.z, S.ry, 0.36, -0.12), R = rng(91), flake = std_({ color: '#c79a5c', roughness: 0.4, side: THREE.DoubleSide }); flake.name = 'flake';
  b.push(x, top, z, slant - 12);
  cloth(b, m.bag, (s, t) => { const a = s * Math.PI * 2, w = 1 + 0.12 * Math.sin(a * 4 + 1) + 0.09 * Math.sin(a * 9) + 0.06 * Math.sin(a * 21 + 5 * t), r = 0.052 + 0.082 * t * w; return [Math.cos(a) * r, 0.0025 + 0.026 * Math.pow(Math.sin(Math.PI * Math.min(1, t * 1.02)), 0.7) * w * (0.6 + 0.4 * Math.sin(a * 6 + 2)) ** 2, Math.sin(a) * r]; }, 72, 9);
  lathe(b, kraft, [[0.001, 0.004], [0.056, 0.004], [0.058, 0.002], [0.079, 0.074], [0.083, 0.077], [0.083, 0.081], [0.079, 0.082], [0.0765, 0.078], [0.071, 0.058]], 0, 0, 0, { seg: 44 }); lathe(b, white, [[0.0725, 0.0615], [0.05, 0.063], [0.025, 0.0634], [0.001, 0.0632]], 0, 0, 0, { seg: 36, cast: false });
  for (let k = 0; k < 9; k++) { const a = 2.2 + R() * 1.9, r = 0.012 + R() * 0.044; soft(b, k % 3 ? m.plate : m.meatPale, Math.cos(a) * r - 0.014, 0.0615, Math.sin(a) * r - 0.0045, Math.cos(a) * r + 0.014, 0.068 + R() * 0.006, Math.sin(a) * r + 0.0045, { r: 0.0022, step: 0.008, ny: 2, wobble: 0.0022, seed: 70 + k, ry: R() * 180 }); }
  for (let k = 0; k < 26; k++) { const a = -1.1 + R() * 1.9, r = 0.01 + R() * 0.052, h = 0.064 + R() * 0.011, c = R() * 6.28, l = 0.012 + R() * 0.012, w = 0.007; cloth(b, flake, (s, t) => { const u = (s - 0.5) * l, v = (t - 0.5) * w; return [Math.cos(a) * r + Math.cos(c) * u - Math.sin(c) * v, h + 0.0035 * Math.sin(s * 5 + k), Math.sin(a) * r + Math.sin(c) * u + Math.cos(c) * v]; }, 5, 1, { cast: false }); }
  for (let k = 0; k < 22; k++) { const a = 4.1 + R() * 1.1, r = 0.022 + R() * 0.034; b.cyl(m.green, Math.cos(a) * r, 0.0635 + R() * 0.004, Math.sin(a) * r, 0.0022, 0.003, { seg: 7, rx: R() * 80, cast: false }); }
  b.sphere(m.yolk, 0.012, 0.0635, -0.047, 0.0135, { sy: 0.36, seg: 16, cast: false });
  b.push(0.125, 0, 0.075, 20); lathe(b, m.pet, [[0.083, 0.0], [0.084, 0.006], [0.078, 0.008], [0.07, 0.02], [0.05, 0.023], [0.001, 0.0235]], 0, 0.002, 0, { seg: 40, cast: false }); b.pop();
  b.push(-0.035, 0, 0.135, 8); rbox(b, m.tissue, -0.085, 0.002, -0.02, 0.05, 0.0105, 0.02, 0.004); rbox(b, m.soapCap, 0.05, 0.004, -0.0065, 0.098, 0.007, 0.0065, 0.001); b.pop();
  soft(b, M.plain('#b99670', 0.9), -0.06, 0.0, 0.165, 0.07, 0.066, 0.215, { r: 0.012, pinch: 0.5, wobble: 0.014, seed: 83, step: 0.016, ny: 6, ry: 14 });
  b.pop();
}
