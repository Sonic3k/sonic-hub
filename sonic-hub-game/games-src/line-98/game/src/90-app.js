/* What ties it together: opening the page, the buttons, the changing of looks, and the clock everything runs by. */
const App = {
  idle: 0, last: 0, drawn: 0, running: false, shown: false, slow: 0, frames: 0, changing: null, after: null,
  open() {
    for (const l of LOOKS) { l.light = l.pal.map(rgb); l.flat = new Float32Array(l.light.flat()); }
    if (!Scene.open($('#scene'))) { document.body.classList.add('no-gl'); return; }
    const row = $('#looks'); for (const l of LOOKS) { const b = make('button', 'chip'); b.type = 'button'; b.dataset.look = l.key; b.setAttribute('role', 'radio'); b.setAttribute('aria-label', l.name); b.title = l.name; b.style.backgroundImage = CHIPS[l.key] ? `url(${CHIPS[l.key]})` : ''; row.insertBefore(b, $('#look-name')); }
    Clock.wake = () => this.wake(); Scene.look = lookOf(Local.get('line-98.look', 'glass'));
    Keep.open(what => this.kept(what)); if (Keep.d) Scene.look = lookOf(Keep.d.look);
    this.fit(); Hud.dress(Scene.look); Hands.open($('#scene'));
    const refit = () => { if (!this.refit) this.refit = requestAnimationFrame(() => { this.refit = 0; this.fit(); }); }; addEventListener('resize', refit); if (window.visualViewport) visualViewport.addEventListener('resize', refit); document.addEventListener('focusout', refit);
    document.addEventListener('click', e => this.click(e)); document.addEventListener('submit', e => { e.preventDefault(); this.sign(e.target); });
    document.addEventListener('pointerdown', () => Play.hasten(), true); document.addEventListener('keydown', e => { if (!e.repeat) Play.hasten(); }, true);
    document.addEventListener('input', e => { e.target.className = letters(e.target.value); });
    document.addEventListener('visibilitychange', () => { if (document.hidden) { if (Sound.ctx) Sound.ctx.suspend(); } else { if (Sound.on && Sound.ctx) Sound.ctx.resume(); this.wake(); } });
    $('#scene').addEventListener('webglcontextlost', e => { e.preventDefault(); this.running = false; }); $('#scene').addEventListener('webglcontextrestored', () => location.reload());
    if (document.fonts && document.fonts.load) document.fonts.load('700 96px "Line Pool"', '1234567').then(() => { Scene.marks = Scene.drawMarks(); this.wake(); }).catch(() => {});
    if (Keep.d) this.play(); else { document.body.classList.add('nobody'); Scene.back = true; Page.open = 'who'; Page.fill(); $('#page').hidden = false; document.body.classList.add('turned'); Page.focus(); }
    if (LAB) this.show(); this.wake(); setTimeout(() => this.ahead(), 1200);
  },
  /** the player's own game, look and settings */
  play() { document.body.classList.remove('nobody'); const d = Keep.d; Scene.marked = !!d.marks; Hud.who(Keep.name || 'No name'); if (lookOf(d.look) !== Scene.look) { Scene.look = lookOf(d.look); Hud.dress(Scene.look); } Play.begin(d.game); },
  /** the save service has something to say */
  kept(what) {
    if (what === 'replaced') { if (Keep.take()) { if (Page.open !== 'who') { if (Page.open) Page.go(''); this.play(); } } else { this.nobody(); Page.go('who'); } }
    if (what === 'players' && Page.open === 'who') { const i = $('#page input'), typed = i ? i.value : '', held = i && document.activeElement === i; Page.fill(); const n = $('#page input'); if (n) { n.value = typed; n.className = letters(typed); if (held) n.focus(); } }
  },
  /** whoever was playing is no longer on the list */
  nobody() { document.body.classList.add('nobody'); Keep.d = null; Play.s = null; Hud.who(''); Hud.undo(false); },
  sign(form) { const i = $('input', form); if (!Keep.enroll((i.value.trim() || 'Player').slice(0, 16), Scene.look.key)) { Page.fill(); return; } i.blur(); Sound.wake(); this.play(); Page.go(''); },

  fit() {
    const a = document.activeElement; if (a && a.tagName === 'INPUT' && View.w === innerWidth && matchMedia('(pointer: coarse)').matches) return;       // the keys that came up on the screen: no other window
    const s = getComputedStyle($('#safe')), n = k => parseFloat(s.getPropertyValue(k)) || 0, safe = { t: n('padding-top'), r: n('padding-right'), b: n('padding-bottom'), l: n('padding-left') }, now = [innerWidth, innerHeight, window.devicePixelRatio, View.quality, ...Object.values(safe)].join();
    if (now === this.fitted) return; this.fitted = now; View.measure(innerWidth, innerHeight, safe); Scene.size(); Hud.place(); if (Band.pieces.length && Band.colours) Band.relay(); if (Page.open) Page.bands(); this.wake();
  },

  click(e) {
    Sound.wake(); const b = e.target.closest('button'); if (!b) return; const d = b.dataset;
    if (d.act) this.act(d.act, b); else if (d.look) { Sound.tap(); this.change(d.look, e.clientX || innerWidth / 2, e.clientY || innerHeight / 2); }
    else if (d.page !== undefined) { Sound.tap(); Page.go(d.page); } else if (d.sort) { Sound.tap(); Page.sort = d.sort; Page.fill(); } else if (d.again !== undefined) Play.again();
    else if (d.guest !== undefined) { Keep.guest(Scene.look.key); this.play(); Page.go(''); }
    else if (d.player) { Keep.save.choose(d.player); Keep.take(); this.play(); Page.go(''); }
    else if (d.drop) { if (b.dataset.sure) { const mine = Keep.save.current() && Keep.save.current().id === d.drop; Keep.save.remove(d.drop); if (mine) this.nobody(); Page.fill(); } else { b.dataset.sure = 1; b.textContent = 'Remove'; setTimeout(() => { if (b.isConnected) { delete b.dataset.sure; b.textContent = '×'; } }, 2600); } }
    else if (d.set) this.set(d.set);
  },
  act(name, b) {
    if (name === 'undo') { if (!Page.open) Play.back(); }
    else if (name === 'new') {
      const el = $('[data-act=new]'), s = Play.s; if (!s) return; if (s.over) { if (Page.open) Play.again(); return; }
      if (s.score > 0 && !s.over && !el.dataset.sure) { el.dataset.sure = 1; el.textContent = 'End this one?'; clearTimeout(this.sure); this.sure = setTimeout(() => this.calmNew(), 2600); Sound.tap(); return; }
      this.calmNew(); Play.again();
    } else if (name === 'games' || name === 'more' || name === 'who') { if (!Play.s) return; if (name === 'games') Page.sort = 'latest'; Page.go(Page.open === name ? Page.home : name); }
    else if (name === 'sound') { Sound.toggle(); Hud.say(Sound.on ? 'Sound on' : 'Sound off'); if (Page.open === 'more') Page.fill(); }
    else if (name === 'look') { const i = LOOKS.indexOf(this.after ? lookOf(this.after[0]) : this.changing || Scene.look); this.change(LOOKS[(i + 1) % LOOKS.length].key, innerWidth / 2, innerHeight / 2); }
  },
  calmNew() { const el = $('[data-act=new]'); clearTimeout(this.sure); delete el.dataset.sure; el.textContent = 'New game'; },
  set(what) {
    if (what === 'sound') Sound.toggle(); else { Keep.d[what] = Keep.d[what] ? 0 : 1; Keep.write(); if (what === 'next') Play.coming(); if (what === 'marks') Scene.marked = !!Keep.d.marks; Sound.tap(); }
    const held = document.activeElement && document.activeElement.dataset.set; Page.fill(); if (held) { const b = $(`#page [data-set="${held}"]`); if (b) b.focus({ preventScroll: true }); }
  },

  /** another look: it opens from where it was asked for, over the game as it stands */
  async change(key, x, y) {
    const l = lookOf(key); if (this.changing) { this.after = [key, x, y]; return; } if (l === Scene.look) return; this.changing = l; const chip = $(`#looks [data-look="${l.key}"]`); if (chip) chip.classList.add('wait');
    Paint.prepare(l); while (!Paint.ready(l)) await new Promise(r => setTimeout(r, 30)); if (chip) chip.classList.remove('wait');
    const D = View.dots, far = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) * D, soft = 34 * D; Scene.wave = [x * D, y * D, 0, soft]; Scene.coming = l; let dressed = false;
    await Clock.run(calm() ? 1 : 900, k => { Scene.wave[2] = -soft * 2 + (far + soft * 6) * k; if (k > .30 && !dressed) { dressed = true; Hud.dress(l); } }, { own: true, by: ease.both });
    Scene.look = l; Scene.coming = Scene.wave = null; Cast.relay(); for (const b of Page.balls) Cast.lay(b); for (const [k, s] of Scene.sheets) if (k !== l.key) { for (const n of ['table', 'front', 'back']) GLX.drop(s[n]); Scene.sheets.delete(k); }
    Sound.ahead(); Sound.change(); Local.set('line-98.look', l.key); if (Keep.d) { Keep.d.look = l.key; Keep.write(); }
    this.changing = null; if (this.after) { const a = this.after; this.after = null; this.change(...a); }
  },
  /** one of the other looks, each of them once before any comes again */
  roam() {
    const seen = this.seen || (this.seen = new Set()); seen.add(Scene.look.key); let rest = LOOKS.filter(l => !seen.has(l.key)); if (!rest.length) { seen.clear(); seen.add(Scene.look.key); rest = LOOKS.filter(l => l !== Scene.look); }
    this.change(rest[anyOf(rest.length)].key, innerWidth / 2, innerHeight / 2);
  },
  /** the other looks are made ready while nothing else is going on */
  async ahead() { if (LAB) return; for (const l of LOOKS) { if (Paint.made.has(l.key)) continue; while (Clock.busy || document.hidden) await new Promise(r => setTimeout(r, 400)); Paint.prepare(l); await new Promise(r => setTimeout(r, GLX.side ? 350 : 1500)); } },

  show() { this.shown = true; $('#scene').classList.add('on'); },

  /* ── the clock ── */
  wake() { this.idle = 0; if (this.running || LAB) return; this.running = true; this.last = 0; requestAnimationFrame(t => this.frame(t)); },
  frame(t) {
    if (document.hidden) { this.running = false; return; }
    // the first picture waits for the graphics card to be ready with the look; what is written on the table stands there meanwhile
    if (!this.shown) { if (!Paint.ready(Scene.look)) { requestAnimationFrame(n => this.frame(n)); return; } this.show(); }
    const dt = this.last ? Math.min(50, t - this.last) : 16; this.last = t; const busy = Clock.busy || Cast.bits.length || Play.picked >= 0 || Way.any || Scene.coming || Hud.shown !== Hud.aim; this.idle = busy ? 0 : this.idle + dt;
    // While the player thinks only the background stirs, and slowly: twenty pictures a second are enough whatever the screen can show, and none if it is to stand still or nobody has been here for a while. A laptop stays cool that way, and a phone lasts
    const still = this.idle > 600, skip = still && t - this.drawn < 45; if (!skip) this.drawn = t;
    this.step(dt, !skip); if (busy && !Scene.coming) this.pace(dt);
    if (this.idle > 45000 || (still && !this.airy)) { this.running = false; return; }
    requestAnimationFrame(n => this.frame(n));
  },
  /** When the pictures come too slowly for a while they are drawn with fewer dots; if that does not help (the machine is
   *  saving its battery and shows thirty a second whatever is asked of it) they get their dots back. */
  pace(dt) {
    if (this.settled) return; this.frames++; this.slow += dt; if (this.frames < 45) return; const ms = this.slow / this.frames, was = this.before; this.frames = this.slow = 0; if (ms <= 24) return;
    if (was && ms > was.ms * .88) { View.quality = was.quality; this.settled = true; } else if (View.quality > .45) { this.before = { ms, quality: View.quality }; View.quality *= .8; } else { this.settled = true; return; } this.fit();
  },
  /** does the background stir by itself: if the look has anything that does (air: false when not), and the player lets it */
  get airy() { return !calm() && Scene.look.air !== false && (!Keep.d || !!Keep.d.air); },
  step(dt, draw = true) { Clock.tick(dt); Scene.time += dt / 1000; if (this.airy) Scene.air += dt / 1000; Way.tick(dt / 1000); Play.tick(dt / 1000); Hud.tick(dt / 1000); if (draw) { Cast.write(); Scene.draw(); } },
};
App.open();
