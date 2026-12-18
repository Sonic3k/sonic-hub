/* The walk: the picture goes back on the wall and somebody comes to look at it. They walk up until they see the
   repair, and stop there; if there is nothing to see they end with a glass to the canvas. Then the report, stamped. */
const Walk = (() => {
  const el = () => document.getElementById('walk'), $ = s => el().querySelector(s); let run = 0, broad = 0;   // broad: how much of the room's width is in sight
  const LOW = 480;   // a window this low is a phone held sideways
  const wait = ms => new Promise(r => setTimeout(r, ms));
  /** o: { panel, P, wall, deep, frame, results: [{hex, match}], says: [], onHang, onAgain(i), onSave? } */
  async function show(o) {
    const me = ++run, w = el(), ms = o.results.map(r => r.match), t = tierOfAll(ms), worst = ms.indexOf(Math.min(...ms)), tier = TIERS[t], L = o.P.losses[worst]; w.hidden = false; w.className = 'screen'; w.style.setProperty('--rep', '0px'); broad = w.clientWidth; w.style.setProperty('--wall', o.wall); w.style.setProperty('--deep', o.deep);
    const f = $('.frame'); f.className = 'frame ' + o.frame; f.style.borderImageSource = `url(${art('frame-' + o.frame)})`;  const c = f.querySelector('canvas'), k = Math.min(1, 900 / Math.max(o.P.w, o.P.h)); c.width = Math.round(o.P.w * k); c.height = Math.round(o.P.h * k); const g = c.getContext('2d'); g.scale(k, k); g.imageSmoothingQuality = 'high'; o.panel.draw(g);
    const fig = $('.figure'), img = fig.querySelector('img'), say = $('.say'); img.src = art(tier.who); say.classList.remove('on'); fig.className = 'figure ' + tier.who;
    const av = Math.round(ms.reduce((a, b) => a + b, 0) / ms.length * 10) / 10; $('.report h3').textContent = o.P.title; $('.lines').innerHTML = o.results.map((r, i) => `<li><i style="background:linear-gradient(90deg, ${r.hex} 50%, ${o.P.losses[i].to} 50%)"></i><span></span><b>${r.match.toFixed(r.match >= 100 ? 0 : 1)}</b></li>`).join(''); w.querySelectorAll('.lines span').forEach((s, i) => { s.textContent = o.P.losses[i].of; }); $('.far').innerHTML = steps(t); $('.mean').textContent = av.toFixed(av >= 100 ? 0 : 1);
    const st = $('.stamp'); st.textContent = tier.stamp; st.className = 'stamp' + (t === TIERS.length - 1 ? ' good' : ''); const again = $('.again'); again.hidden = t === TIERS.length - 1; again.onclick = () => { end(); o.onAgain(worst); }; $('.hang-it').textContent = o.hangWord || 'Hang it'; $('.hang-it').onclick = () => { end(); o.onHang(); }; const sv = $('.save-it'); sv.hidden = !o.onSave; sv.onclick = o.onSave || null;
    const tell = () => { const r = $('.report'); w.style.setProperty('--rep', (innerWidth >= innerHeight ? r.offsetWidth : r.offsetHeight) + 'px'); w.classList.add('reported'); if (innerWidth >= innerHeight) { broad = w.clientWidth - r.offsetWidth; fig.style.setProperty('--ms', '.5s'); place(fig, t, w); if (say.classList.contains('on')) speak(w, true, true); } };
    $('.skip').onclick = () => { run++; w.classList.add('fast'); tell(); w.classList.add('stamped'); fig.classList.add('there'); fig.classList.remove('walking'); place(fig, t, w); };
    // as large as leaves the whole of it in sight once the report is up
    const wide = innerWidth >= innerHeight, hall = innerHeight - (wide ? 0 : $('.report').offsetHeight), top = wide ? (hall <= LOW ? 58 : hall * 0.12) : Math.max(76, hall * 0.2), a = o.P.w / o.P.h, high = hall * 0.76 - top - 12, fw = Math.min((wide ? innerWidth * 0.34 : innerWidth * 0.58), (high) * a / 1), edgeW = Math.round(Math.min(fw, high) * 0.075); f.style.setProperty('--u', edgeW / 0.115 + 'px'); f.style.width = fw + 'px'; const tall = (fw - 2 * edgeW) / a + 2 * edgeW; f.style.bottom = `calc(24% + ${Math.max(10, (hall * 0.76 - top - tall) * 0.6)}px)`;
    // how far in they come
    place(fig, -1, w); fig.classList.add('there'); await wait(60); if (me !== run) return; fig.classList.remove('there'); w.classList.add('in'); await wait(650); if (me !== run) return;
    const far = [[0.0], [0.0, 1], [0.0, 1, 2], [0, 1, 2, 3], [0, 1, 2, 3, 4]][t], pace = 330; fig.classList.add('walking');
    for (const stop of far) { const x0 = fig._x, x1 = spot(stop, w), n = Math.max(2, Math.round(Math.abs(x1 - x0) / 34)); fig.style.setProperty('--ms', n * pace + 'ms'); place(fig, stop, w); for (let i = 0; i < n; i++) { Sound.step(tier.who === 'child'); await wait(pace); if (me !== run) return; } if (stop > 0 && stop < t) { fig.classList.remove('walking'); await wait(340); if (me !== run) return; fig.classList.add('walking'); } }
    fig.classList.remove('walking'); await wait(t === 4 ? 1500 : 520); if (me !== run) return;
    const off = Paint.saidOf(Paint.fromHex(o.results[worst].hex), Paint.fromHex(L.to)), rnd = Math.random(); let line; if (t === 4) { const pool = rnd < 0.7 && o.says ? o.says : CLEAN; line = pool[(Math.random() * pool.length) | 0]; } else { const pool = SEEN[tier.who]; line = fillIn(pool[(Math.random() * pool.length) | 0], L.of, off[0] || 'tidy'); }
    say.querySelector('p').textContent = line; speak(w, wide); say.classList.add('on'); if (t === 4) Sound.hm(true); else Sound.off(); await wait(1500); if (me !== run) return; tell(); Sound.paper(); await wait(620); if (me !== run) return; w.classList.add('stamped'); Sound.stamp();
  }
  /** The words come from whoever says them, and never lie over the picture where there is wall to put them on: beside
      their head, or over it. On a phone they run along the top. glide: they have moved over for the report, and the
      words go with them. */
  function speak(w, wide, glide) {
    const fig = $('.figure'), say = $('.say'), p = say.querySelector('p'), low = innerHeight <= LOW, room = w.clientWidth - (wide ? $('.report').offsetWidth : 0), head = $('.stage').clientHeight * 0.94 - fig.offsetHeight, x = fig._x + fig.offsetWidth * 0.46, right = fig._x + fig.offsetWidth;
    const tip = end => p.style.setProperty('--tip', Math.max(20, Math.min(p.offsetWidth - 44, end - x - 8)) + 'px'); say.classList.remove('beside'); say.style.cssText = glide ? 'transition: left .5s linear' : '';
    if (!wide) { tip(room - 12); return; }
    const at = (left, width) => { say.style.right = 'auto'; say.style.left = left + 'px'; say.style.width = width + 'px'; };
    if (!low && right + 300 < room) { say.classList.add('beside'); say.style.top = Math.max(16, head + fig.offsetHeight * 0.04) + 'px'; at(right + 6, Math.min(400, room - right - 24)); return; }
    const f = $('.frame').getBoundingClientRect(), wall = f.right + 14, top = low || room - 12 - wall < 190, from = top ? f.left - 8 : wall, width = Math.min(400, room - 12 - from), left = Math.max(from, Math.min(broad - 12 - width, x - width * 0.72));
    at(left, width); tip(left + width); if (!top) say.style.top = Math.max(16, head - p.offsetHeight - 20) + 'px';
  }
  /** where each stop is, from the left edge: the door, across the room, arm's length, nose to it, along it with the glass */
  function spot(i, w) { const W = broad, f = $('.frame').getBoundingClientRect(), fw = $('.figure').offsetWidth, edge = f.right - w.getBoundingClientRect().left; if (i < 0) return W + 30; return [W - fw * 0.62, Math.max(edge + fw * 0.62, W - fw * 1.02), edge + fw * 0.22, edge - fw * 0.2, edge - Math.min(f.width * 0.45, fw * 0.9)][i]; }
  function place(fig, i, w) { fig._x = spot(i, w); fig.style.transform = `translateX(${fig._x}px)`; }
  function end() { run++; el().hidden = true; }
  return { show, end };
})();
