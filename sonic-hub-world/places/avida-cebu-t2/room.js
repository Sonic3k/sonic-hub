/* The studio's shell: the walls, the floor of light planks, the ceiling with the beam along the left wall, the column by
   the window and the soffit across the window wall; the window in its aluminium frame; the air conditioner and its
   cord; the curtains on their rod; the corridor along the right wall with the door out at its end and the bathroom's
   door on its side; the switches and sockets; the two ceiling lights. Numbers from plan.js; the materials of one build
   are made in mats() (when the room is built, not when this file is read). */
import * as THREE from 'three';
import { M, canvasTex, curtainTex, rng } from '../../engine/tex.js';
import { curtain, switchPlate } from '../../engine/furn.js';
import * as P from './plan.js';

const { W, H, DK, DD, WALL: T, CORR, COL, BEAM, SOFFIT, WIN, AC, OUTLET, SWITCH, ROD, CURTAINS, DOOR, BATH, LAMP, FLUSH, KITCHEN } = P;

/** the floor: pale vinyl boards 15 cm wide and 1.2 m long, their ends staggered, along V · 1.2 × 2.4 m (IMG_4539) */
function vinylTex() {
  return canvasTex(512, 1024, (g, w, h) => {
    const R = rng(77), n = 8, bw = w / n, bl = h / 2;
    g.fillStyle = '#cfb78c'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < n; i++) {
      let y = -R() * bl;
      while (y < h) {
        const f = (R() - 0.5) * 0.08, base = [229, 206, 162].map(c => Math.round(c * (1 + f)));
        g.fillStyle = `rgb(${base[0]},${base[1]},${base[2]})`; g.fillRect(i * bw + 1, y + 1, bw - 2, bl - 2);
        for (let k = 0; k < 14; k++) { const x = i * bw + 3 + R() * (bw - 6); g.strokeStyle = `rgba(${R() < 0.6 ? '120,95,60' : '255,245,225'},${(0.05 + R() * 0.08).toFixed(3)})`; g.lineWidth = 0.6 + R() * 1.4; g.beginPath(); g.moveTo(x, y + 2); g.bezierCurveTo(x + (R() - 0.5) * 6, y + bl * 0.3, x + (R() - 0.5) * 6, y + bl * 0.7, x + (R() - 0.5) * 4, y + bl - 2); g.stroke(); }
        y += bl;
      }
      if (i) { g.fillStyle = 'rgba(90,70,45,0.28)'; g.fillRect(i * bw - 1, 0, 1.4, h); }
    }
    for (let i = 0; i < n; i++) { const off = ((i * 0.37) % 1) * bl; for (let y = off; y < h; y += bl) { g.fillStyle = 'rgba(90,70,45,0.3)'; g.fillRect(i * bw, y, bw, 1.4); } }
  }, { aniso: 16 });
}

/** the materials of one build */
export function mats() {
  const std = o => new THREE.MeshStandardMaterial(o);
  /* the air conditioner's face: slats over two thirds, the louvres and the panel of two dials on the right, the maker's
     name at the bottom left (IMG_4537, IMG_4538) */
  const acFace = canvasTex(256, 160, (g, w, h) => {
    g.fillStyle = '#eeede8'; g.fillRect(0, 0, w, h);
    g.fillStyle = '#d9d7d0'; g.fillRect(8, 8, w * 0.64, h - 30);
    g.fillStyle = '#b9b6ae'; for (let y = 12; y < h - 26; y += 5) g.fillRect(12, y, w * 0.64 - 8, 2);
    g.fillStyle = '#d4d2cb'; g.fillRect(w * 0.7, 8, w * 0.26, h * 0.5);
    g.fillStyle = '#6d6c68'; for (let x = w * 0.72; x < w * 0.95; x += 7) g.fillRect(x, 12, 3, h * 0.46);
    g.fillStyle = '#e2e0d9'; g.fillRect(w * 0.7, h * 0.6, w * 0.26, h * 0.3);
    g.fillStyle = '#8b8984'; for (const x of [0.77, 0.89]) { g.beginPath(); g.arc(w * x, h * 0.74, 9, 0, 7); g.fill(); g.fillStyle = '#c9c7c0'; g.beginPath(); g.arc(w * x, h * 0.74, 5, 0, 7); g.fill(); g.fillStyle = '#8b8984'; }
    g.fillStyle = '#6f6e6a'; g.font = 'bold 11px sans-serif'; g.fillText('kolin', 14, h - 9);
  }, { repeat: false });
  /* the shades of the lamp: strands woven loose, the light through the gaps */
  const weave = canvasTex(128, 128, (g, w, h) => {
    g.clearRect(0, 0, w, h); const R = rng(31);
    g.lineCap = 'round';
    for (let k = 0; k < 44; k++) {
      g.strokeStyle = `rgba(${236 + R() * 16 | 0},${222 + R() * 16 | 0},${196 + R() * 18 | 0},1)`; g.lineWidth = 3 + R() * 2.5;
      const y0 = R() * h, a = (R() - 0.5) * 1.6; g.beginPath(); g.moveTo(-10, y0); g.bezierCurveTo(w * 0.3, y0 + a * 60, w * 0.7, y0 - a * 60, w + 10, y0 + a * 20); g.stroke();
      g.beginPath(); g.moveTo(-10 - w, y0); g.bezierCurveTo(w * 0.3 - w, y0 + a * 60, w * 0.7 - w, y0 - a * 60, 10, y0 + a * 20); g.stroke();
    }
    g.strokeStyle = 'rgba(226,208,176,1)'; g.lineWidth = 5; for (const y of [3, h - 3]) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
  });
  return {
    wall: M.paint('#e4ddcc'), ceil: std({ color: '#f6f5f2', roughness: 0.95 }),
    floor: std({ map: vinylTex(), roughness: 0.5 }),
    trim: M.plain('#ebe6d9', 0.6), frame: M.plain('#dcddd9', 0.4, 0.4), frameDark: M.plain('#8c8f90', 0.4, 0.5),
    glass: new THREE.MeshStandardMaterial({ color: '#d6e6ec', roughness: 0.05, transparent: true, opacity: 0.1, depthWrite: false }),
    acFace: M.screen(acFace), acBody: M.plain('#ecebe5', 0.55),
    curtain: std({ map: curtainTex('#cdbf9f', 3), roughness: 0.95, side: THREE.DoubleSide }), rod: M.plain('#cfcdc6', 0.3, 0.85), ring: M.plain('#5d5d5a', 0.4, 0.7),
    door: M.plain('#f2efe7', 0.5), steel: M.plain('#c8cacc', 0.3, 0.9), white: M.plain('#f3f2ee', 0.5), cord: M.plain('#e0ddd5', 0.6), black: M.plain('#1c1c1d', 0.5),
    weaveTex: weave, lampMetal: M.plain('#e9e6dd', 0.35, 0.6), mat: M.plain('#6f6151', 0.95),
  };
}

/** the shell */
export function buildShell(b, m, ctx) {
  const o = { solid: true }, U = { uv: [2, 2], uvw: true };
  /* the floor (the planks run along the room, as his pictures show them), the ceilings */
  b.box(m.floor, -T, -0.1, -T, W + T, 0, DD + T, { uv: [1.2, 2.4], uvw: true });
  b.box(m.ceil, -T, H, -T, W + T, H + 0.12, DK + 0.12);
  b.box(m.ceil, CORR.x0 - 0.12, CORR.h, DK, W + T, H + 0.12, DD + T);                   // the corridor's ceiling, lower
  /* the walls: left, right, the window wall round its opening, the kitchenette's wall, the corridor's left wall and its
     end round the door */
  b.box(m.wall, -T, 0, -T, 0, H, DK + 0.12, { ...o, ...U });
  b.box(m.wall, W, 0, -T, W + T, H, DD + T, { ...o, ...U });
  b.box(m.wall, 0, 0, -T, WIN.x0, H, 0, { ...o, ...U }); b.box(m.wall, WIN.x1, 0, -T, W, H, 0, { ...o, ...U });
  b.box(m.wall, WIN.x0, 0, -T, WIN.x1, WIN.y0, 0, { ...o, ...U }); b.box(m.wall, WIN.x0, WIN.y1, -T, WIN.x1, H, 0, U);
  b.box(m.wall, 0, 0, DK, CORR.x0, H, DK + 0.12, { ...o, ...U });
  b.box(m.wall, CORR.x0 - 0.12, 0, DK, CORR.x0, H, DD + T, { ...o, ...U });
  b.box(m.wall, CORR.x0, 0, DD, DOOR.x0 - 0.07, H, DD + T, { ...o, ...U }); b.box(m.wall, DOOR.x1 + 0.07, 0, DD, W, H, DD + T, { ...o, ...U });
  b.box(m.wall, DOOR.x0 - 0.07, DOOR.h + 0.07, DD, DOOR.x1 + 0.07, H, DD + T, U);
  /* the column in the corner by the window, the beam along the left wall, the soffit across the window wall, the box
     over the end wall's cupboards */
  b.box(m.wall, 0, 0, 0, COL.x1, H, COL.z1, { ...o, ...U });
  b.box(m.wall, 0, BEAM.y0, 0, BEAM.x1, H, DK, U);
  b.box(m.wall, SOFFIT.x0, SOFFIT.y0, 0, W, H, SOFFIT.z1, U);
  b.box(m.wall, 0, KITCHEN.upper[1], DK - 0.35, CORR.x0, H, DK, U);
  /* skirting along what shows of the walls */
  for (const [x0, z0, x1, z1] of [[COL.x1, 0, W, 0.012], [W - 0.012, 0, W, DD], [0, COL.z1, 0.012, P.BED.z0], [COL.x1, 0, COL.x1 + 0.012, COL.z1], [0, COL.z1, COL.x1, COL.z1 + 0.012],
    [CORR.x0, DK, CORR.x0 + 0.012, BATH.z0 - 0.06], [CORR.x0, BATH.z1 + 0.06, CORR.x0 + 0.012, DD], [CORR.x0, DD - 0.012, DOOR.x0 - 0.07, DD], [DOOR.x1 + 0.07, DD - 0.012, W, DD]]) b.box(m.trim, x0, 0, z0, x1, 0.07, z1, { cast: false });
  buildWindow(b, m);
  buildAC(b, m);
  /* the switch by the column, the corridor's switches and the door phone by the door */
  switchPlate(b, 0, SWITCH[1], SWITCH[0], '+x');
  switchPlate(b, W, 1.25, DD - 0.28, '-x');
  b.box(m.white, W - 0.025, 1.3, DD - 0.62, W, 1.52, DD - 0.5); b.box(m.black, W - 0.032, 1.33, DD - 0.6, W - 0.025, 1.49, DD - 0.555, { cast: false });
  /* the curtains on their rod: a rod of steel from the air conditioner to the right wall on three brackets, the two
     beige cloths in folds, hung by rings */
  b.bar(m.rod, ROD.x0, ROD.y, ROD.z, ROD.x1, ROD.y, ROD.z, 0.022, { round: true, seg: 10 });
  for (const x of [ROD.x0, ROD.x1]) b.sphere(m.rod, x, ROD.y, ROD.z, 0.02, { seg: 10 });
  for (const x of [ROD.x0 + 0.08, (WIN.x0 + WIN.x1) / 2, ROD.x1 - 0.08]) { b.box(m.rod, x - 0.012, ROD.y, ROD.z - 0.012, x + 0.012, SOFFIT.y0, ROD.z + 0.012); }
  CURTAINS.forEach(([x0, x1], i) => {
    curtain(b, m.curtain, x0, x1, 0.02, ROD.y - 0.035, ROD.z, { folds: 6, depth: 0.045, uvr: [3, 1] });
    for (let k = 0; k <= 6; k++) { const x = x0 + (x1 - x0) * k / 6; b.cyl(m.ring, x, ROD.y - 0.035, ROD.z - 0.008, 0.026, 0.016, { rx: 90, seg: 12, cast: false }); }
  });
  buildCorridor(b, m);
  buildLights(b, m, ctx);
}

/* the window: an aluminium frame set into the wall's thickness — two tall lights over two low ones, the left tall one
   the light that opens (its sash and latch) — on a narrow sill */
function buildWindow(b, m) {
  const f = WIN.frame, z0 = -0.12, z1 = -0.055, mx = WIN.mid;
  const fr = (x0, y0, x1, y1, mat = m.frame) => b.box(mat, x0, y0, z0, x1, y1, z1, { cast: false });
  fr(WIN.x0, WIN.y0, WIN.x1, WIN.y0 + f); fr(WIN.x0, WIN.y1 - f, WIN.x1, WIN.y1);
  fr(WIN.x0, WIN.y0, WIN.x0 + f, WIN.y1); fr(WIN.x1 - f, WIN.y0, WIN.x1, WIN.y1);
  fr(mx - 0.025, WIN.y0, mx + 0.025, WIN.y1); fr(WIN.x0, WIN.transom - 0.028, WIN.x1, WIN.transom + 0.028);
  /* the opening light's sash, a little proud of the frame, its latch on the right */
  const s = 0.03, sz = z1 + 0.012;
  for (const [x0, y0, x1, y1] of [[WIN.x0 + f, WIN.transom + 0.028, mx - 0.025, WIN.transom + 0.028 + s], [WIN.x0 + f, WIN.y1 - f - s, mx - 0.025, WIN.y1 - f], [WIN.x0 + f, WIN.transom + 0.028, WIN.x0 + f + s, WIN.y1 - f], [mx - 0.025 - s, WIN.transom + 0.028, mx - 0.025, WIN.y1 - f]]) b.box(m.frame, x0, y0, z1 - 0.004, x1, y1, sz, { cast: false });
  b.box(m.frameDark, mx - 0.06, 1.42, sz, mx - 0.045, 1.52, sz + 0.02, { cast: false });
  for (const [x0, x1] of [[WIN.x0 + f, mx - 0.025], [mx + 0.025, WIN.x1 - f]]) for (const [y0, y1] of [[WIN.y0 + f, WIN.transom - 0.028], [WIN.transom + 0.028, WIN.y1 - f]]) b.box(m.glass, x0, y0, z0 + 0.03, x1, y1, z0 + 0.036, { cast: false, recv: false });
  b.box(m.trim, WIN.x0 - 0.01, WIN.y0 - 0.018, z1, WIN.x1 + 0.01, WIN.y0, 0.025, { cast: false });
}

/* the window air conditioner through the wall: its white sleeve, the unit standing out of it, its face; the cord down to
   the socket under it, coiled there */
function buildAC(b, m) {
  b.box(m.acBody, AC.x0, AC.y0, -0.06, AC.x1, AC.y1, 0.025);
  const x0 = AC.x0 + 0.03, x1 = AC.x1 - 0.03, y0 = AC.y0 + 0.025, y1 = AC.y1 - 0.02, zf = AC.depth - 0.1;
  b.box(m.acBody, x0, y0, 0.0, x1, y1, zf);
  b.quad(m.acFace, '+z', (x0 + x1) / 2, (y0 + y1) / 2, zf + 0.002, x1 - x0 - 0.01, y1 - y0 - 0.01, { cast: false });
  const [ox, oy] = OUTLET;
  b.box(m.white, ox - 0.035, oy - 0.06, 0, ox + 0.035, oy + 0.06, 0.01, { cast: false });
  for (const dy of [-0.025, 0.025]) b.box(m.black, ox - 0.012, oy + dy - 0.008, 0.01, ox + 0.012, oy + dy + 0.008, 0.012, { cast: false });
  b.box(m.cord, ox - 0.018, oy + 0.01, 0.01, ox + 0.018, oy + 0.045, 0.04);
  const cx = x1 - 0.04;
  b.bar(m.cord, cx, y0, zf - 0.05, cx, oy + 0.12, 0.03, 0.009, { round: true });
  b.bar(m.cord, cx, oy + 0.12, 0.03, ox + 0.01, oy + 0.045, 0.03, 0.009, { round: true });
  for (let k = 0; k < 4; k++) b.cyl(m.cord, ox + 0.02, oy - 0.2 - k * 0.025, 0.04, 0.045, 0.008, { rx: 90, seg: 12, open: true, cast: false });
  b.bar(m.cord, ox + 0.01, oy + 0.03, 0.035, ox + 0.03, oy - 0.3, 0.04, 0.009, { round: true });
}

/* the corridor: the door out at its end — white, two panels over two, hinged on the right, its lever and deadbolt on
   the left, a doormat before it — and the bathroom's door in its left wall (GUESSED: in no picture) */
function buildCorridor(b, m) {
  const dz = DD, x0 = DOOR.x0, x1 = DOOR.x1;
  b.box(m.door, x0, 0.005, dz - 0.04, x1, DOOR.h, dz);
  for (const [px0, px1] of [[x0 + 0.08, (x0 + x1) / 2 - 0.035], [(x0 + x1) / 2 + 0.035, x1 - 0.08]]) {
    for (const [py0, py1] of [[0.14, 0.82], [0.95, 1.88]]) {
      for (const [a0, b0, a1, b1] of [[px0, py0, px1, py0 + 0.018], [px0, py1 - 0.018, px1, py1], [px0, py0, px0 + 0.018, py1], [px1 - 0.018, py0, px1, py1]]) b.box(m.white, a0, b0, dz - 0.048, a1, b1, dz - 0.04, { cast: false });
    }
    b.box(m.white, (px0 + px1) / 2 - 0.12, 1.88, dz - 0.048, (px0 + px1) / 2 + 0.12, 1.93, dz - 0.04, { cast: false });
  }
  b.box(m.trim, x0 - 0.07, DOOR.h, dz - 0.03, x1 + 0.07, DOOR.h + 0.07, dz); for (const x of [x0 - 0.07, x1]) b.box(m.trim, x, 0, dz - 0.03, x + 0.07, DOOR.h, dz);
  b.cyl(m.steel, x0 + 0.075, 1.0, dz - 0.04, 0.026, 0.012, { rx: -90, seg: 14 }); b.bar(m.steel, x0 + 0.075, 1.0, dz - 0.07, x0 + 0.19, 0.985, dz - 0.075, 0.016, { round: true });
  b.cyl(m.steel, x0 + 0.075, 1.17, dz - 0.04, 0.024, 0.014, { rx: -90, seg: 14 });
  for (const y of [0.25, 1.05, 1.85]) b.box(m.steel, x1 - 0.012, y, dz - 0.045, x1 + 0.004, y + 0.09, dz - 0.03, { cast: false });
  b.box(m.mat, x0 + 0.1, 0, dz - 0.52, x1 - 0.12, 0.012, dz - 0.08, { cast: false });
  /* the bathroom's door, shut */
  const bx = CORR.x0;
  b.box(m.door, bx - 0.02, 0.005, BATH.z0, bx + 0.015, BATH.h, BATH.z1);
  b.box(m.trim, bx, BATH.h, BATH.z0 - 0.06, bx + 0.025, BATH.h + 0.06, BATH.z1 + 0.06); for (const z of [BATH.z0 - 0.06, BATH.z1]) b.box(m.trim, bx, 0, z, bx + 0.025, BATH.h, z + 0.06);
  b.cyl(m.steel, bx + 0.015, 1.0, BATH.z1 - 0.08, 0.024, 0.012, { rz: -90, seg: 14 }); b.bar(m.steel, bx + 0.045, 1.0, BATH.z1 - 0.08, bx + 0.05, 0.985, BATH.z1 - 0.2, 0.016, { round: true });
}

/* the lamp of five woven shades on curled white arms round a short stem, in the middle of the room (IMG_4521,
   IMG_4824); the round light by the kitchenette; a small light in the corridor */
function buildLights(b, m, ctx) {
  const glow = ctx.lampMat('#ffe6c2', 2.4, 0.95, 0), cool = ctx.lampMat('#f3f4f6', 2.6, 0.97, 0);
  /* the shades glow with the bulbs in them at night: a lamp's material of their own, the weave for its picture and its holes */
  const shade = ctx.lampMat('#fff1dc', 0.9, 0.98, 0.02);
  if (!shade.map) { shade.map = m.weaveTex; shade.emissiveMap = m.weaveTex; shade.alphaTest = 0.45; shade.side = THREE.DoubleSide; shade.needsUpdate = true; }
  const [cx, cz] = LAMP, y0 = H;
  b.cyl(m.lampMetal, cx, y0 - 0.03, cz, 0.065, 0.03, { seg: 18 }); b.cyl(m.lampMetal, cx, y0 - 0.11, cz, 0.011, 0.08, { seg: 8 });
  b.cyl(m.lampMetal, cx, y0 - 0.135, cz, 0.036, 0.03, { seg: 12 });
  for (let k = 0; k < 4; k++) {
    const a = (k + 0.5) / 4 * Math.PI * 2, r = 0.16, x = cx + Math.cos(a) * r, z = cz + Math.sin(a) * r, xm = cx + Math.cos(a + 0.45) * r * 0.62, zm = cz + Math.sin(a + 0.45) * r * 0.62;
    b.bar(m.lampMetal, cx, y0 - 0.12, cz, xm, y0 - 0.085, zm, 0.011, { round: true });
    b.bar(m.lampMetal, xm, y0 - 0.085, zm, x, y0 - 0.14, z, 0.011, { round: true });
    b.cyl(m.lampMetal, x, y0 - 0.165, z, 0.024, 0.03, { seg: 10 });
    const hy = k % 2 ? 0.05 : 0;
    b.cyl(shade, x, y0 - 0.335 - hy, z, 0.07, 0.17, { seg: 16, open: true, cast: false, r2: 0.066 });
    b.sphere(glow, x, y0 - 0.25 - hy, z, 0.028, { cast: false });
  }
  b.bar(m.lampMetal, cx, y0 - 0.135, cz, cx, y0 - 0.21, cz, 0.011, { round: true });
  b.cyl(shade, cx, y0 - 0.385, cz, 0.074, 0.175, { seg: 16, open: true, cast: false, r2: 0.069 }); b.sphere(glow, cx, y0 - 0.3, cz, 0.03, { cast: false });
  const [fx, fz] = FLUSH;
  b.cyl(m.white, fx, H - 0.02, fz, 0.19, 0.02, { seg: 24, cast: false }); b.sphere(cool, fx, H - 0.025, fz, 0.17, { sy: 0.28, seg: 18, cast: false });
  b.cyl(m.white, 2.65, CORR.h - 0.015, 6.05, 0.09, 0.015, { seg: 16, cast: false }); b.sphere(glow, 2.65, CORR.h - 0.018, 6.05, 0.075, { sy: 0.3, seg: 12, cast: false });
  /* the smoke alarm on the box over the cupboards (IMG_4523) */
  b.cyl(m.white, 1.08, KITCHEN.upper[1] + 0.16, DK - 0.35, 0.05, 0.03, { rx: -90, seg: 16, cast: false });
}
