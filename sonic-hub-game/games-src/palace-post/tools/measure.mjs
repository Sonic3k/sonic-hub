#!/usr/bin/env node
/* How hard is each level? A clumsy player goes through it a few times, starting again from the last post when it dies, as
   everybody does: node tools/measure.mjs [level …] [runs=4] [slip=4] */
import { LEVELS } from '../src/levels/index.js';
import { compile } from '../src/sim/compile.js';
import { play } from './bot.mjs';
const args = process.argv.slice(2), num = (k, d) => { const a = args.find(s => s.startsWith(k + '=')); return a ? +a.slice(k.length + 1) : d; }, want = args.filter(a => /^\d+$/.test(a)).map(Number), runs = num('runs', 4), slip = num('slip', 4), tries = num('tries', 12), out = [];
for (const src of LEVELS) {
  if (want.length && !want.includes(src.n)) continue; let deaths = 0, time = 0, done = 0, stuck = 0, hurts = 0; const where = {};
  for (let s = 0; s < runs; s++) { let check = -1, d = 0; for (;;) { const L = compile(src), r = play(L, { seed: src.n * 100 + s * 7 + d, check, slip, tries, size: check >= 0 ? 1 : 0, max: 120, patience: 16 }); time += r.t; hurts += r.hurts; if (r.end === 'goal') { done++; break; } if (r.end === 'dead') { deaths++; const k = Math.floor(r.x / 5) * 5; where[k] = (where[k] || 0) + 1; } else { stuck++; const k = 's' + Math.floor(r.x / 5) * 5; where[k] = (where[k] || 0) + 1; } check = r.w.check; if (++d > 25) break; } }
  const spots = Object.entries(where).sort((a, b) => b[1] - a[1]).slice(0, 6).map(([k, n]) => `${k}×${n}`).join(' ');
  console.log(`${String(src.n).padStart(2)} ${src.name.padEnd(18)} finished ${done}/${runs}  deaths ${(deaths / runs).toFixed(1)}  hurt ${(hurts / runs).toFixed(1)}  lost ${(stuck / runs).toFixed(1)}  ${(time / runs).toFixed(0)} s   ${spots}`); out.push([src.n, deaths / runs]);
}
