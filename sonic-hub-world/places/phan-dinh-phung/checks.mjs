// The Phan Đình Phùng high school: that each of its times has its files, that one can walk where one could, that its door is there.
// Run from the module's folder after a build: node places/phan-dinh-phung/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import fs from 'fs';
import meta from './meta.js';
import * as P from './plan.js';
import { SOLIDS } from './solids.js';
import { TIMES, POSTERS, BOARD } from './times.js';
import { ATLAS } from '../../engine/atlas.js';

const PLACE = 'phan-dinh-phung';
const browser = await launch();
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: PLACE, ...more });

/* ── the files ── */
const size = f => { try { return fs.statSync(new URL('./world/' + f, import.meta.url)).size; } catch { return 0; } };
const least = f => (/^xe-.*webp$/.test(f) ? 100 : 1000);                                // (the bicycles have their light on their corners: the sheet beside it holds ten small plates)
const need = [...new Set(Object.values(TIMES).flat())].flatMap(n => [`${n}.glow`, ...meta.hours.flatMap(h => [`${n}-${h.id}.glow`, `${n}-${h.id}.webp`])]), pics = Object.values(POSTERS).flatMap(p => Object.values(p)).map(p => p + '.webp');
ok('every time has its shapes, and its light for every hour', meta.phases.every(p => TIMES[p.id] && POSTERS[p.id] && BOARD[p.id] !== undefined) && need.every(f => size(f) > least(f)) && pics.every(f => size(f) > 1000), [...need, ...pics].filter(f => size(f) <= least(f)).join(', ') || `${need.length} files`);
const own = fs.readdirSync(new URL('./world/', import.meta.url)), all = own.reduce((a, f) => a + size(f), 0), once = t => TIMES[t].reduce((a, n) => a + size(`${n}.glow`) + size(`${n}-sang.glow`) + size(`${n}-sang.webp`), 0) + own.filter(f => f.endsWith('.webp') && !/-(sang|chieu|toi)\.webp$/.test(f)).reduce((a, f) => a + size(f), 0);
ok('one time at one hour is fetched in 10 MB or less', Object.keys(TIMES).every(t => once(t) < 10e6), Object.keys(TIMES).map(t => `${t} ${(once(t) / 1e6).toFixed(1)} MB`).join(' · ') + ` (all of it ${(all / 1e6).toFixed(1)} MB)`);

/* ── the atlas: its stretches are the times of the school, its door is there on all of them ── */
const at = ATLAS.places.find(p => p.id === 'truong-phan-dinh-phung'), door = at && (at.inside || []).find(i => i.scene === PLACE);
ok('the atlas has the same stretches', !!at && meta.phases.every(p => (at.stages || []).some(t => t.from === p.from.slice(0, 7) && t.to === p.to.slice(0, 7))));
ok('its door on Cửa Bắc is there from the first of them to the last', !!door && door.from <= meta.phases[0].from.slice(0, 4) && door.to >= meta.phases.at(-1).to.slice(0, 4) && door.gate.length === 6);

/* ── where one may walk: a flood of half metres from the gate, on the plan alone ── */
const SOUTH = { k05: 'cu', k07: 'cu', k08: 'dang', k10: 'moi' };
function flood(phase) {
  const solids = [...TIMES[phase].flatMap(n => SOLIDS[n]), ...P.WALLS[SOUTH[phase]]], R = 0.19, S = 0.3, B = P.BOUNDS, seen = new Map(), q = [], y0 = 0;
  const shut = (x, z, y) => x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || solids.some(s => x + R > s[0] && x - R < s[3] && z + R > s[2] && z - R < s[5] && y + 1.45 > s[1] && y + 0.3 < s[4]);
  const v = P.VIEWS.cua.pose, start = [Math.round(v[0] / S), Math.round(v[2] / S)]; q.push([...start, y0]); seen.set(start.join(), [y0]);
  while (q.length) { const [i, j, y] = q.pop(); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const x = (i + a) * S, z = (j + b) * S, h = P.floorAt(x, z, y, SOUTH[phase]); if (y - h > 0.6 || shut(x, z, h)) continue; const k = (i + a) + ',' + (j + b), got = seen.get(k) || []; if (got.some(g => Math.abs(g - h) < 0.4)) continue; got.push(h); seen.set(k, got); q.push([i + a, j + b, h]); } }
  return (x, z, y) => { for (let a = -2; a < 3; a++) for (let b = -2; b < 3; b++) if ((seen.get((Math.round(x / S) + a) + ',' + (Math.round(z / S) + b)) || []).some(h => Math.abs(h - y) < 0.5)) return true; return false; };
}
for (const p of meta.phases) { const can = flood(p.id), miss = Object.entries(P.VIEWS).filter(([, v]) => !can(v.pose[0], v.pose[2], v.pose[1] - 1.52)).map(([k]) => k); ok(`${p.label}: from the gate he can walk to every spot of the list, up the stairs and into room 14`, !miss.length, miss.join(', ') || Object.keys(P.VIEWS).length + ' spots'); }
{ const old = flood('k07'), now = flood('k10'); ok('the new house is open below, the old one stood shut', now(48, 60, 0.12) && !old(48, 60, 0.48)); ok('behind the new house there is a yard; before it was built none', now(40, 80, 0) && !old(40, 80, 0));
  const site = flood('k08'); ok('until the works were done the way beside the yellow wall leads to the bicycles, and to the lavatory by them', [old, site].every(f => f(31.75, 58, 0) && f(34.7, 72, 0) && f(40.6, 65.9, 0.15)) && !old(29.6, 55, 0) && !old(34, 57, 0));
  ok('from there nobody gets out toward Phan Đình Phùng, which was another school\'s; after 2009 the ground is open as far as the gate there', [old, site].every(f => ![[34.7, 80], [20, 74], [48, 78], [52.6, 108]].some(([x, z]) => f(x, z, 0))) && now(52.6, 108, 0)); }

{ const at = meta.phases.map(p => [p.label, flood(p.id)]), rooms = { 'the classrooms under the arcade': [[22.2, -9.3], [62.7, -9.0]], 'the east house': [[74.0, 45.9], [73.0, 33]], 'its stair': [[74.3, 1.8], [74.3, 26.2]] };
  for (const [n, l] of Object.entries(rooms)) { const into = at.filter(([, f]) => l.some(([x, z]) => f(x, z, 0) || f(x, z, 0.39))).map(([p]) => p); ok(`nobody walks through a wall into ${n}`, !into.length, into.join(', ')); } }

/* ── the page ── */
try {
  const { page, ctx, logs } = await open({ width: 1280, height: 720 }, false); await page.click('#go-walk'); let worst = { calls: 0, tris: 0, at: '' };
  for (const p of meta.phases) {
    await page.evaluate(async id => { const W = window.__world; if (W.phase() !== id) await W.setPhase(id); W.setHour('sang'); await W.live().settled(); }, p.id);
    const r = await page.evaluate(async views => { const W = window.__world, o = []; for (const v of views) { W.goto(v); for (let i = 0; i < 3; i++) { W.renderOnce(); await new Promise(q => setTimeout(q, 15)); } o.push([v, W.info().calls, W.info().tris]); } return o; }, p.id === 'k07' ? Object.keys(P.VIEWS) : ['cua', 'san-truong', 'phia-nam', 'san-xe']);
    for (const [v, c, t] of r) { if (c > worst.calls) worst.calls = c; if (t > worst.tris) { worst.tris = t; worst.at = `${p.id} ${v}`; } }
  }
  ok('a frame costs no more than 270 calls and 520,000 triangles', worst.calls <= 270 && worst.tris <= 520000, `${worst.calls} calls, ${worst.tris} triangles (${worst.at})`);
  // what differs by a picture
  const wears = async id => page.evaluate(async id => { const W = window.__world; if (W.phase() !== id) await W.setPhase(id); await W.live().settled(); await new Promise(q => setTimeout(q, 700)); const o = {}; W.scene().traverse(m => { if (m.isMesh && m.material.userData && m.material.userData.glow) { const g = m.material.userData.glow.id; if (g === 'heart2') o[g] = m.material.visible; if (/^(posterA|posterB|board)$/.test(g)) o[g] = m.material.map && m.material.map.image ? (m.material.map.image.currentSrc || m.material.map.image.src || 'picture').split('/').pop() : null; } }); return o; }, id);
  const a = await wears('k05'), b = await wears('k07'), c = await wears('k08');
  ok('books beside the stage in 2005, sunflowers from 2007', a.posterA === 'poster05a.webp' && a.posterB === 'poster05b.webp' && b.posterA !== a.posterA && b.posterB !== a.posterB, JSON.stringify([a, b]));
  ok('the board is written on, and the wall at the back has the class\'s sign, in the spring of 2008 only', !a.board && !b.board && !!c.board && [a, b, c].map(q => q.heart2).join() === 'false,false,true', JSON.stringify(c));
  // the bicycles: only for who can see them; the dots go with the years
  const at = async (id, v) => page.evaluate(async ([id, v]) => { const W = window.__world; if (W.phase() !== id) await W.setPhase(id); await W.live().settled(); typeof v === 'string' ? W.goto(v) : W.setPose(...v); W.step(0.03); W.renderOnce(); const b = W.live().sets.find(s => s.n === 'xe'); return { bikes: !!b && b.g.group.visible, dots: W.hot().map(d => d.id) }; }, [id, v]);
  const inn = await at('k07', 'san-xe'), way = await at('k07', [31.75, 1.52, 48, 180, 0]), works = await at('k08', 'san-truong'), yard = await at('k07', 'san-truong'), up = await at('k07', 'cua-so'), late = await at('k10', 'san-xe');
  ok('the bicycles are drawn in their yard and from the way to it, not from the great yard or upstairs, nor after 2009', inn.bikes && way.bikes && !yard.bikes && !up.bikes && !late.bikes);
  ok('the dots by the bicycles hang until 2009, the one on the gate of Phan Đình Phùng from then on', ['xe-dap', 'cua-sau', 'canteen'].every(d => inn.dots.includes(d) && !late.dots.includes(d)) && late.dots.includes('cong-pdp') && !inn.dots.includes('cong-pdp'), late.dots.join());
  ok('the board of the traffic rules hangs in the spring of 2008, not in his first two years', works.dots.includes('noi-quy') && !yard.dots.includes('noi-quy') && !late.dots.includes('noi-quy'), works.dots.join());
  // the evening's lamps
  await page.evaluate(async () => { const W = window.__world; await W.setPhase('k07'); W.setHour('toi'); await W.live().settled(); W.goto('phong-14'); W.renderOnce(); }); const lit = await page.evaluate(() => window.__world.live().sets.find(s => s.n === 'trong').g.mats.some(m => m.userData.glow.id === 'tubeb')); ok('room 14 has its tubes', lit);
  ok('no errors on the page', logs.length === 0, logs.join(' | ')); await ctx.close();
} catch (e) { ok('the page ran', false, String(e.message).split('\n')[0]); }

/* ── a moment in the address opens the time it falls in ── */
try {
  const { page, ctx } = await open({ width: 900, height: 560 }, false, { query: '?at=2008-05-19T08:10' }); const s = await page.evaluate(() => ({ p: window.__world.phase(), h: window.__world.state().hour })); ok('?at=2008-05-19T08:10 opens on the building site, in the morning', s.p === 'k08' && s.h === 'sang', JSON.stringify(s)); await ctx.close();
} catch (e) { ok('the address ran', false, String(e.message).split('\n')[0]); }

/* ── built, given back and built again: nothing is left behind (engine/world/foot.js builds it so behind its door) ── */
try {
  const { page, ctx, logs } = await open({ width: 900, height: 560 }, false); await page.click('#go-walk');
  const n = async () => page.evaluate(() => { const i = window.__world.info(); return [i.geoms, i.texs ?? i.textures ?? 0]; }), go = id => page.evaluate(async id => { const W = window.__world; await W.setPhase(id); await W.live().settled(); W.renderOnce(); }, id);
  await go('k05'); await go('k10'); const a = await n(); await go('k05'); await go('k10'); const b = await n(); ok('gone round its times twice, it holds no more than after the first round', b[0] <= a[0] + 4 && b[1] <= a[1] + 4, `${a} → ${b}`); ok('no errors on the way', logs.length === 0, logs.join(' | ')); await ctx.close();
} catch (e) { ok('the rounds ran', false, String(e.message).split('\n')[0]); }

/* ── from the street: across Cửa Bắc, in at the gate, another year while he is in the yard, and out at the gate again ── */
try {
  const { page, ctx, logs } = await openPage(browser, { width: 900, height: 560, mobile: false, place: 'ha-noi', query: '?at=2008-05-19T07:45' }), I = door;
  const walk = `async until => { const W = window.__world, key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })); key('keydown'); for (let i = 0; i < 500 && !until(W); i++) { W.step(0.03); await new Promise(r => setTimeout(r, 8)); } key('keyup'); }`;
  const into = await page.evaluate(async ([I, walk]) => {
    const W = window.__world, S = W.site('pho'), B = W.site('truong-phan-dinh-phung'); W.footTo(I.out[0], I.out[1], (I.out[2] + 180) % 360, -2); for (let n = 0; n < 2600; n++) { W.step(0.03); if (n > 40 && B.state === 'here' && S.city && S.city.settled(I.out[0], I.out[1], 120)) break; await new Promise(r => setTimeout(r, 8)); }
    const shown = B.object ? B.object.children.filter(g => g.visible).map(g => g.name).join() : B.state; await (0, eval)('(' + walk + ')')(w => w.mode() !== 'foot'); for (let i = 0; i < 1200 && W.mode() !== 'inside'; i++) await new Promise(r => setTimeout(r, 25)); const i = W.inside(); return { shown, in: i && i.id, phase: i && i.phase && (i.phase.id || i.phase), dots: i ? i.dots.map(d => d.id) : [] };
  }, [I, walk]);
  ok('walking at the gate on Cửa Bắc in May 2008 takes him into the yard as it was then', into.in === 'phan-dinh-phung' && into.phase === 'k08' && into.dots.includes('ra-ngoai'), JSON.stringify(into));
  const later = await page.evaluate(async () => { const W = window.__world; W.setWhen('2011-06-01'); for (let i = 0; i < 1200; i++) { const q = W.inside(); if (W.mode() === 'inside' && q && q.phase && (q.phase.id || q.phase) === 'k10') break; await new Promise(r => setTimeout(r, 25)); } const q = W.inside(); return q && q.phase && (q.phase.id || q.phase); });
  ok('another year chosen in the yard shows him the yard of that year', later === 'k10', String(later));
  const gone = await page.evaluate(async ([walk, v]) => { const W = window.__world, k = W.walker(); k.setPose(v[0], v[1], v[2], 270, -2); await (0, eval)('(' + walk + ')')(w => w.mode() !== 'inside'); for (let i = 0; i < 400 && W.mode() !== 'foot'; i++) await new Promise(r => setTimeout(r, 25)); W.step(0.03); return { mode: W.mode(), at: W.foot(), when: W.when() }; }, [walk, P.VIEWS.cua.pose]);
  ok('walking out at the gate he stands on Cửa Bắc again, in the same year', gone.mode === 'foot' && Math.hypot(gone.at.x - I.out[0], gone.at.z - I.out[1]) < 1.2 && gone.when.startsWith('2011'), JSON.stringify([gone.mode, gone.when, gone.at && [gone.at.x, gone.at.z]]));
  ok('no errors between street and yard', logs.length === 0, logs.join(' | ')); await ctx.close();
} catch (e) { ok('the way in from the street ran', false, String(e.message).split('\n')[0]); }

await browser.close(); const bad = results.filter(r => r[0] === 'FAIL').length; console.log(`${results.length - bad}/${results.length} passed`); process.exit(bad ? 1 : 0);
