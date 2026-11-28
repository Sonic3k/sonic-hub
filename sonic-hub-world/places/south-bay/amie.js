/* 20710 Amie Ave, Torrance — "Emerald Victoria", the apartment house at the corner of Amie Ave and Emerald St where he
   stayed for a time in 2019 — as a site of the South Bay world, built by hand from amie.json (where each number comes
   from, and what is guessed). The tiles leave the map's blocks for it out (data/world.py: SITE_WAYS).

     · the house: three floors round a court, its walls along the map's two outlines (the outer one facing the streets
       and the cars, the inner one facing the court), windows and balconies on the streets, doors, windows and
       galleries with their rails and posts on the court, a flat roof behind a parapet;
     · the three ways in through it (from Amie Ave, from Emerald St, from the cars): open passages with an iron gate;
     · the court: its deck, the swimming pool with its coping and its chairs, the small building, palms, lamps;
     · where the cars stand: the carports along the north drive and down the east side, cars in most stalls, the two
       drives with their gates, the wall behind the east carports;
     · on the streets: lawn, hedge and shrubs before the house, palms, the walks to the ways in, a low sign.

   Streets, kerbs, public walks and the cars at the kerbs are the world's own (the tiles). What a walker cannot pass
   goes into shared.solids; where he may go is the plan's walk.area (the engine walks him: engine/world). */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { X, concTex, stuccoTex } from '../esa-el-segundo-2015/mat.js';
import { carGeo, CAR_COLOURS } from '../../engine/world/tiles.js';
import { plantMaterial, treeAt, palmAt, shrubAt, hedgeBox, mergePlants } from '../../engine/plants.js';
import { Acc } from '../../engine/world/sitekit.js';
import A from './amie.json';

const C = c => new THREE.Color(c), dk = (c, f) => C(c).multiplyScalar(f);
const WHITE = C('#ffffff'), FRAME = C('#efeee9'), IRON = C('#1e2022'), GALV = C('#9ea3a6'), UP = [0, 1, 0], DOWN = [0, -1, 0];
const cross = (a, b, d) => { const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = d[0] - a[0], vy = d[1] - a[1], vz = d[2] - a[2]; return [uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx]; };
/** a quad that faces the way `w` points, in whatever order its corners come */
const oq = (acc, a, b, c, d, k, w, uvs) => { const n = cross(a, b, d); if (n[0] * w[0] + n[1] * w[1] + n[2] * w[2] >= 0) acc.quad(a, b, c, d, k, uvs); else acc.quad(a, d, c, b, k, uvs && [uvs[0], uvs[1], uvs[6], uvs[7], uvs[4], uvs[5], uvs[2], uvs[3]]); };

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
  for (let i = 0; i < n; i++) { const [ax, az] = pts[i], [bx, bz] = pts[(i + 1) % n]; a2 += ax * bz - bx * az; }   // (> 0: it runs clockwise seen from above, its inside to the right of travel)
  const s = (a2 > 0 ? 1 : -1) * (court ? -1 : 1);
  return pts.map((a, i) => frame(a, pts[(i + 1) % n], s));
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
/** water in a pool: its blue-green, the light's net on its floor · 2 m */
const waterTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(5); g.fillStyle = '#58b9cf'; g.fillRect(0, 0, w, h);
  g.strokeStyle = 'rgba(214,246,250,0.55)'; g.lineWidth = 2.2;
  for (let k = 0; k < 46; k++) { const x = R() * w, y = R() * h; g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + 18 + R() * 20, y - 12 + R() * 24, x + 30 + R() * 22, y + 14 - R() * 28, x + 58 + R() * 16, y + R() * 12 - 6); g.stroke(); }
  g.fillStyle = 'rgba(20,90,120,0.16)'; for (let k = 0; k < 60; k++) g.fillRect(R() * w, R() * h, 14 + R() * 24, 3 + R() * 5);
});
/** the sign's board: its words, plainly */
const signTex = words => canvasTex(512, 128, (g, w, h) => {
  g.fillStyle = '#efe9da'; g.fillRect(0, 0, w, h); g.strokeStyle = '#6f5646'; g.lineWidth = 6; g.strokeRect(7, 7, w - 14, h - 14);
  g.fillStyle = '#3d3229'; g.font = '600 46px Georgia, "Times New Roman", serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(words, w / 2, h / 2 + 2, w - 44);
}, { repeat: false });

export function buildAmie({ scene, shared }) {
  const B = A.building, R = rng(17), solids = (shared && shared.solids) || [];
  const stucco = new THREE.MeshStandardMaterial({ map: stuccoTex('#f2efe8', 6), vertexColors: true, roughness: 0.95 });
  const concM = new THREE.MeshStandardMaterial({ map: concTex('#d6d1c6', 4, false), vertexColors: true, roughness: 0.92, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const asph = X.asphalt('#3f3f3f', 9).clone(); asph.polygonOffset = true; asph.polygonOffsetFactor = -1; asph.polygonOffsetUnits = -1;
  const lawnM = X.lawn().clone(); lawnM.polygonOffset = true; lawnM.polygonOffsetFactor = -1; lawnM.polygonOffsetUnits = -1;
  const roofM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.96 });
  const plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.2 });
  const glassM = new THREE.MeshStandardMaterial({ map: glassTex(false), roughness: 0.12, metalness: 0.35 });
  const litM = new THREE.MeshStandardMaterial({ map: glassTex(true), roughness: 0.2, metalness: 0.1, emissive: '#ffcf8a', emissiveMap: glassTex(true), emissiveIntensity: 0 });
  const railT = railTex(); const railM = new THREE.MeshStandardMaterial({ map: railT, vertexColors: true, alphaTest: 0.5, side: THREE.DoubleSide, roughness: 0.5, metalness: 0.5 });
  const waterT = waterTex(); const waterM = new THREE.MeshStandardMaterial({ map: waterT, roughness: 0.08, metalness: 0.15, emissive: '#2aa2c4', emissiveMap: waterT, emissiveIntensity: 0.06 });
  const lampM = new THREE.MeshStandardMaterial({ color: '#f3ead2', emissive: '#ffe3a6', emissiveIntensity: 0, roughness: 0.4 });

  const ground = Acc(3), conc = Acc(2), lawn = Acc(3), walls = Acc(3.2), roofs = Acc(4), metal = Acc(1), glass = Acc(1), lit = Acc(1), rail = Acc(1), water = Acc(2), lamps = Acc(1);
  const plants = [], cars = [];
  const H = B.floors * B.fl, TOP = H + B.parapet, WALL = C(B.wall), TRIM = C(B.trim), DOOR = C(B.door), RAIL = C(B.rail);

  /* ── a window: a white frame proud of the wall, the glass in it; some are lit at night ── */
  const pane = (F, u0, u1, y0, y1) => { F.box(metal, u0 - 0.05, u1 + 0.05, y0 - 0.05, y1 + 0.05, 0, 0.05, FRAME, 'i'); F.face(R() < 0.36 ? lit : glass, u0, u1, y0, y1, WHITE, 0.055, [0, 0, 1, 0, 1, 1, 0, 1]); };
  const door = (F, uc, y, k = DOOR, w = 0.9, h = 2.03) => { F.box(metal, uc - w / 2 - 0.05, uc + w / 2 + 0.05, y, y + h + 0.05, 0, 0.04, FRAME, 'iu'); F.box(metal, uc - w / 2, uc + w / 2, y + 0.01, y + h, 0.03, 0.06, k, 'iu'); };
  /** a run of rail: bars in a picture, a hand rail on top */
  const railRun = (p, q, y, h, k = RAIL) => {
    const L = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1;
    rail.quad([p[0], y, p[1]], [q[0], y, q[1]], [q[0], y + h, q[1]], [p[0], y + h, p[1]], k, [0, 0, L, 0, L, 1, 0, 1]);
    metal.bar([p[0], y + h, p[1]], [q[0], y + h, q[1]], 0.05, k);
  };

  /* ── the ways in: open passages through the house at ground level ── */
  const holesOf = F => {
    const out = [];
    for (const p of B.passages) {
      const [x0, z0, x1, z1] = p.box, ns = Math.abs(F.ux) < 0.02, ew = Math.abs(F.uz) < 0.02;
      if (ns && p.along === 'x' && (Math.abs(F.a[0] - x0) < 0.3 || Math.abs(F.a[0] - x1) < 0.3)) { const za = Math.max(z0, Math.min(F.a[1], F.b[1])), zb = Math.min(z1, Math.max(F.a[1], F.b[1])); if (zb - za > 0.4) { const ua = Math.abs(za - F.a[1]), ub = Math.abs(zb - F.a[1]); out.push([Math.min(ua, ub), Math.max(ua, ub), p.h]); } }
      if (ew && p.along === 'z' && (Math.abs(F.a[1] - z0) < 0.3 || Math.abs(F.a[1] - z1) < 0.3)) { const xa = Math.max(x0, Math.min(F.a[0], F.b[0])), xb = Math.min(x1, Math.max(F.a[0], F.b[0])); if (xb - xa > 0.4) { const ua = Math.abs(xa - F.a[0]), ub = Math.abs(xb - F.a[0]); out.push([Math.min(ua, ub), Math.max(ua, ub), p.h]); } }
    }
    return out.sort((a, b) => a[0] - b[0]);
  };
  /** a wall from the ground to the parapet's top, open where a passage goes through it; → its openings */
  const wall = F => {
    const hs = holesOf(F); let u = 0;
    for (const [a, b, h] of hs) { if (a > u + 0.01) { F.face(walls, u, a, 0, TOP, WALL); solids.push(F.solid(u, a, 0, TOP, -0.25, 0.02)); } F.face(walls, a, b, h, TOP, WALL); u = b; }
    if (u < F.L - 0.01) { F.face(walls, u, F.L, 0, TOP, WALL); solids.push(F.solid(u, F.L, 0, TOP, -0.25, 0.02)); }
    F.box(metal, 0, F.L, TOP - 0.14, TOP, 0, 0.05, TRIM, 'iu');                       // the parapet's cap
    return hs;
  };
  const clearOf = (hs, u, half) => hs.every(([a, b]) => u + half < a - 0.2 || u - half > b + 0.2);

  /* ── the house's outer walls: on the streets and on the cars' side ── */
  const outer = ring(B.outer), court = ring(B.court, true), st = B.street;
  outer.forEach((F, i) => {
    const hs = wall(F); if (F.L < 3.2) return;
    const bays = Math.max(1, Math.round(F.L / st.bay)), step = F.L / bays, [ww, wh, sill] = st.window, [gw, gh] = st['glass door'], [bw, bd, bh] = st.balcony;
    for (let k = 0; k < bays; k++) for (let f = 0; f < B.floors; f++) {
      const u = (k + 0.5) * step, y = f * B.fl, kind = st.pattern[(k + i) % st.pattern.length];
      if (f === 0 && !clearOf(hs, u, ww / 2)) continue;
      if (kind === 'b' && f > 0 && step > bw + 0.3) {                                  // a balcony: its slab, its rail on three sides, the glass door behind
        pane(F, u - gw / 2, u + gw / 2, y + 0.06, y + gh);
        F.box(walls, u - bw / 2, u + bw / 2, y - 0.14, y, 0, bd, dk(B.wall, 0.9), 'i');
        const a = F.P(u - bw / 2, 0, bd), b = F.P(u + bw / 2, 0, bd), a0 = F.P(u - bw / 2, 0, 0), b0 = F.P(u + bw / 2, 0, 0);
        railRun([a[0], a[2]], [b[0], b[2]], y, bh); railRun([a0[0], a0[2]], [a[0], a[2]], y, bh); railRun([b[0], b[2]], [b0[0], b0[2]], y, bh);
      } else pane(F, u - ww / 2, u + ww / 2, y + sill, y + sill + wh);
    }
  });
  /* ── its walls on the court: a door and a window to each flat on every floor, a gallery along the upper floors ── */
  const oc = B.onCourt;
  court.forEach((F, i) => {
    const hs = wall(F); if (F.L < 2.4) return;
    const long = F.L >= oc.least, bays = Math.max(1, Math.round(F.L / oc.bay)), step = F.L / bays;
    for (let f = 0; f < B.floors; f++) {
      const y = f * B.fl;
      for (let k = 0; k < bays; k++) { const u = (k + 0.5) * step; if (f === 0 && !clearOf(hs, u, 1.9)) continue; if (long && step > 3.4) { door(F, u - 1.2, y); pane(F, u - 0.2, u + 1.4, y + 0.95, y + 2.1); } else pane(F, u - Math.min(0.7, F.L / 2 - 0.4), u + Math.min(0.7, F.L / 2 - 0.4), y + 0.95, y + 2.1); }
      if (!long || f === 0) continue;
      F.box(conc, 0, F.L, y - 0.15, y, 0, oc.gallery, dk('#ffffff', 0.86), 'i');     // the gallery's slab, its rail along the edge
      const a = F.P(0, 0, oc.gallery - 0.04), b = F.P(F.L, 0, oc.gallery - 0.04); railRun([a[0], a[2]], [b[0], b[2]], y, oc.rail);
    }
    if (!long) return;
    F.box(walls, 0, F.L, H - 0.16, H, 0, oc.gallery + 0.25, dk(B.wall, 0.86), 'i');   // the roof's edge over the top gallery
    for (let u = oc.post / 2; u < F.L; u += oc.post) { const p = F.P(u, 0, oc.gallery - 0.07); metal.post(p[0], p[2], 0.05, 0.05, 0.02, H - 0.16, dk(B.rail, 1.4), 6, false); solids.push({ x0: p[0] - 0.06, x1: p[0] + 0.06, y0: 0, y1: H, z0: p[2] - 0.06, z1: p[2] + 0.06 }); }
  });
  /* the passages themselves: floor, two sides, a ceiling, an iron gate standing open at the outer end */
  for (const p of B.passages) {
    const [x0, z0, x1, z1] = p.box, K = dk(B.wall, 0.82);
    conc.quad([x0, 0.04, z1], [x1, 0.04, z1], [x1, 0.04, z0], [x0, 0.04, z0], dk('#ffffff', 0.9));
    oq(walls, [x0, p.h, z0], [x1, p.h, z0], [x1, p.h, z1], [x0, p.h, z1], dk(B.wall, 0.7), DOWN);
    if (p.along === 'x') { oq(walls, [x0, 0, z0], [x1, 0, z0], [x1, p.h, z0], [x0, p.h, z0], K, [0, 0, 1]); oq(walls, [x0, 0, z1], [x1, 0, z1], [x1, p.h, z1], [x0, p.h, z1], K, [0, 0, -1]); solids.push({ x0, x1, y0: 0, y1: p.h, z0: z0 - 0.2, z1: z0 }, { x0, x1, y0: 0, y1: p.h, z0: z1, z1: z1 + 0.2 }); }
    else { oq(walls, [x0, 0, z0], [x0, 0, z1], [x0, p.h, z1], [x0, p.h, z0], K, [1, 0, 0]); oq(walls, [x1, 0, z0], [x1, 0, z1], [x1, p.h, z1], [x1, p.h, z0], K, [-1, 0, 0]); solids.push({ x0: x0 - 0.2, x1: x0, y0: 0, y1: p.h, z0, z1 }, { x0: x1, x1: x1 + 0.2, y0: 0, y1: p.h, z0, z1 }); }
    if (p.gate) { const [gx, gz, hx, hz] = p.gate; railRun([gx, gz], [hx, hz], 0.06, 1.9, IRON); }   // (its leaf swung back against a wall)
  }
  /* the flat roof behind the parapet: the ring between the two outlines */
  { const o = B.outer, c = B.court, all = [...o, ...c], v = o.map(([x, z]) => new THREE.Vector2(x, z)), hv = c.map(([x, z]) => new THREE.Vector2(x, z)), RK = C(B.roof);
    for (const [a, b, d] of THREE.ShapeUtils.triangulateShape(v, [hv])) { const p = i => [all[i][0], H + 0.1, all[i][1]]; oq(roofs, p(a), p(b), p(d), p(d), RK, UP); }
  }

  /* ── the court: its deck, the pool, the small building, chairs ── */
  { const P = A.pool, [x0, z0, x1, z1] = P.box, cw = P.coping;
    { const c = B.court, hole = [[x0, z0], [x1, z0], [x1, z1], [x0, z1]], all = [...c, ...hole], DK = dk('#f3e9d8', 1);   // the deck: the court's whole floor but for the water
      for (const [a, b, d] of THREE.ShapeUtils.triangulateShape(c.map(([x, z]) => new THREE.Vector2(x, z)), [hole.map(([x, z]) => new THREE.Vector2(x, z))])) { const p = i => [all[i][0], 0.03, all[i][1]]; oq(conc, p(a), p(b), p(d), p(d), DK, UP); } }
    water.quad([x0, -0.1, z1], [x1, -0.1, z1], [x1, -0.1, z0], [x0, -0.1, z0], WHITE);
    for (const [a, b, c, d] of [[x0 - cw, z0 - cw, x1 + cw, z0], [x0 - cw, z1, x1 + cw, z1 + cw], [x0 - cw, z0, x0, z1], [x1, z0, x1 + cw, z1]]) conc.box(a, 0.0, b, c, 0.08, d, WHITE, 'y');
    for (const [a, b, c, d, w] of [[x0, z0, x1, z0, [0, 0, 1]], [x0, z1, x1, z1, [0, 0, -1]], [x0, z0, x0, z1, [1, 0, 0]], [x1, z0, x1, z1, [-1, 0, 0]]]) oq(metal, [a, -0.12, b], [c, -0.12, d], [c, 0.04, d], [a, 0.04, b], C('#bfe3ea'), w);   // the tile band under the coping
    solids.push({ x0, x1, y0: 0, y1: 0.6, z0, z1 });
    for (const [x, z] of P.chairs) { metal.box(x - 0.32, 0.26, z - 0.95, x + 0.32, 0.32, z + 0.45, WHITE); oq(metal, [x - 0.32, 0.32, z + 0.45], [x + 0.32, 0.32, z + 0.45], [x + 0.32, 0.78, z + 0.9], [x - 0.32, 0.78, z + 0.9], WHITE, [0, 0.7, -0.7]); oq(metal, [x - 0.32, 0.32, z + 0.45], [x + 0.32, 0.32, z + 0.45], [x + 0.32, 0.78, z + 0.9], [x - 0.32, 0.78, z + 0.9], dk('#ffffff', 0.85), [0, -0.7, 0.7]); for (const [dx, dz] of [[-0.28, -0.9], [0.28, -0.9], [-0.28, 0.4], [0.28, 0.4]]) metal.post(x + dx, z + dz, 0.02, 0.02, 0.03, 0.26, GALV, 5, false); solids.push({ x0: x - 0.32, x1: x + 0.32, y0: 0, y1: 0.8, z0: z - 0.95, z1: z + 0.9 }); }
    if (P.table) { const [x, z] = P.table; metal.post(x, z, 0.03, 0.03, 0.03, 0.72, GALV, 6, false); metal.post(x, z, 0.55, 0.55, 0.72, 0.75, WHITE, 14); metal.post(x, z, 0.02, 0.02, 0.75, 2.3, GALV, 6, false); metal.post(x, z, 1.25, 0.05, 2.0, 2.45, C('#2f6f7a'), 10); solids.push({ x0: x - 0.5, x1: x + 0.5, y0: 0, y1: 0.75, z0: z - 0.5, z1: z + 0.5 }); }
  }
  { const T = A.hut, [x0, z0, x1, z1] = T.box, K = C(T.wall), RF = C(T.roof), e = 0.5, hw = (z1 - z0) / 2 + e, zc = (z0 + z1) / 2;
    const hf = ring([[x0, z0], [x1, z0], [x1, z1], [x0, z1]]);
    hf.forEach((F, i) => { F.face(walls, 0, F.L, 0, T.h, K); solids.push(F.solid(0, F.L, 0, T.h, -0.25, 0.02)); if (F.L > 12) { door(F, 2.2, 0.03); door(F, F.L - 2.2, 0.03); for (let u = 5; u < F.L - 4; u += 3.2) pane(F, u - 0.7, u + 0.7, 1.0, 2.1); } else pane(F, F.L / 2 - 0.8, F.L / 2 + 0.8, 1.0, 2.1); });
    oq(walls, [x0 - e, T.h - 0.02, z0 - e], [x1 + e, T.h - 0.02, z0 - e], [x1 + e, T.h - 0.02, z1 + e], [x0 - e, T.h - 0.02, z1 + e], dk(T.wall, 0.8), DOWN);
    oq(roofs, [x0 - e, T.h, z1 + e], [x1 + e, T.h, z1 + e], [x1 + e - hw, T.h + T.rise, zc], [x0 - e + hw, T.h + T.rise, zc], RF, UP); oq(roofs, [x1 + e, T.h, z0 - e], [x0 - e, T.h, z0 - e], [x0 - e + hw, T.h + T.rise, zc], [x1 + e - hw, T.h + T.rise, zc], RF, UP);
    oq(roofs, [x0 - e, T.h, z0 - e], [x0 - e, T.h, z1 + e], [x0 - e + hw, T.h + T.rise, zc], [x0 - e + hw, T.h + T.rise, zc], dk(T.roof, 0.9), UP); oq(roofs, [x1 + e, T.h, z1 + e], [x1 + e, T.h, z0 - e], [x1 + e - hw, T.h + T.rise, zc], [x1 + e - hw, T.h + T.rise, zc], dk(T.roof, 0.9), UP);
  }

  /* ── where the cars stand: a flat roof on posts over each row of stalls, cars nose in under most of it ── */
  const stallAt = {};
  A.carports.forEach((cp, ci) => {
    const [x0, z0, x1, z1] = cp.box, h = cp.h, ns = cp.open === 'west' || cp.open === 'east', L = ns ? z1 - z0 : x1 - x0, d = ns ? x1 - x0 : z1 - z0, sw = L / cp.stalls;
    const out = { west: [-1, 0], east: [1, 0], north: [0, -1], south: [0, 1] }[cp.open], rot = Math.atan2(out[0], out[1]);   // (a car's nose points −z: turned so that it points away from the open side)
    roofs.box(x0 - 0.15, h, z0 - 0.15, x1 + 0.15, h + 0.16, z1 + 0.15, dk('#d9d5cb', 1)); metal.box(x0 - 0.16, h - 0.14, z0 - 0.16, x1 + 0.16, h, z1 + 0.16, TRIM, 'yY');
    ground.quad([x0, -0.014, z1], [x1, -0.014, z1], [x1, -0.014, z0], [x0, -0.014, z0], dk('#ffffff', 1.08));
    for (let k = 0; k <= cp.stalls; k++) {
      const t = k * sw, front = ns ? [out[0] < 0 ? x0 + 0.12 : x1 - 0.12, z0 + t] : [x0 + t, out[1] < 0 ? z0 + 0.12 : z1 - 0.12], back = ns ? [out[0] < 0 ? x1 - 0.12 : x0 + 0.12, z0 + t] : [x0 + t, out[1] < 0 ? z1 - 0.12 : z0 + 0.12];
      if (k % 2 === 0 || k === cp.stalls) for (const [px, pz] of [front, back]) { metal.post(px, pz, 0.05, 0.05, 0, h, dk('#c9c5ba', 1), 6, false); solids.push({ x0: px - 0.06, x1: px + 0.06, y0: 0, y1: h, z0: pz - 0.06, z1: pz + 0.06 }); }
      if (k > 0 && k < cp.stalls) { const a = ns ? [x0 + 0.3, z0 + t] : [x0 + t, z0 + 0.3], b = ns ? [x1 - 0.3, z0 + t] : [x0 + t, z1 - 0.3]; conc.band([a, b], 0.1, -0.006, WHITE); }   // the stalls' lines
      if (k === cp.stalls) break;
      const c = ns ? [(x0 + x1) / 2 - out[0] * 0.25, z0 + t + sw / 2] : [x0 + t + sw / 2, (z0 + z1) / 2 - out[1] * 0.25]; stallAt[ci + ':' + k] = c;
      if ((A.arrive.stall[0] === ci && A.arrive.stall[1] === k) || R() < 0.32) continue;                // (his stall is left for his car: the page stands it there)
      cars.push([c[0], c[1], rot, (R() * CAR_COLOURS.length) | 0]); const hx = ns ? 2.45 : 0.95, hz = ns ? 0.95 : 2.45; solids.push({ x0: c[0] - hx, x1: c[0] + hx, y0: 0, y1: 1.45, z0: c[1] - hz, z1: c[1] + hz });
    }
  });

  /* ── the drives and the lot, the walks to the ways in, the lawns along the two streets ── */
  for (const p of A.paving.asphalt) ground.poly(p, -0.02, WHITE);
  for (const p of A.paving.walks) conc.poly(p, 0.05, WHITE);
  for (const p of A.paving.lawn) lawn.poly(p, 0.06, WHITE);
  /* gates and fences: iron bars (a rolling gate across each drive, shut), a block wall behind the east carports */
  const fence = (a, b, h, kind) => {
    if (kind === 'block') { walls.slab(a[0], a[1], b[0], b[1], 0, h, 0.2, dk('#cfc6b4', 1)); }
    else { railRun(a, b, 0.06, h - 0.06, IRON); const L = Math.hypot(b[0] - a[0], b[1] - a[1]); for (let t = 0; t <= L + 0.01; t += Math.max(2.4, L / Math.max(1, Math.round(L / 2.4)))) metal.post(a[0] + (b[0] - a[0]) * t / L, a[1] + (b[1] - a[1]) * t / L, 0.035, 0.035, 0, h + 0.05, IRON, 6); }
    solids.push({ x0: Math.min(a[0], b[0]) - 0.1, x1: Math.max(a[0], b[0]) + 0.1, y0: 0, y1: h, z0: Math.min(a[1], b[1]) - 0.1, z1: Math.max(a[1], b[1]) + 0.1 });
  };
  for (const f of A.fences) fence(f.line[0], f.line[1], f.h, f.kind);
  for (const g of A.gates) { const [a, b] = g.line; fence(a, b, 1.85, 'iron'); const [t0, t1] = g.leaf, p = t => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t], q0 = p(t0), q1 = p(t1); metal.bar([q0[0], 0.12, q0[1]], [q1[0], 0.12, q1[1]], 0.07, IRON); metal.bar([q0[0], 1.0, q0[1]], [q1[0], 1.0, q1[1]], 0.05, IRON); }

  /* ── what grows: palms and shrubs on the streets and in the court, the hedge along Emerald ── */
  A.trees.forEach(([kind, x, z, h, r], i) => plants.push(kind === 'palm' ? palmAt({ h, seed: 500 + i, at: [x, 0.05, z] }) : treeAt(kind, { h, r, seed: 500 + i, at: [x, 0.05, z] })));
  A.shrubs.forEach(([x, z], i) => plants.push(shrubAt({ r: 0.55 + (i % 3) * 0.12, seed: 540 + i, at: [x, 0.05, z] })));
  A.hedges.forEach(([x0, z0, x1, z1], i) => plants.push(hedgeBox({ x0, y0: 0.05, z0, x1, y1: 0.95, z1, seed: 570 + i })));
  for (const [x, z] of A.lamps) { metal.post(x, z, 0.05, 0.04, 0.02, 3.2, dk('#2c2f31', 1), 8); lamps.box(x - 0.14, 3.2, z - 0.14, x + 0.14, 3.5, z + 0.14, WHITE); metal.box(x - 0.18, 3.5, z - 0.18, x + 0.18, 3.56, z + 0.18, dk('#2c2f31', 1)); solids.push({ x0: x - 0.06, x1: x + 0.06, y0: 0, y1: 3, z0: z - 0.06, z1: z + 0.06 }); }

  /* ── the sign by the way in from Emerald: a low wall, its board with the house's name in plain letters ── */
  const signMesh = [];
  if (A.sign) { const [x, z] = A.sign.at, w = 1.5, signA = Acc(1);
    walls.box(x - w, 0.05, z - 0.18, x + w, 1.0, z + 0.18, dk(B.wall, 0.95), 'y'); metal.box(x - w - 0.05, 1.0, z - 0.22, x + w + 0.05, 1.06, z + 0.22, TRIM);
    signA.quad([x - w + 0.15, 0.3, z + 0.185], [x + w - 0.15, 0.3, z + 0.185], [x + w - 0.15, 0.9, z + 0.185], [x - w + 0.15, 0.9, z + 0.185], WHITE, [0, 0, 1, 0, 1, 1, 0, 1]);
    signMesh.push(signA.mesh(new THREE.MeshStandardMaterial({ map: signTex(A.sign.words), roughness: 0.7 }), 'amie fine sign', false)); solids.push({ x0: x - w, x1: x + w, y0: 0, y1: 1, z0: z - 0.2, z1: z + 0.2 });
  }

  /* ── what is built, in meshes ── */
  const out = [ground.mesh(asph, 'amie ground', false), conc.mesh(concM, 'amie ground concrete', false), lawn.mesh(lawnM, 'amie ground lawn', false), walls.mesh(stucco, 'amie walls'), roofs.mesh(roofM, 'amie walls roofs'),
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
    /** for the checks: the plan, the stalls' middles (carport:stall → [x, z]), how many cars stand in them */
    plan: A, stalls: stallAt, cars: cars.map(([x, z]) => [x, z]), solids,
  };
}
