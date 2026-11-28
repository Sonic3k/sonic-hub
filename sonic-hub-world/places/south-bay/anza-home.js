/* His home whole: Anza Townhomes at 20606 Anza Ave, from the plan in anza.json (`house`: where each number comes from,
   and what is guessed). The tiles leave the map's block out; this builds the ring of four wings round its court:

     · every wall along the map's outline, each stretch as it is seen — tan board-and-batten siding over a brick base
       with red-shuttered windows and then two floors of brick with the numerals on Anza; peach stucco elsewhere;
     · a carport under the east wing, open to the alley (teal posts, red-and-white bollards), and one under the south
       wing, open to the slab behind the way in with the bins (teal posts with braces, a red-orange beam): his car
       stands in a stall of that one;
     · the low shingle roofs, hipped, with their teal fascia;
     · on Anza: the raised walk under the lean-to canopy, the steps and their rails, the planters, the hedges, the lawn;
     · the slab, the kerb with its red fence, the neighbour's drive behind the iron gate (level here: the world is flat);
     · the court: the deck round the pool, the planted strip, doors and windows on it (all guessed: no street shows it).

   It also says what a walker cannot pass (solids) — the engine lets him walk round a site inside `walk.area`. */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { treeAt, shrubAt, hedgeBox } from '../../engine/plants.js';
import { CAR_COLOURS } from '../../engine/world/tiles.js';

const C = c => new THREE.Color(c), dk = (c, f) => C(c).multiplyScalar(f);
const WHITE = C('#ffffff'), FRAME = C('#f4f3ef'), IRON = C('#1d1f21'), RED = C('#c23a2e');
const UP = [0, 1, 0], DOWN = [0, -1, 0];

/** bricks in running bond, their reds and browns uneven, a few dark and a few pale · 1.6 m × 1.6 m */
export const brickTex = () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(41); g.fillStyle = '#b9aa98'; g.fillRect(0, 0, w, h);
  const bw = w / 8, bh = h / 24;
  for (let r = 0; r < 24; r++) for (let i = -1; i < 8; i++) {
    const x = i * bw + (r % 2 ? bw / 2 : 0), y = r * bh, t = R();
    const base = t < 0.12 ? [92, 58, 50] : t < 0.22 ? [196, 132, 104] : t < 0.6 ? [165, 88, 66] : [148, 76, 58], v = 0.9 + R() * 0.2;
    g.fillStyle = `rgb(${base.map(c => Math.min(255, c * v) | 0)})`; g.fillRect(x + 1.5, y + 1.5, bw - 3, bh - 3);
    for (let k = 0; k < 14; k++) { g.fillStyle = `rgba(${R() < 0.5 ? '40,20,15' : '255,225,200'},${(R() * 0.16).toFixed(2)})`; g.fillRect(x + 2 + R() * (bw - 5), y + 2 + R() * (bh - 5), 1 + R() * 3, 1 + R() * 2); }
  }
}, { aniso: 8 });
/** board and batten: wide boards upright, a narrow batten over each joint, its shadow beside it · 1.2 m × 1.2 m (four boards) */
export const sidingTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(13); g.fillStyle = '#f0f0ee'; g.fillRect(0, 0, w, h);
  for (let k = 0; k < 900; k++) { g.fillStyle = `rgba(${R() < 0.5 ? '90,70,50' : '255,255,255'},${(R() * 0.05).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1, 6 + R() * 30); }
  for (let i = 0; i < 4; i++) { const x = i * w / 4; g.fillStyle = 'rgba(60,45,30,0.34)'; g.fillRect(x + 7, 0, 3, h); g.fillStyle = 'rgba(255,255,255,0.5)'; g.fillRect(x - 5, 0, 12, h); g.fillStyle = 'rgba(70,55,40,0.2)'; g.fillRect(x - 7, 0, 2, h); }
}, { aniso: 8 });
/** asphalt shingles: courses of tabs, each a shade of its own · 2 m × 2 m */
export const shingleTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(29); g.fillStyle = '#d8d8da'; g.fillRect(0, 0, w, h);
  const rh = h / 14, tw = w / 8;
  for (let r = 0; r < 14; r++) for (let i = -1; i < 8; i++) {
    const x = i * tw + (r % 2 ? tw / 2 : 0), y = r * rh, v = 0.72 + R() * 0.3;
    g.fillStyle = `rgb(${[222 * v, 222 * v, 226 * v].map(c => c | 0)})`; g.fillRect(x + 0.5, y, tw - 1, rh - 1.5);
    g.fillStyle = 'rgba(20,20,24,0.42)'; g.fillRect(x, y + rh - 2, tw, 2);
    for (let k = 0; k < 10; k++) { g.fillStyle = `rgba(${R() < 0.5 ? '30,30,34' : '255,255,255'},${(R() * 0.12).toFixed(2)})`; g.fillRect(x + R() * tw, y + R() * rh, 1.5, 1.5); }
  }
}, { aniso: 8 });

const cross = (a, b, d) => { const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2]; return [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx]; };
/** a quad made to face the way `w` points, whatever order its corners come in */
const oq = (acc, a, b, c, d, k, w, uvs) => { const n = cross(a, b, d); if (n[0] * w[0] + n[1] * w[1] + n[2] * w[2] >= 0) acc.quad(a, b, c, d, k, uvs); else acc.quad(a, d, c, b, k, uvs && [uvs[0], uvs[1], uvs[6], uvs[7], uvs[4], uvs[5], uvs[2], uvs[3]]); };
/** the frame of a wall from a to b of an outline that runs clockwise seen from above: u along it, o out of it, y up */
function frame([ax, az], [bx, bz]) {
  const L = Math.hypot(bx - ax, bz - az), ux = (bx - ax) / L, uz = (bz - az) / L, nx = uz, nz = -ux, N = [nx, 0, nz], U = [ux, 0, uz], neg = v => [-v[0], -v[1], -v[2]];
  const P = (u, y, o = 0) => [ax + ux * u + nx * o, y, az + uz * u + nz * o];
  const F = { L, P, N, U, nx, nz, ux, uz,
    face: (acc, u0, u1, y0, y1, k, o = 0, uvs) => oq(acc, P(u0, y0, o), P(u1, y0, o), P(u1, y1, o), P(u0, y1, o), k, N, uvs),
    box(acc, u0, u1, y0, y1, o0, o1, k, skip = '') {
      if (!skip.includes('o')) oq(acc, P(u0, y0, o1), P(u1, y0, o1), P(u1, y1, o1), P(u0, y1, o1), k, N);
      if (!skip.includes('i')) oq(acc, P(u0, y0, o0), P(u1, y0, o0), P(u1, y1, o0), P(u0, y1, o0), k, neg(N));
      if (!skip.includes('a')) oq(acc, P(u0, y0, o0), P(u0, y0, o1), P(u0, y1, o1), P(u0, y1, o0), k, neg(U));
      if (!skip.includes('b')) oq(acc, P(u1, y0, o0), P(u1, y0, o1), P(u1, y1, o1), P(u1, y1, o0), k, U);
      if (!skip.includes('t')) oq(acc, P(u0, y1, o0), P(u1, y1, o0), P(u1, y1, o1), P(u0, y1, o1), k, UP);
      if (!skip.includes('u')) oq(acc, P(u0, y0, o0), P(u1, y0, o0), P(u1, y0, o1), P(u0, y0, o1), k, DOWN);
    },
    /** the box of the world this stretch of the frame fills (for the walker) */
    solid(u0, u1, y0, y1, o0, o1) { const a = P(u0, 0, o0), b = P(u1, 0, o1); return { x0: Math.min(a[0], b[0]), x1: Math.max(a[0], b[0]), y0, y1, z0: Math.min(a[2], b[2]), z1: Math.max(a[2], b[2]) }; },
  };
  return F;
}

/** H: anza.json's `house` · home: its `home` · K: what anza.js builds with — the growing meshes (walls, brick, siding, roof,
    metal, wood, glass, conc, ground, lamps, lawn), plants, cars, solids, the alley, a source of chance */
export function buildHome(H, home, K) {
  const { walls, brick, siding, roof, metal, wood, glass, conc, ground, lamps, lawn, plants, cars, solids, al, R } = K;
  const O = H.outline, n = O.length, E = H.eave, yc = H.yc, ST = C(H.stucco), TRIM = C(H.trim), POST = C(H.post), BEAM = C(H.beam), DOOR = C(H.door), SH = C(H.shutter), RF = C(H.roof);
  const edge = i => frame(O[i], O[(i + 1) % n]);
  const window_ = (F, uc, y0, y1, w, o = {}) => {                                    // glass set in, a white frame proud of the wall, a bar down its middle; shutters where the front has them
    const u0 = uc - w / 2, u1 = uc + w / 2;
    F.face(glass, u0, u1, y0, y1, WHITE, 0.02, [0, 0, 1, 0, 1, 1, 0, 1]);
    F.box(metal, u0 - 0.05, u1 + 0.05, y0 - 0.05, y0 + 0.02, 0, 0.07, FRAME, 'i'); F.box(metal, u0 - 0.05, u1 + 0.05, y1 - 0.02, y1 + 0.05, 0, 0.07, FRAME, 'i');
    F.box(metal, u0 - 0.05, u0 + 0.02, y0, y1, 0, 0.07, FRAME, 'itu'); F.box(metal, u1 - 0.02, u1 + 0.05, y0, y1, 0, 0.07, FRAME, 'itu'); F.box(metal, uc - 0.02, uc + 0.02, y0, y1, 0, 0.06, FRAME, 'itu');
    if (o.shutters) for (const s of [u0 - 0.5, u1 + 0.08]) {
      F.box(wood, s, s + 0.42, y0 - 0.04, y1 + 0.04, 0, 0.05, SH, 'i');
      for (const y of [y0 + 0.02, y1 - 0.12]) F.box(wood, s, s + 0.42, y, y + 0.09, 0.05, 0.07, dk(H.shutter, 0.85), 'i');   // its two rails (the brace between them is left to the eye)
    }
  };
  const door = (F, uc, k = DOOR, w = 0.9, h = 2.03) => { F.box(metal, uc - w / 2 - 0.06, uc + w / 2 + 0.06, 0, h + 0.06, 0, 0.04, FRAME, 'iu'); F.box(metal, uc - w / 2, uc + w / 2, 0.02, h, 0.03, 0.07, k, 'iu'); F.box(metal, uc + w / 2 - 0.14, uc + w / 2 - 0.08, 0.98, 1.04, 0.07, 0.12, C('#b9a36a'), 'i'); };
  const row = (F, y0, y1, every, w, o = {}, from = 0.9, to = F.L - 0.9) => { const m = Math.max(1, Math.round((to - from) / every)), step = (to - from) / m; for (let k = 0; k < m; k++) window_(F, from + step * (k + 0.5), y0, y1, w, o); };
  const bollard = p => { metal.post(p[0], p[2], 0.09, 0.09, 0, 0.62, RED, 10); metal.post(p[0], p[2], 0.091, 0.091, 0.62, 0.74, WHITE, 10, false); metal.post(p[0], p[2], 0.09, 0.09, 0.74, 0.92, RED, 10); };
  const wallSolid = (F, u0 = 0, u1 = F.L) => solids.push(F.solid(u0, u1, 0, E, -0.2, 0.02));

  /* a carport under a wing: its floor, its ceiling, its back wall, posts between the stalls, cars nose in */
  const stallOf = {};
  function carport(F, o, id) {
    const d = o.depth, m = o.stalls, sw = F.L / m, pass = o.passage, mine = home.carport === id ? home.stall : -1;
    oq(conc, F.P(0, -0.015, 0), F.P(F.L, -0.015, 0), F.P(F.L, -0.015, -d), F.P(0, -0.015, -d), dk('#ffffff', 0.9), UP);
    oq(walls, F.P(0, yc, 0.05), F.P(F.L, yc, 0.05), F.P(F.L, yc, -d), F.P(0, yc, -d), dk(H.stucco, 0.8), DOWN);
    const backTo = pass != null ? pass * sw : F.L;                                    // (the westmost bay of the south carport is the passage to the court: no back wall there)
    oq(walls, F.P(0, 0, -d), F.P(backTo, 0, -d), F.P(backTo, yc, -d), F.P(0, yc, -d), dk(H.stucco, 0.86), F.N); solids.push(F.solid(0, backTo, 0, yc, -d - 0.2, -d));
    oq(walls, F.P(0, 0, -d), F.P(0, 0, 0), F.P(0, yc, 0), F.P(0, yc, -d), dk(H.stucco, 0.9), F.U); oq(walls, F.P(F.L, 0, -d), F.P(F.L, 0, 0), F.P(F.L, yc, 0), F.P(F.L, yc, -d), dk(H.stucco, 0.9), [-F.ux, 0, -F.uz]);
    solids.push(F.solid(-0.2, 0, 0, yc, -d, 0), F.solid(F.L, F.L + 0.2, 0, yc, -d, 0));
    const top = o.braces ? yc - 0.24 : yc;
    if (o.braces) F.box(wood, 0, F.L, top, yc, -0.04, 0.1, BEAM, 'i');                 // the red-orange beam over the openings
    for (let k = 0; k <= m; k++) {
      const u = Math.min(F.L - 0.08, Math.max(0.08, k * sw));
      F.box(metal, u - 0.08, u + 0.08, 0, top, -0.22, -0.06, POST, 'u'); solids.push(F.solid(u - 0.08, u + 0.08, 0, top, -0.22, -0.06));
      if (o.braces) for (const s of [-1, 1]) { if ((k === 0 && s < 0) || (k === m && s > 0)) continue; metal.bar(F.P(u, top - 0.6, -0.14), F.P(u + s * 0.55, top, -0.14), 0.08, dk(H.beam, 1.08)); }
      if (o.bollards && k > 0 && k < m) { const p = F.P(u, 0, 0.12); bollard(p); solids.push({ x0: p[0] - 0.1, x1: p[0] + 0.1, y0: 0, y1: 0.92, z0: p[2] - 0.1, z1: p[2] + 0.1 }); }
    }
    for (let k = 0; k < m; k += 2) { if (k === pass) continue; const u = (k + 0.5) * sw; F.box(wood, u - 0.45, u + 0.45, 0, 2.0, -d + 0.02, -d + 0.06, dk('#8a6d52', 1), 'iu'); }   // a storeroom's door at the back of every other stall
    for (let k = 1; k < m; k += 2) F.box(lamps, k * sw - 0.09, k * sw + 0.09, yc + 0.1, yc + 0.34, 0.05, 0.2, WHITE);
    for (let k = 0; k < m; k++) {
      const p = F.P((k + 0.5) * sw, 0, -2.9); stallOf[id + k] = p;
      if (k === mine || k === pass || R() < 0.3) continue;                            // (his stall is left for his car: the page stands it there)
      cars.push([p[0], p[2], Math.atan2(F.nx, F.nz), (R() * CAR_COLOURS.length) | 0]);
      const hx = Math.abs(F.nx) > 0.5 ? 2.45 : 0.95, hz = Math.abs(F.nx) > 0.5 ? 0.95 : 2.45; solids.push({ x0: p[0] - hx, x1: p[0] + hx, y0: 0, y1: 1.45, z0: p[2] - hz, z1: p[2] + hz });
    }
    F.face(walls, 0, F.L, yc, E, ST);                                                 // the floor above, its face
    return { sw, top };
  }

  /* ── the walls, stretch by stretch of the outline (its index in anza.json) ── */
  const ports = {}; for (const [id, o] of Object.entries(H.carports)) ports[o.edge] = [id, o];
  const fr = H.front, courtFaces = new Set([9, 13, 15, 16]), g0 = fr.terrace[4];      // g0: how high the front's walk stands over the public one
  for (let i = 0; i < n; i++) {
    const F = edge(i); if (F.L < 0.05) continue;
    if (ports[i]) { carport(F, ports[i][1], ports[i][0]); if (i === 2) row(F, yc + 1.05, yc + 2.2, 3.1, 1.7, {}, 0.6, F.L - 0.6); else row(F, yc + 1.05, yc + 2.2, 3.6, 1.5, {}, 1.2, F.L - 1.2); continue; }
    if (i === 20 || i === 19 || i === 21) { F.face(brick, 0, F.L, 0, E, WHITE); wallSolid(F); continue; }   // the brick part of the front: no window in it
    if (i === 22) {                                                                    // the front on Anza: siding over a brick base, four bays of shuttered windows
      F.face(brick, 0, F.L, 0, g0, WHITE); F.face(siding, 0, F.L, g0, E, C(H.siding)); wallSolid(F);
      for (const z of fr.bays) { const u = O[22][1] - z; window_(F, u, g0 + 0.85, g0 + 1.9, 1.6, { shutters: true }); window_(F, u, g0 + 3.05, g0 + 4.1, 1.6, { shutters: true }); }
      continue;
    }
    F.face(walls, 0, F.L, 0, E, ST);
    if (i === 13) { const [pa, pb] = H.court.passage, ua = pa - O[13][0], ub = pb - O[13][0]; wallSolid(F, 0, ua); wallSolid(F, ub, F.L); F.box(metal, ua, ub, 0, 2.3, -0.3, 0.02, dk('#3a2f28', 1), 'io'); }   // (the passage's mouth on the court: dark, open)
    else wallSolid(F);
    if (courtFaces.has(i)) {                                                           // on the court: a door and a window to each unit, a window above (GUESSED)
      const units = Math.max(1, Math.round(F.L / 6.2)), step = F.L / units;
      for (let k = 0; k < units; k++) { const u = k * step + step / 2; if (i === 13 && Math.abs(u - (H.court.passage[0] + H.court.passage[1]) / 2 + O[13][0]) < 1.6) continue; door(F, u - 1.3); window_(F, u + 0.8, 0.95, 2.05, 1.5); window_(F, u, yc + 1.05, yc + 2.2, 1.5); F.box(lamps, u - 0.75, u - 0.6, 2.1, 2.3, 0.02, 0.14, WHITE); }
    } else if (i === 23 || i === 7) { row(F, 0.95, 2.05, 5.2, 1.5); row(F, yc + 1.05, yc + 2.2, 5.2, 1.5); }
    else if (i === 3) window_(F, F.L * 0.62, yc + 1.05, yc + 2.2, 1.4);
    else if (i === 6) { door(F, 1.3, dk('#7a2f25', 1)); door(F, 3.1, dk('#7a2f25', 1)); }   // the store's and the laundry's doors at the slab's west end (Street View: dark red)
  }
  /* the passage from the slab through the south wing to the court (GUESSED): its two sides and its floor */
  { const [pa, pb] = H.court.passage, zs = O[5][1] - H.carports.s.depth, zn = O[13][1];
    walls.quad([pa, 0, zn], [pa, 0, zs], [pa, yc, zs], [pa, yc, zn], dk(H.stucco, 0.84)); walls.quad([pb, 0, zs], [pb, 0, zn], [pb, yc, zn], [pb, yc, zs], dk(H.stucco, 0.84));
    walls.quad([pa, yc, zn], [pa, yc, zs], [pb, yc, zs], [pb, yc, zn], dk(H.stucco, 0.7)); conc.quad([pa, 0.0, zs], [pb, 0.0, zs], [pb, 0.0, zn], [pa, 0.0, zn], dk('#ffffff', 0.92));
    solids.push({ x0: pa - 0.2, x1: pa, y0: 0, y1: yc, z0: zn, z1: zs }, { x0: pb, x1: pb + 0.2, y0: 0, y1: yc, z0: zn, z1: zs });
  }

  /* ── the roofs: a low hip over each wing, shingled, a teal fascia round its eave ── */
  for (const [x0, z0, x1, z1, axis] of H.roofs) {
    const ov = H.over, a0 = x0 - ov, a1 = x1 + ov, b0 = z0 - ov, b1 = z1 + ov;
    oq(walls, [a0, E - 0.02, b0], [a1, E - 0.02, b0], [a1, E - 0.02, b1], [a0, E - 0.02, b1], dk(H.stucco, 0.78), DOWN);   // the soffit
    if (axis === 'x') { const hw = (b1 - b0) / 2, zc = (b0 + b1) / 2, r = H.pitch * hw, r0 = Math.min(a0 + hw, (a0 + a1) / 2), r1 = Math.max(a1 - hw, (a0 + a1) / 2);
      oq(roof, [a0, E, b1], [a1, E, b1], [r1, E + r, zc], [r0, E + r, zc], RF, UP); oq(roof, [a1, E, b0], [a0, E, b0], [r0, E + r, zc], [r1, E + r, zc], RF, UP);
      oq(roof, [a0, E, b0], [a0, E, b1], [r0, E + r, zc], [r0, E + r, zc], RF, UP); oq(roof, [a1, E, b1], [a1, E, b0], [r1, E + r, zc], [r1, E + r, zc], RF, UP);
    } else { const hw = (a1 - a0) / 2, xc = (a0 + a1) / 2, r = H.pitch * hw, r0 = Math.min(b0 + hw, (b0 + b1) / 2), r1 = Math.max(b1 - hw, (b0 + b1) / 2);
      oq(roof, [a0, E, b0], [a0, E, b1], [xc, E + r, r1], [xc, E + r, r0], RF, UP); oq(roof, [a1, E, b1], [a1, E, b0], [xc, E + r, r0], [xc, E + r, r1], RF, UP);
      oq(roof, [a1, E, b0], [a0, E, b0], [xc, E + r, r0], [xc, E + r, r0], RF, UP); oq(roof, [a0, E, b1], [a1, E, b1], [xc, E + r, r1], [xc, E + r, r1], RF, UP);
    }
    metal.box(a0, E - 0.2, b0 - 0.03, a1, E + 0.02, b0, TRIM, 'yY'); metal.box(a0, E - 0.2, b1, a1, E + 0.02, b1 + 0.03, TRIM, 'yY'); metal.box(a0 - 0.03, E - 0.2, b0, a0, E + 0.02, b1, TRIM, 'yY'); metal.box(a1, E - 0.2, b0, a1 + 0.03, E + 0.02, b1, TRIM, 'yY');
  }

  /* ── behind the way in: the slab, the kerb with its fence, the neighbour's drive and its notice ── */
  conc.poly(H.slab, -0.012, WHITE);
  { const k = H.kerb, FK = C(k.colour);
    conc.box(k.x0, -0.02, k.z - 0.1, k.x1, k.h, k.z + 0.1, dk('#ffffff', 0.88), 'y');
    wood.box(k.x0, k.h, k.z - 0.02, k.x1, k.h + k.fence, k.z + 0.02, FK, 'y'); wood.box(k.x0, k.h + k.fence, k.z - 0.035, k.x1, k.h + k.fence + 0.05, k.z + 0.035, dk(k.colour, 0.85));
    for (let x = k.x0; x <= k.x1 + 0.01; x += 2.4) wood.box(x - 0.045, k.h, k.z - 0.045, x + 0.045, k.h + k.fence + 0.06, k.z + 0.045, dk(k.colour, 0.8), 'y');
    solids.push({ x0: k.x0, x1: k.x1, y0: 0, y1: k.h + k.fence, z0: k.z - 0.1, z1: k.z + 0.1 });
    const d = H.drive; ground.quad([d.x0, -0.016, d.z1], [d.x1, -0.016, d.z1], [d.x1, -0.016, d.z0], [d.x0, -0.016, d.z0], dk('#ffffff', 0.82));
    metal.box(d.x1 + 0.03, 1.05, d.sign[0], d.x1 + 0.05, 1.6, d.sign[1], C('#2f7d4f')); metal.box(d.x1 + 0.05, 1.09, d.sign[0] + 0.04, d.x1 + 0.06, 1.56, d.sign[1] - 0.04, FRAME);   // the notice on the gate (no words drawn)
    for (let j = 0; j < 4; j++) metal.box(d.x1 + 0.06, 1.16 + j * 0.1, d.sign[0] + 0.1, d.x1 + 0.065, 1.2 + j * 0.1, d.sign[1] - 0.1, C('#2f7d4f'));
  }

  /* ── the court (GUESSED but for the pool's place and size): its deck, the pool and its coping, the planted strip ── */
  { const ct = H.court, [px0, pz0, px1, pz1] = ct.pool, [sx0, sz0, sx1, sz1] = ct.strip;
    for (const [x0, z0, x1, z1] of ct.deck) conc.quad([x0, 0.0, z1], [x1, 0.0, z1], [x1, 0.0, z0], [x0, 0.0, z0], dk('#f1e6d3', 1));   // (in pieces round the pool: the water lies in the gap)
    conc.quad([sx0, 0.0, sz1], [sx1, 0.0, sz1], [sx1, 0.0, sz1 - 1.3], [sx0, 0.0, sz1 - 1.3], dk('#ffffff', 0.95));            // the walk along the south wing's doors
    conc.quad([sx0, 0.0, sz0 + 1.2], [sx1, 0.0, sz0 + 1.2], [sx1, 0.0, sz0], [sx0, 0.0, sz0], dk('#ffffff', 0.95));            // and along the north wing's
    metal.quad([px0, -0.03, pz1], [px1, -0.03, pz1], [px1, -0.03, pz0], [px0, -0.03, pz0], C('#3f9fb6'));                       // the water, a hand below its coping
    for (let x = px0 + 1.2; x < px1 - 0.5; x += 1.6) metal.quad([x, -0.028, pz1 - 0.3], [x + 0.5, -0.028, pz1 - 0.3], [x + 0.9, -0.028, pz0 + 0.3], [x + 0.4, -0.028, pz0 + 0.3], C('#63b9cc'));   // (light on it)
    for (const [a, b, c, d] of [[px0 - 0.32, pz0 - 0.32, px1 + 0.32, pz0], [px0 - 0.32, pz1, px1 + 0.32, pz1 + 0.32], [px0 - 0.32, pz0, px0, pz1], [px1, pz0, px1 + 0.32, pz1]]) conc.box(a, -0.02, b, c, 0.05, d, WHITE, 'y');
    solids.push({ x0: px0, x1: px1, y0: 0, y1: 0.5, z0: pz0, z1: pz1 });
    for (let x = sx0 + 4; x < sx1 - 2; x += 7.5) { plants.push(shrubAt({ r: 0.55, seed: 300 + (x | 0), at: [x, 0.02, (sz0 + sz1) / 2] })); plants.push(shrubAt({ r: 0.45, seed: 320 + (x | 0), at: [x + 3.4, 0.02, (sz0 + sz1) / 2 + 0.1], tint: '#6f9146' })); }
    plants.push(treeAt('round', { h: 5.2, r: 1.9, seed: 331, at: [px1 + 2.6, 0.02, pz0 - 0.9], cards: 60 }), treeAt('round', { h: 4.6, r: 1.6, seed: 332, at: [sx0 + 16, 0.02, (sz0 + sz1) / 2], cards: 60 }));
  }

  /* ── on Anza: the raised walk under the canopy, the steps and rails, the planters, the hedges, the lawn, the fence ── */
  { const [tx0, tz0, tx1, tz1, ty] = fr.terrace, [sx0, sz0, sz1, ns] = fr.steps, cn = fr.canopy, wx = O[21][0], BR = WHITE;
    brick.box(tx0 - 0.2, 0, tz0, tx0, ty + 0.02, sz0, BR, 'y'); brick.box(tx0 - 0.2, 0, sz1, tx0, ty + 0.02, tz1, BR, 'y');   // the walk's edge: a low brick wall either side of the steps
    conc.quad([tx0, ty, tz1], [tx1 + 0.06, ty, tz1], [tx1 + 0.06, ty, tz0], [tx0, ty, tz0], WHITE);
    const rise = ty / ns, tread = (tx0 - sx0) / ns;
    for (let k = 0; k < ns; k++) conc.box(sx0 + k * tread, 0, sz0, tx0, rise * (k + 1), sz1, dk('#ffffff', 0.93), 'y');
    conc.quad([sx0 - 2.6, 0.125, sz1], [sx0, 0.125, sz1], [sx0, 0.125, sz0], [sx0 - 2.6, 0.125, sz0], WHITE);                    // from the public walk to the foot of the steps
    for (const z of [sz0 + 0.04, sz1 - 0.04]) {                                        // black iron rails: a hand rail down the flight, balusters, a newel at its foot
      metal.bar([sx0 - 0.1, 0.95, z], [tx0 + 0.3, ty + 0.95, z], 0.045, IRON); metal.bar([sx0 - 0.1, 0.12, z], [sx0 - 0.1, 0.97, z], 0.045, IRON); metal.bar([tx0 + 0.3, ty, z], [tx0 + 0.3, ty + 0.97, z], 0.045, IRON);
      for (let k = 0; k <= 5; k++) { const t = (k + 0.5) / 6.5, x = sx0 - 0.1 + (tx0 + 0.4 - sx0) * t; metal.bar([x, Math.max(0.12, ty * t), z], [x, 0.93 + ty * t, z], 0.022, IRON); }
    }
    /* the lean-to canopy along the brick: shingles, a teal gutter at its edge, red-orange posts with a brace each */
    const cx0 = wx - cn.out; oq(roof, [wx, cn.y1, cn.z0], [wx, cn.y1, cn.z1], [cx0, cn.y0, cn.z1], [cx0, cn.y0, cn.z0], dk(H.roof, 0.78), UP);
    oq(wood, [wx, cn.y1 - 0.06, cn.z0], [wx, cn.y1 - 0.06, cn.z1], [cx0, cn.y0 - 0.06, cn.z1], [cx0, cn.y0 - 0.06, cn.z0], dk('#8a6a50', 1), DOWN);
    metal.box(cx0 - 0.05, cn.y0 - 0.14, cn.z0, cx0, cn.y0 + 0.02, cn.z1, TRIM);
    for (const z of cn.posts) { wood.box(cx0 + 0.12, ty, z - 0.06, cx0 + 0.24, cn.y0 - 0.06, z + 0.06, BEAM, 'y'); metal.bar([cx0 + 0.18, cn.y0 - 0.75, z], [cx0 + 0.18, cn.y0 - 0.1, z + (z > cn.z1 - 1 ? -0.6 : 0.6)], 0.07, BEAM); solids.push({ x0: cx0 + 0.1, x1: cx0 + 0.26, y0: 0, y1: 3, z0: z - 0.08, z1: z + 0.08 }); }
    /* the numerals on the brick (five plain strokes of white metal: the house's number, no more) */
    { const [nz0, nz1, y0, y1] = fr.numerals, FN = frame(O[20], O[21]), u0 = O[20][1] - nz1, w = (nz1 - nz0) / 5; '20606'.split('').forEach((ch, k) => numeral(FN, metal, ch, u0 + (4 - k) * w + w * 0.2, w * 0.6, y0, y1)); }
    /* planters: the long one of strap-leaved plants before the walk, the two-tier one at the corner */
    { const [x0, z0, x1, z1, h] = fr.planter; brick.box(x0, 0, z0, x1, h, z1, BR, 'y'); lawn.quad([x0 + 0.12, h - 0.02, z1 - 0.12], [x1 - 0.12, h - 0.02, z1 - 0.12], [x1 - 0.12, h - 0.02, z0 + 0.12], [x0 + 0.12, h - 0.02, z0 + 0.12], dk('#6b5a44', 1));
      for (let z = z0 + 0.5; z < z1 - 0.2; z += 0.75) plants.push(shrubAt({ r: 0.4, seed: 400 + (z * 3 | 0), at: [(x0 + x1) / 2, h - 0.05, z], tint: '#7f9a4a' })); solids.push({ x0, x1, y0: 0, y1: h, z0, z1 }); }
    fr.corner.forEach(([x0, z0, x1, z1, h], t) => { brick.box(x0, 0, z0, x1, h, z1, BR, 'y');
      for (let z = z0 + 0.5; z < z1 - 0.2; z += 0.85) for (let x = x0 + 0.45; x < x1 - 0.2; x += 0.9) plants.push(shrubAt({ r: 0.36 + ((x + z) % 1) * 0.12, seed: 430 + t * 40 + (x * 7 + z * 3 | 0) % 37, at: [x, h - 0.05, z], tint: ['#86a04d', '#9aa84f', '#c47a3a', '#7d6bb0'][(x * 2 + z | 0) % 4] })); });
    for (const z of [8845.3, 8846.4]) { wood.post(3030.2, z, 0.04, 0.03, 0.9, 2.1, dk('#5a4636', 1), 6); plants.push(shrubAt({ r: 0.5, seed: 470 + (z | 0), at: [3030.2, 2.0, z], tint: '#a2343c' })); }   // the two red cordylines behind it
    for (const [za, zb] of fr.hedges) plants.push(hedgeBox({ x0: O[22][0] - 1.55, y0: 0.06, z0: za, x1: O[22][0] - 0.25, y1: 1.25, z1: zb, seed: 60 + (za | 0) % 9 }));
    lawn.poly(fr.lawn, 0.08, WHITE);
    { const [x, z] = fr.sign; for (const dz of [-0.28, 0.28]) wood.box(x - 0.04, 0.08, z + dz - 0.04, x + 0.04, 1.75, z + dz + 0.04, dk('#6b5a48', 1)); wood.box(x - 0.03, 0.75, z - 0.3, x + 0.03, 1.75, z + 0.3, C('#d9c7a0')); wood.box(x - 0.035, 1.55, z - 0.3, x - 0.03, 1.72, z + 0.3, dk('#a3402c', 1)); }   // the letting sign: a board, a red band, no words
    { const [x, z] = fr.pole; wood.post(x, z, 0.15, 0.11, 0, 11.0, dk('#5d4636', 1), 10); metal.post(x, z, 0.155, 0.155, 0.9, 1.05, C('#e2b624'), 10, false); metal.post(x, z, 0.155, 0.155, 1.5, 1.65, C('#e2b624'), 10, false); }
    { const f = fr.fence, FK = C(H.kerb.colour); wood.box(f.x0, 0, f.z - 0.02, f.x1, f.h, f.z + 0.02, FK, 'y'); wood.box(tx0, ty, tz1 - 0.04, tx1, ty + 1.75, tz1, C('#cdb48c'), 'y');   // the red board fence along the south side; the tan gate across the walk's end
      solids.push({ x0: f.x0, x1: f.x1, y0: 0, y1: f.h, z0: f.z - 0.1, z1: f.z + 0.1 }); }
    solids.push({ x0: O[17][0], x1: O[8][0], y0: 0, y1: 2, z0: O[17][1] - 0.1, z1: O[17][1] + 0.1 });   // (the slot's south end is shut to the walker: the raised walk beyond has no floor of its own yet)
  }

  const hs = stallOf[home.carport + home.stall], Fh = edge(H.carports[home.carport].edge);
  return { stall: [hs[0], hs[2]], nose: Math.atan2(-Fh.nz, -Fh.nx), sw: Fh.L / H.carports[home.carport].stalls };
}

/** a numeral of plain strokes on a wall (seven segments, as a house number cut from flat bar) */
function numeral(F, acc, ch, u, w, y0, y1) {
  const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abged', 3: 'abgcd', 4: 'fgbc', 5: 'afgcd', 6: 'afgedc', 7: 'abc', 8: 'abcdefg', 9: 'abfgcd' }[ch] || '', t = 0.035, ym = (y0 + y1) / 2, K = C('#efefe9');
  // seen from outside u runs right to left, so the figure is laid mirrored in u: its left stroke at the high u
  const L = u + w, Rr = u;
  const h = (y) => F.box(acc, Rr, L, y - t / 2, y + t / 2, 0.02, 0.04, K, 'i'), v = (uu, ya, yb) => F.box(acc, uu - t / 2, uu + t / 2, ya, yb, 0.02, 0.04, K, 'i');
  if (SEG.includes('a')) h(y1); if (SEG.includes('g')) h(ym); if (SEG.includes('d')) h(y0);
  if (SEG.includes('f')) v(L, ym, y1); if (SEG.includes('b')) v(Rr, ym, y1); if (SEG.includes('e')) v(L, y0, ym); if (SEG.includes('c')) v(Rr, y0, ym);
}
