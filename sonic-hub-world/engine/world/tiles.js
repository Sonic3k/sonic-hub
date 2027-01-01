/* The ground a world stands on, 500 m at a time. Only the squares round the eye are held: each is fetched, built off
   the frame's time (engine/world/tilework.js in a Worker), put in a mesh or two per material, and dropped again when
   the eye has gone 1.5 km on. What a square holds is worked out beforehand (a place's data/world.py). */
import * as THREE from 'three';
import { setupFleet, NEAR as CARS_NEAR, WHOLE as CARS_WHOLE } from './fleet.js';
import { CAR_SHAPES, CAR_COLOURS, carKindAt, carBody, carDot, carMaterial } from './cars.js';
export { CAR_COLOURS };
export { carShape } from './plaincar.js';           // (Cebu's far cars)
import { plantMaterial, plantTime, treeUnit, treeFarUnit, palmHead, TREE_KINDS, TREE_BLOB, TREE_FAR, PALM_KINDS } from '../plants.js';
import { makeBuilder } from './tilework.js';
import { makeSolids } from './solids.js';
import { worn } from './asphalt.js';
import { WET, streaks, wetten, pave, paving } from './wet.js';
import { lampMap, lamplit, lampsOn } from './lamplight.js';
import { drawSign, steel, faceOf, GREEN, WHITE, BLACK } from './gantry.js';

const T = 500;
// the signals' timing is a module of its own (signals.js: no three.js), so that the car's driving (drive.js) runs off the
// page as well — the bake measures each route's motion with it (tools/route-feel.mjs)
export { CYCLE, signalState, untilRed, untilGreen, setYellows } from './signals.js';
import { signalState } from './signals.js';

/* ── the façade sheet: 11 kinds of building × (ground floor, a floor above), four bays across; and the same lit at night (tilework.js ROWOF: which a kind wears) ── */
function facadeSheet(lit) {
  const W = 1024, RH = 128, c = document.createElement('canvas'); c.width = W; c.height = RH * 26;   // (round 9, sides: 26 rows — 22–25 the detailed home and block)
  const g = c.getContext('2d'), BW = W / 4;
  let seed = lit ? 911 : 407; const R = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
  const glassDay = (x, y, w, h, a = '#31465a', b = '#5d7f96') => { const gr = g.createLinearGradient(0, y, 0, y + h); gr.addColorStop(0, b); gr.addColorStop(1, a); g.fillStyle = gr; g.fillRect(x, y, w, h); };
  const win = (x, y, w, h, o = {}) => {                                             // a window: by day dark glass in a frame, by night a lit or a dark pane
    if (lit) { const on = R() < (o.on ?? 0.4); g.fillStyle = on ? (o.cool ? '#dfe9f2' : ['#ffd9a0', '#ffe7bf', '#f6c98a'][(R() * 3) | 0]) : '#05070a'; g.globalAlpha = on ? 0.55 + R() * 0.45 : 1; g.fillRect(x, y, w, h); g.globalAlpha = 1; return; }
    g.fillStyle = o.frame || '#e9e6de'; g.fillRect(x - 3, y - 3, w + 6, h + 6); glassDay(x, y, w, h, o.a, o.b);
    if (o.bars) { g.fillStyle = o.frame || '#e9e6de'; g.fillRect(x + w / 2 - 1, y, 2, h); }
  };
  const row = (r, base, draw) => {                                                  // one row: its wall, then each bay's own drawing
    const y = r * RH; g.fillStyle = lit ? '#000' : base; g.fillRect(0, y, W, RH);
    if (!lit) for (let k = 0; k < 900; k++) { g.fillStyle = `rgba(${R() < 0.5 ? 0 : 255},${R() < 0.5 ? 0 : 255},${R() < 0.5 ? 0 : 255},0.018)`; g.fillRect(R() * W, y + R() * RH, 2 + R() * 5, 1 + R() * 3); }
    for (let b = 0; b < 4; b++) { g.save(); g.beginPath(); g.rect(b * BW, y, BW, RH); g.clip(); g.translate(b * BW, y); draw(b); g.restore(); }
  };
  const line = (x, y, w, h, col) => { if (!lit) { g.fillStyle = col; g.fillRect(x, y, w, h); } };
  // 0 house: stucco; a door, windows, a garage door below · a window or two above
  row(0, '#f1eee6', b => { if (b === 1) { line(96, 34, 60, 94, '#7a5a44'); line(100, 38, 52, 86, '#8c6a50'); } else if (b === 3) { line(30, 40, 196, 88, '#dcd8cf'); for (let k = 1; k < 4; k++) line(30, 40 + k * 22, 196, 2, '#bdb8ad'); } else win(70, 36, 116, 58, { bars: true, on: 0.55 }); line(0, 120, BW, 8, '#cfcabf'); });
  row(1, '#f1eee6', b => { if (b % 2 === 0) win(78, 34, 100, 60, { bars: true, on: 0.4 }); });
  // 1 apartments: a window and a rail to every bay
  row(2, '#eeebe3', b => { if (b === 2) { line(98, 30, 60, 98, '#6f5a48'); } else win(60, 30, 136, 66, { bars: true, on: 0.5 }); line(0, 118, BW, 10, '#c9c4b8'); });
  row(3, '#eeebe3', b => { win(52, 26, 152, 70, { bars: true, on: 0.45 }); line(40, 104, 176, 4, '#8f8a80'); for (let k = 0; k < 9; k++) line(44 + k * 21, 104, 2, 22, '#a39e94'); line(0, 0, BW, 5, '#d8d3c8'); });
  // 2 glass tower: glass from slab to slab, a dark band at each floor, thin mullions
  const curtain = (b, ground) => {
    if (lit) { g.fillStyle = '#020305'; g.fillRect(0, 0, BW, RH); for (let k = 0; k < 2; k++) if (R() < (ground ? 0.8 : 0.3)) { g.fillStyle = '#cfe0ee'; g.globalAlpha = 0.12 + R() * 0.3; g.fillRect(k * BW / 2 + 3, ground ? 44 : 30, BW / 2 - 6, 70); g.globalAlpha = 1; } return; }
    const gr = g.createLinearGradient(0, 0, 0, RH); gr.addColorStop(0, '#7fa6bd'); gr.addColorStop(0.55, '#5f879f'); gr.addColorStop(1, '#4b7089'); g.fillStyle = gr; g.fillRect(0, 0, BW, RH);
    g.fillStyle = 'rgba(255,255,255,0.10)'; g.fillRect(0, 6, BW, 26);
    g.fillStyle = '#2f4656'; g.fillRect(0, ground ? 116 : 104, BW, ground ? 12 : 24);
    g.fillStyle = '#c3ccd2'; for (let k = 0; k <= 2; k++) g.fillRect(k * BW / 2 - 2, 0, 4, RH);
    if (ground) { g.fillStyle = '#263a48'; g.fillRect(4, 40, BW - 8, 76); g.fillStyle = '#c3ccd2'; g.fillRect(0, 36, BW, 4); }
  };
  row(4, '#5f879f', b => curtain(b, true)); row(5, '#5f879f', b => curtain(b, false));
  // 3 office: bands of dark glass between pale spandrels
  row(6, '#efece5', b => { if (lit) { g.fillStyle = R() < 0.5 ? '#d9e4ec' : '#06080b'; g.globalAlpha = 0.7; g.fillRect(8, 30, BW - 16, 84); g.globalAlpha = 1; return; } glassDay(8, 30, BW - 16, 84, '#22323e', '#48606f'); line(BW / 2 - 2, 30, 4, 84, '#d6d2c8'); line(0, 0, 10, RH, '#e2ded5'); line(0, 114, BW, 14, '#c9c5bb'); });
  row(7, '#efece5', b => { if (lit) { for (let k = 0; k < 2; k++) { g.fillStyle = R() < 0.3 ? '#dbe6ee' : '#04060a'; g.globalAlpha = 0.75; g.fillRect(k * BW / 2 + 2, 30, BW / 2 - 4, 60); g.globalAlpha = 1; } return; } glassDay(0, 30, BW, 60, '#24343f', '#4c6473'); for (let k = 0; k < 4; k++) line(k * BW / 4 - 1, 30, 3, 60, '#c8c4ba'); line(0, 26, BW, 4, '#d9d5cb'); line(0, 90, BW, 4, '#d9d5cb'); });
  // 4 industrial: concrete panels, a joint at each bay; a roll-up door, a man's door · high small windows
  row(8, '#f0ede6', b => { line(0, 0, 3, RH, '#cdc9bf'); line(0, 96, BW, 32, '#dedad0'); if (b === 3) { line(40, 28, 176, 100, '#c9cdd0'); for (let k = 1; k < 7; k++) line(40, 28 + k * 14, 176, 2, '#a9adb0'); if (lit) return; } else if (b === 1) { line(96, 52, 60, 76, '#3d4850'); line(100, 56, 52, 72, '#59646c'); } else win(34, 40, 188, 46, { on: 0.35, cool: true, frame: '#d2cec4', bars: true }); line(0, 122, BW, 6, '#c6c2b7'); });
  row(9, '#f0ede6', b => { line(0, 0, 3, RH, '#cdc9bf'); line(0, 12, BW, 3, '#d6d2c8'); if (b !== 3) win(b === 1 ? 0 : 30, 34, b === 1 ? BW : 196, 40, { on: 0.3, cool: true, frame: '#d2cec4' }); else line(0, 70, BW, 2, '#d6d2c8'); });
  // 5 retail: shop glass under a band · a plain parapet. (round 9, sides) The band is ONE plain colour, the same in every bay (frontage.py rule C: no
  // brand's colours) — it was red, blue, green and gold bay by bay, which along a shop's front read as a brand's stripes
  const SHOP_BAND = '#3d4f5c';                                                      // (frontage.py BOARDS: a dark slate)
  row(10, '#efe9dc', b => { if (lit) { g.fillStyle = '#ffe9c4'; g.globalAlpha = 0.5 + R() * 0.4; g.fillRect(10, 44, BW - 20, 76); g.globalAlpha = 1; return; } line(0, 0, BW, 30, SHOP_BAND); glassDay(10, 44, BW - 20, 76, '#2a3944', '#587383'); line(BW / 2 - 2, 44, 4, 76, '#e4dfd4'); line(0, 120, BW, 8, '#bfb9ab'); });
  row(11, '#efe9dc', b => { line(0, 0, BW, 10, '#d6cfbf'); line(0, 112, BW, 4, '#d6cfbf'); });
  // 6 parking structure: open decks, dark inside, between concrete beams; a column at each bay
  const deck = ground => { if (lit) { g.fillStyle = '#9fb0a8'; g.globalAlpha = 0.35; g.fillRect(0, 12, BW, ground ? 116 : 62); g.globalAlpha = 1; return; } g.fillStyle = '#1b1d20'; g.fillRect(0, 12, BW, ground ? 116 : 62); const gr = g.createLinearGradient(0, 12, 0, 74); gr.addColorStop(0, 'rgba(0,0,0,0.5)'); gr.addColorStop(1, 'rgba(60,62,64,0.35)'); g.fillStyle = gr; g.fillRect(0, 12, BW, ground ? 116 : 62); g.fillStyle = '#dedbd3'; g.fillRect(0, 0, 14, RH); g.fillStyle = '#c9c6be'; g.fillRect(0, 0, BW, 12); };
  row(12, '#e9e6de', () => deck(true)); row(13, '#e9e6de', () => deck(false));
  // 7 hotel: two framed windows to a bay · glass at the door
  row(14, '#f0ebe0', b => { if (b === 1 || b === 2) { if (lit) { g.fillStyle = '#ffe2b0'; g.globalAlpha = 0.8; g.fillRect(8, 30, BW - 16, 92); g.globalAlpha = 1; } else glassDay(8, 30, BW - 16, 92, '#2b3a45', '#5a7483'); } else win(60, 40, 130, 56, { on: 0.6 }); line(0, 122, BW, 6, '#cbc5b8'); line(0, 0, BW, 14, '#d9d3c6'); });
  row(15, '#f0ebe0', b => { win(26, 34, 84, 64, { on: 0.42 }); win(146, 34, 84, 64, { on: 0.42 }); line(0, 112, BW, 3, '#d9d3c6'); });
  // 8 industrial shed (round 7): pale ribbed metal, blank; a roll-up door, a man's door · ribs only
  const ribs = () => { if (lit) return; for (let x = 0; x < BW; x += 16) { g.fillStyle = 'rgba(0,0,0,0.07)'; g.fillRect(x, 0, 5, RH); g.fillStyle = 'rgba(255,255,255,0.10)'; g.fillRect(x + 6, 0, 3, RH); } };
  row(16, '#eceae4', b => { ribs(); if (b === 1) { line(30, 22, 196, 106, '#c7cacb'); for (let k = 1; k < 9; k++) line(30, 22 + k * 12, 196, 2, '#a7aaab'); } else if (b === 3) { line(100, 52, 52, 76, '#5d6870'); } line(0, 124, BW, 4, '#bdbab2'); });
  row(17, '#eceae4', () => { ribs(); line(0, 0, BW, 3, '#d4d2cb'); });
  // 9 big store (round 7): a tall blank wall, a base and reveals
  row(18, '#efe9dc', b => { line(0, 112, BW, 16, '#d6cebd'); line(0, 20, BW, 3, '#ddd5c4'); if (b === 2 && !lit) line(118, 58, 20, 54, '#cfc7b6'); });
  row(19, '#efe9dc', () => { line(0, 60, BW, 3, '#ddd5c4'); });
  // 10 plain (round 7): a wall, a window to a bay, a door
  row(20, '#efebe3', b => { if (b === 1) { line(98, 34, 60, 94, '#7c6a5a'); } else win(70, 38, 116, 54, { on: 0.4 }); line(0, 122, BW, 6, '#d3cec3'); });
  row(21, '#efebe3', b => { if (b !== 3) win(70, 34, 116, 54, { on: 0.35 }); });
  // (round 9, sides) 11 a home and 12 a block of flats as fronts near a route are drawn (tilework.js: detail): a storey of 2.9 m is a row's
  // height, so a window is 1.2 m of glass on a sill 0.95 m over its floor (rows' pixels: 128 to a storey) — a light frame, a sill that stands
  // out with its shadow, glass with the sky's tone in it, a pale curtain behind some panes; widths by bay (1.2, 1.8, 2.4 m). The top 8 px of each
  // row are plain wall (tilework.js takes its base band, parapet and the wall above a one-storey door from there).
  const PXM = 128 / 2.9, SILL = 128 - 0.95 * PXM, WH = 1.2 * PXM;
  const pane = (xc, wm, bay, o = {}) => {                                         // a window wm metres wide, its middle at xc px, on a bay of `bay` metres (BW px)
    const w = wm * BW / bay, x = xc - w / 2, y = SILL - WH, h = WH;
    if (lit) { win(x, y, w, h, o); return; }
    g.fillStyle = '#c9c2b4'; g.fillRect(x - 6, SILL + 3, w + 12, 3);                 // the sill's shadow
    g.fillStyle = o.frame || '#f4f2ec'; g.fillRect(x - 4, y - 4, w + 8, h + 8);      // the frame
    g.fillStyle = '#e8e3d8'; g.fillRect(x - 7, SILL + 1, w + 14, 4);                 // the sill
    glassDay(x, y, w, h, '#52687a', '#a3b8c6');
    g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); g.moveTo(x + w * 0.15, y + h); g.lineTo(x + w * 0.45, y); g.lineTo(x + w * 0.6, y); g.lineTo(x + w * 0.3, y + h); g.fill();   // a reflection
    if (o.curtain) { g.fillStyle = o.curtain; g.fillRect(x, y, w * 0.28, h); g.fillRect(x + w * 0.72, y, w * 0.28, h); }
    g.fillStyle = o.frame || '#f4f2ec'; if (wm > 1.5) g.fillRect(x + w / 2 - 2, y, 4, h); g.fillRect(x, y + h * 0.42, w, 3);   // a mullion on the wider ones, a transom
  };
  row(22, '#f1eee6', b => { pane(128, [1.8, 1.2, 2.4, 1.8][b], 4.2, { on: 0.55, curtain: b === 1 ? 'rgba(236,228,206,0.85)' : null }); line(0, 120, BW, 8, '#d3cdc1'); });
  row(23, '#f1eee6', b => { if (b % 2 === 0) pane(128, [1.2, 0, 1.8, 0][b], 4.2, { on: 0.4, curtain: b === 2 ? 'rgba(230,222,200,0.85)' : null }); });
  row(24, '#eeebe3', b => { pane(128, [1.8, 1.2, 1.8, 2.4][b], 3.6, { on: 0.5, curtain: b === 3 ? 'rgba(234,226,204,0.85)' : null }); line(0, 120, BW, 8, '#cdc8bc'); });
  row(25, '#eeebe3', b => { pane(128, [1.8, 2.4, 1.2, 1.8][b], 3.6, { on: 0.45, curtain: (b === 0 || b === 2) ? 'rgba(232,224,202,0.85)' : null }); });
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.wrapS = THREE.RepeatWrapping; t.wrapT = THREE.ClampToEdgeWrapping; t.anisotropy = 8; t.name = lit ? 'facades lit' : 'facades';
  return t;
}

/* (w28) What the ground wears close to: where a tile's plain colour is a lawn's, a dry bank's or bare earth's and faces up, blades, soil and patches of drier growth are drawn into it from one small picture laid three times over at three sizes (the
   sizes go into a tile's 500 m a whole number of times, so that no seam shows). From far off the picture is an even grey and the colour stays what it was. Paving, roofs, posts keep theirs: what counts as ground is told by the colour itself. */
let sod = null;
function groundSheet() {
  if (sod) return sod; const S = 512, c = document.createElement('canvas'); c.width = c.height = S; const g = c.getContext('2d', { willReadFrequently: true }); let s = 9; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const over = (x, y, r, f) => { for (const dx of [0, x < r ? S : x > S - r ? -S : null]) for (const dy of [0, y < r ? S : y > S - r ? -S : null]) if (dx !== null && dy !== null) f(x + dx, y + dy); };
  const lay = f => { g.fillStyle = '#6e6e6e'; g.fillRect(0, 0, S, S); f(); const d = g.getImageData(0, 0, S, S).data, o = new Float32Array(S * S); let m = 0; for (let i = 0; i < o.length; i++) m += (o[i] = d[4 * i]) / o.length; for (let i = 0; i < o.length; i++) o[i] *= 128 / m; return o; };
  const blades = lay(() => { for (let k = 0; k < 4; k++) for (let i = 0; i < 4200; i++) { const x = R() * S, y = R() * S, a = R() * 6.2832, l = 9 + 16 * R(), v = (34 + 46 * k + 58 * R()) | 0; g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1 + 1.5 * R(); over(x, y, 28, (X, Y) => { g.beginPath(); g.moveTo(X, Y); g.quadraticCurveTo(X + Math.cos(a) * l * 0.6, Y + Math.sin(a) * l * 0.6, X + Math.cos(a + 0.5 * (R() - 0.5)) * l, Y + Math.sin(a + 0.3) * l); g.stroke(); }); } });
  const soil = lay(() => { for (let i = 0; i < 900; i++) { const x = R() * S, y = R() * S, r = 5 + 13 * R(), v = (70 + 90 * R()) | 0; g.fillStyle = `rgba(${v},${v},${v},0.35)`; over(x, y, 20, (X, Y) => { g.beginPath(); g.ellipse(X, Y, r, r * 0.65, i, 0, 7); g.fill(); }); } for (let i = 0; i < 15000; i++) { const x = R() * S, y = R() * S, r = 0.6 + 1.9 * R() * R(), v = (40 + 170 * R()) | 0; g.fillStyle = `rgb(${v},${v},${v})`; over(x, y, 4, (X, Y) => { g.beginPath(); g.ellipse(X, Y, r * 1.3, r, i, 0, 7); g.fill(); }); } for (let i = 0; i < 1500; i++) { const x = R() * S, y = R() * S, a = R() * 6.2832, l = 5 + 13 * R(), v = (120 + 110 * R()) | 0; g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 0.8 + 0.7 * R(); over(x, y, 20, (X, Y) => { g.beginPath(); g.moveTo(X, Y); g.lineTo(X + Math.cos(a) * l, Y + Math.sin(a) * l); g.stroke(); }); } });
  const cell = n => { const t = Float32Array.from({ length: n * n }, R); return (x, y) => { const a = x / S * n, b = y / S * n, i = Math.floor(a), j = Math.floor(b), u = a - i, v = b - j, w = q => q * q * (3 - 2 * q), at = (p, q) => t[(q % n) * n + p % n]; return (at(i, j) * (1 - w(u)) + at(i + 1, j) * w(u)) * (1 - w(v)) + (at(i, j + 1) * (1 - w(u)) + at(i + 1, j + 1) * w(u)) * w(v); }; }, N = [cell(5), cell(11), cell(23), cell(48)];
  const im = g.createImageData(S, S); for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const i = y * S + x, b = 0.46 * N[0](x, y) + 0.27 * N[1](x, y) + 0.17 * N[2](x, y) + 0.1 * N[3](x, y); im.data[4 * i] = blades[i]; im.data[4 * i + 1] = soil[i]; im.data[4 * i + 2] = 255 * b; im.data[4 * i + 3] = 255; } g.putImageData(im, 0, 0);
  sod = new THREE.CanvasTexture(c); sod.wrapS = sod.wrapT = THREE.RepeatWrapping; sod.anisotropy = 8; sod.name = 'ground close to'; return sod;
}
/** lets a tile's plain colours wear it */
function grained(m) {
  m.onBeforeCompile = sh => {
    sh.uniforms.uSod = { value: groundSheet() };
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vSod, vRoof;').replace('#include <begin_vertex>', '#include <begin_vertex>\n\tvSod = vec3( position.x, normal.y, position.z ); vRoof = vec3( normal.x, position.y, normal.z );');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D uSod; varying vec3 vSod, vRoof;\nfloat hash_( vec2 p ) { return fract( sin( dot( p, vec2( 12.9898, 78.233 ) ) ) * 43758.5453 ); }').replace('#include <color_fragment>', `#include <color_fragment>
  {
    vec3 c = diffuseColor.rgb, fine = texture2D( uSod, vSod.xz * ( 263.0 / 500.0 ) ).rgb, mid = texture2D( uSod, vSod.zx * ( 68.0 / 500.0 ) + 0.37 ).rgb, wide = texture2D( uSod, vSod.xz * ( 16.0 / 500.0 ) + 0.11 ).rgb;
    float g = max( c.g, 1e-4 ), dull = ( c.g - c.b ) / g, red = c.r / g, up = smoothstep( 0.55, 0.8, vSod.y );
    float lawn = smoothstep( 0.40, 0.50, dull ) * ( 1.0 - smoothstep( 1.16, 1.34, red ) ), earth = smoothstep( 0.28, 0.35, dull ) * ( 1.0 - lawn ) * ( 1.0 - smoothstep( 2.3, 2.7, red ) );
    vec3 t = c * mix( 1.0, ( 0.22 + 1.56 * fine.r ) * ( 0.66 + 0.68 * mid.r ) * ( 0.62 + 0.76 * wide.b ), lawn ) * mix( 1.0, ( 0.36 + 1.28 * fine.g ) * ( 0.6 + 0.8 * mid.g ) * ( 0.66 + 0.68 * wide.b ), earth );
    t *= mix( vec3( 1.0 ), vec3( 1.62, 1.16, 0.92 ), lawn * smoothstep( 0.50, 0.72, 0.6 * wide.b + 0.4 * mid.b ) * 0.6 );
    #ifdef TOON
      up *= 0.45;
    #endif
    diffuseColor.rgb = mix( c, t, up );
    /* (31/12/2026) a roof: what slopes, over a man's head. Shingles, course over course, each a little lighter or darker than the next and the butt of the one above throwing its line on it; where the colour is burnt clay, rows of half-round tiles.
       Gravel and old rain on a flat one. All of it gone before a course is as thin as a dot of the screen */
    float ny = clamp( vSod.y, 0.0, 1.0 ), run = sqrt( max( 1.0 - ny * ny, 1e-4 ) );
    if ( vRoof.y > 2.1 && ny > 0.3 ) {
      float weather = 0.84 + 0.32 * wide.b;
      if ( ny < 0.988 ) {
        float v = vRoof.y / run, u = dot( vSod.xz, normalize( vec2( -vRoof.z, vRoof.x ) ) ), px = max( fwidth( v ), fwidth( u ) ), clay = smoothstep( 1.9, 2.4, red );
        float r = v / 0.145, row = floor( r ), f = r - row, w = 0.24 + 0.16 * hash_( vec2( row, 3.0 ) ), k = floor( ( u + hash_( vec2( row, 7.0 ) ) ) / w ), near_ = 1.0 - smoothstep( 0.035, 0.11, px );
        float shingle = mix( 1.0, ( 0.80 + 0.40 * hash_( vec2( row, k ) ) ) * mix( 1.0, 0.55, smoothstep( 0.80, 0.95, f ) ), near_ );
        float q = fract( u / 0.23 ), rv = v / 0.36, rf = fract( rv ), tile = mix( 0.80, ( 0.42 + 0.72 * pow( sin( q * 3.14159 ), 0.6 ) ) * ( 0.86 + 0.28 * hash_( vec2( floor( rv ), floor( u / 0.23 ) ) ) ) * mix( 1.0, 0.6, smoothstep( 0.88, 0.97, rf ) ), 1.0 - smoothstep( 0.05, 0.14, px ) );
        #ifdef TOON
          shingle = mix( 1.0, shingle, 0.55 ); tile = mix( 0.88, tile, 0.6 );
        #endif
        diffuseColor.rgb = c * weather * mix( shingle, tile, clay );
      } else diffuseColor.rgb = c * weather * ( 0.86 + 0.28 * fine.g );
    } else if ( ny < 0.3 && vRoof.y < 3.2 && red > 1.3 && dull > 0.38 ) {
      /* what stands upright and has the colour of wood: a fence of boards, a hand's breadth each, no two weathered alike */
      float u = dot( vSod.xz, normalize( vec2( -vRoof.z, vRoof.x ) + 1e-5 ) ), px = fwidth( u ), b = u / 0.145, f = fract( b ), n_ = hash_( vec2( floor( b ), 5.0 ) );
      float vein = texture2D( uSod, vec2( u * 1.7 + n_ * 3.0, vRoof.y * 0.11 + n_ ) ).g;
      float d = ( 0.72 + 0.5 * n_ ) * ( 0.74 + 0.52 * vein ) * mix( 1.0, 0.30, smoothstep( 0.45, 0.5, abs( f - 0.5 ) ) ) * ( 1.0 - 0.28 * ( 1.0 - smoothstep( 0.0, 0.5, vRoof.y ) ) );
      #ifdef TOON
        d = mix( 1.0, d, 0.6 );
      #endif
      diffuseColor.rgb = c * mix( 0.93, d, 1.0 - smoothstep( 0.03, 0.10, px ) );
    }
  }`);
  };
  m.customProgramCacheKey = () => 'grained'; return m;
}

/** a wall in the open: darker at its foot, where the ground takes the sky from it and the rain splashes up; its paint uneven by a hand's breadth here and a room's there */
function weathered(m) {
  const was = m.onBeforeCompile, own = was !== THREE.Material.prototype.onBeforeCompile ? was : null, key = own ? m.customProgramCacheKey() : '';
  m.onBeforeCompile = (sh, r) => {
    if (own) own.call(m, sh, r); sh.uniforms.uSod = { value: groundSheet() };
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWall;').replace('#include <begin_vertex>', '#include <begin_vertex>\n\tvWall = position;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D uSod; varying vec3 vWall;').replace('#include <color_fragment>', `#include <color_fragment>
  {
    float along = vWall.x + vWall.z, wide = texture2D( uSod, vec2( along * 0.031, vWall.y * 0.055 ) ).b, mid = texture2D( uSod, vec2( along * 0.17 + 0.3, vWall.y * 0.10 ) ).b, foot = 1.0 - smoothstep( 0.0, 1.0 + 0.5 * mid, vWall.y );
    float d = ( 0.90 + 0.12 * wide + 0.08 * mid ) * ( 1.0 - 0.26 * foot * foot );
    #ifdef TOON
      d = mix( 1.0, d, 0.5 );
    #endif
    diffuseColor.rgb *= d;
  }`);
  };
  m.customProgramCacheKey = () => key + ' weathered'; return m;
}

/* ── the things that stand along a street, one geometry each (drawn many times over) ── */
function wobble(geo, amt, seed) {
  const p = geo.attributes.position, v = new THREE.Vector3();
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); const n = Math.sin(v.x * 12.9898 + v.y * 78.233 + v.z * 37.719 + seed) * 43758.5453, f = 1 + ((n - Math.floor(n)) - 0.5) * amt; p.setXYZ(i, v.x * f, v.y * f, v.z * f); }
  return geo;
}
function paint(geo, fn) {
  const p = geo.attributes.position, col = new Float32Array(p.count * 3), c = new THREE.Color();
  for (let i = 0; i < p.count; i++) { fn(c, p.getX(i), p.getY(i), p.getZ(i)); c.toArray(col, i * 3); }
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3)); return geo;
}
function mergeGeos(list) {
  list = list.map(g => (g.index ? g.toNonIndexed() : g));
  let n = 0; for (const g of list) n += g.attributes.position.count;
  const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3); let o = 0;
  for (const g of list) { pos.set(g.attributes.position.array, o * 3); nor.set(g.attributes.normal.array, o * 3); col.set(g.attributes.color.array, o * 3); o += g.attributes.position.count; }
  const out = new THREE.BufferGeometry(); out.setAttribute('position', new THREE.BufferAttribute(pos, 3)); out.setAttribute('normal', new THREE.BufferAttribute(nor, 3)); out.setAttribute('color', new THREE.BufferAttribute(col, 3)); return out;
}
function palmGeo(bare = false) {
  /* a Mexican fan palm: a thin trunk (one unit tall; the instance stretches it), a mop of fronds, a skirt of dead ones.
     Within NEAR a head of real leaves stands on the trunk (engine/plants.js) and this mop is inside it. */
  const bark = new THREE.Color('#7a6a55'), frond = new THREE.Color('#4a6628'), dead = new THREE.Color('#6f5a3e'), parts = [];
  parts.push(paint(new THREE.CylinderGeometry(0.17, 0.24, 1, 6, 1, true).translate(0, 0.5, 0), c => c.copy(bark)));
  if (bare) return parts[0];                                                       // (woods.js: its head is a picture of its own)
  parts.push(paint(new THREE.SphereGeometry(0.34, 6, 4).scale(1, 0.07, 1).translate(0, 0.975, 0), c => c.copy(dead)));
  for (let i = 0; i < 9; i++) {
    const a = i / 9 * Math.PI * 2 + (i % 2) * 0.3, tilt = i % 3 === 0 ? 0.062 : i % 3 === 1 ? 0.018 : -0.035, L = 2.0, w = 0.46;
    const g = new THREE.BufferGeometry(), ca = Math.cos(a), sa = Math.sin(a), px = -sa * w, pz = ca * w;
    const P = [[0, 1, 0], [ca * L * 0.55 + px, 1 + tilt + 0.02, sa * L * 0.55 + pz], [ca * L * 0.55 - px, 1 + tilt + 0.02, sa * L * 0.55 - pz], [ca * L, 1 + tilt * 0.4 - 0.03, sa * L]];
    const tri = [0, 1, 2, 1, 3, 2, 0, 2, 1, 1, 2, 3], pos = new Float32Array(tri.length * 3); tri.forEach((k, j) => pos.set(P[k], j * 3));
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.computeVertexNormals(); parts.push(paint(g, c => c.copy(frond)));
  }
  return mergeGeos(parts);
}
/** the lamps' light: warm where nothing says otherwise; white or orange where it was seen so (tilework.js `tints`): the lamp itself, its glare, the light under it, itself in a wet road */
const HUES = [['#ffd9a0', '#ffdca8', [1, 1, 1], [0.62, 0.42, 0.2]], ['#f4f7ff', '#eef3ff', [0.78, 1.28, 3.2], [0.56, 0.58, 0.6]], ['#ffae58', '#ffab52', [1.1, 0.8, 0.42], [0.7, 0.36, 0.08]], ['#f4f7ff', '#eef3ff', [0.78, 1.28, 3.2], [0.05, 0.052, 0.055]]].map(([lamp, glare, pool, wet]) => ({ lamp: new THREE.Color(lamp), glare: new THREE.Color(glare), pool: new THREE.Color(...pool), wet }));   // (3: white, turned from the street: a playing field's)
/** the light under a street lamp: most below it, gone at the edge, a little uneven */
function poolTexture() {
  const n = 128, d = new Uint8Array(4 * n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const r = Math.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2), v = r >= 1 ? 0 : (1 / (1 + 7 * r * r) ** 1.5) * (1 - r ** 4) ** 2, i = 4 * (y * n + x); d[i] = d[i + 1] = d[i + 2] = 255 * v; d[i + 3] = 255; }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t;
}
/** a street lamp as the eye has it at night: a bright point, a little glare round it, never less than a few pixels */
function glareMaterial(each = false) {                                                   // (each: a colour and a size of its own for every point)
  const n = 64, d = new Uint8Array(4 * n * n); for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const q = Math.hypot(x - n / 2 + 0.5, y - n / 2 + 0.5) / (n / 2), v = q >= 1 ? 0 : Math.min(1, 1.7 * Math.exp(-q * q * 34) + 0.075 * (1 - q) ** 3), i = 4 * (y * n + x); d[i] = d[i + 1] = d[i + 2] = 255 * v; d[i + 3] = 255; }
  const t = new THREE.DataTexture(d, n, n, THREE.RGBAFormat); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.needsUpdate = true;
  const m = new THREE.PointsMaterial({ map: t, color: '#ffffff', size: 3.4, sizeAttenuation: true, vertexColors: true, transparent: true, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending });
  m.onBeforeCompile = sh => { if (each) sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float big;').replace('gl_PointSize = size;', 'gl_PointSize = size * big;'); sh.vertexShader = sh.vertexShader.replace('#include <fog_vertex>', `gl_PointSize = max( gl_PointSize, scale * ${each ? '0.016' : '0.02'} );\n#include <fog_vertex>`); }; m.customProgramCacheKey = () => 'lamp glare' + each; return m;
}
function stopTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d');
  const oct = (r, col) => { g.fillStyle = col; g.beginPath(); for (let k = 0; k < 8; k++) { const a = Math.PI / 8 + k * Math.PI / 4; g[k ? 'lineTo' : 'moveTo'](64 + r * Math.cos(a), 64 + r * Math.sin(a)); } g.closePath(); g.fill(); };
  g.clearRect(0, 0, 128, 128); oct(64, '#f4f4f0'); oct(58, '#b3261e');
  g.fillStyle = '#f4f4f0'; g.font = '700 38px Arial, Helvetica, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('STOP', 64, 66);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

/**
 * @param scene   where the squares go
 * @param o       { base: the address of the tiles' folder, index: what index.json holds, road, walk: the materials
 *                  the paved ribbons and the sidewalks wear (the hotel place's own, so that streets join without a seam),
 *                  keep: how many squares each way round the eye (2), flat: how far off roads and kerbs are drawn (any), onError }
 *                or, for a place that carries its few squares with its page (the hotel's own streets, on foot):
 *                { tiles: { 'i_j': the square as data/world.py writes it }, road, walk } — all built at once and held.
 */
export function setupTiles(scene, o) {
  const own = o.tiles || null;
  const have = new Map((own ? Object.values(own).map(t => [t.i, t.j, 0]) : o.index.tiles).map(([i, j, bytes]) => [i + '_' + j, { i, j, bytes }]));
  const FLAT = o.flat ?? Infinity;               // from how far off a square's roads and kerbs are drawn (a city seen on foot only: its houses hide them)
  const KEEP = o.keep ?? 2, DROP = own ? Infinity : KEEP + 1;
  const root = new THREE.Group(); root.name = 'tiles'; scene.add(root);
  const sheet = facadeSheet(false), sheetLit = facadeSheet(true);
  const M = {
    flat: (m => (o.grain ? grained(m) : m))(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92 })),      // the ground's flat colours, the roofs, poles and posts: one mesh a square
    road: Object.assign(o.road.clone(), { vertexColors: true, onBeforeCompile: o.road.onBeforeCompile, customProgramCacheKey: o.road.customProgramCacheKey }),   // (three.js copies a material without its own program: until 29/12/2026 the streets had the asphalt's stones and none of its cracks, patches and slow change of tone)
    wire: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.92, transparent: true, depthWrite: false }),      // the wires between the poles: told apart so that they stay lines however far they hang (below; in a drawn look, engine/look.js: thin)
    marks: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.75, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }),
    conc: Object.assign(o.walk.clone(), { vertexColors: true, polygonOffset: true, polygonOffsetFactor: 0.5, polygonOffsetUnits: 1 }),   // (w41: where a deck of concrete and one of asphalt overlap by a hand at one height, the asphalt is seen, not now the one and now the other)
    walls: (m => (o.grain ? weathered(m) : m))(new THREE.MeshStandardMaterial({ vertexColors: true, map: sheet, emissiveMap: sheetLit, emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.86 })),
    tree: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1 }),
    palm: new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 1, side: THREE.DoubleSide }),
    lamp: new THREE.MeshBasicMaterial({ toneMapped: false }),
    stop: new THREE.MeshStandardMaterial({ map: stopTexture(), transparent: true, alphaTest: 0.5, roughness: 0.6 }),
    glow: new THREE.MeshBasicMaterial({ color: '#ffffff', toneMapped: false }),
    worn: worn(),
    pool: new THREE.MeshBasicMaterial({ map: poolTexture(), color: new THREE.Color('#ffcf8c').multiplyScalar(0.13), transparent: true, depthWrite: false, toneMapped: false, blending: THREE.AdditiveBlending, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }),   // (the light a street lamp throws on the ground under it, after dark)
    glare: glareMaterial(),
    tlamp: new THREE.MeshBasicMaterial({ color: '#ffb54a', toneMapped: false }),
    shops: new THREE.MeshBasicMaterial({ vertexColors: true, toneMapped: false, transparent: true, blending: THREE.CustomBlending, blendEquation: THREE.MaxEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -2 }),   // (a shop's front after dark: the brighter of the light and what is there — where two strokes of a letter, two panes or two patches of light lie over one another they do not add up)
    car: carMaterial(),
  };
  for (const k of ['road', 'marks']) M[k].userData.noCast = true;
  const LEAF = o.sparks ? Object.assign(plantMaterial().clone(), { onBeforeCompile: plantMaterial().onBeforeCompile, customProgramCacheKey: plantMaterial().customProgramCacheKey, userData: plantMaterial().userData }) : plantMaterial();
  const W = o.woods || null;                                                             // (the trees grown beforehand: woods.js; without them engine/plants.js's own)
  if (o.sparks) { for (const k of ['flat', 'conc', 'walls', 'tree', 'palm']) lamplit(M[k]); lamplit(LEAF, true); if (W) lamplit(W.material, true); }                // (what stands by a street after dark takes its lamps' light)
  if (o.wet) { wetten(M.road); wetten(M.conc, 0.6); wetten(M.marks, 0.4); }              // (a world some of whose days are wet: setWet)
  /* a wire is 5 cm of nothing: less than a pixel from sixty metres, and what is thinner than a pixel is hit by some samples and missed by others: it broke into dots. So it is laid flat to the screen along its own way, never
     narrower than 1.4 pixels, and as much of it is seen as there truly is: a line that grows fainter with the distance, as a wire does against the sky */
  const screen_ = { value: new THREE.Vector2(1280, 720) };
  M.wire.onBeforeCompile = sh => {
    sh.uniforms.uScreen = screen_;
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 wire; uniform vec2 uScreen; varying float vWhole;').replace('#include <project_vertex>', `#include <project_vertex>
  vWhole = 1.0;
  #ifndef TOON
  {
    mat4 pm = projectionMatrix * modelViewMatrix; vec4 wc = pm * vec4(transformed - vec3(0.0, wire.w * 0.025, 0.0), 1.0), wd = pm * vec4(wire.xyz, 0.0);
    vec2 on = (wd.xy * wc.w - wc.xy * wd.w) * uScreen; on /= max(length(on), 1e-6);
    float own = 0.025 * projectionMatrix[1][1] * uScreen.y / max(wc.w, 0.05), px = max(1.4, own);
    vWhole = own / px * (1.0 - smoothstep(280.0, 440.0, wc.w)); gl_Position = wc; gl_Position.xy += vec2(-on.y, on.x) * wire.w * px / uScreen * wc.w;
  }
  #endif`);
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vWhole;').replace('#include <color_fragment>', '#include <color_fragment>\n  diffuseColor.a *= vWhole;');
  };
  M.wire.userData.thin = 0.025;                                                        // (half a wire's thickness, as tilework.js draws it)
  const G = { treeHi: treeFarUnit(26), treeLo: treeFarUnit(14), treeDot: treeFarUnit(8), palm: palmGeo(!!W), carLo: carBody(0, 2), carFar: carDot(), carMid: [0, 1, 2, 3].map(k => carBody(k, 1)), lamp: new THREE.CircleGeometry(0.108, 10), stop: new THREE.PlaneGeometry(0.76, 0.76), glow: new THREE.PlaneGeometry(0.62, 0.3).rotateX(Math.PI / 2), pool: new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2), tlamp: new THREE.BoxGeometry(1.2, 0.1, 0.22) };
  const TREE_TINT = ['#ffffff', '#e6f0d8', '#f2ead0', '#d8ecd8', '#fff4d6', '#e0e6c8', '#8d9a88', '#7f8a78'].map(c => new THREE.Color(c));   // (run 4: 6, 7 a row's dark glossy / dark crown — SEEN-9 B2's big street trees)
  /* Near the eye a tree is drawn leaf by leaf and a palm gets its head of leaves (engine/plants.js): one pool of
     instances for each kind, filled from the squares' own lists with what stands within NEAR metres; a tree taken into
     a pool is taken out of its square's far ones (its blob shrunk to nothing) until it is far again. */
  const NEAR = 105, POOL = 240, ZERO = new THREE.Matrix4().makeScale(0, 0, 0), BLOBS = TREE_KINDS.map(k => TREE_BLOB[k]), FAR = TREE_KINDS.map(k => new THREE.Color(...TREE_FAR[k]));
  const pool = (geo, name) => { const m = new THREE.InstancedMesh(geo, LEAF, POOL); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = true; m.receiveShadow = false; m.matrixAutoUpdate = false; m.name = name; root.add(m); return m; };
  /* (A2) a kind's shape and its pool are made when the first of it stands near: a page has a mesh for the kinds its streets have, not
     for the fifteen there are (the hotel's own page drew five and carried fifteen) */
  const nearTrees = TREE_KINDS.map(() => null), nearPalms = PALM_KINDS.map(() => null), UNITS = [];
  const unitOf = i => UNITS[i] || (UNITS[i] = treeUnit(TREE_KINDS[i], 3 + i * 4));
  const treePool = i => nearTrees[i] || (nearTrees[i] = pool(unitOf(i), 'near trees ' + TREE_KINDS[i])), palmPool = i => nearPalms[i] || (nearPalms[i] = pool(palmHead(2, i), 'near palms ' + PALM_KINDS[i]));   // (run 4: a pool a palm kind)
  /* (A1) what stops a walker: the builder's list (tilework.js: `solid`), and from the lists drawn here the trunks, the palms
     and the cars. A trunk's thickness at his waist is read off the drawn shape itself: a tree's first two rings of points
     are its trunk's foot and top (a clipped shrub has none: its ball, two thirds of its crown) */
  const solids = makeSolids(), WAIST = 0.9;
  // (1/1/2027: a grown tree's by the one of its kind's shapes it wears, `k` its number in the square — refreshWoods —: each leans its own way, up to a decimetre apart at a big tree's waist)
  const TRUNKS = new Map(), trunkOf = (i, k) => { const q = W ? k % W.shapes(i) : 0, at = i + '.' + q; if (!TRUNKS.has(at)) TRUNKS.set(at, TREE_KINDS[i] === 'shrub' ? null : W ? W.trunk(i, q) : readTrunk(i)); return TRUNKS.get(at); };
  function readTrunk(i) {
    if (TREE_KINDS[i] === 'shrub') return null;
    const p = unitOf(i).attributes.position; let n = 1; while (Math.hypot(p.getX(n) - p.getX(0), p.getY(n) - p.getY(0), p.getZ(n) - p.getZ(0)) > 1e-5) n++; n++;   // (a ring ends on the point it began with)
   
    const ring = o => { let x = 0, z = 0, r = 0; for (let k = 0; k < n - 1; k++) { x += p.getX(o + k) / (n - 1); z += p.getZ(o + k) / (n - 1); } for (let k = 0; k < n - 1; k++) r = Math.max(r, Math.hypot(p.getX(o + k) - x, p.getZ(o + k) - z)); return [x, p.getY(o), z, r]; };
    return [ring(0), ring(n)];
  }
  function solidsOf(d) {
    const tr = d.trees, pa = d.palms, cr = d.cars, n0 = d.solid.length, a = new Float32Array(n0 + (tr.length / 6 + pa.length / 6 + cr.length / 4) * 10); a.set(d.solid); let o = n0;
    const put = (...v) => { a.set(v, o); o += 10; };
    for (let k = 0; k < tr.length; k += 6) {
      const t = trunkOf((tr[k + 5] >> 4) & 15, k / 6), s = tr[k + 2], c = Math.cos(tr[k + 3]), w = Math.sin(tr[k + 3]); if (!t) { const r = W ? W.bush(k / 6, s * tr[k + 4]) : 0.66; if (r) put(7, tr[k], tr[k + 1], 1, 0, 0, 0, r * s, 0, W ? 2 * s * tr[k + 4] : 1.8 * s); continue; }
      /* (1/1/2027) from his shins to his shoulders, not at his waist alone: a big tree's trunk is a hand broader at the foot and leans; the circle that holds both */
      const at = y => { const f = Math.min(1, y / Math.max(0.1, t[1][1] * s * tr[k + 4])); return [0, 2, 3].map(q => (t[0][q] + (t[1][q] - t[0][q]) * f) * s); }, a = at(0.36), b = at(1.5), d = Math.hypot(b[0] - a[0], b[1] - a[1]), R = Math.max(a[2], b[2], (d + a[2] + b[2]) / 2), m = d > 1e-6 ? Math.max(0, Math.min(1, (R - a[2]) / d)) : 0, x = a[0] + (b[0] - a[0]) * m, z = a[1] + (b[1] - a[1]) * m;
      put(7, tr[k] + x * c + z * w, tr[k + 1] - x * w + z * c, 1, 0, 0, 0, R, 0, 3);
    }
    for (let k = 0; k < pa.length; k += 6) { const l = Math.sin(pa[k + 4] * 0.08) * WAIST; put(8, pa[k] - l * Math.cos(pa[k + 3]), pa[k + 1] + l * Math.sin(pa[k + 3]), 1, 0, 0, 0, W ? Math.max(W.stem(0.36 / pa[k + 2]), W.stem(1.5 / pa[k + 2])) + Math.abs(l) * 0.63 : 0.235, 0, pa[k + 2]); }   // (as broad as it is drawn from his shins to his shoulders, and as far as it leans between them)
    for (let k = 0; k < cr.length; k += 4) { const [Ln, Wd, , , roof] = CAR_SHAPES[carKindAt(cr[k], cr[k + 1])]; put(6, cr[k], cr[k + 1], Math.cos(cr[k + 2]), Math.sin(cr[k + 2]), Ln / 2, Wd / 2, 0, 0, roof); }
    return o === a.length ? a : a.slice(0, o);                                        // (a shrub lower than his shins stands in nobody's way)
  }
  /* (woods.js) whole within WHOLE metres, plain from there to NEAR: a pool for each shape there is, made when the first of it stands near */
  const WHOLE = 46, woodPools = new Map();
  function wood(key, geo, name) {
    let p = woodPools.get(key); if (!p) { const m = new THREE.InstancedMesh(geo(), W.material, POOL); m.count = 0; m.visible = false; m.frustumCulled = false; m.castShadow = true; m.receiveShadow = false; m.matrixAutoUpdate = false; m.name = name; root.add(m); woodPools.set(key, p = { m, n: 0 }); }
    return p.n < POOL ? p : null;
  }
  /** where a palm's head stands and how large it is: dummy is set to it (x, z: where its square begins) */
  function headAt(t, k, x, z) {
    const pa = t.palmData, pk = Math.min(PALM_KINDS.length - 1, pa[6 * k + 5] | 0), wide = pa[6 * k + 5] % 1, s = wide ? wide * 4 / (pk ? 3.2 : 2.5) : 0.9 + ((k * 37) % 26) / 100;
    t.palmAt(k); dummy.updateMatrix(); top.set(0, 1, 0).applyMatrix4(dummy.matrix); dummy.position.set(x + top.x, top.y, z + top.z); dummy.scale.set(s, s, s); dummy.rotation.set(0, pa[6 * k + 3] * 2.3, 0); dummy.updateMatrix(); return pk;
  }
  function refreshWoods(x, z) {
    for (const p of woodPools.values()) p.n = 0; let nT = 0, nP = 0;
    for (const t of tiles.values()) {
      if (t.state !== 'live' || !t.trees) continue;
      const ox = t.i * T, oz = t.j * T, close = Math.hypot(Math.max(ox - x, 0, x - ox - T), Math.max(oz - z, 0, z - oz - T)) < NEAR; if (!close && !t.hid) continue;
      const tr = t.treeData, nt = tr.length / 6, pa = t.palmData || [], np = pa.length / 6, a = t.near = t.near || new Uint8Array(nt + np); let hid = false, moved = false;
      for (let k = 0; k < nt; k++) {
        const wx = ox + tr[6 * k], wz = oz + tr[6 * k + 1], d = close ? (wx - x) ** 2 + (wz - z) ** 2 : 1e9; let p = null;
        if (d < NEAR * NEAR) {
          const sp = (tr[6 * k + 5] >> 4) & 15, whole = d < WHOLE * WHOLE, w = whole ? k % W.shapes(sp) : 0;
          p = wood(sp + (whole ? '.' + w : ' plain'), () => W.unit(sp, whole, w), 'near trees ' + TREE_KINDS[sp] + (whole ? w ? ' ' + w : '' : ' plain'));
          if (p) { const s = tr[6 * k + 2]; dummy.position.set(wx, 0, wz); dummy.scale.set(s, s * tr[6 * k + 4], s); dummy.rotation.set(0, tr[6 * k + 3], 0); dummy.updateMatrix(); p.m.setMatrixAt(p.n, dummy.matrix); p.m.setColorAt(p.n, TREE_TINT[tr[6 * k + 5] & 15]); p.n++; nT++; hid = true; }
        }
        if (!!p !== !!a[k]) { a[k] = p ? 1 : 0; if (p) t.trees.setMatrixAt(k, ZERO); else { t.treeAt(k); dummy.updateMatrix(); t.trees.setMatrixAt(k, dummy.matrix); } moved = true; }
      }
      for (let k = 0; k < np; k++) {
        const wx = ox + pa[6 * k], wz = oz + pa[6 * k + 1], d = close ? (wx - x) ** 2 + (wz - z) ** 2 : 1e9; let p = null;
        if (d < NEAR * NEAR) {
          const whole = d < WHOLE * WHOLE, pk = headAt(t, k, ox, oz); p = wood('palm' + pk + (whole ? '' : ' plain'), () => W.palm(pk, whole), 'near palms ' + PALM_KINDS[pk] + (whole ? '' : ' plain')); const q = p && wood('bole', () => W.bole, 'near boles');
          if (p && q) { p.m.setMatrixAt(p.n++, dummy.matrix); t.palmAt(k); dummy.position.x += ox; dummy.position.z += oz; dummy.updateMatrix(); q.m.setMatrixAt(q.n++, dummy.matrix); nP++; hid = true; } else p = null;
        }
        if (!!p !== !!a[nt + k]) { a[nt + k] = p ? 1 : 0; if (p) { t.trees.setMatrixAt(nt + k, ZERO); t.palms.setMatrixAt(k, ZERO); } else { headAt(t, k, 0, 0); t.trees.setMatrixAt(nt + k, dummy.matrix); t.palmAt(k); dummy.updateMatrix(); t.palms.setMatrixAt(k, dummy.matrix); } moved = true; }
      }
      if (moved) { t.trees.instanceMatrix.needsUpdate = true; if (t.palms) t.palms.instanceMatrix.needsUpdate = true; } t.hid = hid;
    }
    for (const p of woodPools.values()) { p.m.count = p.n; p.m.visible = p.n > 0; p.m.instanceMatrix.needsUpdate = true; if (p.m.instanceColor) p.m.instanceColor.needsUpdate = true; }
    nearAt.trees = nT; nearAt.palms = nP;
  }
  const nearAt = { x: 1e9, z: 1e9, dirty: false, trees: 0, palms: 0 }, top = new THREE.Vector3();
  const FINE = 130;                                                                  // (1/1/2027) m: how far off a square may be for the small things of its houses (tilework.js `fine`: a balcony's pickets are a centimetre or two broad) to be drawn
  const BLADE_FAR = 200;                                                                // (1/1/2027) m: a street's name on a mast arm is two points high from there on; each is a draw call of its own, and all of the squares held were drawn, ninety and more in a frame
  function refreshNear(x, z) {
    for (const t of tiles.values()) if (t.state === 'live' && t.blades) for (const m of t.blades) m.visible = Math.hypot(t.i * T + m.position.x - x, t.j * T + m.position.z - z) < BLADE_FAR;
    nearAt.x = x; nearAt.z = z; nearAt.dirty = false; if (W) { refreshWoods(x, z); return; } const n = TREE_KINDS.map(() => 0), np = PALM_KINDS.map(() => 0);
    for (const t of tiles.values()) {
      if (t.state !== 'live') continue;
      const ox = t.i * T, oz = t.j * T, close = Math.hypot(Math.max(ox - x, 0, x - ox - T), Math.max(oz - z, 0, z - oz - T)) < NEAR;
      if (t.trees && (close || t.hid)) {
        const tr = t.treeData, nt = tr.length / 6; let hid = false;
        for (let k = 0; k < nt; k++) {
          const wx = ox + tr[6 * k], wz = oz + tr[6 * k + 1], sp = (tr[6 * k + 5] >> 4) & 15;
          if (close && (wx - x) ** 2 + (wz - z) ** 2 < NEAR * NEAR && n[sp] < POOL) {
            const s = tr[6 * k + 2]; dummy.position.set(wx, 0, wz); dummy.scale.set(s, s * tr[6 * k + 4], s); dummy.rotation.set(0, tr[6 * k + 3], 0); dummy.updateMatrix();
            const P = treePool(sp); P.setMatrixAt(n[sp], dummy.matrix); P.setColorAt(n[sp], TREE_TINT[tr[6 * k + 5] & 15]); n[sp]++; t.trees.setMatrixAt(k, ZERO); hid = true;
          } else { t.treeAt(k); dummy.updateMatrix(); t.trees.setMatrixAt(k, dummy.matrix); }
        }
        t.trees.instanceMatrix.needsUpdate = true; t.hid = hid;
      }
      if (t.palms && close) {
        const pa = t.palmData, npa = pa.length / 6;
        for (let k = 0; k < npa; k++) {
          const wx = ox + pa[6 * k], wz = oz + pa[6 * k + 1], pk = Math.min(PALM_KINDS.length - 1, pa[6 * k + 5] | 0); if ((wx - x) ** 2 + (wz - z) ** 2 >= NEAR * NEAR || np[pk] >= POOL) continue;
          t.palmAt(k); dummy.updateMatrix(); top.set(0, 1, 0).applyMatrix4(dummy.matrix);                                // where its trunk ends
          const wide = pa[6 * k + 5] % 1, s = wide ? wide * 4 / (pk ? 3.2 : 2.5) : 0.9 + ((k * 37) % 26) / 100; dummy.position.set(ox + top.x, top.y, oz + top.z);   /* (wide: how far its fronds reach, measured) */ dummy.scale.set(s, s, s); dummy.rotation.set(0, pa[6 * k + 3] * 2.3, 0); dummy.updateMatrix();
          palmPool(pk).setMatrixAt(np[pk]++, dummy.matrix);
        }
      }
    }
    nearTrees.forEach((m, i) => { if (!m) return; m.count = n[i]; m.visible = n[i] > 0; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; });
    nearPalms.forEach((m, i) => { if (!m) return; m.count = np[i]; m.visible = np[i] > 0; m.instanceMatrix.needsUpdate = true; });
    nearAt.trees = n.reduce((a, b) => a + b, 0); nearAt.palms = np.reduce((a, b) => a + b, 0);
  }
  const CAR_TINT = CAR_COLOURS.map(c => new THREE.Color(c));

  /* (A3) the parked cars by how far each is from the eye: whole within CARS_NEAR (the pool the moving ones share), its own kind's plain shape within CARS_MID, beyond
     that the one plainest shape for all of them. Car by car, not square by square: a square near the eye holds three hundred, and all of them were drawn as the near ones are. */
  const fleet = setupFleet(root, M.car), carsAt = { x: 1e9, z: 1e9 }, CARS_MID = 90;
  function refreshCars(x, z) {
    carsAt.x = x; carsAt.z = z; const list = [], by = [];
    for (const t of tiles.values()) { if (t.state !== 'live' || !t.carData || !t.cars) continue; const ox = t.i * T - x, oz = t.j * T - z; if (Math.hypot(Math.max(ox, 0, -ox - T), Math.max(oz, 0, -oz - T)) < CARS_NEAR) for (let k = 0; k < t.carData.length; k += 4) { const e = Math.hypot(ox + t.carData[k], oz + t.carData[k + 1]); if (e < CARS_NEAR) by.push(e); } }
    const whole = by.length > CARS_WHOLE ? by.sort((a, b) => a - b)[CARS_WHOLE] : CARS_NEAR;   // (so far out the nearest CARS_WHOLE of them stand)
    for (const t of tiles.values()) {
      if (t.state !== 'live' || !t.carData || !t.cars) continue; const ox = t.i * T, oz = t.j * T, close = Math.hypot(Math.max(ox - x, 0, x - ox - T), Math.max(oz - z, 0, z - oz - T)) < CARS_MID; if (!close && !t.carsMixed) continue;
      const cr = t.carData, sets = [t.cars, ...t.carsNear.filter(Boolean)], n = new Map(sets.map(m => [m, 0]));
      for (let k = 0; k < cr.length / 4; k++) {
        const wx = ox + cr[4 * k], wz = oz + cr[4 * k + 1], e = close ? Math.hypot(wx - x, wz - z) : 1e9, kind = t.carKinds[k]; if (e < CARS_NEAR) { list.push({ x: wx, z: wz, a: cr[4 * k + 2], colour: cr[4 * k + 3], kind, whole: e < whole }); if (e < whole) continue; }
        const m = e < CARS_MID ? t.carsNear[kind] : t.cars, q = n.get(m); n.set(m, q + 1); t.carAt(k); dummy.updateMatrix(); m.setMatrixAt(q, dummy.matrix); m.setColorAt(q, CAR_TINT[cr[4 * k + 3] % CAR_TINT.length]);
      }
      for (const [m, q] of n) { m.count = q; m.visible = q > 0; m.instanceMatrix.needsUpdate = true; if (m.instanceColor) m.instanceColor.needsUpdate = true; }
      t.carsMixed = close;
    }
    fleet.stand(list);
  }

  /* the builder: in a Worker where the browser allows one made from the page's own text */
  let worker = null, direct = null; const waiting = new Map(); let seq = 0;
  if (!own) try {
    const src = `const B = (${makeBuilder.toString()})(); onmessage = e => { try { const r = B.build(JSON.parse(e.data.text), e.data.zone); postMessage({ id: e.data.id, tile: r.tile }, r.transfer); } catch (err) { postMessage({ id: e.data.id, error: String(err && err.stack || err) }); } };`;
    worker = new Worker(URL.createObjectURL(new Blob([src], { type: 'text/javascript' })));
    worker.onmessage = e => { const f = waiting.get(e.data.id); waiting.delete(e.data.id); if (f) f(e.data); };
    worker.onerror = () => { worker = null; direct = makeBuilder(); for (const f of waiting.values()) f({ error: 'worker' }); waiting.clear(); };
  } catch { worker = null; }
  if (!worker) direct = makeBuilder();
  const zoned = new Set(o.zoneTiles || []);                                            // (A1e: the tiles a walk zone touches — only they note solids)
  const buildOff = (text, zone) => new Promise((res, rej) => {
    if (worker) { const id = ++seq; waiting.set(id, m => (m.error ? rej(new Error(m.error)) : res(m.tile))); worker.postMessage({ id, text, zone }); }
    else { try { res(direct.build(JSON.parse(text), zone).tile); } catch (e) { rej(e); } }
  });

  const tiles = new Map();          // key → { state: 'loading' | 'built' | 'live' | 'failed', i, j, data, group, … }
  /* (the years' layers: engine/world/layers.js) a square some rows of the world say was otherwise on the date shown is altered as it is
     read; when the date moves across one, the square is built anew beside the one that stands, and takes its place in one frame */
  const LY = o.layers || null; let when = o.when || null; const later = new Map();   // key → the square on its way to take the place of the one that stands
  const layered = (key, text) => (LY && when && LY.say(key, when) ? JSON.stringify(LY.alter(key, JSON.parse(text), when)) : text);
  const ready = [];                 // built, waiting for their turn to be put in the scene (one a frame)
  const st = { built: 0, msSum: 0, msMax: 0, live: 0, tris: 0, bytes: 0, failed: 0, fetched: 0, dropped: 0 };
  let night = false, time = 0, lastSig = -1;

  const geoOf = (b, uv) => {
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(b.pos, 3)); g.setAttribute('normal', new THREE.BufferAttribute(b.nor, 3, true)); g.setAttribute('color', new THREE.BufferAttribute(b.col, 3));
    if (uv && b.uv) g.setAttribute('uv', new THREE.BufferAttribute(b.uv, 2));
    g.computeBoundingSphere(); g.computeBoundingBox(); return g;
  };
  const dummy = new THREE.Object3D(), col = new THREE.Color();
  // a street-name blade's face, once a name: plain white capitals on green (CA MUTCD D3-1, from memory, not read), its
  // length from its words; shared by every blade of that name, never disposed with a tile
  const BLADES = new Map();
  function bladeOf(words) {
    if (BLADES.has(words)) return BLADES.get(words);
    const c = document.createElement('canvas'), H = 64, ctx = c.getContext('2d'); ctx.font = `bold ${H * 0.62}px sans-serif`;
    const tw = Math.ceil(ctx.measureText(words).width) + H * 0.6; c.width = Math.min(1024, Math.max(H * 2, tw)); c.height = H;
    ctx.fillStyle = '#0b6b3a'; ctx.fillRect(0, 0, c.width, H); ctx.strokeStyle = '#f4f4f0'; ctx.lineWidth = 3; ctx.strokeRect(3, 3, c.width - 6, H - 6);
    ctx.fillStyle = '#f4f4f0'; ctx.font = `bold ${H * 0.62}px sans-serif`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(words, c.width / 2, H / 2 + 2, c.width - H * 0.3);
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
    const b = { w: 0.46 * c.width / H, mat: new THREE.MeshStandardMaterial({ map: tex, roughness: 0.6, metalness: 0 }) };
    BLADES.set(words, b); return b;
  }
  /* (paint, round 7) the freeway's signs (data/paint.py → a tile's `fs`): plain white letters on plain green panels, or
     black on white — no shield, no emblem (round 7 decision 4). Sizes, heights and the structures' shapes GUESSED (CA
     MUTCD 2D.46, Chapter 2E not read). [kind, x, z (cm in the tile), the road's height (cm), its heading (0.1°: the
     travel the sign faces), the post's distance from the lanes' edge (cm), words…]: 0 the entrance package at an
     on-ramp's foot, 1 an exit's overhead panel on one post (and the next exit's beside it), 2 the gore's EXIT panel */
  const FACES = new Map();
  /** a panel's face, once a set of words: its rows of plain letters [words, their height in metres] on a panel hM metres
      high, as wide as its words need (the one place letters are drawn) → { mat, w, h } */
  function signFace(rows, bg, fg, hM) {
    const key = JSON.stringify([rows, bg, fg, hM]); if (taking) taking.push(key);
    if (FACES.has(key)) { const f = FACES.get(key); f.refs++; return f; }
    const PX = 64, c = document.createElement('canvas'), ctx = c.getContext('2d'), font = px => `bold ${px}px Arial, Helvetica, sans-serif`;   // (PX: canvas pixels a metre)
    let wide = 0; for (const [txt, sz] of rows) { ctx.font = font(PX * sz * 1.4); wide = Math.max(wide, ctx.measureText(txt).width); }
    const H = Math.round(hM * PX), W = Math.min(1024, Math.max(Math.round(H * 0.9), Math.ceil(wide + PX * 0.6)));   // (64 px a metre: some 60 signs' faces stay held — a few hundred kB each)
    c.width = W; c.height = H;
    ctx.fillStyle = bg; ctx.fillRect(0, 0, W, H); ctx.strokeStyle = fg; ctx.lineWidth = Math.max(3, H * 0.025); ctx.strokeRect(ctx.lineWidth, ctx.lineWidth, W - 2 * ctx.lineWidth, H - 2 * ctx.lineWidth);
    ctx.fillStyle = fg; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const tot = rows.reduce((a, [, sz]) => a + sz * 1.6, 0); let y = H / 2 - tot * PX / 2;      // (a row: its capitals sz high — the font's size 1.4 × — and a gap)
    for (const [txt, sz] of rows) {
      const h = sz * PX * 1.6; y += h / 2;
      if (txt === '↗' || txt === '↖' || txt === '↙') {                               // an arrow: a shaft and a head, drawn
        ctx.save(); ctx.translate(W / 2, y); ctx.rotate(txt === '↗' ? -Math.PI / 4 : txt === '↖' ? -3 * Math.PI / 4 : 3 * Math.PI / 4); const L = sz * PX * 0.7;
        ctx.fillRect(-L, -L * 0.12, L * 1.3, L * 0.24); ctx.beginPath(); ctx.moveTo(L, 0); ctx.lineTo(L * 0.3, -L * 0.45); ctx.lineTo(L * 0.3, L * 0.45); ctx.closePath(); ctx.fill(); ctx.restore();
      } else { ctx.font = font(sz * PX * 1.4); ctx.fillText(txt, W / 2, y + sz * PX * 0.06, W - PX * 0.3); }
      y += h / 2;
    }
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
    const f = { mat: faceMat(tex), w: hM * W / H, h: hM, refs: 1, bytes: Math.round(W * H * 4 * 4 / 3) }; FACES.set(key, f); faceBytes += f.bytes; return f;
  }
  /* one face per distinct words and size, shared by every sign that shows them; each tile holds the faces its signs took
     (t.faces), and when its last tile goes a face is let go — its texture and material disposed (a telephone's memory) */
  let taking = null, faceBytes = 0;
  /* (after dark a sign over a freeway stands lit: by the lamps under it, and by the light the cars send at it, which it sends back) */
  const LIT = 0.95, faceMat = map => new THREE.MeshStandardMaterial({ map, roughness: 0.55, emissive: '#ffffff', emissiveMap: map, emissiveIntensity: night ? LIT : 0 });
  function letFacesGo(keys) {
    for (const key of keys || []) { const f = FACES.get(key); if (!f || --f.refs > 0) continue; f.mat.map.dispose(); f.mat.dispose(); FACES.delete(key); faceBytes -= f.bytes; }
  }
  const SIGN_BACK = new THREE.MeshStandardMaterial({ color: '#8b8e90', roughness: 0.6, metalness: 0.3 }), SEEN_STEEL = new THREE.MeshStandardMaterial({ color: '#8b8e90', roughness: 0.6, metalness: 0.3, vertexColors: true });
  /** (a sign as somebody saw it: gantry.js) one face for each, held like the others and let go with its tile */
  function seenFace(spec, kind) {
    const key = JSON.stringify([kind, spec.p, spec.w || 0, spec.h, spec.ground || '']); if (taking) taking.push(key); if (FACES.has(key)) { const f = FACES.get(key); f.refs++; return f; }
    const { canvas, w, h } = drawSign(spec, kind), tex = new THREE.CanvasTexture(canvas); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
    const f = { mat: faceMat(tex), w, h, refs: 1, bytes: Math.round(canvas.width * canvas.height * 4 * 4 / 3) }; FACES.set(key, f); faceBytes += f.bytes; return f;
  }
  function seenSign(grp, [kind, cx, cz, hc, ad, , spec]) {
    const a = ad / 10 * Math.PI / 180, yaw = Math.atan2(-Math.cos(a), -Math.sin(a)), put = (m, name) => { m.name = name; m.matrixAutoUpdate = false; m.updateMatrix(); grp.add(m); };   // (its z looks at the traffic that comes)
    const S = new THREE.Mesh(steel(spec, kind), SEEN_STEEL); S.position.set(cx / 100, hc / 100, cz / 100); S.rotation.y = yaw; S.castShadow = true; put(S, 'freeway sign');
    const F = new THREE.Mesh(faceOf(spec, kind), seenFace(spec, kind).mat); F.position.copy(S.position); F.rotation.y = yaw; put(F, 'freeway sign face');
  }
  function freewaySigns(grp, fs) {
    for (const s of fs) {
      if (s[0] >= 3) { seenSign(grp, s); continue; }
      const [kind, cx, cz, hc, ad, armc] = s, W_ = s.slice(6), x = cx / 100, z = cz / 100, h = hc / 100, a = ad / 10 * Math.PI / 180, ux = Math.cos(a), uz = Math.sin(a);
      const box = (px, py, pz, sx, sy, sz, rot) => { const m = new THREE.Mesh(new THREE.BoxGeometry(sx, sy, sz), SIGN_BACK); m.position.set(px, py, pz); m.rotation.set(0, rot, 0); m.castShadow = true; m.matrixAutoUpdate = false; m.updateMatrix(); m.name = 'freeway sign'; grp.add(m); };
      const face = (f, px, py, pz, d = 0.1) => {                                     // facing the traffic that comes (−travel), d in front of its post or arm, its back grey
        const m = new THREE.Mesh(new THREE.PlaneGeometry(f.w, f.h), f.mat); m.position.set(px - ux * (d + 0.03), py, pz - uz * (d + 0.03)); m.rotation.set(0, Math.atan2(-ux, -uz), 0); m.matrixAutoUpdate = false; m.updateMatrix(); m.name = 'freeway sign face'; grp.add(m);
        box(px - ux * d, py, pz - uz * d, f.w, f.h, 0.05, Math.atan2(-ux, -uz)); };
      const yaw = Math.atan2(-ux, -uz);
      if (kind === 0) {                                                              // FREEWAY ENTRANCE · the route's number and direction · an arrow (SEEN.md A), on one post
        const [w0, num, dir] = W_, top = 3.9;
        box(x, top / 2, z, 0.1, top, 0.1, yaw);
        const f1 = signFace([['FREEWAY', 0.2], ['ENTRANCE', 0.2]], GREEN, WHITE, 0.75), f2 = signFace([[num || '', 0.4], [dir || '', 0.15]], WHITE, BLACK, 1.0), f3 = signFace([['↙', 0.35]], WHITE, BLACK, 0.6);   // (SEEN.md A: a white panel, a down-left arrow — towards the ramp's lane beside the post)
        let y = top - f1.h / 2; face(f1, x - uz * 0.0, y, z); y -= f1.h / 2 + 0.05 + f2.h / 2; if (num) { face(f2, x, y, z); y -= f2.h / 2 + 0.05 + f3.h / 2; } face(f3, x, y, z);
      } else if (kind === 1) {                                                       // an overhead panel on one post, its arm over the outer lanes (SEEN.md D)
        const [tab, dest, num, adv, dist, sd] = W_, side = sd === 'side:left' ? -1 : 1, lx = uz * side, lz = -ux * side;   // (l: from the post towards the lanes)
        const base = Math.min(0, h), clear = h + 5.5, f = signFace([[dest || '', 0.4]].concat(num ? [[num, 0.4]] : []).concat([[side > 0 ? '↗' : '↖', 0.45]]), GREEN, WHITE, num ? 2.6 : 2.1);
        const ft = signFace([[tab, 0.3]], GREEN, WHITE, 0.6), a_ = adv.slice(4), fa = a_ ? signFace([[a_, 0.4], [dist, 0.3]], GREEN, WHITE, 1.9) : null;
        const off = armc / 100, d1 = off + 1.83, d2 = d1 + f.w / 2 + 0.6 + (fa ? fa.w / 2 : 0), arm = (fa ? d2 + fa.w / 2 : d1 + f.w / 2) + 0.3;
        box(x, (base + clear + 3.2) / 2, z, 0.5, clear + 3.2 - base, 0.5, yaw);
        box(x + lx * arm / 2, clear + 2.9, z + lz * arm / 2, 0.3, 0.3, arm, Math.atan2(lx, lz));
        box(x + lx * arm / 2, clear + 0.4, z + lz * arm / 2, 0.2, 0.2, arm, Math.atan2(lx, lz));
        face(f, x + lx * d1, clear + f.h / 2, z + lz * d1, 0.2); face(ft, x + lx * (d1 + f.w / 2 - ft.w / 2), clear + f.h + ft.h / 2 + 0.02, z + lz * (d1 + f.w / 2 - ft.w / 2), 0.2);
        if (fa) face(fa, x + lx * d2, clear + 0.2 + fa.h / 2, z + lz * d2, 0.2);
      } else {                                                                       // the gore's EXIT panel
        const [w0, ref] = W_, f = signFace([['EXIT', 0.25]].concat(ref ? [[ref, 0.2]] : []), GREEN, WHITE, ref ? 0.9 : 0.6);
        box(x, h + 1.2, z, 0.08, 2.4, 0.08, yaw); face(f, x, h + 2.1 + f.h / 2, z);   // (xsec5: at its height — the paved gore's, or the ground's 0 —, as world.py writes it)
      }
    }
  }
  function raise(t) {
    const d = t.data, grp = new THREE.Group(); grp.position.set(t.i * T, 0, t.j * T); grp.name = `tile ${t.i} ${t.j}`; grp.matrixAutoUpdate = false; grp.updateMatrix();
    const add = (key, mat, cast, recv, uv) => { if (!d[key].n) return null; const m = new THREE.Mesh(geoOf(d[key], uv), mat); m.castShadow = cast; m.receiveShadow = recv; m.matrixAutoUpdate = false; m.name = key; if (d[key].fine) { const g = new THREE.BufferGeometry(); for (const q in m.geometry.attributes) g.setAttribute(q, m.geometry.attributes[q]); g.boundingSphere = m.geometry.boundingSphere; g.setDrawRange(d[key].fine, Infinity); m.geometry.setDrawRange(0, d[key].fine); const f = new THREE.Mesh(g, mat); f.receiveShadow = recv; f.matrixAutoUpdate = false; f.visible = false; f.name = 'fine ' + key; grp.add(f); (t.fine || (t.fine = [])).push(f); } grp.add(m);   /* (the same numbers on the card, drawn in two pieces: the small things throw no shadow) */ t.bytes += d[key].pos.byteLength + d[key].nor.byteLength + d[key].col.byteLength + (d[key].uv ? d[key].uv.byteLength : 0); return m; };
    t.bytes = 0;
    add('plain', M.flat, true, true); t.road = add('road', M.road, false, true, true); t.marks = add('marks', M.marks, false, true);
    t.conc = add('conc', M.conc, true, true, true); if (o.wet) { pave(t.road, 0); pave(t.conc, 1); } add('walls', M.walls, true, true, true);
    t.shops = add('shops', M.shops, false, false); if (t.shops) t.shops.visible = night;
    if (d.green) { const g = t.green = add('green', LEAF, true, true, true); if (g) { const n = g.geometry.attributes.position.count; g.geometry.setAttribute('sway', new THREE.BufferAttribute(new Uint8Array(n), 1)); t.bytes += n; } }   // (w28: hedges and ivy walls, on the plants' material; they stand still in the wind)
    { const w = add('wires', M.wire, true, true); if (w) { w.geometry.setAttribute('wire', new THREE.BufferAttribute(d.wires.way, 4)); t.bytes += d.wires.way.byteLength; t.wires = w; } }
    const inst = (geo, mat, n, each, cast) => { if (!n) return null; const m = new THREE.InstancedMesh(geo, mat, n); for (let k = 0; k < n; k++) { each(k); dummy.updateMatrix(); m.setMatrixAt(k, dummy.matrix); } m.castShadow = cast; m.receiveShadow = false; m.matrixAutoUpdate = false; m.frustumCulled = true; m.computeBoundingSphere(); grp.add(m); return m; };
    const tr = d.trees, nt = tr.length / 6;                                        // each: x, z, its crown's radius, its turn, how squat it is, its tint (0…15) + 16 × its kind
    t.treeAt = W ? k => { const s = tr[6 * k + 2]; dummy.position.set(tr[6 * k], 0, tr[6 * k + 1]); dummy.scale.set((k * 7919) & 2 ? -s : s, s * tr[6 * k + 4], s); dummy.rotation.set(0, 0, 0); }          // (every other one the wrong way round, as in a glass)
      : k => { const s = tr[6 * k + 2], B = BLOBS[(tr[6 * k + 5] >> 4) & 15]; dummy.position.set(tr[6 * k], 0, tr[6 * k + 1]); dummy.scale.set(s * B[0], s * tr[6 * k + 4] * B[1], s * B[2]); dummy.rotation.set(0, tr[6 * k + 3], 0); };
    if (!W) t.trees = inst(G.treeLo, LEAF, nt, t.treeAt, true);
    if (t.trees) { for (let k = 0; k < nt; k++) t.trees.setColorAt(k, col.copy(TREE_TINT[tr[6 * k + 5] & 15]).multiply(FAR[(tr[6 * k + 5] >> 4) & 15])); t.trees.name = 'trees'; t.treeData = tr; }
    const pa = d.palms, np = pa.length / 6;                                         // each: x, z, its height, its turn, its lean, its kind (run 4: 0 fan, 1 queen)
    t.palmAt = k => { dummy.position.set(pa[6 * k], 0, pa[6 * k + 1]); dummy.scale.set(1, pa[6 * k + 2], 1); dummy.rotation.set(0, pa[6 * k + 3], pa[6 * k + 4] * 0.08); };
    t.palms = inst(G.palm, M.palm, np, t.palmAt, true);
    if (W && nt + np) {                                                               // (its trees and its palms' heads, each a picture turned to the eye: one mesh)
      const m = t.trees = W.cards(nt + np); t.treeData = tr; t.palmData = pa; m.name = 'trees'; m.geometry.boundingSphere = new THREE.Sphere(new THREE.Vector3(0, 2.4, 0), 3.4);
      for (let k = 0; k < nt; k++) { t.treeAt(k); dummy.updateMatrix(); m.setMatrixAt(k, dummy.matrix); m.setColorAt(k, TREE_TINT[tr[6 * k + 5] & 15]); m.kinds[k] = (tr[6 * k + 5] >> 4) & 15; }
      for (let k = 0; k < np; k++) { m.kinds[nt + k] = TREE_KINDS.length + headAt(t, k, 0, 0); m.setMatrixAt(nt + k, dummy.matrix); m.setColorAt(nt + k, TREE_TINT[0]); }
      m.computeBoundingSphere(); grp.add(m);
    }
    if (t.palms) { t.palms.name = 'palms'; t.palmData = pa; }
    nearAt.dirty = true; if (zoned.has(t.i + '_' + t.j)) solids.set(t.i, t.j, solidsOf(d)); t.gates = d.gates; t.cuts = d.cuts;
    const cr = d.cars, nc = cr.length / 4, carAt = k => { dummy.position.set(cr[4 * k], 0, cr[4 * k + 1]); dummy.scale.set(1, 1, 1); dummy.rotation.set(0, -Math.PI / 2 - cr[4 * k + 2], 0); };
    t.cars = inst(G.carLo, M.car, nc, carAt, false);
    if (t.cars) { for (let k = 0; k < nc; k++) t.cars.setColorAt(k, CAR_TINT[cr[4 * k + 3] % CAR_TINT.length]); t.cars.name = 'parked cars'; }
    // (round 9, sides; A3) and the four kinds' plain shapes, for those near the eye (refreshCars says which)
    t.carKinds = Array.from({ length: nc }, (_, k) => carKindAt(cr[4 * k], cr[4 * k + 1]));
    t.carsNear = [0, 1, 2, 3].map(kind => { const ks = []; t.carKinds.forEach((q, k) => { if (q === kind) ks.push(k); }); const m = inst(G.carMid[kind], M.car, ks.length, q => carAt(ks[q]), true); if (m) { ks.forEach((k, q) => m.setColorAt(q, CAR_TINT[cr[4 * k + 3] % CAR_TINT.length])); m.name = 'parked cars near'; m.count = 0; m.visible = false; } return m; });
    if (nc) { t.carData = cr; t.carAt = carAt; carsAt.x = 1e9; } t.tr = d.tr || null; t.tx = d.tx || null;
    const sp = d.stops, ns = sp.length / 4;
    const stops = inst(G.stop, M.stop, ns, k => { dummy.position.set(sp[4 * k], sp[4 * k + 1], sp[4 * k + 2]); dummy.scale.set(1, 1, 1); dummy.rotation.set(0, Math.PI / 2 - sp[4 * k + 3], 0); }, false);
    if (stops) stops.name = 'stop signs';
    const hd = d.heads, nh = hd.length / 7;
    t.heads = inst(G.lamp, M.lamp, nh, k => { dummy.position.set(hd[7 * k], hd[7 * k + 1], hd[7 * k + 2]); dummy.scale.set(1, 1, 1); dummy.rotation.set(0, -Math.PI / 2 - hd[7 * k + 3], 0); }, false);
    if (t.heads) { t.heads.name = 'signal lamps'; for (let k = 0; k < nh; k++) t.heads.setColorAt(k, col.set('#111')); t.headData = hd; t.sigKey = ''; }
    const bl = d.blades || [], nb = bl.length / 5;                                  // street-name blades on the mast arms: the cross street's words, white on green, both faces
    for (let k = 0; k < nb; k++) {
      const words = (d.sn || [])[bl[5 * k + 4]]; if (!words) continue;
      const b = bladeOf(words), a = bl[5 * k + 3], ux = Math.cos(a), uz = Math.sin(a);
      for (const back of [0, 1]) {
        const m = new THREE.Mesh(new THREE.PlaneGeometry(b.w, 0.46), b.mat); m.name = 'street-name blade';
        m.position.set(bl[5 * k] + (back ? 0.02 : -0.02) * ux, bl[5 * k + 1], bl[5 * k + 2] + (back ? 0.02 : -0.02) * uz);
        m.rotation.set(0, Math.atan2(-ux, -uz) + (back ? Math.PI : 0), 0); m.matrixAutoUpdate = false; m.updateMatrix(); m.visible = false; grp.add(m); (t.blades || (t.blades = [])).push(m);
      }
    }
    if (d.fs && d.fs.length) { taking = []; freewaySigns(grp, d.fs); t.faces = taking; taking = null; }
    const lp = d.lamps, nl = lp.length / 3;
    t.glow = inst(G.glow, M.glow, nl, k => { dummy.position.set(lp[3 * k], lp[3 * k + 1], lp[3 * k + 2]); dummy.scale.set(1, 1, 1); dummy.rotation.set(0, 0, 0); }, false);
    t.lampHue = new Uint8Array(nl); t.lamps = lp; t.pools = d.pools || []; t.poolHue = new Uint8Array(t.pools.length / 5); for (let k = 0, h = d.tints || []; k < h.length; k += 3) (h[k] ? t.poolHue : t.lampHue)[h[k + 1]] = h[k + 2]; litAt.dirty = true;
    if (t.glow) { t.glow.name = 'street lamps'; t.glow.visible = night; for (let k = 0; k < nl; k++) t.glow.setColorAt(k, HUES[t.lampHue[k]].lamp); }
    t.worn = add('worn', M.worn, false, false, true); if (t.worn) t.worn.renderOrder = 1;
    const tl = d.tlamps || [], ntl = tl.length / 4;                                  // a tunnel's lamps (tilework.js): amber, lit day and night (SEEN.md B)
    const tlm = inst(G.tlamp, M.tlamp, ntl, k => { dummy.position.set(tl[4 * k], tl[4 * k + 1], tl[4 * k + 2]); dummy.scale.set(1, 1, 1); dummy.rotation.set(0, -tl[4 * k + 3], 0); }, false);
    if (tlm) tlm.name = 'tunnel lamps';
    grp.traverse(m => { if (m.isMesh) m.updateMatrixWorld(true); });
    grp.updateMatrixWorld(true);
    t.group = grp; t.tris = d.tris; t.data = null; t.state = 'live'; root.add(grp);
    st.live++; st.tris += t.tris; st.bytes += t.bytes;
  }
  function drop(key, t) {
    if (t.group) { root.remove(t.group); t.group.traverse(m => { if ((m.isMesh || m.isPoints) && m.geometry && !Object.values(G).includes(m.geometry)) m.geometry.dispose(); if (m.isInstancedMesh) m.dispose(); }); st.live--; st.tris -= t.tris; st.bytes -= t.bytes; st.dropped++; }
    letFacesGo(t.faces); t.faces = null; solids.drop(t.i, t.j);
    t.state = 'gone'; tiles.delete(key); nearAt.dirty = litAt.dirty = true;
  }
  const built = (t, data) => { t.data = data; t.state = 'built'; ready.push(t); st.built++; st.msSum += data.ms; st.msMax = Math.max(st.msMax, data.ms); };
  function want(i, j) {
    const key = i + '_' + j; if (!have.has(key) || tiles.has(key)) return;
    const t = { state: 'loading', i, j }; tiles.set(key, t);
    if (own) { try { built(t, direct.build(own[key]).tile); } catch (e) { t.state = 'failed'; st.failed++; if (o.onError) o.onError(key, e); else throw e; } return; }
    fetch(o.base + key + '.json').then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); })
      .then(text => { st.fetched++; if (t.state !== 'loading') return null; return buildOff(layered(key, text), zoned.has(key)); })
      .then(data => { if (data && t.state === 'loading') built(t, data); })
      .catch(e => { t.state = 'failed'; st.failed++; if (o.onError) o.onError(key, e); });
  }
  /** the square built anew for the date it is now; the one that stands stays till the other is there */
  function renew(key) {
    const was = tiles.get(key); if (!was) return; const { i, j } = was;
    if (was.state !== 'live') { if (was.state === 'built') ready.splice(ready.indexOf(was), 1); was.state = 'gone'; tiles.delete(key); return; }   // (still on its way: asked for again, as of now)
    const t = { state: 'loading', i, j }; later.set(key, t);
    fetch(o.base + key + '.json').then(r => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.text(); }).then(text => (later.get(key) === t ? buildOff(layered(key, text), zoned.has(key)) : null))
      .then(data => { if (!data || later.get(key) !== t) return; later.delete(key); const old = tiles.get(key); if (!old) return; if (old.state === 'live') drop(key, old); else return; tiles.set(key, t); built(t, data); ready.splice(ready.indexOf(t), 1); raise(t); })
      .catch(e => { if (later.get(key) === t) later.delete(key); if (o.onError) o.onError(key, e); });
  }
  function paintSignals(t) {
    const hd = t.headData, n = hd.length / 7; let key = '';
    for (let k = 0; k < n; k += 3) key += signalState(hd[7 * k + 5], hd[7 * k + 4], time);
    if (key === t.sigKey) return; t.sigKey = key;
    for (let k = 0; k < n; k++) {
      const s = signalState(hd[7 * k + 5], hd[7 * k + 4], time), lampOf = hd[7 * k + 6];            // 0 the red lamp, 1 yellow, 2 green
      const on = (lampOf === 0 && s === 0) || (lampOf === 1 && s === 1) || (lampOf === 2 && s === 2);
      t.heads.setColorAt(k, col.set(on ? ['#ff2a1c', '#ffb81c', '#2dff7a'][lampOf] : ['#3a0d0a', '#3a2c08', '#0a3418'][lampOf]));
    }
    t.heads.instanceColor.needsUpdate = true;
  }

  /* the street lamps after dark: the light under those within LIT_NEAR of the eye, and the bright point each one is as far as the squares go — one draw call each, for all the squares together */
  const LIT_NEAR = 330, litAt = { x: 1e9, z: 1e9, dirty: true }, col3 = new THREE.Color();
  const pools = new THREE.InstancedMesh(G.pool, M.pool, 640); pools.count = 0; pools.visible = false; pools.frustumCulled = false; pools.matrixAutoUpdate = false; pools.renderOrder = 2; pools.name = 'street lamps’ light'; pools.setColorAt(0, col.setScalar(1)); root.add(pools); const lightMap = o.sparks ? lampMap(o.renderer, scene, pools, '#ffcf8c') : null;
  const glare = new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(3 * 6000), 3).setUsage(THREE.DynamicDrawUsage)).setAttribute('color', new THREE.BufferAttribute(new Float32Array(3 * 6000), 3).setUsage(THREE.DynamicDrawUsage)), M.glare); glare.visible = false; glare.frustumCulled = false; glare.matrixAutoUpdate = false; glare.renderOrder = 4; glare.name = 'street lamps’ glare'; root.add(glare);
  function refreshLit(x, z) {
    glare.visible = pools.visible = night; if (lightMap) lampsOn(night); if (!night) return; if (shine) { listStanding(x, z); stale = true; } litAt.x = x; litAt.z = z; litAt.dirty = false; const P = glare.geometry.attributes.position, K = glare.geometry.attributes.color, near = Math.min(LIT_NEAR, FLAT); let n = 0, m = 0;
    for (const t of tiles.values()) {
      if (t.state !== 'live' || !t.lamps) continue; const ox = t.i * T, oz = t.j * T, L = t.lamps, Q = t.pools;
      for (let k = 0; k < L.length && n < P.count; k += 3) if (Math.hypot(ox + L[k] - x, oz + L[k + 2] - z) < 1.6 * FLAT) { const h = HUES[t.lampHue[k / 3]].glare; K.setXYZ(n, h.r, h.g, h.b); P.setXYZ(n++, ox + L[k], L[k + 1], oz + L[k + 2]); }
      for (let k = 0; k < Q.length && m < 640; k += 5) if (Math.hypot(ox + Q[k] - x, oz + Q[k + 2] - z) < near) { dummy.position.set(ox + Q[k], Q[k + 1] + 0.17, oz + Q[k + 2]); dummy.scale.set(Q[k + 3], 1, Q[k + 3]); dummy.rotation.set(0, 0, 0); dummy.updateMatrix(); pools.setMatrixAt(m, dummy.matrix); pools.setColorAt(m++, col3.copy(HUES[t.poolHue[k / 5]].pool).multiplyScalar(Q[k + 4])); }
    }
    glare.geometry.setDrawRange(0, n); for (const q of [P, K]) { q.clearUpdateRanges(); q.addUpdateRange(0, 3 * n); q.needsUpdate = true; } pools.count = m; pools.instanceMatrix.needsUpdate = true; pools.instanceColor.needsUpdate = true; if (lightMap) lightMap(x, z);
  }

  /* a wet road after dark (wet.js): every light within SHINE of the eye stands in it a second time. What stands still is listed when the lamps' light is; the signals change, the cars move: each frame */
  const SHINE = 190, shine = o.wet ? streaks(root, 700, 'lights on the wet road') : null, laid = o.wet ? paving(o.renderer, scene) : null, stand = []; let stale = true;
  const POOLED = M.pool.color.clone(), SIGNAL = [[0.9, 0.06, 0.03], [0.85, 0.5, 0.05], [0.03, 0.8, 0.4]];
  function listStanding(x, z) {
    stand.length = 0; for (const t of tiles.values()) {
      if (t.state !== 'live' || !t.lamps) continue; const ox = t.i * T, oz = t.j * T, L = t.lamps, Q = t.pools;
      for (let k = 0; k < L.length; k += 3) {
        const a = ox + L[k], c = oz + L[k + 2]; if (Math.hypot(a - x, c - z) > SHINE + 40) continue;
        let low = 0, b = 9; for (let q = 0; q < Q.length; q += 5) { const d = Math.hypot(Q[q] - L[k], Q[q + 2] - L[k + 2]); if (d < b) { b = d; low = Q[q + 1]; } } stand.push(a, L[k + 1], c, low, t.lampHue[k / 3]);
      }
    }
  }
  /* what burns as the eye has it at night, from however far: a bright point with a little glare round it — the signals' lamps and the cars' (the street lamps have theirs above). One draw call for all */
  const SPARKS = 700, FAR_ON = 420, spark = o.sparks ? new THREE.Points(new THREE.BufferGeometry().setAttribute('position', new THREE.BufferAttribute(new Float32Array(3 * SPARKS), 3).setUsage(THREE.DynamicDrawUsage)).setAttribute('color', new THREE.BufferAttribute(new Float32Array(3 * SPARKS), 3).setUsage(THREE.DynamicDrawUsage)).setAttribute('big', new THREE.BufferAttribute(new Float32Array(SPARKS), 1).setUsage(THREE.DynamicDrawUsage)), glareMaterial(true)) : null;
  if (spark) { spark.visible = spark.frustumCulled = spark.matrixAutoUpdate = false; spark.renderOrder = 4; spark.name = 'lamps’ glare'; root.add(spark); }
  function lightsOn(x, z, low, cars) {
    const wet = shine && WET.uWet.value > 0, A = spark && spark.geometry.attributes; let n = 0;
    const same = (l, d) => Math.abs(l - low) < 1.2 + 0.06 * d;                     // (a light over another road than his, a bridge's or the street under it, is not in the one he is on)
    const each = (a, y, c, l, r, g, b, broad, d) => {
      if (spark && n < SPARKS) { const t = 0.3 / Math.max(d, 1); A.position.setXYZ(n, a + (x - a) * t, y, c + (z - c) * t); A.color.setXYZ(n, r, g, b); A.big.setX(n++, broad < 0.3 ? 0.34 : 0.3 + 0.2 * broad); }
      if (wet && d < SHINE && same(l, d)) shine.put(a, y, c, l, r, g, b, broad);
    };
    if (wet) { laid.look(x, z, low, stale); stale = false; shine.begin(x, z); WET.uWetLow.value = low; for (let k = 0; k < stand.length; k += 5) { const d = Math.hypot(stand[k] - x, stand[k + 2] - z); if (d < SHINE && same(stand[k + 3], d)) shine.put(stand[k], stand[k + 1], stand[k + 2], stand[k + 3], ...HUES[stand[k + 4]].wet, 0.5); } }
    for (const t of tiles.values()) {
      if (t.state !== 'live' || !t.headData || !t.heads || !t.heads.visible) continue; const hd = t.headData, ox = t.i * T, oz = t.j * T;
      for (let k = 0; k < hd.length; k += 7) {
        const a = ox + hd[k], c = oz + hd[k + 2], l = hd[k + 6], d = Math.hypot(a - x, c - z); if (d > FAR_ON || (x - a) * Math.cos(hd[k + 3]) + (z - c) * Math.sin(hd[k + 3]) > -0.1 * d) continue;
        if (signalState(hd[k + 5], hd[k + 4], time) === l) each(a, hd[k + 1], c, 0, ...SIGNAL[l], 0.26, d);
      }
    }
    if (cars.length) fleet.lights(cars, x, z, FAR_ON, each); if (wet) shine.end(); else if (shine) shine.mesh.visible = false;
    if (spark) { spark.visible = n > 0; spark.geometry.setDrawRange(0, n); for (const k of ['position', 'color', 'big']) { const q = A[k]; q.clearUpdateRanges(); q.addUpdateRange(0, q.itemSize * n); q.needsUpdate = true; } }
  }

  if (own) { for (const { i, j } of have.values()) want(i, j); while (ready.length) raise(ready.shift()); }

  return {
    /** call every frame with where the eye is and the world's own clock */
    update(x, z, now) {
      if (o.renderer) o.renderer.getDrawingBufferSize(screen_.value);
      time = now; plantTime.value = now;
      const ci = Math.floor(x / T), cj = Math.floor(z / T);
      const order = []; for (let di = -KEEP; di <= KEEP; di++) for (let dj = -KEEP; dj <= KEEP; dj++) order.push([Math.abs(di) + Math.abs(dj), ci + di, cj + dj]);
      order.sort((a, b) => a[0] - b[0]); let asked = 0;
      for (const [, i, j] of order) { if (asked >= 3) break; const key = i + '_' + j; if (have.has(key) && !tiles.has(key)) { want(i, j); asked++; } }
      for (const [key, t] of tiles) if (Math.abs(t.i - ci) > DROP || Math.abs(t.j - cj) > DROP) { if (t.state === 'built') { const k = ready.indexOf(t); if (k >= 0) ready.splice(k, 1); } drop(key, t); }
      if (ready.length) { ready.sort((a, b) => Math.hypot(a.i * T + 250 - x, a.j * T + 250 - z) - Math.hypot(b.i * T + 250 - x, b.j * T + 250 - z)); raise(ready.shift()); }
      const sig = Math.floor(now * 2);
      for (const t of tiles.values()) {
        if (t.state !== 'live') continue;
        if (!own) { t.group.visible = Math.abs(t.i - ci) <= KEEP && Math.abs(t.j - cj) <= KEEP; if (!t.group.visible) continue; }   // (1/1/2027: held a square longer than it is asked for, so that a step back and forth over an edge brings nothing anew — but drawn as from a fresh start: what lies that far off is far.js's. Up to twenty-four squares more had been drawn after a drive than on arriving)
        const dx = Math.max(t.i * T - x, 0, x - (t.i + 1) * T), dz = Math.max(t.j * T - z, 0, z - (t.j + 1) * T), d = Math.hypot(dx, dz);
        if (t.fine) for (const m of t.fine) m.visible = d < FINE;
        if (t.marks) t.marks.visible = d < Math.min(330, FLAT); if (t.wires) t.wires.visible = d < 440; if (t.green) t.green.visible = d < 520;   // (from there on a wire has thinned away, and a shrub on a freeway's bank is two points of the bank's own colour)
        if (FLAT < Infinity) { if (t.road) t.road.visible = d < FLAT; if (t.conc) t.conc.visible = d < FLAT; }
        if (t.glow) t.glow.visible = night && d < Math.min(300, 1.6 * FLAT); if (t.worn) t.worn.visible = d < Math.min(150, FLAT);
        if (t.trees && !W) { const g = d < 140 ? G.treeHi : d < 420 ? G.treeLo : G.treeDot;   /* (a crown four hundred metres off is some ten points wide) */ if (t.trees.geometry !== g) t.trees.geometry = g; }
        if (t.cars) { t.cars.visible = d < Math.min(620, 1.4 * FLAT) && t.cars.count > 0; const g = d < 160 ? G.carLo : G.carFar; if (t.cars.geometry !== g) t.cars.geometry = g; }
        if (t.heads) { t.heads.visible = d < 420; if (sig !== lastSig && d < 420) paintSignals(t); }
      }
      lastSig = sig;
      if (nearAt.dirty || Math.hypot(x - nearAt.x, z - nearAt.z) > 6) refreshNear(x, z);
      if (Math.hypot(x - carsAt.x, z - carsAt.z) > 4) refreshCars(x, z);
      if (night ? litAt.dirty || !glare.visible || Math.hypot(x - litAt.x, z - litAt.z) > 30 : glare.visible) refreshLit(x, z);
    },
    /** are the squares round this point all in place (for a start, or a tool that waits) */
    settled(x, z, reach = 1) {
      const ci = Math.floor(x / T), cj = Math.floor(z / T);
      for (let di = -reach; di <= reach; di++) for (let dj = -reach; dj <= reach; dj++) { const key = (ci + di) + '_' + (cj + dj); if (have.has(key) && (later.has(key) || !tiles.has(key) || (tiles.get(key).state !== 'live' && tiles.get(key).state !== 'failed'))) return false; }
      return true;
    },
    /** is every square that comes within r metres of this point in place (what is round him when a black lifts) */
    settledWithin(x, z, r) {
      const i0 = Math.floor((x - r) / T), i1 = Math.floor((x + r) / T), j0 = Math.floor((z - r) / T), j1 = Math.floor((z + r) / T);
      for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) {
        const key = i + '_' + j; if (!have.has(key)) continue;
        if (Math.hypot(Math.max(i * T - x, 0, x - (i + 1) * T), Math.max(j * T - z, 0, z - (j + 1) * T)) > r) continue;
        const t = tiles.get(key); if (!t || later.has(key) || (t.state !== 'live' && t.state !== 'failed')) return false;
      }
      return true;
    },
    /** the date shown: the squares held on which other layers hold then are built anew */
    setWhen(d) { const was = when; when = d; if (LY && was !== d) for (const key of LY.keys) if (tiles.has(key) && LY.say(key, was) !== LY.say(key, d)) renew(key); },
    /** how wet the roads are (0 dry, 1 just rained on) and the sky's light low over the road (a colour): wet.js */
    setWet(v, sheen) { if (!shine) return; WET.uWet.value = v; if (sheen) WET.uWetSky.value.set(sheen); M.pool.color.copy(POOLED).multiplyScalar(1 - 0.45 * v); if (!v) shine.mesh.visible = false; },
    /** what burns in the frame now: { strips: how many lights stand in the wet road, sparks: how many lamps are bright points, wet } (the tools) */
    lit: () => ({ strips: shine && shine.mesh.visible ? shine.mesh.geometry.instanceCount : 0, sparks: spark && spark.visible ? spark.geometry.drawRange.count : 0, wet: WET.uWet.value }),
    /** the brightest of the lights round the eye, on a wet evening (the drops on a car's glass catch them) */
    brightest: () => (shine && night ? shine.best : []),
    /** each frame, once the cars are where they are: what burns after dark, and stands in a wet road; low: the ground under the eye */
    gleam(x, z, low, cars) { if (night) lightsOn(x, z, low, cars); else { if (spark) spark.visible = false; if (shine) shine.mesh.visible = false; } },
    setNight(v) { night = v; M.walls.emissiveIntensity = v ? 0.5 : 0; for (const f of FACES.values()) f.mat.emissiveIntensity = v ? LIT : 0; for (const t of tiles.values()) { if (t.glow) t.glow.visible = v; if (t.shops) t.shops.visible = v; } },
    /** is that square there in full (far.js draws it otherwise) */
    whole: key => { const t = tiles.get(key); return !!t && t.state === 'live' && t.group.visible; },
    near: () => ({ trees: nearAt.trees, palms: nearAt.palms }),
    stats: () => ({ ...st, msAvg: st.built ? +(st.msSum / st.built).toFixed(1) : 0, waiting: ready.length, held: tiles.size, mb: +(st.bytes / 1048576).toFixed(1), worker: !!worker, signFaces: FACES.size, signFaceMB: +(faceBytes / 1048576).toFixed(2) }),
    materials: M, root, solids, treeShape: unitOf, fleet,
    /** (for the checks) the trees of a square held, as the page sets them: x, z in it, how wide, how it is turned, how tall for its width, its tint + 16 × its kind */
    treesOf: (i, j) => (tiles.get(i + '_' + j) || {}).treeData || null,
    /** … and its palms: x, z, how high, how it is turned, how it leans, its kind */
    palmsOf: (i, j) => (tiles.get(i + '_' + j) || {}).palmData || null,
    /** (A3) the lanes of the squares held: [[key, i, j, tr], …] (traffic.js) */
    lanes: () => { const out = []; for (const [key, t] of tiles) if (t.state === 'live' && t.tr) out.push([key, t.i, t.j, t.tr, t.tx]); return out; },
    /** (A1e) of the squares held: the gates drawn shut over a drive [{ x0, z0, x1, z1, kind }], and where a fence was cut at a way's edge [{ x, z, m, kind }] */
    gates: () => { const out = []; for (const t of tiles.values()) for (let k = 0, g = t.gates || []; k < g.length; k += 5) out.push({ x0: t.i * T + g[k], z0: t.j * T + g[k + 1], x1: t.i * T + g[k + 2], z1: t.j * T + g[k + 3], kind: g[k + 4] }); return out; },
    cuts: () => { const out = []; for (const t of tiles.values()) for (let k = 0, g = t.cuts || []; k < g.length; k += 4) out.push({ x: t.i * T + g[k], z: t.j * T + g[k + 1], m: g[k + 2], kind: g[k + 3] }); return out; },
  };
}
