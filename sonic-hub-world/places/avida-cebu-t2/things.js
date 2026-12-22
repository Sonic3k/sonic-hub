/* What stood in the studio while he lived there (his pictures of 19/11/2020 to 3/3/2021), made of the shapes in
   shapes.js: the kitchenette (kitchen.js); the bed (bed.js) and the room's cloth (linen.js); the furniture (furniture.js);
   what he worked with and the television (tech.js); and what says somebody lives here (life.js). The materials of one build are made here, when the room is built; and the soft
   dark under each thing where it meets the floor, and along the walls' feet. */
import * as THREE from 'three';
import { M, canvasTex, rng } from '../../engine/tex.js';
import { Builder } from '../../engine/kit.js';
import * as P from './plan.js';
import { cloths, clothMats } from './cloths.js';
import { buildBed } from './bed.js';
import { buildFurniture } from './furniture.js';
import { buildTech, printsTex, screensTex, deckTex } from './tech.js';
import { plainLinen } from './linen.js';
import { buildLife } from './life.js';
import { buildKitchen, buildLeaf } from './kitchen.js';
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
  const std = ({ shine, ...o }) => { const c = new THREE.MeshStandardMaterial(o); if (shine !== undefined) c.userData.shine = shine; return c; };          // (shine: lit.js)
  const shade = new THREE.MeshBasicMaterial({ map: shadeTex(), color: '#1e140c', transparent: true, depthWrite: false, side: THREE.DoubleSide });
  shade.userData.noCast = true; shade.userData.noRecv = true; shade.userData.order = 1; shade.userData.noBake = true;
  const screens = new THREE.MeshBasicMaterial({ map: screensTex(), toneMapped: false }); screens.userData.noCast = true;
  /* the laptop's deck: dark grey, the keys lit blue from under */
  const deck = std({ map: deckTex(false), emissiveMap: deckTex(true), emissive: '#ffffff', emissiveIntensity: 0.9, roughness: 0.5 });
  const prints = printsTex();
  return {
    ...clothMats(cloths()), shade, screens, deck,
    prints: std({ map: prints, roughness: 0.55 }), prints2: std({ map: prints, roughness: 0.28 }), wicker: std({ map: wickerTex(), roughness: 0.85 }), wickerRim: M.plain('#4f3521', 0.8),
    /* wood */
    walnut: std({ map: walnutTex(), roughness: 0.42, shine: 0.75 }), honey: std({ map: honeyTex(), roughness: 0.5 }), honeyBack: M.plain('#6d4526', 0.7), top: std({ map: espressoTex(), shine: 1.6, roughness: 0.34 }),
    /* metal and plastic */
    chrome: M.plain('#cfcac0', 0.28, 0.9), silver: M.plain('#8d9192', 0.36, 0.5), greyMetal: M.plain('#9a9ea1', 0.35, 0.5), steelDull: M.plain('#85898b', 0.45, 0.6), silverBox: M.plain('#aeb0b2', 0.42, 0.3), orange: M.plain('#d9652a', 0.5),
    black: M.plain('#141416', 0.34), dark: M.plain('#17171a', 0.6), blackPlastic: M.plain('#17181a', 0.5), plastic: M.plain('#ddd2b6', 0.42), white: M.plain('#e9e8e3', 0.4),
    liner: std({ color: '#0f1011', roughness: 0.22, side: THREE.DoubleSide }), zip: M.plain('#101217', 0.45), navyPipe: M.plain('#141a28', 0.5), tagWhite: std({ color: '#eceae4', roughness: 0.7, side: THREE.DoubleSide }), tagRed: std({ color: '#a8222b', roughness: 0.6, side: THREE.DoubleSide }), beige: M.plain('#b79a78', 0.6), blueDull: M.plain('#1f4a72', 0.55),
    cream: std({ color: '#ddd1bd', roughness: 0.85 }), creamSeam: M.plain('#c9bba2', 0.8),
    packRib: M.plain('#5c5a5e', 0.9), strapBlue: M.plain('#2444c4', 0.6), webbing: M.plain('#45444c', 0.75),
    /* what he worked with */
    laptop: M.plain('#2c2e30', 0.42, 0.2), bezel: M.plain('#0a0a0b', 0.4), blue: std({ color: '#26479c', roughness: 0.42, side: THREE.DoubleSide }), mouseGrey: std({ color: '#3a4256', roughness: 0.5, side: THREE.DoubleSide }), red: M.glow('#ff2a1a', 1.4),
    cable: M.plain('#101011', 0.42), leadWhite: M.plain('#d9d8d3', 0.45), jackGreen: M.plain('#3fa34d', 0.5), jackRed: M.plain('#c8302c', 0.5), charger: M.plain('#1a1a1a', 0.6),
    coffee: M.plain('#b98f6c', 0.25), lid: std({ color: '#f0eee9', roughness: 0.12, transparent: true, opacity: 0.55 }), kraft: M.plain('#b48a5c', 0.9), spoon: M.plain('#f4f4f2', 0.35), tissue: std({ color: '#eeede8', roughness: 0.95, side: THREE.DoubleSide }),
    phone: M.plain('#1d1e21', 0.3, 0.4), tvFrame: M.plain('#a3a6a9', 0.4, 0.4), tvBack: M.plain('#101012', 0.5), tvGlass: std({ color: '#0a0b0c', roughness: 0.16 }),
    bottle: (() => { const c = std({ color: '#e6eef2', roughness: 0.06, transparent: true, opacity: 0.32, depthWrite: false }); c.userData.noCast = true; c.userData.order = 2; c.userData.noBake = true; return c; })(), cap: M.plain('#2b5fc4', 0.4),
    boxBlue: M.plain('#1f2f55', 0.5), joyBlue: M.plain('#1aa6c4', 0.42), joyRed: M.plain('#e8443c', 0.42), strapRed: M.plain('#e0301f', 0.5), paper: M.plain('#e8ebee', 0.85), paperBlue: M.plain('#7f9fc6', 0.85), foil: M.plain('#aab0b2', 0.3, 0.4),
  };
}

/** the wardrobe's dark wood: streaks straight up and down, brown-black and paler by turns, a hand wide, fine lines in
 *  them (IMG_4521, IMG_4523) · 1 m along the grain (U), 1 m across */
function walnutTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    const R = rng(14); g.fillStyle = '#4d3f35'; g.fillRect(0, 0, w, h);
    let y = 0; while (y < h) { const t = 10 + R() * 46, k = R(), c = k < 0.3 ? '98,82,68' : k < 0.62 ? '54,42,34' : '80,64,52', gr = g.createLinearGradient(0, y - 6, 0, y + t + 6); gr.addColorStop(0, `rgba(${c},0)`); gr.addColorStop(0.3, `rgba(${c},${(0.2 + R() * 0.3).toFixed(2)})`); gr.addColorStop(0.7, `rgba(${c},${(0.2 + R() * 0.3).toFixed(2)})`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.fillRect(0, y - 6, w, t + 12); y += t; }
    for (let i = 0; i < 1500; i++) { const yy = R() * h, x = R() * w, l = 120 + R() * 700; g.strokeStyle = `rgba(${R() < 0.55 ? '26,18,13' : '142,118,96'},${(0.05 + R() * 0.16).toFixed(3)})`; g.lineWidth = 0.6 + R() * 1.3; g.beginPath(); g.moveTo(x, yy); g.lineTo(x + l, yy + (R() - 0.5) * 2); g.stroke(); if (x + l > w) { g.beginPath(); g.moveTo(x - w, yy); g.lineTo(x + l - w, yy + (R() - 0.5) * 2); g.stroke(); } }
  }, { aniso: 16 });
}
/** the small shelf's orange-brown board (IMG_4537) · 1 m along the grain, 0.5 across */
function honeyTex() {
  return canvasTex(512, 512, (g, w, h) => {
    const R = rng(24); g.fillStyle = '#98602f'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 700; i++) { const y = R() * h, x = R() * w, l = 60 + R() * 360; g.strokeStyle = `rgba(${R() < 0.5 ? '92,52,22' : '206,150,92'},${(0.05 + R() * 0.13).toFixed(3)})`; g.lineWidth = 0.7 + R() * 2; for (const o of [0, -w]) { g.beginPath(); g.moveTo(x + o, y); g.quadraticCurveTo(x + o + l / 2, y + (R() - 0.5) * 9, x + o + l, y); g.stroke(); } }
  });
}
/** the oval table's near-black board, a faint open grain along it (IMG_4538, IMG_2815) · 1 m */
function espressoTex() {
  return canvasTex(1024, 512, (g, w, h) => {
    const R = rng(34); g.fillStyle = '#262020'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) { const y = R() * h, x = R() * w, l = 14 + R() * 120; g.strokeStyle = `rgba(${R() < 0.5 ? '10,8,8' : '92,80,74'},${(0.06 + R() * 0.2).toFixed(3)})`; g.lineWidth = 0.6 + R() * 1.2; g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + (R() - 0.5) * 3); g.stroke(); }
  }, { aniso: 16 });
}

/** the dark where things stand: under each, along the walls' feet */
function shadows(b, m) {
  const f = (x0, z0, x1, z1, pad, row) => contact(b, m.shade, x0, z0, x1, z1, pad, ROW[row]);
  f(BED.x0 + 0.04, BED.z0 + 0.04, BED.x1 - 0.04, BED.z1 - 0.04, 0.13, 0);
  f(0, WR.z0 + 0.02, WR.x1 - 0.03, WR.z1 - 0.02, 0.09, 0);
  f(0, K.ret + 0.02, K.retX - 0.04, DK, 0.06, 2); f(0, DK - K.depth + 0.04, K.run - 0.02, DK, 0.06, 2);
  f(K.fridge.x0 + 0.02, DK - K.fridge.d + 0.02, K.fridge.x1 - 0.02, DK, 0.07, 0);
  f(SHELF.x - 0.09, SHELF.z - 0.13, SHELF.x + 0.09, SHELF.z + 0.13, 0.07, 1); f(CASE.x0 + 0.03, CASE.z0 + 0.03, CASE.x1 - 0.03, CASE.z1 - 0.03, 0.07, 1);
  f(P.STAND.x0 + 0.02, P.STAND.z0 + 0.02, W, P.STAND.z1 - 0.02, 0.06, 1);
  f(DESK.x0 + 0.03, DESK.z0 + 0.03, DESK.x1 - 0.02, DESK.z1 - 0.03, 0.12, 2);
  f(TABLE.x0 + 0.06, TABLE.z0 + 0.2, TABLE.x1 - 0.04, TABLE.z1 - 0.2, 0.16, 2);
  f(BIN[0] - 0.08, BIN[1] - 0.08, BIN[0] + 0.08, BIN[1] + 0.08, 0.07, 0);
  for (const [x, z, r] of [[FOLD.x, FOLD.z, 0.18], [MONO.x, MONO.z, 0.2], [CHAIR.x, CHAIR.z, 0.17]]) f(x - r, z - r, x + r, z + r, 0.1, 2);
  /* along the walls' feet, faint */
  for (const [x0, z0, x1, z1] of [[0, P.COL.z1, 0, DK], [W, 0, W, DD], [P.COL.x1, 0, W, 0], [0, DK, CORR.x0, DK], [CORR.x0, DK, CORR.x0, DD], [CORR.x0, DD, W, DD]]) f(x0, z0, x1, z1, 0.1, 3);
}

/** builds them all; hands back what moves (the shirts on the rod), the materials, and the stand-ins for the cloth that is still to
 *  come (linen.js) */
export function buildThings(b, scene, shared) {
  const m = mats();
  buildKitchen(b, m.prints); buildBed(b, m); buildFurniture(b, m); buildTech(b, m);
  const plain = new THREE.Group(); plain.name = 'linen stand-ins'; { const s = new Builder(shared); plainLinen(s, m); s.build(plain); } scene.add(plain);
  const life = buildLife(b, m, scene, shared);
  shadows(b, m);
  const leaf = buildLeaf(scene, shared);
  return { ...life, setHour(id) { life.setHour(id); leaf.setHour(id); }, m, plain };
}
