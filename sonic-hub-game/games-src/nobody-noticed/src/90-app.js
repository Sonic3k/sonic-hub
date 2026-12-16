/* What ties it together: who is playing and what they have done (kept by the portal's save service), the way from the
   museum to the bench and back, the night shift, and a picture of the player's own. */
const App = (() => {
  const $ = s => document.querySelector(s), byKey = new Map(PICTURES.map(p => [p.key, p]));
  let data = fresh(), place = 'museum', shiftNow = null, ownNow = null;
  const save = SonicSave({ api: CONFIG.api, game: CONFIG.game, onChange: changed });
  function fresh() { return { v: 1, pics: {}, shift: { best: 0, runs: 0 } }; }
  function taken() { const c = save.current(); data = c ? Object.assign(fresh(), c.data) : fresh(); if (!data.pics) data.pics = {}; if (!data.shift) data.shift = { best: 0, runs: 0 }; return c; }
  function kept() { if (save.current()) save.write(data); }
  function changed(what) { if (what === 'replaced') { if (!taken()) front(); if (place === 'museum') Museum.show(data); } if (what === 'players' && !$('#front').hidden) names(); badge(); }
  function badge() { const c = save.current(); $('.who').textContent = c ? c.name : 'Sign in'; }

  /* ── the notice on the door, with the staff book under it ── */
  function front() { $('#front').hidden = false; names(); }
  function names() {
    const list = save.players(), box = $('.names'); box.innerHTML = ''; const me = save.current();
    for (const p of list) { const n = Object.keys(p.data.pics || {}).length, li = document.createElement('li'), b = document.createElement('button'), x = document.createElement('button'); b.type = x.type = 'button'; b.className = 'name-in' + (me && me.id === p.id ? ' on' : ''); b.innerHTML = '<b></b><span></span>'; b.querySelector('b').textContent = p.name; b.querySelector('span').textContent = n ? `${n} back on the wall` : 'nothing on the wall yet'; b.addEventListener('click', () => { Sound.wake(); Sound.paper(); save.choose(p.id); taken(); enter(); }); x.className = 'strike'; x.setAttribute('aria-label', `Strike out ${p.name}`); x.textContent = '×'; x.addEventListener('click', () => { if (x.dataset.sure) { save.remove(p.id); if (!save.current()) taken(); names(); badge(); } else { x.dataset.sure = 1; x.textContent = 'Strike out?'; setTimeout(() => { delete x.dataset.sure; x.textContent = '×'; }, 2600); } }); li.append(b, x); box.append(li); }
    const full = list.length >= 3; $('.sign').hidden = full; $('.full').hidden = !full; $('.sign button').textContent = list.length ? 'Sign the book' : 'Start';
  }
  function sign(e) { e.preventDefault(); const i = $('.sign input'), name = i.value.trim() || 'Restorer'; Sound.wake(); const p = save.add(name, fresh()); if (!p) { names(); return; } i.value = ''; i.blur(); taken(); Sound.paper(); enter(true); }
  function enter(isNew) { $('#front').hidden = true; badge(); if (isNew && !Object.keys(data.pics).length) { Museum.show(data, 'morning'); open('lemons'); } else Museum.show(data, 'morning'); }

  /* ── going about ── */
  const show = id => { for (const s of ['museum', 'bench']) document.getElementById(s).hidden = s !== id; place = id; };
  function forward(id) { if (place === 'museum') history.pushState({ at: id }, ''); show(id); }
  function home(room) { Bench.close(); Walk.end(); shiftNow = null; show('museum'); Museum.show(data, room); if (history.state && history.state.at) { leaving = true; history.back(); } }
  let leaving = false; addEventListener('popstate', () => { if (leaving) { leaving = false; return; } if (place !== 'museum' || !$('#walk').hidden) { Bench.close(); Walk.end(); if (shiftNow) endShift(true); show('museum'); Museum.show(data); } });
  async function busy(f, text = '') { const b = $('#busy'); b.hidden = false; b.querySelector('p').textContent = text; try { return await f(); } finally { b.hidden = true; } }

  /* ── one of the museum's pictures ── */
  const wallOf = p => ROOMS.find(r => r.key === p.room), frameFor = p => { const r = wallOf(p); return r.frame[PICTURES.filter(q => q.room === p.room).indexOf(p)]; };
  async function panelOf(p, s) { const q = new Panel(p, await loadPicture(p.key)); if (s) s.c.forEach((hex, i) => q.put(i, hex, s.m[i])); return q; }
  async function open(key) {
    const p = byKey.get(key), s = data.pics[key]; let panel; Sound.tap();
    try { panel = await busy(() => panelOf(p, s)); } catch (e) { toast('That picture would not come off the wall. Try again in a moment.'); return; }
    if (s) { forward('bench'); look(p, panel, s.c.map((hex, i) => ({ hex, match: s.m[i] })), true); } else { forward('bench'); bench(p, panel); }
  }
  function bench(p, panel, start) {
    const first = !Object.keys(data.pics).length && p.key === 'lemons';
    Bench.open({ panel, tubes: p.tubes, start, title: p.title, teach: first ? { squeeze: 'A piece of the blue cloth came away. Press a tube: hold it and more comes out.', more: 'And another. What is that blue made of?', stir: 'Now drag across the slab to mix them.' } : null,
      done() {}, after: all => look(p, panel, all), leave: () => home(p.room) });
  }
  function look(p, panel, results, still) {
    const r = wallOf(p), old = data.pics[p.key], m = results.map(x => x.match), low = a => Math.min(...a), sum = a => a.reduce((x, y) => x + y, 0);
    const better = !old || low(m) > low(old.m) + 1e-9 || (low(m) === low(old.m) && sum(m) >= sum(old.m)); if (!still && better) { data.pics[p.key] = { c: results.map(x => x.hex), m }; kept(); }
    const opened = !still && better && !old ? ROOMS.findIndex((x, i) => i > 0 && ROOMS[i - 1].key === p.room && PICTURES.filter(q => q.room === p.room && data.pics[q.key]).length === ROOM_NEEDS) : -1;
    Walk.show({ panel, P: p, wall: r.wall, deep: r.deep, frame: frameFor(p), results, says: p.says, hangWord: still ? 'Back on the wall' : 'Hang it', onHang: () => { home(opened > 0 ? ROOMS[opened].key : p.room); if (!still && !better) toast('The one you did before was better. That one stays up.'); else if (opened > 0) toast(`${ROOMS[opened].name} is open.`); }, onAgain: i => { panel.put(i, null); bench(p, panel, i); } });
    if (still) $('#walk .skip').click();
  }

  /* ── the night shift: one crate after another, any corner of any picture, whatever tubes there are ── */
  const pick = a => a[(Math.random() * a.length) | 0], BAR = n => Math.min(94, 72 + Math.round(n * 1.7)), sheets = new Map();
  /** a picture to cut crates from, at the size it comes in: k of its pixels to one of the picture's own */
  async function sheet(key) { if (!sheets.has(key)) { const p = byKey.get(key), img = await loadPicture(key), c = canvasOf(img.naturalWidth, img.naturalHeight), g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(img, 0, 0); if (sheets.size > 1) sheets.delete(sheets.keys().next().value); sheets.set(key, { c, g, p, k: img.naturalWidth / p.w }); } return sheets.get(key); }
  async function crate(pocket, not) {
    for (let t = 0; t < 12; t++) {
      const { c, g, p, k: fine } = await sheet(pick(PICTURES.filter(q => q.key !== not)).key);
      for (let k = 0; k < 24; k++) {
        const rx = 52 + Math.random() * 36, ry = 40 + Math.random() * 26, x = rx + 24 + Math.random() * (p.w - 2 * rx - 48), y = ry + 24 + Math.random() * (p.h - 2 * ry - 48), m = mostly(g, fine, { x, y, rx, ry }); if (m.same < 0.9 || m.sd > 0.05) continue; const l = Paint.lab(m.light); if (l[0] > 95 || l[0] < 12) continue;
        const keys = tubesFor(m.light, pocket); if (!keys) continue; const w = 620, h = 460, x0 = Math.round(Math.max(0, Math.min(p.w - w, x - w / 2 + (Math.random() - 0.5) * 120))), y0 = Math.round(Math.max(0, Math.min(p.h - h, y - h / 2 + (Math.random() - 0.5) * 80))), cut = canvasOf(w * fine, h * fine); cut.getContext('2d').drawImage(c, -x0 * fine, -y0 * fine);
        return { key: p.key, tubes: keys, panel: new Panel({ w, h, losses: [{ x: x - x0, y: y - y0, rx, ry, of: 'the crate', to: m.hex }] }, cut) };
      }
    } throw new Error('no crate');
  }
  const ORDER = Object.keys(Paint.TUBES);
  /** a handful of tubes the colour can be made from, the ones in the player's pocket with them */
  function tubesFor(light, pocket) {
    const rest = ORDER.filter(k => k !== 'white' && !pocket.includes(k)); for (let t = 0; t < 7; t++) { const set = new Set(['white', ...pocket]), bag = rest.slice(); while (set.size < 5 + Math.min(2, pocket.length) && bag.length) set.add(bag.splice((Math.random() * bag.length) | 0, 1)[0]); const keys = ORDER.filter(k => set.has(k)); if (Paint.recipe(Paint.rack(keys), light).match >= 97) return keys; } return null;
  }
  async function shift() { Sound.wake(); Sound.tap(); shiftNow = { n: 0, miss: 0, pocket: [], next: null }; const s = shiftNow; s.next = crate(s.pocket); forward('bench'); nextCrate(); }
  async function nextCrate() {
    const s = shiftNow; let c; try { c = await busy(() => s.next, 'Opening the next crate'); } catch (e) { toast('The crate would not open. Try again in a moment.'); home('down'); return; } if (shiftNow !== s) return; const bar = BAR(s.n);
    Bench.open({ panel: c.panel, tubes: c.tubes, quick: true, title: `Crate ${s.n + s.miss + 1}`, under: () => `${bar} or better · ${['three misses left', 'two misses left', 'last chance'][s.miss]}`, goal: m => ({ ok: m >= bar }), once: () => true, leave: () => endShift(),
      done(i, r) { const ok = r.match >= bar; if (ok) s.n++; else s.miss++; verdict(ok ? 'Passed' : 'Seen', ok); setTimeout(() => { if (shiftNow !== s) return; if (s.miss >= 3) { endShift(); return; } if (ok && s.n % 3 === 0 && s.pocket.length < 4) { pocket(c.key); return; } s.next = crate(s.pocket, c.key); nextCrate(); }, 900); return 'wait'; }, after() {} });
  }
  function verdict(text, good) { const v = $('#bench .slam'); v.textContent = text; v.className = 'slam' + (good ? ' good' : ''); void v.offsetWidth; v.classList.add('on'); if (good) Sound.stamp(); else Sound.off(); setTimeout(() => v.classList.remove('on'), 900); }
  function pocket(not) {
    const s = shiftNow, left = ORDER.filter(k => k !== 'white' && !s.pocket.includes(k)), three = []; while (three.length < 3) three.push(left.splice((Math.random() * left.length) | 0, 1)[0]); const c = card('One for your pocket', 'Take a tube. It is laid out for you with every crate for the rest of the night.'), row = document.createElement('div'); row.className = 'offer';
    for (const k of three) { const b = document.createElement('button'); b.type = 'button'; b.className = 'tube'; b.innerHTML = `<span class="body" style="background-image:url(${art('tube-' + k)})"><i>${Paint.TUBES[k].name.replace('Ultram', 'Ultra&shy;m')}</i></span>`; b.addEventListener('click', () => { Sound.squeeze(); c.close(); s.pocket.push(k); s.next = crate(s.pocket, not); nextCrate(); }); row.append(b); } c.body.append(row);
  }
  function endShift(quiet) {
    const s = shiftNow; if (!s) return; shiftNow = null; const best = data.shift.best || 0, n = s.n; if (n || s.miss) { data.shift.runs = (data.shift.runs || 0) + 1; if (n > best) data.shift.best = n; kept(); } if (quiet || (!n && !s.miss)) { if (!quiet) home('down'); return; }
    const c = card('The shift is over', n ? `${n} ${n === 1 ? 'crate' : 'crates'} went back up with nobody the wiser.${n > best ? ' You have never done more.' : best > n ? ` Your best is ${best}.` : ''}` : 'Not one of them fooled anybody. There is always tomorrow night.'); c.button('Another shift', () => { c.close(); shiftNow = { n: 0, miss: 0, pocket: [] }; shiftNow.next = crate([]); nextCrate(); }); c.button('Upstairs', () => { c.close(); home('down'); }, true);
  }

  /* ── a picture of the player's own ── */
  const OWN_TUBES = ['white', 'yellow', 'ochre', 'red', 'rose', 'cerulean', 'ultra', 'black'];
  function own() { const i = $('#file'); i.value = ''; i.click(); }
  async function bring(file) {
    if (!file) return; Sound.wake(); let panel, P;
    try { [panel, P] = await busy(async () => {
      const url = URL.createObjectURL(file), img = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error('not a picture')); i.src = url; }), k = Math.min(1, 1040 / Math.max(img.naturalWidth, img.naturalHeight)), c = canvasOf(img.naturalWidth * k, img.naturalHeight * k), g = c.getContext('2d', { willReadFrequently: true }); g.imageSmoothingQuality = 'high'; g.drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(url); if (Math.min(c.width, c.height) < 160) throw new Error('too small');
      const d = g.getImageData(0, 0, c.width, c.height); g.putImageData(await brushed(d), 0, 0); const losses = wounds(c, g); if (losses.length < 3) throw new Error('nowhere to repair'); const P = { w: c.width, h: c.height, title: 'Something of Your Own', losses, tubes: OWN_TUBES }; return [new Panel(P, c), P];
    }, 'Painting it. This takes a few seconds.'); } catch (e) { toast(e.message === 'too small' ? 'That one is too small to work on.' : e.message === 'nowhere to repair' ? 'That one is too busy to repair. Try one with some sky, a wall or a face of cloth in it.' : 'That file would not open as a picture.'); return; }
    ownNow = { panel, P }; forward('bench'); ownBench();
  }
  function ownBench(start) { const { panel, P } = ownNow; Bench.open({ panel, tubes: P.tubes, start, title: P.title, done() {}, leave: () => home('down'), after: all => Walk.show({ panel, P, wall: '#8d8a80', deep: '#55524b', frame: 'white', results: all, says: OWN_SAYS, hangWord: 'Done', onHang: () => home('down'), onAgain: i => { panel.put(i, null); ownBench(i); }, onSave: keepOwn }) }); }
  function keepOwn() { const { panel, P } = ownNow, c = canvasOf(P.w, P.h); panel.draw(c.getContext('2d')); c.toBlob(b => { const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = 'nobody-noticed.png'; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 20000); }, 'image/png'); }
  /** goes over it with the brush, away from the page so that the page stays awake */
  function brushed(d) { const big = Math.max(d.width, d.height) / 1040, opt = { seed: 5, sizes: [26, 13, 7, 3.8, 2.2].map(v => Math.max(1.4, v * big)), relief: 0.9 }; return new Promise((ok, no) => { let w; const here = () => setTimeout(() => { try { Brushwork.paint(d.data, d.width, d.height, opt); ok(d); } catch (e) { no(e); } }, 30); try { const url = URL.createObjectURL(new Blob([$('#brushwork').textContent + ';onmessage=e=>{const{d,o}=e.data;Brushwork.paint(d.data,d.width,d.height,o);postMessage(d,[d.data.buffer])}'], { type: 'text/javascript' })); w = new Worker(url); w.onmessage = e => { ok(e.data); w.terminate(); URL.revokeObjectURL(url); }; w.onerror = () => { w.terminate(); here(); }; w.postMessage({ d, o: opt }); } catch (e) { here(); } }); }
  /** Where a picture can lose a piece: calm places, well apart, of colours as unlike each other as it has and that the tubes can make. */
  function wounds(c, g) {
    const u = Math.max(c.width, c.height), rx = Math.min(u * 0.074, c.width * 0.16), ry = Math.min(u * 0.058, c.height * 0.14), all = []; for (let i = 0; i < 260; i++) { const s = 0.8 + Math.random() * 0.4, L = { x: Math.round(rx * 1.3 + Math.random() * (c.width - rx * 2.6)), y: Math.round(ry * 1.3 + Math.random() * (c.height - ry * 2.6)), rx: Math.round(rx * s), ry: Math.round(ry * s) }, m = mostly(g, 1, L); if (m.same > 0.8 && m.sd < 0.085) all.push({ L, m, lab: Paint.lab(m.light) }); }
    const rk = Paint.rack(OWN_TUBES), out = []; while (all.length && out.length < 5) { let best = null; for (const q of all) { const near = Math.min(...out.map(o => Math.hypot((o.L.x - q.L.x) / rx, (o.L.y - q.L.y) / ry)), 9); if (near < 2.9) continue; const unlike = Math.min(...out.map(o => Paint.apart(o.lab, q.lab)), 40), v = unlike + near * 1.5 + Math.min(20, Math.hypot(q.lab[1], q.lab[2]) * 0.5) - q.m.sd * 160; if (!best || v > best.v) best = { q, v }; } if (!best) break; all.splice(all.indexOf(best.q), 1); if (Paint.recipe(rk, best.q.m.light).match < 95) continue; out.push(best.q); }
    return out.sort((a, b) => a.L.y - b.L.y).map(o => ({ ...o.L, of: bitOf(o.lab), to: o.m.hex }));
    /** what a patch would be called by somebody pointing at it */
    function bitOf([L, a, b]) { const c = Math.hypot(a, b), h = (Math.atan2(b, a) * 180 / Math.PI + 360) % 360, pale = L > 80 ? 'pale ' : L < 32 ? 'dark ' : ''; if (c < 9) return `the ${L > 88 ? 'white' : L < 22 ? 'black' : pale + 'grey'} bit`; const n = h < 22 || h >= 345 ? (L > 62 ? 'pink' : 'red') : h < 46 ? (L > 66 ? 'pink' : c < 34 || L < 40 ? 'brown' : 'red') : h < 68 ? (L < 56 || c < 26 ? 'brown' : 'orange') : h < 100 ? (c < 34 ? (L < 55 ? 'brown' : 'sandy') : L < 55 ? 'brown' : 'yellow') : h < 165 ? 'green' : h < 215 ? 'turquoise' : h < 292 ? 'blue' : 'purple'; return `the ${pale}${n} bit`; }
  }

  /* ── small things ── */
  function card(title, text) { const c = $('#card'); c.hidden = false; c.querySelector('h3').textContent = title; c.querySelector('p').textContent = text; const body = c.querySelector('.body-of'), row = c.querySelector('.buttons'); body.innerHTML = row.innerHTML = ''; Sound.paper(); return { body, close() { c.hidden = true; }, button(t, f, plain) { const b = document.createElement('button'); b.type = 'button'; b.className = plain ? 'label' : 'brass'; b.textContent = t; b.addEventListener('click', () => { Sound.tap(); f(); }); row.append(b); } }; }
  let toastT = 0; function toast(t) { const e = $('#toast'); e.textContent = t; e.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => e.classList.remove('on'), 4200); }
  function sound(v) { try { localStorage.setItem('nobody-noticed.sound', v ? 'on' : 'off'); } catch (e) { /* not kept, then */ } Sound.set(v); const b = $('.snd'); b.setAttribute('aria-pressed', v); b.setAttribute('aria-label', v ? 'Sound is on' : 'Sound is off'); }

  function start() {
    let on = true; try { on = localStorage.getItem('nobody-noticed.sound') !== 'off'; } catch (e) { /* on, then */ } sound(on); $('.snd').addEventListener('click', () => { sound(!Sound.on); Sound.tap(); }); $('.who').addEventListener('click', front); $('.sign').addEventListener('submit', sign); $('#file').addEventListener('change', e => bring(e.target.files[0])); $('#front').addEventListener('click', e => { if (e.target.id === 'front' && save.current()) { $('#front').hidden = true; } });
    // the bench and the visitors are sent for early, to be there when they are wanted
    loadImage(art('stone')).then(i => Bench.stone(i)).catch(() => {}); setTimeout(() => { for (const k of ['bench', ...ORDER.map(t => 'tube-' + t), ...TIERS.map(t => t.who)]) loadImage(art(k)).catch(() => {}); }, 1200);
    const c = taken(); badge(); show('museum'); Museum.show(data, 'morning'); if (!c) front();
    document.addEventListener('gesturestart', e => e.preventDefault()); document.documentElement.classList.add('ready');
  }
  return { start, open, shift, own, home, get data() { return data; }, save, _: { crate, wounds, bring, get shiftNow() { return shiftNow; } } };
})();
App.start();
