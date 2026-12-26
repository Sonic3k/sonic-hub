// The rows of places to eat at 831 N Douglas St and the court behind their hedges (edge.js, edge.json), as his pictures of 29/4/2021 have them.
//   - from where each of three of his pictures was taken, a ray through a point read in it meets the thing the picture has there, where the plan says it
//     stands; and just over a thing's top, or in the picture's sky, it does not
//   - he stands there by the atlas (the spot in the court), walks to it from the car's stall, out between the hedges to N Douglas St and past the board to
//     Maple Ave; the planter, the hedges, the walls and the tables stop him
//   - the bowl is on its table on its day and on no other, its dot opens its card; the lamps' light lies on the paving at night only
//   - what the tiles had there is gone (two blocks, a hedge, a board, palms); no error, no tile failed; what a frame costs there
// The cameras (x, y, z in the world's metres; turn from south toward the west, pitch, roll) were solved from corners of the planter, the paving and the rows; the lens is
// the telephone's own (26 mm, 1051.6 pixels of 1400 by 1050). (The car park's paint is read 6 pixels higher than in the picture: the tiles' lot lies 3 cm nearer the walk's height than the real one.) Run from the module's folder after a build: node places/south-bay/edge-checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import { ROUTE } from '../../tools/walkroute.mjs';
import E from './edge.json' with { type: 'json' };

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const CAM = { A: [1044.961, 1.654, -499.883, -45.426, 1.079, -0.037], B: [1044.901, 1.646, -499.658, -20.363, 3.822, 0.913], C: [1036.936, 1.6, -550.282, -1.764, 3.81, 0.663] };
/* what each point of a picture is: [camera, x, y, what the ray must meet (the site's mesh), where (x, z; null: not said), how near in metres] */
const SEEN = [
  ['A', 637, 620, /steel/, Q => Q.columns.at[0], 0.4, 'the first column'], ['A', 637, 297, /steel|clear|lamps/, Q => Q.columns.at[0], 0.4, 'its head'], ['A', 1109, 600, /steel/, Q => Q.columns.at[1], 0.5, 'the second column'], ['A', 210, 560, /steel|clear|lamps/, Q => Q.columns.at[2], 0.6, 'the third column'],
  ['A', 692, 680, /plain/, Q => Q.bins[0], 0.45, 'the bin by the first column'], ['A', 560, 685, /walls$/, () => [1053.9, -493.25], 0.6, 'the planter\'s north side'], ['A', 745, 680, /walls$/, () => [1052.35, -491.6], 0.6, 'its west side'], ['A', 560, 625, /bark/, null, 0, 'the mound of bark'],
  ['A', 490, 590, /trees$/, Q => Q.olives[0].at, 0.6, 'the first olive\'s foot'], ['A', 808, 570, /trees$/, Q => Q.olives[1].at, 0.9, 'the second olive\'s trunk'], ['A', 420, 230, /olives/, null, 0, 'the first olive\'s head'], ['A', 850, 230, /olives/, null, 0, 'the second olive\'s head'],
  ['A', 969, 482, /cloth/, Q => Q.umbrellas[0].at, 1.5, 'the green umbrella'], ['A', 970, 590, /steel/, Q => Q.umbrellas[0].at, 0.25, 'its pole'], ['A', 860, 515, /cloth/, Q => Q.umbrellas[4].at, 1.6, 'a red umbrella'],
  ['A', 25, 560, /trees$/, () => [1066.3, -495.4], 1.0, 'the hedge on the east'], ['A', 1180, 560, /trees$/, () => [1053.3, -478.0], 1.4, 'the hedge on the south'], ['A', 1340, 570, /trees$/, () => [1050.9, -476.4], 1.2, 'the hedge\'s last step'], ['A', 700, 950, /ground/, null, 0, 'the paving'],
  ['B', 1063, 400, /steel|names/, () => [1045.45, -477.8], 0.6, 'the board of names, end on'], ['B', 1350, 600, /walls$/, () => [1043.3, -491.6], 0.8, 'the dark tower'], ['B', 1398, 330, /glass/, () => [1043.2, -492.8], 0.8, 'its window'], ['B', 1242, 600, /stone/, () => [1042.72, -481.0], 1.2, 'the stone wall past it'],
  ['B', 1255, 220, /walls$/, () => [1042.72, -484.0], 2.0, 'the white wall over it'], ['B', 1002, 538, /cloth/, Q => Q.umbrellas[1].at, 1.5, 'the umbrella by the south row'], ['B', 1290, 691, /mesh|steel/, Q => Q.tables[5], 0.6, 'a table by the wall'], ['B', 1010, 709, /steel/, Q => Q.umbrellas[1].at, 0.6, 'that umbrella\'s foot'],
  ['C', 170, 412, /names|steel/, () => [1047.2, -531.6], 1.4, 'the first name over the glass'], ['C', 312, 458, /names|steel/, () => [1047.2, -524.6], 1.6, 'the second'], ['C', 392, 484, /names|steel/, () => [1047.2, -519.2], 1.8, 'the third'], ['C', 458, 504, /names|steel/, () => [1047.2, -511.6], 2.4, 'the fourth'],
  ['C', 200, 508, /cloth/, null, 0, 'an awning'], ['C', 424, 620, /steel/, () => E.park.columns[0], 0.4, 'the column on the walk'], ['C', 356, 690, /walls$/, () => E.park.boxes[0], 0.7, 'the box with a tree'], ['C', 652, 507, /walls|steel/, () => [1041.0, -497.1], 1.2, 'the south row\'s dark tower'],
  ['C', 860, 500, /walls$/, () => [1030.3, -495.6], 1.2, 'its white wall'], ['C', 400, 971, /paint/, () => [1038.5, -545.45], 0.8, 'the hatched strip'], ['C', 355, 833, /plain/, () => [1039.7, -542.4], 0.6, 'the blue wheel stop'],
];
/* where the picture has nothing of the place: over a column's head, over the hedge, in the sky */
const CLEAR = [['A', 637, 278, /steel/, 'over the first column'], ['A', 30, 486, /trees$/, 'over the hedge on the east'], ['A', 1300, 480, /./, 'over the hedge on the south'], ['A', 420, 60, /./, 'over the olives'], ['A', 1250, 250, /./, 'where the street\'s lamp stands'], ['B', 1063, 345, /./, 'over the board of names'], ['B', 720, 250, /./, 'the open sky to the south'], ['C', 700, 300, /./, 'the sky over the south row']];

const browser = await launch();
const { page, logs } = await openPage(browser, { width: 700, height: 525, mobile: false, place: 'south-bay', query: '?at=2021-04-30T06:36&to=douglas-st-el-segundo' }); page.setDefaultTimeout(0);
const settle = () => page.evaluate(async () => { const W = window.__world; for (let k = 0; k < 900 && !W.settled(1); k++) { W.step(1e-6); await new Promise(f => setTimeout(f, 20)); } W.step(0.02); });

/* ── his pictures ── */
const rays = async (name, list) => {
  const c = CAM[name], r = d => d * Math.PI / 180, [y, p, q] = c.slice(3).map(r), f = [Math.sin(y) * Math.cos(p), Math.sin(p), -Math.cos(y) * Math.cos(p)], r0 = [Math.cos(y), 0, Math.sin(y)], u0 = [r0[1] * f[2] - r0[2] * f[1], r0[2] * f[0] - r0[0] * f[2], r0[0] * f[1] - r0[1] * f[0]];
  const R = r0.map((v, i) => v * Math.cos(q) - u0[i] * Math.sin(q)), D = u0.map((v, i) => -(v * Math.cos(q) + r0[i] * Math.sin(q))), F = 1051.61;
  const dirs = list.map(([, x, yy]) => { const a = (x - 700) / F, b = (yy - 525) / F, d = f.map((v, i) => v + a * R[i] + b * D[i]); return [-d[0], d[1], -d[2]]; }), fwd = [-f[0], f[1], -f[2]];
  return page.evaluate(async ({ eye, dirs, fwd }) => {
    const W = window.__world; W.from(eye, eye.map((v, i) => v + fwd[i] * 20), 53); for (let k = 0; k < 900; k++) { W.step(0.016); if (k > 20 && W.settled(1)) break; await new Promise(f => setTimeout(f, 20)); }
    const { THREE, scene } = W.stage(), g = scene.getObjectByName('site douglas-831'), ray = new THREE.Raycaster(); scene.updateMatrixWorld(true); const seen = o => { for (let q = o; q; q = q.parent) if (!q.visible) return false; return true; };
    return dirs.map(d => { ray.set(new THREE.Vector3(...eye), new THREE.Vector3(...d).normalize()); const h = ray.intersectObject(g, true).filter(q => seen(q.object) && !/pools/.test(q.object.name)); return h.length ? { on: h[0].object.name || (h[0].object.parent && h[0].object.parent.name), all: h.slice(0, 6).map(q => q.object.name), at: h[0].point.toArray().map(v => +v.toFixed(2)) } : null; });
  }, { eye: c.slice(0, 3), dirs, fwd });
};
for (const k of 'ABC') {
  const mine = SEEN.filter(q => q[0] === k), got = await rays(k, mine), bad = [], far = [];
  mine.forEach(([, x, y, re, where, tol, what], i) => { const h = got[i], w = where && where(E.court); if (!h || !re.test(h.on)) { bad.push(`${what} (${x}, ${y}): ${h ? h.on + ' at ' + h.at : 'nothing'}`); return; } if (w) { const d = Math.hypot(h.at[0] - w[0], h.at[2] - w[1]); if (d > tol) bad.push(`${what}: ${d.toFixed(2)} m from ${w}, at ${h.at}`); else far.push(d); } });
  ok(`picture ${k}: a ray through each thing read in it meets that thing where the plan has it`, !bad.length, bad.join(' · ') || `${mine.length} things; those with a place are ${(far.reduce((a, v) => a + v, 0) / far.length).toFixed(2)} m from it on the mean, ${Math.max(...far).toFixed(2)} at most`);
  const none = CLEAR.filter(q => q[0] === k), g2 = await rays(k, none), over = none.filter((q, i) => g2[i] && g2[i].all.some(n => q[3].test(n))).map((q) => `${q[4]}: ${g2[none.indexOf(q)].all.join(', ')}`);
  ok(`picture ${k}: and where it has only sky or what lies behind, the place has nothing`, !over.length, over.join(' · ') || none.map(q => q[4]).join(', '));
}

/* ── on foot ── */
await page.evaluate(() => window.__world.from()); await page.evaluate(() => window.__world.goTo({ to: 'douglas-st-el-segundo', spot: 'san-trong', foot: true })).catch(() => {});
const here = await page.evaluate(async () => { const W = window.__world, a = W.atlas(), p = a.places.find(q => q.id === 'douglas-st-el-segundo'); await W.loadZones('el-segundo'); const s = p.spots.find(q => q.id === 'san-trong'); if (s) W.footTo(s.foot[0], s.foot[1], s.foot[2], 1); return { ids: p.spots.map(q => q.id), foot: s && s.foot, at: W.walker().at(), walks: W.walks().filter(q => /douglas/.test(q.id)).map(q => [q.id, q.name, q.solids]) }; }); await settle();
ok('the atlas has the court among the place\'s spots, after the car\'s stall, and he stands there at his own eyes\' height over the paving', here.ids[0] === 'bai-xe' && here.ids.includes('san-trong') && Math.hypot(here.at[0] - CAM.A[0], here.at[2] - CAM.A[2]) < 0.05 && Math.abs(here.at[1] - 1.55) < 0.03, JSON.stringify(here));
const near = (path, q) => Math.min(...path.map(p => Math.hypot(p[0] - q[0], p[1] - q[1])));
const press = (from, h, s = 4) => page.evaluate(async ({ from, h, s }) => { const W = window.__world, key = (c, d) => window.dispatchEvent(new KeyboardEvent(d ? 'keydown' : 'keyup', { code: c, key: c.slice(-1).toLowerCase(), bubbles: true })); W.footTo(from[0], from[1], h, 0); W.step(0.02); key('KeyW', true); const path = []; for (let t = 0; t < s; t += 0.05) { W.step(0.05); const q = W.walker().at(); path.push([q[0], q[2]]); } key('KeyW', false); W.step(0.05); const a = W.walker().at(); return [+a[0].toFixed(2), +a[2].toFixed(2), path]; }, { from, h, s });
{
  const S = [['the planter', [1050.4, -491.6], 90, p => p[0] < 1052.35 && p[0] > 1051.2], ['the hedge on the south', [1062.6, -483.3], 180, p => p[1] < -481.4 && p[1] > -482.6], ['the hedge on the east', [1064.6, -489.0], 90, p => p[0] < 1066.3 && p[0] > 1065.2], ['the stone wall of the south row', [1044.6, -484.0], 270, p => p[0] > 1042.7 && p[0] < 1043.9],
    ['the dark tower', [1044.8, -493.6], 270, p => p[0] > 1043.3 && p[0] < 1044.2], ['the main row\'s end', [1049.6, -498.4], 0, p => p[1] > -499.7 && p[1] < -498.9], ['a table (he goes round it)', [1059.0, -496.4], 180, p => near(p[2], E.court.tables[2]) > 0.5], ['the first column (round it)', [1050.6, -495.2], 135, p => near(p[2], E.court.columns.at[0]) > 0.35]], bad = [], said = [];
  for (const [n, a, h, good] of S) { const p = await press(a, h); (good(p) ? said : bad).push(`${n} ${p.slice(0, 2)}`); } ok('what stands there stops him: the planter, the hedges, both rows\' walls, a table, a column', !bad.length, bad.join(' · ') || said.join(' · '));
}
for (const [n, from, to] of [['from the car\'s stall to the court', [1034.3, -509.95], [1050.3, -492.2]], ['round the planter to the far side of the court', [1050.3, -492.2], [1063.9, -487.6]], ['out between the hedges to N Douglas St', [1063.9, -492.4], [1076.0, -486.0]], ['past the board of names to Maple Ave', [1047.3, -480.5], [1043.0, -470.0]]]) {
  const r = await page.evaluate(ROUTE, { zone: 'el-segundo', from, to }); ok(`he walks ${n}`, r.found && r.end < 0.8 && r.still < 1.5, `${r.m} m in ${r.s} s, longest halt ${r.still} s, ends ${r.end} m from it${r.found ? '' : ' (no way found)'}`);
}

/* ── the day, the hour ── */
await page.evaluate(() => window.__world.footTo(1050.9, -491.6, 150, -14)); await settle();
const day = d => page.evaluate(d => { const W = window.__world; W.setWhen(d); W.from([1035, 60, 200], [1035, 0, 0]); W.step(0.02); W.from(); W.step(0.02); W.step(0.02);   /* (gone out of sight of it and back: its near parts hidden and shown again) */ const live = W.site('douglas-831'), h = W.walker().hot().find(q => q.id === 'to-poke'); W.step(0.02); return { meal: live.meal.visible, dot: !!(h && W.walker().hot().find(q => q.id === 'to-poke').shown), card: live.card('to-poke').title, when: W.when() }; }, d);
{ const a = await day('2021-04-27'), b = await day('2021-04-29'), c = await day('2021-04-30'), d = await day('2015-08-20'); await day('2021-04-29'); ok('his bowl stands on the table on 29/4/2021 and on no other day, and its dot with it', b.meal && b.dot && b.card === 'Tô poke' && [a, c, d].every(q => !q.meal && !q.dot), JSON.stringify([a, b, c, d])); }
const lit = await page.evaluate(async () => { const W = window.__world, away = () => { W.from([1035, 60, 200], [1035, 0, 0]); W.step(0.02); W.from([1050, 1.7, -495], [1056, 1.5, -489]); W.step(0.02); W.step(0.02); }, get = () => { const g = W.scene().getObjectByName('site douglas-831'), q = n => g.getObjectByName(n); return { pools: q('pools').visible && q('edge fine night').visible, lamp: q('edge fine lamps').material.emissiveIntensity, names: q('edge walls names').material.emissiveIntensity, glass: q('edge walls glass').material.emissiveIntensity }; }; const o = {}; for (const h of ['sang', 'chieu', 'toi']) { W.setHour(h); away(); o[h] = get(); } W.setHour('chieu'); W.from(); W.step(0.02); return o; });
ok('at night the columns, the glass and the names are lit and their light lies on the paving; by day not', lit.toi.pools && lit.toi.lamp > 1.5 && lit.toi.names > 0.5 && lit.toi.glass > 0.5 && ['sang', 'chieu'].every(h => !lit[h].pools && lit[h].names === 0 && lit[h].glass === 0), JSON.stringify(lit));

/* ── what the tiles had, what it costs ── */
const under = await page.evaluate(() => { const W = window.__world, { THREE, scene } = W.stage(), ray = new THREE.Raycaster(), g = scene.getObjectByName('site douglas-831'), own = o => { for (let q = o; q; q = q.parent) if (q === g) return true; return false; }, top = (x, z) => { ray.set(new THREE.Vector3(x, 60, z), new THREE.Vector3(0, -1, 0)); const h = ray.intersectObjects(scene.children.filter(c => c.visible && !/^(sky|foot|car)/.test(c.name || '')), true).filter(q => q.object.visible && !q.object.isSprite && !q.object.isInstancedMesh && q.point.y < 40 && q.point.y > -1); return h.length ? { own: own(h[0].object), y: +h[0].point.y.toFixed(2), n: h[0].object.name } : null; }; return { main: top(1055, -530), row: top(1020, -487), hedge: top(1066.8, -489), post: top(1062.6, -494.6), palm: top(1048.1, -472.2) }; });
ok('the two blocks, the hedge and the board the tiles had there have made way', under.main && under.main.own && under.row && under.row.own && under.hedge && under.hedge.own && under.post && under.post.y < 3, JSON.stringify(under));
const cost = []; for (const [k, eye, at] of [['in the court', [1044.96, 1.65, -499.88], [1059, 1.9, -486]], ['before the main row', [1036.9, 1.5, -550.3], [1037.5, 2.8, -530]], ['from N Douglas St', [1078, 1.7, -478], [1064, 2.5, -492]]]) cost.push([k, await page.evaluate(async ([a, b]) => { const W = window.__world; W.from(a, b, 60); for (let k = 0; k < 700; k++) { W.step(0.016); if (k > 20 && W.settled(1)) break; await new Promise(f => setTimeout(f, 20)); } W.step(1e-4); W.renderOnce(); W.renderOnce(); const i = W.info(); return [i.calls, i.tris]; }, [eye, at])]);
ok('what a frame costs there', cost.every(q => q[1][0] <= 340 && q[1][1] <= 900000), cost.map(q => `${q[0]} ${q[1][0]} calls, ${Math.round(q[1][1] / 1000)}k triangles`).join(' · '));
const failed = await page.evaluate(() => window.__world.tiles().failed); ok('no error, no tile failed', !logs.length && !failed, logs.slice(0, 4).join(' | ') || 'none');
await browser.close();
const bad = results.filter(r => !r).length; console.log(bad ? `edge: ${bad} FAILED` : `edge: all ${results.length} passed`); process.exit(bad ? 1 : 0);
