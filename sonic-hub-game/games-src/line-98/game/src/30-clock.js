/* Movement. Everything that moves does so by Clock.run, which counts the game's own time: it can be hurried along when
   the player is already on the next move (hurry; what is its own runs on as before), or all of it when the end of a
   game is cut short (rush), and stands still while the page is hidden. */
const Clock = {
  now: 0, hurry: 1, rush: 0, jobs: [],
  /** calls fn(0 … 1) until ms have gone by, then is done */
  run(ms, fn, { by = ease.both, wait = 0, own = false } = {}) {
    return new Promise(done => { this.jobs.push({ ms: Math.max(1, ms), fn, by, t: -wait, done, own }); this.wake(); });
  },
  wait(ms) { return this.run(ms, () => {}, {}); },
  tick(dt) {
    this.now += dt;
    if (!this.jobs.length) return;
    const jobs = this.jobs; this.jobs = [];
    for (const j of jobs) {
      if (j.dead) continue;
      const was = j.t; j.t += dt * (this.rush || (j.own ? 1 : this.hurry));
      if (j.t < 0) { this.jobs.push(j); continue; }
      const k = Math.min(1, j.t / j.ms); if (was <= 0 || k > 0) j.fn(j.by(k), k);
      if (k < 1) this.jobs.push(j); else j.done();
    }
  },
  get busy() { return this.jobs.length > 0; },
  wake() { /* set by the page: a still picture starts to move again */ },
};
