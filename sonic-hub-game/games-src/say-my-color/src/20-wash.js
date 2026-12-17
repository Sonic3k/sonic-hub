/* Watercolour. Paint on paper is a filter: twice as much of it and the light is taken twice. So a wash is worked out as
   how much paint lies where (1 is the colour itself), and the paper under it does the rest. It pools at the edge, runs
   with the water and settles in the hollows of the paper. */
const Paper = (() => {
  const N = 360, H = new Float32Array(N * N), PAGE = '#fcfaf5'; let made = null;
  function noise(seed, cells) { let s = seed >>> 0; const r = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }, v = Float32Array.from({ length: cells * cells }, r), q = t => t * t * t * (t * (t * 6 - 15) + 10); return (x, y) => { const X = x * cells, Y = y * cells, i = Math.floor(X), j = Math.floor(Y), u = q(X - i), w = q(Y - j), a = (p, o) => v[((o % cells + cells) % cells) * cells + (p % cells + cells) % cells]; return (a(i, j) * (1 - u) + a(i + 1, j) * u) * (1 - w) + (a(i, j + 1) * (1 - u) + a(i + 1, j + 1) * u) * w; }; }
  (() => {   // cold pressed: small hollows, no two alike, some run together
    const cells = 46, s = N / cells, rx = noise(5, cells), ry = noise(9, cells), big = noise(21, 24), fine = noise(8, 150), P = []; for (let j = 0; j < cells; j++) for (let i = 0; i < cells; i++) P.push([(i + 0.12 + rx(i / cells, j / cells) * 0.76) * s, (j + 0.12 + ry(i / cells, j / cells) * 0.76) * s]); let lo = 9, hi = -9;
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const ci = Math.floor(x / s), cj = Math.floor(y / s); let f = 1e9, f2 = 1e9; for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const I = ci + i, J = cj + j, q = P[((J + cells) % cells) * cells + (I + cells) % cells], dx = q[0] + (I < 0 ? -N : I >= cells ? N : 0) - x, dy = q[1] + (J < 0 ? -N : J >= cells ? N : 0) - y, d = Math.hypot(dx, dy); if (d < f) { f2 = f; f = d; } else if (d < f2) f2 = d; } const v = Math.min(1, f / s) * 0.6 - Math.min(1, (f2 - f) / s) * 0.3 + big(x / N, y / N) * 0.34 + fine(x / N, y / N) * 0.16; H[y * N + x] = v; lo = Math.min(lo, v); hi = Math.max(hi, v); }
    for (let i = 0; i < H.length; i++) H[i] = (H[i] - lo) / (hi - lo);
  })();
  const at = (x, y) => H[((y % N + N) % N) * N + (x % N + N) % N];
  /** the sheet itself as a tile to lay under things: lit from the upper left */
  function tile(strength = 1) { const c = document.createElement('canvas'); c.width = c.height = N; const g = c.getContext('2d'), d = g.createImageData(N, N), [r, gg, b] = Colour.rgb(PAGE).map(v => v * 255); for (let y = 0, i = 0; y < N; y++) for (let x = 0; x < N; x++, i += 4) { const l = 1 + (at(x + 1, y + 1) - at(x - 1, y - 1)) * 0.062 * strength - (1 - at(x, y)) * 0.012 * strength; d.data[i] = Math.min(255, r * l); d.data[i + 1] = Math.min(255, gg * l); d.data[i + 2] = Math.min(255, b * l); d.data[i + 3] = 255; } g.putImageData(d, 0, 0); return c; }
  return { N, at, noise, PAGE, url: () => made || (made = tile().toDataURL('image/png')) };
})();

class Wash {
  /** canvas: to lie over the page with mix-blend-mode: multiply. shape(x, y): how far inside the painted place a point
      is, in CSS pixels (shape.soft: it has no corners, and need not be looked at dot by dot). order(x, y): when the brush
      comes by, 0 to 1. */
  constructor(canvas, o) {
    const { w, h, shape, order, seed = 1, scale = Math.min(2, window.devicePixelRatio || 1), flow = 1, dry = 0, rough = 1, grain = 1.6 } = o; this.c = canvas; this.w = Math.round(w * scale); this.h = Math.round(h * scale); canvas.width = this.w; canvas.height = this.h; canvas.style.width = w + 'px'; canvas.style.height = h + 'px';
    const n = this.w * this.h, a = Paper.noise(seed * 7 + 1, 5), b = Paper.noise(seed * 13 + 2, 13), e = Paper.noise(seed * 5 + 3, 24), m = Math.max(w, h), ox = seed * 53 % 300, oy = seed * 31 % 300; this.base = new Float32Array(n); this.rim = new Float32Array(n); this.in = new Float32Array(n); this.when = new Float32Array(n);
    const bl = [[0.3 + a(0.1, 0.7) * 0.5, 0.28 + a(0.6, 0.2) * 0.5, 0.1 + a(0.4, 0.9) * 0.09], [0.2 + b(0.8, 0.3) * 0.6, 0.3 + b(0.2, 0.5) * 0.5, 0.06 + b(0.5, 0.5) * 0.06]];   // a drop of clean water that pushed the paint aside
    // whatever changes slowly is worked out at every fourth dot, and the dots between are filled in
    const Q = 4, cw = Math.ceil(this.w / Q) + 2, ch = Math.ceil(this.h / Q) + 2, edge = new Float32Array(cw * ch), tone = new Float32Array(cw * ch), late = new Float32Array(cw * ch), soft = !!shape.soft;
    for (let y = 0, i = 0; y < ch; y++) for (let x = 0; x < cw; x++, i++) {
      const X = x * Q / scale, Y = y * Q / scale, u = X / m, v = Y / m, bb = b(u, v); let k = 1 + (a(u, v) - 0.5) * 0.5 * flow + (bb - 0.5) * 0.2 * flow + (Y / h - 0.5) * 0.12 * flow; edge[i] = ((e(u, v) - 0.5) * 5 + (bb - 0.5) * 7) * rough + (soft ? shape(X, Y) : 0); if (soft && edge[i] < -12) continue;
      for (const [bx, by, br] of bl) { const r = Math.hypot(u - bx * w / m, v - by * h / m) + (e(u * 1.3, v * 1.3) - 0.5) * 0.05, q = (r - br) / 0.018; if (r < br) k -= 0.17 * flow * Math.min(1, (br - r) / br * 2.2 + 0.35); if (q * q < 12) k += 0.22 * flow * Math.exp(-q * q); } tone[i] = k; if (order) late[i] = order(X, Y) + (b(u * 2, v * 2) - 0.5) * 0.05;
    }
    const RIM = Wash.rim || (Wash.rim = Float32Array.from({ length: 512 }, (_, i) => Math.exp(-i / 8 / 1.7) * 0.75 + Math.exp(-i / 8 / 9) * 0.2)), E = new Float32Array(cw), T = new Float32Array(cw), L = new Float32Array(cw);
    for (let y = 0, i = 0; y < this.h; y++) {
      const cy = Math.floor(y / Q), fy = y / Q - cy, r0 = cy * cw, r1 = r0 + cw, Y = y / scale, py = Math.round(Y * grain) + oy; for (let x = 0; x < cw; x++) { E[x] = edge[r0 + x] + (edge[r1 + x] - edge[r0 + x]) * fy; T[x] = tone[r0 + x] + (tone[r1 + x] - tone[r0 + x]) * fy; L[x] = late[r0 + x] + (late[r1 + x] - late[r0 + x]) * fy; }
      for (let x = 0; x < this.w; x++, i++) {
        const cx = x >> 2, fx = (x & 3) / 4, X = x / scale, s = E[cx] + (E[cx + 1] - E[cx]) * fx + (soft ? 0 : shape(X, Y)); if (s < -2) continue; const p = Paper.at(Math.round(X * grain) + ox, py); this.base[i] = T[cx] + (T[cx + 1] - T[cx]) * fx + (0.5 - p) * 0.3; this.rim[i] = s >= 63.8 ? 0 : RIM[s <= 0 ? 0 : (s * 8 + 0.5) | 0];
        let cover = s * 0.9 + 0.4; cover = cover < 0 ? 0 : cover > 1 ? 1 : cover; if (dry) { const t = Math.max(0, Math.min(1, dry(X, Y))); if (t > 0) cover *= Math.max(0, Math.min(1, (p - t * 0.95) * 7 + 0.6)); } this.in[i] = cover; if (order) this.when[i] = L[cx] + (L[cx + 1] - L[cx]) * fx;
      }
    }
    this.out = null; this.g = canvas.getContext('2d'); this.img = this.g.createImageData(this.w, this.h); this.px = new Uint32Array(this.img.data.buffer);
  }
  /** solid: body colour, for paints lighter than the page can show; laid over a toned paper */
  dye(hex, solid = false) {
    const page = Colour.rgb(Paper.PAGE), c = Colour.rgb(hex), k = c.map((v, i) => Math.max(0.004, Math.min(1, v / page[i]))); this.lut = new Uint32Array(512);
    for (let i = 0; i < 512; i++) { const d = i / 200; if (solid) { const l = 1 - (d - 1) * 0.05, [r, g, b] = c.map(v => Math.round(255 * Math.max(0, Math.min(1, v * l)))); this.lut[i] = (Math.round(255 * Math.min(1, d * 1.6)) << 24) | (b << 16) | (g << 8) | r; } else { const [r, g, b] = k.map(v => Math.round(255 * Math.pow(v, d))); this.lut[i] = (255 << 24) | (b << 16) | (g << 8) | r; } } this.c.style.mixBlendMode = solid ? 'normal' : 'multiply'; return this;
  }
  /** done: how far the brush has come (0–1). wet: 1 fresh, 0 dry. full: how strong the paint is, 1 the colour itself */
  draw(done = 1, wet = 0, full = 1) {
    const { base, rim, when, lut, px } = this, cov = this.in, r = 0.35 + 0.65 * (1 - wet), front = done < 1 ? 1 : 0; for (let i = 0; i < px.length; i++) { let a = cov[i]; if (a <= 0) { px[i] = 0; continue; } let late = 0; if (front) { const t = (done * 1.06 - when[i]) * 26; if (t <= 0) { px[i] = 0; continue; } if (t < 1) a *= t; late = Math.max(0, 1 - t / 5) * 0.25; } let d = (base[i] + rim[i] * r + late) * full * a; d = d < 0 ? 0 : d > 2.5 ? 2.5 : d; px[i] = lut[(d * 200) | 0]; }
    this.g.putImageData(this.img, 0, 0); return this;
  }
}
/** The places a brush paints: how far inside, by the shape of it. */
const Shapes = {
  swatch: (w, h, seed = 1) => { const n = Paper.noise(seed * 3 + 5, 7), m = Math.max(w, h), rx = w / 2 - 16, ry = h / 2 - 15; const f = (x, y) => { const k = (n(x / m, y / m) - 0.5) * 15, dx = Math.abs(x - w / 2) - rx + 18, dy = Math.abs(y - h / 2) - ry + 18; return -(Math.hypot(Math.max(dx, 0), Math.max(dy, 0)) + Math.min(Math.max(dx, dy), 0) - 18) + k; }; f.soft = true; return f; },
  /** the way a brush goes over a place: across, and back, a little lower each time */
  zigzag: (w, h, rows, seed = 3) => { const n = Paper.noise(seed * 11 + 1, 9), m = Math.max(w, h); return (x, y) => { const q = y + (n(x / m, y / m) - 0.5) * 22, rh = h / rows; let best = 9; for (let r = 0; r < rows; r++) { const c = (r + 0.5) * rh, d = Math.abs(q - c) / rh; if (d > 0.78) continue; const along = r % 2 ? 1 - x / w : x / w, v = (r + along + d * d * 0.16) / rows; if (v < best) best = v; } return best > 1 ? 1 : best; }; },
  /** any drawn shape: draw(g) paints it; s is how finely it is looked at */
  mask: (w, h, draw, s = 1) => {
    const W = Math.ceil(w * s) + 2, H = Math.ceil(h * s) + 2, c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d', { willReadFrequently: true }); g.translate(1, 1); g.scale(s, s); g.fillStyle = g.strokeStyle = '#000'; draw(g); const a = g.getImageData(0, 0, W, H).data, BIG = 1e10;
    const edt = inside => { const f = new Float64Array(W * H); for (let i = 0; i < f.length; i++) { const on = a[i * 4 + 3] / 255, v = inside ? on : 1 - on; f[i] = v >= 1 ? BIG : v <= 0 ? 0 : v * v * 0.25; } const n = Math.max(W, H), v = new Int32Array(n), z = new Float64Array(n + 1), q = new Float64Array(n), run = (off, step, len) => { for (let i = 0; i < len; i++) q[i] = f[off + i * step]; let k = 0; v[0] = 0; z[0] = -BIG; z[1] = BIG; for (let i = 1; i < len; i++) { let p; do { const r = v[k]; p = (q[i] + i * i - q[r] - r * r) / (2 * i - 2 * r); } while (p <= z[k] && --k > -1); k++; v[k] = i; z[k] = p; z[k + 1] = BIG; } k = 0; for (let i = 0; i < len; i++) { while (z[k + 1] < i) k++; const r = v[k]; f[off + i * step] = (i - r) * (i - r) + q[r]; } }; for (let x = 0; x < W; x++) run(x, W, H); for (let y = 0; y < H; y++) run(y * W, 1, W); return f; };
    const I = edt(true), O = edt(false), D = new Float32Array(W * H); for (let i = 0; i < D.length; i++) D[i] = (Math.sqrt(I[i]) - Math.sqrt(O[i])) / s; return (x, y) => { const X = Math.max(0, Math.min(W - 1.001, x * s + 1)), Y = Math.max(0, Math.min(H - 1.001, y * s + 1)), i = X | 0, j = Y | 0, u = X - i, v = Y - j, p = j * W + i; return (D[p] * (1 - u) + D[p + 1] * u) * (1 - v) + (D[p + W] * (1 - u) + D[p + W + 1] * u) * v; };
  },
};
