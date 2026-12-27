/* What holds for every inside of a place he ate at (README: "insides of the places he ate at"). A place's own checks.mjs calls `eatery` with what only it knows:
     words     every text the shop itself has written on it and that is drawn, in the order of the letters; nothing else may be put on a canvas
     dots      { id: title } the bright dots and what their cards are called
     gone      { id: [hours] } the dots that are put away at some hours, for what is not on the table then (a place of several evenings: what the other evenings had)
     same      sizes the pictures gave, held to what such a thing measures: [what, value, expected, by how much it may differ]
     moments   [[a moment as Sonic Hub writes it (Vietnam's clock), the hour it opens on, the phase if it has phases]]
     seats     how many spots he sits or stands at (1; a second one far from the first has its own standpoints, `seat: 1`)
     walk      null for a seat; else { from: [x, z], to: { name: [x, z] }, never: { name: [x, z] }, stops: [[pose, axis, limit]], sits: [the views where he sits on something, and gets up from it when he walks] }
     shows     { hour: name of the group of things that hour shows } where the table changes with the hour
     black     { standpoint: share } where his own picture has more than the usual 12 % as black
     stand     { id of a dot: [x, y, z] } where he stands to touch it, in a shop he walks in
   Run from the module's folder after a build: node places/<id>/checks.mjs */
import fs from 'fs';
import { build as esbuild } from 'esbuild';
import { launch, open as openPage } from './lib.mjs';
import { goSheet } from './gosheet.mjs';
import * as E from '../engine/eatery.js';

const D2 = Math.PI / 180, r2 = v => Math.round(v * 100) / 100, near = (a, b, e = 0.011) => Math.abs(a - b) <= e;
/** which way to look from `from` to see `to`: [heading, pitch] (heading 0 looks to −z, clockwise) */
const toward = (from, to) => { const dx = to[0] - from[0], dy = to[1] - from[1], dz = to[2] - from[2]; return [(Math.atan2(dx, -dz) / D2 + 360) % 360, Math.atan2(dy, Math.hypot(dx, dz)) / D2]; };
const VN = /[à-ýăđơưạ-ỹ]/;

export async function eatery(PLACE, spec) {
  const results = [], ok = (name, cond, extra = '') => { results.push([cond ? 'PASS' : 'FAIL', name, extra]); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
  const { words = [], dots, same = [], moments = [], seats = 1, walk = null, shows = null } = spec, dir = `../places/${PLACE}`;
  const atlas = JSON.parse(fs.readFileSync('atlas/atlas.json', 'utf8')), owner = atlas.places.find(p => (p.inside || []).some(i => i.scene === PLACE));

  /* ── in Node: reading the module makes nothing; the pictures, the moment, the sizes ── */
  let P, place, SP;
  try { const before = typeof document; P = await import(`${dir}/plan.js`); place = (await import(`${dir}/place.js`)).default; SP = (await import(`${dir}/standpoints.js`)).STANDPOINTS; ok('the module is read without making anything (no canvas, no document in Node)', before === 'undefined' && typeof document === 'undefined' && !!place.build); } catch (e) { ok('the module is read without making anything (no canvas, no document in Node)', false, String(e.message).split('\n')[0]); process.exit(1); }
  const viewsOf = ph => Object.entries(place.views).filter(([, v]) => !v.phase || !ph || v.phase === ph);      // (a view can be one phase's alone)
  const M = place.meta, PH = M.phases || null, states = PH ? PH.map(p => ({ phase: p.id, hour: (p.hours || [M.hours[0].id])[0], name: p.label })) : M.hours.map(h => ({ phase: null, hour: h.id, name: h.label })), S = place.views.cua.pose.slice(0, 3), mine = s => (s.seat ?? 0) === 0, B = place.bounds;
  {
    const bad = [], ids = new Set(), hour = Object.fromEntries(M.hours.map(h => [h.id, h]));
    for (const s of SP) {
      if (ids.has(s.id)) bad.push(`${s.id} twice`); ids.add(s.id); if (!/^IMG_\d{4}(-\d\d)?$/.test(s.id) || !/^\d{4}(-\d\d){2}T\d\d(:\d\d){2}$/.test(s.taken)) bad.push(`${s.id}: which picture, and when?`); if (!['solve', 'points'].includes(s.from)) bad.push(`${s.id}: how was its place found?`);
      const h = hour[s.hour], [d, t] = s.taken.split('T'), [y, m, q] = d.split('-').map(Number), min = v => +v.slice(0, 2) * 60 + +v.slice(3, 5); if (!h) bad.push(`${s.id}: no hour ${s.hour}`); else { if (Math.abs(min(t) - min(h.clock)) > 11) bad.push(`${s.id}: taken at ${t}, its hour says ${h.clock}`); if (!h.name.includes(`${q}/${m}/${y}`)) bad.push(`${s.id}: taken on ${d}, its hour says ${h.name}`); }
      if (PH && !PH.some(p => p.id === s.phase && p.from <= d && d <= p.to)) bad.push(`${s.id}: not of its phase ${s.phase}`); if (M.tz !== -14) bad.push(`tz ${M.tz}: the region's is -14, all the year`); if (s.year !== y || y < M.years.from || y > M.years.to) bad.push(`${s.id}: its year`);
      if (mine(s) && !(s.pose[0] >= B.x0 - 1e-6 && s.pose[0] <= B.x1 + 1e-6 && s.pose[2] >= B.z0 - 1e-6 && s.pose[2] <= B.z1 + 1e-6)) bad.push(`${s.id}: taken from outside where he may be`);
    }
    ok(`every standpoint names its picture and its moment to the second, and the hour, the day, the year and the clock of the page are that picture's`, bad.length === 0, bad.join(' | ') || `${SP.length} standpoints, ${M.hours.length} hour${M.hours.length > 1 ? 's' : ''}, tz ${M.tz}`);
    const off = same.filter(([, v, w, e]) => !near(v, w, e)); ok('the sizes found in the pictures are those such things have', off.length === 0 && same.length > 0, (off.length ? off : same).map(([n, v, w]) => `${n} ${r2(v * 100)} cm (${r2(w * 100)})`).join(' · '));
    const { card, notes } = place, texts = [M.title, M.sub, M.kind, M.intro, M.blurb, M.aria, ...M.hours.flatMap(h => [h.name, h.say])], cards = Object.keys(dots).map(id => [id, card(id, { year: M.years.start, ...states[0] })]), wrong = cards.filter(([id, c]) => !c || c.title !== dots[id] || !VN.test(JSON.stringify(c.body))).map(([id, c]) => `${id}: ${c ? c.title : 'no card'}`);
    ok('what he reads is Vietnamese, and each dot has a card with its title', [M.sub, M.kind, M.intro, M.blurb, M.aria].every(t => VN.test(t)) && texts.every(t => t && !/undefined|TODO|guess|solve/i.test(t)) && VN.test(notes.title) && notes.body.length > 2 && /California$/.test(M.where) && wrong.length === 0, wrong.join(' | ') || `${cards.length} cards`);
    ok(walk ? 'he walks here: no `still`' : 'a seat: `still`, and every view stands at one of its spots', walk ? !M.still : M.still === true && Object.values(place.views).every(v => SP.some(s => Math.hypot(v.pose[0] - s.pose[0], v.pose[2] - s.pose[2]) < 0.35)), Object.keys(place.views).join(', '));
    ok('the atlas has it as the inside of a place, on the days of its pictures', !owner || (() => { const i = owner.inside.find(q => q.scene === PLACE), days = SP.map(s => s.taken.slice(0, 10)).sort(); return i.from === days[0] && i.to === days[days.length - 1] && VN.test(i.name) && VN.test(i.guess || ''); })(), owner ? `${owner.id}: ${JSON.stringify(owner.inside.find(q => q.scene === PLACE)).slice(0, 160)}` : 'not in the atlas yet');
  }

  const browser = await launch(), open = (vp, more = {}) => openPage(browser, { ...vp, place: PLACE, ...more }), step = (page, ms) => page.evaluate(n => { for (let i = 0; i < n; i++) window.__world.step(0.05); }, Math.max(1, Math.round(ms / 50))), into = (page, s) => page.evaluate(async s => { const W = window.__world; if (s.phase) await W.setPhase(s.phase); W.setHour(s.hour); W.step(0.05); }, s);
  try {
    const { page, ctx, logs } = await open({ width: 960, height: 600 }), pose = () => page.evaluate(() => window.__world.pose()), at = (p, Q) => near(p[0], Q[0]) && near(p[1], Q[1]) && near(p[2], Q[2]);
    const say = await page.evaluate(() => ({ hint: document.querySelector('#intro .dim').textContent, walk: document.getElementById('go-walk').textContent, aria: document.getElementById('scene').getAttribute('aria-label') }));
    if (!walk) ok('the page says nothing of walking: he can only look and touch', !/đi tới|đẩy để đi|Tự đi/.test(say.hint + say.walk + say.aria) && /Kéo để nhìn quanh/.test(say.hint), JSON.stringify(say));
    await page.evaluate(() => window.__world.hideIntro());
    ok('he comes in where he was', at(await pose(), S), JSON.stringify(await pose()));

    /* ── a seat: nothing takes him off it; he can look all round ── */
    const tryToWalk = async Q => { const kept = []; await page.focus('#scene');
      for (const k of ['KeyW', 'KeyS', 'KeyA', 'KeyD', 'ArrowUp', 'ArrowDown']) { await page.keyboard.down('ShiftLeft'); await page.keyboard.down(k); await step(page, 1200); await page.keyboard.up(k); await page.keyboard.up('ShiftLeft'); if (!at(await pose(), Q)) kept.push(k); }
      await page.mouse.move(480, 300); await page.mouse.wheel(0, -900); await step(page, 300); if (!at(await pose(), Q)) kept.push('the wheel'); await page.mouse.click(860, 580); await step(page, 2000); if (!at(await pose(), Q)) kept.push('a tap below'); await page.evaluate(() => document.querySelector('#card.on .x')?.click()); return kept; };
    if (!walk) {
      const kept = await tryToWalk(S), h0 = (await pose())[3]; await page.keyboard.down('ArrowRight'); await step(page, 1000); await page.keyboard.up('ArrowRight'); const h1 = (await pose())[3]; await page.mouse.move(700, 300); await page.mouse.down(); await page.mouse.move(400, 260, { steps: 6 }); await page.mouse.up(); const h2 = (await pose())[3];
      ok('nothing takes him off his seat (W A S D, the arrows, Shift, the wheel, a tap); the arrows and a drag turn his head', kept.length === 0 && Math.abs(((h1 - h0 + 540) % 360) - 180) > 60 && h2 !== h1 && at(await pose(), S), kept.join(', ') || `${h0}° → ${h1}° → ${h2}°`);
      const t = await open({ width: 390, height: 844, mobile: true }); await t.page.evaluate(() => window.__world.hideIntro());
      const r = await t.page.evaluate(() => { const c = document.getElementById('scene'), W = window.__world, ev = (n, x, y) => c.dispatchEvent(new PointerEvent(n, { pointerId: 5, pointerType: 'touch', clientX: x, clientY: y, bubbles: true, cancelable: true, button: 0 })), a = W.pose(); ev('pointerdown', 80, 700); ev('pointermove', 80, 640); ev('pointermove', 130, 640); const ring = getComputedStyle(document.getElementById('stick')).display; for (let i = 0; i < 40; i++) W.step(0.05); ev('pointerup', 130, 640); return { a, b: W.pose(), ring }; });
      ok('on a telephone the left thumb looks round like the right one: no ring to push', r.ring === 'none' && at(r.b, S) && r.b[3] !== r.a[3], JSON.stringify(r)); await t.ctx.close();
    }
    /* ── a shop he walks in: where he can go, by the engine's own rules ── */
    if (walk) {
      const sol = await page.evaluate(() => window.__world.solids().map(s => ({ ...s }))), Rw = 0.19, G = 0.05, blocked = (x, z) => sol.some(b => b.y0 < 1.45 && b.y1 > 0.3 && (x - Math.min(b.x1, Math.max(b.x0, x))) ** 2 + (z - Math.min(b.z1, Math.max(b.z0, z))) ** 2 < Rw * Rw);
      const seen = new Set(), q = [walk.from.map(v => Math.round(v / G))]; seen.add(q[0].join()); while (q.length) { const [i, j] = q.pop(); for (const [a, c] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = [i + a, j + c], x = k[0] * G, z = k[1] * G; if (x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || seen.has(k.join()) || blocked(x, z)) continue; seen.add(k.join()); q.push(k); } }
      const reach = ([x, z]) => { for (let a = -1; a <= 1; a++) for (let c = -1; c <= 1; c++) if (seen.has([Math.round(x / G) + a, Math.round(z / G) + c].join())) return true; return false; }, miss = [...Object.entries(walk.to).filter(([, p]) => !reach(p)).map(([n]) => 'cannot reach ' + n), ...Object.entries(walk.never).filter(([, p]) => reach(p)).map(([n]) => 'can stand ' + n), ...Object.entries(place.views).filter(([n, v]) => !(walk.sits || []).includes(n) && !reach([v.pose[0], v.pose[2]])).map(([n]) => 'cannot reach the view ' + n)];
      for (const n of walk.sits || []) { await page.evaluate(n => window.__world.goto(n), n); await step(page, 200); const a = await pose(); await page.focus('#scene'); await page.keyboard.down('KeyW'); await step(page, 900); await page.keyboard.up('KeyW'); await step(page, 600); const b = await pose(); if (!near(a[0], place.views[n].pose[0]) || !near(a[2], place.views[n].pose[2])) miss.push(`${n}: he is not put there`); if (!reach([b[0], b[2]]) || Math.hypot(b[0] - a[0], b[2] - a[2]) < 0.4 || b[1] < 1.45) miss.push(`${n}: he does not get up from it (${b.slice(0, 3)})`); }
      ok('he can walk from where he comes in to every view and to what there is to see, and not through what stands there', miss.length === 0 && !blocked(...walk.from), miss.join(', ') || `${seen.size} cells of 5 cm; ${Object.keys(walk.to).join(', ')}; never ${Object.keys(walk.never).join(', ')}`);
      const ends = []; await page.focus('#scene'); for (const [p, axis, lim, sign] of walk.stops) { await page.evaluate(p => window.__world.setPose(...p), p); await step(page, 100); await page.keyboard.down('KeyW'); await step(page, 5000); await page.keyboard.up('KeyW'); await step(page, 100); const e = await pose(), v = e[axis], from = p[axis]; ends.push([r2(v), lim, sign > 0 ? v <= lim + 0.02 && v > from + 0.3 : v >= lim - 0.02 && v < from - 0.3]); }
      ok('walking on, he is stopped by what stands before him', ends.every(e => e[2]), ends.map(e => `${e[0]} (${e[1]})`).join(' · ')); await page.evaluate(p => window.__world.setPose(...p), place.views.cua.pose);
    }

    /* ── the dots ── */
    const tapped = []; let hot = [];
    for (const h of states) { await into(page, h); hot = await page.evaluate(() => window.__world.hot()); const have = Object.keys(dots).filter(id => !((spec.gone || {})[id] || []).includes(h.hour)); if (hot.map(d => d.id).sort().join() !== [...have].sort().join()) tapped.push(`${h.name}: the dots are ${hot.map(d => d.id).join(', ')}`); for (const id of have) {
      const d = hot.find(q => q.id === id); if (!d) continue; const from = walk ? (spec.stand || {})[id] || S : (() => { const s = viewsOf(h.phase).map(([, v]) => v.pose).reduce((a, b) => (Math.hypot(b[0] - d.pos[0], b[2] - d.pos[2]) < Math.hypot(a[0] - d.pos[0], a[2] - d.pos[2]) - 3 ? b : a)); return s.slice(0, 3); })(), [hd, pt] = toward(from, d.pos);
      await page.evaluate(([S, h, p]) => { window.__world.setPose(...S, h, p); window.__world.step(0.05); window.__world.renderOnce(); }, [from, hd, Math.max(-80, Math.min(80, pt))]); const xy = await page.evaluate(p => window.__world.project(...p), d.pos); await page.mouse.click(xy[0], xy[1]); await step(page, 100);
      const c = await page.evaluate(() => ({ on: document.getElementById('card').classList.contains('on'), t: document.getElementById('card-t').textContent, b: document.getElementById('card').textContent })), want = place.card(id, { year: M.years.start, ...h }); if (!c.on || c.t !== want.title) tapped.push(`${h.name} ${id}: ${c.on ? c.t : 'no card'} at ${xy.map(Math.round)}`); else if (!VN.test(c.b)) tapped.push(`${id}: not Vietnamese`); if (c.on) await page.evaluate(() => document.querySelector('#card .x').click());
    } }
    ok(`a tap on each of the ${Object.keys(dots).length} dots opens its card${states.length > 1 ? `, in each of its ${states.length} states` : ''}`, tapped.length === 0, tapped.join(' | ') || Object.keys(dots).join(', '));

    /* ── the views of one evening alone ── */
    if (PH && Object.values(place.views).some(v => v.phase)) {
      const lists = []; for (const st of states) { await into(page, st); lists.push(await page.evaluate(() => [...document.querySelectorAll('#room-list li')].filter(li => !li.hidden).map(li => li.textContent).join(', '))); }
      ok('the list of views has, for each of its days, only what can be looked at then', states.every((st, i) => lists[i] === viewsOf(st.phase).map(([, v]) => v.name).join(', ')), states.map((st, i) => `${st.name}: ${lists[i]}`).join(' · '));
    }
    /* ── the table by its hour ── */
    if (shows) {
      const on = await page.evaluate(hs => hs.map(h => { const W = window.__world; W.setHour(h); W.step(0.05); const L = W.live().shop, g = L.courses || L.days; return Object.entries(g).filter(([, o]) => o.visible).map(([k]) => k).join(); }), M.hours.map(h => h.id));
      ok('each hour shows its own things on the table and no other\'s', M.hours.every((h, i) => on[i] === shows[h.id]), M.hours.map((h, i) => `${h.label}: ${on[i]}`).join(' · '));
    }
    /* ── the second spot ── */
    if (seats > 1) {
      const far = Object.entries(place.views).find(([, v]) => Math.hypot(v.pose[0] - S[0], v.pose[2] - S[2]) > 3), look = () => page.evaluate(() => { const o = {}; window.__world.scene().traverse(x => { if (x.name === 'the dark') (o.dark ??= []).push(x.visible); }); return o.dark; });
      await page.evaluate(() => window.__world.goto('cua')); await step(page, 200); const a = await look(), b = await page.evaluate(n => { window.__world.goto(n); return n; }, far[0]); await step(page, 200); const p = await pose(), c = await look(), kept = await tryToWalk(far[1].pose); await page.evaluate(() => window.__world.goto('cua')); await step(page, 200);
      ok(`"${far[1].name}" takes him to the other spot, where he does not walk either, each spot in its own dark, and back`, at(p, far[1].pose) && kept.length === 0 && a.join() === 'true,false' && c.join() === 'false,true' && at(await pose(), S), `${b} ${JSON.stringify(p.slice(0, 3))} ${kept.join(', ')} ${a} → ${c}`);
    }

    /* ── NOT SEEN is dark ── */
    if (!walk) {
      const out = []; let nDark = 0, nLit = 0;
      for (const st of PH ? states : states.slice(0, 1)) for (let k = 0; k < seats; k++) {
        await into(page, st); const list = SP.filter(s => (s.seat ?? 0) === k && (!PH || s.phase === st.phase)), eye = (k ? Object.values(place.views).find(v => Math.hypot(v.pose[0] - S[0], v.pose[2] - S[2]) > 3).pose : place.views.cua.pose).slice(0, 3), dirs = [];
        for (let p = -84; p <= 84; p += 14) for (let h = 0; h < 360; h += Math.max(15, Math.round(15 / Math.max(0.15, Math.cos(p * D2))))) { const c = Math.cos(p * D2), q = E.beyond(Math.sin(h * D2) * c, Math.sin(p * D2), -Math.cos(h * D2) * c, list); dirs.push([h, p, q]); }
        const v = await page.evaluate(([Q, dirs]) => { const W = window.__world, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 96; c.height = 60; const g = c.getContext('2d'), sp = []; W.setFov(40); W.setPose(...Q, 0, 0); W.step(0.05); W.scene().traverse(o => { if (o.isSprite) sp.push(o); }); const was = sp.map(s => s.material.opacity), r = []; for (const [h, p] of dirs) { W.setPose(...Q, h, p); W.step(0.01); for (const s of sp) s.material.opacity = 0; W.renderOnce(); g.drawImage(src, 0, 0, 96, 60); const d = g.getImageData(43, 26, 10, 8).data; let m = 0, t = 0; for (let i = 0; i < d.length; i += 4) { const l = (d[i] + d[i + 1] + d[i + 2]) / 3; m += l; t = Math.max(t, l); } r.push([m / (d.length / 4), t]); } sp.forEach((s, i) => { s.material.opacity = was[i]; }); W.setFov(75); return r; }, [eye, dirs]);
        const D = dirs.map((d, i) => [...d, ...v[i]]), dark = D.filter(d => d[2] > 1.55), lit = D.filter(d => d[2] < 0.8), bright = dark.filter(d => d[4] > 6), L = lit.map(d => d[3]).sort((a, b) => a - b); nDark += dark.length; nLit += lit.length;
        if (bright.length) out.push(`spot ${k}: light where no picture looked at ${bright.slice(0, 5).map(d => `${d[0]}°/${d[1]}° (${Math.round(d[4])})`).join(' ')}`); if (!(L[L.length >> 1] > 25)) out.push(`spot ${k}: no light where his pictures looked (${Math.round(L[L.length >> 1])})`);
      }
      ok('NOT SEEN is dark: all round him, above and below, there is light only where one of his pictures looked', out.length === 0 && nDark > 40 && nLit > 3, out.join(' | ') || `${nDark} directions dark, ${nLit} within his pictures`);
    }

    /* ── what a frame costs ── */
    let worst = { calls: 0, tris: 0 }; for (const h of states) { await into(page, h); for (const [v] of viewsOf(h.phase)) { const i = await page.evaluate(n => { const W = window.__world; W.goto(n); for (let k = 0; k < 5; k++) W.step(0.05); W.renderOnce(); return W.info(); }, v); if (i.calls > worst.calls) worst = { ...worst, calls: i.calls, at: v }; worst.tris = Math.max(worst.tris, i.tris); } }
    ok('a frame from every view stays under a place\'s ceiling (300 calls, 0.9 M triangles)', worst.calls <= 300 && worst.tris <= 900000, `at most ${worst.calls} calls (${worst.at}), ${worst.tris} triangles`);

    /* ── the frames of his pictures, in both looks ── */
    const flat = [];
    for (const lk of ['', 'hoat-hinh']) for (const s of SP) {
      const q = await page.evaluate(async ([s, lk]) => { const W = window.__world; W.setLook(lk); if (s.phase) await W.setPhase(s.phase); W.setYear(s.year); W.setHour(s.hour); const k = s.wide ?? 4 / 3, long = 21.635 * k / Math.hypot(k, 1) / s.mm, short = 21.635 / Math.hypot(k, 1) / s.mm, tv = s.up ? long : short, th = s.up ? short : long;   /* (a picture is `IMG_1234`; a frame of a clip `IMG_1234-05`, its long side `wide` times the short one) */ W.setFov(2 * Math.atan(tv) * 180 / Math.PI); W.setPose(...s.pose.slice(0, 5)); for (let i = 0; i < 3; i++) W.step(0.05); W.renderOnce(); const src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 160; c.height = 100; const g = c.getContext('2d'); g.drawImage(src, 0, 0, 160, 100); const w = Math.round(100 * th / tv * 0.86), d = g.getImageData(Math.round(80 - w / 2), 7, w, 86).data, n = d.length / 4, v = []; let m = 0, b = 0, wh = 0; for (let i = 0; i < d.length; i += 4) { const l = (d[i] + d[i + 1] + d[i + 2]) / 3; m += l / n; if (l < 12) b++; if (l > 246) wh++; v.push(l); } W.setFov(75); return { m: Math.round(m), black: b / n, white: wh / n, sd: Math.round(Math.sqrt(v.reduce((a, l) => a + (l - m) ** 2, 0) / n)) }; }, [s, lk]), most = (spec.black || {})[s.id] ?? 0.12;
      if (q.m < 30 || q.m > 225 || q.black > most || q.white > 0.12 || q.sd < 10) flat.push(`${s.id}${lk ? ' (' + lk + ')' : ''}: mean ${q.m}, black ${r2(q.black * 100)} %, white ${r2(q.white * 100)} %, spread ${q.sd}`);
    }
    ok(`from each of the ${SP.length} standpoints, in both looks, the picture's own frame is neither black nor burnt`, flat.length === 0, flat.join(' | '));
    const back = await page.evaluate(() => { const W = window.__world, src = document.getElementById('scene'), c = document.createElement('canvas'); c.width = 240; c.height = 150; const g = c.getContext('2d'), grab = () => { W.renderOnce(); W.renderOnce(); g.drawImage(src, 0, 0, 240, 150); return g.getImageData(0, 0, 240, 150).data.slice(); }, off = (a, b) => { let m = 0; for (let i = 0; i < a.length; i += 4) m += Math.abs(a[i] - b[i]) + Math.abs(a[i + 1] - b[i + 1]) + Math.abs(a[i + 2] - b[i + 2]); return m / (a.length / 4) / 3; };
      W.setLook(''); W.goto('cua'); W.setFov(75); for (let i = 0; i < 5; i++) W.step(0.05); if (W.hold) W.hold(true); const a = grab(); W.setLook('hoat-hinh'); const l = grab(); W.setLook(''); const b = grab(); if (W.hold) W.hold(false); return { back: off(a, b), look: off(a, l) }; });
    ok('from the drawn look back to plain: the very same picture', back.back < 0.5 && back.look > 2, `off by ${back.back.toFixed(3)} of 255; the look itself differs by ${back.look.toFixed(1)}`);
    ok('no errors on the page', logs.length === 0, logs.slice(0, 4).join(' | '));
    await ctx.close();
  } catch (e) { ok('the browser run completed', false, String(e.message).split('\n')[0]); }

  /* ── the only words drawn are the shop's own ── */
  {
    const files = fs.readdirSync(`places/${PLACE}`).filter(f => f.endsWith('.js') && !['meta.js', 'cards.js', 'standpoints.js', 'place.js'].includes(f)), src = files.map(f => fs.readFileSync(`places/${PLACE}/${f}`, 'utf8')).join('\n'), kit = fs.readFileSync('engine/eatery.js', 'utf8') + fs.readFileSync('engine/dishes.js', 'utf8');
    const drawn = [...src.matchAll(/(?:E\.)?words\(\s*'((?:[^'\\]|\\.)*)'/g)].map(m => m[1]).concat([...src.matchAll(/fillText\(\s*'((?:[^'\\]|\\.)*)'/g)].map(m => m[1])), loose = [...src.matchAll(/(?:fillText|strokeText)\(\s*(?!')([^,]+),/g)].map(m => m[1]), names = [...new Set(drawn)].sort();
    ok('the only words drawn are the shop\'s own, in plain letters; none of a kit\'s', JSON.stringify(names) === JSON.stringify([...words].sort()) && loose.length === 0 && [...kit.matchAll(/fillText\(([^,]+),/g)].every(m => m[1] === 'text') && !/https?:\/\//.test(src + kit), `${names.join(' · ') || 'no words'} ${loose.join(' ')}`);
  }

  /* ── built, disposed as the world disposes a place, and built again ── */
  try {
    const THREE_URL = 'https://cdnjs.cloudflare.com/ajax/libs/three.js/0.170.0/three.module.min.js', harness = `
import * as THREE from 'three';
import place from './places/${PLACE}/place.js';
import { setupLight } from './engine/light.js';
const atImport = window.__canvases, canvas = document.getElementById('c'), Wd = 320, Ht = 200, renderer = new THREE.WebGLRenderer({ canvas, antialias: false, preserveDrawingBuffer: true });
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false; renderer.setSize(Wd, Ht, false);
const cam = new THREE.PerspectiveCamera(70, Wd / Ht, 0.05, 700), SLOTS = ['map', 'emissiveMap', 'alphaMap', 'bumpMap', 'normalMap', 'roughnessMap', 'metalnessMap', 'aoMap', 'lightMap', 'envMap'], matsOf = x => (x.material ? [].concat(x.material) : []);
function enter(hour, phase) {
  const scene = new THREE.Scene(), shared = { solids: [] }, lamps = [], cache = new Map();
  const ctx = { hot: [], spots: {}, clocks: [], hour, lampMat(c, k = 2, base = 0.9, day = 0) { const key = c + '|' + k + '|' + base + '|' + day; let m = cache.get(key); if (!m) { m = new THREE.MeshStandardMaterial({ color: new THREE.Color(c).multiplyScalar(base), emissive: c, emissiveIntensity: day, roughness: 0.6 }); m.userData.noCast = true; m.userData.lamp = { k, day }; cache.set(key, m); lamps.push(m); } return m; } };
  const live = place.build({ scene, shared, ctx, renderer, phase }) || {}, light = setupLight(renderer, scene, (place.lightOf && phase && place.lightOf(phase)) || place.light); if (live.setYear) live.setYear(place.meta.years.start);
  light.setHour(hour); const lit = light.lit(hour); for (const m of lamps) m.emissiveIntensity = lit ? m.userData.lamp.k : m.userData.lamp.day; if (live.setHour) live.setHour(hour); renderer.shadowMap.needsUpdate = true; return { scene, shared, ctx, live, light, lamps };
}
function shoot(h, [x, y, z, hd, p]) { cam.position.set(x, y, z); cam.rotation.set(p * Math.PI / 180, -hd * Math.PI / 180, 0, 'YXZ'); cam.updateMatrixWorld(); if (h.live.animate) h.live.animate(0, 0, cam); h.light.follow(cam.position); renderer.shadowMap.needsUpdate = true; renderer.render(h.scene, cam); const gl = renderer.getContext(), px = new Uint8Array(Wd * Ht * 4); gl.readPixels(0, 0, Wd, Ht, gl.RGBA, gl.UNSIGNED_BYTE, px); return px; }
function quit(h) {
  h.light.dispose && h.light.dispose(); const gone = new Set();
  h.scene.traverse(x => { if (x.geometry && !gone.has(x.geometry)) { gone.add(x.geometry); x.geometry.dispose(); } for (const m of matsOf(x)) { if (gone.has(m)) continue; gone.add(m); for (const k of SLOTS) { const t = m[k]; if (t && t.isTexture && !gone.has(t)) { gone.add(t); t.dispose(); } } m.dispose(); } if (x.isLight && x.dispose) x.dispose(); });
  for (const m of h.lamps) if (!gone.has(m)) m.dispose(); if (h.scene.environment && h.scene.environment.dispose) h.scene.environment.dispose(); if (h.live.dispose) h.live.dispose();
}
window.__run = (hour, phase, views) => {
  const a = enter(hour, phase), pa = views.map(v => shoot(a, v)), na = [a.shared.solids.length, a.ctx.hot.length]; quit(a); renderer.renderLists.dispose(); const after = { ...renderer.info.memory };
  const b = enter(hour, phase), pb = views.map(v => shoot(b, v)), nb = [b.shared.solids.length, b.ctx.hot.length];
  const diffs = pa.map((A, i) => { const B = pb[i]; let s = 0, n = 0, lum = 0; for (let j = 0; j < A.length; j += 4) { const d = Math.abs(A[j] - B[j]) + Math.abs(A[j + 1] - B[j + 1]) + Math.abs(A[j + 2] - B[j + 2]); s += d; if (d > 24) n++; lum += A[j] + A[j + 1] + A[j + 2]; } return { mean: s / (A.length / 4) / 3, far: n / (A.length / 4), lum: lum / (A.length / 4) / 3 }; });
  quit(b); renderer.renderLists.dispose(); return { atImport, na, nb, after, again: { ...renderer.info.memory }, diffs };
};
window.__world = { ready: true, pause() {} };
`;
    const r = await esbuild({ stdin: { contents: harness, resolveDir: process.cwd(), loader: 'js' }, bundle: true, format: 'esm', external: ['three'], write: false, target: 'es2020', legalComments: 'none' }), js = r.outputFiles[0].text.replace(/from\s*["']three["']/g, 'from"' + THREE_URL + '"').replace(/<\/script/g, '<\\/script'), name = `${PLACE}-rebuild`;
    fs.writeFileSync(`dist/places/${name}.html`, `<!doctype html><meta charset="utf-8"><canvas id="c" width="320" height="200"></canvas>
<script>window.__canvases = 0; { const make = document.createElement.bind(document); document.createElement = (t, o) => { if (String(t).toLowerCase() === 'canvas') window.__canvases++; return make(t, o); }; }</script>
<script type="module">${js}</script>`);
    const { page, ctx, logs } = await openPage(browser, { width: 400, height: 260, place: name }), of = ph => viewsOf(ph).map(([, v]) => v.pose);
    for (const st of [states[0], ...(states.length > 1 ? [states[states.length - 1]] : [])]) {
      const o = await page.evaluate(([h, p, v]) => window.__run(h, p, v), [st.hour, st.phase, of(st.phase)]), worst = o.diffs.reduce((m, d) => Math.max(m, d.mean), 0), far = o.diffs.reduce((m, d) => Math.max(m, d.far), 0), dark = o.diffs.filter(d => d.lum < 8).length;
      if (st === states[0]) ok('nothing is drawn on a canvas when the page reads the module (only when it builds)', o.atImport === 0, `${o.atImport} canvases before build`);
      ok(`${st.name}: built, disposed as the world disposes it, built again — the same picture from all ${of(st.phase).length} views, and no more left on the card the second time`, worst < 0.5 && far < 0.002 && dark === 0 && o.na.join() === o.nb.join() && o.again.geometries <= o.after.geometries && o.again.textures <= o.after.textures, `mean difference ${worst.toFixed(3)} of 255, ${(far * 100).toFixed(2)} % of pixels off, ${dark} black pictures; solids/dots ${o.na} → ${o.nb}; left on the card: ${o.after.geometries} geometries, ${o.after.textures} textures, then ${o.again.geometries}, ${o.again.textures}`);
    }
    ok('no errors on the rebuild page', logs.length === 0, logs.join(' | ')); await ctx.close();
  } catch (e) { ok('rebuild run completed', false, String(e.message).split('\n')[0]); }

  /* ── the moment in the address, and the way on ── */
  if (moments.length) { const got = []; for (const [m, want, ph] of moments) { const { page, ctx } = await open({ width: 480, height: 320, query: '?at=' + m }); got.push([m, await page.evaluate(() => [window.__world.state().hour, window.__world.phase()].filter(Boolean).join(' of ')), [want, ph].filter(Boolean).join(' of ')]); await ctx.close(); } ok('come at a moment, the page opens on the hour nearest before it (Vietnam\'s clock in the address, the shop\'s on the wall)', got.every(g => g[1] === g[2]), got.map(g => `${g[0]} → ${g[1]}`).join(' · ')); }
  {
    const { page, logs } = await open({ width: 390, height: 844, mobile: true }), g = await goSheet(page);
    ok('Đi đâu: the button opens a sheet with its years and Nơi chốn (and Ra vùng once the atlas has it); it closes', !!g && g.button && g.on && g.fits && g.years.length >= 1 && JSON.stringify(g.links.map(l => l.text)) === JSON.stringify([...(owner ? ['Ra vùng'] : []), 'Nơi chốn']) && (!g.picked || g.picked[0] === g.picked[1]) && g.shut, g ? `years ${g.years.join(', ')}; ${g.links.map(l => l.text + (l.href ? ' → ' + l.href : '')).join(' · ')}` : 'no button');
    ok('Đi đâu: no errors', logs.length === 0, logs.slice(0, 3).join(' | ')); await page.context().close();
  }
  const failed = results.filter(r => r[0] === 'FAIL').length; console.log(failed ? `${PLACE}: ${failed} FAILED` : `${PLACE}: all ${results.length} passed`); await browser.close(); if (failed) process.exit(1);
}
