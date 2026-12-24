#!/usr/bin/env node
/* Plays every level to its end (or: node tools/solve.mjs 3 7), and says where it got stuck when it did. A level is first
   tried in one go; if that takes too long, post by post, as somebody who falls a lot would do it. Whoever stands in front of
   the last box cannot be planned round: the other player, bot.mjs, sees to him. */
import { LEVELS } from '../src/levels/index.js';
import { compile } from '../src/sim/compile.js';
import { solve, replay } from './solver.mjs';
import { play } from './bot.mjs';
const want = process.argv.slice(2).filter(a => /^\d+$/.test(a)).map(Number); let bad = 0;
const hard = (L, o = {}) => { let r = solve(L, { limit: 15000, plain: true, ...o }); for (const timed of [false, true]) if (!r.ok) r = solve(L, { limit: 45000, far: 40, timed, ...o }); return r; };   // with an eye on when the lifts come by, or without
for (const src of LEVELS) {
  if (want.length && !want.includes(src.n)) continue; const L = compile(src), t0 = Date.now(), king = L.ents.some(e => e.k === 'king'), say = t => console.log(`${String(src.n).padStart(2)} ${src.name.padEnd(18)} ${t}  ${Math.round((Date.now() - t0) / 1000)} s of thinking`);
  const r = king ? { ok: false } : hard(L); if (r.ok) { const again = replay(L, r.path).hero.state === 'goal'; if (!again) bad++; say(`${r.time.toFixed(1)} s, ${r.world.coins} coins${again ? '' : ', but it did not play back the same'}`); continue; }
  const stops = [...L.checks.map(c => ({ x: c.x, y: c.y })), null]; let t = 0, stuck = null;
  for (let i = 0; i < stops.length && !stuck; i++) { const o = i ? { check: i - 1, size: 1 } : {}; if (!stops[i] && king) { let q = null; for (let s = 1; s < 9 && !(q && q.end === 'goal'); s++) q = play(compile(src), { seed: s, slip: 2, ...o, max: 120, patience: 60 }); if (q.end === 'goal') t += q.t; else stuck = `at the last post, ${q.end} at ${q.x.toFixed(0)}`; continue; } const q = hard(compile(src), stops[i] ? { ...o, goal: stops[i] } : o); if (q.ok) t += q.time; else stuck = `after ${i ? 'post ' + i : 'the start'}, best ${JSON.stringify(q.best)}`; }
  if (stuck) bad++; say(stuck ? 'STUCK ' + stuck : `${t.toFixed(1)} s, post by post`);
}
process.exitCode = bad ? 1 : 0;
