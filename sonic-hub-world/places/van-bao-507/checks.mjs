// Flat 507: drives its page the way a visitor would (mouse, keys, touch) and checks that it answers.
// Run from the module's folder after a build: node places/van-bao-507/checks.mjs
import { launch, open as openPage } from '../../tools/lib.mjs';
import fs from 'fs';

const CALLS = 338;                                                                  // (330, and a rider who goes by outside: seven or eight, whether he is in the picture just then or not)
const PLACE = 'van-bao-507';
const browser = await launch();
const results = []; const ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const open = (vp, mobile, more = {}) => openPage(browser, { ...vp, mobile, place: PLACE, ...more });
const pose = page => page.evaluate(() => window.__world.pose());
// lets the page take in what was just done, then advances the walk by `ms` of its own time in 50 ms steps
const wait = async (page, ms) => { await page.waitForTimeout(60); await page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50))); };

/* ── desktop: mouse and keys ── */
try {
  const { page, ctx, logs } = await open({ width: 900, height: 560 }, false);
  ok('intro is up, bar hidden', await page.evaluate(() => !document.getElementById('intro').classList.contains('off') && getComputedStyle(document.getElementById('bottom')).visibility === 'hidden'));
  await page.click('#go-walk');
  ok('"Tự đi" closes the intro', await page.evaluate(() => document.getElementById('intro').classList.contains('off') && getComputedStyle(document.getElementById('bottom')).visibility === 'visible'));
  const p0 = await pose(page);
  await page.mouse.move(440, 220); await page.mouse.down(); await page.mouse.move(500, 220, { steps: 6 }); await page.mouse.up(); await wait(page, 400);
  const p1 = await pose(page);
  ok('drag turns the head', p1[3] !== p0[3] && p1[0] === p0[0], `${p0[3]}° → ${p1[3]}°`);
  await page.mouse.click(450, 430); await wait(page, 2500);
  const p2 = await pose(page);
  ok('click on the floor walks there', Math.hypot(p2[0] - p1[0], p2[2] - p1[2]) > 0.3, `moved ${Math.hypot(p2[0] - p1[0], p2[2] - p1[2]).toFixed(2)} m`);
  await page.focus('#scene'); await page.keyboard.down('KeyS'); await wait(page, 1200); await page.keyboard.up('KeyS'); await wait(page, 200);
  const p3 = await pose(page);
  ok('S walks backwards', Math.hypot(p3[0] - p2[0], p3[2] - p2[2]) > 0.2, `moved ${Math.hypot(p3[0] - p2[0], p3[2] - p2[2]).toFixed(2)} m`);
  await page.keyboard.down('ArrowRight'); await wait(page, 800); await page.keyboard.up('ArrowRight'); await wait(page, 200);
  const p4 = await pose(page);
  ok('→ turns', p4[3] !== p3[3], `${p3[3]}° → ${p4[3]}°`);
  // walls hold: walk into the living room's south wall for a while
  await page.evaluate(() => window.__world.setPose(4.4, 1.52, 2.0, 180, 0)); await page.keyboard.down('KeyW'); await wait(page, 2500); await page.keyboard.up('KeyW'); await wait(page, 200);
  const p5 = await pose(page);
  ok('a wall stops the walker', p5[2] > 2.5 && p5[2] < 2.75, `z = ${p5[2]}`);
  // rooms list
  await page.click('#b-rooms'); ok('rooms list opens', await page.evaluate(() => document.getElementById('rooms').classList.contains('on')));
  await page.click(`#room-list li:nth-child(${Object.keys((await import('./plan.js')).VIEWS).indexOf('bep') + 1}) button`); await page.waitForTimeout(700); await wait(page, 100);
  const p6 = await pose(page);
  ok('"Bếp" takes you to the kitchen', Math.abs(p6[0] - 3.05) < 0.05 && Math.abs(p6[2] - 2.35) < 0.05 && await page.evaluate(() => !document.getElementById('rooms').classList.contains('on')), JSON.stringify(p6));
  // year
  await page.focus('#year'); for (let i = 0; i < 3; i++) await page.keyboard.press('ArrowLeft'); await wait(page, 300);
  ok('year slider moves by keys', await page.evaluate(() => document.getElementById('year-out').textContent === '2010' && document.getElementById('where').textContent.endsWith('2010') && document.documentElement.dataset.era === '2008'), await page.evaluate(() => document.getElementById('year-out').textContent));
  // hour
  await page.click('#h-toi'); await wait(page, 300);
  ok('"Tối" presses', await page.evaluate(() => document.getElementById('h-toi').getAttribute('aria-pressed') === 'true' && document.getElementById('h-chieu').getAttribute('aria-pressed') === 'false'));
  // a hotspot by mouse
  await page.evaluate(() => window.__world.goto('goc-may-tinh')); await wait(page, 500);
  const hot = await page.evaluate(() => { const h = window.__world.hot().find(h => h.id === 'pc'); return window.__world.project(...h.pos); });
  await page.mouse.click(hot[0], hot[1]); await wait(page, 500);
  const card = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, links: [...document.querySelectorAll('#card-b a')].map(a => a.href), text: document.getElementById('card-b').textContent.slice(0, 80) }));
  ok('clicking the bright dot on the computer opens its card', card.on && card.t === 'Góc máy tính' && card.links.length === 2, JSON.stringify(card) + ' at ' + hot.map(v => v.toFixed(0)));
  ok('after a click on the picture the keys are the walker\'s again', await page.evaluate(() => document.activeElement && document.activeElement.id === 'scene'));
  if (card.on) await page.click('#card .x'); ok('× closes the card', await page.evaluate(() => !document.getElementById('card').classList.contains('on')));
  // tour
  await page.click('#b-tour'); await wait(page, 600);
  ok('tour starts', await page.evaluate(() => window.__world.touring() && document.getElementById('b-tour').textContent === 'Dừng'));
  await page.click('#b-tour'); await wait(page, 300);
  ok('tour stops', await page.evaluate(() => !window.__world.touring() && document.getElementById('b-tour').textContent === 'Tham quan'));
  ok('no errors on the page (desktop)', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('desktop run completed', false, String(e.message).split('\n')[0]); }

/* ── the address: a moment (?at=…, as Sonic Hub writes it) and a room (#…) ── */
try {
  const { page, ctx, logs } = await open({ width: 900, height: 560 }, false, { query: '?at=2010-06-15T21:00', hash: '#bep' });
  const st = await page.evaluate(() => ({ s: window.__world.state(), pose: window.__world.pose(), era: document.documentElement.dataset.era, toi: document.getElementById('h-toi').getAttribute('aria-pressed'), where: document.getElementById('where').textContent, back: [...document.querySelectorAll('.back')].every(a => a.hidden) }));
  ok('?at=2010-06-15T21:00 opens on 2010, in the evening', st.s.year === 2010 && st.s.hour === 'toi' && st.toi === 'true' && st.era === '2008' && st.where.endsWith('2010'), JSON.stringify(st.s));
  ok('#bep opens in the kitchen', Math.abs(st.pose[0] - 3.05) < 0.05 && Math.abs(st.pose[2] - 2.35) < 0.05, JSON.stringify(st.pose));
  ok('served beside the others, the page shows its link back to the list', !st.back);
  await ctx.close();
  const b = await open({ width: 900, height: 560 }, false, { query: '?at=1999-01-01T03:00' });
  const s2 = await b.page.evaluate(() => window.__world.state());
  ok('a moment outside its years is kept inside them (1999 → 2005; 03:00 is night)', s2.year === 2005 && s2.hour === 'toi', JSON.stringify(s2));
  ok('no errors on the page (address)', logs.length === 0 && b.logs.length === 0, [...logs, ...b.logs].join(' | '));
  await b.ctx.close();
} catch (e) { ok('address run completed', false, String(e.message).split('\n')[0]); }

/* ── the files its rooms come in; what a frame costs in every room at every hour; the walls; the front door leads out to the gallery ── */
try {
  const here = f => new URL(f, import.meta.url), size = f => { try { return fs.statSync(here('./world/' + f)).size; } catch { return 0; } };
  const { SET, OVER } = await import('./era.js'), { DOTS } = await import('./plan.js'), meta = (await import('./meta.js')).default, ids = [...new Set(Object.values(SET))];
  const need = [...ids.map(s => 'flat-' + s), ...Object.values(OVER).flat()].flatMap(f => [`${f}.glow`, ...meta.hours.flatMap(h => [`${f}-${h.id}.glow`, `${f}-${h.id}.webp`])]);
  ok('every year has a set of rooms, with its light for every hour', Object.keys(SET).length === meta.years.to - meta.years.from + 1 && need.every(f => size(f) > 1000), need.filter(f => size(f) <= 1000).join(', ') || `${ids.join(', ')}: ${need.length} files`);
  const { page, ctx, logs } = await open({ width: 1280, height: 720 }, false);
  await page.click('#go-walk');
  let worst = { calls: 0, tris: 0, at: '' };
  for (const h of meta.hours) {
    await page.evaluate(async id => { const W = window.__world; W.setHour(id); W.step(0.05); await W.live().settled(); W.step(0.05); }, h.id);
    for (const v of Object.keys((await import('./plan.js')).VIEWS)) {
      const i = await page.evaluate(v => { const W = window.__world; W.goto(v); W.step(0.05); W.renderOnce(); return W.info(); }, v); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: `${v}, ${h.id}` }; worst.tris = Math.max(worst.tris, i.tris);
    }
  }
  ok('a frame costs what it may, in every room at every hour', worst.calls > 0 && worst.calls <= CALLS && worst.tris <= 1.1e6, `${worst.calls} calls (${worst.at}), ${Math.round(worst.tris / 1000)}k triangles`);
  /* the year: the set it is shown in, what is laid over it, the dots and the solids that go with it; what a frame costs there */
  await page.evaluate(async () => { const W = window.__world; W.setHour('chieu'); await W.live().settled(); });
  const rooms = {}; let dear = { calls: 0, tris: 0 };
  const years = [...new Map(Object.entries(SET).map(([y, s]) => [s + (OVER[y] || ''), +y])).values()].sort((a, b) => b - a);   // one year for each set, and for what is laid over it
  for (const y of years) {
    rooms[y] = await page.evaluate(async ([y, views]) => {
      const W = window.__world, L = W.live(); W.setYear(y); await L.settled(); W.step(0.05); W.renderOnce();
      const at = id => { const h = W.hot().find(h => h.id === id); return h ? h.pos.map(v => +v.toFixed(2)) : null; }, f = L.set.g.nodes.find(n => n.name === 'fmv'); let calls = 0, tris = 0; for (const v of views) { W.goto(v); W.step(0.05); W.renderOnce(); const i = W.info(); calls = Math.max(calls, i.calls); tris = Math.max(tris, i.tris); }
      return { up: W.scene().children.filter(o => /^glow /.test(o.name) && o.visible).map(o => o.name.slice(5)).sort(), fmv: f ? f.visible : null, dilac: at('dilac'), fridge: at('fridge'), solids: L.extra.length, calls, tris };
    }, [y, Object.keys((await import('./plan.js')).VIEWS)]);
    dear = { calls: Math.max(dear.calls, rooms[y].calls), tris: Math.max(dear.tris, rooms[y].tris) };
  }
  const { DOTS_OF } = await import('./plan.js'), { SOLIDS } = await import('./solids.js'), up = y => rooms[y].up.join('+');
  ok('each year is shown in its own rooms, with what is laid over them', years.every(y => up(y) === [...(OVER[y] || []), 'flat-' + SET[y]].sort().join('+')) && years.every(y => rooms[y].fmv === null || rooms[y].fmv === y >= 2006), years.map(y => `${y}: ${up(y)}`).join(' · '));
  ok('dots and solids go with the rooms', years.every(y => ['dilac', 'fridge'].every(id => { const w = (DOTS_OF[SET[y]] || {})[id]; return JSON.stringify(rooms[y][id]) === JSON.stringify(w === null ? null : (w || DOTS[id]).slice(0, 3)); }) && rooms[y].solids === SOLIDS[SET[y]].length && rooms[y].solids > 4), JSON.stringify(Object.fromEntries(years.map(y => [y, [rooms[y].dilac, rooms[y].fridge, rooms[y].solids]]))));
  ok('a frame costs what it may in every set of rooms', dear.calls <= CALLS && dear.tris <= 1.1e6, `${dear.calls} calls, ${Math.round(dear.tris / 1000)}k triangles`);
  await page.evaluate(async () => { const W = window.__world; W.setYear(2013); W.setHour('toi'); await W.live().settled(); });
  const held = await page.evaluate(() => { const W = window.__world, key = t => window.dispatchEvent(new KeyboardEvent(t, { code: 'KeyW', key: 'w', bubbles: true })), out = []; for (const [x, z, h] of [[3, 2, 0], [8, 1.5, 180], [6, 4.5, 180], [1, 4, 180], [3, 6.8, 180], [10.8, 1.2, 90], [-0.6, 1.6, 270]]) { W.setPose(x, 1.52, z, h, 0); key('keydown'); for (let i = 0; i < 80; i++) W.step(0.05); key('keyup'); const p = W.pose(); out.push([+p[0].toFixed(2), +p[2].toFixed(2)]); } return out; });
  ok('the walls, the cage and the balustrade hold him', held.every(([x, z]) => x > -1.3 && x < 11.5 && z > 0.05 && z < 7.4) && held[1][1] < 2.95 && held[2][1] < 6.3, JSON.stringify(held));
  const asked = []; page.on('request', r => { if (/ha-noi\?/.test(r.url())) asked.push(r.url()); });
  await page.evaluate(() => { const W = window.__world; W.setPose(0.66, 1.52, 1.5, 2, -4); window.dispatchEvent(new KeyboardEvent('keydown', { code: 'KeyW', key: 'w', bubbles: true })); });
  for (let i = 0; i < 90 && !asked.length; i++) { await page.evaluate(() => { try { window.__world.step(0.04); } catch { /* the page is going */ } }).catch(() => {}); await page.waitForTimeout(25); }
  ok('walked at, the front door opens on the gallery outside, at the same year and hour', asked.length > 0 && /spot=cua-507/.test(asked[0]) && /at=20\d\d-06-09T21:00/.test(asked[0]), asked[0] || 'nothing asked for');
  ok('no errors on the page (rooms)', logs.length === 0, logs.slice(0, 3).join(' | ')); await ctx.close();
} catch (e) { ok('rooms run completed', false, String(e.message).split('\n')[0]); }

/* ── phone: fingers ── */
try {
  const { page, ctx, logs } = await open({ width: 360, height: 640 }, true);
  const cdp = await ctx.newCDPSession(page);
  const touch = (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y, id]) => ({ x, y, id, radiusX: 4, radiusY: 4, force: 1 })) });
  // the first touch on the picture closes the intro… tap the button instead, as most people will
  await page.tap('#go-walk');
  ok('phone: "Tự đi" closes the intro', await page.evaluate(() => document.getElementById('intro').classList.contains('off')));
  const p0 = await pose(page);
  // right thumb drags to look
  await touch('touchStart', [[280, 200, 1]]); for (let i = 1; i <= 6; i++) { await touch('touchMove', [[280 - i * 12, 200, 1]]); await wait(page, 30); } await touch('touchEnd', []); await wait(page, 400);
  const p1 = await pose(page);
  ok('phone: right thumb turns the head', p1[3] !== p0[3], `${p0[3]}° → ${p1[3]}°`);
  // left thumb pushes forward
  await touch('touchStart', [[70, 430, 2]]); await wait(page, 60); await touch('touchMove', [[70, 395, 2]]); await wait(page, 60);
  const stickShown = await page.evaluate(() => getComputedStyle(document.getElementById('stick')).display === 'block');
  await touch('touchMove', [[70, 380, 2]]); await wait(page, 2200); await touch('touchEnd', []); await wait(page, 300);
  const p2 = await pose(page);
  ok('phone: left thumb shows the stick and walks', stickShown && Math.hypot(p2[0] - p1[0], p2[2] - p1[2]) > 0.3, `stick ${stickShown}, moved ${Math.hypot(p2[0] - p1[0], p2[2] - p1[2]).toFixed(2)} m`);
  ok('phone: stick hides when the thumb lifts', await page.evaluate(() => getComputedStyle(document.getElementById('stick')).display === 'none'));
  // tap a hotspot
  await page.evaluate(() => window.__world.goto('phong-khach')); await wait(page, 600);
  const tv = await page.evaluate(() => { const h = window.__world.hot().find(h => h.id === 'tv'); return window.__world.project(...h.pos); });
  await page.touchscreen.tap(tv[0], tv[1]); await wait(page, 600);
  const c1 = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card-b').textContent.slice(0, 30) }));
  ok('phone: tapping the TV dot opens the card and switches it on', c1.on && c1.t === 'Tivi' && c1.b.startsWith('Đang bật'), JSON.stringify(c1) + ' at ' + tv.map(v => v.toFixed(0)));
  if (c1.on) await page.tap('#card .x');
  // tap on the floor: walk there
  await page.evaluate(() => window.__world.setPose(2.6, 1.52, 2.35, 20, -30)); await wait(page, 100);
  const p3 = await pose(page); await page.touchscreen.tap(250, 300); await wait(page, 2500); const p4 = await pose(page);
  ok('phone: a tap on the floor walks there', Math.hypot(p4[0] - p3[0], p4[2] - p3[2]) > 0.3, `moved ${Math.hypot(p4[0] - p3[0], p4[2] - p3[2]).toFixed(2)} m`);
  // the same in the corner where the left thumb rests: a quick touch there is a tap too
  await page.evaluate(() => window.__world.setPose(2.6, 1.52, 2.35, 20, -30)); await wait(page, 100);
  const p5 = await pose(page); await page.touchscreen.tap(90, 330); await wait(page, 2500); const p6 = await pose(page);
  ok('phone: a quick touch in the thumb corner is a tap too', Math.hypot(p6[0] - p5[0], p6[2] - p5[2]) > 0.3, `moved ${Math.hypot(p6[0] - p5[0], p6[2] - p5[2]).toFixed(2)} m`);
  // layout: nothing wider than the screen, the bar in two rows, buttons big enough
  const lay = await page.evaluate(() => { const r = id => document.getElementById(id).getBoundingClientRect(); const y = r('years'), a = r('b-rooms'), t = r('b-tour'); return { sw: document.documentElement.scrollWidth, iw: innerWidth, years: [y.left, y.top, y.width, y.height].map(Math.round), rooms: [a.left, a.top, a.width, a.height].map(Math.round), tour: [t.left, t.top, t.width, t.height].map(Math.round), top: [r('name').right < r('hours').left] }; });
  ok('phone: no sideways scroll, years above the two buttons, buttons ≥ 44 px', lay.sw <= lay.iw && lay.years[1] < lay.rooms[1] && lay.rooms[3] >= 44 && lay.tour[3] >= 44 && lay.top[0], JSON.stringify(lay));
  // the notes card scrolls inside itself
  await page.evaluate(() => { document.getElementById('intro').classList.remove('off'); document.getElementById('go-notes').click(); }); await wait(page, 200);
  const notes = await page.evaluate(() => { const c = document.getElementById('card'); const r = c.getBoundingClientRect(); return { on: c.classList.contains('on'), top: Math.round(r.top), bottom: Math.round(r.bottom), scrolls: c.scrollHeight > c.clientHeight, sh: c.scrollHeight, ch: c.clientHeight }; });
  ok('phone: the notes card fits on the screen and scrolls', notes.on && notes.top >= 60 && notes.bottom <= 640, JSON.stringify(notes));
  ok('no errors on the page (phone)', logs.length === 0, logs.join(' | '));
  await ctx.close();
} catch (e) { ok('phone run completed', false, String(e.message).split('\n')[0]); }
/* ── round 5 (worker atlas): the button "Đi đâu" — its years, the way out into its region, the list of places (engine/ui.js) ── */
{
  const { goSheet } = await import('../../tools/gosheet.mjs');
  const { page, logs } = await open({ width: 390, height: 844 }, true);
  const g = await goSheet(page);
  ok('Đi đâu: the button opens a sheet with its years, Ra vùng and Nơi chốn; a year picked there is the page\'s year; it closes', !!g && g.button && g.on && g.fits && g.years.length >= 1 && JSON.stringify(g.links.map(l => l.text)) === JSON.stringify(['Ra vùng', 'Nơi chốn']) && (!g.picked || g.picked[0] === g.picked[1]) && g.shut,
    g ? `years ${g.years.join(', ')}; ${g.links.map(l => l.text + (l.href ? ' → ' + l.href : ' (' + l.note + ')')).join(' · ')}` : 'no button');
  ok('Đi đâu: no errors', logs.length === 0, logs.slice(0, 3).join(' | '));
  await page.context().close();
}


/* ── round 6 (worker moment): the atlas's helpers on a made-up atlas (tools/atlas-test.mjs) — a place's page reads the
   same helpers (engine/ui.js: "Ra vùng" carries a full moment, momentFor) ── */
{
  const { runAtlasTest } = await import('../../tools/atlas-test.mjs'), T = await runAtlasTest();
  ok(`atlas helpers on a made-up atlas: ${T.total} cases`, T.failed.length === 0 && T.total >= 20, T.failed.length ? 'NOT: ' + T.failed.map(f => f.name).join(' · ') : `${T.pass}/${T.total}`);
}

const failed = results.filter(r => r[0] === 'FAIL').length;
console.log(failed ? `${PLACE}: ${failed} FAILED` : `${PLACE}: all ${results.length} passed`);
await browser.close();
if (failed) process.exit(1);
