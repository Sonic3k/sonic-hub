/* What is kept: who plays, the game each has going, and the games they have played. The portal's save service keeps it
   (client/sonic-save.js), so a game begun on one machine goes on on another; the browser holds a copy and the page
   never waits for the service. */
const Pieces = {
  /** a line of k balls of colour c as one letter, a whole band as a word */
  pack: list => list.map(p => String.fromCharCode(48 + (clamp(p.k, 5, 15) - 5) * 7 + p.c)).join(''),
  open: word => [...(word || '')].map(ch => { const v = ch.charCodeAt(0) - 48, k = 5 + Math.floor(v / 7); return { c: v % 7, k, n: Lines.points(k) }; }).filter(p => p.c >= 0 && p.k >= 5),
};
const Keep = {
  save: null, d: null,
  open(changed) { this.save = SonicSave({ api: LAB ? '' : CONFIG.api, game: CONFIG.game, onChange: changed }); this.take(); },
  blank: () => ({ v: 1, look: 'glass', next: 1, marks: 0, past: [], game: null }),
  /** reads the player who is playing; false when nobody is */
  take() { const c = this.save.current(); this.d = c ? Object.assign(this.blank(), JSON.parse(JSON.stringify(c.data || {}))) : null; return !!c; },
  write() {
    if (!this.d || !this.save.current()) return; const d = this.d;
    if (JSON.stringify(d).length > 58000) { const keep = new Set([...d.past].sort((a, b) => b.s - a.s).slice(0, 12)); for (let i = d.past.length - 1; i > 20 && JSON.stringify(d).length > 52000; i--) if (!keep.has(d.past[i])) d.past.splice(i, 1); }
    this.save.write(d);
  },
  get best() { return this.d ? this.d.past.reduce((m, g) => Math.max(m, g.s), 0) : 0; },
  /** a game that is over goes in with the others, the last one first; says where it stands among them (1 the best) */
  add(g) { const past = this.d.past; past.unshift(g); if (past.length > 400) past.pop(); return 1 + past.filter(o => o !== g && o.s >= g.s).length; },
  goal() { const past = this.d ? this.d.past : [], best = Math.max(100, this.best); return { usual: Band.usual(past, best), best }; },
};
