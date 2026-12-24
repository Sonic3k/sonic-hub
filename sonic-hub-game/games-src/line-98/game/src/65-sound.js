/* Sound. Nothing is played from a file: every note is worked out from what the balls are made of, as the way a thing of
   that kind rings (its partials, how long each lasts, the knock it starts with), once, and kept.

   A ball on its way plays its way: each square has a note, higher to the right and to the top, so every move is a run of
   its own and lands on the note of the ball's colour. */
const Sound = {
  on: Local.get('line-98.sound', true), ctx: null, out: null, kept: new Map(),
  wake() {
    if (LAB || !this.on) return;
    if (!this.ctx) {
      const A = window.AudioContext || window.webkitAudioContext; if (!A) return;
      const c = this.ctx = new A(), lim = c.createDynamicsCompressor(); lim.threshold.value = -14; lim.ratio.value = 6; lim.attack.value = .004; lim.release.value = .16;
      this.out = c.createGain(); this.out.gain.value = .9; this.out.connect(lim); lim.connect(c.destination);
      const n = Math.floor(c.sampleRate * 1.5), ir = c.createBuffer(2, n, c.sampleRate); for (let ch = 0; ch < 2; ch++) { const d = ir.getChannelData(ch); let low = 0; for (let i = 0; i < n; i++) { low += ((Math.random() * 2 - 1) - low) * .42; d[i] = low * Math.pow(1 - i / n, 3.4); } }
      const room = c.createConvolver(); room.buffer = ir; this.room = c.createGain(); this.room.gain.value = .5; this.room.connect(room); room.connect(this.out);
    }
    if (this.ctx.state !== 'running') { this.woken = performance.now(); this.ctx.resume().catch(() => {}); }
    if (!this.kept.size) this.ahead();
  },
  toggle(v = !this.on) { this.on = v; Local.set('line-98.sound', v); if (v) { this.wake(); this.tap(); } else if (this.ctx) this.ctx.suspend(); return v; },
  get voice() { return Scene.look.voice; },

  /** a sound as samples: partials [times the note, how loud, how long (s)], a knock of noise, how far the note bends as it starts */
  ring(hz, { parts, knock, bend = 0, attack = .002, long = 1.4 }) {
    const c = this.ctx, R = c.sampleRate, last = Math.max(...parts.map(p => p[2])) * 5, n = Math.floor(R * Math.min(long, Math.max(.12, last))), buf = c.createBuffer(1, n, R), d = buf.getChannelData(0);
    for (const [k, amp, dies] of parts) {
      const f = hz * k; if (f > R * .45) continue; const fall = Math.exp(-1 / (dies * R));
      const w = TAU * f / R, k1 = 2 * fall * Math.cos(w), k2 = fall * fall, m = bend ? Math.min(n, Math.floor(R * .25)) : 1, ebb = Math.exp(-28 / R); let ph = 0, a = amp, off = bend;
      for (let i = 0; i < m; i++) { if (i) ph += w * (1 + off); d[i] += Math.sin(ph) * a; a *= fall; off *= ebb; }          // as long as it still bends
      let y2 = Math.sin(ph) * a / fall, y1 = Math.sin(ph + w) * a; for (let i = m; i < n; i++) { d[i] += y1; const y = k1 * y1 - k2 * y2; y2 = y1; y1 = y; }       // then a swing that dies away, each value from the two before it
    }
    if (knock) { const [amp, hz2, dies] = knock; let low = 0, high = 0; const g = clamp(hz2 / R * 3, .02, .95), fall = Math.exp(-1 / (dies * R)); let a = amp; for (let i = 0; i < n && a > .0005; i++) { const w = Math.random() * 2 - 1; low += (w - low) * g; high += (low - high) * g * .5; d[i] += (low - high) * a * 2; a *= fall; } }
    const up = Math.max(1, attack * R), end = Math.floor(R * .02); for (let i = 0; i < up; i++) d[i] *= i / up; for (let i = 0; i < end; i++) d[n - 1 - i] *= i / end;
    return buf;
  },
  get(key, hz, how) { const k = Scene.look.key + ':' + key; if (!this.kept.has(k)) this.kept.set(k, this.ring(hz, how)); return this.kept.get(k); },
  play(buf, { gain = .2, wait = 0, rate = 1, wet = this.voice.wet || .2, pan = 0 } = {}) {
    const c = this.ctx, s = c.createBufferSource(), g = c.createGain(); s.buffer = buf; s.playbackRate.value = rate; g.gain.value = gain; s.connect(g); let end = g;
    if (pan && c.createStereoPanner) { end = c.createStereoPanner(); end.pan.value = pan; g.connect(end); }
    end.connect(this.out); const w = c.createGain(); w.gain.value = wet; end.connect(w); w.connect(this.room); s.start(c.currentTime + wait);
  },
  /** what is asked for while the sound is still off is not kept for later, but for what a touch that turns it on asks for itself */
  get ready() { return this.on && this.ctx && (this.ctx.state === 'running' || performance.now() - this.woken < 300) && !LAB; },
  /** The sounds of the look worked out one by one between the pictures, so that none has to be in the middle of a move; those of the look before are let go of. */
  ahead() {
    const l = Scene.look, v = l.voice, list = [...Object.keys(v).filter(k => v[k].hz).map(k => () => this.get(k, v[k].hz, v[k])), ...Array.from({ length: 20 }, (_, n) => () => this.get('n' + n, this.hz(n), v.note))];
    for (const k of [...this.kept.keys()]) if (!k.startsWith(l.key + ':')) this.kept.delete(k);
    const next = () => { if (Scene.look !== l || !list.length) return; list.shift()(); setTimeout(next, 24); }; if (this.ctx && !LAB) next();
  },
  /** step n of the look's scale */
  hz(n) { const v = this.voice, S = v.scale || [0, 2, 4, 7, 9], o = Math.floor(n / S.length); return v.root * Math.pow(2, o + S[n - o * S.length] / 12); },
  /** gain: how loud among the notes of a look; the look says how loud all of them are (loud) */
  note(n, o = {}) { if (!this.ready) return; this.play(this.get('n' + n, this.hz(n), this.voice.note), Object.assign({}, o, { gain: (o.gain || .2) * (this.voice.loud || 1) })); },
  /** part: how much of the sound's own loudness */
  hit(name, o = {}) { if (!this.ready) return; const h = this.voice[name]; if (!h) return; this.play(this.get(name, h.hz, h), Object.assign({ rate: .96 + Math.random() * .08 }, o, { gain: h.gain * (o.part || 1) })); },

  side: at => ((at % N) - 4) / 10,
  /** the note of a square, and of a colour */
  square: at => Math.round(((at % N) + (N - 1 - Math.floor(at / N))) / 16 * 9),
  colour: c => [2, 3, 4, 5, 6, 7, 8][c],
  pick(c, at) { this.hit('touch', { pan: this.side(at) }); this.note(this.colour(c), { gain: .09, pan: this.side(at) }); },
  step(at, i, n) { this.note(this.square(at), { gain: .034 + .02 * i / n, pan: this.side(at) }); },
  land(c, at) { this.hit('land', { pan: this.side(at) }); this.note(this.colour(c), { gain: .13, pan: this.side(at) }); },
  refuse() { this.hit('no'); },
  grow(i, at) { this.hit('touch', { part: .5, rate: 1.2 + i * .12, wait: i * .045, pan: this.side(at) }); },
  /** ball i of n of a line is laid down */
  taken(c, i, n) { this.note([0, 2, 4, 5, 7, 9, 10, 12, 14, 15, 17, 19][Math.min(11, i)], { gain: .16 + .012 * i, wet: .5 }); this.hit('touch', { part: .7, rate: 1 + i * .05 }); if (i === n - 1) this.note([5, 7, 9, 10, 12][Math.min(4, Math.max(0, n - 5))], { gain: .11, wait: .09, wet: .8 }); },
  best() { [5, 7, 9, 10, 12, 14].forEach((n, i) => this.note(n, { gain: .16, wait: i * .085, wet: .9 })); },
  over() { [9, 7, 5, 4, 2, 0].forEach((n, i) => this.note(n, { gain: .11, wait: i * .13, wet: .9 })); },
  tap() { this.hit('touch', { part: .8 }); },
  turn() { this.hit('land', { part: .7, rate: .8, wait: .16 }); },
  change() { [0, 2, 4, 5, 7, 9].forEach((n, i) => this.note(n + 2, { gain: .07, wait: i * .05, wet: .9 })); },
};
