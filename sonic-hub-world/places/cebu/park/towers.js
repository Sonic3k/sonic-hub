/* The towers round the garden, as his pictures and the street pictures of those years show them (README "cebu: what it rests
   on"); their outlines are the map's (OpenStreetMap), y 0 is the garden's level.
     flats      La Guardia Flats 1 behind the office's sign: ten storeys of galleries, each flat with its white door, its
                window, the box of its air conditioner and what hangs over the rail
     ebloc2     eBloc 2, of eBloc 3's family, along V. Padriga
     seda       the Seda hotel's slab over the mall
     central    the two office towers of Central Bloc, from the mall's roof up (mall.js)
     skyrise4   Skyrise 4 with its slanted white band */
import * as THREE from 'three';
import { rng, canvasTex } from '../../../engine/tex.js';
import { paint, tone, spread, swarm, thing } from './kit.js';
import { P, mk } from './mat.js';
import { STREET, height } from './lay.js';

const area = r => r.reduce((s, p, i) => { const q = r[(i + 1) % r.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0);
/** works on each side of an outline in turn, in a frame whose x runs along it and whose fronts look out: fn(number, length) */
export function sides(b, ring, y, fn) { const r = area(ring) > 0 ? ring : ring.slice().reverse(); r.forEach((a, i) => { const c = r[(i + 1) % r.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]); if (L > 0.05) b.frame(a[0], a[1], Math.atan2(c[1] - a[1], c[0] - a[0]) * 180 / Math.PI, () => fn(i, L, a, c), y); }); return r; }
const once = (() => { const c = new Map(); return (k, f) => { let v = c.get(k); if (!v) c.set(k, v = f()); return v; }; })();

/* ── what the towers' faces wear: a picture of a bay, one of what shines in it at night ── */
/** windows side by side in a strip: eight panes, each with its blind a little differently drawn */
const strip = night => once('strip' + night, () => canvasTex(1024, 128, (g, w, h) => {
  const R = rng(31); g.fillStyle = night ? '#000' : '#39434d'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 8; i++) { const x = i * w / 8, v = 0.75 + R() * 0.5, d = R() < 0.55 ? R() * 0.8 : 0, on = R() < 0.36; if (night) { if (on) { g.fillStyle = R() < 0.8 ? '#a6c4ff' : '#ffe0b0'; g.fillRect(x + 5, 4 + d * h * 0.3, w / 8 - 10, h - 8 - d * h * 0.3); } continue; } const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, `rgb(${84 * v | 0},${100 * v | 0},${116 * v | 0})`); q.addColorStop(1, `rgb(${50 * v | 0},${62 * v | 0},${74 * v | 0})`); g.fillStyle = q; g.fillRect(x, 0, w / 8, h); if (d) { g.fillStyle = 'rgba(196,202,206,0.5)'; g.fillRect(x + 4, 0, w / 8 - 8, h * d); } g.fillStyle = '#23292e'; g.fillRect(x - 3, 0, 6, h); }
  if (!night) { g.fillStyle = '#23292e'; g.fillRect(0, 0, w, 5); g.fillRect(0, h - 5, w, 5); }
}));
/** Central Bloc's office towers, the whole of a narrow end as IMG_5132 has it (42.8 m), four storeys of 3.88 m: brown wall and a strip of windows between two tan panels at each side, louvres under grey parapets between the fins */
const FIN = Array.from({ length: 7 }, (_, k) => 0.28 + k * 0.07), endFace = night => once('endFace' + night, () => canvasTex(1024, 512, (g, w, h) => {
  const R = rng(77), sh = h / 4, X = u => u * w; g.fillStyle = night ? '#000' : '#7d7164'; g.fillRect(0, 0, w, h);
  if (!night) { for (let i = 0; i < 60; i++) { g.fillStyle = `rgba(${R() < 0.5 ? '60,54,50' : '160,148,132'},0.1)`; g.fillRect(R() * w, R() * h, 30 + R() * 80, 20 + R() * 60); } g.fillStyle = '#6a655f'; for (let s = 0; s < 4; s++) for (const [a, c] of [[0.205, 0.28], [0.71, 0.768]]) g.fillRect(X(a), s * sh + 86, X(c - a), sh - 72); g.fillStyle = '#b3b7b6'; g.fillRect(X(0.28), 0, X(0.43), h); }
  for (let s = 0; s < 4; s++) { const y = s * sh, y0 = y + 15, wh = 69;
    for (const [a, c, t] of [[0.03, 0.2, [[0, 0.03], [0.205, 0.28]]], [0.77, 0.95, [[0.71, 0.768], [0.957, 1]]]]) {
      if (night) { if (R() < 0.3) for (let k = 0; k < 7; k++) if (R() < 0.5) { g.fillStyle = R() < 0.7 ? '#dfe9ff' : '#ffe6bb'; g.fillRect(X(a) + k * X(c - a) / 7 + 2, y0 + 3, X(c - a) / 7 - 4, wh - 6); } continue; }
      g.fillStyle = '#a5886a'; for (const [p, q] of t) g.fillRect(X(p), y0, X(q - p), wh); const n = 7, d = X(c - a) / n; for (let k = 0; k < n; k++) { const v = 0.82 + R() * 0.36, b = R() < 0.12; g.fillStyle = b ? '#a9b1ab' : `rgb(${82 * v | 0},${94 * v | 0},${105 * v | 0})`; g.fillRect(X(a) + k * d, y0, d + 1, wh); g.fillStyle = 'rgba(36,42,48,0.8)'; g.fillRect(X(a) + k * d, y0, 2, wh); } g.fillStyle = 'rgba(30,34,38,0.7)'; g.fillRect(X(a), y0, X(c - a), 3); }
    for (let k = 0; k < 6; k++) { const a = X(FIN[k]) + 6, c = X(FIN[k + 1]) - 2, lh = 80, room = (k * 5 + s) % 6;
      if (night) { if (R() < 0.24) { g.fillStyle = '#cfe0ff'; for (let q = 0; q < 2; q++) if (R() < 0.8) g.fillRect(a + 6 + q * (c - a) * 0.5, y + 12, (c - a) * 0.42, lh * 0.62); g.fillStyle = '#000'; for (let q = 0; q < 12; q++) g.fillRect(a, y + q * 7, c - a, 3); } continue; }
      g.fillStyle = '#3b3b3c'; g.fillRect(a, y, c - a, lh); g.fillStyle = '#8f8b84'; for (let q = 0; q < 13; q++) g.fillRect(a, y + 1 + q * 6.2, c - a, 2.6); if (k === 1 || k === 4) { g.fillStyle = '#d9dcda'; g.fillRect(a + 6, y + 8, 16, 7); g.fillRect(a + (c - a) * 0.36, y + 34, 17, 34); g.fillStyle = '#5a5c5c'; for (let q = 0; q < 4; q++) g.fillRect(a + (c - a) * 0.36 + 3 + q * 4, y + 37, 1.5, 28); } if (k === 4 || (k === 0 && room < 3)) { g.fillStyle = '#b39674'; g.fillRect(k ? c - 24 : a, y + 46, k ? 24 : c - a, 32); } } }
}));
/** their long faces: bluish glass, a thin line at every storey · 6 × 8.2 m, two storeys */
const curtain = night => once('curtain' + night, () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(19); g.fillStyle = night ? '#000' : '#5d7487'; g.fillRect(0, 0, w, h);
  for (let s = 0; s < 2; s++) for (let i = 0; i < 4; i++) { const x = i * w / 4, y = s * h / 2, v = 0.82 + R() * 0.36; if (night) { if (R() < 0.13) { g.fillStyle = R() < 0.75 ? '#dbe6ff' : '#ffe8c0'; g.fillRect(x + 3, y + h * 0.14, w / 4 - 6, h * 0.3); } continue; } g.fillStyle = `rgb(${104 * v | 0},${130 * v | 0},${152 * v | 0})`; g.fillRect(x, y + h * 0.12, w / 4, h * 0.38); g.fillStyle = `rgb(${66 * v | 0},${82 * v | 0},${98 * v | 0})`; g.fillRect(x, y, w / 4, h * 0.12); g.fillStyle = '#33414d'; g.fillRect(x, y, 3, h / 2); g.fillRect(x, y + h * 0.12, w / 4, 3); }
}));
const SKIN = { strip: [strip, 0.16, 0.35], end: [endFace, 0.72, 0], curtain: [curtain, 0.2, 0.4] };
/** the k-th storey's strip of windows starts elsewhere in the picture, so that no two storeys are lit alike */
const from = k => ({ uvr: [1, 1, ((k * 5 + (k * k) % 7) % 8) / 8] });
/** such a face as a material whose windows shine in the evening (itpark.js `env.late`) */
const skin = (env, k) => { const [f, roughness, metalness] = SKIN[k]; return env.late('skin ' + k, 0.8, () => ({ map: f(false), emissiveMap: f(true), emissive: '#ffffff', emissiveIntensity: 0, roughness, metalness })); };

/* ── La Guardia Flats 1 ── */
const FLATS = [[-101, -76.2], [-117.7, -42.7], [-124, -45.9], [-124.6, -44.7], [-135.3, -50], [-134.4, -52], [-137.6, -53.6], [-134.4, -60], [-135.4, -60.5], [-122.4, -86.7]], BAY = 4.05, ST = 3.1;
const picket = () => mk('picket', () => { const t = canvasTex(128, 128, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#4c4a47'; for (let i = 0; i < 8; i++) g.fillRect(i * w / 8 + 4, 0, 5, h); g.fillRect(0, 0, w, 7); g.fillRect(0, h - 14, w, 6); }); return new THREE.MeshStandardMaterial({ map: t, alphaTest: 0.4, side: THREE.DoubleSide, roughness: 0.7 }); });
/** what each flat shows on its gallery: a white door of two glazed leaves, a high window, the box of the air conditioner and its pipe */
const flat = (k, m) => once('flat' + k, () => thing(b => {
  const w = paint('#e9e8e4'), gl = tone('#5d6a72', 1, 'mirror'), X = x => (m ? -x : x), box = (mat, x0, y0, z0, x1, y1, z1) => b.box(mat, Math.min(X(x0), X(x1)), y0, z0, Math.max(X(x0), X(x1)), y1, z1, { cast: false });
  box(w, 0.1, 0, -0.05, 1.5, 2.16, 0); box(gl, 0.2, 0.9, -0.056, 0.74, 2.05, -0.05); box(gl, 0.86, 0.9, -0.056, 1.4, 2.05, -0.05); box(paint('#c9c7c2'), 0.77, 0, -0.058, 0.83, 2.1, -0.05);
  box(w, -1.35, 1.45, -0.05, -0.35, 2.1, 0); box(gl, -1.28, 1.51, -0.055, -0.42, 2.04, -0.05); box(paint('#dcdbd6', 'satin'), -0.28, 1.72, -0.42, 0.02 + 0.02, 2.12, 0); box(paint('#8b8c8a'), -0.24, 1.76, -0.425, 0, 2.08, -0.42);
  b.bar(w, X(-0.1), 1.72, -0.2, X(-0.1), 1.35, -0.2, 0.05); b.bar(w, X(-0.1), 1.35, -0.2, X(-1.9), 1.2, -0.2, 0.05);
}));
export function flats(b, env, parent) {
  const tan = P.plaster('#a2988a', 31, 0.6), wh = paint('#b6b3ac'), roof = paint('#8f9091'), R = rng(23), Y = STREET - 0.2, y0 = Y + 6.4, n = 10, top = y0 + n * ST, doors = [[], []], hang = ['#8a4b46', '#4f6380', '#cfccc4', '#56756b', '#a58c58', '#66607a', '#2f3a48', '#a98790'];
  const ring = sides(b, FLATS, 0, (i, L) => {
    if (i !== 0) {                                                                                                       // the other sides: tan, small windows two a storey
      b.wall(tan, 0, L, Y, top, 0, [], { uv: [5, 5] }); if (L > 6) for (let s = 0; s < n; s++) for (const x of spread(2.2, L - 2.2, 4.1)) { b.box(wh, x - 0.6, y0 + s * ST + 1, -0.04, x + 0.6, y0 + s * ST + 2.2, 0, { cast: false }); b.quad(R() < 0.16 ? env.pane('#ffdba4', 0.55) : tone('#5a6770', 0.8 + R() * 0.4, 'mirror'), '-z', x, y0 + s * ST + 1.6, -0.045, 1.06, 1.06, { cast: false }); } return;
    }
    const D = 1.3, bays = Math.floor(L / BAY), x0 = (L - bays * BAY) / 2;
    b.wall(tan, 0, L, Y, top, D, [], { uv: [5, 5] }); b.wall(P.conc('#9d9b95', 32, 4), 0, L, Y, y0 - 0.1, 0.3, [], { uv: [3, 3] }); for (let k = 0; k < bays; k++) { b.quad(paint('#2f3236'), '-z', x0 + (k + 0.5) * BAY, Y + 4.6, 0.29, BAY - 0.9, 1.9, { cast: false }); b.quad(paint('#c5c3bc'), '-z', x0 + (k + 0.5) * BAY, Y + 1.6, 0.29, BAY - 1.2, 2.7, { cast: false }); }
    for (let k = 0; k <= bays; k++) b.box(wh, x0 + k * BAY - 0.09, y0 - 0.2, -0.02, x0 + k * BAY + 0.09, top, D);
    for (let s = 0; s <= n; s++) { const y = y0 + s * ST; b.box(paint('#9f968a'), 0, y - 0.13, 0.02, L, y, D); b.box(wh, 0, y - 0.2, -0.05, L, y + 0.03, 0.03); if (s === n) break; if (s < 2) b.box(tan, 0, y, -0.02, L, y + 1.0, 0.1, { uv: [5, 5] }); else { b.quad(picket(), '-z', L / 2, y + 0.52, 0, L, 0.98, { uv: [1.2, 0.98], cast: false }); b.box(paint('#4c4a47'), 0, y + 0.99, -0.03, L, y + 1.04, 0.03, { cast: false }); }
      for (let k = 0; k < bays; k++) { const x = x0 + (k + 0.5) * BAY; doors[k % 2].push([x, y, D]); if (R() < 0.13) b.quad(env.pane('#ffdba4', 0.55), '-z', x + (k % 2 ? -0.8 : 0.8), y + 1.45, D - 0.062, 1.1, 1.1, { cast: false }); if (s < 2) continue;
        if (R() < 0.26) { const m = 1 + R() * 3 | 0; for (let q = 0; q < m; q++) { const X = x - 1.6 + R() * 3.2, h = 0.45 + R() * 0.5; b.quad(paint(hang[R() * 8 | 0], 'cloth'), '-z', X, y + (R() < 0.5 ? 1.02 : 1.75) - h / 2, R() < 0.5 ? -0.03 : 0.5, 0.35 + R() * 0.3, h, { cast: false }); } } if (R() < 0.3) { const X = x - 1.5 + R() * 3; b.box(paint(['#d9d6cd', '#7a4d36', '#5b7f5a', '#3d434a'][R() * 4 | 0]), X, y, 0.35, X + 0.5, y + 0.45 + R() * 0.45, 0.85, { cast: false }); } } }
    for (const m of [0, 1]) for (const q of flat(m, m)) { for (const [x, y, z] of doors[m]) b.put(q.mat, q.geo, x, y, z, 0, 1, { cast: false }); }
  });
  /* the low gabled roof with its white eaves; the water tanks behind the ridge */
  const A = ring[0], B_ = ring[1]; b.frame(A[0], A[1], Math.atan2(B_[1] - A[1], B_[0] - A[0]) * 180 / Math.PI, () => { const L = Math.hypot(B_[0] - A[0], B_[1] - A[1]), W = 24, h = 2.6; b.slab(paint('#c9c1b0'), [[-0.5, -0.4], [L + 0.5, -0.4], [L + 0.5, W + 0.4], [-0.5, W + 0.4]], top, top + 0.12, { bottom: true }); for (const s of [0, 1]) { const q = s ? [[L + 0.6, top + 0.1, W + 0.6], [-0.6, top + 0.1, W + 0.6], [-0.6, top + h, W / 2], [L + 0.6, top + h, W / 2]] : [[-0.6, top + 0.1, -0.6], [L + 0.6, top + 0.1, -0.6], [L + 0.6, top + h, W / 2], [-0.6, top + h, W / 2]]; b.face(roof, q.slice().reverse()); b.face(roof, q); } b.box(wh, -0.6, top - 0.05, -0.68, L + 0.6, top + 0.24, -0.58); for (const x of [-0.6, L + 0.5]) for (const s of [0, 1]) b.bar(wh, x, top + 0.12, s ? W + 0.6 : -0.6, x, top + h + 0.02, W / 2, 0.16); for (const x of [-0.45, L + 0.45]) for (const q of [[[x, top, -0.4], [x, top, W], [x, top + h, W / 2]], [[x, top, W], [x, top, -0.4], [x, top + h, W / 2]]]) b.face(tan, q); for (const x of [L * 0.62, L * 0.72]) b.cyl(paint('#c8bda6'), x, top + 1.6, W * 0.62, 1.1, 2.8, { seg: 14 }); });
}

/* ── eBloc 2, as the night pictures from before his door have it (IMG_4820, 4635) and the pyramid's (5139): a white body with great windows, a dark storey set back over it, a dark block with strips of windows at the east corner; the heights fitted over the three pictures, good to a storey ── */
const EB2 = [[-34.3, 0.3], [28.1, 31], [51.7, 48.3], [45.5, 60.8], [41.7, 58.9], [37.6, 67.3], [28.2, 62.6], [27.2, 64.6], [20.2, 61.2], [17.8, 66], [-35.2, 40], [-32.8, 35.1], [-39.5, 31.7], [-38.6, 29.8], [-47, 25.7]];
export function ebloc2(b, env) {
  const R = rng(15), white = P.panelWhite(), dark = P.panelGrey(), uv = [4.2, 6.7], uvD = [6.4, 6.5], rev = paint('#cfd4da', 'satin'), fr = paint('#2b3136', 'satin'), st = skin(env, 'strip'), shine = env.pane('#9fc2ff', 0.6), Y = v => v - STREET, F = 7.3, SH = 4.15, S1 = 57.5, W0 = 52.5, B1 = 61, T1 = 68.2;
  /* a strip of windows at every storey from x0 to x1, those lower than `top`; lit(k): which share of the k-th from above burns in the evening */
  const bands = (x0, x1, top, lit, z = -0.03) => { for (let k = 0, y = S1; y > 9; k++, y -= SH) if (y < top) b.panes(x0, x1, Y(y - 2.15), Y(y), z, Math.max(1, Math.round((x1 - x0) / 1.42)), 1, { t: 0.05, dp: 0.08, frame: fr, glass: '#6f767b', vary: 0.14, R, lit: [lit(k), shine] }); };
  /* the great windows, each through two storeys with a slab between; the upper storey of the highest row burns all along */
  const ROWS = [43.4, 35.1, 26.8, 18.5, 10.2], great = (L, y1, xs, x0 = 0, x1 = L) => { const hs = xs.flatMap(x => ROWS.map(y => [x, Y(y), x + 5.65, Y(y + 5.9)])); b.wall(white, x0, x1, F, Y(y1), 0, hs, { uv, deep: 0.24, reveal: rev }); xs.forEach((x, c) => ROWS.forEach((y, r) => { const p = r === 0 ? 0.96 : [0, 0.12, 0.5, 0.06, 0.2][(r * 2 + c) % 5], o = { t: 0.06, dp: 0.1, glass: '#868a8c', vary: 0.1, R }; b.panes(x, x + 5.65, Y(y + 2.8), Y(y + 5.9), 0.19, 5, 2, { ...o, lit: [p, shine] }); b.panes(x, x + 5.65, Y(y), Y(y + 2.4), 0.19, 5, 2, { ...o, lit: [r === 0 && c === xs.length - 1 ? 0.8 : 0.05, shine] }); b.box(rev, x, Y(y + 2.4), 0.14, x + 5.65, Y(y + 2.8), 0.24, { cast: false }); })); };
  const ring = sides(b, EB2, STREET, (i, L) => {
    if (i === 0) {
      great(L, W0, [13.2, 21.65, 30.1, 38.55, 47, 55.45], 0, 66.3); b.wall(white, 0, 9, Y(W0), Y(59), 0, [], { uv }); b.push(9, 0, 0, 90); b.wall(white, 0, 6, Y(W0), Y(59), 0, [], { uv }); b.pop(); bands(0.05, 6.3, 58.6, k => [0.1, 0.4, 0, 0.6, 0.1][k % 5]); b.wall(dark, 66.3, L, F, Y(B1), 0, [], { uv: uvD }); bands(66.4, L, B1, k => (k === 0 || k === 2 ? 0.9 : 0.1)); shops(b, env, L, F);
      /* over the white part, set back: grey panels, a strip of windows, lit towards the corner */
      b.wall(dark, 9, 66.3, Y(W0), Y(B1), 2.2, [], { uv: uvD }); b.panes(12, 50, Y(54.6), Y(56.6), 2.17, 26, 1, { t: 0.05, frame: fr, glass: '#6f767b', vary: 0.14, R, lit: [0.08, shine] }); b.panes(50, 66, Y(54.6), Y(56.6), 2.17, 11, 1, { t: 0.05, frame: fr, glass: '#6f767b', vary: 0.14, R, lit: [0.92, shine] }); b.box(paint('#8b9196'), 0, Y(W0) - 0.05, 0, 66.3, Y(W0) + 0.05, 30, { cast: false }); b.box(paint('#a5a9ab'), 9, Y(B1) - 0.1, 2.2, 66.3, Y(B1), 30); b.box(paint('#9aa0a3'), 24, Y(B1), 10, 50, Y(B1) + 3.6, 24);
    } else if (i === 1) { b.wall(dark, 0, L, F, Y(B1 - 1.1), 0, [], { uv: uvD }); b.wall(dark, 0, 8.5, Y(B1 - 1.1), Y(B1), 0, [], { uv: uvD }); bands(0, 8.4, B1, k => [0.95, 0.06, 0.95, 0.9, 0.1, 0.4, 0.1, 0.85, 0.1][k] ?? 0.1); bands(8.6, L, B1, k => [0.72, 0.05, 0.97, 0.04, 0.05, 0.86, 0.12, 0.95, 0.06][k] ?? 0.1); shops(b, env, L, F, 'east'); }
    else if (i === 14) { great(L, 59, [8.9, 17.3], 0, L - 1.8); b.wall(white, L - 1.8, L, F, Y(59), 0, [], { uv }); bands(L - 1.8, L - 0.05, 58.6, () => 0.1); b.wall(P.panelDark(), 0, L, 0, F, 0.1, [], { uv: [2, 2] }); }
    else { const d = i === 2; b.wall(d ? dark : white, 0, L, F, Y(d ? B1 - 1.1 : 55), 0, [], { uv: d ? uvD : uv }); if (d) bands(0.1, L - 0.4, B1, k => [0.5, 0.05, 0.9, 0.1, 0.05, 0.6, 0.1, 0.8][k] ?? 0.1); else if (L > 12) for (let y = 49.2; y > 9; y -= 2 * SH) b.quad(st, '-z', L / 2, Y(y - 1), -0.03, L - 5, 1.9, { uv: [11.2, 1.9], cast: false }); b.wall(P.conc('#b9b7b0', 33, 3), 0, L, 0, F, 0.02, [], { uv: [3, 3] }); }
  });
  b.slab(paint('#a5a9ab'), ring, W0 - 0.6, W0 - 0.5);
  /* the block at the east corner rises a storey and a half over the rest, its head all glass, crossed by thin rods, its ceiling lights to be seen from I. Villa Street (IMG_4635, 4820) */
  const [p1, p2, p3] = [ring[1], ring[2], ring[3]], L1 = Math.hypot(p2[0] - p1[0], p2[1] - p1[1]), t = [(p2[0] - p1[0]) / L1, (p2[1] - p1[1]) / L1], q0 = [p1[0] + t[0] * 8.5, p1[1] + t[1] * 8.5], q3 = [p3[0] - t[0] * 20.8, p3[1] - t[1] * 20.8], tw = [q0, p2, p3, q3], glow = env.pane('#9dc1ff', 0.6), tube = env.late('ceiling lights', 2.4, { color: '#dfe4e8', emissive: '#e6f0ff', emissiveIntensity: 0 });
  sides(b, tw, 0, (i, L) => { const g = i < 2; b.wall(dark, 0, L, B1 - 1.1, T1, 0, g ? [[0.5, 59.95, L - 0.5, 67]] : [], { uv: uvD, deep: 0.1, reveal: fr }); if (!g) return; b.panes(0.5, L - 0.5, 59.95, 67, 0.08, Math.round(L / 1.55), 5, { t: 0.05, dp: 0.1, frame: fr, glass: '#7c848a', vary: 0.12, R, lit: [0.94, glow] }); for (let k = 0; k + 0.5 < L / 6.6; k++) { const x = 0.8 + k * 6.6; b.bar(fr, x, 60.1, -0.03, Math.min(L - 0.6, x + 5.6), 66.9, -0.03, 0.05); b.bar(fr, x, 66.9, -0.03, Math.min(L - 0.6, x + 5.6), 60.1, -0.03, 0.05); } for (const y of [66.35, 65.2]) for (let x = 1.2; x < L - 1.4; x += 2.3) if (R() < 0.75) b.box(tube, x, y, 0.0, x + 0.95, y + 0.13, 0.03, { cast: false }); });
  b.slab(paint('#9aa0a3'), tw, T1 - 0.5, T1 - 0.4); { const c = [(q0[0] + p3[0]) / 2, (q0[1] + p3[1]) / 2]; b.bar(paint('#b8bcbe', 'metal'), c[0], T1 - 0.4, c[1], c[0], T1 + 4.2, c[1], 0.06); b.sphere(env.late('roof light', 3, { color: '#c9e6dc', emissive: '#8fffd9', emissiveIntensity: 0 }), c[0], T1 + 4.3, c[1], 0.32, { seg: 8 }); }
}
/* ── HM Tower, behind Skyrise 4 and of its kind: the white wound round the corner between them, a railing over it (IMG_4635, 4820); drawn round the map's own block, which is lower ── */
export function hmTower(b, env) {
  const ring = [[59.2, 104.3], [91.6, 123.6], [39.2, 208.6], [6.4, 189.1]], st = skin(env, 'strip'), dk = P.panelDark(), wh = P.panelWhite(), edge = paint('#f1f3f4', 'satin'), top = 63.5; sides(b, ring, 0, (i, L) => { b.quad(dk, '-z', L / 2, top / 2, 0, L, top, { uv: [2.6, 2.6] }); const west = i === 3; if (west) { b.quad(wh, '-z', L - 23, (top + 7) / 2, -0.07, 46, top - 7, { uv: [4.2, 6.7] }); for (const y of [top + 1.1, top + 2.4]) b.box(edge, L - 46, y, -0.1, L, y + 0.12, 0.1, { cast: false }); for (let x = L - 46; x <= L; x += 2.3) b.box(edge, x - 0.05, top, -0.1, x + 0.05, top + 2.4, 0.1, { cast: false }); } for (let y = top - 4.6, k = 0; y > 8; y -= 4.2, k++) b.quad(st, '-z', L / 2, y, -0.1, L - 1.6, 1.9, { uv: [11.2, 1.9], ...from(k + i * 2 + 1), cast: false }); });
  b.slab(paint('#8d9295'), ring, top - 0.1, top);
}
/** where eBloc 2's bays stand along a side: [x0, x1, name, its board's colours]; how high the ground lies there over the street before the garden (the street climbs along the building: lay.js height) */
export const BAYS = { '': [[0, 8, ''], [8, 17, 'BANK', '#1f3c78', '#ffffff'], [17, 26, 'KFC', '#b4262c', '#ffffff'], [26, 35, 'CHATIME', '#5b2b7b', '#ffffff'], [35, 44, 'ARMYNAVY', '#2d3a2b', '#f1e8cf'], [44, 53, 'LIBERTEA', '#b3322e', '#ffffff'], [53, 62, 'PHARMACY', '#e9e9e4', '#1d6b45'], [62, 69.5, '']], east: [[0, 4, ''], [4, 12, 'YELLOW CAB', '#f3c21d', '#17191c'], [12, 20, 'STARBUCKS COFFEE', '#1d4b3a', '#ffffff'], [20, 29.2, '', '#33383d', '#fff']] };
export const rise = (b, x) => { const e = b.m.elements, z = -1.3; return Math.max(0, height(e[0] * x + e[8] * z + e[12], e[2] * x + e[10] * z + e[14]) - STREET); };
/** its ground floor: glass between dark posts, the shops' names in plain letters (which stood where: the map's of today), each bay's floor as high as the street before it, a dark lintel over all */
function shops(b, env, L, F, k = '') {
  const d = P.panelDark(), gl = env.glass, fr = paint('#2a2e31', 'satin'), S = env.sheet, warm = paint('#e2d3b8');
  for (const [x0, X1, t, bg, fg] of BAYS[k]) {
    const x1 = Math.min(L, X1), h = Math.max(rise(b, x0), rise(b, x1)), top = h + 3.9; b.push(0, h, 0, 0);
    b.box(P.shopTile(), x0, -2.6, -0.6, x1, 0.15, 4.4, { uv: [1.2, 1.2] }); b.box(d, x0, 3.9, -0.5, x1, F - h, 0.4, { uv: [2, 2] }); b.quad(paint('#cfcdc6'), '-y', (x0 + x1) / 2, 3.9, 3.7, x1 - x0, 6.8, { cast: false }); for (const x of [x0, x1]) b.box(warm, x - 0.05, 0.15 - 0.4, 2.6, x + 0.05, 3.9, 7);
    b.open(x0, -1.2, x1, 2.4); b.floor(x0, -0.6, x1, 2.5, 0.15); if (!bg) { b.box(d, x0, 0, 0.35, x1, 3.9, 0.5, { uv: [2, 2], solid: true }); b.pop(); continue; }
    b.quad(gl, '-z', (x0 + x1) / 2, 2.1, 2.6, x1 - x0, 3.9, { cast: false }); for (const x of spread(x0, x1, 1.5)) b.box(fr, x - 0.03, 0.15, 2.55, x + 0.03, 3.9, 2.65, { cast: false }); b.box(fr, x0, 2.62, 2.56, x1, 2.68, 2.64, { cast: false }); for (const x of [-0.12, 0.12]) b.box(fr, (x0 + x1) / 2 + x - 0.015, 0.9, 2.48, (x0 + x1) / 2 + x + 0.015, 1.7, 2.52, { cast: false }); b.box(warm, x0, 0.15, 6.9, x1, 3.9, 7);
    if (k) b.box(paint('#c8b79a'), x0 + 0.05, 0.15, 5.6, x1 - 2, 1.2, 6.2); for (const x of spread(x0 + 1, x1 - 1, 2.6)) { b.box(env.lamp('#ffe2b0', 2.2, 0.95, 0.9), x - 0.3, 3.82, 4, x + 0.3, 3.86, 4.6); b.lamp(x, 2.9, 4.2, '#ffd9a0', k ? 7 : 3.2, 0.6); }
    if (t) b.sign(S, S.board('eb2 ' + t, 420, 60, bg, [[t, 40, fg, '900', 0.52]]), (x0 + x1) / 2, 3.35, 2.5, 4.2, 0.6, 0, { lit: true }); b.solid(x0, -3, 2.5, x1, 4, 2.8); b.pop();
  }
  for (const x of spread(0.6, L - 0.6, 9)) b.box(d, x - 0.5, 0, -0.4, x + 0.5, F - 0.1, 0.6, { uv: [2, 2], solid: true });
}

/* ── the hotel over the mall: its slab, what is dark and what is white, its window columns, measured off IMG_5131 (the map draws it longer and thinner) ── */
const SEDA = [[114.4, 61.3], [123.7, 45.9], [175.1, 76.3], [165.8, 91.7]], MALL = 19.7;
export function seda(b, env) {
  const dk = P.panelDark(), wh = P.panelWhite(), R = rng(27), gl = () => (R() < 0.2 ? env.pane('#ffd9a0', 0.8) : tone('#5d6b78', 0.75 + R() * 0.55, 'mirror')), fr = paint('#3a3e43', 'satin'), W = 56.4, T = 64.4, ST = 3.42, two = (x, y, w = 2.2) => { b.box(fr, x - w / 2 - 0.08, y - 0.08, -0.06, x + w / 2 + 0.08, y + 1.98, 0.02, { cast: false }); for (const s of [-1, 1]) b.quad(gl(), '-z', x + s * w * 0.25, y + 0.95, -0.07, w * 0.46, 1.82, { cast: false }); };
  const ring = sides(b, SEDA, 0, (i, L) => {
    if (L > 40) { const front = i === 1, X = u => (1 - u) * L; b.quad(wh, '-z', L / 2, (MALL + W) / 2, 0, L, W - MALL, { uv: [4.2, 6.7] }); b.box(dk, 0, W, -0.12, L, T, 0.3, { uv: [2.6, 2.6] }); b.box(paint('#2b2e33'), 0, W - 0.12, -0.5, L * 0.2, W + 0.1, 0); b.box(paint('#2b2e33'), 0, W + 3.2, -0.5, L * 0.2, W + 3.42, 0);
      for (const u of [0.17, 0.24, 0.62, 0.69, 0.77, 0.92]) { b.box(paint('#4b4f55'), X(u) - 0.55, MALL, -0.05, X(u) + 0.55, W, 0, { cast: false }); for (let y = W - ST, k = 0; y > MALL; y -= ST, k++) b.quad(gl(), '-z', X(u) + (k % 2 ? 0.06 : -0.06), y + 1.4, -0.06, 0.86, 1.9, { cast: false }); b.quad(gl(), '-z', X(u), W + 1.7, -0.14, 0.95, 2.1, { cast: false }); } for (const u of front ? [0.51, 0.97] : [0.08, 0.4]) for (let y = W - ST + 0.5; y > MALL; y -= ST) two(X(u), y); two(X(0.97), W + 0.7); two(X(0.51), W + 6);
    } else { const X = u => (1 - u) * L; b.quad(wh, '-z', X(0.27), (MALL + W) / 2, 0, L * 0.54, W - MALL, { uv: [4.2, 6.7] }); b.box(dk, 0, MALL, -0.1, L * 0.44, T, 0.3, { uv: [2.6, 2.6] }); b.quad(paint('#b9bcc0'), '-z', X(0.52), (MALL + W) / 2, -0.02, L * 0.07, W - MALL, { cast: false }); b.box(dk, 0, W, -0.12, L, T, 0.3, { uv: [2.6, 2.6] }); for (const y of [W, W + 3.3]) b.box(paint('#2b2e33'), -0.4, y - 0.1, -0.6, L + 0.3, y + 0.1, 0); for (let y = W - ST + 0.5, k = 0; y > MALL; y -= ST, k++) { two(X(0.3), y, 2.6); if (k < 3) two(X(0.76), y, 2.4); } two(X(0.3), W + 0.7, 2.6); two(X(0.76), W + 0.7, 2.4); }
  });
  b.slab(paint('#8d9194'), ring, T - 0.2, T); b.frame(123.7, 45.9, Math.atan2(76.3 - 45.9, 175.1 - 123.7) * 180 / Math.PI, () => { const L = 59.7, D = 18, rail = P.film('#cfe0e4', 0.4); b.box(dk, L * 0.42, T, 0, L, 71.2, D, { uv: [2.6, 2.6] }); b.box(paint('#dfe1de', 'satin'), L * 0.4, 71.2, -0.8, L + 0.9, 72.1, D + 0.6); b.box(paint('#dfe1de', 'satin'), L - 0.1, MALL, -0.3, L + 0.7, 71.3, 0.4); b.box(paint('#a5876a'), L * 0.4, T, 1.5, L * 0.42, 71.1, D - 1); b.box(dk, 1.2, T, -0.05, L * 0.19, 69.8, 9, { uv: [2.6, 2.6] }); b.box(paint('#c9b48f'), 0.3, T, 0.4, 1.2, 69.8, 5); for (const [x0, x1] of [[L * 0.19, L * 0.42], [0, 1.4]]) { b.quad(rail, '-z', (x0 + x1) / 2, T + 0.65, 0.05, x1 - x0, 1.3, { cast: false }); b.box(paint('#e6e9e8', 'satin'), x0, T + 1.26, 0, x1, T + 1.34, 0.08, { cast: false }); } });
}

/* ── Central Bloc's towers: brown and tan at the ends with white fins that rise over the roof, a crown of glass at the corners; along the sides white fins before glass (IMG_5131, 5132, solved: 97.6 and some 80 m high, their ends 43 m wide, wider than the map's) ── */
export function central(b, env) {
  const end = skin(env, 'end'), cu = skin(env, 'curtain'), st = skin(env, 'strip'), wh = paint('#e8eaea', 'satin'), SH = 3.88, R = rng(71), box = (x0, x1, y0, y1) => b.panes(x0, x1, y0, y1, -0.1, 6, 4, { t: 0.14, dp: 0.12, frame: wh, glass: '#74838a', R, lit: [0.03, env.pane('#dfe9ff', 0.8)] });
  const one = (ring, top) => { const Y1 = top - 7.34, Y0 = Y1 - Math.ceil((Y1 - 17) / SH) * SH; sides(b, ring, 0, (i, L) => {
    if (L < 48) { const X = u => (1 - u) * L;
      b.quad(end, '-z', L / 2, (Y0 + Y1) / 2, 0, L, Y1 - Y0, { uv: [L, 4 * SH] }); b.quad(paint('#a5886a'), '-z', L / 2, (Y1 + top) / 2, 0, L, top - Y1, { cast: false }); b.quad(paint('#6a655f'), '-z', L / 2, Y1 + 0.45, -0.02, L, 0.9, { cast: false }); b.quad(paint('#b3b7b6'), '-z', X(0.495), (Y1 + top) / 2, -0.03, L * 0.43, top - Y1, { cast: false }); for (let k = 0; k < 6; k++) { b.quad(paint('#46464a'), '-z', X(FIN[k] + 0.035), Y1 + 2.7, -0.05, L * 0.054, 3.1, { cast: false }); for (let q = 0; q < 8; q++) b.quad(paint('#8f8b84'), '-z', X(FIN[k] + 0.035), Y1 + 1.35 + q * 0.38, -0.07, L * 0.054, 0.16, { cast: false }); } box(X(0.21), X(0), Y1 + 0.9, top); box(X(1), X(0.77), Y1 + 0.9, top);
      for (const u of FIN) b.box(wh, X(u) - 0.17, Y0, -0.95, X(u) + 0.17, top + 2.5, 0.1);
    } else { const near = i === 0 ? 0 : 1, X = x => (near ? L - x : x), bx = (m, x0, y0, z0, x1, y1, z1) => b.box(m, Math.min(X(x0), X(x1)), y0, z0, Math.max(X(x0), X(x1)), y1, z1, { cast: false }), Yf = top - 23.4;
      b.quad(cu, '-z', L / 2, (top + Y0) / 2, 0, L, top - Y0, { uv: [6, 2 * SH] }); for (let y = top - 6.6; y > Yf + 2; y -= SH) { b.box(paint('#a9b7c4', 'satin'), 0, y - SH + 1.95, -0.06, L, y, 0, { cast: false }); b.quad(st, '-z', L / 2, y - SH + 1.0, -0.05, L, 1.85, { uv: [11.2, 1.85], ...from(Math.round(y) + i), cast: false }); } for (let y = Yf; y > Y0; y -= SH) b.box(paint('#a9b7c4', 'satin'), 0, y - 1.7, -0.06, L, y, 0, { cast: false }); for (let x = 7.4; x < L - 6; x += 1.8) bx(paint('#cdd7e2', 'satin'), x - 0.11, Y0, -0.16, x + 0.11, Yf, 0.02); bx(wh, 5.6, Yf - 0.2, -0.3, L - 5.6, Yf + 1.0, 0.02); for (const x of [5.6, L - 5.6]) bx(wh, x - 0.4, Y0, -0.3, x + 0.4, Yf + 1, 0.02); for (let x = 0; x <= L + 0.1; x += L / 26) bx(wh, x - 0.05, top - 6.4, -0.12, x + 0.05, top, 0); for (const y of [top - 6.4, top - 3.2, top - 0.1]) b.box(wh, 0, y - 0.07, -0.12, L, y + 0.07, 0, { cast: false }); }
  }); b.slab(paint('#8a9094'), ring, top - 0.4, top - 0.2); const c = [0, 1].map(k => ring.reduce((s, p) => s + p[k], 0) / ring.length); b.frame(c[0], c[1], 32, () => { b.box(paint('#a2a8ab'), -12, top - 0.3, -8, 12, top + 2.2, 8); }); };
  one([[164.2, -60.5], [214.4, -30.7], [192.6, 6.1], [142.4, -23.7]], 97.6); one([[227.7, -19.8], [284.1, 13.7], [262.3, 50.5], [205.9, 17.0]], 80);
}

/* ── Skyrise 4: dark, a strip of windows a storey; a white band wound aslant round its north corner, windows and all, white ribs over it (IMG_4635, 5131) ── */
export function skyrise4(b, env) {
  const ring = [[78.5, 72.6], [110.5, 92.1], [90.6, 124.3], [58.7, 104.8]], st = skin(env, 'strip'), dk = P.panelDark(), wh = P.panelWhite(), edge = paint('#f1f3f4', 'satin'), top = 67, F = 7.2, S = 4.2, rows = Array.from({ length: 14 }, (_, k) => top - 5.6 - k * S);
  sides(b, ring, 0, (i, L) => {
    b.quad(i === 3 ? P.panelTan() : dk, '-z', L / 2, (top + F) / 2, 0, L, top - F, { uv: [2.6, 2.6] }); b.quad(P.conc('#a8a9a8', 34, 3), '-z', L / 2, F / 2, 0, L, F, { uv: [3, 3] }); rows.forEach((y, k) => { if (y > F) b.quad(st, '-z', L / 2, y, -0.03, L - 0.6, 1.9, { uv: [11.2, 1.9], ...from(k + i * 3), cast: false }); });
    if (i !== 0 && i !== 3) return;
    /* how far the white reaches from the corner at a height: on the north face less and less towards the ground, on the west face more and more */
    const e = i === 0 ? y => 0.25 + (y - F) * 0.379 : y => 7.4 + (top - y) * 0.29, X = d => (i === 0 ? d : L - d), quad = (m, z, a, c, y0, y1, uv, u0 = 0) => { const q = [[a(y0), y0], [a(y1), y1], [c(y1), y1], [c(y0), y0]].map(([d, y]) => [[X(d), y, z], [d / uv[0] + u0, (y - y0) / uv[1]]]), o = i === 0 ? q : q.reverse(); b.face(m, o.map(v => v[0]), { uv: o.map(v => v[1]), cast: false }); };
    quad(wh, -0.07, () => 0, e, F, top, [4.2, 6.7]); quad(edge, -0.12, y => e(y) - 0.9, e, F, top, [1, 1]); rows.forEach((y, k) => { if (e(y) > 2.6 && y > F) quad(st, -0.1, () => 0.2, z => e(z) - 1.5, y - 0.95, y + 0.95, [11.2, 1.9], from(k + 5 + i).uvr[2]); });
    if (i === 3) { const D = y => 37.8 - (y - 8) * 0 - Math.max(0, (63 - y) * 0.504), Q = (m, z, a, c, y0, y1, uv, u0 = 0) => { const q = [[a(y0), y0], [a(y1), y1], [c(y1), y1], [c(y0), y0]].map(([d, y]) => [[L - d, y, z], [d / uv[0] + u0, (y - y0) / uv[1]]]).reverse(); b.face(m, q.map(v => v[0]), { uv: q.map(v => v[1]), cast: false }); }; Q(wh, -0.075, D, () => 37.8, 34, 63, [4.2, 6.7]); Q(edge, -0.125, D, y => D(y) + 0.8, 34, 63, [1, 1]); rows.forEach((y, k) => { if (y > 35 && y < 60) Q(st, -0.105, z => D(z) + 1.4, () => 37.7, y - 0.95, y + 0.95, [11.2, 1.9], from(k + 2).uvr[2]); }); }
    if (i === 0) { const w = e(top); b.box(edge, -0.4, top + 3.9, -0.7, w + 0.6, top + 4.35, 0.5); for (let k = 0; k < 9; k++) { const x = 0.3 + k * (w - 0.6) / 8; b.bar(edge, x + 0.5, top + 4.0, -0.3, x - 0.5, top - 0.1, 0.4, 0.34, { t2: 0.7 }); } }
  }); b.slab(paint('#8d9295'), ring, top - 0.2, top); b.frame(84, 98, 31, () => b.box(paint('#a5aaad'), -9, top, -8, 9, top + 3.0, 8));
}
