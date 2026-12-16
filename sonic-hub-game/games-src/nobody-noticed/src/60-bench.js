/* The bench: the picture above, the slab below it, the tubes in a row under the thumb. One loss at a time: squeeze,
   mix, hold the dab up against the picture, paint it in, keep it or wipe it off. Used by the museum's pictures, the
   crates of the night shift and a picture of the player's own; each says what comes before and after (`job`). */
const Bench = (() => {
  let el, eye, slab, gloss, stoneImg, job = null, panel = null, at = 0, phase = 'mix', load = null, undo = [], feeding = null, spotAt = null, raf = 0, knifeEl, squeezed = 0, moved = 0, taught = {}, lastMove = null, rackKeys = '';
  const $ = s => el.querySelector(s), FULL = 0.16;   // a slab holds this much paint to a cell, on the whole

  function build() {
    el = document.getElementById('bench'); eye = new Eye($('.view')); knifeEl = $('.knife');
    const view = $('.view');
    view.addEventListener('click', e => { if (phase !== 'mix' || at < 0 || (job.once && job.once())) return; const p = eye.over(e.clientX, e.clientY), L = panel.spots[at].L; if (Math.hypot((p.x - L.x) / L.rx, (p.y - L.y) / L.ry) < 1.15 && load) paintIn(); });   // a tap on the bare place itself paints it in too
    hold($('.slab'));
    $('.rag').addEventListener('click', wipeSlab); $('.back-one').addEventListener('click', goBack); $('.hint').addEventListener('click', hint); $('.paint').addEventListener('click', () => { if (load && phase === 'mix') paintIn(); else if (phase === 'mix') note(slab && slab.volume ? 'Stir it first.' : 'Squeeze some paint out first.'); });
    $('.off').addEventListener('click', wipeOff); $('.keep').addEventListener('click', keep); $('.leave').addEventListener('click', () => { if (job) job.leave(); });
    addEventListener('resize', () => { if (job) fit(); });
    document.addEventListener('visibilitychange', () => { if (document.hidden) { Sound.still(); stopFeeding(); } });
  }

  /** the knife follows a finger, a pen or a mouse over this canvas */
  function hold(sl) {
    sl.addEventListener('pointerdown', e => { if (phase !== 'mix' || spotAt !== null) return; e.preventDefault(); Sound.wake(); spotAt = e.pointerId; try { sl.setPointerCapture(e.pointerId); } catch (x) { /* an old browser */ } keepForUndo(); const p = place(e); slab.down(p.x, p.y); lastMove = { x: e.clientX, y: e.clientY, t: e.timeStamp }; el.classList.add('stirring'); showKnife(e); });
    sl.addEventListener('pointermove', e => { if (e.pointerId !== spotAt) { if (phase === 'mix' && e.pointerType === 'mouse') showKnife(e); return; } const all = e.getCoalescedEvents ? e.getCoalescedEvents() : []; for (const q of all.length ? all : [e]) { const p = place(q); slab.move(p.x, p.y); }
      const d = Math.hypot(e.clientX - lastMove.x, e.clientY - lastMove.y), dt = Math.max(1, e.timeStamp - lastMove.t); moved += d; if (slab.volume > 30) Sound.knife(d / dt * 1000); lastMove = { x: e.clientX, y: e.clientY, t: e.timeStamp }; showKnife(e); weigh(); if (moved > 260) teach('hold'); });
    const lift = e => { if (e.pointerId !== spotAt) return; spotAt = null; slab.up(); el.classList.remove('stirring'); weigh(); };
    sl.addEventListener('pointerup', lift); sl.addEventListener('pointercancel', lift); sl.addEventListener('contextmenu', e => e.preventDefault());
  }

  /* ── opening a piece of work ── */
  /** job: { panel, tubes, start, title, under(i) → small words, done(i, {hex, match}), after(all) , leave(), goal? } */
  function open(j) {
    if (!el) build(); job = j; panel = j.panel; eye.panel = panel; eye.at = null; phase = 'mix'; load = null; undo = []; $('.back-one').disabled = true; squeezed = 0; moved = 0; taught = j.teach ? {} : { all: true };
    $('.name').textContent = j.title || ''; tubes(j.tubes); if (slab) slab.wipe(slab.w); fit(true); eye.dab = null; at = -1; clearNote(); el.classList.remove('told');
    const first = j.start != null ? j.start : panel.spots.findIndex(s => !s.hex); eye.go(eye.whole(), 0); setTimeout(() => { if (job === j) face(first < 0 ? 0 : first); }, j.quick ? 60 : 750); if (!raf) raf = requestAnimationFrame(frame);
  }
  function close() { job = null; stopFeeding(); Sound.still(); cancelAnimationFrame(raf); raf = 0; }
  /** the same slab goes on from one loss to the next; another set of tubes gets a clean one */
  function tubes(keys) {
    const row = $('.tubes'); row.innerHTML = ''; row.style.setProperty('--n', keys.length);
    keys.forEach((k, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'tube'; b.dataset.tube = k; b.setAttribute('aria-label', `${Paint.TUBES[k].name}: press for a dab, hold for more`); b.innerHTML = `<span class="body" style="background-image:url(${art('tube-' + k)})"><i>${Paint.TUBES[k].name.replace('Ultram', 'Ultra&shy;m')}</i></span>`; row.append(b);
      b.addEventListener('pointerdown', e => { e.preventDefault(); Sound.wake(); try { b.setPointerCapture(e.pointerId); } catch (x) { /* as above */ } startFeeding(i, b); }); for (const ev of ['pointerup', 'pointercancel', 'lostpointercapture']) b.addEventListener(ev, stopFeeding); b.addEventListener('contextmenu', e => e.preventDefault());
      b.addEventListener('keydown', e => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); startFeeding(i, b); } }); b.addEventListener('keyup', stopFeeding); });
    if (rackKeys !== keys.join()) { rackKeys = keys.join(); slab = null; }
  }
  /** Sizes everything to the window. A slab that changes size starts clean: paint is not stretched. */
  function fit(force) {
    eye.top = $('.top').offsetHeight; eye.size(); if (at >= 0 && panel.spots[at]) eye.go(phase === 'done' ? eye.whole() : eye.close(panel.spots[at].L), 0);
    const c = $('.slab'), r = c.getBoundingClientRect(); if (!r.width) return; const W = r.width > 480 ? 340 : 300, H = Math.round(W * r.height / r.width);
    if (!slab || Math.abs(slab.h - H) > slab.h * 0.18 || slab.w !== W) { slab = new Slab(W, H, Paint.rack(job.tubes)); undo = []; load = null; }
    const d = Math.min(2, devicePixelRatio || 1), w = Math.round(r.width * d), h = Math.round(r.height * d);
    if (gloss && c.width === w && c.height === h && gloss.slab.w === slab.w && gloss.slab.h === slab.h) gloss.slab = slab; else { if (gloss && gloss.free) gloss.free(); c.width = w; c.height = h; gloss = shine(c); }
    gloss.stale = true; slab.touch(0, 0, slab.w - 1, slab.h - 1); rest(); tint();
  }
  function shine(c) { const st = canvasOf(1000, Math.round(1000 * slab.h / slab.w)), g = st.getContext('2d'); g.fillStyle = '#efece6'; g.fillRect(0, 0, st.width, st.height); if (stoneImg) g.drawImage(stoneImg, 0, 0, 1000, Math.max(800, st.height)); try { const g2 = new Gloss(c, slab, st); c.onwebglcontextlost = e => e.preventDefault(); c.onwebglcontextrestored = () => { gloss = null; if (job) fit(); }; return g2; } catch (e) { return new Matt(c.isConnected && c.getContext('2d') ? c : swap(c), slab, st); } }
  /** a canvas asked for WebGL once can never be drawn on plainly: another takes its place */
  function swap(c) { const n = c.cloneNode(); c.replaceWith(n); hold(n); return n; }

  /* ── one loss ── */
  function face(i) { at = i; phase = 'mix'; el.dataset.phase = 'mix'; const s = panel.spots[i]; eye.go(eye.close(s.L)); eye.dab = load ? { i, css: load.hex, t: 1 } : null; eye.dirty = true; dots(); $('.of').textContent = job.under ? job.under(i) : s.L.of; tint(); if (job.teach) { teach('squeeze'); if (panel.spots.some(q => q.hex) && !taught.glass) { taught.glass = true; note('A clean slab for a new colour. If you are stuck, the glass tells you what it wants.', 6500); } } }
  function dots() { const d = $('.dots'); d.innerHTML = ''; if (panel.spots.length < 2) return; panel.spots.forEach((s, i) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'dot' + (i === at ? ' on' : '') + (s.hex ? ' full' : ''); if (s.hex) b.style.background = s.hex; b.setAttribute('aria-label', `${s.L.of}${s.hex ? ', painted' : ', bare'}`); b.addEventListener('click', () => { if (phase === 'mix' && i !== at) { if (s.hex) { panel.put(i, null); eye.dirty = true; } face(i); Sound.tap(); } }); d.append(b); }); }
  const place = e => { const r = $('.slab').getBoundingClientRect(), lift = e.pointerType === 'touch' ? 22 : 0; return { x: (e.clientX - r.left) / r.width * slab.w, y: (e.clientY - lift - r.top) / r.height * slab.h }; };
  function showKnife(e) { const r = $('.bed').getBoundingClientRect(); knifeEl.style.transform = `translate(${e.clientX - r.left}px, ${e.clientY - (e.pointerType === 'touch' ? 22 : 0) - r.top}px)`; knifeEl.classList.add('held'); }
  function rest() { const r = $('.bed').getBoundingClientRect(), s = $('.slab').getBoundingClientRect(); knifeEl.classList.remove('held'); knifeEl.style.transform = `translate(${s.right - r.left - 78}px, ${r.height * 0.36}px)`; }
  /** what is on the knife now: its colour goes to the dab in the picture, the blade and the brush */
  function weigh() { const k = slab.knife, p = k || (load && load.p); if (!p) return; const u = slab.under(p.x, p.y, 9); if (u.volume < 12) return; const c = Paint.mix(slab.rack, u.amounts); load = { amounts: u.amounts, light: c, hex: Paint.hex(c), p: { x: p.x, y: p.y } }; tint(); }
  function tint() { el.classList.toggle('loaded', !!load); if (load) { el.style.setProperty('--load', load.hex); if (phase === 'mix' && at >= 0) { eye.dab = { i: at, css: load.hex, t: 1 }; eye.dirty = true; } } else { eye.dab = null; eye.dirty = true; } $('.paint').disabled = !load; }

  /* ── squeezing ── */
  function startFeeding(i, b) {
    if (phase !== 'mix' || feeding || spotAt !== null) return; if (slab.volume > slab.w * slab.h * FULL) { note('No more room. The rag wipes it clean.'); Sound.off(); return; }
    keepForUndo(); const p = slab.room(...heart()); feeding = { i, b, t: performance.now(), from: performance.now(), owed: 40 }; b.classList.add('pressed'); slab.open(i, p.x, p.y); Sound.squeeze();
  }
  function stopFeeding() { if (!feeding) return; const f = feeding; feeding = null; f.b.classList.remove('pressed'); slab.feed(Math.max(0, f.owed)); slab.shut(); squeezed++; if (squeezed >= 2) teach('stir'); else teach('more'); if (load) weigh(); }
  /** the middle of the paint there is, or of where the knife last worked */
  function heart() { if (load && slab.lie(load.p.x, load.p.y, 14) > 0.05) return [load.p.x, load.p.y]; const { w, h, H } = slab; let s = 0, x = 0, y = 0; for (let j = 0; j < h; j += 4) for (let i = 0; i < w; i += 4) { const v = H[j * w + i]; s += v; x += v * i; y += v * j; } return s > 0.5 ? [x / s, y / s] : []; }
  function keepForUndo() { undo.push({ s: slab.keep(), load }); if (undo.length > 8) undo.shift(); $('.back-one').disabled = false; }
  function goBack() { if (phase !== 'mix' || !undo.length || spotAt !== null || feeding) return; const u = undo.pop(); slab.back(u.s); load = u.load; tint(); Sound.tap(); $('.back-one').disabled = !undo.length; }
  function wipeSlab() { if (phase !== 'mix' || !slab.volume || spotAt !== null || feeding) return; keepForUndo(); Sound.wipe(); const t0 = performance.now(), rag = $('.wiping'), r = $('.slab').getBoundingClientRect(); rag.classList.add('on'); const go = now => { if (!slab) return; const t = Math.min(1, (now - t0) / 520), x = (t * 1.2 - 0.1); slab.wipe(x * slab.w); rag.style.transform = `translate(${x * r.width - 60}px, ${r.height * (0.5 + 0.22 * Math.sin(t * 12)) - 60}px) rotate(${Math.sin(t * 12) * 14}deg)`; if (t < 1) requestAnimationFrame(go); else { slab.wipe(slab.w); rag.classList.remove('on'); } }; requestAnimationFrame(go); load = null; tint(); clearNote(); }

  /* ── painting it in ── */
  function paintIn() {
    const i = at, s = panel.spots[i], L = s.L, hex = load.hex, want = Paint.fromHex(L.to), match = Paint.match(load.light, want), brush = $('.brush'); phase = 'paint'; el.dataset.phase = 'paint'; clearNote(); taught.all = true; eye.dab = { i, css: hex, t: 1 }; panel.put(i, hex, match, 0); s.wet = null; panel.stroke(i, L.x, L.y, 1);
    const rows = Math.max(3, Math.round(L.ry * 2 / 26)), path = []; for (let r = 0; r <= rows; r++) { const y = -1.12 + 2.24 * r / rows, half = Math.sqrt(Math.max(0.12, 1.3 - y * y)); const a = [L.x - L.rx * half, L.y + L.ry * y], b = [L.x + L.rx * half, L.y + L.ry * (y + 0.6 / rows)]; path.push(...(r % 2 ? [b, a] : [a, b])); }
    const lens = []; let len = 0; for (let j = 1; j < path.length; j++) { len += Math.hypot(path[j][0] - path[j - 1][0], path[j][1] - path[j - 1][1]); lens.push(len); } const ms = 900 + rows * 70, t0 = performance.now(); let done = 0, turn = 0; brush.classList.add('on');
    const pos = d => { let j = 0; while (j < lens.length - 1 && lens[j] < d) j++; const a = path[j], b = path[j + 1], l0 = j ? lens[j - 1] : 0, q = (d - l0) / (lens[j] - l0 || 1); return [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, j]; };
    const go = now => { if (!job || panel.spots[i] !== s) { brush.classList.remove('on'); return; } const t = Math.min(1, (now - t0) / ms), d = len * (t < 0.5 ? 2 * t * t * 0.5 + t * 0.5 : t), r = Math.max(13, L.ry * 2 / rows * 0.95); for (; done < d; done += r * 0.28) { const [x, y, j] = pos(done); panel.stroke(i, x, y, r * 1.5); if (j !== turn) { turn = j; Sound.brush(); } }
      const [x, y] = pos(d), v = eye.inView(x, y); brush.style.transform = `translate(${v.x}px, ${v.y}px) rotate(${-24 + Math.sin(d / 40) * 7}deg)`; eye.dirty = true; if (t < 1) requestAnimationFrame(go); else { brush.classList.remove('on'); s.wet = null; eye.dab = null; eye.dirty = true; tell(i, hex, match); } };
    Sound.brush(); requestAnimationFrame(go);
  }
  function tell(i, hex, match) {
    phase = 'told'; el.dataset.phase = 'told'; const s = panel.spots[i], t = tierOf(match), off = match >= 99 ? [] : Paint.saidOf(Paint.fromHex(hex), Paint.fromHex(s.L.to)); dots();
    $('.pct').textContent = match.toFixed(match >= 100 ? 0 : 1); $('.verdict').textContent = TIERS[t].one; $('.how').textContent = t === TIERS.length - 1 || !off.length ? '' : howOff(off); $('.mine').style.background = hex; $('.theirs').style.background = s.L.to;
    Sound.hm(t >= TIERS.length - 2); if (t < 2) Sound.off(); if (job.teach && t < 3 && !taught.retry) { taught.retry = true; note('Not yet. Wipe it off, change the mix and try again. The glass tells you what it wants.', 7000); } const g = job.goal ? job.goal(match) : null; $('.keep').textContent = g && !g.ok ? 'Own up' : 'Keep it'; $('.off').hidden = !!(job.once && job.once(match)); $('.told').classList.remove('in'); void $('.told').offsetWidth; $('.told').classList.add('in');
  }
  function wipeOff() { if (phase !== 'told') return; Sound.wipe(); panel.put(at, null); if (job.again) job.again(at); face(at); }
  function keep() {
    if (phase !== 'told') return; const i = at, s = panel.spots[i]; Sound.paper(); const go = job.done(i, { hex: s.hex, match: s.match }); if (go === 'wait') { phase = 'done'; el.dataset.phase = 'done'; return; }
    const next = [...panel.spots.keys()].map(k => (i + 1 + k) % panel.spots.length).find(k => !panel.spots[k].hex); if (next != null) { face(next); if (slab.volume) wipeSlab(); return; }   // a clean slab for the next one; undo brings the old heap back
    phase = 'done'; el.dataset.phase = 'done'; eye.go(eye.whole(), 1300); const j = job; setTimeout(() => { if (job === j) j.after(panel.spots.map(q => ({ hex: q.hex, match: q.match }))); }, 1900);
  }

  /* ── help ── */
  let noteT = 0; function note(text, ms = 3600) { const n = $('.note'); n.textContent = text; n.classList.add('on'); clearTimeout(noteT); if (ms) noteT = setTimeout(clearNote, ms); }
  function clearNote() { clearTimeout(noteT); const n = $('.note'); if (n) n.classList.remove('on'); }
  const TEACH = { squeeze: ['Press a tube. Hold it and more comes out.', 0], more: ['Now another. What is it made of, that blue?', 0], stir: ['Drag across the slab to mix.', 0], hold: ['That dab in the hole is what’s on your knife. When it looks right, paint it in.', 0] };
  function teach(k) { if (taught.all || taught[k] || !job) return; taught[k] = true; const t = job.teach && job.teach[k] || TEACH[k][0]; note(t, TEACH[k][1]); }
  function hint() {
    if (phase !== 'mix') return; Sound.tap(); const want = Paint.fromHex(panel.spots[at].L.to), keys = slab.rack.keys, name = t => Paint.TUBES[keys[t]].name.toLowerCase();
    if (!load || !slab.volume) { const r = Paint.recipe(slab.rack, want).parts.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]); note(`Mostly ${name(r[0][1])}. Then ${r[1][0] > 0.2 ? 'some' : 'a little'} ${name(r[1][1])}.`, 6000); return; }
    const m = Paint.match(load.light, want), a = Paint.advice(slab.rack, load.amounts, want); if (m >= 97.5) { note('That’s it. Paint it in.', 5000); return; }
    if (!a || a.gain < 0.4) { note(m >= 90 ? 'Near enough to fool most people.' : 'Nothing you add will save that one. Wipe the slab and start clean.', 5000); return; }
    if (a.by > 2 || slab.volume * (1 + a.by) > slab.w * slab.h * FULL * 1.1) { note('That heap is a long way off. Wipe the slab and start clean.', 5000); return; }
    const by = a.by; note(`It wants ${by <= 0.04 ? 'the smallest touch of' : by <= 0.11 ? 'a touch of' : by <= 0.3 ? 'a little' : by <= 0.95 ? 'a good squeeze of' : 'a lot more'} ${name(a.tube)}.`, 6000);
  }

  function frame(now) {
    raf = requestAnimationFrame(frame); if (!job) return;
    if (feeding) { const dt = Math.min(60, now - feeding.t); feeding.t = now; feeding.owed += dt * Math.min(1.35, 0.34 + (now - feeding.from) / 900); const v = Math.min(feeding.owed, 34); slab.feed(v); feeding.owed -= v; if (slab.coil && slab.coil.out > 260) Sound.pour(); if (slab.volume > slab.w * slab.h * (FULL + 0.03)) stopFeeding(); }
    if (gloss) gloss.draw(); eye.tick(now);
  }
  return { open, close, stone: i => { stoneImg = i; }, get state() { return { phase, at, load, slab, panel, job, eye, squeezed }; }, _: { face, paintIn, keep, wipeOff, startFeeding, stopFeeding, weigh } };
})();

/** The slab on a browser that cannot draw it with light: the same paint, shaded plainly. */
class Matt {
  constructor(canvas, slab, stone) { this.c = canvas; this.g = canvas.getContext('2d'); this.slab = slab; this.stone = stone; this.small = canvasOf(slab.w, slab.h); this.q = this.small.getContext('2d'); this.d = this.q.createImageData(slab.w, slab.h); }
  draw() {
    const s = this.slab; if (!s.dirty && !this.stale) return false; this.stale = false; s.colour(); const { w, h, H, rgb } = s, d = this.d.data;
    for (let y = 1; y < h - 1; y++) for (let x = 1, c = y * w + 1; x < w - 1; x++, c++) { const o = c * 4, a = rgb[o + 3]; if (!a) { d[o + 3] = 0; continue; } const sl = (H[c + 1] - H[c - 1]) * 0.5 + (H[c + w] - H[c - w]) * 0.7, k = Math.max(0.55, Math.min(1.25, 1 + sl * 0.9)), sp = sl > 0.16 && sl < 0.34 ? 70 : 0; for (let j = 0; j < 3; j++) d[o + j] = Math.min(255, rgb[o + j] * 255 / a * k + sp); d[o + 3] = Math.min(255, a * (1 - Math.exp(-H[c] * 34)) + 8); }
    this.q.putImageData(this.d, 0, 0); this.g.imageSmoothingQuality = 'high'; this.g.drawImage(this.stone, 0, 0, this.c.width, this.c.height); this.g.drawImage(this.small, 0, 0, this.c.width, this.c.height); s.clean(); return true;
  }
}
