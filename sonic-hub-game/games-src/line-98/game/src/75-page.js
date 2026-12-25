/* The back of the board. Whatever is not the game itself is written there: who plays, the games played, the settings
   and the rules. The board turns over to show it and turns back to go on. */
const Page = {
  open: null, moving: null,
  /** where Back leads: to the game, or to how it ended when it has */
  get home() { return Play.s && Play.s.over ? 'over' : ''; },
  html: {
    who() {
      const list = Keep.save.players(), room = list.length < 3;
      return `<h2>Who is playing?</h2>
        ${list.length ? `<ul class="names" style="grid-row:3/6">${list.map(p => `<li><button type="button" class="${letters(p.name)}" data-player="${p.id}">${esc(p.name)}</button><small>${bestOf(p)}</small><button type="button" class="drop" data-drop="${p.id}" aria-label="Remove ${esc(p.name)}">×</button></li>`).join('')}</ul>` : ''}
        ${room ? `<form class="sign" style="grid-row:${list.length ? '6/8' : '3/6'}"><input maxlength="16" autocomplete="off" spellcheck="false" aria-label="Your name" placeholder="${list.length ? 'A new name' : 'Your name'}"><button type="submit" class="go">Play</button></form>` : '<p class="room" style="grid-row:6/8">There is room for three names. Remove one to add another.</p>'}
        <nav style="grid-row:9">${Play.s && Keep.d ? `<button type="button" data-page="${Page.home}">Back</button>` : '<button type="button" data-guest>Play without a name</button>'}</nav>`;
    },
    games() {
      const { past } = Keep.d, latest = Page.sort !== 'best';
      return `<h2>${latest ? 'Latest games' : 'Best games'}</h2>${Page.lines()}
        <nav style="grid-row:9">${past.length ? `<button type="button" data-sort="${latest ? 'best' : 'latest'}">${latest ? 'Best' : 'Latest'}</button>` : ''}<button type="button" class="go" data-page="${Page.home}">Back</button></nav>`;
    },
    over() { return `<h2>${Page.result}</h2>${Page.lines(Page.ended)}<nav style="grid-row:9"><button type="button" class="go" data-again>Play again</button></nav>`; },
    more() {
      const d = Keep.d, row = (act, name, on) => `<button type="button" role="switch" aria-checked="${!!on}" data-set="${act}"><span>${name}</span><b>${on ? 'On' : 'Off'}</b></button>`;
      return `<h2>Settings</h2><div class="set" style="grid-row:2/9">${row('sound', 'Sound', Sound.on)}${row('next', 'Show where the next three land', d.next)}${row('roam', 'Another look every game', d.roam)}${row('marks', 'Marks on the balls', d.marks)}${row('air', 'Moving background', d.air)}<button type="button" data-page="who"><span>Player</span><b class="${letters(Keep.name)}">${esc(Keep.name) || 'No name'}</b></button><button type="button" data-page="how"><span>How to play</span><b>Read</b></button></div>
        <nav style="grid-row:9"><a href="/">All games</a><button type="button" class="go" data-page="${Page.home}">Back</button></nav>`;
    },
    /** the rules, shown with the balls themselves: they lie on the board beside the words (see things()) */
    how() {
      return `<h2>How to play</h2>
        <p class="tell" style="grid-row:2/4">Move a ball along free squares. Five or more of one color in a line, straight or slanted, are yours.</p>
        <p class="tell" style="grid-row:4/6">After a move that takes nothing, three more balls come up. The game ends when there is no room for them.</p>
        <p class="tell" style="grid-row:6/9">What you take is laid round the board. Halfway round is your usual score, and the sun goes down. All the way round is your best, and the sun comes up again.</p>
        <nav style="grid-row:9"><button type="button" class="go" data-page="more">Back</button></nav>`;
    },
  },
  balls: [], lain: null,
  /** the row the seven lie in where it is asked who plays */
  get row() { return Keep.save.players().length ? 7.5 : 6.5; },
  /** what lies on the back beside the words */
  things() {
    const was = this.lain; this.lain = this.open; if (this.open === 'who' && was === 'who') { for (const b of this.balls) b.y = this.row; return; }       // (the list was only written anew)
    this.balls = []; if (this.open !== 'how' && this.open !== 'who') return; const put = (c, x, y, r) => { const b = Cast.lay(Ball(c, x, y, r, 1.4)); b.s = 0; this.balls.push(b); Clock.run(300, k => { b.s = k; }, { by: ease.back, wait: this.balls.length * 45, own: true }); };
    if (this.open === 'who') { for (let i = 0; i < 7; i++) put(i, 1.5 + i, this.row, FULL); return; }           // what is played with: one of each, in the look that is chosen
    for (let i = 0; i < 5; i++) put(4, .48 + i * .74, 2, .31); [[0, .85], [2, 1.96], [3, 3.07]].forEach(([c, x], i) => put(c, x, 4, [.13, .22, .31][i]));
  },
  ROOM: 7, sort: 'latest', ended: 'best', list: [], fresh: null,
  /** the games as rows: the day, the band (drawn on the board itself, see bands()), the points */
  lines(sort = this.sort) {
    const { past } = Keep.d, all = sort === 'best' ? [...past].sort((a, b) => b.s - a.s || b.d - a.d) : past; this.list = all.slice(0, this.ROOM);
    if (this.fresh && !this.list.includes(this.fresh)) this.list[this.ROOM - 1] = this.fresh;
    if (!this.list.length) return '<p class="none" style="grid-row:2/9">No games yet.</p>';
    return this.list.map((g, i) => `<div class="line${g === this.fresh ? ' new' : ''}" style="grid-row:${i + 2}"><time>${dayName(g.d)}</time><b>${g.s}</b></div>`).join('');
  },
  bands() {
    Band.rows = []; if (this.open === 'how') { let at = 0; const list = [[0, 5], [3, 12], [2, 5], [5, 5], [4, 21], [1, 5], [6, 5]], all = 58; Band.lay(1, list.map(([c, n]) => { const from = at / all; at += n; return { c, from, to: at / all }; }), 3.3); Band.rows.push({ row: 1, y: 6.5, x0: .17, x1: 3.47, half: .17, on: 1 }); }
    if (this.open !== 'games' && this.open !== 'over') return; const most = Math.max(1, Keep.best), x0 = 1.72, wide = 5.9;
    this.list.forEach((g, i) => { let at = 0; const pieces = Pieces.open(g.p).map(p => { const from = at / (g.s || 1); at += p.n; return { c: p.c, from: Math.min(1, from), to: Math.min(1, at / (g.s || 1)) }; }), long = Math.max(.02, wide * g.s / most); Band.lay(i + 1, pieces, long); Band.rows.push({ row: i + 1, y: i + 1.5, x0, x1: x0 + long, half: .165, on: g === this.fresh && Band.free ? 0 : 1, game: g }); });
  },
  fill() { const el = $('#page'); el.className = this.open; el.innerHTML = this.html[this.open](); this.bands(); this.things(); Clock.wake(); },
  /** turns the board to a page, or with '' back to the game */
  async go(name) {
    if (name === 'who') Keep.save.refresh();                   // someone may have played elsewhere since the list was read
    if (this.moving) await this.moving; if ((this.open || '') === name) { if (name) this.fill(); return; }
    this.moving = this.turn(name); await this.moving; this.moving = null;
  },
  async turn(name) {
    const el = $('#page'), was = this.open, ms = calm() ? 1 : 430;
    if (was && name) { this.open = name; await Clock.run(120, k => { el.style.opacity = 1 - k; }, { own: true }); this.fill(); await Clock.run(140, k => { el.style.opacity = k; }, { own: true }); el.style.opacity = ''; this.focus(); return; }
    Play.unpick(); Sound.turn(); document.body.classList.toggle('turned', !!name); if (!name) { this.open = null; }
    await Clock.run(ms, (k, t) => {
      const a = k * Math.PI, half = a > Math.PI / 2; Scene.turn = Math.max(.012, Math.abs(Math.cos(a))); Scene.lift = Math.sin(a);
      if (half && !!Scene.back !== !!name) { Scene.back = !!name; if (name) { this.open = name; this.fill(); el.hidden = false; } else { el.hidden = true; el.innerHTML = ''; Band.rows = []; this.balls = []; this.lain = null; } }
      if (!el.hidden) { el.style.transform = `scaleX(${Scene.turn.toFixed(4)})`; el.style.opacity = name ? clamp((k - .6) / .4) : clamp(1 - k / .4); }
    }, { by: ease.both, own: true });
    Scene.turn = 1; Scene.lift = 0; el.style.transform = el.style.opacity = ''; if (name) this.focus();
  },
  focus() { const el = $('#page input') || $('#page .go'); if (el && matchMedia('(hover: hover)').matches) el.focus({ preventScroll: true }); },
};
const esc = t => String(t).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const bestOf = p => { const past = (p.data && p.data.past) || [], b = past.reduce((m, g) => Math.max(m, g.s), 0); return b ? 'Best ' + b : ''; };
/** a game's day, from the minutes it is kept as: "Today", "Tue" within the week, "17 Dec", and "Dec 25" once it is another year */
function dayName(m) { const d = new Date(m * 60000), now = new Date(), day = t => Math.floor((t - t.getTimezoneOffset() * 60000) / 864e5), ago = day(now) - day(d); return ago <= 0 ? 'Today' : ago < 7 ? d.toLocaleDateString('en-GB', { weekday: 'short' }) : d.toLocaleDateString('en-GB', d.getFullYear() === now.getFullYear() ? { day: 'numeric', month: 'short' } : { month: 'short', year: '2-digit' }); }
