// The atlas's helpers (engine/atlas.js) on a made-up atlas, in Node — no browser. Run on its own
// (`node tools/atlas-test.mjs`, exit 1 on a failure) or by places/<x>/checks.mjs (`runAtlasTest()` → { pass, total, failed }).
// What is expected is stated here, before anything is measured: the dates and the answers are written by hand.
import * as H from '../engine/atlas.js';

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

export function runAtlasTest() {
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
  return { pass: res.filter(r => r.pass).length, total: res.length, failed: res.filter(r => !r.pass), res };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const r = runAtlasTest();
  for (const x of r.res) console.log(`${x.pass ? 'PASS' : 'FAIL'}  ${x.name}${x.got !== undefined ? '  — ' + JSON.stringify(x.got) : ''}`);
  console.log(`${r.pass}/${r.total}`); process.exit(r.failed.length ? 1 : 0);
}
