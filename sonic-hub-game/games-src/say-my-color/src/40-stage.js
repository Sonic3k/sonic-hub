/* The table: a sheet of paper with a label and a place to paint, a tin of pans or a sheet of stickers below it, and one
   brush. Everything a question needs is here; what is asked, and what happens then, is in 50-modes.js. */
const LEFT = { left: true };   // thrown to whoever is waiting when the player walks away
const Stage = (() => {
  const $ = (s, r = document) => r.querySelector(s), make = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e; }, esc = s => String(s).replace(/[&<>"]/g, c => `&#${c.charCodeAt(0)};`);
  let run = 0, going = 0, brushHex = null, brushAt = { x: 0, y: 0, r: 0 }, ready = null, seed = 1; const el = {};
  const wait = ms => { const me = run; return new Promise((ok, no) => setTimeout(() => me === run ? ok() : no(LEFT), ms)); }, frame = () => { const me = run; return new Promise((ok, no) => requestAnimationFrame(n => me === run ? ok(n) : no(LEFT))); };
  const calm = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
  async function anim(e, keys, o) { const me = run, a = e.animate(keys, { fill: 'both', easing: 'cubic-bezier(.3,.7,.3,1)', ...o }); try { await a.finished; } catch (x) { /* taken away */ } if (me !== run) throw LEFT; try { a.commitStyles(); } catch (x) { /* not on the page any more */ } a.cancel(); }
  function build() {
    el.play = $('#play'); el.page = $('#play .page'); el.prompt = $('#play .prompt'); el.area = $('#play .area'); el.note = $('#play .note'); el.tray = $('#play .tray'); el.brush = $('#brush'); el.page.style.backgroundImage = `url(${Paper.url()})`; let rt = 0; addEventListener('resize', () => { if (el.play.hidden) return; rest(0); clearTimeout(rt); rt = setTimeout(() => el.tray.querySelectorAll('.pan').forEach(b => { if (b.firstChild && b.clientWidth) Things.pan(b.firstChild, b.item.hex, b.clientWidth, b.clientHeight); }), 160); });
    // on a keyboard: a number takes that pan or that sticker, Enter goes on
    addEventListener('keydown', e => { if (el.play.hidden || e.ctrlKey || e.metaKey || e.altKey) return; const n = +e.key, go = el.page.querySelector('.next'); if (n >= 1 && n <= 9) { const b = [...el.area.querySelectorAll('.tap'), ...el.tray.querySelectorAll('.pan, .sticker')][n - 1]; if (b && !b.disabled) b.click(); } else if (go && (e.key === 'Enter' || e.key === ' ') && document.activeElement !== go) { e.preventDefault(); go.click(); } });
  }
  const at = (e, fx = 0.5, fy = 0.5) => { const r = e.getBoundingClientRect(); return { x: r.left + r.width * fx, y: r.top + r.height * fy }; };

  /* ── the brush ── */
  function dip(hex) { if (hex === brushHex && el.brush.firstChild) return; brushHex = hex; el.brush.replaceChildren(Things.brush(hex)); }
  const place = (x, y, r) => { brushAt = { x, y, r }; el.brush.style.transform = `translate(${x}px, ${y}px) rotate(${r}deg)`; };
  /** a new way for the brush ends the one it was on */
  async function move(x, y, r, ms) { const f = { ...brushAt }, t0 = performance.now(), me = run, my = ++going, e = p => p < 0.5 ? 2 * p * p : 1 - (2 - 2 * p) ** 2 / 2; if (calm()) ms *= 0.4; for (;;) { const n = await frame(), p = Math.min(1, Math.max(0, (n - t0) / Math.max(1, ms))), k = e(p), lift = Math.sin(p * Math.PI) * Math.min(26, ms * 0.06); if (me !== run || my !== going) return; place(f.x + (x - f.x) * k, f.y + (y - f.y) * k - lift, f.r + (r - f.r) * k); if (p >= 1) return; } }
  /** lies down at the edge of the table, out of the way of the pans */
  function rest(ms = 320) { const r = el.page.getBoundingClientRect(), wide = innerWidth > innerHeight, x = wide ? r.right - 30 : innerWidth - 27, y = r.top + r.height * (wide ? 0.62 : 0.5); if (!ms) place(x, y, 62); else move(x, y, 62, ms).catch(() => {}); }

  /* ── the paper ── */
  function clear() { run++; el.area.replaceChildren(); el.area.style.marginTop = el.area.style.transform = ''; el.note.replaceChildren(); el.prompt.textContent = ''; el.page.querySelectorAll('.label, .tick, .next').forEach(e => e.remove()); ready = null; }
  const say = (text, cls = '') => { el.prompt.className = 'prompt ' + cls; el.prompt.textContent = text; }, note = (html, cls = '') => { el.note.className = 'note ' + cls; el.note.innerHTML = html; if (html) el.note.animate([{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 260, easing: 'ease-out' }); };
  /** what is painted makes room for what is told: up the sheet, as far as the words need and the sheet allows */
  function room() {
    const all = [...el.area.querySelectorAll('.swatch')]; if (!all.length) return; const old = new DOMMatrixReadOnly(getComputedStyle(el.area).transform).m42, rs = all.map(e => e.getBoundingClientRect()), low = Math.max(...rs.map(r => r.bottom)) - old, high = Math.min(...rs.map(r => r.top)) - old, pg = el.page.getBoundingClientRect(), text = el.note.getBoundingClientRect(), free = Math.max(0, high - pg.top - 12), want = Math.max(el.play.classList.contains('no-head') ? 0 : innerHeight * 0.05, low - text.top + 4);
    el.area.style.transform = `translateY(${-Math.min(free, want)}px)`;
  }
  /** where on the paper a wash goes, in the area's own pixels */
  function spot(kind = 'main') {
    if (kind.w) return kind; const W = el.area.clientWidth, H = el.area.clientHeight, w = Math.min(W * 0.9, 470, H * 1.9), h = Math.min(H * 0.96, w * 0.62); if (kind === 'main') return { x: (W - w) / 2, y: (H - h) / 2, w, h };
    const hw = Math.min(W * 0.47, 260, H * 1.5), hh = Math.min(H * 0.94, hw * 0.7), gap = Math.max(4, W * 0.02); return { x: kind === 'left' ? W / 2 - gap / 2 - hw : W / 2 + gap / 2, y: (H - hh) / 2, w: hw, h: hh };
  }
  /** a swatch sheet: where its four washes go, and the place under them that a label can fall to. Until one does, the
      four lie in the middle of the sheet, lower by `lift` */
  function four() {
    const W = el.area.clientWidth, H = el.area.clientHeight, cols = W > H * 1.7 ? 4 : 2, rows = 4 / cols, g = Math.max(9, Math.min(24, W * 0.03)), fh = Math.max(84, Math.min(132, H * 0.24)), w = Math.min((W - g * (cols - 1)) / cols, 320), h = Math.min((H - fh - g * rows) / rows, w * 0.98), x = (W - w * cols - g * (cols - 1)) / 2, y = Math.max(0, (H - (h + g) * rows - fh) / 2), fw = Math.min(W * 0.7, fh * 2.2);
    return { at: [0, 1, 2, 3].map(i => ({ x: x + (i % cols) * (w + g), y: y + Math.floor(i / cols) * (h + g), w, h })), foot: { x: (W - fw) / 2, y: y + rows * (h + g), w: fw, h: fh }, lift: Math.max(0, (H + el.note.offsetHeight - (h + g) * rows + g) / 2 - y) };
  }
  const faint = hex => { const [L, C] = Colour.lch(hex); return L > 0.945 && C < 0.065; };
  /** gets a wash ready before it is needed: working out where the water runs takes a moment */
  function prepare(kind = 'main') { const s = spot(kind); if (s.w < 30 || s.h < 30) return null; seed = seed % 97 + 1; const c = make('canvas', 'wash'), k = seed, w = new Wash(c, { w: s.w, h: s.h, shape: Shapes.swatch(s.w, s.h, k), order: Shapes.zigzag(s.w, s.h, 3, k), seed: k, dry: k % 2 ? (x, y) => (x - s.w * 0.76) / (s.w * 0.3) * (0.5 + 0.5 * Math.sin(y * 0.09 + k)) : 0 }); return ready = { kind, s, c, w }; }
  /** a box ruled in pencil where the paint is to go; it stays under the paint */
  function ruled(s = spot('main'), into = el.area) {
    const [c, g] = Things.canvas(s.w, s.h), n = Paper.noise(seed + 40, 9), e = 13, q = [[e, e], [s.w - e, e], [s.w - e, s.h - e], [e, s.h - e]]; c.className = 'ruled'; Object.assign(c.style, { left: s.x + 'px', top: s.y + 'px' }); g.lineCap = 'round';
    q.forEach((a, i) => { const b = q[(i + 1) % 4], L = Math.hypot(b[0] - a[0], b[1] - a[1]), ux = (b[0] - a[0]) / L, uy = (b[1] - a[1]) / L, over = 4 + n(i * 0.21, 0.4) * 7; for (let t = -over; t < L + over * 0.7; t += 3) { const w = (n((t + 20) / L, i * 0.23) - 0.5) * 2.2, v = (n((t + 23) / L, i * 0.23) - 0.5) * 2.2; g.strokeStyle = `rgba(88,78,70,${0.2 + n(t / 60, i * 0.31 + 0.1) * 0.3})`; g.lineWidth = 1.15; g.beginPath(); g.moveTo(a[0] + ux * t - uy * w, a[1] + uy * t + ux * w); g.lineTo(a[0] + ux * (t + 3) - uy * v, a[1] + uy * (t + 3) + ux * v); g.stroke(); } }); into.append(c); return c;
  }
  function lay(kind, hex, into = el.area) { const r = ready && ready.kind === kind ? ready : prepare(kind); ready = null; const box = make('div', 'swatch'); Object.assign(box.style, { left: r.s.x + 'px', top: r.s.y + 'px', width: r.s.w + 'px', height: r.s.h + 'px' }); const solid = faint(hex); if (solid) box.append(make('i', 'toned')); const old = kind === 'main' && el.area.querySelector(':scope > .ruled'); if (old) { if (solid) old.remove(); else { old.style.left = old.style.top = 0; box.append(old); } } box.append(r.c); into.append(box); r.w.dye(hex, solid); box.wash = r.w; box.hex = hex; box.size = r.s; return box; }
  /** paints a wash: the brush goes to the pan, takes the colour and lays it on the paper */
  async function paint(hex, { kind = 'main', pan = null } = {}) {
    if (pan) { const p = at(pan, 0.52, 0.62); await move(p.x, p.y, 52, 190); dip(hex); Sound.dip(); pan.classList.add('dipped'); pan.animate([{ transform: 'scale(1)' }, { transform: 'scale(.965)' }, { transform: 'scale(1)' }], { duration: 240 }); await move(p.x + 14, p.y - 6, 46, 130); } else dip(hex);
    const box = lay(kind, hex), { w, h } = box.size, o = () => { const r = box.getBoundingClientRect(); return r; }, rows = 3, from = o(); await move(from.left + 16, from.top + h / rows / 2, 42, 190); const t0 = performance.now(), ms = (calm() ? 260 : 640); Sound.stroke(ms / 1000);
    for (;;) { const n = await frame(), p = Math.min(1, Math.max(0, (n - t0) / ms)), q = p * rows, r = Math.min(rows - 1, Math.floor(q)), f = Math.min(1, q - r), b = o(); box.wash.draw(p, 1); place(b.left + 14 + (r % 2 ? 1 - f : f) * (w - 28), b.top + (r + 0.5) * h / rows + Math.sin(q * 5) * 4, 42 + (r % 2 ? 1 - f : f) * 12); if (p >= 1) break; }
    rest(); dry(box); return box;
  }
  /** the rim darkens as the water goes */
  async function dry(box) { const t0 = performance.now(), ms = 700; try { for (;;) { const n = await frame(), p = Math.min(1, (n - t0) / ms); if (box.full) return; box.wash.draw(1, 1 - p); if (p >= 1) return; } } catch (e) { /* the sheet has been changed */ } }
  /** a wash that is there already, or comes up without a brush */
  async function show(hex, kind = 'main', ms = 420, into = el.area) { const box = lay(kind, hex, into); if (ms) { const t0 = performance.now(); for (;;) { const n = await frame(), p = Math.min(1, (n - t0) / ms); box.wash.draw(p, 1); if (p >= 1) break; } } else box.wash.draw(1, 1); dry(box); return box; }
  /** makes room: the wash that is there goes over to the left, smaller; the name on it stays as large as it was */
  async function aside(box) { const s = spot('left'), b = box.size, k = Math.min(s.w / b.w, s.h / b.h); box.style.transformOrigin = '0 0'; box.querySelectorAll('.label.stuck').forEach(l => { l.style.transition = 'transform .33s'; l.style.transform += ` scale(${Math.min(1, b.w * k * 0.92 / l.offsetWidth) / k})`; }); await anim(box, [{ transform: 'none' }, { transform: `translate(${s.x - b.x + (s.w - b.w * k) / 2}px, ${s.y - b.y + (s.h - b.h * k) / 2}px) scale(${k})` }], { duration: 330 }); box.aside = true; }

  /* ── labels ── */
  const EAR = '<svg class="ear" viewBox="0 0 24 24"><path class="cone" d="M4 9.500h3.500L12 5.500v13l-4.500-4H4z"/><path d="M15 9.200c1.600 1.600 1.600 4 0 5.600M17.600 6.800c3 3 3 7.400 0 10.400"/></svg>';
  function label(name, cls = '', sayIt = '') { const e = make('button', 'label ' + cls, `<b>${esc(name)}</b>${sayIt ? `<small>${esc(sayIt)}${EAR}</small>` : ''}`); e.type = 'button'; return e; }
  /** the big label at the head of the paper. A tap on it says the name */
  function head(p, o = {}) { const e = label(p.name, 'head', o.say === false ? '' : p.say); if (o.ink) { e.querySelector('b').style.color = o.ink; e.classList.add('inked'); } e.setAttribute('aria-label', `${p.name}. ${t('say')}`); e.addEventListener('click', () => Sound.say(p.name)); el.page.append(e); e.style.top = el.prompt.offsetTop + Math.max(20, el.prompt.offsetHeight) + 8 + 'px'; el.area.style.marginTop = e.offsetHeight + 16 + 'px'; e.animate([{ transform: 'translate(-50%, -14px) rotate(-3deg) scale(1.12)', opacity: 0 }, { transform: 'translate(-50%, 0) rotate(-1deg)', opacity: 1 }], { duration: 260, easing: 'cubic-bezier(.2,.9,.3,1.2)' }); return e; }
  /** carries a label from where it is onto a wash, and presses it down */
  async function stick(e, box, { tilt = -2, small = false, ms = 330, y = 0.8 } = {}) {
    const a = e.getBoundingClientRect(), f = make('div', e.className.replace('head', '') + ' flying', e.innerHTML); Object.assign(f.style, { left: a.left + 'px', top: a.top + 'px', width: a.width + 'px', height: a.height + 'px' }); document.body.append(f); e.classList.add('gone'); Sound.peel(); const b = box.getBoundingClientRect(), k = small ? Math.min(1, b.width * 0.8 / a.width) : 1, x = b.left + b.width / 2 - a.left - a.width / 2, yy = b.top + b.height * y - a.top - a.height / 2;
    try { await anim(f, [{ transform: 'none' }, { transform: 'translate(0, -8px) rotate(3deg) scale(1.05)', offset: 0.22 }, { transform: `translate(${x}px, ${yy - 10}px) rotate(${tilt + 4}deg) scale(${k * 1.08})`, offset: 0.82 }, { transform: `translate(${x}px, ${yy}px) rotate(${tilt}deg) scale(${k})` }], { duration: calm() ? 120 : ms }); } finally { f.remove(); }
    Sound.stick(); const s = make('div', 'label stuck' + (small ? ' small' : ''), e.innerHTML), nm = e.querySelector('b').textContent; s.addEventListener('click', () => Sound.say(nm)); box.append(s); const bw = box.getBoundingClientRect().width / box.size.w; s.style.transform = `translate(-50%, -50%) rotate(${tilt}deg) scale(${k / bw})`; s.style.top = y * 100 + '%'; return s;
  }
  function tick(e) { const s = make('i', 'tick', '<svg viewBox="0 0 60 46"><path pathLength="1" d="M5 25c5 4 9 9 13 16C25 25 38 11 56 4"/></svg>'); e.append(s); return s; }

  /* ── the tray ── */
  /** a tin of pans. items: [{ id?, hex }]. Calls back with the pan that was tapped */
  function tin(items, onTap, { cols = items.length === 3 ? 3 : items.length === 6 ? 3 : 2, slots = false } = {}) {
    const tr = el.tray; tr.className = 'tray is-tin' + (slots ? ' slots' : ''); tr.replaceChildren(); const inner = make('div', 'pans'); inner.style.setProperty('--cols', cols); tr.append(inner); const pans = items.map((it, i) => { const b = make('button', 'pan'); b.type = 'button'; b.item = it; b.setAttribute('aria-label', `${i + 1}`); inner.append(b); if (slots) b.append(make('span', 'slot')); b.addEventListener('click', () => { if (!b.disabled) onTap(b, i); }); return b; });
    requestAnimationFrame(() => pans.forEach((b, i) => { if (!b.isConnected) return; const face = make('span', 'face'); b.prepend(face); Things.pan(face, b.item.hex, b.clientWidth, b.clientHeight); if (!calm()) b.animate([{ transform: 'translateY(-16px) scale(1.04)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 230, delay: i * 45, fill: 'backwards', easing: 'cubic-bezier(.2,.8,.3,1.15)' }); })); setTimeout(() => Sound.clack(), 60); return pans;
  }
  /** a tape with a name on a pan, once it has told */
  function tell(pan, name, good = false) { if (pan.querySelector('.tag')) return; const s = make('span', 'tag' + (good ? ' good' : ''), esc(name)); pan.append(s); pan.setAttribute('aria-label', name); }
  /** a sheet of stickers, one name on each */
  function sheet(names, onTap, { cols = 2 } = {}) { const tr = el.tray; tr.className = 'tray is-sheet'; tr.replaceChildren(); const inner = make('div', 'stickers'); inner.style.setProperty('--cols', cols); tr.append(inner); const r = names.map((n, i) => { const cell = make('div', 'cell'), e = label(n, 'sticker'); cell.append(e); inner.append(cell); e.addEventListener('click', () => { if (!e.disabled) onTap(e, i); }); if (!calm()) cell.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 160, delay: i * 35, fill: 'backwards' }); return e; }); return r; }
  /** waits for the player: a tap on Next, or anywhere on the paper */
  function go(text = t('next'), strict = false) { const me = run; return new Promise((ok, no) => { const b = make('button', 'next', esc(text)); b.type = 'button'; el.page.append(b); const f = e => { if (e.target.closest('.label') || strict && e.target !== b) return; el.page.removeEventListener('click', f); clearInterval(dog); b.remove(); Sound.tap(); ok(); }; const dog = setInterval(() => { if (me !== run) { clearInterval(dog); el.page.removeEventListener('click', f); no(LEFT); } }, 300); setTimeout(() => el.page.addEventListener('click', f), 60); }); }
  /** once the pans are on the table */
  const soon = kind => { wait(340).then(() => { if (!ready) prepare(kind); }).catch(() => {}); };
  return { build, el, $, make, esc, wait, frame, anim, at, move, rest, dip, place, clear, say, note, room, EAR, spot, four, prepare, soon, ruled, lay, paint, show, aside, label, head, stick, tick, tin, tell, sheet, go, faint, calm, leave() { run++; }, get run() { return run; } };
})();
