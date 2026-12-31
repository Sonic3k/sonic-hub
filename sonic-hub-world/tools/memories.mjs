// The join between Sonic Hub's memories and the atlas's places: writes atlas/memories.json, one row for each memory (an event, an episode, an album) that can be tied to a built place AND a moment.
//   node tools/memories.mjs            writes the file and prints the counts        (behind a proxy: NODE_USE_ENV_PROXY=1)
//   DRY=1 node tools/memories.mjs      the counts and the rows only
//   KEEP=<folder>                      keeps what it read there (ids, dates, positions: outside the repo) and starts from it the next time
// From the hub it takes ids, kinds, dates, place names, positions and links, and lets the rest of an answer go: no title, no text, no people, no money is kept, printed or written.
//
// HOW A MEMORY IS TIED. A memory is where its pictures were taken (an album's own; an event's and an episode's: those of the albums and files linked to it, taken on its own days). A picture is at a place
//   by 'photograph'  it is one of the pictures the place was built from (its EVIDENCE.md / standpoints.js say so, with the minute): PICTURED below. One is enough;
//   by 'position'    it carries a position within R of the place, in the place's own times. At least MIN of them, and at least half of the memory's pictures that carry a position.
//                    Only a position the camera wrote (`locationSource` null). One the hub worked out from the picture (ESTIMATE) is a guess: it counts nowhere here (`measured`);
//   by 'name'        the memory's own place name names the place itself (its short name, or its street with the number). A town is not a place.
// An event or an episode is tied by its pictures only if one of them is of its first day, or they are at least PART of those of its days (a linked album may be a telephone's whole year).
// A memory that merely falls in a place's times is NOT tied: a home's times hold every day he lived there.
import fs from 'fs';
import { ATLAS, firstDay, lastDay, holds, atOf } from '../engine/atlas.js';
import { API } from '../engine/hub.js';

/** 100 m: of his positioned pictures near a built place, 144 lie within 100 m of it, one between 100 and 150, and the next only at the neighbours' (counted 23/12/2026) */
export const R = 100, MIN = 3, PART = 0.1;
/* The minutes of the pictures a place was built from, on the place's own clock, where its folder has no standpoints.js that says them (there a standpoint may carry `hub` too). `hub`: how many hours the hub's stamp is ahead of that clock
   (0: the hub keeps the clock the telephone showed; the Canon of 2015 was left on Vietnam's) */
export const PICTURED = [
  { place: 'pho-hue-oi', from: '2021-08-14T14:36', to: '2021-08-14T14:40', src: 'places/pho-hue-oi/EVIDENCE.md' },
  { place: 'extended-stay', from: '2015-08-19T07:10', to: '2015-08-19T07:10', src: 'places/esa-el-segundo-2015/EVIDENCE.md' },
  { place: 'extended-stay', from: '2015-09-21T19:15', to: '2015-09-21T19:15', hub: 14, src: 'places/esa-el-segundo-2015/EVIDENCE.md' },
  { place: 'extended-stay', from: '2015-09-22T09:47', to: '2015-09-22T09:48', hub: 14, src: 'places/esa-el-segundo-2015/EVIDENCE.md' },
  ...[['2020-11-19T18:58', '2020-11-19T19:01'], ['2020-11-20T09:41'], ['2020-11-22T11:37'], ['2020-11-23T10:38'], ['2020-11-23T12:49'], ['2020-12-12T20:05'], ['2021-01-18T02:01'], ['2021-01-27T00:33'], ['2021-03-03T03:33'], ['2021-03-06T11:02']].map(([from, to]) => ({ place: 'avida-towers-cebu', from, to: to || from, src: 'places/avida-cebu-t2/EVIDENCE.md' })),
  { place: 'att', from: '2021-04-29T14:12', to: '2021-04-29T15:41', src: 'places/south-bay/EVIDENCE.md' },   // (his floor and the yard)
  { place: 'att', from: '2022-12-29T17:18', to: '2022-12-29T17:20', src: 'places/south-bay/EVIDENCE.md' },   // (from the car, passing by the evening he left)
  { place: 'getty-villa', from: '2015-08-23T10:30', to: '2015-08-23T12:38', hub: 14, src: 'places/getty-villa/EVIDENCE.md' },
  { place: 'griffith-observatory', from: '2015-09-19T11:51', to: '2015-09-19T14:28', hub: 14, src: 'places/griffith-observatory/EVIDENCE.md' },
  { place: 'veterans-park', from: '2021-08-22T18:13', to: '2021-08-22T19:05', src: 'places/veterans-park/EVIDENCE.md' },
  { place: 'main-street-garden-grove', from: '2021-12-05T19:05', to: '2021-12-05T19:18', src: 'places/main-street-garden-grove/EVIDENCE.md' },
  { place: 'main-street-garden-grove', from: '2022-12-23T18:31', to: '2022-12-23T18:31', src: 'places/main-street-garden-grove/EVIDENCE.md' },   // (the clip by its file's own minute; the sky in it is an hour younger)
  ...[['2009-01-27T23:47', '2009-01-27T23:50'], ['2009-09-20T14:25', '2009-09-20T14:38'], ['2012-09-22T15:01', '2012-09-22T15:02']].map(([from, to]) => ({ place: 'van-bao-507', from, to, src: 'places/van-bao-507/EVIDENCE.md' })),
];
/* corrections by hand, each with its reason: { hub, id, place, at?, drop?: true, why } */
export const BY_HAND = [];

const KEEP = process.env.KEEP, sql = {};
async function get(path) {
  for (let k = 0; ; k++) { try { const r = await fetch(API + path); if (!r.ok) throw new Error(`${r.status} ${path}`); const n = r.headers.get('x-sql-count'), g = path.replace(/[0-9a-f-]{36}/g, '…'); sql[g] = sql[g] || { asked: 0, most: 0 }; sql[g].asked++; sql[g].most = Math.max(sql[g].most, +n || 0); return await r.json(); } catch (e) { if (k > 2) throw e; await new Promise(f => setTimeout(f, 2000)); } }
}
const ids = a => (a || []).map(x => (typeof x === 'string' ? x : x.id));
/** a picture as the join keeps it: [minute, latitude, longitude, where the position is from: null the camera's own, else the hub's word for a worked-out one] */
export const picture = m => [String(m.effectiveDate || '').slice(0, 16), m.latitude, m.longitude, m.locationSource];
/** the same pictures with only the positions a camera wrote. One that does not say where its position is from (a hub or a kept reading from before the field) is refused, not trusted */
export function measured(pics) {
  let left = 0; const out = {}; for (const [id, m] of Object.entries(pics)) { if (m[1] != null && m[3] === undefined) throw new Error(`picture ${id}: a position that does not say where it is from (locationSource): read the hub again, into a new KEEP folder`); if (m[1] != null && m[3] !== null) { left++; out[id] = [m[0], null, null, m[3]]; } else out[id] = m; }
  return { pics: out, left };
}
/** what the hub says, cut down to what the join needs */
async function read() {
  const f = KEEP && `${KEEP}/memories-read.json`; if (f && fs.existsSync(f)) return JSON.parse(fs.readFileSync(f, 'utf8'));
  const events = (await get('/events')).map(e => ({ id: e.id, who: e.personId, kind: e.kind, at: e.startAt, end: e.endAt, precision: e.precision, place: e.place, lat: e.latitude, lon: e.longitude, hasAlbums: e.albums > 0 }));
  for (const e of events) { if (!e.hasAlbums) { e.albums = []; continue; } e.albums = ids((await get(`/events/${e.id}`)).albumList); }
  const episodes = (await get(`/persons/${events[0].who}/memory/episodes?inclMedia=true&inclCollections=true`)).filter(e => e.status !== 'DRAFT').map(e => ({ id: e.id, kind: e.kind, at: e.occurredAt, end: e.endAt, precision: e.precision, place: e.place, lat: e.latitude, lon: e.longitude, albums: ids(e.collectionIds || e.collections), files: ids(e.mediaIds || e.media) }));
  const albums = {}, pics = {};
  for (const c of await get('/collections/all?inclMediaCount=true')) { if (!(c.mediaCount > 0)) continue; albums[c.id] = []; for (const m of await get(`/collections/${c.id}/media`)) { albums[c.id].push(m.id); pics[m.id] = picture(m); } }
  const out = { events, episodes, albums, pics }; if (f) fs.writeFileSync(f, JSON.stringify(out)); return out;
}

const metres = (a, b, c, d) => Math.hypot((a - c) * 110574, (b - d) * 111320 * Math.cos(a * Math.PI / 180));
const spotAt = (o, s) => [o[0] - s.foot[1] / 110574, o[1] + s.foot[0] / (111320 * Math.cos(o[0] * Math.PI / 180))];
const shift = (s, h) => new Date(Date.parse(s + ':00Z') + h * 3600e3).toISOString().slice(0, 16);
const mid = a => [...a].sort((x, y) => x - y)[a.length >> 1];
const count = a => a.reduce((o, k) => { o[k] = (o[k] || 0) + 1; return o; }, {});

export async function join(H, A = ATLAS) {
  const { pics, left } = measured(H.pics); H = { ...H, pics };   // (before anything else: no estimate gets past this line)
  const built = A.places.filter(p => p.level >= 1), REG = {}, STAND = [];
  for (const r of A.regions) { const o = r.page && JSON.parse(fs.readFileSync(`places/${r.page}/world/index.json`, 'utf8')).origin; REG[r.id] = { origin: o, tz: r.page ? (await import(`../places/${r.page}/meta.js`)).default.tz || 0 : 0 }; }
  for (const p of built) for (const i of p.inside || []) { const f = `places/${i.scene}/standpoints.js`; if (fs.existsSync(f)) for (const s of (await import(`../${f}`)).STANDPOINTS) if (s.taken) STAND.push({ place: p.id, from: s.taken.slice(0, 16), to: s.taken.slice(0, 16), src: f, ...(s.hub ? { hub: s.hub } : {}) }); }
  const seen = [...PICTURED, ...STAND].map(w => ({ ...w, a: shift(w.from, w.hub || 0), b: shift(w.to, w.hub || 0) }));
  const times = (p, day) => (p.times || []).some(t => holds(t, day)), all = Object.values(H.pics);
  /* where the places stand: the atlas's spots and points. A point that is itself a guess gives way to the middle of his own pictures round it: the thickest 100 m within a kilometre, in the place's times.
     Only by pictures on its OWN GROUND: nearer to it than to any other place's point of the atlas (its spots are its points too). A kilometre reaches the neighbours, and the neighbour's home has more pictures than any corner shop */
  const points = [], moved = [], STANDS = A.places.flatMap(p => { const o = (REG[p.region] || {}).origin; return [...(p.at ? [[p.id, ...p.at]] : []), ...(o ? (p.spots || []).map(s => [p.id, ...spotAt(o, s)]) : [])]; });
  const own = (p, m) => { const d = metres(m[1], m[2], ...p.at); return STANDS.every(([id, a, b]) => id === p.id || d < metres(m[1], m[2], a, b)); };
  for (const p of built) {
    const o = REG[p.region].origin; if (!o) continue;
    for (const s of p.spots || []) points.push([p, ...spotAt(o, s)]);
    if (!p.at) continue; let at = p.at;
    if (p.guess) { const near = all.filter(m => m[1] != null && metres(m[1], m[2], ...p.at) < 1000 && times(p, m[0].slice(0, 10)) && own(p, m)); let best = []; for (const c of near) { const g = near.filter(m => metres(m[1], m[2], c[1], c[2]) < R); if (g.length > best.length) best = g; } if (best.length >= 10) { at = [mid(best.map(m => m[1])), mid(best.map(m => m[2]))]; moved.push(`${p.id}: ${best.length} pictures, ${Math.round(metres(...at, ...p.at))} m from the atlas's guessed point`); } }
    points.push([p, ...at]);
  }
  /** a picture's place: { place, by, local (its minute on the place's clock) } */
  const placeOf = {}; for (const [id, m] of Object.entries(H.pics)) {
    if (!m[0]) continue; const got = [], w = seen.find(s => s.a <= m[0] && m[0] <= s.b); if (w) got.push({ place: w.place, by: 'photograph', local: shift(m[0], -(w.hub || 0)), src: w.src, hubDay: m[0].slice(0, 10) });
    else if (m[1] != null) { let d = Infinity, q = null; for (const [p, a, b] of points) { const e = metres(m[1], m[2], a, b); if (e < d) { d = e; q = p; } } if (d <= R && times(q, m[0].slice(0, 10))) got.push({ place: q.id, by: 'position', local: m[0], hubDay: m[0].slice(0, 10) }); }
    if (got.length) placeOf[id] = got[0];
  }
  const span = e => (e.precision === 'YEAR' || e.precision === 'SEASON' || !e.at ? null : [e.at.slice(0, 10), e.end ? e.end.slice(0, 10) : e.precision === 'MONTH' ? lastDay(e.at.slice(0, 7)) : e.at.slice(0, 10)]);
  const names = p => [p.short, p.name, (p.address || '').split(',')[0]].filter(s => s && s.length > 5 && (/\d/.test(s) || s !== (p.address || '').split(',')[0])).map(s => s.toLowerCase());
  const rows = [];
  const tie = (hub, id, files, days, name) => {
    const own = [...new Set(files)].filter(f => H.pics[f] && (!days || (H.pics[f][0].slice(0, 10) >= days[0] && H.pics[f][0].slice(0, 10) <= days[1]))), put = own.filter(f => H.pics[f][1] != null).length;
    for (const p of built) {
      const mine = own.map(f => placeOf[f]).filter(x => x && x.place === p.id), shot = mine.filter(x => x.by === 'photograph'), pos = mine.length - shot.length, named = !!name && names(p).some(n => name.toLowerCase().includes(n));
      const enough = !days || mine.some(x => x.hubDay === days[0]) || mine.length >= PART * own.length, by = shot.length && enough ? 'photograph' : enough && pos >= MIN && pos >= put / 2 ? 'position' : named ? 'name' : null; if (!by) continue;
      let when = days && days[0], hour = null; if (by !== 'name') { const g = by === 'photograph' ? shot : mine, n = count(g.map(x => x.local.slice(0, 10))), d = Object.keys(n).sort((a, b) => times(p, b) - times(p, a) || n[b] - n[a] || a.localeCompare(b))[0];   // (a day of the place's own times first, then the one with most pictures)
        const first = g.map(x => x.local).filter(l => l.startsWith(d)).sort()[0]; when = d; hour = first; }
      const row = { hub, id, place: p.id, at: hour ? atOf(when, +hour.slice(11, 13), +hour.slice(14, 16), REG[p.region].tz) : when, by, src: by === 'photograph' ? `${shot.length} of its pictures: ${[...new Set(shot.map(x => x.src))].join(', ')}${pos ? `; ${pos} more within ${R} m` : ''}` : by === 'position' ? `${pos} of its ${put} positioned pictures within ${R} m` : 'the place its own record names' };
      if (hour && REG[p.region].tz) row.tz = REG[p.region].tz; if (!times(p, when)) row.outside = 'its day is not in the place\'s times'; rows.push(row);
    }
  };
  for (const e of H.events) { const d = span(e); if (d) tie('event', e.id, e.albums.flatMap(a => H.albums[a] || []), d, e.place); }
  for (const e of H.episodes) { const d = span(e); if (d) tie('episode', e.id, [...e.files, ...e.albums.flatMap(a => H.albums[a] || [])], d, e.place); }
  for (const [id, files] of Object.entries(H.albums)) tie('album', id, files, null, null);
  /* one occasion, one row on the page: of the memories that give the same place on the same day the event stands for the others, else the episode, else the album; the others say so (`of`) */
  const RANK = { event: 0, episode: 1, album: 2 }, day = r => r.at.slice(0, 10); rows.sort((a, b) => RANK[a.hub] - RANK[b.hub] || a.id.localeCompare(b.id));
  for (const r of rows) { const o = rows.find(q => q !== r && !q.of && q.place === r.place && day(q) === day(r) && RANK[q.hub] <= RANK[r.hub] && (q.hub !== r.hub || q.id < r.id)); if (o) r.of = o.id; }
  const out = rows.filter(r => !BY_HAND.some(h => h.drop && h.id === r.id && h.place === r.place)); for (const h of BY_HAND) if (!h.drop) { const r = out.find(q => q.id === h.id && q.place === h.place); if (r) Object.assign(r, { at: h.at || r.at, why: h.why }); else out.push({ hub: h.hub, id: h.id, place: h.place, at: h.at, by: 'hand', why: h.why }); }
  out.sort((a, b) => a.at.localeCompare(b.at) || a.hub.localeCompare(b.hub) || a.id.localeCompare(b.id));
  /* the counts of what is only in a place's times */
  const only = built.map(p => { const inT = d => d && times(p, d), dn = (l) => l.filter(e => span(e) && (e.precision === 'DAY' || e.precision === 'MINUTE') && inT(e.at.slice(0, 10))).length; return { place: p.id, events: dn(H.events), episodes: dn(H.episodes), albums: Object.values(H.albums).filter(f => f.some(x => H.pics[x] && inT(H.pics[x][0].slice(0, 10)))).length }; });
  return { rows: out, moved, only, left };
}

if (process.argv[1] && process.argv[1].endsWith('memories.mjs')) {
  const H = await read(), { rows, moved, only, left } = await join(H);
  console.log(`read: ${H.events.length} events, ${H.episodes.length} episodes, ${Object.keys(H.albums).length} albums with pictures, ${Object.keys(H.pics).length} pictures (${Object.values(H.pics).filter(m => m[1] != null).length - left} with a position of the camera's own; ${left} left out: worked out from the picture)`);
  for (const [k, v] of Object.entries(sql)) console.log(`  ${k}: asked ${v.asked}, at most ${v.most} statements`);
  console.log('a guessed point set right:', moved.join('; ') || 'none'); console.log('tied:', JSON.stringify(count(rows.map(r => `${r.hub} by ${r.by}`))), '· of another row:', rows.filter(r => r.of).length); console.log('at:', JSON.stringify(count(rows.map(r => r.place))));
  console.log('only in a place\'s times (not tied):'); for (const o of only) console.log(`  ${o.place}: ${o.events} events, ${o.episodes} episodes, ${o.albums} albums`);
  if (process.env.DRY) for (const r of rows) console.log(JSON.stringify(r));
  else { fs.writeFileSync('atlas/memories.json', `{\n "note": "Written by tools/memories.mjs from Sonic Hub: which memories were at which built place, and when (Vietnam's clock, as everywhere). Ids and dates only. Do not edit by hand: corrections go in BY_HAND there.",\n "rows": [\n${rows.map(r => '  ' + JSON.stringify(r)).join(',\n')}\n ]\n}\n`); console.log('atlas/memories.json', rows.length, 'rows'); }
}
