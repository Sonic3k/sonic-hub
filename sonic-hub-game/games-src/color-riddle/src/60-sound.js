/* The sounds, all made here: a brush in water and on paper, labels, pans in a tin, a pen. And the names of the paints,
   said aloud by the device where it can. */
const Sound = (() => {
  let ac = null, out = null, hush = null, on = true, run = 0, smearAt = -1, vol = 1;
  function ready() { if (!on) return null; if (!ac) { const C = window.AudioContext || window.webkitAudioContext; if (!C) return null; ac = new C(); out = ac.createGain(); out.gain.value = 0.9; const lid = ac.createDynamicsCompressor(); lid.threshold.value = -9; lid.ratio.value = 12; lid.attack.value = 0.002; lid.release.value = 0.12; out.connect(lid).connect(ac.destination); hush = ac.createBuffer(1, ac.sampleRate * 1.5, ac.sampleRate); const d = hush.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; } if (ac.state !== 'running') ac.resume().catch(() => {}); return ac; }
  function air(at, len, from, to, q, gain, type = 'bandpass', soft = 0.2) { const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain(); s.buffer = hush; s.loop = true; f.type = type; f.Q.value = q; f.frequency.setValueAtTime(from, at); f.frequency.exponentialRampToValueAtTime(to, at + len); g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(gain * vol, at + Math.min(0.09, len * soft)); g.gain.exponentialRampToValueAtTime(0.0008, at + len); s.connect(f).connect(g).connect(out); s.start(at, Math.random()); s.stop(at + len + 0.02); }
  function tone(at, len, f0, f1, gain, type = 'sine') { const o = ac.createOscillator(), g = ac.createGain(); o.type = type; o.frequency.setValueAtTime(f0, at); o.frequency.exponentialRampToValueAtTime(f1, at + len); g.gain.setValueAtTime(0, at); g.gain.linearRampToValueAtTime(gain * vol, at + 0.006); g.gain.exponentialRampToValueAtTime(0.0006, at + len); o.connect(g).connect(out); o.start(at); o.stop(at + len + 0.02); }
  /** loud: how much louder than written, so that a phone's small loudspeaker gives it too */
  const play = (f, loud = 1) => (...a) => { if (ready()) try { vol = loud; f(ac.currentTime + 0.005, ...a); } catch (e) { /* a sound is never worth stopping for */ } }, STEPS = [0, 2, 4, 7, 9, 12, 14, 16];
  let voice = null; function pickVoice() { try { const v = speechSynthesis.getVoices().filter(x => /^en[-_]/i.test(x.lang)); voice = v.find(x => /en[-_]GB/i.test(x.lang)) || v.find(x => /en[-_]US/i.test(x.lang)) || v[0] || null; } catch (e) { /* no voices here */ } }
  try { pickVoice(); speechSynthesis.addEventListener('voiceschanged', pickVoice); } catch (e) { /* nor anybody to say it */ }
  return {
    wake: ready, set(v) { on = v; if (!v) try { speechSynthesis.cancel(); } catch (e) { /* silent already */ } }, get on() { return on; }, streak(n) { run = n; },
    dip: play(t => { tone(t, 0.09, 620, 170, 0.22); air(t, 0.11, 900, 380, 1.4, 0.16, 'bandpass', 0.1); }, 1.5),
    stroke: play((t, s = 0.6) => { const n = 3; for (let i = 0; i < n; i++) air(t + s * i / n, s / n * 1.12, 1000 + i * 120, 2100 + i * 160, 0.7, 0.15, 'bandpass', 0.35); }, 2.6),
    peel: play(t => { air(t, 0.1, 2600, 6200, 1.1, 0.12); }, 2.8),
    stick: play(t => { tone(t, 0.07, 190, 90, 0.4); air(t, 0.035, 1800, 700, 0.8, 0.2, 'bandpass', 0.05); }),
    clack: play(t => { [0, 0.05, 0.1].forEach((d, i) => { tone(t + d, 0.035, 2300 - i * 160, 1500, 0.045, 'triangle'); air(t + d, 0.02, 3800, 2600, 2, 0.05, 'bandpass', 0.05); }); }, 3.4),
    drop: play(t => { tone(t, 0.1, 520, 1250, 0.2); tone(t + 0.07, 0.12, 900, 420, 0.07); }, 1.5),
    pen: play((t, s = 0.6) => { const n = Math.max(3, Math.round(s * 9)); for (let i = 0; i < n; i++) air(t + s * i / n, s / n * 0.9, 3300 + Math.random() * 900, 4300 + Math.random() * 900, 2.4, 0.05 + Math.random() * 0.03, 'bandpass', 0.3); }, 4.5),
    good: play(t => { const k = 523.25 * 2 ** (STEPS[Math.min(STEPS.length - 1, run)] / 12); tone(t, 0.5, k, k * 0.999, 0.15); tone(t, 0.2, k * 2, k * 2, 0.045); tone(t + 0.09, 0.7, k * 1.5, k * 1.498, 0.13); tone(t + 0.09, 0.25, k * 3, k * 3, 0.03); }, 1.5),
    bad: play(t => { tone(t, 0.16, 240, 196, 0.14, 'triangle'); tone(t + 0.13, 0.24, 196, 155, 0.14, 'triangle'); }, 1.6),
    tap: play(t => { tone(t, 0.05, 560, 400, 0.1, 'triangle'); }, 1.8), smear: play(t => { if (t - smearAt < 0.09) return; smearAt = t; air(t, 0.12, 800, 1300, 0.8, 0.06); }, 2.4),
    page: play(t => { air(t, 0.22, 1500, 4200, 0.6, 0.12, 'bandpass', 0.4); }, 2.4), done: play(t => { [0, 4, 7, 12].forEach((s, i) => { const f = 523.25 * 2 ** (s / 12); tone(t + i * 0.09, 0.9, f, f * 0.999, 0.11); tone(t + i * 0.09, 0.3, f * 2, f * 2, 0.03); }); }, 1.4),
    say(name) { if (!on) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(name.replace('Eau de Nil', 'Oh duh neel').replace('Puce', 'Pyooss')); if (voice) u.voice = voice; u.lang = voice ? voice.lang : 'en-GB'; u.rate = 0.85; speechSynthesis.speak(u); } catch (e) { /* then it is read */ } },
  };
})();
