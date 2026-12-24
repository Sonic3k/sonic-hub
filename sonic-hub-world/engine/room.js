/* A room of his, shown as it was on a date: the things that stood in his rooms, one function per KIND of thing (KINDS), and
   what every such room does with them (datedRoom): rows of data with dates (a place's things.js), a floor lamp whose small bulb throws
   the room's shadows while it burns, soft shade where a thing stands, screens, a piano whose keys go down. First made for places/anza-20606;
   places/gardena-2112 is the second. What only one place has (its closet, its blinds, its door) stays with that place and is handed in.

   A thing is drawn in its own frame: origin under its middle, its front towards +z, sizes in metres. Everything is made by code;
   no picture of his is in it. Papers, covers and screens carry plain bars and shapes, never words. */
import * as THREE from 'three';
import { M, canvasTex, plateTex, rng } from './tex.js';
import { Builder, part } from './kit.js';
import { linenRelief } from './relief.js';
import { there } from './dates.js';

/** the piano he moved with him: the maker's size, how high its body and its white keys stand on its folding legs */
export const PIANO_SIZE = { w: 0.295, l: 1.326, y0: 0.645, key: 0.774 };

export const nc = { cast: false }, dark = () => M.plain('#17171a', 0.5), tube = () => M.plain('#1b1b1d', 0.45, 0.4);
const k = dark;

/* ── soft shapes ── */
export const noise = seed => { const G = rng(seed), a = Array.from({ length: 7 }, () => [2 + G() * 9, 2 + G() * 9, G() * 6.3, 0.4 + G() * 0.6]); return (u, v) => a.reduce((s, [x, y, p, w]) => s + Math.sin(u * x + v * y + p) * w, 0) / 4; };
/** how high a cloth lies at (u, v), in metres: a few broad folds, each running its own bent way and dying out, some of them
    gathered at a pulled place (IMG_6681, 6682, 9528) */
export const drape = (seed, n = 26, fans = 4) => {
  const G = rng(seed), L = [], one = (x, y, a, l) => L.push({ x, y, c: Math.cos(a), s: Math.sin(a), l, w: 0.012 + G() * 0.028, h: (0.004 + G() * 0.008) * (G() < 0.28 ? -0.7 : 1), k: (G() - 0.5) * 1.8, one: false });
  for (let i = 0; i < n; i++) one(G(), G(), G() * 6.28, 0.14 + G() * 0.3);
  for (let f = 0; f < fans; f++) { const x = 0.15 + G() * 0.7, y = 0.15 + G() * 0.7, a0 = G() * 6.28; for (let i = 0; i < 6; i++) { one(x, y, a0 + i * 0.62 + G() * 0.3, 0.2 + G() * 0.24); L[L.length - 1].one = true; } }
  return (u, v) => { let s = 0; for (const f of L) { const dx = u - f.x, dy = v - f.y, t = dx * f.c + dy * f.s; if (f.one ? t < -0.03 || t > f.l * 2 : Math.abs(t) > f.l * 2) continue; const q = (-dx * f.s + dy * f.c + f.k * t * t) / (f.w * (f.one ? 0.45 + Math.max(0, t) / f.l : 1)); if (q > 3 || q < -3) continue; const e = f.one ? Math.min(1, (t + 0.03) / 0.09) * Math.exp(-(t * t) / (f.l * f.l)) : Math.exp(-(t * t) / (f.l * f.l)); s += f.h * e * Math.exp(-q * q); } return s; };
};
/** a box with round edges whose top (and sides) are pushed about by `bump(u, v)` metres: a mattress in its sheet, a pillow */
export function softBox(b, mat, w, h, d, { r = 0.05, nx = 40, nz = 52, bump = () => 0, pinch = 0, hang = null } = {}) {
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
    // a sheet hanging over the free sides: out from the edge as it falls, in broad folds, to the floor
    if (hang && s < 1) { const t = 1 - s, east = sx <= sz, side = east ? Math.sign(x) : Math.sign(z), along = east ? z : x; if (side === (east ? 1 : -1)) { const o = t * (0.012 + 0.034 * (0.5 + 0.5 * Math.sin(along * 15 + 2.2 * Math.sin(along * 4.7 + hang) + hang))) ; if (east) x += o; else z -= o; } }
    pos.push(x, Math.max(0, y), z);
  }
  for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const a = j * (NX + 1) + i, c = a + NX + 1; idx.push(a, c, a + 1, a + 1, c, c + 1); }
  const uv = []; for (let i = 0; i < pos.length; i += 3) uv.push(pos[i] / w + 0.5, pos[i + 2] / d + 0.5); sheet(b, mat, pos, idx, { uv });
}
export function sheet(b, mat, pos, idx, o = {}) {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(o.uv ?? new Float32Array(pos.length / 3 * 2), 2)); g.setIndex(idx); g.computeVertexNormals(); b.geo(mat, g, o);
}
/** a shape turned round an axis: profile [[radius, how far along]…] from its foot at `at`, the axis looking along n */
export function turned(b, mat, profile, at, n = [0, 1, 0], o = {}) {
  const g = new THREE.LatheGeometry(profile.map(([r, s]) => new THREE.Vector2(Math.max(r, 1e-4), s)), o.seg ?? 22), l = Math.hypot(...n);
  g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), new THREE.Vector3(n[0] / l, n[1] / l, n[2] / l))); g.translate(...at); b.geo(mat, g, o);
}
/** an upright prism with flat sides: its outline [[x, z]…] seen from above, clockwise there (north up: x east, z south); lean [dx, dz]: how far its top stands off its foot; top: the outline's share at the top.
 *  lying: the same laid down along z — its outline then [[x, y]…], clockwise seen from the south, from z = y0 to z = y1 */
export function prism(b, mat, poly, y0, y1, { lean = [0, 0], top = 1, tilt = 0, lying = false, ...o } = {}) {
  if (lying) poly = poly.map(([x, y]) => [x, -y]);
  const pos = [], idx = [], n = poly.length, T = poly.map(([x, z]) => [x * top + lean[0], y1 + z * tilt, z * top + lean[1]]), F = poly.map(([x, z]) => [x, y0, z]), quad = (...q) => { const i = pos.length / 3; for (const v of q) pos.push(...v); idx.push(i, i + 1, i + 2, i, i + 2, i + 3); };
  for (let i = 0; i < n; i++) { const j = (i + 1) % n; quad(F[i], T[i], T[j], F[j]); }
  const c = pos.length / 3; for (const v of T) pos.push(...v); for (let i = 1; i < n - 1; i++) idx.push(c, c + i + 1, c + i);
  if (lying) { const e = pos.length / 3; for (const v of F) pos.push(...v); for (let i = 1; i < n - 1; i++) idx.push(e, e + i, e + i + 1); for (let i = 0; i < pos.length; i += 3) [pos[i + 1], pos[i + 2]] = [-pos[i + 2], pos[i + 1]]; }
  sheet(b, mat, pos, idx, o);
}
/** a wire or a hose through its points */
export function hose(b, mat, pts, r, o = {}) { b.geo(mat, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), false, 'catmullrom', 0.4), (pts.length - 1) * (o.n ?? 8), r, o.seg ?? 6), o); }
/** how his floor lamp stood: `lean` how far its pole leans (metres a metre up), `neck` the points of its bent neck, `cup` the middle of the small shade's narrow end and `look` the way that looks — all from its foot, heights from the floor.
 *  Its own measures (one solve over IMG_6682, 6960, 8697, 8698): a bowl 0.25 m wide, its rim at t.size[1]; the neck's joint 0.685 m under the rim; the neck about 0.24 m long */
export const lampPose = t => ({ lean: t.lean ?? [0, 0], neck: t.neck ?? [[-0.054, 1.17, 0.089], [-0.061, 1.24, 0.117], [-0.071, 1.275, 0.153], [-0.087, 1.337, 0.216]], cup: t.cup ?? [-0.102, 1.349, 0.242], look: t.look ?? [-0.454, -0.523, 0.722] });
const GLASS = { bowl: [[0.047, 0], [0.078, 0.029], [0.103, 0.057], [0.116, 0.086], [0.124, 0.115]], cup: [[0.030, 0], [0.047, 0.022], [0.060, 0.046], [0.0685, 0.070], [0.0725, 0.093]] };
/** a pile of cloth: a low dome with folds */
export function heap(b, mat, w, h, d, seed, { n = 30, folds = 0.35, rim = 0.12, m = 12, crease = 0 } = {}) {
  const f = noise(seed), c = drape(seed + 5, 8, 1), g = crease && noise(seed + 41), q3 = crease && noise(seed + 17), pos = [], idx = [];
  for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
    const a = i / n * Math.PI * 2, t = j / m, e = 1 + rim * Math.sin(a * 3 + seed) + rim * 0.7 * Math.sin(a * 5 + seed * 2), x = Math.cos(a) * t * e, z = Math.sin(a) * t * e;
    const y = Math.sqrt(Math.max(0, 1 - t ** 3)) * (1 + folds * f(x * 0.8, z * 0.8) + 14 * folds * c(x * 0.5 + 0.5, z * 0.5 + 0.5)) - (crease ? crease * (Math.sqrt(0.02 + g(x * 1.1 + z * 0.5, z * 1.0) ** 2) + 0.3 * Math.sqrt(0.03 + q3(x * 2.0, z * 1.7 - x * 0.5) ** 2)) * Math.min(1, 2.4 * (1 - t) + 0.25) : 0);
    pos.push(x * w / 2, Math.max(0.002, h * y * 0.85), z * d / 2);
  }
  for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; idx.push(a, a + 1, q, a + 1, q + 1, q); }
  sheet(b, mat, pos, idx);
}

/* ── pictures drawn by code ── */
const FW = 144, FH = 180, folds = new Map();
/** how light the cloth is at each point of its folds: numbers only, worked out once per pattern and shared by the sheets of every colour */
function foldField(seed) {
  if (folds.has(seed)) return folds.get(seed);
  const H = drape(seed), f = noise(seed + 3), out = new Float32Array(FW * FH), z = new Float32Array(FW * FH);
  for (let j = 0; j < FH; j++) for (let i = 0; i < FW; i++) z[j * FW + i] = H(i / FW, j / FH);
  for (let j = 0; j < FH; j++) for (let i = 0; i < FW; i++) { const a = j * FW + Math.min(FW - 1, i + 1), b = j * FW + Math.max(0, i - 1), c = Math.min(FH - 1, j + 1) * FW + i, d = Math.max(0, j - 1) * FW + i; out[j * FW + i] = Math.max(0.55, Math.min(1.55, 1 + (z[a] - z[b]) * 74 + (z[c] - z[d]) * 56 + 0.04 * f(i / FW, j / FH))); }
  folds.set(seed, out); return out;
}
export const sheetTex = (colour, seed, dots, taut) => canvasTex(dots ? 608 : FW, dots ? 760 : FH, (g, w, h) => {
  const c = new THREE.Color(colour).convertLinearToSRGB(), im = g.createImageData(w, h), F = foldField(seed), soft = taut ? 0.20 : dots ? 0.40 : 0.5;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const k = 1 + (F[Math.floor((h - 1 - j) / h * FH) * FW + Math.floor(i / w * FW)] - 1) * soft, q = (j * w + i) * 4; im.data[q] = c.r * 255 * k; im.data[q + 1] = c.g * 255 * k; im.data[q + 2] = c.b * 255 * k; im.data[q + 3] = 255; }
  g.putImageData(im, 0, 0);
  if (dots) { g.fillStyle = dots; for (let j = 0; j < 38; j++) for (let i = 0; i < 30; i++) { const x = (i + (j % 2) / 2) * w / 30 + 4, y = (j + 0.5) * h / 38; g.beginPath(); g.moveTo(x - 2.4, y); g.lineTo(x, y - 2.4); g.lineTo(x + 2.4, y); g.lineTo(x, y + 2.4); g.fill(); } }   // a printed sheet: small dark lozenges, 5 cm apart
}, { repeat: false });
/** a bed's cloth: its broad folds drawn into its colour, its small creases as slopes (engine/relief.js) */
const cloth = (x, colour, seed, dots, taut) => x.once(`sheet${colour}${dots ?? ''}${taut ? 'taut' : ''}${seed}`, () => new THREE.MeshStandardMaterial({ map: sheetTex(colour, seed, dots, taut), normalMap: x.once('linen', () => linenRelief()), normalScale: new THREE.Vector2(1, 1).multiplyScalar(taut ? 0.22 : 1), roughness: taut ? 0.85 : 0.72 }));
/** a sprayed ceiling, as in both his rooms: grains a centimetre across that throw small shadows (IMG_9884, IMG_9770) */
export const popcornTex = () => canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = '#d9d5cb'; g.fillRect(0, 0, w, h); const R = rng(97);
  for (let i = 0; i < 9000; i++) { const x = R() * w, y = R() * h, r = 1.1 + R() * 2.6; g.fillStyle = 'rgba(112,104,92,0.34)'; g.beginPath(); g.arc(x + r * 0.45, y + r * 0.5, r, 0, 7); g.fill(); g.fillStyle = `rgba(247,244,236,${0.55 + R() * 0.4})`; g.beginPath(); g.arc(x, y, r * 0.88, 0, 7); g.fill(); }
});
/** the low table's top: ONE veneered panel, its figure in long flames down the middle, inside a darker mitred border (IMG_3462) */
const redwood = painted => canvasTex(768, 512, (g, w, h) => {
  const im = g.createImageData(w, h), n1 = noise(12), n2 = noise(31), e = 54, G = rng(12);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const u = i / w, v = j / h, q = (j * w + i) * 4, side = Math.min(i, w - 1 - i), top = Math.min(j, h - 1 - j), rim = Math.min(side, top) < e;
    let k;
    if (rim) { const a = top < side; k = 0.72 + 0.05 * n1((a ? u : v) * 0.7, (a ? v : u) * 9) + (Math.abs(side - top) < 1.2 ? -0.12 : 0); }        // the border: straight grain round, mitred
    else { const c = (v - 0.5 - 0.13 * Math.sin(u * 5.2 + 0.8)) * 7, f = c * c * 0.55 + u * 7.5 + 0.9 * n1(u * 0.9, v * 0.9) + 0.35 * n2(u * 0.7, v * 3); k = 0.97 + 0.024 * Math.sin(f * 9) * (0.6 + 0.4 * Math.sin(f * 1.3)) + 0.026 * Math.sin(f * 23 + n1(u, v)) + 0.022 * Math.sin(f * 47 + 3 * n2(u, v * 2)) + 0.05 * n2(u * 0.5, v * 5) + 0.07 * n1(u * 0.6, v * 0.8) + 0.03 * n2(u * 1.1, v * 13); }
    if (Math.abs(Math.min(side, top) - e) < 0.8) k *= 0.86;
    im.data[q] = 128 * k; im.data[q + 1] = 70 * k * (rim ? 0.95 : 1); im.data[q + 2] = 45 * k; im.data[q + 3] = 255;
  }
  g.putImageData(im, 0, 0);
  if (painted) { const blot = (x, y, r, c) => { g.fillStyle = c; for (let i = 0; i < 7; i++) { g.beginPath(); g.ellipse(x + (G() - 0.5) * r * 1.6, y + (G() - 0.5) * r * 1.6, r * (0.3 + G() * 0.5), r * (0.2 + G() * 0.4), G() * 3, 0, 7); g.fill(); } };
    for (const [x, y, r, c] of [[300, 400, 17, '#2f7d5a'], [360, 440, 13, '#2f7d5a'], [430, 418, 19, '#33805c'], [250, 442, 9, '#b0446c'], [335, 372, 8, '#c25a80'], [470, 452, 10, '#b0446c'], [520, 380, 7, '#c25a80'], [182, 380, 8, '#2f7d5a']]) blot(x, y, r, c);
    g.fillStyle = 'rgba(214,196,190,0.12)'; for (let i = 0; i < 26; i++) { g.beginPath(); g.ellipse(G() * w, G() * h, 4 + G() * 18, 1 + G() * 3, G() * 3, 0, 7); g.fill(); } }
});
/** a quilted cloth: rows of down between seams, creased */
const quilt = colour => canvasTex(256, 512, (g, w, h) => {
  const c = new THREE.Color(colour), f = noise(29), im = g.createImageData(w, h), q = [c.r, c.g, c.b].map(v => Math.pow(v, 1 / 2.2) * 255);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const r = (j / h * 15 + 0.12 * f(i / w * 1.2, j / h * 2)) % 1, e = 0.72 + 0.42 * Math.sin(Math.PI * Math.abs(r)) ** 0.5 + 0.10 * f(i / w * 5, j / h * 9), k = (j * w + i) * 4; for (let l = 0; l < 3; l++) im.data[k + l] = Math.min(255, q[l] * e); im.data[k + 3] = 255; } g.putImageData(im, 0, 0);
});
/** the low table's frieze: gold branches and birds on black (a drawing of the kind of thing, not of the piece itself) */
const frieze = () => canvasTex(1024, 64, (g, w, h) => {
  g.fillStyle = '#140d0a'; g.fillRect(0, 0, w, h); g.fillStyle = '#a85f26'; g.fillRect(0, 0, w, 4); g.fillRect(0, h - 5, w, 5); const G = rng(88), gold = ['#c08436', '#a86f2c', '#d79c4c'];
  g.lineCap = 'round'; for (const p of [0, 2.1]) { g.strokeStyle = '#7d5229'; g.lineWidth = 1.6; g.beginPath(); for (let x = 0; x <= w; x += 6) g.lineTo(x, h * 0.5 + 9 * Math.sin(x * 0.036 + p) + 4 * Math.sin(x * 0.011 + p * 2)); g.stroke(); }
  for (let i = 0; i < 74; i++) { const x = 8 + i * 13.8 + G() * 6, y = h * 0.5 + 9 * Math.sin(x * 0.036) + (G() - 0.5) * 24, a = G() * 6.3; g.fillStyle = gold[i % 3]; if (i % 9 === 4) for (let j = 0; j < 6; j++) { g.beginPath(); g.ellipse(x + Math.cos(j * 1.05) * 5, y + Math.sin(j * 1.05) * 5, 3.6, 2.1, j * 1.05, 0, 7); g.fill(); } else { g.beginPath(); g.ellipse(x, y, 6 + G() * 3, 1.8 + G(), a, 0, 7); g.fill(); } }
});
const wrap = () => canvasTex(256, 128, (g, w, h) => { g.fillStyle = '#efece2'; g.fillRect(0, 0, w, h); const G = rng(5); for (let i = 0; i < 60; i++) { const x = G() * w, y = G() * h; g.fillStyle = i % 3 ? '#b3202a' : '#2e6b3d'; for (let j = 0; j < 5; j++) { g.beginPath(); g.ellipse(x + Math.cos(j * 1.26) * 6, y + Math.sin(j * 1.26) * 6, 6, 2.6, j * 1.26, 0, 7); g.fill(); } } });
const page = seed => plateTex(128, 176, (g, w, h) => { const G = rng(seed); g.fillStyle = '#f2f1ed'; g.fillRect(0, 0, w, h); g.fillStyle = 'rgba(90,94,104,0.42)'; for (let y = 16; y < h - 12; y += 9) if (G() > 0.16) g.fillRect(12, y, (w - 24) * (0.4 + G() * 0.6), 2.2); });
const keysOf = () => plateTex(256, 96, (g, w, h) => { g.fillStyle = '#0c0c0e'; g.fillRect(0, 0, w, h); for (let r = 0; r < 6; r++) for (let c = 0; c < 15; c++) { g.fillStyle = '#26262a'; g.fillRect(4 + c * 16.6, 4 + r * 15, 14, 12); } });
/** a mail program or a page, in bars and blocks: no words */
const screenTex = kind => plateTex(320, 200, (g, w, h) => {
  const G = rng(kind === 'mail' ? 3 : 9); if (kind === 'blank') { g.fillStyle = '#f3ebe8'; g.fillRect(0, 0, w, h); g.fillStyle = '#d9d3d2'; g.fillRect(0, 0, w, 12); g.fillStyle = '#c9a7a2'; g.fillRect(136, 88, 48, 7); g.fillStyle = '#cfcaca'; g.fillRect(112, 106, 96, 6); g.fillStyle = '#26282d'; g.fillRect(0, h - 8, w, 8); return; } g.fillStyle = kind === 'mail' ? '#eef0f4' : '#20242b'; g.fillRect(0, 0, w, h);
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

/** a concert seen from the hall, drawn: washes of coloured light that change, beams, dark figures without faces (the clips of 23/3/2020) */
const STAGE = [[150, 40, 190], [40, 60, 200], [230, 60, 170], [240, 120, 40], [40, 160, 190]];
const washAt = t => { const k = t * 0.32, i = Math.floor(k) % 5, f = Math.min(1, (k % 1) * 3), A = STAGE[(i + 4) % 5], B = STAGE[i]; return A.map((a, j) => Math.round(a + (B[j] - a) * f)); };
function concert(g, w, h, t) {
  const c = washAt(t), css = (k, a = 1) => `rgba(${c.map(v => Math.round(v * k)).join(',')},${a})`, q = g.createLinearGradient(0, 0, 0, h); q.addColorStop(0, css(0.35)); q.addColorStop(0.62, css(0.95)); q.addColorStop(0.63, css(0.22)); q.addColorStop(1, '#050409'); g.fillStyle = q; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 7; i++) { const x = w * (0.08 + i * 0.14), a = 0.35 * Math.sin(t * 0.7 + i * 1.3); g.fillStyle = `rgba(255,250,235,${0.10 + 0.06 * Math.sin(t * 1.7 + i * 2)})`; g.beginPath(); g.moveTo(x - 2, 0); g.lineTo(x + 2, 0); g.lineTo(x + a * h + 24, h * 0.66); g.lineTo(x + a * h - 14, h * 0.66); g.fill(); g.fillStyle = '#fff6e0'; g.fillRect(x - 2, 0, 5, 3); }
  for (let i = 0; i < 4; i++) { const x = w * (0.26 + i * 0.16) + 5 * Math.sin(t * 0.9 + i * 2), y = h * 0.66, s = h * 0.30; g.fillStyle = '#08060c'; g.beginPath(); g.arc(x, y - s, s * 0.12, 0, 7); g.fill(); g.fillRect(x - s * 0.13, y - s * 0.88, s * 0.26, s * 0.46); g.fillRect(x - s * 0.12, y - s * 0.46, s * 0.09, s * 0.46); g.fillRect(x + s * 0.03, y - s * 0.46, s * 0.09, s * 0.46); g.save(); g.translate(x + s * 0.1, y - s * 0.8); g.rotate(-1 + 0.25 * Math.sin(t * 1.4 + i)); g.fillRect(0, 0, s * 0.08, s * 0.34); g.restore(); }
  g.fillStyle = '#040306'; for (let i = 0; i < 30; i++) { const x = i / 29 * w; g.beginPath(); g.arc(x, h * 0.95 + 5 * Math.sin(i * 7.7) + 2 * Math.sin(t * 2.2 + i), 9, 0, 7); g.fill(); }
}

/** a floor of laminate boards, `w` wide and `l` long along z of the place, each with a tone of its own (`spread`): eight side by side by two in length to a repeat
    ([8 w, 2 l] metres: uv [8 w, 2 l], u across them). rgb: the boards' colour; joint: how much darker a joint is. No lines: tone only */
export const boardsTex = ({ w: bw, l, rgb, spread = 0.1, joint = 0.3, seed = 77, grain = 0 }) => canvasTex(grain ? 768 : 512, grain ? 1536 : 1024, (g, w, h) => {
  const im = g.createImageData(w, h), G = rng(seed), T = 6.283, n = 8, B = Array.from({ length: n * 2 }, () => ({ t: (G() - 0.5) * 2 * spread, a: G() * T, b: G() * T, c: G(), f: G() < 0.5 ? 0.05 : 0.015 })), off = Array.from({ length: n }, () => G());
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const p = i / w * n, c = Math.floor(p), v = p - c, q0 = (j / h + off[c] / 2) % 1 * 2, e = Math.floor(q0), u = q0 - e, b = B[c * 2 + e], y = v + 0.05 * Math.sin(u * 5 + b.a);
    let k = 1 + b.t + 0.028 * Math.sin(y * 19 + b.a + 1.3 * Math.sin(u * 6 + b.b)) + 0.022 * Math.sin(y * 47 + b.b) + 0.02 * Math.sin(u * 7 + y * 6 + b.a);
    const cy = (v - 0.5) * 3, f = cy * cy * 1.5 + (u - b.c) * 6; k += b.f * Math.sin(f * 7) * Math.exp(-((u - b.c) ** 2) * 10 - cy * cy * 0.9);
    k *= 1 - joint * Math.max(0, 1 - Math.min(v, 1 - v) * bw / 0.0026) - joint * Math.max(0, 1 - Math.min(u, 1 - u) * l / 0.0034);
    const o = (j * w + i) * 4; for (let m = 0; m < 3; m++) im.data[o + m] = rgb[m] * k; im.data[o + 3] = 255;
  }
  g.putImageData(im, 0, 0); if (!grain) return;
  // the brushed grain along each board, and on some the arches it runs into, one in another (IMG_0438, the clip IMG_0439)
  const cw = w / n, lh = h / 2; g.lineCap = 'round';
  for (let c = 0; c < n; c++) for (let e = 0; e < 3; e++) {                       // (the third is the first again, where the picture repeats)
    const x0 = c * cw, y0 = (e - off[c]) * lh, S = rng(seed * 7 + c * 5 + (e % 2)); g.save(); g.beginPath(); g.rect(x0 + 1, y0 + 1, cw - 2, lh - 2); g.clip();
    for (let i = 0; i < 90; i++) { const x = x0 + S() * cw, y = y0 + (S() * 1.3 - 0.3) * lh, q = 60 + S() * S() * 520, dark = S() < 0.68; g.strokeStyle = dark ? `rgba(44,37,32,${(0.05 + S() * 0.15).toFixed(3)})` : `rgba(214,206,196,${(0.04 + S() * 0.12).toFixed(3)})`; g.lineWidth = 0.6 + S() * 1.3; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + (S() - 0.5) * 6, y + q * 0.5, x + (S() - 0.5) * 3, y + q); g.stroke(); }
    if (S() < 0.6) { const cx = x0 + (0.3 + 0.4 * S()) * cw, d = S() < 0.5 ? 1 : -1; let y = y0 + (0.2 + 0.6 * S()) * lh, s = 3; for (let k = 0; k < 9 + S() * 7; k++) { y -= d * (7 + 8 * S()); s += 2.6 + 2.4 * S(); const q = 130 + k * 26; for (const [o, col] of [[1.5, `rgba(42,35,30,${(0.12 + S() * 0.16).toFixed(3)})`], [0, `rgba(220,212,201,${(0.10 + S() * 0.18).toFixed(3)})`]]) { g.strokeStyle = col; g.lineWidth = 0.9 + S() * 0.8; g.beginPath(); g.moveTo(cx - s * 1.2 + o, y + d * q); g.bezierCurveTo(cx - s * 1.1 + o, y + d * q * 0.5, cx - s * 0.75 + o, y + d * q * 0.09, cx + o, y); g.bezierCurveTo(cx + s * 0.75 + o, y + d * q * 0.09, cx + s * 1.1 + o, y + d * q * 0.5, cx + s * 1.2 + o, y + d * q); g.stroke(); } } }
    g.restore();
  }
}, { aniso: 16 });

/* ── the kinds ── */
export const KINDS = {
  /** his desk: a black top on a folding base of steel tube (IMG_6682, 8698, 2108). Along the wall (+x) one long U, its foot a tube on the floor; on his side two legs that lean out under him, a sleeve
   *  and a knob on each; a rail across from each upright's hinge to its leg, a long one from upright to upright */
  trestleDesk(b, t) {
    const [w, h, d] = t.size, m = tube(), kn = M.plain('#0d0d0f', 0.6), R = { round: true, seg: 10 }, xe = -w / 2 + 0.685, xw = y => -w / 2 - 0.02 + 0.235 * y, N = -d / 2 + 0.235, S = -d / 2 + 0.915, yt = h - 0.03;
    b.box(M.plain('#19181a', 0.4), -w / 2, h - 0.018, -d / 2, w / 2, h, d / 2, {}); b.box(M.plain('#0e0e10', 0.6), -w / 2 + 0.004, h - 0.022, -d / 2 + 0.004, w / 2 - 0.004, h - 0.018, d / 2 - 0.004, nc);
    for (const z of [N, S]) {
      b.box(m, -w / 2 + 0.09, h - 0.052, z - 0.016, w / 2 - 0.04, h - 0.022, z + 0.016, {});
      b.bar(m, xw(0.012), 0.012, z, xw(0.64), 0.64, z, 0.032, R); b.bar(m, xw(0.62), 0.62, z, xw(yt), yt, z, 0.025, R); b.bar(kn, xw(0.60), 0.60, z, xw(0.675), 0.675, z, 0.040, R); b.bar(kn, xw(0.002), 0.002, z, xw(0.03), 0.03, z, 0.036, R);
      b.bar(m, xw(0.655), 0.655, z, xw(0.655) + 0.045, 0.665, z - 0.012, 0.012, { round: true, cast: false }); b.cyl(kn, xw(0.655) + 0.04, 0.665, z - 0.012, 0.021, 0.026, { rz: -90, seg: 12, cast: false });
      b.bar(m, xe, 0.06, z, xe, yt, z, 0.033, R); b.box(m, xe - 0.032, yt - 0.075, z - 0.004, xe + 0.02, yt + 0.004, z + 0.004, nc); b.cyl(kn, xe - 0.03, 0.70, z - 0.018, 0.022, 0.028, { rx: -90, seg: 12, cast: false });
      b.bar(m, xe - 0.043, 0.375, z, xe - 0.043, 0.51, z, 0.029, R); for (const y of [0.386, 0.499]) b.box(m, xe - 0.043, y - 0.007, z - 0.008, xe, y + 0.007, z + 0.008, nc);
      b.bar(m, xe - 0.05, 0.435, z, xw(0.435), 0.435, z, 0.027, R);
    }
    b.bar(m, xe, 0.017, N + 0.055, xe, 0.017, S - 0.055, 0.033, R); for (const [z, q] of [[N, 1], [S, -1]]) { b.bar(m, xe, 0.064, z, xe, 0.030, z + q * 0.018, 0.033, R); b.bar(m, xe, 0.032, z + q * 0.014, xe, 0.017, z + q * 0.06, 0.033, R); }
    b.bar(m, xe - 0.014, 0.505, N, xe - 0.014, 0.505, S, 0.025, R);
  },
  lacquerTable(b, t, x) {
    const [w, h, d] = t.size, red = M.plain('#6a2814', 0.42), top = x.once('red' + t.look, () => new THREE.MeshStandardMaterial({ map: redwood(t.look === 'painted'), roughness: 0.32 })), fr = x.once('frieze', () => new THREE.MeshStandardMaterial({ map: frieze(), roughness: 0.45 })), gold = M.plain('#a85f26', 0.45);
    b.box(red, -w / 2, h - 0.022, -d / 2, w / 2, h - 0.001, d / 2, {});
    { const g = new THREE.PlaneGeometry(d, w).rotateX(-Math.PI / 2).rotateY(Math.PI / 2); g.translate(0, h, 0); b.geo(top, g, nc); }
    b.box(M.plain('#160e0b', 0.5), -w / 2 + 0.012, h - 0.062, -d / 2 + 0.012, w / 2 - 0.012, h - 0.022, d / 2 - 0.012, {});
    b.quad(fr, '+x', w / 2 - 0.0115, h - 0.042, 0, d - 0.03, 0.038, nc); b.quad(fr, '+z', 0, h - 0.042, d / 2 - 0.0115, w - 0.03, 0.038, { ...nc, uvr: [0.67, 1] }); b.quad(fr, '-z', 0, h - 0.042, -d / 2 + 0.0115, w - 0.03, 0.038, { ...nc, uvr: [0.67, 1] });
    b.box(gold, -w / 2 + 0.004, h - 0.07, -d / 2 + 0.004, w / 2 - 0.004, h - 0.062, d / 2 - 0.004, nc);
    for (const sx of [-1, 1]) for (const sz of [-1, 1]) { const lx = sx * (w / 2 - 0.055), lz = sz * (d / 2 - 0.055); b.box(red, lx - 0.036, 0.07, lz - 0.036, lx + 0.036, h - 0.07, lz + 0.036, {}); b.box(red, lx - 0.03, 0.045, lz - 0.03, lx + 0.03, 0.07, lz + 0.03, nc); b.box(red, lx - 0.04, 0, lz - 0.04, lx + 0.04, 0.045, lz + 0.04, nc); }
  },
  mattress(b, t, x) {
    const [w, h, d] = t.size, seed = 40, H = drape(seed), f = noise(8), taut = t.fitted ? 0.4 : 1, m = cloth(x, t.colour, seed, t.dots, t.fitted);
    softBox(b, m, w, h, d, { r: 0.06, nx: 72, nz: 92, hang: t.fitted ? null : 1.3, bump: (u, v) => 0.005 * f(u * 0.7, v * 0.7) + taut * Math.max(-0.006, Math.min(0.022, H(u, v))) });
  },
  pillow(b, t) { const [w, h, d] = t.size, f = noise(21), c = drape(33, 5, 1); softBox(b, M.plain(t.colour, 0.95), w, h, d, { r: h * 0.48, nx: 26, nz: 20, pinch: 0.12, bump: (u, v) => 0.012 * f(u, v) + 0.9 * c(u, v) }); },
  /** a fleece blanket left as it fell: two heaps and a tongue over the bed's edge side */
  blanket(b, t) {
    const [w, h, d] = t.size, under = t.under ?? '#aa9b82', m = M.plain(t.colour, 0.98), m2 = M.plain(under, 0.98); heap(b, m, w, h, d * 0.72, 4, { folds: 0.62, n: t.crease ? 88 : 56, m: t.crease ? 34 : 12, crease: t.crease ?? 0, rim: 0.16 }); b.push(0.13, 0, d * 0.27, 24); heap(b, m2, w * 0.8, h * 0.74, d * 0.5, 11, { folds: 0.7, n: t.crease ? 72 : 48, m: t.crease ? 28 : 12, crease: t.crease ?? 0, rim: 0.18 }); b.pop(); b.push(-0.08, 0, -d * 0.3, -18); heap(b, m2, w * 0.7, h * 0.6, d * 0.44, 15, { folds: 0.7, n: t.crease ? 72 : 48, m: t.crease ? 28 : 12, crease: t.crease ?? 0, rim: 0.18 }); b.pop();
  },
  heap(b, t) { const [w, h, d] = t.size; heap(b, M.plain(t.colour, 0.96), w, h, d, t.id.length, { folds: 0.6, rim: 0.2, crease: t.crease ?? 0, n: t.crease ? 80 : 30, m: t.crease ? 30 : 12 }); },
  /** three clear drawers in a white frame, their fronts bowed */
  plasticDrawers(b, t) {
    const [w, h, d] = t.size, f = M.plain('#eeeeec', 0.45), cl = M.glass('#dfe6e8', 0.42), n = 3, s = (h - 0.05) / n;
    for (const x of [-1, 1]) for (const z of [-1, 1]) b.box(f, x * (w / 2 - 0.012) - 0.012, 0, z * (d / 2 - 0.02) - 0.018, x * (w / 2 - 0.012) + 0.012, h - 0.03, z * (d / 2 - 0.02) + 0.018, {});
    b.box(f, -w / 2 - 0.004, h - 0.032, -d / 2 - 0.004, w / 2 + 0.004, h, d / 2 + 0.012, {});
    for (let i = 0; i < n; i++) { const y = 0.02 + i * s; b.box(f, -w / 2 + 0.006, y - 0.012, -d / 2 + 0.01, w / 2 - 0.006, y + 0.006, d / 2 + 0.006, nc); b.box(cl, -w / 2 + 0.012, y + 0.008, -d / 2 + 0.02, w / 2 - 0.012, y + s - 0.02, d / 2 + 0.008, nc); b.box(f, -w / 2 + 0.02, y + s - 0.03, d / 2 + 0.004, w / 2 - 0.02, y + s - 0.014, d / 2 + 0.02, nc);
      b.box(M.plain(['#8d8f8c', '#b9b3a4', '#77807a'][i], 0.9), -w / 2 + 0.035, y + 0.012, -d / 2 + 0.05, w / 2 - 0.05, y + 0.06 + i * 0.03, d / 2 - 0.04, nc); }
  },
  /** a dark wooden chair, its back a curved rail over six slats, leaning a little; the seat's corners cut round. Faces +z */
  slatChair(b) {
    const a = M.wood('#3f2213', 0.45, 5), s = M.wood('#371d10', 0.4, 6), top = M.wood('#5a3820', 0.55, 7), w = 0.41, d = 0.40, y = 0.45;
    const gr = { grain: 'x', uv: [0.55, 0.55], uvw: true }; b.box(top, -w / 2 + 0.02, y - 0.022, -d / 2, w / 2 - 0.02, y, d / 2, gr); b.box(top, -w / 2, y - 0.022, -d / 2 + 0.03, w / 2, y - 0.0004, d / 2 - 0.05, gr); b.box(top, -w / 2 + 0.008, y - 0.022, d / 2 - 0.05, w / 2 - 0.008, y, d / 2 - 0.02, nc);
    b.box(s, -w / 2 + 0.03, y - 0.085, -d / 2 + 0.02, w / 2 - 0.03, y - 0.022, d / 2 - 0.03, {});
    for (const x of [-1, 1]) { b.bar(a, x * (w / 2 - 0.035), y - 0.02, d / 2 - 0.045, x * (w / 2 - 0.028), 0, d / 2 - 0.03, 0.038, {}); b.bar(a, x * (w / 2 - 0.028), y, -d / 2 + 0.02, x * (w / 2 - 0.028), 0, -d / 2 - 0.045, 0.036, {}); b.bar(a, x * (w / 2 - 0.028), y - 0.03, -d / 2 + 0.02, x * (w / 2 - 0.022), 0.99, -d / 2 - 0.10, 0.034, { t2: 0.026 }); }
    const zt = -d / 2 - 0.098, rail = new THREE.BoxGeometry(w - 0.008, 0.09, 0.022, 10, 1, 1); { const p = rail.attributes.position; for (let i = 0; i < p.count; i++) p.setZ(i, p.getZ(i) - 0.016 * (1 - (2 * p.getX(i) / w) ** 2)); rail.computeVertexNormals(); rail.translate(0, 0.965, zt); b.geo(top, rail); }
    b.bar(s, -w / 2 + 0.03, y + 0.07, -d / 2 + 0.002, w / 2 - 0.03, y + 0.07, -d / 2 + 0.002, 0.045, { t2: 0.02 });
    for (let i = 0; i < 6; i++) { const x = -w / 2 + 0.075 + i * (w - 0.15) / 5; b.bar(a, x, y + 0.07, -d / 2, x, 0.94, zt, 0.024, { t2: 0.012, cast: i % 2 === 0 }); }
  },
  /** a jacket put over a chair's back as over shoulders: round the top rail, wider and in broad folds below, shorter before than
      behind, a collar, a sleeve hanging at each side with its cuff (IMG_7355, 8698). `part`: two share a back, each a half of it */
  jacket(b, t, x) {
    // thrown over a chair's back (IMG_6682, 8697, 8698): thin along the rail, closed round its ends, short over the seat and long behind, a sleeve hanging at each end
    const m = x.once('jacket' + t.colour + (t.quilt ? 'q' : t.shell ?? ''), () => new THREE.MeshStandardMaterial({ color: t.quilt ? '#ffffff' : t.colour, map: t.quilt ? quilt(t.colour) : null, normalMap: t.quilt ? null : x.once('creases', () => { const c = linenRelief({ w: 0.8, h: 0.9, deep: 0.008, seed: 40 }); c.repeat.set(1, 0.9); return c; }), normalScale: new THREE.Vector2(1, 1).multiplyScalar(t.shell === 'creased' ? 1 : 0.55), roughness: t.quilt ? 0.5 : t.shell === 'creased' ? 0.55 : t.shell ? 0.72 : 0.85, side: THREE.DoubleSide }));   // (creased: a thin shell that was stuffed in a bag)
    const sd = t.id.length * 1.7, f = noise(t.id.length * 3 + 2), n = 72, L = 26, half = t.part ? 0.62 : 1, off = t.part === 'north' ? 0.085 : t.part === 'south' ? -0.095 : 0, top = 1.040, pos = [], uv = [], idx = [], P = (v, e) => Math.sign(v) * Math.abs(v) ** e;
    const slat = y => -0.298 + Math.max(0, 0.965 - y) * 0.19, wave = (a, v) => v ** 0.8 * (0.020 * Math.sin(a * 7 + sd + v * 1.1) + 0.011 * Math.sin(a * 13 - sd * 2 + v * 2.1) + 0.030 * f(Math.cos(a) * 0.7 + Math.sin(a) * 0.4, v * 1.1));
    for (let j = 0; j <= L; j++) for (let i = 0; i <= n; i++) {
      const a = i / n * Math.PI * 2, c = Math.cos(a), k = Math.sin(a), v = j / L, front = Math.max(0, k), hem = 0.245 + 0.31 * front ** 1.4 + 0.07 * Math.abs(c) ** 3 + 0.022 * Math.sin(a * 3 + sd), d = (0.35 * v + 0.65 * v * v) * (top - hem), y = top - d - 0.022 * c ** 4 + 0.006 * Math.sin(c * 4 + sd), e = Math.sqrt(1 - Math.max(0, 1 - d / 0.042) ** 2), w = wave(a, v);
      const zb = -0.306 - 0.040 * e - 0.100 * (d / 0.8) ** 1.2, zf = -0.306 + (slat(y) + 0.346) * e + 0.02 * v, q = 0.5 + 0.5 * P(k, 0.42), hw = (0.196 + 0.026 * e + 0.030 * v) * half;
      pos.push(off + P(c, 0.50) * hw * (1 + 0.7 * w), y, zb + (zf - zb) * q + P(k, 0.6) * w * (k > 0 ? 0.4 : 1)); uv.push(i / n * 2, d / 0.8);
    }
    for (let j = 0; j < L; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; idx.push(a, a + 1, q, a + 1, q + 1, q); } sheet(b, m, pos, idx, { uv });
    for (const s of t.part ? [t.part === 'north' ? 1 : -1] : [-1, 1]) {
      const g = new THREE.TubeGeometry(new THREE.CatmullRomCurve3([[0.150, 0.985, -0.322], [0.196, 0.90, -0.342], [0.216, 0.72, -0.366], [0.222, 0.50, -0.392], [0.216, 0.30, -0.406]].map(([a, y, z]) => new THREE.Vector3(s * a, y, z))), 22, 0.040, 12), p = g.attributes.position;
      for (let i = 0; i < p.count; i++) { const y = p.getY(i), e = 0.0035 * Math.sin(y * 24 + p.getZ(i) * 30 + sd) + 0.002 * Math.sin(y * 57 + sd * 3); p.setX(i, p.getX(i) + s * e); p.setZ(i, (p.getZ(i) + 0.37) * 0.80 - 0.37 + e); } { const q = g.attributes.uv; for (let i = 0; i < q.count; i++) q.setXY(i, q.getY(i) * 0.31 + 0.3 * s, q.getX(i) * 0.86); } g.computeVertexNormals(); b.geo(m, g); b.cyl(m, s * 0.216, 0.275, -0.398, 0.033, 0.030, { seg: 12 });
    }
    if (t.hood) { b.push(0, 0.93, -0.30, 0); heap(b, M.plain(t.hood, 0.95), 0.40, 0.13, 0.17, 5, { folds: 0.5, rim: 0.12 }); b.pop(); }
  },
  /** the floor lamp: a glass bowl on a thin dark pole that never stood quite straight, a small glass cup on a bent neck lower down (how it stood on a day: lampPose); on their own switches */
  floorLamp(b, t, x) {
    if (t.off) x = { bowl: M.plain('#cdbb94', 0.5), shade: M.plain('#d8c8a2', 0.5), bulb: M.plain('#eceae6', 0.4) };
    const h = t.size[1], d = M.plain('#241c18', 0.4, 0.4), { lean: [lx, lz], neck, cup, look } = lampPose(t), ax = y => [lx * y, y, lz * y], up = [lx, 1, lz], R = { round: true, seg: 10 }, l = Math.hypot(...look), at = s => cup.map((v, i) => v + look[i] / l * s), J = ax(h - 0.685), q = neck[0];
    turned(b, M.plain('#15110f', 0.22, 0.25), [[0.116, 0], [0.118, 0.007], [0.112, 0.021], [0.090, 0.034], [0.050, 0.043], [0, 0.047]], [0, 0, 0], [0, 1, 0], { seg: 30 });
    b.bar(d, ...ax(0.04), ...ax(h - 0.18), 0.0168, { ...R, cast: false }); for (const y of [0.62, 1.11]) b.bar(d, ...ax(y), ...ax(y + 0.012), 0.0182, { round: true, seg: 10, cast: false });
    turned(b, d, [[0.012, 0], [0.016, 0.016], [0.023, 0.036], [0.034, 0.055], [0.0485, 0.071]], ax(h - 0.186), up, { seg: 24, cast: false }); b.bar(d, ...ax(h - 0.15).map((v, i) => v + (i === 0 ? -0.024 : 0)), ...ax(h - 0.154).map((v, i) => v + (i === 0 ? -0.058 : i === 2 ? -0.01 : 0)), 0.005, { round: true, cast: false });
    turned(b, x.bowl, [[0, 0.001], ...GLASS.bowl], ax(h - 0.115), up, { seg: 32, cast: false });
    // (the lamp throws no shadow of its own: the light of either bulb comes off the whole of its glass, wider than the pole)
    // the neck: a stub off the pole, a socket, the bent hose, and the cup's cap with its switch
    b.bar(d, ...J, q[0], J[1], q[2], 0.010, { round: true, cast: false }); b.bar(d, q[0], J[1] - 0.012, q[2], q[0], Math.max(q[1], J[1] + 0.02), q[2], 0.0135, { ...R, cast: false }); hose(b, d, [[q[0], J[1] + 0.012, q[2]], ...neck], 0.0046, { seg: 7, cast: false });
    turned(b, d, [[0, 0], [0.020, 0.001], [0.029, 0.008], [0.032, 0.020], [0.032, 0.058]], at(-0.054), look, { seg: 20, cast: false }); b.bar(d, ...at(-0.053), ...at(-0.074), 0.0055, { round: true, cast: false });
    turned(b, x.shade, GLASS.cup, cup, look, { seg: 28, cast: false }); b.sphere(x.bulb, ...at(0.044), 0.0295, { seg: 14, cast: false });
    if (t.flex) hose(b, M.plain('#17171a', 0.6), t.flex.map(([a, y, c]) => [a - t.at[0], y, c - t.at[1]]), 0.003, { cast: false, n: 7 });
  },
  /** a slim black digital piano, 88 keys, on a folding stand; keys towards the player (−x of the room) */
  piano(b, t, x) {
    if (t.lying) b.push(0, -PIANO_SIZE.y0, 0);
    const p = PIANO_SIZE, L = p.l, W = p.w, pk = M.plain('#161618', 0.45), y0 = p.y0, y1 = y0 + 0.154, xf = -W / 2, xb = W / 2, st = tube();   // xf: the player's side
    b.box(pk, xf + 0.016, y0, -L / 2 + 0.05, xb - 0.012, y0 + 0.052, L / 2 - 0.05, {}); b.box(pk, xf, y0 + 0.048, -L / 2, xb, y0 + 0.058, L / 2, {}); b.box(pk, xf + 0.185, y0 + 0.055, -L / 2 + 0.049, xb, y1, L / 2 - 0.049, {});
    for (const [za, zb] of [[-L / 2, -L / 2 + 0.05], [L / 2 - 0.05, L / 2]]) prism(b, pk, [[xf + 0.002, y1 - 0.034], [xf + 0.012, y1 - 0.027], [xf + 0.185, y1 - 0.004], [xb - 0.01, y1], [xb, y1 - 0.008], [xb, y0 + 0.050], [xf + 0.002, y0 + 0.050]], za, zb, { lying: true });
    b.box(pk, xf, y0 + 0.055, -L / 2, xf + 0.022, y0 + 0.095, L / 2, {}); b.box(M.plain('#1a1214', 0.9), xf + 0.183, p.key - 0.002, -L / 2 + 0.05, xf + 0.188, p.key + 0.006, L / 2 - 0.05, nc);
    // the keys: 52 white, 36 black, each a thing of its own (they go down when they are played): keyboard(), below
    x.keyRows.push({ t, m: b.m.clone() }); b.box(M.plain('#8f8d86', 0.6), xf + 0.03, p.key - 0.03, -0.611, xf + 0.184, p.key - 0.012, 0.611, nc);
    b.box(M.plain('#0d0d0f', 0.7), xf + 0.215, y1, -0.5, xf + 0.235, y1 + 0.0015, 0.5, nc); b.box(M.plain('#c9c9c6', 0.6), xf + 0.2, y1 + 0.0005, -0.02, xf + 0.206, y1 + 0.001, 0.02, nc);
    // the music rest: a frame with two openings, leaning back (folded away while the piano lies on the table: IMG_6958)
    if (!t.lying) { b.push(xf + 0.245, y1 - 0.004, 0, 0); for (const [za, zb, ya, yb] of [[-0.25, 0.25, 0, 0.03], [-0.25, 0.25, 0.135, 0.17], [-0.25, -0.185, 0, 0.17], [-0.062, 0.062, 0, 0.17], [0.185, 0.25, 0, 0.17]]) b.rbox(pk, 0.02 + (ya + yb) / 2 * 0.3, (ya + yb) / 2, (za + zb) / 2, 0.008, yb - ya, zb - za, 0, { rz: -16 }); b.box(pk, -0.03, 0, -0.26, 0.012, 0.012, 0.26, nc); b.pop(); }
    if (t.lying) { b.pop(); return; }
    // the stand: at each side a foot along the floor, a post that leans towards the player, a bracket under the case; two rails from post to post, a strut between them, knobs (IMG_6960, 0438)
    const top = y0 - 0.03, at = y => 0.10 - 0.24 * (y - 0.03) / (top - 0.03), kb = M.plain('#0e0e10', 0.55);
    for (const s of [-1, 1]) {
      const z = s * 0.335; b.box(st, xf - 0.225, 0.004, z - 0.022, xb + 0.05, 0.036, z + 0.022, {}); for (const e of [xf - 0.229, xb + 0.042]) b.box(kb, e, 0, z - 0.024, e + 0.012, 0.039, z + 0.024, nc);
      b.bar(st, at(0.03), 0.03, z, at(0.47), 0.47, z, 0.046, { t2: 0.036 }); b.bar(st, at(0.45), 0.45, z, at(top), top, z, 0.036, { t2: 0.028 }); b.box(st, at(top) - 0.075, y0 - 0.036, z - 0.021, xb - 0.03, y0 - 0.001, z + 0.021, {});
      b.cyl(kb, at(0.49), 0.49, z + s * 0.018, 0.021, 0.026, { rx: s * 90, seg: 12, cast: false }); b.cyl(kb, at(0.42) - 0.022, 0.42, z - s * 0.012, 0.021, 0.026, { rz: 90, seg: 12, cast: false });
    }
    for (const y of [0.53, 0.34]) { b.bar(st, at(y) - 0.022, y, -0.335, at(y) - 0.022, y, 0.335, 0.028, {}); b.bar(st, at(y) - 0.022, y, -0.13, at(y) - 0.022, y, 0.10, 0.033, {}); b.cyl(kb, at(y) - 0.036, y - 0.030, -0.11, 0.020, 0.024, { rz: 90, seg: 12, cast: false }); }
    b.bar(st, at(0.34) - 0.022, 0.34, 0.08, at(0.53) - 0.022, 0.53, 0.08, 0.026, {});
    // the pedal and its lead on the floor
    b.box(st, xf - 0.02, 0, 0.02, xf + 0.06, 0.035, 0.09, nc); b.bar(st, xf + 0.06, 0.012, 0.055, xb + 0.06, 0.012, -0.08, 0.006, { round: true, cast: false }); b.bar(st, xb + 0.06, 0.012, -0.08, xb - 0.03, y0, -0.1, 0.006, { round: true, cast: false });
  },
  /** the piano's own booklet on its stand: a white cover, blue bows of light coming down its right side, a few lines of small print (no name on it) */
  booklet(b, t, x) {
    const m = x.once('booklet', () => new THREE.MeshStandardMaterial({ roughness: 0.42, map: canvasTex(256, 352, (g, w, h) => {
      const f = g.createLinearGradient(0, 0, w, 0); f.addColorStop(0, '#f3f5f7'); f.addColorStop(1, '#e6edf2'); g.fillStyle = f; g.fillRect(0, 0, w, h); g.lineCap = 'round';
      for (let i = 0; i < 26; i++) { const k = i / 25, r = 0.92 + 0.30 * k; g.strokeStyle = `rgba(${Math.round(150 - 96 * k)},${Math.round(200 - 44 * k)},${Math.round(222 - 26 * k)},${(0.10 + 0.34 * k * k).toFixed(3)})`; g.lineWidth = 3 + 9 * k * (0.5 + 0.5 * Math.sin(i * 1.7)); g.beginPath(); g.ellipse(-w * 0.10, h * 0.30, w * r, h * r * 0.80, 0.10, -0.95, 1.45); g.stroke(); }
      g.fillStyle = '#7f98a8'; g.fillRect(34, 96, 74, 5); g.fillRect(34, 110, 58, 14); g.fillStyle = '#5b7688'; for (const [y, q] of [[138, 62], [147, 58], [156, 84]]) g.fillRect(34, y, q, 4); g.fillStyle = 'rgba(120,140,155,0.5)'; for (let i = 0; i < 4; i++) g.fillRect(12, h - 26 + i * 4.5, w * 0.62 - i * 14, 1.6);
    }, { repeat: false }) }));
    b.rbox(M.plain('#eef2f4', 0.5), 0, 0.118, -0.012, 0.17, 0.236, 0.006, 0, { rx: -16 }); b.push(0, 0.118, -0.012, 0); const G = new THREE.PlaneGeometry(0.169, 0.235).translate(0, 0, 0.0034).rotateX(-16 * Math.PI / 180); b.geo(m, G, nc); b.pop();
  },
  monitor(b, t, x) {
    const f = M.plain('#141416', 0.45), y = 0.10 + (t.raise ?? 0), w = 0.565, h = 0.338; b.box(f, -w / 2, y, -0.022, w / 2, y + h, 0.012, {}); b.quad(x.screen(t), '+z', 0, y + h / 2 + 0.006, 0.0125, w - 0.036, h - 0.05, nc);
    b.box(f, -0.036, 0.012, -0.062, 0.036, y + 0.14, -0.034, {}); b.box(f, -0.06, y + 0.06, -0.036, 0.06, y + 0.20, -0.02, nc); prism(b, f, [[-0.095, -0.115], [0.095, -0.115], [0.142, -0.055], [0.142, 0.035], [0.105, 0.072], [-0.105, 0.072], [-0.142, 0.035], [-0.142, -0.055]], 0, 0.013); b.box(M.plain('#dcdcd8', 0.6), -w / 2 + 0.018, y + h - 0.017, 0.0122, -w / 2 + 0.058, y + h - 0.006, 0.0128, nc);
  },
  laptop(b, t, x) {
    const c = M.plain(t.colour, 0.45, 0.4), w = 0.36, d = 0.245; b.box(c, -w / 2, 0.002, -d / 2, w / 2, 0.018, d / 2, {}); b.quad(x.once('keyb', () => new THREE.MeshStandardMaterial({ map: keysOf(), roughness: 0.7 })), '+y', 0, 0.0186, -0.035, 0.29, 0.11, nc); b.box(M.plain('#2b2b2e', 0.4), -0.052, 0.018, 0.045, 0.052, 0.0186, 0.108, nc);
    b.push(0, 0.016, -d / 2 + 0.004, 0); const a = -17; b.rbox(c, 0, 0.115, -0.036, w, 0.236, 0.008, 0, { rx: a }); { const g = new THREE.PlaneGeometry(w - 0.02, 0.21); g.rotateX(a * Math.PI / 180); g.translate(0, 0.1165, -0.0305); b.geo(x.screen(t), g, nc);
      if (t.screen === 'concert') b.quad(x.wash, '+y', 0, 0.0192, -0.02, 0.33, 0.2, nc); } b.pop();
  },
  /** a speaker of a pair: a dark column with a blunt edge towards the front, leaning back a little, on a flat ring of steel */
  speaker(b, t, x) {
    turned(b, M.plain('#b9bcc0', 0.3, 0.8), [[0.040, 0], [0.056, 0], [0.056, 0.006], [0.051, 0.010], [0.041, 0.010]], [0, 0, 0.012], [0, 1, 0], { seg: 26 }); b.cyl(M.plain('#141416', 0.7), 0, 0, 0.004, 0.041, 0.008, { seg: 18, cast: false });
    prism(b, M.plain('#1a1a1d', 0.75), [[-0.030, -0.030], [0.030, -0.030], [0.036, -0.004], [0.013, 0.030], [-0.013, 0.030], [-0.036, -0.004]], 0.006, 0.228, { lean: [0, -0.022], top: 0.97, tilt: 0.16 });
    if (t.led) b.sphere(x.red, -0.026, 0.040, 0.012, 0.0028, { seg: 6, cast: false });
  },
  /** a red pad with a pale ring drawn on it, and on it the mouse: dark blue, its back high over the palm, two keys and a wheel */
  mouseMat(b, t, x) {
    const [w, , d] = t.size || [0.23, 0.003, 0.19], [mx, mz] = t.mouse ?? [0.0, -0.03], n = 14, m = 18, pos = [], idx = []; b.box(M.plain('#c4161f', 0.85), -w / 2, 0, -d / 2, w / 2, 0.003, d / 2, nc);
    const ring = new THREE.PlaneGeometry(0.115, 0.115).rotateX(-Math.PI / 2); ring.translate(0, 0.0034, 0.012); b.geo(x.once('pad ring', () => { const k2 = new THREE.MeshStandardMaterial({ map: canvasTex(128, 128, (g, W, H) => { g.fillStyle = '#c4161f'; g.fillRect(0, 0, W, H); g.strokeStyle = '#e9b3ae'; g.lineWidth = 5; const o = (rx, ry) => { g.beginPath(); g.ellipse(W / 2, H / 2, rx, ry, 0, 0, 7); g.stroke(); }; o(52, 52); g.lineWidth = 3; o(26, 52); for (const y of [0.32, 0.5, 0.68]) { const q = Math.sqrt(1 - (2 * y - 1) ** 2 * 1.5) * 50; g.beginPath(); g.moveTo(W / 2 - q, y * H); g.lineTo(W / 2 + q, y * H); g.stroke(); } }, { repeat: false }), roughness: 0.85 }); k2.userData.noCast = true; return k2; }), ring, nc);
    b.push(mx, 0.003, mz, -6); for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) { const v = j / m * 2 - 1, a = i / n * Math.PI, e = Math.sqrt(Math.max(0, 1 - Math.abs(v) ** 2.6)), wide = 0.031 * e * (1 - 0.10 * Math.cos(v * 2.2)); pos.push(-Math.cos(a) * wide, 0.001 + Math.sin(a) ** 0.7 * 0.036 * e ** 0.8 * (0.86 + 0.20 * v), v * 0.054); } for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; idx.push(a, q, a + 1, a + 1, q, q + 1); }
    sheet(b, M.plain('#26366a', 0.42), pos, idx, nc); b.bar(M.plain('#10131f', 0.5), 0, 0.0292, -0.046, 0, 0.0335, -0.010, 0.0022, { cast: false }); b.cyl(M.plain('#0d0f16', 0.6), 0, 0.027, -0.033, 0.008, 0.005, { rz: 90, seg: 10, cast: false }); b.pop();
  },
  mug(b, t) { const m = M.plain('#ece8dd', 0.3); b.cyl(m, 0, 0, 0, 0.041, 0.096, { seg: 20 }); b.cyl(M.plain('#4a3324', 0.25), 0, 0.09, 0, 0.037, 0.0066, { seg: 18, cast: false }); for (const [y0, y1, z0, z1] of [[0.075, 0.07, 0.04, 0.066], [0.07, 0.03, 0.066, 0.064], [0.03, 0.022, 0.064, 0.04]]) b.bar(m, 0, y0, z0, 0, y1, z1, 0.011, { round: true, cast: false }); const st = M.plain('#c9ccce', 0.25, 0.9); b.bar(st, -0.02, 0.03, 0, 0.045, 0.15, -0.02, 0.005, { round: true, cast: false }); if (t.forks) { b.bar(st, 0.02, 0.03, 0.01, -0.050, 0.118, 0.012, 0.004, { round: true, cast: false }); for (const q of [-1.5, -0.5, 0.5, 1.5]) b.bar(st, -0.050, 0.118, 0.012 + q * 0.004, -0.092, 0.112, 0.012 + q * 0.006, 0.002, { cast: false }); b.bar(M.plain('#1d1b1a', 0.5), 0.0, 0.03, -0.012, 0.014, 0.142, -0.030, 0.009, { round: true, cast: false }); } },
  phoneStand(b) { const m = M.plain('#141416', 0.4, 0.4); b.box(m, -0.035, 0, -0.045, 0.035, 0.006, 0.045, nc); b.rbox(m, 0, 0.055, -0.02, 0.05, 0.11, 0.005, 0, { rx: -20, cast: false }); b.box(m, -0.03, 0.03, 0.0, 0.03, 0.035, 0.022, nc); },
  /** a tablet leaning on the music rest */
  tablet(b, t, x) { b.rbox(k(), 0, 0.09, -0.012, 0.25, 0.18, 0.007, 0, { rx: -16 }); const g = new THREE.PlaneGeometry(0.228, 0.158).rotateX(-16 * Math.PI / 180); g.translate(0, 0.0912, -0.0080); b.geo(x.screen(t), g, nc); },
  /** small flat packets thrown together */
  sachets(b, t) { const [w, , d] = t.size, G = rng(27); for (let i = 0; i < t.n; i++) { b.push((G() - 0.5) * w * 0.8, 0.002 + i * 0.0035, (G() - 0.5) * d * 0.8, G() * 180); b.rbox(M.plain(i % 3 ? t.colour : '#2c6e43', 0.4), 0, 0.004, 0, 0.085, 0.006, 0.065, 0, { rx: (G() - 0.5) * 9, cast: false }); b.box(M.plain('#cdbb6c', 0.5), -0.017, 0.0074, -0.013, 0.017, 0.0082, 0.013, nc); b.pop(); } },
  clearTub(b, t) { const [w, h, d] = t.size, g = M.glass('#dfe6e6', 0.32); b.box(g, -w / 2, 0, -d / 2, w / 2, h - 0.02, d / 2, nc); b.box(M.plain('#eeeeec', 0.4), -w / 2 - 0.003, h - 0.02, -d / 2 - 0.003, w / 2 + 0.003, h - 0.006, d / 2 + 0.003, nc); b.box(M.plain('#b23a36', 0.6), -w * 0.28, h - 0.006, -d * 0.24, w * 0.28, h - 0.005, d * 0.24, nc); b.box(M.plain('#c9bd9d', 0.9), -w / 2 + 0.008, 0.004, -d / 2 + 0.008, w / 2 - 0.008, h * 0.42, d / 2 - 0.008, nc); },
  clearWrap(b, t) { const [w, h, d] = t.size; heap(b, M.glass('#e6eceb', 0.42), w, h, d, 13, { folds: 0.9, rim: 0.3 }); b.push(w * 0.2, 0, -d * 0.1, 40); heap(b, M.glass('#e6eceb', 0.42), w * 0.6, h * 0.8, d * 0.7, 23, { folds: 0.9, rim: 0.3 }); b.pop(); },
  scissors(b) { const m = M.plain('#1c1c20', 0.5), s = M.plain('#c3c7ca', 0.3, 0.8); for (const q of [-1, 1]) { b.bar(s, q * 0.008, 0.006, 0.0, -q * 0.012, 0.006, -0.088, 0.008, { t2: 0.003, cast: false }); const g = new THREE.TorusGeometry(0.019, 0.0048, 6, 16).rotateX(Math.PI / 2); g.translate(q * 0.022, 0.006, 0.045); b.geo(m, g, nc); b.bar(m, q * 0.018, 0.006, 0.028, q * 0.006, 0.006, 0, 0.007, { cast: false }); } },
  /** game cards and their cases, thrown one over the other */
  cards(b, t) { const [w, , d] = t.size, G = rng(66), c = ['#dcd6c4', '#b04a3a', '#cfd6dc', '#c9b06a', '#e6e2d6']; c.forEach((q, i) => { b.push((G() - 0.5) * w * 0.55, 0.0005 + i * 0.0045, (G() - 0.5) * d * 0.5, G() * 70 - 35); b.box(M.plain(q, 0.6), -0.05, 0, -0.08, 0.05, 0.004, 0.08, nc); b.box(M.plain('#8a4436', 0.7), -0.038, 0.004, -0.066, 0.038, 0.0044, -0.02, nc); b.pop(); }); },
  joycon(b, t) { const m = M.plain(t.colour, 0.5); b.rbox(m, 0, 0.007, 0, 0.034, 0.013, 0.1, 0, nc); b.cyl(k(), 0, 0.0135, -0.024, 0.0085, 0.006, { seg: 12, cast: false }); for (const [x, z] of [[-0.008, 0.012], [0.008, 0.012], [0, 0.004], [0, 0.02]]) b.cyl(k(), x, 0.0135, z, 0.0032, 0.0014, { seg: 8, cast: false }); b.box(M.plain('#26262a', 0.5), 0.017, 0.002, -0.046, 0.0195, 0.012, 0.046, nc); },
  tapeRoll(b) { const o = new THREE.TorusGeometry(0.031, 0.012, 8, 22).rotateX(Math.PI / 2); o.scale(1, 1.7, 1); o.translate(0, 0.0204, 0); b.geo(M.plain('#e8e4da', 0.8), o); b.cyl(M.plain('#b5453c', 0.7), 0, 0.012, 0, 0.0205, 0.018, { seg: 18, cast: false, open: true }); },
  roundMirror(b, t) { const [w, h] = t.size, r = w / 2, f = tube(); b.cyl(f, 0, 0, 0, 0.055, 0.012, { seg: 18 }); b.bar(f, 0, 0.01, 0, 0, h - w, 0, 0.012, { round: true }); const o = new THREE.TorusGeometry(r - 0.005, 0.005, 8, 32); o.translate(0, h - r, 0); b.geo(f, o); const g = new THREE.CircleGeometry(r - 0.006, 30); g.translate(0, h - r, 0.001); b.geo(M.plain('#c7cfd2', 0.1, 0.9), g, nc); const g2 = new THREE.CircleGeometry(r - 0.006, 30).rotateY(Math.PI); g2.translate(0, h - r, -0.001); b.geo(f, g2, nc); },
  powerStrip(b, t, x) { const m = M.plain('#edebe5', 0.45); b.box(m, -0.028, 0, -0.12, 0.028, 0.036, 0.12, nc); for (const z of [-0.075, -0.02]) b.cyl(M.plain('#b9b6ae', 0.6), 0, 0.036, z, 0.017, 0.001, { seg: 12, cast: false }); b.box(M.plain('#17171a', 0.5), -0.026, 0.036, 0.02, 0.026, 0.085, 0.066, nc); b.sphere(x.red, 0.0, 0.037, 0.1, 0.004, { seg: 6, cast: false }); b.bar(m, 0, 0.018, -0.12, -0.05, 0.012, -0.17, 0.007, { round: true, cast: false }); },
  handheld(b, t, x) { b.box(M.plain('#17181b', 0.3), -0.087, 0, -0.051, 0.087, 0.013, 0.051, nc); b.box(M.plain('#0a0b0e', 0.14), -0.077, 0.013, -0.043, 0.077, 0.0134, 0.043, nc); if (t.screen) b.quad(x.screen(t), '+y', 0, 0.0137, 0, 0.15, 0.084, nc); for (const s of [0, 1]) { const m = M.plain(t.ends[s], 0.5), a = s ? 0.087 : -0.12; b.box(m, a, 0, -0.051, a + 0.033, 0.013, 0.051, nc); b.cyl(M.plain('#1b1b1e', 0.6), a + 0.016, 0.013, s ? 0.012 : -0.02, 0.008, 0.007, { seg: 10, cast: false }); } },
  charger(b) { b.box(M.plain('#141416', 0.5), -0.026, -0.03, 0.004, 0.026, 0.04, 0.05, nc); b.bar(tube(), 0, -0.03, 0.03, 0.02, -0.135, 0.07, 0.006, { round: true, cast: false }); b.bar(tube(), 0.02, -0.135, 0.07, 0.24, -0.13, 0.2, 0.006, { round: true, cast: false }); },
  slab(b, t) { const [w, h, d] = t.size; b.box(M.plain(t.colour, t.metal ? 0.4 : 0.55, t.metal ?? 0), -w / 2, 0, -d / 2, w / 2, h, d / 2, nc); },
  banana(b) { const m = M.plain('#e3c13a', 0.6); for (let i = 0; i < 6; i++) { const a = -0.9 + i * 0.3, c = a + 0.3, r = 0.1; b.bar(m, Math.sin(a) * r, 0.016, Math.cos(a) * r - 0.08, Math.sin(c) * r, 0.016, Math.cos(c) * r - 0.08, 0.026 - Math.abs(i - 2.5) * 0.003, { round: true, seg: 8, cast: false }); } },
  whiteBottles(b, t) { const m = M.plain('#e9e9e6', 0.45); [[-0.07, 0, 0.022, 0.15], [-0.02, 0.02, 0.019, 0.12], [0.03, -0.015, 0.024, 0.16], [0.078, 0.01, 0.017, 0.1]].forEach(([x, z, r, h]) => { b.cyl(m, x, 0, z, r, h * 0.8, { seg: 12, cast: false }); b.cyl(m, x, h * 0.8, z, r * 0.6, h * 0.2, { seg: 10, cast: false }); }); void t; },
  /** a big soft suitcase on four wheels, its handle up */
  suitcase(b, t) {
    const [w, h, d] = t.size, m = M.plain('#333b47', 0.9), k2 = M.plain('#1b1e24', 0.7), G = b.geo.bind(b), body = new THREE.BoxGeometry(w, h - 0.06, d, 6, 8, 4), p = body.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) / w * 2, y = p.getY(i) / (h - 0.06) * 2, z = p.getZ(i) / d * 2; p.setX(i, p.getX(i) * (1 - 0.05 * Math.abs(y) ** 6)); p.setZ(i, p.getZ(i) * (1 + 0.07 * (1 - x * x) * (1 - y * y)) * (1 - 0.06 * Math.abs(x) ** 6)); p.setY(i, p.getY(i) * (1 - 0.012 * Math.abs(x) ** 6)); } body.computeVertexNormals(); body.translate(0, 0.06 + (h - 0.06) / 2, 0); G(m, body);
    for (const x of [-1, 1]) for (const z of [-1, 1]) b.cyl(k2, x * (w / 2 - 0.05) - 0.012, 0.028, z * (d / 2 - 0.05), 0.028, 0.024, { rz: -90, seg: 12 });
    for (const y of [h * 0.13, h * 0.88]) b.box(k2, -w / 2 + 0.03, y, d / 2 + 0.002, w / 2 - 0.03, y + 0.006, d / 2 + 0.01, nc); b.box(k2, -w / 2 + 0.02, 0.075, -0.012, -w / 2 - 0.003, h - 0.02, 0.012, nc);
    for (const x of [-0.1, 0.1]) b.bar(k2, x, h - 0.015, 0, x * 0.85, h + 0.028, 0, 0.018, { round: true }); b.bar(k2, -0.085, h + 0.028, 0, 0.085, h + 0.028, 0, 0.022, { round: true }); b.box(M.plain('#e4e2da', 0.8), 0.05, h + 0.005, 0.012, 0.11, h + 0.04, 0.016, nc);
  },
  /** the low white shelf of April 2021 and what stood on it: a lunch box, a carton, a dark bag */
  whiteShelf(b, t) {
    const [w, h, d] = t.size, m = M.plain('#e2e0da', 0.6); b.box(m, -w / 2, h - 0.016, -d / 2, w / 2, h, d / 2, {}); b.box(m, -w / 2 + 0.01, h * 0.45, -d / 2, w / 2 - 0.01, h * 0.45 + 0.012, d / 2 - 0.02, nc); for (const s of [-1, 1]) b.box(m, s * (w / 2 - 0.008) - 0.008, 0, -d / 2, s * (w / 2 - 0.008) + 0.008, h, d / 2, {});
    b.box(M.plain('#cdbfcb', 0.5), 0.0, h, -0.09, 0.13, h + 0.19, 0.05, {}); b.box(M.plain('#b7343a', 0.5), 0.035, h + 0.19, -0.05, 0.095, h + 0.205, 0.01, nc); b.push(0.21, h, 0.0, 8); KINDS.cardBox(b, { size: [0.11, 0.14, 0.14], colour: '#d9dcdf', band: '#47525e' }); b.pop(); b.push(-0.18, h, -0.03, 0); heap(b, M.plain('#1b1c21', 0.9), 0.19, 0.17, 0.16, 6); b.pop(); b.rbox(M.plain('#a9cbd8', 0.9), 0.21, h + 0.15, 0.01, 0.13, 0.02, 0.12, 20, { cast: false });
  },
  waterBottle(b) { const g = M.glass('#dbe8ee', 0.4), c = M.plain('#f0f0ee', 0.5); b.cyl(g, 0, 0, 0, 0.032, 0.15, { seg: 14, cast: false }); b.cyl(g, 0, 0.15, 0, 0.032, 0.035, { r2: 0.013, seg: 14, cast: false }); b.cyl(c, 0, 0.185, 0, 0.0145, 0.016, { seg: 10, cast: false }); b.cyl(M.plain('#7fa6cf', 0.6), 0, 0.075, 0, 0.0325, 0.045, { seg: 14, cast: false, open: true }); },
  waterJug(b) { const g = M.glass('#dfe7ea', 0.5); b.cyl(g, 0, 0, 0, 0.074, 0.17, { seg: 16, cast: false }); b.cyl(g, 0, 0.17, 0, 0.074, 0.07, { r2: 0.022, seg: 16, cast: false }); b.cyl(M.plain('#e8e8e4', 0.5), 0, 0.24, 0, 0.02, 0.018, { seg: 12, cast: false }); b.cyl(M.plain('#c7a13a', 0.7), 0, 0.05, 0, 0.0755, 0.075, { seg: 16, cast: false, open: true }); b.bar(g, 0.055, 0.21, 0, 0.085, 0.12, 0, 0.018, { round: true, cast: false }); },
  candleJar(b) { b.cyl(M.plain('#e6dcc6', 0.4), 0, 0, 0, 0.038, 0.07, { seg: 16, cast: false }); b.cyl(M.glass('#e8eef0', 0.3), 0, 0, 0, 0.04, 0.09, { seg: 16, cast: false }); b.cyl(k(), 0, 0.09, 0, 0.04, 0.014, { seg: 16, cast: false }); },
  glassJar(b, t) { const [w, h] = t.size; b.cyl(M.glass('#dfe9ea', 0.36), 0, 0, 0, w / 2, h * 0.86, { seg: 16, cast: false }); b.cyl(M.plain(t.lid, 0.4), 0, h * 0.86, 0, w * 0.44, h * 0.14, { seg: 16, cast: false }); },
  lidJar(b, t) { const [w, h] = t.size; b.cyl(M.plain(t.colour, 0.4), 0, 0, 0, w / 2, h * 0.82, { seg: 16 }); b.cyl(M.plain('#efe9dc', 0.6), 0, h * 0.22, 0, w / 2 + 0.0008, h * 0.34, { seg: 16, cast: false, open: true }); b.cyl(M.plain(t.lid, 0.4), 0, h * 0.82, 0, w * 0.46, h * 0.18, { seg: 16, cast: false }); },
  noodleCup(b, t) { b.cyl(M.plain('#a81f1c', 0.5), 0, 0, 0, 0.038, 0.085, { r2: 0.053, seg: 18 }); b.cyl(M.plain('#1a1413', 0.5), 0, 0.03, 0, 0.0445, 0.022, { r2: 0.0485, seg: 18, cast: false, open: true }); b.cyl(M.plain('#e6e0d2', 0.5), 0, 0.083, 0, 0.0545, 0.004, { seg: 18, cast: false }); b.cyl(M.plain(t.lid ?? '#d9d0c0', 0.45), 0, 0.087, 0, 0.049, 0.0012, { seg: 18, cast: false }); b.rbox(M.plain(t.lid === '#1b1514' ? '#c2352a' : '#1b1514', 0.5), 0, 0.0889, 0, 0.034, 0.001, 0.05, 30, nc); },
  foodTub(b) { b.rbox(M.plain('#8a5a34', 0.6), 0, 0.027, 0, 0.165, 0.05, 0.115, 0, {}); b.box(M.glass('#e8e4da', 0.45), -0.088, 0.002, -0.062, 0.088, 0.058, 0.062, nc); b.box(M.plain('#efe8d6', 0.4), -0.092, 0.056, -0.066, 0.092, 0.066, 0.066, nc); b.box(M.plain('#c98a35', 0.6), -0.05, 0.066, -0.036, 0.05, 0.0665, 0.036, nc); },
  cardBox(b, t) { const [w, h, d] = t.size, m = M.plain(t.colour, 0.85); b.box(m, -w / 2, 0, -d / 2, w / 2, h, d / 2, {}); if (t.band) { const n = M.plain(t.band, 0.8); b.box(n, -w / 2 - 0.0006, h * 0.12, -d / 2 - 0.0006, w / 2 + 0.0006, h * 0.36, d / 2 + 0.0006, nc); b.box(n, -w * 0.28, h * 0.55, -d / 2 - 0.0008, w * 0.28, h * 0.78, d / 2 + 0.0008, nc); } else b.box(M.plain('#c9ab7c', 0.7), -w / 2 + 0.002, h, -0.025, w / 2 - 0.002, h + 0.0008, 0.025, nc); },
  cartons(b, t) { const [w, h, d] = t.size, y = h * 0.55; KINDS.cardBox(b, { size: [w, y, d], colour: t.colour }); b.push(-0.02, y, 0.005, 3); KINDS.cardBox(b, { size: [w * 0.86, h - y, d * 0.9], colour: '#a07b4f' }); b.pop(); },
  /** a foil or paper bag standing up: full below, flat and crimped at its top */
  pouch(b, t) {
    const [w, h, d] = t.size, f = noise(t.id.length), n = 10, m = 8, pos = [], one = [];
    for (let j = 0; j <= m; j++) for (let i = 0; i <= n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, v = j / m, e = Math.sin(Math.min(1, v * 1.15 + 0.16) * Math.PI) ** 0.6 * (1 - v * 0.35) + 0.04, cx = Math.cos(a), sz = Math.sin(a); pos.push(Math.sign(cx) * Math.abs(cx) ** 0.55 * w / 2 * (1 + 0.05 * f(v, i)), v * h, Math.sign(sz) * Math.abs(sz) ** 0.8 * d / 2 * e + 0.006 * f(a, v * 2)); }
    for (let j = 0; j < m; j++) for (let i = 0; i < n * 2; i++) { const a = j * (n * 2 + 1) + i, q = a + n * 2 + 1; one.push(a, q, a + 1, a + 1, q, q + 1); }
    sheet(b, M.plain(t.colour, 0.42), pos, one); b.rbox(M.plain(t.band, 0.5), 0, h * 0.5, d * 0.42, w * 0.6, h * 0.24, 0.012, 0, { cast: false }); if (t.top) b.rbox(M.plain(t.top, 0.35), 0, h * 0.93, 0, w * 0.99, h * 0.15, 0.014, 0, { cast: false }); if (t.low) b.rbox(M.plain(t.low, 0.45), 0, h * 0.17, 0, w * 0.97, h * 0.24, d * 0.95, 0, { cast: false });
  },
  gift(b, t, x) { const [w, h, d] = t.size, g = M.plain('#1f7a3c', 0.5), p = x.once('wrap', () => new THREE.MeshStandardMaterial({ map: wrap(), roughness: 0.5 })); b.box(p, -w / 2, 0, -d / 2, w / 2, h, d / 2, {}); b.box(g, -0.09, -0.0005, -d / 2 - 0.001, -0.07, h + 0.001, d / 2 + 0.001, nc); for (const s of [-1, 1]) b.sphere(g, -0.08 + s * 0.024, h + 0.012, 0, 0.02, { sy: 0.6, sz: 0.55, seg: 8, cast: false }); },
  papers(b, t, x) { const [w, , d] = t.size, G = rng(t.id.charCodeAt(t.id.length - 1)); for (let i = 0; i < t.n; i++) { const m = x.once('page' + (i % 2), () => new THREE.MeshStandardMaterial({ map: page(i % 2 + 3), roughness: 0.9 })); const g = new THREE.PlaneGeometry(w, d).rotateX(-Math.PI / 2).rotateY((G() - 0.5) * 0.9); g.translate((G() - 0.5) * 0.09, 0.002 + i * 0.0022, (G() - 0.5) * 0.1); b.geo(m, g, nc); } },
  books(b, t) { const [w, h, d] = t.size, c = ['#c96a26', '#e6e2d6', '#a32a3a', '#2f3a55'], n = c.length; for (let i = 0; i < n; i++) { const y = i * h / n; b.push((i % 2 - 0.5) * 0.012, y, 0, (i * 5) % 7 - 3); b.box(M.plain(c[i], 0.6), -w / 2, 0, -d / 2, w / 2, h / n - 0.001, d / 2, nc); b.box(M.plain('#ece6d6', 0.9), -w / 2 + 0.004, 0.003, -d / 2 - 0.0005, w / 2 + 0.0005, h / n - 0.004, d / 2 + 0.0005, nc); b.pop(); } },
  paperRoll(b) { b.cyl(M.plain('#f1efe8', 0.95), 0, 0, 0, 0.052, 0.1, { seg: 18 }); b.cyl(M.plain('#a88d66', 0.9), 0, 0.1, 0, 0.02, 0.0006, { seg: 12, cast: false }); },
  /** the black desk lamp: a round foot, a thick bent neck, a flat oval head. Leans towards +z */
  gooseLamp(b) { const m = M.plain('#1a1a1c', 0.5); b.cyl(m, 0, 0, 0, 0.09, 0.02, { r2: 0.082, seg: 22 }); const q = [[0, 0.02, -0.03], [0, 0.17, -0.05], [0, 0.27, -0.03], [0, 0.335, 0.03], [0, 0.355, 0.09]]; for (let i = 0; i < q.length - 1; i++) { b.bar(m, ...q[i], ...q[i + 1], 0.026, { round: true, seg: 10 }); b.sphere(m, ...q[i + 1], 0.013, { seg: 8, cast: false }); } b.sphere(m, 0, 0.35, 0.18, 0.1, { sx: 0.62, sy: 0.24, sz: 1.15, seg: 16 }); },
  /** a sheet spread on the floor by hand: no side of it straight, lifted in broad folds (IMG_9528) */
  floorSheet(b, t, x) {
    // a sheet spread on the floor: `quad`, its four corners in the room (near south, near north, far north, far south), its hems straight
    const Q = t.quad.map(([a, c]) => [a - t.at[0], c - t.at[1]]), H = drape(61, 15, 2), f = noise(14), n = 52, m = 60, pos = [], idx = [], uv = [], hem = (s, k) => 0.006 * Math.sin(s * 5.1 + k) + 0.004 * Math.sin(s * 11.3 + k * 2.1);
    for (let j = 0; j <= m; j++) for (let i = 0; i <= n; i++) {
      const u = i / n, v = j / m, A = [Q[0][0] + (Q[1][0] - Q[0][0]) * v + hem(v, 0.4), Q[0][1] + (Q[1][1] - Q[0][1]) * v], C = [Q[3][0] + (Q[2][0] - Q[3][0]) * v, Q[3][1] + (Q[2][1] - Q[3][1]) * v];
      pos.push(A[0] + (C[0] - A[0]) * u, 0.004 + Math.max(0, 0.005 * f(u, v)) + Math.max(0, H(u, v)) * 0.55, A[1] + (C[1] - A[1]) * u + hem(u, 2 + (v > 0.5 ? 1 : 0)) * Math.abs(2 * v - 1)); uv.push(u, v);
    }
    for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, q = a + n + 1; idx.push(a, q, a + 1, a + 1, q, q + 1); }
    sheet(b, cloth(x, t.colour, 61, null, true), pos, idx, { ...nc, uv });
  },
  /** a plastic carrier bag that stands by itself, its handles up */
  shopBag(b, t) {
    const [w, h, d] = t.size, m = M.plain(t.colour, 0.55), f = noise(t.id.length + 2), n = 26, q = 9, pos = [], idx = [], back = [];
    for (let j = 0; j <= q; j++) for (let i = 0; i <= n; i++) { const a = i / n * Math.PI * 2, v = j / q, e = (0.86 + 0.2 * Math.sin(v * 2.7)) * (1 + 0.1 * f(Math.cos(a) * 0.7, v * 1.5 + Math.sin(a) * 0.6)); pos.push(Math.cos(a) * w / 2 * e, v * h * (0.80 + 0.05 * Math.sin(a * 3 + 1) * v), Math.sin(a) * d / 2 * e * (1 - 0.3 * v)); }
    for (let j = 0; j < q; j++) for (let i = 0; i < n; i++) { const a = j * (n + 1) + i, z = a + n + 1; idx.push(a, z, a + 1, a + 1, z, z + 1); back.push(a, a + 1, z, a + 1, z + 1, z); }
    sheet(b, m, pos, idx); sheet(b, m, pos.slice(), back, nc); for (const s of [-1, 1]) { b.bar(m, -w * 0.22, h * 0.78, s * d * 0.3, -w * 0.1, h, s * d * 0.16, 0.022, { t2: 0.006, cast: false }); b.bar(m, -w * 0.1, h, s * d * 0.16, w * 0.1, h * 0.99, s * d * 0.16, 0.022, { t2: 0.006, cast: false }); b.bar(m, w * 0.1, h * 0.99, s * d * 0.16, w * 0.22, h * 0.78, s * d * 0.3, 0.022, { t2: 0.006, cast: false }); } b.push(0, h * 0.3, 0); heap(b, M.plain('#cfcac0', 0.9), w * 0.7, h * 0.3, d * 0.6, 7); b.pop();
  },
  cables(b) { const m = tube(), G = rng(19); for (let i = 0; i < 8; i++) { let p = [(G() - 0.5) * 0.12, 0.004, -0.33 + G() * 0.2]; for (let j = 0; j < 7; j++) { const q = [p[0] + (G() - 0.5) * 0.09, 0.004 + (i % 3) * 0.003, p[2] + 0.05 + G() * 0.05]; b.bar(m, ...p, ...q, 0.0055, { round: true, seg: 5, cast: false }); p = q; } } },
  /** a cable or two left as they fell: one long line each that wanders and crosses itself, never a ring */
  cableHeap(b, t) { const m = M.plain(t.colour, 0.6), G = rng(t.id.length * 7 + 3), [w, , d] = t.size ?? [0.2, 0.02, 0.16]; for (let i = 0; i < 2; i++) { let a = G() * 6.28, x = (G() - 0.5) * w * 0.6, z = (G() - 0.5) * d * 0.6, turn = (G() - 0.5) * 1.4; const P2 = [], n = 15, st = (w + d) * 0.17; for (let j = 0; j < n; j++) { P2.push(new THREE.Vector3(x, 0.0035 + (j % 3) * 0.0022 + i * 0.003, z)); turn += (G() - 0.5) * 1.5; turn = Math.max(-1.3, Math.min(1.3, turn)); a += turn; const ox = Math.abs(x + Math.cos(a) * st) > w / 2, oz = Math.abs(z + Math.sin(a) * st) > d / 2; if (ox || oz) a = Math.atan2(-z, -x) + (G() - 0.5) * 1.2; x += Math.cos(a) * st; z += Math.sin(a) * st; } b.geo(m, new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P2), 90, 0.0027, 5), nc); } },
  whiteStep(b, t) { const [w, h, d] = t.size, m = M.plain('#e4e2dc', 0.6); b.box(m, -w / 2, h - 0.016, -d / 2, w / 2, h, d / 2, {}); b.box(m, -w / 2, h * 0.42, -d / 2, w / 2, h * 0.42 + 0.014, d / 2, nc); for (const s of [-1, 1]) b.box(m, s * (w / 2 - 0.008) - 0.008, 0, -d / 2, s * (w / 2 - 0.008) + 0.008, h, d / 2, {}); b.push(-0.03, h, 0, 12); KINDS.books(b, { size: [0.14, 0.05, 0.2] }); b.pop(); b.rbox(M.plain('#dfe9ee', 0.9), 0.1, h + 0.012, 0.02, 0.11, 0.024, 0.15, 24, nc); b.box(k(), 0.02, h * 0.42 + 0.014, -0.08, 0.15, h * 0.42 + 0.07, 0.07, nc); },
};

/** the soft dark where a thing stands on a floor or a table, or against a wall. strong: under what touches; soft: round it */
const contactTex = round => canvasTex(64, 64, (g, w, h) => { const im = g.createImageData(w, h); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const e = v => { const d = Math.min(v, 1 - v) / 0.36; return d >= 1 ? 1 : d * d * (3 - 2 * d); }, q = (j * w + i) * 4, r = round ? Math.max(0, 1 - Math.hypot((i + 0.5) / w - 0.5, (j + 0.5) / h - 0.5) * 2) : 0; im.data[q + 3] = 255 * (round ? r * r * (3 - 2 * r) : e((i + 0.5) / w) * e((j + 0.5) / h)); } g.putImageData(im, 0, 0); }, { repeat: false });
const LEGS = { trestleDesk: [0.03, 0.19], lowGreyTable: [0.03, 0.03], lacquerTable: [0.055, 0.055], slatChair: [0.03, 0.03], piano: [0.06, 0.30], whiteShelf: [0.01, 0.12], whiteStep: [0.01, 0.12], suitcase: [0.05, 0.05] };
function contact(q, x, t, box, { UP, x1: X1, z0: Z0, z1: Z1 }) {
  const dark = (a, round) => x.once('contact' + a + !!round, () => { const m = new THREE.MeshBasicMaterial({ map: x.once('contactTex' + !!round, () => contactTex(round)), color: '#120c08', transparent: true, opacity: a, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); m.userData.noCast = true; m.userData.noRecv = true; m.userData.order = 1; return m; });
  const [x0, y0, z0, x1, y1, z1] = box.map((v, i) => (i % 3 === 1 ? v - UP : v)), y = Math.max(0, t.y ?? 0) + 0.0022, w = x1 - x0, d = z1 - z0; if (t.kind === 'jacket' || t.kind === 'closetInside' || t.kind === 'closetDoors' || t.kind === 'charger' || t.kind === 'floorSheet' || t.kind === 'booklet' || t.kind === 'coatsOnDoor' || t.kind === 'notebook' || t.kind === 'dustpan' || t.bare || y1 - y0 < 0.014 || (t.y ?? 0) === 0.452) return;
  const o = { cast: false, recv: false }, pad = Math.min(0.13, 0.03 + (y1 - y0) * 0.35), flat = (a, xa, za, xb, zb) => q.quad(dark(a), '+y', (xa + xb) / 2, y, (za + zb) / 2, xb - xa, zb - za, o), L = LEGS[t.kind], floor = !(t.y > 0), leg = (xa, za) => q.quad(dark(0.42, true), '+y', xa, y + 0.0008, za, 0.15, 0.15, o);
  if (t.kind === 'floorLamp') { q.quad(dark(0.5, true), '+y', t.at[0], y, t.at[1], 0.40, 0.40, o); return; }
  if (t.kind === 'slatChair') { flat(0.24, x0 - 0.04, z0 - 0.04, x1 + 0.04, z1 + 0.04); q.push(t.at[0], 0, t.at[1], t.turn ?? 0); for (const lx of [-0.178, 0.178]) for (const lz of [0.17, -0.245]) leg(lx, lz); q.pop(); }
  else if (L) { flat(0.26, x0 - pad, z0 - pad, x1 + pad, z1 + pad); for (const xa of [x0 + L[0], x1 - L[0]]) for (const za of [z0 + L[1], z1 - L[1]]) leg(xa, za); }
  else flat(floor ? 0.5 : 0.34, x0 - pad, z0 - pad, x1 + pad, z1 + pad);
  if (floor && y1 - y0 > 0.14 && Math.max(w, d) > 0.25) {
    const up = Math.min(y1, 0.85) + 0.10; if (x0 < 0.07) q.quad(dark(0.34), '+x', 0.003, up / 2, (z0 + z1) / 2, d + 0.24, up, o); if (x1 > X1 - 0.09) q.quad(dark(0.34), '-x', X1 - 0.003, up / 2, (z0 + z1) / 2, d + 0.24, up, o);
    if (z1 > Z1 - 0.09) q.quad(dark(0.34), '-z', (x0 + x1) / 2, up / 2, Z1 - 0.003, w + 0.24, up, o); if (z0 < Z0 + 0.06) q.quad(dark(0.34), '+z', (x0 + x1) / 2, up / 2, Z0 + 0.003, w + 0.24, up, o);
  }
}
/** the room's own corners: where two of its faces meet each sees less of the light (a strip of shade a hand and a half wide, always there) */
export function corners(b, x, { H, x1: X1, z0: Z0, z1: Z1 }) {
  const m = x.once('corner', () => { const t = canvasTex(4, 64, (g, w, h) => { const q = g.createLinearGradient(0, h, 0, 0); for (let i = 0; i <= 8; i++) q.addColorStop(i / 8, `rgba(14,10,8,${0.12 * (1 - i / 8) ** 2})`); g.clearRect(0, 0, w, h); g.fillStyle = q; g.fillRect(0, 0, w, h); }, { repeat: false }), k2 = new THREE.MeshBasicMaterial({ map: t, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }); k2.userData.noCast = true; k2.userData.noRecv = true; k2.userData.order = 1; return k2; });
  const s = 0.42, e = 0.0025, V = THREE.Vector3, strip = (a, c, inn) => { const A = new V(...a), C = new V(...c), I = new V(...inn).multiplyScalar(s), p = [A, C, C.clone().add(I), A.clone().add(I)], N = C.clone().sub(A).cross(I), mid = new V(X1 / 2, H / 2, (Z0 + Z1) / 2).sub(A), idx = N.dot(mid) > 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2]; sheet(b, m, p.flatMap(v => [v.x, v.y, v.z]), idx, { uv: [0, 0, 1, 0, 1, 1, 0, 1], cast: false, recv: false }); };
  const x0 = e, x1 = X1 - e, z0 = Z0 + e, z1 = Z1 - e;
  for (const [y, dy] of [[e, 1], [H - 0.0065, -1]]) { strip([x0, y, z0], [x0, y, z1], [1, 0, 0]); strip([x1, y, z0], [x1, y, z1], [-1, 0, 0]); strip([x0, y, z0], [x1, y, z0], [0, 0, 1]); strip([x0, y, z1], [x1, y, z1], [0, 0, -1]); void dy; }
  for (const [cx, sx] of [[x0, 1], [x1, -1]]) for (const [cz, sz] of [[z0, 1], [z1, -1]]) { strip([cx, 0, cz], [cx, H, cz], [sx, 0, 0]); strip([cx, 0, cz], [cx, H, cz], [0, 0, sz]); }
}

/** the piano's keys: 52 white and 36 black in two meshes of instances, laid where the piano stands on the date; press() sends some down. The lowest, an A, lies at the player's left (−z), as on any piano:
    one black key, then two, three, two, three … (IMG_6958). SHARP: how far each black one stands off the crack between its white ones, in white keys */
const SHARP = [0.09, 0, -0.05, 0.05, 0, -0.09, 0];
function keyboard(rows) {
  const xf = -PIANO_SIZE.w / 2, O = new THREE.Object3D(), M4 = new THREE.Matrix4();
  const wg = new THREE.BoxGeometry(0.154, 0.018, 0.0225).translate(0, -0.009, 0), bg = new THREE.BoxGeometry(0.096, 0.022, 0.0104).translate(0, 0, 0);
  const white = new THREE.InstancedMesh(wg, new THREE.MeshStandardMaterial({ color: '#f1f0ea', roughness: 0.32 }), 52), black = new THREE.InstancedMesh(bg, new THREE.MeshStandardMaterial({ color: '#0b0b0d', roughness: 0.35 }), 36); white.name = 'keys'; for (const m of [white, black]) { m.castShadow = false; m.receiveShadow = true; m.frustumCulled = false; }
  let row = null; const down = new Float32Array(52);
  const lay = () => { if (!row) return; for (let i = 0; i < 52; i++) { O.position.set(xf + 0.107, PIANO_SIZE.key, -0.611 + (i + 0.5) * 0.0235); O.rotation.set(0, 0, 0.05 * down[i]); O.position.y -= 0.004 * down[i]; O.updateMatrix(); white.setMatrixAt(i, M4.multiplyMatrices(row.m, O.matrix)); } white.instanceMatrix.needsUpdate = true; };
  return { white, black, down,
    at(date) { row = rows.find(r => there(r.t, date)) || null; white.visible = black.visible = !!row; if (!row) return; let k2 = 0; O.rotation.set(0, 0, 0); for (let i = 0; i < 51; i++) { const n = i % 7; if (n === 1 || n === 4) continue; O.position.set(xf + 0.134, PIANO_SIZE.key + 0.002, -0.611 + (i + 1 + SHARP[n]) * 0.0235); O.updateMatrix(); black.setMatrixAt(k2++, M4.multiplyMatrices(row.m, O.matrix)); } black.instanceMatrix.needsUpdate = true; down.fill(0); lay(); },
    lay, get here() { return !!row; } };
}
const CHORD = [23, 25, 27, 29, 30];                                            // the white keys of the chord a touch plays (engine/sound.js: C4 E4 G4 B4 C5, 0.11 s apart)

/** What the floor lamp's two bulbs do in a closed room, the same on every night: strengths in candela, found together on eleven of his night pictures of four nights
    (tools/room-light.mjs; the telephone opened its eye anew for each, so their brightness says nothing, only what is brighter than what). bowl: the upper bulb, up out of its
    white glass; `through`: how much of that goes down, its glass and the lit ceiling right over it taken together · back: what the lit walls next to it throw back, from a little
    further in, a share of the bowl's · small: the small bulb, out of its cup, and `glass`, the share that comes through the cup · air: the even light the walls make of all that, per candela.
    A night's own `all` is how far the eye stood open that night (NIGHTS: the middle of its pictures) */
const LAMP = { bowl: 2.1, through: 2.4, back: 0.3, small: 2, glass: 0.6, air: 0.2, up: 0, colour: { bowl: '#ffeccf', small: '#ffe5bd' } };

/** cfg: b, ctx, scene, shared, renderer · frame { UP, H, x0, x1, z0, z1 }: the room's inside, its floor at UP · things: its rows · more: [rows, floor, name] of a
    neighbouring room · kinds: the kinds only this place has · nights: which bulbs burn and how the blinds hang on a date, where a photograph says ·
    light, burn, hang: the same by the hour, where none says · blinds: an object with set(turn, open, part, t) and a material · outside(colour): the light on
    what the window shows · dusk: where the window's light at dusk stands · lamp: where the lamp is taken to stand when there is none · inside(cam): is
    the eye in the room · start: the date it opens on · fixed(b, x): what never moves · tick(dt, t, state): what else moves ·
    cell: its walls and its air (engine/cell.js) · alone: the scene is this room and nothing else ·
    ceiling: { at, k, soft, air, colour }: a lamp under the ceiling (the third of a night's `bulbs`): where, how many candela, half its glass's width seen from a metre away, how much of it the walls give back against the floor lamp's */
export function datedRoom(cfg) {
  const { b, ctx, scene, shared, renderer, frame, things: THINGS, nights: NIGHTS, light: LIGHT, burn: BURN, hang: BLIND, blinds, cell } = cfg, UP = frame.UP, ALL = { ...KINDS, ...cfg.kinds };
  const bag = new Map(), once = (n, f) => { let v = bag.get(n); if (!v) bag.set(n, v = f()); return v; };
  const lampM = c => { const m = new THREE.MeshStandardMaterial({ color: c, emissive: '#ffdf9e', emissiveIntensity: 0, roughness: 0.5, side: THREE.DoubleSide }); m.userData.noCast = true; return m; };
  /* the picture that moves (the match of 2021, the concert of 2020): one canvas, drawn only while it is seen */
  const cv = document.createElement('canvas'); cv.width = 384; cv.height = 224; const g2 = cv.getContext('2d'), tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 4;
  const lit = t => { const m = M.screen(t); m.toneMapped = true; return m; }, screens = [];
  const staves = () => plateTex(300, 208, (g, w, h) => { g.fillStyle = '#f3f3ee'; g.fillRect(0, 0, w, h); const G = rng(81); for (const px of [12, 156]) for (let s = 0; s < 6; s++) { const y = 18 + s * 31; g.fillStyle = '#7b7f86'; for (let l = 0; l < 5; l++) g.fillRect(px, y + l * 3.4, 132, 0.8); g.fillStyle = '#23252a'; for (let q = 0; q < 13; q++) { const ny = y + G() * 13.6; g.beginPath(); g.ellipse(px + 14 + q * 9, ny, 2.2, 1.6, -0.3, 0, 7); g.fill(); g.fillRect(px + 15.8 + q * 9, ny - 9, 0.7, 9); } } });   // rows of staves with dots on them: no piece of music
  const still = kind => once('scr' + kind, () => (kind === 'lake' ? plateTex(384, 224, lake) : kind === 'staves' ? staves() : screenTex(kind)));
  /** what a row's screen shows: dark ('off'), dark with the lit room in its glass ('glass'), a page, or the moving picture; `night`: something else after dark */
  const screen = t => once(`screen${t.screen}${t.night || ''}`, () => { const show = t.night || t.screen, m = show === 'off' ? new THREE.MeshBasicMaterial({ color: '#07080a' }) : show === 'glass' ? new THREE.MeshBasicMaterial({ color: '#23201b' }) : lit(show === 'match' || show === 'concert' ? tex : still(show)); m.userData.noCast = true; if (show !== 'off' && show !== 'glass') screens.push({ m, onlyNight: !!t.night, map: m.map }); return m; });
  const wash = new THREE.MeshBasicMaterial({ color: '#000000', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }); wash.userData.noCast = true;
  const x = { once, screen, wash, keyRows: [], bowl: lampM('#c9b081'), shade: lampM('#d9c79c'), bulb: lampM('#eceae6'), red: new THREE.MeshBasicMaterial({ color: '#ff3a22' }) }; x.red.userData.noCast = true;

  if (cfg.fixed) cfg.fixed(b, x);

  /* the things, a group per stretch of dates: a stretch's group is shown or not as a whole, and its solids with it */
  const spans = new Map(); for (const t of THINGS) { const key = `${t.from ?? ''}…${t.to ?? ''}`; if (!spans.has(key)) spans.set(key, []); spans.get(key).push(t); }
  const where = {}, groups = [], pianos = new THREE.Group(); pianos.name = 'piano'; scene.add(pianos);
  const make = (rows, name, up = UP, parent = scene) => { const from = shared.solids.length; const g = part(parent, shared, q => { q.push(0, up, 0, 0, true); for (const t of rows) { q.push(t.at[0], t.y ?? 0, t.at[1], t.turn ?? 0); const box = [9, 9, 9, -9, -9, -9]; q.geo = function (mat, g, o) { Builder.prototype.geo.call(this, mat, g, o); const a = g.attributes.position.array; for (let i = 0; i < a.length; i += 3) for (let k = 0; k < 3; k++) { box[k] = Math.min(box[k], a[i + k]); box[k + 3] = Math.max(box[k + 3], a[i + k]); } return this; }; ALL[t.kind](q, t, x); delete q.geo; where[t.id] = box; if (t.solid) { const [w, h, d] = t.size ?? [0.42, 0.95, 0.44]; if (t.kind === 'piano') { q.solid(-w / 2 - 0.08, 0, -d / 2, 0.32, 0.86, d / 2); } else q.solid(-w / 2, 0, -d / 2, w / 2, h, d / 2); } q.pop(); if (up === UP) contact(q, x, t, box, frame); } q.pop(); }, name); const so = shared.solids.slice(from).map(s => ({ s, y0: s.y0, y1: s.y1 })); groups.push({ g, rows, so }); return g; };
  for (const [key, rows] of spans) { const p = rows.filter(t => t.kind === 'piano'), rest = rows.filter(t => t.kind !== 'piano'); if (rest.length) make(rest, 'room ' + key); if (p.length) make(p, 'piano ' + key, UP, pianos); }
  for (const [rows, y, name] of cfg.more ?? []) make(rows, name, y);
  const keys = keyboard(x.keyRows); scene.add(blinds, keys.white, keys.black);

  /* the lights: the lamp's two bulbs, each with its own shadows; `fill`, the window's light spread by the walls (by the bowl's light: what the walls next to it throw back); `pane` */
  const point = (r, map, soft) => { const l = new THREE.PointLight('#ffffff', 0, r, 2); if (map) { l.shadow.mapSize.set(map, map); l.shadow.radius = soft; l.shadow.bias = -0.0015; l.shadow.normalBias = 0.02; l.shadow.camera.near = 0.06; } scene.add(l); return l; }, bowl = point(7, 256, 0.13), bulb = point(7, 512, 0.035), fill = point(7), pane = point(4);

  pane.position.set(...cfg.dusk);                                           // the window's own light, at dusk

  let date = cfg.start, hour = 'chieu', hang = [...BLIND.chieu, 0], last = -1, played = -1e9, now = 0, sun = null, hemi = null, base = null;
  const moving = () => { const t = THINGS.find(t => (t.screen === 'match' || t.screen === 'concert') && there(t, date)); return t ? t.screen : null; };
  const paint = t => { const m = moving(); if (!m) return; if (m === 'match') match(g2, cv.width, cv.height, t); else { concert(g2, cv.width, cv.height, t); const c = washAt(t); wash.color.setRGB(c[0] / 255, c[1] / 255, c[2] / 255, THREE.SRGBColorSpace).multiplyScalar(hour === 'toi' ? 0.10 : 0.05); } tex.needsUpdate = true; };
  /** everything that hangs on the date and the hour together: bulbs, blinds, screens, who owns the shadow map */
  const settle = () => {
    const n = NIGHTS.find(n => there(n, date) && n[hour]), [up, small, third] = n ? n[hour].bulbs : BURN[hour] ?? BURN.chieu, C = third && !up ? cfg.ceiling : null, L = THINGS.find(t => t.kind === 'floorLamp' && there(t, date)), k2 = hour === 'toi' ? 'toi' : 'chieu', F = LIGHT.fill[hour] ?? LIGHT.fill.chieu;
    hang = n && n[hour].blinds ? n[hour].blinds : [...(BLIND[hour] ?? BLIND.chieu), 0]; blinds.set(...hang);
    const dim = Math.min(1, ((n && n[hour].level) || {}).small ?? 1); x.bowl.emissiveIntensity = up ? 1.35 : 0; x.shade.emissiveIntensity = small ? 3 * dim : 0; x.bulb.emissiveIntensity = small ? 6 * dim : 0; x.shade.emissive.set(small && dim < 1 ? '#ffb26a' : '#ffdf9e'); x.shade.color.set(up && dim < 1 || up && !small ? '#94795a' : '#d9c79c');   // (the cup under the bowl, its own bulb out or weak: most of the bowl's light goes through its glass: 2/5 and 12/5/2019)
   
    const V = (n && n[hour].level) || {}, lv = k3 => V[k3] ?? 1, dusk = n && n[hour].dusk, [lx, lz] = L ? L.at : cfg.lamp, P = lampPose(L ?? {}), hL = L ? L.size[1] : 1.83, a = (L && L.turn || 0) * Math.PI / 180, put = (x, y, z) => [lx + x * Math.cos(a) - z * Math.sin(a), UP + y, lz + x * Math.sin(a) + z * Math.cos(a)], l = Math.hypot(...P.look), along = k => put(...P.cup.map((v, i) => v + P.look[i] / l * k));
    bowl.position.set(...put(P.lean[0] * hL, hL + 0.12, P.lean[1] * hL)); bowl.color.set(V.white ?? LAMP.colour.bowl); bowl.intensity = up * LAMP.bowl * lv('all') * lv('bowl');
    // by day the first lamp is his window: as wide as it is, looking into the room, everything it does not reach left to what the walls give back
    if (C) { bowl.position.set(...C.at); bowl.color.set(V.white ?? C.colour); bowl.intensity = C.k * lv('all') * lv('bowl'); }
    const D = cell && !up && !C && LIGHT.pane && LIGHT.pane[hour]; if (D) { bowl.position.set(cfg.dusk[0], cfg.dusk[1], frame.z1 - 0.10); bowl.color.set(V.white ?? D[0]); bowl.intensity = D[1] * lv('all') * lv('day'); } bowl.shadow.radius = D ? 0.36 : C ? C.soft : 0.13;
    bulb.position.set(...along(0.12)); bulb.color.set(V.bulb ?? LAMP.colour.small); bulb.intensity = small * LAMP.small * lv('all') * lv('small');
    const mx = (frame.x0 + frame.x1) / 2, mz = (frame.z0 + frame.z1) / 2, B = bowl.position, G = bulb.position, Q = [B.x + Math.sign(mx - B.x) * Math.min(0.4, Math.abs(mx - B.x)), UP + frame.H - 0.34, B.z + Math.sign(mz - B.z) * Math.min(0.4, Math.abs(mz - B.z))], back = up ? bowl.intensity * LAMP.back * lv('back') : 0, lit = !!(up || small || C), fa = V.at ?? F[2];
    if (up) { fill.position.set(...Q); fill.color.set(V.white ?? LAMP.colour.bowl); fill.intensity = back; } else { fill.position.set(fa[0], UP + fa[1], fa[2]); fill.color.set(V.tint ?? F[0]); fill.intensity = F[1] * (V.fill ?? (D || C || (small && hour === 'toi') ? 0 : 1)); }
    pane.color.set(dusk ? dusk.window[0] : '#ffffff'); pane.intensity = dusk ? dusk.window[1] * lv('dusk') : 0; blinds.material.emissive.set(dusk ? dusk.slats : '#000000'); blinds.material.color.set(dusk ? dusk.cloth : '#e6e5e1');
    if (!sun) scene.traverse(o => { if (o.isDirectionalLight) sun = o; else if (o.isHemisphereLight) hemi = o; });
    const air = lit || D ? LAMP.air * lv('air') * (bowl.intensity * (D ? D[2] : C ? C.air : 1) + back + bulb.intensity) : 0, pos = v => [v.x, v.y, v.z], away = small ? along(1).map((v, i) => v - along(0)[i]) : null, dark = D || (lit && hour === 'toi') ? 0.15 : 1, k = { sky: V.sky ?? dark, env: V.env ?? V.sky ?? dark };
    if (hemi && base) { if (cfg.alone) { hemi.intensity = base[0] * k.sky; hemi.color.copy(base[3]); if (V.skyTint) hemi.color.set(V.skyTint); hemi.groundColor.copy(base[4]); if (V.floorTint) hemi.groundColor.set(V.floorTint); scene.environmentIntensity = base[1] * k.env; } if (sun) sun.intensity = base[2] * lv('sun'); }
    const [sw, sp] = LIGHT.seen ? LIGHT.seen[hour] ?? LIGHT.seen.chieu : [-1, [0, 0, 0]], see = V.seen ?? 1;
    if (cell) cell.set({ ...(!cfg.alone && k), wall: sw < 0 ? -1 : sw * see, pane: V.pane ?? (dusk ? new THREE.Color(dusk.slats).multiplyScalar(1.6).toArray() : sp.map(v => v * see)), lamps: [(up || D || C) && [...pos(B), bowl.intensity + back], small && [...pos(G), bulb.intensity]], tint: V.airTint ?? (D ? V.white ?? D[0] : C ? V.white ?? C.colour : up ? V.white ?? LAMP.colour.bowl : V.bulb ?? LAMP.colour.small), air, door: V.door ?? 1, up: up ? V.up ?? LAMP.up : 0, main: up || D || C ? pos(B) : small ? pos(G) : null, back: up ? Q : null, cups: [up ? [pos(B), [P.lean[0], 1, P.lean[1]], V.through ?? LAMP.through] : D && [pos(B), [0, 0, -1], -(V.wide ?? D[3])], small && [pos(G), away, V.glass ?? LAMP.glass]] });
    if (sun) { sun.castShadow = !lit; bowl.castShadow = !!(up || D || C); bulb.castShadow = !!small; }
    if (renderer) renderer.shadowMap.needsUpdate = true;
    cfg.outside(dusk ? dusk.out : n && n[hour].out || null, hour);
    for (const s of screens) { const on = !s.onlyNight || hour === 'toi'; s.m.color.set(on ? '#ffffff' : '#0b0c0f').multiplyScalar(on ? (hour === 'toi' ? 0.86 : 0.82) : 1); }
    if (cfg.settled) cfg.settled({ date, hour, night: n && n[hour], level: lv });
    paint(now);
  };
  return {
    /** the room as it was at a moment ('2021-07-12', '2021-05-23T19:44') */
    setDate(d) { date = d; for (const { g, rows, so } of groups) { const v = there(rows[0], d); g.visible = v; for (const q of so) { q.s.y0 = v ? q.y0 : -2; q.s.y1 = v ? q.y1 : -1; } } keys.at(d); pianos.visible = keys.here; settle(); },
    setHour(h) { hour = h; if (!hemi) scene.traverse(o => { if (o.isHemisphereLight) hemi = o; else if (o.isDirectionalLight) sun = o; }); if (hemi) base = [hemi.intensity, scene.environmentIntensity, sun ? sun.intensity : 0, hemi.color.clone(), hemi.groundColor.clone()]; settle(); },   // (the engine has just set the hour's own: a state's `sky` is a share of that; `env` a share for the room's own glow alone; `tint`, `skyTint`, `floorTint` colours of the fill, of the light from above and of what the floor throws back)
    /** the chord a touch plays: its keys go down and come up; true when there is a piano to play */
    play() { if (!keys.here) return false; played = now; return true; },
    animate(dt, t, cam) {
      t = Math.max(0, t); now = t;                                               // (the engine's clock can start a little below nought: its first frame may carry a time from before the building)
      if (!cam || !cfg.inside(cam)) return;
      blinds.set(...hang, t); if (moving() && Math.floor(t * 8) !== last) { last = Math.floor(t * 8); paint(t); }
      if (cfg.tick) cfg.tick(dt, t, { date, hour });
      if (keys.here && t - played < 2.2) { CHORD.forEach((k2, i) => { const q = t - played - i * 0.11; keys.down[k2] = q < 0 ? 0 : q < 0.05 ? q / 0.05 : q < 1.0 ? 1 : Math.max(0, 1 - (q - 1.0) / 0.12); }); keys.lay(); }
    },
    where, date: () => date, parts: { blinds, screen: tex, bowl: x.bowl, shade: x.shade, lamps: { bowl, bulb }, keys, sun: () => sun, nights: NIGHTS, law: LAMP },   // (for the tools and the checks; nights: how strong each light is in each state, set by tools/room-light.mjs on the tones of its photographs)
  };
}
