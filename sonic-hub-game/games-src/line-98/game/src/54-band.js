/** how far from the end of a piece its shape still follows from that end, in squares */
const NEAR = .6;
/* The band: every line a game takes is laid as a piece of its colour in the groove round the board, as long as its
   points. Half way round is what the player usually makes, all the way round is the best they ever made, and the light
   goes with it (20-day.js): the sun sets half way, and comes up again as the best is passed.

   On the back of the board the bands of the games played lie straight, one under another (75-back.js). */
const Band = {
  LONG: 2048, ROWS: 12, STEPS: 260, colours: null, data: null, pieces: [], goal: { usual: 50, best: 100 }, rows: [], free: null, trails: new Set(),
  open(gl) {
    this.data = new Uint8Array(this.LONG * this.ROWS * 4); this.colours = GLX.bytes(this.LONG, this.ROWS, this.data, false); this.buffer = gl.createBuffer(); return this;
  },
  /** how far round this many points are: .5 the usual, 1 the best, and on from there */
  far(points) { const { usual: u, best: b } = this.goal; return points <= u ? points / u * .5 : points <= b ? .5 + (points - u) / (b - u) * .5 : 1 + (points - b) / b; },
  /** what a player usually makes: the middle one of the last dozen games worth counting */
  usual(past, best) {
    const last = past.filter(g => g.s >= 20).slice(0, 12).map(g => g.s).sort((a, b) => a - b), mid = last.length ? last[last.length >> 1] : best * .5;
    return clamp(Math.round(mid), Math.min(20, best * .3), best * .62);
  },

  /** the way round, from the middle of the top and with the clock: n + 1 spots, each { x, y, nx, ny, a: the way it is heading } */
  round(n, l = Scene.look) {
    const V = View.rim, corner = l && l.corner !== undefined ? l.corner : V.corner, key = [n, V.out, V.m, corner].join(); if (this.kept && this.kept.key === key) return this.kept;
    const h = 4.5 + V.out, r = Math.max(.05, corner - (V.m - V.out)), s = h - r, q = Math.PI / 2 * r, all = 8 * s + 4 * q, out = [];
    for (let i = 0; i <= n; i++) {
      let a = i / n * all, x, y, nx, ny, k = 0, turn = 0;
      if (a < s) { x = a; y = -h; nx = 0; ny = -1; } else {
        a -= s; while (a > q + 2 * s && k < 3) { a -= q + 2 * s; k++; }
        if (a < q) { const t = a / r; turn = t; nx = Math.sin(t); ny = -Math.cos(t); x = s + nx * r; y = -s + ny * r; } else { turn = Math.PI / 2; x = h; y = -s + (a - q); nx = 1; ny = 0; }
        for (let j = 0; j < k; j++) { [x, y] = [-y, x]; [nx, ny] = [-ny, nx]; } turn += k * Math.PI / 2;
      }
      out.push({ x: x + 4.5, y: y + 4.5, nx, ny, a: turn });
    }
    out.long = all; out.key = key; return (this.kept = out);
  },
  /** where on the board this far round is */
  spot(t) { const p = this.round(this.STEPS), k = (t - Math.floor(t)) * this.STEPS, i = Math.floor(k), a = p[i], b = p[Math.min(this.STEPS, i + 1)]; return [lerp(a.x, b.x, k - i), lerp(a.y, b.y, k - i)]; },

  /** writes pieces [{ c, from, to, fresh }] (0 to 1 is the whole length) into a row of the colours; `long`: that length in squares */
  lay(row, pieces, long) {
    const d = this.data, L = this.LONG, k = long / L / NEAR * 255, base = row * L * 4; d.fill(0, base, base + L * 4);
    for (const p of pieces) {
      let a = p.from, b = p.to; if (a >= 1) { const w = Math.floor(a); a -= w; b -= w; }
      const from = a * L, to = b * L, f = clamp((p.fresh || 0) * 255, 0, 255);
      for (let i = Math.round(from), e = Math.max(Math.round(to), i + 1); i < e; i++) { const o = base + (i % L) * 4; d[o] = p.c + 1; d[o + 1] = clamp((i - from + .5) * k, 0, 255); d[o + 2] = clamp((to - i - .5) * k, 0, 255); d[o + 3] = f; }
    }
    this.stale = true;
  },
  /** the game's pieces, as far as they have come in */
  relay() {
    const out = []; let at = 0;
    for (const p of this.pieces) { const from = this.far(at); at += p.n; const to = this.far(at); if (p.grown > 0) out.push({ c: p.c, from, to: lerp(from, to, p.grown), fresh: p.fresh }); }
    this.lay(0, out, this.round(this.STEPS).long);
  },
  /** a new game's band, or one taken up again */
  start(pieces, goal) { this.goal = goal; this.pieces = pieces.map(p => ({ c: p.c, n: p.n, grown: 1, fresh: 0 })); this.relay(); },
  get points() { return this.pieces.reduce((n, p) => n + p.n, 0); },
  /** a new piece at the end: it comes in as the balls that make it arrive (56-gone.js) */
  add(c, n) { const from = this.far(this.points), p = { c, n, got: 0, grown: 0, fresh: 0, from, to: this.far(this.points + n) }; this.pieces.push(p); return p; },
  /** the points of what has arrived: the lines still on their way count as far as their balls have come in */
  get arrived() { return this.pieces.reduce((n, p) => n + p.n * (p.got === undefined ? 1 : p.got), 0); },
  grow(p, to) { const was = p.grown; if (this.pieces.includes(p)) Clock.run(140, k => { p.grown = lerp(was, to, k); p.fresh = 1; this.relay(); }, { own: true, by: ease.out }); },
  cool(p) { Clock.run(900, k => { p.fresh = 1 - k; this.relay(); }, { own: true, by: ease.out }); },
  /** A light that runs once round, over everything that was taken, and throws off what this look has for sparks: the best there ever was has been passed. It is the grandest thing
   *  in the game, comes once in one at most, and keeps to the rim: play can go on under it. The newest piece still glows from being laid */
  lap() {
    const all = this.pieces.slice(), last = all.length - 1; let at = 0; const mid = all.map(p => { const a = this.far(at); at += p.n; return (a + this.far(at)) / 2; }), end = this.far(at), SPARKS = 84; let sent = 0; if (calm()) { this.cool(all[last]); return null; }
    return Clock.run(1900, k => {
      const head = k * (end + .36) - .18;
      for (; sent < SPARKS && sent / SPARKS * end <= head; sent++) { const t = sent / SPARKS * end, [x, y] = this.spot(t), [u, v] = this.spot(t + .004), l = Math.hypot(u - x, v - y) || 1, dx = (u - x) / l, dy = (v - y) / l, i = mid.findIndex(m => m >= t), c = all[i < 0 ? last : i].c;
        for (let j = 0; j < 2; j++) { const out = .5 + Math.random() * 2.2, on = 1 + Math.random() * 2; Cast.bit({ x, y, vx: dy * out + dx * on, vy: -dx * out + dy * on, r: (.09 + Math.random() * .10) * (Scene.look.spark || 1), c, a: -Math.atan2(-dx * out + dy * on, dy * out + dx * on), drag: 2.6, life: 480 + Math.random() * 420 }); } }
      all.forEach((p, i) => { p.fresh = Math.max(Math.pow(clamp(1 - Math.abs(head - mid[i]) / .18), 1.5), i === last ? 1 - k * 2 : 0); });
      if (k >= 1) for (const p of all) p.fresh = 0; this.relay();
    }, { own: true, by: ease.line });
  },
  /** back to this many pieces */
  cut(n) { for (const p of this.pieces.splice(n)) Clock.run(1, () => {}); this.relay(); },

  /** points of a ribbon that runs through spots p(i) */
  ribbon(n, spot, half, u) {
    if (u.uHalf) GLX.gl.uniform1f(u.uHalf, half);
    const v = this.points_ || (this.points_ = new Float32Array((this.STEPS + 1) * 8)); let o = 0;
    for (let i = 0; i <= n; i++) { const p = spot(i); for (const s of [-1, 1]) { v[o++] = p.x + p.nx * s * half; v[o++] = p.y + p.ny * s * half; v[o++] = i / n; v[o++] = s; } }
    const gl = GLX.gl; gl.bindBuffer(gl.ARRAY_BUFFER, this.buffer); gl.bufferData(gl.ARRAY_BUFFER, v, gl.DYNAMIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 4, gl.FLOAT, false, 0, 0); gl.vertexAttribDivisor(0, 0);
    for (let i = 1; i < 4; i++) gl.disableVertexAttribArray(i);
  },
  put(u, row, long, laid, on, onBoard) { const gl = GLX.gl; if (row < 0) { gl.uniform4f(u.uPut, 0, 0, 1, 1); gl.uniform4f(u.uRow, row + .5, long, laid, on); gl.drawArrays(gl.TRIANGLE_STRIP, 0, (this.STEPS + 1) * 2); return; } gl.uniform4f(u.uPut, 0, 0, 1, onBoard ? 1 : 0); gl.uniform4f(u.uRow, (row + .5) / this.ROWS, long, laid, on); gl.drawArrays(gl.TRIANGLE_STRIP, 0, (this.STEPS + 1) * 2); },
  paint(u, l) {
    if (this.stale) { GLX.fill(this.colours, this.data); this.stale = false; }
    const n = this.STEPS, w = View.rim.half, ring = this.round(n, l);
    if (!Scene.back && !this.free && this.pieces.length) { this.ribbon(n, i => ring[i], w, u); this.put(u, 0, ring.long, 1, 1, true); }
    // a trail: a length of one colour that runs along a way (some looks move so): spots at(d), from, to (squares along it)
    if (!Scene.back) for (const t of this.trails) if (t.to - t.from > .01) { const long = t.to - t.from; this.ribbon(n, i => { const d = t.from + long * i / n, a = t.at(d - .02), b = t.at(d + .02), l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, p = t.at(d); return { x: p[0], y: p[1], nx: -(b[1] - a[1]) / l, ny: (b[0] - a[0]) / l }; }, t.half, u); this.put(u, -t.c - 1.5, long, 1, 1, true); }
    if (Scene.back) for (const r of this.rows) if (r.on > 0) { this.ribbon(n, i => ({ x: lerp(r.x0, r.x1, i / n), y: r.y, nx: 0, ny: -1 }), r.half, u); this.put(u, r.row, r.x1 - r.x0, 1, r.on, true); }
    if (this.free) { const f = this.free, pts = this.unrolled(f.k, f); this.ribbon(n, i => pts[i], lerp(w * (1 + f.lift * .25), f.half, f.k), u); this.put(u, 0, lerp(ring.long, f.x1 - f.x0, f.k), 1, 1, false); }
  },
  /** the ring let go of and pulled straight: 0 round the board, 1 lying from (x0, y) to (x1, y) */
  unrolled(k, f) {
    const n = this.STEPS, ring = this.round(n), long = lerp(ring.long, f.x1 - f.x0, k), out = []; let x = lerp(ring[0].x, f.x0, k), y = lerp(ring[0].y - f.lift * .18, f.y, k);
    for (let i = 0; i <= n; i++) { const a = ring[i].a * (1 - k); out.push({ x, y, nx: Math.sin(a), ny: -Math.cos(a) }); x += Math.cos(a) * long / n; y += Math.sin(a) * long / n; }
    return out;
  },
};
