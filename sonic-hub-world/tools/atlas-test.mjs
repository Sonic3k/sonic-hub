// The atlas's helpers (engine/atlas.js) on a made-up atlas, in Node — no browser. Run on its own
// (`node tools/atlas-test.mjs`, exit 1 on a failure) or by places/<x>/checks.mjs (`runAtlasTest()` → { pass, total, failed }).
// What is expected is stated here, before anything is measured: the dates and the answers are written by hand.
import fs from 'fs';
import * as H from '../engine/atlas.js';
import { memoriesOf, memoryDay } from '../engine/memories.js';
import { join as tie, picture, R } from './memories.mjs';

const FAKE = {
  regions: [{ id: 'r', name: 'R', short: 'R', page: 'r', start: '2019-04' }, { id: 'q', name: 'Q', short: 'Q', page: null }],
  ways: [
    { id: 'foot', kind: 'foot', name: 'Đi bộ', say: 'đi bộ' },
    { id: 'car-a', kind: 'car', name: 'Xe A', say: 'xe A', model: 'camry', times: [{ from: '2019-10', to: '2020-06-15', regions: ['r'] }, { from: '2019-03', to: '2019-09', regions: ['r'], guess: 'đoán' }] },
    { id: 'car-b', kind: 'car', name: 'Xe B', say: 'xe B', times: [{ from: '2020', to: '2020', regions: ['r'] }] },
    { id: 'bike', kind: 'motorbike', name: 'Xe máy', say: 'xe máy', times: [{ from: '2020-02-10', to: '2020-02-20', regions: ['r'] }] },
    { id: 'car-q', kind: 'car', name: 'Xe Q', say: 'xe Q', times: [{ from: '2019', to: '2021', regions: ['q'] }] },
  ],
  places: [
    { id: 'a', region: 'r', level: 1, spots: [{ id: 's', foot: [0, 0, 0] }], times: [{ from: '2019-03', to: '2019-06', what: 'a' }] },
    { id: 'b', region: 'r', level: 1, spots: [{ id: 's', foot: [0, 0, 0] }], times: [{ from: '2019-09-15', to: '2021-03-30', what: 'b' }, { from: '2015-08-17', to: '2015-09-26', what: 'b15' }],
      inside: [{ scene: 'x', from: '2019-09-15', to: '2019-12' }] },
    { id: 'c', region: 'r', level: 0, spots: [], times: [{ from: '2023', to: '2023', what: 'c' }] },
    { id: 'e', region: 'r', level: 3, spots: [], times: [{ from: '2020-07-25', to: '2020-07-25', what: 'e2' }, { from: '2020-07-12', to: '2020-07-12', what: 'e1' }, { from: '2021-05-09', to: '2021-05-09', what: 'e3' }],
      inside: [{ scene: 'y', from: '2020-07-12', to: '2021-05-09', door: null, out: null }] },
    { id: 'd', region: 'q', level: 0, spots: [], times: [{ from: '2010', to: '2011', what: 'd' }] },
  ],
};

export async function runAtlasTest() {
  const res = [], ok = (name, v, got) => res.push({ name, pass: !!v, got });
  const P = id => H.place(id, FAKE), b = P('b');
  // partial dates at both ends of a time
  ok('holds: "2019-03" … "2019-06" holds on 2019-03-01 and 2019-06-30, not on 2019-02-28 or 2019-07-01',
    H.holds(P('a').times[0], '2019-03-01') && H.holds(P('a').times[0], '2019-06-30') && !H.holds(P('a').times[0], '2019-02-28') && !H.holds(P('a').times[0], '2019-07-01'));
  ok('holds: a day at both ends ("2019-09-15" … "2021-03-30") — in on those days, out the day before and after',
    H.holds(b.times[0], '2019-09-15') && H.holds(b.times[0], '2021-03-30') && !H.holds(b.times[0], '2019-09-14') && !H.holds(b.times[0], '2021-03-31'));
  ok('holds: a year at both ends ("2020" … "2020"): 2020-01-01 and 2020-12-31 in, 2021-01-01 out',
    H.holds({ from: '2020', to: '2020' }, '2020-01-01') && H.holds({ from: '2020', to: '2020' }, '2020-12-31') && !H.holds({ from: '2020', to: '2020' }, '2021-01-01'));
  ok('lastDay of February in a leap year and not', H.lastDay('2020-02') === '2020-02-29' && H.lastDay('2019-02') === '2019-02-28', [H.lastDay('2020-02'), H.lastDay('2019-02')]);
  // a place of 3–6/2019 is of 2019-04 and not of 2019-10
  ok('a place of 3–6/2019 is of 2019-04 and not of 2019-10', H.activeAt(P('a'), '2019-04-10') && !H.activeAt(P('a'), '2019-10-20'));
  ok('the other place is of 2019-10 and not of 2019-04', H.activeAt(b, '2019-10-20') && !H.activeAt(b, '2019-04-10'));
  // a city that stands whole: a place of another day, or of none, may be gone to on any date; its years are those it may be seen in
  const CITY = { regions: [{ id: 'z', stands: { from: '2005', to: '2013', as: '2013-06' } }], ways: [], places: [{ id: 'y', region: 'z', level: 1, spots: [{ id: 's', foot: [0, 0, 0] }], times: [{ from: '2010-02', to: '2016-03', what: 'y' }] }, { id: 'x', region: 'z', level: 1, spots: [{ id: 's', foot: [0, 0, 0] }] }] };
  ok('a city that stands whole: its places may be gone to on any date, one without a time too; seen from 2005 to 2013 only', H.openAt(H.place('y', CITY), '2005-05-01', CITY) && H.openAt(H.place('x', CITY), '2013-06-09', CITY) && !H.activeAt(H.place('x', CITY), '2013-06-09') && H.yearsOf('z', CITY).join() === '2010,2011,2012,2013' && !H.openAt(P('a'), '2019-10-20', FAKE), H.yearsOf('z', CITY));
  // ways
  const kinds = w => H.waysAt('r', w, FAKE).map(x => x.id).join(',');
  ok('ways: on foot alone before any car (2019-01-15)', kinds('2019-01-15') === 'foot', kinds('2019-01-15'));
  ok('ways: the guessed time gives the car, marked a guess (2019-04-10)', kinds('2019-04-10') === 'foot,car-a' && H.waysAt('r', '2019-04-10', FAKE)[1].time.guess === 'đoán' && H.sayWay(H.waysAt('r', '2019-04-10', FAKE)[1]) === 'xe A · 3–9/2019 (đoán)', H.sayWay(H.waysAt('r', '2019-04-10', FAKE)[1]));
  ok('ways: two at one moment (2020-03-01: car A and car B)', kinds('2020-03-01') === 'foot,car-a,car-b', kinds('2020-03-01'));
  ok('ways: a way of another region is not his here (car-q in r)', !H.waysAt('r', '2020-03-01', FAKE).some(w => w.id === 'car-q') && H.waysAt('q', '2020-03-01', FAKE).some(w => w.id === 'car-q'));
  const wb = H.waysAt('r', '2020-02-15', FAKE), bike = wb.find(w => w.id === 'bike');
  ok('ways: a way of an unknown kind is listed, has no driver, and says so; the lines still read', !!bike && !H.driven(bike.kind) && H.sayWays('r', '2020-02-15', FAKE).some(l => l.endsWith('chưa dựng cách đi này')) && H.sayWays('r', '2020-02-15', FAKE).length === 3, H.sayWays('r', '2020-02-15', FAKE));
  ok('ways: no car → "Lúc này chưa có xe: đi bộ"; wayOfKind car is null', H.sayWays('r', '2019-01-15', FAKE)[0] === 'Lúc này chưa có xe: đi bộ' && H.wayOfKind('r', '2019-01-15', 'car', FAKE) === null);
  ok('ways: a made-up atlas with no foot entry still has foot', H.waysAt('r', '2019-01-15', { ...FAKE, ways: [] }).map(w => w.kind).join() === 'foot');
  // derived years
  ok('years of a region are derived from its places\' times', H.yearsOf('r', FAKE).join() === '2015,2019,2020,2021,2023' && H.yearsOf('q', FAKE).join() === '2010,2011', H.yearsOf('r', FAKE));
  ok('years of a place inside its region', H.yearsHere(b, FAKE).join() === '2015,2019,2020,2021', H.yearsHere(b, FAKE));
  // the nearest time; setYear's rule; the start
  ok('nearest time: 2016 → b\'s 2015 time; 2019-08 → its 2019 time; a date it holds → that one', H.nearestTime(b, '2016-01-01').what === 'b15' && H.nearestTime(b, '2019-08-20').what === 'b' && H.nearestTime(b, '2020-05-05').what === 'b');
  ok('setYear\'s rule: the place he is at first (b in 2019 → 2019-09-15; in 2020 → 2020-01-01)', H.dayForYear(2019, 'b', 'r', FAKE) === '2019-09-15' && H.dayForYear(2020, 'b', 'r', FAKE) === '2020-01-01', [H.dayForYear(2019, 'b', 'r', FAKE), H.dayForYear(2020, 'b', 'r', FAKE)]);
  ok('setYear\'s rule: else the first day of any place of the region (a in 2015 → b\'s 2015-08-17; a in 2023 → 2023-01-01)', H.dayForYear(2015, 'a', 'r', FAKE) === '2015-08-17' && H.dayForYear(2023, 'a', 'r', FAKE) === '2023-01-01');
  ok('setYear\'s rule: else 1 July (2017)', H.dayForYear(2017, 'a', 'r', FAKE) === '2017-07-01');
  ok('a region\'s start is its date', H.startOf('r', FAKE) === '2019-04-01', H.startOf('r', FAKE));
  ok('a door is there on a date of its own times only', H.insideOpen(b.inside[0], '2019-10-01') && !H.insideOpen(b.inside[0], '2020-01-01'));
  // the moment as Sonic Hub writes it, there and back
  const at = H.momentFor(b, '2015-08-17', 9, 0, -14), back = H.whenOf(at, -14);
  ok('a moment: the region\'s day at 9:00, 14 h behind Vietnam → Vietnam 23:00 that day, and read back to the same day', at === '2015-08-17T23:00' && back.when === '2015-08-17' && back.hour === 9, [at, back]);
  ok('a moment for a year: the place\'s first day in it', H.momentFor(b, 2019, 9, 0, 0, FAKE) === '2019-09-15T09:00');
  ok('saying a date', H.sayWhen('2019-04-10') === '4/2019' && H.sayWhen('2019') === '2019');
  // a place of a region with streets that is only its inside for now (no spot, no point)
  const e = P('e');
  ok('only an inside: built, no spot and no point; a place with a spot, with a point for the bake, or not built is not one', H.insideOnly(e) && !H.standable(e) && !H.insideOnly(b) && !H.insideOnly(P('c')) && !H.insideOnly({ ...e, at: [1, 2] }) && !H.insideOnly({ ...e, spots: [{ id: 's' }] }) && !H.insideOnly({ ...e, inside: [] }));
  ok('its visits are days: there on each of them, not between; the nearest one to a date; two in a month said once', H.activeAt(e, '2020-07-12') && H.activeAt(e, '2020-07-25') && !H.activeAt(e, '2020-07-20') && H.nearestTime(e, '2020-09-01').what === 'e2' && H.nearestTime(e, '2021-03-01').what === 'e3' && H.sayTimes(e) === '7/2020, 5/2021', H.sayTimes(e));
  ok('its inside is entered at its first day; its years are the region\'s', H.usualWhen(e) === '2020-07-12' && H.insideOpen(e.inside[0], '2020-12-01') && !H.insideOpen(e.inside[0], '2021-05-10') && H.yearsHere(e, FAKE).join() === '2020,2021', H.usualWhen(e));
  // (B3) the bake finds a kerb for it and hangs its door's dot: then it is a place one stands at, and its inside a page of its own; a door of the atlas's own stays; a far place is one by its row
  { const A = JSON.parse(JSON.stringify(FAKE)), q = A.places.find(p => p.id === 'e'), w = A.places.find(p => p.id === 'b'); w.inside[0].door = [5, 1, 5]; const was = JSON.stringify(w.inside); q.at = [1, 2]; H.withBaked({ places: { e: { spots: [{ id: 'k', foot: [0, 0, 0] }], door: [3, 1.5, 4] }, b: { spots: [{ id: 'z' }], door: [9, 9, 9] } } }, A);
    ok('a kerb and a door found by the bake: a place to stand at, its inside entered by its own page; the atlas\'s own doors and spots stay', H.standable(q) && !H.insideOnly(q) && q.inside[0].page === true && q.inside[0].door.join() === '3,1.5,4' && H.pageInside(q) === q.inside[0] && !H.pageInside(e) && !H.pageInside(w) && JSON.stringify(w.inside) === was && !H.farOff(q) && H.farOff({ far: { point: [1, 2] } })); }
  // a place with a second room one comes to through the first: the door is the first one's; at an hour, the room he was in by then
  { const A = JSON.parse(JSON.stringify(FAKE)), q = A.places.find(p => p.id === 'e'); q.at = [1, 2]; q.inside.push({ scene: 'y2', from: '2020-07-12', to: '2021-05-09', through: 'y', since: '17:50', door: null, out: null }); const before = H.pageInside(q, 18); H.withBaked({ places: { e: { spots: [{ id: 'k', foot: [0, 0, 0] }], door: [3, 1.5, 4] } } }, A); const [a, c] = q.inside, odd = H.ATLAS.places.flatMap(p => (p.inside || []).filter(i => i.through || i.since).filter(i => i.through === i.scene || !p.inside.some(j => j.scene === i.through && !j.through) || !/^\d\d:\d\d$/.test(i.since || '') || i.door).map(i => i.scene));
    ok('a room one comes to through another has no door in the street; his memories lead to the one he was in at that hour', before === null && a.door.join() === '3,1.5,4' && c.page === true && !c.door && H.pageInside(q) === a && H.pageInside(q, 17.5) === a && H.pageInside(q, 17.98) === c && odd.length === 0, odd.join(', ') || '17:30 the first, 17:59 the second'); }
  { const no = H.ATLAS.places.filter(p => p.far && !(p.level >= 1 && H.insideOnly(p) && [].concat(p.far.from).every(h => H.place(h) && !H.place(h).far && H.place(h).region === p.region) && p.far.point.length === 2)).map(p => p.id); ok('a place outside its region\'s ground has a scene, a point and homes of that region to set out from', no.length === 0, no.join(', ')); }
  { const p = { spots: [{ id: 'gate' }, { id: 'room', from: '2000', to: '2006-06' }] }, at = d => H.spotsAt(p, d).map(s => s.id).join(), no = H.ATLAS.places.flatMap(q => q.spots.filter(s => (s.from || s.to) && !(s.from && s.to && [...H.timesOf(q), ...H.stagesOf(q)].some(t => H.holds(s, H.dayOf(t))))).map(s => `${q.id} ${s.id}`)), none = H.ATLAS.places.filter(q => q.spots.length && q.spots.every(s => s.from)).map(q => q.id);
    ok('a spot that is there in some years only is offered then and at no other time; each place has one that always is', at('2003-05-24') === 'gate,room' && at('2006-06-30') === 'gate,room' && at('2013-06') === 'gate' && H.spotsAt(null, '2013').length === 0 && !no.length && !none.length, [...no, ...none].join(', ')); }
  { const no = H.ATLAS.places.flatMap(p => [...(p.times || []), ...(p.stages || [])].filter(t => t.spot && !(p.spots || []).some(s => s.id === t.spot)).map(t => `${p.id} ${t.from}: ${t.spot}`)); ok('a state that names the spot to arrive at names one the place has', no.length === 0, no.join(', ')); }
  // the memories fastened to places: the file as it is (atlas/memories.json), read against the real atlas
  const raw = fs.readFileSync(new URL('../atlas/memories.json', import.meta.url), 'utf8'), rows = JSON.parse(raw).rows, bad = [], KEYS = ['hub', 'id', 'place', 'at', 'by', 'src', 'tz', 'of', 'outside', 'why'], seen = new Set();
  for (const m of rows) {
    const p = H.place(m.place), n = m.id.slice(0, 8), say = t => bad.push(`${m.hub} ${n} at ${m.place}: ${t}`);
    if (!p || p.level < 1) { say('no such built place'); continue; } if (seen.has(m.id + m.place)) say('twice'); seen.add(m.id + m.place);
    if (!['event', 'episode', 'album'].includes(m.hub) || !/^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/.test(m.id) || !/^\d{4}-\d\d-\d\d(T\d\d:\d\d)?$/.test(m.at)) say('its id, kind or moment is not one');
    if (!['photograph', 'position', 'name', 'hand'].includes(m.by) || (m.by === 'hand' ? !m.why : !m.src)) say('it does not say how it was tied');
    if (!m.outside !== (p.times || []).some(t => H.holds(t, memoryDay(m)))) say(`${memoryDay(m)} against the place's times`);
    if (m.of && !rows.some(q => q.id === m.of && q.place === m.place && !q.of && memoryDay(q) === memoryDay(m))) say('it leans on a row that does not tell its place and day');
  }
  ok('memories: every row names a built place, a moment in one of its times (or says it is not), and how it was tied', rows.length > 0 && bad.length === 0, bad.slice(0, 6).join(' | ') || `${rows.length} rows, ${memoriesOf().length} occasions`);
  const stray = rows.flatMap(m => Object.entries(m).filter(([k, v]) => !KEYS.includes(k) || (k === 'src' && !/^(\d+ of its pictures: (places\/[a-z0-9-]+\/(EVIDENCE\.md|standpoints\.js)(, )?)+(; \d+ more within \d+ m)?|\d+ of its \d+ positioned pictures within \d+ m|the place its own record names)$/.test(v)) || (k === 'outside' && v !== "its day is not in the place's times")).map(([k]) => `${m.id.slice(0, 8)}: ${k}`));
  ok('memories: ids, dates and how it was tied, and nothing else: no title, no name, no word of the hub\'s', stray.length === 0 && !/title|persons|summary|"name"\s*:/i.test(raw.split('"rows"')[1]), stray.join(' | '));   // (a FIELD called name: `"by": "name"` is the join's own word for how a row was tied, allowed two lines up)
  // the join on a made-up hub (the real atlas; the positions are the real spots')
  const pho = H.place('pho-hue-oi'), hotel = H.place('extended-stay'), ll = (p, dx) => { const f = p.spots[0].foot; return [33.9229 - f[1] / 110574, -118.395 + (f[0] + dx) / (111320 * Math.cos(33.9229 * Math.PI / 180))]; };
  const pics = { a1: ['2020-05-02T19:00', ...ll(pho, 20), null], a2: ['2020-05-02T18:55', ...ll(pho, -30), null], a3: ['2020-05-02T19:20', ...ll(pho, 40), null], far: ['2020-05-02T12:00', ...ll(pho, R + 60), null], h1: ['2020-05-03T09:00', ...ll(hotel, 5), null], h2: ['2020-05-03T09:01', ...ll(hotel, 5), null], h3: ['2020-05-03T09:02', ...ll(hotel, 5), null], bare: ['2020-05-04T10:00', null, null], cam: ['2015-09-22T09:15', null, null], tel: ['2021-08-14T14:38', null, null] };
  const ev = (id, at, albums, o = {}) => ({ id, at: at + 'T00:00:00', end: null, precision: 'DAY', place: null, albums, ...o });
  const made = await tie({ events: [ev('e-pho', '2020-05-02', ['A']), ev('e-next', '2020-05-04', ['A', 'B']), ev('e-name', '2020-06-01', [], { place: 'Phở Huế Ơi, Redondo Beach' }), ev('e-town', '2020-06-01', [], { place: 'Torrance, California' }), ev('e-year', '2021-01-01', ['T'], { precision: 'YEAR' })], episodes: [], albums: { A: ['a1', 'a2', 'a3', 'far', 'bare'], B: ['bare'], H: ['h1', 'h2', 'h3'], C: ['cam'], T: ['tel'], TWO: ['a1', 'a2'] }, pics }), got = Object.fromEntries(made.rows.map(r => [r.id, r]));
  ok(`the join: three pictures within ${R} m tie an event at the first one's moment, on Vietnam's clock; its album leans on it; two pictures, or a neighbour at ${R + 60} m, do not count`, got['e-pho'] && got['e-pho'].place === 'pho-hue-oi' && got['e-pho'].by === 'position' && got['e-pho'].at === '2020-05-03T08:55' && got.A.of === 'e-pho' && !got.TWO, got['e-pho']);
  ok('the join: a memory of another day, one that only falls in a place\'s times, a town\'s name, a whole year and pictures taken where he no longer stayed are not tied', !got['e-next'] && !got['e-town'] && !got['e-year'] && !got.H && !got.B, Object.keys(got));
  ok('the join: a picture the place was built from ties by itself, on the clock of its camera (the Canon left on Vietnam\'s: 22/9 9:15 is 21/9 19:15 there); the place\'s own name ties to the day', got.C && got.C.place === 'extended-stay' && got.C.by === 'photograph' && got.C.at === '2015-09-22T09:15' && memoryDay(got.C) === '2015-09-21' && got.T && got.T.place === 'pho-hue-oi' && got['e-name'] && got['e-name'].at === '2020-06-01', [got.C, got.T, got['e-name']]);
  /* a position the hub worked out from the picture (locationSource ESTIMATE) is a guess: it ties nothing and moves nothing; the same pictures with the camera's own positions do both */
  const flat = H.place('gardena-2112'), day = flat.times[0].from, far = (a, b) => Math.hypot((a[0] - b[0]) * 110574, (a[1] - b[1]) * 92372),
    others = H.ATLAS.places.filter(p => p.region === flat.region && p.id !== flat.id).flatMap(p => [...(p.at ? [p.at] : []), ...(p.spots || []).map(s => [33.9229 - s.foot[1] / 110574, -118.395 + s.foot[0] / 92372])]),   // (300 m off its point, on a side where no other place stands nearer: the walks of the purple trees lie to the north)
    off = [[300, 0], [-300, 0], [0, 300], [0, -300]].map(([n, e]) => [flat.at[0] + n / 110574, flat.at[1] + e / 92372]).find(q => others.every(o => far(q, o) > far(q, flat.at) + 15)), hub = src => ({ events: [], episodes: [], albums: { E: ['e1', 'e2', 'e3'], MIX: ['m1', 'm2', 'e1'], G: Array.from({ length: 12 }, (_, i) => 'g' + i) },
    pics: Object.fromEntries([...[1, 2, 3].map(i => ['e' + i, picture({ effectiveDate: `2020-05-02T19:0${i}:00`, latitude: ll(pho, 5)[0], longitude: ll(pho, 5)[1], locationSource: src })]), ...[1, 2].map(i => ['m' + i, picture({ effectiveDate: `2020-05-02T19:1${i}:00`, latitude: ll(pho, 5)[0], longitude: ll(pho, 5)[1], locationSource: null })]), ...Array.from({ length: 12 }, (_, i) => ['g' + i, picture({ effectiveDate: `${day}T20:${10 + i}:00`, latitude: off[0], longitude: off[1], locationSource: src })])]) });
  const guessed = await tie(hub('ESTIMATE')), own = await tie(hub(null)), refused = await tie({ events: [], episodes: [], albums: { E: ['x'] }, pics: { x: picture({ effectiveDate: '2020-05-02T19:00:00', latitude: 33.9, longitude: -118.4 }) } }).then(() => false, e => /locationSource/.test(e.message)), said = q => q.rows.map(r => r.id).sort().join();
  ok('the join: a position worked out from the picture (ESTIMATE) ties nothing, helps no other to tie, and moves no guessed point; the camera\'s own do; a position that does not say which it is, is refused', guessed.rows.length === 0 && guessed.moved.length === 0 && guessed.left === 15 && said(own) === 'E,G,MIX' && own.moved.length === 1 && own.left === 0 && refused, { estimates: { tied: said(guessed), moved: guessed.moved, left: guessed.left }, camera: { tied: said(own), moved: own.moved }, refused });
  /* a guessed point is set right only by pictures on its own ground: a neighbour's home, with more pictures than the corner has, does not draw the corner to it */
  const corner = H.place('van-ness-gardena'), taken = (p, i) => picture({ effectiveDate: `2022-10-01T12:${10 + i}:00`, latitude: p.at[0] + (i % 3) / 110574, longitude: p.at[1], locationSource: null }), shift20 = { at: [corner.at[0] + 20 / 110574, corner.at[1] - 20 / 92000] };
  const near = await tie({ events: [], episodes: [], albums: { HOME: Array.from({ length: 12 }, (_, i) => 'h' + i) }, pics: Object.fromEntries(Array.from({ length: 12 }, (_, i) => ['h' + i, taken(flat, i)])) }), kept = await tie({ events: [], episodes: [], albums: { K: Array.from({ length: 12 }, (_, i) => 'k' + i) }, pics: Object.fromEntries(Array.from({ length: 12 }, (_, i) => ['k' + i, taken(shift20, i)])) });
  ok('the join: a guessed point is set right only by pictures nearer to it than to any other place: those of the home 240 m off stay the home\'s, those round the corner itself do move it', near.rows.length === 1 && near.rows[0].place === 'gardena-2112' && !near.moved.some(m => /^van-ness/.test(m)) && kept.moved.some(m => /^van-ness/.test(m)) && kept.rows[0].place === 'van-ness-gardena', { home: [near.rows.map(r => r.place), near.moved], corner: [kept.rows.map(r => r.place), kept.moved] });
  return { pass: res.filter(r => r.pass).length, total: res.length, failed: res.filter(r => !r.pass), res };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const r = await runAtlasTest();
  for (const x of r.res) console.log(`${x.pass ? 'PASS' : 'FAIL'}  ${x.name}${x.got !== undefined ? '  — ' + JSON.stringify(x.got) : ''}`);
  console.log(`${r.pass}/${r.total}`); process.exit(r.failed.length ? 1 : 0);
}
