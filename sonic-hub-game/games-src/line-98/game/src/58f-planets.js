look({
  key: 'planets', name: 'Planets', type: 'Planets',
  pal: ['#dc2412', '#f58a2c', '#ffcf4a', '#2fae4e', '#2a6bf0', '#b04cf0', '#dcdee2'],
  other: '"Trebuchet MS", "Segoe UI", system-ui, sans-serif', ink: '#dbe8ff', faint: '#a9c0e8', back: '#cfe0ff', go: '#cfe0ff', onGo: '#0a1226', edge: '#05070d', sure: '#ffb07a',
  glow: 0, quad: 2.1, lifted: .10, risen: .12, shadow: round(3), byLamp: [0, 0],
  moves: Object.assign(Object.create(Moves), {
    slow: 1.1,
    /** where so much falls in on itself, the others are drawn that way, and swing back */
    shock: (k, x, y) => { const o = -Math.sin(k * 8) * Math.pow(1 - k, 1.6) * .34; return [x * o, y * o, 0, 0, 0, 0]; },
    /** each stands nearly upright on its axis */
    rest(b) { const r = n => (Math.sin(b.seed * n) * 43758.5453) % 1; b.q = Turn.then(Turn.about(0, 0, 1, r(12.9) * .5), Turn.about(1, 0, 0, .28 + r(78.2) * .2)); },
    /** turned about its own axis */
    turn(b, a) { b.q = Turn.unit(Turn.then(b.q, Turn.about(0, 1, 0, a))); },
    held(b, t, dt) { b.z = lerp(b.z, .25, 1 - Math.exp(-dt * 12)); this.turn(b, dt * .9); },
    async go(b, way, step) {
      const line = wayLine(way), z = b.z; let passed = 0, dust = 0, was = 0;
      await Clock.run(this.ms(line.long), k => {
        const d = k * line.long; this.turn(b, (k - was) * 1.6); was = k; const p = line.at(d); b.x = p[0]; b.y = p[1]; b.z = z * Math.max(0, 1 - k * 2.2); const n = Math.floor(d + .5); while (passed < n) step(++passed);
        while (dust < d * 4) { const q = line.at(dust / 4); dust++; Cast.bit({ x: q[0] + (Math.random() - .5) * .22, y: q[1] + (Math.random() - .5) * .22, vx: (Math.random() - .5) * .35, vy: (Math.random() - .5) * .35, r: .05 + Math.random() * .10, c: b.c, life: 420 + Math.random() * 520, drag: .6 }); }
      }, { by: ease.both });
    },
    settle() {},
    refuse(b) { Clock.run(360, (e, k) => { b.dx = Math.sin(k * TAU * 2) * .06 * (1 - k); }, { by: ease.line, own: true }).then(() => { b.dx = 0; }); },
  }),
  /** they fall in on themselves one after another down the line, and what is left goes off to the rings */
  gone(balls, piece, there) {
    const n = balls.length;
    return Promise.all(balls.map(async (b, i) => {
      const out = Clock.run(640, k => { b.fx = Math.max(.001, k); }, { wait: i * 60, own: true, by: ease.line }).then(() => { b.fade = 0; Cast.loose.delete(b); }), to = Band.spot(piece.from + (i + .5) / n * (piece.to - piece.from)), at = [b.x, b.y];
      await Clock.run(230, () => {}, { wait: i * 60, own: true }); const mx = (at[0] + to[0]) / 2 + (to[1] - at[1]) * .16, my = (at[1] + to[1]) / 2 - (to[0] - at[0]) * .16, spot = k => [(1 - k) * (1 - k) * at[0] + 2 * k * (1 - k) * mx + k * k * to[0], (1 - k) * (1 - k) * at[1] + 2 * k * (1 - k) * my + k * k * to[1]];
      Cast.bit({ kind: 1, x: at[0], y: at[1], r: .26, c: b.c, drag: 0, life: 400, go(q) { const p = spot(ease.in(clamp(q.age / q.life))); q.x = p[0]; q.y = p[1]; if (Math.random() < .7) Cast.bits.push({ x: p[0], y: p[1], z: 0, vx: 0, vy: 0, vz: 0, r: .07 + Math.random() * .05, c: b.c, seed: Math.random(), age: 0, life: 260, a: 0, va: 0, drag: 1, fall: 0 }); } });
      await Clock.run(395, () => {}, { own: true }); there(i); await out;
    }));
  },
  // bells a long way off
  voice: {
    root: 261.63, wet: .85, loud: .95, note: { parts: [[1, .46, .85], [2.0, .22, .60], [2.98, .12, .38], [4.21, .09, .22], [5.43, .05, .12], [.5, .16, 1.0]], attack: .010, long: 3 },
    touch: { hz: 1570, gain: .12, parts: [[1, .5, .05], [2.76, .2, .03]], attack: .003 }, land: { hz: 65.4, gain: .32, parts: [[1, .8, .16], [2.01, .22, .09]], attack: .006 }, no: { hz: 55, gain: .36, parts: [[1, .7, .12], [1.06, .5, .12]], attack: .006 },
  },
});
