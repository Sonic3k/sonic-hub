look({
  key: 'wool', name: 'Wool', type: 'Wool',
  pal: ['#bf1228', '#ff8522', '#f9d436', '#3f9a4c', '#2d5fc4', '#a84cc8', '#f7f1e6'],
  other: '"Trebuchet MS", "Segoe UI", system-ui, sans-serif', ink: '#0b2b2f', faint: '#1c484c', back: '#47121d', go: '#8a2b3a', onGo: '#fff3e2', edge: '#a9c9c5', sure: '#a3122a',
  glow: .02, quad: 1.36, lifted: .24, risen: .55, spark: 1.9,
  moves: Object.assign(Object.create(Moves), {
    slow: 1.06,
    /** (its threads would flicker if it shrank away as the others do) */
    leave(b, k) { b.fade = 1 - k; b.s = 1 - .25 * k; b.z = k * .5; },
    /** they jump for joy */
    shock: (k, x, y, a) => { const h = k < .62 ? k / .62 : (k - .62) / .38; return [0, 0, 4 * h * (1 - h) * (k < .62 ? .62 : .2) * a, 0, 0, 0]; },
    /** it cannot keep still: up and down, flat as it lands */
    held(b, t, dt) { const k = (t * 1.9) % 1, up = 4 * k * (1 - k); b.z = lerp(b.z, up * .62, 1 - Math.exp(-dt * 26)); const sq = k < .12 || k > .88 ? .5 : -.18 * up; b.pull = [lerp(b.pull[0], Math.max(0, sq), 1 - Math.exp(-dt * 26)), 0]; b.s = 1 + Math.min(0, sq) * -.06; },
    drop(b) { const z = b.z; Clock.run(150, k => { b.z = z * (1 - k); b.pull = [0, 0]; b.s = 1; }, { own: true, by: ease.in }); },
    /** in hops, one to a square or two */
    async go(b, way, step) {
      const line = wayLine(way), hops = Math.max(1, Math.round(line.long / (line.long > 8 ? 2.2 : 1.35))), z = b.z; let last = [b.x, b.y], passed = 0; b.s = 1;
      await Clock.run(this.ms(line.long), k => {
        const d = k * line.long, p = line.at(d), h = (k * hops) % 1, up = 4 * h * (1 - h), dx = p[0] - last[0], dy = p[1] - last[1], l = Math.hypot(dx, dy); Cast.roll(b, dx, dy, .8); last = p; b.x = p[0]; b.y = p[1]; b.z = Math.max(z * (1 - k * 6), up * .55);
        const e = up > .3 ? .42 : -.0; b.pull = l > 1e-5 ? [lerp(b.pull[0], dx / l * e, .35), lerp(b.pull[1], dy / l * e, .35)] : b.pull; const n = Math.floor(d + .5); while (passed < n) step(++passed);
      }, { by: t => .5 * t + .5 * Moves.pace(t) }); b.z = 0;
    },
    settle(b, dx, dy) { Clock.run(420, (e, k) => { const o = Math.cos(k * 17) * Math.pow(1 - k, 2); b.pull = [-dy * o * .5, dx * o * .5]; b.s = 1 - .05 * o; }, { by: ease.line, own: true }).then(() => { b.pull = [0, 0]; b.s = 1; }); },
    refuse(b) { Clock.run(340, (e, k) => { b.dx = Math.sin(k * TAU * 2) * .08 * (1 - k); }, { by: ease.line, own: true }).then(() => { b.dx = 0; }); },
    grow(b, wait) { const r = b.r; return Clock.run(280, k => { b.r = lerp(r, FULL, k); }, { by: ease.spring, wait }).then(() => { b.r = FULL; }); },
  }),
  /** each comes undone: its thread is pulled away to the edge and wound on there, and a little fluff is left in the air */
  gone(balls, piece, there) {
    const n = balls.length;
    return Promise.all(balls.map(async (b, i) => {
      const to = Band.spot(piece.from + (i + .5) / n * (piece.to - piece.from)), at = [b.x, b.y], far = Math.hypot(to[0] - at[0], to[1] - at[1]), nx = -(to[1] - at[1]) / (far || 1), ny = (to[0] - at[0]) / (far || 1), ph = Math.random() * 6; let slack = .30;
      const t = { c: b.c, half: .040, from: 0, to: 0, at: d => { const k = clamp(d / far), w = Math.sin(k * (4 + far * 1.1) + ph) * slack * Math.sin(Math.PI * k); return [lerp(at[0], to[0], k) + nx * w, lerp(at[1], to[1], k) + ny * w]; } };
      Band.trails.add(t); await Clock.run(150, k => { t.to = far * k; }, { wait: i * 46, own: true, by: ease.out });
      for (let j = 0; j < 4; j++) { const a = Math.random() * TAU; Cast.bit({ x: b.x + Math.cos(a) * .2, y: b.y + Math.sin(a) * .2, vx: Math.cos(a) * (.7 + Math.random()), vy: Math.sin(a) * (.7 + Math.random()) - .3, r: .15 + Math.random() * .10, c: b.c, a: Math.random() * 6, va: (Math.random() - .5) * 5, drag: 2.4, life: 700 + Math.random() * 500 }); }
      await Clock.run(260, k => { b.s = 1 - .82 * k; b.q = Turn.unit(Turn.then(Turn.about(0, 0, 1, .32), b.q)); slack = .30 * (1 - k); }, { own: true, by: ease.in }); b.fade = 0; Cast.loose.delete(b); there(i);
      await Clock.run(120, k => { t.from = far * k; }, { own: true, by: ease.in }); Band.trails.delete(t);
    }));
  },
  // a thumb piano under a blanket
  voice: {
    root: 349.23, wet: .22, note: { parts: [[1, .85, .22], [2.76, .10, .05], [5.4, .05, .025]], knock: [.10, 900, .012], attack: .004, long: 1.2 },
    touch: { hz: 210, gain: .26, parts: [[1, .7, .030]], knock: [.35, 1100, .018] }, land: { hz: 116, gain: .5, parts: [[1, .85, .055], [1.9, .2, .02]], knock: [.30, 700, .030] }, no: { hz: 98, gain: .42, parts: [[1, .8, .08]], knock: [.2, 500, .03] },
  },
});
