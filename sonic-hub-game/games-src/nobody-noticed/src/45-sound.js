/* The sounds, all made here: paint coming out of a tube, the knife on the stone, a brush, steps on the parquet, the
   stamp. No music. */
const Sound = (() => {
  let ac = null, out = null, hush = null, on = true, scrape = null, last = {};
  function ready() {
    if (!on) return null;
    if (!ac) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; ac = new C(); out = ac.createGain(); out.gain.value = 0.5; out.connect(ac.destination); hush = ac.createBuffer(1, ac.sampleRate * 1.5, ac.sampleRate); const d = hush.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
    if (ac.state !== 'running') ac.resume().catch(() => {}); return ac;   // asleep, or on an iPhone 'interrupted': by a call, or the screen going dark
  }
  /** noise through a filter, shaped: from → to Hz over `len` seconds */
  function air(at, len, from, to, q, gain, type = 'bandpass') { const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = hush; s.loop = true; f.type = type; f.Q.value = q; f.frequency.setValueAtTime(from, at); f.frequency.exponentialRampToValueAtTime(to, at + len); g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(gain, at + Math.min(0.02, len * 0.2)); g.gain.exponentialRampToValueAtTime(0.0008, at + len); s.connect(f).connect(g).connect(out); s.start(at, Math.random()); s.stop(at + len + 0.02); }
  function tone(at, len, f0, f1, gain, type = 'sine') { const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f0, at); o.frequency.exponentialRampToValueAtTime(f1, at + len); g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(gain, at + 0.006); g.gain.exponentialRampToValueAtTime(0.0006, at + len); o.connect(g).connect(out); o.start(at); o.stop(at + len + 0.02); }
  const play = f => (...a) => { if (ready()) try { f(ac.currentTime + 0.005, ...a); } catch (e) { /* a sound is never worth stopping for */ } };
  return {
    wake: ready,
    set(v) { on = v; if (!v) this.still(); }, get on() { return on; },
    squeeze: play(t => { air(t, 0.16, 500, 240, 3, 0.5); tone(t, 0.12, 190, 90, 0.16); }),
    pour: play(t => { if (t - (last.pour || 0) < 0.11) return; last.pour = t; air(t, 0.13, 300 + Math.random() * 160, 190, 4, 0.26); }),
    /** the knife: louder and higher the faster it goes; called at every move, quiet by itself a moment later */
    knife(speed) {
      if (!ready()) return; if (!scrape) { const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = hush; s.loop = true; f.type = 'bandpass'; f.Q.value = 1.1; g.gain.value = 0; s.connect(f).connect(g).connect(out); s.start(); scrape = { s, f, g }; }
      const t = ac.currentTime, v = Math.min(1, speed / 900); scrape.f.frequency.setTargetAtTime(500 + v * 1500, t, 0.05); scrape.g.gain.cancelScheduledValues(t); scrape.g.gain.setTargetAtTime(0.02 + v * 0.13, t, 0.03); scrape.g.gain.setTargetAtTime(0, t + 0.07, 0.05);
    },
    still() { if (scrape) { try { scrape.s.stop(); } catch (e) { /* gone already */ } scrape = null; } },
    brush: play(t => { air(t, 0.2, 1500 + Math.random() * 500, 2600, 0.8, 0.16); }),
    wipe: play(t => { air(t, 0.5, 900, 2400, 0.7, 0.26); }),
    step: play((t, soft) => { const k = soft ? 0.45 : 1; tone(t, 0.07, 150, 62, 0.3 * k); air(t, 0.05, 900, 420, 1.2, 0.2 * k); }),
    stamp: play(t => { tone(t, 0.16, 130, 44, 0.8); air(t, 0.08, 700, 200, 0.9, 0.6); }),
    tap: play(t => { tone(t, 0.05, 520, 380, 0.1, 'triangle'); }),
    paper: play(t => { air(t, 0.16, 2400, 4200, 0.6, 0.12); }),
    hm: play((t, good) => { const n = good ? [523.25, 659.25, 783.99, 1046.5] : [392, 440]; n.forEach((f, i) => { tone(t + i * 0.085, 0.75, f, f * 0.999, 0.11); tone(t + i * 0.085, 0.4, f * 2.01, f * 2, 0.028); }); }),
    off: play(t => { tone(t, 0.16, 250, 200, 0.12, 'triangle'); tone(t + 0.14, 0.24, 208, 160, 0.12, 'triangle'); }),
  };
})();
