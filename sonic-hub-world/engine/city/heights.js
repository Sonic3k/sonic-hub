/* The heights of the ground as numbers, without anything that draws: for the page (relief.js) and for the checks, which run without a browser. The file: data/city/make/heights.py; the README there: "How high the ground lies". */
export const PIECE = 33;                                                          // (knots a page's side: its last row is the next page's first)
/** relief.bin, unpacked → { x0, z0, s, w, h: the wide net's corner, step, columns and rows; B: its heights; pg, pw, ph: how wide a page is, how many there are each way; T: which net each page has, three numbers a page (upper side, lower side, how far from the wall; 0: none); F: those nets one
    after the other; q: metres a unit }. Every number is written as how far it is from what the three before it lead one to expect, up and down by turns (0, -1, 1, -2 …), first the lower halves of them all, then the upper ones: a sixth less to fetch */
export function unpackRelief(b) {
  const [two, x0, z0, cm, w, h, pg, pw, ph, n, unit] = new Int32Array(b, 0, 11); if (two !== 3) return null;
  const y = new Uint8Array(b, 44), m = y.length >> 1, q = new Int16Array(m); for (let i = 0; i < m; i++) { const v = y[i] | y[m + i] << 8; q[i] = (v >>> 1) ^ -(v & 1); }
  const whole = (at, w_, h_, o, to) => { for (let r = 0; r < h_; r++) for (let c = 0; c < w_; c++) { const i = to + r * w_ + c, l = c ? o[i - 1] : 0, u = r ? o[i - w_] : 0, d = r && c ? o[i - w_ - 1] : 0; o[i] = q[at + r * w_ + c] + (r && c ? l + u - d : l + u); } };
  const B = new Int16Array(w * h), T = q.slice(w * h, w * h + 3 * pw * ph), F = new Int16Array(n * PIECE * PIECE); whole(0, w, h, B, 0); for (let k = 0; k < n; k++) whole(w * h + 3 * pw * ph + k * PIECE * PIECE, PIECE, PIECE, F, k * PIECE * PIECE);
  return { x0, z0, s: cm / 100, w, h, B, pg, pw, ph, T, F, n, q: unit / 1e5 };
}
/** how much higher than the flat the ground lies at (x, z): on the side of the wall where that is, or on the side one asks for (1 the upper, -1 the lower) */
export function riser(R) {
  if (!R) return () => 0; const { x0, z0, s, w, h, B, pg, pw, ph, T, F, q } = R, of = (net, at, n, a, b) => { const c = Math.min(n - 2, a | 0), r = b | 0, u = a - c, v = b - r, i = at + r * n + c; return ((net[i] * (1 - u) + net[i + 1] * u) * (1 - v) + (net[i + n] * (1 - u) + net[i + n + 1] * u) * v) * q; };
  return (x, z, side = 0) => {
    const X = (x - x0) / pg, Z = (z - z0) / pg; if (!(X >= 0 && Z >= 0 && X < pw && Z < ph)) return 0; const i = X | 0, j = Z | 0, t = 3 * (j * pw + i), u = T[t]; if (!u) return of(B, 0, w, (x - x0) / s, Math.min(h - 1.001, (z - z0) / s));
    const a = (X - i) * (PIECE - 1), b = (Z - j) * (PIECE - 1), net = k => of(F, (k - 1) * PIECE * PIECE, PIECE, a, b); return T[t + 1] && (side || net(T[t + 2])) <= 0 ? net(T[t + 1]) : net(u);
  };
}
