/* The balls as they are seen. Where they stand by the rules is the game's (80-game.js); where they are drawn, on their
   way there, is kept here. */
const SMALL = .135, FULL = .40, STILL = [0, 0, 0, 0, 0, 0];
let castSeed = 1;
function Ball(c, x, y, r = FULL, kind = 0) {
  const f = () => Math.random();
  return { c, x, y, z: 0, r, s: 1, q: Turn.any(f(), f(), f()), seed: (castSeed = (castSeed * 16807) % 2147483647) / 2147483647, glow: 0, fade: 1, pull: [0, 0], fx: 0, kind, dx: 0, dy: 0, push: null };
}
const Cast = {
  at: new Array(CELLS).fill(null),   // the ball on each square
  small: [null, null, null],         // the three to come, on their squares
  dish: [null, null, null],          // and in the dish
  loose: new Set(),                  // on their way out
  xy: at => [at % N + .5, Math.floor(at / N) + .5],

  bits: [],                          // chips, sparks and the like
  /** a bit let fly: where from, how fast (squares a second), how long it lasts (ms) */
  bit(o) { this.bits.push(Object.assign({ z: 0, vx: 0, vy: 0, vz: 0, r: .1, c: 0, seed: Math.random(), age: 0, life: 600, a: 0, va: 0, drag: 1.5, fall: 0 }, o)); Clock.wake(); },
  tick(dt) {
    if (!this.bits.length) return;
    this.bits = this.bits.filter(b => {
      b.age += dt * 1000; if (b.age >= b.life) return false; if (b.age < 0) return true; const k = Math.exp(-b.drag * dt); b.vx *= k; b.vy *= k; b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.va * dt;
      if (b.fall || b.vz) { b.vz -= b.fall * dt; b.z += b.vz * dt; if (b.z < 0) { b.z = 0; b.vz *= -.35; b.vx *= .6; b.vy *= .6; b.va *= .5; } } if (b.go) b.go(b, dt); return true;
    });
  },

  /** every ball laid anew: the look has changed. How the last one held a ball (lifted, squashed, leaning) is no way of this one's */
  relay() { for (const b of [...this.at, ...this.small, ...this.dish]) this.lay(this.ease(b)); },
  ease(b, l = Scene.look) { if (b && !b.busy) { b.pull = [0, 0]; if (b.s > 1 || Play.at(b)) b.s = 1; if (!l.lifted && !l.risen) b.z = 0; } return b; },
  clear() { this.at.fill(null); this.small = [null, null, null]; this.dish = [null, null, null]; this.loose.clear(); },
  /** a ball as it lies when it is put down: some looks have a side that shows */
  lay(b) { if (b && Play.mv.rest) Play.mv.rest(b); return b; },
  put(at, c) { const [x, y] = this.xy(at); return (this.at[at] = this.lay(Ball(c, x, y))); },

  /** Something big has gone off on these squares [[x, y], …]: every ball that is still on the board feels it, the near ones first and most. how: 0 to 1. This is kept for what
   *  is rare — at every line it would only be in the way. What a ball does then is its look's own (shock in its moves). */
  shock(from, how) {
    if (calm()) return;
    for (const b of this.at) {
      if (!b || b.busy) continue; let d = 99, x = 0, y = 0; for (const [fx, fy] of from) { const l = Math.hypot(b.x - fx, b.y - fy); if (l < d) { d = l; x = (b.x - fx) / (l || 1); y = (b.y - fy) / (l || 1); } }
      const a = how / (1 + d * .30), mine = {}; b.shaken = mine; Clock.run(560, (e, k) => { if (b.shaken === mine) b.push = k < 1 ? Play.mv.shock(k, x * a, y * a, a, b) : null; }, { by: ease.line, own: true, wait: 170 + d * 44 });
    }
  },

  /** writes every ball down for the graphics card */
  write() {
    const B = Scene.balls, all = [], T = View.tray, front = !Scene.back; let n = 0;
    if (front) for (const b of this.small) if (b) all.push(b);
    this.dish.forEach((b, i) => { if (b) { b.x = T.x + (i - 1) * T.gap; b.y = T.y; b.r = T.r; all.push(b); } });
    if (front) { for (const b of this.at) if (b) all.push(b); for (const b of this.loose) all.push(b); } else for (const b of Page.balls) all.push(b);
    all.sort((a, b) => a.z - b.z);
    for (const b of all) {
      if (n >= MOST) break; if (b.fade <= 0 || b.s <= 0) continue; const [x, y, z, px, py, glow] = b.push || STILL;
      B.set([b.x + b.dx + x, b.y + b.dy + y, b.z + z, b.r * b.s, b.c, b.seed, b.glow + glow, b.fade, b.q[0], b.q[1], b.q[2], b.q[3], b.pull[0] + px, b.pull[1] + py, b.fx, b.kind], n++ * PER);
    }
    Scene.count = n; let m = 0;
    if (front) for (const b of this.bits) { if (n + m >= MOST) break; const q = Math.sin(b.a / 2); B.set([b.x, b.y, b.z, b.r, b.c, b.seed, 0, b.fade === undefined ? 1 : b.fade, 0, 0, q, Math.cos(b.a / 2), b.px || 0, b.py || 0, clamp(b.age / b.life), b.kind || 0], (n + m++) * PER); }
    Scene.bits = m;
    const O = Scene.occData; for (let i = 0; i < CELLS; i++) { const b = this.at[i], still = b && Math.abs(b.x - (i % N + .5)) + Math.abs(b.y - (Math.floor(i / N) + .5)) < .02 && b.z < .02; O[i * 4] = b ? b.c + 1 : 0; O[i * 4 + 1] = still ? clamp(b.s * b.fade) * 255 : 0; O[i * 4 + 3] = 255; }
  },

  /** rolls a ball over (dx, dy), as far as it would turn on the table */
  roll(b, dx, dy, grip = 1) { const d = Math.hypot(dx, dy); if (d > 1e-5) b.q = Turn.unit(Turn.then(Turn.about(-dy, dx, 0, d / (b.r * b.s) * grip), b.q)); },
};

/** The way over these squares as a line with its corners taken round: { long, at(d): [x, y] } */
function wayLine(way) {
  const p = way.map(Cast.xy), pts = [p[0]]; const add = q => { const l = pts[pts.length - 1]; if (Math.hypot(q[0] - l[0], q[1] - l[1]) > 1e-4) pts.push(q); };
  for (let i = 1; i < p.length - 1; i++) {
    const a = p[i - 1], b = p[i], c = p[i + 1], turn = (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]);
    if (Math.abs(turn) < .1) { add(b); continue; }
    const s = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], e = [(b[0] + c[0]) / 2, (b[1] + c[1]) / 2];
    for (let k = 0; k <= 8; k++) { const t = k / 8, u = 1 - t; add([u * u * s[0] + 2 * u * t * b[0] + t * t * e[0], u * u * s[1] + 2 * u * t * b[1] + t * t * e[1]]); }
  }
  add(p[p.length - 1]);
  const far = [0]; for (let i = 1; i < pts.length; i++) far.push(far[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const long = far[far.length - 1];
  return { long, at(d) { d = clamp(d, 0, long); let i = 1; while (i < far.length - 1 && far[i] < d) i++; const t = (d - far[i - 1]) / Math.max(1e-6, far[i] - far[i - 1]), a = pts[i - 1], b = pts[i]; return [lerp(a[0], b[0], t), lerp(a[1], b[1], t)]; } };
}

/* How balls move unless their look says otherwise. */
const Moves = {
  /** How long a way of this many squares takes: far ones are quicker by the square. It is seen hundreds of times in a game, so it is short, and no look may be much slower than the others (slow: 1 is the usual). */
  slow: 1, ms(long) { return this.slow * Math.min(450, 115 + 48 * Math.pow(long, .82)); },
  /** while it is picked: held a little above its place, turning */
  held(b, t, dt) { b.z = lerp(b.z, .46 + .05 * Math.sin(t * 3.2), 1 - Math.exp(-dt * 16)); b.q = Turn.unit(Turn.then(Turn.about(.35, -.2, 1, dt * 1.5), b.q)); },
  /** let go of without being moved */
  drop(b) { const z = b.z; return Clock.run(170, k => { b.z = z * (1 - k); }, { by: ease.in, own: true }); },
  /** along the way to its new square */
  async go(b, way, step) {
    const line = wayLine(way), z = b.z; let last = [b.x, b.y], passed = 0;
    await Clock.run(this.ms(line.long), k => {
      const d = k * line.long, p = line.at(d); Cast.roll(b, p[0] - last[0], p[1] - last[1]); last = p; b.x = p[0]; b.y = p[1]; b.z = z * Math.max(0, 1 - k * 3.2);
      const n = Math.floor(d + .5); while (passed < n) step(++passed);
    }, { by: Moves.pace });
    b.x = last[0]; b.y = last[1]; b.z = 0;
  },
  pace: t => { const a = .22, v = 1 / (1 - a / 2 - .19); return t < a ? v * t * t / (2 * a) : t < .62 ? v * (t - a / 2) : v * (.62 - a / 2) + v * .19 * (1 - Math.pow(1 - (t - .62) / .38, 2)); },
  /** rocks in its cup before it is still */
  settle(b, dx, dy) { let last = 0; Clock.run(460, (e, k) => { const o = Math.sin(k * 16) * .055 * Math.pow(1 - k, 2); b.dx = dx * o; b.dy = dy * o; Cast.roll(b, dx * (o - last), dy * (o - last)); last = o; }, { by: ease.line, own: true }).then(() => { b.dx = b.dy = 0; }); },
  /** cannot get there: says no */
  refuse(b) { Clock.run(300, (e, k) => { b.dx = Math.sin(k * TAU * 2) * .07 * (1 - k); }, { by: ease.line, own: true }).then(() => { b.dx = 0; }); },
  /** a small one comes up to its full size */
  grow(b, wait) { const r = b.r; return Clock.run(220, k => { b.r = lerp(r, FULL, k); }, { by: ease.back, wait }); },
  /** taken off the board, k (0 to 1) of the way */
  leave(b, k) { b.s = 1 - k; b.z = k * .5; },
  /** Something big has gone off beside it (Cast.shock): what that adds to it at k (0 to 1) of the while it takes, as [x, y, z, pull x, pull y, glow]. x, y: the way it is pushed, a: how hard.
   *  A ball in a hollow rocks there. */
  shock: (k, x, y) => { const o = Math.sin(k * 13) * Math.pow(1 - k, 2) * .22; return [x * o, y * o, 0, 0, 0, 0]; },
};
