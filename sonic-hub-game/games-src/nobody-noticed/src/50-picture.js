/* A picture with paint missing: the bare places, the dab held up in one, and the paint put back.

   What is put back is the picture's own brushwork in the colour the player mixed: every point keeps how it differed
   from the colour that was there, and takes the player's for that colour. So when the colour is right the patch is
   the picture again and cannot be seen; when it is off, the patch is off by exactly as much. */
const art = name => `/games/nobody-noticed-art/${name}.webp`;
const loadImage = (() => { const had = new Map(); return src => { if (!had.has(src)) had.set(src, new Promise((ok, no) => { const i = new Image(); i.decoding = 'async'; i.onload = () => ok(i); i.onerror = () => { had.delete(src); no(new Error('could not load ' + src)); }; i.src = src; })); return had.get(src); }; })();
/** A whole picture is large: only the last two looked at are held on to. */
const loadPicture = (() => { let held = []; return async key => { let h = held.find(x => x.key === key); if (!h) { const i = new Image(); i.decoding = 'async'; h = { key, img: new Promise((ok, no) => { i.onload = () => ok(i); i.onerror = () => { held = held.filter(x => x !== h); no(new Error('could not load ' + key)); }; }) }; i.src = art(key); } held = [h, ...held.filter(x => x !== h)].slice(0, 2); return h.img; }; })();
const canvasOf = (w, h) => { const c = document.createElement('canvas'); c.width = Math.max(1, Math.round(w)); c.height = Math.max(1, Math.round(h)); return c; };
const GROUND = '#dccfb8';

class Panel {
  /** P: { w, h, losses } as in PICTURES. source: an image or canvas of it at any size; k: how many of its pixels make one of P's */
  constructor(P, source) {
    this.P = P; const k = this.k = (source.naturalWidth || source.width) / P.w, c = this.base = canvasOf(P.w * k, P.h * k); this.g = c.getContext('2d', { willReadFrequently: true }); this.g.drawImage(source, 0, 0, c.width, c.height); this.face = source;   // `face` is what is drawn, `base` a copy to read from (slow to draw)
    this.spots = P.losses.map((L, i) => this.spot(L, i));
  }
  spot(L, i) {
    const k = this.k, rnd = Brushwork.rng(L.x * 31 + L.y * 17 + i * 101 + 7), pad = 30, x0 = L.x - L.rx * 1.2 - pad, y0 = L.y - L.ry * 1.2 - pad, w = (L.rx * 1.2 + pad) * 2, h = (L.ry * 1.2 + pad) * 2, o = [rnd() * 9, rnd() * 9, rnd() * 9];
    const n = 44, pts = []; for (let j = 0; j < n; j++) { const a = j / n * 6.2832, r = 1 + 0.07 * Math.sin(a * 2 + o[0]) + 0.06 * Math.sin(a * 5 + o[1]) + 0.035 * Math.sin(a * 11 + o[2]) + (rnd() - 0.5) * 0.11; pts.push([(L.x + Math.cos(a) * L.rx * r - x0) * k, (L.y + Math.sin(a) * L.ry * r - y0) * k]); }
    const s = { L, i, x0, y0, w, h, pts, fill: null, hex: null, match: 0, show: 0 }, mask = s.mask = canvasOf(w * k, h * k), m = mask.getContext('2d'); m.fillStyle = '#fff'; this.trace(m, pts); m.fill();
    // what shows where the paint is gone: the ground the painter laid, with the broken edge of the paint standing round it
    const b = s.bare = canvasOf(w * k, h * k), g = b.getContext('2d'); g.lineCap = 'round';
    for (let j = 0; j < 9; j++) { const p = pts[(rnd() * n) | 0], cx = (L.x - x0) * k, cy = (L.y - y0) * k, a = Math.atan2(p[1] - cy, p[0] - cx) + (rnd() - 0.5) * 0.5, l = (9 + rnd() * 20) * k, q = a + (rnd() - 0.5) * 0.9; g.strokeStyle = `rgba(48,34,24,${0.3 + rnd() * 0.25})`; g.lineWidth = Math.max(0.5, (0.7 + rnd() * 0.9) * k); g.beginPath(); g.moveTo(p[0], p[1]); g.quadraticCurveTo(p[0] + Math.cos(a) * l * 0.5, p[1] + Math.sin(a) * l * 0.5, p[0] + Math.cos(a) * l * 0.5 + Math.cos(q) * l * 0.5, p[1] + Math.sin(a) * l * 0.5 + Math.sin(q) * l * 0.5); g.stroke(); }
    g.save(); this.trace(g, pts); g.clip(); g.fillStyle = GROUND; g.fillRect(0, 0, b.width, b.height);
    for (let j = 0; j < 130; j++) { g.fillStyle = rnd() < 0.5 ? 'rgba(255,250,236,.2)' : 'rgba(150,126,96,.14)'; g.beginPath(); g.ellipse(rnd() * b.width, rnd() * b.height, (2 + rnd() * 9) * k, (1 + rnd() * 3) * k, rnd() * 3, 0, 7); g.fill(); }
    g.strokeStyle = 'rgba(120,98,72,.12)'; g.lineWidth = Math.max(0.5, 0.9 * k); for (let y = 0; y < h; y += 4.2) { g.beginPath(); g.moveTo(0, y * k); g.lineTo(b.width, y * k); g.stroke(); } for (let x = 0; x < w; x += 4.2) { g.beginPath(); g.moveTo(x * k, 0); g.lineTo(x * k, b.height); g.stroke(); }
    g.shadowColor = 'rgba(38,24,14,.75)'; g.shadowBlur = 7 * k; g.shadowOffsetX = 3.4 * k; g.shadowOffsetY = 4.4 * k; g.fillStyle = '#000'; g.beginPath(); g.rect(-60, -60, b.width + 120, b.height + 120); pts.slice().reverse().forEach((p, j) => j ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); g.fill('evenodd'); g.restore();
    g.lineWidth = Math.max(0.6, 1.7 * k); for (let j = 0; j < n; j++) { const p = pts[j], q = pts[(j + 1) % n], nx = q[1] - p[1], ny = p[0] - q[0], lit = (nx * 0.6 + ny * 0.8) / (Math.hypot(nx, ny) || 1); g.strokeStyle = lit < 0 ? `rgba(40,26,16,${0.25 - lit * 0.4})` : `rgba(255,248,230,${0.15 + lit * 0.5})`; g.beginPath(); g.moveTo(p[0], p[1]); g.lineTo(q[0], q[1]); g.stroke(); }
    return s;
  }
  trace(g, pts) { g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(p[0], p[1]) : g.moveTo(p[0], p[1])); g.closePath(); }
  /** Puts a colour (hex) into a spot, or takes it out again (null). show: how much of it the brush has laid so far */
  put(i, hex, match = 0, show = 1) {
    const s = this.spots[i]; s.hex = hex; s.match = match; s.show = show; s.wet = null; if (!hex) { s.fill = null; return; }
    const k = this.k, w = s.mask.width, h = s.mask.height, X = Math.round(s.x0 * k), Y = Math.round(s.y0 * k), d = this.g.getImageData(X, Y, w, h), a = Paint.ok(Paint.fromHex(hex)), b = Paint.ok(Paint.fromHex(s.L.to)), dL = a[0] - b[0], da = a[1] - b[1], db = a[2] - b[2], dec = Panel.DEC, enc = Panel.ENC, m = s.mask.getContext('2d').getImageData(0, 0, w, h).data;
    for (let p = 0; p < d.data.length; p += 4) { if (!m[p + 3]) { d.data[p + 3] = 0; continue; } const q = Paint.ok([dec[d.data[p]], dec[d.data[p + 1]], dec[d.data[p + 2]]]), c = Paint.fromOk(Math.max(0, q[0] + dL), q[1] + da, q[2] + db); for (let j = 0; j < 3; j++) d.data[p + j] = enc[c[j] <= 0 ? 0 : c[j] >= 1 ? 4095 : (c[j] * 4095) | 0]; d.data[p + 3] = m[p + 3]; }
    const f = s.fill = canvasOf(w, h); f.getContext('2d').putImageData(d, 0, 0);
  }
  /** Lays some more of the paint: the brush at a place (in the picture's pixels), so wide. */
  stroke(i, x, y, r) { const s = this.spots[i], k = this.k; if (!s.wet) { s.wet = canvasOf(s.mask.width, s.mask.height); s.part = canvasOf(s.mask.width, s.mask.height); } const g = s.wet.getContext('2d'); g.fillStyle = '#fff'; g.beginPath(); g.ellipse((x - s.x0) * k, (y - s.y0) * k, r * k, r * 0.62 * k, -0.5, 0, 7); g.fill(); }
  /** Draws the picture into a context whose units are the picture's own pixels. dab: { i, rgb } held up in a bare place */
  draw(g, dab) {
    const P = this.P; g.drawImage(this.face, 0, 0, P.w, P.h);
    for (const s of this.spots) {
      if (!s.fill || s.wet) { g.drawImage(s.bare, s.x0, s.y0, s.w, s.h); if (dab && dab.i === s.i && !s.wet) this.hold(g, s, dab); }
      if (!s.fill) continue; if (!s.wet) { g.drawImage(s.fill, s.x0, s.y0, s.w, s.h); continue; }
      const q = s.part.getContext('2d'); q.globalCompositeOperation = 'copy'; q.drawImage(s.fill, 0, 0); q.globalCompositeOperation = 'destination-in'; q.drawImage(s.wet, 0, 0); g.drawImage(s.part, s.x0, s.y0, s.w, s.h);
    }
  }
  /** the dab of what is on the knife, laid in the middle of the bare place to be looked at */
  hold(g, s, dab) {
    const { L } = s, a = L.rx * 0.5, b = L.ry * 0.52, t = dab.t || 0; g.save(); g.translate(L.x, L.y); g.beginPath(); for (let i = 0; i <= 28; i++) { const q = i / 28 * 6.2832, r = 1 + 0.06 * Math.sin(q * 3 + s.i + 1) + 0.04 * Math.sin(q * 5 + s.i * 2); const x = Math.cos(q) * a * r, y = Math.sin(q) * b * r; i ? g.lineTo(x, y) : g.moveTo(x, y); } g.closePath();
    g.shadowColor = 'rgba(60,40,24,.4)'; g.shadowBlur = 5 * t; g.shadowOffsetY = 2; g.fillStyle = dab.css; g.fill(); g.restore();
  }
}
Panel.DEC = new Float32Array(256); for (let i = 0; i < 256; i++) Panel.DEC[i] = Paint.dec(i / 255);
Panel.ENC = new Uint8ClampedArray(4096); for (let i = 0; i < 4096; i++) Panel.ENC[i] = Math.round(255 * Paint.enc(i / 4095));

/** The window a picture is looked at through: it glides from the whole of it to one bare place and back. */
class Eye {
  constructor(canvas) { this.c = canvas; this.g = canvas.getContext('2d'); this.at = null; this.to = null; this.panel = null; this.dab = null; this.pad = 14; }
  size() { const r = this.c.getBoundingClientRect(), d = Math.min(2, window.devicePixelRatio || 1); this.w = r.width; this.h = r.height; this.d = d; const W = Math.round(r.width * d), H = Math.round(r.height * d); if (W && H && (this.c.width !== W || this.c.height !== H)) { this.c.width = W; this.c.height = H; } this.dirty = true; }
  whole() { const P = this.panel.P, top = this.top || 0; return { x: P.w / 2, y: P.h / 2 - top / 2 / Math.min((this.w - this.pad * 2) / P.w, (this.h - this.pad * 2 - top) / P.h), s: Math.min((this.w - this.pad * 2) / P.w, (this.h - this.pad * 2 - top) / P.h) }; }
  /** where to stand to look at one place: it takes about a third of the width, and the window stays on the picture */
  close(L) {
    const P = this.panel.P, top = this.top || 0, s = Math.max(this.whole().s * 1.5, Math.min(1.7, this.w * 0.4 / (2 * L.rx), (this.h - top) * 0.5 / (2 * L.ry))), keep = (v, low, high) => low > high ? (low + high) / 2 : Math.max(low, Math.min(high, v));
    return { x: keep(L.x, this.w / 2 / s, P.w - this.w / 2 / s), y: keep(L.y - top / 2 / s, (this.h / 2 - top) / s, P.h - this.h / 2 / s), s };
  }
  go(to, ms = 700) { this.size(); if (!this.at || !ms) { this.at = to; this.to = null; this.dirty = true; return; } this.from = this.at; this.to = to; this.t0 = performance.now(); this.ms = ms; this.dirty = true; }
  tick(now) {
    if (this.to) { const t = Math.min(1, (now - this.t0) / this.ms), e = t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2, a = this.from, b = this.to, s = Math.exp(Math.log(a.s) + (Math.log(b.s) - Math.log(a.s)) * e), u = Math.abs(b.s - a.s) < 1e-4 ? e : (1 / a.s - 1 / s) / (1 / a.s - 1 / b.s); this.at = { s, x: a.x + (b.x - a.x) * u, y: a.y + (b.y - a.y) * u }; this.dirty = true; if (t >= 1) { this.at = b; this.to = null; } }
    if (!this.dirty || !this.panel || !this.at || !this.w) return; this.dirty = false; const { g, d, at } = this, P = this.panel.P;
    g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, this.c.width, this.c.height); g.setTransform(at.s * d, 0, 0, at.s * d, (this.w / 2 - at.x * at.s) * d, (this.h / 2 - at.y * at.s) * d); g.imageSmoothingQuality = 'high';
    const a = this.inView(0, 0), b = this.inView(P.w, P.h); if (a.x > -6 || a.y > -6 || b.x < this.w + 6 || b.y < this.h + 6) { g.save(); g.shadowColor = 'rgba(40,24,12,.6)'; g.shadowBlur = 18 * d; g.shadowOffsetY = 7 * d; g.fillStyle = '#8b6a48'; g.fillRect(-5 / at.s, -5 / at.s, P.w + 10 / at.s, P.h + 10 / at.s); g.restore(); } this.panel.draw(g, this.dab);
  }
  /** a place on the screen as a place on the picture */
  over(cx, cy) { const r = this.c.getBoundingClientRect(); return { x: (cx - r.left - this.w / 2) / this.at.s + this.at.x, y: (cy - r.top - this.h / 2) / this.at.s + this.at.y }; }
  /** a place on the picture as one in the window */
  inView(x, y) { return { x: (x - this.at.x) * this.at.s + this.w / 2, y: (y - this.at.y) * this.at.s + this.h / 2 }; }
}

/** The colour a patch of a picture mostly is (linear light), how much of the patch is that colour, and how uneven it is.
 *  A line or a leaf across it does not count. The same reckoning as tools/measure.py. */
function mostly(g, k, L) {
  const x0 = Math.max(0, Math.floor((L.x - L.rx) * k)), y0 = Math.max(0, Math.floor((L.y - L.ry) * k)), w = Math.min(g.canvas.width, Math.ceil((L.x + L.rx) * k)) - x0, h = Math.min(g.canvas.height, Math.ceil((L.y + L.ry) * k)) - y0, d = g.getImageData(x0, y0, w, h).data, px = [], gap = Math.max(1, Math.round(Math.sqrt(w * h / 2500)));
  for (let y = 0; y < h; y += gap) for (let x = 0; x < w; x += gap) if ((((x + x0) / k - L.x) / L.rx) ** 2 + (((y + y0) / k - L.y) / L.ry) ** 2 <= 1) { const i = (y * w + x) * 4; px.push([d[i], d[i + 1], d[i + 2]]); }
  let c = [0, 1, 2].map(j => Panel.DEC[px.map(p => p[j]).sort((a, b) => a - b)[px.length >> 1]]), same = 0, sd = 0; const lin = px.map(p => [Panel.DEC[p[0]], Panel.DEC[p[1]], Panel.DEC[p[2]]]), oks = lin.map(Paint.ok);
  for (let n = 0; n < 3; n++) { const q = Paint.ok(c), s = [0, 0, 0]; let m = 0; oks.forEach((o, i) => { if (Math.hypot(o[0] - q[0], (o[1] - q[1]) * 1.6, (o[2] - q[2]) * 1.6) > 0.075) return; m++; for (let j = 0; j < 3; j++) s[j] += lin[i][j]; }); if (!m) break; c = s.map(v => v / m); same = m / px.length; }
  const q = Paint.ok(c); for (const o of oks) sd += (o[0] - q[0]) ** 2 + (o[1] - q[1]) ** 2 + (o[2] - q[2]) ** 2; return { light: c, hex: Paint.hex(c), same, sd: Math.sqrt(sd / oks.length) };
}
