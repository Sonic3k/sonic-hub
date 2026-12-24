/* The rules, tried out on small pieces of ground made for it. */
import test from 'node:test'; import assert from 'node:assert/strict';
import { compile } from '../src/sim/compile.js'; import { World } from '../src/sim/world.js'; import { T } from '../src/sim/const.js';

const keys = (s = '') => ({ l: s.includes('l') ? 1 : 0, r: s.includes('r') ? 1 : 0, u: s.includes('u') ? 1 : 0, d: s.includes('d') ? 1 : 0, jump: s.includes('j') ? 1 : 0, act: s.includes('x') ? 1 : 0 });
const ground = (lines, o = {}) => compile({ n: 1, name: 'a piece of ground', theme: 'coast', ...o, strips: [`width 60\nstart 3 0 stand\nbox 2 57 4\n${lines}`] });
/** a world with him standing at x (and y) */
const stand = (lines, x, y = 0, o = {}) => { const w = new World(ground(lines, o.L), o); while (w.hero.state === 'intro') w.step(keys()); w.hero.x = x; w.hero.y = y; w.begun = true; if (!y) for (let i = 0; i < 6; i++) w.step(keys()); w.ev = []; return w; };
/** the same keys for n ticks, or until f says enough; everything that happened on the way */
const go = (w, s, n, f = () => false) => { const said = []; for (let i = 0; i < n; i++) { w.step(keys(s)); for (const e of w.ev) said.push(e.t); if (f(w)) break; } return said; };

test('a jump from standing gets him up four squares, a running one five', () => {
  const up = (h, run) => { const w = stand(`g 0 60 0\nw 20 40 0 ${h}`, run ? 8 : 18.9); if (run) go(w, 'rx', 300, q => q.hero.x > 17.6); go(w, run ? 'rxj' : 'rj', 60); return w.hero.x > 20 && w.hero.y >= h - 0.01; };
  assert(up(4, false)); assert(!up(5, false)); assert(up(5, true)); assert(!up(6, true));
});
test('letting go of the key early makes a smaller jump', () => { const top = n => { const w = stand('g 0 60 0', 10); let y = 0; for (let i = 0; i < 60; i++) { w.step(keys(i < n ? 'j' : '')); y = Math.max(y, w.hero.y); } return y; }; assert(top(3) < 2.2, `${top(3)}`); assert(top(40) > 4); });
test('a parcel gives up what is in it once, from below', () => { const w = stand('g 0 60 0\nb 10 3 ?', 10.5), said = go(w, 'j', 40); assert(said.includes('coinpop')); assert.equal(w.coins, 1); assert.equal(w.code(10, 3), T.USED); go(w, '', 40); go(w, 'j', 40); assert.equal(w.coins, 1); });
test('a parcel with something good in it: small, he grows; grown, he gets paper planes', () => { for (const size of [0, 1]) { const w = stand('g 0 60 0\nw 14 15 0 1\nb 10 3 M', 10.5, 0, { size }); go(w, 'j', 45); if (size) { w.hero.y = 4; go(w, '', 20); } else go(w, 'r', 300, q => q.hero.size); // the bun comes after him, the planes wait on the parcel
     assert.equal(w.hero.size, 1); assert.equal(w.hero.gear, size ? 'mail' : ''); } });
test('bricks give way to somebody grown, and only jump when he is small', () => { for (const size of [0, 1]) { const w = stand('g 0 60 0\nb 10 3 B', 10.5, 0, { size }), said = go(w, 'j', 40); assert.equal(said.includes('break'), !!size); assert.equal(w.code(10, 3), size ? T.NONE : T.BRICK); } });
test('a flowerpot: jumped on it is done for; walked into, it costs him his size, and then the level', () => {
  let w = stand('g 0 60 0\ne pot 14 0', 13.8, 2.5); let said = go(w, '', 60, q => q.hero.vy > 6); assert(said.includes('stomp')); assert(w.foes.every(f => f.dead || f.gone));
  w = stand('g 0 60 0\ne pot 14 0', 11, 0, { size: 1 }); said = go(w, 'r', 60, q => !q.hero.size); assert(said.includes('hurt')); assert.equal(w.hero.state, 'play'); assert(w.hero.inv > 1);
  w = stand('g 0 60 0\ne pot 14 0', 11); go(w, 'r', 60, q => q.hero.state === 'dead'); assert.equal(w.hero.state, 'dead');
});
test('a shield takes one knock, a star takes everybody', () => {
  let w = stand('g 0 60 0\ne pot 14 0', 11, 0, { shield: true }); go(w, 'r', 60, q => !q.hero.shield); assert.equal(w.hero.state, 'play'); assert(!w.hero.shield);
  w = stand('g 0 60 0\ne pot 14 0\ne thorn 18 0', 11); w.hero.star = 8; go(w, 'rx', 120); assert.equal(w.hero.state, 'play'); assert(w.foes.every(f => f.dead || f.gone));
});
test('nobody can be stood on who wears thorns', () => { const w = stand('g 0 60 0\ne thorn 14 0', 13.9, 2.5, { size: 1 }); go(w, '', 60, q => !q.hero.size); assert.equal(w.hero.size, 0); });
test('a fragile parcel shakes, falls from under him, and is back after a while', () => { const w = stand('g 0 8 0\ng 14 60 0\nb 10 2 !', 10.5, 3), said = go(w, '', 200, q => q.code(10, 2) === T.NONE); assert(said.includes('shake')); assert.equal(w.code(10, 2), T.NONE); w.hero.x = 16; w.hero.y = 0; w.hero.vy = 0; go(w, '', 900, q => q.code(10, 2) === T.FRAGILE); assert.equal(w.code(10, 2), T.FRAGILE); });
test('the P button turns bricks into coins, and back when its time is up', () => { const w = stand('g 0 60 0\nb 10 0 P\nb 20 5 BB', 10.5, 3), said = go(w, '', 60, q => q.button > 0); assert(said.includes('button')); assert.equal(w.code(20, 5), T.COIN); go(w, '', 700, q => q.button <= 0); assert.equal(w.code(20, 5), T.BRICK); });
test('with a leaf he comes down slowly for as long as the key is held', () => { const fall = gear => { const w = stand('g 0 60 0\nw 0 6 0 12', 4, 12, { size: 1, gear }); go(w, 'r', 60, q => q.hero.x > 7); let n = 0; go(w, 'rj', 400, q => { n++; return q.hero.ground; }); return n; }; assert(fall('leaf') > fall('') * 2, `${fall('leaf')} ticks against ${fall('')}`); });
test('a bouncer throws him higher when the key is held', () => { const top = s => { const w = stand('g 0 60 0\nb 10 0 N', 10.5, 3); let y = 0; go(w, '', 60, q => q.hero.vy > 5); go(w, s, 60, q => { y = Math.max(y, q.hero.y); return false; }); return y; }; assert(top('j') > top('') + 2, `${top('j')} against ${top('')}`); });
test('a pipe and a door lead to their other ends', () => {
  let w = stand('g 0 60 0\npipe a 10 2 to=b\npipe b 40 2 shut=1', 11, 2); go(w, 'd', 200, q => q.hero.state === 'play' && q.hero.x > 30); assert(Math.abs(w.hero.x - 41) < 0.2, `${w.hero.x}`);
  w = stand('g 0 60 0\ndoor a 10 0 to=b\ndoor b 40 0 to=a', 10.75); go(w, 'u', 200, q => q.hero.state === 'play' && q.hero.x > 30); assert(Math.abs(w.hero.x - 40.75) < 0.2, `${w.hero.x}`);
});
test('a ceiling stops a rising block and he can walk off it; a lift goes on without him; what sinks comes to rest on the floor', () => {
  for (const size of [0, 1]) { const w = stand('g 0 60 0\nb 19 5 ###\nup 20 0', 20.5, 1, { size }), h = w.hero; go(w, '', 200); assert(h.y > 2.5 && h.y + h.h <= 5, `${h.y}`); go(w, 'r', 50); assert(h.x > 22 && h.y < 0.1, `${h.x}, ${h.y}`); }
  const w = stand('g 0 8 0\ng 20 60 0\nb 9 7 ####\nlift 10 -4 14 v=2 n=1', 3), p = w.plats[0], h = w.hero; go(w, '', 900, q => q.plats[0].y > 0.4 && q.plats[0].y < 0.8); h.x = 11; h.y = p.y; h.vy = 0; let top = 0; go(w, '', 260, q => { top = Math.max(top, q.hero.y + q.hero.h); return q.hero.state !== 'play'; }); assert(top > 6 && top <= 7, `${top}`); assert(h.y < 5, `${h.y}`);
  const q = stand('g 0 60 0\nb 20 0 #\ndown 20 4', 20.5, 5); go(q, '', 200); assert.equal(q.hero.y, 2); assert.equal(q.plats[0].y, 2);
});
test('a lift carries him, and a house painted upside down sinks under him', () => { const w = stand('g 0 8 0\ng 20 60 0\nlift 10 -4 14 v=2 n=1', 3); const p = w.plats[0]; go(w, '', 900, q => q.plats[0].y > 0.4 && q.plats[0].y < 0.8); w.hero.x = 11; w.hero.y = p.y; w.hero.vy = 0; const y = w.hero.y; go(w, '', 60); assert(w.hero.y > y + 1.6 && w.hero.y < y + 2.4, `${w.hero.y - y}`); });
test('water, lava and nothing at all are the end of him', () => { for (const fluid of ['water', 'lava', 'void']) { const w = stand('g 0 8 0\ng 20 60 0', 12, 3, { L: { fluid } }); go(w, '', 120, q => q.hero.state === 'dead'); assert.equal(w.hero.state, 'dead'); } });
test('nobody stirs before he does', () => { const w = new World(ground('g 0 60 0\ne pot 14 0'), {}); go(w, '', 200); const x = w.foes[0].x; go(w, '', 100); assert(w.foes[0].awake); assert.equal(w.foes[0].x, x); go(w, 'r', 30); assert(w.foes[0].x < x); });
test('the box ends the level, but the last one not while its keeper is up', () => {
  const w = stand('g 0 60 0', 57.5); go(w, 'j', 40, q => q.hero.state === 'goal'); assert.equal(w.hero.state, 'goal');
  const k = stand('g 0 60 0\ne king 30 0', 57.5); go(k, 'j', 40); assert.equal(k.hero.state, 'play'); for (const f of k.foes) f.dead = true; go(k, '', 40); go(k, 'j', 40, q => q.hero.state === 'goal'); assert.equal(k.hero.state, 'goal');
});
test('the same keys make the same level twice', () => { const L = ground('g 0 60 0\ne pot 14 0\ne tort 20 0\nb 16 3 ?B?\nlift 30 -2 9 v=2 n=2'), play = () => { const w = new World(L, {}); for (let i = 0; i < 700; i++) w.step(keys(['rx', 'rxj', 'r', 'l', 'rj'][(i * 7 >> 6) % 5])); return JSON.stringify([w.hero, w.foes, w.coins]); }; assert.equal(play(), play()); });
