/* The slips of paper over the scene: the year, the hour, the list of rooms, the note that opens when a bright dot is
   touched. The words are the place's (its meta, its cards, its notes); how they are shown is the same everywhere. */
import { eraOf } from './eras.js';
import { ATLAS, region as regionOf, insideOnly, farOff, momentFor, yearOf } from './atlas.js';

const $ = id => document.getElementById(id);
const el = (tag, text, cls) => { const e = document.createElement(tag); if (text != null) e.textContent = text; if (cls) e.className = cls; return e; };

export function setupUI(place, api) {
  const meta = place.meta, Y = meta.years || null, hours = meta.hours;
  const PH = meta.phases || null, phaseOf = id => PH.find(p => p.id === id) || PH[0];      // (stretches of days between which the place looked otherwise: a button each, in place of the years)
  const state = { year: Y ? Y.start : null, hour: hours[0].id, look: '', open: null, cardId: null, phase: PH ? api.phase() : null };
  let wish = null;                                                                       // (the hour he had picked before a phase came that has only some hours)
  const root = document.documentElement;
  // how far the bottom bar reaches up (one row or two, fat slider or thin) and the top bar down (a long name takes three rows): the cards and the labels sit between them
  const bar = $('bottom'), head = $('top'), fit = () => { root.style.setProperty('--bar', Math.round(innerHeight - bar.getBoundingClientRect().top + 8) + 'px'); root.style.setProperty('--head', Math.round(head.getBoundingClientRect().bottom + 8) + 'px'); };
  try { const seen = new ResizeObserver(fit); seen.observe(bar); seen.observe(head); } catch { /* an old browser keeps the default */ }
  addEventListener('resize', fit); fit();
  const say = $('say'); let sayT = 0;
  function speak(html, ms = 2600) { say.innerHTML = ''; say.append(...html); say.classList.add('on'); clearTimeout(sayT); if (ms) sayT = setTimeout(() => say.classList.remove('on'), ms); }
  const label = name => speak([el('b', name)], 2400);

  function close(which) { for (const k of (which ? [which] : ['rooms', 'card', 'go-sheet'])) { const e = $(k); if (e) e.classList.remove('on'); } $('b-rooms').setAttribute('aria-expanded', 'false'); if ($('b-go')) $('b-go').setAttribute('aria-expanded', 'false'); state.open = null; state.cardId = null; root.classList.remove('sheet'); }
  function open(which) { close(); $(which).classList.add('on'); root.classList.add('sheet'); state.open = which; if (which === 'rooms') $('b-rooms').setAttribute('aria-expanded', 'true'); if (which === 'go-sheet') { $('b-go').setAttribute('aria-expanded', 'true'); goSheet(); } }
  function fill(data) {
    $('card-t').textContent = data.title; const b = $('card-b'); b.innerHTML = '';
    for (const [tag, text, more, how] of data.body) {                               // (a link: `how` 'here' — another page of these places, opened in this one's stead)
      if (tag === 'ul') { const u = el('ul'); for (const t of text) u.append(el('li', t)); b.append(u); }
      else if (tag === 'a' && how === 'here') { const a = el('a'); a.href = more; a.append(text); b.append(a); }
      else if (tag === 'a') { const a = el('a'); a.href = more; a.target = '_blank'; a.rel = 'noopener'; a.append(text, el('small', more.replace(/^https:\/\//, ''))); b.append(a); }
      else b.append(el('p', text, more));
    }
    open('card');
  }
  function showCard(id, extra) { const d = place.card ? place.card(id, { year: state.year, hour: state.hour, phase: state.phase, extra }) : null; if (d) { fill(d); state.cardId = id; } }
  document.querySelectorAll('[data-close]').forEach(x => x.addEventListener('click', () => close(x.dataset.close)));

  // rooms
  const list = $('room-list');
  for (const [key, v] of Object.entries(place.views)) { const li = el('li'), bt = el('button', v.name); if (v.phase) li.dataset.phase = v.phase; bt.type = 'button'; bt.addEventListener('click', () => { close(); api.goto(key); label(v.name); }); li.append(bt); list.append(li); }
  $('b-rooms').addEventListener('click', () => (state.open === 'rooms' ? close() : open('rooms')));
  // on the site (not as a lone file) there is a way back to the list of places
  if (/^https?:$/.test(location.protocol) && /\/places\//.test(location.pathname)) document.querySelectorAll('.back').forEach(a => { a.hidden = false; });

  /* Đi đâu: the same way on as in a world (engine/world/panel.js), as far as a place's own page reaches — its own years,
     "Ra vùng" (its region's page at this place and this moment; not for a place whose region has no outdoors yet) and
     "Nơi chốn" (the list). The atlas says which place this scene is the inside of. */
  const owner = ATLAS.places.find(p => (p.inside || []).some(i => i.scene === meta.id)) || null, REG = owner && regionOf(owner.region);
  const linked = /^https?:$/.test(location.protocol) && /\/places\//.test(location.pathname);
  /** the moment as Sonic Hub writes it (engine/atlas.js: momentFor): this year at the place's first day in it (or that very day, for a phase; else
      setYear's rule in its region), the hour's own clock (Vietnam's): the one its button says, or `clock` where the button names none */
  function momentAt(y) {
    const h = hours.find(x => x.id === state.hour), local = /(\d{1,2}):(\d\d)/.exec((h && (h.clock || h.label)) || '');
    return momentFor(owner, y, local ? +local[1] : (h && h.from) || 12, local ? +local[2] : 0, meta.tz || 0);
  }
  function goSheet() {
    const ys = $('go-years'); ys.innerHTML = '';
    if (PH) for (const p of PH) { const b = el('button', p.name); b.type = 'button'; b.append(el('small', p.label)); b.setAttribute('aria-pressed', String(p.id === state.phase)); b.addEventListener('click', () => { setPhase(p.id); goSheet(); }); ys.append(b); }
    else if (Y) for (let y = Y.from; y <= Y.to; y++) { const b = el('button', String(y)); b.type = 'button'; b.setAttribute('aria-pressed', String(y === state.year)); b.addEventListener('click', () => { setYear(y); goSheet(); }); ys.append(b); }
    else ys.append(el('p', String(meta.years ? meta.years.from : ''), 'dim'));
    const L = $('go-links'); L.innerHTML = '';
    const link = (text, href, main, note) => { const a = el('a'); a.append(el('span', text)); if (note) a.lastChild.append(el('small', note)); if (href && linked) a.href = href; else { a.setAttribute('aria-disabled', 'true'); a.style.opacity = '.6'; a.lastChild.append(el('small', 'chỉ có trên trang chính')); } if (main) a.className = 'main'; L.append(a); };
    if (REG && REG.page) link('Ra vùng', `/places/${REG.page}?at=${encodeURIComponent(momentAt(PH ? phaseOf(state.phase).from : state.year || yearOf(REG.start)))}&${farOff(owner) ? 'from' : 'to'}=${owner.id}${state.look ? '&look=' + encodeURIComponent(state.look) : ''}`, true, insideOnly(owner) ? REG.short : `${REG.short} · ${owner.short}`);   // (from a place outside its region's ground: on his way in; the look he sees in goes with him)
    link('Nơi chốn', '/', !(REG && REG.page), 'danh sách các nơi');
  }
  if ($('b-go')) $('b-go').addEventListener('click', () => (state.open === 'go-sheet' ? close() : open('go-sheet')));

  // year
  const yr = $('year'), out = $('year-out');   // none for a place of one year: it keeps that year's paper and ink
  function setYear(y, silent) {
    if (!Y) return;
    state.year = y; if (yr) { yr.value = String(y); out.textContent = String(y); }
    root.dataset.era = eraOf(y).key;
    $('where').textContent = `${meta.sub} · ${y}`;
    api.setYear(y);
    if (!silent && yr) { const t = place.sayYear ? place.sayYear(y) : ''; speak([el('b', String(y)), document.createTextNode(t ? ` · ${t}` : '')], 3200); }
    if (state.cardId) showCard(state.cardId);
    try { localStorage.setItem(`world:${meta.id}:year`, String(y)); } catch { /* storage is a convenience only */ }
  }
  if (Y && yr) {
    yr.addEventListener('input', () => setYear(+yr.value));
    // a touch on a year under the line goes straight to it
    document.querySelectorAll('#ticks span').forEach(t => t.addEventListener('click', () => setYear(+t.dataset.y)));
  }

  // the phase of its days
  const may = h => !PH || !phaseOf(state.phase).hours || phaseOf(state.phase).hours.includes(h);
  function pressHour(id) { state.hour = id; for (const x of hours) { const b = $('h-' + x.id); b.setAttribute('aria-pressed', String(x.id === id)); b.setAttribute('aria-disabled', String(!may(x.id))); } }
  /** shows the place as it was in a phase (engine/app.js builds it anew, in the dark); silent: at once, for the page opening and the tools */
  function setPhase(id, silent) {
    if (!PH) return null; const p = phaseOf(id); state.phase = p.id; state.year = +p.from.slice(0, 4);
    for (const b of document.querySelectorAll('#phases button')) b.setAttribute('aria-pressed', String(b.dataset.phase === p.id));
    for (const li of list.querySelectorAll('[data-phase]')) li.hidden = li.dataset.phase !== p.id;      // (a view of one phase only: `phase` in place.views)
    $('phase-out').textContent = p.name; root.dataset.era = eraOf(state.year).key; $('where').textContent = `${meta.sub} · ${p.label}`;
    if (!may(state.hour)) { wish = state.hour; pressHour(p.hours[0]); } else { pressHour(wish && may(wish) ? wish : state.hour); if (may(wish)) wish = null; }
    if (state.cardId) showCard(state.cardId);
    if (silent) return api.setPhase(p.id);
    try { localStorage.setItem(`world:${meta.id}:phase`, p.id); const u = new URL(location.href); u.searchParams.set('at', momentAt(p.from)); history.replaceState(null, '', u); } catch { /* a convenience only */ }
    if (api.phase() === p.id) return null;
    speak([el('b', p.name), document.createTextNode(` · ${p.label}${p.say ? ` · ${p.say}` : ''}`)], 5200);
    fade.classList.add('on'); return new Promise(done => setTimeout(async () => { await api.setPhase(p.id); requestAnimationFrame(() => { fade.classList.remove('on'); done(); }); }, 230));
  }
  document.querySelectorAll('#phases button').forEach(b => b.addEventListener('click', () => { close(); setPhase(b.dataset.phase); }));

  // hour
  function setHour(id, silent) {
    if (!may(id)) { const p = phaseOf(state.phase); if (!silent) { speak([el('b', p.name), document.createTextNode(` · ${p.why || p.label}`)], 3600); return; } wish = id; id = p.hours[0]; } else wish = null;
    const h = hours.find(x => x.id === id); if (!h) return;
    pressHour(id);
    api.setHour(id);
    if (!silent) speak([el('b', h.name), document.createTextNode(h.say ? ` · ${h.say}` : '')], 2800);
    if (state.cardId) showCard(state.cardId);
  }
  for (const h of hours) $('h-' + h.id).addEventListener('click', () => setHour(h.id));
  if (PH && PH.every(p => p.hours && p.hours.length === 1)) $('hours').hidden = true;   // (each phase at an hour of its own: the phase's button says it all)

  // look: how the place is drawn (engine/look.js). The first of the list is the plain way.
  const looks = api.looks || [], lk = $('looks'), lid = l => 'l-' + (l.id || 'plain');
  function setLook(id, silent) {
    const l = looks.find(x => x.id === id) || looks[0]; if (!l) return;
    state.look = l.id; for (const x of looks) $(lid(x)).setAttribute('aria-pressed', String(x === l));
    api.setLook(l.id, !!silent);
    if (silent) return;
    speak([el('b', l.label), document.createTextNode(l.say ? ` · ${l.say}` : '')], 3000);
    // the address keeps the look, so that it can be passed on as it is seen
    try { const u = new URL(location.href); if (l.id) u.searchParams.set('look', l.id); else u.searchParams.delete('look'); history.replaceState(null, '', u); } catch { /* the address stays as it was */ }
  }
  if (looks.length > 1) for (const l of looks) { const b = el('button', l.label); b.type = 'button'; b.id = lid(l); b.setAttribute('aria-pressed', 'false'); b.addEventListener('click', () => setLook(l.id)); lk.append(b); }
  else lk.hidden = true;

  // tour
  const bt = $('b-tour');
  function tourState(on) { bt.setAttribute('aria-pressed', String(on)); bt.textContent = on ? 'Dừng' : 'Tham quan'; }
  bt.addEventListener('click', () => { close(); if (bt.getAttribute('aria-pressed') === 'true') api.stopTour(); else api.startTour(); });

  // intro
  const hideIntro = () => { $('intro').classList.add('off'); root.classList.remove('intro'); };
  $('go-tour').addEventListener('click', () => { hideIntro(); api.startTour(); });
  $('go-walk').addEventListener('click', () => { hideIntro(); speak([document.createTextNode(meta.still ? 'Kéo để nhìn quanh' : 'Kéo để nhìn quanh · chạm sàn để đi tới')], 4200); });
  $('go-notes').addEventListener('click', () => { hideIntro(); if (place.notes) fill(place.notes); });
  if (!place.tour) { $('go-tour').hidden = true; bt.hidden = true; }
  if (!place.notes) $('go-notes').hidden = true;

  // the stick under the left thumb
  const stick = $('stick'), knob = stick.firstElementChild;
  function onStick(s, on) { stick.style.display = on ? 'block' : 'none'; if (on) { stick.style.left = s.ox + 'px'; stick.style.top = s.oy + 'px'; knob.style.transform = `translate(${s.x * 46}px, ${s.y * 46}px)`; } }

  const fade = $('fade');
  const cut = fn => { fade.classList.add('on'); setTimeout(() => { fn(); requestAnimationFrame(() => fade.classList.remove('on')); }, 230); };
  /* the tour has already jumped: go black at once, then let the new place come up */
  const blink = () => { fade.style.transition = 'none'; fade.classList.add('on'); void fade.offsetWidth; fade.style.transition = ''; requestAnimationFrame(() => requestAnimationFrame(() => fade.classList.remove('on'))); };

  let y0 = Y ? Y.start : null;
  if (Y) try { const s = +localStorage.getItem(`world:${meta.id}:year`); if (s >= Y.from && s <= Y.to) y0 = s; } catch { /* no storage */ }
  return { state, setYear, setPhase, setHour, setLook, showCard, close, label, speak, tourState, onStick, hideIntro, cut, blink, year0: y0, ready() { $('load').remove(); for (const b of $('go').children) b.disabled = false; $('fail').style.display = 'none'; }, notes: () => place.notes && fill(place.notes) };
}
