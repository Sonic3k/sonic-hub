/* The studio's shell: the walls of cream roller-painted plaster, the floor of vinyl boards laid across the room, the
   ceiling with the beam along the left wall and the box it ends in, the column by the window, the soffit across the
   window wall; the window in its aluminium frame; the air conditioner in its opening, its cord and socket; the
   curtains' chrome rod (the curtains themselves are cloth: linen.js); the corridor along the right wall with the door
   out at its end and the bathroom's door on its side; the switches; the lamp of six woven shades and the round light.
   Numbers from plan.js; the materials of one build are made in mats() (when the room is built, not when this file is
   read). */
import * as THREE from 'three';
import { M, canvasTex, rng } from '../../engine/tex.js';
import { switchPlate } from '../../engine/furn.js';
import * as P from './plan.js';
import { rbox, tube, lathe, card, normalTex, plate } from './shapes.js';

const { W, H, DK, DD, WALL: T, CORR, COL, BEAM, BOX, SOFFIT, WIN, AC, OUTLET, SWITCH, ROD, DOOR, BATH, MAT, LAMP, LAMP_R, LAMP_A, LAMP_Y, FLUSH, ALARM, KITCHEN } = P;

/** the floor: vinyl boards 18 cm wide and 92 cm long laid ACROSS the room (seen from above, his pictures put straight:
 *  IMG_4526, IMG_4527, IMG_4539), their ends staggered, their tones a little apart, a grain along them as fine as
 *  linen; the joints hardly show · 1.84 m (x) × 1.44 m (z) */
function vinylTex() {
  return canvasTex(1024, 1024, (g, w, h) => {
    const R = rng(77), n = 8, bh = h / n, bl = w / 2, base = [197, 174, 140];
    for (let i = 0; i < n; i++) {
      const off = [0.12, 0.62, 0.35, 0.87, 0.5, 0.05, 0.72, 0.28][i] * bl;
      for (let k = -1; k < 3; k++) {
        const x0 = off + k * bl, Q = rng(100 + i * 7 + ((k + 2) % 2) * 3), f = 1 + (Q() - 0.5) * 0.095, warm = (Q() - 0.5) * 6;
        g.save(); g.beginPath(); g.rect(x0, i * bh, bl, bh); g.clip();
        g.fillStyle = `rgb(${base[0] * f + warm | 0},${base[1] * f | 0},${base[2] * f - warm | 0})`; g.fillRect(x0, i * bh, bl, bh);
        for (let q = 0; q < 3; q++) { const y = i * bh + Q() * bh, hh = 24 + Q() * 40, gr = g.createLinearGradient(0, y, 0, y + hh), c = Q() < 0.5 ? '120,90,50' : '255,240,210', a = 0.02 + Q() * 0.025; gr.addColorStop(0, `rgba(${c},0)`); gr.addColorStop(0.5, `rgba(${c},${a})`); gr.addColorStop(1, `rgba(${c},0)`); g.fillStyle = gr; g.fillRect(x0, y, bl, hh); }
        for (let q = 0; q < 2600; q++) {                                                 // the grain: flecks a centimetre or a few long and as thin as a thread, close as linen (IMG_4523, IMG_4526)
          const d = Q() < 0.56; g.fillStyle = `rgba(${d ? '112,84,48' : '250,234,202'},${(0.035 + Q() * 0.075).toFixed(3)})`; g.fillRect(x0 - 20 + Q() * bl, i * bh + Q() * bh, 3 + Q() * Q() * 34, 0.8 + Q() * 0.5);
        }
        g.fillStyle = 'rgba(80,58,30,0.16)'; g.fillRect(x0, i * bh, 1.1, bh);
        g.restore();
      }
      g.fillStyle = 'rgba(80,58,30,0.15)'; g.fillRect(0, i * bh, w, 1.1);
    }
    for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(110,84,50,${(0.02 + R() * 0.03).toFixed(3)})`; g.beginPath(); g.ellipse(R() * w, R() * h, 20 + R() * 70, 8 + R() * 24, R() * 3, 0, 7); g.fill(); }
  }, { aniso: 16 });
}

/** the air conditioner's face (a Kolin of two dials): slats over two thirds of it, their right end on a curve; the
 *  outlet's louvres over the dark on the right, the dials under them (IMG_4537, IMG_4538) */
function acTex() {
  return canvasTex(768, 512, (g, w, h) => {
    g.fillStyle = '#e4dfd1'; g.fillRect(0, 0, w, h);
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
    g.fillStyle = '#a9aeb0'; g.beginPath(); g.roundRect(px, py, pw, ph, 8); g.fill(); g.fillStyle = '#1d2024'; g.fillRect(px + pw * 0.6, py + 8, 28, 16);
    for (const f of [0.27, 0.74]) { const cx = px + pw * f, cy = py + ph * 0.62; g.fillStyle = '#5c6063'; g.beginPath(); g.arc(cx, cy, 29, 0, 7); g.fill(); g.fillStyle = '#ddd9cd'; g.beginPath(); g.arc(cx, cy, 24, 0, 7); g.fill(); g.fillStyle = '#b8b3a6'; g.fillRect(cx - 5, cy - 23, 10, 46); }
    g.fillStyle = '#4b4943'; g.font = 'bold 27px sans-serif'; g.fillText('kolin', 40, h - 18);
    g.strokeStyle = 'rgba(90,84,72,0.5)'; g.lineWidth = 4; g.strokeRect(2, 2, w - 4, h - 4);
  }, { repeat: false });
}

/** the materials of one build */
export function mats() {
  /* shine: how much of what is round it a surface mirrors, beside what smooth plastic would (lit.js); a painted wall has only a trace of gloss
     over its plaster (IMG_4538: the window lies in the right wall as one soft patch, its edges still there), a ceiling none */
  const std = ({ shine = 1, ...o }) => { const c = new THREE.MeshStandardMaterial(o); if (shine !== 1) c.userData.shine = shine; return c; }, n = s => new THREE.Vector2(s, s);
  /* plaster under a roller: small soft bumps · 0.5 m */
  const peel = normalTex(512, (g, w, h) => {
    const R = rng(9);
    for (let i = 0; i < 3600; i++) { const x = R() * w, y = R() * h, r = 1.6 + R() * 3.4; g.fillStyle = `rgba(${R() < 0.5 ? '255,255,255' : '0,0,0'},${(0.1 + R() * 0.22).toFixed(2)})`; for (const dx of [0, w, -w]) for (const dy of [0, h, -h]) { if (x + dx < -8 || x + dx > w + 8 || y + dy < -8 || y + dy > h + 8) continue; g.beginPath(); g.ellipse(x + dx, y + dy, r * 1.5, r, R() * 3, 0, 7); g.fill(); } }
  }, 1.5, { blur: 2 });
  const floor = std({ map: vinylTex(), roughness: 0.4, shine: 1.35 });
  return {
    wall: std({ color: '#d9d0bd', roughness: 0.19, shine: 0.1, normalMap: peel, normalScale: n(0.26) }), ceil: std({ color: '#e6e3dc', roughness: 0.95, shine: 0 }), floor,
    trim: M.plain('#d9d1bf', 0.55), frame: M.plain('#a9abaa', 0.38, 0.55), frameDark: M.plain('#3d4042', 0.5, 0.2), latch: M.plain('#d9dad8', 0.35, 0.3),
    glass: (() => { const c = std({ color: '#000000', roughness: 0.02, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending }); c.userData.noBake = true; return c; })(),          // (a pane only adds what it mirrors: at night the room stands in it, IMG_4527)
    acFace: std({ map: acTex(), roughness: 0.5 }), acBody: M.plain('#e2ddcf', 0.5), sleeve: M.plain('#cfc6b3', 0.6),
    rod: M.plain('#d3d5d6', 0.18, 0.95), bracket: M.plain('#8f9294', 0.35, 0.8),
    door: std({ color: '#e4ddcd', roughness: 0.5, shine: 0.3 }), steel: M.plain('#b7b4ac', 0.28, 0.9), white: M.plain('#ece8dd', 0.45), cord: M.plain('#d8d3c6', 0.55), black: M.plain('#1c1c1d', 0.5),
    lampMetal: M.plain('#cfc5ae', 0.4, 0.15), wicker: M.plain('#d3bda2', 0.7), chip: M.plain('#efece4', 0.9), mark: (() => { const c = std({ map: markTex(), transparent: true, depthWrite: false, roughness: 0.6, shine: 0.3 }); c.userData.noBake = true; c.userData.noCast = true; c.userData.order = 1; return c; })(),
    mat1: M.plain('#8d7f6c', 0.98), mat2: M.plain('#4d443a', 0.98),
  };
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
export function buildShell(b, m, ctx) {
  const U = { uv: [0.5, 0.5], uvw: true }, o = { solid: true, ...U };
  /* the floor (its boards across the room), the ceilings */
  b.box(m.floor, -T, -0.1, -T, W + T, 0, DD + T, { uv: [1.84, 1.44], uvw: true });
  { const g = new THREE.PlaneGeometry(0.17, 0.055); g.rotateX(-Math.PI / 2); g.rotateY(-1.17); g.translate(1.43, 0.0012, 3.73); b.geo(m.mark, g, { cast: false }); }
  b.box(m.ceil, -T, H, -T, W + T, H + 0.12, DK + 0.12);
  b.box(m.ceil, CORR.x0 - 0.12, CORR.h, DK, W + T, H + 0.12, DD + T);                   // the corridor's ceiling, lower
  /* the walls: left, right, the window wall round its opening, the kitchenette's wall, the corridor's left wall and its
     end round the door */
  b.box(m.wall, -T, 0, -T, 0, H, DK + 0.12, o);
  b.box(m.wall, W, 0, -T, W + T, H, DD + T, o);
  b.box(m.wall, 0, 0, -T, WIN.x0, H, 0, o); b.box(m.wall, WIN.x1, 0, -T, W, H, 0, o);
  b.box(m.wall, WIN.x0, 0, -T, WIN.x1, WIN.y0, 0, o); b.box(m.wall, WIN.x0, WIN.y1, -T, WIN.x1, H, 0, U);
  b.box(m.wall, 0, 0, DK, CORR.x0, H, DK + 0.12, o);
  b.box(m.wall, CORR.x0 - 0.12, 0, DK, CORR.x0, H, DD + T, o);
  b.box(m.wall, CORR.x0, 0, DD, DOOR.x0 - 0.05, H, DD + T, o); b.box(m.wall, DOOR.x1 + 0.05, 0, DD, W, H, DD + T, o);
  b.box(m.wall, DOOR.x0 - 0.05, DOOR.h + 0.05, DD, DOOR.x1 + 0.05, H, DD + T, U);
  /* the column in the corner by the window; the beam along the left wall and the box where it ends, out over the
     column; the soffit across the window wall; the box over the end wall's cupboards */
  b.box(m.wall, 0, 0, 0, COL.x1, H, COL.z1, o);
  b.box(m.wall, 0, BEAM.y0, 0, BEAM.x1, H, DK, U);
  b.box(m.wall, BEAM.x1, BEAM.y0, BOX.z0, BOX.x1, H, BOX.z1, U);
  b.box(m.wall, SOFFIT.x0, SOFFIT.y0, 0, W, H, SOFFIT.z1, U);
  b.box(m.wall, 0, KITCHEN.upper[1], DK - 0.33, CORR.x0, H, DK, U);
  /* the paint gone off the right wall over the table, in the shape of a small leaf (IMG_4521, IMG_4532) */
  plate(b, m.chip, [[2.8, 1.955], [2.82, 1.962], [2.845, 1.945], [2.86, 1.925], [2.875, 1.918], [2.872, 1.908], [2.85, 1.912], [2.828, 1.922], [2.812, 1.935]], 'x', W - 0.0012, W + 0.001, { cast: false });
  buildWindow(b, m);
  buildAC(b, m);
  /* the switch by the column, the corridor's switches and the door phone by the door */
  switchPlate(b, 0, SWITCH[1], SWITCH[0], '+x');
  switchPlate(b, W, 1.25, DD - 0.3, '-x');
  rbox(b, m.white, W - 0.022, 1.42, DD - 0.14, W, 1.68, DD - 0.03, 0.006); rbox(b, m.black, W - 0.045, 1.47, DD - 0.12, W - 0.02, 1.63, DD - 0.06, 0.01);
  /* the curtains' rod: chrome, a bracket on the wall at each end, a round end to it (IMG_4526, IMG_4537) */
  tube(b, m.rod, [[ROD.x0, ROD.y, ROD.z], [ROD.x1, ROD.y, ROD.z]], 0.0085, { caps: false, seg: 1, radial: 12 });
  for (const [x, s] of [[ROD.x0, 1], [ROD.x1, -1]]) {
    b.sphere(m.rod, x, ROD.y, ROD.z, 0.018, { seg: 14 }); const bx = x + s * 0.045;
    b.cyl(m.bracket, bx, ROD.y, 0, 0.024, 0.008, { rx: 90, seg: 14 }); tube(b, m.bracket, [[bx, ROD.y, 0.004], [bx, ROD.y - 0.012, ROD.z]], 0.006, { caps: false, seg: 1 });
    b.cyl(m.bracket, bx - 0.012, ROD.y, ROD.z, 0.0135, 0.024, { rz: -90, seg: 12 });
  }
  buildCorridor(b, m);
  buildLights(b, m, ctx);
}

/* the window: an aluminium frame near the wall's inner face — two tall lights over one low one across the whole width,
   the left tall one the light that opens (its sash, its latch) — on a narrow sill (IMG_4531, IMG_4537) */
function buildWindow(b, m) {
  const f = WIN.frame, fl = 0.022, ft = 0.018, z0 = -0.12, z1 = -0.035, mx = WIN.mid, ty = WIN.transom, r = 0.004;          // (of the frame a hand's breadth shows below and on the right, a finger's on the left and at its head)
  const fr = (x0, y0, x1, y1, a = z0, c = z1) => rbox(b, m.frame, x0, y0, a, x1, y1, c, r, { seg: 1 });
  fr(WIN.x0, WIN.y0, WIN.x1, WIN.y0 + f); fr(WIN.x0, WIN.y1 - ft, WIN.x1, WIN.y1);
  fr(WIN.x0, WIN.y0, WIN.x0 + fl, WIN.y1); fr(WIN.x1 - f, WIN.y0, WIN.x1, WIN.y1);
  fr(mx - 0.028, ty, mx + 0.028, WIN.y1); fr(WIN.x0, ty - 0.036, WIN.x1, ty + 0.036);
  /* the opening light's sash, proud of the frame, a dark gap round it, its latch on the right */
  const s = 0.031, x0 = WIN.x0 + fl + 0.003, x1 = mx - 0.03, y0 = ty + 0.039, y1 = WIN.y1 - ft - 0.003, a = -0.075, c = z1 + 0.012;
  for (const q of [[WIN.x0 + fl, ty + 0.036, x0 + 0.002, WIN.y1 - ft], [x1 - 0.002, ty + 0.036, mx - 0.028, WIN.y1 - ft], [WIN.x0 + fl, ty + 0.036, mx - 0.028, y0 + 0.002], [WIN.x0 + fl, y1 - 0.002, mx - 0.028, WIN.y1 - ft]]) b.box(m.frameDark, q[0], q[1], -0.09, q[2], q[3], -0.05, { cast: false });
  fr(x0, y0, x1, y0 + s, a, c); fr(x0, y1 - 0.022, x1, y1, a, c); fr(x0, y0, x0 + s, y1, a, c); fr(x1 - s, y0, x1, y1, a, c);
  rbox(b, m.latch, x1 - 0.026, 1.33, c, x1 - 0.008, 1.41, c + 0.008, 0.003); rbox(b, m.latch, x1 - 0.022, 1.255, c + 0.008, x1 - 0.012, 1.36, c + 0.02, 0.004, { rz: 6 });
  /* the black of the seals round each glass, and the glass */
  for (const [gx0, gx1, gy0, gy1] of [[x0 + s, x1 - s, y0 + s, y1 - 0.022], [mx + 0.028, WIN.x1 - f, ty + 0.036, WIN.y1 - ft], [WIN.x0 + fl, WIN.x1 - f, WIN.y0 + f, ty - 0.036]]) {
    const e = 0.004; for (const q of [[gx0, gy0, gx1, gy0 + e], [gx0, gy1 - e, gx1, gy1], [gx0, gy0, gx0 + e, gy1], [gx1 - e, gy0, gx1, gy1]]) b.box(m.frameDark, q[0], q[1], -0.072, q[2], q[3], -0.058, { cast: false });
    b.quad(m.glass, '+z', (gx0 + gx1) / 2, (gy0 + gy1) / 2, -0.07, gx1 - gx0, gy1 - gy0, { cast: false, recv: false });
  }
  rbox(b, m.trim, WIN.x0 - 0.012, WIN.y0 - 0.02, z1 - 0.01, WIN.x1 + 0.012, WIN.y0, 0.012, 0.004);
}

/* the air conditioner in its opening: the painted board round it, the unit standing out, its face; the cord down to
   the socket plate under it, the plug in it, the slack hanging (IMG_4537) */
function buildAC(b, m) {
  rbox(b, m.sleeve, AC.x0, AC.y0, -0.02, AC.x1, AC.y1, 0.012, 0.002);
  const x0 = AC.x0 + 0.075, x1 = AC.x1 - 0.028, y0 = AC.y0 + 0.018, y1 = AC.y1 - 0.03, zf = 0.14;
  rbox(b, m.acBody, x0, y0, 0.0, x1, y1, zf, 0.012, { seg: 3 });
  card(b, m.acFace, x1 - x0 - 0.016, y1 - y0 - 0.016, (x0 + x1) / 2, (y0 + y1) / 2, zf + 0.0012);
  const [ox, oy] = OUTLET;
  rbox(b, m.white, ox - 0.06, oy - 0.036, 0, ox + 0.06, oy + 0.036, 0.008, 0.003);
  rbox(b, m.cord, ox - 0.012, oy - 0.016, 0.008, ox + 0.026, oy + 0.016, 0.04, 0.007);
  for (const dx of [-0.045, -0.034]) b.box(m.black, ox + dx, oy - 0.008, 0.008, ox + dx + 0.003, oy + 0.006, 0.0085, { cast: false });
  tube(b, m.cord, [[x1 - 0.01, y0 + 0.02, 0.05], [x1 + 0.004, y0 - 0.05, 0.02], [x1 + 0.008, 1.52, 0.012], [x1 + 0.014, 1.41, 0.012], [x1 + 0.045, 1.32, 0.013], [x1 + 0.05, 1.265, 0.016], [x1 + 0.028, 1.25, 0.02], [x1 + 0.008, 1.285, 0.022], [x1 + 0.03, 1.33, 0.026], [x1 + 0.03, 1.365, 0.03], [ox + 0.05, oy + 0.004, 0.034], [ox + 0.026, oy, 0.028]], 0.0036, { smooth: true, seg: 90, radial: 7 });
}

/* the corridor: the door out at its end — cream, two arched panels over two low ones, hinged on the right, its lever and
   deadbolt on the left — and, in its left wall, the bathroom's door (GUESSED: in no picture) with the braided mat
   before it (IMG_4523) */
function buildCorridor(b, m) {
  const dz = DD, x0 = DOOR.x0, x1 = DOOR.x1, xm = (x0 + x1) / 2;
  rbox(b, m.door, x0, 0.006, dz - 0.04, x1, DOOR.h, dz, 0.003);
  /* the panels' mouldings: a raised line round each, the upper ones rising to the middle in an arch */
  const line = pts => tube(b, m.door, [...pts, pts[0], pts[1]], 0.007, { bend: 0.0001, caps: false, step: 0.04, radial: 6 });
  for (const s of [-1, 1]) {
    /* (a: its side by the middle of the door, c: its side by the edge; the head falls from the one to the other in an S) */
    const a = xm + s * 0.05, c = xm + s * 0.335, z = dz - 0.041, up = [];
    for (let k = 0; k <= 16; k++) { const t = k / 16, x = a + (c - a) * t, e = Math.max(0, Math.min(1, (t - 0.22) / 0.62)); up.push([x, 1.885 - 0.105 * e * e * (3 - 2 * e) + 0.012 * Math.sin(Math.PI * Math.min(1, t * 3)), z]); }
    line([[a, 1.02, z], ...up, [c, 1.02, z]]); line([[a, 0.24, z], [a, 0.82, z], [c, 0.82, z], [c, 0.24, z]]);
    rbox(b, m.door, Math.min(a, c) + 0.045, 1.065, dz - 0.046, Math.max(a, c) - 0.045, 1.74, dz - 0.038, 0.006); rbox(b, m.door, Math.min(a, c) + 0.045, 0.285, dz - 0.046, Math.max(a, c) - 0.045, 0.775, dz - 0.038, 0.006);
  }
  rbox(b, m.door, x0 - 0.05, DOOR.h, dz - 0.03, x1 + 0.05, DOOR.h + 0.05, dz, 0.004); for (const x of [x0 - 0.05, x1]) rbox(b, m.door, x, 0, dz - 0.03, x + 0.05, DOOR.h, dz, 0.004);
  b.cyl(m.steel, x0 + 0.07, 1.0, dz - 0.04, 0.032, 0.012, { rx: -90, seg: 20 }); tube(b, m.steel, [[x0 + 0.07, 1.0, dz - 0.05], [x0 + 0.07, 1.0, dz - 0.085], [x0 + 0.185, 0.985, dz - 0.085]], 0.0085, { bend: 0.014 });
  b.cyl(m.steel, x0 + 0.07, 1.12, dz - 0.04, 0.028, 0.016, { rx: -90, seg: 20 }); b.box(m.steel, x0 + 0.066, 1.105, dz - 0.066, x0 + 0.074, 1.135, dz - 0.055, { cast: false });
  for (const y of [0.22, 0.86, 1.28, 1.72]) rbox(b, m.steel, x1 - 0.004, y, dz - 0.046, x1 + 0.012, y + 0.09, dz - 0.03, 0.003);
  /* the bathroom's door, shut */
  const bx = CORR.x0;
  rbox(b, m.door, bx - 0.02, 0.006, BATH.z0, bx + 0.012, BATH.h, BATH.z1, 0.002);
  rbox(b, m.door, bx, BATH.h, BATH.z0 - 0.05, bx + 0.022, BATH.h + 0.05, BATH.z1 + 0.05, 0.003); for (const z of [BATH.z0 - 0.05, BATH.z1]) rbox(b, m.door, bx, 0, z, bx + 0.022, BATH.h, z + 0.05, 0.003);
  b.cyl(m.steel, bx + 0.012, 1.0, BATH.z1 - 0.07, 0.028, 0.012, { rz: -90, seg: 18 }); tube(b, m.steel, [[bx + 0.02, 1.0, BATH.z1 - 0.07], [bx + 0.055, 1.0, BATH.z1 - 0.07], [bx + 0.055, 0.985, BATH.z1 - 0.185]], 0.008, { bend: 0.012 });
  /* the mat: braids side by side, dark and light */
  const n = 13; for (let k = 0; k < n; k++) { const x = MAT.x0 + (MAT.x1 - MAT.x0) * (k + 0.5) / n; for (let j = 0; j < 14; j++) { const z = MAT.z0 + (MAT.z1 - MAT.z0) * (j + 0.5) / 14; b.sphere((j + k * 2) % 5 < 2 ? m.mat2 : m.mat1, x, 0.006, z, 0.02, { sx: 0.72, sy: 0.4, sz: 1.05, seg: 7, seg2: 4 }); } }
}

/* the lamp: a round rose on the ceiling, three rods down to a hub, six flat arms swirling out of it, three long and three
   short by turns, each over a shade and round into a curl; under each a cone and a white glass tube open at its foot inside
   a cage of thin cane woven every way — one of them without its glass, its bulb bare (IMG_4526, IMG_4538, IMG_4539, lit in
   IMG_4824); the round light by the kitchenette, a shallow glass bowl held by three clips; the smoke alarm between them; a small
   light in the corridor. Two lamps, two colours: this one warm, the round one cold (IMG_2815, IMG_4824) */
function buildLights(b, m, ctx) {
  const [cx, cz] = LAMP;
  const glass = ctx.lampMat('#ffe2b8', 1.15, 0.86, 0), bulb = ctx.lampMat('#ffe9c8', 3.2, 0.95, 0), cool = ctx.lampMat('#eaf2ff', 2.6, 0.95, 0), hall = ctx.lampMat('#ffd9a0', 2.0, 0.95, 0);
  glass.userData.light = bulb.userData.light = 'den-may'; cool.userData.light = 'den-tron'; hall.userData.light = 'hanh-lang'; glass.side = THREE.DoubleSide; glass.color.set('#f1ede4'); bulb.color.set('#f4f1ea');
  lathe(b, m.lampMetal, [[0.001, 0], [0.07, 0], [0.0735, -0.005], [0.0735, -0.031], [0.069, -0.037], [0.001, -0.038]], cx, H, cz, { seg: 36 });
  const hy = -0.112;                                                                       // the hub, under the rose
  for (let k = 0; k < 3; k++) { const a = k / 3 * Math.PI * 2 + 0.2; b.cyl(m.lampMetal, cx + Math.cos(a) * 0.048, H + hy, cz + Math.sin(a) * 0.048, 0.0055, -hy - 0.03, { seg: 10 }); }
  lathe(b, m.lampMetal, [[0.001, hy - 0.014], [0.05, hy - 0.013], [0.054, hy - 0.007], [0.054, hy + 0.002], [0.05, hy + 0.007], [0.001, hy + 0.008]], cx, H, cz, { seg: 30 });
  b.cyl(m.lampMetal, cx, H + hy - 0.04, cz, 0.005, 0.03, { seg: 10 }); b.sphere(m.lampMetal, cx, H + hy - 0.046, cz, 0.0115, { seg: 14 });
  for (let k = 0; k < 6; k++) {
    const long = k % 2 === 0, R = LAMP_R[long ? 0 : 1], a = (LAMP_A[long ? 0 : 1] + (k >> 1) * 120) * Math.PI / 180, at = (r, da, y) => [cx + Math.cos(a + da) * r, H + y, cz + Math.sin(a + da) * r];
    /* the arm: off the hub to one side, out on a curve that rises, over the shade, round and back into a curl, its tip drawn thin */
    const arm = long ? [at(0.05, -0.95, hy - 0.002), at(0.105, -0.62, hy + 0.012), at(0.175, -0.3, hy + 0.024), at(0.235, -0.06, hy + 0.024), at(0.283, 0.05, hy + 0.018), at(0.302, 0.17, hy + 0.012), at(0.282, 0.26, hy + 0.007), at(0.25, 0.22, hy + 0.004), at(0.232, 0.08, hy + 0.004), at(0.205, -0.08, hy + 0.012)]
      : [at(0.05, -0.95, hy - 0.002), at(0.1, -0.62, hy + 0.008), at(0.15, -0.22, hy + 0.016), at(0.195, -0.02, hy + 0.016), at(0.222, 0.15, hy + 0.012), at(0.21, 0.32, hy + 0.007), at(0.172, 0.34, hy + 0.003), at(0.15, 0.16, hy + 0.003), at(0.125, -0.12, hy + 0.008)];
    tube(b, m.lampMetal, arm, 0.0094, { smooth: true, seg: 56, radial: 9, r2: 0.0042 });
    const [x, , z] = at(R, 0, 0), y1 = H - LAMP_Y + 0.15, y0 = H - LAMP_Y, bare = k === 4;  // (the one at the back without its glass)
    b.cyl(m.lampMetal, x, y1 + 0.038, z, 0.006, H + hy + 0.012 - y1 - 0.038, { seg: 10 });
    lathe(b, m.lampMetal, [[0.001, 0.044], [0.012, 0.043], [0.017, 0.036], [0.031, 0.004], [0.034, -0.006], [0.034, -0.012], [0.001, -0.012]], x, y1, z, { seg: 22 });
    if (!bare) lathe(b, glass, [[0.034, -0.004], [0.041, -0.012], [0.0435, -0.024], [0.0445, -0.147]], x, y1, z, { seg: 26, cast: false });
    b.cyl(m.lampMetal, x, y1 - 0.04, z, 0.013, 0.03, { seg: 14 }); b.sphere(bulb, x, y1 - 0.082, z, bare ? 0.027 : 0.024, { sy: 1.5, seg: 16, cast: false });
    /* the cage: two rims, stays between them, and strands that wander round */
    const rc = 0.0595, Q = rng(300 + k * 17), ring = (y, r) => { const p = []; for (let j = 0; j < 22; j++) { const t = j / 22 * Math.PI * 2; p.push([x + Math.cos(t) * (rc + 0.0012 * Math.sin(t * 5 + k)), y + 0.0016 * Math.sin(t * 3 + k), z + Math.sin(t) * (rc + 0.0012 * Math.cos(t * 4))]); } tube(b, m.wicker, p, r, { smooth: true, closed: true, seg: 36, radial: 6 }); };
    ring(y1 + 0.002, 0.002); ring(y0, 0.0026); ring(y0 + 0.004, 0.0018);
    for (let j = 0; j < 11; j++) {
      let t = Q() * 6.28, y = y0 + 0.01 + Q() * (y1 - y0 - 0.02), dir = Q() < 0.5 ? -1 : 1, slope = (Q() - 0.5) * 2.2; const p = [], w = (Q() - 0.5) * 0.005;
      for (let q = 0; q < 17; q++) { p.push([x + Math.cos(t) * (rc + w), y, z + Math.sin(t) * (rc + w)]); const st = 0.0235; slope += (Q() - 0.5) * 1.5; slope = Math.max(-2.6, Math.min(2.6, slope)); const c = Math.cos(slope * 0.55), s2 = Math.sin(slope * 0.55); t += dir * st * c / rc; y += st * s2; if (y > y1 - 0.003) { y = 2 * (y1 - 0.003) - y; slope = -Math.abs(slope); } if (y < y0 + 0.003) { y = 2 * (y0 + 0.003) - y; slope = Math.abs(slope); } }
      tube(b, m.wicker, p, 0.00135, { smooth: true, seg: 52, radial: 4, caps: false });
    }
    for (let j = 0; j < 6; j++) { const t = (j + Q() * 0.6) / 6 * 6.28, t2 = t + (Q() - 0.5) * 0.7; tube(b, m.wicker, [[x + Math.cos(t) * rc, y1 + 0.002, z + Math.sin(t) * rc], [x + Math.cos((t + t2) / 2) * (rc + 0.002), (y0 + y1) / 2, z + Math.sin((t + t2) / 2) * (rc + 0.002)], [x + Math.cos(t2) * rc, y0, z + Math.sin(t2) * rc]], 0.0015, { smooth: true, caps: false, seg: 6, radial: 4 }); }
  }
  /* the round light: a white pan, the bowl of glass a little under it so that light spills over its rim on to the ceiling */
  const [fx, fz] = FLUSH;
  lathe(b, m.white, [[0.001, 0], [0.105, 0], [0.108, -0.005], [0.105, -0.022], [0.09, -0.026], [0.001, -0.026]], fx, H, fz, { seg: 36 });
  lathe(b, cool, [[0.158, -0.036], [0.154, -0.046], [0.13, -0.062], [0.085, -0.075], [0.04, -0.08], [0.001, -0.081]], fx, H, fz, { seg: 40, cast: false }); lathe(b, cool, [[0.001, -0.077], [0.04, -0.076], [0.085, -0.071], [0.13, -0.058], [0.154, -0.043], [0.158, -0.036]], fx, H, fz, { seg: 40, cast: false });
  for (let k = 0; k < 3; k++) { const a = k / 3 * 6.283 + 0.7; tube(b, m.steel, [[fx + Math.cos(a) * 0.1, H - 0.018, fz + Math.sin(a) * 0.1], [fx + Math.cos(a) * 0.15, H - 0.022, fz + Math.sin(a) * 0.15], [fx + Math.cos(a) * 0.164, H - 0.034, fz + Math.sin(a) * 0.164], [fx + Math.cos(a) * 0.156, H - 0.05, fz + Math.sin(a) * 0.156]], 0.0035, { smooth: true, seg: 12, radial: 7 }); }
  lathe(b, m.white, [[0.001, -0.036], [0.03, -0.035], [0.045, -0.028], [0.052, -0.012], [0.053, 0], [0.001, 0]], ALARM[0], H, ALARM[1], { seg: 28 }); b.cyl(m.steel, ALARM[0], H - 0.041, ALARM[1], 0.012, 0.006, { seg: 14 });
  lathe(b, m.white, [[0.001, 0], [0.09, 0], [0.092, -0.012], [0.078, -0.014]], 2.65, CORR.h, 6.1, { seg: 24 }); lathe(b, hall, [[0.078, -0.012], [0.07, -0.032], [0.001, -0.042]], 2.65, CORR.h, 6.1, { seg: 20, cast: false });
  /* the sprinklers: a chrome rose and the head in its frame, on the box over the cupboards and on the corridor's ceiling (IMG_4523) */
  { const y = KITCHEN.upper[1] + 0.135, z = DK - 0.33; lathe(b, m.steel, [[0.001, 0.008], [0.02, 0.008], [0.034, 0.004], [0.036, 0]], 1.65, y, z, { rx: -90, seg: 24 }); b.cyl(m.bracket, 1.65, y, z - 0.03, 0.006, 0.026, { rx: 90, seg: 10 }); for (const s of [-1, 1]) tube(b, m.steel, [[1.65 + s * 0.01, y, z - 0.006], [1.65 + s * 0.013, y, z - 0.024], [1.65, y, z - 0.04]], 0.002, { smooth: true, radial: 6 }); b.cyl(m.steel, 1.65, y, z - 0.044, 0.011, 0.002, { rx: 90, seg: 14 }); }
  lathe(b, m.bracket, [[0.001, 0], [0.032, 0], [0.03, -0.006], [0.001, -0.007]], 2.24, CORR.h, 5.62, { seg: 20 }); b.cyl(m.bracket, 2.24, CORR.h - 0.04, 5.62, 0.007, 0.036, { seg: 10 }); b.cyl(m.bracket, 2.24, CORR.h - 0.043, 5.62, 0.013, 0.002, { seg: 12 });
}
