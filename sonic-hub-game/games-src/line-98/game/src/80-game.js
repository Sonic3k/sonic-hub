/* The game in play. The rules answer at once and are always ahead: what is seen follows, and when the player is quicker
   than the balls the balls hurry. So a move can be made while the last one is still being shown. */
const Play = {
  s: null, picked: -1, way: null, done: [], last: null, goal: { usual: 50, best: 100 }, begun: 0, chain: Promise.resolve(), waiting: 0, beaten: false,
  gen: 0,           // which game is on the table: what was still to be shown of one before it is not shown any more

  get mv() { return Scene.look.moves || Moves; },
  /** is this the ball that is picked? */
  at(b) { return this.picked >= 0 && Cast.at[this.picked] === b; },

  /* ── a game, and keeping it ── */
  pack() {
    const s = this.s, side = o => ({ b: o.board.map(c => (c < 0 ? '.' : c)).join(''), n: o.next.map(b => [b.c, b.at]), h: o.shown ? 1 : 0, s: o.score, m: o.moves });
    return Object.assign(side(s), { p: Pieces.pack(this.done), g: [this.goal.usual, this.goal.best], t: this.begun, k: s.back ? Object.assign(side(s.back), { p: this.last ? this.last.pieces : 0, l: this.last ? [this.last.from, this.last.to] : null }) : null });
  },
  unpack(g) {
    const side = o => ({ board: [...o.b].map(c => (c === '.' ? -1 : +c)), next: o.n.map(([c, at]) => ({ c, at })), shown: !!o.h, score: o.s, moves: o.m });
    if (!g || typeof g.b !== 'string' || g.b.length !== CELLS || !Array.isArray(g.n) || g.n.length !== 3) return null;
    const s = Object.assign(side(g), { over: false, back: g.k ? side(g.k) : null }); if (Lines.freeCount(s) === 0) return null;
    return { s, done: Pieces.open(g.p), goal: { usual: g.g[0], best: g.g[1] }, begun: g.t, last: g.k && g.k.l ? { from: g.k.l[0], to: g.k.l[1], pieces: g.k.p } : null };
  },
  keep() { Keep.d.game = this.s.over ? null : this.pack(); Keep.write(); },

  /** a new game from the start, or the one that was left */
  begin(saved) {
    let g = null; try { g = saved && this.unpack(saved); } catch (e) { console.error(e); }       // a save that cannot be read is no reason not to play
    if (g) Object.assign(this, g); else { this.s = Lines.newGame(anyOf); this.done = []; this.last = null; this.goal = Keep.goal(); this.begun = Math.floor(Date.now() / 60000); this.keep(); }
    this.gen++; this.waiting = 0; Clock.hurry = 1; Clock.rush = 0; this.ending = false; this.chain = Promise.resolve(); this.picked = -1; this.way = null; this.aimed = ''; this.beaten = this.s.score > this.goal.best; Way.drop(); Band.trails.clear(); this.lit = null; Scene.day = this.hour(); this.set(true);
  },
  hour() { return Band.far(this.s.score); },
  tell() { const s = this.s; Hud.best(this.goal, s.score, Keep.best > 0); Hud.undo(!!s.back && !s.over); },

  /** puts every ball where the game has it; `anew`: they come up one after another from the middle */
  set(anew) {
    const s = this.s; Cast.clear(); Band.start(this.done, this.goal); Hud.score(s.score, true); this.tell();
    s.board.forEach((c, at) => { if (c < 0) return; const b = Cast.put(at, c); if (anew) { b.s = 0; Clock.run(320, k => { b.s = k; }, { by: ease.back, wait: 60 + 34 * Math.hypot(at % N - 4, Math.floor(at / N) - 4), own: true }); } });
    this.coming(anew ? 420 : 0);
  },
  /** the three to come: small on their squares, and in the dish */
  coming(wait = 0, next = this.s.next, shown = this.s.shown) {
    next.forEach((n, i) => {
      const [x, y] = Cast.xy(n.at), show = shown && Keep.d.next, small = Cast.small[i] = show ? Cast.lay(Ball(n.c, x, y, SMALL, 1)) : null, dish = Cast.dish[i] = Cast.lay(Ball(n.c, 0, 0, FULL, 2));
      for (const b of [small, dish]) if (b) { b.s = 0; Clock.run(240, k => { b.s = k; }, { by: ease.back, wait: wait + i * 40, own: true }); }
    });
  },

  /* ── picking and moving ── */
  pick(at) {
    if (this.picked === at) return; if (this.picked >= 0) this.unpick();
    this.picked = at; this.way = null; const c = this.s.board[at]; this.aimed = ''; Way.pick(at, c); Sound.pick(c, at); Clock.wake();
  },
  unpick() { const b = this.picked >= 0 && Cast.at[this.picked]; if (b && !b.busy) this.mv.drop(b); this.picked = -1; this.way = null; this.aimed = ''; Way.drop(); },
  /** the pointer, or the key cursor, is over this square: the way there */
  aim(at) {
    if (this.picked < 0) return; const way = at >= 0 && this.s.board[at] < 0 ? Lines.path(this.s, this.picked, at) : null, key = way ? way.join() : '';
    if (key === this.aimed) return; this.aimed = key; this.way = way; Way.line(way);
  },
  tap(at) {
    if (at < 0 || this.s.over) return; const s = this.s;
    if (s.board[at] >= 0) { if (this.picked === at) this.unpick(); else this.pick(at); return; }
    if (this.picked >= 0) this.go(at);
  },
  go(to) {
    const s = this.s, from = this.picked, before = Pieces.pack(this.done).length, ev = Lines.move(s, from, to, anyOf);
    if (!ev) { const b = Cast.at[from]; if (b) this.mv.refuse(b); Sound.refuse(); return false; }
    this.picked = -1; this.way = null; this.aimed = ''; Way.drop(); this.last = { from, to, pieces: before };
    for (const e of ev) if (e.type === 'clear') for (const g of e.groups) { const p = { c: g.colour, k: g.cells.length, n: g.points }; this.done.push(p); g.piece = p; }
    if (s.over) this.finish(); else this.keep();
    Hud.undo(!!s.back && !s.over); this.show(ev, from, to); return true;
  },
  /** the game is over by the rules: it goes in with the others at once, whatever is still being shown */
  finish() { const g = { d: Math.floor(Date.now() / 60000), s: this.s.score, m: this.s.moves, p: Pieces.pack(this.done) }; this.rank = Keep.add(g); this.ended = g; this.keep(); },

  back() {
    const s = this.s; if (!s.back || s.over) return; const l = this.last, gen = this.gen; this.unpick(); if (!Lines.stepBack(s, anyOf)) return; if (l) this.done.length = l.pieces;
    const board = s.board.slice(), next = s.next.map(n => ({ c: n.c, at: n.at })), shown = s.shown, score = s.score;        // as it is now: by the time it is shown another move may have been made
    this.chain = this.chain.then(() => {
      if (gen !== this.gen) return; if (l) Band.cut(l.pieces); let home = null;            // the ball on its way home: the next move waits until it is there
      const b = l && Cast.at[l.to], moved = b && board[l.from] === b.c;
      if (moved) { Cast.at[l.to] = null; Cast.at[l.from] = b; const a = Cast.xy(l.to), e = Cast.xy(l.from); let was = a; b.busy = true; home = Clock.run(240, k => { const p = [lerp(a[0], e[0], k), lerp(a[1], e[1], k)]; Cast.roll(b, p[0] - was[0], p[1] - was[1]); was = p; b.x = p[0]; b.y = p[1]; b.z = Math.sin(Math.PI * k) * .45; }).then(() => { b.busy = false; b.z = 0; }); }
      for (let at = 0; at < CELLS; at++) {
        const c = board[at], o = Cast.at[at]; if ((o ? o.c : -1) === c) continue;
        if (o) { Cast.at[at] = null; Cast.loose.add(o); Clock.run(170, k => { o.s = 1 - k; }, { by: ease.in, own: true }).then(() => Cast.loose.delete(o)); }
        if (c >= 0) { const n = Cast.put(at, c); n.s = 0; Clock.run(240, k => { n.s = k; }, { by: ease.back, wait: 60, own: true }); }
      }
      this.coming(0, next, shown); Hud.score(score); this.tell(); this.light(); Sound.hit('land', { rate: .85 }); return home;
    }); this.keep(); Hud.undo(false);
  },

  /* ── showing what happened ── */
  show(ev, from, to) {
    const gen = this.gen; if (++this.waiting > 1) Clock.hurry = 3.4;
    this.chain = this.chain.then(() => this.act(ev, from, to, gen)).catch(e => { console.error(e); if (gen === this.gen) this.set(false); }).then(() => { if (gen === this.gen && --this.waiting < 2) Clock.hurry = 1; });
  },
  async act(ev, from, to, gen) {
    for (let i = 0; i < ev.length; i++) {
      const e = ev[i];
      if (gen !== this.gen) return;
      if (e.type === 'move') {
        const b = Cast.at[from]; Cast.at[from] = null; Cast.at[to] = b; b.busy = true; const p = e.path, n = p.length - 1, a = Cast.xy(p[n - 1]), z = Cast.xy(to);
        const mv = this.mv; await mv.go(b, p, i => { if (i < n) Sound.step(p[i], i, n); }); b.busy = false; if (mv !== this.mv) { b.z = 0; b.s = 1; b.pull = [0, 0]; Cast.lay(b); }       // (the look was changed on the way)
        const g = b.glow; Clock.run(170, k => { b.glow = g * (1 - k); }, { own: true }); this.mv.settle(b, z[0] - a[0], z[1] - a[1]); Sound.land(b.c, to);
      } else if (e.type === 'clear') {
        if (e.by === 'grow') { await Clock.wait(120); if (gen !== this.gen) return; }
        for (const g of e.groups) this.take(g, gen); const at = [...new Set(e.groups.flatMap(g => g.cells))]; if (at.length > 5) Cast.shock(at.map(Cast.xy), clamp((at.length - 5) / 4, .35)); await Clock.wait(90);
      } else if (e.type === 'grow') {
        const up = this.grow(e.balls), n = ev[i + 1]; if (n && n.type === 'next') { await Clock.wait(130); if (gen !== this.gen) return; this.coming(0, n.next, n.shown); i++; } await up;          // where the next three land shows while these are still coming up
      } else if (e.type === 'next') this.coming(0, e.next, e.shown);
      else if (e.type === 'over') { await Clock.wait(600); if (gen !== this.gen) return; this.ending = true; await this.end(gen); this.ending = false; Clock.rush = 0; }          // (the full board stands for a moment, and a touch meant for one more move does not send it away)
    }
  },
  /** a line leaves the board for the band */
  take(g, gen) {
    const balls = g.cells.map(at => { const b = Cast.at[at]; Cast.at[at] = null; if (b) { Cast.loose.add(b); b.busy = true; } return b; }).filter(Boolean), n = balls.length, piece = Band.add(g.colour, g.points); let got = 0;
    const mx = balls.reduce((m, b) => m + b.x, 0) / n, my = balls.reduce((m, b) => m + b.y, 0) / n; Hud.plus(g.points, mx, my); if (navigator.vibrate) navigator.vibrate(n > 5 ? [10, 30, 16] : 10);          // (a line is felt in the hand, what happens at every move is not)
    (Scene.look.gone || Gone.fly)(balls, piece, i => { if (gen !== this.gen) return; Sound.taken(g.colour, i, n); piece.got = ++got / n; if (Band.pieces.includes(piece)) { Band.grow(piece, piece.got); Hud.score(Band.arrived); } }).then(() => {          // (it may have been taken back on the way)
      if (gen !== this.gen || !Band.pieces.includes(piece)) return; this.tell(); this.light();
      if (this.beaten || this.s.score <= this.goal.best || Band.points <= this.goal.best) { Band.cool(piece); return; } this.beaten = true; Sound.best(); Hud.say('New best'); Band.lap(); Cast.shock([[mx, my]], 1);
    });
  },
  grow(balls) {
    const s = this.s; return Promise.all(balls.map(async (n, i) => {
      const [x, y] = Cast.xy(n.at); let b = Cast.small[i]; Cast.small[i] = null; if (b && (b.x !== x || b.y !== y)) { const old = b; Cast.loose.add(old); Clock.run(120, k => { old.s = 1 - k; }, { own: true }).then(() => Cast.loose.delete(old)); b = null; }       // its square was taken: it comes up on another
      const dish = Cast.dish[i]; if (dish) Clock.run(120, k => { dish.s = 1 - k; }, { by: ease.in });
      if (!b) b = Cast.lay(Ball(n.c, x, y, .02)); b.kind = 0; b.x = x; b.y = y; Cast.at[n.at] = b; Sound.grow(i, n.at); await this.mv.grow(b, i * 35);
    }));
  },
  /** the light goes on to where the game is */
  light(ms = 3500) { const a = Scene.day, to = this.hour(); if (Math.abs(a - to) < 1e-4) return; const id = this.lit = {}; Clock.run(ms, k => { if (this.lit === id) Scene.day = lerp(a, to, k); }, { own: true, by: ease.both }); },

  /* ── the end, and again ── */
  /** the end of a game is worth seeing, but not every time: a touch or a key while it is shown brings it to its end at once */
  hasten() { if (this.ending) Clock.rush = 7; },
  async end(gen) {
    this.tell(); Sound.over(); const all = []; Cast.at.forEach((b, at) => { if (b) all.push([b, Math.floor(at / N) + (at % N) * .35]); });
    await Promise.all(all.map(([b, w]) => Clock.run(260, k => this.mv.leave(b, k), { by: ease.in, wait: w * 42, own: true })));
    if (gen !== this.gen) return; Cast.at.fill(null); Cast.small = [null, null, null];
    const g = this.ended, r = this.rank, n = Keep.d.past.length; Page.result = r === 1 ? (n > 1 ? 'Your best game' : 'Your first game') : `${r}${['th', 'st', 'nd', 'rd'][(r % 100 > 10 && r % 100 < 14) || r % 10 > 3 ? 0 : r % 10]} best of ${n}`;
    Page.ended = r <= Page.ROOM ? 'best' : 'latest'; Page.fresh = g; const ring = Band.pieces.length > 0; if (ring) Band.free = { k: 0, lift: 0, x0: 0, x1: 0, y: 0, half: View.rim.half };
    if (ring) Clock.run(300, k => { if (Band.free) Band.free.lift = k; }, { own: true });
    await Page.go('over'); const row = Band.rows.find(q => q.game === g);
    if (ring && row) { const f = Band.free; Object.assign(f, { x0: row.x0, x1: row.x1, y: row.y, half: row.half }); await Clock.run(calm() ? 1 : 900, k => { f.k = k; f.lift = 1 - k; }, { own: true, by: ease.both3 }); }
    Band.free = null; for (const q of Band.rows) q.on = 1; Clock.wake();
  },
  /** another game: what is left of the day goes by, and it is morning */
  async again() {
    if (this.starting) return; this.starting = true; this.unpick(); if (!this.s.over && this.s.score > 0) { this.s.over = true; this.finish(); }
    await this.chain; const from = Scene.day, to = Math.ceil(from - .02); this.lit = null;
    if (!Page.open) { const left = Cast.at.filter(Boolean); left.forEach(b => Clock.run(200, k => { b.s = 1 - k; }, { by: ease.in, wait: Math.random() * 140, own: true })); await Clock.run(360, () => {}, { own: true }); }
    Cast.clear(); const dusk = to > from + .02 ? Clock.run(calm() ? 1 : 1500, k => { Scene.day = lerp(from, to, k); }, { own: true, by: ease.both }).then(() => { Scene.day = this.hour(); }) : null;
    const day = Scene.day; this.begin(null); if (dusk) Scene.day = day; Page.fresh = null; if (Keep.d.roam) App.roam(); if (Page.open) await Page.go(''); await dusk; this.starting = false;
  },

  /* ── each picture ── */
  tick(dt) {
    Cast.tick(dt); const p = this.picked >= 0 && Cast.at[this.picked]; if (p && !p.busy) { this.mv.held(p, Clock.now / 1000, dt); p.glow = lerp(p.glow, 1, 1 - Math.exp(-dt * 18)); }
    for (const b of Cast.at) if (b && b !== p && b.glow > 0 && !b.busy) b.glow = b.glow < .01 ? 0 : b.glow * Math.exp(-dt * 9);
  },
};
