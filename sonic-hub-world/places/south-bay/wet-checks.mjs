// South Bay's weather by the day (weather.json): 29/12/2022, the evening he left. What his pictures of it show, looked for in the picture the page makes:
//   - a moment's hour is the sun's: a quarter past five is evening in December and broad day in July
//   - on that evening the road shines: under a lamp ahead there is a column of its light in the road, a signal's colour under a signal, the road between them dark;
//     the same spot at the same minute on a dry evening of that month has neither
//   - the way there from Gardena is his: on the I-105 past the towers, and out at Nash Street
//   - Nash Street under the light rail as his clip of that evening and his picture of 22/9/2015 have it: the piers, the lamps under the girder in the order they burn white and orange, the girder 6.1 m over the street
//   - what stands by a street takes its lamps' light, in the lamps' colours
//   - in the car: drops on the glass, fewer where the wipers go; the mirrors dark after dark
//   - another day, another hour: dry again, at once; and none of it costs more than a few draw calls
// Run from the module's folder after a build: node places/south-bay/wet-checks.mjs
import fs from 'fs';
import { launch, open } from '../../tools/lib.mjs';
const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const rd = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), DAYS = rd('./weather.json').days;

ok('every day with a weather of its own says what was seen of it', DAYS.length > 0 && DAYS.every(d => /^\d{4}-\d\d-\d\d$/.test(d.when) && ['sang', 'chieu', 'toi'].includes(d.hour) && d.wet >= 0 && d.wet <= 1 && /IMG_\d+/.test(d.src) && /GUESSED/.test(d.src)));
{ const R = rd('./world/routes/gardena-2112-att.json'), at = [], P = R.pts; for (let k = 0; k < P.length; k += 2) at.push([P[k] / 1000, P[k + 1] / 1000]);
  // where he was at 17:19:04, :06, :08 and :14, solved on the towers' corners in IMG_7295, 7297, 7298, 7300 (imperial.json); and the telephone's own word for 17:19:49, on the way out (IMG_7305), as good as that is in a moving car
  const off = (x, z) => Math.min(...at.map(p => Math.hypot(p[0] - x, p[1] - z))), d = [[1156, -926], [1111, -937], [1065, -941], [912, -920]].map(p => off(...p)), out = off(711, -980);
  ok('the drive from Gardena to the garage goes the way he came that evening: past the towers on the I-105, out at Nash Street', d.every(v => v < 16) && out < 45, d.map(v => v.toFixed(0) + ' m').join(', ') + `; the way out ${out.toFixed(0)} m`); }

{ /* Nash Street: what was read off the clip and the picture (data/stations.json, lamps.json, planted.json) stands in the tiles, once each */
  const T = 500, tile = (x, z) => rd(`./world/tiles/${Math.floor(x / T)}_${Math.floor(z / T)}.json`), S = rd('./data/stations.json'), L = rd('./data/lamps.json'), G = rd('./data/planted.json').rows, V = S.viaducts[0], seen = new Map(), get = (x, z) => { const k = Math.floor(x / T) + '_' + Math.floor(z / T); return seen.get(k) || seen.set(k, tile(x, z)).get(k); };
  const at = (list, x, z, say) => (list || []).filter(q => Math.hypot(q[say] / 10 + Math.floor(x / T) * T - x, q[say + 1] / 10 + Math.floor(z / T) * T - z) < 0.08);
  const lost = V.piers.filter(([x, z, kind]) => { const h = at(get(x, z).q, x, z, 0); return h.length !== 1 || h[0][4] !== kind; }), more = [...seen.values()].flatMap(t => (t.q || []).filter(q => [0, 3, 4].includes(q[4])).map(q => [t.i * T + q[0] / 10, t.j * T + q[1] / 10])).filter(([x, z]) => x > V.clear[0] && x < V.clear[1] && z > V.clear[2] && z < V.clear[3]).length;
  ok('the light rail over Nash Street stands on the piers he photographed, and on no other', !lost.length && more === V.piers.length, `${V.piers.length} piers${lost.length ? ', not there: ' + JSON.stringify(lost.slice(0, 4)) : ''}, ${more} in the tiles`);
  const hung = L.hung.flatMap(r => r.at.map(q => [...q, r.y])), dark = hung.filter(([x, z, light, y]) => { const h = at((get(x, z).p || []).filter(p => p[0] === 6), x, z, 1); return h.length !== 1 || h[0][4] !== light || Math.abs(h[0][3] / 10 - y) > 0.06; }), poles = L.hung.flatMap(r => (get(r.box[0], (r.box[2] + r.box[3]) / 2).p || []).filter(p => p[0] === 2).map(p => [Math.floor(r.box[0] / T) * T + p[1] / 10, Math.floor(r.box[2] / T) * T + p[2] / 10]).filter(([x, z]) => x > r.box[0] && x < r.box[1] && z > r.box[2] && z < r.box[3]));
  ok('the lamps under its girder hang where the clip has them, white and orange in its order; no lamp post stands through the girder', !dark.length && !poles.length && hung.some(q => q[2] === 2) && hung.some(q => q[2] === 1), `${hung.length} lamps${dark.length ? ', not there: ' + JSON.stringify(dark.slice(0, 3)) : ''}, ${poles.length} posts`);
  const up = (get(690, -300).e || []).filter(e => e[0] === 0).map(e => e[1] / 10 - 2.3); ok('its underside is 6.1 m over the street', up.length > 20 && up.every(v => Math.abs(v - 6.1) < 0.15), `${Math.min(...up).toFixed(2)} to ${Math.max(...up).toFixed(2)} m`);
  const trees = G.flatMap(r => [...r.palms.map(q => [1, ...q]), ...r.trees.map(q => [0, ...q])]), gone = trees.filter(([k, x, z]) => at((get(x, z).p || []).filter(p => p[0] === k), x, z, 1).length !== 1); ok('the palms in their groups and the trees of its east walk stand where he passed them', !gone.length, `${trees.length} of them${gone.length ? ', not there: ' + JSON.stringify(gone.slice(0, 3)) : ''}`); }

const b = await launch();
const { page, logs } = await open(b, { width: 800, height: 450, place: 'south-bay', query: '?at=2022-12-30T07:22&to=att', pause: false }); page.setDefaultTimeout(0);
const S = await page.evaluate(async () => {
  const W = window.__world, out = {}; W.hideIntro && W.hideIntro(); await W.loadAll(); W.pause(true);
  out.open = { hour: document.querySelector('[id^=h-][aria-pressed=true]').id, when: W.when(), wet: W.lit().wet };
  W.route('att-esa'); W.go();
  const gl = document.getElementById('scene'), c2 = document.createElement('canvas'); c2.width = 800; c2.height = 450; const g = c2.getContext('2d', { willReadFrequently: true });
  const shot = () => { W.draw(); g.drawImage(gl, 0, 0, 800, 450); return g.getImageData(0, 0, 800, 450).data; };
  const stand = async s => { W.at(s); for (let k = 0; k < 160; k++) { W.step(0.05); if (k > 12 && W.settled(2)) break; await new Promise(q => setTimeout(q, 30)); } };
  /* the road ahead from his seat without the car: how bright its brightest and its middling pixels are, and the brightest of a colour */
  const road = d => { const L = [], C = { red: 0, green: 0 }; for (let y = 250; y < 330; y++) for (let x = 200; x < 640; x++) { const i = 4 * (y * 800 + x), R = d[i], G = d[i + 1], B = d[i + 2]; L.push(0.3 * R + 0.59 * G + 0.11 * B); if (R - Math.max(G, B) > C.red) C.red = R - Math.max(G, B); if (G - R > C.green) C.green = G - R; } L.sort((a, b) => a - b); return { mid: Math.round(L[L.length >> 1]), top: Math.round(L[Math.floor(L.length * 0.995)]), ...C }; };
  const at = async (s, day) => { if (day) W.setWhen(day); W.setHour('toi'); await stand(s); W.setView('road'); for (let k = 0; k < 30; k++) W.step(0.05); const d = shot(), r = { ...road(d), ...W.lit(), sky: [] }; for (const [x, y] of [[300, 30], [500, 60]]) { const i = 4 * (y * 800 + x); r.sky.push(d[i], d[i + 1], d[i + 2]); } r.cost = W.cost(); return r; };
  out.wet = await at(700); out.dry = await at(700, '2022-12-14'); out.again = await at(700, '2022-12-29');
  W.setHour('chieu'); W.step(0.05); shot(); out.day = W.lit(); out.dayWeather = W.weather();
  W.setHour('toi'); W.step(0.05); W.setView('cabin'); W.step(0.05); out.lit = W.lit();
  /* the glass: the same frame with and without the drops */
  { const cab = W.cabin(), drops = []; cab.scene.traverse(o => { if (o.name === 'drops on the glass') drops.push(o); }); out.drops = drops.length; const A = shot().slice(); drops.forEach(o => { o.visible = false; }); const B = shot().slice(); drops.forEach(o => { o.visible = true; });
    const share = (x0, y0, x1, y1) => { let n = 0, t = 0; for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = 4 * (y * 800 + x); t++; if (A[i] + A[i + 1] + A[i + 2] - B[i] - B[i + 1] - B[i + 2] > 6) n++; } return +(n / t).toFixed(3); };
    out.glass = { high: share(330, 4, 640, 40), swept: share(300, 150, 560, 200), below: share(300, 260, 500, 440) }; const c = W.cost(); out.cabin = c.cabin; const m = []; cab.scene.traverse(o => { if (o.isMesh && o.material && o.material.isMeshBasicMaterial && o.material.map && o.material.map.image && o.material.map.image.width === 128 && o.material.map.image.height === 64) m.push(o.material.color.r); }); out.mirror = m; }
  return out;
});
/* what stands by a street takes its lamps' light: two piers of the same concrete on Nash Street, one between orange lamps, one between white ones, from ten metres off; by day the two are alike
   (seen in the morning, both in one light: late in the afternoon the low sun strikes one, and the other stands in the shadow of the building across the street) */
const N = await page.evaluate(async () => {
  const W = window.__world, out = {}, gl = document.getElementById('scene'), c2 = document.createElement('canvas'); c2.width = 800; c2.height = 450; const g = c2.getContext('2d', { willReadFrequently: true });
  const see = async (x, z, dz) => { const e = [x - 4, 1.6, z + dz]; W.footTo(e[0], e[2], 180, 0, 0); W.from(e, [x, 3, z], 24); for (let k = 0; k < 120; k++) { W.step(0.04); if (k > 12 && W.settled(2)) break; await new Promise(q => setTimeout(q, 30)); } for (let k = 0; k < 20; k++) W.step(0.05);
    W.draw(); g.drawImage(gl, 0, 0, 800, 450); const d = g.getImageData(396, 215, 8, 20).data, m = [0, 0, 0]; for (let i = 0; i < d.length; i += 4) for (let k = 0; k < 3; k++) m[k] += d[i + k] / (d.length / 4); return m.map(Math.round); };
  for (const h of ['toi', 'sang']) { W.setHour(h); out[h] = { orange: await see(689.4, -138.8, 9), white: await see(689.4, -222, 9) }; }
  return out;
});
{ const warm = ([r, , b]) => r / Math.max(1, b), T = N.toi, D = N.sang, sum = v => v[0] + v[1] + v[2];
  ok('a pier between orange lamps is orange after dark, one between white lamps is not; by day they are alike', warm(T.orange) > 1.5 && warm(T.white) < 1.25 && sum(T.orange) > 120 && sum(T.white) > 120 && Math.abs(warm(D.orange) - warm(D.white)) < 0.08, JSON.stringify(N)); }
ok('17:22 on 29/12/2022 opens in the evening, on a wet road', S.open.hour === 'h-toi' && S.open.when === '2022-12-29' && S.open.wet === 1, JSON.stringify(S.open));
ok('the lights stand in the wet road: columns of the lamps’ light in it, a signal’s red or green, the road between them dark', S.wet.strips >= 12 && S.wet.top > S.wet.mid + 60 && Math.max(S.wet.red, S.wet.green) > 60 && S.wet.mid < 110, JSON.stringify({ ...S.wet, cost: undefined }));
ok('two weeks before, at the same spot, the road is dry: no column and no colour in it, and paler', S.dry.strips === 0 && S.dry.wet === 0 && S.dry.mid > S.wet.mid + 12 && Math.max(S.dry.red, S.dry.green) < 50, JSON.stringify({ ...S.dry, cost: undefined }));
ok('back to that day it is wet again', S.again.strips >= 12 && S.again.wet === 1);
ok('the sky of that evening is its own: grey, paler than a clear night’s', S.wet.sky.slice(0, 3).reduce((a, v) => a + v, 0) > S.dry.sky.slice(0, 3).reduce((a, v) => a + v, 0) + 24 && Math.max(...S.wet.sky.slice(0, 3)) - Math.min(...S.wet.sky.slice(0, 3)) < 16, `${S.wet.sky.slice(0, 3)} against ${S.dry.sky.slice(0, 3)}`);
ok('by day there is none of it', S.day.strips === 0 && S.day.sparks === 0 && S.day.wet === 0 && S.dayWeather === null, JSON.stringify(S.day));
ok('after dark the signals and the other cars are bright points, on dry evenings too', S.dry.sparks >= 3 && S.wet.sparks >= 3, `${S.wet.sparks} and ${S.dry.sparks}`);
ok('drops on the glass, fewer where the wipers go, none on the dashboard', S.drops === 1 && S.glass.high > 0.03 && S.glass.high > 1.5 * S.glass.swept && S.glass.below === 0, JSON.stringify(S.glass));
ok('the mirrors are dark after dark', S.mirror.length > 0 && S.mirror.every(v => v < 0.2), String(S.mirror));
ok('it costs a few draw calls', S.wet.cost.world.calls - S.dry.cost.world.calls <= 3 && S.wet.cost.world.calls < 460 && S.cabin.calls <= 60, `${S.wet.cost.world.calls} on the wet road, ${S.dry.cost.world.calls} on the dry; the cabin ${S.cabin.calls}`);
{ const { page: p2 } = await open(b, { width: 400, height: 300, place: 'south-bay', query: '?at=2021-07-05T07:18&to=att', pause: true }); ok('the same clock in July is broad day', (await p2.evaluate(() => document.querySelector('[id^=h-][aria-pressed=true]').id)) === 'h-chieu'); await p2.close(); }
ok('nothing went wrong on the page', !logs.length, logs.slice(0, 2).join(' | '));
await b.close(); const bad = results.filter(r => !r).length; console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`); process.exit(bad ? 1 : 0);
