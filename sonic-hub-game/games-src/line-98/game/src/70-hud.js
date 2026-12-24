/* What is written on the table round the board: the points, the best there is to beat, and what can be asked for. */
const Hud = {
  shown: 0, aim: 0,
  place() {
    const V = View, r = document.documentElement.style, px = v => v.toFixed(2) + 'px';
    r.setProperty('--c', px(V.cell)); r.setProperty('--x', px(V.x)); r.setProperty('--y', px(V.y)); r.setProperty('--m', V.rim.m);
    document.body.classList.toggle('wide', V.wide); document.body.classList.toggle('tall', !V.wide);
  },
  dress(l) {
    const r = document.documentElement.style; r.setProperty('--ink', l.ink); r.setProperty('--faint', l.faint); r.setProperty('--back', l.back); r.setProperty('--type', `"Line ${l.type}"`); r.setProperty('--other', l.other || 'Georgia, serif'); r.setProperty('--blend', l.blend || 'normal');
    r.setProperty('--go', l.go || l.back); r.setProperty('--on-go', l.onGo || l.ink);
    document.body.dataset.look = l.key; document.body.style.background = l.edge; document.querySelector('meta[name=theme-color]').content = l.edge || '#d9c7ab';
    for (const b of document.querySelectorAll('#looks button')) b.setAttribute('aria-checked', String(b.dataset.look === l.key));
    $('#look-name').textContent = l.name;
  },
  score(to, now = false) { this.aim = to; if (now) { this.shown = to; this.write(); } },
  write() { const el = $('#score'), v = String(Math.round(this.shown)); if (el.textContent !== v) { el.textContent = v; el.style.setProperty('--n', v.length); } },
  tick(dt) { if (this.shown !== this.aim) { const d = this.aim - this.shown; this.shown = Math.abs(d) < .6 ? this.aim : this.shown + d * (1 - Math.exp(-dt * 9)); this.write(); } },
  /** the line under the points: what there is to beat, or that it has been beaten */
  best(goal, score, has) { const el = $('#best'), over = score > goal.best; el.textContent = over ? 'New best' : (has ? 'Best ' : 'To beat ') + goal.best; el.classList.toggle('over', over); },
  /** the points of a line, where it was */
  plus(n, x, y) { const [a, b] = View.toWindow(x, y), el = make('b', 'plus', String(n)); el.style.left = a + 'px'; el.style.top = b + 'px'; el.style.fontSize = `calc(var(--c) * ${(.52 + Math.min(.7, n / 60)).toFixed(2)})`; $('#over-board').append(el); el.addEventListener('animationend', () => el.remove()); setTimeout(() => el.remove(), 2500); },
  say(text) { $('#say').textContent = text; },
  undo(can) { $('[data-act=undo]').disabled = !can; },
  who(name) { const el = $('[data-act=who]'); el.textContent = name; el.className = letters(name); el.hidden = !name; },
};
