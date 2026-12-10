/* The studio: its shell (walls, soffit, pier, the window and its frame, the door, the bathroom's box) and what stood in
   it in his pictures of November 2020 (the bed with the blue sheets, the little shelf, the suitcase, the television on
   the wall, the white side table, the oval black table with his laptop and speakers, the black folding chair, the
   white plastic chair, the dark wardrobe, the kitchenette of white cupboards, the rattan lamp, the curtains). Numbers
   from plan.js. */
import * as THREE from 'three';
import { M, canvasTex, planksTex, curtainTex, rng } from '../../engine/tex.js';
import * as P from './plan.js';

const { W, D, H, WALL: T, WIN, BEAM, PIER, AC, CURTAIN, BED, SHELF, CASE, TV, SIDE, TABLE, FOLD, MONO, BIN, WARDROBE, KITCHEN, DOOR, LAMP, CHAIR, SWITCH } = P;

/** the materials of one build (made when the room is built, not when this file is read) */
export function mats() {
  const std = o => new THREE.MeshStandardMaterial(o);
  const grille = canvasTex(128, 128, (g, w, h) => { g.fillStyle = '#eceae4'; g.fillRect(0, 0, w, h); g.fillStyle = '#b9b7b0'; for (let y = 10; y < h * 0.7; y += 7) g.fillRect(8, y, w * 0.62, 3); g.fillStyle = '#d6d3cc'; g.fillRect(w * 0.72, 12, w * 0.22, h * 0.5); g.fillStyle = '#8c8a84'; for (const y of [26, 50]) { g.beginPath(); g.arc(w * 0.83, y, 7, 0, 7); g.fill(); } }, { repeat: false });
  const screen = canvasTex(256, 160, (g, w, h) => { const gr = g.createLinearGradient(0, 0, w, h); gr.addColorStop(0, '#2c4f7c'); gr.addColorStop(1, '#16253a'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#f2f4f6'; g.fillRect(w * 0.08, h * 0.1, w * 0.84, h * 0.72); g.fillStyle = '#c7cdd4'; for (let y = h * 0.16; y < h * 0.76; y += 9) g.fillRect(w * 0.12, y, w * (0.4 + ((y * 7) % 30) / 100), 3); }, { repeat: false });
  const sheet = canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#9ec4de'; g.fillRect(0, 0, w, h); const R = rng(9); for (let i = 0; i < 90; i++) { g.strokeStyle = `rgba(60,90,120,${(R() * 0.12).toFixed(3)})`; g.lineWidth = 1 + R() * 3; g.beginPath(); const x = R() * w, y = R() * h; g.moveTo(x, y); g.bezierCurveTo(x + 30, y + R() * 40 - 20, x + 60, y + R() * 40 - 20, x + 90, y + R() * 30 - 15); g.stroke(); } });
  const rattan = canvasTex(64, 64, (g, w, h) => { g.fillStyle = '#e8dcc2'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(150,120,80,0.5)'; for (let k = -w; k < w * 2; k += 8) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k + h, h); g.stroke(); g.beginPath(); g.moveTo(k + h, 0); g.lineTo(k, h); g.stroke(); } });
  return {
    wall: M.paint('#e6dfce'), ceil: std({ color: '#f1efe8', roughness: 0.95 }),
    floor: std({ map: planksTex('#d5c19c'), roughness: 0.55 }),
    trim: M.plain('#efebe1', 0.6), frame: M.plain('#d6d7d3', 0.4, 0.4), glass: new THREE.MeshStandardMaterial({ color: '#d6e6ec', roughness: 0.05, transparent: true, opacity: 0.1, depthWrite: false }),
    ac: std({ map: grille, roughness: 0.7 }), curtain: std({ map: curtainTex('#cbbd9b', 3), roughness: 0.95 }), rod: M.plain('#c9c7c0', 0.35, 0.8),
    bedBase: M.plain('#e5dcc6', 0.9), sheet: std({ map: sheet, roughness: 0.92 }), pillow: M.plain('#a7cbe3', 0.9), duvet: M.plain('#8fb7d6', 0.92),
    honey: M.wood('#a86d3d', 0.4, 2), dark: M.wood('#4d3627', 0.4, 4), black: M.plain('#1c1c1d', 0.5), blackSoft: M.plain('#262729', 0.85), metal: M.plain('#9ea2a5', 0.35, 0.8),
    white: M.plain('#f1f0ec', 0.6), plastic: M.plain('#ece8dc', 0.5), bag: M.plain('#e9edf0', 0.3), blue: M.plain('#2f5fb3', 0.4), counter: M.plain('#141414', 0.3), steel: M.plain('#c4c7c9', 0.3, 0.9),
    door: M.plain('#f1eee7', 0.55), cupboard: M.plain('#f2f1ec', 0.45), fridge: M.plain('#18191a', 0.3, 0.2), hood: M.plain('#3a3c3e', 0.4, 0.5), screen: M.screen(screen), tvOff: M.plain('#0b0c0d', 0.25), rattan: std({ map: rattan, roughness: 0.95 }),
  };
}

/** the shell: walls round the room (the window wall with its opening), floor, ceiling, soffit, pier, skirting */
export function buildShell(b, m) {
  const o = { solid: true };
  const DR = D + DOOR.recess + T;                                                               // (the door's recess runs past the end wall)
  b.box(m.floor, -T, -0.1, -T, W + T, 0, DR, { uv: [1.2, 1.2], uvw: true });
  b.box(m.ceil, -T, H, -T, W + T, H + 0.12, DR);
  b.box(m.wall, -T, 0, -T, 0, H, D + T, { ...o, uv: [2, 2], uvw: true });                       // the left wall
  b.box(m.wall, W, 0, -T, W + T, H, DR, { ...o, uv: [2, 2], uvw: true });                       // the right wall, along the recess too
  b.box(m.wall, 0, 0, D, DOOR.x0 - 0.06, H, D + T, { ...o, uv: [2, 2], uvw: true });          // the end wall, left of the door's recess
  b.box(m.wall, DOOR.x0 - 0.06, DOOR.h + 0.07, D, W, H, D + DOOR.recess + T, { uv: [2, 2], uvw: true });   // over the recess
  b.box(m.wall, DOOR.x0 - 0.06 - T, 0, D, DOOR.x0 - 0.06, H, D + DOOR.recess + T, o); b.box(m.wall, DOOR.x0 - 0.06, 0, D + DOOR.recess, W, H, D + DOOR.recess + T, o);   // the recess's side and back
  // the window wall, round its opening
  b.box(m.wall, 0, 0, -T, WIN.x0, H, 0, { ...o, uv: [2, 2], uvw: true }); b.box(m.wall, WIN.x1, 0, -T, W, H, 0, { ...o, uv: [2, 2], uvw: true });
  b.box(m.wall, WIN.x0, 0, -T, WIN.x1, WIN.y0, 0, o); b.box(m.wall, WIN.x0, WIN.y1, -T, WIN.x1, H, 0);
  b.box(m.trim, WIN.x0 - 0.02, WIN.y0 - 0.025, -0.02, WIN.x1 + 0.02, WIN.y0, 0.07);             // the sill
  b.box(m.wall, 0, BEAM.y0, 0, W, H, BEAM.z1, { uv: [2, 2], uvw: true });                       // the soffit
  b.box(m.wall, 0, 0, 0, PIER.x1, H, PIER.z1, { ...o, uv: [2, 2], uvw: true });                 // the pier
  for (const [x0, z0, x1, z1] of [[0, PIER.z1, 0.012, D], [W - 0.012, 0, W, D], [0, D - 0.012, W, D], [PIER.x1, 0, PIER.x1 + 0.012, PIER.z1]]) b.box(m.trim, x0, 0, z0, x1, 0.08, z1, { cast: false });
  // the window's frame: its outer frame, the middle bar, the transom; glass in each light
  const f = WIN.frame, zf = -0.11;
  b.box(m.frame, WIN.x0, WIN.y0, zf, WIN.x1, WIN.y0 + f, zf + 0.07); b.box(m.frame, WIN.x0, WIN.y1 - f, zf, WIN.x1, WIN.y1, zf + 0.07);
  b.box(m.frame, WIN.x0, WIN.y0, zf, WIN.x0 + f, WIN.y1, zf + 0.07); b.box(m.frame, WIN.x1 - f, WIN.y0, zf, WIN.x1, WIN.y1, zf + 0.07);
  b.box(m.frame, WIN.mid - f / 2, WIN.y0, zf, WIN.mid + f / 2, WIN.y1, zf + 0.07); b.box(m.frame, WIN.x0, WIN.transom - f / 2, zf, WIN.x1, WIN.transom + f / 2, zf + 0.07);
  for (const [x0, x1] of [[WIN.x0 + f, WIN.mid - f / 2], [WIN.mid + f / 2, WIN.x1 - f]]) for (const [y0, y1] of [[WIN.y0 + f, WIN.transom - f / 2], [WIN.transom + f / 2, WIN.y1 - f]]) b.box(m.glass, x0, y0, zf + 0.03, x1, y1, zf + 0.036, { cast: false, recv: false });
  // the door to the corridor at the back of its recess: a white leaf of six panels, its frame, its handle
  const dz = D + DOOR.recess;
  b.box(m.door, DOOR.x0, 0, dz - 0.04, DOOR.x1, DOOR.h, dz);
  for (const [y0, y1] of [[0.12, 0.9], [1.0, 1.5], [1.6, 1.98]]) for (const [x0, x1] of [[DOOR.x0 + 0.1, DOOR.x0 + 0.36], [DOOR.x1 - 0.36, DOOR.x1 - 0.1]]) b.box(m.trim, x0, y0, dz - 0.05, x1, y1, dz - 0.04, { cast: false });
  b.box(m.trim, DOOR.x0 - 0.06, DOOR.h, dz - 0.03, DOOR.x1 + 0.06, DOOR.h + 0.07, dz); for (const x of [DOOR.x0 - 0.06, DOOR.x1]) b.box(m.trim, x, 0, dz - 0.03, x + 0.06, DOOR.h, dz);
  b.box(m.steel, DOOR.x0 + 0.06, 0.98, dz - 0.09, DOOR.x0 + 0.12, 1.02, dz - 0.04);
  // the air conditioner through the wall, the switch under it
  b.box(m.ac, AC.x0, AC.y0, -0.12, AC.x1, AC.y1, AC.depth - 0.12, { grain: 'x' });
  b.box(m.white, SWITCH[0] - 0.04, SWITCH[1] - 0.06, 0, SWITCH[0] + 0.04, SWITCH[1] + 0.06, 0.012, { cast: false });
  // the curtains on their rod, gathered at both sides of the window (folds: thin strips set in and out)
  b.bar(m.rod, CURTAIN.x0, CURTAIN.y, CURTAIN.z, CURTAIN.x1, CURTAIN.y, CURTAIN.z, 0.024, { round: true });
  for (const [a0, a1] of [CURTAIN.left, CURTAIN.right]) { const n = 6, w = (a1 - a0) / n; for (let k = 0; k < n; k++) b.box(m.curtain, a0 + k * w, 0.03, CURTAIN.z + (k % 2 ? 0.03 : -0.02) - 0.02, a0 + (k + 1) * w + 0.01, CURTAIN.y - 0.03, CURTAIN.z + (k % 2 ? 0.03 : -0.02) + 0.01, { uv: [0.4, 1.2], uvw: true }); }
}

/** what stood in it */
export function buildThings(b, m, ctx) {
  const o = { solid: true };
  /* the bed: its box spring, the mattress under the blue sheet, two pillows, the duvet pushed down */
  b.box(m.bedBase, BED.x0, 0, BED.z0, BED.x1, BED.base, BED.z1, o);
  b.box(m.sheet, BED.x0 + 0.01, BED.base, BED.z0 + 0.01, BED.x1 - 0.01, BED.top, BED.z1 - 0.01, { uv: [1.2, 1.2], uvw: true });
  for (const [x0, x1] of [[BED.x0 + 0.1, BED.x0 + 0.7], [BED.x0 + 0.8, BED.x1 - 0.1]]) b.box(m.pillow, x0, BED.top, BED.z0 + 0.08, x1, BED.top + 0.14, BED.z0 + 0.48);
  b.box(m.duvet, BED.x0 + 0.05, BED.top, BED.z0 + 0.7, BED.x1 - 0.15, BED.top + 0.09, BED.z0 + 1.3); b.box(m.duvet, BED.x0 + 0.3, BED.top + 0.09, BED.z0 + 0.8, BED.x1 - 0.4, BED.top + 0.16, BED.z0 + 1.15);
  /* the little shelf of honey-coloured wood behind the bed's head; his black suitcase beside it */
  b.box(m.honey, SHELF.x0, 0, SHELF.z0, SHELF.x1, 0.02, SHELF.z1, o); b.box(m.honey, SHELF.x0, SHELF.h - 0.02, SHELF.z0, SHELF.x1, SHELF.h, SHELF.z1);
  for (const x of [SHELF.x0, SHELF.x1 - 0.02]) b.box(m.honey, x, 0, SHELF.z0, x + 0.02, SHELF.h, SHELF.z1);
  b.box(m.honey, SHELF.x0, SHELF.h / 2 - 0.01, SHELF.z0, SHELF.x1, SHELF.h / 2 + 0.01, SHELF.z1); b.box(m.honey, SHELF.x0, 0, SHELF.z0, SHELF.x1, SHELF.h, SHELF.z0 + 0.01);
  b.box(m.blackSoft, CASE.x0, 0.03, CASE.z0, CASE.x1, CASE.h, CASE.z1, o); b.box(m.metal, (CASE.x0 + CASE.x1) / 2 - 0.12, CASE.h, CASE.z0 + 0.1, (CASE.x0 + CASE.x1) / 2 + 0.12, CASE.h + 0.03, CASE.z0 + 0.14);
  /* the television on the right wall, the white side table under it with what lay on it */
  b.box(m.tvOff, W - 0.07, TV.y - TV.h / 2, TV.z - TV.w / 2, W - 0.01, TV.y + TV.h / 2, TV.z + TV.w / 2);
  b.box(m.white, SIDE.x0, SIDE.h - 0.03, SIDE.z0, SIDE.x1, SIDE.h, SIDE.z1, o); for (const x of [SIDE.x0, SIDE.x1 - 0.04]) for (const z of [SIDE.z0, SIDE.z1 - 0.04]) b.box(m.white, x, 0, z, x + 0.04, SIDE.h - 0.03, z + 0.04);
  b.box(m.bag, SIDE.x0 + 0.06, SIDE.h, SIDE.z0 + 0.05, SIDE.x0 + 0.26, SIDE.h + 0.2, SIDE.z0 + 0.28); b.cyl(m.glass, SIDE.x0 + 0.3, SIDE.h, SIDE.z0 + 0.4, 0.035, 0.24, { seg: 10 });
  b.box(m.black, SIDE.x0 + 0.08, SIDE.h, SIDE.z1 - 0.2, SIDE.x0 + 0.3, SIDE.h + 0.05, SIDE.z1 - 0.06);
  /* the oval black table he worked at: its top (a rectangle with round ends), its legs; the laptop open on it, the two
     speakers, the mouse on its pad, a page */
  const tz0 = TABLE.z - TABLE.l / 2, tz1 = TABLE.z + TABLE.l / 2, r = TABLE.w / 2, top = TABLE.h;
  b.box(m.black, TABLE.x - r, top - 0.03, tz0 + r, TABLE.x + r, top, tz1 - r); for (const z of [tz0 + r, tz1 - r]) b.cyl(m.black, TABLE.x, top - 0.03, z, r, 0.03, { seg: 20 });
  b.solid(TABLE.x - r, 0, tz0, TABLE.x + r, top, tz1);
  for (const z of [tz0 + 0.18, tz1 - 0.18]) for (const dx of [-0.2, 0.2]) b.cyl(m.metal, TABLE.x + dx, 0, z, 0.013, top - 0.03, { seg: 8 });
  const lx = TABLE.x - 0.08, lz = TABLE.z - 0.1;
  b.box(m.blackSoft, lx - 0.17, top, lz - 0.12, lx + 0.17, top + 0.02, lz + 0.12);
  b.rbox(m.blackSoft, lx + 0.17, top + 0.13, lz, 0.012, 0.23, 0.34, 0, { rz: -14 }); b.rbox(m.screen, lx + 0.161, top + 0.13, lz, 0.003, 0.2, 0.31, 0, { rz: -14, cast: false });
  for (const [x, z] of [[TABLE.x + 0.12, tz0 + 0.12], [TABLE.x + 0.14, tz1 - 0.3]]) b.cyl(m.black, x, top, z, 0.055, 0.27, { seg: 14 });
  b.box(m.blackSoft, lx - 0.16, top, lz + 0.18, lx + 0.06, top + 0.004, lz + 0.42); b.sphere(m.blue, lx - 0.05, top + 0.02, lz + 0.3, 0.032);
  b.box(m.white, lx - 0.2, top, lz + 0.46, lx + 0.02, top + 0.002, lz + 0.62, { cast: false });
  /* the black folding chair at the table; the white plastic chair by the wall; the black chair by the wardrobe; the bin */
  foldingChair(b, m, FOLD.x, FOLD.z, 90);
  monobloc(b, m, MONO.x, MONO.z, 180);
  b.box(m.black, CHAIR.x - 0.22, 0.43, CHAIR.z - 0.22, CHAIR.x + 0.22, 0.46, CHAIR.z + 0.22, o);
  for (const dx of [-0.2, 0.2]) for (const dz of [-0.2, 0.2]) b.cyl(m.metal, CHAIR.x + dx, 0, CHAIR.z + dz, 0.011, 0.43, { seg: 6 });
  b.box(m.black, CHAIR.x - 0.22, 0.46, CHAIR.z - 0.24, CHAIR.x + 0.22, 0.86, CHAIR.z - 0.21);
  b.cyl(m.black, BIN[0], 0, BIN[1], 0.14, 0.34, { seg: 14, r2: 0.16, open: true }); b.solid(BIN[0] - 0.15, 0, BIN[1] - 0.15, BIN[0] + 0.15, 0.34, BIN[1] + 0.15);
  /* the dark wardrobe: two doors over two drawers */
  b.box(m.dark, 0, 0, WARDROBE.z0, WARDROBE.x1, WARDROBE.h, WARDROBE.z1, { ...o, grain: 'y' });
  const zm = (WARDROBE.z0 + WARDROBE.z1) / 2;
  b.box(m.black, WARDROBE.x1, 0.62, zm - 0.004, WARDROBE.x1 + 0.004, WARDROBE.h - 0.05, zm + 0.004, { cast: false });
  for (const y of [0.3, 0.62]) b.box(m.black, WARDROBE.x1, y - 0.004, WARDROBE.z0 + 0.03, WARDROBE.x1 + 0.004, y + 0.004, WARDROBE.z1 - 0.03, { cast: false });
  for (const dz of [-0.05, 0.05]) b.box(m.steel, WARDROBE.x1, 1.15, zm + dz - 0.008, WARDROBE.x1 + 0.03, 1.3, zm + dz + 0.008);
  /* the kitchenette in an L: white cupboards under a black top along the end wall (its sink) and back along the left
     wall (a black appliance in it), the black little fridge by the door, white cupboards over the run, the microwave in
     one, the hood over the corner */
  const kz = D - KITCHEN.depth, kt = KITCHEN.top;
  b.box(m.cupboard, 0, 0, kz, KITCHEN.x1, kt - 0.04, D, o); b.box(m.counter, 0, kt - 0.04, kz - 0.02, KITCHEN.x1, kt, D);
  b.box(m.cupboard, 0, 0, KITCHEN.ret, KITCHEN.depth, kt - 0.04, kz, o); b.box(m.counter, 0, kt - 0.04, KITCHEN.ret, KITCHEN.depth + 0.02, kt, kz);
  b.box(m.fridge, KITCHEN.depth + 0.002, 0.08, KITCHEN.ret + 0.12, KITCHEN.depth + 0.01, kt - 0.1, kz - 0.06, { cast: false });
  for (let x = 0.66; x < KITCHEN.x1 - 0.1; x += 0.6) b.box(m.black, x, 0.1, kz - 0.005, x + 0.004, kt - 0.08, kz, { cast: false });
  b.box(m.steel, 0.9, kt - 0.005, kz + 0.08, 1.38, kt + 0.002, D - 0.1);
  b.box(m.fridge, KITCHEN.fridge[0], 0, kz + 0.02, KITCHEN.fridge[1], KITCHEN.fridge[2], D, o);
  b.box(m.cupboard, 0, KITCHEN.upper[0], D - 0.35, KITCHEN.x1, KITCHEN.upper[1], D); b.box(m.cupboard, 0, KITCHEN.upper[0], KITCHEN.ret, 0.35, KITCHEN.upper[1], D - 0.35);
  for (let x = 0.4; x < KITCHEN.x1; x += 0.4) b.box(m.black, x, KITCHEN.upper[0] + 0.04, D - 0.355, x + 0.004, KITCHEN.upper[1] - 0.04, D - 0.35, { cast: false });
  b.box(m.fridge, 1.3, KITCHEN.upper[0] + 0.02, D - 0.36, 1.8, KITCHEN.upper[0] + 0.3, D - 0.34, { cast: false });
  b.box(m.hood, 0.02, KITCHEN.upper[0] - 0.12, D - 0.95, 0.5, KITCHEN.upper[0], D - 0.36);
  /* the rattan lamp of five shades in the middle of the ceiling */
  const [cx, cz] = LAMP, lampM = ctx.lampMat('#ffe9c8', 2.2, 0.92, 0);
  b.cyl(m.white, cx, H - 0.06, cz, 0.08, 0.06, { seg: 16 }); b.cyl(m.metal, cx, H - 0.32, cz, 0.012, 0.28, { seg: 6 });
  for (let k = 0; k < 5; k++) { const a = k / 5 * Math.PI * 2, x = cx + Math.cos(a) * 0.24, z = cz + Math.sin(a) * 0.24; b.bar(m.metal, cx, H - 0.3, cz, x, H - 0.34, z, 0.012); b.cyl(m.rattan, x, H - 0.5, z, 0.07, 0.16, { seg: 12, r2: 0.06, open: true, cast: false }); b.sphere(lampM, x, H - 0.43, z, 0.035, { cast: false }); }
  b.cyl(m.rattan, cx, H - 0.46, cz, 0.08, 0.15, { seg: 12, r2: 0.065, open: true, cast: false }); b.sphere(lampM, cx, H - 0.39, cz, 0.035, { cast: false });
}
function foldingChair(b, m, x, z, h) {
  b.push(x, 0, z, h);
  b.box(m.blackSoft, -0.21, 0.43, -0.2, 0.21, 0.47, 0.2, { solid: true });
  b.box(m.blackSoft, -0.2, 0.62, 0.19, 0.2, 0.86, 0.22);
  for (const sx of [-0.2, 0.2]) { b.bar(m.black, sx, 0, -0.24, sx, 0.9, 0.24, 0.018); b.bar(m.black, sx, 0, 0.2, sx, 0.45, -0.1, 0.016); }
  b.pop();
}
function monobloc(b, m, x, z, h) {
  b.push(x, 0, z, h);
  b.box(m.plastic, -0.22, 0.4, -0.22, 0.22, 0.44, 0.2, { solid: true });
  b.box(m.plastic, -0.22, 0.44, 0.17, 0.22, 0.86, 0.21);
  for (const sx of [-0.2, 0.2]) for (const sz of [-0.2, 0.18]) b.cyl(m.plastic, sx, 0, sz, 0.025, 0.42, { seg: 8, r2: 0.02 });
  b.pop();
}
