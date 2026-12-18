/* What the player knows, and what to ask next. For each paint: how well it is known (0 not met, 1 met, up to 5), when
   it was last asked, when it is due again, how often right and wrong. And which two they take for each other: those
   are put side by side more often, until they are not mixed up any more. */
const MIN = 60000, WAIT = [0, 0.2, 15, 60 * 20, 60 * 24 * 3, 60 * 24 * 9].map(m => m * MIN);   // how long a paint can be left alone, by how well it is known
class Memory {
  constructor(data) { this.take(data); }
  /** another player's, or this one's as another device left it. p: the paints, x: the pairs mixed up, art: the pictures painted */
  take(data) { this.d = data && data.p ? data : { p: {}, x: {}, art: {} }; for (const k of ['p', 'x', 'art']) this.d[k] = this.d[k] || {}; return this; }
  of(id) { const a = this.d.p[id]; return a ? { level: a[0], at: a[1], due: a[2], right: a[3], wrong: a[4] } : { level: 0, at: 0, due: 0, right: 0, wrong: 0 }; }
  level(id) { const a = this.d.p[id]; return a ? a[0] : 0; }
  pair(a, b) { return a < b ? a + '|' + b : b + '|' + a; }
  mixed(a, b) { return this.d.x[this.pair(a, b)] || 0; }
  /** the paint was asked. took: the paint it was taken for, if it was. hard: this kind of question counts for more */
  asked(id, right, now, { took = null, hard = false, first = true } = {}) {
    const a = this.d.p[id] || [0, 0, 0, 0, 0], was = a[0], apart = now - a[1] > 10 * MIN; let l = was;
    if (right) { l = was === 0 ? 1 : was < 3 ? was + 1 : apart || hard && was < 4 ? Math.min(5, was + 1) : was; if (first) a[3]++; } else { l = Math.max(1, was > 3 ? was - 2 : was - 1); a[4]++; }
    a[0] = l; a[1] = now; a[2] = now + WAIT[l]; this.d.p[id] = a;
    if (took && took !== id) { const k = this.pair(id, took); this.d.x[k] = Math.min(6, (this.d.x[k] || 0) + (right ? 0 : 2)); } return { was, level: l };
  }
  /** told two apart that used to be mixed up */
  toldApart(a, b) { const k = this.pair(a, b); if (this.d.x[k]) { this.d.x[k] -= 1; if (this.d.x[k] <= 0) delete this.d.x[k]; } }
  quarrels() { return Object.entries(this.d.x).filter(([, n]) => n >= 3).sort((a, b) => b[1] - a[1]).map(([k]) => k.split('|')); }
  met(list = PAINTS) { return list.filter(p => this.level(p.id) > 0); }
  known(list = PAINTS) { return list.filter(p => this.level(p.id) >= 3); }
  due(now) { return this.met().filter(p => this.of(p.id).due <= now).sort((a, b) => this.need(b.id, now) - this.need(a.id, now)); }
  /** how much a paint wants asking */
  need(id, now) { const m = this.of(id); if (!m.level) return 3; const late = (now - m.due) / (WAIT[m.level] + MIN * 5), mix = Object.entries(this.d.x).reduce((s, [k, n]) => s + (k.split('|').includes(id) ? n : 0), 0); return (5 - m.level) * 0.8 + Math.max(-1, Math.min(2, late)) + Math.min(2, mix * 0.3); }
}
if (typeof module !== 'undefined') module.exports = { Memory, WAIT, MIN };
