/* 20710 Amie Ave, Torrance — "Emerald Victoria", the apartment house at the corner of Amie Ave and Emerald St where he
   stayed for a time in 2019 — as a site of the South Bay world, built by hand from amie.json (where each number comes
   from, and what is guessed). The tiles leave the map's blocks for it out (data/world.py: SITE_WAYS).

     · the house: three storeys round a court, its walls along the map's two outlines, a flat roof with deep eaves on
       dark brown outriggers; on the streets the front as Street View has it on Amie Ave — balconies of solid cream
       panels edged in dark brown on the two upper floors, panels of dark brown upright boards between them, windows
       in dark frames — and a blank end to the north wing; plainer faces on the drive, the lot and the court;
     · its floor stands a metre over the street: the way in from Amie Ave up six steps through an iron gate under a
       timber pergola, the slot to the court under a dark canopy; banks of ivy along the fronts, a tan board fence
       before the ground floor's patios; steps down from the two other ways in (from Emerald St, from the lot);
     · the court: lawn and a walk along its walls, the free-form pool and its round spa on a deck of red brick paving,
       loungers, a table, big trees, the small hip-roofed house with brown-red shingles and the garden beyond it;
     · where the cars stand: the carports along the north drive and down the lot's east edge, the open stalls along
       the east wing, cars in most of them; the two drives with their gates; the wall behind the east carports;
     · a plain board with the house's name and number by the steps.

   Streets, kerbs, public walks and the cars at the kerbs are the world's own (the tiles). What a walker cannot pass
   goes into shared.solids; where he may go is the plan's walk.area, how high he stands there amieFloor(). */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { X, concTex, stuccoTex } from '../esa-el-segundo-2015/mat.js';
import { carGeo, CAR_COLOURS } from '../../engine/world/tiles.js';
import { plantMaterial, treeAt, palmAt, shrubAt, hedgeBox, mergePlants } from '../../engine/plants.js';
import { Acc } from '../../engine/world/sitekit.js';
import A from './amie.json';
import SIDES from './data/frontage_walks.json';                                 // (run 6: the bake's projection of the rows file's `walks`, without the notes — frontage.py walks_projection)

/* ── (round 9, sides) the front laid from the street's row: the walk's back is the kerb + the row's strip + walk (the
   rows the tiles read, data/frontage_seen.json `walks`, read here through its projection data/frontage_walks.json); what amie.json laid between the walk's back as it was (front.w0)
   and the wall's line (front.wall) is moved to lie between the row's walk back and the wall, in proportion — the walls
   stay. The entry's six steps keep the gate's end and start at the walk's back. ONE description: a survey's correction
   of a width in the row moves the home's front with it. ── */
const FR = A.front, WALK_AT_KERB = 1.8;                                            // (streets.py WALKW: a walk where no row says)
const rowW = (street, side, x, z) => { for (const q of SIDES.walks || []) { if (q.street !== street || (q.side && q.side !== side)) continue; const b = q.box; if (b && ((b[0] != null && x < b[0]) || (b[1] != null && x > b[1]) || (b[2] != null && z < b[2]) || (b[3] != null && z > b[3]))) continue; return q.walk + (q.strip || 0); } return WALK_AT_KERB; };
const kerbX = z => { const K = FR.amie.kerb; if (z <= K[0][1]) return K[0][0]; for (let i = 0; i + 1 < K.length; i++) if (z <= K[i + 1][1]) return K[i][0] + (K[i + 1][0] - K[i][0]) * (z - K[i][1]) / (K[i + 1][1] - K[i][1]); return K[K.length - 1][0]; };
export const walkBackAmie = z => kerbX(z) + rowW(FR.amie.street, FR.amie.side, kerbX(z), z);
export const walkBackEmerald = x => FR.emerald.kerb - rowW(FR.emerald.street, FR.emerald.side, x, FR.emerald.kerb);
const fx = (x, z) => { const a = FR.amie; if (z < a.z[0] || z > a.z[1] || x < a.w0 - 0.15 || x > a.wall) return x; const w1 = walkBackAmie(z); return a.wall - (a.wall - Math.max(x, a.w0)) * (a.wall - w1) / (a.wall - a.w0); };
const fz = (x, z) => { const e = FR.emerald; if (x < e.x[0] || x > e.x[1] || z > e.w0 + 0.15 || z < e.wall) return z; const w1 = walkBackEmerald(x); return e.wall + (Math.min(z, e.w0) - e.wall) * (w1 - e.wall) / (e.w0 - e.wall); };
const tp = p => { const x = fx(p[0], p[1]), z = fz(p[0], p[1]); p[0] = x; p[1] = z; return p; };
const tb = b => { const xm = (b[0] + b[2]) / 2, zm = (b[1] + b[3]) / 2, x0 = fx(b[0], zm), x1 = fx(b[2], zm), z0 = fz(xm, b[1]), z1 = fz(xm, b[3]); b[0] = x0; b[2] = x1; b[1] = z0; b[3] = z1; return b; };
if (FR && !A.front.done) {
  A.front.done = true;
  for (const b of A.fronts.banks) tb(b);
  for (const f of A.fronts.fences) f.line.forEach(tp);
  A.fronts.walks.forEach(tb); A.fronts.boulders.forEach(tp); A.fronts.plants.forEach(tp);
  for (const b of [A.entry.pergola.box, A.corner.box, A.northHedge.box, ...A.walk.area]) tb(b);
  tp(A.entry.lamp); A.sign && tp(A.sign.at); A.arrive && tp(A.arrive.gate);
  for (const t of A.trees) { const p = tp([t[1], t[2]]); t[1] = p[0]; t[2] = p[1]; }
  A.shrubs.forEach(tp);
  for (const poly of A.paving.asphalt) poly.forEach(tp);
  for (const f of A.fences) f.line.forEach(tp);
  for (const s of A.steps) if (s.id !== 'amie') tb(s.box);
  // the entry: six steps from the walk's back up to the gate's end (the landing what is left before them, if anything)
  const st = A.entry.steps.box, zm = (st[1] + st[3]) / 2, w = walkBackAmie(zm), run0 = st[2] - st[0];
  st[0] = Math.max(w, st[2] - run0); A.entry.landing[0] = w; A.entry.landing[2] = st[0];
  for (const s of A.steps) if (s.id === 'amie') { s.box[0] = st[0]; s.box[2] = st[2]; }
  A.entry.rail[0][0] = st[0];
  for (const q of A.fronts.walks) if (q[1] === A.entry.landing[1] && q[3] === A.entry.landing[3]) { q[0] = A.entry.landing[0]; q[2] = A.entry.landing[2]; }   // (the landing's own walk: what is left before the steps)
  A.front.tread = (st[2] - st[0]) / A.entry.steps.n;                                // (≥ 0.28 m, or the steps do not fit: told, not squeezed)
  /* (run 10) the public walks along the house, from the kerb to the row's walk back, in pieces of 4 m overlapping 0.5 m
     (each to the narrowest walk back over its length); then each way out of the site carried onto them: to the walk's
     back + OUT_LAP (more than a walker's width), or a drive's across the walk to the kerb */
  const OUT_LAP = 0.5, PUB = 4.0;
  A.walk.streets = {};                                                             // (for the checks: which pieces are a street's public walk, and on which side its roadway lies)
  for (const p of A.walk.public || []) for (let s = p.along[0]; s < p.along[1] - 0.01; s += PUB - 0.5) {
    const e = Math.min(p.along[1], s + PUB), m = [s, (s + e) / 2, e], st = (A.walk.streets[p.street] ||= { road: p.street === 'amie' ? 'w' : 's', pieces: [] });
    st.pieces.push(A.walk.area.length);
    if (p.street === 'amie') A.walk.area.push([Math.max(...m.map(kerbX)), s, Math.min(...m.map(walkBackAmie)), e]);
    else A.walk.area.push([s, Math.max(...m.map(walkBackEmerald)), e, FR.emerald.kerb]);
  }
  for (const o of A.walk.outs || []) {
    const b = A.walk.area[o.piece], zm = (b[1] + b[3]) / 2, xm = (b[0] + b[2]) / 2;
    if (o.street === 'amie') b[0] = Math.min(b[0], o.to === 'kerb' ? kerbX(zm) : walkBackAmie(zm) - OUT_LAP);
    else b[3] = Math.max(b[3], o.to === 'kerb' ? FR.emerald.kerb : walkBackEmerald(xm) + OUT_LAP);
  }
}

const C = c => new THREE.Color(c), dk = (c, f) => C(c).multiplyScalar(f);
const WHITE = C('#ffffff'), BRONZE = C('#4a3b2c'), GALV = C('#9ea3a6'), UP = [0, 1, 0], DOWN = [0, -1, 0];
const cross = (a, b, d) => { const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2]; return [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx]; };
/** a quad that faces the way `w` points, in whatever order its corners come */
const oq = (acc, a, b, c, d, k, w, uvs) => { const n = cross(a, b, d); if (n[0] * w[0] + n[1] * w[1] + n[2] * w[2] >= 0) acc.quad(a, b, c, d, k, uvs); else acc.quad(a, d, c, b, k, uvs && [uvs[0], uvs[1], uvs[6], uvs[7], uvs[4], uvs[5], uvs[2], uvs[3]]); };
const inBox = ([x0, z0, x1, z1], x, z, e = 0) => x >= x0 - e && x <= x1 + e && z >= z0 - e && z <= z1 + e;
const inPoly = (pts, x, z) => { let c = false; for (let i = 0, j = pts.length - 1; i < pts.length; j = i++) { const [xi, zi] = pts[i], [xj, zj] = pts[j]; if ((zi > z) !== (zj > z) && x < (xj - xi) * (z - zi) / (zj - zi) + xi) c = !c; } return c; };

/* ── how high he stands: the house's floor (the court, the notches, the passages) a metre up, steps between, the walks
   at the tiles' 0.12 m, the lot and the drives at the street's −0.02 ── */
const G = A.G, B = A.building;
const G_BOXES = [A.entry.notch, [4231.9, 8937.3, 4238.6, 8938.5], ...B.passages.map(p => p.box), [4250.8, 8990.7, 4256.9, 9001.2], [4288.1, 8969.1, 4291.7, 8974.0], tb([4226.2, 8945.4, 4228.9, 9003.1]), tb([4226.2, 9001.2, 4297.3, 9003.1])];
const WALK_BOXES = [tb([4222.95, 8890.0, 4225.0, 9009.95]), tb([4222.95, 9008.1, 4330.0, 9009.95]), A.entry.landing, ...A.fronts.walks, A.eastStrip.box];   // (the public walks to the row's walk back: tb)
/** the height of a step's tread at (x, z), or null off it */
function stepAt(s, x, z) {
  if (!inBox(s.box, x, z)) return null;
  const [x0, z0, x1, z1] = s.box, t = { '+x': (x - x0) / (x1 - x0), '-x': (x1 - x) / (x1 - x0), '+z': (z - z0) / (z1 - z0), '-z': (z1 - z) / (z1 - z0) }[s.rise];
  const k = Math.min(s.n - 1, Math.max(0, Math.floor(t * s.n)));
  return s.from + (k + 1) * (G - s.from) / s.n;
}
export function amieFloor(x, z) {
  for (const s of A.steps) { const y = stepAt(s, x, z); if (y !== null) return y; }
  if (inPoly(B.court, x, z) || G_BOXES.some(b => inBox(b, x, z))) return G;
  if (WALK_BOXES.some(b => inBox(b, x, z))) return 0.12;
  return -0.02;
}

/** the frame of a wall from a to b: u along it, o out of it (s = +1: to the left of travel seen from above, −1: to the right), y up */
function frame([ax, az], [bx, bz], s = 1) {
  const L = Math.hypot(bx - ax, bz - az) || 1e-9, ux = (bx - ax) / L, uz = (bz - az) / L, nx = uz * s, nz = -ux * s, N = [nx, 0, nz], U = [ux, 0, uz], neg = v => [-v[0], -v[1], -v[2]];
  const P = (u, y, o = 0) => [ax + ux * u + nx * o, y, az + uz * u + nz * o];
  return { a: [ax, az], b: [bx, bz], L, P, N, U, ux, uz, nx, nz,
    face: (acc, u0, u1, y0, y1, k, o = 0, uvs) => oq(acc, P(u0, y0, o), P(u1, y0, o), P(u1, y1, o), P(u0, y1, o), k, N, uvs),
    /** a box: along u0…u1, up y0…y1, out o0…o1; `skip`: o the outer face, i the inner, a and b its two ends, t its top, u underneath */
    box(acc, u0, u1, y0, y1, o0, o1, k, skip = '') {
      if (!skip.includes('o')) oq(acc, P(u0, y0, o1), P(u1, y0, o1), P(u1, y1, o1), P(u0, y1, o1), k, N);
      if (!skip.includes('i')) oq(acc, P(u0, y0, o0), P(u1, y0, o0), P(u1, y1, o0), P(u0, y1, o0), k, neg(N));
      if (!skip.includes('a')) oq(acc, P(u0, y0, o0), P(u0, y0, o1), P(u0, y1, o1), P(u0, y1, o0), k, neg(U));
      if (!skip.includes('b')) oq(acc, P(u1, y0, o0), P(u1, y0, o1), P(u1, y1, o1), P(u1, y1, o0), k, U);
      if (!skip.includes('t')) oq(acc, P(u0, y1, o0), P(u1, y1, o0), P(u1, y1, o1), P(u0, y1, o1), k, UP);
      if (!skip.includes('u')) oq(acc, P(u0, y0, o0), P(u1, y0, o0), P(u1, y0, o1), P(u0, y0, o1), k, DOWN);
    },
    /** the box of the world a stretch of it fills (for the walker) */
    solid(u0, u1, y0, y1, o0, o1) { const p = P(u0, 0, o0), q = P(u1, 0, o1); return { x0: Math.min(p[0], q[0]), x1: Math.max(p[0], q[0]), y0, y1, z0: Math.min(p[2], q[2]), z1: Math.max(p[2], q[2]) }; },
  };
}
/** the walls of a ring of (x, z) points: each faces away from the ring's inside, or — a court's — into it */
function ring(pts, court = false) {
  let a2 = 0; const n = pts.length;
  for (let i = 0; i < n; i++) { const [ax, az] = pts[i], [bx, bz] = pts[(i + 1) % n]; a2 += ax * bz - bx * az; }
  const s = (a2 > 0 ? 1 : -1) * (court ? -1 : 1);
  return pts.map((a, i) => frame(a, pts[(i + 1) % n], s));
}
/** a closed outline rounded off (Chaikin's corner cutting) */
const smooth = (pts, n = 2) => { let p = pts; for (let k = 0; k < n; k++) p = p.flatMap((a, i) => { const b = p[(i + 1) % p.length]; return [[a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25], [a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75]]; }); return p; };
/** a closed outline moved out by d (its corners along their bisectors) */
const grow = (pts, d) => {
  let a2 = 0; pts.forEach(([ax, az], i) => { const [bx, bz] = pts[(i + 1) % pts.length]; a2 += ax * bz - bx * az; }); const s = a2 > 0 ? 1 : -1;
  const nrm = (a, b) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1; return [s * (b[1] - a[1]) / L, -s * (b[0] - a[0]) / L]; };
  return pts.map((p, i) => { const a = pts[(i - 1 + pts.length) % pts.length], b = pts[(i + 1) % pts.length], n1 = nrm(a, p), n2 = nrm(p, b), m = [n1[0] + n2[0], n1[1] + n2[1]], L = Math.hypot(...m) || 1, c = Math.max(0.5, (m[0] * n1[0] + m[1] * n1[1]) / L); return [p[0] + m[0] / L * d / c, p[1] + m[1] / L * d / c]; });
};
const circle = (x, z, r, n = 24) => Array.from({ length: n }, (_, i) => [x + r * Math.cos(i / n * Math.PI * 2), z + r * Math.sin(i / n * Math.PI * 2)]);
/** a flat outline with holes, facing up */
function flat(acc, outline, holes, y, k) {
  const all = [...outline, ...holes.flat()], V = p => p.map(([x, z]) => new THREE.Vector2(x, z));
  for (const [a, b, d] of THREE.ShapeUtils.triangulateShape(V(outline), holes.map(V))) { const p = i => [all[i][0], y, all[i][1]]; oq(acc, p(a), p(b), p(d), p(d), k, UP); }
}

/* ── pictures ── */
/** a rail seen from the side: upright bars and a rail top and bottom, the rest clear · 1 m × the rail's height */
const railTex = () => canvasTex(128, 128, (g, w, h) => {
  g.clearRect(0, 0, w, h); g.fillStyle = 'rgba(255,255,255,1)';
  for (let i = 0; i < 8; i++) g.fillRect(i * w / 8 + 5, 0, 5, h);
  g.fillRect(0, 0, w, 9); g.fillRect(0, h - 12, w, 7);
});
/** a window's glass: the room behind dim, a blind or a curtain in it · 1 window */
const glassTex = lit => canvasTex(128, 128, (g, w, h) => {
  const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, lit ? '#8f8468' : '#5d6d78'); gr.addColorStop(0.5, lit ? '#6f6650' : '#2c3840'); gr.addColorStop(1, lit ? '#5a5240' : '#1d262c'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  g.fillStyle = 'rgba(232,228,216,0.5)'; for (let i = 0; i < 14; i++) g.fillRect(4 + i * 9, 0, 6, h * 0.94);
  g.fillStyle = 'rgba(255,255,255,0.1)'; g.beginPath(); g.moveTo(0, h * 0.1); g.lineTo(w * 0.45, 0); g.lineTo(w * 0.75, 0); g.lineTo(0, h * 0.5); g.fill();
}, { repeat: false });
/** upright boards, a hand's width each, their joints dark · 1 m (white: the colour comes with the quad) */
const boardTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(9); g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h);
  for (let x = 0; x < w; x += 36) { g.fillStyle = `rgba(0,0,0,${(0.04 + R() * 0.1).toFixed(3)})`; g.fillRect(x, 0, 36, h); g.fillStyle = 'rgba(0,0,0,0.45)'; g.fillRect(x, 0, 3, h); for (let k = 0; k < 6; k++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.08).toFixed(3)})`; g.fillRect(x + 4 + R() * 28, 0, 1 + R() * 2, h); } }
});
/** red brick paving laid in a herringbone, its joints sanded pale · 2 m */
const brickTex = () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(21); g.fillStyle = '#d9c8ad'; g.fillRect(0, 0, w, h);
  const u = 16;                                                                     // (a brick 0.2 × 0.1 m: 32 × 16 px)
  for (let i = -40; i < 40; i++) for (let j = -40; j < 40; j++) {
    const x = (i + j) * u, y = (j - i) * u, shade = () => `rgb(${150 + R() * 40 | 0},${70 + R() * 22 | 0},${52 + R() * 18 | 0})`;
    g.fillStyle = shade(); g.fillRect(x + 1, y + 1, 2 * u - 2, u - 2); g.fillStyle = shade(); g.fillRect(x + 2 * u + 1 - u, y + u + 1 - 2 * u + u, u - 2, 2 * u - 2);
  }
  for (let k = 0; k < 2500; k++) { g.fillStyle = `rgba(0,0,0,${(R() * 0.12).toFixed(3)})`; g.fillRect(R() * w, R() * h, 2, 2); }
});
/** shingles in courses · 1 m */
const shingleTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(31); g.fillStyle = '#ffffff'; g.fillRect(0, 0, w, h);
  for (let y = 0; y < h; y += 32) { g.fillStyle = 'rgba(0,0,0,0.35)'; g.fillRect(0, y, w, 3); for (let x = (y / 32 % 2) * 20; x < w; x += 40) { g.fillStyle = `rgba(0,0,0,${(R() * 0.2).toFixed(3)})`; g.fillRect(x, y + 3, 38, 29); g.fillStyle = 'rgba(0,0,0,0.3)'; g.fillRect(x, y + 3, 2, 29); } }
});
/** water in a pool: its blue-green, the light's net on its floor · 2 m */
const waterTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(5); g.fillStyle = '#58b9cf'; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(214,246,250,0.55)'; g.lineWidth = 2.2;
  for (let k = 0; k < 46; k++) { const x = R() * w, y = R() * h; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 18 + R() * 20, y - 12 + R() * 24, x + 30 + R() * 22, y + 14 - R() * 28, x + 58 + R() * 16, y + R() * 12 - 6); g.stroke(); }
  g.fillStyle = 'rgba(20,90,120,0.16)'; for (let k = 0; k < 60; k++) g.fillRect(R() * w, R() * h, 14 + R() * 24, 3 + R() * 5);
});
/** the sign's board: the house's name and number in plain letters */
const signTex = (words, number, board = '#efe7d6', ink = '#3a2e26') => canvasTex(512, 160, (g, w, h) => {   // (run 4: the board's own colour and its letters', as amie.json `sign` gives them)
  g.fillStyle = board; g.fillRect(0, 0, w, h); g.strokeStyle = ink; g.lineWidth = 6; g.strokeRect(7, 7, w - 14, h - 14);
  g.fillStyle = ink; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.font = '600 44px Helvetica, Arial, sans-serif'; g.fillText(words, w / 2, number ? h * 0.38 : h * 0.52, w - 40);
  if (number) { g.font = '500 36px Helvetica, Arial, sans-serif'; g.fillText(number, w / 2, h * 0.74, w - 40); }
}, { repeat: false });

export function buildAmie({ scene, shared }) {
  const R = rng(17), solids = (shared && shared.solids) || [];
  const stucco = new THREE.MeshStandardMaterial({ map: stuccoTex('#f2efe8', 6), vertexColors: true, roughness: 0.95 });
  const concM = new THREE.MeshStandardMaterial({ map: concTex('#d6d1c6', 4, false), vertexColors: true, roughness: 0.92, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const asph = X.asphalt('#3f3f3f', 9).clone(); asph.polygonOffset = true; asph.polygonOffsetFactor = -1; asph.polygonOffsetUnits = -1;
  const lawnM = X.lawn().clone(); lawnM.vertexColors = true; lawnM.polygonOffset = true; lawnM.polygonOffsetFactor = -1; lawnM.polygonOffsetUnits = -1;
  const roofM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.96 });
  const woodM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.82 });
  const boardT = boardTex(), boardM = new THREE.MeshStandardMaterial({ map: boardT, vertexColors: true, roughness: 0.85 });
  const brickM = new THREE.MeshStandardMaterial({ map: brickTex(), roughness: 0.9, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 });
  const shingleM = new THREE.MeshStandardMaterial({ map: shingleTex(), vertexColors: true, roughness: 0.92 });
  const plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.2 });
  const glassM = new THREE.MeshStandardMaterial({ map: glassTex(false), roughness: 0.12, metalness: 0.35 });
  const litM = new THREE.MeshStandardMaterial({ map: glassTex(true), roughness: 0.2, metalness: 0.1, emissive: '#ffcf8a', emissiveMap: glassTex(true), emissiveIntensity: 0 });
  const railM = new THREE.MeshStandardMaterial({ map: railTex(), vertexColors: true, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.5, metalness: 0.5 });
  const waterT = waterTex(); const waterM = new THREE.MeshStandardMaterial({ map: waterT, roughness: 0.08, metalness: 0.15, emissive: '#2aa2c4', emissiveMap: waterT, emissiveIntensity: 0.06 });
  const lampM = new THREE.MeshStandardMaterial({ color: '#f3ead2', emissive: '#ffe3a6', emissiveIntensity: 0, roughness: 0.4 });

  const ground = Acc(3), conc = Acc(2), lawn = Acc(3), brick = Acc(2), walls = Acc(3.2), roofs = Acc(4), wood = Acc(1), boards = Acc(1), shingles = Acc(1), metal = Acc(1), glass = Acc(1), lit = Acc(1), rail = Acc(1), water = Acc(2), lamps = Acc(1);
  const plants = [], cars = [];
  const RT = G + B.floors * B.fl + 0.25, WALL = C(B.wall), TRIM = C(B.trim), FRAME = C(B.frame), PANEL = C(B.panel), BOARD = C(B.board), IVY = C('#5b7a45'), GRASS = WHITE;

  /* ── a window in a dark frame proud of the wall, the glass in it; some are lit at night ── */
  const pane = (F, u0, u1, y0, y1) => { F.box(metal, u0 - 0.05, u1 + 0.05, y0 - 0.05, y1 + 0.05, 0, 0.06, FRAME, 'i'); F.face(R() < 0.36 ? lit : glass, u0, u1, y0, y1, WHITE, 0.065, [0, 0, 1, 0, 1, 1, 0, 1]); };
  const door = (F, uc, y, k = TRIM, w = 0.9, h = 2.03) => { F.box(metal, uc - w / 2 - 0.05, uc + w / 2 + 0.05, y, y + h + 0.05, 0, 0.04, FRAME, 'iu'); F.box(metal, uc - w / 2, uc + w / 2, y + 0.01, y + h, 0.03, 0.06, k, 'iu'); };
  /** a run of rail: bars in a picture, a hand rail on top */
  const railRun = (p, q, y, h, k = BRONZE, y2 = y) => {
    const L = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1;
    rail.quad([p[0], y, p[1]], [q[0], y2, q[1]], [q[0], y2 + h, q[1]], [p[0], y + h, p[1]], k, [0, 0, L, 0, L, 1, 0, 1]);
    metal.bar([p[0], y + h, p[1]], [q[0], y2 + h, q[1]], 0.05, k);
  };
  /** a balcony on an upper floor: its slab, a solid cream panel on three sides edged in dark brown, the glass door behind */
  const balcony = (F, u, y, [bw, bd, bh], [gw, gh]) => {
    pane(F, u - gw / 2, u + gw / 2, y + 0.06, y + gh);
    const a = u - bw / 2, b = u + bw / 2;
    F.box(walls, a, b, y - 0.18, y, 0, bd, PANEL, 'i');
    F.box(walls, a, b, y, y + bh, bd - 0.07, bd, PANEL, 'iu'); F.box(walls, a, a + 0.07, y, y + bh, 0, bd - 0.07, PANEL, 'iu'); F.box(walls, b - 0.07, b, y, y + bh, 0, bd - 0.07, PANEL, 'iu');
    F.box(wood, a - 0.03, b + 0.03, y + bh, y + bh + 0.07, bd - 0.1, bd + 0.03, TRIM, 'i');                 // the cap along the front
    F.box(wood, a - 0.03, a + 0.1, y + bh, y + bh + 0.07, 0, bd - 0.1, TRIM, 'iu'); F.box(wood, b - 0.1, b + 0.03, y + bh, y + bh + 0.07, 0, bd - 0.1, TRIM, 'iu');
    F.box(wood, a - 0.03, b + 0.03, y - 0.2, y - 0.06, bd, bd + 0.03, TRIM, 'i');                          // the edge along the slab
    F.box(wood, a - 0.03, a + 0.06, y - 0.2, y + bh, bd - 0.02, bd + 0.03, TRIM, 'iu'); F.box(wood, b - 0.06, b + 0.03, y - 0.2, y + bh, bd - 0.02, bd + 0.03, TRIM, 'iu');
  };

  /* ── the ways in: open passages through the house at the floor's level ── */
  const holesOf = F => {
    const out = [];
    for (const p of B.passages) {
      const [x0, z0, x1, z1] = p.box, ns = Math.abs(F.ux) < 0.02, ew = Math.abs(F.uz) < 0.02;
      if (ns && p.along === 'x' && (Math.abs(F.a[0] - x0) < 0.3 || Math.abs(F.a[0] - x1) < 0.3)) { const za = Math.max(z0, Math.min(F.a[1], F.b[1])), zb = Math.min(z1, Math.max(F.a[1], F.b[1])); if (zb - za > 0.4) { const ua = Math.abs(za - F.a[1]), ub = Math.abs(zb - F.a[1]); out.push([Math.min(ua, ub), Math.max(ua, ub), p.h]); } }
      if (ew && p.along === 'z' && (Math.abs(F.a[1] - z0) < 0.3 || Math.abs(F.a[1] - z1) < 0.3)) { const xa = Math.max(x0, Math.min(F.a[0], F.b[0])), xb = Math.min(x1, Math.max(F.a[0], F.b[0])); if (xb - xa > 0.4) { const ua = Math.abs(xa - F.a[0]), ub = Math.abs(xb - F.a[0]); out.push([Math.min(ua, ub), Math.max(ua, ub), p.h]); } }
    }
    return out.sort((a, b) => a[0] - b[0]);
  };
  /** a wall from the ground to the roof, open where a passage goes through it; under the eaves a soffit on outriggers, a
      dark fascia at their ends, the roof running out over them → its openings */
  const E = B.eave, FAS = B.fascia, SOF = C(B.soffit), ROOF = C(B.roof);
  const wall = F => {
    const hs = holesOf(F); let u = 0;
    for (const [a, b, h] of hs) { if (a > u + 0.01) { F.face(walls, u, a, 0, RT, WALL); solids.push(F.solid(u, a, 0, RT, -0.25, 0.02)); } F.face(walls, a, b, G + h, RT, WALL); F.face(walls, a, b, 0, G, dk(B.wall, 0.9)); u = b; }
    if (u < F.L - 0.01) { F.face(walls, u, F.L, 0, RT, WALL); solids.push(F.solid(u, F.L, 0, RT, -0.25, 0.02)); }
    if (F.L < 1.2) return hs;
    oq(roofs, F.P(-E, RT + 0.05, 0), F.P(F.L + E, RT + 0.05, 0), F.P(F.L + E, RT + 0.05, E), F.P(-E, RT + 0.05, E), ROOF, UP);
    oq(walls, F.P(-E, RT - 0.14, 0), F.P(F.L + E, RT - 0.14, 0), F.P(F.L + E, RT - 0.14, E), F.P(-E, RT - 0.14, E), SOF, DOWN);
    F.box(wood, -E, F.L + E, RT - FAS, RT + 0.06, E - 0.05, E, TRIM, 'i');
    const n = Math.max(1, Math.round(F.L / 1.8)); for (let k = 0; k <= n; k++) { const uu = Math.min(F.L - 0.08, Math.max(0.08, k * F.L / n)); F.box(wood, uu - 0.05, uu + 0.05, RT - 0.14 - 0.22, RT - 0.14, 0, E - 0.05, TRIM, 'i'); }
    return hs;
  };
  const clearOf = (hs, u, half) => hs.every(([a, b]) => u + half < a - 0.2 || u - half > b + 0.2);
  const kindOf = F => { const f = B.faces.find(f => inBox(f.box, F.a[0], F.a[1], 0.05) && inBox(f.box, F.b[0], F.b[1], 0.05)); return f ? f.kind : 'plain'; };

  /* ── the house's outer walls ── */
  const outer = ring(B.outer), court = ring(B.court, true), fr = B.front, pl = B.plain;
  outer.forEach((F, i) => {
    const hs = wall(F), kind = kindOf(F); if (F.L < 3.2 || kind === 'blank') return;
    const S = kind === 'front' ? fr : kind === 'small' ? B.small : pl, bays = Math.max(1, Math.round(F.L / S.bay)), step = F.L / bays, [ww, wh, sill] = S.window;
    for (let k = 0; k < bays; k++) {
      const u = (k + 0.5) * step, b = kind === 'front' && fr.pattern[(k + i) % fr.pattern.length] === 'b' && step > fr.balcony[0] + 0.3;
      if (kind === 'front' && !b) F.face(boards, u - Math.min(1.3, step / 2 - 0.15), u + Math.min(1.3, step / 2 - 0.15), G + B.fl - 0.2, G + 3 * B.fl - 0.1, BOARD, 0.03, [0, 0, 2.6, 0, 2.6, 5.9, 0, 5.9]);   // the board panel between the balconies
      for (let f = 0; f < B.floors; f++) {
        const y = G + f * B.fl;
        if (f === 0 && !clearOf(hs, u, ww / 2)) continue;
        if (b && f > 0) balcony(F, u, y, fr.balcony, fr['glass door']);
        else if (kind === 'front' && f === 0) pane(F, u - 0.9, u + 0.9, y + 0.06, y + 2.05);                 // (the ground floor's patio doors, behind the fence)
        else pane(F, u - ww / 2, u + ww / 2, y + sill, y + sill + wh);
      }
    }
  });
  /* ── its walls on the court: a window to each bay, a balcony to every other one upstairs, glass doors onto the court below ── */
  court.forEach((F, i) => {
    const hs = wall(F); if (F.L < 2.4) return;
    const bays = Math.max(1, Math.round(F.L / pl.bay)), step = F.L / bays;
    for (let k = 0; k < bays; k++) for (let f = 0; f < B.floors; f++) {
      const u = (k + 0.5) * step, y = G + f * B.fl;
      if (f === 0) { if (clearOf(hs, u, 1.0)) { if (step > 2.6 && (k + i) % 2 === 0) door(F, u, y, C('#6b5240'), 0.95); else pane(F, u - 0.7, u + 0.7, y + 0.95, y + 2.15); } continue; }
      if ((k + i) % 2 === 0 && step > 3.2) balcony(F, u, y, [Math.min(3.0, step - 0.4), 1.0, 1.05], [1.8, 2.05]); else pane(F, u - Math.min(0.7, F.L / 2 - 0.4), u + Math.min(0.7, F.L / 2 - 0.4), y + 0.95, y + 2.15);
    }
  });
  /* the passages themselves: floor, two sides, a ceiling */
  for (const p of B.passages) {
    const [x0, z0, x1, z1] = p.box, K = dk(B.wall, 0.82), h = G + p.h;
    conc.quad([x0, G + 0.01, z1], [x1, G + 0.01, z1], [x1, G + 0.01, z0], [x0, G + 0.01, z0], dk('#ffffff', 0.9));
    oq(walls, [x0, h, z0], [x1, h, z0], [x1, h, z1], [x0, h, z1], dk(B.wall, 0.7), DOWN);
    if (p.along === 'x') { oq(walls, [x0, 0, z0], [x1, 0, z0], [x1, h, z0], [x0, h, z0], K, [0, 0, 1]); oq(walls, [x0, 0, z1], [x1, 0, z1], [x1, h, z1], [x0, h, z1], K, [0, 0, -1]); solids.push({ x0, x1, y0: 0, y1: h, z0: z0 - 0.2, z1: z0 }, { x0, x1, y0: 0, y1: h, z0: z1, z1: z1 + 0.2 }); }
    else { oq(walls, [x0, 0, z0], [x0, 0, z1], [x0, h, z1], [x0, h, z0], K, [1, 0, 0]); oq(walls, [x1, 0, z0], [x1, 0, z1], [x1, h, z1], [x1, h, z0], K, [-1, 0, 0]); solids.push({ x0: x0 - 0.2, x1: x0, y0: 0, y1: h, z0, z1 }, { x0: x1, x1: x1 + 0.2, y0: 0, y1: h, z0, z1 }); }
  }
  /* the flat roof: the ring between the two outlines */
  flat(roofs, B.outer, [B.court], RT + 0.05, C(B.roof));
  /* the canopy over the way in from Amie: a dark flat roof on two posts */
  { const [x0, z0, x1, z1] = B.canopy.box, y = G + B.canopy.y; wood.box(x0, y, z0, x1, y + 0.22, z1, dk(B.trim, 0.8)); }

  /* ── the floor a metre up: the notches and the patios behind the fence; steps between it and the walks ── */
  const notchA = A.entry.notch, slot = [4231.9, 8937.3, 4238.6, 8938.5], notchS = [4250.8, 8990.7, 4256.9, 9001.2], notchE = [4288.1, 8969.1, 4291.7, 8974.0];
  for (const [x0, z0, x1, z1] of [notchA, slot, notchS]) conc.poly([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], G + 0.01, dk('#ffffff', 0.95));
  for (const [x0, z0, x1, z1] of [tb([4226.32, 8945.4, 4228.9, 9001.2]), tb([4226.32, 9001.2, 4250.8, 9002.98]), [4256.9, 9001.2, 4297.3, 9002.98]]) roofs.poly([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], G - 0.02, dk('#ffffff', 0.85));
  // the drop at the notches' open edges where no step is: from Amie's ivy to the floor; under the fence
  oq(walls, [notchA[0], 0, notchA[1]], [notchA[0], 0, 8940.4], [notchA[0], G, 8940.4], [notchA[0], G, notchA[1]], dk(B.wall, 0.88), [-1, 0, 0]);
  for (const s of A.steps) {
    const [x0, z0, x1, z1] = s.box, ax = s.rise.endsWith('x');
    for (let k = 0; k < s.n; k++) {
      const t0 = k / s.n, t1 = (k + 1) / s.n, y = s.from + (k + 1) * (G - s.from) / s.n, lo = (t) => s.rise[0] === '+' ? (ax ? x0 + (x1 - x0) * t : z0 + (z1 - z0) * t) : (ax ? x1 - (x1 - x0) * t : z1 - (z1 - z0) * t);
      const a = Math.min(lo(t0), lo(k + 1 === s.n ? 1 : t1)), b = Math.max(lo(t0), lo(k + 1 === s.n ? 1 : t1));
      // (each tread a block from the ground to its top, reaching on under the next ones)
      const e = s.rise[0] === '+' ? [a, ax ? x1 : z1] : [ax ? x0 : z0, b];
      if (ax) conc.box(e[0], 0, z0, e[1], y, z1, dk('#ffffff', 0.97 - (k % 2) * 0.03), s.rise[0] === '+' ? 'X' : 'x'); else conc.box(x0, 0, e[0], x1, y, e[1], dk('#ffffff', 0.97 - (k % 2) * 0.03), s.rise[0] === '+' ? 'Z' : 'z');
    }
  }
  // the hand rail of the steps on Amie, the iron fence and its gate across the notch, the pergola over it, the globe lamp
  { const E2 = A.entry, [p, q] = E2.rail; railRun([p[0], p[1]], [q[0], q[1]], 0.12 + 0.05, 0.86, BRONZE, G + 0.05);
    for (const [x, y] of [[p[0], 0.12], [q[0], G]]) metal.post(x, p[1], 0.03, 0.03, y, y + 0.92, BRONZE, 6);
    const gx = E2.gate.x, [za, zb] = E2.gate.z, [la, lb] = E2.gate.leaf, h = E2.gate.h;
    for (const [z0, z1] of [[za, la], [lb, zb]]) { railRun([gx, z0], [gx, z1], G, h); solids.push({ x0: gx - 0.06, x1: gx + 0.06, y0: 0, y1: G + h, z0, z1 }); }
    // (the gate's two leaves stand open, swung in against the notch's sides)
    railRun([gx + 0.06, la + 0.05], [gx + 0.06 + (lb - la) / 2, la + 0.05], G + 0.02, h); railRun([gx + 0.06, lb - 0.05], [gx + 0.06 + (lb - la) / 2, lb - 0.05], G + 0.02, h);
    solids.push({ x0: gx, x1: gx + 0.1 + (lb - la) / 2, y0: 0, y1: G + h, z0: la, z1: la + 0.1 }, { x0: gx, x1: gx + 0.1 + (lb - la) / 2, y0: 0, y1: G + h, z0: lb - 0.1, z1: lb });
    for (const z of [za, la, lb, zb]) metal.post(gx, z, 0.05, 0.05, G, G + h + 0.1, BRONZE, 6, true);
    const [x0, z0, x1, z1] = E2.pergola.box, y = E2.pergola.y, BR = dk(B.trim, 1.05);
    for (const [x, z] of [[x0 + 0.2, z0 + 0.25], [x0 + 0.2, z1 - 0.25]]) { wood.box(x - 0.09, amieFloor(x, z), z - 0.09, x + 0.09, y, z + 0.09, BR); solids.push({ x0: x - 0.1, x1: x + 0.1, y0: 0, y1: y, z0: z - 0.1, z1: z + 0.1 }); }
    for (const z of [z0 + 0.25, z1 - 0.25]) wood.box(x0, y, z - 0.08, x1, y + 0.28, z + 0.08, BR);                                   // the two beams, the wall carrying their inner ends
    for (let x = x0 + 0.15; x <= x1; x += 0.55) wood.box(x - 0.04, y + 0.28, z0 - 0.3, x + 0.04, y + 0.46, z1 + 0.3, BR);              // the rafters across them
    const [lx, lz] = E2.lamp; metal.post(lx, lz, 0.05, 0.04, 0.12, 2.2, BRONZE, 8); lamps.post(lx, lz, 0.2, 0.2, 2.2, 2.6, WHITE, 10, true); solids.push({ x0: lx - 0.08, x1: lx + 0.08, y0: 0, y1: 2.4, z0: lz - 0.08, z1: lz + 0.08 });
  }

  /* ── the fronts: banks of ivy sloping up from the public walks, the board fence before the patios, the walks ── */
  for (const [x0, z0, x1, z1, dir, y0, y1, bc] of A.fronts.banks) {
    const h = (x, z) => { const t = { x: (x - x0) / (x1 - x0), '-x': (x1 - x) / (x1 - x0), z: (z - z0) / (z1 - z0), '-z': (z1 - z) / (z1 - z0) }[dir]; return y0 + (y1 - y0) * t; };
    oq(lawn, [x0, h(x0, z0), z0], [x1, h(x1, z0), z0], [x1, h(x1, z1), z1], [x0, h(x0, z1), z1], bc ? C(bc) : IVY, UP);   // (run 4: a bank's own ground where amie.json gives one — Emerald's planted, not ivy: SEEN-9 B2)
    // (its ends, where it meets a walk or a step: a low face of the same green)
    for (const [ax, az, bx, bz, w] of [[x0, z0, x1, z0, [0, 0, -1]], [x0, z1, x1, z1, [0, 0, 1]], [x0, z0, x0, z1, [-1, 0, 0]], [x1, z0, x1, z1, [1, 0, 0]]]) if (h(ax, az) > 0.14 || h(bx, bz) > 0.14) oq(lawn, [ax, 0.1, az], [bx, 0.1, bz], [bx, h(bx, bz), bz], [ax, h(ax, az), az], dk('#5b7a45', 0.8), w);
  }
  for (const { line: [a, b], top: FT, colour } of A.fronts.fences) {
    const y0 = 0.45, FC = C(colour);
    boards.slab(a[0], a[1], b[0], b[1], y0, FT, 0.05, FC, 1, 1);
    wood.slab(a[0], a[1], b[0], b[1], FT, FT + 0.06, 0.1, dk(colour, 0.8));
    solids.push({ x0: Math.min(a[0], b[0]) - 0.06, x1: Math.max(a[0], b[0]) + 0.06, y0: 0, y1: FT, z0: Math.min(a[1], b[1]) - 0.06, z1: Math.max(a[1], b[1]) + 0.06 });
  }
  for (const [x0, z0, x1, z1] of [A.entry.landing, ...A.fronts.walks]) conc.poly([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], 0.125, dk('#e8d6b4', 1));   // (tan, as Street View has the walk up to the steps)

  /* ── the court: lawn, a walk along its walls, the brick deck, the pool and its spa, loungers and a table ── */
  const P = A.pool, cw = P.coping, pool = smooth(P.outline, 2), lip = grow(pool, cw), [sx, sz] = P.spa.at, spaR = P.spa.r, spaO = spaR + P.spa.rim, [dx0, dz0, dx1, dz1] = P.deck;
  const deckRect = [[dx0, dz0], [dx1, dz0], [dx1, dz1], [dx0, dz1]];
  flat(lawn, B.court, [deckRect], G, GRASS);
  court.forEach(F => { if (F.L > 0.6) oq(conc, F.P(0, G + 0.012, 0), F.P(F.L, G + 0.012, 0), F.P(F.L, G + 0.012, A.court.walkW), F.P(0, G + 0.012, A.court.walkW), dk('#ffffff', 0.93), UP); });
  conc.band(A.court.path.map(([x, z]) => [x, z]), 1.0, G + 0.014, dk('#ffffff', 0.92));
  flat(brick, deckRect, [lip, circle(sx, sz, spaO, 24)], G + 0.02, WHITE);
  // the coping round the water, the tiles under its edge, the water a hand below it
  for (let i = 0; i < pool.length; i++) { const j = (i + 1) % pool.length, a = pool[i], b = pool[j], c = lip[j], d = lip[i]; oq(conc, [a[0], G + 0.05, a[1]], [b[0], G + 0.05, b[1]], [c[0], G + 0.05, c[1]], [d[0], G + 0.05, d[1]], dk('#ffffff', 1.02), UP); oq(conc, [d[0], G + 0.02, d[1]], [c[0], G + 0.02, c[1]], [c[0], G + 0.05, c[1]], [d[0], G + 0.05, d[1]], dk('#ffffff', 0.9), [c[1] - d[1], 0, d[0] - c[0]]); }
  for (let i = 0; i < pool.length; i++) { const j = (i + 1) % pool.length, a = pool[i], b = pool[j]; metal.quad([a[0], G - 0.16, a[1]], [b[0], G - 0.16, b[1]], [b[0], G + 0.05, b[1]], [a[0], G + 0.05, a[1]], C('#9fd2dc')); metal.quad([b[0], G - 0.16, b[1]], [a[0], G - 0.16, a[1]], [a[0], G + 0.05, a[1]], [b[0], G + 0.05, b[1]], C('#9fd2dc')); }
  flat(water, pool, [], G - 0.1, WHITE);
  // the spa: a round wall a little over the deck, its rim, its water
  metal.post(sx, sz, spaO, spaO, G, G + P.spa.up, dk('#d8d2c4', 1), 28, false);
  { const o = circle(sx, sz, spaO, 28), n = circle(sx, sz, spaR, 28); for (let i = 0; i < 28; i++) { const j = (i + 1) % 28; oq(conc, [o[i][0], G + P.spa.up, o[i][1]], [o[j][0], G + P.spa.up, o[j][1]], [n[j][0], G + P.spa.up, n[j][1]], [n[i][0], G + P.spa.up, n[i][1]], dk('#ffffff', 1.02), UP); metal.quad([n[j][0], G - 0.1, n[j][1]], [n[i][0], G - 0.1, n[i][1]], [n[i][0], G + P.spa.up, n[i][1]], [n[j][0], G + P.spa.up, n[j][1]], C('#9fd2dc')); }
    flat(water, n, [], G + P.spa.up - 0.12, WHITE); }
  // what a walker cannot cross: the water (in slices across it), the spa
  { const zs = pool.map(p => p[1]), z0 = Math.min(...zs), z1 = Math.max(...zs);
    for (let z = z0; z < z1; z += 0.5) { const zc = Math.min(z1 - 0.01, z + 0.25), xs = []; for (let i = 0; i < lip.length; i++) { const a = lip[i], b = lip[(i + 1) % lip.length]; if ((a[1] > zc) !== (b[1] > zc)) xs.push(a[0] + (b[0] - a[0]) * (zc - a[1]) / (b[1] - a[1])); } if (xs.length >= 2) solids.push({ x0: Math.min(...xs) - 0.1, x1: Math.max(...xs) - 0.2, y0: 0, y1: G + 0.6, z0: z, z1: Math.min(z1, z + 0.5) }); }
    solids.push({ x0: sx - spaO * 0.85, x1: sx + spaO * 0.85, y0: 0, y1: G + 0.6, z0: sz - spaO * 0.85, z1: sz + spaO * 0.85 }); }
  const DARK = C('#34302c');
  for (const [x, z] of P.loungers) { const y = G + 0.02; metal.box(x - 0.33, y + 0.26, z - 0.95, x + 0.33, y + 0.33, z + 0.45, DARK); oq(metal, [x - 0.33, y + 0.33, z - 0.95], [x + 0.33, y + 0.33, z - 0.95], [x + 0.33, y + 0.78, z - 1.4], [x - 0.33, y + 0.78, z - 1.4], DARK, [0, 0.7, 0.7]); oq(metal, [x - 0.33, y + 0.33, z - 0.95], [x + 0.33, y + 0.33, z - 0.95], [x + 0.33, y + 0.78, z - 1.4], [x - 0.33, y + 0.78, z - 1.4], dk('#34302c', 0.8), [0, -0.7, -0.7]); for (const [ddx, ddz] of [[-0.28, -0.9], [0.28, -0.9], [-0.28, 0.4], [0.28, 0.4]]) metal.post(x + ddx, z + ddz, 0.02, 0.02, y, y + 0.26, GALV, 5, false); solids.push({ x0: x - 0.33, x1: x + 0.33, y0: 0, y1: G + 0.8, z0: z - 1.4, z1: z + 0.45 }); }
  if (P.table) { const [x, z] = P.table, y = G + 0.02; metal.post(x, z, 0.03, 0.03, y, y + 0.72, GALV, 6, false); metal.post(x, z, 0.5, 0.5, y + 0.72, y + 0.75, DARK, 14); for (let k = 0; k < 4; k++) { const a = k * Math.PI / 2 + 0.4, cx = x + Math.cos(a) * 0.85, cz = z + Math.sin(a) * 0.85; metal.box(cx - 0.22, y + 0.42, cz - 0.22, cx + 0.22, y + 0.46, cz + 0.22, DARK); metal.post(cx, cz, 0.02, 0.02, y, y + 0.42, GALV, 4, false); } solids.push({ x0: x - 1.1, x1: x + 1.1, y0: 0, y1: G + 0.8, z0: z - 1.1, z1: z + 1.1 }); }

  /* ── the small house south of the deck: walls, a door and windows, its hip roof of brown-red shingles ── */
  { const T = A.hut, [x0, z0, x1, z1] = T.box, K = C(T.wall), RF = C(T.roof), e = 0.45, hw = (z1 - z0) / 2 + e, zc = (z0 + z1) / 2, h = G + T.h;
    ring([[x0, z0], [x1, z0], [x1, z1], [x0, z1]]).forEach(F => { F.face(walls, 0, F.L, 0, h, K); solids.push(F.solid(0, F.L, 0, h, -0.25, 0.02)); if (F.L > 12) { door(F, 2.2, G + 0.02, C('#6b5240')); for (let u = 5; u < F.L - 2; u += 3.2) pane(F, u - 0.7, u + 0.7, G + 1.0, G + 2.1); } else pane(F, F.L / 2 - 0.8, F.L / 2 + 0.8, G + 1.0, G + 2.1); });
    oq(walls, [x0 - e, h - 0.02, z0 - e], [x1 + e, h - 0.02, z0 - e], [x1 + e, h - 0.02, z1 + e], [x0 - e, h - 0.02, z1 + e], C(B.soffit), DOWN);
    const uvs = (L, H) => [0, 0, L, 0, L, H, 0, H], slope = Math.hypot(hw, T.rise);
    oq(shingles, [x0 - e, h, z1 + e], [x1 + e, h, z1 + e], [x1 + e - hw, h + T.rise, zc], [x0 - e + hw, h + T.rise, zc], RF, UP, uvs(x1 - x0 + 2 * e, slope)); oq(shingles, [x1 + e, h, z0 - e], [x0 - e, h, z0 - e], [x0 - e + hw, h + T.rise, zc], [x1 + e - hw, h + T.rise, zc], RF, UP, uvs(x1 - x0 + 2 * e, slope));
    oq(shingles, [x0 - e, h, z0 - e], [x0 - e, h, z1 + e], [x0 - e + hw, h + T.rise, zc], [x0 - e + hw, h + T.rise, zc], dk(T.roof, 0.92), UP, uvs(z1 - z0 + 2 * e, slope)); oq(shingles, [x1 + e, h, z1 + e], [x1 + e, h, z0 - e], [x1 + e - hw, h + T.rise, zc], [x1 + e - hw, h + T.rise, zc], dk(T.roof, 0.92), UP, uvs(z1 - z0 + 2 * e, slope));
    wood.box(x0 - e, h - 0.2, z0 - e, x1 + e, h + 0.02, z0 - e + 0.04, TRIM); wood.box(x0 - e, h - 0.2, z1 + e - 0.04, x1 + e, h + 0.02, z1 + e, TRIM); wood.box(x0 - e, h - 0.2, z0 - e, x0 - e + 0.04, h + 0.02, z1 + e, TRIM); wood.box(x1 + e - 0.04, h - 0.2, z0 - e, x1 + e, h + 0.02, z1 + e, TRIM);
  }

  /* ── where the cars stand: a flat roof on posts over each row of carports; open stalls along the east wing; cars nose in in most ── */
  const stallAt = {};
  [...A.carports.map(c => ({ ...c, roof: true })), ...A.open.map(o => ({ ...o, open: { west: 'east', east: 'west', north: 'south', south: 'north' }[o.nose], stalls: Math.round((o.box[3] - o.box[1]) / o.w), h: 0, roof: false }))].forEach((cp, ci) => {
    const [x0, z0, x1, z1] = cp.box, h = cp.h, ns = cp.open === 'west' || cp.open === 'east', L = ns ? z1 - z0 : x1 - x0, sw = L / cp.stalls;
    const out = { west: [-1, 0], east: [1, 0], north: [0, -1], south: [0, 1] }[cp.open], rot = Math.atan2(out[0], out[1]);   // (a car's nose points −z: turned so that it points away from the open side)
    if (cp.roof) { roofs.box(x0 - 0.15, h, z0 - 0.15, x1 + 0.15, h + 0.16, z1 + 0.15, dk('#d9d5cb', 1)); wood.box(x0 - 0.16, h - 0.22, z0 - 0.16, x1 + 0.16, h + 0.02, z1 + 0.16, cp.fascia ? C(cp.fascia) : TRIM, 'yY'); if (cp.cap) wood.box(x0 - 0.17, h + 0.02, z0 - 0.17, x1 + 0.17, h + 0.12, z1 + 0.17, C(cp.cap), 'y');
      if (cp.end) { const ex = cp.end.x; walls.box(ex - 0.2, 0, z0 - 0.15, ex, h + 0.02, z1 + 0.15, WALL, 'X'); walls.box(ex - 0.24, 0, z0 - 0.17, ex - 0.2, 0.5, z1 + 0.17, C(cp.end.base), ''); wood.box(ex - 0.26, h + 0.02, z0 - 0.19, ex + 0.02, h + 0.14, z1 + 0.19, C(cp.cap)); if (cp.end.plate) metal.box(ex - 0.23, 1.3, (z0 + z1) / 2 - 0.2, ex - 0.2, 1.6, (z0 + z1) / 2 + 0.2, C('#f1efe8')); solids.push({ x0: ex - 0.25, x1: ex, y0: 0, y1: h, z0: z0 - 0.15, z1: z1 + 0.15 }); } ground.quad([x0, -0.014, z1], [x1, -0.014, z1], [x1, -0.014, z0], [x0, -0.014, z0], dk('#ffffff', 1.08)); }
    for (let k = 0; k <= cp.stalls; k++) {
      const t = k * sw, front = ns ? [out[0] < 0 ? x0 + 0.12 : x1 - 0.12, z0 + t] : [x0 + t, out[1] < 0 ? z0 + 0.12 : z1 - 0.12], back = ns ? [out[0] < 0 ? x1 - 0.12 : x0 + 0.12, z0 + t] : [x0 + t, out[1] < 0 ? z1 - 0.12 : z0 + 0.12];
      if (cp.roof && (k % 2 === 0 || k === cp.stalls)) for (const [px, pz] of [front, back]) { metal.post(px, pz, 0.05, 0.05, 0, h, dk('#c9c5ba', 1), 6, false); solids.push({ x0: px - 0.06, x1: px + 0.06, y0: 0, y1: h, z0: pz - 0.06, z1: pz + 0.06 }); }
      const zz = z0 + t, gap = (cp.skip || []).some(([a, b]) => zz >= a && zz <= b) || (cp.skip || []).some(([a, b]) => zz - sw >= a - 0.01 && zz - sw <= b);
      if (k > 0 && k < cp.stalls && !gap) { const a = ns ? [x0 + 0.3, z0 + t] : [x0 + t, z0 + 0.3], b = ns ? [x1 - 0.3, z0 + t] : [x0 + t, z1 - 0.3]; conc.band([a, b], 0.1, -0.006, WHITE); }   // the stalls' lines
      if (k === cp.stalls) break;
      const c = ns ? [(x0 + x1) / 2 - out[0] * 0.25, z0 + t + sw / 2] : [x0 + t + sw / 2, (z0 + z1) / 2 - out[1] * 0.25]; stallAt[ci + ':' + k] = c;
      if ((cp.skip || []).some(([a, b]) => c[1] >= a && c[1] <= b)) continue;
      if ((A.arrive.stall[0] === ci && Math.abs(A.arrive.stall[1] - k) <= 1) || R() < 0.32) continue;     // (his stall is left for his car — the page stands it there — and the two beside it, so that he walks up to it from either side)
      cars.push([c[0], c[1], rot, (R() * CAR_COLOURS.length) | 0]); const hx = ns ? 2.45 : 0.95, hz = ns ? 0.95 : 2.45; solids.push({ x0: c[0] - hx, x1: c[0] + hx, y0: 0, y1: 1.45, z0: c[1] - hz, z1: c[1] + hz });
    }
  });
  /* the strip between the east wing and the stalls: a walk along the wall, a planted bed, a kerb */
  { const [x0, z0, x1, z1] = A.eastStrip.box, w = A.eastStrip.walk;
    conc.poly([[x0, z0], [x0 + w, z0], [x0 + w, z1], [x0, z1]], 0.12, dk('#ffffff', 0.95));
    lawn.poly([[x0 + w, z0], [x1 - 0.15, z0], [x1 - 0.15, z1], [x0 + w, z1]], 0.1, C('#6f5a44'));                       // (bark mulch under the shrubs)
    conc.box(x1 - 0.15, -0.02, z0, x1, 0.14, z1, dk('#ffffff', 0.98), 'y');
    conc.poly([[x0 + w, 8968.3], [x1, 8968.3], [x1, 8974.6], [x0 + w, 8974.6]], 0.122, dk('#ffffff', 0.95)); }            // (and a walk across it to the aisle, from the east steps)

  /* ── the drives and the lot ── */
  for (const p of A.paving.asphalt) ground.poly(p, -0.02, WHITE);
  /* gates and fences: iron bars (a rolling gate across each drive), a block wall behind the east carports */
  const fence = (a, b, h, kind) => {
    if (kind === 'block') { walls.slab(a[0], a[1], b[0], b[1], 0, h, 0.2, dk('#cfc6b4', 1)); }
    else { railRun(a, b, 0.06, h - 0.06, C('#1e2022')); const L = Math.hypot(b[0] - a[0], b[1] - a[1]); for (let t = 0; t <= L + 0.01; t += Math.max(2.4, L / Math.max(1, Math.round(L / 2.4)))) metal.post(a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L, 0.035, 0.035, 0, h + 0.05, C('#1e2022'), 6); }
    solids.push({ x0: Math.min(a[0], b[0]) - 0.1, x1: Math.max(a[0], b[0]) + 0.1, y0: 0, y1: h, z0: Math.min(a[1], b[1]) - 0.1, z1: Math.max(a[1], b[1]) + 0.1 });
  };
  for (const f of A.fences) fence(f.line[0], f.line[1], f.h, f.kind);
  for (const g of A.gates) { const [a, b0] = g.line, b = g.open ? [a[0] + Math.hypot(b0[0] - a[0], b0[1] - a[1]), a[1]] : b0; fence(a, b, 1.85, 'iron');   // (run 10: an open gate swung in against the drive's side, from its hinge at a)
    const [t0, t1] = g.leaf, p = t => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t], q0 = p(t0), q1 = p(t1); metal.bar([q0[0], 0.12, q0[1]], [q1[0], 0.12, q1[1]], 0.07, C('#1e2022')); metal.bar([q0[0], 1.0, q0[1]], [q1[0], 1.0, q1[1]], 0.05, C('#1e2022')); }

  /* ── what grows: the court's big trees and the garden's palms, shrubs, palms along Emerald ── */
  A.trees.forEach(([kind, x, z, h, r, tint], i) => { const y = amieFloor(x, z) + 0.02; plants.push(kind === 'palm' ? palmAt({ h, seed: 500 + i, at: [x, y, z] }) : treeAt(kind, { h, r, tint, seed: 500 + i, at: [x, y, z] })); });   // (run 4: a tree's own tint where amie.json gives one)
  A.shrubs.forEach(([x, z], i) => plants.push(shrubAt({ r: 0.55 + (i % 3) * 0.12, seed: 540 + i, at: [x, amieFloor(x, z) + 0.02, z] })));
  for (const [x, z, r] of A.fronts.boulders) metal.post(x, z, r, r * 0.55, amieFloor(x, z) + 0.2, amieFloor(x, z) + 0.2 + r * 0.8, C('#8f8a80'), 7, true);   // (boulders half sunk in the bank: their foot is under its surface)
  A.fronts.plants.forEach(([x, z, tint], i) => plants.push(shrubAt({ r: 0.35 + (i % 4) * 0.12, seed: 600 + i, tint, at: [x, 0.4, z] })));
  { const [x0, z0, x1, z1] = A.corner.box; lawn.poly([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], 0.14, C('#6f5a44')); plants.push(hedgeBox({ x0, y0: 0.14, z0, x1: x0 + 0.7, y1: 1.1, z1, seed: 620, tint: '#2c4126' })); for (let k = 0; k < 4; k++) plants.push(shrubAt({ r: 0.32, seed: 630 + k, at: [x0 + 1.6 + k * 1.5, 0.14, (z0 + z1) / 2 + (k % 2 ? 0.6 : -0.6)] })); }
  { const [x0, z0, x1, z1] = A.northHedge.box; plants.push(hedgeBox({ x0, y0: 0.0, z0, x1, y1: 1.0, z1, seed: 640, tint: '#2c4126' })   /* (run 4: dark green, the conductor 16:37) */); solids.push({ x0, x1, y0: 0, y1: 1, z0, z1 }); }
  { const [x0, z0, x1, z1] = A.northStrip.box; lawn.poly([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], 0.06, WHITE); }
  for (const [x, z] of A.lamps) { const y = amieFloor(x, z); metal.post(x, z, 0.05, 0.04, y, y + 3.2, C('#2c2f31'), 8); lamps.box(x - 0.14, y + 3.2, z - 0.14, x + 0.14, y + 3.5, z + 0.14, WHITE); metal.box(x - 0.18, y + 3.5, z - 0.18, x + 0.18, y + 3.56, z + 0.18, C('#2c2f31')); solids.push({ x0: x - 0.06, x1: x + 0.06, y0: 0, y1: y + 3, z0: z - 0.06, z1: z + 0.06 }); }

  /* ── the sign by the steps on Amie: a plain board on two posts, the name and the number ── */
  const signMesh = [];
  if (A.sign) { const [x, z] = A.sign.at, w = 0.75, s = A.sign.facing, ax = A.sign.along === 'x', y0 = amieFloor(x, z - (ax ? 0.3 * s : 0)), signA = Acc(1);
    // (a frame of the sign's own: u along the board, n out of its face)
    const P = (u, y, n) => (ax ? [x + u, y, z + n * s] : [x + n * s, y, z + u]), uL = ax ? s : -s;   // (seen from before it: its left end at u = −w·uL… its right at +w·uL. Round 9, sides: was ax ? −s : s — a face turned to +z is seen looking north, with east (+x) on the RIGHT, so its text's start belongs at −x; the letters ran from east to west, reading mirrored from the street)
    wood.box(...(ax ? [x - 0.05, y0, z - 0.05, x + 0.05, y0 + 1.3, z + 0.05] : [x - 0.05, y0, z - 0.05, x + 0.05, y0 + 1.3, z + 0.05]), TRIM);
    wood.box(...(ax ? [x - w - 0.03, y0 + 0.62, z - 0.065, x + w + 0.03, y0 + 1.22, z + 0.065] : [x - 0.065, y0 + 0.62, z - w - 0.03, x + 0.065, y0 + 1.22, z + w + 0.03]), TRIM);   // (round 9: the board 0.13 thick, clear in front of its post, so the post no longer stands across the letters)
    oq(signA, P(-w * uL, y0 + 0.66, 0.07), P(w * uL, y0 + 0.66, 0.07), P(w * uL, y0 + 1.18, 0.07), P(-w * uL, y0 + 1.18, 0.07), WHITE, ax ? [0, 0, s] : [s, 0, 0], [0, 0, 1, 0, 1, 1, 0, 1]);
    signMesh.push(signA.mesh(new THREE.MeshStandardMaterial({ map: signTex(A.sign.words, A.sign.number, A.sign.board, A.sign.letters), roughness: 0.7 }), 'amie fine sign', false)); solids.push({ x0: x - 0.08, x1: x + 0.08, y0: 0, y1: y0 + 1.3, z0: z - 0.08, z1: z + 0.08 });
  }

  /* ── what is built, in meshes ── */
  const out = [ground.mesh(asph, 'amie ground', false), conc.mesh(concM, 'amie ground concrete', false), lawn.mesh(lawnM, 'amie ground lawn', false), brick.mesh(brickM, 'amie ground deck', false), walls.mesh(stucco, 'amie walls'), roofs.mesh(roofM, 'amie walls roofs'),
    wood.mesh(woodM, 'amie walls wood'), boards.mesh(boardM, 'amie walls boards'), shingles.mesh(shingleM, 'amie walls shingles'),
    metal.mesh(plainM, 'amie fine metal'), glass.mesh(glassM, 'amie fine glass', false), lit.mesh(litM, 'amie fine lit', false), rail.mesh(railM, 'amie fine rails', false), water.mesh(waterM, 'amie fine water', false), lamps.mesh(lampM, 'amie fine lamps', false), ...signMesh];
  const pm = new THREE.Mesh(mergePlants(plants), plantMaterial()); pm.name = 'amie trees'; pm.castShadow = true; pm.receiveShadow = false; pm.matrixAutoUpdate = false; out.push(pm);
  if (cars.length) {
    const cm = new THREE.InstancedMesh(carGeo(true), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.25 }), cars.length), d = new THREE.Object3D();
    cars.forEach(([x, z, a, c], i) => { d.position.set(x, -0.012, z); d.rotation.set(0, a, 0); d.updateMatrix(); cm.setMatrixAt(i, d.matrix); cm.setColorAt(i, C(CAR_COLOURS[c])); });
    cm.name = 'amie fine cars'; cm.castShadow = true; cm.receiveShadow = true; cm.computeBoundingSphere(); out.push(cm);
  }
  for (const m of out) scene.add(m);
  return {
    setHour(id) { const night = id === 'toi'; lampM.emissiveIntensity = night ? 1.6 : 0; litM.emissiveIntensity = night ? 0.9 : 0; waterM.emissiveIntensity = night ? 0.55 : 0.06; },
    animate(dt, clock) { waterT.offset.set(Math.sin(clock * 0.21) * 0.06 + clock * 0.012, Math.cos(clock * 0.17) * 0.05); },
    /** for the checks: the plan, the stalls' middles (row:stall → [x, z]), the cars the site stands, its solids, the pool's outline as drawn */
    plan: A, stalls: stallAt, cars: cars.map(([x, z]) => [x, z]), solids, pool, floor: amieFloor,
  };
}
