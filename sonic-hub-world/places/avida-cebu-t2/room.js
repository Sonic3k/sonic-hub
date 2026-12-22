/* The studio's shell: the walls of cream roller-painted plaster, the floor of vinyl boards laid across the room, the
   ceiling with the beam along the left wall and the box it ends in, the column by the window, the soffit across the
   window wall; the window in its aluminium frame; the air conditioner in its opening, its cord and socket; the
   curtains' chrome rod (the curtains themselves are cloth: linen.js); the corridor along the right wall with the door
   out at its end and the bathroom's door on its side; the switch; the lamp of six woven shades and the round light.
   Numbers from plan.js; the materials of one build are made in mats() (when the room is built, not when this file is
   read). */
import * as THREE from 'three';
import { M, canvasTex, rng } from '../../engine/tex.js';
import * as P from './plan.js';
import { part } from '../../engine/kit.js';
import { rbox, soft, tube, lathe, card, normalTex, plate, hexa, named, waves } from './shapes.js';

const { W, H, LEFT, DK, DD, WALL: T, CORR, COL, BEAM, BOX, SOFFIT, WIN, AC, OUTLET, SWITCH, ROD, DOOR, BATH, MAT, LAMP, LAMP_Y, SHADES, FLUSH, ALARM, KITCHEN: K } = P;

/* the floor: vinyl boards 18.5 cm wide and 94 cm long laid ACROSS the room, each row's ends half a board on from the last (seen from above, five of his pictures put
   straight and laid on one another: IMG_4521 to IMG_4527): `z` where a row begins, `x` where a board begins in it and in the next. `tone`: how much lighter or darker (in hundredths)
   each board is than the rest, read off the same pictures, from the fourth row by the bed's foot (−3) to the tenth: three boards a row, null where none of them shows it */
const BOARDS = { w: 0.1852, l: 0.937, z: 2.806, x: [0.863, 1.327], first: -3, tone: [[-1,-7,-5], [0,-10,-4], [1,-1,-5], [8,4,-8], [1,8,-5], [0,7,-5], [0,-2,6], [null,6,-6], [2,-1,3], [null,3,-6], [3,6,null], [null,3,6], [5,-4,null]] };

/** eight boards of it, one under the other: a grain along them as fine as linen, ends and sides hardly showing · 0.937 m (x) × 8 boards */
function vinylTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    const n = 8, bh = h / n, base = [189, 163, 126];
    for (let i = 0; i < n; i++) {
      const Q = rng(100 + i * 7), y0 = i * bh; g.save(); g.beginPath(); g.rect(0, y0, w, bh); g.clip(); g.fillStyle = `rgb(${base})`; g.fillRect(0, y0, w, bh);
      for (let q = 0; q < 7; q++) { const x = Q() * w, y = y0 + Q() * bh, rx = 90 + Q() * 260, c = Q() < 0.5 ? '96,74,40' : '255,238,200', a = 0.03 + Q() * 0.035; g.save(); g.translate(x, y); g.scale(rx, 14 + Q() * 34); const gr = g.createRadialGradient(0, 0, 0, 0, 0, 1); gr.addColorStop(0, `rgba(${c},${a})`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.fillRect(-1, -1, 2, 2); g.restore(); }          // (paler and darker clouds in a board)
      for (let q = 0; q < 2100; q++) { const d = Q() < 0.56, l = 3 + Q() * Q() * 34, x = -20 + Q() * (w + 20); g.fillStyle = `rgba(${d ? '104,78,42' : '250,232,194'},${(0.03 + Q() * 0.07).toFixed(3)})`; g.fillRect(x, y0 + Q() * bh, l, 0.8 + Q() * 0.5); }          // the grain: flecks as thin as a thread, close as linen (IMG_4523, IMG_4526)
      for (let q = 0; q < 210; q++) { const d = Q() < 0.6, l = 60 + Q() * 330; g.fillStyle = `rgba(${d ? '100,76,40' : '252,236,202'},${(0.03 + Q() * 0.06).toFixed(3)})`; g.fillRect(-60 + Q() * (w + 60), y0 + Q() * bh, l, 0.9 + Q() * 1.1); }          // and longer lines in it
      g.fillStyle = 'rgba(80,58,30,0.17)'; g.fillRect(0, y0, 1.2, bh); g.fillStyle = 'rgba(80,58,30,0.16)'; g.fillRect(0, y0, w, 1.2); g.fillStyle = 'rgba(255,240,210,0.07)'; g.fillRect(0, y0 + bh - 1.2, w, 1.2);
      g.restore();
    }
  }, { aniso: 16 });
}
/** the boards themselves, each with its own tone */
function layFloor(b, m) {
  const { w, l, z, x, first, tone } = BOARDS, R = rng(61), P = [], N = [], U = [], C = [], I = [];
  for (let r = Math.floor((-T - z) / w); z + r * w < DD + T; r++) for (let c = -2; c < 4; c++) {
    const x0 = Math.max(-T, x[r & 1] + c * l), x1 = Math.min(W + T, x[r & 1] + (c + 1) * l), q = R(), q2 = R(), q3 = R(), seen = (tone[r - first] || [])[c + 1], f = Math.exp((seen ?? (q + q2 + q3 - 1.55) * 9) / 100); if (x1 <= x0) continue;
    const k = Math.floor(R() * 8), turn = R() < 0.5, u = X => { const t = (X - x[r & 1]) / l - c; return turn ? 1 - t : t; }, v0 = (k + 0.004) / 8, v1 = (k + 0.996) / 8, o = P.length / 3, warm = (R() - 0.5) * 0.012;
    P.push(x0, 0, z + r * w, x1, 0, z + r * w, x0, 0, z + (r + 1) * w, x1, 0, z + (r + 1) * w); U.push(u(x0), v1, u(x1), v1, u(x0), v0, u(x1), v0); for (let i = 0; i < 4; i++) { N.push(0, 1, 0); C.push(f * (1 + warm), f, f * (1 - warm)); } I.push(o, o + 2, o + 1, o + 1, o + 2, o + 3);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 3)); g.setIndex(I); b.geo(m.floor, g, { cast: false });
}

/** the air conditioner's face (a Kolin of two dials): slats over two thirds of it, their right end on a curve; the
 *  outlet's louvres over the dark on the right, the dials under them (IMG_4537, IMG_4538) */
function acTex(shut) {
  return canvasTex(768, 512, (g, w, h) => {
    g.fillStyle = '#ece7db'; g.fillRect(0, 0, w, h);
    const gx = 26, gy = 36, gb = h - 62, edge = y => { const t = (y - gy) / (gb - gy); return w * 0.635 - 46 * Math.sin(Math.PI * Math.min(1, t * 1.05)); };
    for (let y = gy; y < gb; y += 14) {
      const e = edge(y);
      g.fillStyle = '#3f3a33'; g.fillRect(gx, y, e - gx, 6.5); g.fillStyle = '#f1ecdf'; g.fillRect(gx, y + 6.5, e - gx, 2.2); g.fillStyle = '#cdc7b8'; g.fillRect(gx, y + 11.5, e - gx, 2.5);
    }
    g.strokeStyle = 'rgba(110,104,92,0.6)'; g.lineWidth = 3; g.beginPath(); g.moveTo(w * 0.672, 0); g.lineTo(w * 0.672, h); g.stroke();
    const vx = w * 0.705, vw = w * 0.245, vy = 34, vh = h * 0.56;
    g.fillStyle = '#12151b'; g.beginPath(); g.roundRect(vx, vy, vw, vh, 10); g.fill();
    for (let k = 1; k < 10; k++) { const y = vy + vh * k / 10; g.fillStyle = '#d6d2c5'; g.fillRect(vx + 4, y - 4, vw - 8, 5); g.fillStyle = 'rgba(255,255,255,0.35)'; g.fillRect(vx + 4, y - 4, vw - 8, 1.6); }
    g.fillStyle = 'rgba(120,140,170,0.16)'; for (let k = 1; k < 7; k++) g.fillRect(vx + vw * k / 7, vy + 4, 3, vh - 8);
    const px = w * 0.725, py = h * 0.68, pw = w * 0.215, ph = h * 0.2;
    if (shut) { g.strokeStyle = 'rgba(120,114,102,0.55)'; g.lineWidth = 2.5; g.strokeRect(w * 0.688, h * 0.645, w * 0.285, h * 0.275); g.fillStyle = 'rgba(255,255,255,0.14)'; g.fillRect(w * 0.69, h * 0.648, w * 0.28, 5); }          // (the lid shut over its dials: IMG_4526)
    else { g.fillStyle = '#a9aeb0'; g.beginPath(); g.roundRect(px, py, pw, ph, 8); g.fill(); g.fillStyle = '#1d2024'; g.fillRect(px + pw * 0.6, py + 8, 28, 16);
    for (const f of [0.27, 0.74]) { const cx = px + pw * f, cy = py + ph * 0.62; g.fillStyle = '#5c6063'; g.beginPath(); g.arc(cx, cy, 29, 0, 7); g.fill(); g.fillStyle = '#ddd9cd'; g.beginPath(); g.arc(cx, cy, 24, 0, 7); g.fill(); g.fillStyle = '#b8b3a6'; g.fillRect(cx - 5, cy - 23, 10, 46); } }
    g.fillStyle = '#4b4943'; for (const [x, t] of [[40, 26], [58, 17], [77, 26], [89, 17], [100, 17]]) g.fillRect(x, h - 18 - t, x === 58 ? 14 : 6, t);          // (its maker's name, as strokes)
    g.strokeStyle = 'rgba(90,84,72,0.5)'; g.lineWidth = 4; g.strokeRect(2, 2, w - 4, h - 4);
  }, { repeat: false });
}

/** the materials of one build */
export function mats(now) {
  /* dull: how rough it is to one who stands before it (its roughness is what one sees along it); shine: how much of what is round it a surface mirrors, beside what smooth plastic would (lit.js); a painted wall has only a trace of gloss
     over its plaster (IMG_4538: the window lies in the right wall as one soft patch, its edges still there), a ceiling none */
  const std = ({ shine = 1, dull = 0, ...o }) => { const c = new THREE.MeshStandardMaterial(o); if (shine !== 1) c.userData.shine = shine; if (dull) c.userData.dull = dull; return c; }, n = s => new THREE.Vector2(s, s);
  /* plaster under a roller: bumps of a few millimetres, wider than high, and the long faint tracks of the roller, which draw the window's gleam out in streaks (IMG_4538 at its right edge) · 0.36 m */
  const peel = normalTex(512, (g, w, h) => {
    const R = rng(9);
    for (let i = 0; i < 46; i++) { const x = R() * w, y = R() * h, a = 7 + R() * 13, l = 110 + R() * 190, c = R() < 0.5 ? '255,255,255' : '0,0,0', s = 0.12 + R() * 0.2; for (const dx of [0, w, -w]) for (const dy of [0, h, -h]) { g.save(); g.translate(x + dx, y + dy); g.scale(a, l); const q = g.createRadialGradient(0, 0, 0, 0, 0, 1); q.addColorStop(0, `rgba(${c},${s.toFixed(2)})`); q.addColorStop(1, `rgba(${c},0)`); g.fillStyle = q; g.fillRect(-1, -1, 2, 2); g.restore(); } }
    for (let i = 0; i < 15000; i++) { const x = R() * w, y = R() * h, r = 0.7 + R() * 1.1; const tilt = (R() - 0.5) * 0.7; g.fillStyle = `rgba(${R() < 0.5 ? '255,255,255' : '0,0,0'},${(0.1 + R() * 0.22).toFixed(2)})`; for (const dx of [0, w, -w]) for (const dy of [0, h, -h]) { if (x + dx < -8 || x + dx > w + 8 || y + dy < -8 || y + dy > h + 8) continue; g.beginPath(); g.ellipse(x + dx, y + dy, r * 2, r, tilt, 0, 7); g.fill(); } }
  }, 1.5, { blur: 1 }); peel.repeat.set(1.4, 1.4);
  const floor = std({ map: vinylTex(), vertexColors: true, roughness: 0.4, shine: 1.25 }); floor.userData.low = 0.5;
  const M_ = named({
    wall: std({ color: '#d8d0bf', roughness: 0.18, dull: 0.6, shine: 0.32, normalMap: peel, normalScale: n(0.18) }), ceil: std({ color: '#e5e2d9', roughness: 0.95, shine: 0 }), matt: std({ color: '#dad3c6', roughness: 0.6, shine: 0, normalMap: peel, normalScale: n(0.26) }), floor, under: M.plain('#8a7a60', 0.9),
    trim: M.plain('#a69d8c', 0.55), frame: M.plain('#b1b4b6', 0.38, 0.55), frameDark: M.plain('#3d4042', 0.5, 0.2), latch: M.plain('#b4b6b7', 0.35, 0.4),
    glass: (() => { const c = std({ color: '#000000', roughness: 0.02, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }); c.userData.noBake = true; return c; })(),          // (a pane only adds what it mirrors: at night the room stands in it, IMG_4527)
    acFace: std({ map: acTex(!now.plugged), roughness: 0.5 }), acBody: M.plain('#e2ddcf', 0.5), sleeve: M.plain('#cfc6b3', 0.6),
    rod: std({ color: '#e0e2e3', roughness: 0.2, metalness: 0.9, shine: 1.6 }), crystal: (() => { const c = std({ color: '#e6ecea', roughness: 0.05, transparent: true, opacity: 0.3, depthWrite: false }); c.userData.noBake = c.userData.noCast = true; return c; })(), gap: M.plain('#8d8779', 0.7), bracket: M.plain('#8f9294', 0.35, 0.8),
    door: std({ color: '#dcd5c7', roughness: 0.5, shine: 0.3 }), leaf: std({ color: '#dcd5c7', roughness: 0.42, shine: 0.6, normalMap: leafTex() }), steel: M.plain('#b7b4ac', 0.28, 0.9), white: M.plain('#ece8dd', 0.45), cord: M.plain(now.plugged ? '#d8d3c6' : '#a09a8d', 0.55), lead: M.plain('#a9a598', 0.6), black: M.plain('#29292b', 0.5),
    scratch: M.plain('#8f8471', 0.7), lampMetal: std({ map: brushedTex(), roughness: 0.5, shine: 0.7 }), wicker: M.plain('#e4d6ba', 0.7), phone: M.plain('#3b302a', 0.45), hall: (() => { const c = new THREE.MeshBasicMaterial({ map: hallTex(), toneMapped: false }); c.userData.noBake = c.userData.noCast = c.userData.noRecv = true; return c; })(), chip: M.plain('#efece4', 0.9), mark: (() => { const c = std({ map: markTex(), transparent: true, depthWrite: false, roughness: 0.6, shine: 0.3 }); c.userData.noBake = true; c.userData.noCast = true; c.userData.order = 1; return c; })(),
    braid: (() => { const t = braidTex(); return std({ map: t.map, normalMap: t.normal, roughness: 0.98, shine: 0 }); })(),
  });
  /* the evening he came the telephone took the walls darker beside the floor and the bed than on any other day (IMG_4523, IMG_4526 and IMG_4527 by a fifth, IMG_4522 not at all) */
  if (!now.lamp) for (const k of ['wall', 'ceil', 'matt']) { const c = M_[k].color; c.setRGB(c.r * 0.86, c.g * 0.87, c.b * 0.87); }
  return M_;
}

/** the lamp's paint: cream, brown brushed thinly over it along each bar and round the rose (IMG_4824) · U along the brush */
function brushedTex() {
  return canvasTex(512, 128, (g, w, h) => {
    const R = rng(77); g.fillStyle = '#c8b8a0'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 420; i++) { const y = R() * h, x = R() * w, l = 30 + R() * 230, dark = R() < 0.62; g.strokeStyle = `rgba(${dark ? '98,76,58' : '230,220,200'},${(0.06 + R() * (dark ? 0.26 : 0.2)).toFixed(3)})`; g.lineWidth = 0.5 + R() * 1.5; for (const o of [0, -w]) { g.beginPath(); g.moveTo(x + o, y); g.quadraticCurveTo(x + o + l / 2, y + (R() - 0.5) * 7, x + o + l, y + (R() - 0.5) * 6); g.stroke(); } }
  }, { aniso: 8 });
}

/** what shows through the gap of the door at night: a wall of the house's corridor in orange light, a door's mouldings on it (IMG_4523) · 3.4 × 2.5 m */
function hallTex() {
  return canvasTex(512, 384, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h); for (const [t, c] of [[0, '#d98d45'], [0.2, '#f0a75c'], [0.45, '#ffc47e'], [0.72, '#ffcd8a'], [0.93, '#f3b26a'], [1, '#b98550']]) gr.addColorStop(t, c); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    const px = w / 3.4, py = h / 2.5; for (const x0 of [0.35, 1.9]) { const X = x0 * px, W = 0.92 * px, Y = h - 2.1 * py; g.fillStyle = 'rgba(150,84,32,0.35)'; g.fillRect(X - 7, Y - 8, W + 14, 3); g.fillRect(X - 7, Y - 8, 3, h); g.fillRect(X + W + 4, Y - 8, 3, h); g.strokeStyle = 'rgba(160,92,38,0.45)'; g.lineWidth = 2; for (const [a, b, c, d] of [[0.12, 0.17, 0.3, 0.83], [0.5, 0.17, 0.3, 0.83], [0.12, 1.24, 0.3, 0.6], [0.5, 1.24, 0.3, 0.6]]) g.strokeRect(X + a * px, Y + b * py, c * px, d * py); }
  }, { repeat: false });
}

/** the way out's leaf, pressed in one piece: four panels let into it with a slope a thumb wide all round, the upper two rising towards the middle in an S (IMG_4523: they hardly show but
 *  where a slope looks at the light) · the whole leaf */
function leafTex() {
  const w = DOOR.x1 - DOOR.x0 - 0.006, X = 400, Y = 900, px = x => (x + w) / w * X, py = y => (1 - y / DOOR.h) * Y, deep = 13;
  return normalTex(X, g => {
    g.fillStyle = 'rgb(192,192,192)'; g.fillRect(0, 0, X, Y);
    for (const s of [-1, 1]) for (const low of [false, true]) for (let d = 0; d <= deep; d++) {
      const e = d / X * w - 0.012, p = -0.472 + s * (0.055 + e), q = -0.472 + s * (0.31 - e), c = Math.round(192 - 128 * Math.sin(d / deep * Math.PI / 2)); g.fillStyle = `rgb(${c},${c},${c})`; g.beginPath();
      if (low) for (const [x, y] of [[p, 0.257 + e], [p, 0.856 - e], [q, 0.856 - e], [q, 0.257 + e]]) g.lineTo(px(x), py(y));
      else { g.lineTo(px(p), py(1.085 + e)); for (let k = 0; k <= 16; k++) { const t = k / 16, a = Math.max(0, Math.min(1, (t - 0.22) / 0.62)); g.lineTo(px(p + (q - p) * t), py(1.93 - e - 0.1 * a * a * (3 - 2 * a) + 0.012 * Math.sin(Math.PI * Math.min(1, t * 3)))); } g.lineTo(px(q), py(1.085 + e)); }
      g.closePath(); g.fill();
    }
  }, 2.5, { h: Y, blur: 1 });
}
/** the braided mat: fine rows of slanting stitches along it, grey-white and brown strips mixed, greyer towards the room, round it a cord twisted of a pale and a dark strip (IMG_4523) · the whole
    mat; as colour and as relief */
function braidTex() {
  const X = 384, Y = 640, rows = 46, n = 30, draw = (g, col) => {
    const R = rng(23), dab = (x, y, a, rx, ry, c, l) => { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = col ? c : `rgb(${l},${l},${l})`; g.beginPath(); g.ellipse(0, 0, rx, ry, 0, 0, 7); g.fill(); g.restore(); };
    g.fillStyle = col ? '#5d4c40' : '#383838'; g.fillRect(0, 0, X, Y); const hh = Y / rows;
    for (let r = 0; r < rows; r++) { const dir = r & 1 ? 1 : -1, strand = R(); for (let k = -1; k <= n; k++) { const q = R() * 0.6 + strand * 0.4, x = (k + 0.5 + (r & 1) * 0.4) * X / n, c = q < 0.34 ? '#d2c4b8' : q < 0.55 ? '#b3a091' : q < 0.72 ? '#8f7664' : q < 0.88 ? '#6f5644' : '#523d2f'; dab(x, (r + 0.5) * hh, dir * 0.62, X / n * 0.56, hh * 0.36, c, 196 + R() * 44 | 0); } }
    if (col) { const v = g.createLinearGradient(0, 0, X, 0); v.addColorStop(0, 'rgba(178,166,160,0.34)'); v.addColorStop(0.42, 'rgba(178,166,160,0.12)'); v.addColorStop(0.6, 'rgba(120,88,62,0.1)'); v.addColorStop(1, 'rgba(120,88,62,0.14)'); g.fillStyle = v; g.fillRect(0, 0, X, Y); }
    const w = 13; g.fillStyle = col ? '#46362b' : '#404040'; g.fillRect(0, 0, X, w); g.fillRect(0, Y - w, X, w); g.fillRect(0, 0, w, Y); g.fillRect(X - w, 0, w, Y);
    for (let k = 0; k < X / 12; k++) for (const y of [w / 2, Y - w / 2]) dab(k * 12 + 6, y, -0.95, 7.4, 3.1, '#d8cbbd', 236); for (let k = 0; k < Y / 12; k++) for (const x of [w / 2, X - w / 2]) dab(x, k * 12 + 6, -0.62, 7.4, 3.1, '#c9bcae', 236);
  };
  return { map: canvasTex(X, Y, g => draw(g, true), { repeat: false, aniso: 8 }), normal: normalTex(X, g => draw(g, false), 1.8, { h: Y, blur: 1 }) };
}

/** a mark somebody left on the floor by the kitchenette, brown, long as a hand (IMG_4523, IMG_4526) · 0.17 × 0.055 m */
function markTex() {
  return canvasTex(192, 64, (g, w, h) => {
    g.clearRect(0, 0, w, h); const R = rng(9), up = x => 27 - 13 * Math.sin(Math.PI * Math.pow(x, 1.5)) - 2 * Math.sin(x * 9), low = x => 39 + 15 * Math.sin(Math.PI * Math.pow(x, 1.9)) + 2 * Math.sin(x * 13 + 1);
    g.beginPath(); for (let k = 0; k <= 40; k++) g.lineTo(8 + k / 40 * (w - 20), up(k / 40)); for (let k = 40; k >= 0; k--) g.lineTo(8 + k / 40 * (w - 20) + (k > 36 ? (R() - 0.5) * 9 : 0), low(k / 40)); g.closePath(); g.fillStyle = 'rgba(92,70,38,0.25)'; g.fill(); g.strokeStyle = 'rgba(84,62,32,0.12)'; g.lineWidth = 2; g.stroke(); g.clip();
    for (let k = 0; k < 60; k++) { g.fillStyle = `rgba(80,58,30,${(R() * 0.1).toFixed(3)})`; g.fillRect(R() * w, R() * h, 6 + R() * 26, 1.2 + R() * 2.4); }
  });
}

/** the shell */
export function buildShell(b, m, ctx, scene, now) {
  const U = { uv: [0.5, 0.5], uvw: true }, o = { solid: true, ...U };
  /* the floor (its boards across the room), the ceilings */
  layFloor(b, m); b.box(m.under, -T, -0.1, -T, W + T, -0.0015, DD + T);
  { const g = new THREE.PlaneGeometry(0.17, 0.055); g.rotateX(-Math.PI / 2); g.rotateY(-1.17); g.translate(1.535, 0.0012, 3.842); b.geo(m.mark, g, { cast: false }); }
  b.box(m.ceil, -T, H, -T, W + T, H + 0.12, DD + T);
  /* the walls: left, right, the window wall round its opening, the kitchenette's wall, the corridor's left wall and its
     end round the door */
  b.box(m.wall, -T, 0, -T, LEFT, H, DK + 0.12, o);
  b.box(m.wall, W, 0, -T, W + T, H, DD + T, o);
  b.box(m.wall, LEFT, 0, -T, WIN.x0, H, 0, o); b.box(m.wall, WIN.x1, 0, -T, W, H, 0, o);
  b.box(m.wall, WIN.x0, 0, -T, WIN.x1, WIN.y0, 0, o); b.box(m.wall, WIN.x0, WIN.y1, -T, WIN.x1, H, 0, U);
  b.box(m.wall, LEFT, 0, DK, CORR.x0, H, DK + 0.12, o);
  b.box(m.wall, CORR.x0 - 0.12, 0, DK, CORR.x0, H, DD + T, o);
  b.box(m.wall, CORR.x0, 0, DD, DOOR.x0 - 0.05, H, DD + T, o); b.box(m.wall, DOOR.x1 + 0.05, 0, DD, W, H, DD + T, o);
  b.box(m.wall, DOOR.x0 - 0.05, DOOR.h + 0.05, DD, DOOR.x1 + 0.05, H, DD + T, U);
  /* the column in the corner by the window; the beam along the left wall and the box where it ends, out over the
     column; the soffit across the window wall */
  { const q = y => [[LEFT, y, COL.z1], [COL.x1, y, COL.z1], [COL.x0, y, 0], [LEFT, y, 0]]; hexa(b, m.wall, q(H), q(0), { uv: [0.5, 0.5] }); b.solid(LEFT, 0, 0, COL.x0, H, COL.z1); }
  b.box(m.matt, LEFT, BEAM.y0, 0, BEAM.x1, H, DK, U);
  b.box(m.matt, BEAM.x1, BEAM.y0, BOX.z0, BOX.x1, H, BOX.z1, U);
  b.box(m.matt, SOFFIT.x0, SOFFIT.y0, 0, W, H, SOFFIT.z1, U);
  /* the paint gone off the right wall over the table, in the shape of a small leaf (IMG_4521, IMG_4532) */
  plate(b, m.chip, [[3.238, 1.871], [3.2475, 1.866], [3.255, 1.86], [3.261, 1.8515], [3.27, 1.849], [3.279, 1.8445], [3.288, 1.838], [3.296, 1.828], [3.304, 1.826], [3.3015, 1.82], [3.292, 1.8195], [3.285, 1.825], [3.276, 1.8305], [3.266, 1.8275], [3.257, 1.829], [3.248, 1.8375], [3.241, 1.848], [3.2365, 1.86]], 'x', W - 0.0012, W + 0.001, { cast: false });
  /* two scratches on the same wall over the television's near end, seen along it (IMG_4538); a thread of cobweb on the ceiling where that wall meets it (IMG_4532) */
  for (const p of [[[W, 1.551, 2.666], [W, 1.552, 2.711]], [[W, 1.565, 2.794], [W, 1.569, 2.837]]]) tube(b, m.scratch, p, 0.0005, { seg: 1, radial: 5, cast: false }); tube(b, m.trim, [[W - 0.008, H - 0.0004, 4.532], [W - 0.06, H - 0.0008, 4.538], [W - 0.106, H - 0.0002, 4.542]], 0.0011, { smooth: true, seg: 4, radial: 4, cast: false });
  buildWindow(b, m);
  buildAC(b, m, now.plugged);
  /* the switch by the column; the door phone on the right wall before the door, its dark handset hung on it (IMG_4523) */
  { const [z, y] = SWITCH; const x = LEFT; rbox(b, m.white, x - 0.002, y - 0.064, z - 0.036, x + 0.0095, y + 0.064, z + 0.036, 0.003); b.box(m.gap, x + 0.009, y - 0.0385, z - 0.0225, x + 0.0098, y + 0.0385, z + 0.0225, { cast: false }); rbox(b, m.white, x + 0.009, y - 0.0372, z - 0.0212, x + 0.0122, y + 0.0372, z + 0.0212, 0.0015); }
  { const z = DD - 0.36; rbox(b, m.white, W - 0.026, 1.375, z - 0.045, W, 1.592, z + 0.045, 0.006); soft(b, m.phone, W - 0.066, 1.428, z - 0.024, W - 0.03, 1.586, z + 0.024, { r: 0.014, step: 0.02, ny: 8, fn: (x, y, q) => [x - 0.007 * Math.cos(y / 0.079 * 1.4), y, q] }); rbox(b, m.white, W - 0.052, 1.378, z - 0.03, W - 0.02, 1.432, z + 0.03, 0.008); }
  /* the curtains' rod: a chrome tube, a thinner one out of its right end behind the curtain; near each end a round plate on the wall, an arm, an
     upright holder with a pin on it; at the ends a ball of clear cut plastic in a chrome cap (IMG_4537 to IMG_4539) */
  const { x0: ra, x1: rb, y: ry, z: rz } = ROD;
  tube(b, m.rod, [[ra + 0.02, ry, rz], [2.86, ry, rz]], 0.0088, { caps: false, seg: 1, radial: 14 }); tube(b, m.rod, [[2.85, ry, rz], [rb - 0.02, ry, rz]], 0.0063, { caps: false, seg: 1, radial: 12 });
  for (const [x, s] of [[ra, 1], [rb, -1]]) {
    const ball = new THREE.IcosahedronGeometry(0.0175, 1); ball.computeVertexNormals(); ball.translate(x - s * 0.01, ry, rz); b.geo(m.crystal, ball, { cast: false });
    b.cyl(m.rod, x + s * 0.012, ry, rz, 0.0098, 0.018, { rz: -90 * s, seg: 14 }); const bx = x + s * 0.034 + 0.0;
    b.cyl(m.rod, bx, ry + 0.012, 0, 0.0235, 0.005, { rx: 90, seg: 20 }); b.cyl(m.rod, bx, ry + 0.012, 0.005, 0.0125, 0.008, { rx: 90, seg: 16 }); tube(b, m.rod, [[bx, ry + 0.012, 0.01], [bx, ry + 0.012, rz]], 0.0055, { caps: false, seg: 1, radial: 10 });
    b.cyl(m.rod, bx, ry - 0.0115, rz, 0.0098, 0.0355, { seg: 16 }); b.cyl(m.rod, bx, ry + 0.024, rz, 0.0017, 0.017, { seg: 8 });
  }
  buildCorridor(b, m);
  buildLights(b, m, ctx, scene, now.lamp);
}

/* the window: an aluminium frame near the wall's inner face — two tall lights over one low one across the whole width,
   the left tall one the light that opens (its sash, its latch) — on a narrow sill (IMG_4531, IMG_4537) */
function buildWindow(b, m) {
  const f = WIN.frame, fl = 0.022, ft = 0.018, z0 = -0.135, z1 = -0.05, mx = WIN.mid, ty = WIN.transom, r = 0.004;          // (of the frame a hand's breadth shows below and on the right, a finger's on the left and at its head)
  const fr = (x0, y0, x1, y1, a = z0, c = z1) => rbox(b, m.frame, x0, y0, a, x1, y1, c, r, { seg: 1 });
  fr(WIN.x0, WIN.y0, WIN.x1, WIN.y0 + f); fr(WIN.x0, WIN.y1 - ft, WIN.x1, WIN.y1);
  const up = z1 - 0.0008; fr(WIN.x0, WIN.y0, WIN.x0 + fl, WIN.y1, z0, up); fr(WIN.x1 - f, WIN.y0, WIN.x1, WIN.y1, z0, up);          // (the upright bars a hair behind the level ones: where two cross only one is seen)
  fr(mx - 0.028, ty, mx + 0.028, WIN.y1, z0, up); fr(WIN.x0, ty - 0.036, WIN.x1, ty + 0.036);
  /* the opening light's sash, proud of the frame, a dark gap round it, its latch on the right */
  const s = 0.031, x0 = WIN.x0 + fl + 0.003, x1 = mx - 0.03, y0 = ty + 0.039, y1 = WIN.y1 - ft - 0.003, a = -0.09, c = z1 + 0.012;
  for (const q of [[WIN.x0 + fl, ty + 0.036, x0 + 0.002, WIN.y1 - ft], [x1 - 0.002, ty + 0.036, mx - 0.028, WIN.y1 - ft], [WIN.x0 + fl, ty + 0.036, mx - 0.028, y0 + 0.002], [WIN.x0 + fl, y1 - 0.002, mx - 0.028, WIN.y1 - ft]]) b.box(m.frameDark, q[0], q[1], -0.105, q[2], q[3], -0.065, { cast: false });
  fr(x0, y0, x1, y0 + s, a, c); fr(x0, y1 - 0.022, x1, y1, a, c); fr(x0, y0, x0 + s, y1, a, c); fr(x1 - s, y0, x1, y1, a, c);
  /* (the latch: a grey lever a hand's breadth long, round at its head, hanging down: IMG_4537) */
  { const xh = 2.1135, yh = 1.517, p = []; for (let k = 0; k <= 8; k++) { const a = Math.PI * k / 8; p.push([xh + Math.cos(a) * 0.0105, yh + Math.sin(a) * 0.0105]); } p.push([xh - 0.0042, 1.416], [xh - 0.0022, 1.4135], [xh + 0.0062, 1.4135], [xh + 0.0082, 1.416]); rbox(b, m.frame, xh - 0.012, yh - 0.018, c, xh + 0.012, yh + 0.02, c + 0.006, 0.003); plate(b, m.latch, p, 'z', c + 0.0055, c + 0.0145, { bevel: 0.0028 }); }
  /* the black of the seals round each glass, and the glass */
  for (const [gx0, gx1, gy0, gy1] of [[x0 + s, x1 - s, y0 + s, y1 - 0.022], [mx + 0.028, WIN.x1 - f, ty + 0.036, WIN.y1 - ft], [WIN.x0 + fl, WIN.x1 - f, WIN.y0 + f, ty - 0.036]]) {
    const e = 0.004; for (const q of [[gx0, gy0, gx1, gy0 + e], [gx0, gy1 - e, gx1, gy1], [gx0, gy0, gx0 + e, gy1], [gx1 - e, gy0, gx1, gy1]]) b.box(m.frameDark, q[0], q[1], -0.087, q[2], q[3], -0.073, { cast: false });
    b.quad(m.glass, '+z', (gx0 + gx1) / 2, (gy0 + gy1) / 2, -0.085, gx1 - gx0, gy1 - gy0, { cast: false, recv: false });
  }
  rbox(b, m.trim, WIN.x0 - 0.012, WIN.y0 - 0.02, z1 - 0.01, WIN.x1 + 0.012, WIN.y0, 0.012, 0.004);
}

/* the air conditioner in its opening: the painted board round it, the unit standing out, its face; under it the socket plate, a square plug in
   it, a short thick lead out of that to a socket hanging in the air, and into this the unit's own thin cord, its slack in a bunch of narrow loops
   (IMG_4537) */
function buildAC(b, m, plugged) {
  rbox(b, m.sleeve, AC.x0, AC.y0, -0.02, AC.x1, AC.y1, 0.012, 0.002);
  const x0 = AC.x0 + 0.075, x1 = AC.x1 - 0.028, y0 = AC.y0 + 0.018, y1 = AC.y1 - 0.03, zf = 0.07;
  rbox(b, m.acBody, x0, y0, 0.0, x1, y1, zf, 0.012, { seg: 3 });
  card(b, m.acFace, x1 - x0 - 0.016, y1 - y0 - 0.016, (x0 + x1) / 2, (y0 + y1) / 2, zf + 0.0012);
  /* a socket in the middle of its plate, over the worktop's end by the wardrobe (IMG_4527) */
  { const [y, z] = P.COOK_OUTLET, x = LEFT; rbox(b, m.white, x - 0.001, y - 0.0365, z - 0.0665, x + 0.008, y + 0.0365, z + 0.0665, 0.0025); rbox(b, m.white, x + 0.0072, y - 0.0215, z - 0.0215, x + 0.0088, y + 0.0215, z + 0.0225, 0.0008, { cast: false });
    for (const [h, q] of [[0.008, 0.0145], [-0.008, 0.0145], [0, 0.002]]) rbox(b, m.gap, x + 0.0082, y + h - 0.0017, z + q - 0.0036, x + 0.0091, y + h + 0.0017, z + q + 0.0036, 0.0008, { cast: false }); }
  const [ox, oy] = OUTLET;
  rbox(b, m.white, ox - 0.056, oy - 0.035, 0, ox + 0.056, oy + 0.035, 0.007, 0.0025);
  if (!plugged) {
    /* the evening he came: the socket empty, its three holes; the cord straight down past it from the unit's side, into three turns laid on one another, a bit of tape under them, the plug at its end in the air (IMG_4526) */
    for (const [x, y] of [[-0.007, 0.0075], [0.006, 0.0075], [-0.001, -0.006]]) rbox(b, m.gap, ox - 0.015 + x - 0.0018, oy + y - 0.0035, 0.0066, ox - 0.015 + x + 0.0018, oy + y + 0.0035, 0.0073, 0.0008, { cast: false });
    const p = [[x1 - 0.004, 1.792, 0.045], [x1 + 0.006, 1.777, 0.04], [x1 + 0.017, 1.746, 0.03], [x1 + 0.021, 1.699, 0.014], [x1 + 0.019, 1.579, 0.012], [x1 + 0.016, 1.404, 0.0125], [x1 + 0.022, 1.343, 0.012]], cx = 1.112, cy = 1.268;
    for (let k = 0; k <= 34; k++) { const a = Math.PI * 0.78 + k / 12 * Math.PI * 2, r = 1 + 0.06 * Math.sin(k * 0.52 + 1); p.push([cx + Math.cos(a) * 0.043 * r + 0.003 * Math.sin(k * 1.3), cy + Math.sin(a) * 0.05 * r, 0.0095 + 0.0032 * (k / 12)]); }
    p.push([1.075, 1.222, 0.018], [1.073, 1.206, 0.0145], [1.077, 1.157, 0.013], [1.083, 1.112, 0.012], [1.093, 1.055, 0.013], [1.098, 1.004, 0.016]);
    tube(b, m.cord, p, 0.0042, { smooth: true, seg: 260, radial: 7 }); rbox(b, m.white, 1.05, 1.106, 0.008, 1.077, 1.12, 0.0165, 0.002, { rz: 18 });
    b.push(1.086, 0.966, 0.02, 0); rbox(b, m.lead, -0.02, -0.022, -0.012, 0.018, 0.02, 0.012, 0.007, { rz: -16, seg: 3 }); b.cyl(m.lead, 0.0095, 0.02, 0, 0.0068, 0.022, { rz: -14, seg: 12 }); for (const [y, z] of [[0.008, -0.004], [-0.006, 0.004]]) b.box(m.steel, -0.034, y, z - 0.003, -0.018, y + 0.0016, z + 0.003, { cast: false }); b.pop();
    return;
  }
  rbox(b, m.cord, ox - 0.025, oy - 0.017, 0.007, ox + 0.014, oy + 0.017, 0.034, 0.003); b.box(m.gap, ox - 0.0258, oy - 0.0178, 0.0068, ox + 0.0148, oy + 0.0178, 0.0076, { cast: false });
  for (let k = 0; k < 3; k++) b.cyl(m.cord, ox + 0.014 + k * 0.0045, oy, 0.021, 0.0078 - k * 0.0008, 0.0034, { rz: -90, seg: 12 });
  tube(b, m.lead, [[ox + 0.016, oy, 0.021], [ox + 0.034, oy - 0.001, 0.022], [ox + 0.054, oy - 0.011, 0.024], [ox + 0.071, oy - 0.036, 0.025], [ox + 0.079, oy - 0.067, 0.024], [ox + 0.075, oy - 0.084, 0.022]], 0.0046, { smooth: true, seg: 34, radial: 9 });
  for (let k = 0; k < 3; k++) b.cyl(m.cord, ox + 0.0755 - k * 0.0006, oy - 0.0845 - k * 0.0042, 0.0215, 0.0066 + k * 0.0007, 0.003, { seg: 12 });
  rbox(b, m.cord, ox + 0.0605, oy - 0.128, 0.013, ox + 0.087, oy - 0.093, 0.03, 0.004, { rz: 8 }); for (const y of [-0.108, -0.116]) b.box(m.steel, ox + 0.048, oy + y, 0.019, ox + 0.062, oy + y + 0.0016, 0.025, { cast: false });
  const thin = [[x1 - 0.012, y0 + 0.02, 0.04], [x1 + 0.02, y0 - 0.02, 0.026], [x1 + 0.045, 1.62, 0.014], [x1 + 0.05, 1.493, 0.011], [x1 + 0.07, 1.421, 0.012], [x1 + 0.096, 1.36, 0.014]];
  for (let k = 0; k < 4; k++) { const d = k * 0.0034, w = 0.012 - k * 0.002; thin.push([x1 + 0.108 - d, 1.325, 0.012 + d], [x1 + 0.098 - d * 0.8, 1.266 - (k % 2) * 0.012, 0.013 + d], [x1 + 0.088 - d * 0.6, 1.249 + (k % 3) * 0.007, 0.0145 + d], [x1 + 0.081 - d * 0.4, 1.27, 0.016 + d], [x1 + 0.084 + w * 0.3, 1.32, 0.0165 + d], [x1 + 0.096 + w * 0.2, 1.351 - (k % 2) * 0.008, 0.0165 + d]); }
  thin.push([x1 + 0.09, 1.29, 0.027], [ox + 0.082, oy - 0.137, 0.024], [ox + 0.077, oy - 0.126, 0.0215]);
  tube(b, m.cord, thin, 0.0021, { smooth: true, seg: 210, radial: 6 });
}

/* the corridor: at its end the frame of the door out (its leaf — cream, two arched panels over two low ones, hinged on the right, its lever and
   deadbolt on the left — is buildDoor's) and, in its left wall, the bathroom's door (GUESSED: in no picture) with the braided mat
   before it (IMG_4523) */
function buildCorridor(b, m) {
  const dz = DD, x0 = DOOR.x0, x1 = DOOR.x1;
  rbox(b, m.door, x0 - 0.05, DOOR.h + 0.005, dz - 0.03, x1 + 0.05, DOOR.h + 0.05, dz, 0.004); for (const x of [x0 - 0.05, x1 + 0.003]) rbox(b, m.door, x, 0, dz - 0.03, x + 0.047, DOOR.h + 0.005, dz, 0.004);
  /* the bathroom's door, shut */
  const bx = CORR.x0;
  rbox(b, m.door, bx - 0.02, 0.006, BATH.z0, bx + 0.012, BATH.h, BATH.z1, 0.002);
  rbox(b, m.door, bx, BATH.h, BATH.z0 - 0.05, bx + 0.022, BATH.h + 0.05, BATH.z1 + 0.05, 0.003); for (const z of [BATH.z0 - 0.05, BATH.z1]) rbox(b, m.door, bx, 0, z, bx + 0.022, BATH.h, z + 0.05, 0.003);
  b.cyl(m.steel, bx + 0.012, 1.0, BATH.z1 - 0.07, 0.028, 0.012, { rz: -90, seg: 18 }); tube(b, m.steel, [[bx + 0.02, 1.0, BATH.z1 - 0.07], [bx + 0.055, 1.0, BATH.z1 - 0.07], [bx + 0.055, 0.985, BATH.z1 - 0.185]], 0.008, { bend: 0.012 });
  /* the mat: pale and brown strips braided across it, dark and light by turns at its ends */
  { const g = new THREE.PlaneGeometry(MAT.x1 - MAT.x0, MAT.z1 - MAT.z0, 14, 22), p = g.attributes.position, w = waves(5, 5); g.rotateX(-Math.PI / 2); for (let i = 0; i < p.count; i++) { const e = Math.min((MAT.x1 - MAT.x0) / 2 - Math.abs(p.getX(i)), (MAT.z1 - MAT.z0) / 2 - Math.abs(p.getZ(i))); p.setY(i, e < 1e-4 ? 0.0006 : 0.0085 + 0.0012 * w(p.getX(i) * 14, p.getZ(i) * 14)); p.setX(i, p.getX(i) + 0.002 * w(p.getZ(i) * 30, 3)); } g.computeVertexNormals(); g.translate((MAT.x0 + MAT.x1) / 2, 0, (MAT.z0 + MAT.z1) / 2); b.geo(m.braid, g, { cast: false }); }
}

/** the door out: shut, or (`open`) a hand's breadth ajar, as it stood the evening he came, the orange light of the house's corridor behind it (IMG_4523); what lies in the gap
 *  for the light to come from is for data/light alone and never drawn */
export function buildDoor(m, scene, ctx, open) {
  const w = DOOR.x1 - DOOR.x0 - 0.006, steel = m.steel, a = DOOR.ajar * Math.PI / 180, y = DOOR.h;
  /* the leaf, its hinge at the origin, −x across, −z into the room */
  const leaf = b => {
    rbox(b, m.leaf, -w, 0.006, -0.04, 0, DOOR.h, 0, 0.003, { paint: (x, y, z, k) => (k === 2 && z < -0.02 ? [Math.min(1, Math.max(0, (x + w) / w)), Math.min(1, y / DOOR.h)] : [0.004, 0.004]) });          // (its panels are pressed into it: leafTex)
    b.cyl(steel, -w + 0.06, 0.99, -0.04, 0.032, 0.012, { rx: -90, seg: 20 }); tube(b, steel, [[-w + 0.06, 0.99, -0.05], [-w + 0.06, 0.99, -0.085], [-w + 0.185, 0.968, -0.085]], 0.0085, { bend: 0.014 });
    b.cyl(steel, -w + 0.06, 1.09, -0.04, 0.028, 0.016, { rx: -90, seg: 20 }); b.box(steel, -w + 0.056, 1.075, -0.066, -w + 0.064, 1.105, -0.055, { cast: false });
    for (const y of [0.18, 1.04, 1.47, 1.89]) rbox(b, steel, -0.006, y - 0.045, -0.046, 0.01, y + 0.045, -0.03, 0.003);
  };
  if (!open) { part(scene, null, b => { b.push(DOOR.x1, 0, DD, 0); leaf(b); b.pop(); }, 'the door'); return; }
  part(scene, null, b => {
    b.push(DOOR.x1, 0, DD, DOOR.ajar); leaf(b); b.pop();
    /* what the gap lets one see: the house's corridor, a wall with mouldings a step behind the door, lit orange */
    const g = new THREE.PlaneGeometry(3.4, 2.5); g.rotateY(Math.PI); g.translate(2.4, 1.25, DD + 1.35); b.geo(m.hall, g, { cast: false, recv: false });
    const flat = (w, d, u0, u1, v0, v1, put) => { const q = new THREE.PlaneGeometry(w, d), uv = q.attributes.uv; for (let i = 0; i < uv.count; i++) uv.setXY(i, u0 + (u1 - u0) * uv.getX(i), v0 + (v1 - v0) * uv.getY(i)); put(q); b.geo(m.hall, q, { cast: false, recv: false }); };
    flat(3.4, 1.27, 0, 1, 0.02, 0.07, q => q.rotateX(-Math.PI / 2).translate(2.4, 0.0015, DD + 0.715));                     // its floor; the frame's side and head in that light
    flat(T, y, 0.01, 0.03, 0.8, 0.55, q => q.rotateY(Math.PI / 2).translate(DOOR.x0 - 0.0485, y / 2, DD + T / 2)); flat(1.02, T, 0.4, 0.5, 0.95, 0.99, q => q.rotateX(Math.PI / 2).translate((DOOR.x0 + DOOR.x1) / 2, DOOR.h + 0.0485, DD + T / 2));
  }, 'the door');
  const fx = DOOR.x1 - w * Math.cos(a), fz = DD - w * Math.sin(a), glow = ctx.lampMat('#ff9a4a', 1, 0.95, 0); glow.userData.light = 'hanh-lang';
  const gap = part(scene, null, b => {
    const tri = (...p) => { const g = new THREE.BufferGeometry(), n = p.length / 3; g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(new Float32Array(n * 2), 2)); g.computeVertexNormals(); b.geo(glow, g, { cast: false }); };
    tri(fx, 0, fz, DOOR.x0, 0, DD, DOOR.x0, y, DD, fx, 0, fz, DOOR.x0, y, DD, fx, y, fz);      // the upright opening between the leaf's edge and the frame, towards the corridor's wall
    tri(DOOR.x1, y, DD - 0.002, fx, y, fz, DOOR.x0, y, DD - 0.002);                             // and the wedge over the leaf, up
  }, 'light only'); gap.visible = false;
}

/* the lamp, as IMG_4824 has it from right below: a round rose on the ceiling, three rods down from it, and no hub — three flat bars bent in an S lie
   round the middle, the butt of each against the side of the next, a triangle with the rods on its corners; each goes on over the shade of its
   long arm and ends in a thin tail beside it; out of each, on its way, a shorter arm that hooks round over a second shade. All of it cream paint
   brushed over with brown. Under each arm a small cone and a white glass tube open at its foot inside a cage of thin cane woven every way — one of
   them without its glass, its bulb bare. It hangs a little crooked. Then the round light by the kitchenette, a square of bent glass whose corners
   nearly touch the ceiling, held by four clips, its bulb to one side (IMG_4824: rays of light and shade go out from it over the ceiling), and the
   smoke alarm between them. Two lamps, two colours: this one warm, the round one cold (IMG_2815, IMG_4824). Points from above, one third; the
   others the same, turned by 120° */
const LONG = [[-0.008, -0.058], [0.02, -0.032], [0.045, -0.006], [0.064, 0.02], [0.076, 0.046], [0.08, 0.074], [0.075, 0.108], [0.062, 0.14], [0.049, 0.17], [0.0445, 0.2], [0.046, 0.228], [0.0515, 0.252], [0.062, 0.27], [0.079, 0.283], [0.1, 0.29], [0.122, 0.294], [0.146, 0.291]];
const HOOK = [[-0.084, 0.039], [-0.115, 0.058], [-0.1405, 0.0745], [-0.162, 0.091], [-0.176, 0.11], [-0.182, 0.128], [-0.179, 0.143], [-0.169, 0.152], [-0.152, 0.154], [-0.138, 0.147], [-0.128, 0.132], [-0.118, 0.12], [-0.105, 0.115], [-0.092, 0.117], [-0.08, 0.1255]];
function buildLights(b, m, ctx, scene, burns) {
  const [cx, cz] = LAMP;
  const glass = ctx.lampMat('#ffe2b8', burns ? 1.15 : 0, 0.86, 0), bulb = ctx.lampMat('#ffe9c8', burns ? 3.2 : 0, 0.95, 0), cool = ctx.lampMat('#e6f0ff', 1.8, 0.95, 0), cold = ctx.lampMat('#eef4ff', 5, 0.95, 0);
  if (burns) glass.userData.light = bulb.userData.light = 'den-may'; cool.userData.light = cold.userData.light = 'den-tron'; cold.userData.strength = 16; glass.side = THREE.DoubleSide; glass.userData.clear = true; glass.color.set('#f1ede4'); bulb.color.set('#f4f1ea');
  const by = (dx, dz) => H - LAMP_Y - 0.0187 * dx - 0.0049 * dz, turned = ([x, z], k) => { const a = k * Math.PI * 2 / 3, c = Math.cos(a), s = Math.sin(a); return [x * c - z * s, x * s + z * c]; }, over = (p, k, up = 0) => { const [x, z] = turned(p, k); return [cx + x, by(x, z) + up, cz + z]; };
  lathe(b, m.lampMetal, [[0.001, 0], [0.071, 0], [0.0745, -0.004], [0.0745, -0.031], [0.071, -0.036], [0.066, -0.037], [0.001, -0.037]], cx, H, cz, { seg: 40 });
  for (let k = 0; k < 3; k++) {
    const foot = over([0.0585, 0.012], k); tube(b, m.lampMetal, [[foot[0], H - 0.034, foot[2]], [foot[0], foot[1] + 0.002, foot[2]]], 0.0054, { seg: 1, radial: 10, caps: false });
    tube(b, m.lampMetal, LONG.map(p => over(p, k)), 0.0092, { smooth: true, seg: 72, radial: 10, flat: 0.6, taper: t => (t < 0.72 ? 1 : 1 - 0.58 * (t - 0.72) / 0.28) });
    tube(b, m.lampMetal, HOOK.map(p => over(p, k, 0.0006)), 0.0084, { smooth: true, seg: 60, radial: 9, flat: 0.62, taper: t => (t < 0.62 ? 1 - 0.12 * t / 0.62 : 0.88 - 0.46 * (t - 0.62) / 0.38) });
  }
  SHADES.forEach(([sx, y0, sz], k) => {
    const x = cx + sx, z = cz + sz, y1 = y0 + 0.15, bare = k === 3, third = [0, 0, 1, 1, 2, 2][k];
    /* where the arm passes over it: the socket hangs from there */
    let at = null, d = 9; const arm = new THREE.CatmullRomCurve3((k % 2 ? HOOK : LONG).map(p => new THREE.Vector3(...over(p, third))), false, 'centripetal'); for (let i = 40; i <= 95; i++) { const p = arm.getPointAt(i / 100), e = Math.hypot(p.x - x, p.z - z); if (e < d) { d = e; at = p; } }
    tube(b, m.lampMetal, [[x, y1 + 0.02, z], [at.x, at.y, at.z]], 0.0062, { seg: 1, radial: 9, caps: false });
    lathe(b, m.lampMetal, [[0.001, 0.0275], [0.0075, 0.027], [0.0115, 0.0225], [0.026, 0.004], [0.028, -0.002], [0.027, -0.006], [0.001, -0.006]], x, y1, z, { seg: 24 });
    if (!bare) lathe(b, glass, [[0.027, -0.004], [0.037, -0.009], [0.0435, -0.02], [0.0455, -0.034], [0.0462, -0.149]], x, y1, z, { seg: 28, cast: false });
    b.cyl(m.lampMetal, x, y1 - 0.045, z, 0.014, 0.042, { seg: 14 }); b.sphere(bulb, x, y1 - 0.085, z, bare ? 0.03 : 0.025, { sy: 1.35, seg: 16, cast: false });
    /* the cage: a rim at its head and two at its foot, a few stays, and the cane between them — long bands that wander up and down round it, loops laid over them */
    const rc = 0.0585, Q = rng(300 + k * 17), on = (t, y, r) => [x + Math.cos(t) * r, y, z + Math.sin(t) * r], ring = (y, r) => { const p = []; for (let j = 0; j < 22; j++) { const t = j / 22 * Math.PI * 2; p.push(on(t, y + 0.0014 * Math.sin(t * 3 + k), rc + 0.0009 * Math.sin(t * 5 + k))); } tube(b, m.wicker, p, r, { smooth: true, closed: true, seg: 40, radial: 5 }); };
    ring(y1 + 0.002, 0.0019); ring(y0, 0.0024); ring(y0 + 0.0042, 0.0016);
    for (let j = 0; j < 19; j++) {
      const t0 = Q() * 6.28, turn = (Q() < 0.5 ? -1 : 1) * (3.4 + Q() * 2.6), f = 0.7 + Q() * 1.5, ph = Q() * 6.28, mid = y0 + 0.03 + Q() * 0.09, amp = 0.022 + Q() * 0.045, w = rc + (Q() - 0.35) * 0.0042, p = [];
      for (let q = 0; q <= 22; q++) { const u = q / 22; p.push(on(t0 + turn * u + 0.12 * Math.sin(ph + u * 11), Math.max(y0 + 0.002, Math.min(y1 + 0.001, mid + amp * Math.sin(ph + f * turn * u * 1.4) + 0.006 * Math.sin(ph * 2 + u * 19))), w + 0.0012 * Math.sin(u * 23 + ph))); }
      tube(b, m.wicker, p, 0.0014, { smooth: true, seg: 46, radial: 3, caps: false });
    }
    for (let j = 0; j < 17; j++) {
      const t0 = Q() * 6.28, h = 0.018 + Q() * 0.045, v = (0.022 + Q() * 0.04) / rc, mid = y0 + h + 0.004 + Q() * Math.max(0.001, 0.142 - 2 * h), lean = (Q() - 0.5) * 1.4, w = rc + 0.0012 + Q() * 0.0022, p = [];
      for (let q = 0; q < 14; q++) { const a = q / 14 * Math.PI * 2, c = Math.cos(a), s = Math.sin(a); p.push(on(t0 + v * c, Math.max(y0 + 0.001, Math.min(y1 + 0.002, mid + h * (s * Math.cos(lean) + 0.55 * c * Math.sin(lean)))), w)); }
      tube(b, m.wicker, p, 0.0014, { smooth: true, closed: true, seg: 30, radial: 3 });
    }
    for (let j = 0; j < 7; j++) { const t = (j + Q() * 0.6) / 7 * 6.28, t2 = t + (Q() - 0.5) * 0.5; tube(b, m.wicker, [on(t, y1 + 0.002, rc), on((t + t2) / 2, (y0 + y1) / 2, rc + 0.0018), on(t2, y0, rc)], 0.00135, { smooth: true, caps: false, seg: 6, radial: 4 }); }
  });
  /* the round light: its white pan, the bent glass under it (drawn on both faces, a sheet between them for the light not to go through), the clips,
     the bulb */
  const [fx, fz] = FLUSH, S = 0.152, sheet = off => { const g = new THREE.PlaneGeometry(S * 2, S * 2, 12, 12); g.rotateX(off > 0 ? -Math.PI / 2 : Math.PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, -0.09 + 0.08 * (p.getX(i) ** 2 + p.getZ(i) ** 2) / (2 * S * S) + off); g.computeVertexNormals(); g.translate(fx, H, fz); return g; };
  lathe(b, m.white, [[0.001, 0], [0.112, 0], [0.115, -0.005], [0.112, -0.022], [0.098, -0.026], [0.001, -0.026]], fx, H, fz, { seg: 36 });
  b.geo(cool, sheet(-0.0015), { cast: false }); b.geo(cool, sheet(0.0015), { cast: false }); part(scene, null, q => q.geo(m.white, sheet(0)), 'light only').visible = false;
  /* (the glass is only frosted: what comes through it goes on mostly the way it came, so that a far wall gets nearly as much of the bulb as the floor under it — IMG_4526 and IMG_4522, where nothing else burns: a small ball under it, not drawn, shines so) */
  { const beam = new THREE.MeshStandardMaterial({ color: '#eef4ff' }); beam.userData.light = 'den-tron'; beam.userData.strength = 14; beam.name = 'beam'; part(scene, null, q => q.sphere(beam, fx - 0.03, H - 0.115, fz, 0.03, { seg: 12, cast: false }), 'light only').visible = false; }
  b.sphere(cold, fx - 0.05, H - 0.05, fz, 0.021, { sx: 1.5, seg: 14, cast: false }); b.cyl(m.white, fx + 0.0, H - 0.058, fz, 0.012, 0.034, { seg: 12 });
  for (const [ax, az] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const e = S - 0.004, yb = H - 0.05; tube(b, m.white, [[fx + ax * 0.1, H - 0.02, fz + az * 0.1], [fx + ax * (e - 0.012), H - 0.024, fz + az * (e - 0.012)], [fx + ax * (e + 0.009), H - 0.034, fz + az * (e + 0.009)], [fx + ax * (e + 0.009), yb - 0.006, fz + az * (e + 0.009)], [fx + ax * (e - 0.004), yb - 0.008, fz + az * (e - 0.004)]], 0.0028, { smooth: true, seg: 16, radial: 6 }); }
  lathe(b, m.white, [[0.001, -0.036], [0.03, -0.035], [0.045, -0.028], [0.052, -0.012], [0.053, 0], [0.001, 0]], ALARM[0], H, ALARM[1], { seg: 28 }); b.cyl(m.steel, ALARM[0], H - 0.041, ALARM[1], 0.012, 0.006, { seg: 14 });
  /* the sprinklers: a chrome rose and the head in its frame, on the wall over the cupboards and under the corridor's ceiling (IMG_4523) */
  { const x = 1.687, y = 2.396, z = DK; lathe(b, m.steel, [[0.001, 0.008], [0.02, 0.008], [0.034, 0.004], [0.036, 0]], x, y, z, { rx: -90, seg: 24 }); b.cyl(m.bracket, x, y, z - 0.03, 0.006, 0.026, { rx: 90, seg: 10 }); for (const s of [-1, 1]) tube(b, m.steel, [[x + s * 0.01, y, z - 0.006], [x + s * 0.013, y, z - 0.024], [x, y, z - 0.04]], 0.002, { smooth: true, radial: 6 }); b.cyl(m.steel, x, y, z - 0.044, 0.011, 0.002, { rx: 90, seg: 14 }); }
  lathe(b, m.bracket, [[0.001, 0], [0.032, 0], [0.03, -0.006], [0.001, -0.007]], 2.22, H, 6.38, { seg: 20 }); b.cyl(m.bracket, 2.22, H - 0.04, 6.38, 0.007, 0.036, { seg: 10 }); b.cyl(m.bracket, 2.22, H - 0.043, 6.38, 0.013, 0.002, { seg: 12 });
}
