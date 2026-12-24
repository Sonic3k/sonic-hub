look({
  key: 'ink', name: 'Ink', type: 'Ink',
  pal: ['#cc0022', '#ff8a00', '#ffe100', '#00a24a', '#0a3fd6', '#b414cc', '#0b0c10'],
  other: '"Segoe Print", "Bradley Hand", "Comic Sans MS", cursive', ink: '#152a63', faint: '#3b5091', back: '#0e2463', go: '#0e2463', onGo: '#f4f5f2', edge: '#dcdcd5', sure: '#c3121e', plus: 'dark',
  glow: 0, quad: 1.42, lifted: 0, risen: 0, spark: .62, byLamp: [1.2, 1.55], shadow: L => { const s = bySun(L), far = Math.min(s.far * .55, 1.6); return Object.assign(s, { on: Math.max(1.95, .45 * far + (1 + .45 * far) * (1.15 + .1 * far) + .1), off: 0 }); },
  moves: Object.assign(Object.create(Moves), {
    /** the ring that a drop makes in water runs out through the others */
    shock: (k, x, y) => { const o = Math.sin(k * 16) * Math.pow(1 - k, 1.6) * 1.1; return [0, 0, 0, x * o, y * o, 0]; },
    /** it quivers, and leans the way it is about to go */
    held(b, t, dt) { const w = Play.way, to = w ? [Math.sign(w[1] % N - w[0] % N) * .30, Math.sign(Math.floor(w[1] / N) - Math.floor(w[0] / N)) * .30] : [0, 0], k = 1 - Math.exp(-dt * 11); b.pull = [lerp(b.pull[0], to[0], k), lerp(b.pull[1], to[1], k)]; },
    drop(b) { const p = b.pull; Clock.run(200, k => { b.pull = [p[0] * (1 - k), p[1] * (1 - k)]; }, { own: true }); },
    async go(b, way, step) {
      const line = wayLine(way); let last = line.at(0), passed = 0, v = b.pull;
      await Clock.run(this.ms(line.long), k => { const p = line.at(k * line.long), n = Math.floor(k * line.long + .5); v = [lerp(v[0], clamp((p[0] - last[0]) * 3.4, -.85, .85), .4), lerp(v[1], clamp((p[1] - last[1]) * 3.4, -.85, .85), .4)]; b.pull = v; last = p; b.x = p[0]; b.y = p[1]; while (passed < n) step(++passed); }, { by: Moves.pace });
    },
    settle(b, dx, dy) { const p = b.pull; Clock.run(620, (e, k) => { const o = Math.cos(k * 19) * Math.pow(1 - k, 2.4) * .42; b.pull = [lerp(p[0], dx * o, Math.min(1, k * 8)), lerp(p[1], dy * o, Math.min(1, k * 8))]; }, { by: ease.line, own: true }).then(() => { b.pull = [0, 0]; }); },
    refuse(b) { Clock.run(420, (e, k) => { b.pull = [Math.sin(k * TAU * 2.5) * .4 * (1 - k), 0]; }, { by: ease.line, own: true }).then(() => { b.pull = [0, 0]; }); },
    grow(b, wait) { const r = b.r; return Clock.run(280, k => { b.r = lerp(r, FULL, k); }, { by: ease.spring, wait }).then(() => { b.r = FULL; }); },
  }),
  /** let go into the water: each opens into a cloud, and the colour runs down the gutter */
  gone(balls, piece, there) {
    return Promise.all(balls.map(async (b, i) => {
      const done = Clock.run(620, (k, t) => { b.fx = Math.max(.001, k); b.s = 1 + 1.75 * k; }, { wait: i * 46, own: true, by: ease.out }).then(() => { b.fade = 0; Cast.loose.delete(b); });
      await Clock.run(250, () => {}, { wait: i * 46, own: true }); there(i); await done;
    }));
  },
  // drops falling into water: a round note that bends up as it closes
  voice: {
    root: 392, wet: .42, note: { parts: [[1, .8, .16], [2.01, .12, .08], [3.02, .05, .05]], bend: -.42, attack: .004, long: 1.2 },
    touch: { hz: 900, gain: .20, parts: [[1, .8, .030], [1.9, .2, .014]], bend: -.55 }, land: { hz: 340, gain: .36, parts: [[1, .9, .060], [2.1, .25, .025]], bend: -.50, knock: [.05, 1400, .02] },
    no: { hz: 150, gain: .36, parts: [[1, .9, .08]], bend: .35 },
  },
});
