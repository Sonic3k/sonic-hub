#!/usr/bin/env node
/* How hard is each level? A player with slow hands (a fifth of a second early or late) and few ideas goes through it
   several times, starting again from the last post when it dies, as everybody does:

     node tools/measure.mjs [level …] [runs=8] [slip=12] [tries=5]

   The number at the front is its deaths in a run, with half a death for every knock and a third for every time it stood
   waiting so long that it had to be started again. Behind it, where (every five squares): 60×3 fell, 60:pot×3 met
   somebody, s60×3 gave up waiting. */
import { LEVELS } from '../src/levels/index.js';
import { compile } from '../src/sim/compile.js';
import { play } from './bot.mjs';
const args = process.argv.slice(2), num = (k, d) => { const a = args.find(s => s.startsWith(k + '=')); return a ? +a.slice(k.length + 1) : d; }, want = args.filter(a => /^\d+$/.test(a)).map(Number), runs = num('runs', 8), slip = num('slip', 12), tries = num('tries', 5), first = num('first', 0), out = [];
for (const src of LEVELS) {
  if (want.length && !want.includes(src.n)) continue; let deaths = 0, time = 0, done = 0, stuck = 0, hurts = 0; const where = {};
  for (let s = first; s < first + runs; s++) { let check = -1, d = 0, lost = 0; for (;;) { const L = compile(src), r = play(L, { seed: src.n * 100 + s * 7 + d, check, slip, tries, size: check >= 0 ? 1 : 0, max: 120, patience: 16 }); time += r.t; hurts += r.hurts; if (r.end === 'goal') { done++; break; } if (r.end === 'dead') { deaths++; const k = Math.floor(r.x / 5) * 5 + (['water', 'lava', 'void'].includes(r.how) ? '' : ':' + r.how); where[k] = (where[k] || 0) + 1; } else { stuck++; lost++; const k = 's' + Math.floor(r.x / 5) * 5; where[k] = (where[k] || 0) + 1; } check = r.w.check; if (++d > 25 || lost > 5) break; } }
  const spots = Object.entries(where).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([k, n]) => `${k}×${n}`).join(' ');
  console.log(`${String(src.n).padStart(2)} ${src.name.padEnd(18)} ${((deaths + hurts / 2 + stuck / 3) / runs).toFixed(1).padStart(4)}   finished ${done}/${runs}  deaths ${(deaths / runs).toFixed(1)}  hurt ${(hurts / runs).toFixed(1)}  lost ${(stuck / runs).toFixed(1)}  ${(time / runs).toFixed(0)} s   ${spots}`); out.push([src.n, deaths / runs]);
}
