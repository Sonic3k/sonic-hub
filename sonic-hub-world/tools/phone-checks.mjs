// Every page on a telephone, in the page's own type (B3a). One file for every place: the rules are the interface's, not a place's.
//   node tools/phone-checks.mjs [place …]     from the module's folder, after a build        SHOTS=<dir>  a picture of each fault
// What he can have on the glass is gathered from the real page, state by state — every place of the atlas he can stand at, every
// stretch of its days, on foot, on the scooter, in the car, driving, arrived, inside; every room at every spot and phase; every panel —
// and each state's own markup is laid out at every size by the page's own style, without its 3D (the interface is HTML and CSS; the two
// things the pages lay out by script, --bar and the marks' top, are done here as there, and a check below holds the copy to the page).
// Of each: every button and slip inside the page · no two of them over one another · no words cut by their own box · every button
// 40 px high and more on a touch screen.
import fs from 'fs';
import { launch, open, typeAnswer, typeIn } from './lib.mjs';

const SIZES = [[320, 568], [344, 882], [360, 740], [375, 667], [390, 844], [412, 915], [430, 932], [740, 360], [844, 390]];
const HIGH = 40, THEIRS = ['cebu', 'avida-cebu-t2', 'ha-noi', 'van-bao-507'];   // (another session's places: measured and reported, never repaired from here)
const ATLAS = JSON.parse(fs.readFileSync('atlas/atlas.json')), SHOTS = process.env.SHOTS || null;
const places = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync('dist/places').filter(f => f.endsWith('.html') && !f.endsWith('-rebuild.html')).map(f => f.slice(0, -5));   // (-rebuild: what a room's own checks leave there, no place)
const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
if (SHOTS) fs.mkdirSync(SHOTS, { recursive: true });

/** in the page: what is wrong with the interface as it is laid out now → [[rule, what, by how many px, whose words]] */
const MEASURE = high => {
  const vw = innerWidth, vh = innerHeight, E = 0.75, out = [], R = e => { const b = e.getBoundingClientRect(); return { l: b.left, r: b.right, t: b.top, b: b.bottom }; };
  const seen = e => e.checkVisibility({ visibilityProperty: true, opacityProperty: true }) && e.getClientRects().length > 0;
  const words = e => { const r = document.createRange(), q = []; for (const n of e.childNodes) if (n.nodeType === 3 && n.data.trim()) { r.selectNodeContents(n); q.push(...r.getClientRects()); } return q.length ? { l: Math.min(...q.map(b => b.left)), r: Math.max(...q.map(b => b.right)), t: Math.min(...q.map(b => b.top)), b: Math.max(...q.map(b => b.bottom)) } : null; };
  const label = e => { const k = e.closest('[id]'); return `${k ? '#' + k.id : ''}${e === k ? '' : ' ' + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : e.tagName.toLowerCase())}`.trim(); }, text = e => (e.textContent || e.getAttribute('aria-label') || '').trim().replace(/\s+/g, ' ').slice(0, 60);
  // a sheet with a veil under it (the panel, the first slip) has the screen: what lies under the veil is put away while it is up
  const root = document.documentElement.classList.contains('intro') && document.getElementById('intro') ? document.getElementById('intro') : document.querySelector('#panel.open') || document.body;
  const scroller = e => { for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) if (/auto|scroll/.test(getComputedStyle(p).overflowY)) return p; return null; };
  const items = [];
  for (const e of root.querySelectorAll('*')) {
    if (!seen(e) || e.closest('#fail, #fade, #stick, canvas, svg')) continue;
    const press = e.matches('button, a[href], select, input:not([type=range])'), paper = e.matches('.slip, #say, #why, #panel, #unit') && !press, w = words(e), sc = scroller(e);
    if (!press && !paper && !w) continue;
    let q = press || paper ? R(e) : w; if (q.r - q.l < 1 || q.b - q.t < 1) continue;
    const S = sc && R(sc);
    if (S) { if (q.l < S.l - E || q.r > S.r + E) out.push(['cut', `${label(e)} runs out of its sheet sideways`, Math.max(S.l - q.l, q.r - S.r), text(e)]); }
    if (q.l < -E || q.r > vw + E || (!S && (q.t < -E || q.b > vh + E))) out.push(['outside', label(e), Math.max(-q.l, q.r - vw, S ? 0 : -q.t, S ? 0 : q.b - vh), text(e)]);
    if (press && w && e.closest('#looks')) { const r = document.createRange(); r.selectNodeContents(e); const n = new Set([...r.getClientRects()].map(b => Math.round(b.top))).size; if (n > 1) out.push(['fold', label(e), n, text(e)]); }
    if (press && q.b - q.t < high - 0.5) out.push(['low', label(e), q.b - q.t, text(e)]);
    if (w) {                                                                      // its words against the first box that hides what runs over, and a button's against the button
      const st = getComputedStyle(e);
      if (/hidden|clip/.test(st.overflowX) && e.scrollWidth > e.clientWidth + 1) out.push(['cut', label(e), e.scrollWidth - e.clientWidth, text(e)]);
      else { let p = e; while (p && p !== document.body && !/hidden|clip/.test(getComputedStyle(p).overflowX + getComputedStyle(p).overflowY)) p = p.parentElement; if (p && p !== document.body && !/auto|scroll/.test(getComputedStyle(p).overflowY)) { const P = R(p), d = Math.max(P.l - w.l, w.r - P.r, P.t - w.t - 3, w.b - P.b - 3); if (d > 1) out.push(['cut', label(e), d, text(e)]); } }
      const box = e.closest('button, a[href], .slip, #say'); if (box) { const B = R(box), d = Math.max(B.l - w.l, w.r - B.r); if (d > 1) out.push(['cut', `${label(e)} runs out of its box`, d, text(e)]); }
    }
    if (S) q = { l: Math.max(q.l, S.l), r: Math.min(q.r, S.r), t: Math.max(q.t, S.t), b: Math.min(q.b, S.b) };
    if (q.r - q.l > 1 && q.b - q.t > 1) items.push({ e, q, press, paper });
  }
  const sheet = e => e.closest('#unit, #card, #marks, #rooms, #go-sheet, #panel');
  for (let i = 0; i < items.length; i++) for (let j = i + 1; j < items.length; j++) {
    const a = items[i], b = items[j]; if (a.e.contains(b.e) || b.e.contains(a.e)) continue;
    const w = Math.min(a.q.r, b.q.r) - Math.max(a.q.l, b.q.l), h = Math.min(a.q.b, b.q.b) - Math.max(a.q.t, b.q.t); if (w <= E || h <= E) continue;
    if (!a.press && !b.press && !a.paper && !b.paper && a.e.parentElement === b.e.parentElement) continue;   // (two runs of words of one line: their boxes may touch)
    // an opened sheet may cover a thing whole (it is closed by its own button); a thing half under it is a fault
    const sa = sheet(a.e), sb = sheet(b.e); if (sa !== sb) { const S = sa && !sb ? [R(sa), b.q] : sb && !sa ? [R(sb), a.q] : null; if (S && S[1].l >= S[0].l - E && S[1].r <= S[0].r + E && S[1].t >= S[0].t - E && S[1].b <= S[0].b + E) continue; }
    // (the words of a slip against a thing, where the slip itself is already named)
    if ((a.e.closest('.slip, #panel, #unit') !== a.e && !a.press && items.some(k => k.paper && k.e.contains(a.e) && !k.e.contains(b.e))) || (b.e.closest('.slip, #panel, #unit') !== b.e && !b.press && items.some(k => k.paper && k.e.contains(b.e) && !k.e.contains(a.e)))) continue;
    out.push(['over', `${label(a.e)} and ${label(b.e)}`, Math.min(w, h), `${text(a.e).slice(0, 40)}" / "${text(b.e).slice(0, 40)}`]);
  }
  return out;
};
/** in the page: its interface as markup — the root's marks and the body without the 3D's canvas and the scripts */
const TAKE = () => { const d = document.documentElement, b = document.body.cloneNode(true); for (const e of b.querySelectorAll('canvas, script')) e.remove(); const F = b.querySelector('#fade'); if (F) F.className = ''; const A = {}; for (const a of d.attributes) if (a.name !== 'style') A[a.name] = a.value;
  const live = [...document.querySelectorAll('input, select')], copy = [...b.querySelectorAll('input, select')]; live.forEach((e, i) => { if (copy[i] && e.type !== 'range') copy[i].setAttribute('value', e.value); }); return { A, body: b.innerHTML }; };
const PUT = async ({ A, body }) => { const d = document.documentElement; for (const a of [...d.attributes]) d.removeAttribute(a.name); for (const [k, v] of Object.entries(A)) d.setAttribute(k, v); document.body.innerHTML = body;
  const bar = document.getElementById('bottom'); if (bar) d.style.setProperty('--bar', Math.round(innerHeight - bar.getBoundingClientRect().top + 8) + 'px');        // engine/ui.js: fit
  const low = id => document.getElementById(id).getBoundingClientRect().bottom;
  if (bar) d.style.setProperty('--head', Math.round(low('top') + 8) + 'px'); else { d.style.setProperty('--top', Math.round(low('top')) + 'px'); d.style.setProperty('--head', Math.round(Math.max(low('top'), low('road')) + 8) + 'px'); }   // engine/world/app.js, by resize
  const m = document.getElementById('marks'); if (m && !m.hidden) m.style.top = Math.round(document.getElementById('road').getBoundingClientRect().bottom + 6) + 'px';   // engine/world/app.js: openMarks
  await document.fonts.ready; };

const browser = await launch();
/** the same style and type with no 3D, one page a size */
async function papers(place) {
  const html = fs.readFileSync(`dist/places/${place}.html`, 'utf8').replace(/<script[\s\S]*?<\/script>/g, '').replace(/<canvas[\s\S]*?<\/canvas>/g, ''), P = [];
  for (const [w, h] of SIZES) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, hasTouch: true, isMobile: true }), page = await ctx.newPage();
    await page.route('**/*', r => { const u = r.request().url(), f = typeAnswer(u); return f ? r.fulfill(f) : u === 'http://paper.test/' ? r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: html }) : r.abort(); });
    await page.goto('http://paper.test/'); await typeIn(page); P.push({ w, h, ctx, page });
  }
  return P;
}

/* ── the states of a world's page ── */
async function world(page, place, take) {
  const say = (name, fn, arg) => page.evaluate(fn, arg).then(r => take(name, r));
  await take('the first slip');
  await page.evaluate(() => { const W = window.__world; W.go(); W.pause(true); W.step(0.25); W.step(0.25); });
  const reg = ATLAS.regions.find(r => r.page === place), P = ATLAS.places.filter(p => p.region === (reg && reg.id));
  const panels = async name => {
    for (const tab of ['near', 'time', 'regions', 'memories']) { await page.evaluate(t => { const W = window.__world; W.panel(true, t); }, tab); await take(`${name} · Đi đâu, ${tab}`); }
    await page.evaluate(() => { window.__world.panel(true, 'near'); const f = document.querySelector('[data-do=unbuilt]'); if (f && f.getAttribute('aria-expanded') !== 'true') f.click(); }); await take(`${name} · Đi đâu, what is not built open`);
    // (a place with one way and one spot sets off at once: only those that ask are opened)
    const ask = await page.evaluate(() => window.__world.atlas().places.filter(p => p.routes.length > 1).map(p => p.id));
    for (const id of ask) if (await page.evaluate(id => { window.__world.panel(true, 'near'); const b = document.querySelector(`#panel [data-do=drive][data-place="${id}"]`); if (!b) return false; b.click(); return !!document.querySelector('#panel .go-step'); }, id)) await take(`${name} · Đi đâu, the ways to ${id}`);
    await page.evaluate(() => { window.__world.panel(false); });
  };
  const still = () => page.evaluate(async () => { const W = window.__world; for (let k = 0; k < 400 && document.getElementById('fade').classList.contains('on'); k++) { W.step(1 / 30); await new Promise(f => setTimeout(f, 20)); } for (let k = 0; k < 3; k++) W.step(0.25); });
  const spotsOf = await page.evaluate(() => Object.fromEntries(window.__world.atlas().places.map(p => [p.id, p.spots.map(s => s.id)])));
  for (const p of P) for (const [i, t] of (p.times || []).entries()) for (const spot of (spotsOf[p.id] || [])) {
    const when = t.from.length === 4 ? t.from + '-07-01' : t.from.length === 7 ? t.from + '-15' : t.from, name = `${p.id}/${spot} ${when}`;
    await page.evaluate(async ([id, spot, when]) => { await window.__world.goTo(id, { spot, when }); }, [p.id, spot, when]); await still(); await take(`${name} on foot`);
    if (await page.evaluate(() => { const b = document.getElementById('f-ride'); if (!b || b.hidden) return false; b.click(); window.__world.step(0.25); return true; })) { await take(`${name} on the scooter`); await page.evaluate(() => { document.getElementById('f-ride').click(); window.__world.step(0.25); }); }
    if (spot === (spotsOf[p.id] || [])[0]) {
      await panels(`${name} on foot`);
      const hot = await page.evaluate(() => window.__world.walker().hot().filter(d => !/^door:/.test(d.id)).map(d => d.id));
      for (const id of hot.slice(0, 40)) { if (await page.evaluate(id => { window.__world.walker().touch(id); return document.getElementById('card').classList.contains('on'); }, id)) { await take(`${name} · the card ${id}`); await page.evaluate(() => document.getElementById('card-x').click()); } }
      for (const n of (p.inside || []).filter(n => n.door && n.from <= when && (n.to || '9') >= when)) {
        if (!(await page.evaluate(async id => { try { await window.__world.enter(id, true); } catch { return false; } window.__world.step(0.25); return !!window.__world.inside(); }, n.scene))) continue;
        await take(`${name} · inside ${n.scene}`); await panels(`${name} · inside ${n.scene}`); await page.evaluate(async () => { await window.__world.leave(true); window.__world.step(0.25); });
      }
      if (await page.evaluate(() => { const b = document.getElementById('f-car'); if (!b || b.hidden) return false; window.__world.getIn(); return true; })) { await still(); await take(`${name} in the car, parked`); await panels(`${name} in the car, parked`); }
    }
  }
  // (B3) on a day at a place outside the ground, at the home he had then: its row in the panel with the drive there and the way straight there
  for (const p of P.filter(p => p.far)) for (const t of p.times) {
    const home = [].concat(p.far.from).map(id => P.find(q => q.id === id)).find(q => q && q.times.some(h => h.from <= t.from && h.to + '-99' >= t.from)); if (!home) continue;
    await page.evaluate(async ([id, when]) => { await window.__world.goTo(id, { when }); }, [home.id, t.from]); await still(); await panels(`${home.id} ${t.from}, the day at ${p.id}`);
  }
  // driving: each street's name once, the panels, the pads, the car's screen, the marks; every place's arrive card
  const routes = await page.evaluate(() => { window.__world.leaveBy(() => {}); return window.__world.routes().map(r => r.id); }), had = new Set(), came = new Set(); let first = true;
  for (const id of routes) {
    const f = `dist/world/${place}/routes/${id}.json`, J = fs.existsSync(f) ? JSON.parse(fs.readFileSync(f)) : null; if (!J) continue;
    const names = J.names.filter(([, n]) => !had.has(n)), to = J.toPlace + '/' + J.toSpot; if (!names.length && came.has(to)) continue;
    await page.evaluate(async id => { const W = window.__world; await W.route(id); W.go(); W.step(0.25); }, id);
    for (const [s, n] of names) { had.add(n); const street = await page.evaluate(s => { const W = window.__world; W.at(s + 1); for (let k = 0; k < 6; k++) W.step(0.05); W.step(0.25); return document.getElementById('street').textContent; }, s); await take(`driving ${id}, ${street}`); }
    if (first) { first = false;
      await panels(`driving ${id}`);
      await page.evaluate(() => document.getElementById('b-marks').click()); await take(`driving ${id} · the marks`); await page.evaluate(() => document.getElementById('b-marks').click());
      await page.evaluate(() => { window.__world.setView('road'); window.__world.step(0.25); }); await take(`driving ${id} · the road view`);
      await page.evaluate(() => { window.__world.setAuto(false); window.__world.step(0.25); }); await take(`driving ${id} · his hands, the road view`);
      await page.evaluate(() => { window.__world.setView('cabin'); window.__world.step(0.25); }); await take(`driving ${id} · his hands`); await page.evaluate(() => window.__world.setAuto(true));
      const tabs = await page.evaluate(() => { document.getElementById('b-music').click(); return document.querySelectorAll('.unit-tabs button').length; });
      for (let k = 0; k < tabs; k++) { await page.evaluate(k => document.querySelectorAll('.unit-tabs button')[k].click(), k); await take(`driving ${id} · the car's screen ${k + 1}`); }
      await page.evaluate(() => { const x = document.querySelector('.unit-x'); if (x) x.click(); });
    }
    if (!came.has(to)) { came.add(to); await page.evaluate(L => { const W = window.__world; W.at(L - 1); for (let k = 0; k < 200 && !document.getElementById('arrive').classList.contains('on'); k++) W.step(0.05); }, J.length); await still(); if (await page.evaluate(() => document.getElementById('arrive').classList.contains('on'))) await take(`arrived ${id}`); await page.evaluate(() => document.getElementById('arrive').classList.remove('on')); }
  }
}
/* ── the states of a room's page ── */
async function room(page, place, take) {
  await take('the first slip'); await page.evaluate(() => window.__world.hideIntro());
  const phases = await page.evaluate(() => [...document.querySelectorAll('#phases button')].map(b => b.dataset.phase)), years = await page.evaluate(() => { const y = document.getElementById('year'); return y ? [+y.min, +y.max] : null; });
  const steps = phases.length ? phases.map(p => ['phase ' + p, p]) : years ? Array.from({ length: years[1] - years[0] + 1 }, (_, k) => ['year ' + (years[0] + k), years[0] + k]) : [['as it is', null]];
  for (const [name, v] of steps) {
    await page.evaluate(async ([v, ph]) => { const W = window.__world; if (v != null) await (ph ? W.setPhase(v) : W.setYear(v)); }, [v, !!phases.length]); await take(name);
    for (const b of ['b-rooms', 'b-go']) { await page.evaluate(b => document.getElementById(b).click(), b); await take(`${name} · ${b === 'b-rooms' ? 'the spots' : 'Đi đâu'}`); await page.evaluate(b => document.getElementById(b).click(), b); }
    const hot = await page.evaluate(() => window.__world.hot().map(d => d.id));
    for (const id of hot) if (await page.evaluate(id => { window.__world.card(id); return document.getElementById('card').classList.contains('on'); }, id)) { await take(`${name} · the card ${id}`); await page.evaluate(() => document.querySelector('[data-close=card]').click()); }
  }
  for (const k of await page.evaluate(() => [...document.querySelectorAll('#room-list button')].map((b, i) => i))) { await page.evaluate(k => document.querySelectorAll('#room-list button')[k].click(), k); await take(`at spot ${k + 1}, its name said`); }
  for (const h of await page.evaluate(() => [...document.querySelectorAll('#hours button, #looks button')].map(b => b.id))) { await page.evaluate(h => document.getElementById(h).click(), h); await take(`the button ${h} said`); }
  await page.evaluate(() => { const n = document.getElementById('go-notes'); if (n && !n.hidden) n.click(); }); await take('what is guessed');
  await page.evaluate(() => { const x = document.querySelector('[data-close=card]'); if (x) x.click(); const t = document.getElementById('b-tour'); if (t && !t.hidden) t.click(); }); await take('the tour');
}

const RULES = [['outside', 'every button and every slip lies inside the page'], ['over', 'no two of them lie over one another'], ['cut', 'no words are cut by their own box'], ['fold', 'the looks\' words never fold'], ['low', `every button is ${HIGH} px high and more`]];
for (const place of places) {
  const theirs = THEIRS.includes(place), t0 = Date.now(), { page, ctx, logs } = await open(browser, { width: 360, height: 740, mobile: true, place }), P = await papers(place);
  const isWorld = await page.evaluate(() => window.__world.kind === 'world'), had = new Set(), found = new Map(); let states = 0, laid = 0, held = 0, off = 0, offAt = '';
  const take = async name => {
    states++; const s = await page.evaluate(TAKE), key = JSON.stringify(s); if (had.has(key)) return; had.add(key); laid++;
    // the copy against the page itself, at the page's own size, every tenth state: the same boxes
    if (laid % 10 === 1) { const BOX = () => [...document.querySelectorAll('button, .slip, #street, #say')].filter(e => e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden').map(e => { const b = e.getBoundingClientRect(); return [b.left, b.top, b.right, b.bottom].map(Math.round).join(); }).join(' '); const p = P.find(q => q.w === 360 && q.h === 740); await p.page.evaluate(PUT, s); const [a, b] = [await page.evaluate(BOX), await p.page.evaluate(BOX)]; held++; if (a !== b) { off++; const x = a.split(' '), y = b.split(' '), i = x.findIndex((v, k) => v !== y[k]); offAt = offAt || `${name}: ${x[i]} on the page, ${y[i]} here, of ${x.length} and ${y.length} boxes`; } }
    for (const p of P) {
      await p.page.evaluate(PUT, s);
      for (const [rule, what, by, eg] of await p.page.evaluate(MEASURE, HIGH)) {
        const k = rule + '|' + what, f = found.get(k) || { rule, what, sizes: new Map(), at: name, eg, n: 0 }; f.n++; const w = `${p.w}×${p.h}`, was = f.sizes.get(w); f.sizes.set(w, was == null ? by : rule === 'low' ? Math.min(was, by) : Math.max(was, by)); f.words = (f.words || new Set()).add(eg);
        if (SHOTS && !f.shot && p.w >= 360) { f.shot = true; await p.page.screenshot({ path: `${SHOTS}/${place}-${rule}-${[...found.values()].filter(q => q.shot).length}-${p.w}.jpg`, type: 'jpeg', quality: 75 }); }
        found.set(k, f);
      }
    }
  };
  await (isWorld ? world : room)(page, place, take);
  const F = [...found.values()], line = (name, bad, extra) => (theirs ? console.log(bad ? 'REPORTED' : 'PASS', '·', name, extra ? '— ' + extra : '') : ok(name, !bad, extra));
  ok(`${place}: what is laid out is the page's own interface: the same boxes as on the page itself`, held > 0 && off === 0, `${held} states held against the page, ${off} differ${offAt ? ' (first: ' + offAt + ')' : ''}`);
  for (const [rule, name] of RULES) { const q = F.filter(f => f.rule === rule); line(`${place}: ${name}`, q.length, `${laid} different layouts of ${states} states, ${SIZES.length} sizes each${q.length ? `; ${q.length} faults` : ''}`);
    for (const f of q.sort((a, b) => b.n - a.n)) console.log(`     ${f.what} · ${[...f.sizes].map(([w, by]) => `${w}: ${by.toFixed(0)}`).join(', ')} · ${f.n} times, ${f.words.size} different words, first "${f.eg}" at ${f.at}`); }
  ok(`${place}: no errors`, !logs.length, logs.slice(0, 3).join(' | '));
  console.log(`   (${place}: ${Math.round((Date.now() - t0) / 1000)} s)`);
  await ctx.close(); for (const p of P) await p.ctx.close();
}
await browser.close();
const bad = results.filter(r => !r).length; console.log(bad ? `${bad} of ${results.length} checks FAILED` : `all ${results.length} checks passed`);
process.exit(bad ? 1 : 0);
