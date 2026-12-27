/* "Đi đâu": the one panel, the same on every screen of a region (driving, in the road view, on foot, inside a scene).
   A sheet from the bottom with four directions, always these, always in this order (ROUND5, the organisation):
     · Quanh đây — the places of this region, one row a place: where he is first, then those of this DATE (a time of
       theirs holds on it) by distance, then under "Lúc khác" the others ("Sang m/yyyy ở đó": their nearest time's first
       day), last the ones not built yet; the verb of a route's kind ("Lái tới": a baked route from here, when a way of
       that kind is his then), "Tới ngay" (straight there — never depends on a way); in a region whose streets are all there
       (`findStreet`) a field over them looks a street up by its name, tones or none, and "Tới ngay" puts him down in it;
       A place outside the ground (atlas `far`) has both: "Lái tới", a drive that ends in a change of scene, and "Tới đó", its
       scene at once; an inside with a page of its own is entered there by the same "Vào …" as a door;
     · Lúc khác — the times of the place he is at, a row each ("Tới lúc đó": that time's first day), the region's years
       as chips (the coarse way), one line per way that is his then;
     · Vùng khác — the other regions and their places, opened at this moment;
     · Ký ức — the life events of this year from Sonic Hub (dates and titles only), those that were at a built place (atlas/memories.json) with
       "Tới đó": there, on that day, at that hour; and "Ngẫu nhiên": one of those, at random.
   Everything it says is read from the atlas (engine/atlas.js); what it does is asked of the page through `o`. It is
   HTML over the canvas: it draws nothing in the scene. */
import { ATLAS, region as regionOf, place as placeOf, placesOf, stagesOf, dayOf, standsOf, openAt, holds, insideOpen, pageInside, timesOf, nearestTime, firstDay, yearOf, yearsOf, yearsHere, standable, spotsAt, insideOnly, sayTime, sayTimes, sayWhen, sayWays, whatAt, VERB, LEVEL, km } from '../atlas.js';
import { memoriesOf, memoryDay } from '../memories.js';
import { API, HUB } from '../hub.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const TABS = [['near', 'Quanh đây'], ['time', 'Lúc khác'], ['regions', 'Vùng khác'], ['memories', 'Ký ức']];

/**
 * o: { el, scrim, regionId,
 *      when() → "2019-04-10", setWhen(date), year(), setYear(y), here() → place id | null, car() → bool, where() → [x, z],
 *      driving() → { place: id, to: name, left: metres } | null, skip() (Tới nơi), marks() (the route's checkpoints),
 *      routesTo(placeId) → [{ id, kind, spot, via, length }] — the baked routes from where he is to that place (none: no "Lái tới"),
 *      findStreet(words) → a promise of [{ name, foot: [x, z, heading], d }] (or null: this region has no streets of its own to look up), goStreet(one of those),
 *      goNow(placeId, spotId?, date?), goAt(placeId, moment) (there, at a moment as the hub writes it: its day and its part of the day), drive(routeId), inside() → { of: place id } | null, enter(scene), leave(), spot() → the spot id he stands at, moment(date) → '2015-08-17T23:47', pagesOK, onOpen(open) }
 */
export function setupPanel(o) {
  const el = o.el, REG = regionOf(o.regionId);
  const S = { open: false, tab: 'near', pick: null, unbuilt: false, events: null, eventsErr: false, q: '', found: [] };
  el.innerHTML = `<div class="go-head"><p class="go-where"></p><button type="button" class="go-x" aria-label="Đóng">Đóng</button></div>
    <div class="go-tabs" role="tablist">${TABS.map(([id, name]) => `<button type="button" role="tab" data-tab="${id}">${name}</button>`).join('')}</div>
    <div class="go-body"></div>`;
  const $ = s => el.querySelector(s), body = $('.go-body');
  const dist = p => { const s = p.spots[0]; if (!s) return null; const [x, z] = o.where(); return Math.hypot(s.foot[0] - x, s.foot[1] - z); };
  const year = () => o.year(), when = () => o.when(), YEARS = yearsOf(REG), ALL = standsOf(REG);
  /** in a city that stands whole: from which year to which he was there (his pictures say so) */
  const been = p => { const y = timesOf(p).flatMap(t => [yearOf(t.from), yearOf(t.to)]); return y.length ? `${p.level > 1 ? '' : 'đã tới '}${Math.min(...y) === Math.max(...y) ? y[0] : `${Math.min(...y)}–${Math.max(...y)}`}` : ''; };

  function head() {
    const d = o.driving(), h = placeOf(o.here());
    $('.go-where').innerHTML = d ? `Đang lái tới <b>${esc(d.to)}</b>${d.left != null ? ` · còn ${km(d.left)}` : ''}` : `<b>${esc(h ? h.short : REG.short)}</b> · ${sayWhen(when().slice(0, 7))}`;
  }

  /** the buttons of the baked routes there from where he is: one a kind of way ("Lái tới") */
  const drives = (routes, p) => [...new Set(routes.map(r => r.kind))].map(k => `<button type="button" class="go-btn main" data-do="drive" data-kind="${k}" data-place="${p.id}">${VERB[k] || 'Đi tới'}</button>`).join('');

  /* ── Quanh đây ── one place a row: its name and the line under it on the left, its buttons on the right of the same row */
  function row(p, kind) {
    const w = when(), here = kind === 'here', going = kind === 'going', d = dist(p);
    const standing = !o.driving(), routes = here || going || !standing ? [] : o.routesTo(p.id);
    const meta = [p.kind, p.level === 1 && !ALL ? LEVEL[1] : null, d != null && !here ? km(d) : null, ALL && been(p)].filter(Boolean).join(' · ');   // (a place the bake has only from the map says so: sơ bộ)
    const what = kind === 'other' ? sayTimes(p) : whatAt(p, w);
    const short = what && what.length <= 34 ? what : '';                      // (what it was then, only if it fits a line: the rest is on "Lúc khác")
    let acts = '', page = null;
    if (going) acts = `<button type="button" class="go-btn main" data-do="skip">Tới nơi</button><button type="button" class="go-btn" data-do="marks">Mốc</button>`;
    else if (here) {                                                           // he is there: what the place itself has — its door, its other spots
      const inn = o.inside(), door = (p.inside || []).find(i => i.door && insideOpen(i, w) && (!i.page || o.pagesOK));
      if (inn && inn.of === p.id) acts = `<button type="button" class="go-btn main" data-do="out">Ra ngoài</button>`;
      else if (door) acts = `<button type="button" class="go-btn main" data-do="in" data-scene="${door.scene}">Vào ${esc(door.page ? p.short || p.name : door.name)}</button>`;
      const at = o.spot(); for (const sp of spotsAt(p, w)) if (sp.id !== at && !(inn && inn.of === p.id)) acts += `<button type="button" class="go-btn small" data-do="spot-go" data-place="${p.id}" data-spot="${sp.id}">Sang ${esc(sp.name)}</button>`;
    }
    else if (insideOnly(p)) {
      page = linkTo(REG, p, w); const go = kind === 'now' && page && o.pagesOK ? drives(routes, p) : '';
      if (page && o.pagesOK) acts = `${go}<a class="go-btn${go ? '' : ' main'}" href="${page}">Tới đó</a>`;
    }   // (nowhere to stand in the world yet: its inside's own page, as for a region with no outdoors)
    else if (kind === 'other') { const t = nearestTime(p, w), f = t && firstDay(t.from); if (f) acts = `<button type="button" class="go-btn" data-do="when-go" data-place="${p.id}" data-when="${f}">Sang ${sayWhen(f.slice(0, 7))} ở đó</button>`; }
    else {
      acts += drives(routes, p);
      if (standable(p)) acts += `<button type="button" class="go-btn${routes.length ? '' : ' main'}" data-do="now" data-place="${p.id}">Tới ngay</button>`;
    }
    // (the small text belongs only to a row seen while he stands at a place from which no baked route leaves for it)
    const note = page && !o.pagesOK ? '<small class="go-note">chỉ có trên trang chính</small>' : kind === 'now' && standing && o.here() && o.car() && !routes.some(r => r.kind === 'car') && standable(p) ? '<small class="go-note">chưa có tuyến lái từ đây</small>' : '';
    let step = '';
    if (S.pick && S.pick.place === p.id) {                                     // "Lái tới" with more than one way or spot: the second step, under the row
      const rs = routes.filter(r => r.kind === S.pick.kind), vias = [...new Set(rs.map(r => r.via))], via = S.pick.via ?? vias[0];
      const spots = p.spots.filter(s => rs.some(r => r.via === via && r.spot === s.id)), spot = spots.some(s => s.id === S.pick.spot) ? S.pick.spot : spots[0] && spots[0].id;
      const r = rs.find(x => x.via === via && x.spot === spot);
      step = `<div class="go-step">${vias.length > 1 ? `<div class="go-choice"><span>Đường:</span>${vias.map(v => `<button type="button" data-do="via" data-v="${esc(v)}" aria-pressed="${v === via}">${esc(v)}</button>`).join('')}</div>` : ''}
        ${spots.length > 1 ? `<div class="go-choice"><span>Đỗ:</span>${spots.map(s => `<button type="button" data-do="spot" data-v="${s.id}" aria-pressed="${s.id === spot}">${esc(s.name)}</button>`).join('')}</div>` : ''}
        ${r ? `<button type="button" class="go-btn main go-go" data-do="go" data-route="${r.id}">Đi · ${km(r.length)}</button>` : ''}</div>`;
    }
    const badge = here ? '<span class="go-badge">đang ở đây</span>' : going ? '<span class="go-badge">đang lái tới</span>' : '';
    const nb = (acts.match(/<button/g) || []).length;                        // (more than two buttons: they go on their own line under the text)
    return `<li class="go-row${kind === 'other' ? ' dim' : ''}${nb > 2 ? ' stack' : ''}" data-place="${p.id}">
      <div class="go-line"><div class="go-text"><div class="go-name"><b>${esc(p.short || p.name)}</b>${badge}</div>
        <div class="go-meta">${esc(meta)}</div>${short ? `<div class="go-what">${esc(short)}</div>` : ''}${note}</div>
        ${acts ? `<div class="go-acts">${acts}</div>` : ''}</div>${step}</li>`;
  }
  function near() {
    const w = when(), all = placesOf(REG.id), drv = o.driving(), hereId = drv ? null : o.here(), goingId = drv ? drv.place : null;
    const built = all.filter(p => p.level >= 1), unbuilt = all.filter(p => p.level < 1);
    const first = built.filter(p => p.id === hereId || p.id === goingId), byD = (a, b) => (dist(a) ?? 1e9) - (dist(b) ?? 1e9), rest = built.filter(p => !first.includes(p));
    const now = rest.filter(p => openAt(p, w)).sort(byD), other = rest.filter(p => !openAt(p, w)).sort(byD);
    return `${o.findStreet ? `<div class="go-find"><input type="search" id="go-q" placeholder="Tìm phố, ngõ" aria-label="Tìm phố, ngõ theo tên" autocomplete="off" enterkeyhint="search" value="${esc(S.q)}"></div><ul class="go-list" id="go-found"></ul>` : ''}<ul class="go-list">${first.map(p => row(p, p.id === goingId ? 'going' : 'here')).join('')}${now.map(p => row(p, 'now')).join('')}</ul>
      ${other.length ? `<p class="go-div">Lúc khác</p><ul class="go-list">${other.map(p => row(p, 'other')).join('')}</ul>` : ''}
      ${unbuilt.length ? `<button type="button" class="go-fold" data-do="unbuilt" aria-expanded="${S.unbuilt}">Chưa dựng (${unbuilt.length})</button>
        ${S.unbuilt ? `<ul class="go-list">${unbuilt.map(p => `<li class="go-row dim"><div class="go-name"><b>${esc(p.short || p.name)}</b></div><div class="go-meta">${esc([p.kind, p.address, sayTimes(p)].filter(Boolean).join(' · '))}</div></li>`).join('')}</ul>` : ''}` : ''}`;
  }

  /** the streets whose names have the words he is typing, the nearest of the best first */
  async function streets() {
    const ul = $('#go-found'), q = S.q.trim(); if (!ul) return; if (q.length < 2) { S.found = []; ul.innerHTML = ''; return; }
    const list = await o.findStreet(q).catch(() => []); if (S.q.trim() !== q || !$('#go-found')) return; S.found = list;
    $('#go-found').innerHTML = list.map((s, i) => `<li class="go-row" data-street="${esc(s.name)}"><div class="go-line"><div class="go-text"><div class="go-name"><b>${esc(s.name)}</b></div><div class="go-meta">${km(s.d)}</div></div>
      <div class="go-acts"><button type="button" class="go-btn main" data-do="street" data-n="${i}">Tới ngay</button></div></div></li>`).join('') || '<li class="go-row dim"><div class="go-text"><div class="go-name"><b>Không có phố nào tên như vậy</b></div></div></li>';
  }

  /* ── Lúc khác ── first the times of the place he is at, a row each (the one that holds now marked; the others "Tới lúc
     đó": that time's first day); a place built in several states (atlas: `stages`) lists those before them, the same way; then the region's years as chips (the coarse way); then one line per way his now */
  function time() {
    const y = year(), w = when(), p = placeOf(o.here()) || nearestPlace();
    const rows = p ? timesOf(p).map(t => { const on = holds(t, w), f = firstDay(t.from);
      return `<li class="go-row go-time${on ? ' on' : ''}" data-place="${p.id}" data-when="${f}"><div class="go-line"><div class="go-text"><div class="go-name"><b>${esc(sayTime(t))}</b>${on ? '<span class="go-badge">đang ở lúc này</span>' : ''}</div>
        <div class="go-what">${esc(t.what)}${t.guess ? `<small>${esc(t.guess)}</small>` : ''}</div></div>
        ${on || (ALL && +f.slice(0, 4) > +ALL.to) ? '' : `<div class="go-acts"><button type="button" class="go-btn" data-do="when" data-when="${f}">Tới lúc đó</button></div>`}</div></li>`; }).join('') : '';
    const grew = p ? stagesOf(p).map(t => { const on = holds(t, w), f = dayOf(t);
      return `<li class="go-row go-time${on ? ' on' : ''}" data-place="${p.id}" data-when="${f}"><div class="go-line"><div class="go-text"><div class="go-name"><b>${esc(sayTime(t))}</b>${on ? '<span class="go-badge">đang ở lúc này</span>' : ''}</div><div class="go-what">${esc(t.what)}${t.guess ? `<small>${esc(t.guess)}</small>` : ''}</div></div>
        ${on ? '' : `<div class="go-acts"><button type="button" class="go-btn" data-do="when" data-when="${f}">Tới lúc đó</button></div>`}</div></li>`; }).join('') : '';
    const chips = YEARS.map(v => `<button type="button" class="go-year" data-do="year" data-year="${v}" aria-pressed="${v === y}">${v}${p && yearsHere(p).includes(v) ? '<i class="go-dot" aria-label="có ở nơi này"></i>' : ''}</button>`).join('');
    return `${grew ? `<p class="go-sub">${esc(p.short || p.name)} qua các năm</p><ul class="go-list">${grew}</ul>` : ''}${p && (rows || !grew) ? `<p class="go-sub">${esc(p.short || p.name)}${grew ? ' · những lần đã tới' : ''}</p><ul class="go-list">${rows}</ul>` : ''}
      <div class="go-years">${chips}</div>
      ${sayWays(REG.id, w).map(l => `<p class="go-car">${esc(l)}</p>`).join('')}`;
  }
  function nearestPlace() { let best = null, bd = 1e9; for (const p of placesOf(REG.id)) { const d = dist(p); if (d != null && d < bd) { bd = d; best = p; } } return best; }

  /* ── Vùng khác ── */
  function regions() {
    const ok = o.pagesOK, w = when();
    return ATLAS.regions.filter(r => r.id !== REG.id).map(r => {
      const ps = placesOf(r.id);
      return `<p class="go-sub">${esc(r.name)}</p><ul class="go-list">${ps.map(p => {
        const href = linkTo(r, p, w);
        return `<li class="go-row${ok && href ? '' : ' dim'}" data-place="${p.id}"><div class="go-line"><div class="go-text"><div class="go-name"><b>${esc(p.short || p.name)}</b></div><div class="go-meta">${esc([p.kind, sayTimes(p)].filter(Boolean).join(' · '))}</div>
          ${ok && href ? '' : `<small class="go-note">${href ? 'chỉ có trên trang chính' : 'chưa dựng'}</small>`}</div>${ok && href ? `<div class="go-acts"><a class="go-btn main" href="${href}">Tới đó</a></div>` : ''}</div></li>`;
      }).join('')}</ul>`;
    }).join('') || '<p class="go-note">Chưa có vùng nào khác.</p>';
  }
  /** a place of another region: its region's page at that place, or (a region with no outdoors yet) its inside's own page — at this moment */
  function linkTo(r, p, w) {
    const t = nearestTime(p, w), at = encodeURIComponent(o.moment(t && !holds(t, w) ? firstDay(t.from) : w));
    const lk = o.look && o.look() ? '&look=' + encodeURIComponent(o.look()) : '';   // (the look he sees in goes with him)
    if (r.page && standable(p)) return `/places/${r.page}?at=${at}&to=${p.id}${lk}`;
    const i = (p.inside || [])[0]; return i ? `/places/${i.scene}?at=${at}${lk}` : null;
  }
  /** an inside's own page at this moment (its own first day where it is not of this one) */
  function insideLink(scene, w) {
    const i = ATLAS.places.flatMap(p => p.inside || []).find(x => x.scene === scene); if (!i) return null;
    return `/places/${scene}?at=${encodeURIComponent(o.moment(i.from && !holds(i, w) ? firstDay(i.from) : w))}${o.look && o.look() ? '&look=' + encodeURIComponent(o.look()) : ''}`;
  }

  /* ── Ký ức ── */
  /** where a tied memory leads: to its place in this world (null: a button), or the page of a place that is elsewhere or only an inside */
  function memoryLink(m) {
    const p = placeOf(m.place), own = pageInside(p, o.hourAt ? o.hourAt(m.at) : null); if (p.region === REG.id && standable(p) && !own) return null;   // (own: he was in there, not at the kerb before it)
    const lk = o.look && o.look() ? '&look=' + encodeURIComponent(o.look()) : '', at = encodeURIComponent(m.at), r = regionOf(p.region), i = own || (p.inside || [])[0];
    return r.page && standable(p) && !own ? `/places/${r.page}?at=${at}&to=${p.id}${lk}` : `/places/${i.scene}?at=${at}${lk}`;
  }
  function memories() {
    const y = String(year()), tied = memoriesOf(), day = d => d.split('-').reverse().join('/');
    let list = '';
    const memo = (href, name, line, m) => {
      const p = m && placeOf(m.place), to = m && memoryLink(m), act = !m ? '' : !to ? `<button type="button" class="go-btn main" data-do="memory" data-at="${esc(m.at)}" data-place="${p.id}">Tới đó</button>` : o.pagesOK ? `<a class="go-btn main" href="${esc(to)}">Tới đó</a>` : '';
      return `<li class="go-row"${m ? ` data-memory="${esc(m.id)}"` : ''}><div class="go-line"><div class="go-text"><a class="go-mem" href="${HUB}${href}" target="_blank" rel="noopener"><b>${esc(name)}</b><span>${esc(line)}</span></a>${to && !o.pagesOK ? '<small class="go-note">chỉ có trên trang chính</small>' : ''}</div>${act ? `<div class="go-acts">${act}</div>` : ''}</div></li>`;
    };
    if (S.events) {
      const mine = S.events.filter(e => String(e.startAt).slice(0, 4) === y).map(e => {
        const m = tied.find(q => q.hub === 'event' && q.id === e.id), d = String(e.startAt).slice(0, 10), kind = e.kind ? ' · ' + String(e.kind).toLowerCase() : '';
        return [d, memo(`/memories/events/${encodeURIComponent(e.id)}`, e.title, day(d) + kind + (m ? ' · ' + placeOf(m.place).short : ''), m)];
      });
      // (an episode or an album that was at a place, and no event says it: by the place's name and the day; its own name stays in the hub)
      for (const m of tied) if (m.hub !== 'event' && memoryDay(m).slice(0, 4) === y) mine.push([memoryDay(m), memo(m.hub === 'album' ? `/photos/albums/${m.id}` : `/memories/${m.id}`, placeOf(m.place).short, day(memoryDay(m)), m)]);
      mine.sort((a, b) => a[0].localeCompare(b[0]));
      list = mine.length ? `<ul class="go-list">${mine.map(x => x[1]).join('')}</ul>` : `<p class="go-note">Năm ${y} chưa có ký ức nào trong Sonic Hub.</p>`;
    } else list = `<p class="go-note">${S.eventsErr ? (o.pagesOK ? 'Chưa tải được ký ức từ Sonic Hub.' : 'Bản xem thử không nối được Sonic Hub') : 'Đang tải ký ức…'}</p>`;
    return `<p class="go-lead">${tied.length ? 'Bấm để mở trong Sonic Hub' : 'Ký ức chưa gắn với từng nơi: bấm để mở trong Sonic Hub'}</p>
      <button type="button" class="go-btn main go-rand" data-do="random">Ngẫu nhiên</button>${list}`;
  }
  function loadEvents() {
    if (S.events || S.loading) return; S.loading = true;
    fetch(`${API}/events`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      // dates and titles only: nothing else of an event is kept (no people, money, summary)
      .then(d => { S.events = (Array.isArray(d) ? d : d.content || []).map(e => ({ id: e.id, title: e.title, kind: e.kind, startAt: e.startAt })); })
      .catch(() => { S.eventsErr = true; }).finally(() => { S.loading = false; if (S.open && S.tab === 'memories') render(); });
  }
  /** one of the memories that were at a place of this region, at random: there, at its moment. A region that has none: one of its built places and one of that place's own times, on its first day */
  function random() {
    const ms = memoriesOf(REG.id), m = ms[Math.floor(Math.random() * ms.length)];
    if (m) { const to = memoryLink(m); if (!to) { api.open(false); return o.goAt(m.place, m.at); } if (o.pagesOK) { location.href = to; return; } }
    const ps = placesOf(REG.id).filter(p => standable(p) && (p.times || []).length), p = ps[Math.floor(Math.random() * ps.length)];
    if (!p) return; const ts = timesOf(p), t = ts[Math.floor(Math.random() * ts.length)];
    api.open(false); o.goNow(p.id, null, firstDay(t.from));
  }

  function render() {
    head();
    for (const b of el.querySelectorAll('[data-tab]')) b.setAttribute('aria-selected', b.dataset.tab === S.tab);
    body.innerHTML = S.tab === 'near' ? near() : S.tab === 'time' ? time() : S.tab === 'regions' ? regions() : memories();
    if (S.tab === 'memories') loadEvents(); if (S.tab === 'near' && S.q) streets();
  }
  el.addEventListener('input', e => { if (e.target.id === 'go-q') { S.q = e.target.value; streets(); } });
  // (letters typed into the field are not steps in the world)
  for (const k of ['keydown', 'keyup']) el.addEventListener(k, e => { if (e.target.id === 'go-q') e.stopPropagation(); });
  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.classList.contains('go-x')) return api.open(false);
    if (b.dataset.tab) { S.tab = b.dataset.tab; S.pick = null; render(); body.scrollTop = 0; return; }
    const d = b.dataset.do, pid = b.dataset.place;
    if (d === 'now') { api.open(false); return o.goNow(pid); }
    if (d === 'street') { const s = S.found[+b.dataset.n]; api.open(false); return o.goStreet(s); }
    if (d === 'drive') {
      const k = b.dataset.kind, rs = o.routesTo(pid).filter(r => r.kind === k);
      if (rs.length === 1) { api.open(false); return o.drive(rs[0].id); }
      S.pick = S.pick && S.pick.place === pid && S.pick.kind === k ? null : { place: pid, kind: k }; return render();
    }
    if (d === 'via') { S.pick.via = b.dataset.v; S.pick.spot = null; return render(); }
    if (d === 'spot') { S.pick.spot = b.dataset.v; return render(); }
    if (d === 'go') { api.open(false); return o.drive(b.dataset.route); }
    if (d === 'year') { o.setYear(+b.dataset.year); return render(); }
    if (d === 'when-go') { api.open(false); return o.goNow(pid, null, b.dataset.when); }
    if (d === 'when') { o.setWhen(b.dataset.when); return render(); }
    if (d === 'unbuilt') { S.unbuilt = !S.unbuilt; return render(); }
    if (d === 'in') { api.open(false); return o.enter(b.dataset.scene); }
    if (d === 'out') { api.open(false); return o.leave(); }
    if (d === 'spot-go') { api.open(false); return o.goNow(pid, b.dataset.spot); }
    if (d === 'skip') { api.open(false); return o.skip(); }
    if (d === 'marks') { api.open(false); return o.marks(); }
    if (d === 'memory') { api.open(false); return o.goAt(pid, b.dataset.at); }
    if (d === 'random') return random();
  });
  if (o.scrim) o.scrim.addEventListener('pointerdown', e => { e.preventDefault(); api.open(false); });

  const api = {
    state: S,
    open(v, tab) {
      S.open = !!v; if (tab) S.tab = tab; S.pick = null;
      el.classList.toggle('open', S.open); el.setAttribute('aria-hidden', String(!S.open)); if (o.scrim) o.scrim.classList.toggle('on', S.open);
      if (S.open) { render(); body.scrollTop = 0; }
      if (o.onOpen) o.onOpen(S.open);
    },
    refresh() { if (S.open) render(); else head(); },
    /** the pages other than this one: of a place (a far one's scene), of an inside with a page of its own */
    pageOf: id => { const p = placeOf(id); return p ? linkTo(regionOf(p.region), p, when()) : null; }, insidePage: scene => insideLink(scene, when()),
    /** what the rows say, for the checks: [{ id, name, here, dim, buttons: [words] }] */
    rows: () => [...body.querySelectorAll('.go-row')].map(li => ({ id: li.dataset.place || null, name: li.querySelector('.go-name b, .go-mem b').textContent, here: (li.querySelector('.go-badge') || {}).textContent === 'đang ở đây', dim: li.classList.contains('dim'), buttons: [...li.querySelectorAll('.go-acts .go-btn')].map(x => x.textContent), badge: (li.querySelector('.go-badge') || {}).textContent || '', note: (li.querySelector('.go-note') || {}).textContent || '' })),
  };
  return api;
}
