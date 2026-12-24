/* Where everything is. The board is as large as the window lets it be; what is written goes beside it on a wide window
   and above and below it on a tall one. Lengths are CSS pixels here, squares of the board where it says so. */
const View = {
  w: 0, h: 0, dots: 1, cell: 0, x: 0, y: 0, wide: true, rim: null, tray: null,
  /** quality: 1, or less when the graphics card cannot keep up */
  quality: 1,
  measure(w, h, safe = { t: 0, b: 0, l: 0, r: 0 }) {
    this.w = w; this.h = h; const dpr = window.devicePixelRatio || 1, area = w * h;
    this.dots = Math.min(dpr, 2, Math.max(1, Math.sqrt(4.2e6 / area))) * this.quality;
    this.wide = w > h * 1.12;
    const m = this.wide ? .62 : .46;
    this.rim = { m, out: m * .44, half: m * .19, corner: this.wide ? .62 : .5 };
    const across = 9 + 2 * m;
    if (this.wide) {
      const pad = clamp(h * .032, 8, 30); this.cell = Math.min((h - 2 * pad) / across, w / (across + 7.4));
      this.x = Math.round(w / 2 - 4.5 * this.cell); this.y = Math.round(h / 2 - 4.5 * this.cell);
      this.tray = { x: 9 + m + .60 + 1.36, y: .32, hx: 1.36, hy: .54, gap: .86, r: .36 };
    } else {
      const pad = 5; this.cell = Math.min((w - 2 * pad - safe.l - safe.r) / across, (h - safe.t - safe.b - 74) / (across + 2.85));
      const board = across * this.cell, top = Math.max(60, this.cell * 1.72), rest = h - safe.t - safe.b - board - top, foot = 70 + this.cell * 1.1, air = Math.max(0, rest - foot);
      this.x = Math.round(w / 2 - 4.5 * this.cell); this.y = Math.round(safe.t + air * .5 + top + m * this.cell);
      this.tray = { x: 9 + m - 1.55, y: -m - top / this.cell / 2 - .02, hx: 1.42, hy: .58, gap: .90, r: .38 };
    }
    return this;
  },
  /** a place on the window, in squares of the board */
  toBoard(x, y) { return [(x - this.x) / this.cell, (y - this.y) / this.cell]; },
  /** the square under a place on the window, or -1 */
  square(x, y) { const [a, b] = this.toBoard(x, y); return a >= 0 && b >= 0 && a < 9 && b < 9 ? Math.floor(b) * 9 + Math.floor(a) : -1; },
  toWindow(a, b) { return [this.x + a * this.cell, this.y + b * this.cell]; },
};
