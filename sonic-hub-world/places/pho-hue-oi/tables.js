/* The tables and chairs of the room and what stands on a table of such a shop: the tray of chilli jars and shakers,
   the red sauce and the dark one, the basket of spoons and chopsticks — and, on the two tables his party sat at, what
   his pictures of 14:36–14:40 show while they waited for the phở: plates of bean sprouts, basil and lime, small
   celadon bowls, blue tumblers of iced water, a Thai tea, the children's cups with lids. */
import * as THREE from 'three';
import { M, rng } from '../../engine/tex.js';
import { ladderChair, pedestalTable, bowl, plate, tumbler, bottle, blob } from '../../engine/furn.js';
import { X } from './mat.js';
import * as P from './plan.js';

const { TABLE, TWO, CHAIR, TABLES, HIS } = P;
const plain = (c, r = 0.5) => M.plain(c, r);

/** the tray of condiments: two jars of chilli (one in oil, one ground), salt and pepper, and at its end the two sauces.
    The tray's long side runs along local x; the sauces stand beyond its +x end. */
function caddy(b, x, y, z, ry = 0) {
  b.push(x, y, z, ry);
  b.box(X.black(), -0.105, 0, -0.07, 0.105, 0.012, 0.07);
  for (const [x0, x1, z0, z1] of [[-0.105, -0.099, -0.07, 0.07], [0.099, 0.105, -0.07, 0.07], [-0.105, 0.105, -0.07, -0.064], [-0.105, 0.105, 0.064, 0.07]]) b.box(X.black(), x0, 0.012, z0, x1, 0.028, z1);
  for (const [jx, col] of [[-0.055, '#7c2410'], [0.028, '#9a3414']]) {            // glass jars with their domed lids
    b.cyl(plain(col, 0.35), jx, 0.014, 0, 0.031, 0.05, { seg: 12 }); b.cyl(M.glass('#e9efef', 0.3), jx, 0.012, 0, 0.036, 0.062, { seg: 12, cast: false });
    b.sphere(plain('#dfe3e2', 0.25), jx, 0.076, 0, 0.036, { sy: 0.45, seg: 10 }); b.sphere(plain('#dfe3e2', 0.25), jx, 0.095, 0, 0.009, { seg: 6 });
  }
  for (const [sz, col] of [[-0.032, '#f2f1ec'], [0.032, '#4a4038']]) { b.cyl(plain(col, 0.3), 0.08, 0.014, sz, 0.016, 0.05, { seg: 8 }); b.cyl(X.steel(), 0.08, 0.064, sz, 0.017, 0.016, { r2: 0.012, seg: 8 }); }
  bottle(b, '#c2311c', 0.15, 0, -0.02, 0.03, 0.225, '#2f8f3a');                    // the red chilli sauce with its green cap
  bottle(b, '#2b1710', 0.2, 0, 0.045, 0.027, 0.205, '#c3261d'); b.cyl(plain('#e7dfc6', 0.6), 0.2, 0.05, 0.045, 0.0278, 0.065, { seg: 10, cast: false });   // the dark sauce, a paper label round it
  b.pop();
}
/** the basket: red soup spoons and chopsticks in white paper sleeves */
function basket(b, x, y, z, ry = 0, seed = 1) {
  const R = rng(seed * 17 + 3), wick = plain('#d7c08a', 0.85);
  b.push(x, y, z, ry);
  bowl(b, wick, 0, 0, 0, 0.105, 0.068, { seg: 14 });
  for (let i = 0; i < 4; i++) { const a = -0.5 + i * 0.3 + (R() - 0.5) * 0.2, sx = -0.03 + i * 0.012, sz = -0.02 + (R() - 0.5) * 0.03; b.push(sx, 0.03 + i * 0.006, sz, a * 57.3); b.sphere(plain('#b8201c', 0.3), 0, 0.012, 0.045, 0.026, { sy: 0.4, sz: 1.35, seg: 8 }); b.box(plain('#b8201c', 0.3), -0.008, 0.012, -0.075, 0.008, 0.02, 0.03); b.pop(); }
  for (let i = 0; i < 5; i++) { const a = 62 + (R() - 0.5) * 30; b.push(0.035 + (R() - 0.5) * 0.03, 0.04 + i * 0.004, 0.01 + (R() - 0.5) * 0.04, a); b.rbox(plain('#f4f2ec', 0.8), 0, 0.03, 0.03, 0.022, 0.006, 0.25, 0, { rx: -14 }); b.pop(); }
  b.pop();
}
/** a plate of what goes into the bowl: bean sprouts, Thai basil, a wedge of lime, slices of green chilli */
function herbs(b, x, y, z, seed = 1) {
  const R = rng(seed * 29 + 11);
  plate(b, plain('#f3f1ea', 0.3), x, y, z, 0.118);
  b.sphere(plain('#eee6cb', 0.6), x, y + 0.016, z, 0.08, { sy: 0.2, sz: 0.85, seg: 10 });
  for (let i = 0; i < 16; i++) { const a = R() * 6.283, r = R() * 0.07, l = 0.03 + R() * 0.03, cx = x + Math.cos(a) * r, cz = z + Math.sin(a) * r * 0.85, d = R() * 6.283; b.bar(plain(R() < 0.7 ? '#f4eed8' : '#e4dab2', 0.6), cx - Math.cos(d) * l, y + 0.026 + R() * 0.012, cz - Math.sin(d) * l, cx + Math.cos(d) * l, y + 0.03 + R() * 0.014, cz + Math.sin(d) * l, 0.005, { round: true, seg: 5, cast: false }); }
  for (let i = 0; i < 7; i++) { const a = R() * 6.283, r = 0.015 + R() * 0.05; b.sphere(plain(['#3f8a35', '#4f9a3c', '#357a30'][i % 3], 0.6), x - 0.015 + Math.cos(a) * r, y + 0.042 + R() * 0.016, z + Math.sin(a) * r, 0.03, { sx: 1.25, sy: 0.12, sz: 0.7, rz: (R() - 0.5) * 50, seg: 8 }); }
  b.sphere(plain('#86c043', 0.45), x + 0.062, y + 0.03, z + 0.03, 0.026, { sx: 1.2, sy: 0.8, sz: 0.85, seg: 8 });
  for (let i = 0; i < 3; i++) b.cyl(plain('#5aa23a', 0.45), x + 0.05 + i * 0.012, y + 0.022 + i * 0.002, z - 0.045 + i * 0.01, 0.011, 0.004, { seg: 8, cast: false });
}
/** a tall cup of Thai iced tea, sealed, a fat straw through the film */
function thaiTea(b, x, y, z) {
  b.cyl(plain('#e4852a', 0.3), x, y, z, 0.034, 0.158, { r2: 0.046, seg: 14 }); b.cyl(plain('#eb9a48', 0.35), x, y + 0.158, z, 0.048, 0.004, { seg: 14 });
  b.bar(plain('#f3f1ea', 0.5), x + 0.008, y + 0.02, z, x + 0.034, y + 0.235, z + 0.012, 0.011, { round: true, seg: 6, cast: false });
}
/** a clear cup of iced water with a flat lid and a thin straw (the children's) */
function lidCup(b, x, y, z) {
  b.cyl(plain('#d3dde2', 0.2), x, y, z, 0.033, 0.118, { r2: 0.043, seg: 12 }); b.cyl(M.glass('#eef3f4', 0.5), x, y + 0.118, z, 0.046, 0.009, { seg: 12, cast: false });
  b.bar(plain('#f3f1ea', 0.5), x + 0.004, y + 0.03, z, x + 0.016, y + 0.2, z + 0.006, 0.006, { round: true, seg: 5, cast: false });
}
const smallBowl = (b, x, y, z) => bowl(b, plain('#c9caa6', 0.35), x, y, z, 0.097, 0.064, { seg: 16 });
/** a laminated menu lying on a table */
const menu = (b, x, y, z, ry) => { b.push(x, y, z, ry); b.box(plain('#f1ece0', 0.35), -0.11, 0, -0.15, 0.11, 0.003, 0.15, { cast: false }); b.box(plain('#b3272b', 0.35), -0.11, 0.003, -0.15, 0.11, 0.0035, -0.09, { cast: false }); b.pop(); };

export function buildTables(b, ctx) {
  const top = X.drift(), h = TABLE.h, tuck = 0.12, cw = CHAIR.w;
  /** a chair at (cx, cz) facing the way `ry` says (0: facing south … the furniture's own +z) */
  const seat = (cx, cz, ry) => { b.push(cx, 0, cz, ry); b.push(-cw / 2, 0, -CHAIR.d / 2, 0); ladderChair(b, { w: cw, d: CHAIR.d, seat: CHAIR.seat, back: CHAIR.back }); b.pop(); b.pop(); };
  for (const [i, t] of TABLES.entries()) {
    if (t.two) {
      /* a table for two against the west wall: 0.76 out from the wall, a chair at its north and its south end */
      const x0 = t.x, z0 = t.z, w = TWO.w, l = TWO.l;
      b.push(x0, 0, z0, 0); pedestalTable(b, w, h, l, { topMat: top, grain: 'x', bases: 1, foot: 0.5 }); b.pop();
      seat(x0 + w / 2, z0 - (CHAIR.d / 2 - tuck), 0); seat(x0 + w / 2, z0 + l + (CHAIR.d / 2 - tuck), 180);
      blob(b, x0, z0 - 0.3, x0 + w, z0 + l + 0.3, 0.32);
      caddy(b, x0 + 0.13, h, z0 + l / 2, 90); basket(b, x0 + 0.36, h, z0 + l / 2, 0, i);
      continue;
    }
    const x0 = t.x, z0 = t.z, w = TABLE.w, l = TABLE.l;
    b.push(x0, 0, z0, 0); pedestalTable(b, w, h, l, { topMat: top, grain: 'z' }); b.pop();
    blob(b, x0 - 0.25, z0, x0 + w + (t.bench ? 0 : 0.25), z0 + l, 0.32);
    /* chairs: on the west side always (they face east); on the east side too where no bench is */
    const off = CHAIR.d / 2 - tuck;
    for (const k of [0.27, 0.73]) {
      const cz = z0 + l * k;
      if (t.his && Math.abs(cz - P.HIS_SEAT.z) < 0.3) seat(P.HIS_SEAT.x - 0.5, cz + 0.2, 255);              // his own chair, pushed back as he got up: the views `ban` and `cua-kinh` are his seat
      else seat(x0 - off, cz, 270);
      if (!t.bench) seat(x0 + w + off, cz, 90);
    }
    if (t.his) continue;                                                                          // his party's two are laid below, as the pictures have them
    /* what stands on every table: the tray and the basket, at the end by the wall or the bench */
    const far = t.bench ? x0 + w - 0.17 : x0 + w / 2;
    caddy(b, far, h, z0 + l / 2 - 0.12, t.bench ? 90 : 0); basket(b, far - (t.bench ? 0.02 : 0), h, z0 + l / 2 + 0.2, 20 * (i % 3), i);
    if (i % 4 === 1) { menu(b, x0 + 0.26, h, z0 + 0.3, 8); menu(b, x0 + 0.3, h, z0 + 0.95, -14); }
  }

  /* ── his table: the two pushed together under the sign. u runs across the table from his side (west) to the bench,
     v along it from its north end; the seam between the two is at v = 1.22 and his chair at about v = 1.4 (7750–7781) ── */
  const U0 = P.TABLES.find(t => t.his).x, V0 = HIS.z0, at = (u, v) => [U0 + u, h, V0 + v];
  herbs(b, ...at(0.22, 0.62), 1); herbs(b, ...at(0.25, 1.66), 2); herbs(b, ...at(0.28, 2.26), 3);
  smallBowl(b, ...at(0.5, 0.95)); smallBowl(b, ...at(0.4, 1.46)); smallBowl(b, ...at(0.38, 2.04)); smallBowl(b, ...at(0.6, 2.18));
  caddy(b, ...at(0.2, 1.0), 90); basket(b, ...at(0.17, 1.36), 12, 7);
  lidCup(b, ...at(0.08, 0.34)); lidCup(b, ...at(0.6, 1.1)); lidCup(b, ...at(0.62, 1.74));
  thaiTea(b, ...at(0.6, 1.52));
  tumbler(b, ...at(0.52, 1.84)); tumbler(b, ...at(0.16, 1.93), { straw: true }); tumbler(b, ...at(0.55, 0.5), { straw: true });
  menu(b, ...at(0.3, 0.2), 80);
  ctx.hot.push({ id: 'ban', pos: [U0 + 0.38, h + 0.22, V0 + 1.41], r: 0.24 });
  ctx.hot.push({ id: 'gia-vi', pos: [U0 + 0.2, h + 0.3, V0 + 1.0], r: 0.13 });
}
