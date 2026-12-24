look({
  key: 'stone', name: 'Stone', type: 'Stone',
  pal: ['#b3180f', '#c86a12', '#f2c62a', '#0f8a55', '#1236a8', '#a23fc8', '#eceae4'],
  ink: '#f8dc93', faint: '#dfc27e', back: '#2c1806', go: '#5b3a18', onGo: '#f3e2bd', edge: '#0b2a1f', sure: '#ff9d6b',
  glow: .018, lifted: .10, risen: .16,
  moves: Object.assign(Object.create(Moves), {
    slow: 1.1, shock: (k, x, y) => { const o = Math.sin(k * 9) * Math.pow(1 - k, 2) * .15; return [x * o, y * o, 0, 0, 0, 0]; },
    held(b, t, dt) { b.z = lerp(b.z, .20, 1 - Math.exp(-dt * 12)); b.q = Turn.unit(Turn.then(Turn.about(.5, .25, .8, dt * 1.1), b.q)); },
    settle(b, dx, dy) { let last = 0; Clock.run(520, (e, k) => { const o = Math.sin(k * 9) * .035 * Math.pow(1 - k, 2); b.dx = dx * o; b.dy = dy * o; Cast.roll(b, dx * (o - last), dy * (o - last)); last = o; }, { by: ease.line, own: true }).then(() => { b.dx = b.dy = 0; }); },
  }),
  /** light comes up in the cracks, the ball breaks, and its pieces go into the brass */
  gone(balls, piece, there) {
    const n = balls.length;
    return Promise.all(balls.map(async (b, i) => {
      await Clock.run(210, k => { b.fx = Math.max(.001, k); b.z = .06 * k; }, { wait: i * 48, own: true, by: ease.in }); b.fade = 0; Cast.loose.delete(b); Sound.hit('crack', { rate: .9 + i * .05, pan: Sound.side(Math.floor(b.x)) });
      const to = Band.spot(piece.from + (i + .5) / n * (piece.to - piece.from));
      for (let j = 0; j < 11; j++) { const a = j / 11 * TAU + Math.random(), v = 1.6 + Math.random() * 2.6, rr = Math.random() * .24, late = .24 + Math.random() * .1; Cast.bit({ x: b.x + Math.cos(a) * rr, y: b.y + Math.sin(a) * rr, vx: Math.cos(a) * v, vy: Math.sin(a) * v, r: .075 + Math.random() * .085, c: b.c, a: Math.random() * TAU, va: (Math.random() - .5) * 16, drag: 6, life: 620 + Math.random() * 120, go(q, dt) { const k = q.age / 1000 - late; if (k > 0) { const f = Math.min(1, dt * (3 + k * 46)); q.x += (to[0] - q.x) * f; q.y += (to[1] - q.y) * f; q.r *= 1 - Math.min(.5, dt * 3); } } }); }
      for (let j = 0; j < 4; j++) { const a = Math.random() * TAU; Cast.bit({ kind: 1, x: b.x, y: b.y, vx: Math.cos(a) * .8, vy: Math.sin(a) * .8, r: .42 + Math.random() * .2, c: b.c, life: 420, drag: 3 }); }
      await Clock.run(430, () => {}, { own: true }); there(i);
    }));
  },
  // stones struck with a mallet: a few high, uneven partials, short
  voice: {
    root: 440, wet: .34, note: { parts: [[1, .62, .26], [2.71, .30, .13], [5.15, .14, .07], [8.43, .06, .035]], knock: [.12, 3600, .006], long: 1.3 },
    touch: { hz: 1240, gain: .22, parts: [[1, .6, .018], [2.6, .3, .010], [4.7, .16, .006]], knock: [.35, 4200, .005] },
    land: { hz: 148, gain: .46, parts: [[1, .75, .060], [2.7, .34, .026], [7.9, .16, .012]], knock: [.4, 1900, .012] },
    crack: { hz: 760, gain: .26, parts: [[1, .3, .020], [2.3, .25, .012], [4.9, .2, .008]], knock: [.9, 5200, .018] },
    no: { hz: 104, gain: .42, parts: [[1, .8, .07], [2.4, .3, .04]], knock: [.25, 800, .02] },
  },
});
