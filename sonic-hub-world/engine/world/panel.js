/* "Đi đâu": the one panel, the same on every screen of a region (driving, in the road view, on foot, inside a scene).
   A sheet from the bottom with four directions, always these, always in this order (ROUND5, the organisation):
     · Quanh đây — the places of this region, one row a place: where he is first, then this year's by distance, then
       under "Năm khác" those of other years, last the ones not built yet; "Lái tới" (a baked route from here, in a year
       with a car), "Tới ngay" (straight there);
     · Lúc khác — the region's years, the times of the place he stands at, one sentence about the car;
     · Vùng khác — the other regions and their places, opened at this moment;
     · Ký ức — the life events of this year from Sonic Hub (dates and titles only), and "Ngẫu nhiên".
   Everything it says is read from the atlas (engine/atlas.js); what it does is asked of the page through `o`. It is
   HTML over the canvas: it draws nothing in the scene. */
import { ATLAS, region as regionOf, place as placeOf, placesOf, activeIn, inYear, yearsHere, nearestYear, standable, sayTime, sayCar, whatIn, km } from '../atlas.js';
import { API, HUB } from '../hub.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export const TABS = [['near', 'Quanh đây'], ['time', 'Lúc khác'], ['regions', 'Vùng khác'], ['memories', 'Ký ức']];

/**
 * o: { el, scrim, regionId,
 *      year(), setYear(y), here() → place id | null, car() → bool, where() → [x, z],
 *      driving() → { place: id, to: name, left: metres } | null, skip() (Tới nơi), marks() (the route's checkpoints),
 *      routesTo(placeId) → [{ id, spot, via, length }] — the baked routes from where he is to that place (none: no "Lái tới"),
 *      goNow(placeId, spotId?), drive(routeId), inside() → { of: place id } | null, enter(scene), leave(), spot() → the spot id he stands at, moment(y) → '2015-08-17T23:47', pagesOK, onOpen(open) }
 */
export function setupPanel(o) {
  const el = o.el, REG = regionOf(o.regionId);
  const S = { open: false, tab: 'near', pick: null, unbuilt: false, events: null, eventsErr: false };
  el.innerHTML = `<div class="go-head"><p class="go-where"></p><button type="button" class="go-x" aria-label="Đóng">Đóng</button></div>
    <div class="go-tabs" role="tablist">${TABS.map(([id, name]) => `<button type="button" role="tab" data-tab="${id}">${name}</button>`).join('')}</div>
    <div class="go-body"></div>`;
  const $ = s => el.querySelector(s), body = $('.go-body');
  const dist = p => { const s = p.spots[0]; if (!s) return null; const [x, z] = o.where(); return Math.hypot(s.foot[0] - x, s.foot[1] - z); };
  const year = () => o.year();

  function head() {
    const d = o.driving(), h = placeOf(o.here());
    $('.go-where').innerHTML = d ? `Đang lái tới <b>${esc(d.to)}</b> · còn ${km(d.left)}` : `<b>${esc(h ? h.short : REG.short)}</b> · ${year()}`;
  }

  /* ── Quanh đây ── one place a row: its name and the line under it on the left, its buttons on the right of the same row */
  function row(p, kind) {
    const y = year(), here = kind === 'here', going = kind === 'going', d = dist(p);
    const standing = !o.driving(), routes = here || going || !standing || !o.car() ? [] : o.routesTo(p.id);
    const meta = [p.kind, d != null && !here ? km(d) : null].filter(Boolean).join(' · ');
    const what = kind === 'other' ? (p.times || []).map(sayTime).join(', ') : whatIn(p, y);
    const short = what && what.length <= 34 ? what : '';                      // (what it was then, only if it fits a line: the rest is on "Lúc khác")
    let acts = '';
    if (going) acts = `<button type="button" class="go-btn main" data-do="skip">Tới nơi</button><button type="button" class="go-btn" data-do="marks">Mốc</button>`;
    else if (here) {                                                           // he is there: what the place itself has — its door, its other spots
      const inn = o.inside(), door = (p.inside || []).find(i => i.door && inYear(i, y));
      if (inn && inn.of === p.id) acts = `<button type="button" class="go-btn main" data-do="out">Ra ngoài</button>`;
      else if (door) acts = `<button type="button" class="go-btn main" data-do="in" data-scene="${door.scene}">Vào ${esc(door.name)}</button>`;
      const at = o.spot(); for (const sp of p.spots) if (sp.id !== at && !(inn && inn.of === p.id)) acts += `<button type="button" class="go-btn small" data-do="spot-go" data-place="${p.id}" data-spot="${sp.id}">Sang ${esc(sp.name)}</button>`;
    }
    else if (kind === 'other') { const ny = nearestYear(p, y); acts = `<button type="button" class="go-btn" data-do="year-go" data-place="${p.id}" data-year="${ny}">Sang năm ${ny} ở đó</button>`; }
    else {
      if (routes.length) acts += `<button type="button" class="go-btn main" data-do="drive" data-place="${p.id}">Lái tới</button>`;
      if (standable(p)) acts += `<button type="button" class="go-btn${routes.length ? '' : ' main'}" data-do="now" data-place="${p.id}">Tới ngay</button>`;
    }
    // (the small text belongs only to a row seen while he stands at a place from which no baked route leaves for it)
    const note = kind === 'now' && standing && o.here() && o.car() && !routes.length && standable(p) ? '<small class="go-note">chưa có tuyến lái từ đây</small>' : '';
    let step = '';
    if (S.pick && S.pick.place === p.id) {                                     // "Lái tới" with more than one way or spot: the second step, under the row
      const vias = [...new Set(routes.map(r => r.via))], via = S.pick.via ?? vias[0];
      const spots = p.spots.filter(s => routes.some(r => r.via === via && r.spot === s.id)), spot = spots.some(s => s.id === S.pick.spot) ? S.pick.spot : spots[0] && spots[0].id;
      const r = routes.find(x => x.via === via && x.spot === spot);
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
    const y = year(), all = placesOf(REG.id), drv = o.driving(), hereId = drv ? null : o.here(), goingId = drv ? drv.place : null;
    const built = all.filter(p => p.level >= 1), unbuilt = all.filter(p => p.level < 1);
    const first = built.filter(p => p.id === hereId || p.id === goingId), byD = (a, b) => (dist(a) ?? 1e9) - (dist(b) ?? 1e9), rest = built.filter(p => !first.includes(p));
    const now = rest.filter(p => activeIn(p, y)).sort(byD), other = rest.filter(p => !activeIn(p, y)).sort(byD);
    return `<ul class="go-list">${first.map(p => row(p, p.id === goingId ? 'going' : 'here')).join('')}${now.map(p => row(p, 'now')).join('')}</ul>
      ${other.length ? `<p class="go-div">Năm khác</p><ul class="go-list">${other.map(p => row(p, 'other')).join('')}</ul>` : ''}
      ${unbuilt.length ? `<button type="button" class="go-fold" data-do="unbuilt" aria-expanded="${S.unbuilt}">Chưa dựng (${unbuilt.length})</button>
        ${S.unbuilt ? `<ul class="go-list">${unbuilt.map(p => `<li class="go-row dim"><div class="go-name"><b>${esc(p.short || p.name)}</b></div><div class="go-meta">${esc([p.kind, p.address, (p.times || []).map(sayTime).join(', ')].filter(Boolean).join(' · '))}</div></li>`).join('')}</ul>` : ''}` : ''}`;
  }

  /* ── Lúc khác ── */
  function time() {
    const y = year(), p = placeOf(o.here()) || nearestPlace();
    const chips = REG.years.map(v => `<button type="button" class="go-year" data-do="year" data-year="${v}" aria-pressed="${v === y}">${v}${p && yearsHere(p, REG).includes(v) ? '<i class="go-dot" aria-label="có ở nơi này"></i>' : ''}</button>`).join('');
    const lines = p ? (p.times || []).map(t => `<li${inYear(t, y) ? ' class="on"' : ''}>${esc(sayTime(t))} · ${esc(t.what)}${t.guess ? `<small>${esc(t.guess)}</small>` : ''}</li>`).join('') : '';
    return `<div class="go-years">${chips}</div>
      ${p ? `<p class="go-sub">${esc(p.short || p.name)}</p><ul class="go-times">${lines}</ul>` : ''}
      <p class="go-car">${esc(sayCar(REG.id, y))}</p>`;
  }
  function nearestPlace() { let best = null, bd = 1e9; for (const p of placesOf(REG.id)) { const d = dist(p); if (d != null && d < bd) { bd = d; best = p; } } return best; }

  /* ── Vùng khác ── */
  function regions() {
    const ok = o.pagesOK, y = year();
    return ATLAS.regions.filter(r => r.id !== REG.id).map(r => {
      const ps = placesOf(r.id);
      return `<p class="go-sub">${esc(r.name)}</p><ul class="go-list">${ps.map(p => {
        const href = linkTo(r, p, y);
        return `<li class="go-row${ok && href ? '' : ' dim'}" data-place="${p.id}"><div class="go-line"><div class="go-text"><div class="go-name"><b>${esc(p.short || p.name)}</b></div><div class="go-meta">${esc([p.kind, (p.times || []).map(sayTime).join(', ')].filter(Boolean).join(' · '))}</div>
          ${ok && href ? '' : `<small class="go-note">${href ? 'chỉ có trên trang chính' : 'chưa dựng'}</small>`}</div>${ok && href ? `<div class="go-acts"><a class="go-btn main" href="${href}">Tới đó</a></div>` : ''}</div></li>`;
      }).join('')}</ul>`;
    }).join('') || '<p class="go-note">Chưa có vùng nào khác.</p>';
  }
  /** a place of another region: its region's page at that place, or (a region with no outdoors yet) its inside's own page — at this moment */
  function linkTo(r, p, y) {
    const at = encodeURIComponent(o.moment(nearestYear(p, y)));
    if (r.page && standable(p)) return `/places/${r.page}?at=${at}&to=${p.id}`;
    const i = (p.inside || [])[0]; return i ? `/places/${i.scene}?at=${at}` : null;
  }

  /* ── Ký ức ── */
  function memories() {
    const y = year();
    let list = '';
    if (S.events) {
      const mine = S.events.filter(e => String(e.startAt).slice(0, 4) === String(y)).sort((a, b) => String(a.startAt).localeCompare(String(b.startAt)));
      list = mine.length ? `<ul class="go-list">${mine.map(e => `<li class="go-row"><a class="go-mem" href="${HUB}/memories/events/${encodeURIComponent(e.id)}" target="_blank" rel="noopener"><b>${esc(e.title)}</b><span>${esc(String(e.startAt).slice(0, 10).split('-').reverse().join('/'))}${e.kind ? ' · ' + esc(String(e.kind).toLowerCase()) : ''}</span></a></li>`).join('')}</ul>` : `<p class="go-note">Năm ${y} chưa có ký ức nào trong Sonic Hub.</p>`;
    } else list = `<p class="go-note">${S.eventsErr ? (o.pagesOK ? 'Chưa tải được ký ức từ Sonic Hub.' : 'Bản xem thử không nối được Sonic Hub') : 'Đang tải ký ức…'}</p>`;
    return `<p class="go-lead">Ký ức chưa gắn với từng nơi: bấm để mở trong Sonic Hub</p>
      <button type="button" class="go-btn main go-rand" data-do="random">Ngẫu nhiên</button>${list}`;
  }
  function loadEvents() {
    if (S.events || S.loading) return; S.loading = true;
    fetch(`${API}/events`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); })
      // dates and titles only: nothing else of an event is kept (no people, money, summary)
      .then(d => { S.events = (Array.isArray(d) ? d : d.content || []).map(e => ({ id: e.id, title: e.title, kind: e.kind, startAt: e.startAt })); })
      .catch(() => { S.eventsErr = true; }).finally(() => { S.loading = false; if (S.open && S.tab === 'memories') render(); });
  }
  /** a built place of this region and one of its own years, at random: straight there */
  function random() {
    const ps = placesOf(REG.id).filter(p => standable(p) && yearsHere(p, REG).length), p = ps[Math.floor(Math.random() * ps.length)];
    if (!p) return; const ys = yearsHere(p, REG), y = ys[Math.floor(Math.random() * ys.length)];
    api.open(false); o.goNow(p.id, null, y);
  }

  function render() {
    head();
    for (const b of el.querySelectorAll('[data-tab]')) b.setAttribute('aria-selected', b.dataset.tab === S.tab);
    body.innerHTML = S.tab === 'near' ? near() : S.tab === 'time' ? time() : S.tab === 'regions' ? regions() : memories();
    if (S.tab === 'memories') loadEvents();
  }
  el.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    if (b.classList.contains('go-x')) return api.open(false);
    if (b.dataset.tab) { S.tab = b.dataset.tab; S.pick = null; render(); body.scrollTop = 0; return; }
    const d = b.dataset.do, pid = b.dataset.place;
    if (d === 'now') { api.open(false); return o.goNow(pid); }
    if (d === 'drive') {
      const rs = o.routesTo(pid);
      if (rs.length === 1) { api.open(false); return o.drive(rs[0].id); }
      S.pick = S.pick && S.pick.place === pid ? null : { place: pid }; return render();
    }
    if (d === 'via') { S.pick.via = b.dataset.v; S.pick.spot = null; return render(); }
    if (d === 'spot') { S.pick.spot = b.dataset.v; return render(); }
    if (d === 'go') { api.open(false); return o.drive(b.dataset.route); }
    if (d === 'year') { o.setYear(+b.dataset.year); return render(); }
    if (d === 'year-go') { api.open(false); return o.goNow(pid, null, +b.dataset.year); }
    if (d === 'unbuilt') { S.unbuilt = !S.unbuilt; return render(); }
    if (d === 'in') { api.open(false); return o.enter(b.dataset.scene); }
    if (d === 'out') { api.open(false); return o.leave(); }
    if (d === 'spot-go') { api.open(false); return o.goNow(pid, b.dataset.spot); }
    if (d === 'skip') { api.open(false); return o.skip(); }
    if (d === 'marks') { api.open(false); return o.marks(); }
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
    /** what the rows say, for the checks: [{ id, name, here, dim, buttons: [words] }] */
    rows: () => [...body.querySelectorAll('.go-row')].map(li => ({ id: li.dataset.place || null, name: li.querySelector('.go-name b').textContent, here: (li.querySelector('.go-badge') || {}).textContent === 'đang ở đây', dim: li.classList.contains('dim'), buttons: [...li.querySelectorAll('.go-acts .go-btn')].map(x => x.textContent), badge: (li.querySelector('.go-badge') || {}).textContent || '', note: (li.querySelector('.go-note') || {}).textContent || '' })),
  };
  return api;
}
