/* One sitting: the questions one after another, a dot for each at the head of the table, and what came of it. */
const Round = (() => {
  const S = Stage, { $, make, esc } = S, NOHEAD = new Set(['name', 'drop', 'labels', 'stray']);
  async function play(list, { mem, keep, title }) {
    const root = $('#play'), dots = $('.dots'), before = new Map(), log = []; let streak = 0, right = 0; const ids = [...new Set(list.flatMap(q => q.ids || [q.id]))]; ids.forEach(i => before.set(i, mem.level(i))); dots.replaceChildren(...list.map(() => make('i'))); S.rest(0); $('#brush').hidden = false; S.dip(null);
    for (let i = 0; i < list.length; i++) {
      const q = list[i], dot = dots.children[i]; S.clear(); root.classList.toggle('no-head', NOHEAD.has(q.kind)); root.classList.toggle('six', q.kind === 'labels'); root.classList.toggle('whole', q.kind === 'stray'); dot.classList.add('now'); Sound.streak(streak); if (i) Sound.page(); const r = await Modes[q.kind](q), now = Date.now();
      if (q.kind === 'labels') for (const e of r.each) { const k = mem.asked(e.id, e.right, now, { took: e.took }); log.push({ id: e.id, right: e.right, took: e.took, ...k }); } else if (q.kind === 'quarrel') { for (let k = 0; k < (r.right ? 2 : 1); k++) mem.toldApart(...q.pair); } else { const k = mem.asked(q.id, r.right, now, { took: r.took, hard: q.kind !== 'pick' }); if (r.right) for (const c of q.label ? [q.label] : q.choices || []) if (c !== q.id) mem.toldApart(q.id, c); log.push({ id: q.id, right: r.right, took: r.took, ...k }); }
      if (r.right) { right++; streak++; } else streak = 0; dot.classList.remove('now'); dot.classList.add(r.right ? 'ok' : 'no'); dot.style.setProperty('--c', paintOf(q.id || q.ids ? (q.id || q.ids[i % 6]) : q.pair[0]).hex); keep();
      if (i === list.length - 1 && q.kind !== 'quarrel') { const p = mem.quarrels()[0]; if (p && p.some(x => ids.includes(x))) { const order = Ask.shuffle([p[0], p[1], p[0], p[1], p[Math.random() * 2 | 0], p[Math.random() * 2 | 0]], Math.random); list.push({ kind: 'quarrel', pair: p, order }); dots.append(make('i')); } }
    }
    return { right, of: list.length, ids, before, log };
  }
  /** the sheet at the end: what was painted, all together */
  async function sum(res, { mem, again, home, look, more }) {
    S.clear(); const root = $('#play'); root.classList.add('no-head'); root.classList.remove('six', 'whole'); Sound.done(); S.say(t('right', { n: res.right, m: res.of })); const g = make('div', 'sum' + (res.ids.length > 6 ? ' many' : '')); S.el.area.append(g); const missed = new Map(); res.log.filter(l => !l.right && l.took).forEach(l => missed.set(mem.pair(l.id, l.took), [l.id, l.took])); const m = [...missed.values()][0];
    const ways = [...(more ? [[t('more', { row: more.name }), more.go]] : []), [t('again'), again], [t('home'), home]]; S.sheet(ways.map(w => w[0]), (e, i) => ways[i][1](), { cols: 1 }); if (m) S.note(`${esc(t('mixed'))}: ${esc(paintOf(m[0]).name)}, ${esc(paintOf(m[1]).name)}.`); for (const id of res.ids) { const b = Home.swatch(id, () => look(id)); g.append(b); await S.wait(70); }
  }
  return { play, sum };
})();
