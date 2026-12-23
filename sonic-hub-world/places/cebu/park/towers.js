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
import { STREET } from './lay.js';

const area = r => r.reduce((s, p, i) => { const q = r[(i + 1) % r.length]; return s + p[0] * q[1] - q[0] * p[1]; }, 0);
/** works on each side of an outline in turn, in a frame whose x runs along it and whose fronts look out: fn(number, length) */
export function sides(b, ring, y, fn) { const r = area(ring) > 0 ? ring : ring.slice().reverse(); r.forEach((a, i) => { const c = r[(i + 1) % r.length], L = Math.hypot(c[0] - a[0], c[1] - a[1]); if (L > 0.05) b.frame(a[0], a[1], Math.atan2(c[1] - a[1], c[0] - a[0]) * 180 / Math.PI, () => fn(i, L, a, c), y); }); return r; }
const once = (() => { const c = new Map(); return (k, f) => { let v = c.get(k); if (!v) c.set(k, v = f()); return v; }; })();

/* ── what the towers' faces wear: a picture of a bay, one of what shines in it at night ── */
/** windows side by side in a strip: eight panes, each with its blind a little differently drawn */
const strip = night => once('strip' + night, () => canvasTex(1024, 128, (g, w, h) => {
  const R = rng(31); g.fillStyle = night ? '#000' : '#39434d'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 8; i++) { const x = i * w / 8, v = 0.75 + R() * 0.5, d = R() < 0.55 ? R() * 0.8 : 0, on = R() < 0.4; if (night) { if (on) { g.fillStyle = R() < 0.6 ? '#dfe8ff' : '#ffe6bb'; g.fillRect(x + 5, 4 + d * h * 0.3, w / 8 - 10, h - 8 - d * h * 0.3); } continue; } const q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, `rgb(${84 * v | 0},${100 * v | 0},${116 * v | 0})`); q.addColorStop(1, `rgb(${50 * v | 0},${62 * v | 0},${74 * v | 0})`); g.fillStyle = q; g.fillRect(x, 0, w / 8, h); if (d) { g.fillStyle = 'rgba(196,202,206,0.5)'; g.fillRect(x + 4, 0, w / 8 - 8, h * d); } g.fillStyle = '#23292e'; g.fillRect(x - 3, 0, 6, h); }
  if (!night) { g.fillStyle = '#23292e'; g.fillRect(0, 0, w, 5); g.fillRect(0, h - 5, w, 5); }
}));
/** the hotel's white wall: 4 m, two storeys: a pair of narrow windows a room, a pale joint between the rooms */
const hotel = night => once('hotel' + night, () => canvasTex(256, 384, (g, w, h) => {
  const R = rng(5); g.fillStyle = night ? '#000' : '#e2e4e4'; g.fillRect(0, 0, w, h); if (!night) { g.fillStyle = 'rgba(90,96,102,0.55)'; g.fillRect(0, 0, 3, h); for (const y of [0, h / 2]) g.fillRect(0, y, w, 2); }
  for (let s = 0; s < 2; s++) { const on = R() < 0.55; for (const x of [0.25, 0.62]) { const X = x * w, Y = s * h / 2 + h * 0.09, W = w * 0.15, H = h * 0.3; if (night) { if (on) { g.fillStyle = '#ffd9a0'; g.fillRect(X, Y, W, H); } } else { g.fillStyle = '#33393f'; g.fillRect(X - 3, Y - 3, W + 6, H + 6); const q = g.createLinearGradient(0, Y, 0, Y + H); q.addColorStop(0, '#6d7c88'); q.addColorStop(1, '#3d4852'); g.fillStyle = q; g.fillRect(X, Y, W, H); g.fillStyle = 'rgba(230,226,214,0.7)'; g.fillRect(X, Y, W * (0.2 + R() * 0.4), H); } } }
}));
/** Central Bloc's office towers, their narrow ends: panels of tan and brown, short strips of grey windows shifted from storey to storey · 14 × 16.4 m, four storeys */
const patch = night => once('patch' + night, () => canvasTex(512, 512, (g, w, h) => {
  const R = rng(77), sh = h / 4; g.fillStyle = night ? '#000' : '#b7a48d'; g.fillRect(0, 0, w, h);
  if (!night) for (let i = 0; i < 40; i++) { g.fillStyle = ['#a68f77', '#c4b49e', '#8d7762', '#b39c82'][R() * 4 | 0]; const x = Math.floor(R() * 8) * w / 8, y = Math.floor(R() * 8) * sh / 2; g.fillRect(x, y, w / 8, sh / 2); }
  for (let s = 0; s < 4; s++) { let x = -40 + R() * 70; while (x < w) { const L = 60 + R() * 110, y = s * sh + sh * 0.3; if (night) { if (R() < 0.34) for (let q = x; q < x + L; q += 26) if (R() < 0.55) { g.fillStyle = R() < 0.7 ? '#e6edff' : '#ffe3b0'; g.fillRect(q + 2, y + 2, 22, sh * 0.4 - 4); } } else { const v = 0.85 + R() * 0.3; g.fillStyle = `rgb(${72 * v | 0},${84 * v | 0},${94 * v | 0})`; g.fillRect(x, y, L, sh * 0.4); g.fillStyle = '#2c3339'; for (let q = x; q < x + L; q += 26) g.fillRect(q, y, 2, sh * 0.4); } x += L + 34 + R() * 60; } if (!night) { g.fillStyle = 'rgba(40,36,32,0.35)'; g.fillRect(0, s * sh, w, 2); } }
}));
/** their long faces: bluish glass, a thin line at every storey · 6 × 8.2 m, two storeys */
const curtain = night => once('curtain' + night, () => canvasTex(256, 256, (g, w, h) => {
  const R = rng(19); g.fillStyle = night ? '#000' : '#5d7487'; g.fillRect(0, 0, w, h);
  for (let s = 0; s < 2; s++) for (let i = 0; i < 4; i++) { const x = i * w / 4, y = s * h / 2, v = 0.82 + R() * 0.36; if (night) { if (R() < 0.13) { g.fillStyle = R() < 0.75 ? '#dbe6ff' : '#ffe8c0'; g.fillRect(x + 3, y + h * 0.14, w / 4 - 6, h * 0.3); } continue; } g.fillStyle = `rgb(${104 * v | 0},${130 * v | 0},${152 * v | 0})`; g.fillRect(x, y + h * 0.12, w / 4, h * 0.38); g.fillStyle = `rgb(${66 * v | 0},${82 * v | 0},${98 * v | 0})`; g.fillRect(x, y, w / 4, h * 0.12); g.fillStyle = '#33414d'; g.fillRect(x, y, 3, h / 2); g.fillRect(x, y + h * 0.12, w / 4, 3); }
}));
const SKIN = { strip: [strip, 0.16, 0.35], hotel: [hotel, 0.7, 0], patch: [patch, 0.7, 0], curtain: [curtain, 0.2, 0.4] };
/** such a face as a material whose windows shine in the evening (itpark.js `env.late`) */
const skin = (env, k) => { const [f, roughness, metalness] = SKIN[k]; return env.late('skin ' + k, 0.95, () => ({ map: f(false), emissiveMap: f(true), emissive: '#ffffff', emissiveIntensity: 0, roughness, metalness })); };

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
  const tan = P.plaster('#d8c2a0', 31, 0.6), wh = paint('#e6e4de'), roof = paint('#8f9091'), R = rng(23), Y = STREET - 0.2, y0 = Y + 6.4, n = 10, top = y0 + n * ST, doors = [[], []], hang = ['#b8483f', '#3f6fae', '#d8d5cc', '#4d8f7c', '#d3a33f', '#6b5a86', '#2f3a48', '#c98fa0'];
  const ring = sides(b, FLATS, 0, (i, L) => {
    if (i !== 0) {                                                                                                       // the other sides: tan, small windows two a storey
      b.wall(tan, 0, L, Y, top, 0, [], { uv: [5, 5] }); if (L > 6) for (let s = 0; s < n; s++) for (const x of spread(2.2, L - 2.2, 4.1)) { b.box(wh, x - 0.6, y0 + s * ST + 1, -0.04, x + 0.6, y0 + s * ST + 2.2, 0, { cast: false }); b.quad(R() < 0.16 ? env.pane('#ffdba4', 0.55) : tone('#5a6770', 0.8 + R() * 0.4, 'mirror'), '-z', x, y0 + s * ST + 1.6, -0.045, 1.06, 1.06, { cast: false }); } return;
    }
    const D = 1.3, bays = Math.floor(L / BAY), x0 = (L - bays * BAY) / 2;
    b.wall(tan, 0, L, Y, top, D, [], { uv: [5, 5] }); b.wall(P.conc('#9d9b95', 32, 4), 0, L, Y, y0 - 0.1, 0.3, [], { uv: [3, 3] }); for (let k = 0; k < bays; k++) { b.quad(paint('#2f3236'), '-z', x0 + (k + 0.5) * BAY, Y + 4.6, 0.29, BAY - 0.9, 1.9, { cast: false }); b.quad(paint('#c5c3bc'), '-z', x0 + (k + 0.5) * BAY, Y + 1.6, 0.29, BAY - 1.2, 2.7, { cast: false }); }
    for (let k = 0; k <= bays; k++) b.box(wh, x0 + k * BAY - 0.09, y0 - 0.2, -0.02, x0 + k * BAY + 0.09, top, D);
    for (let s = 0; s <= n; s++) { const y = y0 + s * ST; b.box(paint('#d6cbb6'), 0, y - 0.13, 0.02, L, y, D); b.box(wh, 0, y - 0.2, -0.05, L, y + 0.03, 0.03); if (s === n) break; if (s < 2) b.box(tan, 0, y, -0.02, L, y + 1.0, 0.1, { uv: [5, 5] }); else { b.quad(picket(), '-z', L / 2, y + 0.52, 0, L, 0.98, { uv: [1.2, 0.98], cast: false }); b.box(paint('#4c4a47'), 0, y + 0.99, -0.03, L, y + 1.04, 0.03, { cast: false }); }
      for (let k = 0; k < bays; k++) { const x = x0 + (k + 0.5) * BAY; doors[k % 2].push([x, y, D]); if (R() < 0.13) b.quad(env.pane('#ffdba4', 0.55), '-z', x + (k % 2 ? -0.8 : 0.8), y + 1.45, D - 0.062, 1.1, 1.1, { cast: false }); if (s < 2) continue;
        if (R() < 0.42) { const m = 1 + R() * 4 | 0; for (let q = 0; q < m; q++) { const X = x - 1.6 + R() * 3.2, h = 0.45 + R() * 0.5; b.quad(paint(hang[R() * 8 | 0], 'cloth'), '-z', X, y + (R() < 0.5 ? 1.02 : 1.75) - h / 2, R() < 0.5 ? -0.03 : 0.5, 0.35 + R() * 0.3, h, { cast: false }); } } if (R() < 0.3) { const X = x - 1.5 + R() * 3; b.box(paint(['#d9d6cd', '#7a4d36', '#5b7f5a', '#3d434a'][R() * 4 | 0]), X, y, 0.35, X + 0.5, y + 0.45 + R() * 0.45, 0.85, { cast: false }); } } }
    for (const m of [0, 1]) for (const q of flat(m, m)) { for (const [x, y, z] of doors[m]) b.put(q.mat, q.geo, x, y, z, 0, 1, { cast: false }); }
  });
  /* the low gabled roof with its white eaves; the water tanks behind the ridge */
  const A = ring[0], B_ = ring[1]; b.frame(A[0], A[1], Math.atan2(B_[1] - A[1], B_[0] - A[0]) * 180 / Math.PI, () => { const L = Math.hypot(B_[0] - A[0], B_[1] - A[1]), W = 24, h = 2.6; b.slab(paint('#c9c1b0'), [[-0.5, -0.4], [L + 0.5, -0.4], [L + 0.5, W + 0.4], [-0.5, W + 0.4]], top, top + 0.12, { bottom: true }); for (const s of [0, 1]) { const q = s ? [[L + 0.6, top + 0.1, W + 0.6], [-0.6, top + 0.1, W + 0.6], [-0.6, top + h, W / 2], [L + 0.6, top + h, W / 2]] : [[-0.6, top + 0.1, -0.6], [L + 0.6, top + 0.1, -0.6], [L + 0.6, top + h, W / 2], [-0.6, top + h, W / 2]]; b.face(roof, q.slice().reverse()); b.face(roof, q); } b.box(wh, -0.6, top - 0.05, -0.68, L + 0.6, top + 0.24, -0.58); for (const x of [-0.6, L + 0.5]) for (const s of [0, 1]) b.bar(wh, x, top + 0.12, s ? W + 0.6 : -0.6, x, top + h + 0.02, W / 2, 0.16); for (const x of [-0.45, L + 0.45]) for (const q of [[[x, top, -0.4], [x, top, W], [x, top + h, W / 2]], [[x, top, W], [x, top, -0.4], [x, top + h, W / 2]]]) b.face(tan, q); for (const x of [L * 0.62, L * 0.72]) b.cyl(paint('#c8bda6'), x, top + 1.6, W * 0.62, 1.1, 2.8, { seg: 14 }); });
}

/* ── eBloc 2 ── */
const EB2 = [[-34.3, 0.3], [28.1, 31], [51.7, 48.3], [45.5, 60.8], [41.7, 58.9], [37.6, 67.3], [28.2, 62.6], [27.2, 64.6], [20.2, 61.2], [17.8, 66], [-35.2, 40], [-32.8, 35.1], [-39.5, 31.7], [-38.6, 29.8], [-47, 25.7]];
export function ebloc2(b, env) {
  const R = rng(15), white = P.panelWhite(), dark = P.panelGrey(), uv = [4.2, 6.7], rev = paint('#cfd4da', 'satin'), st = skin(env, 'strip'), lit = [0.15, env.pane('#cfdcf4', 0.5)], top = 54.6, F = 4.9, rows = [47.4, 39.3, 31.2, 23.1, 15];
  const groups = (L, xs) => { const hs = xs.flatMap(x => rows.map(y => [x, y - 5.6, x + 5.65, y])); b.wall(white, 0, L, F, top, 0, hs, { uv, deep: 0.24, reveal: rev }); for (const [a, y0, c, y1] of hs) b.panes(a, c, y0, y1, 0.19, 5, 4, { t: 0.06, dp: 0.1, glass: '#7f90a6', R, lit }); };
  const corner = (x0, x1) => { b.box(dark, x0, F, -0.12, x1, top, 0.1, { uv: [6.4, 6.5] }); for (let y = 8.1; y < top - 2; y += 5.35) b.quad(st, '-z', (x0 + x1) / 2, y + 0.95, -0.13, x1 - x0 - 0.1, 1.9, { uv: [11.2, 1.9], cast: false }); };        // (the strip of windows that goes round the corner, a storey of panels between: IMG_5139)
  const ring = sides(b, EB2, STREET, (i, L) => {
    if (i === 0) { groups(L, [14, 23, 32, 41, 50, 59]); corner(0, 5.3); shops(b, env, L); } else if (i === 1) { groups(L, [4, 13, 21.5]); shops(b, env, L, 'east'); }
    else if (i === 14) { groups(L, [4.6, 13.4]); corner(L - 5.9, L); b.wall(P.panelDark(), 0, L, 0, F, 0.1, [], { uv: [2, 2] }); } else { b.wall(white, 0, L, F, top, 0, [], { uv }); if (L > 12) for (const y of rows) b.quad(st, '-z', L / 2, y - 1.2, -0.03, L - 5, 1.9, { uv: [11.2, 1.9], cast: false }); b.wall(P.conc('#b9b7b0', 33, 3), 0, L, 0, F, 0.02, [], { uv: [3, 3] }); }
  });
  b.slab(paint('#a5a9ab'), ring, top + STREET - 0.8, top + STREET - 0.7); b.frame(-34.3, 0.3, 26.2, () => { b.box(paint('#9aa0a3'), 14, top - 0.8, 12, 46, top + 4.4, 26); b.box(paint('#858b8f'), 20, top + 4.4, 15, 30, top + 7, 23); for (let k = 0; k < 7; k++) b.box(paint('#c7cacb', 'satin'), 6 + k * 8, top - 0.8, 5, 10 + k * 8, top + 1.4, 8.6); }, STREET);
}
/** its ground floor: a deep dark lintel on dark posts, glass between, the shops' names in plain letters (which stood where: the map's of today) */
function shops(b, env, L, k = '') {
  const F = 4.9, d = P.panelDark(), gl = env.glass, fr = paint('#2a2e31', 'satin'), S = env.sheet, warm = paint('#e2d3b8'), names = k ? [[4, 12, 'YELLOW CAB', '#f3c21d', '#17191c'], [12, 20, 'STARBUCKS COFFEE', '#1d4b3a', '#ffffff'], [20, 28, '', '#33383d', '#fff']] : [[8, 17, 'BANK', '#1f3c78', '#ffffff'], [17, 26, 'KFC', '#b4262c', '#ffffff'], [26, 35, 'CHATIME', '#5b2b7b', '#ffffff'], [35, 44, 'ARMYNAVY', '#2d3a2b', '#f1e8cf'], [44, 53, 'LIBERTEA', '#b3322e', '#ffffff'], [53, 62, 'PHARMACY', '#e9e9e4', '#1d6b45']];
  b.box(d, 0, 3.9, -0.5, L, F, 0.4, { uv: [2, 2] }); b.quad(paint('#cfcdc6'), '-y', L / 2, 3.9, 2.2, L, 5, { cast: false }); for (const x of spread(0.6, L - 0.6, 9)) { b.box(d, x - 0.5, 0, -0.4, x + 0.5, 3.9, 0.6, { uv: [2, 2], solid: true }); } b.box(P.shopTile(), 0, 0, -0.6, L, 0.15, 4.4, { uv: [1.2, 1.2] });
  for (const [x0, x1, t, bg, fg] of names) { if (x1 > L) continue; b.quad(gl, '-z', (x0 + x1) / 2, 2.1, 2.6, x1 - x0, 3.9, { cast: false }); for (const x of spread(x0, x1, 1.5)) b.box(fr, x - 0.03, 0.15, 2.55, x + 0.03, 3.9, 2.65, { cast: false }); b.box(warm, x0, 0.15, 6.9, x1, 3.9, 7); b.box(paint('#c8b79a'), x0 + 0.05, 0.15, 5.6, x1 - 2, 1.2, 6.2); for (const x of spread(x0 + 1, x1 - 1, 2.6)) { b.box(env.lamp('#ffe2b0', 2.2, 0.95, 0.9), x - 0.3, 3.82, 4, x + 0.3, 3.86, 4.6); b.lamp(x, 3.6, 4.2, '#ffd9a0', 7, 0.6); } if (t) b.sign(S, S.board('eb2 ' + t, 420, 60, bg, [[t, 40, fg, '900', 0.52]]), (x0 + x1) / 2, 3.45, 2.5, 4.2, 0.6, 0, { lit: true }); for (const x of [x0, x1]) b.box(warm, x - 0.05, 0.15, 2.6, x + 0.05, 3.9, 7); }
  b.solid(0, 0, 2.5, L, 4, 2.8);
}

/* ── the hotel over the mall ── */
const SEDA = [[104.2, 49.4], [110.9, 38.3], [175.1, 76.3], [168.4, 87.4]], MALL = 19.7;
export function seda(b, env) {
  const h = skin(env, 'hotel'), st = skin(env, 'strip'), dk = P.panelDark(), top = 49.2; sides(b, SEDA, 0, (i, L) => {
    if (L > 40) { const w = 7.5; b.quad(h, '-z', L / 2, (MALL + top) / 2, 0, L - 2 * w, top - MALL, { uv: [4, 6.8] }); for (const [x0, x1] of [[0, w], [L - w, L]]) { b.box(dk, x0, MALL, -0.25, x1, top + 4.2, 0.2, { uv: [2.6, 2.6] }); for (let y = MALL + 1.5; y < top; y += 3.4) b.quad(st, '-z', (x0 + x1) / 2, y + 0.9, -0.26, w - 2.6, 1.7, { uv: [9, 1.7], cast: false }); } b.box(dk, w, top, 0.3, L - w, top + 4.2, 0.6, { uv: [2.6, 2.6] }); b.quad(st, '-z', L / 2, top + 1.9, 0.29, L - 2 * w - 1, 2.2, { uv: [11, 2.2], cast: false }); b.box(paint('#5c6166', 'satin'), -0.8, top + 4.2, -1.6, L + 0.8, top + 4.7, 6.8); }
    else { b.box(dk, 0, MALL, 0, L, top + 4.2, 0.2, { uv: [2.6, 2.6] }); for (let y = MALL + 1.5; y < top; y += 3.4) b.quad(st, '-z', L * 0.5, y + 0.9, -0.01, 3.2, 1.7, { uv: [9, 1.7], cast: false }); b.box(paint('#dfe1e1'), 0.4, MALL, -0.1, 1.6, top, 0.1); b.box(paint('#dfe1e1'), L - 1.6, MALL, -0.1, L - 0.4, top, 0.1); }
  }); b.slab(paint('#7d8285'), SEDA, top + 4.1, top + 4.3);
}

/* ── Central Bloc's towers: tan at the ends with white fins that rise over the roof, glass along the sides ── */
export function central(b, env) {
  const pt = skin(env, 'patch'), cu = skin(env, 'curtain'), wh = paint('#e8eaea', 'satin'), dk = paint('#4e565c', 'satin');
  const Y0 = 19.5, one = (ring, top) => { sides(b, ring, 0, (i, L) => {
    const long = L > 48; if (!long) {
      b.quad(pt, '-z', L / 2, (top + Y0) / 2, 0, L, top - Y0, { uv: [14, 16.4] }); const c = L * 0.5, w = L * 0.17; b.quad(dk, '-z', c, (top + Y0) / 2, -0.04, 2 * w, top - Y0, { cast: false }); for (let y = Y0 + 1; y < top - 1; y += 0.62) b.box(paint('#838b91', 'satin'), c - w, y, -0.1, c + w, y + 0.12, -0.05, { cast: false });
      for (let k = 0; k < 7; k++) { const x = c - w + k * 2 * w / 6; b.box(wh, x - 0.14, Y0, -0.75, x + 0.14, top + 4.5, 0.15); } for (const [x, s] of [[0, 1], [L, -1]]) b.quad(cu, '-z', x + s * 2.2, top - 8, -0.05, 4.4, 16, { uv: [6, 8.2], cast: false });
    } else { b.quad(cu, '-z', L / 2, (top + Y0) / 2, 0, L, top - Y0, { uv: [6, 8.2] }); for (const x of spread(1.5, L - 1.5, 4.5)) b.box(wh, x - 0.1, Y0, -0.5, x + 0.1, top + 1.2, 0.05, { cast: false }); }
  }); b.slab(paint('#8a9094'), ring, top - 0.2, top); const c = [0, 1].map(k => ring.reduce((s, p) => s + p[k], 0) / ring.length); b.frame(c[0], c[1], 32, () => { b.box(paint('#a2a8ab'), -12, top, -8, 12, top + 4, 8); b.box(paint('#8a9094'), -4, top + 4, -4, 6, top + 6.5, 5); }); };
  one([[161.4, -55.3], [211.6, -25.5], [187.8, 14.2], [142.4, -23.7]], 82.5); one([[225.3, -15.8], [281.7, 17.7], [259.9, 53.9], [203.5, 20.4]], 67);
}

/* ── Skyrise 4: dark, a strip of windows a storey, a white band aslant over it with its own windows ── */
export function skyrise4(b, env) {
  const ring = [[78.5, 72.6], [110.5, 92.1], [90.6, 124.3], [58.7, 104.8]], st = skin(env, 'strip'), dk = P.panelDark(), wh = P.panelWhite(), top = 58, n = 15, F = 7.2, S = (top - F) / n;
  sides(b, ring, 0, (i, L) => {
    b.quad(dk, '-z', L / 2, top / 2 + 3.6, 0, L, top - 7.2, { uv: [2.6, 2.6] }); b.quad(P.conc('#a8a9a8', 34, 3), '-z', L / 2, 3.6, 0, L, 7.2, { uv: [3, 3] }); for (let k = 0; k < n; k++) b.quad(st, '-z', L / 2, F + (k + 0.55) * S, -0.03, L - 1.6, S * 0.45, { uv: [11.2, S * 0.45], cast: false });
    const x0 = L * 0.6, x1 = L * 0.3; b.face(wh, [[0, F, -0.07], [0, top, -0.07], [x1, top, -0.07], [x0, F, -0.07]].reverse(), { uv: [4.2, 6.7], cast: false }); b.face(paint('#f1f3f4', 'satin'), [[x0 - 0.5, F, -0.1], [x1 - 0.5, top, -0.1], [x1 + 0.6, top, -0.1], [x0 + 0.6, F, -0.1]].reverse(), { cast: false });
    for (let k = 0; k < n; k++) { const y = F + (k + 0.55) * S, e = x0 + (x1 - x0) * (y - F) / (top - F) - 1.4; b.quad(st, '-z', e / 2 + 0.5, y, -0.09, e - 1, S * 0.42, { uv: [11.2, S * 0.42], cast: false }); }
    for (const x of spread(1, L - 1, 1.9)) b.box(paint('#e8eaea', 'satin'), x - 0.09, top, 0.2, x + 0.09, top + 3.2, 0.9, { cast: false });
  }); b.slab(paint('#8d9295'), ring, top - 0.2, top); b.frame(84, 98, 31, () => b.box(paint('#a5aaad'), -9, top, -8, 9, top + 3.6, 8));
}
