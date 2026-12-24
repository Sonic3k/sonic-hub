#!/usr/bin/env node
/* Has the first level played once by the bot and writes down what its hands did, for the first page to play back:
   node tools/demo.mjs [seed]. To be run again whenever the rules or level 1 change (npm test says when it is out of step). */
import fs from 'node:fs'; import { LEVELS } from '../src/levels/index.js'; import { compile } from '../src/sim/compile.js'; import { play } from './bot.mjs';
const L = compile(LEVELS[0]); let best = null; for (let s = +(process.argv[2] || 1); s < 60; s++) { const log = [], r = play(L, { seed: s, slip: 1, tries: 30, size: 1, log, max: 80 }); if (r.end !== 'goal' || r.hurts) continue; const v = r.w.coins * 1.2 + r.w.got.filter(Boolean).length * 25 - r.t * 0.3; if (!best || v > best.v) best = { v, log, s, r }; if (s > 25 && best) break; }
const out = []; for (const m of best.log) { const q = m.l | m.r << 1 | m.u << 2 | m.d << 3 | m.jump << 4 | m.act << 5; if (out.length && out[out.length - 1][0] === q) out[out.length - 1][1]++; else out.push([q, 1]); }
fs.writeFileSync(new URL('../src/app/demo.js', import.meta.url), `/* written by tools/demo.mjs: [keys, ticks] … */\nexport const DEMO = ${JSON.stringify(out)};\n`); console.log(`seed ${best.s}: ${best.r.t.toFixed(1)} s, ${best.r.w.coins} coins, ${out.length} changes`);
