/* Block K4 of the Vạn Bảo estate (32 Vạn Bảo; OSM way 1292544279): five floors of flats along a gallery, flat 507 at
   the WNW end of the top floor. One builder for the block, used by every scene that shows it from outside or from its
   stairs (the street, the stairs); the flat itself still draws its own end of the block (places/van-bao-507/shell.js).

   Frame: the flat's (places/van-bao-507/frame.js) — x across the block (the gallery at x ≈ 0, the street side at
   x 11.4), z along it (the flat's end at z 0…7.5, the far end at z −64.5), y up FROM THE GROUND (the fifth floor at
   13.4). The scene that hosts it turns or lowers it into its own frame.

   What it rests on (see the notes card, "Chỗ nào là đoán"):
   · footprint: the map's outline (11.4 × 72.1 m), which agrees with the flat's own drawing to 0.3 m at the street side
     and 0.1 m at the end wall; the loggias stand 1.1 m out from that end, as the flat has them;
   · floors 3.2 m apart, the ground floor 0.6 m up on a plinth: the flat's drawing (its floor 13.4 m up);
   · the gallery, its balustrade of concrete fins, columns every 3.3 m, yellow wall over an ochre dado, red shutters:
     the 2013 videos (MVI_3109) and the 2013 walk down the stairs (MVI_3110, 1:36–2:58);
   · the stair hall, its two flights a floor with a concrete strip up the middle for wheeling a bicycle, the solid
     parapets with round tops, the tall fins of its outer wall: MVI_3110; where it stands: as the flat draws it;
   · GUESSES: the street side's windows and cages (row by row the same; no photograph of that face), the far end, the
     roof's tanks, any other stair hall along the block (none drawn). */
import * as THREE from 'three';
import { Builder } from '../../engine/kit.js';
import { M, canvasTex } from '../../engine/tex.js';

export const FL = f => 0.6 + (f - 1) * 3.2;            // the level of floor f (1…5) above the ground
export const ROOF = FL(6);                              // 16.6: the top of the roof slab
export const BLOCK = { x0: -0.24, x1: 11.4, z0: -64.5, z1: 7.52 };
export const GAL = { x0: -0.02, x1: 1.78, wall: 1.98 }; // the gallery's floor runs from the balustrade (x0 − 0.2) to the wall
/* the stair hall, let into the balustrade: a landing at each floor, two flights a floor with a half landing between */
export const ST = { x0: -3.12, xo: -2.92, xa: -1.62, xb: -1.44, xi: -0.22, zN: -11.6, zL: -8.4, zH: -5.88, zS: -4.6, rise: 0.16, run: 0.28, n: 10 };
/** the walking surface of flight A (from floor f's landing down towards the half landing) and B (on down to floor f − 1) */
export const flightA = (f, z) => FL(f) - 1.6 * (z - ST.zL) / (ST.zH - ST.zL);
export const flightB = (f, z) => FL(f) - 1.6 - 1.6 * (ST.zH - z) / (ST.zH - ST.zL);
/* the ground floor: from floor 1's landing four steps down inside flight A's width, then a passage out of the hall's
   south end to the lane (MVI_3110, 2:55–2:58) */
export const GROUND_STEPS = { z0: ST.zL, z1: ST.zL + 3 * ST.run, rise: 0.15 };

const finsTex = () => canvasTex(128, 64, (g, w, h) => { g.fillStyle = '#2a2824'; g.fillRect(0, 0, w, h); g.fillStyle = '#d9d1bb'; for (let i = 0; i < 4; i++) g.fillRect(i * 32, 0, 13, h); g.fillStyle = 'rgba(0,0,0,0.15)'; for (let i = 0; i < 4; i++) g.fillRect(i * 32 + 10, 0, 3, h); });

/** the gallery of floor f from z0 to z1 (z0 < z1): its floor, the balustrade (fins or, from far, a band painted with
    them), the columns, the wall of the flats with their doors and windows, the soffit over it */
export function gallery(b, f, z0, z1, o = {}) {
  const y = FL(f), x0 = GAL.x0, x1 = GAL.x1, cc = M.concrete('#e6dcc0', 11, 0.9), detail = o.detail;
  const open = o.openings || [];                                   // stretches of the balustrade left open (the stairs)
  b.box(detail ? M.cement() : cc, x0 - 0.2, y - 0.14, z0, x1, y, z1, { uv: [0.8, 0.8], uvw: true });
  const pieces = []; let a = z0; for (const [p, q] of [...open].sort((u, v) => u[0] - v[0])) { if (p > a) pieces.push([a, p]); a = Math.max(a, q); } if (a < z1) pieces.push([a, z1]);
  for (const [p, q] of pieces) {
    b.box(cc, x0 - 0.2, y, p, x0, y + 0.14, q, { uv: [2, 2] });                         // the curb
    b.box(cc, x0 - 0.22, y + 0.74, p, x0 + 0.02, y + 0.9, q, { uv: [2, 2] });           // the rail
    if (detail) for (let z = q - 0.14; z > p; z -= 0.235) b.box(cc, x0 - 0.16, y + 0.14, Math.max(p, z - 0.085), x0 - 0.04, y + 0.74, z, { uv: [2, 2] });
    else b.box(M.cloth(finsTex(), 0.95), x0 - 0.15, y + 0.14, p, x0 - 0.05, y + 0.74, q, { uv: [0.94, 0.6], uvw: true, cast: false });
  }
  for (let z = -2.5; z > z0; z -= 3.3) if (z < z1) b.box(cc, x0 - 0.24, y, z - 0.24, x0 + 0.02, y + 3.2 - 0.14, z, { uv: [2, 2] });
  // the wall of the flats: yellow over an ochre dado; a door and a window to each flat (6.6 m), red shutters
  const yel = M.concrete('#e6d593', 13, 0.8), och = M.concrete('#c98a45', 14, 0.9);
  b.box(yel, x1, y + 1.05, z0, GAL.wall, y + 3.2 - 0.14, z1, { uv: [2, 2], uvw: true }); b.box(och, x1, y, z0, GAL.wall, y + 1.05, z1, { uv: [2, 2], uvw: true });
  const red = M.plain('#8f2a22', 0.7), dark = M.plain('#1e2226', 0.4), grille = M.plain('#2b2b28', 0.5), shut = M.plain('#ece3c4', 0.8);
  for (let k = 0; ; k++) {
    const zd = -0.9 - k * 6.6; if (zd - 3.6 < z0) break; if (zd > z1) continue;
    // a door (shutters, a steel gate in front on some), and the window beside it
    b.box(shut, x1 - 0.03, y, zd - 0.85, x1, y + 2.1, zd, { cast: false });
    if (detail) { for (let yy = y + 0.25; yy < y + 2.0; yy += 0.07) b.box(M.plain('#d8cfae', 0.8), x1 - 0.04, yy, zd - 0.79, x1 - 0.028, yy + 0.04, zd - 0.06, { cast: false }); }
    if (detail && (k + f) % 3 === 0) for (let zz = zd - 0.86; zz <= zd + 0.001; zz += 0.086) b.box(grille, x1 - 0.075, y + 0.02, zz, x1 - 0.06, y + 2.08, zz + 0.014, { cast: false });
    const w0 = zd - 3.4, w1 = zd - 2.2;
    b.box(dark, x1 - 0.01, y + 1.0, w0, x1, y + 2.1, w1, { cast: false });
    b.box(red, x1 - 0.05, y + 1.0, w0 - 0.36, x1 - 0.01, y + 2.1, w0, { cast: false }); b.box(red, x1 - 0.05, y + 1.0, w1, x1 - 0.01, y + 2.1, w1 + 0.36, { cast: false });
    if (detail) { for (let zz = w0; zz <= w1 + 0.001; zz += 0.2) b.box(grille, x1 - 0.06, y + 1.0, zz - 0.008, x1 - 0.045, y + 2.1, zz + 0.008, { cast: false }); for (const yy of [1.0, 1.55, 2.1]) b.box(grille, x1 - 0.06, y + yy - 0.008, w0, x1 - 0.045, y + yy + 0.008, w1, { cast: false }); }
    if (detail) { // the flat's number over the door: 501, 502… counted from the far end is not known; from the stairs out, as read on the clip (506 by the stairs)
      const no = String(f * 100 + Math.max(1, 6 - k)); b.box(M.cloth(numberTex(no), 0.8), x1 - 0.012, y + 2.22, zd - 0.6, x1 - 0.004, y + 2.42, zd - 0.25, { cast: false });
    }
  }
  b.box(M.plain('#efece4', 0.95), x0 - 0.3, y + 3.2 - 0.36, z0, x1, y + 3.2 - 0.14, z1, { cast: false });   // the soffit (the floor above, from under)
}
const numbers = new Map();
const numberTex = no => { let t = numbers.get(no); if (!t) numbers.set(no, t = canvasTex(64, 32, (g, w, h) => { g.fillStyle = '#f4f1e6'; g.fillRect(0, 0, w, h); g.fillStyle = '#1a2a5a'; g.font = 'bold 22px sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(no, w / 2, h / 2 + 1); }, { repeat: false })); return t; };

/** the stair hall from the ground to the roof: landings, flights, the central parapet, the outer wall of fins */
export function stairHall(b, o = {}) {
  // smooth grey-cream concrete, the steps a shade darker and worn (MVI_3110); the fins plain
  const cc = M.concrete('#d3ccbd', 15, 0.3), step = o.detail ? M.concrete('#aaa497', 16, 0.35) : cc, detail = o.detail, plainC = M.plain('#d9d3c5', 0.9);
  const { xo, xa, xb, xi, zN, zL, zH, zS, rise, run } = ST;
  for (let f = 1; f <= 5; f++) {
    const y = FL(f);
    b.box(step, xo, y - 0.14, zN, xi, y, zL, { uv: [1, 1], uvw: true });                                    // the landing
    if (f >= 2) {
      b.box(step, xo, y - 1.6 - 0.14, zH, xi, y - 1.6, zS, { uv: [1, 1], uvw: true });                     // the half landing below it
      for (let i = 0; i < 9; i++) {
        const ya = y - rise * (i + 1), yb = y - 1.6 - rise * (i + 1);
        b.box(step, xo, ya - 0.18, zL + run * i, xa, ya, zL + run * (i + 1) + 0.02, { uv: [1, 1], uvw: true });                 // flight A, down towards the half landing
        b.box(step, xb, yb - 0.18, zH - run * (i + 1) - 0.02, xi, yb, zH - run * i, { uv: [1, 1], uvw: true });               // flight B, on down
      }
      const L = Math.hypot(zH - zL, 1.6), ang = Math.atan2(1.6, zH - zL) * 180 / Math.PI;
      b.rbox(cc, (xo + xa) / 2, y - 0.8 - 0.32, (zL + zH) / 2, xa - xo, 0.14, L, 0, { rx: ang });              // the slabs under the flights
      b.rbox(cc, (xb + xi) / 2, y - 2.4 - 0.32, (zL + zH) / 2, xi - xb, 0.14, L, 0, { rx: -ang });
      if (detail) {
        // the strip up the middle of each flight, for wheeling a bicycle up (MVI_3110, 1:46)
        const strip = M.concrete('#a49c8a', 17, 0.7);
        b.rbox(strip, (xo + xa) / 2, y - 0.8 + 0.03, (zL + zH) / 2, 0.24, 0.05, L, 0, { rx: ang });
        b.rbox(strip, (xb + xi) / 2, y - 2.4 + 0.03, (zL + zH) / 2, 0.24, 0.05, L, 0, { rx: -ang });
      }
      // the solid parapet between the flights: from flight B up to a rounded top a metre over flight A
      for (let i = 0; i < 9; i++) {
        const z = zL + run * (i + 0.5), top = flightA(f, z) + 0.95, bot = flightB(f, z) - 0.2;
        b.box(cc, xa, bot, zL + run * i, xb, top, zL + run * (i + 1), { uv: [1, 1], uvw: true });
        if (detail) b.box(cc, xa - 0.03, top, zL + run * i, xb + 0.03, top + 0.06, zL + run * (i + 1), { uv: [1, 1] });
      }
    }
  }
  // the ground floor: four steps down from floor 1's landing, the passage to the hall's south end
  { const { z0, rise: r } = GROUND_STEPS; for (let i = 0; i < 3; i++) b.box(step, xo, 0, z0 + run * i, xa, FL(1) - r * (i + 1), z0 + run * (i + 1), { uv: [1, 1], uvw: true }); b.box(step, xo, -0.05, z0 + 3 * run, xa, 0.02, zS, { uv: [1, 1], uvw: true }); }
  b.box(cc, xa, 0, zL, xi, FL(1), zS, { uv: [1, 1], uvw: true });                                       // what flight B of floor 2 comes down onto: the block under it
  // the outer wall: tall fins along the flights (MVI_3110, 2:15–2:20: the flight going up, fins on its outer side),
  // a solid parapet at each landing and half landing with fins over it; the two ends solid
  const fin = plainC;
  for (let z = zN + 0.15; z < zS - 0.05; z += 0.32) b.box(fin, ST.x0 + 0.05, 0, z, xo - 0.05, ROOF - 0.2, z + 0.09, { cast: !!detail });
  const wallC = M.concrete('#e4ddcd', 18, 0.25);
  b.box(wallC, ST.x0, 0, zN - 0.12, xi, ROOF - 0.2, zN, { uv: [2, 2], uvw: true });
  b.box(wallC, ST.x0, 2.1, zS, xi, ROOF - 0.2, zS + 0.12, { uv: [2, 2], uvw: true });
  b.box(wallC, xa, 0, zS, xi, 2.1, zS + 0.12, { uv: [2, 2], uvw: true });
  for (let f = 1; f <= 5; f++) {
    const y = FL(f);
    b.box(cc, ST.x0, y - 0.14, zN, xo, y + 0.95, zL, { uv: [1, 1], uvw: true }); if (detail) b.box(cc, ST.x0 - 0.03, y + 0.95, zN, xo + 0.03, y + 1.01, zL, {});
    if (f >= 2) { b.box(cc, ST.x0, y - 1.6 - 0.14, zH, xo, y - 1.6 + 0.95, zS, { uv: [1, 1], uvw: true }); if (detail) b.box(cc, ST.x0 - 0.03, y - 1.6 + 0.95, zH, xo + 0.03, y - 1.6 + 1.01, zS, {}); }
  }
  b.box(cc, ST.x0 - 0.1, ROOF - 0.25, zN - 0.12, xi, ROOF + 0.15, zS + 0.12, { uv: [2, 2], uvw: true });  // the roof over the hall
}

/** the body of the block: the flats' walls on the street side and the ends, the roof, the loggias; `skip`: stretches of
    the gallery side drawn by someone else (the stairs scene draws its own near the stairs) */
export function body(b, o = {}) {
  const rend = M.concrete('#cfc5a6', 21, 1), cc = M.concrete('#e2d9be', 11, 0.9), dark = M.plain('#20252a', 0.4), frame = M.plain('#e8e4da', 0.8), bars = M.plain('#3a3a36', 0.5), plinth = M.concrete('#9b9384', 23, 1);
  const { x0, x1, z0, z1 } = BLOCK;
  // the walls: the street side, the two ends, and behind the gallery (where the gallery is not drawn, the floors' edges)
  b.box(rend, x1 - 0.22, 0, z0, x1, ROOF, z1, { uv: [3, 3], uvw: true });
  b.box(rend, GAL.wall, 0, z1 - 0.22, x1, ROOF, z1, { uv: [3, 3], uvw: true });
  b.box(rend, x0, 0, z0, x1, ROOF, z0 + 0.22, { uv: [3, 3], uvw: true });
  b.box(plinth, x0 - 0.3, -0.05, z0 - 0.3, x1 + 0.3, 0.6, z1 + 0.3, { uv: [2, 2], uvw: true });
  // the end of the block beyond the gallery: flat 507's end, the stack of x07 under it (from the gallery to the street side)
  b.box(rend, x0 - 0.02, 0.6, -0.22, GAL.wall, ROOF, z1, { uv: [3, 3], uvw: true });
  // roof: slab, parapet, a few tanks and a hut over the stairs
  // the roof is green from above in the satellite pictures of 2013 and 2025: a green coat over the slab
  b.box(M.concrete('#6f9c5a', 24, 0.35), x0 - 0.3, ROOF - 0.25, z0, x1 + 0.1, ROOF, z1, { uv: [3, 3], uvw: true });
  for (const [a, c, d, e] of [[x0 - 0.3, z0, x0 - 0.1, z1], [x1 - 0.1, z0, x1 + 0.1, z1], [x0 - 0.3, z0, x1 + 0.1, z0 + 0.2], [x0 - 0.3, z1 - 0.2, x1 + 0.1, z1]]) b.box(cc, a, ROOF, c, d, ROOF + 0.75, e, { uv: [2, 2], uvw: true });
  const tank = M.plain('#c9cfd4', 0.25, 0.9);
  for (const z of [-58, -44.5, -31, -18, 3.5]) { b.cyl(tank, 6.2, ROOF + 0.6, z - 0.7, 0.45, 1.4, { rx: 90, seg: 10, cast: true }); b.box(M.plain('#7d8287', 0.6, 0.4), 5.8, ROOF, z - 0.75, 6.6, ROOF + 0.6, z + 0.75, {}); }
  // the street side: a window to each 3.3 m bay of each floor, a cage round some, a balcony slab under the cages
  for (let f = 1; f <= 5; f++) {
    const y = FL(f);
    b.box(cc, x1, y - 0.14, z0, x1 + 0.06, y + 0.06, z1, { uv: [2, 2], cast: false });
    for (let k = 0; ; k++) {
      const zc = 5.6 - k * 3.3; if (zc - 0.8 < z0 + 0.5) break;
      const w0 = zc - 0.75, w1 = zc + 0.75, seed = (k * 7 + f * 3) % 5;
      if (f === 5 && zc > -0.5) continue;                                             // 507's own face is the flat's
      b.box(frame, x1, y + 0.82, w0 - 0.06, x1 + 0.03, y + 2.26, w1 + 0.06, { cast: false }); b.box(dark, x1 + 0.03, y + 0.88, w0, x1 + 0.035, y + 2.2, w1, { cast: false });
      if (seed < 2) {
        // a cage of iron bars round the window, about 0.6 m out (the estate's way of gaining a little room)
        const d = 0.6, ya = y + 0.6, yb = y + 2.4;
        b.box(M.plain('#7a6a55', 0.8), x1, ya - 0.06, w0 - 0.15, x1 + d, ya, w1 + 0.15, {});
        b.box(M.plain('#5a6a6a', 0.6, 0.3), x1, yb, w0 - 0.2, x1 + d + 0.08, yb + 0.05, w1 + 0.2, {});
        for (let zz = w0 - 0.15; zz <= w1 + 0.16; zz += 0.15) b.box(bars, x1 + d - 0.012, ya, zz - 0.008, x1 + d + 0.004, yb, zz + 0.008, { cast: false });
        for (const yy of [ya + 0.6, ya + 1.2]) b.box(bars, x1 + d - 0.012, yy - 0.008, w0 - 0.15, x1 + d + 0.004, yy + 0.008, w1 + 0.15, { cast: false });
      } else if (seed === 2) { b.box(cc, x1, y - 0.1, w0 - 0.3, x1 + 0.9, y + 0.02, w1 + 0.3, {}); b.box(cc, x1 + 0.85, y, w0 - 0.3, x1 + 0.9, y + 0.95, w1 + 0.3, {}); }
    }
    // the far end: a small window to each floor
    b.box(dark, -0.0 + 5.2, y + 1.2, z0 - 0.005, 6.0, y + 2.0, z0, { cast: false });
  }
  // the WNW end: the loggias and the windows of the floors under 507 (the same flat, the same openings)
  const LOG = { x0: 1.35, x1: 5.74 };
  for (let f = 1; f <= 5; f++) {
    const y = FL(f);
    if (f === 5) continue;
    b.box(cc, LOG.x0, y - 0.12, z1, LOG.x1, y, 8.6, { uv: [2, 2] });
    b.box(cc, LOG.x0, y, 8.48, LOG.x1, y + 1.0, 8.6, { uv: [2, 2] });
    b.box(dark, 2.1, y + 0.2, z1 - 0.01, 3.1, y + 2.2, z1 + 0.005, { cast: false });
    for (const [a, c] of [[5.92, 6.63], [7.11, 7.82]]) b.box(dark, a, y + 0.95, z1, c, y + 2.25, z1 + 0.01, { cast: false });
    b.box(dark, 0.45, y + 1.55, z1, 1.05, y + 2.2, z1 + 0.01, { cast: false });
  }
  b.box(cc, LOG.x0, ROOF - 0.25, z1, LOG.x1, ROOF, 8.7, { uv: [2, 2] });
  // the west balconies of the x07 flats (507's is the flat's), over the lane
  for (let f = 1; f <= 4; f++) { const y = FL(f); b.box(cc, -1.2, y - 0.12, 0.22, x0, y, 2.92, { uv: [2, 2] }); b.box(cc, -1.2, y, 0.22, -1.08, y + 1.0, 2.92, { uv: [2, 2] }); }
}

/** the whole block as seen from the street (o.detailNear: the gallery near the stairs in full) — a group in the block's
    frame, y from the ground */
export function buildK4(o = {}) {
  const g = new THREE.Group(); g.name = 'K4';
  const b = new Builder(null);
  body(b);
  for (let f = 1; f <= 5; f++) {
    const skip = o.skipGallery ? o.skipGallery(f) : null;
    const runs = skip ? [[BLOCK.z0 + 0.22, skip[0]], [skip[1], -0.22]] : [[BLOCK.z0 + 0.22, -0.22]];
    for (const [p, q] of runs) if (q > p) gallery(b, f, p, q, { openings: [[ST.zN, ST.zL]] });
  }
  if (o.stairs !== false) stairHall(b, { detail: false });
  b.build(g);
  g.traverse(m => { if (m.isMesh) m.matrixAutoUpdate = false; });
  return g;
}

/** the walker's floor round the block, in the block's frame (y from the ground): null where the block is not in the way */
export function k4Floor(x, z) {
  const { x0, x1, z0, z1 } = BLOCK;
  if (x > x0 - 0.45 && x < x1 + 0.4 && z > z0 - 0.4 && z < z1 + 0.4) return 99;                               // the block (and its plinth)
  if (x > 1.35 - 0.3 && x < 5.74 + 0.3 && z > z1 && z < 8.9) return 99;                                      // the loggias
  if (x > -1.45 && x < x0 && z > 0.0 && z < 3.15) return 99;                                                 // the balconies over the lane (from the first floor: under them one could walk, but a wall of the ground flat is there)
  if (x > ST.x0 - 0.25 && x < x0 && z > ST.zN - 0.25 && z < ST.zS + 0.25) return 99;                         // the stair hall
  return null;
}
