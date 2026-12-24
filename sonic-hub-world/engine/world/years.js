/* The years of the place he stands at, a strip of them at the foot of the page: a place that was built as it was in
   several years (atlas: its `stages`) offers them there, the one he is in pressed, and says what is other then (on a day none of them holds: only their years). A tap:
   the page fades and he stands on the same spot in that year. Only on foot, only near such a place.

     const Y = setupYears({ el, places, when, say, go })   el: the strip's own element (page.html: #nam); places: the region's
                                                           places with `stages` and spots; when() → the date; go(date): the fade
     Y.near(x, z, on)                                      where he is; on: is he on foot in the open
     Y.refresh()                                           the date moved */
import { stagesOf, stageAt, dayOf, lastDay } from '../atlas.js';

const REACH = 430, esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
export function setupYears({ el, places, when, go }) {
  if (!el) return { near() {}, refresh() {}, place: null };
  const P = places.filter(p => stagesOf(p).length > 1 && (p.spots || []).length); let here = null, key = '';
  /** the year one is taken to, with its month where two of them fall in one year; of a state with no such day (`at`) its own words (`say`: a feast, a stretch), or the years it held */
  const label = (t, l) => { const [y, m] = dayOf(t).split('-'), z = lastDay(t.to).slice(0, 4); return t.at ? (l.filter(r => r.at && dayOf(r).slice(0, 4) === y).length > 1 ? `${+m}/${y}` : y) : t.say || (y === z ? y : `${y}–${z}`); };
  function draw() {
    const q = here && stageAt(here, when()), k = here ? here.id + '|' + (q && q.from) : ''; if (k === key) return; key = k; el.hidden = !here; if (!here) return;
    const l = stagesOf(here), at = el.querySelector('div') ? el.querySelector('div').scrollLeft : 0;
    el.innerHTML = `<p><b>${esc(here.short || here.name)}</b> ${esc(q ? q.what : '')}</p><div role="group" aria-label="Qua các năm">${l.map(r => `<button type="button" data-at="${dayOf(r)}" aria-pressed="${r === q}">${label(r, l)}</button>`).join('')}</div>`;
    const row = el.querySelector('div'), on = row.querySelector('[aria-pressed="true"]'); row.scrollLeft = at; if (on && (on.offsetLeft < row.scrollLeft || on.offsetLeft + on.offsetWidth > row.scrollLeft + row.clientWidth)) row.scrollLeft = on.offsetLeft - 40;
  }
  el.addEventListener('click', e => { const b = e.target.closest('button'); if (b && b.getAttribute('aria-pressed') !== 'true') go(b.dataset.at); });
  return {
    near(x, z, on) { let b = null, bd = REACH; if (on) for (const p of P) for (const s of p.spots) { const d = Math.hypot(s.foot[0] - x, s.foot[1] - z) - (p === here ? 30 : 0); if (d < bd) { bd = d; b = p; } } here = b; draw(); },
    refresh() { key = ''; draw(); }, get place() { return here; },
  };
}
