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
import { buildFurniture, WOOD } from './furniture.js';
import { buildTech, printsTex, screensTex, deckTex } from './tech.js';
import { plainLinen } from './linen.js';
import { buildLife } from './life.js';
import { momentMats } from './moments.js';
import { buildKitchen, buildLeaf } from './kitchen.js';
import { contact, named, normalTex } from './shapes.js';

const { W, DK, DD, BED, SHELF, CASE, WARDROBE: WR, DESK, TABLE, KITCHEN: K, CORR } = P;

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

/** the wicker of the basket under the desk: close rows of split reed twisted in pairs, each stitch on the slant, half a stitch on from the row above · 12 cm */
function wickerTex() {
  return canvasTex(384, 384, (g, w, h) => {
    g.fillStyle = '#33241a'; g.fillRect(0, 0, w, h); const R = rng(6), rows = 24, dy = h / rows, n = 14, dx = w / n;
    for (let r = 0; r < rows; r++) { const tone = 0.86 + 0.24 * R(); for (let k = 0; k < n; k++) {
      const x = (k + (r % 2 ? 0.5 : 0)) * dx, y = (r + 0.5) * dy, l = tone * (0.82 + 0.36 * R()), c = (q, a = 1) => `rgba(${Math.min(255, q[0] * l) | 0},${Math.min(255, q[1] * l) | 0},${Math.min(255, q[2] * l) | 0},${a})`;
      for (const o of [0, -w]) { g.save(); g.translate(x + o + dx * 0.5, y); g.rotate(-0.3); const q = g.createLinearGradient(0, -dy * 0.46, 0, dy * 0.5); q.addColorStop(0, c([124, 92, 68])); q.addColorStop(0.38, c([186, 148, 117])); q.addColorStop(1, c([84, 60, 44])); g.fillStyle = q; g.beginPath(); g.ellipse(0, 0, dx * 0.54, dy * 0.45, 0, 0, 7); g.fill(); g.restore(); }
    } }
  });
}

function mats(now) {
  const std = ({ shine, low, ...o }) => { const c = new THREE.MeshStandardMaterial(o); if (shine !== undefined) c.userData.shine = shine; if (low) c.userData.low = low; return c; };          // (shine, low: lit.js)
  const byDay = (c, ...k) => { c.userData.day = k; return c; };          // (how much lighter by day than under the lamps: cloths.js, lit.js)
  const shade = new THREE.MeshBasicMaterial({ map: shadeTex(), color: '#1e140c', transparent: true, depthWrite: false, side: THREE.DoubleSide });
  shade.userData.noCast = true; shade.userData.noRecv = true; shade.userData.order = 1; shade.userData.noBake = true;
  const screens = new THREE.MeshBasicMaterial({ map: screensTex(now), toneMapped: false }); screens.userData.noCast = true;
  /* the laptop's deck: dark grey, the keys lit blue from under */
  const deck = std({ map: deckTex(false), emissiveMap: deckTex(true), emissive: '#ffffff', emissiveIntensity: 0.62, roughness: 0.5 });
  const prints = printsTex(), wood = walnutTex(), grain = poresTex(), grain2 = grain.clone(), n = s => new THREE.Vector2(s, s); grain.repeat.set(2, 2); grain.rotation = Math.PI / 2; grain2.repeat.set((WOOD.front + WOOD.side) * 4, WOOD.h * 2);          // (his wardrobe's own wood comes after the page: place.js)
  const cloth = clothMats(cloths(now.bed === 'pale')); if (!now.lamp) { cloth.brick.normalScale.setScalar(0.62); cloth.brick.color.setScalar(0.85); cloth.sheet.color.setScalar(1.12); }          // (one lamp, low and from the side, draws the quilting deeper than two: IMG_4522, IMG_4526)
  const film = ({ shine, ...o }) => { const c = cloth.film.clone(); c.name = ''; c.setValues(o); c.userData.clear = true; if (shine) c.userData.shine = shine; return c; };
  /* woven stuff mirrors next to nothing, however bright the window: his suitcase is deep blue, its ribbon crimson, right beside it (IMG_4537) */
  const woven = o => {
    for (const k of ['navy', 'navyPipe', 'caseBlack', 'zip', 'tagRed', 'pack', 'packB', 'nylonBlack', 'knit', 'bagBand']) if (o[k]) o[k].userData.shine = o[k].userData.night = 0.12;
    if (!now.lamp) for (const [k, c] of [['navy', '#303a48'], ['navyPipe', '#28313d'], ['zip', '#272f3a'], ['caseBlack', '#13161a'], ['tagRed', '#7c2838']]) o[k].color.set(c);          // (under the one cold light the telephone left next to no blue in it: IMG_4522, IMG_4526)
    return o;
  };
  return named(woven({
    ...cloth, shade, screens, deck, ...momentMats(std, film, cloth.knit),
    prints: std({ map: prints, roughness: 0.55 }), prints2: std({ map: prints, roughness: 0.28 }), padCloth: std({ map: prints, roughness: 0.75, shine: 0.6 }), wicker: std({ map: wickerTex(), roughness: 0.8 }), wickerRim: M.plain('#4a382c', 0.72),
    /* wood */
    walnut: std({ map: wood, normalMap: grain, normalScale: n(0.22), roughness: 0.5, shine: 2.3 }), wardrobe: (() => { const c = std({ map: wood, normalMap: grain2, normalScale: n(0.22), roughness: 0.5, shine: 2.3 }); c.userData.night = 0.6; if (!now.lamp) c.color.setRGB(1.07, 1.12, 1.5); return c; })(), shadeEdge: M.plain('#0c0a08', 0.9), honey: std({ map: honeyTex(), roughness: 0.62, shine: 0.3 }), honeyBack: std({ color: '#8c6541', roughness: 0.8, shine: 0.2 }), top: (() => { const c = std({ map: espressoTex(), roughnessMap: poredTex(), roughness: 1, shine: 1.3 }); c.userData.low = 0.4; return c; })(),
    /* metal and plastic */
    chrome: M.plain('#cfcac0', 0.28, 0.9), silver: M.plain('#a4a9ad', 0.36, 0.5), greyMetal: M.plain('#9a9ea1', 0.35, 0.5), steelDull: M.plain('#85898b', 0.45, 0.6), frame: M.plain('#7a838a', 0.34, 0.35), lidGrey: M.plain('#c2c4c6', 0.42, 0.75), silverBox: M.plain('#c4c6c9', 0.45, 0.12), orange: M.plain('#d9652a', 0.5),
    black: M.plain('#27272a', 0.34), dark: M.plain('#303034', 0.6), blackPlastic: M.plain('#26292c', 0.46), enamel: std({ color: '#1b1b1e', roughness: 0.2, shine: 1.5 }), plastic: byDay(std({ color: '#a3967b', roughness: 0.42 }), 1.61, 1.67, 1.92), bin: byDay(std({ color: '#3b3b3e', roughness: 0.42 }), 0.47, 0.47, 0.49), white: M.plain('#e9e8e3', 0.4), desk: M.plain('#d8d8d5', 0.4),
    linerDeep: std({ color: '#151517', roughness: 0.3, side: THREE.DoubleSide }), liner: std({ color: '#343230', roughness: 0.22, side: THREE.DoubleSide, normalMap: cloth.film.normalMap, normalScale: new THREE.Vector2(0.55, 0.55) }), zip: std({ color: '#222b3b', roughness: 0.75 }), navyPipe: std({ color: '#1b2740', roughness: 0.6 }), tagWhite: std({ color: '#d6d8d8', roughness: 0.7, side: THREE.DoubleSide }), tagRed: std({ color: '#8d1834', roughness: 0.6, side: THREE.DoubleSide }), beige: M.plain('#c4a988', 0.6), beigeDark: M.plain('#8f7355', 0.7), ringGrey: M.plain('#a9a9ab', 0.45, 0.2), brass: M.plain('#c9b06a', 0.4, 0.5), caseBlack: std({ color: '#182133', roughness: 0.8 }), blackBoard: std({ color: '#232427', roughness: 0.8, shine: 0.35 }), pages: M.plain('#e4e2da', 0.8), bookBlue: M.plain('#27466e', 0.45), bookCover: M.plain('#2b2a33', 0.35), blueDull: M.plain('#24429a', 0.55),
    cream: std({ color: '#ddd1bd', roughness: 0.85 }),
    packRib: M.plain('#6d6668', 0.9), packDark: M.plain('#5a5557', 0.85), packMesh: M.plain('#b4b8c0', 0.85), packLabel: M.plain('#6f7b92', 0.7), packSlate: M.plain('#4a5b62', 0.85), slot: M.plain('#6d6555', 0.9), tagOrange: std({ color: '#d98a3e', roughness: 0.6, side: THREE.DoubleSide }), strapBlue: M.plain('#2f57c9', 0.6), greenPack: M.plain('#93a06a', 0.5), webbing: M.plain('#5b5a63', 0.75), strapBlack: M.plain('#1f2125', 0.8),
    /* what he worked with */
    laptop: M.plain('#2c2e30', 0.42, 0.2), bezel: M.plain('#141416', 0.4), blue: std({ color: '#2a4390', roughness: 0.34, side: THREE.DoubleSide }), mouseGrey: std({ color: '#2f3b52', roughness: 0.55, side: THREE.DoubleSide }), red: M.glow('#ff2a1a', 1.4),
    cable: M.plain('#232325', 0.42), leadGrey: M.plain('#8b8c90', 0.6), leadWhite: M.plain('#d9d8d3', 0.45), jackGreen: M.plain('#3fa34d', 0.5), jackRed: M.plain('#c8302c', 0.5), charger: M.plain('#3a3a3a', 0.6),
    coffee: M.plain('#b98f6c', 0.25), lid: std({ color: '#f0eee9', roughness: 0.12, transparent: true, opacity: 0.55 }), kraft: M.plain('#b48a5c', 0.9), spoon: M.plain('#f4f4f2', 0.35), tissue: std({ color: '#eeede8', roughness: 0.95, side: THREE.DoubleSide }),
    shell: M.plain('#1f2022', 0.5), deckGrey: std({ color: '#53575d', roughness: 0.47, shine: 0.72, low: 0.35 }), well: M.plain('#33363a', 0.6), key: M.plain('#1f2022', 0.4), pad: std({ color: '#4d5157', roughness: 0.42, shine: 0.62, low: 0.35 }), pointRed: M.plain('#b3202a', 0.6), sticker: M.plain('#4d5a6c', 0.3), hinge: M.plain('#8c8f92', 0.32, 0.6), diskGrey: M.plain('#2c2f35', 0.5), diskEye: M.plain('#c4342c', 0.5), jackPale: M.plain('#8fa183', 0.5), jackOlive: M.plain('#8d8b68', 0.5), teaGreen: std({ color: '#5fae3c', roughness: 0.16 }),
    phone: M.plain('#1d1e21', 0.3, 0.4), tvFrame: M.plain('#a3a6a9', 0.4, 0.4), tvBack: M.plain('#2b2b2f', 0.5), tvGlass: (() => { const c = std({ color: '#0a0b0c', roughness: 0.06 }); c.userData.glass = true; return c; })(),
    bottle: (() => { const c = std({ color: '#eef3f6', roughness: 0.06, transparent: true, opacity: 0.54, depthWrite: false }); c.userData.clear = true; c.userData.noCast = true; c.userData.order = 2; c.userData.noBake = true; return c; })(), cap: M.plain('#2b5fc4', 0.4),
    boxBlue: M.plain('#1f2f55', 0.85), joyBlue: M.plain('#1aa6c4', 0.42), joyRed: M.plain('#e8443c', 0.42), strapRed: M.plain('#b3262a', 0.5), cordRed: M.plain('#8b1a2c', 0.55), bandRed: std({ color: '#f0432a', roughness: 0.9, shine: 0.1 }), leaflet: M.plain('#b9827a', 0.6), paper: M.plain('#e8ebee', 0.85), paperBlue: M.plain('#7f9fc6', 0.85), foil: M.plain('#aab0b2', 0.3, 0.4),
  }));
}

/** the wardrobe's dark wood: streaks straight up and down, brown-black and paler by turns, a hand wide, fine lines in
 *  them (IMG_4521, IMG_4523) · 1 m along the grain (U), 1 m across */
function walnutTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    const R = rng(14); g.fillStyle = '#493b2b'; g.fillRect(0, 0, w, h);
    let y = 0; while (y < h) { const t = 10 + R() * 46, k = R(), c = k < 0.3 ? '98,80,58' : k < 0.62 ? '50,40,32' : '78,63,46', gr = g.createLinearGradient(0, y - 6, 0, y + t + 6); gr.addColorStop(0, `rgba(${c},0)`); gr.addColorStop(0.3, `rgba(${c},${(0.2 + R() * 0.3).toFixed(2)})`); gr.addColorStop(0.7, `rgba(${c},${(0.2 + R() * 0.3).toFixed(2)})`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.fillRect(0, y - 6, w, t + 12); y += t; }
    for (let i = 0; i < 1500; i++) { const yy = R() * h, x = R() * w, l = 120 + R() * 700; g.strokeStyle = `rgba(${R() < 0.55 ? '26,19,13' : '142,118,86'},${(0.05 + R() * 0.13).toFixed(3)})`; g.lineWidth = 0.6 + R() * 1.3; g.beginPath(); g.moveTo(x, yy); g.lineTo(x + l, yy + (R() - 0.5) * 2); g.stroke(); if (x + l > w) { g.beginPath(); g.moveTo(x - w, yy); g.lineTo(x + l - w, yy + (R() - 0.5) * 2); g.stroke(); } }
  }, { aniso: 16 });
}
/** the pores of the wood's print, pressed into it: fine lines along the grain (V), what its sheen breaks on · 0.25 m across, 0.5 along */
const poresTex = () => normalTex(256, (g, w, h) => { const R = rng(19); for (let i = 0; i < 900; i++) { const x = R() * w, y = R() * h, l = 12 + R() * R() * 120; g.fillStyle = `rgba(${R() < 0.72 ? '0,0,0' : '255,255,255'},${(0.08 + R() * 0.2).toFixed(2)})`; for (const o of [0, -h]) g.fillRect(x, y + o, 0.8 + R() * 0.9, l); } }, 1.2, { blur: 0.6 });
/** the small shelf's brown board (its brown beside the wall's cream: IMG_4538, IMG_4539) · 1 m along the grain, 0.5 across */
function honeyTex() {
  return canvasTex(512, 512, (g, w, h) => {
    const R = rng(24); g.fillStyle = '#8f6844'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 700; i++) { const y = R() * h, x = R() * w, l = 60 + R() * 360; g.strokeStyle = `rgba(${R() < 0.5 ? '92,60,34' : '168,130,94'},${(0.05 + R() * 0.13).toFixed(3)})`; g.lineWidth = 0.7 + R() * 2; for (const o of [0, -w]) { g.beginPath(); g.moveTo(x + o, y); g.quadraticCurveTo(x + o + l / 2, y + (R() - 0.5) * 9, x + o + l, y); g.stroke(); } }
  });
}
/** the oval table's near-black board, a faint grain along it (IMG_4538, IMG_2815) · 1 m */
function espressoTex() {
  return canvasTex(1024, 512, (g, w, h) => {
    const R = rng(34); g.fillStyle = '#1f1e20'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 2600; i++) { const y = R() * h, x = R() * w, l = 14 + R() * 120; g.strokeStyle = `rgba(${R() < 0.5 ? '9,8,9' : '84,82,86'},${(0.02 + R() * 0.07).toFixed(3)})`; g.lineWidth = 0.6 + R() * 1.2; g.beginPath(); g.moveTo(x, y); g.lineTo(x + l, y + (R() - 0.5) * 3); g.stroke(); }
  }, { aniso: 16 });
}
/** the short pores pressed into that table's board, dull in its sheen: dark specks where the window lies in it, pale ones beside that (IMG_4539) · 0.25 m */
const poredTex = () => { const t = canvasTex(512, 512, (g, w, h) => { g.fillStyle = '#6b6b6b'; g.fillRect(0, 0, w, h); const R = rng(27); for (let i = 0; i < 1000; i++) { const big = i < 400, x = R() * w, y = R() * h, l = big ? 18 + R() * 46 : 10 + R() * 26, a = big ? 0.1 + R() * 0.16 : 0.06 + R() * 0.1; for (const o of [0, -w]) { const q = g.createLinearGradient(x + o, 0, x + o + l, 0); q.addColorStop(0, 'rgba(255,255,255,0)'); q.addColorStop(0.3, `rgba(255,255,255,${a.toFixed(2)})`); q.addColorStop(0.7, `rgba(255,255,255,${a.toFixed(2)})`); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(x + o, y, l, big ? 1.8 : 1.2); } } }, { linear: true, aniso: 16 }); t.repeat.set(4, 4); return t; };

/** the dark where things stand: under each, along the walls' feet */
function shadows(b, m, now) {
  const f = (x0, z0, x1, z1, pad, row) => contact(b, m.shade, x0, z0, x1, z1, pad, ROW[row]);
  f(BED.x0 + 0.04, BED.z0 + 0.04, BED.x1 - 0.04, BED.z1 - 0.04, 0.13, 0);
  f(0, WR.z0 + 0.02, WR.x1 - 0.03, WR.z1 - 0.02, 0.09, 0);
  f(0, K.ret + 0.02, K.retX - 0.04, DK, 0.06, 2); f(0, DK - K.depth + 0.04, K.run - 0.02, DK, 0.06, 2);
  f(K.fridge.x0 + 0.02, DK - K.fridge.d + 0.02, K.fridge.x1 - 0.02, DK, 0.07, 0);
  f(SHELF.x - 0.09, SHELF.z - 0.13, SHELF.x + 0.09, SHELF.z + 0.13, 0.07, 1);
  { const { x, z, h } = now.case, a = h * Math.PI / 180, u = (CASE.x1 - CASE.x0) / 2 - 0.03, v = (CASE.z1 - CASE.z0) / 2 - 0.03, w = Math.abs(Math.cos(a)) * u + Math.abs(Math.sin(a)) * v, d = Math.abs(Math.sin(a)) * u + Math.abs(Math.cos(a)) * v; f(x - w, z - d, x + w, z + d, 0.07, 1); }
  f(P.STAND.x0 + 0.02, P.STAND.z0 + 0.02, W, P.STAND.z1 - 0.02, 0.06, 1);
  f(DESK.x0 + 0.03, DESK.z0 + 0.03, DESK.x1 - 0.02, DESK.z1 - 0.03, 0.12, 2);
  f(TABLE.x0 + 0.06, TABLE.z0 + 0.2 + now.tableOff[1], TABLE.x1 - 0.04, TABLE.z1 - 0.2 + now.tableOff[1], 0.16, 2);
  { const [x, z] = now.bin; f(x - 0.08, z - 0.08, x + 0.08, z + 0.08, 0.07, 0); }
  for (const [{ x, z }, r] of [[now.fold, 0.18], [now.mono, 0.2], [now.chair, 0.17]]) f(x - r, z - r, x + r, z + r, 0.1, 2);
  /* along the walls' feet, faint */
  for (const [x0, z0, x1, z1] of [[0, P.COL.z1, 0, DK], [W, 0, W, DD], [P.COL.x1, 0, W, 0], [0, DK, CORR.x0, DK], [CORR.x0, DK, CORR.x0, DD], [CORR.x0, DD, W, DD]]) f(x0, z0, x1, z1, 0.1, 3);
}

/** builds them all as they stood in a phase (now: phases.js); hands back what moves (the shirts on the rod), what a touch on the table changes, the materials, and the stand-ins for the cloth that is still to
 *  come (linen.js) */
export function buildThings(b, scene, shared, now) {
  const m = mats(now);
  buildKitchen(b, m.prints, now); buildLeaf(b, now.leaf); buildBed(b, m, now); buildFurniture(b, m, scene, now); const tech = buildTech(b, m, scene, now);
  const plain = new THREE.Group(); plain.name = 'linen stand-ins'; { const s = new Builder(shared); plainLinen(s, m); s.build(plain); } scene.add(plain);
  const life = buildLife(b, m, scene, shared, now);
  shadows(b, m, now);
  return { ...life, setHour(id) { if (life.setHour) life.setHour(id); tech.setHour(id); }, turn: tech.turn, m, plain };
}
