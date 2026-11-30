/* The centre of shops on Inglewood Ave south of Marine Ave, Redondo Beach, as a site of the South Bay world: where he
   bought groceries (Vons) and ate phở (Phở Huế Ơi, in the row at 4051), built by hand from hueoi.json — which says where
   each number comes from and what is guessed.

     · the lot: one paved ground from Marine Ave to the freeway's edge, its rows of stalls painted, cars in most of them
       (not in the one his car is shown in), trees in beds at the rows' ends, lamp posts, planted strips along the streets;
     · the buildings: each a block of stucco with a parapet, a covered walk before its shops (piers, a soffit, a band for
       the shops' names, a slope of clay tiles over it), glass fronts and doors behind; the filling station's canopy;
     · the shops' names in plain words on plain boards (no logo, no trade dress), lit at night with the windows and lamps;
     · Phở Huế Ơi's front, its door (a bright dot: the room behind it is a place of its own, places/pho-hue-oi) and the
       umbrellas before it.

   Streets, walks, kerbs, signals and street trees are the world's own (the tiles). The map's blocks for these buildings
   are left out of the tiles, and the tiles park no cars along these aisles (data/world.py: SITE_WAYS, SITE_AISLES).
   On foot (engine: a site's walk): hueoi.json's walk.area; what is solid goes into shared.solids. */
import * as THREE from 'three';
import { canvasTex, rng, roofTex, stoneTex } from '../../engine/tex.js';
import { X, concTex, stuccoTex } from '../esa-el-segundo-2015/mat.js';
import { carGeo, CAR_COLOURS } from '../../engine/world/tiles.js';
import { plantMaterial, treeAt, shrubAt, hedgeBox, mergePlants } from '../../engine/plants.js';
import { Acc } from '../../engine/world/sitekit.js';
import P from './hueoi.json';

const C = c => new THREE.Color(c), dk = (c, f) => C(c).multiplyScalar(f);
const WHITE = C('#ffffff'), FRAME = C('#2b2e31'), GALV = C('#9ea3a6'), POLE = C('#6f7477'), KERB = C('#d9d5cb'), LINE = C('#e9e9e4'), YELLOW = C('#e0b62a'), RED = C('#b5281f'), BLUE = C('#2456a6'),
  STONE = C('#b9b2a6'), GRAVELROOF = C('#a9a69c'), TABLE = C('#4a3a2e'), CHAIR = C('#1f2022');
const LOT_Y = -0.02, WALK_Y = 0.15;

/** a front seen from outside: s runs along it from its left end to its right, d out from the building's line, y up */
function frame(side, a, b, line) {
  const t = { s: [1, 0], n: [-1, 0], e: [0, -1], w: [0, 1] }[side], n = { s: [0, 1], n: [0, -1], e: [1, 0], w: [-1, 0] }[side];
  const O = side === 's' ? [a, line] : side === 'n' ? [b, line] : side === 'e' ? [line, b] : [line, a], L = b - a;
  const F = {
    L, t, n, side,
    P: (s, d, y) => [O[0] + t[0] * s + n[0] * d, y, O[1] + t[1] * s + n[1] * d],
    /** along the front, from a world coordinate on it (x of a south or north front, z of an east or west one) */
    s: v => (side === 's' || side === 'w' ? v - a : b - v),
    /** a wall facing out, s0…s1 at d, y0…y1 */
    wall(A, s0, s1, d, y0, y1, k, uv) { A.quad(F.P(s0, d, y0), F.P(s1, d, y0), F.P(s1, d, y1), F.P(s0, d, y1), k, uv); },
    /** a wall facing in (the back of a beam, a pier's inner side) */
    back(A, s0, s1, d, y0, y1, k) { A.quad(F.P(s1, d, y0), F.P(s0, d, y0), F.P(s0, d, y1), F.P(s1, d, y1), k); },
    /** a face across the front, at s, from d0 to d1 (d1 further out), facing towards larger s (dir +1) or smaller (−1) */
    end(A, s, d0, d1, y0, y1, k, dir) { if (dir > 0) A.quad(F.P(s, d1, y0), F.P(s, d0, y0), F.P(s, d0, y1), F.P(s, d1, y1), k); else A.quad(F.P(s, d0, y0), F.P(s, d1, y0), F.P(s, d1, y1), F.P(s, d0, y1), k); },
    up(A, s0, s1, d0, d1, y, k) { A.quad(F.P(s0, d1, y), F.P(s1, d1, y), F.P(s1, d0, y), F.P(s0, d0, y), k); },
    down(A, s0, s1, d0, d1, y, k) { A.quad(F.P(s0, d0, y), F.P(s1, d0, y), F.P(s1, d1, y), F.P(s0, d1, y), k); },
    /** a slope facing out and up: from (d0, y0) at its foot to (d1, y1) at its head (d1 < d0) */
    slope(A, s0, s1, d0, y0, d1, y1, k) { const u = Math.hypot(d0 - d1, y1 - y0) / 1.2; A.quad(F.P(s0, d0, y0), F.P(s1, d0, y0), F.P(s1, d1, y1), F.P(s0, d1, y1), k, [0, 0, (s1 - s0) / 1.2, 0, (s1 - s0) / 1.2, u, 0, u]); },
    /** a box between two corners given in the front's own measures */
    box(A, s0, d0, y0, s1, d1, y1, k, skip = '') { const p = F.P(s0, d0, y0), q = F.P(s1, d1, y1); A.box(Math.min(p[0], q[0]), y0, Math.min(p[2], q[2]), Math.max(p[0], q[0]), y1, Math.max(p[2], q[2]), k, skip); },
    rect: (s0, d0, s1, d1) => { const p = F.P(s0, d0, 0), q = F.P(s1, d1, 0); return [Math.min(p[0], q[0]), Math.min(p[2], q[2]), Math.max(p[0], q[0]), Math.max(p[2], q[2])]; },
  };
  return F;
}

/* ── pictures ── */
/** a shop's glass front seen from outside: the room behind dim, a few lights and shapes in it · one pane */
const paneTex = () => canvasTex(128, 256, (g, w, h) => {
  const R = rng(41), gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#6f8792'); gr.addColorStop(0.35, '#34444d'); gr.addColorStop(1, '#1a2227'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 9; i++) { g.fillStyle = `rgba(255,236,200,${(0.05 + R() * 0.1).toFixed(2)})`; g.fillRect(R() * w, h * (0.3 + R() * 0.5), 6 + R() * 26, 4 + R() * 30); }
  g.fillStyle = 'rgba(255,255,255,0.10)'; g.beginPath(); g.moveTo(0, h * 0.06); g.lineTo(w * 0.5, 0); g.lineTo(w * 0.85, 0); g.lineTo(0, h * 0.4); g.fill();
});
/** the same glass with the room's lamps on, for the night · one pane */
const paneLitTex = () => canvasTex(128, 256, (g, w, h) => {
  const R = rng(43), gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#e9c98f'); gr.addColorStop(0.5, '#c9a468'); gr.addColorStop(1, '#6b5536'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 12; i++) { g.fillStyle = `rgba(40,28,16,${(0.15 + R() * 0.3).toFixed(2)})`; g.fillRect(R() * w, h * (0.45 + R() * 0.45), 8 + R() * 30, 10 + R() * 40); }
  for (let i = 0; i < 5; i++) { g.fillStyle = 'rgba(255,250,235,0.8)'; g.fillRect(R() * w, h * (0.04 + R() * 0.1), 14, 5); }
});
/** every name there is to read, each on its plain board: one picture for all of them (two columns of cells 512 × 64) */
function signAtlas(words) {
  const cell = new Map(), list = [...new Set(words.filter(Boolean))];
  const tex = canvasTex(1024, 1024, (g, w, h) => {
    g.fillStyle = '#efece3'; g.fillRect(0, 0, w, h);
    list.forEach((s, i) => {
      const cx = (i % 2) * 512, cy = Math.floor(i / 2) * 64; cell.set(s, [cx / w, 1 - (cy + 64) / h, (cx + 512) / w, 1 - cy / h]);
      g.fillStyle = '#efece3'; g.fillRect(cx, cy, 512, 64); g.strokeStyle = '#8d8a82'; g.lineWidth = 3; g.strokeRect(cx + 2, cy + 2, 508, 60);
      g.fillStyle = '#30343a'; g.textAlign = 'center'; g.textBaseline = 'middle'; let px = 42; g.font = `700 ${px}px Arial, Helvetica, sans-serif`;
      while (px > 14 && g.measureText(s).width > 470) { px -= 2; g.font = `700 ${px}px Arial, Helvetica, sans-serif`; }
      g.fillText(s, cx + 256, cy + 34);
    });
  }, { repeat: false, aniso: 8 });
  return { tex, uv: s => { const c = cell.get(s); return c ? [c[0], c[1], c[2], c[1], c[2], c[3], c[0], c[3]] : null; } };
}

export function buildHueOi({ scene, shared, ctx }) {
  const R = rng(19), solids = shared ? shared.solids : [];
  const off = (m, f) => { m.polygonOffset = true; m.polygonOffsetFactor = f; m.polygonOffsetUnits = f; return m; };
  const asph = off(X.asphalt('#414140', 9).clone(), -1);
  const paintM = off(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }), -4);
  const concM = off(new THREE.MeshStandardMaterial({ map: concTex('#d6d1c6', 4, false), vertexColors: true, roughness: 0.92 }), -2);
  const walkM = off(new THREE.MeshStandardMaterial({ map: concTex('#cfc9bd', 4, true), vertexColors: true, roughness: 0.92 }), -3);
  const lawnM = off(X.lawn().clone(), -3), mulchM = off(X.mulch().clone(), -3);
  const stucco = new THREE.MeshStandardMaterial({ map: stuccoTex('#f2efe8', 6), vertexColors: true, roughness: 0.95 });
  const stoneM = new THREE.MeshStandardMaterial({ map: stoneTex(), vertexColors: true, roughness: 0.9 });
  const tileM = new THREE.MeshStandardMaterial({ map: roofTex('#b0603f'), vertexColors: true, roughness: 0.8 });
  const flatM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 });
  const plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.2 });
  const glassM = new THREE.MeshStandardMaterial({ map: paneTex(), emissiveMap: paneLitTex(), emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.14, metalness: 0.4 });
  const lampM = new THREE.MeshStandardMaterial({ color: '#f3ead2', emissive: '#ffe3a6', emissiveIntensity: 0, roughness: 0.4 });
  const names = []; for (const b of P.blocks) { for (const f of b.fronts || []) for (const u of f.units) names.push(u.sign); for (const s of b.boards || []) names.push(s.words); } for (const s of P.signs) names.push(...s.words);
  const atlas = signAtlas(names);
  const signM = new THREE.MeshStandardMaterial({ map: atlas.tex, emissiveMap: atlas.tex, emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.7 });

  const ground = Acc(3), paint = Acc(1), conc = Acc(2), walk = Acc(1.524), lawn = Acc(3), mulch = Acc(1.5), walls = Acc(3.2), stone = Acc(1.4), tiles = Acc(1.2), flat = Acc(4), metal = Acc(1), glass = Acc(1), signs = Acc(1), lamps = Acc(1);
  const plants = [], cars = [];
  const solid = (x0, z0, x1, z1, y0 = 0, y1 = 3) => solids.push({ x0: Math.min(x0, x1), x1: Math.max(x0, x1), y0, y1, z0: Math.min(z0, z1), z1: Math.max(z0, z1) });
  const board = (F, s0, s1, d, y0, y1, word) => { const uv = atlas.uv(word); if (!uv) return; F.box(metal, s0 - 0.06, d - 0.08, y0 - 0.06, s1 + 0.06, d - 0.01, y1 + 0.06, FRAME); F.wall(signs, s0, s1, d, y0, y1, WHITE, uv); };

  /* ── the ground: the lot's asphalt, the planted strips ── */
  ground.poly(P.lot.outline, LOT_Y, WHITE);
  const bed = (x0, z0, x1, z1, kind, h = 0.16) => {
    conc.box(x0, LOT_Y, z0, x1, h, z1, KERB, 'yY'); conc.quad([x0, h, z1], [x1, h, z1], [x1, h, z0], [x0, h, z0], KERB);
    (kind === 'lawn' ? lawn : mulch).quad([x0 + 0.15, h + 0.01, z1 - 0.15], [x1 - 0.15, h + 0.01, z1 - 0.15], [x1 - 0.15, h + 0.01, z0 + 0.15], [x0 + 0.15, h + 0.01, z0 + 0.15], WHITE);
  };
  for (const b of P.beds) bed(...b.rect, b.kind);

  /* ── a building: its walls to the parapet, its roof, and along each front the covered walk and the shops' glass ── */
  const signed = o => o.reduce((s, [x, z], i) => s + x * o[(i + 1) % o.length][1] - o[(i + 1) % o.length][0] * z, 0);
  for (const b of P.blocks) {
    let o = b.outline.map(p => [...p]); if (signed(o) > 0) o.reverse();              // (so that each edge's right is outside)
    const wallK = C(b.wall), trimK = C(b.trim), top = b.top, fronts = (b.fronts || []).map(f => {
      const xs = o.map(p => p[0]), zs = o.map(p => p[1]);
      const line = f.line ?? (f.side === 's' ? Math.max(...zs) : f.side === 'n' ? Math.min(...zs) : f.side === 'e' ? Math.max(...xs) : Math.min(...xs));
      return { ...f, line, F: frame(f.side, f.a, f.b, line) };
    });
    const onFront = (ax, az, bx, bz) => fronts.find(f => f.depth > 0 && ((f.side === 's' || f.side === 'n') ? Math.abs(az - f.line) < 0.06 && Math.abs(bz - f.line) < 0.06 : Math.abs(ax - f.line) < 0.06 && Math.abs(bx - f.line) < 0.06));
    for (let i = 0; i < o.length; i++) {                                             // the walls; where a covered walk opens the front, only what is beside it
      const [ax, az] = o[i], [bx, bz] = o[(i + 1) % o.length], f = onFront(ax, az, bx, bz);
      const piece = (px, pz, qx, qz, y0 = 0) => { if (Math.hypot(qx - px, qz - pz) > 0.02) walls.quad([px, y0, pz], [qx, y0, qz], [qx, top, qz], [px, top, pz], wallK); };
      if (!f) { piece(ax, az, bx, bz); continue; }
      const ns = f.side === 's' || f.side === 'n', lo = Math.min(ns ? ax : az, ns ? bx : bz), hi = Math.max(ns ? ax : az, ns ? bx : bz), fwd = (ns ? bx - ax : bz - az) > 0;
      const cut = (u0, u1, y0) => { if (u1 - u0 < 0.02) return; const [p, q] = fwd ? [u0, u1] : [u1, u0]; ns ? piece(p, az, q, az, y0) : piece(ax, p, ax, q, y0); };
      cut(lo, Math.max(lo, Math.min(hi, f.a)), 0); cut(Math.min(hi, Math.max(lo, f.b)), hi, 0);
    }
    const roofY = b.flat ? top - 0.12 : top - 0.55;
    flat.poly(o, roofY, GRAVELROOF);
    for (let i = 0; i < o.length; i++) { const [ax, az] = o[i], [bx, bz] = o[(i + 1) % o.length]; walls.quad([bx, roofY, bz], [ax, roofY, az], [ax, top, az], [bx, top, bz], dk(b.wall, 0.86)); }   // the parapet's inner face
    { const xs = o.map(p => p[0]), zs = o.map(p => p[1]); let [x0, z0, x1, z1] = [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)];   // what a walker cannot pass: the block behind its covered walks
      for (const f of fronts) { if (f.side === 's') z1 -= f.depth; if (f.side === 'n') z0 += f.depth; if (f.side === 'e') x1 -= f.depth; if (f.side === 'w') x0 += f.depth; }
      solid(x0, z0, x1, z1, 0, top); }

    for (const f of fronts) {
      const F = f.F, L = F.L, soffit = b.eave - 0.45, band = b.eave + 0.75, D = f.depth, open = D > 0;
      if (open) {
        /* the covered walk: its floor, its ceiling, the band over its mouth with a slope of tiles above, piers */
        const r = F.rect(0, -D, L, 1.8); walk.quad([r[0], WALK_Y, r[3]], [r[2], WALK_Y, r[3]], [r[2], WALK_Y, r[1]], [r[0], WALK_Y, r[1]], WHITE);
        F.wall(conc, 0, L, 1.8, LOT_Y, WALK_Y, KERB); F.end(conc, 0, -D, 1.8, LOT_Y, WALK_Y, KERB, -1); F.end(conc, L, -D, 1.8, LOT_Y, WALK_Y, KERB, 1);
        F.down(walls, 0, L, -D, 0, soffit, dk(b.wall, 0.8));
        F.wall(walls, 0, L, 0, soffit, band, wallK); F.back(walls, 0, L, -0.4, soffit, band, dk(b.wall, 0.8)); F.down(walls, 0, L, -0.4, 0, soffit - 0.001, dk(b.wall, 0.7));
        F.end(walls, 0, -D, 0, soffit, top, wallK, -1); F.end(walls, L, -D, 0, soffit, top, wallK, 1);   // its two ends, closed above the walk's mouth
        if (f.mansard) F.slope(tiles, 0, L, 0.25, band - 0.05, -f.mansard, top, WHITE); else F.wall(walls, 0, L, 0, band, top, wallK);
        F.down(walls, 0, L, 0, 0.25, band - 0.05, dk(b.trim, 1));                      // the eave's underside
        F.wall(walls, 0, L, 0.25, band - 0.2, band - 0.05, trimK);
        F.wall(walls, 0, L, -f.mansard, top - 0.001, top, wallK);
        const n = Math.max(1, Math.round(L / f.piers)), step = L / n;
        for (let k = 0; k <= n; k++) {
          const s = Math.min(L - 0.28, Math.max(0.28, k * step));
          if (f.stone) { F.box(stone, s - 0.36, -0.62, WALK_Y, s + 0.36, 0.1, 1.15, STONE, 'y'); F.box(walls, s - 0.28, -0.56, 1.15, s + 0.28, 0.04, soffit, wallK, 'yY'); F.box(walls, s - 0.4, -0.66, 1.15, s + 0.4, 0.14, 1.22, dk(b.wall, 0.9)); }
          else F.box(walls, s - 0.3, -0.58, WALK_Y, s + 0.3, 0.02, soffit, wallK, 'yY');
          const q = F.rect(s - 0.36, -0.62, s + 0.36, 0.1); solid(q[0], q[1], q[2], q[3], 0, soffit);
        }
      }
      /* the shops: for each a low wall, glass in dark frames, a door, a head of wall, its name on the band outside */
      const d = -D, gy0 = 0.5, gy1 = 2.75, wy = open ? WALK_Y : LOT_Y, head = open ? soffit : top;
      for (const u of f.units) {
        const s0 = F.s(f.side === 's' || f.side === 'w' ? u.a : u.b), s1 = F.s(f.side === 's' || f.side === 'w' ? u.b : u.a), sd = F.s(u.door), dw = u.wide ? 1.9 : 0.95;
        if (open || true) {
          F.wall(walls, s0, s1, d, wy, gy0, dk(b.wall, 0.8)); F.wall(walls, s0, s1, d, gy1, head, wallK);
          F.wall(walls, s0, s0 + 0.3, d, gy0, gy1, wallK); F.wall(walls, s1 - 0.3, s1, d, gy0, gy1, wallK);
          const g0 = s0 + 0.3, g1 = s1 - 0.3, panes = Math.max(1, Math.round((g1 - g0) / 1.5)), pw = (g1 - g0) / panes;
          for (let k = 0; k < panes; k++) { const a = g0 + k * pw, e = a + pw; F.wall(glass, a, e, d - 0.04, gy0, gy1, WHITE, [0, 0, 1, 0, 1, 1, 0, 1]); F.box(metal, a - 0.03, d - 0.05, gy0, a + 0.03, d + 0.03, gy1, FRAME); }
          F.box(metal, g1 - 0.03, d - 0.05, gy0, g1 + 0.03, d + 0.03, gy1, FRAME); F.box(metal, g0, d - 0.05, gy1 - 0.05, g1, d + 0.03, gy1 + 0.03, FRAME); F.box(metal, g0, d - 0.05, gy0 - 0.03, g1, d + 0.03, gy0 + 0.05, FRAME);
          F.box(metal, g0, d - 0.05, 2.12, g1, d + 0.03, 2.18, FRAME);                 // the transom's bar
          /* the door: glass to the ground in a frame of its own, a bar to push */
          F.wall(glass, sd - dw, sd + dw, d + 0.035, wy, 2.12, WHITE, [0, 0, 1, 0, 1, 1, 0, 1]);
          for (const e of [sd - dw, sd + dw, ...(u.wide ? [sd] : [])]) F.box(metal, e - 0.035, d - 0.02, wy, e + 0.035, d + 0.06, 2.15, FRAME);
          F.box(metal, sd - dw, d - 0.02, wy, sd + dw, d + 0.06, wy + 0.1, FRAME); F.box(metal, sd - dw + 0.1, d + 0.06, wy + 0.98, sd + dw - 0.1, d + 0.1, wy + 1.04, GALV);
        }
        if (u.sign) { const w = Math.min(s1 - s0 - 0.8, Math.max(2.6, u.sign.length * 0.42)), c = (s0 + s1) / 2; board(F, c - w / 2, c + w / 2, open ? 0.03 : 0.06, open ? soffit + 0.22 : gy1 + 0.3, open ? band - 0.3 : gy1 + 1.1, u.sign); }
        if (u.id) { const p = F.P(sd, d + 0.12, 1.25); if (ctx) ctx.hot.push({ id: 'door:' + u.id, pos: p, r: 0.5 }); }
      }
    }
    for (const s of b.boards || []) {                                                // a name on a wall that is no shop's front (the pet shop's on the row's north end)
      const xs = o.map(p => p[0]), zs = o.map(p => p[1]), line = s.side === 's' ? Math.max(...zs) : s.side === 'n' ? Math.min(...zs) : s.side === 'e' ? Math.max(...xs) : Math.min(...xs);
      const F = frame(s.side, s.at - s.w / 2, s.at + s.w / 2, line); board(F, 0, s.w, 0.08, s.y - 0.55, s.y + 0.55, s.words);
    }
    if (b.bay) {                                                                     // the row's middle bay: it stands out and up, under a tiled roof of its own
      const { x0, x1, out, top: bt } = b.bay, z1 = b.rect[3], z0 = z1 - 3.6, zf = z1 + out, e = b.eave + 0.75;
      walls.box(x0, e, z0, x1, bt - 1.4, zf, wallK, 'yY'); walls.box(x0, 0, z1 - 0.01, x0 + 0.5, e, zf, wallK, 'yY'); walls.box(x1 - 0.5, 0, z1 - 0.01, x1, e, zf, wallK, 'yY');
      const mx = (x0 + x1) / 2, mz = (z0 + zf) / 2, o2 = 0.4;
      tiles.quad([x0 - o2, bt - 1.4, zf + o2], [x1 + o2, bt - 1.4, zf + o2], [mx, bt, mz], [mx, bt, mz], WHITE); tiles.quad([x1 + o2, bt - 1.4, z0 - o2], [x0 - o2, bt - 1.4, z0 - o2], [mx, bt, mz], [mx, bt, mz], WHITE);
      tiles.quad([x0 - o2, bt - 1.4, z0 - o2], [x0 - o2, bt - 1.4, zf + o2], [mx, bt, mz], [mx, bt, mz], WHITE); tiles.quad([x1 + o2, bt - 1.4, zf + o2], [x1 + o2, bt - 1.4, z0 - o2], [mx, bt, mz], [mx, bt, mz], WHITE);
      solid(x0, z1, x0 + 0.5, zf, 0, e); solid(x1 - 0.5, z1, x1, zf, 0, e);
    }
    if (b.tower) {                                                                   // the supermarket's way in: a tall bay with a tiled roof of four slopes
      const { x0, x1, z0, z1, top: tt } = b.tower, e = b.eave + 0.75, mx = (x0 + x1) / 2, mz = (z0 + z1) / 2, o2 = 0.5;
      walls.box(x0, e, z0, x1, tt - 2.2, z1, wallK, 'yY');
      tiles.quad([x0 - o2, tt - 2.2, z1 + o2], [x1 + o2, tt - 2.2, z1 + o2], [mx + 3, tt, mz], [mx - 3, tt, mz], WHITE); tiles.quad([x1 + o2, tt - 2.2, z0 - o2], [x0 - o2, tt - 2.2, z0 - o2], [mx - 3, tt, mz], [mx + 3, tt, mz], WHITE);
      tiles.quad([x0 - o2, tt - 2.2, z0 - o2], [x0 - o2, tt - 2.2, z1 + o2], [mx - 3, tt, mz], [mx - 3, tt, mz], WHITE); tiles.quad([x1 + o2, tt - 2.2, z1 + o2], [x1 + o2, tt - 2.2, z0 - o2], [mx + 3, tt, mz], [mx + 3, tt, mz], WHITE);
    }
  }

  /* ── the filling station's canopy: a slab on posts, the pumps on their islands under it ── */
  { const K = P.canopy, [x0, z0, x1, z1] = K.rect;
    metal.box(x0, K.under, z0, x1, K.top, z1, C('#eceae4')); metal.box(x0 - 0.02, K.under + 0.25, z0 - 0.02, x1 + 0.02, K.under + 0.5, z1 + 0.02, C('#3f6aa8'));
    for (const [x, z] of K.posts) { metal.box(x - 0.2, 0, z - 0.2, x + 0.2, K.under, z + 0.2, C('#dcdad4'), 'yY'); solid(x - 0.2, z - 0.2, x + 0.2, z + 0.2, 0, K.under); }
    for (const [x, z] of K.pumps) { conc.box(x - 0.6, LOT_Y, z - 1.5, x + 0.6, 0.15, z + 1.5, KERB, 'y'); metal.box(x - 0.3, 0.15, z - 0.45, x + 0.3, 1.9, z + 0.45, C('#d9dbdc')); metal.box(x - 0.31, 1.2, z - 0.4, x + 0.31, 1.6, z + 0.4, FRAME); solid(x - 0.6, z - 1.5, x + 0.6, z + 1.5, 0, 1.9);
      for (const dz of [-1.3, 1.3]) metal.post(x, z + dz, 0.07, 0.07, 0.15, 1.0, YELLOW, 8); }
    for (let k = 0; k < 6; k++) lamps.box(x0 + 1.5 + (k % 2) * (x1 - x0 - 3) - 0.3, K.under - 0.04, z0 + 2.5 + Math.floor(k / 2) * (z1 - z0 - 5) / 2 - 0.3, x0 + 1.5 + (k % 2) * (x1 - x0 - 3) + 0.3, K.under - 0.005, z0 + 2.5 + Math.floor(k / 2) * (z1 - z0 - 5) / 2 + 0.3, WHITE);
  }

  /* ── the rows of stalls: a line between each two, a car in most ── */
  const his = P.park;
  for (const r of P.rows) {
    const [sx, sz] = r.step, sl = Math.hypot(sx, sz), nx = Math.cos(r.nose), nz = Math.sin(r.nose), hd = r.depth / 2;
    for (let k = 0; k <= r.n; k++) {                                                 // the lines, from the aisle's edge to the stalls' heads
      const cx = r.at[0] + sx * (k - 0.5), cz = r.at[1] + sz * (k - 0.5), w = 0.05;
      paint.quad([cx - nx * hd - sx / sl * w, LOT_Y + 0.004, cz - nz * hd - sz / sl * w], [cx - nx * hd + sx / sl * w, LOT_Y + 0.004, cz - nz * hd + sz / sl * w], [cx + nx * hd + sx / sl * w, LOT_Y + 0.004, cz + nz * hd + sz / sl * w], [cx + nx * hd - sx / sl * w, LOT_Y + 0.004, cz + nz * hd - sz / sl * w], LINE);
    }
    for (let k = 0; k < r.n; k++) {
      const cx = r.at[0] + sx * k, cz = r.at[1] + sz * k;
      if (Math.hypot(cx - his.x, cz - his.z) < 1.4) continue;                        // (his car is shown standing here)
      if (R() > 0.56) continue;
      const a = (R() < 0.82 ? r.nose : r.nose + Math.PI), rot = Math.atan2(-Math.cos(a), -Math.sin(a)), jx = (R() - 0.5) * 0.25, jz = (R() - 0.5) * 0.5;
      const x = cx + sx / sl * jx + nx * jz, z = cz + sz / sl * jx + nz * jz; cars.push([x, z, rot, (R() * CAR_COLOURS.length) | 0]);
      const ax = Math.abs(nx) > 0.7; solid(x - (ax ? 2.3 : 0.92), z - (ax ? 0.92 : 2.3), x + (ax ? 2.3 : 0.92), z + (ax ? 0.92 : 2.3), 0, 1.45);
    }
  }
  /* ── trees (those at a row's end in a small bed of their own), lamp posts ── */
  P.trees.forEach(([kind, x, z, h, r, where], i) => {
    if (where === 'island') { conc.box(x - 1.2, LOT_Y, z - 1.2, x + 1.2, 0.15, z + 1.2, KERB, 'yY'); mulch.quad([x - 1.05, 0.155, z + 1.05], [x + 1.05, 0.155, z + 1.05], [x + 1.05, 0.155, z - 1.05], [x - 1.05, 0.155, z - 1.05], WHITE); conc.quad([x - 1.2, 0.15, z + 1.2], [x + 1.2, 0.15, z + 1.2], [x + 1.2, 0.15, z - 1.2], [x - 1.2, 0.15, z - 1.2], KERB); }
    plants.push(treeAt(kind, { h, r, seed: 300 + i, at: [x, 0.15, z] })); solid(x - 0.2, z - 0.2, x + 0.2, z + 0.2, 0, 2.5);
  });
  for (const b of P.beds) if (b.shrubs !== false) { const [x0, z0, x1, z1] = b.rect, ns = z1 - z0 > x1 - x0, n = Math.floor((ns ? z1 - z0 : x1 - x0) / 3.2);
    for (let k = 0; k < n; k++) { const t = (k + 0.5) / n; plants.push(shrubAt({ r: 0.55 + R() * 0.25, seed: 500 + k + Math.round(x0), at: [ns ? x0 + 1.0 + R() * (x1 - x0 - 2) : x0 + (x1 - x0) * t, 0.17, ns ? z0 + (z1 - z0) * t : z0 + 1.0 + R() * Math.max(0.1, z1 - z0 - 2)] })); } }
  for (const [x, z] of P.lamps) {
    conc.post(x, z, 0.32, 0.32, LOT_Y, 0.75, KERB, 10); metal.post(x, z, 0.09, 0.07, 0.75, 8.6, POLE, 8);
    for (const sgn of [-1, 1]) { metal.bar([x, 8.5, z], [x + sgn * 1.1, 8.6, z], 0.07, POLE); metal.box(x + sgn * 1.0, 8.5, z - 0.18, x + sgn * 1.75, 8.64, z + 0.18, POLE); lamps.box(x + sgn * 1.05, 8.47, z - 0.15, x + sgn * 1.7, 8.5, z + 0.15, WHITE); }
    solid(x - 0.32, z - 0.32, x + 0.32, z + 0.32, 0, 3);
  }

  /* ── before the restaurant: tables and red umbrellas on the walk ── */
  if (P.patio) { const [px0, pz0, px1, pz1] = P.patio.rect;
    for (const [x, z] of P.patio.umbrellas) {
      metal.box(x - 0.42, WALK_Y + 0.7, z - 0.42, x + 0.42, WALK_Y + 0.74, z + 0.42, TABLE); metal.post(x, z, 0.05, 0.05, WALK_Y, WALK_Y + 0.7, CHAIR, 6); metal.post(x, z, 0.022, 0.022, WALK_Y + 0.74, WALK_Y + 2.45, GALV, 6);
      for (let k = 0; k < 8; k++) { const a = k / 8 * Math.PI * 2, b2 = (k + 1) / 8 * Math.PI * 2, y0 = WALK_Y + 2.05, y1 = WALK_Y + 2.5, r0 = 1.25; metal.tri([x + Math.cos(a) * r0, y0, z - Math.sin(a) * r0], [x + Math.cos(b2) * r0, y0, z - Math.sin(b2) * r0], [x, y1, z], RED); metal.tri([x + Math.cos(b2) * r0, y0, z - Math.sin(b2) * r0], [x + Math.cos(a) * r0, y0, z - Math.sin(a) * r0], [x, y1 - 0.04, z], dk('#b5281f', 0.7)); }
      for (const [dx, dz] of [[-0.75, 0], [0.75, 0]]) { metal.box(x + dx - 0.2, WALK_Y + 0.42, z + dz - 0.2, x + dx + 0.2, WALK_Y + 0.46, z + dz + 0.2, CHAIR); metal.box(x + dx + Math.sign(dx) * 0.18, WALK_Y + 0.46, z + dz - 0.2, x + dx + Math.sign(dx) * 0.2, WALK_Y + 0.85, z + dz + 0.2, CHAIR); for (const [ex, ez] of [[-0.17, -0.17], [0.17, -0.17], [-0.17, 0.17], [0.17, 0.17]]) metal.post(x + dx + ex, z + dz + ez, 0.015, 0.015, WALK_Y, WALK_Y + 0.42, CHAIR, 4); }
      solid(x - 0.95, z - 0.45, x + 0.95, z + 0.45, 0, 1.0);
    }
    void px0; void pz0; void px1; void pz1;
  }

  /* ── the boards that stand by the streets: the names on plain boards, one above the other ── */
  for (const s of P.signs) {
    const [x, z] = s.at, n = s.words.length, bh = s.kind === 'pylon' ? 0.85 : 1.0, y1 = s.h, y0 = y1 - n * bh;
    walls.box(x - 0.35, 0, z - 0.3, x + 0.35, y0, z + 0.3, dk('#dccdb0', 0.95), 'yY'); walls.box(x - 0.25, y0, z - s.w / 2 - 0.15, x + 0.25, y1 + 0.25, z + s.w / 2 + 0.15, dk('#dccdb0', 1), 'y');
    s.words.forEach((word, i) => { const uv = atlas.uv(word), ya = y1 - (i + 1) * bh + 0.08, yb = y1 - i * bh - 0.08; if (!uv) return;
      signs.quad([x + 0.26, ya, z + s.w / 2], [x + 0.26, ya, z - s.w / 2], [x + 0.26, yb, z - s.w / 2], [x + 0.26, yb, z + s.w / 2], WHITE, uv);
      signs.quad([x - 0.26, ya, z - s.w / 2], [x - 0.26, ya, z + s.w / 2], [x - 0.26, yb, z + s.w / 2], [x - 0.26, yb, z - s.w / 2], WHITE, uv); });
    solid(x - 0.35, z - 0.3, x + 0.35, z + 0.3, 0, 3);
  }

  /* ── what is built, in meshes: the ground, the walls and the trees show from afar; the rest only from near ── */
  const out = [ground.mesh(asph, 'hueoi ground', false), conc.mesh(concM, 'hueoi ground concrete', false), walk.mesh(walkM, 'hueoi ground walks', false), lawn.mesh(lawnM, 'hueoi ground lawn', false), mulch.mesh(mulchM, 'hueoi ground mulch', false),
    walls.mesh(stucco, 'hueoi walls'), stone.mesh(stoneM, 'hueoi walls stone'), tiles.mesh(tileM, 'hueoi walls tiles'), flat.mesh(flatM, 'hueoi walls roofs', false), glass.mesh(glassM, 'hueoi walls glass', false), signs.mesh(signM, 'hueoi walls signs', false),
    paint.mesh(paintM, 'hueoi fine paint', false), metal.mesh(plainM, 'hueoi fine metal'), lamps.mesh(lampM, 'hueoi fine lamps', false)];
  const pm = new THREE.Mesh(mergePlants(plants), plantMaterial()); pm.name = 'hueoi trees'; pm.castShadow = true; pm.receiveShadow = false; pm.matrixAutoUpdate = false; out.push(pm);
  if (cars.length) {
    const cm = new THREE.InstancedMesh(carGeo(true), new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.42, metalness: 0.25 }), cars.length), d = new THREE.Object3D();
    cars.forEach(([x, z, a, c], i) => { d.position.set(x, LOT_Y, z); d.rotation.set(0, a, 0); d.updateMatrix(); cm.setMatrixAt(i, d.matrix); cm.setColorAt(i, C(CAR_COLOURS[c])); });
    cm.name = 'hueoi fine cars'; cm.castShadow = true; cm.receiveShadow = true; cm.computeBoundingSphere(); out.push(cm);
  }
  for (const m of out) scene.add(m);
  const door = P.doors[0];
  return {
    setHour(id) { const night = id === 'toi'; lampM.emissiveIntensity = night ? 1.8 : 0; signM.emissiveIntensity = night ? 0.85 : 0; glassM.emissiveIntensity = night ? 0.75 : 0; },
    card(id) { return id === 'door:' + door.id ? { title: 'Phở Huế Ơi', body: 'Cửa quán, ở đầu phía tây của dãy 4051 Inglewood Ave. Chạm để vào.' } : null; },
    /** for the checks: the plan, the cars standing in the lot ([x, z] each), how many stalls are painted */
    plan: P, cars: () => cars.map(([x, z]) => [x, z]), stalls: P.rows.reduce((s, r) => s + r.n, 0),
    solids: () => solids, hot: () => (ctx ? ctx.hot.filter(h => String(h.id).startsWith('door:')) : []),
  };
}
