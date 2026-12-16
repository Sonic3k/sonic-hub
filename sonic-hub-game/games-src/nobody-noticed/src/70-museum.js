/* The museum: rooms side by side, pictures in their frames with whatever is still missing from them, and the people
   who come once there is something to see. The last room is downstairs: the crates, and an easel for a picture of
   the player's own. */
const STEP = '<svg viewBox="0 0 20 34" aria-hidden="true"><path d="M9 1c5 0 8 4 8 10 0 5-2 9-3 11-1 1-7 2-8 0C4 19 2 15 2 10 2 4 5 1 9 1z"/><path d="M6 25c2 1 6 1 8-.4.8 2.4.4 8-4 8.200-3.800 0-4.800-4.400-4-7.800z"/></svg>';
const steps = t => `<span class="steps" role="img" aria-label="${TIERS[t].stamp}">${TIERS.map((_, i) => `<i class="${i <= t ? 'on' : ''}">${STEP}</i>`).join('')}</span>`;
const Museum = (() => {
  let el, built = false; const thumbs = new Map();
  const done = (save, key) => save.pics && save.pics[key];
  const roomOpen = (save, i) => i === 0 || PICTURES.filter(p => p.room === ROOMS[i - 1].key && done(save, p.key)).length >= ROOM_NEEDS;
  function build() {
    built = true; el = document.getElementById('museum'); const rooms = el.querySelector('.rooms'), doors = el.querySelector('.doors');
    ROOMS.forEach((r, i) => {
      const a = document.createElement('article'); a.className = 'room'; a.dataset.room = r.key; a.style.setProperty('--wall', r.wall); a.style.setProperty('--deep', r.deep);
      a.innerHTML = `<div class="wall"><h2>${r.name}<i class="stamp good">Nobody noticed</i></h2><div class="hang"></div><div class="shut" hidden><p></p></div></div><div class="floor"><div class="people"></div></div>`; const hang = a.querySelector('.hang');
      PICTURES.filter(p => p.room === r.key).forEach((p, j) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'pic'; b.dataset.pic = p.key; b.style.setProperty('--w', Math.sqrt(p.w / p.h)); b.style.setProperty('--h', Math.sqrt(p.h / p.w)); b.innerHTML = `<span class="frame ${r.frame[j]}" style="border-image-source:url(${art('frame-' + r.frame[j])})"><canvas width="10" height="10"></canvas></span><span class="plate"><b>${p.title}</b><span class="mark"></span></span>`; b.addEventListener('click', () => App.open(p.key)); hang.append(b); });
      rooms.append(a);
    });
    const d = document.createElement('article'); d.className = 'room down'; d.dataset.room = 'down'; d.innerHTML = `<div class="wall"><img class="lamp" alt="" src="${art('lamp')}"><h2>Downstairs</h2><div class="cellar"><button type="button" class="thing crates"><img alt="" src="${art('crates')}"><span class="tag"><b>The night shift</b><span>Crate after crate, whatever tubes are lying about. How far do you get?</span><em class="best"></em></span></button><button type="button" class="thing own"><span class="stand"><img alt="" src="${art('easel')}"><span class="frame white" style="border-image-source:url(${art('frame-white')})"></span></span><span class="tag"><b>Something of your own</b><span>Bring a photograph. It gets painted, it loses a few pieces, and you put them back. It stays on this device.</span></span></button></div></div><div class="floor"></div>`; rooms.append(d);
    d.querySelector('.crates').addEventListener('click', () => App.shift()); d.querySelector('.own').addEventListener('click', () => App.own());
    [...ROOMS.map(r => r.name.replace('The ', '')), 'Downstairs'].forEach((n, i) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = n; b.addEventListener('click', () => { Sound.tap(); to(i); }); doors.append(b); });
    let t = 0; rooms.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(here, 60); }, { passive: true }); addEventListener('resize', () => here());
  }
  const index = () => { const r = el.querySelector('.rooms'); return Math.round(r.scrollLeft / Math.max(1, r.clientWidth)); };
  function here() { if (!built || el.hidden) return; const i = index(); el.querySelectorAll('.doors button').forEach((b, j) => b.classList.toggle('on', i === j)); el.style.setProperty('--now', i < ROOMS.length ? ROOMS[i].deep : '#3b3734'); }
  function to(i, how = 'smooth') { const r = el.querySelector('.rooms'); r.scrollTo({ left: i * r.clientWidth, behavior: how }); if (how !== 'smooth') here(); }
  /** Draws the rooms as this player has them. */
  function show(save, roomKey) {
    if (!built) build(); el.hidden = false;
    ROOMS.forEach((r, i) => {
      const a = el.querySelector(`[data-room=${r.key}]`), open = roomOpen(save, i); a.classList.toggle('closed', !open); const shut = a.querySelector('.shut'); shut.hidden = open; if (!open) { const left = ROOM_NEEDS - PICTURES.filter(p => p.room === ROOMS[i - 1].key && done(save, p.key)).length; shut.querySelector('p').textContent = `Still under dust sheets. It opens when ${['', 'one more picture is', 'two more pictures are', 'three pictures are'][left] || left + ' pictures are'} back up in ${ROOMS[i - 1].name.replace('The', 'the')}.`; }
      let up = 0, clean = 0; for (const p of PICTURES.filter(q => q.room === r.key)) { const b = a.querySelector(`[data-pic=${p.key}]`), s = done(save, p.key); b.disabled = !open; b.classList.toggle('up', !!s); const m = b.querySelector('.mark'); m.innerHTML = s ? steps(tierOfAll(s.m)) : `<span class="todo">${p.losses.length} pieces missing</span>`; if (open) thumb(b.querySelector('canvas'), p, s); if (s) { up++; if (tierOfAll(s.m) === TIERS.length - 1) clean++; } }
      a.classList.toggle('clean', clean === r.frame.length);
      people(a.querySelector('.people'), open ? up : 0, i);
    });
    const b = el.querySelector('.best'); b.textContent = save.shift && save.shift.best ? `Your best: ${save.shift.best} ${save.shift.best === 1 ? 'crate' : 'crates'}` : '';
    if (roomKey) to(Math.max(0, roomKey === 'down' ? ROOMS.length : ROOMS.findIndex(r => r.key === roomKey)), 'auto'); here();
  }
  async function thumb(c, p, s) {
    const was = JSON.stringify(s ? s.c : 0); if (c.dataset.was === was) return; c.dataset.was = was;
    try { let q = thumbs.get(p.key); if (!q) { q = new Panel(p, await loadImage(art(p.key + '-s'))); thumbs.set(p.key, q); } p.losses.forEach((L, i) => q.put(i, s ? s.c[i] : null)); c.width = Math.round(p.w * 0.42); c.height = Math.round(p.h * 0.42); const g = c.getContext('2d'); g.scale(0.42, 0.42); q.draw(g); } catch (e) { c.dataset.was = ''; }
  }
  /** as many visitors as there are pictures worth coming for */
  const CROWD = [[['gent', 13, 1], ['child', 66, 0.74], ['loupe', 36, 0.9], ['critic', 86, 1.02]], [['critic', 12, 1.02], ['loupe', 62, 0.9], ['guard', 79, 0.98], ['child', 36, 0.74]], [['loupe', 14, 0.9], ['guard', 86, 0.98], ['gent', 38, 1], ['child', 66, 0.74]]];
  function people(box, n, i) { if (box.dataset.n === String(n)) return; box.dataset.n = n; box.innerHTML = (i % 2 ? `<img alt="" class="prop palm" src="${art('palm')}">` : `<img alt="" class="prop seat" src="${art('seat')}">`) + CROWD[i].slice(0, n).map(([w, x, s], j) => `<img alt="" src="${art(w)}" style="left:${x}%;--s:${s};animation-delay:${-j * 1.7}s" class="${j % 2 ? 'turned' : ''}">`).join(''); }
  return { show, hide() { if (el) el.hidden = true; }, to, roomOpen, get room() { const i = index(); return i < ROOMS.length ? ROOMS[i].key : 'down'; } };
})();
