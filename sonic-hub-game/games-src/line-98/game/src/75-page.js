/* The back of the board. Whatever is not the game itself is written there: who plays, the games played, the settings
   and the rules. The board turns over to show it and turns back to go on. */
const Page = {
  open: null, moving: null,
  html: {
    who() {
      const list = Keep.save.players(), room = list.length < 3;
      return `<h2 style="grid-row:1/3">Who is playing?</h2>
        <ul class="names" style="grid-row:3/6">${list.map(p => `<li><button type="button" data-player="${p.id}">${esc(p.name)}</button><small>${bestOf(p)}</small><button type="button" class="drop" data-drop="${p.id}" aria-label="Remove ${esc(p.name)}">×</button></li>`).join('')}</ul>
        ${room ? `<form class="sign" style="grid-row:6/8"><input maxlength="16" autocomplete="off" spellcheck="false" aria-label="Your name" placeholder="${list.length ? 'A new name' : 'Your name'}"><button type="submit" class="go">Play</button></form>` : '<p style="grid-row:6/8">There is room for three. Remove one to add another.</p>'}`;
    },
    games() {
      const { past } = Keep.d, latest = Page.sort !== 'best';
      return `<h2>${latest ? 'Latest games' : 'Best games'}</h2>${Page.lines()}
        <nav style="grid-row:9">${past.length ? `<button type="button" data-sort="${latest ? 'best' : 'latest'}">${latest ? 'Best' : 'Latest'}</button>` : ''}<button type="button" class="go" data-page="">Back</button></nav>`;
    },
    over() { return `<h2>${Page.result}</h2>${Page.lines()}<nav style="grid-row:9"><button type="button" class="go" data-again>Play again</button></nav>`; },
    more() {
      const d = Keep.d, row = (act, name, on) => `<button type="button" role="switch" aria-checked="${!!on}" data-set="${act}"><span>${name}</span><b>${on ? 'On' : 'Off'}</b></button>`;
      return `<h2>Settings</h2><div class="set" style="grid-row:2/5">${row('sound', 'Sound', Sound.on)}${row('next', 'Show where the next three land', d.next)}${row('marks', 'Marks on the balls', d.marks)}</div>
        <div class="rules" style="grid-row:5/9"><p>Move a ball along free squares. Put five or more of one colour in a line, straight or slanting, and they are yours.</p><p>After a move that takes nothing, three more balls come up. The game ends when the board is full.</p><p>What you take is laid round the board. Halfway round is your usual score, and the sun goes down. All the way round is your best, and it rises again.</p></div>
        <nav style="grid-row:9"><button type="button" class="go" data-page="">Back</button></nav>`;
    },
  },
  ROOM: 7, sort: 'latest', list: [], fresh: null,
  /** the games as rows: the day, the band (drawn on the board itself, see bands()), the points */
  lines() {
    const { past } = Keep.d, all = this.sort === 'best' ? [...past].sort((a, b) => b.s - a.s || b.d - a.d) : past; this.list = all.slice(0, this.ROOM);
    if (this.fresh && !this.list.includes(this.fresh)) this.list[this.ROOM - 1] = this.fresh;
    if (!this.list.length) return '<p class="none" style="grid-row:2/9">No games yet.</p>';
    return this.list.map((g, i) => `<div class="line${g === this.fresh ? ' new' : ''}" style="grid-row:${i + 2}"><time>${dayName(g.d)}</time><b>${g.s}</b></div>`).join('');
  },
  bands() {
    Band.rows = []; if (this.open !== 'games' && this.open !== 'over') return; const most = Math.max(1, Keep.best), x0 = 1.72, wide = 5.9;
    this.list.forEach((g, i) => { let at = 0; const pieces = Pieces.open(g.p).map(p => { const from = at / (g.s || 1); at += p.n; return { c: p.c, from: Math.min(1, from), to: Math.min(1, at / (g.s || 1)) }; }), long = Math.max(.02, wide * g.s / most); Band.lay(i + 1, pieces, long); Band.rows.push({ row: i + 1, y: i + 1.5, x0, x1: x0 + long, half: .165, on: g === this.fresh ? 0 : 1, game: g }); });
  },
  fill() { const el = $('#page'); el.className = this.open; el.innerHTML = this.html[this.open](); this.bands(); Clock.wake(); },
  /** turns the board to a page, or with '' back to the game */
  async go(name) {
    if (this.moving) await this.moving; if ((this.open || '') === name) { if (name) this.fill(); return; }
    this.moving = this.turn(name); await this.moving; this.moving = null;
  },
  async turn(name) {
    const el = $('#page'), was = this.open, ms = calm() ? 1 : 430;
    if (was && name) { this.open = name; await Clock.run(120, k => { el.style.opacity = 1 - k; }, { own: true }); this.fill(); await Clock.run(140, k => { el.style.opacity = k; }, { own: true }); el.style.opacity = ''; this.focus(); return; }
    Play.unpick(); Sound.turn(); document.body.classList.toggle('turned', !!name); if (!name) { this.open = null; }
    await Clock.run(ms, (k, t) => {
      const a = k * Math.PI, half = a > Math.PI / 2; Scene.turn = Math.max(.012, Math.abs(Math.cos(a))); Scene.lift = Math.sin(a);
      if (half && !!Scene.back !== !!name) { Scene.back = !!name; if (name) { this.open = name; this.fill(); el.hidden = false; } else { el.hidden = true; el.innerHTML = ''; Band.rows = []; } }
      if (!el.hidden) { el.style.transform = `scaleX(${Scene.turn.toFixed(4)})`; el.style.opacity = name ? clamp((k - .6) / .4) : clamp(1 - k / .4); }
    }, { by: ease.both, own: true });
    Scene.turn = 1; Scene.lift = 0; el.style.transform = el.style.opacity = ''; if (name) this.focus();
  },
  focus() { const el = $('#page input') || $('#page .go'); if (el && matchMedia('(hover: hover)').matches) el.focus({ preventScroll: true }); },
};
const esc = t => String(t).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const bestOf = p => { const past = (p.data && p.data.past) || [], b = past.reduce((m, g) => Math.max(m, g.s), 0); return b ? 'Best ' + b : ''; };
/** a game's day, from the minutes it is kept as: "Today", "24 Dec", and with the year once it is another one */
function dayName(m) { const d = new Date(m * 60000), now = new Date(), same = (a, b) => a.toDateString() === b.toDateString(); if (same(d, now)) return 'Today'; const y = new Date(now); y.setDate(y.getDate() - 1); if (same(d, y)) return 'Yesterday'; return d.toLocaleDateString('en-GB', d.getFullYear() === now.getFullYear() ? { day: 'numeric', month: 'short' } : { month: 'short', year: '2-digit' }); }
