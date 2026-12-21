/* What stood in the flat, room by room, as his photographs show it (EVIDENCE.md says which picture each thing is from).
   The ground floor is as it was lived in through 2021 and early 2022, without the boxes of the last weeks; upstairs his
   room is the room of spring and summer 2021 — the desk, the mattress on the floor, and from 23 May 2021 the piano. */
import * as THREE from 'three';
import { M } from '../../engine/tex.js';
import { part } from '../../engine/kit.js';
import { chair, table, clockFace, wood, ceilingFan, domeLight, barStool } from '../../engine/furn.js';
import { mats } from './shell.js';
import { buildRoom } from './room.js';
import * as P from './plan.js';

const { W, D, H, UP } = P;
/** set a piece of furn.js (origin its back-left foot, facing +z) so that it fills x0…, z0… and faces N, S, E or W */
const put = (b, face, x0, z0, w, d, y = 0) => (face === 'S' ? b.push(x0, y, z0, 0) : face === 'N' ? b.push(x0 + w, y, z0 + d, 180) : face === 'W' ? b.push(x0 + d, y, z0, 90) : b.push(x0, y, z0 + w, 270));
const hot = (ctx, id, x, y, z, r = 0.3) => ctx.hot.push({ id, pos: [x, y, z], r });
const U = { uv: [1, 1] }, G = { uv: [1, 1], grain: 'y' };

/** a round ceiling fitting (IMG_0363, IMG_0365, IMG_0361) */
const dome = (b, ctx, x, y, z) => { b.push(x, y, z); domeLight(b, ctx.lampMat('#fff1d6', 2.6, 0.92, 0.25)); b.pop(); };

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
  for (const [x, z, ry] of [[4.1, 2.45, 200], [4.25, 3.2, 150]]) { b.push(x, 0, z, ry); barStool(b, { mat: white, pad: m.dark }); b.pop(); }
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
  b.box(M.plain('#f7f6f1', 0.6), tx - 0.012, 1.62, tvz + 0.3, tx - 0.008, 1.65, tvz + 0.42, { cast: false });                       // a slip of paper with the word on it, taped to the wall over it (IMG_7488)
  hot(ctx, 'tv', tvx - 0.03, 1.15, tvz, 0.4);
  dome(b, ctx, 4.3, H, 1.1);
  hot(ctx, 'ra-ngoai', (F.door.x0 + F.door.x1) / 2, 1.15, 0.03, 0.5);
  hot(ctx, 'stair', 5.3, 1.35, 2.0, 0.3);                                                                                          // over the third tread, between two balusters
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
  b.push(fx, H, fz); ceilingFan(b, ctx.lampMat('#fff3da', 2.8, 0.95, 0.3), { mat: m.white, span: 1.28 }); b.pop();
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
  const m = mats(), BA = P.BATH;
  b.push(0, UP, 0, 0, true);
  dome(b, ctx, 4.9, H, 5.5);                                                                                                         // over the stair's head (IMG_0361)
  hot(ctx, 'front-room', (P.FRONT_ROOM_DOOR.x0 + P.FRONT_ROOM_DOOR.x1) / 2, UP + 1.2, P.LANDING.strip.z0 + 0.04, 0.3);

  /* his room: room.js, from the rows of things.js */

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
  hot(ctx, 'bath', 4.83, UP + 1.6, D - 0.05, 0.3);
  b.pop();

  return buildRoom(b, ctx, scene, shared);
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
