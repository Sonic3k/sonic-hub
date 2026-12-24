/* A ball with its number on it: as it comes to rest the number turns up. */
const faceUp = {
  /** what has to be added to a turn so that one of its two faces looks (nearly) at the eye */
  mend(q, lean) { const m = 2 * (q[0] * q[2] + q[1] * q[3]), k = 2 * (q[1] * q[2] - q[0] * q[3]), z = 1 - 2 * (q[0] * q[0] + q[1] * q[1]), s = z < 0 ? -1 : 1, a = Math.acos(clamp(z * s, -1, 1)), over = a - lean; if (over <= 0) return Turn.none(); return Turn.about(k * s, -m * s, 0, over); },
};
look({
  key: 'billiards', name: 'Billiards', type: 'Billiards',
  pal: ['#b30014', '#ff8406', '#fbd21c', '#0f9a4a', '#0d3f9e', '#8a2fb4', '#f1ecdf'],
  ink: '#f1dfb4', faint: '#dfc597', back: '#f1dfb4', go: '#f1dfb4', onGo: '#3a1009', edge: '#4a2c17', sure: '#ffb27a',
  glow: .05, shadow: L => { const s = bySun(L); return Object.assign(s, { back: 3.2, side: 3.2, on: Math.max(3.2, .8 * s.far + 1.25), far: s.far * .5 }); }, byLamp: [0, 0], quad: 1.2, lifted: .10, risen: .16,
  moves: Object.assign(Object.create(Moves), {
    ms: long => Math.min(640, 170 + 62 * Math.pow(long, .84)),
    rest(b) { b.q = Turn.unit(Turn.then(faceUp.mend(b.q, .62), b.q)); },
    held(b, t, dt) { b.z = lerp(b.z, .22, 1 - Math.exp(-dt * 16)); b.q = Turn.unit(Turn.then(Turn.about(0, 0, 1, dt * 7), b.q)); const m = faceUp.mend(b.q, .35); b.q = Turn.unit(Turn.then(Turn.between(Turn.none(), m, 1 - Math.exp(-dt * 8)), b.q)); },
    async go(b, way, step) {
      const line = wayLine(way), z = b.z, all = Ball(0, 0, 0); all.q = b.q; let q = [line.at(0)[0], line.at(0)[1]]; for (let i = 1; i <= 60; i++) { const p = line.at(line.long * i / 60); Cast.roll(all, p[0] - q[0], p[1] - q[1]); q = p; }
      const mend = faceUp.mend(all.q, .5); let last = [b.x, b.y], raw = b.q, passed = 0;
      await Clock.run(this.ms(line.long), k => {
        const p = line.at(k * line.long), was = b.q; b.q = raw; Cast.roll(b, p[0] - last[0], p[1] - last[1]); raw = b.q; b.q = Turn.unit(Turn.then(Turn.between(Turn.none(), mend, k * k), raw)); last = p; b.x = p[0]; b.y = p[1]; b.z = z * Math.max(0, 1 - k * 4);
        const n = Math.floor(k * line.long + .5); while (passed < n) step(++passed);
      }, { by: t => 1 - Math.pow(1 - t, 1.75) });
      b.z = 0;
    },
    settle() {},
  }),
  /** a pocket opens under each ball; they run back under the table and drop into the trough one by one */
  gone(balls, piece, there) {
    return Promise.all(balls.map(async (b, i) => {
      await Clock.run(330, k => { b.fx = Math.max(.001, k); }, { wait: 30 + i * 55, own: true, by: ease.line }); b.fade = 0; Cast.loose.delete(b); Sound.hit('pocket', { pan: Sound.side(Math.floor(b.x)) });
      await Clock.run(260 + i * 25, () => {}, { own: true }); there(i);
    }));
  },
  // phenolic balls: dry and hard; brushed notes under them, as from a piano at the far end of the room
  voice: {
    root: 293.66, wet: .30, loud: 1.15, note: { parts: [[1, .60, .34], [2.0, .26, .20], [3.01, .13, .12], [4.03, .07, .07], [6.1, .03, .04]], knock: [.06, 1800, .010], attack: .003, long: 1.5 },
    touch: { hz: 2150, gain: .24, parts: [[1, .6, .010], [1.62, .4, .008], [2.75, .22, .005]], knock: [.5, 5200, .003] },
    land: { hz: 1650, gain: .22, parts: [[1, .5, .012], [1.7, .3, .008], [.11, .7, .045]], knock: [.4, 3800, .005] },
    pocket: { hz: 92, gain: .5, parts: [[1, .8, .075], [2.1, .3, .04]], knock: [.35, 700, .030] },
    no: { hz: 110, gain: .42, parts: [[1, .8, .07], [2.2, .3, .04]], knock: [.25, 800, .02] },
  },
});
