/* What says somebody lives here: his washing on wire hangers on the curtain rod by the window, as it hung there in the
   early morning and in the evening (IMG_5050 of 25/2/2021, IMG_5056 of 26/2), stirring a little in the air; the grey backpack with its blue edges against the window end of the desk, its loose straps on the floor
   (IMG_4537), the other one, grey-green, an airline's tag on its handle, between the desk and the plastic chair (IMG_4532,
   IMG_2815); on the desk what lay there on 22/11 (IMG_4538): the thin carrier bag with a box in it standing on
   its handles, a yellow packet, a bottle of water, the router with its two flat aerials, the red and blue controllers of
   his Switch and their straps, the black power brick in its coil of lead, a letter over the edge; a heap of black lead on
   the plastic chair (IMG_4532). Numbers from plan.js. */
import * as THREE from 'three';
import * as P from './plan.js';
import { Builder } from '../../engine/kit.js';
import { M } from '../../engine/tex.js';
import { rbox, soft, tube, ribbon, lathe, cloth, waves, card, slab } from './shapes.js';
import { PRINTS, SCREENS } from './tech.js';

const { W, ROD, DESK, MONO } = P;

/** a wire hanger hooked on the rod, built about the hook, as a group of its own (it sways); zH: how far out its wire hangs */
function hung(scene, shared, wire, at, zH = 0.034, ry = 0) {
  const grp = new THREE.Group(); grp.position.set(at[0], ROD.y, at[1]); grp.rotation.y = ry; grp.name = 'hanger';
  const b = new Builder(shared), yN = -0.075, yS = -0.15, half = 0.19;
  /* a hook over the rod, the wire down to the neck, out along both shoulders and the bar across */
  tube(b, wire, [[0.0, 0.0, -0.012], [0.0, 0.022, -0.012], [0.0, 0.03, 0.0], [0.0, 0.02, 0.012], [0.0, -0.03, 0.022], [0.0, -0.065, zH]], 0.0018, { smooth: true, seg: 14, radial: 5, caps: false });
  tube(b, wire, [[0, -0.065, zH], [0, yN, zH], [-half, yS, zH], [half, yS, zH], [0, yN, zH]], 0.0019, { bend: 0.012, radial: 5 });
  b.build(grp);
  scene.add(grp);
  return grp;
}

/* the grey backpack: its padded back and straps towards the room, leaning with its head on the desk's window end; the
   straps edged in bright blue; the webbing of its belt and buckles trailing on the floor (IMG_4537) */
function packGrey(b, m) {
  /* its own frame: x across it, z from its padded back (−z) to its pockets; the back towards the room and the bed */
  b.push(2.83, 0, 0.6, 283);
  const L = 0.13, H = 0.5, at = (x, y, z) => [x, y, z + L * (y / H)];
  soft(b, m.pack, -0.155, 0.004, -0.085, 0.155, H, 0.1, { r: 0.07, bulge: 0.05, crown: 0.02, lean: [0, L], step: 0.04, wobble: 0.007, seed: 21, uv: [0.05, 0.05], fn: (x, y, z) => [x * (1 - 0.14 * Math.max(0, y / 0.25) ** 2), y, z] });
  soft(b, m.pack, -0.125, 0.03, 0.06, 0.125, 0.31, 0.165, { r: 0.045, pinch: 0.25, lean: [0, L * 0.55], step: 0.04, wobble: 0.004, seed: 23, uv: [0.05, 0.05] });
  /* the ribbed foam of its back */
  for (let k = 0; k < 9; k++) { const x = -0.1 + k * 0.025; tube(b, m.packRib, [at(x * 0.7, 0.44, -0.088), at(x, 0.32, -0.1), at(x * 1.05, 0.18, -0.1), at(x * 0.95, 0.05, -0.088)], 0.0085, { smooth: true, seg: 14, radial: 7 }); }
  /* the straps: grey pads with blue edges, broad at the shoulder, webbing below */
  for (const s of [-1, 1]) {
    const path = [at(s * 0.035, 0.485, -0.07), at(s * 0.06, 0.45, -0.125), at(s * 0.082, 0.35, -0.155), at(s * 0.095, 0.24, -0.16), at(s * 0.1, 0.14, -0.145)], out = [s * 0.35, 0.1, -1];
    ribbon(b, m.packRib, path, 0.058, out, { th: 0.014, seg: 26 });
    for (const e of [-1, 1]) ribbon(b, m.strapBlue, path.map(([x, y, z]) => [x + e * 0.029, y, z - 0.004 + e * s * 0.006]), 0.013, out, { th: 0.016, seg: 26 });
    rbox(b, m.greyMetal, s * 0.088 - 0.017, 0.27, -0.1, s * 0.088 + 0.017, 0.33, -0.0885, 0.003, { rx: 8 });
    rbox(b, m.black, s * 0.1 - 0.018, 0.115, -0.128, s * 0.1 + 0.018, 0.145, -0.112, 0.004);
    ribbon(b, m.webbing, [at(s * 0.1, 0.13, -0.145), at(s * 0.112, 0.07, -0.15), at(s * 0.12, 0.03, -0.1)], 0.024, out, { th: 0.002 });
  }
  tube(b, m.webbing, [at(-0.05, 0.485, -0.02), at(-0.03, 0.53, -0.03), at(0.03, 0.53, -0.03), at(0.05, 0.485, -0.02)], 0.007, { smooth: true, radial: 8 });
  b.pop();
  /* the loose ends on the floor */
  const flat = (pts, w = 0.024) => ribbon(b, m.webbing, pts, w, [0, 1, 0.02], { th: 0.0022, step: 0.012 });
  flat([[2.7, 0.1, 0.62], [2.665, 0.035, 0.63], [2.62, 0.006, 0.64], [2.55, 0.004, 0.655]]);
  flat([[2.71, 0.11, 0.7], [2.68, 0.03, 0.74], [2.63, 0.006, 0.79], [2.56, 0.004, 0.86]]);
  flat([[2.72, 0.09, 0.72], [2.7, 0.02, 0.77], [2.66, 0.02, 0.78], [2.61, 0.005, 0.755], [2.57, 0.006, 0.735]]);
  flat([[2.76, 0.12, 0.76], [2.745, 0.03, 0.81], [2.715, 0.006, 0.87], [2.67, 0.004, 0.93]]);
  flat([[2.79, 0.1, 0.77], [2.785, 0.02, 0.83], [2.775, 0.005, 0.9], [2.768, 0.004, 0.97]]);
  b.solid(2.68, 0, 0.42, 2.94, 0.5, 0.79);
}

/* the other: grey-green, taller than it is wide, black mesh at its sides, the airline's white tag round its handle */
function packGreen(b, m) {
  b.push(2.88, 0, 2.225, 78);
  soft(b, m.packB, -0.15, 0.004, -0.09, 0.15, 0.44, 0.09, { r: 0.075, bulge: 0.06, crown: 0.025, lean: [0, 0.05], step: 0.04, wobble: 0.007, seed: 31, uv: [0.05, 0.05], fn: (x, y, z) => [x * (1 - 0.2 * Math.max(0, y / 0.22) ** 2), y, z] });
  soft(b, m.packB, -0.115, 0.02, -0.15, 0.115, 0.27, -0.06, { r: 0.045, pinch: 0.28, lean: [0, 0.035], step: 0.035, wobble: 0.004, seed: 32, uv: [0.05, 0.05] });
  soft(b, m.nylonBlack, -0.165, 0.02, -0.05, -0.135, 0.2, 0.06, { r: 0.013, step: 0.03, uv: [0.05, 0.05] }); soft(b, m.nylonBlack, 0.135, 0.02, -0.05, 0.165, 0.2, 0.06, { r: 0.013, step: 0.03, uv: [0.05, 0.05] });
  tube(b, m.zip, [[-0.115, 0.19, -0.105], [-0.09, 0.335, -0.07], [0, 0.385, -0.05], [0.09, 0.335, -0.07], [0.115, 0.19, -0.105]], 0.0032, { smooth: true, radial: 6, seg: 24 }); tube(b, m.zip, [[-0.1, 0.24, -0.135], [0, 0.262, -0.142], [0.1, 0.24, -0.135]], 0.003, { smooth: true, radial: 6 });
  tube(b, m.webbing, [[-0.04, 0.45, 0.045], [-0.025, 0.492, 0.05], [0.025, 0.492, 0.05], [0.04, 0.45, 0.045]], 0.007, { smooth: true, radial: 8 });
  cloth(b, m.tagWhite, (s, t) => { const a = s * 5.2 - 1.2, r = 0.024 + 0.02 * s; return [-0.01 + (t - 0.5) * 0.045 + 0.012 * s, 0.49 + Math.sin(a) * r, 0.05 + Math.cos(a) * r]; }, 20, 2); cloth(b, m.tagWhite, (s, t) => [-0.03 - s * 0.1, 0.505 - s * s * 0.05 + 0.012 * Math.sin(s * 5), 0.03 - 0.02 * s + (t - 0.5) * 0.045], 9, 2);
  ribbon(b, m.webbing, [[-0.13, 0.1, 0.09], [-0.17, 0.02, 0.05], [-0.21, 0.005, -0.03], [-0.2, 0.004, -0.12]], 0.024, [0, 1, 0.1], { th: 0.0022 });
  b.pop(); b.solid(2.74, 0, 2.08, 3.02, 0.44, 2.38);
}

export function buildLife(b, m, scene, shared) {
  /* ── his washing on the rod (groups of their own: they move), as it hung there on 25 and 26/2/2021 (IMG_5050, IMG_5056): black shorts
     in front of a teal T-shirt, two small things farther along; an empty hanger or two (IMG_5007). By day, on 22/11/2020, there
     was nothing on it (IMG_4537). The clothes themselves are cloth that was let fall (linen.js): they come after ── */
  const white = M.plain('#f2f2ef', 0.4, 0.3), black = M.plain('#1c1c1e', 0.42, 0.2), cotton = o => { const c = new THREE.MeshStandardMaterial({ roughness: 0.94, side: THREE.DoubleSide, ...o }); c.name = 'washing'; return c; };
  const hangers = [hung(scene, shared, white, [1.905, ROD.z - 0.035]), hung(scene, shared, white, [1.95, ROD.z + 0.045]), hung(scene, shared, black, [2.345, ROD.z]), hung(scene, shared, black, [2.545, ROD.z], 0.034, 0.1), hung(scene, shared, white, [2.12, ROD.z], 0.034, -0.5)];

  packGrey(b, m); packGreen(b, m);

  const dy = DESK.h, lead = (pts, r = 0.0024, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.012, radial: 6 });
  /* ── the carrier bag: thin clear plastic, puffed at its foot, gathered, its two handles standing up and met; the box
     in it, blue and black with yellow letters, some lead ── */
  const gx = 2.79, gz = 1.62;
  b.push(gx, dy, gz, 14);
  rbox(b, m.boxBlue, -0.07, 0.004, -0.02, 0.075, 0.062, 0.045, 0.002); card(b, m.prints, 0.145, 0.058, 0.0025, 0.033, 0.0458, { atlas: PRINTS.box }); card(b, m.prints, 0.065, 0.058, -0.0708, 0.033, 0.0125, { ry: -90, atlas: PRINTS.box });
  lead([[-0.05, 0.07, 0.0], [0.0, 0.1, 0.03], [0.05, 0.075, -0.01], [0.0, 0.09, -0.04], [-0.05, 0.075, 0.0], [0.02, 0.105, 0.0], [0.06, 0.08, 0.02]], 0.0022);
  soft(b, m.dark, -0.05, 0.062, -0.03, 0.0, 0.082, 0.02, { r: 0.008, step: 0.02, ny: 3 });
  const wv = waves(33, 8), wv2 = waves(71, 9);
  cloth(b, m.clearBag, (s, t) => { const a = s * Math.PI * 2, c = Math.cos(a), q = Math.sin(a), r = Math.pow(Math.pow(Math.abs(c), 3) + Math.pow(Math.abs(q), 3), -1 / 3), k = t < 0.12 ? 0.86 + t : t < 0.7 ? 0.98 + 0.04 * Math.sin((t - 0.12) * 5) : 1.0 - (t - 0.7) * 1.1, w = 0.009 * wv(c * 2 + t, q * 2 - t) + 0.006 * wv2(c * 4, q * 4 + t * 3); return [c * r * 0.098 * k + c * w, 0.002 + t * 0.155 + 0.006 * wv(q * 2, c * 2) * t, q * r * 0.076 * k + q * w]; }, 64, 16, { U: 2, V: 1 });
  for (const [s, top] of [[-1, 0.262], [1, 0.258]]) for (const z of [-0.02, 0.018]) cloth(b, m.clearBag, (u, t) => { const x0 = s * (0.088 - 0.03 * u), x1 = -0.018 + s * (0.018 - 0.012 * u), k = t * t * (3 - 2 * t), w = 0.006 * wv(t * 3 + s, u * 3 + z * 40); return [x0 + (x1 - x0) * Math.pow(k, 0.8) + s * 0.022 * Math.sin(Math.PI * t) + w, 0.135 + (top - 0.135) * (1 - Math.pow(1 - t, 1.6)) - 0.022 * u * (1 - t), z * (1.7 - 1.3 * t) + 0.02 * (u - 0.5) * (1 - t) + w]; }, 5, 14, { U: 0.4, V: 1 });
  b.pop();
  /* ── the packet, yellow, lying on the router's end, puffed and torn open; the router: black, finned, its two flat aerials ── */
  soft(b, m.prints2, 2.925, dy + 0.012, 1.44, 3.075, dy + 0.052, 1.63, { r: 0.01, pinch: 0.7, wobble: 0.007, seed: 8, ry: 24, step: 0.016, ny: 4, rx: -4, atlas: PRINTS.snack });
  const rx = 3.03, rz = 1.335;
  rbox(b, m.black, rx - 0.075, dy + 0.004, rz - 0.055, rx + 0.075, dy + 0.034, rz + 0.055, 0.006); for (let k = 0; k < 15; k++) b.box(m.blackPlastic, rx - 0.068 + k * 0.0095, dy + 0.034, rz + 0.012, rx - 0.064 + k * 0.0095, dy + 0.037, rz + 0.052, { cast: false });
  card(b, m.screens, 0.06, 0.007, rx - 0.0755, dy + 0.018, rz, { ry: -90, atlas: SCREENS.router });
  for (const [x, z, l] of [[rx + 0.06, rz + 0.058, 0.17], [rx + 0.068, rz + 0.004, 0.18]]) { b.cyl(m.black, x, dy + 0.012, z, 0.006, 0.02, { seg: 10 }); rbox(b, m.black, x - 0.004, dy + 0.026, z - 0.011, x + 0.004, dy + 0.026 + l, z + 0.011, 0.003); }
  /* ── the bottle: clear, ribbed, its label blue and white with a mountain, a blue cap; half full ── */
  const wx = 3.035, wz = 1.205;
  lathe(b, m.bottle, [[0.001, 0.002], [0.026, 0.0], [0.031, 0.006], [0.0325, 0.02], [0.0305, 0.028], [0.0325, 0.036], [0.0305, 0.044], [0.0325, 0.052], [0.0325, 0.06], [0.0305, 0.068], [0.0325, 0.076], [0.0325, 0.1], [0.031, 0.104], [0.031, 0.142], [0.0325, 0.146], [0.03, 0.162], [0.02, 0.182], [0.0135, 0.19], [0.0135, 0.204]], wx, dy, wz, { seg: 30, cast: false });
  lathe(b, m.prints, [[0.0316, 0.105], [0.0316, 0.141]], wx, dy, wz, { seg: 30, atlas: PRINTS.water, ry: -60 }); b.cyl(m.cap, wx, dy + 0.198, wz, 0.0155, 0.02, { seg: 20 });
  /* ── the controllers: blue and red, each a rounded bar with its stick and four buttons; the red straps ── */
  const joy = (x, z, ry, mat, up) => { b.push(x, dy, z, ry); rbox(b, mat, -0.0175, 0.001, -0.051, 0.0175, 0.015, 0.051, 0.0065, { seg: 3 }); b.cyl(m.black, 0, 0.0145, up ? -0.024 : 0.012, 0.0085, 0.005, { seg: 14 }); b.cyl(m.dark, 0, 0.019, up ? -0.024 : 0.012, 0.0065, 0.0025, { seg: 14 }); for (const [a, c] of [[0, 0.0085], [0, -0.0085], [0.0085, 0], [-0.0085, 0]]) b.cyl(m.dark, a, 0.0148, (up ? 0.012 : -0.022) + c, 0.0034, 0.0022, { seg: 8 }); b.pop(); };
  joy(2.83, 1.775, 62, m.joyBlue, true); joy(3.005, 1.7, 118, m.joyRed, false);
  tube(b, m.strapRed, [[2.735, dy + 0.004, 1.905], [2.72, dy + 0.012, 1.86], [2.755, dy + 0.02, 1.835], [2.8, dy + 0.014, 1.86], [2.79, dy + 0.004, 1.905], [2.75, dy + 0.008, 1.925], [2.735, dy + 0.004, 1.905]], 0.0042, { smooth: true, seg: 40, radial: 6 }); soft(b, m.strapRed, 2.8, dy + 0.002, 1.875, 2.88, dy + 0.012, 1.9, { r: 0.004, ry: -14, step: 0.02, ny: 3 });
  /* ── the power brick, its lead in a coil; white leads; the adapters by the wall ── */
  rbox(b, m.dark, 2.89, dy, 1.79, 2.965, dy + 0.03, 1.88, 0.005, { ry: 24, seg: 3 });
  { const p = []; for (let k = 0; k <= 74; k++) { const a = k / 74 * Math.PI * 2 * 4.3, r = 0.036 + 0.006 * Math.sin(k * 1.7) + 0.004 * Math.sin(k * 0.6); p.push([2.835 + Math.cos(a) * r * 1.25, dy + 0.004 + 0.0035 * (k % 17) / 3 + 0.006 * (k / 74), 1.835 + Math.sin(a) * r * 0.8]); } tube(b, m.cable, [[2.92, dy + 0.012, 1.835], ...p, [2.94, dy + 0.004, 1.76], [3.06, dy + 0.004, 1.72], [W - 0.03, dy + 0.004, 1.78]], 0.0021, { smooth: true, seg: 300, radial: 5 }); }
  lead([[2.77, dy + 0.003, 1.985], [2.74, dy + 0.003, 1.9], [2.8, dy + 0.014, 1.8], [2.93, dy + 0.012, 1.735], [3.06, dy + 0.006, 1.745], [3.07, dy + 0.006, 1.83], [2.98, dy + 0.034, 1.85], [3.08, dy + 0.012, 1.9]], 0.0019, m.leadWhite); lead([[3.0, dy + 0.004, 1.95], [2.93, dy + 0.004, 1.93], [2.9, dy + 0.004, 1.98], [2.97, dy + 0.004, 2.005], [3.05, dy + 0.004, 1.985], [3.1, dy + 0.014, 1.95]], 0.0019, m.leadWhite);
  rbox(b, m.dark, 3.09, dy, 1.9, 3.135, dy + 0.042, 1.945, 0.004); rbox(b, m.leadWhite, 3.075, dy, 1.955, 3.115, dy + 0.028, 1.995, 0.005); rbox(b, m.black, 2.985, dy, 1.86, 3.07, dy + 0.018, 1.892, 0.004, { ry: 8 }); rbox(b, m.black, W - 0.055, dy, 1.86, W - 0.014, dy + 0.034, 2.02, 0.004);
  lead([[3.11, dy + 0.02, 1.945], [3.15, dy + 0.05, 1.99], [3.17, dy + 0.0, 2.05], [3.17, 0.3, 2.07], [3.15, 0.02, 2.12], [3.12, 0.005, 2.45], [3.16, 0.2, 2.86], [3.17, 0.3, 2.92]], 0.0032);
  /* ── a letter sticking out over the front edge, a red lead hanging down the window end, some foil and paper ── */
  slab(b, m.paper, [[2.635, 1.295], [2.8, 1.27], [2.815, 1.385], [2.65, 1.41]], dy + 0.001, dy + 0.0022, {}); slab(b, m.paperBlue, [[2.65, 1.31], [2.79, 1.29], [2.795, 1.325], [2.655, 1.345]], dy + 0.0023, dy + 0.0026, {});
  lead([[2.93, dy + 0.004, 0.99], [2.84, dy + 0.004, 0.95], [2.76, dy + 0.004, 0.9], [2.715, dy + 0.002, 0.855], [2.695, dy - 0.035, 0.835], [2.7, dy - 0.055, 0.83], [2.72, dy - 0.03, 0.825], [2.75, dy + 0.003, 0.87], [2.83, dy + 0.004, 0.915], [2.92, dy + 0.004, 0.94]], 0.0022, m.strapRed); rbox(b, m.strapRed, 2.92, dy, 0.925, 2.955, dy + 0.012, 1.0, 0.003);
  soft(b, m.foil, 2.95, dy, 1.02, 3.09, dy + 0.045, 1.12, { r: 0.016, wobble: 0.02, seed: 41, step: 0.013, ny: 5, ry: 12 }); lead([[2.88, dy + 0.004, 1.06], [2.95, dy + 0.012, 1.0], [3.05, dy + 0.02, 1.02], [3.1, dy + 0.004, 1.1], [3.15, dy + 0.004, 1.2]], 0.0026);

  /* ── on the plastic chair's seat a heap of black lead, its plug ── */
  { const p = [], cx = MONO.x + 0.01, cz = MONO.z + 0.03; for (let k = 0; k <= 64; k++) { const a = k / 64 * Math.PI * 2 * 3.6 + 0.4, r = 0.062 + 0.018 * Math.sin(k * 0.83) + 0.008 * Math.sin(k * 2.1); p.push([cx + Math.cos(a) * r * 1.3 + 0.016 * Math.sin(k * 0.31), 0.43 + 0.034 * Math.abs(Math.sin(k * 0.77)) * (0.4 + 0.6 * (k / 64)), cz + Math.sin(a) * r * 0.85]); } tube(b, m.cable, p, 0.0046, { smooth: true, seg: 330, radial: 7 }); rbox(b, m.dark, cx - 0.045, 0.424, cz - 0.03, cx + 0.03, 0.452, cz + 0.025, 0.005, { ry: 30 }); }

  /* the washing stirs: a slow swing of a degree or two each, out of step */
  let t = 0;
  return {
    /** the clothes, when they have come (linen.js: a list of geometries each), on their hangers */
    dress(w) {
      const put = (k, gs, mat) => { for (const g of gs) { const q = new THREE.Mesh(g, mat); q.name = 'washing'; Object.assign(q.userData, g.userData); q.castShadow = q.receiveShadow = true; hangers[k].add(q); } };
      put(0, w.tee, cotton({ color: '#185c5f' })); put(1, w.shorts, cotton({ color: '#26272c' })); put(2, w.small_a, cotton({ map: m.camoTex })); put(3, w.small_b, cotton({ color: '#28292f' }));
    },
    hangers,
    setHour(id) { for (const h of hangers) h.visible = id !== 'sang'; },
    animate(dt) {
      t += Math.min(dt, 0.1);
      hangers.forEach((g, i) => { g.rotation.z = 0.016 * Math.sin(t * 0.9 + i * 1.7) + 0.006 * Math.sin(t * 2.3 + i); g.rotation.x = 0.018 * Math.sin(t * 0.7 + i * 2.1) + 0.008; });
    },
  };
}
