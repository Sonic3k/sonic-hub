/* The pen: goes along a stroke pressing a little more and a little less, and never quite straight. */
const Sketch = (() => {
  const runs = new Map();
  /** a path as points an even step apart. The browser could say where they are, but it walks the whole way to each */
  function trace(d, step) {
    const tk = d.match(/[a-zA-Z]|-?(?:\d+\.?\d*|\.\d+)/g), P = []; let i = 0, c = '', x = 0, y = 0, sx = 0, sy = 0, hx = 0, hy = 0, was = ''; const num = () => +tk[i++];
    const bend = (a, b, p, q, X, Y) => { const n = Math.max(2, Math.ceil((Math.hypot(a - x, b - y) + Math.hypot(p - a, q - b) + Math.hypot(X - p, Y - q)) / 1.5)), x0 = x, y0 = y; for (let k = 1; k <= n; k++) { const t = k / n, u = 1 - t, A = u * u * u, B = 3 * u * u * t, C = 3 * u * t * t, D = t * t * t; P.push([A * x0 + B * a + C * p + D * X, A * y0 + B * b + C * q + D * Y]); } x = X; y = Y; }, line = (X, Y) => { P.push([X, Y]); x = X; y = Y; };
    const arc = (r, s, big, way, X, Y) => { const dx = (x - X) / 2, dy = (y - Y) / 2, l = dx * dx / (r * r) + dy * dy / (s * s); if (l > 1) { r *= Math.sqrt(l); s *= Math.sqrt(l); } const k = (big === way ? -1 : 1) * Math.sqrt(Math.max(0, (r * r * s * s - r * r * dy * dy - s * s * dx * dx) / (r * r * dy * dy + s * s * dx * dx))), ox = k * r * dy / s, oy = -k * s * dx / r, mx = ox + (x + X) / 2, my = oy + (y + Y) / 2, a = Math.atan2((dy - oy) / s, (dx - ox) / r); let w = Math.atan2((-dy - oy) / s, (-dx - ox) / r) - a; if (way && w < 0) w += 2 * Math.PI; if (!way && w > 0) w -= 2 * Math.PI; const n = Math.max(6, Math.ceil(Math.abs(w) * Math.max(r, s) / 1.2)); for (let j = 1; j <= n; j++) P.push([mx + r * Math.cos(a + w * j / n), my + s * Math.sin(a + w * j / n)]); x = X; y = Y; };
    while (i < tk.length) {
      if (/[a-z]/i.test(tk[i])) c = tk[i++]; const C = c.toUpperCase(), ox = c === C ? 0 : x, oy = c === C ? 0 : y;
      if (C === 'M') { line(num() + ox, num() + oy); sx = x; sy = y; c = c === 'M' ? 'L' : 'l'; } else if (C === 'L') line(num() + ox, num() + oy); else if (C === 'H') line(num() + ox, y); else if (C === 'V') line(x, num() + oy); else if (C === 'Z') line(sx, sy);
      else if (C === 'C') { const a = num() + ox, b = num() + oy; hx = num() + ox; hy = num() + oy; bend(a, b, hx, hy, num() + ox, num() + oy); } else if (C === 'S') { const a = /[CS]/.test(was) ? 2 * x - hx : x, b = /[CS]/.test(was) ? 2 * y - hy : y; hx = num() + ox; hy = num() + oy; bend(a, b, hx, hy, num() + ox, num() + oy); }
      else if (C === 'Q') { const a = num() + ox, b = num() + oy, X = num() + ox, Y = num() + oy; bend(x + (a - x) * 2 / 3, y + (b - y) * 2 / 3, X + (a - X) * 2 / 3, Y + (b - Y) * 2 / 3, X, Y); } else if (C === 'A') { const r = num(), s = num(); num(); const big = num(), way = num(); arc(r, s, big, way, num() + ox, num() + oy); } else throw new Error('a path with ' + c + ' in it: ' + d); was = C;
    }
    const at = [0]; for (let k = 1; k < P.length; k++) at.push(at[k - 1] + Math.hypot(P[k][0] - P[k - 1][0], P[k][1] - P[k - 1][1])); const len = at[at.length - 1], n = Math.max(3, Math.ceil(len / step)), pts = []; let k = 1; if (!len) return { len, pts }; for (let j = 0; j <= n; j++) { const a = len * j / n; while (k < P.length - 1 && at[k] < a) k++; const f = (a - at[k - 1]) / (at[k] - at[k - 1] || 1); pts.push([P[k - 1][0] + (P[k][0] - P[k - 1][0]) * f, P[k - 1][1] + (P[k][1] - P[k - 1][1]) * f]); } return { len, pts };
  }
  /** a drawing as rows of points, worked out once */
  function rows(id) {
    if (runs.has(id)) return runs.get(id); const out = []; let k = 1; const n = Paper.noise(id.length * 17 + id.charCodeAt(0) + id.charCodeAt(id.length - 1), 31);
    for (const s of SKETCHES[id] || []) { const m = /^(o|[\d.]+:)?(M.*)$/.exec(s); if (!m) continue; if (m[1] === 'o') { out.push({ fill: m[2], len: 3 }); continue; } const w = m[1] ? parseFloat(m[1]) : 2; for (const part of m[2].split(/(?=M)/)) { const { len: L, pts: P } = trace(part, 1.2), c = P.length - 1, pts = []; if (!L) continue; k++; for (let i = 0; i <= c; i++) { const q = P[i], a = L * i / c, e = Math.min(1, Math.min(a, L - a) / 5 + 0.28), u = (i * 0.0062 + k * 0.13) % 1, v = (k * 0.37) % 1; pts.push([q[0] + (n(u, v) - 0.5) * 1.1, q[1] + (n(v, u) - 0.5) * 1.1, w * (0.42 + 0.58 * Math.sqrt(e)) * (0.86 + n((i * 0.012 + v) % 1, 0.3) * 0.34)]); } out.push({ pts, len: L }); } }
    runs.set(id, out); return out;
  }
  /** a clear sheet over a wash, ready to be drawn on */
  function over(box, id, ink) { const c = document.createElement('canvas'); c.className = 'sketch'; const { w, h } = box.size, d = Math.min(3, window.devicePixelRatio || 1); c.width = w * d; c.height = h * d; c.style.width = w + 'px'; c.style.height = h + 'px'; box.append(c); const s = Math.min(w * 0.74 / 100, h * 0.58 / 70) * d; return { c, id, ink, s, x: (w * d - 100 * s) / 2, y: h * d * 0.085 }; }
  /** draws it up to a share of its length */
  function lay(o, done) { const g = o.c.getContext('2d'), r = rows(o.id); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, o.c.width, o.c.height); g.translate(o.x, o.y); g.scale(o.s, o.s); g.strokeStyle = g.fillStyle = o.ink; g.lineCap = g.lineJoin = 'round'; const all = r.reduce((a, b) => a + b.len, 0); let left = all * done; for (const q of r) { if (left <= 0) break; if (q.fill) { g.fill(new Path2D(q.fill)); left -= q.len; continue; } const n = Math.min(q.pts.length, Math.ceil(q.pts.length * left / q.len)); for (let i = 1; i < n; i++) { const [a, b, w] = q.pts[i - 1], [c, d, v] = q.pts[i]; g.lineWidth = (w + v) / 2; g.beginPath(); g.moveTo(a, b); g.lineTo(c, d); g.stroke(); } left -= q.len; } }
  async function draw(o, ms = 600) { if (!SKETCHES[o.id]) return; if (Stage.calm() || !ms) { lay(o, 1); return; } const t0 = performance.now(); Sound.pen(ms / 1000); for (;;) { const n = await Stage.frame(), p = Math.min(1, (n - t0) / ms); lay(o, p); if (p >= 1) return; } }
  /** straight onto a canvas of any size, all at once */
  function onto(c, id, ink, box) { const s = Math.min(box.w / 100, box.h / 70); lay({ c, id, ink, s, x: box.x + (box.w - 100 * s) / 2, y: box.y + (box.h - 70 * s) / 2 }, 1); }
  return { over, draw, lay, onto, rows, trace };
})();
