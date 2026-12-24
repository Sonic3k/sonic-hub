/* What becomes of a line once it is taken: its balls go to the end of the band and are laid into it. A look may have
   its own way of doing that (gone in its look({...})); each is given the balls, the piece they are to make, and what to
   call as each of them gets there. */
const Gone = {
  /** up over the others and down into the groove */
  fly(balls, piece, there) {
    const n = balls.length;
    return Promise.all(balls.map(async (b, i) => {
      await Clock.run(130, k => { b.glow = k; b.z = .5 * k; }, { wait: i * 42, by: ease.out, own: true });
      const from = [b.x, b.y], to = Band.spot(piece.from + (i + .5) / n * (piece.to - piece.from)), far = Math.hypot(to[0] - from[0], to[1] - from[1]), side = to[0] - from[0] > 0 === to[1] - from[1] > 0 ? .13 : -.13; let last = from;
      await Clock.run(250 + far * 34, (k, t) => {
        const bow = Math.sin(Math.PI * k) * far * side, x = lerp(from[0], to[0], k) - (to[1] - from[1]) / (far || 1) * bow, y = lerp(from[1], to[1], k) + (to[0] - from[0]) / (far || 1) * bow;
        Cast.roll(b, x - last[0], y - last[1]); last = [x, y]; b.x = x; b.y = y; b.z = .5 * (1 - k) + Math.sin(Math.PI * k) * .75; b.r = lerp(FULL, View.rim.half * 1.05, k * k); b.glow = 1 - .4 * k;
      }, { by: ease.both, own: true });
      b.fade = 0; Cast.loose.delete(b); there(i);
    }));
  },
};
