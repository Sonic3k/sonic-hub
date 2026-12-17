/* What ties it together: who is painting and what they know (kept by the portal's save service), and the way between
   the box, the table, the chart and the pictures. */
const App = (() => {
  const { $, make, esc } = Stage, mem = new Memory(); let place = 'home', leaving = false, pic = 0, pics = 0; const save = SonicSave({ api: CONFIG.api, game: CONFIG.game, onChange: changed });
  const taken = () => { const c = save.current(); mem.take(c ? JSON.parse(JSON.stringify(c.data || {})) : null); return c; }, keep = () => { if (save.current()) save.write(mem.d); };
  function changed(what) { if (what === 'replaced') { if (!taken()) who(); else if (place === 'home') open('home'); } if (what === 'players' && !$('#who').hidden) who(); badge(); }
  function badge() { const c = save.current(), w = $('.who'); w.textContent = c ? c.name : ''; w.hidden = !c || place !== 'home'; }
  function show(id) { place = id; for (const s of ['home', 'play', 'chart', 'art']) $(s === 'home' ? '#box' : '#' + s).hidden = s !== id; $('#brush').hidden = id !== 'play'; $('.bar .home').hidden = id !== 'home'; $('.bar .back').hidden = id === 'home'; $('.dots').replaceChildren(); badge(); }
  function open(id, f) { Stage.leave(); if (id !== 'home' && place === 'home') history.pushState({ at: id }, ''); show(id); if (id === 'home') Home.show(mem, act); if (f) f(); }
  function home() { if (place === 'home') return; open('home'); if (history.state && history.state.at) { leaving = true; history.back(); } }
  addEventListener('popstate', () => { if (leaving) { leaving = false; return; } if (place === 'play' && pic) { gallery(); return; } if (place !== 'home') { $('#card').hidden = true; open('home'); } });
  const look = id => { Sound.tap(); Home.card(id, mem); };
  async function sit(make, title, more) { $('#play').className = 'screen'; open('play'); for (;;) { const list = make(); try { const res = await Round.play(list, { mem, keep, title }); let next = null; const turn = new Promise(ok => { next = ok; }); Round.sum(res, { mem, look, more, again: () => next('again'), home: () => next('home') }).catch(e => { if (e !== LEFT) throw e; }); if (await turn === 'home') { home(); return; } Stage.leave(); } catch (e) { if (e !== LEFT) throw e; return; } } }
  const act = { row: r => { Sound.wake(); Sound.tap(); const all = BOXES.flatMap(b => b.rows), n = all[all.indexOf(r) + 1]; sit(() => Ask.row(r, mem, Math.random, Date.now()), t('row.' + r), n && { name: t('row.' + n), go: () => act.row(n) }); }, day: () => { Sound.wake(); Sound.tap(); sit(() => Ask.day(mem, Math.random, Date.now()), t('day')); }, chart: () => { Sound.wake(); Sound.page(); open('chart', () => Home.chart(mem, look)); }, art: () => { Sound.wake(); Sound.page(); open('art', gallery); } };
  function gallery() { Stage.leave(); pic = 0; show('art'); Pictures.gallery(mem, picture); }
  const back = () => { leaving = true; history.back(); gallery(); };
  async function picture(key) { const me = pic = ++pics; Sound.tap(); Stage.leave(); history.pushState({ at: 'pic' }, ''); show('play'); const root = $('#play'); root.className = 'screen pic no-head'; Stage.clear(); Stage.rest(0); $('#brush').hidden = false; Stage.dip(null); try { const c = save.current(), r = await Pictures.paint({ pic: key, by: c ? c.name : '' }), now = Date.now(); for (const e of r.each) mem.asked(e.id, e.right, now, { took: e.took, hard: true }); const a = mem.d.art[key]; mem.d.art[key] = [Math.max(a ? a[0] : 0, r.good), (a ? a[1] : 0) + 1]; keep(); if (pic === me) back(); } catch (e) { if (e !== LEFT) throw e; } }

  /* ── who is painting ── */
  function who() {
    const v = $('#who'), list = save.players(), me = save.current(); v.hidden = false; v.innerHTML = `<form class="paper"><h2>${esc(t('whoTitle'))}</h2><ul></ul>${list.length < 3 ? `<div class="sign"><input maxlength="16" autocomplete="off" aria-label="${esc(t('yourName'))}" placeholder="${esc(t('yourName'))}"><button class="go">${esc(t('start'))}</button></div>` : `<p>${esc(t('full'))}</p>`}</form>`; v.firstChild.style.backgroundImage = `url(${Paper.url()})`; const ul = v.querySelector('ul');
    for (const p of list) { const li = make('li', '', `<button type="button" class="in${me && me.id === p.id ? ' me' : ''}"><b>${esc(p.name)}</b><span>${esc(t('filled', { n: Object.values((p.data || {}).p || {}).filter(a => a[0] >= 3).length, m: PAINTS.length }))}</span></button><button type="button" class="x" aria-label="${esc(t('remove', { name: p.name }))}">×</button>`); li.firstChild.addEventListener('click', () => { Sound.wake(); Sound.tap(); save.choose(p.id); taken(); v.hidden = true; open('home'); }); const x = li.lastChild; x.addEventListener('click', () => { if (x.dataset.sure) { save.remove(p.id); taken(); who(); badge(); } else { x.dataset.sure = 1; x.textContent = t('remove', { name: '' }).trim(); setTimeout(() => { delete x.dataset.sure; x.textContent = '×'; }, 2600); } }); ul.append(li); }
    v.firstChild.onsubmit = e => { e.preventDefault(); const i = v.querySelector('input'); if (!i) return; Sound.wake(); const p = save.add(i.value.trim() || 'Painter', new Memory().d); if (!p) { who(); return; } i.blur(); taken(); v.hidden = true; Sound.tap(); open('home'); }; v.onclick = e => { if (e.target === v && save.current()) v.hidden = true; };
  }
  function start() {
    Stage.build(); Things.table($('#table')); let rt = 0, wide = innerWidth; addEventListener('resize', () => { clearTimeout(rt); rt = setTimeout(() => { Things.table($('#table')); if (place === 'home' && innerWidth !== wide) Home.show(mem, act); wide = innerWidth; }, 180); });
    let on = true; try { on = localStorage.getItem('color-riddle.sound') !== 'off'; } catch (e) { /* on, then */ } const sound = v => { Sound.set(v); $('.snd').setAttribute('aria-pressed', v); try { localStorage.setItem('color-riddle.sound', v ? 'on' : 'off'); } catch (e) { /* for this visit only */ } }; sound(on); $('.snd').addEventListener('click', () => { sound(!Sound.on); Sound.tap(); }); $('.who').addEventListener('click', who); $('.back').addEventListener('click', () => { Sound.tap(); if (place === 'play' && pic) back(); else home(); });
    const c = taken(); show('home'); Home.show(mem, act); if (!c) who(); document.documentElement.classList.add('ready');
  }
  return { start, act, get mem() { return mem; }, get place() { return place; }, home };
})();
App.start();
