look({
  key: 'neon', name: 'Neon', type: 'Neon',
  pal: ['#ff0a24', '#ff8a0a', '#fff01a', '#12f05a', '#1f5bff', '#e01fff', '#e6f2ff'],
  other: '"Trebuchet MS", "Segoe UI", system-ui, sans-serif', ink: '#ffe3f6', faint: '#c9a4d6', back: '#ffe3f6', go: '#ff4fc3', onGo: '#1a0214', edge: '#0d0f16', sure: '#ff8a5c',
  glow: .42, glowQuad: 6.2, glowOn: 0, quad: 2.5, lifted: 0, risen: 0, shadow: round(1.8), byLamp: [0, 0],
  moves: Object.assign(Object.create(Moves), {
    /** the current it leaves behind runs out through the other tubes */
    shock: (k, x, y, a) => [0, 0, 0, 0, 0, Math.sin(Math.PI * k) * 2.4 * a],
    held(b, t, dt) { b.s = 1 + .035 * Math.sin(t * 9); },
    drop(b) { b.s = 1; },
    /** the ring opens where it faces the way out, its light runs along the way, and closes to a ring again at the end */
    async go(b, way, step) {
      const line = wayLine(way), R = FULL * .74, round = TAU * R, L = line.long, p0 = line.at(0), p1 = line.at(.3), q0 = line.at(L - .3), q1 = line.at(L), out = Math.atan2(p1[0] - p0[0], -(p1[1] - p0[1])) / TAU + .5, in_ = Math.atan2(q0[0] - q1[0], -(q0[1] - q1[1])) / TAU + .5; b.s = 1;
      const from = Math.min(R, L / 2), to = Math.max(from, L - R), whole = to - from, all = round + whole, home = [...p0], end = [...q1]; let passed = 0, there = false;
      const t = { c: b.c, half: FULL * .135 * 1.22, at: d => line.at(d), from: 0, to: 0 }; Band.trails.add(t); const ghost = Ball(b.c, end[0], end[1]); ghost.seed = b.seed; ghost.pull = [in_, 1]; Cast.loose.add(ghost); b.glow = .6;
      await Clock.run(this.ms(L) * 1.15, k => {
        // the light is one length of tube, as long as the ring is round: its head is at `head`, its tail one round behind
        const head = k * all, tail = head - round; b.pull = [out, clamp(head / round)]; t.from = from + clamp(tail, 0, whole); t.to = from + clamp(head, 0, whole); ghost.pull = [in_, 1 - clamp((head - whole) / round)];
        const n = Math.floor(k * L + .5); while (passed < n) step(++passed);
      }, { by: ease.both });
      Band.trails.delete(t); Cast.loose.delete(ghost); b.x = end[0]; b.y = end[1]; b.pull = [0, 0];
    },
    settle(b) { Clock.run(300, k => { b.glow = .6 * (1 - k); }, { own: true, by: ease.out }); },
    refuse(b) { Clock.run(360, (e, k) => { b.dx = Math.sin(k * TAU * 1.5) * .06 * (1 - k); }, { by: ease.line, own: true }).then(() => { b.dx = 0; }); },
    grow(b, wait) { b.r = FULL; b.pull = [Math.random(), 1]; return Clock.run(240, k => { b.pull = [b.pull[0], 1 - k]; b.glow = 1 - k; }, { by: ease.out, wait }).then(() => { b.pull = [0, 0]; b.glow = 0; }); },
  }),
  /** too much current: they flare, burn out one after another, and the light jumps to the tube round the board. The longer the line, the more of it (z: see flare in neon.glsl) */
  gone(balls, piece, there) {
    const n = balls.length, big = clamp((n - 5) / 4); for (const b of balls) b.z = big;
    return Promise.all(balls.map(async (b, i) => {
      const to = Band.spot(piece.from + (i + .5) / n * (piece.to - piece.from));
      const out = Clock.run(520, k => { b.fx = Math.max(.001, k); }, { wait: i * 44, own: true, by: ease.line }).then(() => { b.fade = 0; Cast.loose.delete(b); });
      await Clock.run(170, () => {}, { wait: i * 44, own: true });
      for (let j = 0; j < 9 + 9 * big; j++) { const a = Math.random() * TAU, v = 2.2 + Math.random() * (4.5 + 3 * big); Cast.bit({ x: b.x + Math.cos(a) * .3, y: b.y + Math.sin(a) * .3, vx: Math.cos(a) * v, vy: Math.sin(a) * v, r: .16 + Math.random() * .12, c: b.c, a: -a, drag: 4.5, life: 260 + Math.random() * 260 }); }
      const far = [to[0] - b.x, to[1] - b.y], at = [b.x, b.y]; Cast.bit({ x: b.x, y: b.y, r: .30, c: b.c, a: -Math.atan2(far[1], far[0]), drag: 0, life: 230, go(q) { const k = ease.in(q.age / q.life); q.x = at[0] + far[0] * k; q.y = at[1] + far[1] * k; } });
      await Clock.run(225, () => {}, { own: true }); there(i); await out;
    }));
  },
  // an electric piano, and the tick of a switch
  voice: {
    root: 329.63, wet: .48, loud: 1.05, note: { parts: [[1, .62, .46], [2.0, .16, .30], [3.0, .05, .16], [14.0, .055, .030], [1.004, .25, .5]], attack: .003, long: 1.8 },
    touch: { hz: 2900, gain: .12, parts: [[1, .5, .006], [1.5, .3, .005]], knock: [.6, 7000, .004] }, land: { hz: 82.4, gain: .30, parts: [[1, .7, .09], [2, .3, .06], [3, .16, .04], [5, .08, .03]], knock: [.12, 5000, .010] },
    no: { hz: 61.7, gain: .42, parts: [[1, .5, .08], [2, .35, .07], [3, .25, .06], [5, .16, .05], [7, .1, .04]] },
  },
});
