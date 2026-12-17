/* What stood in the studio while he lived there (his pictures of 19/11/2020 to 3/3/2021), made of the shapes in
   shapes.js: the kitchenette (kitchen.js); the bed (bed.js); the furniture (furniture.js); what he worked with and the
   television (tech.js); and what says somebody lives here (life.js). The materials of one build are made here, when the room is built; and the soft
   dark under each thing where it meets the floor, and along the walls' feet. */
import * as THREE from 'three';
import { M, canvasTex, rng } from '../../engine/tex.js';
import * as P from './plan.js';
import { cloths, clothMats } from './cloths.js';
import { buildBed } from './bed.js';
import { buildFurniture } from './furniture.js';
import { buildTech, printsTex, screensTex } from './tech.js';
import { buildLife } from './life.js';
import { buildKitchen } from './kitchen.js';
import { contact } from './shapes.js';

const { W, DK, DD, BED, SHELF, CASE, WARDROBE: WR, DESK, TABLE, KITCHEN: K, CORR, BIN, FOLD, MONO, CHAIR } = P;

/** the soft dark under things: four rows of a round fade, each fainter than the last (the strength of a decal is the
 *  row it takes) */
function shadeTex() {
  return canvasTex(64, 256, (g, w, h) => {
    const img = g.createImageData(w, h), rows = [1, 0.72, 0.48, 0.3];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const r = Math.floor(y / 64), v = (y % 64 + 0.5) / 64, u = (x + 0.5) / w, d = Math.hypot((u - 0.5) * 2, (v - 0.5) * 2), a = Math.pow(Math.max(0, 1 - d), 1.6) * rows[r], i = (y * w + x) * 4;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = 0; img.data[i + 3] = Math.round(a * 255);
    }
    g.putImageData(img, 0, 0);
  }, { repeat: false });
}
const ROW = [[0.75, 1], [0.5, 0.75], [0.25, 0.5], [0, 0.25]];   // strong … faint (v runs up the picture)

/** the wicker of the basket under the desk · 12 cm */
function wickerTex() {
  return canvasTex(128, 128, (g, w, h) => {
    g.fillStyle = '#5e4027'; g.fillRect(0, 0, w, h); const R = rng(6);
    for (let y = 0; y < h; y += 8) for (let x = 0; x < w; x += 16) { const o = (y / 8) % 2 ? 8 : 0; const gr = g.createLinearGradient(x + o, y, x + o + 14, y); gr.addColorStop(0, '#6f4c2d'); gr.addColorStop(0.5, '#a57a4c'); gr.addColorStop(1, '#6f4c2d'); g.fillStyle = gr; g.fillRect((x + o) % w, y + 1, 14, 6); }
    for (let i = 0; i < 300; i++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.15).toFixed(2)})`; g.fillRect(R() * w, R() * h, 2, 2); }
  });
}

function mats() {
  const std = o => new THREE.MeshStandardMaterial(o);
  const shade = new THREE.MeshBasicMaterial({ map: shadeTex(), color: '#1e140c', transparent: true, depthWrite: false, side: THREE.DoubleSide });
  shade.userData.noCast = true; shade.userData.noRecv = true; shade.userData.order = 1;
  const screens = new THREE.MeshBasicMaterial({ map: screensTex(), toneMapped: false }); screens.userData.noCast = true;
  const clear = std({ color: '#eef1f4', roughness: 0.22, transparent: true, opacity: 0.42, depthWrite: false, side: THREE.DoubleSide }); clear.userData.noCast = true; clear.userData.order = 2;
  return {
    ...clothMats(cloths()), shade, screens, clearBag: clear,
    prints: std({ map: printsTex(), roughness: 0.6 }), wicker: std({ map: wickerTex(), roughness: 0.85 }),
    /* wood */
    walnut: M.wood('#4d3b2e', 0.45, 4), walnutDark: M.plain('#2e231b', 0.6), honey: M.wood('#a8763f', 0.4, 5), honeyBack: M.plain('#8f6236', 0.7), top: M.wood('#241c17', 0.55, 6),
    /* metal and plastic */
    chrome: M.plain('#d4d6d8', 0.25, 0.9), silver: M.plain('#b9bdc0', 0.32, 0.8), silverBox: M.plain('#c9cbcc', 0.35, 0.6), orange: M.plain('#e0782a', 0.5),
    black: M.plain('#1b1b1d', 0.42), dark: M.plain('#1c1c1e', 0.55), blackPlastic: M.plain('#18181a', 0.38), plastic: M.plain('#e9e1c9', 0.45), white: M.plain('#f1f0ec', 0.55),
    liner: M.plain('#141416', 0.3), zip: M.plain('#14171c', 0.5), tagWhite: M.plain('#f1f1ee', 0.7), tagRed: M.plain('#c8252b', 0.6), paper: M.plain('#f3f2ec', 0.9), blueBox: M.plain('#2f5fb8', 0.45),
    towel: M.plain('#e8d9cc', 0.95), strap: M.plain('#3b5aa8', 0.7),
    /* what he worked with */
    laptop: M.plain('#2a2c30', 0.42, 0.25), laptopPad: M.plain('#303236', 0.32), blue: M.plain('#2c56c9', 0.35), mouseGrey: M.plain('#3d4045', 0.5), red: M.glow('#ff2a1a', 1.4),
    cable: M.plain('#121212', 0.5), jackGreen: M.plain('#3fa34d', 0.5), jackRed: M.plain('#c8302c', 0.5), charger: M.plain('#1a1a1a', 0.6),
    coffee: M.plain('#cdb08c', 0.28), lid: M.plain('#ece8e0', 0.2), kraft: M.plain('#b48a5c', 0.9), spoon: M.plain('#f4f4f2', 0.35), tissue: M.plain('#f3f2ee', 0.95),
    phone: M.plain('#1d1e21', 0.3, 0.4), tvFrame: M.plain('#a9adb0', 0.35, 0.6), tvGlass: M.plain('#0b0c0d', 0.12), bottle: M.plain('#d6e8ef', 0.12), cap: M.plain('#2f6fd6', 0.4),
  };
}

/** the dark where things stand: under each, along the walls' feet */
function shadows(b, m) {
  const f = (x0, z0, x1, z1, pad, row) => contact(b, m.shade, x0, z0, x1, z1, pad, ROW[row]);
  f(BED.x0 + 0.04, BED.z0 + 0.04, BED.x1 - 0.04, BED.z1 - 0.04, 0.13, 0);
  f(0, WR.z0 + 0.02, WR.x1 - 0.03, WR.z1 - 0.02, 0.09, 0);
  f(0, K.ret + 0.02, K.retX - 0.06, DK, 0.08, 1); f(0, DK - K.depth + 0.06, K.run - 0.02, DK, 0.08, 1);
  f(K.fridge.x0 + 0.02, DK - K.fridge.d + 0.02, K.fridge.x1 - 0.02, DK, 0.07, 0);
  f(SHELF.x0 + 0.01, SHELF.z0, SHELF.x1 - 0.01, SHELF.z1 - 0.01, 0.06, 1); f(CASE.x0 + 0.03, CASE.z0 + 0.03, CASE.x1 - 0.03, CASE.z1 - 0.03, 0.07, 1);
  f(W - 0.29, 0.21, W - 0.02, 0.53, 0.06, 1);
  f(DESK.x0 + 0.03, DESK.z0 + 0.03, DESK.x1 - 0.02, DESK.z1 - 0.03, 0.12, 2);
  f(TABLE.x0 + 0.06, TABLE.z0 + 0.2, TABLE.x1 - 0.04, TABLE.z1 - 0.2, 0.16, 2);
  f(BIN[0] - 0.1, BIN[1] - 0.1, BIN[0] + 0.1, BIN[1] + 0.1, 0.08, 0);
  for (const [x, z, r] of [[FOLD.x, FOLD.z, 0.18], [MONO.x, MONO.z, 0.2], [CHAIR.x, CHAIR.z, 0.17]]) f(x - r, z - r, x + r, z + r, 0.1, 2);
  /* along the walls' feet, faint */
  for (const [x0, z0, x1, z1] of [[0, P.COL.z1, 0, DK], [W, 0, W, DD], [P.COL.x1, 0, W, 0], [0, DK, CORR.x0, DK], [CORR.x0, DK, CORR.x0, DD], [CORR.x0, DD, W, DD]]) f(x0, z0, x1, z1, 0.1, 3);
}

/** builds them all; hands back what moves (the shirts on the rod) */
export function buildThings(b, scene, shared) {
  const m = mats();
  buildKitchen(b, m.prints); buildBed(b, m); buildFurniture(b, m); buildTech(b, m);
  const life = buildLife(b, m, scene, shared);
  shadows(b, m);
  return life;
}
