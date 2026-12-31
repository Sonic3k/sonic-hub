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
import { X, stuccoTex } from '../esa-el-segundo-2015/mat.js';
import { slabTex } from './concrete.js';
import { carBody, carMaterial, CAR_COLOURS } from '../../engine/world/cars.js';
import { plantMaterial, treeAt, shrubAt, hedgeBox, mergePlants } from '../../engine/plants.js';
import { asphalt } from '../../engine/world/asphalt.js';
import { Acc } from '../../engine/world/sitekit.js';
import P from './hueoi.json';

const C = c => new THREE.Color(c), dk = (c, f) => C(c).multiplyScalar(f);
const gy1Of = () => 2.75, TILE_RED = C('#c47a55');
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
/** split-face tan block, courses of 0.2 m, blocks 0.4 m long, rough faces · 1.2 m square */
const blockTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(57); g.fillStyle = '#9c8a6c'; g.fillRect(0, 0, w, h); const ch = h / 6, cw = w / 3;
  for (let r = 0; r < 6; r++) for (let c = -1; c < 4; c++) {
    const x = c * cw + (r % 2) * cw / 2 + 1.5, y = r * ch + 1.5, v = 0.9 + R() * 0.16; g.fillStyle = `rgb(${Math.round(201 * v)},${Math.round(181 * v)},${Math.round(146 * v)})`; g.fillRect(x, y, cw - 3, ch - 3);
    for (let k = 0; k < 70; k++) { const s = R(); g.fillStyle = s < 0.5 ? `rgba(70,55,35,${(0.06 + R() * 0.12).toFixed(2)})` : `rgba(255,246,226,${(0.05 + R() * 0.12).toFixed(2)})`; g.fillRect(x + R() * (cw - 6), y + R() * (ch - 6), 2 + R() * 6, 2 + R() * 4); }
  }
});
/** glass mosaic, teal, tiles of about 2.5 cm in pale grout · 0.6 m square */
const tealTex = () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(71); g.fillStyle = '#c9d2cc'; g.fillRect(0, 0, w, h); const n = 24, s = w / n;
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = R(); g.fillStyle = v < 0.5 ? '#1f8f8a' : v < 0.8 ? '#2aa39b' : v < 0.93 ? '#167571' : '#5cc0b5'; g.fillRect(i * s + 0.8, j * s + 0.8, s - 1.6, s - 1.6); }
});
/** a name in grey letters on the wall, plain bold capitals, a grey bar under it with a line in red · transparent round them */
const lettersTex = (name, sub) => canvasTex(1024, 256, (g, w, h) => {
  g.clearRect(0, 0, w, h); g.textAlign = 'center'; g.textBaseline = 'alphabetic';
  let px = 150; g.font = `700 ${px}px Arial, Helvetica, sans-serif`; while (px > 40 && g.measureText(name).width > w - 30) { px -= 4; g.font = `700 ${px}px Arial, Helvetica, sans-serif`; }
  g.fillStyle = '#6b6e72'; g.fillText(name, w / 2, 150); g.strokeStyle = 'rgba(40,42,45,0.6)'; g.lineWidth = 3; g.strokeText(name, w / 2, 150);
  g.fillStyle = '#7b7e82'; g.fillRect(w * 0.12, 178, w * 0.76, 66); g.fillStyle = '#c3241d'; g.font = `700 46px Arial, Helvetica, sans-serif`; g.textBaseline = 'middle'; g.fillText(sub, w / 2, 212);
}, { repeat: false, aniso: 8 });
/** a red neon OPEN in a transom, and a suite's number in white: two cells side by side, dark round them */
const neonTex = suite => canvasTex(512, 128, (g, w, h) => {
  g.fillStyle = '#0d0c0c'; g.fillRect(0, 0, w, h);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 86px Arial, Helvetica, sans-serif';
  g.shadowColor = '#ff3b2f'; g.shadowBlur = 18; g.strokeStyle = '#ff5a4a'; g.lineWidth = 7; g.strokeText('OPEN', 128, 66); g.shadowBlur = 0; g.strokeStyle = '#ffd7cf'; g.lineWidth = 2; g.strokeText('OPEN', 128, 66);
  g.fillStyle = '#f4f2ee'; g.font = '700 70px Arial, Helvetica, sans-serif'; g.fillText(suite, 384, 66);
}, { repeat: false });
/** the word STOP painted on an aisle, white, the letters standing upright on the picture (read from its foot) */
const stopTex = () => canvasTex(512, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#ecebe4'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '700 120px Arial, Helvetica, sans-serif'; g.save(); g.translate(w / 2, h / 2); g.scale(1, 1.6); g.fillText('STOP', 0, 4); g.restore(); }, { repeat: false });
/** every name there is to read, each on its plain board: one picture for all of them (two columns of cells 512 × 64) */
function signAtlas(words) {
  const cell = new Map(), list = [...new Set(words.filter(Boolean))];
  const tex = canvasTex(1024, 1024, (g, w, h) => {
    g.fillStyle = '#efece3'; g.fillRect(0, 0, w, h);
    list.forEach((s, i) => {
      const cx = (i % 2) * 512, cy = Math.floor(i / 2) * 64; cell.set(s, [cx / w, 1 - (cy + 64) / h, (cx + 512) / w, 1 - cy / h]);
      g.fillStyle = '#efece3'; g.fillRect(cx, cy, 512, 64); g.strokeStyle = '#8d8a82'; g.lineWidth = 3; g.strokeRect(cx + 2, cy + 2, 508, 60);
      const red = s.endsWith('|red'), t = red ? s.slice(0, -4) : s;                // (a name in red letters: 'WORDS|red')
      g.fillStyle = red ? '#b8231c' : '#30343a'; g.textAlign = 'center'; g.textBaseline = 'middle'; let px = 42; g.font = `700 ${px}px Arial, Helvetica, sans-serif`;
      while (px > 14 && g.measureText(t).width > 470) { px -= 2; g.font = `700 ${px}px Arial, Helvetica, sans-serif`; }
      g.fillText(t, cx + 256, cy + 34);
    });
  }, { repeat: false, aniso: 8 });
  return { tex, uv: s => { const c = cell.get(s); return c ? [c[0], c[1], c[2], c[1], c[2], c[3], c[0], c[3]] : null; } };
}

export function buildHueOi({ scene, shared, ctx }) {
  const R = rng(19), solids = shared ? shared.solids : [];
  const off = (m, f) => { m.polygonOffset = true; m.polygonOffsetFactor = f; m.polygonOffsetUnits = f; return m; };
  const asph = asphalt({ tone: 0.95, offset: -1 });
  const paintM = off(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, side: THREE.DoubleSide }), -4);
  const concM = off(new THREE.MeshStandardMaterial({ map: slabTex('#d6d1c6', 4, false), vertexColors: true, roughness: 0.92 }), -2);
  const walkM = off(new THREE.MeshStandardMaterial({ map: slabTex('#cfc9bd', 4, true), vertexColors: true, roughness: 0.92 }), -3);
  const lawnM = off(X.lawn().clone(), -3), mulchM = off(X.mulch().clone(), -3);
  const stucco = new THREE.MeshStandardMaterial({ map: stuccoTex('#f2efe8', 6), vertexColors: true, roughness: 0.95 });
  const stoneM = new THREE.MeshStandardMaterial({ map: stoneTex(), vertexColors: true, roughness: 0.9 });
  const tileM = new THREE.MeshStandardMaterial({ map: roofTex('#e2c6a2'), vertexColors: true, roughness: 0.8 });   // (pale clay; a block's own tile colour tints it: TILE_RED for the rest)
  const blockM = new THREE.MeshStandardMaterial({ map: blockTex(), vertexColors: true, roughness: 0.95 });
  const tealM = new THREE.MeshStandardMaterial({ map: tealTex(), vertexColors: true, roughness: 0.25, metalness: 0.1 });
  const flatM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 });
  const plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.6, metalness: 0.2 });
  const glassM = new THREE.MeshStandardMaterial({ map: paneTex(), emissiveMap: paneLitTex(), emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.14, metalness: 0.4 });
  const lampM = new THREE.MeshStandardMaterial({ color: '#f3ead2', emissive: '#ffe3a6', emissiveIntensity: 0, roughness: 0.4 });
  const names = []; for (const b of P.blocks) { for (const f of b.fronts || []) for (const u of f.units) if (!u.letters) names.push(u.red ? u.sign + '|red' : u.sign); for (const s of b.boards || []) names.push(s.words); } for (const s of P.signs) names.push(...s.words);
  const atlas = signAtlas(names);
  const signM = new THREE.MeshStandardMaterial({ map: atlas.tex, emissiveMap: atlas.tex, emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.7 });

  const ground = Acc(3), paint = Acc(1), conc = Acc(2), walk = Acc(1.524), lawn = Acc(3), mulch = Acc(1.5), walls = Acc(3.2), stone = Acc(1.4), tiles = Acc(1.2), flat = Acc(4), metal = Acc(1), glass = Acc(1), signs = Acc(1), lamps = Acc(1);
  const block = Acc(1.2), teal = Acc(0.6), letters = Acc(1), neon = Acc(1), fabric = Acc(1), marks = Acc(1), stopUV = [0, 0, 1, 0, 1, 1, 0, 1];
  const lit = [];                                                                    // (materials made here that light up at night: [material, by day, at night])
  const plants = [], cars = [];
  const solid = (x0, z0, x1, z1, y0 = 0, y1 = 3) => solids.push({ x0: Math.min(x0, x1), x1: Math.max(x0, x1), y0, y1, z0: Math.min(z0, z1), z1: Math.max(z0, z1) });
  const board = (F, s0, s1, d, y0, y1, word) => { const uv = atlas.uv(word); if (!uv) return; F.box(metal, s0 - 0.06, d - 0.08, y0 - 0.06, s1 + 0.06, d - 0.01, y1 + 0.06, FRAME); F.wall(signs, s0, s1, d, y0, y1, WHITE, uv); };

  /* ── the ground: the lot's asphalt, the planted strips ── */
  ground.poly(P.lot.outline, LOT_Y, WHITE);
  const RED_KERB = C('#a8463b');
  const bed = (x0, z0, x1, z1, kind, h = 0.16, red = false) => {
    const k = red ? RED_KERB : KERB; conc.box(x0, LOT_Y, z0, x1, h, z1, k, 'yY'); conc.quad([x0, h, z1], [x1, h, z1], [x1, h, z0], [x0, h, z0], k);
    (kind === 'lawn' ? lawn : mulch).quad([x0 + 0.15, h + 0.01, z1 - 0.15], [x1 - 0.15, h + 0.01, z1 - 0.15], [x1 - 0.15, h + 0.01, z0 + 0.15], [x0 + 0.15, h + 0.01, z0 + 0.15], WHITE);
  };
  for (const b of P.beds) {
    bed(...b.rect, b.kind, b.block ? 0.55 : 0.16, b.red); const [x0, z0, x1, z1] = b.rect; solid(x0, z0, x1, z1, 0, b.hedge ? 1.0 : 0.35);   // (a kerb a walker steps over is no solid: only a hedge's bed is; see below)
    if (b.hedge) plants.push(hedgeBox({ x0: x0 + 0.3, y0: b.block ? 0.55 : 0.16, z0: z0 + 0.3, x1: x1 - 0.3, y1: b.block ? 1.15 : 0.9, z1: z1 - 0.3, seed: Math.round(x0 * 7 + z0) }));
  }
  /* the way in from Inglewood Ave at W 152nd St: paved across, between the lot's edge and the street's walk */
  { const Wi = P.wayIn; ground.quad([Wi.x1 - 0.2, LOT_Y, Wi.z1], [3096.3, LOT_Y, Wi.z1], [3096.3, LOT_Y, Wi.z0], [Wi.x1 - 0.2, LOT_Y, Wi.z0], WHITE); }

  /* ── a building: its walls to the parapet, its roof, and along each front the covered walk and the shops' glass ── */
  const signed = o => o.reduce((s, [x, z], i) => s + x * o[(i + 1) % o.length][1] - o[(i + 1) % o.length][0] * z, 0);
  for (const b of P.blocks) {
    let o = b.outline.map(p => [...p]); if (signed(o) > 0) o.reverse();              // (so that each edge's right is outside)
    const wallK = C(b.wall), trimK = C(b.trim), tileK = b.tileTint ? C(b.tileTint) : b.tile ? WHITE : TILE_RED, top = b.top, fronts = (b.fronts || []).map(f => {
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
      const F = f.F, L = F.L, soffit = b.eave - 0.45, band = f.band ?? b.eave + 0.75, D = f.depth, open = D > 0, out = f.walkOut ?? 1.8;
      if (open) {
        /* the covered walk: its floor, its ceiling, the band over its mouth with a slope of tiles above, piers */
        const r = F.rect(0, -D, L, out); walk.quad([r[0], WALK_Y, r[3]], [r[2], WALK_Y, r[3]], [r[2], WALK_Y, r[1]], [r[0], WALK_Y, r[1]], WHITE);
        F.wall(conc, 0, L, out, LOT_Y, WALK_Y, KERB); F.end(conc, 0, -D, out, LOT_Y, WALK_Y, KERB, -1); F.end(conc, L, -D, out, LOT_Y, WALK_Y, KERB, 1);
        F.down(walls, 0, L, -D, 0, soffit, dk(b.wall, 0.8));
        F.wall(walls, 0, L, 0, soffit, band, wallK); F.back(walls, 0, L, -0.4, soffit, band, dk(b.wall, 0.8)); F.down(walls, 0, L, -0.4, 0, soffit - 0.001, dk(b.wall, 0.7));
        F.end(walls, 0, -D, 0, soffit, top, wallK, -1); F.end(walls, L, -D, 0, soffit, top, wallK, 1);   // its two ends, closed above the walk's mouth
        if (f.mansard) F.slope(tiles, 0, L, 0.25, band - 0.05, -f.mansard, top, tileK); else F.wall(walls, 0, L, 0, band, top, wallK);
        F.down(walls, 0, L, 0, 0.25, band - 0.05, dk(b.trim, 1));                      // the eave's underside
        if (f.pink) F.wall(walls, 0, L, 0.25, f.pink[0], band - 0.05, trimK); else F.wall(walls, 0, L, 0.25, band - 0.2, band - 0.05, trimK);
        if (f.pink) { F.end(walls, 0, 0, 0.25, f.pink[0], band - 0.05, trimK, -1); F.end(walls, L, 0, 0.25, f.pink[0], band - 0.05, trimK, 1); }
        F.wall(walls, 0, L, -f.mansard, top - 0.001, top, wallK);
        if (f.teal) F.wall(teal, 0, L, 0.012, f.teal[0], f.teal[1], WHITE, [0, 0, L / 0.6, 0, L / 0.6, 1, 0, 1]);   // the band of glass tile over the arcade's mouth
        if (f.pierAt) for (const [xa, xb, how] of f.pierAt) {                         // piers where the survey has them: split-face block below (or all the way up), stucco above
          const sa = Math.min(F.s(xa), F.s(xb)), sb = Math.max(F.s(xa), F.s(xb)), corner = sa < 0.05 || sb > L - 0.05, bh = how === 'full' ? soffit : f.block ?? 1.5;
          F.box(block, sa, -0.5, WALK_Y, sb, 0.06, bh, WHITE, 'y'); F.box(walls, sa + 0.02, -0.46, bh, sb - 0.02, 0.02, soffit, wallK, 'yY');
          F.box(block, sa - 0.03, -0.53, bh - 0.06, sb + 0.03, 0.09, bh, dk('#c9b592', 0.95), 'Y');   // (its cap)
          if (corner) {                                                              // the row's end pier: a paler panel standing forward up to the parapet, a diamond of teal tile on it
            F.box(walls, sa, 0.02, bh, sb, 0.14, top + 0.12, C('#efe6d2'), 'Y');
            const cx = (sa + sb) / 2, y = f.teal ? (f.teal[0] + f.teal[1]) / 2 : 3.3, r2 = Math.min(0.42, (sb - sa) / 2 - 0.12), dq = 0.145;
            teal.quad(F.P(cx, dq, y - r2), F.P(cx + r2, dq, y), F.P(cx, dq, y + r2), F.P(cx - r2, dq, y), WHITE, [0.5, 0, 1, 0.5, 0.5, 1, 0, 0.5]);
          }
          const q = F.rect(sa - 0.03, -0.53, sb + 0.03, 0.14); solid(q[0], q[1], q[2], q[3], 0, soffit);
        }
        else {
          const n = Math.max(1, Math.round(L / f.piers)), step = L / n;
          for (let k = 0; k <= n; k++) {
            const s = Math.min(L - 0.28, Math.max(0.28, k * step));
            if (f.stone) { F.box(stone, s - 0.36, -0.62, WALK_Y, s + 0.36, 0.1, 1.15, STONE, 'y'); F.box(walls, s - 0.28, -0.56, 1.15, s + 0.28, 0.04, soffit, wallK, 'yY'); F.box(walls, s - 0.4, -0.66, 1.15, s + 0.4, 0.14, 1.22, dk(b.wall, 0.9)); }
            else F.box(walls, s - 0.3, -0.58, WALK_Y, s + 0.3, 0.02, soffit, wallK, 'yY');
            const q = F.rect(s - 0.36, -0.62, s + 0.36, 0.1); solid(q[0], q[1], q[2], q[3], 0, soffit);
          }
        }
      }
      /* the shops: for each a low wall, glass in dark frames, a door, a head of wall, its name on the band outside */
      const d = -D, wy = open ? WALK_Y : LOT_Y, head = open ? soffit : top;
      for (const u of f.units) {
        const s0 = F.s(f.side === 's' || f.side === 'w' ? u.a : u.b), s1 = F.s(f.side === 's' || f.side === 'w' ? u.b : u.a), sd = F.s(u.door);
        if (u.glass) {
          /* a front measured light by light (Phở Huế Ơi's): glass from a low sill to 2.7 m in dark bronze frames, a transom
             bar at the door's head, one glass leaf; the lights' widths as seen, stretched to the glass's ends */
          const BRONZE = C('#3a2f26'), ga = F.s(u.glass[0]), gb = F.s(u.glass[1]), leaf = u.leaf ?? 0.9, sill = wy + (u.sill ?? 0.12), gt = u.head ?? 2.7, th = u.transom ?? 2.15;
          const fit = (ws, x0, x1) => { const t = ws.reduce((a, v) => a + v, 0), k = (x1 - x0) / t, e = [x0]; for (const v of ws) e.push(e[e.length - 1] + v * k); return e; };
          const edges = u.edges ? u.edges.map(F.s).sort((a, b) => a - b) : [...fit(u.lights || [1], ga, sd - leaf / 2 - 0.05), ...fit(u.lightsE || [1], sd + leaf / 2 + 0.05, gb)];   // (the frames' middles, west to east, the door's two jambs among them)
          const jw = edges.findIndex(e => e > sd) - 1, da = edges[jw], db = edges[jw + 1];
          F.wall(walls, s0, ga, d, wy, head, wallK); F.wall(walls, gb, s1, d, wy, head, wallK);   // (the wall either side of the glass)
          F.wall(walls, ga, gb, d, gt, head, wallK);
          F.wall(walls, ga, da, d, wy, sill, BRONZE); F.wall(walls, db, gb, d, wy, sill, BRONZE);
          for (const [x0, x1] of [[ga, da], [db, gb]]) { F.wall(glass, x0, x1, d - 0.04, sill, th, WHITE, [0, 0, (x1 - x0) / 1.5, 0, (x1 - x0) / 1.5, 1, 0, 1]); F.wall(glass, x0, x1, d - 0.04, th, gt, WHITE, [0, 0.82, (x1 - x0) / 1.5, 0.82, (x1 - x0) / 1.5, 1, 0, 1]); }
          for (const e of edges) F.box(metal, e - 0.035, d - 0.05, wy, e + 0.035, d + 0.04, gt, BRONZE);
          F.box(metal, ga, d - 0.05, sill - 0.02, gb, d + 0.04, sill + 0.03, BRONZE); F.box(metal, ga, d - 0.05, gt - 0.05, gb, d + 0.04, gt + 0.02, BRONZE); F.box(metal, ga, d - 0.05, th - 0.03, gb, d + 0.04, th + 0.04, BRONZE);
          F.wall(glass, da, db, d - 0.04, th, gt, WHITE, [0, 0.82, 1, 0.82, 1, 1, 0, 1]);   // (the transom over the door, the neon behind it)
          F.wall(glass, sd - leaf / 2, sd + leaf / 2, d + 0.02, wy, th - 0.03, WHITE, [0, 0, 0.6, 0, 0.6, 1, 0, 1]);   // the leaf, a hand's breadth out of the frame's line
          for (const e of [sd - leaf / 2, sd + leaf / 2]) F.box(metal, e - 0.045, d + 0.0, wy, e + 0.045, d + 0.05, th - 0.03, BRONZE);
          F.box(metal, sd - leaf / 2, d + 0.0, wy, sd + leaf / 2, d + 0.05, wy + 0.18, BRONZE); F.box(metal, sd - leaf / 2, d, th - 0.12, sd + leaf / 2, d + 0.05, th - 0.03, BRONZE);
          F.box(metal, sd + leaf / 2 - 0.16, d + 0.06, 0.75, sd + leaf / 2 - 0.12, d + 0.1, 1.45, GALV);   // (its pull)
          if (u.open) neon.quad(F.P(sd - 0.42, d - 0.07, th + 0.1), F.P(sd + 0.42, d - 0.07, th + 0.1), F.P(sd + 0.42, d - 0.07, th + 0.5), F.P(sd - 0.42, d - 0.07, th + 0.5), WHITE, [0, 0, 0.5, 0, 0.5, 1, 0, 1]);
          if (u.suite) neon.quad(F.P(da - 0.5, d - 0.07, th + 0.14), F.P(da - 0.1, d - 0.07, th + 0.14), F.P(da - 0.1, d - 0.07, th + 0.42), F.P(da - 0.5, d - 0.07, th + 0.42), WHITE, [0.5, 0, 1, 0, 1, 1, 0.5, 1]);
          for (const [m0, y0] of [[edges[1] + 0.25, 1.15], [edges[1] + 0.6, 1.2]]) metal.quad(F.P(m0, d - 0.06, y0), F.P(m0 + 0.22, d - 0.06, y0), F.P(m0 + 0.22, d - 0.06, y0 + 0.3), F.P(m0, d - 0.06, y0 + 0.3), C('#f2efe6'));   // (menus taped inside)
        } else {
          const gy0 = 0.5, gy1 = 2.75, dw = u.wide ? 1.9 : 0.95;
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
        if (u.letters) {                                                             // the name in letters on the wall, a bar under it (as built: no board)
          const c = (s0 + s1) / 2, w = 4.3, y0 = 4.05, y1 = y0 + w / 4; letters.quad(F.P(c - w / 2, 0.05, y0), F.P(c + w / 2, 0.05, y0), F.P(c + w / 2, 0.05, y1), F.P(c - w / 2, 0.05, y1), WHITE, [0, 0, 1, 0, 1, 1, 0, 1]);
        } else if (u.sign) {
          const word = u.red ? u.sign + '|red' : u.sign;
          if (f.teal) { const w = Math.min(s1 - s0 - 0.8, Math.max(2.4, u.sign.length * 0.36)), c = (s0 + s1) / 2; board(F, c - w / 2, c + w / 2, 0.04, f.teal[1] + 0.35, f.teal[1] + 0.95, word); }
          else { const w = Math.min(s1 - s0 - 0.8, Math.max(2.6, u.sign.length * 0.42)), c = (s0 + s1) / 2; board(F, c - w / 2, c + w / 2, open ? 0.03 : 0.06, open ? soffit + 0.22 : gy1Of(open) + 0.3, open ? band - 0.3 : gy1Of(open) + 1.1, word); }
        }
      }
    }
    for (const s of b.boards || []) {                                                // a name on a wall that is no shop's front (the pet shop's on the row's north end)
      const xs = o.map(p => p[0]), zs = o.map(p => p[1]), line = s.side === 's' ? Math.max(...zs) : s.side === 'n' ? Math.min(...zs) : s.side === 'e' ? Math.max(...xs) : Math.min(...xs);
      const F = frame(s.side, s.at - s.w / 2, s.at + s.w / 2, line), hh = (s.h ?? 1.1) / 2; board(F, 0, s.w, 0.08, s.y - hh, s.y + hh, s.words);
    }
    if (b.bay) {                                                                     // the row's middle bay: it stands out and up, under a tiled roof of its own
      const { x0, x1, out, top: bt } = b.bay, z1 = b.rect[3], z0 = z1 - 3.6, zf = z1 + out, e = b.eave - 0.45;
      walls.box(x0, e, z0, x1, bt - 1.4, zf, wallK, 'Y'); walls.box(x0, 0, z1 - 0.01, x0 + 0.5, e, zf, wallK, 'yY'); walls.box(x1 - 0.5, 0, z1 - 0.01, x1, e, zf, wallK, 'yY');
      const mx = (x0 + x1) / 2, mz = (z0 + zf) / 2, o2 = 0.4;
      tiles.quad([x0 - o2, bt - 1.4, zf + o2], [x1 + o2, bt - 1.4, zf + o2], [mx, bt, mz], [mx, bt, mz], tileK); tiles.quad([x1 + o2, bt - 1.4, z0 - o2], [x0 - o2, bt - 1.4, z0 - o2], [mx, bt, mz], [mx, bt, mz], tileK);
      tiles.quad([x0 - o2, bt - 1.4, z0 - o2], [x0 - o2, bt - 1.4, zf + o2], [mx, bt, mz], [mx, bt, mz], tileK); tiles.quad([x1 + o2, bt - 1.4, zf + o2], [x1 + o2, bt - 1.4, z0 - o2], [mx, bt, mz], [mx, bt, mz], tileK);
      solid(x0, z1, x0 + 0.5, zf, 0, e); solid(x1 - 0.5, z1, x1, zf, 0, e);
    }
    if (b.tower) {                                                                   // the supermarket's way in: a tall bay with a tiled roof of four slopes
      const { x0, x1, z0, z1, top: tt } = b.tower, e = b.eave + 0.75, mx = (x0 + x1) / 2, mz = (z0 + z1) / 2, o2 = 0.5;
      walls.box(x0, e, z0, x1, tt - 2.2, z1, wallK, 'yY');
      if (b.tower.diamond) { const [dx, dy] = b.tower.diamond, r2 = 0.45; teal.quad([dx + r2, dy, z0 - 0.02], [dx, dy - r2, z0 - 0.02], [dx - r2, dy, z0 - 0.02], [dx, dy + r2, z0 - 0.02], WHITE, [0, 0.5, 0.5, 0, 1, 0.5, 0.5, 1]); }   // (a diamond of teal tile on its north face)
      tiles.quad([x0 - o2, tt - 2.2, z1 + o2], [x1 + o2, tt - 2.2, z1 + o2], [mx + 3, tt, mz], [mx - 3, tt, mz], tileK); tiles.quad([x1 + o2, tt - 2.2, z0 - o2], [x0 - o2, tt - 2.2, z0 - o2], [mx - 3, tt, mz], [mx + 3, tt, mz], tileK);
      tiles.quad([x0 - o2, tt - 2.2, z0 - o2], [x0 - o2, tt - 2.2, z1 + o2], [mx - 3, tt, mz], [mx - 3, tt, mz], tileK); tiles.quad([x1 + o2, tt - 2.2, z1 + o2], [x1 + o2, tt - 2.2, z0 - o2], [mx + 3, tt, mz], [mx + 3, tt, mz], tileK);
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
      if (k === r.access || k === r.hatch) {                                          // the accessible stall (a blue square at its head) and the striped aisle beside it, both empty
        const ux = sx / sl, uz = sz / sl, at = (a, b, y = LOT_Y + 0.005) => [cx + ux * a + nx * b, y, cz + uz * a + nz * b];
        if (k === r.access) paint.quad(at(-0.7, hd - 0.4), at(0.7, hd - 0.4), at(0.7, hd - 1.8), at(-0.7, hd - 1.8), BLUE);
        else for (let t = -hd + 0.6; t < hd; t += 0.9) paint.quad(at(-1.2, t), at(-1.1, t), at(1.2, t + 0.9), at(1.1, t + 0.9), BLUE);
        continue;
      }
      if (R() > 0.56) continue;
      const a = (R() < 0.82 ? r.nose : r.nose + Math.PI), rot = Math.atan2(-Math.cos(a), -Math.sin(a)), jx = (R() - 0.5) * 0.25, jz = (R() - 0.5) * 0.5;
      const x = cx + sx / sl * jx + nx * jz, z = cz + sz / sl * jx + nz * jz; cars.push([x, z, rot, (R() * CAR_COLOURS.length) | 0]);
      const ax = Math.abs(nx) > 0.7; solid(x - (ax ? 2.3 : 0.92), z - (ax ? 0.92 : 2.3), x + (ax ? 2.3 : 0.92), z + (ax ? 0.92 : 2.3), 0, 1.45);
    }
  }
  /* ── the hatched strip and the one accessible stall at the east end of the front row; the arrows for cars leaving by the
     way in, STOP on the aisles before the cross aisle ── */
  if (P.access) { const A = P.access, [z0, z1] = A.z, y = LOT_Y + 0.005;
    for (const x of [A.hatch[0], A.hatch[1], A.stall[1]]) paint.quad([x - 0.05, y, z1], [x + 0.05, y, z1], [x + 0.05, y, z0], [x - 0.05, y, z0], LINE);
    for (let t = z0 + 0.3; t < z1 - 0.3; t += 0.6) paint.quad([A.hatch[0], y, t + 0.6], [A.hatch[0], y, t + 0.45], [A.hatch[1], y, t], [A.hatch[1], y, t + 0.15], BLUE);
    const mx = (A.stall[0] + A.stall[1]) / 2; paint.quad([mx - 0.6, y, z1 - 0.6], [mx + 0.6, y, z1 - 0.6], [mx + 0.6, y, z1 - 1.8], [mx - 0.6, y, z1 - 1.8], BLUE); }
  if (P.wayIn) { const y = LOT_Y + 0.006, Wi = P.wayIn;
    for (const [x, z, way] of Wi.arrows || []) {                                      // a white arrow pointing east, its head bent north (left) or south (right)
      paint.quad([x - 2.2, y, z + 0.09], [x + 0.3, y, z + 0.09], [x + 0.3, y, z - 0.09], [x - 2.2, y, z - 0.09], LINE);
      const s2 = way === 'left' ? -1 : 1; paint.quad([x + 0.2, y, z + 0.09], [x + 0.32, y, z - 0.09], [x + 0.9, y, z + s2 * 0.9 - 0.09], [x + 0.78, y, z + s2 * 0.9 + 0.09], LINE);
      paint.tri([x + 0.6, y, z + s2 * 1.35], [x + 1.25, y, z + s2 * 0.6], [x + 0.35, y, z + s2 * 0.62], LINE); }
    for (const [x, z] of Wi.stops || []) { const uv = stopUV; marks.quad([x + 1.2, y, z - 0.9], [x - 1.2, y, z - 0.9], [x - 1.2, y, z + 0.9], [x + 1.2, y, z + 0.9], WHITE, [0, 0, 1, 0, 1, 1, 0, 1]); void uv; }   // (read by cars coming south: the letters' tops to the south)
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

  /* ── before the restaurant: small tables and chairs under the arcade, two red umbrellas folded and leaning at the pier ── */
  if (P.patio) {
    for (const [x, z] of P.patio.tables) {
      metal.post(x, z, 0.3, 0.3, WALK_Y + 0.72, WALK_Y + 0.75, TABLE, 12); metal.post(x, z, 0.035, 0.035, WALK_Y, WALK_Y + 0.72, CHAIR, 6); metal.post(x, z, 0.22, 0.22, WALK_Y, WALK_Y + 0.02, CHAIR, 10);
      for (const dz of [-0.5, 0.5]) {                                                 // a chair on the glass's side and one on the street's, its back away from the table
        metal.box(x - 0.2, WALK_Y + 0.44, z + dz - 0.2, x + 0.2, WALK_Y + 0.48, z + dz + 0.2, CHAIR); metal.box(x - 0.2, WALK_Y + 0.48, z + dz + Math.sign(dz) * 0.18, x + 0.2, WALK_Y + 0.88, z + dz + Math.sign(dz) * 0.21, CHAIR);
        for (const [ex, ez] of [[-0.17, -0.17], [0.17, -0.17], [-0.17, 0.17], [0.17, 0.17]]) metal.post(x + ex, z + dz + ez, 0.013, 0.013, WALK_Y, WALK_Y + 0.44, CHAIR, 4);
      }
      solid(x - 0.32, z - 0.72, x + 0.32, z + 0.72, 0, 0.9);
    }
    P.patio.umbrellas.forEach(([x, z], i) => {                                       // a folded umbrella: its pole, the cloth gathered round it in a long cone, leaning back on the pier
      const lean = 0.14 + i * 0.05, top = [x + lean * 1.4, WALK_Y + 2.55, z + lean * 1.6], foot = [x, WALK_Y, z];
      metal.bar(foot, top, 0.035, GALV);
      const at = t => [foot[0] + (top[0] - foot[0]) * t, foot[1] + (top[1] - foot[1]) * t, foot[2] + (top[2] - foot[2]) * t], n = 6, r = 0.13;
      for (let k = 0; k < n; k++) { const a0 = k / n * Math.PI * 2, a1 = (k + 1) / n * Math.PI * 2, b0 = at(0.42), b1 = at(0.97);
        fabric.quad([b0[0] + Math.cos(a0) * 0.03, b0[1], b0[2] + Math.sin(a0) * 0.03], [b0[0] + Math.cos(a1) * 0.03, b0[1], b0[2] + Math.sin(a1) * 0.03], [b1[0] + Math.cos(a1) * r, b1[1] - 0.25, b1[2] + Math.sin(a1) * r], [b1[0] + Math.cos(a0) * r, b1[1] - 0.25, b1[2] + Math.sin(a0) * r], k % 2 ? RED : dk('#b5281f', 0.82)); }
      solid(x - 0.2, z - 0.2, x + 0.45, z + 0.45, 0, 2.4);
    });
  }
  /* ── the restaurant's west side: a walk along it, a red fabric awning over a side door, a low grey enclosure by the
     corner, a round concrete litter bin, a green transformer box in the island beyond ── */
  if (P.west) { const Wd = P.west, [wx0, wz0, wx1, wz1] = Wd.walk;
    walk.quad([wx0, WALK_Y, wz1], [wx1, WALK_Y, wz1], [wx1, WALK_Y, wz0], [wx0, WALK_Y, wz0], WHITE);
    conc.quad([wx0, LOT_Y, wz0], [wx0, LOT_Y, wz1], [wx0, WALK_Y, wz1], [wx0, WALK_Y, wz0], KERB);
    const [ax0, az0, ax1, az1] = Wd.awning, xw = wx1, yh = 2.95, yl = 2.45;               // (from the wall out to its edge, falling; a valance along its edge)
    fabric.quad([xw, yh, az1], [xw, yh, az0], [ax0, yl, az0], [ax0, yl, az1], RED); fabric.quad([ax0, yl, az1], [ax0, yl, az0], [xw, yh, az0], [xw, yh, az1], dk('#b5281f', 0.6));
    fabric.quad([ax0, yl - 0.3, az1], [ax0, yl - 0.3, az0], [ax0, yl, az0], [ax0, yl, az1], dk('#b5281f', 0.9)); fabric.quad([ax0, yl - 0.3, az0], [ax0, yl - 0.3, az1], [ax0, yl, az1], [ax0, yl, az0], dk('#b5281f', 0.6));
    for (const z of [az0 + 0.05, az1 - 0.05]) { fabric.tri([xw, yh, z], [ax0, yl, z], [ax0, yl - 0.3, z], dk('#b5281f', 0.75)); fabric.tri([ax0, yl - 0.3, z], [ax0, yl, z], [xw, yh, z], dk('#b5281f', 0.6)); metal.bar([ax0 + 0.02, yl - 0.3, z], [xw - 0.02, yh - 0.05, z], 0.03, FRAME); }
    metal.box(xw - 0.04, WALK_Y, Wd.door - 0.5, xw + 0.005, WALK_Y + 2.1, Wd.door + 0.5, C('#5d5a55')); metal.box(xw - 0.07, WALK_Y + 0.95, Wd.door + 0.3, xw - 0.04, WALK_Y + 1.05, Wd.door + 0.42, GALV);   // (the side door: GUESSED)
    { const [ex0, ez0, ex1, ez1] = Wd.enclosure; walls.box(ex0, WALK_Y, ez0, ex1, 1.2, ez1, C('#9a9b98')); solid(ex0, ez0, ex1, ez1, 0, 1.2); }
    { const [bx, bz] = Wd.bin; conc.post(bx, bz, 0.32, 0.3, WALK_Y, WALK_Y + 0.85, C('#cbc6bb'), 12); conc.post(bx, bz, 0.25, 0.25, WALK_Y + 0.85, WALK_Y + 0.86, C('#3d3d3b'), 12); solid(bx - 0.32, bz - 0.32, bx + 0.32, bz + 0.32, 0, 0.9); }
    { const [tx, tz] = Wd.transformer; metal.box(tx - 0.6, 0.16, tz - 0.55, tx + 0.6, 1.4, tz + 0.55, C('#4f6b4a')); }
  }

  /* ── Phở Huế Ơi's door: a bright dot on its glass (the room behind it is a place of its own) ── */
  for (const D of P.doors) if (ctx) ctx.hot.push({ id: 'door:' + D.id, pos: D.door, r: 0.5 });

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
  if (P.wayIn && (P.wayIn.stops || []).length) { const t = stopTex(); out.push(marks.mesh(off(new THREE.MeshStandardMaterial({ map: t, alphaTest: 0.5, roughness: 0.85 }), -4), 'hueoi fine marks', false)); }
  out.push(block.mesh(blockM, 'hueoi walls block'), teal.mesh(tealM, 'hueoi walls teal', false), fabric.mesh(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, side: THREE.DoubleSide }), 'hueoi fine fabric'));
  const named = P.blocks.flatMap(b => (b.fronts || []).flatMap(f => f.units)).find(u => u.letters), opened = P.blocks.flatMap(b => (b.fronts || []).flatMap(f => f.units)).find(u => u.open || u.suite);
  let lettersM = null, neonM = null;
  if (named) { const t = lettersTex(named.sign, named.sub || ''); lettersM = new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: '#ffffff', emissiveIntensity: 0, transparent: false, alphaTest: 0.5, roughness: 0.5, metalness: 0.2 }); out.push(letters.mesh(lettersM, 'hueoi walls letters', false)); }
  if (opened) { const t = neonTex(opened.suite || ''); neonM = new THREE.MeshStandardMaterial({ map: t, emissiveMap: t, emissive: '#ffffff', emissiveIntensity: 0.9, roughness: 0.3 }); out.push(neon.mesh(neonM, 'hueoi fine neon', false)); }
  const pm = new THREE.Mesh(mergePlants(plants), plantMaterial()); pm.name = 'hueoi trees'; pm.castShadow = true; pm.receiveShadow = false; pm.matrixAutoUpdate = false; out.push(pm);
  if (cars.length) {
    const cm = new THREE.InstancedMesh(carBody(0), carMaterial(), cars.length), d = new THREE.Object3D();
    cars.forEach(([x, z, a, c], i) => { d.position.set(x, LOT_Y, z); d.rotation.set(0, a, 0); d.updateMatrix(); cm.setMatrixAt(i, d.matrix); cm.setColorAt(i, C(CAR_COLOURS[c])); });
    cm.name = 'hueoi fine cars'; cm.castShadow = true; cm.receiveShadow = true; cm.computeBoundingSphere(); out.push(cm);
  }
  for (const m of out) scene.add(m);
  const door = P.doors[0];
  return {
    setHour(id) {
      const night = id === 'toi'; lampM.emissiveIntensity = night ? 1.8 : 0; signM.emissiveIntensity = night ? 0.85 : 0; glassM.emissiveIntensity = night ? 0.75 : 0;
      if (lettersM) lettersM.emissiveIntensity = night ? 0.7 : 0;                     // (the name's letters are lit from within at night)
      if (neonM) neonM.emissiveIntensity = night ? 1.6 : 0.9;                         // (the OPEN sign is on while the restaurant is: 10:30–20:30, the map says; it glows by day too)
    },
    card(id) { return id === 'door:' + door.id ? { title: 'Phở Huế Ơi', body: [['p', 'Cửa quán, căn 101 — căn đầu phía tây của dãy 4051 Inglewood Ave. Chạm để vào.']] } : null; },
    /** for the checks: the plan, the cars standing in the lot ([x, z] each), how many stalls are painted */
    plan: P, cars: () => cars.map(([x, z]) => [x, z]), stalls: P.rows.reduce((s, r) => s + r.n, 0),
    solids: () => solids, hot: () => (ctx ? ctx.hot.filter(h => String(h.id).startsWith('door:')) : []),
  };
}
