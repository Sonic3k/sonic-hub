/* As the first program moved: a ball jumps on the spot while it is picked, goes from square to square, and is gone in five
   pictures. Nothing is smoothed. */
look({
  key: '98', name: '98', glsl: 'pixel', type: 'Pixel',
  pal: ['#ff0000', '#cc6600', '#ffff00', '#00cc00', '#0000ff', '#ff00ff', '#00ffff'],
  other: '"MS Sans Serif", Tahoma, Verdana, sans-serif', ink: '#ffffff', faint: '#ccffff', back: '#000000', go: '#c0c0c0', onGo: '#000000', edge: '#008080', sure: '#ffff66',
  glow: 0, air: false, corner: 0, quad: 1.7, shadow: round(1.45), byLamp: [0, 0], lifted: 0, risen: 0,
  moves: Object.assign(Object.create(Moves), {
    held(b, t) { const f = Math.floor(t * 14) % 8, up = [0, .10, .24, .32, .32, .24, .10, 0][f]; b.z = up; b.pull = [f === 0 || f === 7 ? .22 : 0, 0]; },
    drop(b) { b.z = 0; b.pull = [0, 0]; return Promise.resolve(); },
    async go(b, way, step) { b.z = 0; b.pull = [0, 0]; const n = way.length - 1; let last = 0; await Clock.run(Math.min(450, 40 * n + 50), k => { const i = Math.min(n, Math.round(k * n)); while (last < i) step(++last); [b.x, b.y] = Cast.xy(way[i]); }, { by: ease.line }); },
    /** one jump, all of them, in five pictures */
    shock: (k, x, y, a) => [0, 0, [.10, .24, .32, .24, .10, 0, 0, 0][Math.min(7, Math.floor(k * 8))] * (a > .25 ? 1 : .4), 0, 0, 0],
    settle() {}, refuse(b) { Clock.run(200, (e, k) => { b.dx = k < 1 ? (Math.floor(k * 6) % 2 ? .06 : -.06) : 0; }, { by: ease.line, own: true }).then(() => { b.dx = 0; }); },
    grow(b, wait) { const r = b.r; return Clock.run(200, k => { b.r = lerp(r, FULL, Math.round(k * 4) / 4); }, { by: ease.line, wait }); },
  }),
  gone(balls, piece, there) {
    return Promise.all(balls.map(async (b, i) => {
      await Clock.run(300, k => { b.fx = Math.max(.001, k); }, { own: true, by: ease.line, wait: 60 }); b.fade = 0; Cast.loose.delete(b);
      for (let j = 0; j < 6; j++) { const a = Math.random() * TAU, v = 1 + Math.random() * 2.4; Cast.bit({ x: b.x + Math.cos(a) * .3, y: b.y + Math.sin(a) * .3, vx: Math.cos(a) * v, vy: Math.sin(a) * v, r: .05, c: b.c, drag: 3, life: 260 + Math.random() * 200 }); }
      await Clock.run(1, () => {}, { own: true, wait: i * 55 }); there(i);
    }));
  },
  // the speaker of the machine: square waves, dry
  voice: {
    root: 523.25, wet: 0, loud: 2.4, note: { parts: [[1, .50, .070], [3, .167, .070], [5, .10, .060], [7, .071, .050], [9, .055, .040]], attack: .001, long: .4 },
    touch: { hz: 880, gain: .44, parts: [[1, .5, .012], [3, .17, .012], [5, .1, .010]], attack: .001 }, land: { hz: 220, gain: .56, parts: [[1, .5, .020], [3, .17, .020], [5, .1, .015]], attack: .001 },
    no: { hz: 110, gain: .60, parts: [[1, .5, .05], [3, .17, .05], [5, .1, .05], [7, .07, .04]], attack: .001 },
  },
});
