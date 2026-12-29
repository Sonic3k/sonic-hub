/* Reading the atlas (atlas/atlas.json): which places a region has, from when to when each of them, its insides and his
   ways of going are there, and how that is said on the screen. Data only — no three.js, nothing drawn — so that the
   build (in Node), the world's page, a place's own page and tools/atlas-test.mjs all read it the same way.
   README: "Atlas".

   Every question is asked of a DATE (the session's moment, the region's own day): "2019-04-10". A date in the atlas may
   be partial — "2019", "2019-03" or "2019-03-17" — and a time { from, to } holds on a day that is not before from's
   first day and not after to's last day. A year is only what a scene and the page's paper are drawn for, derived.

   Every helper that reads the atlas takes it as an optional last argument (default: the real one), so that a test can
   hand it a made-up one. */
import ATLAS from '../atlas/atlas.json' with { type: 'json' };

export { ATLAS };
for (const p of ATLAS.places) p.spots = p.spots || [];                           // (a place at level 1 has none in the atlas: the bake finds them)
/** a place the atlas gives no spot (level 1: its point and its times) takes the spots its region's bake found for it
    (world/<region>/places.json, written by data/world.py: the kerb of its street) — the same shape as an atlas spot; and
    its inside with no door of its own takes the bake's (on its building's front, over against that kerb): a door that
    leads to the inside's own page (`page`) — but not an inside one comes to `through` another (the table, from the hall he waited in): that one leads on to it. `afoot`: the spots a place of this kind has by hand besides — where he stands on foot, no car's — come after the baked ones */
export function withBaked(baked, A = ATLAS) {
  for (const [id, b] of Object.entries((baked && baked.places) || {})) { const p = A.places.find(q => q.id === id); if (p && !p.spots.length) p.spots = (b.spots || []).map(s => ({ ...s, baked: true })); if (p && p.afoot && !p.spots.some(s => s.id === p.afoot[0].id)) p.spots = p.spots.concat(p.afoot); if (p && b.door) for (const i of p.inside || []) if (!i.door) Object.assign(i, i.through ? { page: true } : { door: b.door, out: b.out, page: true }); }
}
/** a baked spot's piece of walk as the walker's areas take it (rectangles x0, z0, x1, z1): the walk's polygon cut every 2 m,
    the pieces joined while their box is no wider across than a piece (a straight walk along x or z is one rectangle) */
export function walkRects(sp) {
  const w = sp.walk || [], n = w.length / 2, out = [];
  const box = q => { const xs = q.map(p => p[0]), zs = q.map(p => p[1]); return [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)]; };
  // (B2: across the walk, by the way it runs — not the shorter side of a piece: a walk wider than its 2 m pieces are long stayed cut in them)
  const alongX = n > 1 && Math.abs(w[n - 1][0] - w[0][0]) >= Math.abs(w[n - 1][1] - w[0][1]), across = b => alongX ? b[3] - b[1] : b[2] - b[0];
  let cur = null, thin = 0;
  for (let i = 0; i + 1 < n; i++) {
    const b = box([w[i], w[i + 1], w[w.length - 2 - i], w[w.length - 1 - i]]);
    if (cur) { const u = [Math.min(cur[0], b[0]), Math.min(cur[1], b[1]), Math.max(cur[2], b[2]), Math.max(cur[3], b[3])]; if (across(u) <= Math.max(thin, across(b)) + 0.15) { cur = u; thin = Math.max(thin, across(b)); continue; } out.push(cur); }
    cur = b; thin = across(b);
  }
  if (cur) out.push(cur);
  return out.map(b => b.map(v => +v.toFixed(2)));
}

/* ── dates ── */
const two = v => String(v).padStart(2, '0');
/** "2015-08-17" | "2019-03" | "2019" → { y, m (1–12 or null), d (or null) } */
export function dateOf(s) { const [y, m, d] = String(s).split('-').map(Number); return { y, m: m || null, d: d || null }; }
const daysIn = (y, m) => new Date(Date.UTC(y, m, 0)).getUTCDate();
/** the first day a date names: "2019" → "2019-01-01", "2019-03" → "2019-03-01" */
export function firstDay(s) { const { y, m, d } = dateOf(s); return `${y}-${two(m || 1)}-${two(d || 1)}`; }
/** the last day a date names: "2019" → "2019-12-31", "2019-02" → "2019-02-28" */
export function lastDay(s) { const { y, m, d } = dateOf(s); const mm = m || 12; return `${y}-${two(mm)}-${two(d || daysIn(y, mm))}`; }
/** the year of a date */
export const yearOf = s => dateOf(s).y;
/** a time { from, to } holds on a date (a partial date: on its first day) */
export const holds = (t, when) => { const d = firstDay(when); return firstDay(t.from) <= d && d <= lastDay(t.to); };
/** a time touches a year (some day of it holds) */
export const inYear = (t, y) => dateOf(t.from).y <= y && dateOf(t.to).y >= y;
/** the years a time touches, both ends counted */
export const yearsOfTime = t => { const out = []; for (let y = dateOf(t.from).y; y <= dateOf(t.to).y; y++) out.push(y); return out; };
/** whole days between two dates (b − a) */
const dayN = s => Date.UTC(...firstDay(s).split('-').map((v, i) => (i === 1 ? +v - 1 : +v))) / 864e5;
/** how far a time is from a date, in days (0: it holds) */
export const distTo = (t, when) => { const d = dayN(when), a = dayN(t.from), b = dayN(lastDay(t.to)); return d < a ? a - d : d > b ? d - b : 0; };

/* ── the moment as Sonic Hub writes it (Vietnam's wall-clock, "2015-08-17T23:47") and the region's own day ── */
/** "2019-04-10T08:00" (Vietnam), tz hours off Vietnam where the region is → { when: "2019-04-09" (the region's day), hour, min } or null */
export function whenOf(at, tz = 0) {
  const m = /^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)/.exec(at || ''); if (!m) return null;
  const t = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3], +m[4], +m[5]) + tz * 3600e3);
  return { when: `${t.getUTCFullYear()}-${two(t.getUTCMonth() + 1)}-${two(t.getUTCDate())}`, hour: t.getUTCHours(), min: t.getUTCMinutes() };
}
/** the region's day and local clock → the moment as Sonic Hub writes it */
export function atOf(when, localHour = 9, localMin = 0, tz = 0) {
  const [y, m, d] = firstDay(when).split('-').map(Number), t = new Date(Date.UTC(y, m - 1, d, localHour - tz, localMin));
  return `${t.getUTCFullYear()}-${two(t.getUTCMonth() + 1)}-${two(t.getUTCDate())}T${two(t.getUTCHours())}:${two(t.getUTCMinutes())}`;
}

/* ── regions and places ── */
export const region = (id, A = ATLAS) => A.regions.find(r => r.id === id) || null;
export const place = (id, A = ATLAS) => A.places.find(p => p.id === id) || null;
export const placesOf = (regionId, A = ATLAS) => A.places.filter(p => p.region === regionId);
/** a place's times, oldest first */
export const timesOf = p => [...((p && p.times) || [])].sort((a, b) => firstDay(a.from).localeCompare(firstDay(b.from)));
/** the time of a place that holds on a date, or null */
export const timeAt = (p, when) => timesOf(p).find(t => holds(t, when)) || null;
/** a place is "of now" when one of its times holds on the date */
export const activeAt = (p, when) => !!timeAt(p, when);
/** what a place was on a date: the closest-cut of its times and its states (`stages`) that hold then; '' when none does */
export const whatAt = (p, when) => { const long = t => dayN(lastDay(t.to)) - dayN(t.from), l = [...timesOf(p), ...stagesOf(p)].filter(t => holds(t, when)).sort((a, b) => long(a) - long(b)); return l.length ? l[0].what : ''; };
/** the time of a place nearest to a date (the one that holds; else the fewest days off, the earlier on a tie) */
export function nearestTime(p, when) {
  let best = null, bd = Infinity; for (const t of timesOf(p)) { const d = distTo(t, when); if (d < bd) { bd = d; best = t; } } return best;
}
/** a region that stands whole whatever the date (a city whose streets were all built as of one month): its `stands` { from, to: the years it may be seen in; as: that month }. There the times of a place say when he was
    there, not when the place was, and one may go to it on any date. null: a region of places with their own times */
export const standsOf = (reg, A = ATLAS) => { const r = typeof reg === 'string' ? region(reg, A) : reg; return (r && r.stands) || null; };
/** may one go to that place on that date */
export const openAt = (p, when, A = ATLAS) => !!standsOf(p.region, A) || activeAt(p, when);
/** the states a place was built in, where it changes with the date ({ from, to, what }; `at`: the day one is taken to, where that is not the first: whole years first in the list, single feasts between them), oldest first */
export const stagesOf = p => [...((p && p.stages) || [])].sort((a, b) => firstDay(a.from).localeCompare(firstDay(b.from)));
/** the day one is taken to for one of them */
export const dayOf = t => firstDay(t.at || t.day || t.from);
/** the state a place is in on a date (a feast before the years it lies in), or null */
export const stageAt = (p, when) => stagesOf(p).filter(t => holds(t, when)).pop() || null;
/** what tells of a place's years: his times there; of one he has no days at (a street drawn as it was from year to year) the states it stood in */
export const spansOf = p => { const t = timesOf(p); return t.length ? t : stagesOf(p); };
/** the years of a region: every year one of its places has a time in or was built for (`stages`), derived (none listed by hand), within those it may be seen in */
export function yearsOf(reg, A = ATLAS) {
  const id = typeof reg === 'string' ? reg : reg && reg.id, st = standsOf(id, A), s = new Set();
  for (const p of placesOf(id, A)) for (const t of [...(p.times || []), ...(p.stages || [])]) for (const y of yearsOfTime(t)) s.add(y);
  return [...s].filter(y => !st || (y >= +st.from && y <= +st.to)).sort((a, b) => a - b);
}
/** the years of a region in which a place has a time of its own */
export const yearsHere = (p, A = ATLAS) => yearsOf(p.region, A).filter(y => (p.times || []).some(t => inYear(t, y)));
/** the first day in year y on which a place has a time, or null */
export function firstDayIn(p, y) {
  const ds = (p && p.times || []).filter(t => inYear(t, y)).map(t => { const f = firstDay(t.from); return f.slice(0, 4) < String(y) ? `${y}-01-01` : f; });
  return ds.length ? ds.sort()[0] : null;
}
/** the date a year is entered at (setYear): the first day in it on which the place he is at has a time; else the day in it one is taken to
    for a state the place was built in; else the first day in it on which any place of the region has a time; else 1 July */
export function dayForYear(y, placeId, regionId, A = ATLAS) {
  const own = placeId && (firstDayIn(place(placeId, A), y) || stagesOf(place(placeId, A)).filter(t => t.at).map(dayOf).find(d => +d.slice(0, 4) === y)); if (own) return own;
  const any = placesOf(regionId, A).map(p => firstDayIn(p, y)).filter(Boolean).sort()[0];
  return any || `${y}-07-01`;
}
/** the date a region opens on without ?at= (its `start`, else its first year's first day) */
export function startOf(reg, A = ATLAS) { const r = typeof reg === 'string' ? region(reg, A) : reg; if (r && r.start) return firstDay(r.start); const ys = r ? yearsOf(r, A) : []; return ys.length ? dayForYear(ys[0], null, r.id, A) : null; }
/** an inside's door is there on that date (an inside with no `from` is always there) */
export const insideOpen = (i, when) => !i.from || holds(i, when);
/** a place that is only its inside for now: built, with an inside, and nothing yet that says where in the region it stands (no spot, and no point `at` for the
    bake to find one from). It is entered by its inside's own page; the day it has a point or a spot it is a place like the others */
export const insideOnly = p => p.level >= 1 && !(p.spots || []).length && !p.at && (p.inside || []).length > 0;
/** a place outside its region's ground (`far`): a drive there ends in a change of scene */
export const farOff = p => !!(p && p.far);
/** an inside that is entered by a page of its own, not by a door that builds it in the world (withBaked): his memories of the place lead straight there. A place with rooms he was in one after another: at an `hour` of
    the place's own clock (17.98 is 17:59) the one he was in by then, each from its `since` on ("17:50"); without an hour the first, which its door leads to */
export const pageInside = (p, hour) => { const l = ((p && p.inside) || []).filter(i => i.page), by = i => { const [h, m] = i.since.split(':').map(Number); return h + m / 60 <= hour + 1e-6; }; return (hour != null && l.filter(i => !i.since || by(i)).pop()) || l[0] || null; };
/** the spots of a place that are there on a date: most always are; one with `from` and `to` only then (a class-room of a school that was pulled down) */
export const spotsAt = (p, when) => ((p && p.spots) || []).filter(s => !s.from || holds(s, when));
/** a place one can stand at: built (level ≥ 1) with a spot */
export const standable = p => p.level >= 1 && (p.spots || []).length > 0;

/* ── ways of going ── */
/** the kinds the engine has a driver for (engine/world: foot.js walks, drive.js with a model's body drives a car). A
    new kind (motorbike, bus, ride…) is listed and is his in the data before it has one; its driver adds its name here */
export const DRIVEN = ['foot', 'car'];
export const driven = kind => DRIVEN.includes(kind);
/** the verb of a route of a kind: the panel's button */
export const VERB = { car: 'Lái tới', foot: 'Đi bộ tới' };
/** the ways that are his in a region on a date: [{ ...way, time }] (time: the one that holds, or null for an always),
    `foot` always among them; a way with no `times` is always his */
export function waysAt(regionId, when, A = ATLAS) {
  const out = [];
  for (const w of A.ways || []) {
    if (!w.times || !w.times.length) { out.push({ ...w, time: null }); continue; }
    const t = w.times.find(x => (!x.regions || x.regions.includes(regionId)) && holds(x, when)); if (t) out.push({ ...w, time: t });
  }
  if (!out.some(w => w.kind === 'foot')) out.unshift({ id: 'foot', kind: 'foot', name: 'Đi bộ', say: 'đi bộ', time: null });
  return out;
}
/** the way of a kind that is his then (the first listed), or null */
export const wayOfKind = (regionId, when, kind, A = ATLAS) => waysAt(regionId, when, A).find(w => w.kind === kind) || null;

/* ── how it is said ── */
export const LEVEL = ['chưa dựng', 'sơ bộ', 'làm kỹ', 'có nội thất'];
/** "8–9/2015", "9/2019–3/2022", "2019–2022", "2015" (or its own words, `say`, where months are too coarse: "tối 19/11/2020") */
export function sayTime(t) {
  if (t.say) return t.say;
  const a = dateOf(t.from), b = dateOf(t.to);
  if (!a.m || !b.m) return a.y === b.y ? String(a.y) : `${a.y}–${b.y}`;
  if (a.y === b.y) return a.m === b.m ? `${a.m}/${a.y}` : `${a.m}–${b.m}/${a.y}`;
  return `${a.m}/${a.y}–${b.m}/${b.y}`;
}
/** a place's times with those that follow each other day upon day joined into one: a stay told in several stretches is one stay */
export function staysOf(p) {
  const out = []; for (const t of spansOf(p)) { const l = out[out.length - 1]; if (l && dayN(t.from) <= dayN(lastDay(l.to)) + 1) l.to = lastDay(t.to) > lastDay(l.to) ? t.to : l.to; else out.push({ from: t.from, to: t.to, ...(t.say ? { say: t.say } : {}) }); if (l && l === out[out.length - 1]) delete l.say; } return out;
}
/** all the times of a place in one line, each said once (two visits in one month: "7/2020", not twice; a stay in several stretches once, from its first day to its last) */
export const sayTimes = p => [...new Set(staysOf(p).map(sayTime))].join(', ');
/** a date as the page says it: "4/2019" (its month, when it has one), "2019" */
export const sayWhen = s => { const { y, m } = dateOf(s); return m ? `${m}/${y}` : String(y); };
/** one line for a way his on that date: "Camry đen · 3–9/2019 (đoán)"; a kind with no driver says so */
export function sayWay(w) {
  const t = w.time ? ` · ${sayTime(w.time)}${w.time.guess ? ' (đoán)' : ''}` : '';
  return `${w.say || w.name}${t}${driven(w.kind) ? '' : ' · chưa dựng cách đi này'}`;
}
/** the lines of "Lúc khác" about the ways: one per way his then other than on foot, or that there is none */
export function sayWays(regionId, when, A = ATLAS) {
  const ws = waysAt(regionId, when, A).filter(w => w.kind !== 'foot' && w.kind !== 'scooter');   // (run 10: the scooter is his feet made fast, out in the walk zone: not a way of its own here)
  return ws.length ? ws.map(sayWay) : ['Lúc này chưa có xe: đi bộ'];
}
/** "3,2 km" · "450 m" */
export const km = m => (m >= 950 ? (m / 1000).toFixed(1).replace('.', ',') + ' km' : Math.max(10, Math.round(m / 10) * 10) + ' m');
/** a heading (degrees clockwise from north) → the angle a route's `park.a` uses (radians, atan2(dz, dx) of the nose) */
export const headingToA = h => (h - 90) * Math.PI / 180;
/** the date a place is usually shown at: its inside's first day when it has one, else the start of its longest time */
export function usualWhen(p) {
  const i = (p.inside || [])[0]; if (i && i.from) return firstDay(i.from);
  const len = t => dayN(lastDay(t.to)) - dayN(t.from);
  const t = [...spansOf(p)].sort((a, b) => len(b) - len(a))[0]; return t ? dayOf(t) : null;
}
export const usualYear = p => { const w = usualWhen(p); return w ? yearOf(w) : null; };
/** a moment as Sonic Hub writes it for a place at a date (or, given a year, at the place's first day in it — else
    1 July), at a local hour, from a place tz hours off Vietnam */
export function momentFor(p, when, localHour = 9, localMin = 0, tz = 0, A = ATLAS) {
  const d = typeof when === 'number' ? (firstDayIn(p, when) || dayForYear(when, p && p.id, p && p.region, A)) : firstDay(when);
  return atOf(d, localHour, localMin, tz);
}
