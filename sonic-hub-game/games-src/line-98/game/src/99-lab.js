/* ?lab: the page moves only when told to, so it can be looked at one picture at a time (tools/). */
if (LAB) {
  const rnd = Lines.seeded(+QUERY.get('seed') || 5);
  window.Lab = {
    App, Play, Scene, Cast, Clock, View, Band, Page, Keep, Way, Lines, LOOKS, GLX, Paint, Hud, Hands,
    /** lets ms go by in steps, as pictures would come */
    async pass(ms, by = 16) { for (let t = 0; t < ms; t += by) { App.step(by, false); await null; await null; await null; await new Promise(r => setTimeout(r, 0)); } App.step(0); GLX.gl.finish(); },
    draw() { App.step(0); GLX.gl.finish(); },
    /** a game as a picture: rows of nine, '.' empty, 0-6 a colour */
    game(rows, { next = [[0, 0], [1, 1], [2, 2]], score = 0, pieces = '', usual = 60, best = 140 } = {}) { Keep.d.game = { b: rows.join('').replace(/ /g, ''), n: next, h: 1, s: score, m: 40, p: pieces, g: [usual, best], t: 1, k: null }; Play.begin(Keep.d.game); },
    some(n, seed = 5) { const r = Lines.seeded(seed), b = new Array(81).fill('.'); for (let i = 0; i < n; i++) { let at; do at = r(81); while (b[at] !== '.'); b[at] = i % 7; } return Array.from({ length: 9 }, (_, y) => b.slice(y * 9, y * 9 + 9).join('')); },
    /** a board with only the first `free` squares free and no line on it */
    full(free = 3, seed = 3) { const r = Lines.seeded(seed), b = []; for (let i = 0; i < 81; i++) b.push(i < free ? '.' : String((i % 9 + 2 * Math.floor(i / 9) + (r(5) === 0 ? 3 : 0)) % 7)); return Array.from({ length: 9 }, (_, y) => b.slice(y * 9, y * 9 + 9).join('')); },
    band(points, seed = 7) { const r = Lines.seeded(seed), out = []; let at = 0; while (at < points) { const k = [5, 5, 5, 5, 6, 5, 7, 5, 6][r(9)], p = { c: r(7), k, n: Lines.points(k) }; if (at + p.n > points + 4) { if (points - at < 5) break; continue; } out.push(p); at += p.n; } return { pieces: Pieces.pack(out), score: at }; },
  };
}
