/* The flat's shell: floors, walls, ceilings, the stair, doors, windows and their blinds, and the little of the court
   and the back that shows through the glass. Numbers from plan.js; nothing here decides a size. */
import * as THREE from 'three';
import { M, canvasTex, planksTex, rng } from '../../engine/tex.js';
import { popcornTex } from '../../engine/room.js';
import { rolledRelief, cutRelief } from '../../engine/relief.js';
import { makeWall, casing, windowFrame } from '../../engine/walls.js';
import { switchPlate, verticalBlinds } from '../../engine/furn.js';
import * as P from './plan.js';

const { W, D, H, UP, TOP, WALL: T } = P;

/* ── what the place is made of (made when it is first built, not when this file is read) ── */
let MAT = null;
/** forget the materials of the last build (the world disposes a place when he walks out; the next visit draws them anew) */
export const freshMats = () => { MAT = null; };
const plaster = () => canvasTex(256, 256, (g, w, h) => { g.fillStyle = '#c6c5c5'; g.fillRect(0, 0, w, h); const R = rng(7); for (let i = 0; i < 120; i++) { g.fillStyle = R() < 0.5 ? 'rgba(255,255,255,0.03)' : 'rgba(110,108,112,0.012)'; g.beginPath(); g.ellipse(R() * w, R() * h, 6 + R() * 24, 3 + R() * 12, R() * 3, 0, 7); g.fill(); } });
const plasterSkin = () => { const t = rolledRelief({ size: 0.8 }); t.repeat.set(2.5, 2.5); return t; };   // (the walls' pictures repeat every 2 m, this one every 0.8: grains of 3 to 6 mm)
/** the laminate of his room and the landing, measured on IMG_9884 seen from straight above: boards 0.183 m wide laid east–west
    (joints at z 7.603, 7.785, 7.97, 8.334: between 18 and 19 boards from the closet to the window; none across, they run that way), one end
    joint at x 1.97; 1.22 m long (the usual length — GUESSED: one end joint is all that shows). Grey-brown, the joints hardly darker than the board, the
    grain a soft change of tone. One repeat: 2 boards by 8 (2.44 × 1.464 m). First the tones, drawn point by point (greyTones); over them the brushed
    grain and the nested arches it runs into on some boards, thin dark lines along the board (greyPlanks) */
const PLANK = r => (r === 1 ? 0.75 : (r * 0.43 + 0.2) % 1.22);                  // where the first board of a row ends, in metres
const greyTones = () => canvasTex(768, 460, (g, w, h) => {
  const im = g.createImageData(w, h), R = rng(2206), T = 6.28318, rows = 8, bw = 1.464 / rows, J = 0.546, B = [];
  for (let r = 0; r < rows; r++) for (let k = 0; k < 2; k++) B.push({ tone: (R() - 0.5) * 0.055, p: [R() * T, R() * T, R() * T, R() * T], c: 0.3 + R() * 0.4, k: R() < 0.6 ? 0.055 : 0.015, d: R() < 0.5 ? 1 : -1, x: R() });
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const z = (1 - (j + 0.5) / h) * 1.464, x = (i + 0.5) / w * 2.44, rz = z / bw - J, r = ((Math.floor(rz) % rows) + rows) % rows, v = rz - Math.floor(rz), xx = (x - PLANK(r) + 2.44) % 2.44, n = xx < 1.22 ? 0 : 1, u = (xx % 1.22) / 1.22, b = B[r * 2 + n], [a, q, s, e] = b.p;
    const bend = 0.05 * Math.sin(u * 4 + a) + 0.025 * Math.sin(u * 9 + q), y = v + bend;
    let k = 1 + b.tone + 0.024 * Math.sin(y * 24 + s + 1.4 * Math.sin(u * 5 + e)) + 0.024 * Math.sin(y * 61 + e + 1.1 * Math.sin(u * 7 + a)) + 0.016 * Math.sin(u * 6 + y * 5 + q);
    const cy = (v - b.c + 0.5 * bend) * 3.4, f = cy * cy * 1.5 + b.d * (u - b.x) * 5.5;                       // the flame of the wood: tone that opens along the board
    k += b.k * Math.sin(f * 7) * Math.exp(-((u - b.x) ** 2) * 9 - cy * cy * 0.8);
    const jz = Math.min(v, 1 - v) * bw, jx = Math.min(u, 1 - u) * 1.22; k *= 1 - 0.08 * Math.max(0, 1 - jz / 0.0024) - 0.10 * Math.max(0, 1 - jx / 0.0032);
    const o = (j * w + i) * 4; im.data[o] = 128 * k; im.data[o + 1] = 120 * k; im.data[o + 2] = 112 * k; im.data[o + 3] = 255;
  }
  g.putImageData(im, 0, 0);
});
const greyPlanks = () => canvasTex(1536, 920, (g, w, h) => {
  const low = greyTones(); g.imageSmoothingQuality = 'high'; g.drawImage(low.image, 0, 0, w, h); low.dispose();
  const R = rng(514), px = w / 2.44, bh = h / 8, J = 0.546;                       // (the rows as in the tones: board r lies between v = r + J and r + 1 + J, counted from the picture's foot)
  for (let r = -1; r < 8; r++) {
    const y1 = h - (r + J) * bh, y0 = y1 - bh, ends = [0, 1, 2, 3].map(i => (PLANK((r + 8) % 8) + i * 1.22 - 1.22) * px);
    for (let i = 0; i < 3; i++) {
      const a = ends[i], b = ends[i + 1]; g.save(); g.beginPath(); g.rect(a, y0 + 1, b - a, bh - 2); g.clip();
      for (let k = 0; k < 150; k++) { const x = a + (R() * 1.3 - 0.3) * (b - a), q = 50 + R() * R() * 420, y = y0 + R() * bh, d = (R() - 0.5) * 5, dark = R() < 0.72; g.strokeStyle = dark ? `rgba(46,39,34,${(0.03 + R() * 0.085).toFixed(3)})` : `rgba(196,187,176,${(0.03 + R() * 0.06).toFixed(3)})`; g.lineWidth = 0.7 + R() * 1.2; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + q * 0.5, y + d, x + q, y + d * 0.4); g.stroke(); }
      const seed = (r + 8) % 8 * 3 + i % 2, S = rng(900 + seed); for (let q = S() < 0.75 ? 1 + (S() < 0.4 ? 1 : 0) : 0; q > 0; q--) {   // the arches: one in another, opening along the board, pale lines with a dark one beside (IMG_9528)
        const dir = S() < 0.5 ? 1 : -1, cx = a + (0.15 + 0.7 * S()) * (b - a), cy = y0 + (0.30 + 0.40 * S()) * bh, n = 9 + Math.floor(S() * 9), wob = S() * 6;
        for (let k = 0, x = cx, s = 3; k < n; k++) {
          x -= dir * (6 + 7 * S()); s += 2.2 + 2.4 * S(); const L = 120 + k * 24 + S() * 70, w1 = (S() - 0.5) * 3, line = (dy, c, lw) => { g.strokeStyle = c; g.lineWidth = lw; g.beginPath(); g.moveTo(x + dir * L, cy - s * 1.2 + dy); g.bezierCurveTo(x + dir * L * 0.55, cy - s * 1.12 + dy + w1, x + dir * L * 0.09, cy - s * 0.74 + dy, x + dir * 1.5 * Math.sin(k * 0.8 + wob), cy + w1 * 0.6 + dy); g.bezierCurveTo(x + dir * L * 0.09, cy + s * 0.74 + dy, x + dir * L * 0.55, cy + s * 1.08 + dy - w1, x + dir * L, cy + s * 1.22 + dy); g.stroke(); };
          line(1.4, `rgba(44,37,32,${(0.10 + S() * 0.10).toFixed(3)})`, 1.4); line(0, `rgba(216,206,192,${(0.13 + S() * 0.20).toFixed(3)})`, 0.9 + S() * 0.9);
        }
      }
      g.restore(); g.fillStyle = 'rgba(34,28,25,0.30)'; g.fillRect(b - 1, y0, 1.4, bh);
    }
    g.fillStyle = 'rgba(34,28,25,0.26)'; g.fillRect(0, y1 - 0.8, w, 1.4);
  }
}, { aniso: 16 });
export function mats() {
  if (MAT) return MAT;
  const popcorn = canvasTex(256, 256, (g, w, h) => {                    // the sprayed ceiling of every room (IMG_9884, IMG_0310)
    g.fillStyle = '#f3f1eb'; g.fillRect(0, 0, w, h); const R = rng(41);
    for (let i = 0; i < 5200; i++) { const x = R() * w, y = R() * h, r = 0.6 + R() * 1.7, v = R(); g.fillStyle = v < 0.5 ? 'rgba(255,255,252,0.6)' : 'rgba(160,154,142,0.22)'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); }
  });
  const std = o => new THREE.MeshStandardMaterial(o);
  MAT = {
    wall: M.paint('#e3e0d9'),                                          // white going grey in the shade (every picture)
    ceil: std({ map: popcorn, roughness: 1 }),
    tile: M.whiteTile(),                                               // white tiles of a foot, grey joints (IMG_8986, IMG_9860)
    bathTile: std({ map: M.whiteTile().map, color: '#f1e6d2', roughness: 0.4 }),
    grey: (t => std({ map: t, normalMap: cutRelief(t.image, { w: 2.44, h: 1.464, deep: 0.0012 }), roughness: 0.42 }))(greyPlanks()),                  // his room's floor and the landing: wide grey-brown boards, the grain in tall arches (IMG_9884, IMG_6681, IMG_7548)
    plaster: std({ map: plaster(), normalMap: plasterSkin(), roughness: 0.88 }),   // his room's walls: a cool white, trowelled rough (IMG_6961, IMG_7353, IMG_9884)
    popcorn: std({ map: popcornTex(), roughness: 1 }),
    across: ['#cfd3d6', '#e9ecee', '#7d9bb0', '#b3c6d2'].map(c => { const q = new THREE.MeshBasicMaterial({ color: c }); q.userData.day = new THREE.Color(c); q.userData.noCast = true; return q; }),   // the building across the yard: how bright it stands behind the blinds is the hour's (room.js, setHour) — lit as the sun lights it, not as the room is
    white: M.plain('#f2f0ea', 0.55), trim: M.plain('#f4f3ee', 0.5), carpet: M.plain('#8d877c', 0.98), rail: M.plain('#efede4', 0.5),
    red: M.plain('#a8472f', 0.6), brass: M.plain('#c7a352', 0.3, 0.9), steel: M.plain('#c4c7c9', 0.35, 0.9), alu: M.plain('#b9bcbd', 0.4, 0.7),
    blind: M.plain('#efede6', 0.75), frost: std({ color: '#eef1ef', roughness: 0.9, transparent: true, opacity: 0.86 }),
    dark: M.plain('#2b2b2e', 0.5),
  };
  MAT.frost.userData.noCast = true;
  return MAT;
}

/** vertical blinds over an opening a0…a1 of a wall running east–west at z (the room is on the side `s`: +1 south of it):
    slats 9 cm wide, turned a little; `open` of the width left bare at the far end from `to` (+1: they hang from the west end on) */
export function blinds(b, a0, a1, y0, y1, z, s, open = 0, to = 1, turn = 28) {
  const m = mats(), o = { rail: m.white, slat: m.blind, open, turn };
  if (s > 0) { b.push(0, 0, z, 0); verticalBlinds(b, a0, a1, y0, y1, { ...o, from: to }); }
  else { b.push(0, 0, z, 180); verticalBlinds(b, -a1, -a0, y0, y1, { ...o, from: -to }); }
  b.pop();
}

/** an American outlet on a wall: a plate and its two sockets; axis: the way it looks */
function outlet(b, x, y, z, axis) {
  const p = M.plain('#f3f1ea', 0.45), d = M.plain('#8d8a82', 0.6);
  b.push(x, y, z, { '+z': 0, '-x': 90, '-z': 180, '+x': 270 }[axis]);
  b.box(p, -0.035, -0.057, 0, 0.035, 0.057, 0.006, { cast: false }); for (const v of [-0.024, 0.024]) { b.box(d, -0.012, v - 0.007, 0.006, -0.008, v + 0.007, 0.007, { cast: false }); b.box(d, 0.008, v - 0.007, 0.006, 0.012, v + 0.007, 0.007, { cast: false }); }
  b.pop();
}

export function buildShell(b) {
  const m = mats(), wall = makeWall(H), paint = m.wall, S = P.STAIR, B = P.BLOCK, K = P.KITCHEN;
  const GL = { uv: [2.44, 1.464], uvw: true }, TL = { uv: [1.22, 1.22], uvw: true };

  /* ── floors ── */
  b.box(m.grey, 0, -0.03, 0, W, 0, P.TILE_Z, { uv: [2.44, 1.464], uvw: true, grain: 'z' });   // the same laminate as upstairs (IMG_7645, 9532); which way its boards run here is by eye
  b.box(m.tile, 0, -0.03, P.TILE_Z, W, 0, D, TL);
  const up = [[0, 0, S.x0, D], [S.x0, S.z1, W, D]];                    // the upper floor: everything but the stair's well
  for (const [x0, z0, x1, z1] of up) { b.box(m.white, x0, H + 0.005, z0, x1, UP - 0.012, z1, {}); b.quad(m.ceil, '-y', (x0 + x1) / 2, H, (z0 + z1) / 2, x1 - x0, z1 - z0, { uv: [1.2, 1.2], cast: false }); }
  b.box(m.grey, 0, UP - 0.012, 0, S.x0, UP, D, GL); b.box(m.grey, S.x0, UP - 0.012, S.z1, W, UP, P.BATH.z0, GL);
  b.box(m.bathTile, P.BATH.x0, UP - 0.012, P.BATH.z0, W, UP + 0.002, D, TL);
  b.box(m.white, S.x0 - 0.02, H, 0, S.x0, UP, S.z1, {});                 // the floor's edge along the well
  b.quad(m.ceil, '-y', W / 2, TOP - 0.004, P.ROOM.z0 / 2, W, P.ROOM.z0, { uv: [1.2, 1.2], cast: false }); b.quad(m.ceil, '-y', (P.ROOM.x1 + W) / 2, TOP - 0.004, (P.ROOM.z0 + D) / 2, W - P.ROOM.x1, D - P.ROOM.z0, { uv: [1.2, 1.2], cast: false });
  b.quad(m.popcorn, '-y', P.ROOM.x1 / 2, TOP - 0.004, (P.ROOM.z0 + D) / 2, P.ROOM.x1, D - P.ROOM.z0, { uv: [1.1, 1.1], cast: false });
  b.box(m.white, -T, TOP, -T, W + T, TOP + 0.2, D + T, {});              // (the roof's underside closed, so that no sky shows at a seam)

  /* ── the ground floor's walls ── */
  const F = P.FRONT;
  wall(b, 'x', -T, 0, -T, W + T, [{ a: F.window.x0, b: F.window.x1, y0: F.window.y0, y1: F.window.y1 }, { a: F.door.x0, b: F.door.x1, y1: F.door.y1 }], paint, paint, UP);
  wall(b, 'x', D, D + T, -T, W + T, [{ a: P.SLIDER.x0, b: P.SLIDER.x1, y1: P.SLIDER.y1 }], paint, paint, UP);
  wall(b, 'z', -T, 0, 0, D, [], paint, paint, UP); wall(b, 'z', W, W + T, 0, D, [], paint, paint, UP);
  const bw = P.PART / 2;
  wall(b, 'z', B.x0 - bw, B.x0 + bw, B.z0 - bw, B.z1 + bw, [{ a: B.door.z0, b: B.door.z1, y1: B.door.y1 }], paint);                 // its west face: the television's wall, the door
  wall(b, 'x', B.z0 - bw, B.z0 + bw, B.x0 - bw, S.x0, [], paint); wall(b, 'x', B.z0 - bw, B.z0 + bw, S.x0, W, [], paint, paint, 1.85);   // its north face, lower where the flight passes over
  wall(b, 'z', S.x0 - bw, S.x0 + bw, B.z0 + bw, S.z1, [], paint);                                                                    // beside the flight's last treads
  wall(b, 'x', B.z1 - bw, B.z1 + bw, B.x0 - bw, W, [], paint);                                                                        // its south face: the kitchen's wall
  // the block's door: shut (what is behind it is not known)
  b.box(m.white, B.x0 - 0.02, 0.01, B.door.z0 + 0.03, B.x0 + 0.02, B.door.y1 - 0.01, B.door.z1 - 0.03, { solid: true });
  casing(b, 'z', B.door.z0, B.door.z1, B.door.y1, B.x0 - bw, B.x0 + bw, m.trim, 0.03, 0.014, 0.075);
  b.sphere(m.steel, B.x0 - 0.075, 0.98, B.door.z1 - 0.11, 0.028, { seg: 10, cast: false });
  switchPlate(b, B.x0 - bw - 0.008, 1.2, B.door.z1 + 0.2, '+x');

  /* ── the front door (shut: it is the way out) and what hangs by it ── */
  const d = F.door;
  b.box(m.white, d.x0 + 0.02, 0.012, -T * 0.72, d.x1 - 0.02, d.y1 - 0.01, -T * 0.72 + 0.04, { solid: true });                                     // white inside …
  b.box(m.red, d.x0 + 0.02, 0.012, -T * 0.72 - 0.006, d.x1 - 0.02, d.y1 - 0.01, -T * 0.72, { cast: false });                          // … terracotta outside (IMG_9894)
  casing(b, 'x', d.x0, d.x1, d.y1, -T, 0, m.trim, 0.03, 0.012, 0.07);
  b.sphere(m.brass, d.x0 + 0.1, 0.96, -T * 0.72 + 0.075, 0.03, { seg: 10, cast: false }); b.cyl(m.brass, d.x0 + 0.1, 1.2, -T * 0.72 + 0.04, 0.027, 0.03, { rx: 90, seg: 10, cast: false });   // knob, deadbolt (IMG_0317)
  b.box(M.plain('#d9d2bd', 0.6), F.chime[0] - 0.07, F.chime[1] - 0.09, 0, F.chime[0] + 0.07, F.chime[1] + 0.09, 0.045, { cast: false });   // the chime's box
  switchPlate(b, F.switch[0], F.switch[1], 0, '+z'); switchPlate(b, F.switch[0] - 0.13, F.switch[1], 0, '+z');
  b.box(m.dark, d.x0 - 0.02, 0, 0.05, d.x1 + 0.02, 0.012, 0.6, { cast: false });                                                    // the mat inside the door (IMG_0315)

  /* ── the front window, the sliding door at the back ── */
  const fw = F.window;
  windowFrame(b, 'x', fw.x0, fw.x1, fw.y0, fw.y1, -T / 2, { mull: fw.lights - 1, t: 0.04 });
  b.box(m.trim, fw.x0 - 0.02, fw.y0 - 0.03, -0.01, fw.x1 + 0.02, fw.y0, 0.05, { cast: false });                                      // the sill
  blinds(b, fw.x0 - 0.04, fw.x1 + 0.04, fw.y0 - 0.02, fw.y1 + 0.03, 0, 1, 0, 1, 34);
  const sl = P.SLIDER, mid = (sl.x0 + sl.x1) / 2, zc = D + T / 2;
  for (const [x0, x1, grid] of [[sl.x0, mid + 0.02, false], [mid - 0.02, sl.x1, true]]) {                                             // the west leaf fixed, the east one slides and wears a white grid
    const fz = grid ? zc + 0.025 : zc - 0.025;
    b.box(m.alu, x0, 0.02, fz - 0.02, x0 + 0.045, sl.y1, fz + 0.02, {}); b.box(m.alu, x1 - 0.045, 0.02, fz - 0.02, x1, sl.y1, fz + 0.02, {});
    b.box(m.alu, x0, 0.02, fz - 0.02, x1, 0.08, fz + 0.02, {}); b.box(m.alu, x0, sl.y1 - 0.045, fz - 0.02, x1, sl.y1, fz + 0.02, {});
    b.box(M.glass('#cfe1e3', 0.14), x0 + 0.045, 0.08, fz - 0.003, x1 - 0.045, sl.y1 - 0.045, fz + 0.003, { cast: false });
    if (grid) {
      for (let i = 1; i < 3; i++) { const x = x0 + (x1 - x0) * i / 3; b.box(m.trim, x - 0.012, 0.08, fz - 0.03, x + 0.012, sl.y1 - 0.045, fz - 0.016, { cast: false }); }
      for (let j = 1; j < 5; j++) { const y = 0.08 + (sl.y1 - 0.125) * j / 5; b.box(m.trim, x0 + 0.045, y - 0.012, fz - 0.03, x1 - 0.045, y + 0.012, fz - 0.016, { cast: false }); }
      b.box(m.dark, x0 + 0.01, 0.95, fz - 0.05, x0 + 0.04, 1.12, fz - 0.02, { cast: false });                                          // its handle
    }
  }
  b.box(m.alu, sl.x0, 0, D, sl.x1, 0.02, D + T, {});
  blinds(b, sl.x0 - 0.05, sl.x1 + 0.05, 0.03, sl.y1 + 0.04, D, -1, 0.3, 1, 22);                                                    // drawn back from the east leaf (IMG_8986)

  /* ── the stair ── */
  const r = S.rise, g = S.going, xr = S.x0 + 0.03;
  for (let k = 0; k < S.n - 1; k++) {
    const y = (k + 1) * r, z = S.z0 + k * g;
    b.box(m.carpet, S.x0 + 0.05, y - 0.075, z - 0.025, W - 0.01, y, z + g + 0.005, {});                                               // a tread, wrapped in carpet
    b.box(m.rail, xr - 0.011, y - 0.2, z + g / 2 - 0.011, xr + 0.011, y + r / 2 + S.rail, z + g / 2 + 0.011, { cast: false });       // its baluster
    b.solid(S.x0 - 0.02, y - 0.2, z, S.x0 + 0.06, y + 0.95, z + g);
  }
  for (const x of [S.x0 + 0.13, W - 0.1]) b.bar(m.rail, x, r - 0.2, S.z0, x, UP - 0.2 + r, S.z1, 0.05, { t2: 0.2 });                  // the two stringers
  b.bar(m.rail, xr, r + S.rail - r / 2, S.z0, xr, UP + S.rail + r / 2, S.z1, 0.045, { t2: 0.05 });                                    // the hand rail
  b.box(m.rail, xr - 0.025, 0, S.z0 - 0.06, xr + 0.025, r + S.rail, S.z0 - 0.01, {});                                                 // the post at its foot
  // the upper floor's edge beside the flight: a level rail from the stair's head back to the wall (GUESSED: the pictures show the sloping rail only)
  const L = P.LANDING.strip;
  b.box(m.rail, xr - 0.025, UP, S.z1 - 0.03, xr + 0.025, UP + S.rail + 0.02, S.z1 + 0.02, {});
  b.box(m.rail, xr - 0.022, UP + S.rail - 0.02, L.z0, xr + 0.022, UP + S.rail + 0.02, S.z1, {});
  for (let z = L.z0 + 0.12; z < S.z1 - 0.05; z += 0.125) b.box(m.rail, xr - 0.01, UP, z - 0.01, xr + 0.01, UP + S.rail, z + 0.01, { cast: false });
  b.solid(S.x0 - 0.03, UP, L.z0, S.x0 + 0.07, UP + 0.95, S.z1 + 0.04);

  /* ── the upper floor's walls (laid down from the upper floor's own level) ── */
  b.push(0, UP, 0, 0, true);
  const R = P.ROOM, BA = P.BATH, hw = P.PART / 2;
  wall(b, 'x', -T, 0, -T, W + T, [], paint);
  wall(b, 'x', D, D + T, -T, R.x1 + 0.05, [{ a: R.window.x0, b: R.window.x1, y0: R.window.y0, y1: R.window.y1 }], m.plaster); wall(b, 'x', D, D + T, R.x1 + 0.05, W + T, [{ a: BA.window.x0, b: BA.window.x1, y0: BA.window.y0, y1: BA.window.y1 }], paint);
  wall(b, 'z', -T, 0, 0, R.z0, [], paint); wall(b, 'z', -T, 0, R.z0, D, [], m.plaster); wall(b, 'z', W, W + T, 0, D, [], paint);
  wall(b, 'z', S.x0 - hw, S.x0 + hw, 0, L.z0, [], paint);                                                                            // the well's wall beside the front room
  const fd = P.FRONT_ROOM_DOOR;
  wall(b, 'x', L.z0 - P.PART, L.z0, 0, S.x0 + hw, [{ a: fd.x0, b: fd.x1, y1: 2.03 }], paint);                                        // the front room's wall and door
  wall(b, 'z', L.x0 - P.PART, L.x0, L.z0, S.z1 + hw, [], paint);                                                                    // the strip's west side
  wall(b, 'x', S.z1 - hw, S.z1 + hw, R.x1, L.x0, [], paint);
  wall(b, 'z', R.x1, R.x1 + P.PART, S.z1 - hw, D, [{ a: R.door.z0, b: R.door.z1, y1: R.door.y1 }], m.plaster, paint);                          // between his room and the landing
  wall(b, 'x', R.z0 - P.PART, R.z0, 0, R.x1, [{ a: R.closet.x0, b: R.closet.x1, y1: R.closet.y1 }], m.plaster);                          // his room's north wall, the closet's mouth in it
  wall(b, 'x', R.closet.z0 - P.PART, R.closet.z0, R.closet.x0 - P.PART, R.closet.x1 + P.PART, [], paint);
  wall(b, 'z', R.closet.x0 - P.PART, R.closet.x0, R.closet.z0, R.z0 - P.PART, [], paint); wall(b, 'z', R.closet.x1, R.closet.x1 + P.PART, R.closet.z0, R.z0 - P.PART, [], paint);
  wall(b, 'x', BA.z0 - P.PART, BA.z0, R.x1 + P.PART, W, [{ a: BA.door.x0, b: BA.door.x1, y1: BA.door.y1 }], paint, m.wall);            // the bathroom's wall and door
  wall(b, 'z', BA.x0 - P.PART, BA.x0, BA.z0, D, [], paint);
  // doors: the front room's shut; his and the bathroom's standing open
  b.box(m.white, fd.x0 + 0.02, 0.01, L.z0 - 0.07, fd.x1 - 0.02, 2.02, L.z0 - 0.03, { solid: true }); casing(b, 'x', fd.x0, fd.x1, 2.03, L.z0 - P.PART, L.z0, m.trim, 0.03, 0.014, 0.07);
  b.sphere(m.steel, fd.x0 + 0.09, 0.98, L.z0 + 0.03, 0.028, { seg: 10, cast: false });
  casing(b, 'z', R.door.z0, R.door.z1, R.door.y1, R.x1, R.x1 + P.PART, m.trim, 0.03, 0.014, 0.07);
  b.solid(R.x1 - 0.74, 0.01, R.door.z0 - 0.006, R.x1 - 0.01, 2.02, R.door.z0 + 0.03);                                               // his door, swung in against the north wall (drawn in room.js)
  b.box(M.plain('#f3f1ea', 0.45), R.x1 - 0.006, R.switch[1] - 0.057, R.switch[0] - 0.035, R.x1, R.switch[1] + 0.057, R.switch[0] + 0.035, { cast: false }); b.box(M.plain('#e9e7df', 0.4), R.x1 - 0.016, R.switch[1] - 0.004, R.switch[0] - 0.005, R.x1 - 0.006, R.switch[1] + 0.014, R.switch[0] + 0.005, { cast: false });                                                                        // the switch between the door and the piano (IMG_7355)
  casing(b, 'x', BA.door.x0, BA.door.x1, BA.door.y1, BA.z0 - P.PART, BA.z0, m.trim, 0.03, 0.014, 0.07);
  b.box(m.white, BA.x0 + 0.01, 0.01, BA.z0 + 0.03, BA.x0 + 0.05, 2.02, BA.z0 + 0.72, {});
  // his window and the bathroom's
  windowFrame(b, 'x', R.window.x0, R.window.x1, R.window.y0, R.window.y1, D + T - 0.035, { mull: 1, t: 0.03, d: 0.05, mat: M.plain('#6c6964', 0.42, 0.35) });   // bronze-grey aluminium, set in the wall's outer half; the blinds hang in the recess before it (rooms.js: they turn with the hour)
  windowFrame(b, 'x', BA.window.x0, BA.window.x1, BA.window.y0, BA.window.y1, D + T / 2, { mull: 1, t: 0.035, mat: m.alu, glass: false });
  b.box(m.frost, BA.window.x0 + 0.03, BA.window.y0 + 0.03, D + T / 2 - 0.004, BA.window.x1 - 0.03, BA.window.y1 - 0.03, D + T / 2 + 0.004, { cast: false });
  // the wall heater's louvred front in his east wall (IMG_9884), the outlets under the window
  const hz = R.heater;
  { const f = m.steel, x = R.x1, e = 0.045; b.box(m.dark, x - 0.006, hz.y0, hz.z0, x, hz.y1, hz.z1, { cast: false });
    b.box(f, x - 0.016, hz.y0, hz.z0, x, hz.y0 + e, hz.z1, { cast: false }); b.box(f, x - 0.016, hz.y1 - e, hz.z0, x, hz.y1, hz.z1, { cast: false }); b.box(f, x - 0.016, hz.y0, hz.z0, x, hz.y1, hz.z0 + e, { cast: false }); b.box(f, x - 0.016, hz.y0, hz.z1 - e, x, hz.y1, hz.z1, { cast: false });
    for (let y = hz.y0 + 0.065; y < hz.y1 - 0.05; y += 0.026) b.box(f, x - 0.014, y, hz.z0 + e, x - 0.006, y + 0.009, hz.z1 - e, { cast: false }); b.box(f, x - 0.015, hz.y0 + e, (hz.z0 + hz.z1) / 2 - 0.006, x - 0.005, hz.y1 - e, (hz.z0 + hz.z1) / 2 + 0.006, { cast: false }); }
  for (const [x, y] of R.outlets.south) outlet(b, x, y, D, '-z'); for (const [z, y] of R.outlets.east) outlet(b, R.x1, y, z, '-x'); for (const [z, y] of R.outlets.west) outlet(b, 0, y, z, '+x');
  // white skirtings in his room
  for (const [x0, z0, x1, z1] of [[0, R.z0, 0.012, D], [0, D - 0.012, R.x1, D], [R.x1 - 0.012, R.door.z1 + 0.07, R.x1, D], [0, R.z0, R.closet.x0, R.z0 + 0.012], [R.closet.x1, R.z0, R.x1, R.z0 + 0.012]]) b.box(m.trim, x0, 0, z0, x1, 0.09, z1, { cast: false });
  b.pop();
  // … and in the living room
  for (const [x0, z0, x1, z1] of [[0, 0, 0.012, P.TILE_Z], [0, 0, F.door.x0 - 0.08, 0.012], [B.x0 - bw - 0.012, B.z0 - bw, B.x0 - bw, B.door.z0 - 0.08]]) b.box(m.trim, x0, 0, z0, x1, 0.09, z1, { cast: false });

  /* ── what shows through the glass: the pool court to the north, a yard and the next building to the south (simple, far) ── */
  const peach = M.plain('#e3bf9f', 0.95), teal = M.plain('#2d7c75', 0.7), deck = M.plain('#cdb89a', 0.95), pool = M.plain('#58b7cf', 0.25), shingle = M.plain('#6c6d6b', 0.95);
  b.noSolid = true;
  b.box(deck, -9, -0.16, -9.2, W + 12, -0.03, -T, { cast: false });
  b.box(pool, -3.85, -0.12, -6.45, 6.15, -0.025, -2.25, { cast: false });                                                            // the pool (the map: 9.7 × 4.2 m; his pictures of 24/3/2020)
  b.box(peach, -9, -0.03, -9.0, W + 12, 6.2, -8.75, {}); b.box(teal, -9, 6.0, -8.72, W + 12, 6.25, -8.6, { cast: false }); b.box(shingle, -9, 6.2, -9.6, W + 12, 6.9, -8.5, {});   // the north wing across the court
  for (const x of [-2.6, 3.4, 9.2]) { b.box(m.red, x, 0, -8.75, x + 0.9, 2.03, -8.72, { cast: false }); b.box(M.plain('#dfe6e8', 0.3), x + 1.6, 0.9, -8.75, x + 3.8, 2.05, -8.72, { cast: false }); b.box(M.plain('#dfe6e8', 0.3), x + 1.6, 3.7, -8.75, x + 3.6, 4.75, -8.72, { cast: false }); }
  b.box(deck, -9, -0.16, D + T, W + 12, -0.04, D + 16, { cast: false });
  b.box(M.plain('#8a7a66', 0.95), -3, 0, D + 2.6, W + 3, 1.8, D + 2.68, {});                                                         // a fence across the yard behind the sliding door — GUESSED
  { // the next building (The Anza North), as his window shows it: pale plaster, two windows with blinds, a small vent (IMG_8697, IMG_8698)
    const A = P.ROOM.across, st = m.across[0], fr = m.across[1], gl = m.across[2], sl = m.across[3], y0 = UP + A.y0, y1 = UP + A.y1;
    b.box(st, -9, 0, A.z, W + 12, UP + 5.6, A.z + 0.3, {}); b.box(shingle, -9, UP + 5.5, A.z - 0.5, W + 12, UP + 5.7, A.z + 0.4, {});
    for (const [x0, x1] of A.windows) { b.box(fr, x0 - 0.07, y0 - 0.07, A.z - 0.04, x1 + 0.07, y1 + 0.07, A.z, { cast: false }); b.box(gl, x0, y0, A.z - 0.05, x1, y1, A.z - 0.04, { cast: false }); b.box(fr, (x0 + x1) / 2 - 0.03, y0, A.z - 0.06, (x0 + x1) / 2 + 0.03, y1, A.z - 0.04, { cast: false }); for (let x = x0 + 0.06; x < x1 - 0.05; x += 0.11) b.box(sl, x, y0 + 0.02, A.z - 0.055, x + 0.075, y1 - 0.02, A.z - 0.05, { cast: false }); }
    b.box(M.plain('#b7b3a8', 0.7), A.vent[0] - 0.16, UP + A.vent[1] - 0.06, A.z - 0.02, A.vent[0] + 0.16, UP + A.vent[1] + 0.06, A.z, { cast: false }); }
                                                         // the next building (The Anza North)
  b.noSolid = false;
}
