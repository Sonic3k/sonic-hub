/* Reading the atlas (atlas/atlas.json): which places a region has, from when to when each of them, its insides and his
   car are there, and how that is said on the screen. Data only — no three.js, nothing drawn — so that the build (in
   Node), the world's page and a place's own page all read it the same way. README: "Atlas". */
import ATLAS from '../atlas/atlas.json' with { type: 'json' };

export { ATLAS };

/** "2015-08-17" | "2019-03" | "2019" → { y, m (1–12 or null), d (or null) } */
export function dateOf(s) { const [y, m, d] = String(s).split('-').map(Number); return { y, m: m || null, d: d || null }; }
/** the years a time touches, both ends counted */
export const yearsOf = t => { const a = dateOf(t.from).y, b = dateOf(t.to).y, out = []; for (let y = a; y <= b; y++) out.push(y); return out; };
export const inYear = (t, y) => dateOf(t.from).y <= y && dateOf(t.to).y >= y;

export const region = id => ATLAS.regions.find(r => r.id === id) || null;
export const place = id => ATLAS.places.find(p => p.id === id) || null;
export const placesOf = regionId => ATLAS.places.filter(p => p.region === regionId);
/** a place is "of this year" when one of its times touches it */
export const activeIn = (p, y) => (p.times || []).some(t => inYear(t, y));
/** the years of a region in which a place has a time of its own */
export const yearsHere = (p, reg) => (reg ? reg.years : []).filter(y => activeIn(p, y));
/** the year of a place nearest to y (its own years first, inside its region's) */
export function nearestYear(p, y) {
  const ys = yearsHere(p, region(p.region)); if (!ys.length) return y;
  return ys.reduce((a, b) => (Math.abs(b - y) < Math.abs(a - y) ? b : a));
}
/** his car in that region in that year, or null (a year without one: on foot everywhere) */
export const carIn = (regionId, y) => ATLAS.vehicles.find(v => v.regions.includes(regionId) && dateOf(v.from).y <= y && dateOf(v.to).y >= y) || null;
/** an inside's door is there in that year */
export const insideOpen = (i, y) => inYear(i, y);
/** a place one can stand at: built (level ≥ 1) with a spot */
export const standable = p => p.level >= 1 && (p.spots || []).length > 0;

/* ── how it is said ── */
export const LEVEL = ['chưa dựng', 'sơ bộ', 'làm kỹ', 'có nội thất'];
/** "8–9/2015", "9/2019–3/2022", "2019–2022", "2015" */
export function sayTime(t) {
  const a = dateOf(t.from), b = dateOf(t.to);
  if (!a.m || !b.m) return a.y === b.y ? String(a.y) : `${a.y}–${b.y}`;
  if (a.y === b.y) return a.m === b.m ? `${a.m}/${a.y}` : `${a.m}–${b.m}/${a.y}`;
  return `${a.m}/${a.y}–${b.m}/${b.y}`;
}
/** what a place was at that year, if it has a time then */
export const whatIn = (p, y) => { const t = (p.times || []).find(x => inYear(x, y)); return t ? t.what : ''; };
/** one sentence about the car in that year */
export function sayCar(regionId, y) {
  const v = carIn(regionId, y);
  if (v) { const f = dateOf(v.from); return `${v.say || v.name} từ ${f.m ? f.m + '/' : ''}${f.y}`; }
  return `Năm ${y} chưa có xe: đi bộ`;
}
/** "3,2 km" · "450 m" */
export const km = m => (m >= 950 ? (m / 1000).toFixed(1).replace('.', ',') + ' km' : Math.max(10, Math.round(m / 10) * 10) + ' m');
/** a heading (degrees clockwise from north) → the angle a route's `park.a` uses (radians, atan2(dz, dx) of the nose) */
export const headingToA = h => (h - 90) * Math.PI / 180;
/** the year a place is usually shown at: its inside's first year when it has one, else the start of its longest time */
export function usualYear(p) {
  const i = (p.inside || [])[0]; if (i) return dateOf(i.from).y;
  const len = t => { const a = dateOf(t.from), b = dateOf(t.to); return (b.y * 12 + (b.m || 12)) - (a.y * 12 + (a.m || 1)); };
  const t = [...(p.times || [])].sort((a, b) => len(b) - len(a))[0]; return t ? dateOf(t.from).y : null;
}
/** a moment as Sonic Hub writes it (Vietnam's wall-clock, "2015-08-17T23:47") for a year at a place: the first day the
    place has in that year (else 15 June), at a local hour, from a place tz hours off Vietnam */
export function momentFor(p, y, localHour = 9, localMin = 0, tz = 0) {
  const t = p && (p.times || []).find(x => inYear(x, y)), f = t && dateOf(t.from);
  const m = f && f.y === y && f.m ? f.m : 6, d = f && f.y === y && f.d ? f.d : 15;
  const t0 = new Date(Date.UTC(y, m - 1, d, localHour - tz, localMin)), two = v => String(v).padStart(2, '0');
  return `${t0.getUTCFullYear()}-${two(t0.getUTCMonth() + 1)}-${two(t0.getUTCDate())}T${two(t0.getUTCHours())}:${two(t0.getUTCMinutes())}`;
}
