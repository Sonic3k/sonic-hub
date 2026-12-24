#!/usr/bin/env node
/* Plays every level to its end (or: node tools/solve.mjs 3 7), and says where it got stuck when it did. */
import { LEVELS } from '../src/levels/index.js';
import { compile } from '../src/sim/compile.js';
import { solve, replay } from './solver.mjs';
const args = process.argv.slice(2), want = args.filter(a => /^\d+$/.test(a)).map(Number), from = args.find(a => a.startsWith('at=')), lim = args.find(a => a.startsWith('n=')); let bad = 0;
for (const src of LEVELS) {
  if (want.length && !want.includes(src.n)) continue; const L = compile(src); if (from) { const [x, y] = from.slice(3).split(',').map(Number); L.start = { x, y: y || 0, how: 'stand' }; }
  const t0 = Date.now(); let r = solve(L, { limit: 15000, plain: true }); for (const timed of [false, true]) if (!r.ok) r = solve(L, { limit: 60000, far: 40, timed });   // with an eye on when the lifts come by, or without if (!r.ok) r = solve(L, { limit: lim ? +lim.slice(2) : 120000 });
  if (r.ok) { const w = replay(L, r.path), again = w.hero.state === 'goal'; console.log(`${String(src.n).padStart(2)} ${src.name.padEnd(20)} ${r.time.toFixed(1)} s, coins ${r.world.coins}, looked at ${r.n} moments, ${r.deaths} ends${again ? '' : '  (did not play back the same)'}  ${Date.now() - t0} ms`); }
  else { bad++; console.log(`${String(src.n).padStart(2)} ${src.name.padEnd(20)} STUCK, best ${JSON.stringify(r.best)} after ${r.n} moments, ${Date.now() - t0} ms`); }
}
process.exitCode = bad ? 1 : 0;
