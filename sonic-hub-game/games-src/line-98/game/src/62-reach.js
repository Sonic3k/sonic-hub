/* Where a picked ball can go. The free squares it can get to light up from the ball outwards, round whatever is in the
   way, so the picture is the very search the game makes. */
const Way = {
  /** how far every square is from `from` over free squares (from itself is 1; 0: it cannot be got to) */
  from(s, from) {
    const d = new Int16Array(CELLS), q = [from]; d[from] = 1;
    for (let i = 0; i < q.length; i++) { const at = q[i], x = at % N; for (const [ok, to] of [[at >= N, at - N], [at < CELLS - N, at + N], [x > 0, at - 1], [x < N - 1, at + 1]]) if (ok && !d[to] && s.board[to] < 0) { d[to] = d[at] + 1; q.push(to); } }
    return d;
  },
  show(s, from, colour) {
    const d = this.from(s, from), R = Scene.reachData; for (let i = 0; i < CELLS; i++) { R[i * 4] = d[i]; R[i * 4 + 1] = R[i * 4 + 2] = R[i * 4 + 3] = 0; }
    const p = Scene.pick; p.run = 0; p.colour = colour; p.live = true; p.to = 1;
  },
  hide() { const p = Scene.pick; p.live = false; p.to = 0; this.line(null); },
  /** the way that would be taken, over the squares it goes */
  line(way) { const R = Scene.reachData; for (let i = 0; i < CELLS; i++) R[i * 4 + 1] = R[i * 4 + 2] = 0; if (way) way.forEach((at, i) => { R[at * 4 + 1] = i + 1; if (i === way.length - 1) R[at * 4 + 2] = 255; }); Clock.wake(); },
  /** once more from the start: it was asked for a square that cannot be got to */
  again() { Scene.pick.run = 0; },
  tick(dt) { const p = Scene.pick; if (p.live || p.on > .003) { p.run += dt * (14 + p.run * 1.3); p.on = lerp(p.on, p.to || 0, 1 - Math.exp(-dt * (p.to ? 20 : 13))); if (!p.to && p.on < .004) p.on = 0; } },
};
