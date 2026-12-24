/* Puts it all in motion: the first page (the first level playing itself), who plays, the map, a level, what comes
   after it. The rules run sixty times a second whatever the screen does; what is drawn lies between two ticks. */
import { DT } from '../sim/const.js';
import { compile } from '../sim/compile.js';
import { World } from '../sim/world.js';
import { LEVELS } from '../levels/index.js';
import { ENV, makeNoise } from '../view/mats.js';
import { Gfx } from '../view/gfx.js';
import { Stage } from '../view/stage.js';
import { HeroView } from '../view/hero.js';
import { SPOTS, way } from '../view/atlas.js';
import { Input } from './input.js';
import { Sound } from './audio.js';
import { DEMO } from './demo.js';

const $ = s => document.querySelector(s), esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])), LAST = LEVELS.length - 1, clamp = (x, a, b) => Math.max(a, Math.min(b, x));
const TUNE = n => (n === 4 || n === 6 ? 'air' : n === 7 || n === 8 || n === 13 ? 'dusk' : n === 9 || n === 11 ? 'road' : n === 10 || n === 14 ? 'keep' : n >= 15 ? 'palace' : 'coast'), LIVES = 5;
const fresh = () => ({ v: 1, open: 0, at: 0, best: [], got: [], coins: 0, up: LIVES, size: 0, gear: '', snd: 1, mus: 1, run: 0, end: 0 });
const time = s => `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}`;

class App {
  constructor() {
    this.phone = matchMedia('(pointer: coarse)').matches; this.gfx = new Gfx($('#view'), { phone: this.phone, keep: !!window.__still }); this.stage = new Stage(this.gfx); this.hero = new HeroView(); this.hero.addTo(this.stage.scene); this.sound = new Sound(); this.input = new Input($('#touch')); this.input.onUsed = () => this.hands();
    this.mode = 'none'; this.acc = 0; this.last = 0; this.tw = []; this.d = fresh(); this.levels = []; this.dark = 0; this.darkTo = 0; this.paused = false; this.busy = false; this.gfx.f.wipe.value = 0;
    const S = typeof SonicSave !== 'undefined' ? SonicSave({ api: CONFIG.api, game: CONFIG.game, onChange: w => this.changed(w) }) : null; this.save = S; addEventListener('resize', () => this.size()); this.size();
    for (const t of ['pointerdown', 'pointerup', 'touchend', 'click', 'keydown']) addEventListener(t, () => this.sound.wake(), true); // a finger may start the sound only when it lifts
    document.addEventListener('visibilitychange', () => { if (document.hidden) { if (this.mode === 'play' && !this.paused && !this.busy) this.pause(); if (this.sound.ctx) this.sound.ctx.suspend(); } else if (this.sound.ctx) this.sound.ctx.resume(); });
    $('#title .play').onclick = () => this.start(); $('#hud .pause').onclick = () => this.pause(); $('#map .prev').onclick = () => this.walk(-1); $('#map .next').onclick = () => this.walk(1); $('#map .go').onclick = () => this.enter(this.d.at); $('#map .who').onclick = () => this.who(); $('#map .set').onclick = () => this.settings();
  }
  size() { this.gfx.resize(innerWidth, innerHeight, devicePixelRatio || 1); this.under(); }
  /** how much of the bottom of the map the card with the level's name covers */
  under() { const c = $('#map .card'); if (!$('#map').hidden) this.stage.under = (innerHeight - c.getBoundingClientRect().top) / innerHeight; }
  hands() { const t = this.input.used === 'touch'; $('#touch').hidden = !(t && this.mode === 'play' && !this.paused); $('#title .hands').innerHTML = t ? '' : this.input.used === 'pad' ? '<kbd>A</kbd> jump <kbd>X</kbd> run, throw' : '<kbd>← →</kbd> walk <kbd>Space</kbd> jump <kbd>X</kbd> run, throw <kbd>↓</kbd> into a pipe, through planks <kbd>↑</kbd> through a door'; }

  /* ── what is kept ── */
  take() { const c = this.save && this.save.current(); this.d = Object.assign(fresh(), c ? c.data : {}); this.d.open = clamp(this.d.open | 0, 0, LAST); this.d.at = clamp(this.d.at | 0, 0, this.d.open); this.input.alwaysRun = !!this.d.run; this.sound.set(!!this.d.snd, !!this.d.mus); $('#map .who').textContent = c ? c.name : ''; return c; }
  keep() { if (this.save && this.save.current()) this.save.write(this.d); }
  changed(what) { if (what === 'replaced' && this.mode === 'map') { if (!this.take()) this.who(); else this.toMap(true); } if (what === 'players' && $('#sheet .who-list')) this.who(); }

  /* ── small machinery ── */
  tween(s, f) { return new Promise(done => this.tw.push({ t: 0, s, f, done })); }
  /** the picture closes to a spot round him, or opens from it */
  wipe(to, s = 0.5) { const u = this.gfx.f.wipe, from = u.value; this.spot(); return this.tween(s, k => { const e = to > from ? k * k * (3 - 2 * k) : 1 - (1 - k) * (1 - k); u.value = from + (to - from) * e; }).then(() => { u.value = to; }); }
  spot() { const p = ENV.hero.value.clone().project(this.gfx.cam); this.gfx.f.hole.value.set(clamp(p.x * 0.5 + 0.5, 0.05, 0.95), clamp(p.y * 0.5 + 0.5, 0.05, 0.95)); }
  level(i) { return this.levels[i] ||= compile(LEVELS[i]); }
  show(id) { for (const k of ['title', 'map', 'hud']) $('#' + k).hidden = k !== id; this.hands(); this.under(); }

  /* ── the first page ── */
  async title() {
    this.mode = 'title'; this.show('title'); this.stage.build(this.level(0)); this.demo(); this.sound.play('coast'); await this.paint(); if (!window.__still) { this.gfx.probe(this.stage.scene); this.size(); } this.step(0.001); $('#wait').classList.add('off'); await this.wipe(1, 0.8);
  }
  /** the paint for what is about to be seen is mixed while nothing is shown */
  async paint() { this.stage.frame(this.world, this.hero, 1, 0.001); if (window.__still) return; this.hold = true; await this.gfx.ready(this.stage.scene); this.hold = false; this.acc = 0; }
  demo() { this.world = new World(this.level(0), { size: 1 }); this.stage.again(); this.hero.fresh = true; this.di = 0; this.dn = 0; }
  start() { this.sound.wake(); this.sound.say('open'); this.who(); }
  who() {
    const s = $('#sheet'), S = this.save; if (!S) { this.toMap(); return; } const list = S.players(), me = S.current(), old = s.querySelector('.sign input'), typed = old ? old.value : ''; s.hidden = false; s.innerHTML = `<form class="paper who-list"><h2>Who has the round today?</h2><ul></ul>${list.length < 3 ? `<div class="sign"><input maxlength="16" autocomplete="off" spellcheck="false" aria-label="Your name" placeholder="Your name"><button class="big">Go</button></div>` : ''}</form>`; const ul = s.querySelector('ul');
    for (const p of list) { const d = p.data || {}, li = document.createElement('li'), n = (d.best || []).filter(Boolean).length; li.innerHTML = `<button type="button" class="row${me && me.id === p.id ? ' me' : ''}"><b>${esc(p.name)}</b><span>${d.end ? 'delivered' : 'level ' + ((d.open | 0) + 1)}${n ? '' : ''}</span></button><button type="button" class="x" aria-label="Remove ${esc(p.name)}">×</button>`; li.firstChild.onclick = () => { this.sound.say('open'); S.choose(p.id); s.hidden = true; this.toMap(); }; const x = li.lastChild; x.onclick = () => { if (x.classList.contains('sure')) { S.remove(p.id); this.who(); } else { x.classList.add('sure'); x.textContent = 'Remove?'; setTimeout(() => { x.classList.remove('sure'); x.textContent = '×'; }, 2600); } }; ul.append(li); }
    const f = s.firstChild, i = f.querySelector('input'); if (i) i.value = typed; if (this.input.used !== 'touch') { if (!list.length) i.focus(); else (s.querySelector('.me') || s.querySelector('.row')).focus(); } const sign = e => { e.preventDefault(); if (!i || s.hidden) return; const p = S.add(i.value.trim() || 'Courier', fresh()); if (!p) { this.who(); return; } i.blur(); this.sound.say('open'); s.hidden = true; this.toMap(); };
    f.onsubmit = sign; if (i) { i.onkeydown = e => { if (e.key === 'Enter' && !e.isComposing) sign(e); }; f.querySelector('.sign button').onclick = sign; } // the key and the button are heard too: a page held in a frame may be refused its form
    s.onclick = e => { if (e.target === s && (this.mode === 'title' || S.current())) s.hidden = true; };
  }

  /* ── the map ── */
  async toMap(still) {
    if (this.busy) return; this.busy = true; if (this.gfx.f.wipe.value > 0) await this.wipe(0); this.take(); this.mode = 'map'; this.show('map'); this.paused = false; this.gfx.f.dark.value = this.dark = this.darkTo = 0; this.stage.dark = 0; const d = this.d; this.stage.atlas({ open: d.open, done: LEVELS.map((_, i) => !!d.best[i]), letters: LEVELS.map((_, i) => d.got[i] | 0) });
    this.mh = { ...new World(this.level(0)).hero, state: 'play', x: 0, y: 0, vx: 0, vy: 0, ground: true, climb: false, swim: false, size: d.size, h: d.size ? 1.62 : 0.95, gear: d.gear, dir: 1 }; this.hero.fresh = true; this.go = null; this.pos = d.at; this.stage.camSet = false; this.card(); this.sound.play('map'); this.step(0.001); this.busy = false; void still; await this.wipe(1);
  }
  card() { const i = this.d.at, d = this.d, g = d.got[i] | 0; $('#map .no').textContent = i + 1; $('#map h2').textContent = LEVELS[i].name; $('#map .found').innerHTML = [0, 1, 2].map(k => `<i class="${g >> k & 1 ? 'on' : ''}"></i>`).join('') + (d.best[i] ? `<span>${time(d.best[i])}</span>` : ''); $('#map .prev').disabled = i === 0; $('#map .next').disabled = i >= d.open; }
  walk(s) { if (this.mode !== 'map' || this.busy || this.go || !$('#sheet').hidden) return; const to = this.d.at + s; if (to < 0 || to > this.d.open) { this.sound.say('no'); return; } this.go = { from: this.d.at, to, u: 0, air: false }; this.sound.say('hop'); }
  mapStep(dt) {
    const h = this.mh, g = this.go; let x, y; if (g) { const i = Math.min(g.from, g.to), a = SPOTS[i], b = SPOTS[i + 1], len = Math.hypot(b[0] - a[0], b[1] - a[1]); g.u = Math.min(1, g.u + dt * 8.4 / len); const u = g.to > g.from ? g.u : 1 - g.u, p = way(i, u), q = way(i, clamp(u + (g.to > g.from ? 0.01 : -0.01), 0, 1)); x = p[0]; y = p[1]; const run = p[2]; h.dir = b[0] === a[0] ? 1 : Math.sign((b[0] - a[0]) * (g.to - g.from)); h.vx = h.dir * 6; h.vy = run ? 0 : (q[1] - p[1]) / 0.01 * 0.6; if (g.air && run) this.sound.say('land'); if (!g.air && !run) this.sound.say('hop'); g.air = !run; h.ground = run; h.air = run ? 0 : 0.3; this.pos = i + u; if (g.u >= 1) { this.d.at = g.to; this.go = null; this.sound.say('tap'); this.card(); this.keep(); } } else { [x, y] = SPOTS[this.d.at]; h.vx = h.vy = 0; h.ground = true; this.pos = this.d.at; }
    const lift = 0.14; h.x = x; h.y = y; if (!g) { const r = this.input.read(); if (r.l) this.walk(-1); else if (r.r) this.walk(1); } this.stage.atlasFrame(this.pos, x, y + (h.ground && !g ? lift : 0.05), this.hero, h, dt);
  }

  /* ── a level ── */
  async enter(i, check = -1) {
    if (this.busy) return; this.busy = true; this.sound.say('open'); await this.wipe(0); const L = this.level(i), n = $('#name'); n.innerHTML = `<b>${i + 1}</b>${esc(L.name)}`; n.classList.add('on'); this.sound.play(null); if (!window.__still) await new Promise(r => setTimeout(r, 70)); // its name stands on the dark page while it is built
    this.i = i; this.fell = 0; this.stage.build(L); this.mode = 'play'; this.t0 = 0; this.found = [0, 1, 2].map(() => false); this.begin(check); this.show('hud'); await this.paint(); this.step(0.001); this.busy = false; this.sound.play(TUNE(L.n)); setTimeout(() => n.classList.remove('on'), 2300); await this.wipe(1);
  }
  begin(check) { const d = this.d; this.world = new World(this.level(this.i), { size: d.size, gear: d.gear, check, letters: this.found.slice(), shield: this.fell >= 5 }); this.stage.again(); this.hero.fresh = true; this.acc = 0; this.over = 0; this.dark = this.darkTo = 0; this.hud(); }
  hud() { const d = this.d, w = this.world; $('#hud .coins').textContent = d.coins; $('#hud .lives b').textContent = d.up; $('#touch .b-act').hidden = w.hero.gear !== 'mail'; [...document.querySelectorAll('#hud .got i')].forEach((e, i) => e.classList.toggle('on', !!w.got[i])); }
  /** the keys as the game's rules understand them. Up jumps too, where there is nothing else for it to do */
  hands4(w) {
    const r = this.input.read(), h = w.hero, o = { l: r.l, r: r.r, d: r.d, u: r.u, jump: r.jump, act: r.run }; if (r.u && !h.climb && this.input.used === 'keys') { const near = w.L.doors.some(D => D.to && Math.abs(h.y - D.y) < 0.6 && Math.abs(h.x - D.x - 0.75) < 1.1) || w.code(Math.floor(h.x), Math.floor(h.y + 0.5)) === 13 || w.L.pipes.some(p => p.dir === 'd' && p.to && Math.abs(h.x - p.x - 1) < 1); if (!near) o.jump = 1; }
    if (r.throw && !this.threw) this.want = true; this.threw = r.throw; if (this.want) { this.want = false; if (h.gear === 'mail') { h.pa = false; o.act = 1; } } return o;
  }
  playStep(dt) {
    const w = this.world, S = this.stage; if (!this.paused) { this.acc += Math.min(dt, 0.1); while (this.acc >= DT) { this.acc -= DT; S.keep(w); const was = w.hero.run; void was; w.step(this.hands4(w)); this.t0 += DT; for (const e of w.ev) this.heard(e, w); if (w.button > 0 && w.tick % (w.button < 3 ? 12 : 30) === 0) this.sound.say('tick', { low: w.tick % 60 === 0 }); if (this.mode !== 'play') return; } }
    this.dark += (this.darkTo - this.dark) * Math.min(1, dt * 13); this.gfx.f.dark.value = this.dark; S.dark = this.dark; S.frame(w, this.hero, this.paused ? 1 : this.acc / DT, this.paused ? 0 : dt); if (w.hero.state === 'dead' && !this.busy && w.hero.st > (w.hero.how === 'water' || w.hero.how === 'lava' || w.hero.how === 'void' ? 0.8 : 1.5)) this.again();
  }
  heard(e, w) {
    this.stage.on(e, w); const d = this.d, s = this.sound; s.say(e.t, e); switch (e.t) {
      case 'coin': case 'coinpop': d.coins++; if (d.coins >= 100) { d.coins -= 100; this.up(w); } this.hud(); break; case 'life': d.up++; this.hud(); break; case 'extra': for (let i = 0; i < 5; i++) { d.coins++; if (d.coins >= 100) { d.coins -= 100; this.up(w); } } this.hud(); break;
      case 'letter': { this.found[e.i] = true; this.hud(); const i = document.querySelectorAll('#hud .got i')[e.i]; i.classList.remove('new'); void i.offsetWidth; i.classList.add('new'); break; }
      case 'dark': this.darkTo = 1; break; case 'warp': this.dark = 1; this.darkTo = 0; break; case 'star': s.play(TUNE(w.L.n), { rate: 1.32 }); break; case 'staroff': s.play(TUNE(w.L.n), { rate: 1 }); break; case 'roar': s.play('king'); break; case 'die': s.play(null); break;
      case 'goal': this.stamped(w); break; case 'done': this.delivered(w); break;
    }
  }
  up(w) { this.d.up++; this.stage.fx.word(w.hero.x, w.hero.y + 1.8, '1UP', '#b9f07a'); this.sound.say('life'); }
  stamped(w) { this.tween(0.55, () => {}).then(() => this.stamp(w)); this.sound.play(null); }
  stamp(w) { const q = $('#stamp'); q.innerHTML = `Delivered<small>${esc(w.L.name)} · ${time(this.t0)}</small>`; q.classList.remove('on'); void q.offsetWidth; q.classList.add('on'); }
  /** he fell: a cap less, and back to the last post; with none left, back to the start of the level */
  async again() {
    this.busy = true; const w = this.world, d = this.d; let check = w.check; await this.wipe(0, 0.45); this.fell++; this.found = w.got.slice(); d.up--; d.size = 0; d.gear = ''; if (d.up <= 0) { d.up = LIVES; d.coins = 0; check = -1; this.found = [false, false, false]; this.fell = 0; const n = $('#name'); n.textContent = 'Return to sender'; n.classList.add('on'); this.sound.jingle([[7, 0.1, 0.2], [4, 0.35, 0.2], [0, 0.6, 0.6]], 'flute', 0.3); await this.tween(1.7, () => {}); n.classList.remove('on'); } if (check >= 0) d.size = 1; this.keep(); this.begin(check); this.step(0.001); this.busy = false; this.sound.play(TUNE(w.L.n)); await this.wipe(1);
  }
  async delivered(w) {
    if (this.busy) return; this.busy = true; const d = this.d, i = this.i, h = w.hero; d.size = h.size; d.gear = h.gear; const first = !d.best[i]; d.best[i] = Math.min(d.best[i] || 1e9, Math.round(this.t0 * 10) / 10); let m = d.got[i] | 0; w.got.forEach((g, k) => { if (g) m |= 1 << k; }); d.got[i] = m; const opens = d.open === i && i < LAST; if (opens) d.open = i + 1; this.keep();
    if (i === LAST) { d.end = 1; this.keep(); await this.ending(first); } await this.wipe(0); $('#stamp').classList.remove('on'); this.busy = false; await this.toMap(); if (opens) this.walk(1);
  }
  ending() {
    return new Promise(done => { const s = $('#sheet'), n = this.d.got.reduce((a, g) => a + [0, 1, 2].filter(k => g >> k & 1).length, 0); this.sound.play('map'); this.mode = 'end'; s.onclick = null; s.hidden = false; s.innerHTML = `<div class="paper letter"><i class="to">22</i><div class="words"><p style="animation-delay:1.1s">Happy birthday, my hedgehog.</p><p style="animation-delay:2.3s">There is cake.</p><p style="animation-delay:3.3s">Do come home.</p><p style="animation-delay:4.2s">Mum</p></div><p class="end">Letters found on the way: ${n} of ${LEVELS.length * 3}</p><button type="button" class="big">Back to the map</button></div>`; s.querySelector('button').onclick = () => { s.hidden = true; done(); }; });
  }

  /* ── a pause, and what can be set ── */
  pause() { if (this.mode !== 'play' || this.busy || this.paused) return; this.paused = true; this.hands(); this.sound.say('tap'); this.menu('Pause', [['Go on', () => this.resume()], ['Back to the last post', () => { this.resume(); if (this.world.hero.state === 'play') { this.d.up++; this.again(); } }], ['Leave for the map', () => { this.resume(); this.keep(); this.toMap(); }]]); }
  resume() { this.paused = false; $('#sheet').hidden = true; this.hands(); this.last = performance.now(); }
  settings() { this.menu('Settings', [['Close', () => { $('#sheet').hidden = true; }]]); }
  menu(title, acts) {
    const s = $('#sheet'), d = this.d, sw = [['snd', 'Sound'], ['mus', 'Music'], ['run', 'Always run']]; s.hidden = false; s.innerHTML = `<div class="paper" role="dialog" aria-label="${title}"><h2>${title}</h2><ul></ul></div>`; const ul = s.querySelector('ul'); s.onclick = e => { if (e.target === s) acts[0][1](); };
    for (const [t, f] of acts) { const li = document.createElement('li'); li.innerHTML = `<button type="button" class="row"><b>${t}</b></button>`; li.firstChild.onclick = () => { this.sound.say('tap'); f(); }; ul.append(li); }
    for (const [k, t] of sw) { const li = document.createElement('li'); li.innerHTML = `<button type="button" class="row" role="switch" aria-checked="${!!d[k]}"><b>${t}</b><i class="sw"></i></button>`; const b = li.firstChild; b.onclick = () => { d[k] = d[k] ? 0 : 1; b.setAttribute('aria-checked', !!d[k]); this.input.alwaysRun = !!d.run; this.sound.set(!!d.snd, !!d.mus); this.sound.say('tap'); this.keep(); }; ul.append(li); } if (this.input.used !== 'touch') ul.querySelector('button').focus();
  }
  press(p) {
    const s = $('#sheet'); if (!s.hidden) { if (p === 'back' || p === 'pause') { if (this.paused) this.resume(); else if (this.mode !== 'end' && (this.mode === 'title' || !this.save || this.save.current())) s.hidden = true; } else if (p === 'up' || p === 'down') { const l = [...s.querySelectorAll('button.row, .big')], i = l.indexOf(document.activeElement); if (l.length) l[(i + (p === 'down' ? 1 : -1) + l.length) % l.length].focus(); } else if (p === 'ok') { const a = document.activeElement; if (a && s.contains(a) && a.tagName === 'BUTTON') a.click(); else if (this.mode === 'end') s.querySelector('.big').click(); } return; }
    if (this.mode === 'title') { if (p === 'ok') this.start(); } else if (this.mode === 'map') { if (p === 'ok' && !this.go && this.input.used !== 'touch') this.enter(this.d.at); else if (p === 'up' && this.d.at >= 14) this.walk(1); else if (p === 'down' && this.d.at > 14) this.walk(-1); else if (p === 'pause') this.settings(); } else if (this.mode === 'play' && (p === 'pause' || (p === 'back' && this.input.used !== 'pad'))) this.pause();
  }

  /* ── every frame ── */
  step(dt) {
    for (const p of this.input.press()) this.press(p); for (const t of this.tw.slice()) { t.t += dt; const k = Math.min(1, t.t / t.s); t.f(k); if (k >= 1) { this.tw.splice(this.tw.indexOf(t), 1); t.done(); } }
    if (this.hold) return;
    if (this.mode === 'title') { this.acc += Math.min(dt, 0.1); const w = this.world; while (this.acc >= DT) { this.acc -= DT; this.stage.keep(w); if (w.hero.state === 'intro') w.step({}); else { while (this.dn <= 0 && this.di < DEMO.length) { this.dm = DEMO[this.di][0]; this.dn = DEMO[this.di++][1]; } this.dn--; const m = this.dn >= 0 ? this.dm : 0; w.step({ l: m & 1, r: m >> 1 & 1, u: m >> 2 & 1, d: m >> 3 & 1, jump: m >> 4 & 1, act: m >> 5 & 1 }); } for (const e of w.ev) this.stage.on(e, w); if (w.done || w.hero.state === 'dead' && w.hero.st > 1.4) { this.demo(); break; } } this.stage.frame(this.world, this.hero, this.acc / DT, dt); }
    else if (this.mode === 'map') this.mapStep(dt); else if (this.mode === 'play' || this.mode === 'end') { if (this.mode === 'end') this.stage.frame(this.world, this.hero, 1, dt); else this.playStep(dt); }
    if (this.mode === 'play' && this.gfx.f.wipe.value < 1) this.spot(); if (this.mode !== 'none') this.gfx.draw(this.stage.scene, dt);
  }
  run() { const f = now => { if (!window.__still) requestAnimationFrame(f); const ms = now - this.last; this.last = now; if (ms <= 0) return; this.input.gamepad(); if (this.gfx.pace(ms)) this.size(); this.step(Math.min(ms, 100) / 1000); }; this.last = performance.now(); if (!window.__still) requestAnimationFrame(f); }
}

(async () => {
  try { await Promise.all([document.fonts.load("80px Caprasimo"), document.fonts.load("600 16px 'Be Vietnam Pro'")]); } catch (e) { /* the page goes on with what faces it has */ }
  ENV.noise.value = makeNoise(); let app; try { app = window.__app = new App(); } catch (e) { $('#wait').innerHTML = '<span>This game needs WebGL 2.</span>'; console.error(e); return; }
  app.take(); $('#view').addEventListener('webglcontextlost', e => e.preventDefault()); $('#view').addEventListener('webglcontextrestored', () => location.reload()); // a phone that had to forget the picture starts the page again; what was done is kept
  await new Promise(r => setTimeout(r, 30)); app.run(); app.title(); while ($('#title').hidden || !$('#wait').classList.contains('off')) await new Promise(r => setTimeout(r, 20)); window.__ready = true;
})();
