/* Makes the questions. Every question has one right answer, and whoever knows the colours can always see which: no two
   things to choose from are nearer to each other than the eye can part, and the harder it gets the nearer they come. */
const Ask = (() => {
  const LAB = new Map(), lab = id => { if (!LAB.has(id)) LAB.set(id, Colour.lab(paintOf(id).hex)); return LAB.get(id); }, OK = new Map(), ok = hex => { if (!OK.has(hex)) { const [L, C, h] = Colour.lch(hex), r = h * Math.PI / 180; OK.set(hex, [L, C * Math.cos(r), C * Math.sin(r)]); } return OK.get(hex); };
  /** how far apart two colours look; a strong and a dull one of the same hue are further apart than CIEDE2000 alone says */
  const gapHex = (p, q) => { const a = ok(p), b = ok(q); return Math.max(Colour.far(p, q), 85 * Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2])); }, GAP = new Map(), gap = (a, b) => { const k = a < b ? a + b : b + a; if (!GAP.has(k)) GAP.set(k, gapHex(paintOf(a).hex, paintOf(b).hex)); return GAP.get(k); };
  const shuffle = (a, r) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  /** how near the others may come, by how well the paint is known: [nearest allowed, furthest wanted] */
  const NEAR = [[26, 70], [20, 60], [13, 42], [9, 28], [7.5, 20], [7.5, 17]];
  /** paints to set beside this one, out of `from` */
  function beside(id, n, level, from, mem, r) {
    const [lo, hi] = NEAR[Math.min(5, level)], out = [], fits = (c, floor) => c !== id && !out.includes(c) && gap(c, id) >= floor && out.every(o => gap(o, c) >= Math.min(floor, 9)); const pool = from.map(p => p.id || p);
    if (mem && level >= 2) for (const c of pool.filter(c => c !== id && mem.mixed(id, c) > 0 && gap(id, c) >= 7.5).sort((a, b) => mem.mixed(id, b) - mem.mixed(id, a)).slice(0, 2)) if (fits(c, 7.5)) out.push(c);
    for (const [floor, roof] of [[lo, hi], [lo, hi * 1.6], [lo * 0.8, 200], [9, 200], [7.5, 200]]) { const c = shuffle(pool.filter(c => fits(c, floor) && gap(c, id) <= roof), r); for (const q of c) { if (out.length >= n) break; if (fits(q, floor)) out.push(q); } if (out.length >= n) break; }
    return out.slice(0, n);
  }
  /** colours that are almost this one: moved a little in lightness, strength or hue, all as far from it as from each other */
  function almost(hex, n, step, r) {
    const [L, C, h] = Colour.lch(hex), out = [], ways = []; for (let i = 0; i < 320; i++) { const a = r() * 6.283, b = Math.acos(2 * r() - 1), k = 0.04 + r() * (i < 120 ? 0.1 : 0.22); ways.push([Math.max(0.12, Math.min(0.985, L + Math.cos(b) * k * 0.9)), Math.max(0.004, C + Math.sin(b) * Math.cos(a) * k * 0.6), h + Math.sin(b) * Math.sin(a) * k * 0.6 / Math.max(0.05, C) * 57]); }
    for (const tol of [1.35, 1.8, 2.6, 4]) { for (const w of ways) { if (out.length >= n) break; const q = Colour.hex(w), d = gapHex(q, hex); if (d >= step && d <= step * tol && out.every(o => gapHex(o, q) >= step * 0.8)) out.push(q); } if (out.length >= n) break; } return out.slice(0, n);
  }
  /** a swatch sheet: the paint whose label is wrong, the name it wears, and three that wear their own. The wrong name is
      one that is easily taken for the right one, yet far enough off to be seen without its colour to compare */
  function stray(id, from, mem, r, level) {
    const pool = from.map(p => p.id || p).filter(c => c !== id), far = [11, 9, 0].map(d => pool.filter(c => gap(c, id) >= d)).find(l => l.length), near = far.sort((a, b) => gap(a, id) - 12 * mem.mixed(id, a) - gap(b, id) + 12 * mem.mixed(id, b)), label = near[Math.floor(r() * Math.min(near.length, level >= 3 ? 2 : 3))];
    const own = []; for (const floor of [9, 7.5, 0]) for (const c of shuffle(pool.filter(c => c !== label), r)) if (own.length < 3 && !own.includes(c) && [id, ...own].every(o => gap(o, c) >= floor)) own.push(c); return { label, choices: shuffle([id, ...own], r) };
  }
  /** the questions of one sitting with a row of six */
  function row(key, mem, r, now) {
    const ids = ROWS[key], box = paintOf(ids[0]).box, pool = PAINTS.filter(p => p.box <= box && (p.box === box || mem.level(p.id) > 0)), order = shuffle([...ids], r).sort((a, b) => Math.sign(mem.level(a)) - Math.sign(mem.level(b))), q = [], lv = {}; ids.forEach(i => { lv[i] = mem.level(i); });
    const add = (kind, id, o = {}) => { q.push({ kind, id, ...o }); lv[id]++; }, twist = { first: 'ink', everyday: 'ink', screens: 'drop', light: 'ink', heard: 'drop', reds: 'near', oranges: 'mix', pinks: 'drop', purples: 'mix', blues: 'ink', greens: 'near', field: 'drop', cloth: 'near', earths: 'mix', oldblues: 'near', coppers: 'drop', scarlets: 'near', odd: 'ink', oddest: 'drop' }[key];
    order.forEach((id, i) => { add(i % 3 === 2 && box === 0 ? 'name' : 'pick', id, { fresh: !mem.level(id) }); if (i >= 1) add(i % 2 ? 'name' : 'pick', order[i - 1]); }); add('name', order[5]);
    const t = shuffle([...ids], r); add(twist, t[0]); add('stray', t[1]); add(twist, t[2]); if (box) add('near', t[3]); q.push({ kind: 'labels', ids: shuffle([...ids], r) });
    return q.map((x, i) => x.ids ? x : dress(x, x.kind === 'stray' ? ids : pool, mem, r, Math.min(4, Math.max(x.fresh ? 0 : 1, mem.level(x.id) + (i > 8 ? 1 : 0)))));
  }
  /** gives a question its choices */
  function dress(x, pool, mem, r, level) {
    const p = paintOf(x.id), n = x.fresh && p.box < 2 ? 2 : 3; if (x.kind === 'near') return { ...x, hexes: shuffle([p.hex, ...almost(p.hex, 3, Math.max(7.5, 12 - level), r)], r) }; if (x.kind === 'mix') return x; if (x.kind === 'stray') return { ...x, ...stray(x.id, pool, mem, r, level) }; const c = shuffle([x.id, ...beside(x.id, n, x.kind === 'ink' ? 1 : level, pool, mem, r)], r); if (x.kind === 'ink') { const inks = pool.filter(q => q.id !== x.id && gap(q.id, x.id) > 25 && Colour.lch(q.hex)[0] < 0.8); return { ...x, choices: c, ink: (c.find(i => i !== x.id && Colour.lch(paintOf(i).hex)[0] < 0.8) || inks[Math.floor(r() * inks.length)].id) }; } return { ...x, choices: c };
  }
  /** the day's dozen: what is due, most wanted first, and no two alike in a row */
  function day(mem, r, now, n = 12) {
    const met = mem.met(), want = [...met].sort((a, b) => mem.need(b.id, now) - mem.need(a.id, now) + (r() - 0.5) * 0.6).slice(0, n), kinds = []; return shuffle(want, r).map((p, i) => { const l = mem.level(p.id), can = ['pick', 'name', 'name', ...(l >= 2 ? ['near', 'stray', 'drop'] : []), ...(l >= 3 ? ['mix', 'near'] : [])].filter(k => k !== kinds[i - 1]); const kind = can[Math.floor(r() * can.length)]; kinds.push(kind); return dress({ kind, id: p.id }, met.length >= 8 ? met : PAINTS.filter(q => q.box <= p.box), mem, r, l); });
  }
  return { gap, gapHex, beside, almost, stray, row, day, dress, shuffle };
})();
if (typeof module !== 'undefined') module.exports = { Ask };
