/* The row of places to eat at 831 N Douglas St, El Segundo, and the court behind its hedges, as a site of the South Bay
   world: he was there on 27/4/2021 and ate in the court on 29/4/2021. Built by hand from edge.json, which says where each
   number comes from and what is guessed: his own pictures of 29/4/2021 first, then the map, then the street's view.

     · the ground: small pavers in fields between strips of concrete, 11 cm over the car park, a kerb along it;
     · the two rows: glass between piers of tan stone, a grey canopy over rust awnings, a white wall and a rail with mesh on
       top; dark towers at the ends with rust racks of square steel, a name in each (plain letters, no logo);
     · the court: two old olives in a blue planter with a mound of bark, four columns of steel and glass that are its lamps,
       tables of steel mesh and slatted chairs, umbrellas, bins, benches, clipped hedges round it with one way out;
     · his bowl on a table, on the day he ate there; the stalls and boxes of trees before the main row.

   Streets, walks and what is round it are the world's own (the tiles); the map's two blocks, the board of names and the
   hedge the tiles have here are taken out by the years' layers (layers.js, `edge-*`). */
import * as THREE from 'three';
import { canvasTex, rng } from '../../engine/tex.js';
import { X } from '../esa-el-segundo-2015/mat.js';
import { slabTex } from './concrete.js';
import { Acc } from '../../engine/world/sitekit.js';
import { plantMaterial, oliveMaterial, oliveAt, treeAt, shrubAt, hedgeBox, mergePlants } from '../../engine/plants.js';
import { part } from '../../engine/kit.js';
import { poke } from '../../engine/dishes.js';
import E from './edge.json';

const C = c => new THREE.Color(c), dk = (c, f) => C(c).multiplyScalar(f), rad = d => d * Math.PI / 180;
const WHITE = C('#ffffff'), CREAM = C('#ece7db'), STEEL = C('#b4b8b9'), FRAME = C('#8f9598'), RUST = C(E.frames.colour), AWN = C('#b4674b');
const Y = E.paving.y, LOT = E.paving.lot;

/** a front seen from outside: s runs along it from its left end to its right, d out from its line, y up */
function face(side, a, b, line) {
  const t = { s: [1, 0], n: [-1, 0], e: [0, -1], w: [0, 1] }[side], n = { s: [0, 1], n: [0, -1], e: [1, 0], w: [-1, 0] }[side];
  const O = side === 's' ? [a, line] : side === 'n' ? [b, line] : side === 'e' ? [line, b] : [line, a];
  const F = {
    L: b - a, side, P: (s, d, y) => [O[0] + t[0] * s + n[0] * d, y, O[1] + t[1] * s + n[1] * d], s: v => (side === 's' || side === 'w' ? v - a : b - v),
    /** two world coordinates along the front as [left, right] */
    span: (p, q) => { const u = F.s(p), v = F.s(q); return [Math.min(u, v), Math.max(u, v)]; },
    wall(A, s0, s1, d, y0, y1, k, uv) { if (s1 - s0 > 1e-3 && y1 - y0 > 1e-3) A.quad(F.P(s0, d, y0), F.P(s1, d, y0), F.P(s1, d, y1), F.P(s0, d, y1), k, uv); },
    box(A, s0, d0, y0, s1, d1, y1, k, skip = '') { const p = F.P(s0, d0, y0), q = F.P(s1, d1, y1); A.box(Math.min(p[0], q[0]), y0, Math.min(p[2], q[2]), Math.max(p[0], q[0]), y1, Math.max(p[2], q[2]), k, skip); },
    /** the wall between two heights with openings in it ([s0, s1, y0, y1]), each cut `deep` into it */
    holed(A, s0, s1, y0, y1, k, holes, deep = 0.18, d = 0) {
      const H = holes.map(h => [Math.max(s0, h[0]), Math.min(s1, h[1]), Math.max(y0, h[2]), Math.min(y1, h[3])]).filter(h => h[1] - h[0] > 0.01 && h[3] - h[2] > 0.01), xs = [...new Set([s0, s1, ...H.flatMap(h => [h[0], h[1]])])].sort((p, q) => p - q);
      for (let i = 0; i + 1 < xs.length; i++) { const m = (xs[i] + xs[i + 1]) / 2, on = H.filter(h => m > h[0] && m < h[1]).sort((p, q) => p[2] - q[2]); let y = y0; for (const h of on) { F.wall(A, xs[i], xs[i + 1], d, y, h[2], k); y = h[3]; } F.wall(A, xs[i], xs[i + 1], d, y, y1, k); }
      const kd = k.clone().multiplyScalar(0.82);
      for (const [a0, a1, b0, b1] of H) {
        A.quad(F.P(a0, d, b0), F.P(a0, d - deep, b0), F.P(a0, d - deep, b1), F.P(a0, d, b1), kd); A.quad(F.P(a1, d - deep, b0), F.P(a1, d, b0), F.P(a1, d, b1), F.P(a1, d - deep, b1), kd);   // (its two sides, its head, its sill, each toward the opening)
        A.quad(F.P(a0, d - deep, b1), F.P(a1, d - deep, b1), F.P(a1, d, b1), F.P(a0, d, b1), kd); if (b0 > Y + 0.05) A.quad(F.P(a0, d, b0), F.P(a1, d, b0), F.P(a1, d - deep, b0), F.P(a0, d - deep, b0), kd);
      }
    },
  };
  return F;
}

/* ── pictures ── */
/** small pavers in courses along the picture's width, three lengths and two depths of them, tan and grey, worn at the edges · 1.52 m square */
const paverTex = () => canvasTex(1024, 1024, (g, w, h) => {
  const R = rng(17), m = w / 1.52; g.fillStyle = '#6d645a'; g.fillRect(0, 0, w, h); let y = 0;
  for (const d of [0.15, 0.23, 0.15, 0.23, 0.15, 0.23, 0.15, 0.23]) {
    const L = []; let left = 1.52; while (left > 0.001) { let l = [0.15, 0.23, 0.23, 0.3][(R() * 4) | 0]; if (left - l < 0.14) l = left; L.push(l); left -= l; }
    const off = R() * 0.2; let x = off;
    for (const l of L) {
      const v = 0.95 + R() * 0.09, q = R(), c = q < 0.5 ? [170, 158, 143] : q < 0.8 ? [163, 153, 142] : q < 0.92 ? [172, 154, 140] : [154, 147, 140];
      for (const o of [0, -1.52]) {
        const X = (x + o) * m + 2.2, Z = y * m + 2.2, a = l * m - 4.4, b = d * m - 4.4, r = 9; g.fillStyle = `rgb(${c.map(k => Math.round(k * v)).join(',')})`; g.beginPath(); g.roundRect(X, Z, a, b, r); g.fill();
        const G = g.createLinearGradient(0, Z, 0, Z + b); G.addColorStop(0, 'rgba(255,248,236,0.10)'); G.addColorStop(0.2, 'rgba(255,248,236,0)'); G.addColorStop(0.86, 'rgba(40,32,26,0)'); G.addColorStop(1, 'rgba(40,32,26,0.16)'); g.fillStyle = G; g.fill();
      }
      x += l;
    }
    y += d;
  }
  for (let i = 0; i < 9000; i++) { const s = R(); g.fillStyle = s < 0.5 ? `rgba(60,50,42,${(R() * 0.12).toFixed(3)})` : `rgba(255,247,232,${(R() * 0.09).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1 + R() * 3, 1 + R() * 3); }
}, { aniso: 8 });
/** panels of tan stone, 0.9 by 0.6 m, each its own shade, clouded · 1.8 m square */
const travertineTex = () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(29), m = w / 1.8; g.fillStyle = '#a58f70'; g.fillRect(0, 0, w, h);
  for (let r = 0; r < 3; r++) for (let c = -1; c < 3; c++) {
    const x = (c * 0.9 + (r % 2) * 0.45) * m + 1, y = r * 0.6 * m + 1, a = 0.9 * m - 2, b = 0.6 * m - 2, v = 0.92 + R() * 0.12; g.save(); g.beginPath(); g.rect(x, y, a, b); g.clip(); g.fillStyle = `rgb(${Math.round(205 * v)},${Math.round(183 * v)},${Math.round(150 * v)})`; g.fillRect(x, y, a, b);
    for (let k = 0; k < 26; k++) { g.fillStyle = R() < 0.5 ? `rgba(150,122,88,${(0.03 + R() * 0.08).toFixed(3)})` : `rgba(240,224,196,${(0.03 + R() * 0.1).toFixed(3)})`; g.beginPath(); g.ellipse(x + R() * a, y + R() * b, 20 + R() * 70, 3 + R() * 12, (R() - 0.5) * 0.3, 0, 7); g.fill(); } g.restore();
  }
}, { aniso: 4 });
/** what a pane of the rows shows from outside by day · one pane */
const paneTex = lit => canvasTex(128, 256, (g, w, h) => {
  const R = rng(lit ? 63 : 61), G = g.createLinearGradient(0, 0, 0, h); (lit ? [[0, '#f0d6a2'], [0.45, '#d2ac70'], [1, '#6f5838']] : [[0, '#86a0ae'], [0.3, '#40525d'], [1, '#1f292f']]).forEach(q => G.addColorStop(...q)); g.fillStyle = G; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 11; i++) { g.fillStyle = lit ? `rgba(44,30,18,${(0.12 + R() * 0.3).toFixed(2)})` : `rgba(255,234,200,${(0.04 + R() * 0.09).toFixed(2)})`; g.fillRect(R() * w, h * (0.4 + R() * 0.45), 6 + R() * 28, 8 + R() * 36); }
  if (lit) for (let i = 0; i < 5; i++) { g.fillStyle = 'rgba(255,250,235,0.85)'; g.fillRect(R() * w, h * (0.03 + R() * 0.1), 14, 5); } else { g.fillStyle = 'rgba(255,255,255,0.09)'; g.beginPath(); g.moveTo(0, h * 0.08); g.lineTo(w * 0.55, 0); g.lineTo(w * 0.9, 0); g.lineTo(0, h * 0.42); g.fill(); }
});
/** steel mesh: diamonds with rounded holes · 0.12 m square (four by four of them) */
const meshTex = () => canvasTex(128, 128, (g, w) => { g.clearRect(0, 0, w, w); g.strokeStyle = '#ffffff'; g.lineWidth = 9; const s = w / 4; for (let i = -4; i <= 8; i++) for (const k of [-1, 1]) { g.beginPath(); g.moveTo(i * s, k > 0 ? 0 : w); g.lineTo(i * s + w, k > 0 ? w : 0); g.stroke(); } }, { aniso: 4 });
/** names in plain letters: a cell for each on its own ground (none: the letters alone) */
function nameSheet(list) {
  const rows = Math.ceil(list.length / 2), W = 1024, H = rows * 128, cell = new Map();
  const tex = canvasTex(W, H, (g, w, h) => { g.clearRect(0, 0, w, h); list.forEach(({ key, words, ground, ink }, i) => {
    const x = (i % 2) * 512, y = Math.floor(i / 2) * 128; cell.set(key, [(x + 5) / w, 1 - (y + 123) / h, (x + 507) / w, 1 - (y + 5) / h]); if (ground) { g.fillStyle = ground; g.fillRect(x, y, 512, 128); }
    g.fillStyle = ink; g.textAlign = 'center'; g.textBaseline = 'middle'; let px = 78; g.font = `700 ${px}px "Be Vietnam Pro", Arial, sans-serif`; while (px > 20 && g.measureText(words).width > 470) { px -= 2; g.font = `700 ${px}px "Be Vietnam Pro", Arial, sans-serif`; } g.fillText(words, x + 256, y + 68); });
  }, { repeat: false, aniso: 8 });
  return { tex, uv: k => { const c = cell.get(k); return c ? [c[0], c[1], c[2], c[1], c[2], c[3], c[0], c[3]] : null; } };
}

export function buildEdge({ scene, shared, ctx }) {
  const R = rng(23), solids = shared ? shared.solids : [], solid = (x0, z0, x1, z1, y0 = 0, y1 = 3) => solids.push({ x0: Math.min(x0, x1), x1: Math.max(x0, x1), y0, y1, z0: Math.min(z0, z1), z1: Math.max(z0, z1) });
  const over = (m, f) => { m.polygonOffset = true; m.polygonOffsetFactor = f; m.polygonOffsetUnits = f; return m; };
  const M = E.main, W = E.row, Q = E.court, N = E.park;
  const names = []; const name = (words, ground, ink) => { const key = words + '|' + (ground || '') + '|' + ink; if (!names.some(n => n.key === key)) names.push({ key, words, ground, ink }); return key; };
  for (const b of M.boards) b.key = name(b.words, b.ground, b.ink); for (const b of W.names) b.key = name(b.words, null, b.ink); for (const f of E.frames.list) if (f.board) f.board.key = name(f.board.words, f.board.ground, f.board.ink);
  const POST = [['#f0ece2', '#2f3a34'], ['#2a2d31', '#f0ece2'], ['#e8e4da', '#7a2f28'], ['#38543f', '#f0ece2'], ['#f0ece2', '#23262a']]; for (const b of [Q.boards.maple, Q.boards.douglas]) { let i = 0; b.keys = b.rows.map(r => r[2].map(w => name(w, ...POST[i++ % 5]))); }
  const sheet = nameSheet(names);

  const paverM = over(new THREE.MeshStandardMaterial({ map: paverTex(), vertexColors: true, roughness: 0.94 }), -2), bandM = over(new THREE.MeshStandardMaterial({ map: slabTex('#c9bfae', 9, false), vertexColors: true, roughness: 0.92 }), -4);
  const plainM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85 }), stoneM = new THREE.MeshStandardMaterial({ map: travertineTex(), vertexColors: true, roughness: 0.88 }), metalM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.5, metalness: 0.35 });
  const glassM = new THREE.MeshStandardMaterial({ map: paneTex(false), emissiveMap: paneTex(true), emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.14, metalness: 0.4 }), clearM = new THREE.MeshStandardMaterial({ color: '#cfe3df', transparent: true, opacity: 0.26, roughness: 0.08, metalness: 0.2, depthWrite: false });
  const lampM = new THREE.MeshStandardMaterial({ color: '#f4f0e6', emissive: '#ffe2b2', emissiveIntensity: 0.12, roughness: 0.4 }), signM = new THREE.MeshStandardMaterial({ map: sheet.tex, emissiveMap: sheet.tex, emissive: '#ffffff', emissiveIntensity: 0, roughness: 0.6 }), letterM = new THREE.MeshStandardMaterial({ map: sheet.tex, transparent: true, alphaTest: 0.04, depthWrite: false, roughness: 0.6 });
  const meshM = new THREE.MeshStandardMaterial({ map: meshTex(), alphaTest: 0.35, vertexColors: true, roughness: 0.55, metalness: 0.3, side: THREE.DoubleSide }), clothM = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, side: THREE.DoubleSide }), barkM = new THREE.MeshStandardMaterial({ map: barkTex(), vertexColors: true, roughness: 0.97 });
  const paintM = over(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.85, side: THREE.DoubleSide }), -5);
  const paver = Acc(1.52), band = Acc(2.4), plain = Acc(1), stone = Acc(1.8), metal = Acc(1), glass = Acc(1), clear = Acc(1), lamp = Acc(1), signs = Acc(1), letters = Acc(1), mesh = Acc(0.12), cloth = Acc(1), bark = Acc(1.6), paint = Acc(1), fine = Acc(1), dull = Acc(1), green = Acc(3);
  const plants = [], greenM = over(X.lawn().clone(), -2);

  /* ── the ground ── */
  const flat = (A, x0, z0, x1, z1, y, k, uv) => A.quad([x0, y, z1], [x1, y, z1], [x1, y, z0], [x0, y, z0], k, uv), turned = (x0, z0, x1, z1) => [z1 / 1.52, x0 / 1.52, z1 / 1.52, x1 / 1.52, z0 / 1.52, x1 / 1.52, z0 / 1.52, x0 / 1.52];
  const KX = E.kerb, fields = [[KX, -557.3, M.x0, -498.4], [M.x0, -500.5, 1066.3, -498.4], [M.x1, -504.4, 1066.3, -500.5], [999.6, -500.3, KX, -495.4], [KX, -498.4, 1043.5, -495.4], [1043.5, -498.4, 1066.3, -476.2], [1042.6, -495.4, 1043.5, -476.2], [1043.0, -476.2, 1048.7, -474.3], [1066.3, -494.05, 1068.7, -492.9]];
  for (const [x0, z0, x1, z1] of fields) { const along = x1 <= M.x0 + 0.1 && z1 - z0 > 20 || x1 - x0 < 1.2; flat(paver, x0, z0, x1, z1, Y, WHITE, along ? turned(x0, z0, x1, z1) : undefined); }
  flat(paver, 1043.55, -497.7, 1045.23, -477.0, Y + 0.002, WHITE, turned(1043.55, -497.7, 1045.23, -477.0));                                                 // (by the south row the courses run the other way: IMG_6759)
  for (const [x0, z0, x1, z1] of Q.bands.list) flat(band, x0, z0, x1, z1, Y + 0.004, WHITE);
  flat(band, KX, -557.3, KX + 0.5, -498.4, Y + 0.003, C('#e2c79e')); flat(band, 999.6, -500.3, KX + 0.5, -499.8, Y + 0.003, C('#e2c79e')); flat(band, 1042.7, -490.8, 1043.55, -479.9, Y + 0.003, WHITE); flat(band, 1043.3, -497.7, 1043.55, -490.8, Y + 0.003, WHITE); flat(band, 1067.4, -494.9, 1068.7, -479.6, Y + 0.002, WHITE); flat(band, 1067.6, -480.4, 1069.6, -476.0, Y + 0.001, WHITE);
  { const k = C('#d8d2c4'), drop = (a, b) => band.quad([a[0], LOT - 0.06, a[1]], [b[0], LOT - 0.06, b[1]], [b[0], Y + 0.004, b[1]], [a[0], Y + 0.004, a[1]], k);   // the kerb's face, toward the car park
    drop([KX, -557.3], [KX, -500.3]); drop([KX, -500.3], [999.6, -500.3]); drop([999.6, -500.3], [999.6, -495.4]); drop([1066.3, -557.3], [KX, -557.3]); }
  for (const [x0, z0, x1, z1] of E.maple.cover) flat(green, x0, z0, x1, z1, -0.04, WHITE);

  /* ── glass in a front: lights between bars of pale aluminium, a rail over the doors' heads ── */
  const glaze = (F, s0, s1, y0, y1, d, o = {}) => {
    const k = o.k || FRAME, n = Math.max(1, Math.round((s1 - s0) / (o.light || 1.35))), w = (s1 - s0) / n, t = o.rail ?? 2.5, r = 0.035;
    for (let i = 0; i < n; i++) { const a = s0 + i * w, b = a + w; if (y1 > t + 0.2 && y0 < t) { F.wall(glass, a, b, d, y0, t, WHITE, [0, 0, 1, 0, 1, 1, 0, 1]); F.wall(glass, a, b, d, t, y1, WHITE, [0, 0.72, 1, 0.72, 1, 1, 0, 1]); } else F.wall(glass, a, b, d, y0, y1, WHITE, [0, 0, 1, 0, 1, 1, 0, 1]); }
    for (let i = 0; i <= n; i++) { const a = Math.min(s1 - r, Math.max(s0 + r, s0 + i * w)); F.box(fine, a - r, d - 0.02, y0, a + r, d + 0.05, y1, k, 'yY'); }
    for (const y of [y0 + 0.05, ...(y1 > t + 0.2 && y0 < t ? [t] : []), y1 - 0.04]) F.box(fine, s0, d - 0.02, y - 0.045, s1, d + 0.05, y + 0.045, k);
    if (o.door != null) { const a = s0 + o.door * w; F.box(fine, a + 0.06, d + 0.05, Y, a + 0.13, d + 0.075, t - 0.04, k); F.box(fine, a + w - 0.13, d + 0.05, Y, a + w - 0.06, d + 0.075, t - 0.04, k); F.box(fine, a + 0.1, d + 0.05, 1.0, a + w - 0.1, d + 0.1, 1.05, STEEL); }
  };
  /** a front of the two rows between its dark ends: piers of stone, glass between, the canopy, the awnings, the stone and the white wall over them, the rail */
  const front = (F, a, b, piers, o) => {
    const P = piers.map(p => F.span(...p)).sort((p, q) => p[0] - q[0]), bays = []; let s = a; for (const p of P) { if (p[0] - s > 0.6) bays.push([s, p[0]]); s = p[1]; } if (b - s > 0.6) bays.push([s, b]);
    F.holed(stone, a, b, Y - 0.05, o.stone, WHITE, bays.map(q => [q[0], q[1], 0, 3.72]), 0.22);
    F.wall(plain, a, b, 0, o.stone, o.white, CREAM); F.box(plain, a, -0.3, o.white - 0.05, b, 0.04, o.white, C('#dcd7cb'));
    F.box(metal, a, 0, o.canopy[0], b, 0.95, o.canopy[1], C('#a9adae')); F.box(metal, a, 0.86, o.canopy[0] - 0.06, b, 0.98, o.canopy[1] + 0.03, C('#c2c5c5'));
    bays.forEach((q, i) => { glaze(F, q[0], q[1], Y, 3.72, -0.2, { door: i % 2 ? 1 : 0, k: C('#6f757a') });
      const s0 = q[0] - 0.2, s1 = q[1] + 0.2, y0 = 3.03, y1 = 3.62, d = 1.9, u = dk('#b4674b', 0.62); cloth.quad(F.P(s0, d, y0), F.P(s1, d, y0), F.P(s1, 0.05, y1), F.P(s0, 0.05, y1), AWN); F.wall(cloth, s0, s1, d, y0 - 0.13, y0, AWN); cloth.quad(F.P(s0, 0.05, y1 - 0.02), F.P(s1, 0.05, y1 - 0.02), F.P(s1, d, y0 - 0.01), F.P(s0, d, y0 - 0.01), u);
      for (const e of [s0 + 0.03, (s0 + s1) / 2, s1 - 0.03]) { fine.bar(F.P(e, d - 0.02, y0 - 0.02), F.P(e, 0.05, y1 - 0.06), 0.035, FRAME); fine.bar(F.P(e, d - 0.02, y0 - 0.04), F.P(e, 0.02, y0 - 0.04), 0.03, FRAME); } });
    rail(F, a, b, o.white, o.rail);
  };
  /** the rail on the roof's edge: posts of rust, two bars, mesh between that is no more than a haze from below */
  const rail = (F, a, b, y0, y1) => { const n = Math.max(1, Math.round((b - a) / 2.35)), w = (b - a) / n; for (let i = 0; i <= n; i++) { const s = a + i * w; F.box(fine, s - 0.035, -0.14, y0, s + 0.035, -0.07, y1, RUST, 'y'); } F.box(fine, a, -0.14, y1 - 0.06, b, -0.07, y1, RUST); F.box(fine, a, -0.14, y0 + 0.04, b, -0.07, y0 + 0.09, RUST); F.wall(mesh, a, b, -0.105, y0 + 0.09, y1 - 0.06, C('#7d7fa0')); };
  const roof = (x0, z0, x1, z1, y, k = C('#b9b6ac')) => flat(plain, x0, z0, x1, z1, y, k);
  /** a dark end: walls in panels, its glass where the pictures have it, a flat roof behind its parapet */
  const tower = (x0, z0, x1, z1, top, colour, o = {}) => {
    const k = C(colour), line = dk(colour, 0.62);
    for (const side of 'nsew') {
      if ((o.skip || '').includes(side)) continue; const F = side === 'n' ? face('n', x0, x1, z0) : side === 's' ? face('s', x0, x1, z1) : side === 'e' ? face('e', z0, z1, x1) : face('w', z0, z1, x0), hs = ((o.glass || {})[side] || []).map(g => [...F.span(g[0], g[1]), g[2], g[3]]);
      F.holed(plain, 0, F.L, Y - 0.05, top, k, hs, 0.16); for (const h of hs) glaze(F, h[0], h[1], Math.max(h[2], Y), h[3], -0.14, { rail: h[4] ?? 2.75 });
      for (let y = 0.95; y < top - 0.2; y += 0.9) { let s = 0; for (const h of [...hs.filter(q => y > q[2] && y < q[3]).sort((p, q) => p[0] - q[0]), [F.L, F.L]]) { if (h[0] - s > 0.05) F.box(plain, s, 0, y - 0.012, h[0], 0.004, y + 0.012, line); s = h[1]; } }
      F.box(plain, -0.03, -0.25, top - 0.06, F.L + 0.03, 0.03, top, dk(colour, 0.85));
    }
    roof(x0 + 0.1, z0 + 0.1, x1 - 0.1, z1 - 0.1, top - 0.45);
  };

  /* ── the main row ── */
  { const S = M.south, T = M.north, F = face('w', T.z1, S.z0, M.x0);
    front(F, 0, F.L, M.piers, M);
    for (const b of M.boards) { const [p, q] = F.span(...b.z); F.box(metal, p, 0.01, b.y[0], q, 0.14, b.y[1], C(b.ground)); F.wall(signs, p + 0.03, q - 0.03, 0.145, b.y[0] + 0.03, b.y[1] - 0.03, WHITE, sheet.uv(b.key)); }
    tower(S.x0, S.z0, S.x1, S.z1, S.top, S.colour, { glass: { s: [[1046.65, 1050.7, 0.3, 4.4]], w: [[-505.4, -500.9, 0, 3.7]] } });
    tower(S.block, S.east, M.x1, M.z1, S.top, S.colour, { glass: { s: [[S.block + 0.6, S.block + 3.6, 0.3, 4.4], [1059.2, 1063.4, 0.3, 4.4]], e: [[-506.2, -501.8, 2.0, 4.5], [-511.8, -507.4, 2.0, 4.5]] } });
    tower(T.x0, T.z0, T.x1, T.z1, T.top, T.colour, { glass: { w: [[-554.4, -551.0, 0, 3.7], [-547.6, -544.2, 0, 3.7]] } });
    const G = face('e', M.z0, S.east, M.x1), D = M.east, hs = D.windows.filter(q => q[1] < S.east).map(q => [...G.span(...q), D.sill, D.head]), [t0, t1] = G.span(...D.stone);
    G.holed(plain, 0, G.L, Y - 0.05, M.white, CREAM, hs, 0.16); for (const h of hs) glaze(G, h[0], h[1], h[2], h[3], -0.14, {}); G.box(stone, Math.max(0, t0), 0, 0, Math.min(G.L, t1), 0.06, 5.9, WHITE, 'y'); G.box(metal, 0, 0, D.strip[0], G.L, 0.3, D.strip[1], C('#cfd0cc')); rail(G, 0, G.L, M.white, M.rail);
    const H = face('n', T.x1, M.x1, M.z0); H.wall(plain, 0, H.L, 0, Y - 0.05, M.white, CREAM); roof(M.x0 + 0.1, M.z0 + 0.1, M.x1 - 0.1, S.east, M.white - 0.5); roof(M.x0 + 0.1, S.east, S.block, S.z0, M.white - 0.5); { const q = face('s', M.x0, S.block, M.z1); q.wall(plain, S.x1 - M.x0, q.L, 0, Y - 0.05, S.top, C(S.colour)); }
    solid(M.x0, M.z0, M.x1, M.z1, 0, 7); solid(S.x0, S.z0, S.x1, S.z1, 0, 8); solid(T.x0, T.z0, T.x1, T.z1, 0, 8); }

  /* ── the south row ── */
  { const T = W.tower, K = W.corner, B = W.west, F = face('n', B.x1, T.x0, W.z0);
    front(F, 0, F.L, W.piers, W); const [c0, c1] = F.span(1032.55, T.x0); F.box(plain, c0, 0, W.canopy[1], c1, 0.02, W.stone + 0.01, CREAM, 'yY');                       // (from there to the tower the white wall comes down to the canopy)
    for (const b of W.names) { const [p, q] = F.span(...b.x); F.wall(letters, p, q, 0.05, b.y[0], b.y[1], WHITE, sheet.uv(b.key)); }
    tower(T.x0, T.z0, T.x1, T.z1, T.top, T.colour, { glass: { e: [[...T.window, 0, T.head, 2.77]], n: [[1037.7, 1042.5, 0, 3.4]] } });
    tower(B.x0, B.z0, B.x1, B.z1, B.top, B.colour, { glass: { n: [[1003.2, 1010.4, 0, 3.9], [1011.2, 1012.7, 0, 2.6]], w: [[-495.8, -491.6, 0, 3.9]] } });
    /* its east side: stone below, white above, two deep niches with a tall window in each */
    const G = face('e', T.z1, K.z0, W.x1), nh = W.niches.map(q => [...G.span(...q), 0, W.niche]); G.holed(stone, 0, G.L, Y - 0.05, 5.15, WHITE, nh, 0.5); G.wall(plain, 0, G.L, -0.04, 5.15, 6.65, CREAM); G.box(plain, 0, -0.3, 6.6, G.L, 0, 6.65, C('#dcd7cb'));
    for (const h of nh) { G.wall(stone, h[0], h[1], -0.5, Y, h[3], C('#cfc6ba')); const m = h[0] + (h[1] - h[0]) * 0.28; G.wall(glass, m - 0.55, m + 0.55, -0.48, Y, 3.0, WHITE, [0, 0, 1, 0, 1, 1, 0, 1]); G.wall(glass, m - 0.55, m + 0.55, -0.48, 3.0, h[3], WHITE, [0, 0.7, 1, 0.7, 1, 1, 0, 1]); for (const e of [m - 0.55, m + 0.55]) G.box(fine, e - 0.04, -0.5, Y, e + 0.04, -0.43, h[3], FRAME); G.box(fine, m - 0.55, -0.5, 2.96, m + 0.55, -0.43, 3.14, FRAME); }
    tower(K.x0, W.z1 - 3.2, W.x1 - 0.1, W.z1, K.top, K.colour, { skip: 'nw', glass: { s: [[1032.6, 1036.9, 0, 3.4], [1038.6, 1041.8, 0, 3.4]] } });
    plain.quad([W.x1 - 0.1, 6.2, W.z1 - 3.2], [K.x0, 6.2, W.z1 - 3.2], [K.x0, K.top, W.z1 - 3.2], [W.x1 - 0.1, K.top, W.z1 - 3.2], C(K.colour)); plain.quad([K.x0, 6.2, W.z1 - 3.2], [K.x0, 6.2, W.z1], [K.x0, K.top, W.z1], [K.x0, K.top, W.z1 - 3.2], C(K.colour));
    const S = face('s', W.x0, K.x0, W.z1), sh = [[1004.0, 1008.0], [1010.5, 1014.5], [1017.0, 1021.0], [1023.5, 1027.5]].map(q => [...S.span(...q), 0, 3.4]); S.holed(stone, 0, S.L, Y - 0.05, W.stone, WHITE, sh, 0.2); S.wall(plain, 0, S.L, 0, W.stone, W.white, CREAM); for (const h of sh) glaze(S, h[0], h[1], Y, h[3], -0.18, { door: 1 }); rail(S, 0, S.L, W.white, W.rail);
    const V = face('w', B.z1, W.z1, W.x0); V.wall(stone, 0, V.L, 0, Y - 0.05, W.stone, WHITE); V.wall(plain, 0, V.L, 0, W.stone, W.white, CREAM); roof(W.x0 + 0.1, W.z0 + 0.1, W.x1 - 0.1, W.z1 - 0.1, W.white - 0.5);
    solid(W.x0, W.z0, W.x1, W.z1, 0, 7); solid(T.x0, T.z0, T.x1, T.z1, 0, 8); solid(B.x0, B.z0, B.x1, B.z1, 0, 8); }

  /* ── the racks of rust steel on the dark ends, a name in each ── */
  for (const f of E.frames.list) {
    const F = face(f.face, f.a, f.b, f.line), [y0, y1] = f.y, w = 0.12, n = f.bars, back = { w: 0.6, s: 0.6, e: 0.55, n: 0.55 }[f.face];
    for (let i = 0; i <= n; i++) { const s = Math.min(F.L - w / 2, Math.max(w / 2, F.L * i / n)); F.box(metal, s - w / 2, -w / 2, y0, s + w / 2, w / 2, y1, RUST); if (i === 0 || i === n) for (const y of [y0 + 0.06, y1 - 0.06]) F.box(metal, s - 0.05, -back, y - 0.05, s + 0.05, 0, y + 0.05, RUST); }
    for (const y of [y0 + 0.06, y0 + (y1 - y0) * 0.34, y1 - 0.06]) F.box(metal, 0, -w / 2, y - 0.06, F.L, w / 2, y + 0.06, RUST);
    if (f.board) { const [p, q] = F.span(f.board.a, f.board.b); F.box(metal, p, 0.02, f.board.y[0], q, 0.2, f.board.y[1], C(f.board.ground)); F.wall(signs, p + 0.04, q - 0.04, 0.205, f.board.y[0] + 0.04, f.board.y[1] - 0.04, WHITE, sheet.uv(f.board.key)); }
  }

  /* ── the planter: a seat's height of blue wall with its cap, a mound of bark, the olives, what grows under them ── */
  const P = Q.planter;
  { const b = C(P.blue), c = C(P.cap), t = P.wall; for (const [x0, z0, x1, z1] of [[P.x0, P.z0, P.x1, P.z0 + t], [P.x0, P.z1 - t, P.x1, P.z1], [P.x0, P.z0 + t, P.x0 + t, P.z1 - t], [P.x1 - t, P.z0 + t, P.x1, P.z1 - t]]) { plain.box(x0, 0, z0, x1, P.h - 0.07, z1, b, 'yY'); plain.box(x0 - 0.02, P.h - 0.07, z0 - 0.02, x1 + 0.02, P.h, z1 + 0.02, c, 'y'); }
    for (let i = 1; i < 4; i++) { const x = P.x0 + (P.x1 - P.x0) * i / 4, z = P.z0 + (P.z1 - P.z0) * i / 4; for (const [a, d, e, f] of [[x - 0.012, P.z0 - 0.003, x + 0.012, P.z0], [x - 0.012, P.z1, x + 0.012, P.z1 + 0.003], [P.x0 - 0.003, z - 0.012, P.x0, z + 0.012], [P.x1, z - 0.012, P.x1 + 0.003, z + 0.012]]) plain.box(a, 0, d, e, P.h - 0.07, f, dk(P.blue, 0.6)); }
    const x0 = P.x0 + t, x1 = P.x1 - t, z0 = P.z0 + t, z1 = P.z1 - t, n = 9, top = (u, v) => P.h - 0.09 + (P.mound - P.h + 0.09) * Math.pow(Math.sin(Math.PI * Math.min(1, Math.max(0, u))) * Math.sin(Math.PI * Math.min(1, Math.max(0, v))), 0.55) + (u > 0 && u < 1 && v > 0 && v < 1 ? (Math.sin(u * 23 + v * 9) + Math.sin(v * 31 - u * 7)) * 0.018 : 0);
    const at = (i, j) => { const u = i / n, v = j / n; return [x0 + (x1 - x0) * u, top(u, v), z0 + (z1 - z0) * v]; }; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) bark.quad(at(i, j + 1), at(i + 1, j + 1), at(i + 1, j), at(i, j), WHITE);
    P.top = (x, z) => top((x - x0) / (x1 - x0), (z - z0) / (z1 - z0)); solid(P.x0, P.z0, P.x1, P.z1, 0, 0.9); }
  const leaves = []; for (const o of Q.olives) { const t = oliveAt({ ...o, h: o.h - 0.65, low: o.low - 0.65, at: [o.at[0], 0.66, o.at[1]] }); plants.push(t.wood); leaves.push(t.leaves); }
  /** strap leaves from one root: n of them, l long, each bending over (a rosette; `up`: how steeply they stand) */
  const straps = (x, y, z, n, l, w, up, k, tip = k) => { for (let i = 0; i < n; i++) { const a = i / n * 6.2832 + R() * 0.7, e = up * (0.8 + R() * 0.4), L = l * (0.75 + R() * 0.4), c = Math.cos(a), s = Math.sin(a), hw = w / 2, p = (t, q) => { const o = L * t * Math.cos(e) * (1 + 0.25 * t), hy = L * (t * Math.sin(e) - 0.42 * t * t * Math.cos(e)); return [x + c * o - s * q, y + Math.max(0.01, hy), z + s * o + c * q]; }; const v = 0.8 + R() * 0.35, k0 = k.clone().multiplyScalar(v * 0.8), k1 = k.clone().lerp(tip, 0.5).multiplyScalar(v), k2 = tip.clone().multiplyScalar(v); cloth.quad(p(0, -hw * 0.6), p(0, hw * 0.6), p(0.45, hw), p(0.45, -hw), k0); cloth.quad(p(0.45, -hw), p(0.45, hw), p(0.8, hw * 0.7), p(0.8, -hw * 0.7), k1); cloth.tri(p(0.8, -hw * 0.7), p(0.8, hw * 0.7), p(1, 0), k2); } };
  { const grow = [], GREY = C('#8f9b78'), GRN = C('#5f7a45'), ORG = C('#c9622f');
    for (let k = 0; k < 46; k++) { const u = 0.07 + R() * 0.86, v = 0.07 + R() * 0.86, x = P.x0 + (P.x1 - P.x0) * u, z = P.z0 + (P.z1 - P.z0) * v; if (Q.olives.some(o => Math.hypot(o.at[0] - x, o.at[1] - z) < 0.6) || grow.some(g => Math.hypot(g[0] - x, g[1] - z) < 0.42)) continue; grow.push([x, z]); const y = P.top(x, z) - 0.02, q = R(), rim = Math.min(u, v, 1 - u, 1 - v) < 0.2;
      if (rim && q < 0.5) plants.push(shrubAt({ r: 0.16 + R() * 0.1, seed: 700 + k, at: [x, y, z], tint: ['#a83a34', '#b8483c', '#93a08c', '#a83a34'][(R() * 4) | 0], cards: 9 })); else if (q < 0.75) straps(x, y, z, 11, 0.42, 0.055, 0.85, GREY, C('#b3b48c')); else if (q < 0.9) straps(x, y, z, 14, 0.4, 0.035, 1.15, GRN, ORG); else straps(x, y, z, 16, 0.55, 0.03, 1.05, GRN); } }

  /* ── the four columns: square steel turned a quarter toward the court, a lantern of glass from breast height up with a tube of light in it ── */
  const column = (x, z, a, h = Q.columns.h, w = Q.columns.w, [g0, g1] = Q.columns.glass) => {
    const c = Math.cos(a), s = Math.sin(a), at = (u, v, y) => [x + u * c - v * s, y, z + u * s + v * c], r = w / 2, k = STEEL, sides = [[[-r, r], [r, r]], [[r, r], [r, -r]], [[r, -r], [-r, -r]], [[-r, -r], [-r, r]]];
    const ring = (A, y0, y1, kk) => { for (const [p, q] of sides) A.quad(at(...p, y0), at(...q, y0), at(...q, y1), at(...p, y1), kk); };
    ring(metal, 0, g0, k); ring(metal, g1, h, k); metal.quad(at(-r, r, h), at(r, r, h), at(r, -r, h), at(-r, -r, h), k); metal.quad(at(-r, r, g0), at(r, r, g0), at(r, -r, g0), at(-r, -r, g0), dk('#b4b8b9', 0.7)); metal.quad(at(-r, -r, g1), at(r, -r, g1), at(r, r, g1), at(-r, r, g1), dk('#b4b8b9', 0.7));
    const j = 0.085; for (const [p, q] of sides) for (const [t0, t1] of [[0, j / w], [1 - j / w, 1]]) { const m = (t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]; metal.quad(at(...m(t0), g0), at(...m(t1), g0), at(...m(t1), g1), at(...m(t0), g1), k); metal.quad(at(...m(t1), g0), at(...m(t0), g0), at(...m(t0), g1), at(...m(t1), g1), dk('#b4b8b9', 0.75)); }
    for (const [p, q] of sides) { const f = 0.97; clear.quad(at(p[0] * f, p[1] * f, g0), at(q[0] * f, q[1] * f, g0), at(q[0] * f, q[1] * f, g1), at(p[0] * f, p[1] * f, g1), WHITE); }
    lamp.post(x, z, 0.035, 0.035, g0 + 0.05, g1 - 0.24, WHITE, 8, false); lamp.post(x, z, 0.085, 0.085, g1 - 0.24, g1 - 0.02, C('#ffe9c4'), 10); solid(x - r * 1.2, z - r * 1.2, x + r * 1.2, z + r * 1.2, 0, 3);
  };
  for (const [x, z] of Q.columns.at) column(x, z, Math.PI / 4); for (const [x, z] of N.columns) column(x, z, 0);

  /* ── bins of pressed tan stone, waisted, a white bag over the rim ── */
  for (const [x, z] of Q.bins) { const k = C('#c7a579'); let was = null; for (const [r, y] of [[0.345, 0], [0.3, 0.3], [0.285, 0.55], [0.3, 0.8], [0.315, 0.95]]) { if (was) dull.post(x, z, was[0], r, was[1], y, k, 14, false); was = [r, y]; } dull.post(x, z, 0.325, 0.32, 0.88, 0.97, C('#e9e9e6'), 14, false); dull.post(x, z, 0.32, 0.25, 0.97, 0.985, C('#dfdfdc'), 14, false); dull.post(x, z, 0.255, 0.255, 0.96, 0.972, C('#4a4640'), 12); solid(x - 0.3, z - 0.3, x + 0.3, z + 0.3, 0, 1); }
  /* ── the tables: a round top of steel mesh in a rolled rim, four bent legs; the chairs: slats, arms ── */
  const TOP = 0.735, NAVY = C('#3d4654'), table = ([x, z]) => {
    const r = 0.455, n = 28; for (let i = 0; i < n; i++) { const a = i / n * 6.2832, b = (i + 1) / n * 6.2832, p = [x + Math.cos(a) * r, z - Math.sin(a) * r], q = [x + Math.cos(b) * r, z - Math.sin(b) * r]; mesh.tri([x, Y + TOP, z], [p[0], Y + TOP, p[1]], [q[0], Y + TOP, q[1]], NAVY); const e = (t, k, y) => [x + Math.cos(t) * (r + k), Y + TOP + y, z - Math.sin(t) * (r + k)]; for (const [k0, y0, k1, y1] of [[0.018, -0.026, 0.018, -0.002], [0.018, -0.002, 0.006, 0.009], [0.006, 0.009, -0.014, 0.006], [-0.014, 0.006, -0.014, -0.022], [-0.014, -0.022, 0.018, -0.026]]) fine.quad(e(a, k0, y0), e(b, k0, y0), e(b, k1, y1), e(a, k1, y1), NAVY); }   // (the rim: a rolled edge, whole all the way round)
   
    for (let i = 0; i < 4; i++) { const a = i * Math.PI / 2 + 0.5, c = Math.cos(a), s = Math.sin(a), J = [[0.33, TOP - 0.02], [0.17, TOP - 0.1], [0.065, TOP - 0.2], [0.065, 0.4], [0.16, 0.3], [0.33, 0.13], [0.365, 0.0]].map(([d, y]) => [x + c * d, Y + y, z + s * d]); for (let j = 0; j + 1 < J.length; j++) fine.bar(J[j], J[j + 1], 0.03, NAVY); }
    solid(x - 0.4, z - 0.4, x + 0.4, z + 0.4, 0, 0.76);
  };
  const GREY = C('#4a4f55'), chair = ([x, z, h]) => {                              // h: the way he who sits in it looks, degrees clockwise from north
    const a = rad(h), f = [Math.sin(a), -Math.cos(a)], r = [Math.cos(a), Math.sin(a)], p = (u, v, y) => [x + r[0] * u + f[0] * v, Y + y, z + r[1] * u + f[1] * v], b = (q, w, t = 0.024) => fine.bar(q, w, t, GREY);
    for (const s of [-0.26, 0.26]) { b(p(s, 0.22, 0), p(s, 0.2, 0.64)); b(p(s, 0.2, 0.64), p(s, -0.2, 0.66)); b(p(s, -0.2, 0.66), p(s * 0.9, -0.24, 0.44)); b(p(s * 0.92, -0.32, 0), p(s * 0.92, -0.2, 0.44)); b(p(s * 0.92, -0.2, 0.44), p(s * 0.88, -0.29, 0.86)); }
    for (let i = 0; i < 6; i++) { const v = 0.2 - i * 0.078; fine.quad(p(-0.25, v - 0.028, 0.445), p(0.25, v - 0.028, 0.445), p(0.25, v + 0.028, 0.445), p(-0.25, v + 0.028, 0.445), GREY); fine.quad(p(-0.25, v + 0.028, 0.44), p(0.25, v + 0.028, 0.44), p(0.25, v - 0.028, 0.44), p(-0.25, v - 0.028, 0.44), GREY); }
    for (let i = 0; i < 5; i++) { const y = 0.52 + i * 0.075, v = -0.215 - i * 0.0165; for (const u of [-0.235, 0.235]) fine.quad(p(u, v, y), p(-u, v, y), p(-u, v - 0.008, y + 0.045), p(u, v - 0.008, y + 0.045), GREY); }
    solid(x - 0.24, z - 0.24, x + 0.24, z + 0.24, 0, 0.8);
  };
  Q.tables.forEach(table); N.tables.forEach(table); Q.chairs.forEach(chair); for (const [x, z] of N.tables) { chair([x, z - 0.75, 180]); chair([x, z + 0.75, 0]); }
  /* ── the umbrellas: eight ribs, a cloth with a small one over its middle, a round foot of iron ── */
  for (const u of Q.umbrellas) { const [x, z] = u.at, { apex, edge, r } = Q.umbrella, k = C(u.colour), kd = dk(u.colour, 0.6), n = 8, at = (i, d, y) => { const a = (i + 0.5) / n * 6.2832; return [x + Math.cos(a) * d, y, z - Math.sin(a) * d]; };
    for (let i = 0; i < n; i++) { cloth.quad(at(i, r, edge), at(i + 1, r, edge), at(i + 1, 0.3, apex - 0.1), at(i, 0.3, apex - 0.1), i % 2 ? k : dk(u.colour, 0.93)); cloth.quad(at(i, r, edge - 0.09), at(i + 1, r, edge - 0.09), at(i + 1, r, edge), at(i, r, edge), k); cloth.quad(at(i, 0.45, apex - 0.09), at(i + 1, 0.45, apex - 0.09), at(i + 1, 0.02, apex), at(i, 0.02, apex), k); fine.bar(at(i, r - 0.03, edge - 0.02), at(i, 0.05, apex - 0.09), 0.02, kd); fine.bar(at(i, r * 0.5, (apex + edge) / 2 - 0.05), [x, edge - 0.28, z], 0.016, kd); }
    fine.post(x, z, 0.022, 0.022, Y, apex + 0.05, C('#2f3a36'), 8); fine.post(x, z, 0.28, 0.26, Y, Y + 0.06, C('#23282a'), 16); fine.post(x, z, 0.07, 0.05, Y + 0.06, Y + 0.3, C('#23282a'), 8); solid(x - 0.2, z - 0.2, x + 0.2, z + 0.2, 0, 2.1); }
  for (const [x0, z0, x1, z1] of Q.benches) { const k = C('#cba36c'), lx = x1 - x0 > z1 - z0; plain.box(x0, 0.36, z0, x1, 0.47, z1, k); for (const t of [0.0, 1]) { const a = lx ? x0 + (x1 - x0 - 0.18) * t : x0, b = lx ? z0 : z0 + (z1 - z0 - 0.18) * t; plain.box(a, 0, b, lx ? a + 0.18 : x1, 0.36, lx ? z1 : b + 0.18, dk('#cba36c', 0.92), 'yY'); } solid(x0, z0, x1, z1, 0, 0.5); }
  /* ── the hedges ── */
  Q.hedges.list.forEach(([x0, z0, x1, z1, h], i) => { plants.push(hedgeBox({ x0, y0: 0, z0, x1, y1: h, z1, seed: 31 + i, tint: '#64813c' })); solid(x0, z0, x1, z1, 0, h); });
  E.maple.hedges.forEach(([x0, z0, x1, z1, h], i) => { plants.push(hedgeBox({ x0, y0: -0.1, z0, x1, y1: h, z1, seed: 61 + i, tint: '#55742f' })); solid(x0, z0, x1, z1, 0, h); });
  E.maple.trees.forEach(([x, z], i) => plants.push(treeAt('round', { h: 4.9 + (i % 3) * 0.3, r: 1.55 + (i % 2) * 0.15, seed: 820 + i, at: [x, 0.05, z], tint: '#5d7f3c' })));
  /* ── three racks for bicycles, arched, of green mesh ── */
  for (const [x, z] of Q.racks) { const k = C('#3f5648'), w = 0.2, l = 0.55, A = [[-l, 0], [-l, 0.55], [-l * 0.7, 0.72], [l * 0.7, 0.72], [l, 0.55], [l, 0]]; for (const s of [-w, w]) for (let i = 0; i + 1 < A.length; i++) fine.bar([x + s, Y + A[i][1], z + A[i][0]], [x + s, Y + A[i + 1][1], z + A[i + 1][0]], 0.04, k); for (let i = 0; i + 1 < A.length; i++) mesh.quad([x - w, Y + A[i][1], z + A[i][0]], [x + w, Y + A[i][1], z + A[i][0]], [x + w, Y + A[i + 1][1], z + A[i + 1][0]], [x - w, Y + A[i + 1][1], z + A[i + 1][0]], k); solid(x - 0.2, z - 0.5, x + 0.2, z + 0.5, 0, 0.75); }

  /* ── the two boards of names by the streets: a post of rust steel at one end, mesh behind, cabinets on both sides ── */
  const tall = B => {
    const [ax, az] = B.at, [bx, bz] = B.far, L = Math.hypot(bx - ax, bz - az), ux = (bx - ax) / L, uz = (bz - az) / L, nx = -uz, nz = ux, h = B.h, at = (t, o, y) => [ax + ux * t + nx * o, y, az + uz * t + nz * o];
    const slab = (A, t0, t1, o0, o1, y0, y1, k) => {                                   // (its corners taken the way Acc.box takes them: against the clock, north up)
      let q = [[t0, o0], [t1, o0], [t1, o1], [t0, o1]].map(([t, o]) => at(t, o, 0)); if (q.reduce((a, p, i) => { const n = q[(i + 1) % 4]; return a - p[0] * n[2] + n[0] * p[2]; }, 0) < 0) q = q.reverse(); const P = (i, y) => [q[i % 4][0], y, q[i % 4][2]];
      for (let i = 0; i < 4; i++) A.quad(P(i, y0), P(i + 1, y0), P(i + 1, y1), P(i, y1), k); A.quad(P(0, y1), P(1, y1), P(2, y1), P(3, y1), k); A.quad(P(3, y0), P(2, y0), P(1, y0), P(0, y0), k);
    };
    const word = (t0, t1, o, y0, y1, key) => { const uv = sheet.uv(key), s = Math.sign(o), on = ux * nz * s - uz * nx * s > 0, a = on ? t0 : t1, b = on ? t1 : t0; if (uv) signs.quad(at(a, o, y0), at(b, o, y0), at(b, o, y1), at(a, o, y1), WHITE, uv); };
    slab(metal, -0.17, 0.17, -0.11, 0.11, 0, h, RUST); slab(metal, L - 0.1, L + 0.1, -0.09, 0.09, 0, h - 0.6, RUST); slab(metal, -0.2, 0.2, -0.14, 0.14, h - 1.6, h + 0.08, CREAM); for (const y of [0.9, 2.6, h - 2.4]) slab(metal, 0.1, L, -0.05, 0.05, y - 0.05, y + 0.05, RUST);
    mesh.quad(at(0.15, 0.02, 0.9), at(L - 0.1, 0.02, 0.9), at(L - 0.1, 0.02, h - 0.7), at(0.15, 0.02, h - 0.7), C('#8a5a48')); mesh.quad(at(L - 0.1, -0.02, 0.9), at(0.15, -0.02, 0.9), at(0.15, -0.02, h - 0.7), at(L - 0.1, -0.02, h - 0.7), C('#8a5a48'));
    B.rows.forEach(([y0, y1], r) => { const keys = B.keys[r], th = r ? 0.15 : 0.2, t0 = 0.24, w = (L + 0.12 - t0) / keys.length; for (const s of [-1, 1]) { const o0 = s * 0.09, o1 = s * (0.09 + th); slab(metal, t0, L + 0.12, Math.min(o0, o1), Math.max(o0, o1), y0, y1, C('#2c2f33')); keys.forEach((k, i) => word(t0 + i * w + 0.04, t0 + (i + 1) * w - 0.04, s * (0.094 + th), y0 + 0.04, y1 - 0.04, k)); } });
    solid(ax - 0.2, az - 0.2, ax + 0.2, az + 0.2, 0, 3); solid(bx - 0.15, bz - 0.15, bx + 0.15, bz + 0.15, 0, 3);
  };
  tall(Q.boards.maple); tall(Q.boards.douglas);

  /* ── the bed of strap leaves by the south row's corner ── */
  for (const [x0, z0, x1, z1] of Q.bird.beds) flat(bark, x0, z0, x1, z1, 0.02, WHITE); flat(bark, 1048.7, -475.0, 1066.4, -473.0, 0.0, WHITE); flat(bark, 1031.4, -478.0, 1042.7, -476.9, 0.01, WHITE);
  flat(bark, 1066.3, -504.6, 1070.0, -476.0, -0.015, WHITE); flat(bark, 1043.4, -474.3, 1048.7, -473.2, 0.0, WHITE); for (let i = 0; i < 6; i++) flat(band, 1046.0 + (i % 3) * 1.0 - 0.28, -474.2 + (i / 3 | 0) * 0.55, 1046.0 + (i % 3) * 1.0 + 0.28, -473.85 + (i / 3 | 0) * 0.55, Y - 0.01, WHITE);   // (and the bark between the hedges; the flat stones that lead out past the racks)
  Q.bird.at.forEach(([x, z], i) => { straps(x, 0.02, z, 22, 1.25 + (i % 3) * 0.12, 0.1, 1.2, C('#4f6b3f'), C('#7d8f5c')); if (i % 2) for (let k = 0; k < 3; k++) { const a = R() * 6.28, d = 0.15 + R() * 0.2; fine.bar([x, 0.1, z], [x + Math.cos(a) * d, 1.15 + R() * 0.2, z + Math.sin(a) * d], 0.018, C('#5f7a45')); cloth.tri([x + Math.cos(a) * d, 1.2, z + Math.sin(a) * d], [x + Math.cos(a) * (d + 0.2), 1.28, z + Math.sin(a) * (d + 0.2)], [x + Math.cos(a) * d, 1.34, z + Math.sin(a) * d], C('#d9762a')); } solid(x - 0.3, z - 0.3, x + 0.3, z + 0.3, 0, 1); });

  /* ── before the main row: the stalls, the blue one and its hatched strip, the boxes with trees, the easel ── */
  { const S = N.stalls, y = LOT + 0.012, LINE = C('#e6e4dc'), BLUE = C('#2f5fb0'), line = (x0, z0, x1, z1, k, w = 0.1) => { const L = Math.hypot(x1 - x0, z1 - z0), a = -(z1 - z0) / L * w / 2, b = (x1 - x0) / L * w / 2; paint.quad([x0 - a, y, z0 - b], [x1 - a, y, z1 - b], [x1 + a, y, z1 + b], [x0 + a, y, z0 + b], k); };
    for (let i = 0; i <= S.n; i++) line(S.tail, S.z0 + i * S.w, S.head, S.z0 + i * S.w, LINE); line(S.tail, S.z0 - 0.1, S.head, S.z0 - 0.1, BLUE, 0.06);
    const B = N.blue, [h0, h1] = B.hatch; line(S.tail, h0, S.head, h0, BLUE); line(S.tail, h1, S.head, h1, BLUE); line(S.tail, h0, S.tail, h1, BLUE); for (let i = 0; i < 4; i++) { const x = S.head - 0.1 - i * 1.35; line(x, h1, x - 1.15, h0, BLUE); }
    const cz = (B.z[0] + B.z[1]) / 2; paint.quad([S.tail + 0.3, y, cz + 0.55], [S.tail + 1.4, y, cz + 0.55], [S.tail + 1.4, y, cz - 0.55], [S.tail + 0.3, y, cz - 0.55], BLUE);
    for (let i = -1; i < S.n; i++) { const z = i < 0 ? cz - 0.5 : S.z0 + (i + 0.5) * S.w - 0.3, l = i < 0 ? 0.62 : 0.75; dull.box(1039.62, LOT, z - l, 1039.8, LOT + 0.13, z + l, i < 0 ? BLUE : C('#cfccc2'), 'y'); }
    const [sx, sz] = B.sign; fine.box(sx - 0.03, 0, sz - 0.03, sx + 0.03, 1.95, sz + 0.03, C('#a8acad')); fine.box(sx - 0.045, 1.3, sz - 0.15, sx - 0.03, 1.92, sz + 0.15, BLUE); fine.box(sx + 0.03, 1.3, sz - 0.15, sx + 0.045, 1.92, sz + 0.15, C('#b9bcbc'));
    for (const [x, z] of N.boxes) { const k = C('#c9a06a'), a = 0.42, b = 0.52, h = 0.78, c = (r, yy, i) => [x + [r, r, -r, -r][i] * 1, yy, z + [r, -r, -r, r][i]]; for (let i = 0; i < 4; i++) { const j = (i + 1) % 4; plain.quad(c(a, 0, i), c(a, 0, j), c(b, h, j), c(b, h, i), k); plain.quad(c(b, h, i), c(b, h, j), c(b - 0.07, h, j), c(b - 0.07, h, i), k); } flat(bark, x - 0.46, z - 0.46, x + 0.46, z + 0.46, h - 0.05, WHITE); plants.push(treeAt('upright', { h: 1.35, r: 0.36, seed: 860 + (z | 0), at: [x, h - 0.05, z], tint: '#5f7d3c' })); for (let q = 0; q < 5; q++) plants.push(shrubAt({ r: 0.17, seed: 880 + q, at: [x + Math.cos(q * 1.256) * 0.32, h - 0.04, z + Math.sin(q * 1.256) * 0.32], tint: '#7f9a4c', cards: 8 })); solid(x - b, z - b, x + b, z + b, 0, 1.6); }
    const [ex, ez] = N.easel; for (const s of [-1, 1]) cloth.quad([ex - 0.28, Y, ez + s * 0.26], [ex + 0.28, Y, ez + s * 0.26], [ex + 0.28, 0.98, ez + s * 0.03], [ex - 0.28, 0.98, ez + s * 0.03], C('#e9e7e0')); solid(ex - 0.28, ez - 0.28, ex + 0.28, ez + 0.28, 0, 1); }

  /* ── his bowl, on its day (dishes.js: poke), and the dot that says what it was ── */
  const [bx, bz] = Q.tables[E.bowl.table], by = Y + TOP + 0.011, table0 = new THREE.Group(), meal = part(table0, shared, b => { b.push(bx, by, bz - 0.17, 180); poke(b); b.pop(); }, 'meal'), dotAt = { id: 'to-poke', pos: [bx, by + 0.075, bz - 0.17], r: 0.3, off: true }; meal.visible = false; table0.name = 'edge fine meal'; scene.add(table0); if (ctx) ctx.hot.push(dotAt);   // (in a group of its own: the world shows and hides a site's near parts by the outer one, the day and the hour by the inner)

  /* (the grains of his rice, some 30 000 faces, are smaller than a pixel from a few steps off: drawn from close by only; the heap they lie on has their colour) */
  const grains = []; meal.traverse(m => { if (m.isMesh && m.geometry.index && m.geometry.index.count > 24000) grains.push(m); });

  /* ── what the lamps and the lit glass leave on the paving after dark ── */
  const glowA = Acc(1), pool = (x, z, r, k) => glowA.quad([x - r, Y + 0.012, z + r], [x + r, Y + 0.012, z + r], [x + r, Y + 0.012, z - r], [x - r, Y + 0.012, z - r], k, [0, 0, 1, 0, 1, 1, 0, 1]), W1 = C('#ffcf94');
  for (const [x, z] of [...Q.columns.at, ...N.columns]) pool(x, z, 3.6, W1); for (const p of M.piers) pool(1045.4, p[1] + 2.1, 3.3, dk('#ffd9a0', 0.8)); for (const p of W.piers) pool((p[0] + p[1]) / 2 - 3.6, -497.4, 3.1, dk('#ffd9a0', 0.75)); pool(1045.2, -494.0, 3.0, dk('#ffd9a0', 0.6)); pool(1048.7, -498.0, 2.8, dk('#ffd9a0', 0.7)); pool(1060.6, -498.7, 3.0, dk('#ffd9a0', 0.6));
  const glowM = new THREE.MeshBasicMaterial({ map: canvasTex(128, 128, (g, w) => { const G = g.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); G.addColorStop(0, 'rgb(255,255,255)'); G.addColorStop(0.35, 'rgb(120,120,120)'); G.addColorStop(0.7, 'rgb(34,34,34)'); G.addColorStop(1, 'rgb(0,0,0)'); g.fillStyle = G; g.fillRect(0, 0, w, w); }, { repeat: false }), vertexColors: true, blending: THREE.AdditiveBlending, transparent: true, depthWrite: false, opacity: 0.55 }); over(glowM, -7);
  const pools = glowA.mesh(glowM, 'pools', false), night = new THREE.Group(); pools.visible = false; pools.renderOrder = 3; night.name = 'edge fine night'; night.add(pools);

  const put = [paver.mesh(paverM, 'edge ground', false), band.mesh(bandM, 'edge ground concrete', false), plain.mesh(plainM, 'edge walls'), stone.mesh(stoneM, 'edge walls stone'), glass.mesh(glassM, 'edge walls glass', false), signs.mesh(signM, 'edge walls names', false), letters.mesh(letterM, 'edge walls letters', false), metal.mesh(metalM, 'edge walls steel'),
    bark.mesh(barkM, 'edge fine bark', false), fine.mesh(metalM, 'edge fine steel'), dull.mesh(plainM, 'edge fine plain'), green.mesh(greenM, 'edge ground green', false), cloth.mesh(clothM, 'edge fine cloth'), mesh.mesh(meshM, 'edge fine mesh', false), clear.mesh(clearM, 'edge fine clear', false), lamp.mesh(lampM, 'edge fine lamps', false), paint.mesh(paintM, 'edge fine paint', false), night];
  const pm = new THREE.Mesh(mergePlants(plants), plantMaterial()); pm.name = 'edge trees'; pm.castShadow = true; pm.receiveShadow = false; pm.matrixAutoUpdate = false; const lm = new THREE.Mesh(mergePlants(leaves), oliveMaterial()); lm.name = 'edge trees olives'; lm.castShadow = true; lm.receiveShadow = false; lm.matrixAutoUpdate = false; put.push(pm, lm); for (const m of put) scene.add(m);
  return {
    animate(dt, t, cam) { const on = Math.hypot(cam.position.x - bx, cam.position.z - bz) < 7; for (const m of grains) m.visible = on; },
    setWhen(d) { meal.visible = String(d).slice(0, 10) === E.bowl.date; dotAt.off = !meal.visible; },
    card: id => (id === 'to-poke' ? { title: 'Tô poke', body: [['p', 'Cơm trắng, cá ngừ sống thái hạt lựu, thịt cua trộn, dưa chuột, hành phi, rong biển, đậu nành xanh, rưới sốt màu cam. Tô bầu dục bằng bột giấy, đặt trên bàn lưới sắt ngoài sân.'], ['p', 'Theo ảnh lúc 16:44 ngày 29/4/2021. Ngồi bàn nào là đoán.', 'dim']] } : null),
    setHour(id) { const n = id === 'toi'; lampM.emissiveIntensity = n ? 2.2 : id === 'chieu' ? 0.5 : 0.12; glassM.emissiveIntensity = n ? 0.8 : 0; signM.emissiveIntensity = n ? 0.8 : 0; pools.visible = n; },
    /** for the checks */
    plan: E, solids: () => solids, meal,
  };
}
/** chips of bark, red-brown, lying every way · 1.6 m square */
function barkTex() {
  return canvasTex(512, 512, (g, w, h) => { const R = rng(37); g.fillStyle = '#5a3222'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5200; i++) { const v = 0.6 + R() * 0.7; g.save(); g.translate(R() * w, R() * h); g.rotate(R() * 6.28); g.fillStyle = `rgb(${Math.round(146 * v)},${Math.round(92 * v)},${Math.round(64 * v)})`; g.fillRect(-7 * R() - 3, -2, 8 + R() * 10, 2 + R() * 3.4); g.restore(); } });
}
