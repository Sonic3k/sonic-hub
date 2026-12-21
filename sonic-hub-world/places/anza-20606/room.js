/* His room, drawn: one function per kind of thing; what stands where, in which years and on what evidence is things.js.
   Each kind is drawn in its own frame: origin under its middle, its front towards +z, sizes in metres. Everything is
   made by code; no picture of his is in it. Papers, covers and screens carry plain bars and shapes, never words. */
import * as THREE from 'three';
import { M, canvasTex, plateTex, rng } from '../../engine/tex.js';
import { Builder, part } from '../../engine/kit.js';
import { mats } from './shell.js';
import * as P from './plan.js';
import { THINGS, LIVING, shown, LAMP, PIANO } from './things.js';

const { UP, D } = P, R = P.ROOM;
const nc = { cast: false }, k = () => M.plain('#17171a', 0.5), tube = () => M.plain('#1b1b1d', 0.45, 0.4);

/* ── soft shapes ── */
const noise = seed => { const G = rng(seed), a = Array.from({ length: 7 }, () => [2 + G() * 9, 2 + G() * 9, G() * 6.3, 0.4 + G() * 0.6]); return (u, v) => a.reduce((s, [x, y, p, w]) => s + Math.sin(u * x + v * y + p) * w, 0) / 4; };
/** creases: long thin folds that run a way of their own across a cloth */
const creases = (seed, n) => { const G = rng(seed), L = Array.from({ length: n }, () => ({ x: G(), y: G(), a: G() * 3.14, l: 0.12 + G() * 0.34, w: 0.016 + G() * 0.020, h: 0.5 + G() * 0.8 })); return (u, v) => { let s = 0; for (const c of L) { const dx = u - c.x, dy = v - c.y, t = dx * Math.cos(c.a) + dy * Math.sin(c.a), q = -dx * Math.sin(c.a) + dy * Math.cos(c.a) + 0.05 * Math.sin(t * 9); s += c.h * Math.exp(-(t * t) / (c.l * c.l) - (q * q) / (c.w * c.w)); } return s; }; };
/** a box with round edges whose top (and sides) are pushed about by `bump(u, v)` metres: a mattress in its sheet, a pillow */
function softBox(b, mat, w, h, d, { r = 0.05, nx = 40, nz = 52, bump = () => 0, pinch = 0 } = {}) {
  const pos = [], idx = [], ring = 7;
  // rows from the foot of one side over the top to the foot of the other would crease at the corners; so: a top grid whose border rolls down
  const side = i => (i < ring ? i / ring : 1), NX = nx + 2 * ring, NZ = nz + 2 * ring;
  const line = (i, n, len) => { const m = n + 2 * ring; if (i < ring) return [-len / 2, side(i)]; if (i > m - ring) return [len / 2, side(m - i)]; return [-len / 2 + len * (i - ring) / n, 1]; };
  for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) {
    let [x, sx] = line(i, nx, w), [z, sz] = line(j, nz, d); const s = Math.min(sx, sz), u = x / w + 0.5, v = z / d + 0.5;
    let y = (h - r) * s; const ex = Math.max(0, r - (w / 2 - Math.abs(x))), ez = Math.max(0, r - (d / 2 - Math.abs(z)));
    if (s === 1) { const e = Math.min(r, Math.hypot(ex, ez)); y = h - (r - Math.sqrt(Math.max(0, r * r - e * e))) + bump(u, v) * Math.min(1, (r - e) / r + 0.25); }
    const cr = Math.hypot(ex, ez); if (cr > r && ex > 0 && ez > 0) { const f = r / cr; x -= Math.sign(x) * ex * (1 - f); z -= Math.sign(z) * ez * (1 - f); }
    if (pinch) { const q = 1 - pinch * (Math.abs(u - 0.5) * 2) ** 3 * (Math.abs(v - 0.5) * 2) ** 3; y = h / 2 + (y - h / 2) * (1 - 0.75 * Math.max(Math.abs(u - 0.5), Math.abs(v - 0.5)) ** 3 * 8 * pinch); x *= q; z *= q; }
    pos.push(x, Math.max(0, y), z);
  }
  for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const a = j * (NX + 1) + i, c = a + NX + 1; idx.push(a, c, a + 1, a + 1, c, c + 1); }
  const uv = []; for (let i = 0; i < pos.length; i += 3) uv.push(pos[i] / w + 0.5, pos[i + 2] / d + 0.5); sheet(b, mat, pos, idx, { uv });
}
function sheet(b, mat, pos, idx, o = {}) {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(o.uv ?? new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(mat, g, o);
}
/** a pile of cloth: a low dome with folds */
function heap(b, mat, w, h, d, seed, { n = 30, folds = 0.35, rim = 0.12 } = {}) {
  const f = noise(seed), c = creases(seed + 5, 9), pos = [0, 0, 0], idx = [], m = 12; pos.length = 0;
  for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
    const a = i / n * Math.PI * 2, t = j / m, e = 1 + rim * Math.sin(a * 3 + seed) + rim * 0.7 * Math.sin(a * 5 + seed * 2), x = Math.cos(a) * t * e, z = Math.sin(a) * t * e;
    const y = Math.sqrt(Math.max(0, 1 - t ** 3)) * (1 + folds * f(x * 0.8, z * 0.8) + 0.25 * folds * c(x * 0.5 + 0.5, z * 0.5 + 0.5));
    pos.push(x * w / 2, Math.max(0.002, h * y * 0.85), z * d / 2);
  }
  for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; idx.push(a, a + 1, q, a + 1, q + 1, q); }
  sheet(b, mat, pos, idx);
}

/* ── pictures drawn by code ── */
/** a thin sheet as it lies after a night: its colour, with long soft folds, each a lit side and a shaded one (IMG_6681, 6682, 9528) */
const FW = 176, FH = 220, folds = new Map();
/** how light the cloth is at each point of a fold pattern; numbers only, worked out once per pattern and shared by the sheets of every colour */
function foldField(seed) {
  if (folds.has(seed)) return folds.get(seed);
  const n1 = noise(seed), n2 = noise(seed + 1), G = rng(seed + 2), out = new Float32Array(FW * FH);
  // folds fan out from a few pulled places; each family bends with the noise and fades out
  const fam = Array.from({ length: 6 }, () => { const a = G(), b = G(), t = G() * 6.28; return { x: a, y: b, c: Math.cos(t), s: Math.sin(t), k: 26 + G() * 34, m: noise(seed + Math.floor(G() * 90)) }; });
  const H = (u, v) => { let s = 0.5 * n1(u, v); const warp = 5 * n2(u * 0.6, v * 0.6); for (const f of fam) { const dx = u - f.x, dy = (v - f.y) * 1.25, e = Math.exp(-(dx * dx + dy * dy) * 9); if (e < 0.02) continue; s += e * Math.max(0, 0.4 + f.m(v, u)) * (1 - Math.abs(Math.sin((dx * f.c + dy * f.s) * f.k + warp + 2 * f.m(u, v)))) ** 2 * 0.55; } return s; };
  for (let j = 0; j < FH; j++) for (let i = 0; i < FW; i++) { const u = i / FW, v = j / FH; out[j * FW + i] = Math.max(0.62, Math.min(1.42, 1 + (H(u + 0.004, v + 0.003) - H(u - 0.004, v - 0.003)) * 1.5)); }
  folds.set(seed, out); return out;
}
const sheetTex = (colour, seed) => canvasTex(FW, FH, (g, w, h) => {
  const c = new THREE.Color(colour).convertLinearToSRGB(), im = g.createImageData(w, h), F = foldField(seed);
  for (let i = 0; i < F.length; i++) { const k = F[i], q = i * 4; im.data[q] = c.r * 255 * k; im.data[q + 1] = c.g * 255 * k; im.data[q + 2] = c.b * 255 * k; im.data[q + 3] = 255; }
  g.putImageData(im, 0, 0);
}, { repeat: false });
const redwood = painted => canvasTex(768, 512, (g, w, h) => {
  g.fillStyle = '#7a2c15'; g.fillRect(0, 0, w, h); const G = rng(12);
  for (let i = 0; i < 130; i++) { const y = G() * h; g.strokeStyle = G() < 0.6 ? `rgba(38,6,4,${0.05 + G() * 0.16})` : `rgba(186,84,44,${0.05 + G() * 0.13})`; g.lineWidth = 0.8 + G() * 2.6; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * 0.3, y + (G() - 0.5) * 46, w * 0.7, y + (G() - 0.5) * 46, w, y + (G() - 0.5) * 20); g.stroke(); }
  const e = 52; g.fillStyle = 'rgba(54,14,8,0.66)'; g.fillRect(0, 0, w, e); g.fillRect(0, h - e, w, e); g.fillRect(0, e, e, h - 2 * e); g.fillRect(w - e, e, e, h - 2 * e); g.strokeStyle = 'rgba(24,4,3,0.7)'; g.lineWidth = 2; g.strokeRect(e, e, w - 2 * e, h - 2 * e);
  if (painted) { const blot = (x, y, r, c) => { g.fillStyle = c; for (let i = 0; i < 7; i++) { g.beginPath(); g.ellipse(x + (G() - 0.5) * r * 1.6, y + (G() - 0.5) * r * 1.6, r * (0.3 + G() * 0.5), r * (0.2 + G() * 0.4), G() * 3, 0, 7); g.fill(); } };
    for (const [x, y, r, c] of [[300, 400, 17, '#2f7d5a'], [360, 440, 13, '#2f7d5a'], [430, 418, 19, '#33805c'], [250, 442, 9, '#b0446c'], [335, 372, 8, '#c25a80'], [470, 452, 10, '#b0446c'], [520, 380, 7, '#c25a80'], [182, 380, 8, '#2f7d5a']]) blot(x, y, r, c);
    g.fillStyle = 'rgba(214,196,190,0.16)'; for (let i = 0; i < 26; i++) { g.beginPath(); g.ellipse(G() * w, G() * h, 4 + G() * 22, 1 + G() * 3, G() * 3, 0, 7); g.fill(); } }
});
/** the low table's frieze: gold branches and birds on black (a drawing of the kind of thing, not of the piece itself) */
const frieze = () => canvasTex(1024, 64, (g, w, h) => {
  g.fillStyle = '#120c0a'; g.fillRect(0, 0, w, h); g.fillStyle = '#a8662a'; g.fillRect(0, 0, w, 6); g.fillRect(0, h - 8, w, 8); const G = rng(88);
  g.strokeStyle = '#b67a32'; g.fillStyle = '#c08a3c'; g.lineWidth = 2;
  for (let i = 0; i < 26; i++) { const x = 60 + i * 35 + G() * 12, y = 20 + G() * 22; g.beginPath(); g.moveTo(x - 16, y + 8); g.quadraticCurveTo(x, y - 8, x + 18, y + 2); g.stroke(); if (i % 5 === 3) { g.beginPath(); g.moveTo(x - 12, y - 6); g.lineTo(x, y + 3); g.lineTo(x + 12, y - 8); g.lineTo(x + 3, y + 6); g.closePath(); g.fill(); } else for (let j = 0; j < 5; j++) { g.beginPath(); g.arc(x + Math.cos(j * 1.26) * 5, y + Math.sin(j * 1.26) * 5, 3.4, 0, 7); g.fill(); } }
});
const wrap = () => canvasTex(256, 128, (g, w, h) => { g.fillStyle = '#efece2'; g.fillRect(0, 0, w, h); const G = rng(5); for (let i = 0; i < 60; i++) { const x = G() * w, y = G() * h; g.fillStyle = i % 3 ? '#b3202a' : '#2e6b3d'; for (let j = 0; j < 5; j++) { g.beginPath(); g.ellipse(x + Math.cos(j * 1.26) * 6, y + Math.sin(j * 1.26) * 6, 6, 2.6, j * 1.26, 0, 7); g.fill(); } } });
const page = seed => plateTex(128, 176, (g, w, h) => { const G = rng(seed); g.fillStyle = '#f2f1ed'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(90,94,104,0.42)'; for (let y = 16; y < h - 12; y += 9) if (G() > 0.16) g.fillRect(12, y, (w - 24) * (0.4 + G() * 0.6), 2.2); });
const keysOf = () => plateTex(256, 96, (g, w, h) => { g.fillStyle = '#0c0c0e'; g.fillRect(0, 0, w, h); for (let r = 0; r < 6; r++) for (let c = 0; c < 15; c++) { g.fillStyle = '#26262a'; g.fillRect(4 + c * 16.6, 4 + r * 15, 14, 12); } });
/** a mail program or a page, in bars and blocks: no words */
const screenTex = kind => plateTex(320, 200, (g, w, h) => {
  const G = rng(kind === 'mail' ? 3 : 9); g.fillStyle = kind === 'mail' ? '#eef0f4' : '#20242b'; g.fillRect(0, 0, w, h);
  if (kind === 'mail') { g.fillStyle = '#2f62b5'; g.fillRect(0, 0, w, 11); g.fillStyle = '#dfe4ec'; g.fillRect(0, 11, w, 22); g.fillRect(0, 33, 62, h); g.fillStyle = '#8b95a6'; for (let i = 0; i < 14; i++) { g.fillRect(8, 42 + i * 10, 24 + G() * 22, 3); g.fillRect(70, 42 + i * 10, 40 + G() * 34, 3); } g.fillStyle = '#fff'; g.fillRect(150, 38, 162, 146); g.fillStyle = '#6f7785'; for (let i = 0; i < 11; i++) g.fillRect(160, 58 + i * 11, 70 + G() * 74, 3); }
  else { g.fillStyle = '#2d3340'; g.fillRect(0, 0, w, 14); g.fillRect(0, 14, 66, h); for (let i = 0; i < 3; i++) { g.fillStyle = '#343c4b'; g.fillRect(78, 24 + i * 58, 146, 50); g.fillStyle = ['#7c93b8', '#b08a5a', '#6f9a78'][i]; g.fillRect(84, 38 + i * 58, 56, 30); g.fillStyle = '#a9b2c2'; for (let j = 0; j < 3; j++) g.fillRect(146, 40 + i * 58 + j * 8, 34 + G() * 34, 3); } g.fillStyle = '#7f8898'; for (let i = 0; i < 11; i++) { g.fillRect(8, 26 + i * 14, 24 + G() * 26, 3); g.fillRect(236, 26 + i * 14, 30 + G() * 40, 3); } }
  g.fillStyle = '#15181f'; g.fillRect(0, h - 9, w, 9);
});
/** the lake at dawn of the winter's screens (15/12/2021), drawn: hills, a line of firs, still water */
function lake(g, w, h) {
  const s = g.createLinearGradient(0, 0, 0, h * 0.55); s.addColorStop(0, '#7fb2d8'); s.addColorStop(1, '#f0d9dc'); g.fillStyle = s; g.fillRect(0, 0, w, h);
  const hill = (y, a, c, p) => { g.fillStyle = c; g.beginPath(); g.moveTo(0, h * 0.62); for (let x = 0; x <= w; x += 6) g.lineTo(x, y - a * (Math.sin(x * 0.011 + p) + 0.5 * Math.sin(x * 0.027 + p * 2)) - (p < 1 ? (w - x) * 0.09 : 0)); g.lineTo(w, h * 0.62); g.fill(); };
  hill(h * 0.46, 14, '#c7b3c4', 0.4); hill(h * 0.53, 9, '#a79db4', 2.1);
  const G = rng(44); g.fillStyle = '#32503a'; for (let x = 0; x < w * 0.86; x += 5) { const t = 12 + G() * 15; g.beginPath(); g.moveTo(x - 4, h * 0.62); g.lineTo(x, h * 0.62 - t); g.lineTo(x + 4, h * 0.62); g.fill(); }
  const q = g.createLinearGradient(0, h * 0.62, 0, h); q.addColorStop(0, '#6d9a9c'); q.addColorStop(1, '#2e6474'); g.fillStyle = q; g.fillRect(0, h * 0.62, w, h); g.fillStyle = 'rgba(255,244,238,0.16)'; for (let i = 0; i < 22; i++) g.fillRect(G() * w, h * 0.64 + G() * h * 0.34, 20 + G() * 60, 1.4);
}
/** a football match from the stand: the pitch, twenty-two dots and a ball that wander (t in seconds) */
function match(g, w, h, t) {
  g.fillStyle = '#25304f'; g.fillRect(0, 0, w, h * 0.24); const G = rng(6); for (let i = 0; i < 240; i++) { g.fillStyle = ['#46527a', '#8b3440', '#6a708c', '#b9a06a'][i % 4]; g.fillRect(G() * w, G() * h * 0.2, 2.5, 2.5); }
  g.fillStyle = '#c9ccd6'; g.fillRect(0, h * 0.215, w, h * 0.03);
  for (let i = 0; i < 9; i++) { g.fillStyle = i % 2 ? '#3f9340' : '#49a049'; g.beginPath(); const a = i / 9, b = (i + 1) / 9; g.moveTo(w * a, h * 0.245); g.lineTo(w * b, h * 0.245); g.lineTo(w * (b * 1.3 - 0.15), h); g.lineTo(w * (a * 1.3 - 0.15), h); g.fill(); }
  g.strokeStyle = 'rgba(240,246,240,0.8)'; g.lineWidth = 1.4; g.beginPath(); g.moveTo(w * 0.5, h * 0.27); g.lineTo(w * 0.5, h * 0.95); g.moveTo(w * 0.02, h * 0.27); g.lineTo(w * 0.98, h * 0.27); g.stroke(); g.beginPath(); g.ellipse(w * 0.5, h * 0.56, w * 0.1, h * 0.11, 0, 0, 7); g.stroke();
  const bx = 0.5 + 0.3 * Math.sin(t * 0.23) + 0.06 * Math.sin(t * 1.1), by = 0.56 + 0.2 * Math.sin(t * 0.31 + 1);
  for (let i = 0; i < 22; i++) { const home = i < 11, u = 0.1 + (i % 11) * 0.078 + (home ? 0 : 0.03), v = 0.34 + ((i * 7) % 11) * 0.052, x = u + 0.10 * (bx - 0.5) + 0.022 * Math.sin(t * 0.7 + i * 1.7), y = v + 0.02 * Math.cos(t * 0.6 + i * 2.3), s = 0.7 + y * 0.9; g.fillStyle = 'rgba(12,40,14,0.4)'; g.fillRect(x * w - 1, y * h + 4 * s, 6 * s, 1.6); g.fillStyle = home ? '#c8202a' : '#eef0f2'; g.fillRect(x * w - 1.6 * s, y * h - 4.6 * s, 3.4 * s, 5 * s); g.fillStyle = '#1c1c22'; g.fillRect(x * w - 1.4 * s, y * h + 0.4 * s, 3 * s, 4 * s); }
  g.fillStyle = '#fff'; g.beginPath(); g.arc(bx * w, by * h, 2, 0, 7); g.fill();
}

/* ── the kinds ── */
const KINDS = {
  /** a black top on two trestles of steel tube: each an A, its feet 0.4 m apart along the desk, joined by rails */
  trestleDesk(b, t) {
    const [w, h, d] = t.size, m = tube(); b.box(M.plain('#19181a', 0.4), -w / 2, h - 0.022, -d / 2, w / 2, h, d / 2, {}); b.box(M.plain('#0e0e10', 0.6), -w / 2 + 0.004, h - 0.026, -d / 2 + 0.004, w / 2 - 0.004, h - 0.022, d / 2 - 0.004, nc);
    for (const s of [-1, 1]) { const z = s * (d / 2 - 0.2);
      for (const x of [-w / 2 + 0.05, w / 2 - 0.05]) { for (const q of [-1, 1]) b.bar(m, x, h - 0.045, z + q * 0.02, x, 0.012, z + q * 0.2, 0.026, { round: true }); b.cyl(m, x, h - 0.13, z, 0.02, 0.05, { rx: 90, seg: 10, cast: false }); }
      b.bar(m, -w / 2 + 0.05, h - 0.045, z, w / 2 - 0.05, h - 0.045, z, 0.028, {}); for (const q of [-1, 1]) b.bar(m, -w / 2 + 0.05, 0.40, z + q * 0.115, w / 2 - 0.05, 0.40, z + q * 0.115, 0.02, { round: true, cast: false }); }
  },
  lacquerTable(b, t, x) {
    const [w, h, d] = t.size, red = M.plain('#6a1c11', 0.4), top = x.once('red' + t.look, () => new THREE.MeshStandardMaterial({ map: redwood(t.look === 'painted'), roughness: 0.32 })), fr = x.once('frieze', () => new THREE.MeshStandardMaterial({ map: frieze(), roughness: 0.45 })), gold = M.plain('#a35f24', 0.5);
    b.box(red, -w / 2, h - 0.022, -d / 2, w / 2, h - 0.001, d / 2, {});
    { const g = new THREE.PlaneGeometry(d, w).rotateX(-Math.PI / 2).rotateY(Math.PI / 2); g.translate(0, h, 0); b.geo(top, g, nc); }
    b.box(M.plain('#160e0b', 0.5), -w / 2 + 0.012, h - 0.062, -d / 2 + 0.012, w / 2 - 0.012, h - 0.022, d / 2 - 0.012, {});
    b.quad(fr, '+x', w / 2 - 0.0115, h - 0.042, 0, d - 0.03, 0.038, nc); b.quad(fr, '+z', 0, h - 0.042, d / 2 - 0.0115, w - 0.03, 0.038, { ...nc, uvr: [0.67, 1] }); b.quad(fr, '-z', 0, h - 0.042, -d / 2 + 0.0115, w - 0.03, 0.038, { ...nc, uvr: [0.67, 1] });
    b.box(gold, -w / 2 + 0.004, h - 0.07, -d / 2 + 0.004, w / 2 - 0.004, h - 0.062, d / 2 - 0.004, nc);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const lx = sx * (w / 2 - 0.055), lz = sz * (d / 2 - 0.055); b.box(red, lx - 0.036, 0.07, lz - 0.036, lx + 0.036, h - 0.07, lz + 0.036, {}); b.box(red, lx - 0.03, 0.045, lz - 0.03, lx + 0.03, 0.07, lz + 0.03, nc); b.box(red, lx - 0.04, 0, lz - 0.04, lx + 0.04, 0.045, lz + 0.04, nc); }
  },
  mattress(b, t, x) {
    const [w, h, d] = t.size, c = creases(t.colour.length + 17, 34), c2 = creases(29, 16), f = noise(8), m = x.once('sheet' + t.colour, () => new THREE.MeshStandardMaterial({ map: sheetTex(t.colour, 40), roughness: 0.92 }));
    softBox(b, m, w, h, d, { r: 0.05, nx: 64, nz: 84, bump: (u, v) => Math.min(0.028, 0.005 * f(u * 0.7, v * 0.7) + 0.011 * c(u, v) + 0.008 * c2(v, u)) });
  },
  pillow(b, t) { const [w, h, d] = t.size, f = noise(21), c = creases(33, 6); softBox(b, M.plain(t.colour, 0.95), w, h, d, { r: h * 0.48, nx: 26, nz: 20, pinch: 0.12, bump: (u, v) => 0.008 * f(u, v) + 0.006 * c(u, v) }); },
  /** a fleece blanket left as it fell: two heaps and a tongue over the bed's edge side */
  blanket(b, t) {
    const [w, h, d] = t.size, m = M.plain(t.colour, 0.98), m2 = M.plain('#aa9b82', 0.98); heap(b, m, w, h, d * 0.72, 4, { folds: 0.62, n: 56, rim: 0.16 }); b.push(0.13, 0, d * 0.27, 24); heap(b, m2, w * 0.8, h * 0.74, d * 0.5, 11, { folds: 0.7, n: 48, rim: 0.18 }); b.pop(); b.push(-0.08, 0, -d * 0.3, -18); heap(b, m2, w * 0.7, h * 0.6, d * 0.44, 15, { folds: 0.7, n: 48, rim: 0.18 }); b.pop();
  },
  heap(b, t) { const [w, h, d] = t.size; heap(b, M.plain(t.colour, 0.96), w, h, d, t.id.length, { folds: 0.6, rim: 0.2 }); },
  /** three clear drawers in a white frame, their fronts bowed */
  plasticDrawers(b, t) {
    const [w, h, d] = t.size, f = M.plain('#eeeeec', 0.45), cl = M.glass('#dfe6e8', 0.42), n = 3, s = (h - 0.05) / n;
    for (const x of [-1, 1]) for (const z of [-1, 1]) b.box(f, x * (w / 2 - 0.012) - 0.012, 0, z * (d / 2 - 0.02) - 0.018, x * (w / 2 - 0.012) + 0.012, h - 0.03, z * (d / 2 - 0.02) + 0.018, {});
    b.box(f, -w / 2 - 0.004, h - 0.032, -d / 2 - 0.004, w / 2 + 0.004, h, d / 2 + 0.012, {});
    for (let i = 0; i < n; i++) { const y = 0.02 + i * s; b.box(f, -w / 2 + 0.006, y - 0.012, -d / 2 + 0.01, w / 2 - 0.006, y + 0.006, d / 2 + 0.006, nc); b.box(cl, -w / 2 + 0.012, y + 0.008, -d / 2 + 0.02, w / 2 - 0.012, y + s - 0.02, d / 2 + 0.008, nc); b.box(f, -w / 2 + 0.02, y + s - 0.03, d / 2 + 0.004, w / 2 - 0.02, y + s - 0.014, d / 2 + 0.02, nc);
      b.box(M.plain(['#7a8ea6', '#c8c2b4', '#4f7f6a'][i], 0.9), -w / 2 + 0.035, y + 0.012, -d / 2 + 0.05, w / 2 - 0.05, y + 0.06 + i * 0.03, d / 2 - 0.04, nc); }
  },
  /** a dark wooden chair, its back a curved rail over six slats, leaning a little; the seat's corners cut round. Faces +z */
  slatChair(b) {
    const m = x => M.plain(x, 0.42), a = m('#452615'), s = m('#3d2112'), top = m('#5c351d'), w = 0.41, d = 0.40, y = 0.45;
    b.box(top, -w / 2 + 0.02, y - 0.022, -d / 2, w / 2 - 0.02, y, d / 2, {}); b.box(top, -w / 2, y - 0.022, -d / 2 + 0.03, w / 2, y, d / 2 - 0.05, {}); b.box(top, -w / 2 + 0.008, y - 0.022, d / 2 - 0.05, w / 2 - 0.008, y, d / 2 - 0.02, nc);
    b.box(s, -w / 2 + 0.03, y - 0.085, -d / 2 + 0.02, w / 2 - 0.03, y - 0.022, d / 2 - 0.03, {});
    for (const x of [-1, 1]) { b.bar(a, x * (w / 2 - 0.035), y - 0.02, d / 2 - 0.045, x * (w / 2 - 0.028), 0, d / 2 - 0.03, 0.038, {}); b.bar(a, x * (w / 2 - 0.028), y, -d / 2 + 0.02, x * (w / 2 - 0.028), 0, -d / 2 - 0.045, 0.036, {}); b.bar(a, x * (w / 2 - 0.028), y - 0.03, -d / 2 + 0.02, x * (w / 2 - 0.022), 0.99, -d / 2 - 0.10, 0.034, { t2: 0.026 }); }
    const zt = -d / 2 - 0.098, rail = new THREE.BoxGeometry(w - 0.008, 0.09, 0.022, 10, 1, 1); { const p = rail.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) - 0.016 * (1 - (2 * p.getX(i) / w) ** 2)); rail.computeVertexNormals(); rail.translate(0, 0.965, zt); b.geo(top, rail); }
    b.bar(s, -w / 2 + 0.03, y + 0.07, -d / 2 + 0.002, w / 2 - 0.03, y + 0.07, -d / 2 + 0.002, 0.045, { t2: 0.02 });
    for (let i = 0; i < 6; i++) { const x = -w / 2 + 0.075 + i * (w - 0.15) / 5; b.bar(a, x, y + 0.07, -d / 2, x, 0.94, zt, 0.024, { t2: 0.012, cast: i % 2 === 0 }); }
  },
  /** a jacket hung over a chair's back: down the back to the knee of it, a shorter fall in front, the shoulders the rail's width, a sleeve at each side */
  jacket(b, t) {
    const m = M.plain(t.colour, 0.82), f = noise(t.id.length * 3), zb = -0.30, NU = 22, pos = [], idx = [];
    const path = [[-0.345, 0.34], [-0.350, 0.55], [-0.345, 0.76], [-0.330, 0.92], [-0.316, 0.99], [-0.296, 1.012], [-0.276, 0.985], [-0.258, 0.90], [-0.238, 0.78], [-0.222, 0.66], [-0.214, 0.57]];
    for (let j = 0; j < path.length; j++) for (let i = 0; i <= NU; i++) { const u = i / NU - 0.5, [z, y] = path[j], low = Math.abs(j - 5) / 5, w = 0.43 + (j < 5 ? 0.10 : 0.02) * low, a = low * (0.009 * Math.sin(u * 17 + j * 0.7) + 0.022 * f(u * 0.8, j * 0.1)); pos.push(u * w, y - (j === 0 || j === 10 ? 0.03 * Math.abs(Math.sin(u * 7 + 1)) : 0) - 0.03 * (Math.abs(u) * 2) ** 3 * (low < 0.5 ? 1 : 0), z + (j < 5 ? -1 : 1) * a); }
    for (let j = 0; j < path.length - 1; j++) for (let i = 0; i < NU; i++) { const a = j * (NU + 1) + i, q = a + NU + 1; idx.push(a, a + 1, q, a + 1, q + 1, q, a, q, a + 1, a + 1, q, q + 1); }
    { // both faces of the cloth: the sheet once each way round, on its own vertices
      const one = [], two = []; for (let i = 0; i < idx.length; i += 12) { one.push(...idx.slice(i, i + 6)); two.push(...idx.slice(i + 6, i + 12)); } sheet(b, m, pos, one); sheet(b, m, pos.slice(), two); }
    for (const s of [-1, 1]) { b.bar(m, s * 0.200, 0.94, zb - 0.02, s * 0.242, 0.62, zb - 0.045, 0.082, { round: true, seg: 9 }); b.bar(m, s * 0.242, 0.63, zb - 0.045, s * 0.215, 0.38, zb - 0.01, 0.068, { round: true, seg: 9 }); b.sphere(m, s * 0.242, 0.625, zb - 0.045, 0.041, { seg: 9, cast: false }); }
  },
  /** the floor lamp: a glass bowl on a thin dark pole, a small shade on a bent arm lower down; on their own switches */
  floorLamp(b, t, x) {
    if (t.off) x = { bowl: M.plain('#d9c7a4', 0.5), shade: M.plain('#e6d9ba', 0.5) };
    const h = t.size[1], d = M.plain('#2a201b', 0.4, 0.4);
    b.cyl(d, 0, 0, 0, 0.135, 0.02, { seg: 22 }); b.cyl(d, 0, 0.02, 0, 0.128, 0.022, { r2: 0.05, seg: 22 }); b.cyl(d, 0, 0.03, 0, 0.0115, h - 0.17, { seg: 8 });
    b.cyl(d, 0, h - 0.2, 0, 0.016, 0.085, { r2: 0.052, seg: 14 }); b.bar(d, 0.03, h - 0.16, 0, 0.09, h - 0.17, 0.01, 0.006, { round: true, cast: false });
    for (const [y, r0, r1, q] of [[h - 0.115, 0.045, 0.102, 0.035], [h - 0.08, 0.102, 0.134, 0.035], [h - 0.045, 0.134, 0.146, 0.045]]) b.cyl(x.bowl, 0, y, 0, r0, q, { r2: r1, seg: 22, cast: false, open: true });
    b.cyl(x.bowl, 0, h - 0.118, 0, 0.05, 0.006, { seg: 14, cast: false });
    // the arm: up and out towards the desk's chair (south-west), the shade looking down and out
    const j = 1.185, A = [0, j, 0], B1 = [-0.07, j + 0.10, 0.05], C = [-0.17, j + 0.175, 0.105];
    b.cyl(d, 0, j - 0.03, 0, 0.019, 0.06, { seg: 10, cast: false }); b.bar(d, ...A, ...B1, 0.012, { round: true }); b.bar(d, ...B1, ...C, 0.012, { round: true });
    b.push(C[0], C[1], C[2], 0); b.sphere(d, -0.012, 0.004, 0.008, 0.028, { seg: 10, cast: false }); b.cyl(d, -0.012, 0.004, 0.008, 0.026, 0.05, { rz: 128, ry: -32, seg: 12, cast: false }); b.cyl(x.shade, -0.045, -0.02, 0.028, 0.03, 0.115, { r2: 0.068, rz: 128, ry: -32, seg: 18, cast: false, open: true }); b.sphere(x.shade, -0.085, -0.052, 0.052, 0.03, { seg: 10, cast: false }); b.pop();
    // its flex, down to the outlet in the east wall
    b.bar(tube(), 0, 0.02, 0, 0.06, 0.012, 0.03, 0.006, { round: true, cast: false }); b.bar(tube(), 0.06, 0.012, 0.03, 0.138, 0.29, 0.02, 0.006, { round: true, cast: false });
  },
  /** a slim black digital piano, 88 keys, on a folding stand; keys towards the player (−x of the room) */
  piano(b, t, x) {
    const p = PIANO, L = p.z1 - p.z0, W = p.x1 - p.x0, pk = M.plain('#161618', 0.45), y0 = p.y0, y1 = y0 + 0.154, xf = -W / 2, xb = W / 2, st = tube();   // xf: the player's side
    b.box(pk, xf, y0, -L / 2, xb, y0 + 0.055, L / 2, {}); b.box(pk, xf + 0.185, y0 + 0.055, -L / 2, xb, y1, L / 2, {}); b.box(pk, xf + 0.012, y0 + 0.055, -L / 2, xf + 0.19, y1 - 0.02, -L / 2 + 0.05, {}); b.box(pk, xf + 0.012, y0 + 0.055, L / 2 - 0.05, xf + 0.19, y1 - 0.02, L / 2, {});
    b.box(pk, xf, y0 + 0.055, -L / 2, xf + 0.022, y0 + 0.095, L / 2, {}); b.box(M.plain('#1a1214', 0.9), xf + 0.183, p.key - 0.002, -L / 2 + 0.05, xf + 0.188, p.key + 0.006, L / 2 - 0.05, nc);
    // the keys: 52 white in a strip with the gaps drawn, 36 black ones standing on it
    b.box(M.plain('#ecebe4', 0.35), xf + 0.03, p.key - 0.02, -0.611, xf + 0.184, p.key - 0.001, 0.611, nc); b.geo(x.once('keys', () => new THREE.MeshStandardMaterial({ map: plateTex(1664, 16, (g, w, h) => { g.fillStyle = '#f4f3ee'; g.fillRect(0, 0, w, h); g.fillStyle = '#8f8d86'; for (let i = 1; i < 52; i++) g.fillRect(i * w / 52 - 1, 0, 2, h); }), roughness: 0.32 })), new THREE.PlaneGeometry(1.222, 0.154).rotateX(-Math.PI / 2).rotateY(-Math.PI / 2).translate(xf + 0.107, p.key, 0), nc);
    for (let i = 0; i < 51; i++) { const n = (i + 5) % 7; if (n === 1 || n === 4) continue; const z = -0.611 + (i + 1) * 0.0235; b.box(M.plain('#0b0b0d', 0.3), xf + 0.086, p.key, z - 0.0052, xf + 0.182, p.key + 0.011, z + 0.0052, nc); }
    b.box(M.plain('#0d0d0f', 0.7), xf + 0.215, y1, -0.5, xf + 0.235, y1 + 0.0015, 0.5, nc); b.box(M.plain('#c9c9c6', 0.6), xf + 0.2, y1 + 0.0005, -0.02, xf + 0.206, y1 + 0.001, 0.02, nc);
    // the music rest: a frame with two openings, leaning back
    b.push(xf + 0.245, y1 - 0.004, 0, 0); for (const [za, zb, ya, yb] of [[-0.25, 0.25, 0, 0.03], [-0.25, 0.25, 0.135, 0.17], [-0.25, -0.185, 0, 0.17], [-0.062, 0.062, 0, 0.17], [0.185, 0.25, 0, 0.17]]) b.rbox(pk, 0.02 + (ya + yb) / 2 * 0.3, (ya + yb) / 2, (za + zb) / 2, 0.008, yb - ya, zb - za, 0, { rz: -16 }); b.box(pk, -0.03, 0, -0.26, 0.012, 0.012, 0.26, nc); b.pop();
    // the stand: a foot and a leaning post at each side, two rails and their knobs between
    for (const s of [-1, 1]) { const z = s * 0.36; b.box(st, xf - 0.10, 0, z - 0.022, xb + 0.09, 0.03, z + 0.022, {}); b.bar(st, xb + 0.02, 0.03, z, xf + 0.05, y0 - 0.03, z, 0.042, {}); b.box(st, xf - 0.02, y0 - 0.035, z - 0.02, xb - 0.02, y0, z + 0.02, {}); b.cyl(st, xf + 0.06, y0 - 0.12, z - s * 0.03, 0.02, 0.028, { rx: s * 90, seg: 10, cast: false }); b.cyl(st, xf + 0.16, 0.3, z - s * 0.03, 0.02, 0.028, { rx: s * 90, seg: 10, cast: false }); }
    b.bar(st, xf + 0.10, y0 - 0.13, -0.36, xf + 0.10, y0 - 0.13, 0.36, 0.026, {}); b.bar(st, xf + 0.17, 0.33, -0.36, xf + 0.17, 0.33, 0.36, 0.026, {});
    // the pedal and its lead on the floor
    b.box(st, xf - 0.02, 0, 0.02, xf + 0.06, 0.035, 0.09, nc); b.bar(st, xf + 0.06, 0.012, 0.055, xb + 0.06, 0.012, -0.08, 0.006, { round: true, cast: false }); b.bar(st, xb + 0.06, 0.012, -0.08, xb - 0.03, y0, -0.1, 0.006, { round: true, cast: false });
  },
  booklet(b) { b.rbox(M.plain('#eef2f4', 0.5), 0, 0.118, -0.012, 0.17, 0.236, 0.006, 0, { rx: -16 }); b.rbox(M.plain('#9fcfe2', 0.5), 0.056, 0.118, -0.0075, 0.05, 0.234, 0.004, 0, { rx: -16, cast: false }); },
  monitor(b, t, x) {
    const f = M.plain('#141416', 0.45), y = 0.10, w = 0.555, h = 0.345; b.box(f, -w / 2, y, -0.022, w / 2, y + h, 0.012, {}); b.quad(x.big, '+z', 0, y + h / 2 + 0.006, 0.0125, w - 0.036, h - 0.05, nc);
    b.box(f, -0.035, 0.012, -0.035, 0.035, y + 0.12, -0.018, {}); b.cyl(f, 0, 0, -0.02, 0.125, 0.014, { seg: 24 }); b.box(M.plain('#dcdcd8', 0.6), -w / 2 + 0.018, y + h - 0.017, 0.0122, -w / 2 + 0.058, y + h - 0.006, 0.0128, nc);
  },
  laptop(b, t, x) {
    const c = M.plain(t.colour, 0.45, 0.4), w = 0.36, d = 0.245; b.box(c, -w / 2, 0.002, -d / 2, w / 2, 0.018, d / 2, {}); b.quad(x.once('keyb', () => new THREE.MeshStandardMaterial({ map: keysOf(), roughness: 0.7 })), '+y', 0, 0.0186, -0.035, 0.29, 0.11, nc); b.box(M.plain('#2b2b2e', 0.4), -0.052, 0.018, 0.045, 0.052, 0.0186, 0.108, nc);
    b.push(0, 0.016, -d / 2 + 0.004, 0); const a = -17; b.rbox(c, 0, 0.115, -0.036, w, 0.236, 0.008, 0, { rx: a }); { const g = new THREE.PlaneGeometry(w - 0.02, 0.21); g.rotateX(a * Math.PI / 180); g.translate(0, 0.1165, -0.0305); b.geo(t.screen === 'mail' ? x.mail : x.page, g, nc); } b.pop();
  },
  speaker(b, t, x) { const f = M.plain('#1a1a1c', 0.8); b.cyl(M.plain('#b9bcc0', 0.3, 0.8), 0, 0, 0, 0.056, 0.012, { seg: 18 }); b.cyl(f, 0, 0.012, 0, 0.041, 0.235, { r2: 0.036, seg: 18 }); b.cyl(M.plain('#2a2a2d', 0.4), 0, 0.247, 0, 0.036, 0.006, { r2: 0.03, seg: 18, cast: false }); if (t.led) b.sphere(x.red, -0.040, 0.05, -0.004, 0.003, { seg: 6, cast: false }); },
  mouseMat(b) { b.box(M.plain('#c4161f', 0.85), -0.115, 0, -0.095, 0.115, 0.003, 0.095, nc); b.cyl(M.plain('#d95a5c', 0.85), 0, 0.003, 0.01, 0.05, 0.0004, { seg: 20, cast: false }); b.push(0.02, 0.003, 0, 12); b.sphere(M.plain('#27408c', 0.4), 0, 0.012, 0, 0.034, { sy: 0.55, sz: 1.5, seg: 14, cast: false }); b.sphere(M.plain('#1a2c66', 0.5), 0, 0.017, -0.022, 0.024, { sy: 0.5, sz: 1.1, seg: 10, cast: false }); b.pop(); },
  mug(b) { const m = M.plain('#ece8dd', 0.3); b.cyl(m, 0, 0, 0, 0.041, 0.096, { seg: 20 }); b.cyl(M.plain('#4a3324', 0.25), 0, 0.09, 0, 0.037, 0.0066, { seg: 18, cast: false }); for (const [y0, y1, z0, z1] of [[0.075, 0.07, 0.04, 0.066], [0.07, 0.03, 0.066, 0.064], [0.03, 0.022, 0.064, 0.04]]) b.bar(m, 0, y0, z0, 0, y1, z1, 0.011, { round: true, cast: false }); b.bar(M.plain('#c9ccce', 0.25, 0.9), -0.02, 0.03, 0, 0.045, 0.15, -0.02, 0.005, { round: true, cast: false }); },
  phoneStand(b) { const m = M.plain('#141416', 0.4, 0.4); b.box(m, -0.035, 0, -0.045, 0.035, 0.006, 0.045, nc); b.rbox(m, 0, 0.055, -0.02, 0.05, 0.11, 0.005, 0, { rx: -20, cast: false }); b.box(m, -0.03, 0.03, 0.0, 0.03, 0.035, 0.022, nc); },
  powerStrip(b, t, x) { const m = M.plain('#edebe5', 0.45); b.box(m, -0.028, 0, -0.12, 0.028, 0.036, 0.12, nc); for (const z of [-0.075, -0.02]) b.cyl(M.plain('#b9b6ae', 0.6), 0, 0.036, z, 0.017, 0.001, { seg: 12, cast: false }); b.box(M.plain('#17171a', 0.5), -0.026, 0.036, 0.02, 0.026, 0.085, 0.066, nc); b.sphere(x.red, 0.0, 0.037, 0.1, 0.004, { seg: 6, cast: false }); b.bar(m, 0, 0.018, -0.12, -0.05, 0.012, -0.17, 0.007, { round: true, cast: false }); },
  handheld(b, t) { b.box(M.plain('#17181b', 0.3), -0.087, 0, -0.051, 0.087, 0.013, 0.051, nc); b.box(M.plain('#0a0b0e', 0.14), -0.077, 0.013, -0.043, 0.077, 0.0134, 0.043, nc); for (const s of [0, 1]) { const m = M.plain(t.ends[s], 0.5), a = s ? 0.087 : -0.12; b.box(m, a, 0, -0.051, a + 0.033, 0.013, 0.051, nc); b.cyl(M.plain('#1b1b1e', 0.6), a + 0.016, 0.013, s ? 0.012 : -0.02, 0.008, 0.007, { seg: 10, cast: false }); } },
  charger(b) { b.box(M.plain('#141416', 0.5), -0.026, -0.03, 0.004, 0.026, 0.04, 0.05, nc); b.bar(tube(), 0, -0.03, 0.03, 0.02, -0.135, 0.07, 0.006, { round: true, cast: false }); b.bar(tube(), 0.02, -0.135, 0.07, 0.24, -0.13, 0.2, 0.006, { round: true, cast: false }); },
  slab(b, t) { const [w, h, d] = t.size; b.box(M.plain(t.colour, t.metal ? 0.4 : 0.55, t.metal ?? 0), -w / 2, 0, -d / 2, w / 2, h, d / 2, nc); },
  waterBottle(b) { const g = M.glass('#dbe8ee', 0.4), c = M.plain('#f0f0ee', 0.5); b.cyl(g, 0, 0, 0, 0.032, 0.15, { seg: 14, cast: false }); b.cyl(g, 0, 0.15, 0, 0.032, 0.035, { r2: 0.013, seg: 14, cast: false }); b.cyl(c, 0, 0.185, 0, 0.0145, 0.016, { seg: 10, cast: false }); b.cyl(M.plain('#7fa6cf', 0.6), 0, 0.075, 0, 0.0325, 0.045, { seg: 14, cast: false, open: true }); },
  waterJug(b) { const g = M.glass('#dfe7ea', 0.5); b.cyl(g, 0, 0, 0, 0.074, 0.17, { seg: 16, cast: false }); b.cyl(g, 0, 0.17, 0, 0.074, 0.07, { r2: 0.022, seg: 16, cast: false }); b.cyl(M.plain('#e8e8e4', 0.5), 0, 0.24, 0, 0.02, 0.018, { seg: 12, cast: false }); b.cyl(M.plain('#c7a13a', 0.7), 0, 0.05, 0, 0.0755, 0.075, { seg: 16, cast: false, open: true }); b.bar(g, 0.055, 0.21, 0, 0.085, 0.12, 0, 0.018, { round: true, cast: false }); },
  candleJar(b) { b.cyl(M.plain('#e6dcc6', 0.4), 0, 0, 0, 0.038, 0.07, { seg: 16, cast: false }); b.cyl(M.glass('#e8eef0', 0.3), 0, 0, 0, 0.04, 0.09, { seg: 16, cast: false }); b.cyl(k(), 0, 0.09, 0, 0.04, 0.014, { seg: 16, cast: false }); },
  glassJar(b, t) { const [w, h] = t.size; b.cyl(M.glass('#dfe9ea', 0.36), 0, 0, 0, w / 2, h * 0.86, { seg: 16, cast: false }); b.cyl(M.plain(t.lid, 0.4), 0, h * 0.86, 0, w * 0.44, h * 0.14, { seg: 16, cast: false }); },
  lidJar(b, t) { const [w, h] = t.size; b.cyl(M.plain(t.colour, 0.4), 0, 0, 0, w / 2, h * 0.82, { seg: 16 }); b.cyl(M.plain('#efe9dc', 0.6), 0, h * 0.22, 0, w / 2 + 0.0008, h * 0.34, { seg: 16, cast: false, open: true }); b.cyl(M.plain(t.lid, 0.4), 0, h * 0.82, 0, w * 0.46, h * 0.18, { seg: 16, cast: false }); },
  noodleCup(b) { b.cyl(M.plain('#a81f1c', 0.5), 0, 0, 0, 0.038, 0.085, { r2: 0.053, seg: 18 }); b.cyl(M.plain('#1a1413', 0.5), 0, 0.03, 0, 0.0445, 0.022, { r2: 0.0485, seg: 18, cast: false, open: true }); b.cyl(M.plain('#d9d0c0', 0.5), 0, 0.085, 0, 0.0545, 0.004, { seg: 18, cast: false }); },
  foodTub(b) { b.rbox(M.plain('#8a5a34', 0.6), 0, 0.027, 0, 0.165, 0.05, 0.115, 0, {}); b.box(M.glass('#e8e4da', 0.45), -0.088, 0.002, -0.062, 0.088, 0.058, 0.062, nc); b.box(M.plain('#efe8d6', 0.4), -0.092, 0.056, -0.066, 0.092, 0.066, 0.066, nc); b.box(M.plain('#c98a35', 0.6), -0.05, 0.066, -0.036, 0.05, 0.0665, 0.036, nc); },
  cardBox(b, t) { const [w, h, d] = t.size, m = M.plain(t.colour, 0.85); b.box(m, -w / 2, 0, -d / 2, w / 2, h, d / 2, {}); if (t.band) { const n = M.plain(t.band, 0.8); b.box(n, -w / 2 - 0.0006, h * 0.12, -d / 2 - 0.0006, w / 2 + 0.0006, h * 0.36, d / 2 + 0.0006, nc); b.box(n, -w * 0.28, h * 0.55, -d / 2 - 0.0008, w * 0.28, h * 0.78, d / 2 + 0.0008, nc); } else b.box(M.plain('#c9ab7c', 0.7), -w / 2 + 0.002, h, -0.025, w / 2 - 0.002, h + 0.0008, 0.025, nc); },
  cartons(b, t) { const [w, h, d] = t.size, y = h * 0.55; KINDS.cardBox(b, { size: [w, y, d], colour: t.colour }); b.push(-0.02, y, 0.005, 3); KINDS.cardBox(b, { size: [w * 0.86, h - y, d * 0.9], colour: '#a07b4f' }); b.pop(); },
  /** a foil or paper bag standing up: full below, flat and crimped at its top */
  pouch(b, t) {
    const [w, h, d] = t.size, f = noise(t.id.length), n = 10, m = 8, pos = [], one = [];
    for (let j = 0; j <= m; j++) for (let i = 0; i <= n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, v = j / m, e = Math.sin(Math.min(1, v * 1.15 + 0.16) * Math.PI) ** 0.6 * (1 - v * 0.35) + 0.04, cx = Math.cos(a), sz = Math.sin(a); pos.push(Math.sign(cx) * Math.abs(cx) ** 0.55 * w / 2 * (1 + 0.05 * f(v, i)), v * h, Math.sign(sz) * Math.abs(sz) ** 0.8 * d / 2 * e + 0.006 * f(a, v * 2)); }
    for (let j = 0; j < m; j++) for (let i = 0; i < n * 2; i++) { const a = j * (n * 2 + 1) + i, q = a + n * 2 + 1; one.push(a, q, a + 1, a + 1, q, q + 1); }
    sheet(b, M.plain(t.colour, 0.42), pos, one); b.rbox(M.plain(t.band, 0.5), 0, h * 0.5, d * 0.42, w * 0.6, h * 0.24, 0.012, 0, { cast: false });
  },
  gift(b, t, x) { const [w, h, d] = t.size, g = M.plain('#1f7a3c', 0.5), p = x.once('wrap', () => new THREE.MeshStandardMaterial({ map: wrap(), roughness: 0.5 })); b.box(p, -w / 2, 0, -d / 2, w / 2, h, d / 2, {}); b.box(g, -0.09, -0.0005, -d / 2 - 0.001, -0.07, h + 0.001, d / 2 + 0.001, nc); for (const s of [-1, 1]) b.sphere(g, -0.08 + s * 0.024, h + 0.012, 0, 0.02, { sy: 0.6, sz: 0.55, seg: 8, cast: false }); },
  papers(b, t, x) { const [w, , d] = t.size, G = rng(t.id.charCodeAt(t.id.length - 1)); for (let i = 0; i < t.n; i++) { const m = x.once('page' + (i % 2), () => new THREE.MeshStandardMaterial({ map: page(i % 2 + 3), roughness: 0.9 })); const g = new THREE.PlaneGeometry(w, d).rotateX(-Math.PI / 2).rotateY((G() - 0.5) * 0.9); g.translate((G() - 0.5) * 0.09, 0.002 + i * 0.0022, (G() - 0.5) * 0.1); b.geo(m, g, nc); } },
  books(b, t) { const [w, h, d] = t.size, c = ['#c96a26', '#e6e2d6', '#a32a3a', '#2f3a55'], n = c.length; for (let i = 0; i < n; i++) { const y = i * h / n; b.push((i % 2 - 0.5) * 0.012, y, 0, (i * 5) % 7 - 3); b.box(M.plain(c[i], 0.6), -w / 2, 0, -d / 2, w / 2, h / n - 0.001, d / 2, nc); b.box(M.plain('#ece6d6', 0.9), -w / 2 + 0.004, 0.003, -d / 2 - 0.0005, w / 2 + 0.0005, h / n - 0.004, d / 2 + 0.0005, nc); b.pop(); } },
  paperRoll(b) { b.cyl(M.plain('#f1efe8', 0.95), 0, 0, 0, 0.052, 0.1, { seg: 18 }); b.cyl(M.plain('#a88d66', 0.9), 0, 0.1, 0, 0.02, 0.0006, { seg: 12, cast: false }); },
  /** the black desk lamp: a round foot, a thick bent neck, a flat oval head. Leans towards +z */
  gooseLamp(b) { const m = M.plain('#1a1a1c', 0.5); b.cyl(m, 0, 0, 0, 0.09, 0.02, { r2: 0.082, seg: 22 }); const q = [[0, 0.02, -0.03], [0, 0.17, -0.05], [0, 0.27, -0.03], [0, 0.335, 0.03], [0, 0.355, 0.09]]; for (let i = 0; i < q.length - 1; i++) { b.bar(m, ...q[i], ...q[i + 1], 0.026, { round: true, seg: 10 }); b.sphere(m, ...q[i + 1], 0.013, { seg: 8, cast: false }); } b.sphere(m, 0, 0.35, 0.18, 0.1, { sx: 0.62, sy: 0.24, sz: 1.15, seg: 16 }); },
  floorSheet(b, t, x) { const [w, h, d] = t.size, c = creases(61, 26), f = noise(14); const n = 44, m = 48, pos = [], idx = []; for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) { const u = i / n, v = j / m; pos.push((u - 0.5) * w * (1 + 0.05 * Math.sin(v * 5)) + 0.02 * Math.sin(v * 9), 0.004 + h * 0.5 * Math.max(0, f(u, v)) + 0.013 * c(u, v), (v - 0.5) * d + 0.035 * Math.sin(u * 4 + 1)); } for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; idx.push(a, q, a + 1, a + 1, q, q + 1); } const uv = []; for (let i = 0; i < pos.length; i += 3) uv.push(pos[i] / w + 0.5, pos[i + 2] / d + 0.5); sheet(b, x.once('sheet' + t.colour, () => new THREE.MeshStandardMaterial({ map: sheetTex(t.colour, 61), roughness: 0.92 })), pos, idx, { ...nc, uv }); },
  /** a plastic carrier bag that stands by itself, its handles up */
  shopBag(b, t) {
    const [w, h, d] = t.size, m = M.plain(t.colour, 0.55), f = noise(t.id.length + 2), n = 26, q = 9, pos = [], idx = [], back = [];
    for (let j = 0; j <= q; j++) for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, v = j / q, e = (0.86 + 0.2 * Math.sin(v * 2.7)) * (1 + 0.1 * f(Math.cos(a) * 0.7, v * 1.5 + Math.sin(a) * 0.6)); pos.push(Math.cos(a) * w / 2 * e, v * h * (0.80 + 0.05 * Math.sin(a * 3 + 1) * v), Math.sin(a) * d / 2 * e * (1 - 0.3 * v)); }
    for (let j = 0; j < q; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, z = a + n + 1; idx.push(a, z, a + 1, a + 1, z, z + 1); back.push(a, a + 1, z, a + 1, z + 1, z); }
    sheet(b, m, pos, idx); sheet(b, m, pos.slice(), back, nc); for (const s of [-1, 1]) { b.bar(m, -w * 0.22, h * 0.78, s * d * 0.3, -w * 0.1, h, s * d * 0.16, 0.022, { t2: 0.006, cast: false }); b.bar(m, -w * 0.1, h, s * d * 0.16, w * 0.1, h * 0.99, s * d * 0.16, 0.022, { t2: 0.006, cast: false }); b.bar(m, w * 0.1, h * 0.99, s * d * 0.16, w * 0.22, h * 0.78, s * d * 0.3, 0.022, { t2: 0.006, cast: false }); } b.push(0, h * 0.3, 0); heap(b, M.plain('#cfcac0', 0.9), w * 0.7, h * 0.3, d * 0.6, 7); b.pop();
  },
  cables(b) { const m = tube(), G = rng(19); for (let i = 0; i < 8; i++) { let p = [(G() - 0.5) * 0.12, 0.004, -0.33 + G() * 0.2]; for (let j = 0; j < 7; j++) { const q = [p[0] + (G() - 0.5) * 0.09, 0.004 + (i % 3) * 0.003, p[2] + 0.05 + G() * 0.05]; b.bar(m, ...p, ...q, 0.0055, { round: true, seg: 5, cast: false }); p = q; } } },
  cableHeap(b, t) { const m = M.plain(t.colour, 0.6), G = rng(t.id.length * 7), [w, , d] = t.size ?? [0.2, 0.02, 0.16]; for (let i = 0; i < 5; i++) { const r = 0.4 + G() * 0.6, x = (G() - 0.5) * w * 0.4, z = (G() - 0.5) * d * 0.4, p0 = G() * 6; for (let j = 0; j < 14; j++) { const a = p0 + j / 14 * 6.6, c = p0 + (j + 1) / 14 * 6.6, y = 0.004 + i * 0.004; b.bar(m, x + Math.cos(a) * w / 2 * r, y, z + Math.sin(a) * d / 2 * r, x + Math.cos(c) * w / 2 * r, y, z + Math.sin(c) * d / 2 * r, 0.005, { round: true, seg: 5, cast: false }); } } },
  whiteStep(b, t) { const [w, h, d] = t.size, m = M.plain('#e4e2dc', 0.6); b.box(m, -w / 2, h - 0.016, -d / 2, w / 2, h, d / 2, {}); b.box(m, -w / 2, h * 0.42, -d / 2, w / 2, h * 0.42 + 0.014, d / 2, nc); for (const s of [-1, 1]) b.box(m, s * (w / 2 - 0.008) - 0.008, 0, -d / 2, s * (w / 2 - 0.008) + 0.008, h, d / 2, {}); b.push(-0.03, h, 0, 12); KINDS.books(b, { size: [0.14, 0.05, 0.2] }); b.pop(); b.rbox(M.plain('#dfe9ee', 0.9), 0.1, h + 0.012, 0.02, 0.11, 0.024, 0.15, 24, nc); b.box(k(), 0.02, h * 0.42 + 0.014, -0.08, 0.15, h * 0.42 + 0.07, 0.07, nc); },
  /* the living room's west side */
  hutch(b, t) {
    const [w, h, d] = t.size, m = M.plain('#6a3f22', 0.55), dk = M.plain('#4b2b17', 0.6), G = rng(52), C = ['#b9b2a4', '#7d2f2a', '#2f4a66', '#c9a13a', '#e3dfd5', '#3b3b40', '#5d7a52', '#8a5b3a'], y0 = 0.74, s = (h - y0 - 0.02) / 3;
    b.box(m, -w / 2, y0 - 0.03, -d / 2, w / 2, y0, d / 2, {}); for (const x of [-w / 2, w / 2 - 0.025]) { b.box(m, x, 0, -d / 2, x + 0.025, y0 - 0.03, d / 2 - 0.02, {}); b.box(m, x, y0, -d / 2, x + 0.025, h, -d / 2 + 0.28, {}); } b.box(m, -0.012, y0, -d / 2, 0.012, h, -d / 2 + 0.28, {}); b.box(dk, -w / 2, 0.2, -d / 2, w / 2, h, -d / 2 + 0.012, nc);
    for (let i = 1; i <= 3; i++) b.box(m, -w / 2, y0 + i * s - 0.02, -d / 2, w / 2, y0 + i * s, -d / 2 + 0.28, {}); b.box(m, 0.02, 0.5, -d / 2 + 0.03, w / 2 - 0.03, y0 - 0.03, d / 2 - 0.02, {}); b.box(M.plain('#c7b27a', 0.4, 0.5), w / 4 - 0.03, 0.6, d / 2 - 0.02, w / 4 + 0.05, 0.612, d / 2 - 0.008, nc);
    for (let i = 0; i <= 3; i++) { let x = -w / 2 + 0.05; while (x < w / 2 - 0.14) { const q = 0.07 + G() * 0.16, k2 = Math.min(s - 0.06, 0.06 + G() * 0.2), y = y0 + i * s; if (!(x < 0.02 && x + q > -0.02) && G() > 0.12) b.box(M.plain(C[Math.floor(G() * C.length)], 0.8), x, y, -d / 2 + 0.03, x + q, y + k2, -d / 2 + 0.2 + G() * 0.06, nc); x += q + 0.012; } }
    for (const [x, q, c] of [[-0.62, 0.3, '#4a4d55'], [-0.28, 0.3, '#7a2a28']]) { b.box(M.plain(c, 0.8), x, 0, -0.1, x + q, 0.16, 0.2, nc); b.box(M.plain('#d9d5ca', 0.8), x, 0.16, -0.1, x + q, 0.3, 0.2, nc); }
  },
  calendar(b, t) { const [w, h] = t.size; b.box(M.plain('#e2cfa0', 0.8), -w / 2, 0, 0, w / 2, h, 0.004, nc); b.box(M.plain('#b0472f', 0.8), -w * 0.3, h * 0.62, 0.004, w * 0.3, h * 0.82, 0.005, nc); b.box(M.plain('#f0ece0', 0.8), -w * 0.2, h * 0.08, 0.004, w * 0.2, h * 0.36, 0.012, nc); b.box(M.plain('#7c8f5c', 0.8), -w * 0.4, h * 0.42, 0.004, w * 0.4, h * 0.56, 0.005, nc); },
  wallNotes(b, t) { const [w, h] = t.size, G = rng(73); for (let i = 0; i < 13; i++) { const x = (G() - 0.5) * w, y = G() * h; if (Math.abs(x) < 0.28 && y > 0.2) continue; b.push(x, y, 0.0012 * (i % 3) + 0.001); b.rbox(M.plain('#eeede8', 0.9), 0, 0, 0, 0.15 + G() * 0.06, 0.2 + G() * 0.06, 0.001, 0, { rz: (G() - 0.5) * 16, cast: false }); b.pop(); } },
  blackDrawers(b, t) { const [w, h, d] = t.size, f = k(), cl = M.plain('#8f969b', 0.35), n = 3, s = (h - 0.03) / n; b.box(f, -w / 2, 0, -d / 2, w / 2, h, d / 2 - 0.012, {}); for (let i = 0; i < n; i++) { b.box(cl, -w / 2 + 0.03, 0.03 + i * s, d / 2 - 0.012, w / 2 - 0.03, 0.03 + i * s + s - 0.04, d / 2, nc); b.box(f, -0.07, i * s + s - 0.02, d / 2 - 0.002, 0.07, i * s + s, d / 2 + 0.008, nc); } },
  stripedMat(b, t) { const [w, h, d] = t.size, n = 14; for (let i = 0; i < n; i++) b.box(M.plain(i % 3 === 1 ? '#6d665b' : i % 3 ? '#3f3d3b' : '#524d46', 0.98), -w / 2 + i * w / n, 0, -d / 2, -w / 2 + (i + 1) * w / n, h, d / 2, nc); },
  /** what the open part of the closet shows: a shelf of folded clothes, a rail of blue hangers, two suitcases below. Its frame is the closet's middle */
  closetInside(b) {
    const C = R.closet, m = mats(), x0 = C.x0 - (C.x0 + C.x1) / 2, x1 = -x0, zb = C.z0 - 6.0 + 0.01, zf = R.z0 - P.PART - 6.0, G = rng(15);
    b.box(m.white, x0, 1.70, zb, x1, 1.72, zb + 0.42, nc); b.bar(M.plain('#e9e8e4', 0.4), x0, 1.605, zb + 0.28, x1, 1.605, zb + 0.28, 0.03, { round: true });
    // hangers and clothes: blue quilted jacket, navy shirt, a dark one, a bright blue jacket, a dark red one (12/7/2021)
    const cl = [['#1d4c8e', 0.80, 0.05], ['#1c3258', 0.86, 0.03], ['#22344f', 0.86, 0.03], ['#24262c', 0.98, 0.03], ['#2a59a8', 0.90, 0.045], ['#5e1c24', 0.92, 0.04]];
    for (let i = 0; i < 16; i++) { const x = x0 + 0.07 + i * 0.05 + G() * 0.012, z = zb + 0.28; b.bar(M.plain('#1d3f9e', 0.5), x, 1.60, z, x, 1.545, z, 0.005, { round: true, seg: 5, cast: false }); for (const s of [-1, 1]) b.bar(M.plain('#1d3f9e', 0.5), x, 1.545, z, x + 0.01, 1.49, z + s * 0.19, 0.008, { round: true, seg: 5, cast: false }); }
    cl.forEach(([c, y, t], i) => { const x = x0 + 0.10 + i * 0.105, z = zb + 0.28, q = M.plain(c, 0.85), n = 9, pos = [], idx = [], bk = []; for (let j = 0; j <= 6; j++) for (let a = 0; a <= n * 2; a++) { const p = a / (n * 2) * Math.PI * 2, v = j / 6, w = (0.13 + 0.09 * Math.min(1, v * 2.4)) * (1 + 0.05 * Math.sin(p * 4 + i)), yy = 1.53 - v * (1.53 - y); pos.push(x + Math.cos(p) * t * (0.55 + 0.45 * v) + 0.008 * Math.sin(p * 3 + v * 4), yy, z + Math.sin(p) * w); } for (let j = 0; j < 6; j++) for (let a = 0; a < n * 2; a++) { const u = j * (n * 2 + 1) + a, w = u + n * 2 + 1; idx.push(u, u + 1, w, u + 1, w + 1, w); bk.push(u, w, u + 1, u + 1, w, w + 1); } sheet(b, q, pos, idx); sheet(b, q, pos.slice(), bk, nc); });
    // the shelf: folded clothes, a yellow bag
    for (const [x, c, w, h] of [[x0 + 0.13, '#1f3e7a', 0.22, 0.07], [x0 + 0.13, '#27303f', 0.24, 0.12], [x0 + 0.68, '#e3e0d8', 0.26, 0.06], [x0 + 0.66, '#6d1f28', 0.24, 0.11], [x0 + 0.72, '#1b2130', 0.25, 0.17]]) { b.push(x, 1.72 + (h - 0.055), zb + 0.24, 4); softBox(b, M.plain(c, 0.95), w, 0.06, 0.3, { r: 0.028, nx: 8, nz: 8, bump: noise(3) }); b.pop(); }
    b.push(x0 + 0.36, 1.70, zb + 0.30, 0); heap(b, M.plain('#d9cf2f', 0.5), 0.34, 0.15, 0.26, 9, { folds: 0.7 }); b.pop(); b.rbox(M.plain('#d9cf2f', 0.5), x0 + 0.33, 1.66, zb + 0.43, 0.24, 0.13, 0.02, 0, nc);
    // the big black suitcase lying behind the opening, a soft one on it, a dark red one on end at the left
    b.box(M.plain('#17191e', 0.8), x0 + 0.17, 0.02, zb + 0.03, x0 + 0.95, 0.31, zb + 0.51, { solid: true }); b.box(M.plain('#0f1115', 0.7), x0 + 0.17, 0.155, zb + 0.51, x0 + 0.95, 0.165, zb + 0.515, nc); b.box(M.plain('#b9aa90', 0.95), x0 + 0.2, 0.31, zb + 0.06, x0 + 0.9, 0.33, zb + 0.5, nc); b.push(x0 + 0.55, 0.33, zb + 0.28); softBox(b, M.plain('#1b1e26', 0.85), 0.72, 0.13, 0.42, { r: 0.05, nx: 10, nz: 8 }); b.pop();
    b.box(M.plain('#4a1019', 0.6), x0 + 0.02, 0.02, zb + 0.10, x0 + 0.14, 0.76, zb + 0.55, {}); for (let i = 0; i < 4; i++) b.box(M.plain('#340a11', 0.6), x0 + 0.14, 0.08, zb + 0.15 + i * 0.1, x0 + 0.144, 0.72, zb + 0.17 + i * 0.1, nc); void zf;
  },
};

/** the closet's two sliding doors, the east one drawn a little west so that the closet's west end stands open (IMG_7353) */
function closetDoors(b) {
  const C = R.closet, m = mats(), z = R.z0 - 0.05, w = C.x1 - C.join, a = C.open[1];
  b.box(m.white, a, 0.015, z + 0.004, a + (C.x1 - a) * 0.56 + 0.12, C.y1 - 0.01, z + 0.024, { solid: true }); b.box(m.white, C.x1 - w - 0.02, 0.015, z - 0.026, C.x1, C.y1 - 0.01, z - 0.006, { solid: true });
  for (const x of [a + 0.006, C.x1 - w - 0.014]) b.box(M.plain('#cfcdc6', 0.5), x, 0.015, x === a + 0.006 ? z + 0.024 : z - 0.006, x + 0.016, C.y1 - 0.01, (x === a + 0.006 ? z + 0.024 : z - 0.006) + 0.003, nc);
  b.box(m.trim, C.x0, C.y1 - 0.045, R.z0 - P.PART + 0.02, C.x1, C.y1 + 0.004, R.z0 - 0.002, nc); b.box(m.alu, C.x0, 0, z - 0.03, C.x1, 0.012, z + 0.03, nc);
}

/* ── the blinds of his window ── */
/** seventeen slats hung in the recess, a mesh of instances so that they can turn with the hour and stir */
function slats() {
  const W = R.window, n = 21, w = 0.089, h = W.y1 - W.y0 - 0.05, g = new THREE.PlaneGeometry(w, h, 3, 1); { const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, 0.007 * Math.cos(p.getX(i) / w * Math.PI)); g.translate(0, -h / 2, 0); g.computeVertexNormals(); }
  const m = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: '#e6e5e1', roughness: 0.75, side: THREE.DoubleSide }), n); m.name = 'blinds'; m.castShadow = true; m.receiveShadow = true; m.frustumCulled = false;
  const O = new THREE.Object3D(), span = W.x1 - W.x0;
  /** turn: degrees each slat stands from shut · open: the share of the width left bare at the west end (they are drawn to the east: IMG_8697, 9884) · t: the clock */
  m.set = (turn, open, t = 0) => { for (let i = 0; i < n; i++) { const x = W.x1 - 0.045 - (i / (n - 1)) * (span * (1 - open) - 0.09), s = 1.6 * Math.sin(t * 0.55 + i * 0.5) + 0.8 * Math.sin(t * 1.3 + i * 1.1); O.position.set(x, UP + W.y1 - 0.035, D + 0.045); O.rotation.set(0.0035 * Math.sin(t * 0.6 + i * 0.45), Math.PI + (turn + s + ((i * 7) % 5 - 2) * 2.2) * Math.PI / 180, 0); O.updateMatrix(); m.setMatrixAt(i, O.matrix); } m.instanceMatrix.needsUpdate = true; };
  return m;
}
const OUT = { sang: '#ffffff', chieu: '#c9cdd6', toi: '#0d0f14' };           // the light on the building across the yard
const BLIND = { sang: [48, 0.18], chieu: [66, 0.18], toi: [50, 0.18] };       // the afternoon's: IMG_8697 (edge on, the wall across the yard shows between them); the night's: IMG_9884; the morning's is a guess between them

/* ── the room, built ── */
export function buildRoom(b, ctx, scene, shared) {
  const bag = new Map(), once = (n, f) => { let v = bag.get(n); if (!v) bag.set(n, v = f()); return v; };
  const lamp = c => { const m = new THREE.MeshStandardMaterial({ color: c, emissive: '#ffdf9e', emissiveIntensity: 0, roughness: 0.5, side: THREE.DoubleSide }); m.userData.noCast = true; return m; };
  /* the big screen: a picture that is redrawn (a match) or stays (the lake) */
  const cv = document.createElement('canvas'); cv.width = 384; cv.height = 224; const g2 = cv.getContext('2d'), tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const lit = t => { const m = M.screen(t); m.toneMapped = true; return m; };
  const x = { once, bowl: lamp('#cfae78'), shade: lamp('#e3cfa4'), big: lit(tex), mail: lit(screenTex('mail')), page: lit(screenTex('page')), red: new THREE.MeshBasicMaterial({ color: '#ff3a22' }) };
  x.red.userData.noCast = true;

  // the fixed parts: the closet's doors, the blinds' rail
  b.push(0, UP, 0, 0, true); closetDoors(b); { const W = R.window, m = mats(); b.box(m.white, W.x0 + 0.004, W.y1 - 0.034, D + 0.022, W.x1 - 0.004, W.y1 - 0.002, D + 0.07, nc); } b.pop();
  /* the things, a group per span of years: a span's group is shown or not as a whole, and its solids with it */
  const spans = new Map(); for (const t of THINGS) { const key = (t.years ?? [2019, 2022]).join('–'); if (!spans.has(key)) spans.set(key, []); spans.get(key).push(t); }
  const where = {}, groups = [], pianoRows = t => t.id === 'piano';
  const make = (rows, name, up = UP) => { const from = shared.solids.length; const g = part(scene, shared, q => { q.push(0, up, 0, 0, true); for (const t of rows) { q.push(t.at[0], t.y ?? 0, t.at[1], t.turn ?? 0); const box = [9, 9, 9, -9, -9, -9]; q.geo = function (mat, g, o) { Builder.prototype.geo.call(this, mat, g, o); const a = g.attributes.position.array; for (let i = 0; i < a.length; i += 3) for (let k = 0; k < 3; k++) { box[k] = Math.min(box[k], a[i + k]); box[k + 3] = Math.max(box[k + 3], a[i + k]); } return this; }; KINDS[t.kind](q, t, x); delete q.geo; where[t.id] = box; if (t.solid) { const [w, h, d] = t.size ?? [0.42, 0.95, 0.44]; if (t.kind === 'piano') { q.solid(-w / 2 - 0.08, 0, -d / 2, 0.32, 0.86, d / 2); } else q.solid(-w / 2, 0, -d / 2, w / 2, h, d / 2); } q.pop(); } q.pop(); }, name); const so = shared.solids.slice(from).map(s => ({ s, y0: s.y0, y1: s.y1 })); groups.push({ g, rows, so }); return g; };
  for (const [key, rows] of spans) { const rest = rows.filter(t => !pianoRows(t)); if (rest.length) make(rest, 'room ' + key); }
  const piano = make(THINGS.filter(pianoRows), 'piano');
  make(LIVING, 'living 2021–2022', 0);
  const blinds = slats(); scene.add(blinds);

  ctx.hot.push({ id: 'desk', pos: [2.60, UP + 1.12, 9.42], r: 0.35 }, { id: 'piano', pos: [PIANO.x0 + 0.12, UP + 0.95, (PIANO.z0 + PIANO.z1) / 2], r: 0.35 });

  let year = 2021, hour = 'chieu', turn = BLIND.chieu, last = -1;
  const show = () => {
    const on = 1, still = year !== 2021; if (still) { if (year >= 2022) lake(g2, cv.width, cv.height); else { g2.fillStyle = '#0b0c0f'; g2.fillRect(0, 0, cv.width, cv.height); } } else match(g2, cv.width, cv.height, 0); tex.needsUpdate = true;
    const n = hour === 'toi' ? 0.92 : 0.8; x.big.color.setScalar(on * n); x.mail.color.setScalar(hour === 'toi' ? 0.8 : 0.85); x.page.color.setScalar(0.9);
  };
  const state = {
    setYear(y) { year = y; for (const { g, rows, so } of groups) { const v = shown(rows[0], y); g.visible = v; for (const q of so) { q.s.y0 = v ? q.y0 : -2; q.s.y1 = v ? q.y1 : -1; } } show(); },
    /** which bulbs burn: the small shade from the afternoon on (23/12/2021, 15:32), the bowl too at night (23/5/2021, 19:44) */
    setHour(h) { hour = h; turn = BLIND[h] ?? BLIND.chieu; x.bowl.emissiveIntensity = h === 'toi' ? 1.25 : 0; x.shade.emissiveIntensity = h === 'toi' ? 1.5 : h === 'chieu' ? 1.25 : 0; blinds.set(...turn); const o = OUT[h] ?? OUT.chieu; for (const q of mats().across) q.color.copy(q.userData.day).multiply(new THREE.Color(o)); show(); },
    /** the room emptied, as on its last night: for the pictures of 31/3/2022 (tools only) */
    bare(v) { for (const { g, rows } of groups) g.visible = v ? false : shown(rows[0], year); lampOnly.visible = v; },
    /** the match on the screen, and the slats stirring by a degree or two; only for an eye upstairs in the south half */
    animate(dt, t, cam) { if (!cam || cam.position.y < UP + 0.2 || cam.position.z < 5.6 || cam.position.x > 3.4) return; blinds.set(...turn, t); if (year === 2021 && Math.floor(t * 8) !== last) { last = Math.floor(t * 8); match(g2, cv.width, cv.height, t); tex.needsUpdate = true; } },
  };
  /* on the last night the lamp stood alone in the room (IMG_9884) */
  const lampOnly = part(scene, shared, q => { q.push(LAMP.x, UP, LAMP.z); KINDS.floorLamp(q, THINGS.find(t => t.id === 'lamp'), x); q.pop(); }, 'lamp of the last night'); lampOnly.visible = false;
  /* for the checks: how far each thing really reaches (x0, y0, z0, x1, y1, z1), and what moves and glows */
  return { ...state, piano, where, parts: { blinds, screen: tex, bowl: x.bowl, shade: x.shade } };
}
