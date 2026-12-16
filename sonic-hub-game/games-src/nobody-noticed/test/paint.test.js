/* The paint: colours come out as paints do, the difference is the published one, and advice helps. */
const assert = require('assert'), Paint = require('../src/00-paint.js'), all = Object.keys(Paint.TUBES), rk = Paint.rack(all);
const of = o => Paint.mix(rk, all.map(k => o[k] || 0)), lab = o => Paint.lab(of(o)), hue = c => (Math.atan2(c[2], c[1]) * 180 / Math.PI + 360) % 360;
let n = 0; const test = (name, f) => { f(); n++; };

test('CIEDE2000, against the published pairs (Sharma, Wu and Dalal)', () => {
  for (const [a, b, d] of [[[50, 2.6772, -79.7751], [50, 0, -82.7485], 2.0425], [[50, 2.5, 0], [73, 25, -18], 27.1492], [[2.0776, 0.0795, -1.135], [0.9033, -0.0636, -0.5514], 0.9082], [[50, -1, 2], [50, 0, 0], 2.3669], [[60.2574, -34.0099, 36.2677], [60.4626, -34.1751, 39.4387], 1.2644], [[90.8027, -2.0831, 1.441], [91.1528, -1.6435, 0.0447], 1.4441]]) { assert(Math.abs(Paint.apart(a, b) - d) < 0.0001, `${a} ${b}: ${Paint.apart(a, b)}`); assert(Math.abs(Paint.apart(b, a) - d) < 0.0001); }
});
test('paints mix as paints do', () => {
  const g = hue(lab({ yellow: 2, cerulean: 1 })); assert(g > 110 && g < 175, 'yellow and blue make a green, hue ' + g);
  const o = hue(lab({ yellow: 1, red: 1 })); assert(o > 35 && o < 75, 'yellow and red make an orange, hue ' + o); const v = hue(lab({ rose: 1, ultra: 1, white: 1 })); assert(v > 280 && v < 340, 'rose and ultramarine make a violet, hue ' + v);
  assert(lab({ red: 1, white: 1 })[0] > lab({ red: 1 })[0] + 8, 'white makes it paler'); assert(lab({ yellow: 4, black: 1 })[0] < lab({ yellow: 1 })[0] - 15, 'black makes it darker');
});
test('it is how much of each to the other that counts, not how much there is', () => { assert.strictEqual(Paint.hex(of({ red: 1, white: 3 })), Paint.hex(of({ red: 25, white: 75 }))); });
test('the match', () => { const c = of({ ochre: 1, white: 2 }); assert.strictEqual(Paint.match(c, c), 100); assert(Paint.match(of({ white: 1 }), of({ black: 1 })) < 25); let last = 101; for (const d of [0.5, 1, 2, 4, 8, 16, 32]) { const s = Paint.score(d); assert(s < last); last = s; } assert(Paint.score(2.3) > 94.5 && Paint.score(2.3) < 95.5, 'where most eyes stop seeing it is 95'); });
test('colours survive the way there and back', () => { for (const h of ['#000000', '#ffffff', '#3d709f', '#f4cf35', '#5e333c']) { assert.strictEqual(Paint.hex(Paint.fromHex(h)), h); const k = Paint.ok(Paint.fromHex(h)); assert.strictEqual(Paint.hex(Paint.fromOk(...k)), h); } });
test('a recipe found is one that works', () => { for (const want of [of({ white: 4, cerulean: 1, yellow: 0.4 }), of({ sienna: 2, ultra: 1 }), of({ rose: 1, ochre: 1, white: 6 })]) { const r = Paint.recipe(rk, want); assert(r.match > 98.5, 'only ' + r.match); assert(Math.abs(r.parts.reduce((a, b) => a + b, 0) - 1) < 1e-9); } });
test('taking the advice brings it nearer, until it is there', () => {
  const keys = ['white', 'yellow', 'ochre', 'cerulean', 'ultra'], few = Paint.rack(keys), want = Paint.fromHex('#3d709f'); let a = [1, 0, 0, 1, 0], m = Paint.match(Paint.mix(few, a), want);
  for (let i = 0; i < 14; i++) { const t = Paint.advice(few, a, want); if (!t) break; a[t.tube] += t.by * a.reduce((x, y) => x + y, 0); const q = Paint.match(Paint.mix(few, a), want); assert(q >= m - 0.11, `worse: ${m} → ${q}`); m = q; } assert(m >= 96, 'ends at ' + m);
});
test('what is said of a colour is what is wrong with it', () => { const want = of({ cerulean: 1, white: 2 }); assert.strictEqual(Paint.saidOf(want, want).length, 0); assert.strictEqual(Paint.saidOf(of({ cerulean: 1, white: 7 }), want)[0], 'pale'); assert.strictEqual(Paint.saidOf(of({ cerulean: 1, white: 2, black: 2 }), want)[0], 'dark'); const grey = of({ white: 6, black: 1 }); assert(Paint.saidOf(of({ white: 6, black: 1, red: 0.5 }), grey).includes('red')); assert(Paint.saidOf(of({ white: 6, black: 1, ultra: 0.6 }), grey).includes('blue')); });
console.log(`paint: ${n} tests pass`);
