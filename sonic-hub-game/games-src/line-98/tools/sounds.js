#!/usr/bin/env node
/* What the looks sound like, without anyone to hear it: plays the same few moves in each through game/src/65-sound.js,
   writes them down as <folder>/<look>.wav and says how loud they are (LUFS, by the ear's own weighting) and how high
   the loudest moment is. All looks should be about as loud as each other, and nothing should come near 1.

     node tools/sounds.js [folder, /tmp/line98-sounds if not given] */
const fs = require('fs'), path = require('path'), vm = require('vm'), R = 48000, OUT = process.argv[2] || '/tmp/line98-sounds', SRC = path.join(__dirname, '..', 'game', 'src');
const src = fs.readdirSync(SRC).filter(f => /^(00|15|50|56|58.|65)-/.test(f)).sort().map(f => fs.readFileSync(path.join(SRC, f), 'utf8')).join('\n');
const page = { Lines: require('../engine/rules.js'), Scene: { look: null }, View: { rim: { half: .12 } }, Clock: { wake() {} }, location: { search: '' }, URLSearchParams, crypto: globalThis.crypto, console, localStorage: { getItem: () => null, setItem() {} }, matchMedia: () => ({ matches: false }) }; page.document = {};
vm.runInNewContext(src + '\n;this.LOOKS = LOOKS; this.Sound = Sound;', page); const { LOOKS, Sound, Scene } = page;
Sound.ctx = { sampleRate: R, state: 'running', createBuffer: (c, n) => { const d = new Float32Array(n); return { getChannelData: () => d }; } };
let now = 0, mix = null; Sound.play = (buf, { gain = .2, wait = 0, rate = 1 } = {}) => { const d = buf.getChannelData(0), at = Math.floor((now + wait) * R), n = Math.floor(d.length / rate); for (let i = 0; i < n && at + i < mix.length; i++) { const p = i * rate, k = Math.floor(p), f = p - k; mix[at + i] += (d[k] * (1 - f) + (d[k + 1] || 0) * f) * gain; } };
/** loudness by ITU-R BS.1770: the ear's weighting, then blocks of 400 ms, those far below the rest left out */
function lufs(x) {
  const run = (x, [b0, b1, b2, a1, a2]) => { const y = new Float64Array(x.length); let x1 = 0, x2 = 0, y1 = 0, y2 = 0; for (let i = 0; i < x.length; i++) { const v = b0 * x[i] + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2; x2 = x1; x1 = x[i]; y2 = y1; y1 = v; y[i] = v; } return y; };
  const y = run(run(x, [1.53512485958697, -2.69169618940638, 1.19839281085285, -1.69065929318241, .73248077421585]), [1, -2, 1, -1.99004745483398, .99007225036621]), w = Math.floor(R * .4), blocks = [];
  for (let i = 0; i + w <= y.length; i += w >> 2) { let s = 0; for (let j = i; j < i + w; j++) s += y[j] * y[j]; blocks.push(s / w); }
  const L = p => -.691 + 10 * Math.log10(p), mean = l => l.reduce((a, b) => a + b, 0) / l.length, loud = blocks.filter(p => p > 0 && L(p) > -70), top = L(mean(loud)) - 10; return L(mean(loud.filter(p => L(p) > top)));
}
const wav = d => { const b = Buffer.alloc(44 + d.length * 2); b.write('RIFF', 0); b.writeUInt32LE(36 + d.length * 2, 4); b.write('WAVEfmt ', 8); b.writeUInt32LE(16, 16); b.writeUInt16LE(1, 20); b.writeUInt16LE(1, 22); b.writeUInt32LE(R, 24); b.writeUInt32LE(R * 2, 28); b.writeUInt16LE(2, 32); b.writeUInt16LE(16, 34); b.write('data', 36); b.writeUInt32LE(d.length * 2, 40); d.forEach((v, i) => b.writeInt16LE(Math.round(Math.max(-1, Math.min(1, v)) * 32767), 44 + i * 2)); return b; };
const SCENES = {
  move(t) { now = t; Sound.pick(4, 60); for (let i = 1; i < 8; i++) { now = t + .5 + i * .05; Sound.step(60 - i * (i < 4 ? 9 : 1) + (i > 3 ? -27 + 3 : 0), i, 8); } now = t + .95; Sound.land(4, 24); for (let i = 0; i < 3; i++) { now = t + 1.15; Sound.grow(i, 10 + i * 20); } },
  line(t) { for (let i = 0; i < 5; i++) { now = t + i * .06; Sound.taken(4, i, 5); } },
  no(t) { now = t; Sound.refuse(); },
};
fs.mkdirSync(OUT, { recursive: true });
for (const l of LOOKS) {
  Scene.look = l; const say = [], all = new Float32Array(R * 7); let at = 0;
  for (const [name, long] of [['move', 2.2], ['line', 2.2], ['no', .8]]) { mix = new Float32Array(R * long); SCENES[name](.05); const top = mix.reduce((m, v) => Math.max(m, Math.abs(v)), 0); say.push(`${name} ${lufs(mix).toFixed(1).padStart(6)} LUFS, top ${top.toFixed(2)}`); all.set(mix, at); at += mix.length; }
  fs.writeFileSync(path.join(OUT, l.key + '.wav'), wav(all)); console.log(l.key.padEnd(10), say.join('   '));
}
