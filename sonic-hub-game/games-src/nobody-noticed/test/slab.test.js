/* The slab: no paint is made or lost by the knife, stirring ends in one colour, and it is the colour of what was squeezed out. */
const assert = require('assert'); global.Paint = require('../src/00-paint.js'); const Slab = require('../src/10-slab.js');
let n = 0; const test = (name, f) => { f(); n++; }; const rk = Paint.rack(['white', 'yellow', 'red', 'cerulean']), near = (a, b, e, why) => assert(Math.abs(a - b) <= e, `${why}: ${a} and ${b}`);
const dab = (s, t, x, y, v) => { s.open(t, x, y); s.feed(v); s.shut(); }, sum = s => s.total().reduce((a, b) => a + b, 0);
const stir = (s, cx, cy, turns, r) => { s.down(cx + r, cy); for (let i = 0; i < turns * 30; i++) { const a = i / 30 * 6.283, q = r * (0.75 + 0.5 * Math.sin(a * 0.31)); s.move(cx + Math.cos(a) * q, cy + Math.sin(a) * q * 0.85); } s.up(); };

test('a tube gives about what is asked of it, and the slab knows how much lies there', () => { const s = new Slab(300, 190, rk); dab(s, 0, 150, 95, 800); near(sum(s), 800, 160, 'asked and given'); near(s.volume, sum(s), 1, 'what it counts and what is there'); });
test('a longer press gives more', () => { const a = new Slab(300, 190, rk), b = new Slab(300, 190, rk); dab(a, 1, 150, 95, 120); dab(b, 1, 150, 95, 1200); assert(sum(b) > sum(a) * 4); });
test('the knife neither makes nor loses paint', () => { const s = new Slab(300, 190, rk); dab(s, 0, 130, 90, 900); dab(s, 2, 170, 95, 400); dab(s, 3, 150, 120, 300); const was = s.total(); stir(s, 150, 100, 8, 34); s.total().forEach((v, t) => near(v, was[t], was[t] * 0.002 + 0.01, 'tube ' + t)); });
test('nor when it goes off the edge of the slab', () => { const s = new Slab(300, 190, rk); dab(s, 0, 40, 40, 900); const was = sum(s); s.down(60, 60); for (const [x, y] of [[10, 10], [-20, 30], [-40, 120], [60, 230], [310, 200], [150, 90]]) s.move(x, y); s.up(); near(sum(s), was, was * 0.002, 'what is left'); assert(s.H.every(v => v >= -1e-4)); });
test('stirred enough it is one colour, the colour of what was squeezed out', () => {
  const s = new Slab(300, 190, rk); dab(s, 0, 128, 88, 1500); dab(s, 1, 170, 90, 700); dab(s, 3, 148, 122, 700); const want = Paint.mix(rk, s.total()); stir(s, 148, 100, 1, 40); s.touch(0, 0, 299, 189); s.colour(); const rough = s.uneven(148, 100, 30); stir(s, 148, 100, 10, 42); s.touch(0, 0, 299, 189); s.colour();
  const u = s.under(148, 100, 20), got = Paint.mix(rk, u.amounts); assert(u.volume > 50); assert(s.uneven(148, 100, 24) < rough * 0.35, `streaks ${rough} → ${s.uneven(148, 100, 24)}`); assert(Paint.apart(Paint.lab(got), Paint.lab(want)) < 4, 'off by ' + Paint.apart(Paint.lab(got), Paint.lab(want)));
});
test('back is back, and the rag leaves nothing', () => { const s = new Slab(300, 190, rk); dab(s, 0, 150, 95, 500); const k = s.keep(), was = sum(s); stir(s, 150, 95, 2, 30); dab(s, 2, 100, 60, 300); s.back(k); near(sum(s), was, 1e-6, 'as it was'); s.wipe(150); assert(sum(s) < was); s.wipe(300); assert.strictEqual(sum(s), 0); assert.strictEqual(s.volume, 0); });
test('a new dab lands on the slab, clear of its edge, wherever the paint is', () => { const s = new Slab(300, 190, rk); for (let i = 0; i < 14; i++) { const p = s.room(i % 3 ? 20 : 290, 12); assert(p.x >= 20 && p.y >= 20 && p.x <= 280 && p.y <= 170, JSON.stringify(p)); dab(s, i % 4, p.x, p.y, 300); } });
console.log(`slab: ${n} tests pass`);
