/* What the pictures are drawn with before the brush goes over them: skies, hills, clouds, leaves, light. Everything
   takes its chances from the picture's own seed, so a picture comes out the same every time it is made. */
const Kit = (() => {
  const TAU = Math.PI * 2, clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t;
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  /** a colour between two, t from 0 to 1; with an alpha when asked */
  const mix = (a, b, t, al) => { const p = rgb(a), q = rgb(b), c = p.map((v, i) => Math.round(lerp(v, q[i], clamp(t, 0, 1)))); return al == null ? '#' + c.map(v => v.toString(16).padStart(2, '0')).join('') : `rgba(${c},${al})`; };
  const fade = (h, al) => `rgba(${rgb(h)},${al})`;
  function kit(g, W, H, seed) {
    const R = Brushwork.rng(seed), r = (a = 1, b) => b == null ? R() * a : a + R() * (b - a), pick = a => a[(R() * a.length) | 0];
    const K = { g, W, H, r, pick, mix, fade, lerp, clamp, TAU };
    K.grad = (x0, y0, x1, y1, stops) => { const q = g.createLinearGradient(x0, y0, x1, y1); stops.forEach((s, i) => Array.isArray(s) ? q.addColorStop(s[0], s[1]) : q.addColorStop(i / (stops.length - 1), s)); return q; };
    K.fill = (c, x = 0, y = 0, w = W, h = H) => { g.fillStyle = c; g.fillRect(x, y, w, h); };
    K.poly = (c, pts) => { g.fillStyle = c; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.fill(); };
    /** a closed shape through points, its corners rounded off */
    K.blob = (c, pts) => { g.fillStyle = c; g.beginPath(); const n = pts.length, m = (a, b) => [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]; const s = m(pts[n - 1], pts[0]); g.moveTo(s[0], s[1]); for (let i = 0; i < n; i++) { const e = m(pts[i], pts[(i + 1) % n]); g.quadraticCurveTo(pts[i][0], pts[i][1], e[0], e[1]); } g.closePath(); g.fill(); };
    K.oval = (c, x, y, rx, ry = rx, a = 0) => { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, Math.max(0.1, rx), Math.max(0.1, ry), a, 0, TAU); g.fill(); };
    K.line = (c, w, pts) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.stroke(); };
    K.curve = (c, w, x0, y0, x1, y1, x2, y2) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = 'round'; g.beginPath(); g.moveTo(x0, y0); g.quadraticCurveTo(x1, y1, x2, y2); g.stroke(); };
    K.glow = (c, x, y, rad, a = 1, sx = 1, sy = 1) => { g.save(); g.translate(x, y); g.scale(sx, sy); const q = g.createRadialGradient(0, 0, 0, 0, 0, rad); q.addColorStop(0, fade(c, a)); q.addColorStop(0.35, fade(c, a * 0.5)); q.addColorStop(1, fade(c, 0)); g.fillStyle = q; g.fillRect(-rad, -rad, rad * 2, rad * 2); g.restore(); };
    K.blur = (px, f) => { g.save(); g.filter = `blur(${px}px)`; f(); g.restore(); };
    K.clip = (path, f) => { g.save(); g.beginPath(); path(); g.clip(); f(); g.restore(); };
    /** wandering heights: a row of points from x0 to x1 about y, rough from 0 to 1 */
    K.ridge = (x0, x1, y, high, rough, n = 64) => { const o = [r(99), r(99), r(99), r(99)], out = []; for (let i = 0; i <= n; i++) { const t = i / n, v = Math.sin(t * 4.1 + o[0]) * 0.55 + Math.sin(t * 9.7 + o[1]) * 0.28 + (Math.sin(t * 23 + o[2]) * 0.2 + Math.sin(t * 51 + o[3]) * 0.13 + (r() - 0.5) * 0.12) * rough; out.push([lerp(x0, x1, t), y - v * high]); } return out; };
    K.hill = (c, pts, bottom = H) => K.poly(c, [...pts, [pts[pts.length - 1][0], bottom], [pts[0][0], bottom]]);
    /** a heap of cloud: lit on top, shaded below */
    K.cloud = (x, y, w, h, lit, mid, dark, n = 26) => {
      const ps = []; for (let i = 0; i < n; i++) { const t = r(), k = 1 - Math.abs(t - 0.5) * 2; ps.push([x + (t - 0.5) * w, y - r(0.1, 1) * h * k * 0.75, r(0.09, 0.2) * w * (0.4 + k * 0.7)]); }
      for (const p of ps) K.oval(dark, p[0] + p[2] * 0.1, p[1] + p[2] * 0.3, p[2], p[2] * 0.62); for (const p of ps) K.oval(mid, p[0], p[1], p[2] * 0.95, p[2] * 0.62); for (const p of ps) K.oval(lit, p[0] - p[2] * 0.16, p[1] - p[2] * 0.2, p[2] * 0.72, p[2] * 0.45);
    };
    /** leaves massed about a place, from the shaded ones to the lit ones */
    K.leaves = (x, y, rx, ry, cols, n = 260, size = 14, lx = -0.5, ly = -0.8) => { for (let i = 0; i < n; i++) { const d = i / n, a = r(TAU), q = Math.sqrt(r()), px = x + Math.cos(a) * q * rx, py = y + Math.sin(a) * q * ry, light = ((px - x) / rx * lx + (py - y) / ry * ly) * 0.5 + 0.5; if (d > 0.45 && light < d * 0.75 - 0.15) continue; K.oval(cols[clamp(Math.floor((light * 0.6 + d * 0.5 + r(-0.12, 0.12)) * cols.length), 0, cols.length - 1)], px, py, size * r(0.5, 1.2), size * r(0.35, 0.8), r(TAU)); } };
    /** what stands above a line, again below it, broken up as water breaks it */
K.mirror = (y, depth, dim, tint, sway = 6, haze = 2.5) => {
      const c = document.createElement('canvas'); c.width = W; c.height = depth; const q = c.getContext('2d'); q.filter = `blur(${haze}px)`; q.translate(0, depth); q.scale(1, -1); q.drawImage(g.canvas, 0, y - depth, W, depth, 0, 0, W, depth);
      let a = r(6), b = r(6); for (let i = 0; i < depth; i++) { const s = i / depth; a += 0.42 / (1 + s * 7); b += 0.95 / (1 + s * 7); const off = (Math.sin(a) + 0.5 * Math.sin(b)) * sway * (0.25 + s * 2.2); g.drawImage(c, 0, i, W, 1, off, y + i, W, 1); g.drawImage(c, 0, i, 40, 1, off - 40, y + i, 40, 1); g.drawImage(c, W - 40, i, 40, 1, off + W, y + i, 40, 1); }
      g.fillStyle = fade(tint, dim); g.fillRect(0, y, W, depth); };
    /** short level strokes of light or dark on water, finer towards the far shore */
    K.ripples = (y0, y1, cols, n, long = 90) => { for (let i = 0; i < n; i++) { const t = r(), y = lerp(y0, y1, t * t * 0.75 + t * 0.25), k = 0.15 + (y - y0) / (y1 - y0); K.oval(pick(cols), r(W), y, long * k * r(0.3, 1), 1.2 + 4.5 * k * r(0.4, 1)); } };
    return K;
  }
  return { kit, mix, fade, rgb };
})();
