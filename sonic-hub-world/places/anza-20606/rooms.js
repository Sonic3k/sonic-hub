/* What stood in the flat, room by room, as his photographs show it (EVIDENCE.md says which picture each thing is from).
   The ground floor is as it was lived in through 2021 and early 2022, without the boxes of the last weeks; upstairs his
   room is the room of spring and summer 2021 — the desk, the mattress on the floor, and from 23 May 2021 the piano. */
import * as THREE from 'three';
import { M, canvasTex, plateTex } from '../../engine/tex.js';
import { part } from '../../engine/kit.js';
import { chair, table, clockFace, wood, switchPlate } from '../../engine/furn.js';
import { mats } from './shell.js';
import * as P from './plan.js';

const { W, D, H, UP } = P;
/** set a piece of furn.js (origin its back-left foot, facing +z) so that it fills x0…, z0… and faces N, S, E or W */
const put = (b, face, x0, z0, w, d, y = 0) => (face === 'S' ? b.push(x0, y, z0, 0) : face === 'N' ? b.push(x0 + w, y, z0 + d, 180) : face === 'W' ? b.push(x0 + d, y, z0, 90) : b.push(x0, y, z0 + w, 270));
const hot = (ctx, id, x, y, z, r = 0.3) => ctx.hot.push({ id, pos: [x, y, z], r });
const U = { uv: [1, 1] }, G = { uv: [1, 1], grain: 'y' };

/** a round ceiling fitting: a glass bowl under a metal plate (IMG_0363, IMG_0365, IMG_0361) */
function dome(b, ctx, x, y, z) { b.cyl(M.plain('#b9b3a6', 0.35, 0.8), x, y - 0.03, z, 0.15, 0.03, { seg: 18, cast: false }); b.sphere(ctx.lampMat('#fff1d6', 2.6, 0.92, 0.25), x, y - 0.035, z, 0.14, { sy: 0.5, seg: 16, cast: false }); }

/** the floor lamp that went with him from room to room: a bowl looking up and a small shade on an arm (IMG_6960, IMG_9884) */
function torchiere(b, ctx, x, z) {
  const k = M.plain('#1c1b1c', 0.4, 0.5), sh = ctx.lampMat('#ffe6bf', 2.4, 0.95, 0.2);
  b.cyl(k, x, 0, z, 0.13, 0.035, { seg: 16 }); b.cyl(k, x, 0.03, z, 0.012, 1.72, { seg: 8 });
  b.cyl(sh, x, 1.74, z, 0.07, 0.13, { r2: 0.17, seg: 16, cast: false, open: true }); b.cyl(sh, x, 1.74, z, 0.07, 0.012, { seg: 12, cast: false });
  b.bar(k, x, 1.2, z, x - 0.2, 1.32, z - 0.12, 0.012, { round: true }); b.cyl(sh, x - 0.23, 1.22, z - 0.14, 0.03, 0.1, { r2: 0.06, seg: 12, cast: false, rx: 150 });
}

/* ── the living room ─────────────────────────────────────────────────────────────────────────────────────────────── */
export function buildLiving(b, ctx) {
  const m = mats(), F = P.FRONT, S = P.STAIR, B = P.BLOCK;
  // the sofa under the front window (IMG_0338–0340): beige cloth, three seats
  const sofa = M.plain('#cbbda2', 0.98), sx0 = 1.25, sx1 = 3.25;
  b.box(sofa, sx0, 0.08, 0.1, sx1, 0.42, 0.98, { solid: true }); b.box(sofa, sx0, 0.3, 0.06, sx1, 0.84, 0.3, {});
  b.box(sofa, sx0 - 0.02, 0.08, 0.06, sx0 + 0.2, 0.62, 0.98, {}); b.box(sofa, sx1 - 0.2, 0.08, 0.06, sx1 + 0.02, 0.62, 0.98, {});
  for (let i = 0; i < 3; i++) { const x = sx0 + 0.22 + i * 0.52; b.box(M.plain('#d4c7ad', 0.98), x, 0.42, 0.32, x + 0.5, 0.52, 0.96, { cast: false }); b.box(M.plain('#d4c7ad', 0.98), x, 0.5, 0.26, x + 0.5, 0.86, 0.42, { cast: false }); }
  for (const x of [sx0 + 0.04, sx1 - 0.1]) for (const z of [0.12, 0.9]) b.box(m.dark, x, 0, z, x + 0.06, 0.08, z + 0.06, { cast: false });
  // a low rack of shoes between the window and the door, the white chest of drawers at the stair's foot (IMG_0317, IMG_0365, IMG_9279)
  const pine = wood('#c9a26a', 0.3);
  for (const y of [0.16, 0.4]) b.box(pine, 3.72, y, 0.05, 4.44, y + 0.02, 0.33, U);
  for (const x of [3.72, 4.42]) b.box(pine, x, 0, 0.05, x + 0.02, 0.42, 0.33, G);
  for (let i = 0; i < 5; i++) b.box(M.plain(['#2a2a2e', '#e9e7e2', '#7b6a58', '#30354a', '#e9e7e2'][i], 0.8), 3.76 + i * 0.135, 0.18, 0.09, 3.86 + i * 0.135, 0.27, 0.3, { cast: false });
  b.solid(3.72, 0, 0.05, 4.44, 0.42, 0.33);
  const wx0 = 4.36, wz0 = 1.34, white = m.white;
  b.box(white, wx0, 0, wz0, wx0 + 0.42, 1.22, wz0 + 0.42, { solid: true });
  for (let i = 0; i < 6; i++) { b.box(M.plain('#fbfaf6', 0.45), wx0 - 0.012, 0.05 + i * 0.195, wz0 + 0.015, wx0, 0.225 + i * 0.195, wz0 + 0.405, { cast: false }); b.box(m.steel, wx0 - 0.022, 0.13 + i * 0.195, wz0 + 0.16, wx0 - 0.012, 0.145 + i * 0.195, wz0 + 0.26, { cast: false }); }
  // two bar stools, white shells with dark pads on white pedestals (IMG_0365, IMG_9887)
  for (const [x, z, ry] of [[4.1, 2.45, 20], [4.25, 3.2, -30]]) {
    b.push(x, 0, z, ry); b.cyl(white, 0, 0, 0, 0.21, 0.025, { seg: 20 }); b.cyl(white, 0, 0.02, 0, 0.03, 0.62, { seg: 10 }); b.cyl(white, 0, 0.3, 0, 0.16, 0.012, { seg: 16, open: true, cast: false });
    b.box(white, -0.2, 0.64, -0.19, 0.2, 0.68, 0.2, {}); b.box(m.dark, -0.18, 0.68, -0.17, 0.18, 0.71, 0.18, { cast: false }); b.box(white, -0.2, 0.68, 0.17, 0.2, 0.98, 0.2, {}); b.box(m.dark, -0.17, 0.72, 0.155, 0.17, 0.95, 0.172, { cast: false });
    b.solid(-0.2, 0, -0.2, 0.2, 0.7, 0.2); b.pop();
  }
  // under the flight: a chest of drawers and clothes on a rail (IMG_0335)
  const oak = wood('#a8703c', 0.4);
  b.box(oak, S.x0 + 0.12, 0, 3.02, W - 0.04, 0.95, 3.52, { ...G, solid: true });
  for (let i = 0; i < 4; i++) { b.box(wood('#b47a42', 0.45), S.x0 + 0.105, 0.06 + i * 0.22, 3.04, S.x0 + 0.12, 0.26 + i * 0.22, 3.5, { ...U, cast: false }); b.box(m.dark, S.x0 + 0.095, 0.15 + i * 0.22, 3.2, S.x0 + 0.105, 0.17 + i * 0.22, 3.34, { cast: false }); }
  b.bar(m.steel, S.x0 + 0.2, 1.55, 3.62, S.x0 + 0.2, 1.55, 3.98, 0.02, { round: true });
  for (let i = 0; i < 5; i++) b.box(M.plain(['#e58aa0', '#2f6f5a', '#27364f', '#d8d4cc', '#7a3b52'][i], 0.95), S.x0 + 0.08, 0.75, 3.63 + i * 0.07, S.x0 + 0.5, 1.53, 3.68 + i * 0.07, { cast: false });
  // the television on its table against the block's wall (IMG_0334, IMG_7488): a grey top edged in pale wood on grey legs
  const tz0 = 4.38, tz1 = 5.9, tx = B.x0 - P.PART / 2, grey = M.plain('#8f9296', 0.6), edge = wood('#d8bd8c', 0.3);
  b.box(edge, tx - 0.5, 0.66, tz0, tx - 0.01, 0.73, tz1, U); b.box(grey, tx - 0.49, 0.728, tz0 + 0.01, tx - 0.02, 0.734, tz1 - 0.01, { cast: false });
  for (const z of [tz0 + 0.03, tz1 - 0.09]) for (const x of [tx - 0.48, tx - 0.09]) b.box(grey, x, 0, z, x + 0.06, 0.66, z + 0.06, {});
  b.solid(tx - 0.5, 0, tz0, tx, 0.73, tz1);
  const tvz = (tz0 + tz1) / 2, tvx = tx - 0.2;
  b.box(m.dark, tvx - 0.02, 0.8, tvz - 0.56, tvx + 0.02, 1.47, tvz + 0.56, {}); b.box(M.plain('#0a0b0d', 0.12), tvx - 0.024, 0.82, tvz - 0.545, tvx - 0.019, 1.455, tvz + 0.545, { cast: false });
  for (const z of [tvz - 0.4, tvz + 0.4]) b.box(m.dark, tvx - 0.1, 0.734, z - 0.02, tvx + 0.1, 0.8, z + 0.02, { cast: false });
  b.box(M.plain('#f7f6f1', 0.6), tx - 0.012, 1.62, tvz + 0.3, tx - 0.008, 1.65, tvz + 0.42, { cast: false });                       // the slip of paper over it: the word for the thing, for a child learning it (IMG_7488)
  hot(ctx, 'tv', tvx - 0.03, 1.15, tvz, 0.4);
  dome(b, ctx, 4.3, H, 1.1);
  hot(ctx, 'ra-ngoai', (F.door.x0 + F.door.x1) / 2, 1.15, 0.03, 0.5);
  hot(ctx, 'stair', S.x0 - 0.05, 1.1, 1.6, 0.3);
}

/* ── the dining area and the kitchen ─────────────────────────────────────────────────────────────────────────────── */
export function buildDining(b, ctx) {
  const m = mats(), pine = wood('#c58f4c', 0.45), K = P.KITCHEN;
  // the pine table and its four ladder-backed chairs, a spindle-backed chair with a cushion at its east end (IMG_9860, IMG_8986)
  const tx0 = 1.3, tz0 = 7.75, tw = 1.18, td = 0.74;
  b.push(tx0, 0, tz0); table(b, tw, 0.74, td, { mat: pine, leg: 0.06, top: 0.03 }); b.pop();
  for (const [face, x, z] of [['S', tx0 + 0.1, tz0 - 0.36], ['S', tx0 + 0.66, tz0 - 0.36], ['N', tx0 + 0.1, tz0 + td - 0.06], ['N', tx0 + 0.66, tz0 + td - 0.06]]) { put(b, face, x, z, 0.42, 0.42); chair(b, { mat: pine, slats: 0, back: 0.9 }); b.box(pine, 0.04, 0.6, 0.004, 0.38, 0.66, 0.03, U); b.pop(); }
  put(b, 'W', tx0 + tw + 0.08, tz0 + 0.14, 0.46, 0.44); chair(b, { mat: wood('#d2a868', 0.4), w: 0.46, d: 0.44, slats: 6, back: 0.98, cushion: M.plain('#6f7175', 0.98) }); b.pop();
  hot(ctx, 'table', tx0 + tw / 2, 0.86, tz0 + td / 2, 0.4);
  // the low dark bench along the west wall (IMG_8986, IMG_8989, IMG_0332), boxes of things on it
  const esp = wood('#2c1f1a', 0.5);
  b.box(esp, 0.03, 0.36, 6.75, 0.44, 0.4, 8.45, U); b.box(esp, 0.03, 0.14, 6.77, 0.42, 0.16, 8.43, U);
  for (const z of [6.75, 7.58, 8.42]) b.box(esp, 0.03, 0, z, 0.44, 0.36, z + 0.03, G);
  b.solid(0.03, 0, 6.75, 0.44, 0.4, 8.45);
  b.box(M.plain('#b48a55', 0.9), 0.06, 0.4, 6.85, 0.4, 0.62, 7.3, {}); b.box(M.plain('#e3ded2', 0.7), 0.08, 0.4, 7.4, 0.36, 0.5, 7.75, {});
  // the clock on the west wall (IMG_8989, IMG_9003)
  const face = new THREE.Mesh(new THREE.CircleGeometry(0.15, 28).rotateY(Math.PI / 2), new THREE.MeshBasicMaterial({ map: clockFace(256, { bg: '#f6f4ec' }), toneMapped: true }));
  face.position.set(0.034, 2.0, 8.75); ctx.clockFaces = [face];
  b.cyl(m.dark, 0.0, 2.0, 8.75, 0.175, 0.03, { rz: -90, seg: 28, cast: false });
  // the ceiling fan with its light (IMG_8986, IMG_8989): white, five blades
  const [fx, fz] = P.FAN;
  b.cyl(m.white, fx, H - 0.14, fz, 0.025, 0.14, { seg: 8 }); b.cyl(m.white, fx, H - 0.3, fz, 0.1, 0.16, { seg: 16 });
  for (let i = 0; i < 5; i++) b.rbox(m.white, fx + Math.sin(i * 1.2566) * 0.36, H - 0.22, fz + Math.cos(i * 1.2566) * 0.36, 0.13, 0.008, 0.56, -i * 72, { cast: false });
  b.sphere(ctx.lampMat('#fff3da', 2.8, 0.95, 0.3), fx, H - 0.36, fz, 0.11, { sy: 0.75, seg: 14, cast: false });
  // the fish tank on its cupboard at the kitchen's corner (IMG_8986, IMG_9210, IMG_9279)
  const ax0 = K.x0 - 0.43, az0 = 6.95, az1 = 7.75, lw = wood('#d9c79a', 0.25);
  b.box(lw, ax0, 0, az0, ax0 + 0.4, 0.75, az1, { ...G, solid: true });
  const water = new THREE.MeshStandardMaterial({ color: '#7fb9a0', roughness: 0.1, transparent: true, opacity: 0.5, emissive: '#3f7f5c', emissiveIntensity: 0.35 }); water.userData.noCast = true; water.userData.order = 3; ctx.water = water;
  b.box(m.dark, ax0 + 0.03, 0.75, az0 + 0.02, ax0 + 0.37, 0.775, az1 - 0.02, {}); b.box(m.dark, ax0 + 0.03, 1.16, az0 + 0.02, ax0 + 0.37, 1.185, az1 - 0.02, {});
  b.box(water, ax0 + 0.04, 0.775, az0 + 0.03, ax0 + 0.36, 1.14, az1 - 0.03, { cast: false });
  for (let i = 0; i < 7; i++) b.sphere(M.plain(i % 2 ? '#4f9a3a' : '#6cb24a', 0.9), ax0 + 0.12 + (i % 3) * 0.08, 0.84 + (i % 4) * 0.03, az0 + 0.1 + i * 0.09, 0.07, { sy: 1.5, seg: 8, cast: false });
  b.box(M.plain('#5a554c', 0.95), ax0 + 0.045, 0.776, az0 + 0.035, ax0 + 0.355, 0.8, az1 - 0.035, { cast: false });
  hot(ctx, 'fish', ax0, 1.0, (az0 + az1) / 2, 0.35);

  /* the kitchen: three runs under a soffit, open to the table on the west */
  const cab = M.plain('#a5a49d', 0.55), cabD = M.plain('#9b9a93', 0.55), top = M.plain('#26262a', 0.35), d = K.depth, c = K.counter, [u0, u1] = K.upper, pull = m.steel;
  const base = (x0, z0, x1, z1) => { b.box(cab, x0, 0.1, z0, x1, c - 0.04, z1, { solid: true }); b.box(m.dark, x0 + 0.03, 0, z0 + 0.03, x1 - 0.03, 0.1, z1 - 0.03, { cast: false }); b.box(top, x0 - 0.01, c - 0.04, z0 - 0.01, x1 + 0.01, c, z1 + 0.01, {}); };
  /** doors on a face of a run: `axis` the way the face looks; a0…a1 along it, at `f` */
  const doors = (axis, a0, a1, f, y0, y1, n) => { for (let i = 0; i < n; i++) { const p0 = a0 + (a1 - a0) * i / n + 0.012, p1 = a0 + (a1 - a0) * (i + 1) / n - 0.012, s = axis === '+z' || axis === '+x' ? 1 : -1;
    if (axis[1] === 'z') { b.box(cabD, p0, y0 + 0.012, f, p1, y1 - 0.012, f + s * 0.018, { cast: false }); b.box(pull, (i % 2 ? p0 + 0.04 : p1 - 0.055), y0 > 1 ? y0 + 0.06 : y1 - 0.2, f + s * 0.018, (i % 2 ? p0 + 0.055 : p1 - 0.04), y0 > 1 ? y0 + 0.2 : y1 - 0.06, f + s * 0.04, { cast: false }); }
    else { b.box(cabD, f, y0 + 0.012, p0, f + s * 0.018, y1 - 0.012, p1, { cast: false }); b.box(pull, f + s * 0.018, y0 > 1 ? y0 + 0.06 : y1 - 0.2, (i % 2 ? p0 + 0.04 : p1 - 0.055), f + s * 0.04, y0 > 1 ? y0 + 0.2 : y1 - 0.06, (i % 2 ? p0 + 0.055 : p1 - 0.04), { cast: false }); } } };
  const zn = K.z0 + P.PART / 2, xe = W, zs = D;
  // north run (against the block): a counter, the range under the microwave, a counter
  base(K.x0 + 0.05, zn, 4.05, zn + d); doors('+z', K.x0 + 0.05, 4.05, zn + d, 0.1, c - 0.05, 1);
  base(4.81, zn, 5.03, zn + d); doors('+z', 4.81, 5.03, zn + d, 0.1, c - 0.05, 1);
  b.box(M.plain('#d9dbdc', 0.35, 0.6), 4.05, 0.02, zn, 4.81, c - 0.02, zn + d + 0.02, { solid: true }); b.box(M.plain('#101012', 0.2), 4.05, c - 0.02, zn, 4.81, c + 0.005, zn + d, { cast: false }); b.box(M.plain('#101012', 0.3), 4.1, 0.3, zn + d + 0.02, 4.76, 0.72, zn + d + 0.03, { cast: false });
  b.box(M.plain('#d9dbdc', 0.35, 0.6), 4.05, c, zn, 4.81, c + 0.12, zn + 0.06, { cast: false }); b.bar(pull, 4.12, 0.78, zn + d + 0.05, 4.74, 0.78, zn + d + 0.05, 0.018, { round: true });
  for (const [x, z, r] of [[4.25, zn + 0.2, 0.09], [4.6, zn + 0.42, 0.11]]) { b.cyl(M.plain('#3a3a3e', 0.4, 0.5), x, c + 0.005, z, r, 0.1, { seg: 14 }); b.cyl(m.dark, x, c + 0.105, z, r * 1.02, 0.012, { seg: 14, cast: false }); }
  b.box(cab, K.x0 + 0.05, u0, zn, 4.05, u1, zn + 0.33, {}); doors('+z', K.x0 + 0.05, 4.05, zn + 0.33, u0, u1, 1);
  b.box(M.plain('#c9cbcc', 0.3, 0.7), 4.05, u0, zn, 4.81, u0 + 0.42, zn + 0.4, {}); b.box(M.plain('#0d0d0f', 0.15), 4.08, u0 + 0.03, zn + 0.4, 4.6, u0 + 0.39, zn + 0.408, { cast: false }); b.bar(pull, 4.66, u0 + 0.05, zn + 0.43, 4.66, u0 + 0.37, zn + 0.43, 0.016, { round: true });
  b.box(cab, 4.05, u0 + 0.42, zn, 4.81, u1, zn + 0.33, {}); doors('+z', 4.05, 4.81, zn + 0.33, u0 + 0.42, u1, 2);
  b.box(cab, 4.81, u0, zn, xe, u1, zn + 0.33, {}); doors('+z', 4.81, 5.4, zn + 0.33, u0, u1, 1);
  b.box(M.plain('#e6c21f', 0.5), K.x0 + 0.2, c, zn + 0.18, K.x0 + 0.36, c + 0.3, zn + 0.32, {});                                    // the yellow jug of oil (IMG_9228)
  // the refrigerator: white, the freezer on top, boxes on it (IMG_9279)
  const fz0 = zn + d + 0.02;
  b.box(M.plain('#eeeeea', 0.4), xe - 0.74, 0.02, fz0, xe - 0.02, 1.66, fz0 + 0.74, { solid: true }); b.box(m.dark, xe - 0.745, 1.17, fz0 + 0.01, xe - 0.74, 1.18, fz0 + 0.73, { cast: false });
  b.box(pull, xe - 0.77, 0.6, fz0 + 0.06, xe - 0.745, 1.1, fz0 + 0.085, { cast: false }); b.box(pull, xe - 0.77, 1.25, fz0 + 0.06, xe - 0.745, 1.55, fz0 + 0.085, { cast: false });
  b.box(M.plain('#b08d5c', 0.9), xe - 0.6, 1.66, fz0 + 0.1, xe - 0.1, 1.84, fz0 + 0.6, {});
  b.box(cab, xe - 0.33, 1.9, zn + 0.33, xe, u1, zs, {}); doors('-x', zn + 0.33, zs - 0.33, xe - 0.33, 1.9, u1, 4);
  // east and south runs: counters, a sink in the south one — the sink's place is GUESSED
  base(xe - d, fz0 + 0.76, xe, zs - d); doors('-x', fz0 + 0.76, zs - d, xe - d, 0.1, c - 0.05, 1);
  base(K.x0 + 0.05, zs - d, xe, zs); doors('-z', K.x0 + 0.05, xe - d, zs - d, 0.1, c - 0.05, 4);
  b.box(M.plain('#c8cacb', 0.3, 0.8), 4.0, c - 0.02, zs - 0.52, 4.72, c + 0.004, zs - 0.12, { cast: false }); b.box(M.plain('#8a8d8f', 0.4, 0.8), 4.04, c - 0.16, zs - 0.48, 4.68, c + 0.006, zs - 0.16, { cast: false });
  b.bar(pull, 4.36, c, zs - 0.08, 4.36, c + 0.24, zs - 0.08, 0.022, { round: true }); b.bar(pull, 4.36, c + 0.24, zs - 0.08, 4.36, c + 0.2, zs - 0.26, 0.02, { round: true });
  b.box(cab, K.x0 + 0.05, u0, zs - 0.33, xe - 0.33, u1, zs, {}); doors('-z', K.x0 + 0.05, xe - 0.33, zs - 0.33, u0, u1, 4);
  b.cyl(M.plain('#f3f1ea', 0.9), K.x0 + 0.3, c, zs - 0.3, 0.06, 0.27, { seg: 14 }); b.cyl(M.plain('#b8b0a2', 0.8), K.x0 + 0.62, c, zs - 0.32, 0.055, 0.16, { seg: 12 });   // a roll of paper towel, a crock of spoons (IMG_8986)
  // the soffit over the three runs
  b.box(m.wall, K.x0 + 0.05, K.soffit, zn, xe, H, zn + 0.36, { cast: false }); b.box(m.wall, xe - 0.36, K.soffit, zn, xe, H, zs, { cast: false }); b.box(m.wall, K.x0 + 0.05, K.soffit, zs - 0.36, xe, H, zs, { cast: false });
  b.box(ctx.lampMat('#f4f7ff', 2.2, 0.95, 0.3), 4.2, H - 0.05, 8.3, 4.9, H - 0.005, 8.75, { cast: false });                          // the kitchen's light — GUESSED (no picture looks up at it)
  hot(ctx, 'kitchen', 4.43, 1.25, zn + 0.45, 0.35);
}

/* ── upstairs ────────────────────────────────────────────────────────────────────────────────────────────────────── */
export function buildUpstairs(b, ctx, scene, shared) {
  const m = mats(), R = P.ROOM, BA = P.BATH, S = P.STAIR;
  b.push(0, UP, 0, 0, true);
  dome(b, ctx, 4.9, H, 5.5);                                                                                                         // over the stair's head (IMG_0361)
  hot(ctx, 'front-room', (P.FRONT_ROOM_DOOR.x0 + P.FRONT_ROOM_DOOR.x1) / 2, 1.2, P.LANDING.strip.z0 + 0.04, 0.3);

  /* his room */
  // the mattress on the floor along the west wall, a green sheet on it (IMG_6682, IMG_6681)
  const green = M.plain('#566b2c', 0.95);
  b.box(green, 0.06, 0, 7.82, 1.03, 0.19, 9.74, { solid: true }); b.box(M.plain('#d9d3c6', 0.98), 0.1, 0.19, 8.5, 1.0, 0.25, 9.3, { cast: false }); b.sphere(M.plain('#ebe7dc', 0.98), 0.55, 0.24, 9.5, 0.5, { sx: 0.56, sy: 0.11, sz: 0.34, seg: 12, cast: false });
  // the black desk under the window, its trestle legs; monitor, laptop, speakers, the red mouse mat (IMG_6960, IMG_7036)
  const k = M.plain('#17171a', 0.45), dx0 = 1.28, dx1 = 2.48, dz0 = D - 0.62;
  b.box(k, dx0, 0.72, dz0, dx1, 0.745, D - 0.02, { solid: false }); b.solid(dx0, 0, dz0, dx1, 0.745, D - 0.02);
  for (const x of [dx0 + 0.08, dx1 - 0.08]) { b.bar(k, x, 0.72, dz0 + 0.3, x, 0, dz0 + 0.04, 0.03, {}); b.bar(k, x, 0.72, dz0 + 0.3, x, 0, D - 0.06, 0.03, {}); b.box(k, x - 0.015, 0.3, dz0 + 0.14, x + 0.015, 0.33, D - 0.16, { cast: false }); }
  const desk = canvasTex(512, 288, (g, w, h) => { g.fillStyle = '#16324f'; g.fillRect(0, 0, w, h); g.fillStyle = '#f2f3f5'; g.fillRect(40, 30, 300, 200); g.fillStyle = '#d7dbe2'; g.fillRect(40, 30, 300, 22); g.fillStyle = '#3d74c7'; g.fillRect(52, 70, 120, 8); g.fillStyle = '#9aa3b2'; for (let i = 0; i < 9; i++) g.fillRect(52, 92 + i * 14, 180 + (i * 37) % 90, 5); g.fillStyle = '#1f2630'; g.fillRect(0, h - 22, w, 22); }, { repeat: false });
  const mx = 2.0, mz = D - 0.2;
  b.box(k, mx - 0.27, 0.83, mz - 0.02, mx + 0.27, 1.17, mz + 0.012, {}); b.quad(M.screen(desk), '-z', mx, 1.0, mz - 0.022, 0.5, 0.3, { cast: false }); b.box(k, mx - 0.02, 0.745, mz, mx + 0.02, 0.85, mz + 0.03, {}); b.box(k, mx - 0.1, 0.745, mz - 0.06, mx + 0.1, 0.757, mz + 0.08, { cast: false });
  b.box(M.plain('#2a2c30', 0.4), 1.42, 0.745, D - 0.5, 1.76, 0.762, D - 0.27, { cast: false }); b.rbox(M.plain('#2a2c30', 0.4), 1.59, 0.87, D - 0.2, 0.34, 0.23, 0.012, 0, { rx: -18, cast: false });
  for (const x of [1.82, 2.34]) b.box(k, x, 0.745, D - 0.22, x + 0.07, 0.95, D - 0.14, { cast: false });
  b.box(M.plain('#c8202a', 0.8), 2.12, 0.745, D - 0.52, 2.36, 0.749, D - 0.32, { cast: false }); b.sphere(M.plain('#2b4f9a', 0.5), 2.24, 0.762, D - 0.42, 0.035, { sy: 0.6, seg: 10, cast: false });
  hot(ctx, 'desk', mx, 1.0, mz - 0.1, 0.35);
  // the dark wooden chair at the piano, the dark stool at the desk (IMG_6960)
  put(b, 'E', 2.02, 8.28, 0.44, 0.44); chair(b, { mat: wood('#5a2f1c', 0.5), w: 0.44, d: 0.44, slats: 4, back: 0.95 }); b.pop();
  const st = wood('#4a2819', 0.5); b.box(st, 1.62, 0.4, 8.75, 2.02, 0.44, 9.1, U); for (const [x, z] of [[1.63, 8.76], [1.97, 8.76], [1.63, 9.05], [1.97, 9.05]]) b.box(st, x, 0, z, x + 0.04, 0.4, z + 0.04, G); b.solid(1.62, 0, 8.75, 2.02, 0.44, 9.1);
  torchiere(b, ctx, 2.72, D - 0.22);
  // the low red lacquered table along the west wall, a small screen and a desk lamp on it, plastic drawers in the corner (IMG_6681, IMG_7353, IMG_3462)
  const lac = M.plain('#6f1d17', 0.25);
  b.box(lac, 0.06, 0.26, 6.55, 0.78, 0.31, 7.65, {}); b.box(M.plain('#b8862f', 0.5), 0.07, 0.2, 6.56, 0.77, 0.26, 7.64, { cast: false }); for (const [x, z] of [[0.08, 6.57], [0.7, 6.57], [0.08, 7.57], [0.7, 7.57]]) b.box(lac, x, 0, z, x + 0.06, 0.2, z + 0.06, {});
  b.solid(0.06, 0, 6.55, 0.78, 0.31, 7.65);
  b.box(k, 0.14, 0.33, 6.75, 0.17, 0.62, 7.2, {}); b.box(M.plain('#0b0c0e', 0.15), 0.171, 0.35, 6.77, 0.174, 0.6, 7.18, { cast: false }); b.cyl(k, 0.3, 0.31, 7.4, 0.07, 0.015, { seg: 12 }); b.bar(k, 0.3, 0.32, 7.4, 0.36, 0.6, 7.36, 0.015, { round: true }); b.sphere(k, 0.4, 0.6, 7.33, 0.06, { sy: 0.5, seg: 10, cast: false });
  const pl = M.plain('#f1f1ee', 0.5); b.box(pl, 0.05, 0, R.z0 + 0.03, 0.42, 0.62, R.z0 + 0.33, { solid: true }); for (let i = 0; i < 3; i++) b.box(M.glass('#dfe8ea', 0.5), 0.06, 0.03 + i * 0.2, R.z0 + 0.33, 0.41, 0.2 + i * 0.2, R.z0 + 0.336, { cast: false });
  // the closet: white sliding doors, the east one shut, jackets on the rod, a case on its floor (IMG_7353)
  const C = R.closet, cz = R.z0 - 0.06;
  b.box(m.white, (C.x0 + C.x1) / 2 - 0.02, 0.02, cz - 0.012, C.x1 - 0.01, C.y1 - 0.02, cz + 0.012, {}); b.box(m.white, (C.x0 + C.x1) / 2 - 0.1, 0.02, cz - 0.04, C.x1 - 0.1, C.y1 - 0.02, cz - 0.016, {});
  b.box(m.trim, C.x0, C.y1 - 0.02, R.z0 - P.PART, C.x1, C.y1 + 0.03, R.z0 + 0.012, { cast: false });
  b.box(m.white, C.x0, 1.7, C.z0, C.x1, 1.72, R.z0 - 0.14, { cast: false }); b.bar(m.steel, C.x0, 1.62, C.z0 + 0.3, C.x1, 1.62, C.z0 + 0.3, 0.025, { round: true });
  for (let i = 0; i < 6; i++) b.box(M.plain(['#2a5aa8', '#1e2c4a', '#2a5aa8', '#20242a', '#2f66b8', '#6a2530'][i], 0.9), C.x0 + 0.08 + i * 0.1, 0.78 + (i % 2) * 0.08, C.z0 + 0.1, C.x0 + 0.15 + i * 0.1, 1.6, C.z0 + 0.5, { cast: false });
  b.box(M.plain('#20242a', 0.8), C.x0 + 0.08, 0, C.z0 + 0.08, C.x0 + 0.72, 0.28, C.z0 + 0.5, {}); b.box(M.plain('#e9d24a', 0.8), C.x0 + 0.1, 1.72, C.z0 + 0.06, C.x0 + 0.5, 1.86, C.z0 + 0.4, { cast: false });
  b.box(M.plain('#1c1d21', 0.7), 1.25, 0, 6.3, 1.72, 0.75, 6.58, { solid: true });                                                    // the big black suitcase standing before it (IMG_6681)

  /* the bathroom (IMG_7412) */
  const tub = M.plain('#f3f2ee', 0.25), tx0 = W - BA.tub, tz0 = D - 1.53, oakB = wood('#c79a5c', 0.35), wt = M.whiteTile();
  b.box(tub, tx0, 0, tz0, W, 0.44, D, { solid: true }); b.box(M.plain('#e6e8e6', 0.2), tx0 + 0.07, 0.16, tz0 + 0.07, W - 0.07, 0.445, D - 0.07, { cast: false });
  b.box(m.wall, tx0, 0, tz0 - 0.1, W, H, tz0, { solid: true });                                                                       // the wall at the tub's head
  b.quad(wt, '-x', W - 0.004, 1.2, D - 0.765, 1.53, 1.56, { uv: [0.6, 0.6], cast: false }); b.quad(wt, '+z', tx0 + 0.38, 1.2, tz0 + 0.004, 0.76, 1.56, { uv: [0.6, 0.6], cast: false }); b.quad(wt, '-z', tx0 + 0.38, 0.9, D - 0.004, 0.76, 0.92, { uv: [0.6, 0.6], cast: false });
  for (const y of [0.44, 1.95]) b.box(m.alu, tx0 - 0.015, y, tz0, tx0 + 0.03, y + 0.035, D, { cast: false });
  b.box(M.glass('#dfe9e8', 0.3), tx0 + 0.004, 0.47, tz0 + 0.02, tx0 + 0.01, 1.95, tz0 + 0.8, { cast: false }); b.box(M.glass('#dfe9e8', 0.3), tx0 - 0.012, 0.47, tz0 + 0.72, tx0 - 0.006, 1.95, D - 0.02, { cast: false });
  b.solid(tx0 - 0.02, 0.44, tz0, tx0 + 0.03, 1.95, D);
  const vz0 = D - 1.5; b.box(oakB, BA.x0, 0.08, vz0, BA.x0 + BA.vanity - 0.03, 0.8, D, { ...G, solid: true }); b.box(wt, BA.x0, 0.8, vz0 - 0.01, BA.x0 + BA.vanity, 0.84, D, { uv: [0.42, 0.42], uvw: true });
  for (let i = 0; i < 3; i++) b.box(wood('#d2a868', 0.4), BA.x0 + BA.vanity - 0.03, 0.14, vz0 + 0.04 + i * 0.48, BA.x0 + BA.vanity - 0.015, 0.74, vz0 + 0.48 + i * 0.48, { ...U, cast: false });
  b.cyl(M.plain('#f6f5f1', 0.2), BA.x0 + 0.27, 0.78, vz0 + 0.8, 0.2, 0.07, { seg: 20, cast: false }); b.cyl(M.plain('#dfe2e0', 0.2), BA.x0 + 0.27, 0.842, vz0 + 0.8, 0.17, 0.004, { seg: 20, cast: false }); b.bar(m.steel, BA.x0 + 0.06, 0.84, vz0 + 0.8, BA.x0 + 0.06, 0.98, vz0 + 0.8, 0.02, { round: true }); b.bar(m.steel, BA.x0 + 0.06, 0.97, vz0 + 0.8, BA.x0 + 0.18, 0.95, vz0 + 0.8, 0.018, { round: true });
  b.box(M.plain('#cfd8dc', 0.08, 0.9), BA.x0 + 0.004, 1.12, vz0 + 0.5, BA.x0 + 0.012, 1.78, vz0 + 1.1, { cast: false }); b.box(m.alu, BA.x0, 1.1, vz0 + 0.48, BA.x0 + 0.008, 1.8, vz0 + 1.12, { cast: false });   // the mirror over the basin
  b.bar(m.steel, 4.32, 1.15, D - 0.06, 4.92, 1.15, D - 0.06, 0.018, { round: true }); b.box(M.plain('#9db5a6', 0.98), 4.36, 0.72, D - 0.085, 4.6, 1.17, D - 0.05, { cast: false });   // the rail under the window, a green towel on it
  const wc = M.plain('#f4f3ef', 0.2); b.box(wc, W - 0.2, 0.36, 7.62, W - 0.02, 0.78, 8.06, {}); b.cyl(wc, W - 0.47, 0, 7.84, 0.17, 0.38, { seg: 16 }); b.cyl(wc, W - 0.47, 0.38, 7.84, 0.2, 0.04, { seg: 16, cast: false }); b.solid(W - 0.68, 0, 7.6, W, 0.78, 8.08);   // the toilet — its place is GUESSED
  b.box(M.plain('#e9e4d8', 0.98), BA.x0 + 0.62, 0.002, D - 1.25, BA.x0 + 1.2, 0.012, D - 0.75, { cast: false });
  b.box(ctx.lampMat('#fff4e2', 2.0, 0.95, 0.3), BA.x0 + 0.01, 1.84, vz0 + 0.56, BA.x0 + 0.07, 1.92, vz0 + 1.04, { cast: false });   // a strip light over the mirror — GUESSED
  hot(ctx, 'bath', 4.83, 1.6, D - 0.05, 0.3);
  b.pop();

  /* the piano: a slim black digital piano on a folding stand along his east wall, from 23 May 2021 (IMG_6960–6962) */
  const piano = part(scene, shared, pb => {
    pb.push(0, UP, 0, 0, true);
    const pk = M.plain('#141416', 0.4), px = R.x1 - 0.34, pz0 = D - 0.55 - 1.326, pz1 = D - 0.55;
    pb.box(pk, px, 0.72, pz0, px + 0.295, 0.875, pz1, {}); pb.box(pk, px + 0.16, 0.875, pz0 + 0.34, px + 0.21, 1.1, pz0 + 0.98, { cast: false }); pb.box(M.plain('#f7f7f2', 0.3), px + 0.15, 0.93, pz0 + 0.52, px + 0.156, 1.14, pz0 + 0.68, { cast: false });
    const keys = plateTex(1024, 64, (g, w, h) => { g.fillStyle = '#f4f3ee'; g.fillRect(0, 0, w, h); const ww = w / 52; g.fillStyle = '#b9b7b0'; for (let i = 1; i < 52; i++) g.fillRect(i * ww - 0.6, 0, 1.2, h); g.fillStyle = '#0c0c0e'; for (let i = 0; i < 51; i++) { const n = (i + 5) % 7; if (n === 1 || n === 4) continue; g.fillRect((i + 1) * ww - ww * 0.3, 0, ww * 0.6, h * 0.62); } });
    const kq = new THREE.Mesh(new THREE.PlaneGeometry(1.225, 0.14).rotateX(-Math.PI / 2).rotateY(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: keys, roughness: 0.35 })); kq.position.set(px + 0.09, UP + 0.878, (pz0 + pz1) / 2); pb.extra = kq;
    for (const z of [pz0 + 0.22, pz1 - 0.22]) { pb.bar(pk, px - 0.12, 0, z, px + 0.3, 0.02, z, 0.035, {}); pb.bar(pk, px + 0.02, 0.02, z, px + 0.25, 0.7, z, 0.035, {}); pb.bar(pk, px + 0.25, 0.7, z, px + 0.02, 0.72, z, 0.03, {}); }
    pb.bar(pk, px + 0.14, 0.36, pz0 + 0.22, px + 0.14, 0.36, pz1 - 0.22, 0.025, {});
    pb.solid(px - 0.05, 0, pz0, R.x1, 0.9, pz1);
    pb.pop();
  }, 'piano');
  if (piano.children.length) { /* the keys' own picture */ }
  return { piano };
}

/** the keys of the piano, laid on after the merge (a picture of 88 keys on a strip) */
export function pianoKeys(group) {
  const R = P.ROOM, px = R.x1 - 0.34, pz0 = D - 0.55 - 1.326, pz1 = D - 0.55;
  const keys = plateTex(1024, 64, (g, w, h) => { g.fillStyle = '#f4f3ee'; g.fillRect(0, 0, w, h); const ww = w / 52; g.fillStyle = '#b9b7b0'; for (let i = 1; i < 52; i++) g.fillRect(i * ww - 0.6, 0, 1.2, h); g.fillStyle = '#0c0c0e'; for (let i = 0; i < 51; i++) { const n = (i + 5) % 7; if (n === 1 || n === 4) continue; g.fillRect((i + 1) * ww - ww * 0.3, 0, ww * 0.6, h * 0.62); } });
  const kq = new THREE.Mesh(new THREE.PlaneGeometry(1.225, 0.14).rotateX(-Math.PI / 2).rotateY(Math.PI / 2), new THREE.MeshStandardMaterial({ map: keys, roughness: 0.35 }));
  kq.position.set(px + 0.085, UP + 0.878, (pz0 + pz1) / 2); kq.receiveShadow = true; group.add(kq);
}

/** Tết of 2022 in the dining area: branches of blossom in a tall glass vase on the bench, hung with red (IMG_8989, IMG_9003) */
export function buildTet(scene, shared) {
  return part(scene, shared, b => {
    const x = 0.24, z = 8.2, y = 0.4, br = M.plain('#5b4636', 0.9), red = M.plain('#c9242b', 0.7), gold = M.plain('#e2b53a', 0.5);
    b.cyl(M.glass('#d9e6e4', 0.35), x, y, z, 0.085, 0.42, { r2: 0.1, seg: 14, cast: false });
    let s = 7; const R = () => { s = (s * 16807) % 2147483647; return s / 2147483647; };
    for (let i = 0; i < 16; i++) {
      const a = R() * 6.283, l = 0.75 + R() * 0.55, lean = 0.18 + R() * 0.42, ex = x + Math.cos(a) * l * lean + 0.12, ez = z + Math.sin(a) * l * lean * 1.3, ey = y + 0.3 + l;
      b.bar(br, x, y + 0.3, z, ex, ey, ez, 0.012, { round: true, seg: 5, cast: false });
      for (let j = 0; j < 3; j++) { const t = 0.45 + R() * 0.5, bx = x + (ex - x) * t, by = y + 0.3 + (ey - y - 0.3) * t, bz = z + (ez - z) * t; b.bar(br, bx, by, bz, bx + (R() - 0.3) * 0.22, by + 0.12 + R() * 0.16, bz + (R() - 0.5) * 0.26, 0.006, { round: true, seg: 4, cast: false }); if (j === 0) b.sphere(M.plain('#f1d86a', 0.8), bx, by + 0.02, bz, 0.012, { seg: 6, cast: false }); }
      if (i % 2 === 0) { const hx = x + (ex - x) * 0.8, hz = z + (ez - z) * 0.8, hy = y + 0.3 + (ey - y - 0.3) * 0.8; b.box(red, hx - 0.03, hy - 0.2, hz - 0.004, hx + 0.03, hy - 0.08, hz + 0.004, { cast: false }); b.box(gold, hx - 0.012, hy - 0.16, hz - 0.006, hx + 0.012, hy - 0.12, hz + 0.006, { cast: false }); b.bar(red, hx, hy, hz, hx, hy - 0.08, hz, 0.004, { round: true, seg: 4, cast: false }); }
    }
    b.box(M.plain('#c9242b', 0.7), 0.08, 0.4, 7.82, 0.34, 0.62, 8.02, {});                                                           // a red box of sweets beside it
  }, 'tet');
}
