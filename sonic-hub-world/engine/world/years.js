/* The years of the place he stands at, a strip of them at the foot of the page: a place that was built as it was in
   several years (atlas: its `stages`) offers them there, the one he is in pressed, and says what is other then (on a day none of them holds: only their years). A tap:
   the page fades and he stands on the same spot in that year (the stage's first day, or its `day`). Only on foot, only at
   such a place: a street's years show along that street, by the name it bears where he stands, a school's before the school;
   on a street that has none of its own the strip stays away, and does not show the nearest school's.

     const Y = setupYears({ el, places, when, say, go })   el: the strip's own element (page.html: #nam); places: the region's
                                                           places with `stages` and spots; when() → the date; go(date): the fade
     Y.near(x, z, on, name)                                where he is; on: is he on foot in the open; name: what the page calls the place he stands at
     Y.refresh()                                           the date moved */
import { stagesOf, stageAt, dayOf, firstDay, lastDay } from '../atlas.js';

/** how far from a place's spots its years still show: a park, a lake, a crossing of great roads are wide; a street counts by its name, and by a spot only where he all but stands on it (the atlas may say otherwise: `reach`, and `streets`: the other names it goes by) */
const reach = p => p.reach ?? (p.kind === 'phố' ? 45 : /công viên|hồ|nút giao|quảng trường|đại học/.test(p.kind || '') ? 430 : 150), ALONG = 90, bare = s => String(s || '').replace(/^(Phố|Đường)\s+/, '').trim().toLowerCase();
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export function setupYears({ el, places, when, go }) {
  if (!el) return { near() {}, refresh() {}, place: null };
  const P = places.filter(p => stagesOf(p).length > 1 && (p.spots || []).length); let here = null, key = '';
  /** the year one is taken to, with its month where two of them fall in one year; of a state with no such day (`at`) its own words (`say`: a feast, a stretch), or the years it held */
  const label = (t, l) => { const [y, m] = firstDay(t.at || t.from).split('-'), z = lastDay(t.to).slice(0, 4); return t.at ? (l.filter(r => r.at && dayOf(r).slice(0, 4) === y).length > 1 ? `${+m}/${y}` : y) : t.say || (y === z ? y : `${y}–${z}`); };
  function draw() {
    const q = here && stageAt(here, when()), k = here ? here.id + '|' + (q && q.from) : ''; if (k === key) return; key = k; el.hidden = !here; if (!here) return;
    const l = stagesOf(here), at = el.querySelector('div') ? el.querySelector('div').scrollLeft : 0;
    el.innerHTML = `<p><b>${esc(here.short || here.name)}</b> ${esc(q ? q.what : '')}</p><div role="group" aria-label="Qua các năm">${l.map(r => `<button type="button" data-at="${dayOf(r)}" aria-pressed="${r === q}">${label(r, l)}</button>`).join('')}</div>`;
    const row = el.querySelector('div'), on = row.querySelector('[aria-pressed="true"]'); row.scrollLeft = at; if (on && (on.offsetLeft < row.scrollLeft || on.offsetLeft + on.offsetWidth > row.scrollLeft + row.clientWidth)) row.scrollLeft = on.offsetLeft - 40;
  }
  el.addEventListener('click', e => { const b = e.target.closest('button'); if (b && b.getAttribute('aria-pressed') !== 'true') go(b.dataset.at); });
  return {
    near(x, z, on, name) {
      let b = null, bd = Infinity; const on_ = bare(name);
      if (on) for (const p of P) {
        let d = Infinity; for (const s of p.spots) if (s.foot) d = Math.min(d, Math.hypot(s.foot[0] - x, s.foot[1] - z));
        if (p.kind === 'phố' && on_ && [p.short || p.name, ...(p.streets || [])].some(q => bare(q) === on_)) d = Math.min(d, ALONG); else if (d > reach(p) + (p === here ? 15 : 0)) continue;
        if ((d -= p === here ? 30 : 0) < bd) { bd = d; b = p; }
      }
      here = b; draw();
    },
    refresh() { key = ''; draw(); }, get place() { return here; },
  };
}
