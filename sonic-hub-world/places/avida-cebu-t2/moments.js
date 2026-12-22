/* What lay about in only one of the stretches of his stay (phases.js), each out of the picture that has it: the first Saturday evening's mango smoothie on the counter's leaf (IMG_4535, 21/11/2020); the
   papers he laid out to photograph on the sheet and on the folding chair's seat (IMG_4640 to IMG_4648, 21/12: only that they lay there and what kind they were; what is written on them is left out); and of the
   last weeks the heap on the white desk, the socks over the plastic chair's back and the bag on the floor (IMG_2815, 3/3/2021), the red disk at the counter's end and the noodle cup on the leaf, the red
   T-shirt on its hanger and the handheld in its case on the pale sheet (IMG_5118 to IMG_5124, 4/3). Prints on packets are drawn plain: no maker's mark, no character. */
import * as THREE from 'three';
import * as P from './plan.js';
import { canvasTex, rng } from '../../engine/tex.js';
import { rbox, soft, tube, ribbon, lathe, cloth, card, slab, waves, perlin } from './shapes.js';
import { LEAF } from './kitchen.js';

const { DESK, BED, KITCHEN: K } = P, D = Math.PI / 180, TOP = BED.top + 0.0035;
const lead = (b, m, pts, r = 0.0021, c = m.cable) => tube(b, c, pts, r, { smooth: true, step: 0.012, radial: 6 });

/* ── the pictures on papers and packets: one sheet of them ── */
const PRINT = { a4: [0, 0, 420, 594], form: [430, 0, 642, 378], slip: [652, 0, 760, 378], stub: [770, 0, 906, 240], mango: [430, 390, 906, 500], card: [770, 250, 906, 360], lid: [430, 510, 686, 766], cup: [0, 776, 1024, 904], tee: [692, 510, 1024, 766] };
const UV = Object.fromEntries(Object.entries(PRINT).map(([k, [x0, y0, x1, y1]]) => [k, [x0 / 1024, 1 - y1 / 1024, x1 / 1024, 1 - y0 / 1024]]));
const DOWN = k => [UV[k][0], UV[k][3], UV[k][2], UV[k][1]];          // (for a sheet of cloth that is laid from its head to its foot)
export const momentsTex = () => canvasTex(1024, 1024, g => {
  const R = rng(121), into = (k, f) => { const [x0, y0, x1, y1] = PRINT[k]; g.save(); g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.clip(); g.translate(x0, y0); f(x1 - x0, y1 - y0); g.restore(); };
  const line = (x, y, w, a = 0.55, h = 2.2) => { g.fillStyle = `rgba(48,52,64,${a})`; for (let q = x; q < x + w;) { const l = 3 + R() * 13; g.fillRect(q, y, Math.min(l, x + w - q), h); q += l + 2.6; } };
  g.fillStyle = '#e9ebee'; g.fillRect(0, 0, 1024, 1024);
  /* an account on a whole sheet: a green mark and a line of capitals, a table of rows, a scrawl at its foot; folded twice */
  into('a4', (w, h) => { g.fillStyle = '#e6eaf2'; g.fillRect(0, 0, w, h); g.strokeStyle = '#1f7a4c'; g.lineWidth = 4; g.beginPath(); g.arc(104, 34, 10, 0, 7); g.stroke(); g.fillStyle = 'rgba(31,110,72,0.8)'; for (let i = 0; i < 17; i++) g.fillRect(124 + i * 12, 28, 8.5, 9); line(130, 52, 170, 0.4); line(150, 62, 130, 0.4); line(158, 84, 104, 0.8, 3); line(20, 104, 70); line(290, 104, 90); g.fillStyle = 'rgba(40,44,56,0.7)'; g.fillRect(14, 142, w - 28, 1.6); g.fillRect(14, 160, w - 28, 1.2); for (const x of [22, 78, 120, 238, 286, 336, 372]) line(x, 149, 26, 0.8, 3); for (let r = 0; r < 9; r++) { const y = 176 + r * 19; line(54, y, 32, 0.5); line(94, y, 58, 0.5); for (const x of [240, 288, 338, 374]) line(x, y, 26, 0.5); } g.fillRect(262, 356, 146, 1.4); line(268, 362, 138, 0.8, 3); g.strokeStyle = 'rgba(30,34,60,0.75)'; g.lineWidth = 1.6; g.beginPath(); for (let k = 0; k <= 40; k++) g.lineTo(62 + Math.sin(k * 0.62) * 17 + k * 0.6, 478 + Math.cos(k * 0.93) * 19); g.stroke(); g.fillRect(24, 506, 98, 1.2); g.fillRect(296, 506, 98, 1.2); line(24, 530, 340, 0.45); line(24, 540, 300, 0.45);
    for (const y of [h * 0.405, h * 0.78]) { const q = g.createLinearGradient(0, y - 34, 0, y + 34); q.addColorStop(0, 'rgba(70,84,120,0)'); q.addColorStop(0.49, 'rgba(70,84,120,0.2)'); q.addColorStop(0.51, 'rgba(255,255,255,0.7)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, y - 34, w, 68); } });
  /* a printed form filled in by hand, a till's slip, a stub with two pale luggage stickers */
  into('form', (w, h) => { g.fillStyle = '#e9e6e2'; g.fillRect(0, 0, w, h); line(20, 14, w - 40, 0.8, 5); line(46, 26, w - 92, 0.4); line(60, 34, w - 120, 0.4); line(22, 62, 84, 0.85, 5); g.fillStyle = 'rgba(196,60,58,0.8)'; for (let i = 0; i < 5; i++) g.fillRect(142 + i * 10, 60, 6, 9); g.strokeStyle = 'rgba(60,60,66,0.6)'; g.lineWidth = 1; for (let r = 0; r < 7; r++) { g.beginPath(); g.moveTo(18, 104 + r * 19); g.lineTo(w - 18, 104 + r * 19); g.stroke(); line(20, 96 + r * 19, 34, 0.4); } g.strokeStyle = 'rgba(60,40,104,0.85)'; g.lineWidth = 1.8; for (const y of [100, 138, 176, 214]) { g.beginPath(); for (let k = 0; k <= 60; k++) g.lineTo(66 + k * 1.9, y - 4 - Math.abs(Math.sin(k * 1.13 + y)) * 8 * (0.4 + 0.6 * Math.abs(Math.sin(k * 0.31)))); g.stroke(); } g.strokeStyle = 'rgba(60,60,66,0.7)'; g.strokeRect(18, 262, w - 36, 96); g.fillStyle = 'rgba(60,60,66,0.25)'; g.fillRect(18, 262, w - 36, 14); for (let r = 0; r < 7; r++) { g.beginPath(); g.moveTo(18, 276 + r * 12); g.lineTo(w - 18, 276 + r * 12); g.stroke(); } g.beginPath(); g.moveTo(w * 0.66, 262); g.lineTo(w * 0.66, 358); g.stroke(); });
  into('slip', (w, h) => { g.fillStyle = '#dcd8cd'; g.fillRect(0, 0, w, h); for (let y = 12; y < h - 12; y += 7) { if (y > 92 && y < 104) continue; if (R() < 0.16) continue; const l = w * (0.3 + R() * 0.55); line(R() < 0.4 ? (w - l) / 2 : 8, y, l, 0.42, 1.8); } g.fillStyle = 'rgba(40,40,44,0.75)'; for (let x = 8; x < w - 8;) { const l = 1 + R() * 2.6; g.fillRect(x, 92, l, 10); x += l + 1 + R() * 2; } g.strokeStyle = 'rgba(80,80,90,0.6)'; g.lineWidth = 1; g.beginPath(); g.moveTo(30, 262); g.lineTo(96, 226); g.lineTo(34, 236); g.lineTo(58, 214); g.lineTo(52, 250); g.lineTo(40, 218); g.stroke(); });
  into('stub', (w, h) => { g.fillStyle = '#e2ddd2'; g.fillRect(0, 0, w, h); for (const y of [66, 92]) { g.fillStyle = 'rgba(214,208,196,0.95)'; g.fillRect(34, y, 84, 140); g.fillStyle = '#c4493a'; g.beginPath(); g.moveTo(38, y + 18); g.lineTo(52, y + 6); g.lineTo(56, y + 18); g.fill(); line(60, y + 12, 50, 0.7, 4); } line(42, 126, 58, 0.7, 3); line(42, 140, 66, 0.7, 3); g.strokeStyle = 'rgba(60,60,60,0.5)'; g.strokeRect(40, 150, 72, 20); line(44, 158, 60, 0.6, 3); g.fillStyle = '#26262a'; for (let x = 44; x < 108;) { const l = 1 + R() * 3; g.fillRect(x, 196, l, 14); x += l + 1 + R() * 2; } });
  /* the smoothie's green patch; the note of yellow card */
  into('mango', (w, h) => { g.fillStyle = '#0f6a47'; g.fillRect(0, 0, w, h); g.strokeStyle = 'rgba(232,240,222,0.85)'; g.lineWidth = 2.4; g.beginPath(); g.ellipse(w / 2, h * 0.46, w * 0.4, h * 0.38, 0, 0, 7); g.stroke(); g.fillStyle = '#f3f0de'; g.font = 'italic bold 52px Georgia, serif'; g.textAlign = 'center'; g.fillText('mango', w * 0.47, h * 0.62); g.fillStyle = '#f2a81e'; g.beginPath(); g.ellipse(w * 0.74, h * 0.42, 24, 15, -0.5, 0, 7); g.fill(); g.textAlign = 'left'; });
  into('card', (w, h) => { const q = g.createLinearGradient(0, 0, w, h); q.addColorStop(0, '#d9a45c'); q.addColorStop(0.35, '#efd9a0'); q.addColorStop(1, '#e5b94a'); g.fillStyle = q; g.fillRect(0, 0, w, h); for (let i = 0; i < 26; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '150,110,40' : '255,248,220'},${(R() * 0.3).toFixed(2)})`; g.beginPath(); g.ellipse(R() * w, R() * h, 5 + R() * 16, 3 + R() * 8, R() * 3, 0, 7); g.fill(); } line(16, 84, 60, 0.3); });
  /* the noodle cup: red, a dark band along its foot under a yellow edge, a bowl drawn on it; its lid the same */
  into('cup', (w, h) => { g.fillStyle = '#b81a1c'; g.fillRect(0, 0, w, h); g.fillStyle = '#17161a'; g.beginPath(); g.moveTo(0, h); for (let x = 0; x <= w; x += 32) g.lineTo(x, h * (x / 32 % 4 === 1 ? 0.52 : x / 32 % 4 === 2 ? 0.8 : 0.66)); g.lineTo(w, h); g.fill(); g.strokeStyle = '#e9c22c'; g.lineWidth = 3; g.beginPath(); for (let x = 0; x <= w; x += 32) g.lineTo(x, h * (x / 32 % 4 === 1 ? 0.52 : x / 32 % 4 === 2 ? 0.8 : 0.66)); g.stroke(); for (const x of [0.1, 0.6]) { const c = w * x; g.fillStyle = '#f0ece2'; g.beginPath(); g.ellipse(c + 60, h * 0.36, 44, 26, 0, 0, Math.PI); g.fill(); g.strokeStyle = '#f0d489'; g.lineWidth = 3; for (let k = 0; k < 6; k++) { g.beginPath(); g.arc(c + 30 + k * 12, h * 0.34, 7, Math.PI, 0); g.stroke(); } g.fillStyle = '#f0ece2'; g.font = 'bold 40px sans-serif'; g.fillText('MÌ CAY', c + 118, h * 0.46); } });
  into('lid', (w, h) => { g.fillStyle = '#b4181b'; g.fillRect(0, 0, w, h); g.fillStyle = '#18171b'; g.beginPath(); g.moveTo(0, h * 0.62); g.lineTo(w * 0.16, h * 0.55); g.lineTo(w * 0.22, h * 0.68); g.lineTo(w * 0.3, h * 0.58); g.lineTo(w, h * 0.5); g.lineTo(w, h); g.lineTo(0, h); g.fill(); g.strokeStyle = '#e9c22c'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, h * 0.62); g.lineTo(w * 0.16, h * 0.55); g.lineTo(w * 0.22, h * 0.68); g.lineTo(w * 0.3, h * 0.58); g.lineTo(w, h * 0.5); g.stroke(); g.fillStyle = '#f0ece2'; g.font = 'bold 54px sans-serif'; g.textAlign = 'center'; g.fillText('MÌ CAY', w * 0.52, h * 0.36); g.textAlign = 'left'; for (let i = 0; i < 5; i++) { g.fillStyle = 'rgba(232,230,224,0.75)'; let x = w * 0.4; const e = w * (0.62 + R() * 0.2); while (x < e) { const l = 4 + R() * 12; g.fillRect(x, h * (0.66 + i * 0.045), l, 3); x += l + 3; } } });
  /* the shirt's red cloth, its collar's ribs along the top, the worn holes under it, the hem */
  into('tee', (w, h) => { g.fillStyle = '#b3252a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 5200; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '90,8,14' : '236,92,84'},${(R() * 0.12).toFixed(3)})`; g.fillRect(R() * w, R() * h, 1.4, 2); } g.strokeStyle = 'rgba(100,10,16,0.6)'; g.lineWidth = 1.2; for (const y of [h - 9, h - 7]) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); } for (let i = 0; i < 16; i++) { const a = R() * 6.28, r = Math.sqrt(R()); g.fillStyle = `rgba(92,10,18,${(0.55 + R() * 0.35).toFixed(2)})`; g.beginPath(); g.ellipse(w * (0.5 + 0.035 * r * Math.cos(a)), h * (0.235 + 0.055 * r * Math.sin(a)), 1 + R() * 2.2, 0.8 + R() * 1.6, R() * 3, 0, 7); g.fill(); } });
}, { repeat: false, aniso: 8 });

/** the materials only these things are made of (`film(o)`: thin clear plastic, as in cloths.js; `knit`: the straps' knitted cloth) */
export function momentMats(std, film, knit) {
  const both = THREE.DoubleSide, print = momentsTex(), sock = c => { const k = knit.clone(), t = k.normalMap = knit.normalMap.clone(); t.repeat.set(9, 9); t.needsUpdate = true; k.normalScale.set(0.3, 0.3); k.color.set(c); k.name = ''; return k; };
  return {
    terryLine: std({ color: '#8b8a86', roughness: 0.95, side: both }), maskBlue: std({ color: '#5f9fc4', roughness: 0.85, side: both }), maskPale: std({ color: '#b9cfda', roughness: 0.85, side: both }), blade: std({ color: '#b9bdc0', roughness: 0.22, metalness: 0.8 }), penBlue: std({ color: '#2f56c8', roughness: 0.2 }), capBlue: std({ color: '#1f3fae', roughness: 0.3 }), diskSide: std({ color: '#5b5e64', roughness: 0.4, metalness: 0.4 }), diskLid: std({ color: '#b7b2b4', roughness: 0.34, metalness: 0.55, shine: 1.4 }),
    clear: film({ color: '#f2f6f6', roughness: 0.08, opacity: 0.3, normalMap: null }), bead: film({ color: '#cdbfae', roughness: 0.05, opacity: 0.34, normalMap: null }),
    print: std({ map: print, roughness: 0.85, side: both }), gloss: std({ map: print, roughness: 0.24, side: both, shine: 1.4 }), sockGrey: sock('#8b9096'), sockWhite: sock('#e8e9ea'),
    bagGrey: std({ color: '#75706c', roughness: 0.42, side: both, shine: 0.7 }), bagFloor: film({ color: '#f6f1ec', roughness: 0.3, opacity: 0.62 }), bagClear: film({ color: '#f4f4f0', roughness: 0.14, opacity: 0.3 }), dome: film({ color: '#f4f8f8', roughness: 0.05, opacity: 0.22, normalMap: null }),
    mango: std({ color: '#e8b03a', roughness: 0.35 }), mangoCube: std({ color: '#e08a08', roughness: 0.22, shine: 1.5 }), foam2: std({ color: '#ecd9a2', roughness: 0.5 }), diskRed: std({ color: '#c91f2b', roughness: 0.36, shine: 1.2 }), handheld: std({ color: '#1443c4', roughness: 0.24, metalness: 0.25, shine: 1.6 }), felt: std({ color: '#1a1a1c', roughness: 0.95 }), wireWhite: std({ color: '#efede6', roughness: 0.4 }), tissuePink: std({ color: '#ecdcd8', roughness: 0.95, side: both }), redCloth: std({ color: '#8c1c20', roughness: 0.9 }),
  };
}

/* ── shapes these things share ── */
/** a plastic bag lying crumpled: a sack pressed flat at its foot, its film in sharp wandering folds; a, c: how wide it is each way, H: how high */
function sack(b, mat, x, y, z, a, c, H, seed, o = {}) {
  const p = perlin(seed), q = perlin(seed + 9), ridge = v => 1 - 2.4 * Math.abs(v), n = o.n ?? 72;
  cloth(b, mat, (s, t) => { const w = s * Math.PI * 2, f = t * Math.PI / 2, cw = Math.cos(w), sw = Math.sin(w), k1 = ridge(p(cw * 1.5 + 4 + t * 1.3, sw * 1.5 + 7 - t)), k2 = ridge(q(cw * 3.4 + 3 - t * 2, sw * 3.4 + 5 + t * 2)), r = Math.pow(Math.cos(f), 0.62) * (1 + 0.17 * k1 + 0.09 * k2), h = Math.pow(Math.sin(f), 0.8) * (1 + (0.2 * k1 + 0.16 * k2) * Math.min(1, t * 2.4)); return [x + cw * r * a, Math.max(y + 0.0012, y + h * H), z + sw * r * c]; }, n, Math.round(n * 0.42), { U: 3, V: 1.4, cast: o.cast });
}
/** a surgical mask lying from A to B ([x, z]) on something y high: two pleats, a soft wire over its nose, a loop at each end; high(u, v): how far it stands off there */
export function mask(b, m, y, A, B, mat, high, loops = true) {
  const d = [B[0] - A[0], B[1] - A[1]], L = Math.hypot(...d), t = [d[0] / L, d[1] / L], n = [t[1], -t[0]], at = (u, v, up) => [A[0] + d[0] * u + n[0] * v, y + up, A[1] + d[1] * u + n[1] * v];
  const face = off => (s, q) => { const v = (q - 0.5) * (0.082 + 0.012 * Math.sin(Math.PI * s)), f = 0.0024 * Math.abs(Math.sin(q * Math.PI * 3)); return at(s, v, high(s, v) + f + off); };
  cloth(b, mat, face(0.0008), 26, 14, { U: 1, V: 1 }); cloth(b, m.tagWhite, face(-0.0004), 26, 14);
  if (loops) for (const [u, s] of [[0.02, -1], [0.98, 1]]) tube(b, m.leadWhite, [at(u, -0.036, high(u, -0.036)), at(u + s * 0.075, -0.034, 0.02), at(u + s * 0.13, 0.004, 0.012), at(u + s * 0.07, 0.036, 0.016), at(u, 0.036, high(u, 0.036))], 0.0014, { smooth: true, radial: 5, seg: 30 });
}

/* ── 21/11, a quarter to eight in the evening (IMG_4535) ── */
/** a clear cup of mango smoothie with cubes of the fruit under a high clear lid, a green patch on it, the straw beside it still in its paper */
export function smoothie(b, m) {
  const x = 0.955, z = 3.47, y = LEAF.y, r = h => 0.0295 + 0.0155 * h / 0.128, R = rng(77);
  lathe(b, m.mango, [[0.001, 0.0022], [0.0285, 0.0022], [r(0.04) - 0.001, 0.04], [r(0.074) - 0.001, 0.074]], x, y, z, { seg: 36 }); lathe(b, m.foam2, [[r(0.074) - 0.001, 0.074], [r(0.094) - 0.001, 0.094], [r(0.112) - 0.001, 0.112], [0.02, 0.118], [0.001, 0.119]], x, y, z, { seg: 36 });
  for (let k = 0; k < 15; k++) { const a = R() * 6.283, q = 0.008 + R() * 0.026, h = 0.112 + R() * 0.02 * (1 - q / 0.05), e = 0.0075 + R() * 0.004; rbox(b, m.mangoCube, x + Math.cos(a) * q - e, y + h, z + Math.sin(a) * q - e, x + Math.cos(a) * q + e, y + h + e * 1.7, z + Math.sin(a) * q + e, 0.0028, { ry: R() * 90, rx: (R() - 0.5) * 50, rz: (R() - 0.5) * 40 }); } for (let k = 0; k < 7; k++) { const a = k * 0.93 + 0.3, h = 0.082 + 0.02 * ((k * 5) % 3) / 2, q = r(h) - 0.0035; b.sphere(m.mangoCube, x + Math.cos(a) * q, y + h, z + Math.sin(a) * q, 0.0062, { sy: 1.5, seg: 8 }); }
  lathe(b, m.lid, [[0.0285, 0.0], [0.0305, 0.003], [r(0.118), 0.118], [r(0.128) + 0.001, 0.128], [0.0505, 0.1295], [0.052, 0.132], [0.0505, 0.1345], [0.047, 0.134]], x, y, z, { seg: 40, cast: false }); lathe(b, m.dome, [[0.047, 0.134], [0.0462, 0.15], [0.041, 0.165], [0.031, 0.1765], [0.018, 0.1815], [0.012, 0.1812], [0.012, 0.1795]], x, y, z, { seg: 40, cast: false });
  cloth(b, m.print, (s, t) => { const a = (46 - s * 92) * D, h = 0.054 - 0.036 * t, q = r(h) + 0.0007; return [x + Math.cos(a) * q, y + h, z + Math.sin(a) * q]; }, 16, 1, { atlas: DOWN('mango') });
  tube(b, m.tagWhite, [[0.875, y + 0.0062, 3.68], [0.885, y + 0.0062, 3.45]], 0.0058, { seg: 1, radial: 10 }); ribbon(b, m.tagWhite, [[0.885, y + 0.006, 3.452], [0.8856, y + 0.0035, 3.436], [0.8862, y + 0.002, 3.424]], 0.013, [0, 1, 0], { th: 0.0006 });
}

/* ── 21/12, half past three in the afternoon (IMG_4640 to IMG_4648) ── */
/** papers laid out to be photographed: a folded account and a slip on the sheet, a form and a stub on the folding chair's black seat (`C`: that chair) */
export function papers(b, m, C) {
  const lay = (x, y, z, turn, w, h, k, curl) => { const a = turn * D, c = Math.cos(a), q = Math.sin(a), W = waves(k.length * 7 + 3, 4); cloth(b, m.print, (s, t) => { const u = (s - 0.5) * w, v = (t - 0.5) * h; return [x + c * u - q * v, y + 0.0012 + curl(s, t) + 0.0012 * (1 + W(s * 1.5, t * 1.5)), z + q * u + c * v]; }, 12, 18, { atlas: DOWN(k) }); };
  const fold = (s, t) => 0.012 * Math.max(0, 1 - Math.abs(t - 0.405) / 0.2) + 0.009 * Math.max(0, 1 - Math.abs(t - 0.78) / 0.2) + 0.004 * Math.abs(s - 0.5);
  lay(1.53, TOP + 0.002, 1.72, 8, 0.21, 0.297, 'a4', fold); lay(1.72, TOP + 0.002, 1.66, -14, 0.08, 0.28, 'slip', (s, t) => 0.014 * Math.max(0, 1 - Math.abs(t - 0.46) / 0.3));
  b.push(C.x, 0, C.z, C.h); lay(-0.05, 0.4335, -0.02, 90, 0.1, 0.178, 'form', (s, t) => 0.004 * Math.pow(Math.abs(t - 0.5) * 2, 2)); lay(0.095, 0.4335, 0.02, 84, 0.082, 0.145, 'stub', () => 0.0006); b.pop();
}

/* ── the last weeks ── */
/** the white desk on the night of 3/3 (IMG_2815, each thing where that picture's line of sight meets it): at its near end the console, its controllers on it, a yellow card and tissues half over it, a white lead
    lying in a wide turn across them; two masks, a black case; the router with its two aerials up; a grey bag before it, a clear one with a bottle in it behind */
export function deskLate(b, m, router) {
  const y = DESK.h, go = (p, r, c) => lead(b, m, p, r, c);
  console_(b, m, 2.8385, y, 1.956, 11.4);
  /* the card, bent, its far corner up on what lies under it; a dark red wrapper under its left end, the foil of a pack of tissues */
  { const a = [2.823, 1.825], u = [0.067, -0.084], v = [0.02, 0.066], W = waves(23, 4); cloth(b, m.print, (s, t) => [a[0] + u[0] * s + v[0] * t + 0.004 * t, y + 0.0165 + 0.021 * Math.sin(Math.PI * (0.15 + 0.7 * s)) * (0.5 + 0.5 * (1 - t)) + 0.0025 * W(s, t), a[1] + u[1] * s + v[1] * t], 10, 10, { atlas: DOWN('card') }); }
  soft(b, m.redCloth, 2.79, y + 0.014, 1.846, 2.852, y + 0.028, 1.884, { r: 0.006, wobble: 0.007, seed: 12, step: 0.011, ny: 4 }); soft(b, m.redCloth, 2.858, y, 1.53, 2.93, y + 0.034, 1.6, { r: 0.012, wobble: 0.012, seed: 14, step: 0.014, ny: 4 });
  for (const [x, z, a, c, h, s] of [[2.935, 1.808, 0.05, 0.036, 0.036, 5], [2.985, 1.85, 0.034, 0.03, 0.034, 15], [2.82, 1.735, 0.052, 0.04, 0.03, 25]]) sack(b, s === 15 ? m.tissue : m.tissuePink, x, y, z, a, c, h, s, { n: 44 });
  /* the masks: the pale one's far end up on the blue one under it */
  mask(b, m, y, [2.93, 1.768], [3.075, 1.716], m.maskBlue, (u, v) => 0.011 + 0.012 * Math.sin(Math.PI * u) + 0.02 * v); mask(b, m, y, [2.876, 1.682], [3.035, 1.668], m.maskPale, (u, v) => 0.018 + 0.03 * Math.pow(u, 1.4) + 0.016 * Math.sin(Math.PI * u) + 0.05 * v * u + 0.003 * Math.sin(u * 9));
  soft(b, m.felt, 3.012, y, 1.817, 3.088, y + 0.036, 1.873, { r: 0.015, step: 0.012, ny: 5, ry: -14, wobble: 0.002, seed: 6 }); rbox(b, m.leadWhite, 3.024, y, 1.885, 3.062, y + 0.026, 1.918, 0.007, { ry: 24, seg: 3 });
  router(3.0, 1.5375);
  /* the bags: grey, half full of something soft; the clear one behind it standing up round a bottle */
  sack(b, m.bagGrey, 2.905, y, 1.505, 0.112, 0.098, 0.088, 51, { n: 84 }); sack(b, m.bagClear, 2.955, y, 1.3, 0.125, 0.11, 0.15, 63, { n: 72, cast: false });
  lathe(b, m.bottle, [[0.001, 0.002], [0.024, 0.0], [0.0285, 0.006], [0.0298, 0.02], [0.028, 0.026], [0.0298, 0.033], [0.028, 0.04], [0.0298, 0.047], [0.0298, 0.09], [0.0285, 0.094], [0.0285, 0.136], [0.027, 0.146], [0.018, 0.158], [0.0128, 0.163], [0.0128, 0.169]], 2.99, y, 1.352, { seg: 30, cast: false }); b.cyl(m.leadWhite, 2.99, y + 0.158, 1.352, 0.0148, 0.016, { seg: 20 });
  /* leads: a white one across the console and up to its plug, a second in a loop behind, black ones by the wall */
  go([[2.772, y + 0.006, 1.8], [2.752, y + 0.006, 1.85], [2.768, y + 0.018, 1.885], [2.8, y + 0.0165, 1.912], [2.834, y + 0.0165, 1.925], [2.872, y + 0.0165, 1.92], [2.908, y + 0.019, 1.9], [2.95, y + 0.03, 1.868], [2.99, y + 0.042, 1.835], [3.03, y + 0.036, 1.8], [3.06, y + 0.02, 1.762], [3.09, y + 0.006, 1.72]], 0.0019, m.leadWhite); go([[2.96, y + 0.04, 1.77], [3.0, y + 0.038, 1.775], [3.04, y + 0.032, 1.79], [3.052, y + 0.024, 1.82], [3.032, y + 0.012, 1.86], [3.03, y + 0.014, 1.89]], 0.0019, m.leadWhite);
  go([[3.07, y + 0.014, 1.6], [3.105, y + 0.02, 1.62], [3.14, y + 0.014, 1.66], [3.17, y + 0.004, 1.74], [3.18, y + 0.004, 1.9], [3.186, y + 0.01, 2.036], [3.19, y - 0.12, 2.05]], 0.003); go([[3.066, y + 0.012, 1.62], [3.11, y + 0.01, 1.655], [3.15, y + 0.004, 1.72], [3.12, y + 0.012, 1.8], [3.14, y + 0.03, 1.85], [3.17, y + 0.004, 1.9]], 0.0024); go([[2.86, y + 0.08, 1.36], [2.9, y + 0.1, 1.33], [2.95, y + 0.096, 1.34], [2.98, y + 0.07, 1.4]], 0.0024);
}
/** the console with a controller on each end, on its back: a black slab under glass, the blue one left, the red one right; its long side along x before it is turned */
function console_(b, m, x, y, z, turn) {
  b.push(x, y, z, turn); rbox(b, m.blackBoard, -0.0865, 0.0006, -0.0508, 0.0865, 0.0138, 0.0508, 0.0025, { seg: 3 }); card(b, m.tvGlass, 0.1672, 0.0965, 0, 0.0141, 0, { rx: -90 }); b.box(m.leadWhite, -0.077, 0.003, 0.0507, -0.045, 0.0068, 0.0511, { cast: false });
  for (const [s, mat] of [[-1, m.joyBlue], [1, m.joyRed]]) {
    const p = [], R = 0.0168, e = 0.0868, w = 0.0348; for (const [cx, cz, a0] of [[e + w - R, 0.0508 - R, 0], [e, 0.0508, 90], [e, -0.0508, 180], [e + w - R, -0.0508 + R, 270]]) { if (cx === e) p.push([cx * s, cz]); else for (let k = 0; k <= 7; k++) { const a = (a0 + k * 90 / 7) * D; p.push([(cx + Math.cos(a) * R) * s, cz + Math.sin(a) * R]); } } if (s < 0) p.reverse();
    slab(b, mat, p, 0.0004, 0.0142, { bevel: 0.0026, bseg: 3 }); const st = s < 0 ? -0.0245 : 0.0075, bt = s < 0 ? 0.0055 : -0.0265, cx = s * 0.1035; b.cyl(m.black, cx, 0.0139, st, 0.0093, 0.0018, { seg: 22 }); b.cyl(m.dark, cx, 0.0152, st, 0.0052, 0.004, { seg: 16 }); b.cyl(m.black, cx, 0.0188, st, 0.0078, 0.0024, { seg: 22, r2: 0.0084 });
    for (const [u, v] of [[0, 0.0072], [0, -0.0072], [0.0072, 0], [-0.0072, 0]]) b.cyl(m.black, cx + u, 0.0141, bt + v, 0.0032, 0.0014, { seg: 14 }); if (s < 0) rbox(b, m.black, cx + 0.002, 0.014, 0.026, cx + 0.009, 0.0148, 0.033, 0.0006); else b.cyl(m.black, cx - 0.006, 0.0141, 0.0265, 0.0036, 0.001, { seg: 16 }); b.box(m.black, cx - s * 0.0105 - 0.0032, 0.0141, -0.0428, cx - s * 0.0105 + 0.0032, 0.0149, -0.0412, { cast: false }); if (s > 0) b.box(m.black, cx - 0.0113, 0.0141, -0.0452, cx - 0.0097, 0.0149, -0.0388, { cast: false });
  }
  b.pop();
}

/** four socks hung over the plastic chair's back to dry, two grey and two white (IMG_2815); `C`: that chair. Each lies along a line on the back (x across it, d: how far down its front from the crest, less than nothing
    behind it), as wide as it is there */
export function socks(b, m, C) {
  b.push(C.x, 0, C.z, C.h);
  const bow = (x, y) => { const k = (y - 0.41) / 0.362, h = x / 0.2; return 0.19 + 0.088 * k - (0.026 + 0.03 * k) * h * h + 0.034 * Math.max(0, (y - 0.7) / 0.07) ** 2.2; }, crest = x => 0.772 - 0.072 * (1 - Math.sqrt(Math.max(0, 1 - Math.min(1, Math.max(0, Math.abs(x) - 0.132) / 0.055) ** 2)));
  /* (a place on the back's skin and the way out of it there: down its front, round its edge, down behind) */
  const on = (x, d) => { const T = crest(x) + 0.001, r = 0.0055, q = r * Math.PI / 2, s = d < 0 ? 1 : -1, l = Math.abs(d); if (l < q) { const a = l / r; return [[x, T - r + Math.cos(a) * r, bow(x, T - r) + s * Math.sin(a) * r], [0, Math.cos(a), s * Math.sin(a)]]; } const y = T - r - (l - q); return [[x, y, bow(x, y) + s * r], [0, 0.12, s * 0.99]]; };
  const sock = (mat, line, th, off, seed) => {
    const c = new THREE.CatmullRomCurve3(line.map(([x, d]) => new THREE.Vector3(x, d, 0)), false, 'centripetal'), w = t => { const f = t * (line.length - 1), i = Math.min(line.length - 2, f | 0), k = f - i; return line[i][2] + (line[i + 1][2] - line[i][2]) * (k * k * (3 - 2 * k)); }, W = waves(seed, 5), nv = 46, L = c.getLength();
    const at = (s, t, inner) => { const f = Math.min(1, t), p = c.getPoint(f), g = c.getTangent(f), n = [-g.y, g.x], a = s * Math.PI * 2, e = Math.sign(Math.cos(a)) * Math.pow(Math.abs(Math.cos(a)), 0.6), h = Math.sin(a), round = f < 0.12 ? Math.sqrt(1 - (1 - f / 0.12) ** 2) : 1, half = w(f) / 2 * Math.max(0.04, round) * (inner ? 0.94 : 1), rib = f > 0.76 ? 0.0011 * Math.abs(Math.sin(e * 19)) : 0;
      const x = p.x + n[0] * half * e, d = p.y + n[1] * half * e, [q, u] = on(x, d), z = off + 0.0012 + (th * (inner ? 0.55 : 1)) * (0.5 + 0.5 * h) * (0.5 + 0.5 * (1 - Math.abs(e) ** 3)) * (1 + 0.45 * W(s * 2, f * 3)) + (h > 0 ? rib : 0) + 0.004 * Math.max(0, W(e * 0.8 + 3, f * 2.2)) * round; return [q[0] + u[0] * z, q[1] + u[1] * z, q[2] + u[2] * z]; };
    cloth(b, mat, (s, t) => at(s, t), 40, nv, { U: 1, V: L / 0.18, flip: true }); cloth(b, m.dark, (s, t) => { const p = at(s, 1, true), q = on(c.getPoint(1).x, c.getPoint(1).y)[0]; return p.map((v, i) => v + (q[i] - v) * t * 0.5); }, 28, 2, { flip: true });
  };
  sock(m.sockWhite, [[-0.018, -0.12, 0.05], [-0.02, -0.06, 0.075], [-0.024, 0, 0.078], [-0.027, 0.07, 0.076], [-0.03, 0.138, 0.074]], 0.009, 0, 3); sock(m.sockGrey, [[0.128, -0.1, 0.045], [0.122, -0.045, 0.074], [0.118, 0.002, 0.084], [0.104, 0.03, 0.08], [0.082, 0.062, 0.062]], 0.017, 0, 11);
  sock(m.sockGrey, [[0.05, -0.105, 0.045], [0.044, -0.05, 0.074], [0.036, 0, 0.082], [0.028, 0.022, 0.078], [0.012, 0.05, 0.06]], 0.018, 0.0015, 23); sock(m.sockWhite, [[-0.036, -0.115, 0.05], [-0.04, -0.05, 0.08], [-0.048, 0.004, 0.096], [-0.064, 0.042, 0.094], [-0.092, 0.092, 0.088]], 0.014, 0.011, 37);
  b.pop();
}

/** on the floor by the pack: a milky bag, crumpled; the lead that comes down by the table's leg, a switch in it, its end in a loop (IMG_2815) */
export function floorLate(b, m) {
  sack(b, m.bagFloor, 2.79, 0, 2.31, 0.125, 0.115, 0.125, 72, { n: 84, cast: false });
  lead(b, m, [[2.86, 0.56, 2.66], [2.845, 0.42, 2.62], [2.835, 0.27, 2.585], [2.826, 0.12, 2.55], [2.818, 0.03, 2.525], [2.814, 0.0075, 2.506]], 0.0021); lead(b, m, [[2.835, 0.5, 2.64], [2.812, 0.3, 2.585], [2.8, 0.13, 2.54], [2.806, 0.02, 2.51], [2.812, 0.0075, 2.5]], 0.0019);
  b.push(2.8165, 0, 2.475, 82); rbox(b, m.black, -0.028, 0.0005, -0.0095, 0.028, 0.0155, 0.0095, 0.005, { seg: 3 }); b.pop(); lead(b, m, [[2.8205, 0.006, 2.447], [2.835, 0.003, 2.43], [2.852, 0.003, 2.45], [2.85, 0.003, 2.5], [2.83, 0.003, 2.545], [2.803, 0.003, 2.55], [2.796, 0.003, 2.51], [2.806, 0.004, 2.462], [2.815, 0.006, 2.449]], 0.0017);
}

/** at the counter's end a red outside disk, half of it ridged on the slant, its red lead, a black adapter; on the leaf a cup of noodles still in its film (IMG_5119 to IMG_5121) */
export function counterLate(b, m) {
  const y = K.top; b.push(0.655, y, 3.405, 68); rbox(b, m.diskRed, -0.055, 0.0004, -0.0405, 0.055, 0.0165, 0.0405, 0.0035, { seg: 3 }); for (let k = 0; k < 9; k++) { const u = 0.002 + k * 0.0105; rbox(b, m.diskRed, Math.min(u, 0.05) - 0.0008, 0.0163, -0.0385, Math.min(u, 0.05) + 0.0042, 0.0171, 0.0385, 0.0004, { ry: 14, cast: false }); } b.box(m.redCloth, 0.0002, 0.0163, -0.0403, 0.0012, 0.0168, 0.0403, { cast: false }); b.box(m.redCloth, -0.036, 0.0164, -0.006, -0.024, 0.0167, 0.004, { cast: false });
  rbox(b, m.diskRed, 0.053, 0.003, -0.0085, 0.078, 0.0115, 0.0075, 0.002); b.pop();
  lead(b, m, [[0.682, y + 0.007, 3.483], [0.69, y + 0.005, 3.51], [0.675, y + 0.003, 3.545], [0.64, y + 0.003, 3.55], [0.6, y + 0.003, 3.52], [0.575, y + 0.003, 3.46], [0.59, y + 0.003, 3.385], [0.65, y + 0.012, 3.34], [0.7, y + 0.004, 3.352]], 0.0022, m.diskRed); b.push(0.712, y, 3.371, 48); rbox(b, m.diskRed, -0.016, 0.001, -0.0065, 0.016, 0.0095, 0.0065, 0.002); rbox(b, m.silver, 0.015, 0.0025, -0.0058, 0.0275, 0.0075, 0.0058, 0.0006); b.pop();
  rbox(b, m.black, 0.585, y, 3.575, 0.65, y + 0.034, 3.68, 0.006, { ry: 12, seg: 3 }); lead(b, m, [[0.62, y + 0.014, 3.575], [0.63, y + 0.004, 3.55], [0.69, y + 0.004, 3.56], [0.72, y + 0.004, 3.62], [0.7, y + 0.004, 3.7], [0.62, y + 0.004, 3.72], [0.5, y + 0.006, 3.68], [0.3, y + 0.01, 3.6], [0.16, y + 0.04, 3.56]], 0.0032);
  const x = 0.935, z = 3.475, l = LEAF.y, seam = [[0.047, 0.0], [0.049, 0.002], [0.0665, 0.092], [0.069, 0.0945], [0.0705, 0.097], [0.069, 0.0995]]; lathe(b, m.gloss, seam.slice(1, 3), x, l, z, { seg: 48, atlas: UV.cup, ry: 8 }); lathe(b, m.leadWhite, [[0.001, 0.003], [0.046, 0.003], [0.047, 0], [0.049, 0.002]], x, l, z, { seg: 48 }); lathe(b, m.gloss, [seam[2], seam[3], seam[4], seam[5], [0.0675, 0.0995]], x, l, z, { seg: 48, atlas: [UV.lid[0], UV.lid[3] - 0.01, UV.lid[2], UV.lid[3]] });
  cloth(b, m.gloss, (s, t) => { const a = s * Math.PI * 2; return [x + Math.cos(a) * 0.0676 * t, l + 0.0996, z + Math.sin(a) * 0.0676 * t]; }, 48, 1, { uvAt: (s, t) => { const a = s * Math.PI * 2, c = [(UV.lid[0] + UV.lid[2]) / 2, (UV.lid[1] + UV.lid[3]) / 2]; return [c[0] - Math.sin(a) * t * 0.122, c[1] - Math.cos(a) * t * 0.122]; }, flip: true });          // (read from the room's side)
  const F = perlin(8); cloth(b, m.film, (s, t) => { const a = s * Math.PI * 2, n = 0.0016 + 0.0016 * Math.abs(F(Math.cos(a) * 3 + 5, Math.sin(a) * 3 + t * 5)), h = t * 0.098, q = t < 0.93 ? 0.049 + 0.0188 * t : 0.0705; return [x + Math.cos(a) * (q + n), l + h, z + Math.sin(a) * (q + n)]; }, 60, 14, { U: 3, V: 1, cast: false });
}

/** on the pale sheet: the red T-shirt he was looking at, worn into small holes under its collar, still on its wire hanger; a black case open on its zip, a blue handheld strapped in it (IMG_5118, IMG_5123; where on
    the bed they lay is GUESSED: the pictures are close ones) */
export function bedLate(b, m) {
  const y = TOP;
  /* the shirt, flat, its front uppermost: each row as wide as it is there: shoulder, sleeve, armpit, side */
  b.push(1.34, 0, 1.42, 164); const W = waves(44, 6), half = v => (v < 0.105 ? 0.088 + 0.302 * Math.pow(v / 0.105, 0.93) : v < 0.215 ? 0.39 - 0.03 * (v - 0.105) / 0.11 : v < 0.25 ? 0.36 - 0.105 * Math.pow((v - 0.215) / 0.035, 0.55) : 0.255 - 0.012 * Math.sin((v - 0.25) / 0.45 * Math.PI)), H = 0.7, neck = x => (Math.abs(x) < 0.088 ? 0.098 * Math.sqrt(1 - (x / 0.088) ** 2) : 0);
  const puff = (x, v) => 0.0035 + 0.0065 * Math.max(0, W(x * 2.2 + 1, v * 1.4)) + 0.0028 * W(x * 6, v * 2.4 + 4) + 0.01 * Math.exp(-(((v - 0.03 - Math.abs(x) * 0.26) / 0.03) ** 2)) * (Math.abs(x) < 0.2 ? 1 : 0);
  cloth(b, m.print, (s, t) => { const v0 = t * H, x = (s * 2 - 1) * half(v0), v = v0 + Math.max(0, neck(x) - v0) * 1; return [x, y + Math.max(0.0015, puff(x, v)), v - 0.32]; }, 60, 72, { uvAt: (s, t) => { const v0 = t * H, x = (s * 2 - 1) * half(v0); return [UV.tee[0] + (x / 0.8 + 0.5) * (UV.tee[2] - UV.tee[0]), UV.tee[3] - Math.max(v0, neck(x)) / H * (UV.tee[3] - UV.tee[1])]; } });
  cloth(b, m.redCloth, (s, t) => { const x = (s * 2 - 1) * 0.09, v = 0.012 * Math.sqrt(Math.max(0, 1 - (x / 0.09) ** 2)); return [x, y + 0.0012 + 0.001 * t, v + (neck(x) + 0.012 - v) * t - 0.32]; }, 18, 3);          // (the back of the collar, seen inside)
  { const p = []; for (let k = 0; k <= 26; k++) { const x = -0.09 + 0.18 * k / 26; p.push([x, y + 0.0105 + 0.002 * Math.sin(k), Math.max(neck(x), 0.001) - 0.32]); } tube(b, m.redCloth, p, 0.0058, { smooth: true, radial: 7, seg: 60 }); }
  tube(b, m.wireWhite, [[-0.004, y + 0.006, -0.452], [0.022, y + 0.006, -0.47], [0.042, y + 0.007, -0.452], [0.038, y + 0.008, -0.428], [0.01, y + 0.009, -0.405], [0.0, y + 0.01, -0.378]], 0.0019, { smooth: true, radial: 7 }); tube(b, m.wireWhite, [[-0.092, y + 0.013, -0.3], [0, y + 0.012, -0.366], [0.092, y + 0.013, -0.3]], 0.0019, { bend: 0.02, radial: 7 }); b.pop();
  /* the case: two shells of black cloth joined at a hinge, a zip round each edge; a pocket in its lid; the handheld under two bands of elastic */
  b.push(1.79, y, 1.63, -22); const hw = 0.089, hd = 0.062, r = 0.02, rr = (w, d, q) => { const p = []; for (const [cx, cz, a0] of [[w - q, -d + q, -90], [w - q, d - q, 0], [-w + q, d - q, 90], [-w + q, -d + q, 180]]) for (let k = 0; k <= 6; k++) { const a = (a0 + k * 15) * D; p.push([cx + Math.cos(a) * q, cz + Math.sin(a) * q]); } return p; };
  for (const s of [1, -1]) { b.push(0, 0, s * (hd + 0.004)); slab(b, m.caseBlack, rr(hw, hd, r), 0.0005, 0.021, { bevel: 0.005, bseg: 3, holes: [rr(hw - 0.007, hd - 0.007, r - 0.006).reverse()] }); slab(b, m.felt, rr(hw - 0.005, hd - 0.005, r - 0.005), 0.001, 0.006, { bevel: 0.001 }); tube(b, m.zip, rr(hw - 0.001, hd - 0.001, r).map(([x, z]) => [x, 0.0212, z]), 0.0019, { closed: true, smooth: true, seg: 120, radial: 6 }); b.pop(); }
  rbox(b, m.zip, -0.03, 0.004, -0.006, 0.03, 0.018, 0.006, 0.003); rbox(b, m.steelDull, 0.082, 0.017, -0.008, 0.103, 0.0195, 0.001, 0.0012, { ry: -24 });
  slab(b, m.nylonBlack, rr(hw - 0.012, hd - 0.013, r - 0.004).map(([x, z]) => [x * 0.94, z - hd - 0.002]), 0.006, 0.0105, { bevel: 0.0018 });
  b.push(0, 0, hd + 0.004); rbox(b, m.black, -0.0775, 0.006, -0.0465, 0.0775, 0.0165, 0.0465, 0.004, { seg: 3 }); rbox(b, m.handheld, -0.0775, 0.0155, -0.0465, 0.0775, 0.026, 0.0365, 0.005, { seg: 4 }); b.cyl(m.dark, -0.07, 0.0185, 0.0405, 0.0052, 0.14, { rz: -90, seg: 16 }); for (const x of [-0.0125, 0.0125]) { b.cyl(m.steelDull, x, 0.026, -0.0385, 0.0034, 0.0006, { seg: 16, cast: false }); b.cyl(m.black, x, 0.0263, -0.0385, 0.0022, 0.0006, { seg: 14, cast: false }); }
  for (const x of [-0.046, 0.046]) ribbon(b, m.webbing, [[x, 0.007, -0.054], [x, 0.0235, -0.0485], [x, 0.0275, -0.04], [x, 0.0275, 0.03], [x, 0.0245, 0.043], [x, 0.007, 0.052]], 0.0185, [0, 1, 0.01], { th: 0.0016, seg: 30 }); b.pop(); b.pop();
}
