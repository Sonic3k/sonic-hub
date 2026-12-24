// Small relief, drawn when the place is built: heights worked out point by point and turned into slopes (a normal map), so that a wall's
// skin and a sheet's creases look the same from near and from far. All sizes in metres. Used by his two rooms (engine/room.js).
import { canvasTex, rng } from './tex.js';

/** a smooth field of chance over the unit square, nx by ny knots, the same at both ends */
export const field = (seed, nx, ny) => {
  const G = rng(seed), a = Float32Array.from({ length: nx * ny }, () => G() * 2 - 1), e = t => t * t * t * (t * (t * 6 - 15) + 10), at = (n, m) => ((n % m) + m) % m;
  return (u, v) => { const x = u * nx, y = v * ny, i = Math.floor(x), j = Math.floor(y), p = e(x - i), q = e(y - j), i0 = at(i, nx), i1 = at(i + 1, nx), j0 = at(j, ny) * nx, j1 = at(j + 1, ny) * nx; return (a[j0 + i0] * (1 - p) + a[j0 + i1] * p) * (1 - q) + (a[j1 + i0] * (1 - p) + a[j1 + i1] * p) * q; };
};
/** heights H (metres, w by h points, dx by dy metres apart, row 0 at the top) as slopes; the picture repeats */
export const slopes = (w, h, H, dx, dy, o = {}) => canvasTex(w, h, g => {
  const im = g.createImageData(w, h), d = im.data;
  for (let y = 0, o4 = 0; y < h; y++) {
    const up = ((y + h - 1) % h) * w, dn = ((y + 1) % h) * w, y0 = y * w;
    for (let x = 0; x < w; x++, o4 += 4) { const a = (H[y0 + (x + w - 1) % w] - H[y0 + (x + 1) % w]) / (2 * dx), b = (H[dn + x] - H[up + x]) / (2 * dy), l = 127.5 / Math.sqrt(a * a + b * b + 1); d[o4] = 127.5 + a * l; d[o4 + 1] = 127.5 + b * l; d[o4 + 2] = 127.5 + l; d[o4 + 3] = 255; }
  }
  g.putImageData(im, 0, 0);
}, { linear: true, ...o });

/** the skin of a rolled wall: grains of one size, close together, a little taller than wide, their tops flat (IMG_6960, 6961: the evening light along the wall).
    size: metres a repeat · deep: metres from the hollows to the tops · fine, wide: half the grain and half the hollow, in points of 512 */
export const rolledRelief = ({ seed = 31, size = 0.8, deep = 0.0007, fine = 1, wide = 3, tall = 1.4, flat = 0.8 } = {}) => {
  const n = 512, N = n * n, R = rng(seed), a = new Float32Array(N); for (let i = 0; i < N; i++) a[i] = R();
  const blur = (src, rx, ry) => { const p = src.slice(), q = new Float32Array(N); for (let k = 0; k < 2; k++) {
    for (let y = 0; y < n; y++) { let t = 0; for (let x = -rx; x <= rx; x++) t += p[y * n + ((x + n) % n)]; for (let x = 0; x < n; x++) { q[y * n + x] = t / (2 * rx + 1); t += p[y * n + ((x + rx + 1) % n)] - p[y * n + ((x - rx + n) % n)]; } }
    for (let x = 0; x < n; x++) { let t = 0; for (let y = -ry; y <= ry; y++) t += q[((y + n) % n) * n + x]; for (let y = 0; y < n; y++) { p[y * n + x] = t / (2 * ry + 1); t += q[((y + ry + 1) % n) * n + x] - q[((y - ry + n) % n) * n + x]; } } } return p; };
  const s = blur(a, fine, Math.round(fine * tall)), l = blur(a, wide, Math.round(wide * tall)); let v = 0; for (let i = 0; i < N; i++) { s[i] -= l[i]; v += s[i] * s[i]; } v = Math.sqrt(v / N);
  for (let i = 0; i < N; i++) s[i] = deep * Math.min(flat, Math.max(0, 0.5 + 0.28 * s[i] / v));
  return slopes(n, n, s, size / n, size / n);
};

/** the creases of a slept-in sheet: soft waves; folds that run together where it was pulled, each its own bent way; single ones between (IMG_6681, 7353).
    w, h: the sheet, metres · deep: how high the folds stand */
export const linenRelief = ({ w = 1.37, h = 1.89, deep = 0.009, seed = 0 } = {}) => {
  const nx = 448, ny = 608, px = w / nx, H = new Float32Array(nx * ny), M = new Float32Array(nx * ny), G = rng(700 + seed), wx = field(3 + seed, 4, 5), wy = field(5 + seed, 4, 5), a1 = field(11 + seed, 6, 8), a2 = field(12 + seed, 12, 16), b1 = field(21 + seed, 3, 4), low = field(31 + seed, 5, 7);
  const ridge = (f, k) => { const r = 1 - Math.abs(f) / k; return r > 0 ? r * r * (3 - 2 * r) : 0; };
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const u = i / nx, v = j / ny, a = u + 0.06 * wx(u, v), c = v + 0.06 * wy(u, v), m = Math.min(1, Math.max(0, 0.3 + 1.4 * b1(u, v))); H[j * nx + i] = 0.9 * low(u, v) + 1.1 * m * ridge(a1(a, c), 0.24) + 0.45 * (1 - m) * ridge(a2(a, c), 0.30); }
  // one fold: from (x, y) the way `way`, `len` long, bent by `bend`, `wide` half across, standing `up` (all in metres but `up`, a share)
  const fold = (x, y, way, len, bend, wide, up) => {
    const n = Math.ceil(len / px * 1.3), q = Math.ceil(wide / px * 2.4 * 1.4);
    for (let k = 0; k <= n; k++) {
      const t = k / n, an = way + bend * t, cx = x + Math.cos(way + bend * t * 0.5) * len * t, cy = y + Math.sin(way + bend * t * 0.5) * len * t, e = up * Math.min(1, t * 7) * (1 - t * t), s = wide * (0.55 + 0.9 * t);
      for (let r = -q; r <= q; r++) { const d = r * px / 1.4, X = Math.round((cx - Math.sin(an) * d) / px), Y = Math.round((cy + Math.cos(an) * d) / px), o = (((Y % ny) + ny) % ny) * nx + (((X % nx) + nx) % nx), z = e * Math.exp(-(d * d) / (s * s)); if (z > M[o]) M[o] = z; }
    }
  };
  for (let f = 0; f < 6; f++) { const x = (0.1 + 0.8 * G()) * w, y = (0.08 + 0.84 * G()) * h, from = G() * 6.28, span = 1.9 + G() * 1.6, n = 9 + Math.floor(G() * 6); for (let i = 0; i < n; i++) { const way = from + span * (i + 0.6 * G()) / n; fold(x + 0.02 * Math.cos(way), y + 0.02 * Math.sin(way), way, 0.18 + 0.36 * G(), (G() - 0.5) * 0.9, 0.0065 + 0.006 * G(), 0.7 + 0.9 * G()); } }
  for (let i = 0; i < 34; i++) fold(G() * w, G() * h, G() * 6.28, 0.10 + 0.24 * G(), (G() - 0.5) * 1.5, 0.006 + 0.007 * G(), 0.35 + 0.6 * G());
  for (let i = 0; i < H.length; i++) H[i] = deep * (H[i] + M[i]);
  return slopes(nx, ny, H, px, h / ny);
};

/** a down jacket's cloth: puffs between stitches that wander about like worms, `one` metres from seam to seam (IMG_7354). hands back its slopes and how much light comes back from each point, 0 to 1 */
export const wormRelief = ({ w = 0.5, h = 0.75, one = 0.034, deep = 0.005, seed = 0 } = {}) => {
  const nx = 192, ny = 288, H = new Float32Array(nx * ny), a = field(61 + seed, 7, 9), b = field(62 + seed, 13, 17), c = field(63 + seed, 3, 4);
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const u = i / nx, v = j / ny; H[j * nx + i] = deep * Math.abs(Math.sin(Math.PI * (Math.round(h / one * 0.5) * v + 2.1 * a(u, v) + 1.5 * b(u, v) + 0.6 * c(u, v)))) ** 0.55; }
  return { slopes: slopes(nx, ny, H, w / nx, h / ny), tone: (i, j, W, Hh) => H[Math.floor(j / Hh * ny) * nx + Math.floor(i / W * nx)] / deep };
};

/** what is drawn on a picture's canvas, as if its dark lines were cut in: `deep` metres from black to white, the picture w by h metres, taken at a share `k` of its points */
export const cutRelief = (image, { w, h, deep = 0.0004, k = 0.5 }) => {
  const nx = Math.round(image.width * k), ny = Math.round(image.height * k), H = new Float32Array(nx * ny), c = canvasTex(nx, ny, g => { g.drawImage(image, 0, 0, nx, ny); const d = g.getImageData(0, 0, nx, ny).data; for (let i = 0; i < H.length; i++) H[i] = deep * d[i * 4] / 255; }); c.dispose();
  return slopes(nx, ny, H, w / nx, h / ny, { aniso: 8 });
};
