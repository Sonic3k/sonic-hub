/* Brushwork: goes over a plain picture with a brush, so it looks painted. The game's own pictures were made with it
   (art/), and the page runs the same file over a photograph the player brings.

   Broad strokes first, then finer ones only where the broad ones got it wrong (after Hertzmann, 1998). A stroke takes
   the picture's colour where it begins and runs along the shapes; where there is no shape to follow it takes the lie
   of `flow`. Each leaves the marks of its bristles, and the light falls across them. */
const Brushwork = (() => {
  const rng = seed => { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ (s >>> 15), 1 | s); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  /** one plane blurred (three passes of a box, as near a Gaussian as an eye needs) */
  function soft(a, w, h, sigma) {
    let src = a, out = new Float32Array(a.length); const r = Math.max(1, Math.round(Math.sqrt(sigma * sigma * 4 + 1) / 2)); if (sigma < 0.4) return a.slice();
const line = (n, gap, at, s, d) => { let sum = s[at] * r; for (let i = 0; i < r; i++) sum += s[at + Math.min(n - 1, i) * gap]; for (let i = 0; i < n; i++) { sum += s[at + Math.min(n - 1, i + r) * gap]; d[at + i * gap] = sum / (2 * r + 1); sum -= s[at + Math.max(0, i - r) * gap]; } };
    for (let pass = 0; pass < 2; pass++) { for (let y = 0; y < h; y++) line(w, 1, y * w, src, out); const t = new Float32Array(a.length); for (let x = 0; x < w; x++) line(h, w, x, out, t); src = t; out = new Float32Array(a.length); }
    return src;
  }

  /** px: RGBA bytes, changed in place. opt: seed · sizes (brush radii, broad to fine) · flow(x, y) → angle, x and y from
   *  0 to 1 · keen (how small an error is still gone over) · relief (how thick the paint is) · stir (how far a stroke's colour strays) · onLayer(i, n) */
  function paint(px, w, h, opt = {}) {
    const rnd = rng(opt.seed || 7), N = w * h, sizes = opt.sizes || [30, 15, 8, 4, 2.4], relief = opt.relief == null ? 1 : opt.relief, stir = opt.stir == null ? 1 : opt.stir, keen = opt.keen || 1;
    const S = [0, 1, 2].map(k => { const p = new Float32Array(N); for (let i = 0; i < N; i++) p[i] = px[i * 4 + k]; return p; });
    const C = S.map(p => soft(p, w, h, sizes[0] * 1.2)), Z = new Float32Array(N);          // the canvas as it stands, and how thick
    /* which way the shapes run: a quarter of the size is plenty */
    const q = 4, W = Math.ceil(w / q), H = Math.ceil(h / q), jx = new Float32Array(W * H), jy = new Float32Array(W * H), je = new Float32Array(W * H);
    for (const p of S) {
      const s = soft(p, w, h, 2.2);
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const X = Math.min(w - 3, Math.max(2, x * q + 2)), Y = Math.min(h - 3, Math.max(2, y * q + 2)), i = Y * w + X, gx = s[i + 2] - s[i - 2], gy = s[i + 2 * w] - s[i - 2 * w], o = y * W + x;
        jx[o] += gx * gx - gy * gy; jy[o] += 2 * gx * gy; je[o] += gx * gx + gy * gy;
      }
    }
    const ax = soft(jx, W, H, 2), ay = soft(jy, W, H, 2), way = new Float32Array(W * H);
    const n1 = rnd() * 99, flow = opt.flow || ((x, y) => 0.12 + 0.5 * Math.sin(x * 3.1 + n1) * Math.cos(y * 2.7 + n1 * 2) + 0.25 * Math.sin(y * 7 + x * 5 + n1));
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const o = y * W + x, f = flow(x / W, y / H) + Math.PI / 2, k = 26; way[o] = 0.5 * Math.atan2(ay[o] + k * Math.sin(2 * f), ax[o] + k * Math.cos(2 * f)) + Math.PI / 2; }
    const bristle = new Float32Array(4096); { let a = 0.5; for (let i = 0; i < 4096; i++) { a = a * 0.35 + rnd() * 0.65; bristle[i] = a; } }

    const at = (x, y) => Math.min(h - 1, Math.max(0, y | 0)) * w + Math.min(w - 1, Math.max(0, x | 0));
    sizes.forEach((R, layer) => {
      const ref = layer === sizes.length - 1 ? S.map(p => soft(p, w, h, 0.5)) : S.map(p => soft(p, w, h, R * 0.42)), gap = Math.max(1.6, R * 0.92), T = (layer === 0 ? -1 : [0, 17, 15, 14, 13, 13][Math.min(5, layer)]) / keen;
      const cols = Math.ceil(w / gap), rows = Math.ceil(h / gap), order = new Uint32Array(cols * rows); for (let i = 0; i < order.length; i++) order[i] = i;
      for (let i = order.length - 1; i > 0; i--) { const j = (rnd() * (i + 1)) | 0, t = order[i]; order[i] = order[j]; order[j] = t; }
      const fine = layer >= 3, most = [7, 8, 10, 14, 18][Math.min(4, layer)];
      for (const cell of order) {
        let x = ((cell % cols) + rnd()) * gap, y = (((cell / cols) | 0) + rnd()) * gap; if (x >= w || y >= h) continue;
        if (T > 0) {                                                   // is it wrong here? begin where it is most wrong
          let worst = -1, sum = 0, wx = x, wy = y; const s = gap * 0.55;
          for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const p = at(x + i * s, y + j * s), e = Math.abs(C[0][p] - ref[0][p]) + Math.abs(C[1][p] - ref[1][p]) + Math.abs(C[2][p] - ref[2][p]); sum += e; if (e > worst) { worst = e; wx = x + i * s; wy = y + j * s; } }
          if (sum / 9 < T) continue; x = wx; y = wy;
        }
        const p0 = at(x, y), own = [ref[0][p0], ref[1][p0], ref[2][p0]], pts = [[x, y]]; let dx = 0, dy = 0, cx = x, cy = y;
        for (let i = 0; i < most; i++) {
          const a = way[Math.min(H - 1, Math.max(0, (cy / q) | 0)) * W + Math.min(W - 1, Math.max(0, (cx / q) | 0))]; let vx = Math.cos(a), vy = Math.sin(a);
          if (i === 0 ? rnd() < 0.5 : vx * dx + vy * dy < 0) { vx = -vx; vy = -vy; }
          if (i) { vx = vx * 0.6 + dx * 0.4; vy = vy * 0.6 + dy * 0.4; const l = Math.hypot(vx, vy) || 1; vx /= l; vy /= l; }
          const nx = cx + vx * R, ny = cy + vy * R; if (nx < -R || ny < -R || nx > w + R || ny > h + R) break;
          const p = at(nx, ny), off = Math.abs(ref[0][p] - own[0]) + Math.abs(ref[1][p] - own[1]) + Math.abs(ref[2][p] - own[2]), was = Math.abs(ref[0][p] - C[0][p]) + Math.abs(ref[1][p] - C[1][p]) + Math.abs(ref[2][p] - C[2][p]);
          if (i >= 2 && off > was + 4) break; if (off > (fine ? 46 : 70)) break;
          cx = nx; cy = ny; dx = vx; dy = vy; pts.push([cx, cy]);
        }
        if (pts.length < 2) pts.push([x + R * 0.7 * (rnd() - 0.5), y + R * 0.7 * (rnd() - 0.5)]);
        // its colour strays a little from the one it was given: lighter or darker, warmer or cooler
        const k = stir * [8, 7, 5, 3, 1.6][Math.min(4, layer)], lum = (rnd() - 0.5) * 2 * k, warm = (rnd() - 0.5) * 1.6 * k, col = [own[0] + lum + warm, own[1] + lum, own[2] + lum - warm];
        stroke(pts, R, col, (rnd() * 4000) | 0, (0.5 + rnd() * 0.5) * Math.min(1, R / 9 + 0.25), fine);
      }
      if (opt.onLayer) opt.onLayer(layer + 1, sizes.length);
    });

    function stroke(pts, R, col, seed, thick, fine) {
      let len = 0; for (let i = 1; i < pts.length; i++) len += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]);
      const ds = R < 5 ? 0.6 : 0.8, nv = Math.max(2, Math.ceil(R * 2 / 0.75)); let gone = 0, lx = 0, ly = 0, first = true;
      for (let i = 1; i < pts.length; i++) {
        const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], l = Math.hypot(x1 - x0, y1 - y0) || 1, ux = (x1 - x0) / l, uy = (y1 - y0) / l, steps = Math.max(1, Math.round(l / ds)); if (first) { lx = ux; ly = uy; first = false; }
        for (let s = 0; s < steps; s++) {
          lx += (ux - lx) * 0.12; ly += (uy - ly) * 0.12; const X = x0 + (x1 - x0) * s / steps, Y = y0 + (y1 - y0) * s / steps, u = (gone + l * s / steps) / len;
          const dry = fine ? (u > 0.86 ? (u - 0.86) / 0.2 : 0) : u > 0.62 ? (u - 0.62) / 0.38 : u < 0.04 ? 0.35 : 0, wide = R * (0.82 + 0.18 * Math.sin(Math.PI * Math.min(1, u * 1.15)));
          for (let v = 0; v <= nv; v++) {
            const a = v / nv * 2 - 1, b = bristle[(seed + v) & 4095], e = 1 - Math.abs(a); let op = e < (fine ? 0.4 : 0.16) ? e / (fine ? 0.4 : 0.16) * 0.8 + 0.1 : 0.94; if (dry) op *= Math.max(0, Math.min(1, (b + 0.28 - dry * 0.95) * 3.2)); if (op < 0.04) continue;
            const PX = Math.round(X - ly * a * wide), PY = Math.round(Y + lx * a * wide); if (PX < 0 || PY < 0 || PX >= w || PY >= h) continue;
            const p = PY * w + PX, g = (b - 0.5) * 5 * stir;
            C[0][p] += (col[0] + g - C[0][p]) * op; C[1][p] += (col[1] + g - C[1][p]) * op; C[2][p] += (col[2] + g - C[2][p]) * op;
            Z[p] += ((0.25 + b * 0.75 + (e < 0.14 ? 0.3 : 0)) * thick - Z[p]) * op;
          }
        }
        gone += l;
      }
    }

    const z = soft(Z, w, h, 0.6), k = 34 * relief;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const i = y * w + x, a = z[Math.max(0, y - 1) * w + Math.max(0, x - 1)], b = z[Math.min(h - 1, y + 1) * w + Math.min(w - 1, x + 1)]; let s = (b - a) * k; s = s > 0 ? Math.min(20, s) : Math.max(-22, s);
      for (let c = 0; c < 3; c++) { const v = C[c][i]; px[i * 4 + c] = Math.max(0, Math.min(255, v + s * (0.35 + 0.65 * v / 255))); }
      px[i * 4 + 3] = 255;
    }
    return px;
  }
  return { paint, rng, soft };
})();
if (typeof module !== 'undefined') module.exports = Brushwork;
