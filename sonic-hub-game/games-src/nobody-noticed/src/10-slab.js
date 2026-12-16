/* The slab: paint lying on it, the tube that squeezes more on, and the knife that pushes it about.

   The slab is a grid of small cells, and a cell holds so much of each tube (its height is the sum). Nothing is ever
   made or lost but by the tube and the rag: the knife takes paint from the cells under it and puts it down further
   on, and a swap of the same amount each way is what blends. So the colour of a heap worked through is the colour of
   what was squeezed out, however it was stirred.

   The knife moves cell by cell along the finger's path and carries its own small patch of paint with it. Its edge is
   not quite even (`teeth`), so it leaves the ridges and grooves a knife leaves. */
class Slab {
  constructor(w, h, rack) {
    this.w = w; this.h = h; this.rack = rack; this.n = rack.n; const N = w * h;
    this.A = new Float32Array(N * this.n); this.H = new Float32Array(N);   // amounts (tube after tube) and their sum
    this.rgb = new Uint8Array(N * 4);                                       // the colour of each cell, for the screen
    this.volume = 0; this.knife = null; this.coil = null; this.clean();
    const R = this.R = 26; this.foot = [];                                  // the cells under the knife, from its middle
    for (let y = -R; y <= R; y++) for (let x = -R; x <= R; x++) { const d = Math.hypot(x, y) / (R + 0.3); if (d < 1) this.foot.push({ x, y, d, press: Math.min(1, (1 - d * d) * 1.5), j: (y + R) * (2 * R + 1) + x + R }); }
    const at = new Map(this.foot.map(p => [p.j, p])); for (const p of this.foot) { p.r = p.x < R && at.has(p.j + 1) ? p.j + 1 : -1; p.b = at.has(p.j + 2 * R + 1) ? p.j + 2 * R + 1 : -1; }
    const M = (2 * R + 1) ** 2; this.T = new Float32Array(M * this.n); this.TH = new Float32Array(M);
    this.teeth = new Float32Array(128); let a = 0.5; for (let i = 0; i < 128; i++) { a = a * 0.45 + Math.abs(Math.sin(i * 127.1 + 3.7) * 43758.5453 % 1) * 0.55; this.teeth[i] = a; }
    this._c = [0, 0, 0]; this._m = new Float32Array(this.n);
  }
  clean() { this.x0 = 1e9; this.y0 = 1e9; this.x1 = -1; this.y1 = -1; }     // nothing changed since the screen was last drawn
  touch(x0, y0, x1, y1) { if (x0 < this.x0) this.x0 = Math.max(0, x0); if (y0 < this.y0) this.y0 = Math.max(0, y0); if (x1 > this.x1) this.x1 = Math.min(this.w - 1, x1); if (y1 > this.y1) this.y1 = Math.min(this.h - 1, y1); }
  get dirty() { return this.x1 >= this.x0 && this.y1 >= this.y0; }

  /* ── the tube ── */
  /** Opens a tube over a place. feed() lets paint out while it is held: a bead that goes round in a widening coil, then round again on top. */
  open(tube, x, y) { this.coil = { tube, x, y, a: 0.6 + Math.random() * 1.2, r: 0, out: 0, turn: 0 }; }
  feed(volume) {
    const c = this.coil; if (!c) return 0; let left = volume, guard = 0;
    while (left > 0 && guard++ < 600) {
      const top = 1.05 + c.turn * 0.6, put = this.bead(c.x + Math.cos(c.a) * c.r, c.y + Math.sin(c.a) * c.r * 0.92, c.tube, c.r < 1 ? 8 : 7, top);
      left -= Math.max(put, 0.25); c.out += put;
      const go = 1.3 / Math.max(2.4, c.r); c.a += go; c.r += c.r < 4 ? 0.14 : 0.92 * go;
      if (c.r > 17 - c.turn * 4.5) { c.r = 0; c.turn = Math.min(2, c.turn + 1); }
    }
    this.level(this.A, this.H, this.w, this.h, this.w * this.h, Math.max(1, Math.round(c.x) - 26), Math.max(1, Math.round(c.y) - 26), Math.min(this.w - 3, Math.round(c.x) + 26), Math.min(this.h - 3, Math.round(c.y) + 26), 0.2, 0.2);
    this.touch(Math.round(c.x) - 28, Math.round(c.y) - 28, Math.round(c.x) + 28, Math.round(c.y) + 28);
    return volume - left;
  }
  /** Takes the tube away: the last of the paint is drawn up into a small peak. */
  shut() {
    const c = this.coil; this.coil = null; if (!c) return 0;
    const x = c.x + Math.cos(c.a) * c.r, y = c.y + Math.sin(c.a) * c.r * 0.92, base = this.lie(x, y, 2);
    for (let i = 0; i < 4; i++) c.out += this.bead(x + i * 0.5, y - i * 0.7, c.tube, 4.4 - i * 0.75, base * 0.5 + 0.5 + i * 0.24);
    return c.out;
  }
  /** A round bead of paint laid against what is there: cells are raised to its shape, so it lies on top and never fills more than it should. */
  bead(x, y, tube, r, top) {
    const { w, h, H, A } = this, N = w * h; let put = 0;
    const X0 = Math.max(1, Math.floor(x - r)), X1 = Math.min(w - 2, Math.ceil(x + r)), Y0 = Math.max(1, Math.floor(y - r)), Y1 = Math.min(h - 2, Math.ceil(y + r));
    for (let j = Y0; j <= Y1; j++) for (let i = X0; i <= X1; i++) {
      const d = Math.hypot(i - x, j - y) / r; if (d >= 1) continue;
      const c = j * w + i, more = top * Math.pow(1 - d * d, 0.72) - H[c]; if (more <= 0) continue;
      const v = more * 0.6; H[c] += v; A[tube * N + c] += v; put += v;
    }
    this.volume += put; this.touch(X0 - 1, Y0 - 1, X1 + 1, Y1 + 1); return put;
  }
  lie(x, y, r) { const { w, h, H } = this; let s = 0, n = 0; for (let j = Math.max(0, Math.round(y - r)); j <= Math.min(h - 1, y + r); j++) for (let i = Math.max(0, Math.round(x - r)); i <= Math.min(w - 1, x + r); i++) { s += H[j * w + i]; n++; } return n ? s / n : 0; }

  /* ── the knife ── */
  down(x, y) { this.knife = { x: Math.round(x), y: Math.round(y), fx: x, fy: y, ux: 0.7, uy: 0.7, far: 0 }; this.settle(this.knife.x, this.knife.y); }
  /** Draws the knife on to a place, one cell at a time. */
  move(x, y) {
    const k = this.knife; if (!k) return;
    const dx = x - k.fx, dy = y - k.fy, len = Math.hypot(dx, dy); if (len < 0.35) return;
    const steps = Math.max(1, Math.ceil(Math.max(Math.abs(dx), Math.abs(dy)))), X0 = k.x, Y0 = k.y, ux = dx / len, uy = dy / len;
    for (let i = 1; i <= steps; i++) {
      const ease = Math.min(0.2, 1 / (1 + k.far)) + 0.06; k.ux += (ux - k.ux) * ease; k.uy += (uy - k.uy) * ease;
      const X = Math.round(k.fx + dx * i / steps), Y = Math.round(k.fy + dy * i / steps); if (X === k.x && Y === k.y) continue;
      k.x = X; k.y = Y; k.far++; this.press(k);
    }
    k.fx = x; k.fy = y; const R = this.R + 7;   // as far as settle() reaches
    this.touch(Math.min(X0, k.x) - R, Math.min(Y0, k.y) - R, Math.max(X0, k.x) + R, Math.max(Y0, k.y) + R);
    this.settle(k.x, k.y);
  }
  press(k) {
    const { w, h, H, A, T, TH, n, R, teeth } = this, N = w * h, M = (2 * R + 1) ** 2, len = Math.hypot(k.ux, k.uy) || 1, ux = k.ux / len, uy = k.uy / len;
    let sum = 0; for (const p of this.foot) sum += TH[p.j];
    const load = Math.min(1, 0.3 + sum / this.foot.length / 0.45), hold = 1.1;                              // a knife nearly bare leaves a thinner film
    for (const p of this.foot) {
      const X = k.x + p.x, Y = k.y + p.y; if (X < 1 || Y < 1 || X > w - 2 || Y > h - 2) continue;
      const c = Y * w + X, hc = H[c], j = p.j, ht = TH[j]; if (hc < 1e-5 && ht < 1e-5) continue;
      const s = p.y * ux - p.x * uy, q = (s + R) * 1.7 + 8, i = q | 0, tooth = teeth[i & 127] + (teeth[(i + 1) & 127] - teeth[i & 127]) * (q - i);
      const side = Math.abs(s) / R, film = (0.1 + 0.46 * tooth * tooth) * load + (side > 0.75 ? (side - 0.75) * 1.3 : 0);
      let up = hc > film ? (hc - film) * 0.5 * p.press : 0, put = ht > 1e-5 && hc < film ? Math.min(ht, (film - hc) * 0.5 * p.press) : 0;
      if (ht > hold) put += (ht - hold) * 0.3;
      const swap = 0.3 * p.press * Math.min(hc, ht);
      up = Math.min(hc, up + swap); put = Math.min(ht, put + swap);
      const fu = hc > 1e-5 ? up / hc : 0, fp = ht > 1e-5 ? put / ht : 0;
      for (let t = 0, a = c, b = j; t < n; t++, a += N, b += M) { const o = A[a] * fu, v = T[b] * fp; A[a] += v - o; T[b] += o - v; }
      H[c] = hc + put - up; TH[j] = ht + up - put;
    }
    if ((k.far & 1) === 0) { this.even(); this.blend(0.14); }   // what it carries evens out along it
  }
  /** What the knife carries works together into one colour, a little at every step. */
  blend(by) {
    const { T, TH, n, R } = this, M = (2 * R + 1) ** 2; let sum = 0; for (const p of this.foot) sum += TH[p.j]; if (sum < 1) return;
    for (let t = 0, b = 0; t < n; t++, b += M) {
      let s = 0; for (const p of this.foot) s += T[b + p.j]; if (s <= 0) continue; const part = s / sum * by;
      for (const p of this.foot) T[b + p.j] += TH[p.j] * part - T[b + p.j] * by;
    }
  }
  /** What the knife carries evens out along it. */
  even() {
    const { T, TH, n, R } = this, M = (2 * R + 1) ** 2;
    for (const p of this.foot) for (let s = 0; s < 2; s++) {
      const e = s ? p.b : p.r; if (e < 0) continue; const c = p.j, d = TH[c] - TH[e]; if (d < 0.08 && d > -0.08) continue;
      const from = d > 0 ? c : e, to = d > 0 ? e : c, v = (Math.abs(d) - 0.08) * 0.18, f = v / TH[from];
      for (let t = 0, a = from, b = to; t < n; t++, a += M, b += M) { const m = T[a] * f; T[a] -= m; T[b] += m; }
      TH[from] -= v; TH[to] += v;
    }
  }
  /** Lifts it: what it carries stays where it stood. */
  up() {
    const k = this.knife; if (!k) return null; const { w, h, H, A, T, TH, n, R } = this, N = w * h, M = (2 * R + 1) ** 2;
    for (const p of this.foot) { const ht = TH[p.j]; if (ht <= 0) continue; const X = Math.min(w - 2, Math.max(1, k.x + p.x)), Y = Math.min(h - 2, Math.max(1, k.y + p.y)), c = Y * w + X; for (let t = 0, a = c, b = p.j; t < n; t++, a += N, b += M) { A[a] += T[b]; T[b] = 0; } H[c] += ht; TH[p.j] = 0; }
    this.touch(k.x - R - 7, k.y - R - 7, k.x + R + 7, k.y + R + 7);
    for (let i = 0; i < 5; i++) this.settle(k.x, k.y);
    this.knife = null; return k;
  }
  /** Paint that stands too steep slides: the soft shoulders of a heap. */
  settle(x, y) { const r = this.R + 5; this.level(this.A, this.H, this.w, this.h, this.w * this.h, Math.max(1, x - r), Math.max(1, y - r), Math.min(this.w - 3, x + r), Math.min(this.h - 3, y + r), 0.13, 0.22); }
  level(A, H, w, h, N, x0, y0, x1, y1, stand, rate) {
    const n = this.n;
    for (let y = y0; y <= y1; y++) for (let x = x0, c = y * w + x0; x <= x1; x++, c++) for (let s = 0; s < 2; s++) {
      if (s === 0 ? x + 1 >= w : y + 1 >= h) continue;
      const e = s === 0 ? c + 1 : c + w, d = H[c] - H[e]; if (d < stand && d > -stand) continue;
      const from = d > 0 ? c : e, to = d > 0 ? e : c, v = (Math.abs(d) - stand) * rate, f = H[from] > 1e-6 ? v / H[from] : 0; if (f <= 0) continue;
      for (let t = 0, a = from, b = to; t < n; t++, a += N, b += N) { const m = A[a] * f; A[a] -= m; A[b] += m; }
      H[from] -= v; H[to] += v;
    }
  }

  /* ── what is there ── */
  /** The paint under a place, the knife's own load with it: { amounts, volume }. */
  under(x, y, r = 8) {
    const { w, h, A, H, T, TH, n, R } = this, N = w * h, M = (2 * R + 1) ** 2, out = new Float64Array(n); let vol = 0;
    const X = Math.round(x), Y = Math.round(y);
    for (let j = Math.max(0, Y - r); j <= Math.min(h - 1, Y + r); j++) for (let i = Math.max(0, X - r); i <= Math.min(w - 1, X + r); i++) { if ((i - X) ** 2 + (j - Y) ** 2 > r * r) continue; const c = j * w + i; if (H[c] < 0.02) continue; vol += H[c]; for (let t = 0; t < n; t++) out[t] += A[t * N + c]; }
    if (this.knife && this.knife.x === X && this.knife.y === Y) for (let y2 = -r; y2 <= r; y2++) for (let x2 = -r; x2 <= r; x2++) { if (x2 * x2 + y2 * y2 > r * r) continue; const j = (y2 + R) * (2 * R + 1) + x2 + R; vol += TH[j]; for (let t = 0; t < n; t++) out[t] += T[t * M + j]; }
    return { amounts: Array.from(out), volume: vol };
  }
  /** How uneven the paint is under a place: 0 worked through, higher while streaks of different colours lie side by side. */
  uneven(x, y, r = 8) {
    const { w, h, H, rgb } = this, s = [0, 0, 0], q = [0, 0, 0]; let n = 0;
    for (let j = Math.max(0, Math.round(y - r)); j <= Math.min(h - 1, y + r); j += 2) for (let i = Math.max(0, Math.round(x - r)); i <= Math.min(w - 1, x + r); i += 2) { const c = j * w + i; if (H[c] < 0.05) continue; n++; for (let k = 0; k < 3; k++) { const v = rgb[c * 4 + k]; s[k] += v; q[k] += v * v; } }
    if (n < 6) return 0; let v = 0; for (let k = 0; k < 3; k++) v += q[k] / n - (s[k] / n) ** 2; return Math.sqrt(Math.max(0, v) / 3);
  }
  total() { const { n, A } = this, N = this.w * this.h, out = new Array(n).fill(0); for (let t = 0; t < n; t++) { let s = 0; for (let c = t * N, e = c + N; c < e; c++) s += A[c]; out[t] = s; } return out; }
  /** Where the next dab goes: beside the paint there is, on the side with the most room, or in the middle of a clean slab. */
  room(cx, cy) {
    const { w, h } = this, m = 22; let best = null;
    if (this.volume < 1) return { x: w * 0.5, y: h * 0.52 };
    const bx = cx == null ? w / 2 : cx, by = cy == null ? h / 2 : cy;
    for (let ring = 1; ring <= 4; ring++) for (let i = 0; i < 12; i++) {
      const a = i / 12 * 6.283 + ring * 0.5, x = bx + Math.cos(a) * ring * 17, y = by + Math.sin(a) * ring * 15; if (x < m || y < m || x > w - m || y > h - m) continue;
      const cost = this.lie(x, y, 11) * 120 + ring * 9 + Math.hypot(x - w / 2, y - h / 2) * 0.12; if (!best || cost < best.cost) best = { x, y, cost };
    }
    return best || { x: w / 2, y: h / 2 };
  }

  /* ── the rag, and going back ── */
  /** Wipes everything left of a line across the slab: called with the line moving, that is the rag going over. */
  wipe(x) { const { w, h, H, A, n } = this, N = w * h, X = Math.min(w, Math.ceil(x)); for (let y = 0; y < h; y++) for (let i = 0, c = y * w; i < X; i++, c++) if (H[c]) { H[c] = 0; for (let t = 0; t < n; t++) A[t * N + c] = 0; } this.touch(0, 0, X, h - 1); if (X >= w) this.volume = 0; }
  keep() { return { A: this.A.slice(), H: this.H.slice(), volume: this.volume }; }
  back(k) { this.A.set(k.A); this.H.set(k.H); this.volume = k.volume; this.touch(0, 0, this.w - 1, this.h - 1); }

  /** The colour of every changed cell worked out anew (sRGB, times how much the paint covers; the fourth number is that cover). */
  colour() {
    if (!this.dirty) return; const { w, h, A, H, rgb, rack, _c } = this, N = w * h, enc = Slab.ENC;
    for (let y = this.y0; y <= this.y1; y++) for (let x = this.x0, c = y * w + x; x <= this.x1; x++, c++) {
      const v = H[c], o = c * 4; if (v < 0.004) { if (rgb[o + 3]) rgb[o] = rgb[o + 1] = rgb[o + 2] = rgb[o + 3] = 0; continue; }
      Paint.light(rack, A, c, N, _c, 0); const cover = v > 0.1 ? 1 : v * 10;
      rgb[o] = enc[(_c[0] * 4095) | 0] * cover; rgb[o + 1] = enc[(_c[1] * 4095) | 0] * cover; rgb[o + 2] = enc[(_c[2] * 4095) | 0] * cover; rgb[o + 3] = 255 * cover;
    }
  }
}
Slab.ENC = new Uint8Array(4096); for (let i = 0; i < 4096; i++) Slab.ENC[i] = Math.round(255 * Paint.enc(i / 4095));
if (typeof module !== 'undefined') module.exports = Slab;
