/* A player with hands: looks about a second ahead, tries a handful of things in the head, does the best of them, and is a
   little late or early every time. How often it dies in a level is how hard the level is (tools/measure.mjs). */
import { World } from '../src/sim/world.js';
import { field } from './solver.mjs';
import { BELOW } from '../src/sim/const.js';

const rng = s => () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
const K = (r, l, j, a, d = 0, u = 0) => ({ r, l, jump: j, act: a, d, u });
const NONE = K(0, 0, 0, 0);

/** o: seed · slip: how many ticks a hand may be early or late · see: ticks looked ahead · tries: plans thought through */
export function play(L, o = {}) {
  const R = rng(o.seed || 1), goal = { x: L.box.x + 0.5, y: L.box.y - 0.5 }, F = o.F || field(L, goal, 8.6, 40), see = o.see || 66, tries = o.tries || 26, slip = o.slip ?? 3, every = 7, max = o.max || 200;
  const w0 = new World(L, { size: o.size ?? 0, check: o.check ?? -1, gear: o.gear || '' }); let w = w0; while (w.hero.state === 'intro') w.step(NONE);
  const far = q => { const p = q.hero; if (p.state === 'pipe' || p.state === 'door') return far.last - 1; const x = Math.max(0, Math.min(L.w - 1, Math.floor(p.x))); let best = 1e9; for (let y = Math.floor(p.y + 0.3), n = 0; n < (L.swim ? 1 : 5); y--, n++) { const v = y >= -BELOW && y < L.top ? F[L.at(x, y)] : 1e9; if (v < best) best = v; if (v > 1e8 && best < 1e8) break; } // the air under him, down to the floor
    return best > 1e8 ? 60 : best; };
  const king = q => q.foes.find(f => f.k === 'king' && !f.dead && f.awake);
  const plan = () => { const t = R(), run = R() < 0.72 ? 1 : 0, back = R() < 0.14, dir = back ? K(0, 1, 0, run) : K(1, 0, 0, run), a = Math.floor(R() * 26), len = R() < 0.3 ? 4 + Math.floor(R() * 8) : 14 + Math.floor(R() * 24), b = a + len + 6 + Math.floor(R() * 20), hold = R() < 0.18 ? Math.floor(R() * 30) : 99; if (t < 0.12) return () => dir; if (t < 0.2) return i => (i < a ? NONE : dir); if (t < 0.27) return () => NONE; if (t < 0.33) return i => (i < 3 ? K(0, 0, 0, 0, 1) : NONE); if (t < 0.38) return i => (i < 3 ? K(0, 0, 0, 0, 0, 1) : NONE); return i => { const j = i >= a && i < a + len ? 1 : i >= b && i < b + 16 && t > 0.8 ? 1 : 0; return i > a + hold ? { ...NONE, jump: j } : { ...dir, jump: j }; }; };
  // into a pipe or a door when the way leads through it
  const enter = () => { const h = w.hero; if (!h.ground) return null; for (const p of L.pipes) if (p.to && !p.shut && p.dir === 'u' && Math.abs(p.y - h.y) < 0.2 && Math.abs(p.x + 1 - h.x) < 2.4) return i => (Math.abs(p.x + 1 - w.hero.x) < 0.5 ? K(0, 0, 0, 0, 1) : p.x + 1 > w.hero.x ? K(1, 0, 0, 0) : K(0, 1, 0, 0)); for (const p of L.doors) if (p.to && Math.abs(p.y - h.y) < 0.2 && Math.abs(p.x + 0.75 - h.x) < 2.4) return i => (Math.abs(p.x + 0.75 - w.hero.x) < 0.5 ? (i % 6 < 3 ? K(0, 0, 0, 0, 0, 1) : NONE) : p.x + 0.75 > w.hero.x ? K(1, 0, 0, 0) : K(0, 1, 0, 0)); return null; };
  let cur = null, at = 0, keepScore = -1e9, best = far(w), stuckT = 0, hurts = 0; far.last = best;
  const val = (f, off) => {
    const c = w.clone(), b0 = far(w), k0 = king(w); let pen = 0, last = c.hero; const size = last.size, gear = last.gear, sh = last.shield;
    for (let i = 0; i < see; i++) { c.step(i + off < 0 ? NONE : f(i + off)); const h = c.hero; if (h.state === 'dead') { pen = 60 + (see - i) * 0.5; break; } if (h.state === 'goal') return 1000 - i; }
    const h = c.hero; if (h.size < size || (gear && !h.gear) || (sh && !h.shield)) pen += 9; if (h.state === 'dead') return -pen; const X = far(c); if (!h.ground && !h.climb && !h.swim && h.state === 'play') { let ok = false; for (let i = see; i < see + 80; i++) { c.step(i + off < 0 ? NONE : f(i + off)); if (c.hero.state === 'dead') break; if (c.hero.ground || c.hero.state !== 'play') { ok = true; break; } } if (!ok) pen += 40; } // whatever goes up has to have somewhere to come down
   
    const k = king(c); if (k0) { const d = Math.abs(h.x - (k ? k.x : h.x)); pen -= (k0.hp - (k ? k.hp : 0)) * 40; if (!k) pen -= 30; else if (k.st === 'dizzy') pen += d * 1.2; else pen += Math.max(0, 5.5 - d) * 2 + Math.max(0, d - 9); return -pen; }
    return (b0 - X) * 6 - pen + (c.coins - w.coins) * 0.12;
  };
  while (w.t < max) {
    if (w.hero.state === 'play') {
      if (w.tick % every === 0 || !cur) { let bs = cur ? val(cur, at) + 0.4 : -1e9, bf = cur, ba = at; const E = enter(); if (E) { const p = E(0), over = (p.d || p.u) ? 1 : 0; const spot = [...L.pipes.filter(q => q.to), ...L.doors.filter(q => q.to)].find(q => Math.abs(q.y - w.hero.y) < 0.2 && Math.abs(q.x + (q.dir ? 1 : 0.75) - w.hero.x) < 2.4), to = (spot.dir ? L.pipes : L.doors).find(q => q.id === spot.to), gain = far(w) - F[L.at(to.x, to.y)]; if (gain > 0.8 && gain < 90) { bs = 500 + over; bf = E; ba = 0; } } const C = []; for (let i = 0; i < tries; i++) { const f = plan(); C.push([val(f, 0), f]); } C.sort((p, q) => q[0] - p[0]);
        // what looks best is no good if it only works to the tick: the first few are thought through early and late as well
        for (const [v, f] of C.slice(0, 5)) { if (v <= bs) break; const u = v > 400 ? v : Math.min(v, val(f, Math.floor(slip * 0.6)), val(f, -Math.floor(slip * 1.4))); if (u > bs) { bs = u; bf = f; ba = 0; } } if (bf !== cur) { cur = bf; at = ba - Math.floor((R() * 2 - 0.6) * slip); } keepScore = bs; }
      const f = cur, m = at < 0 ? NONE : f(at); const was = w.hero.size; if (o.log) o.log.push(m); w.step(m); at++; if (w.hero.size < was) hurts++; if (o.each) o.each(w);
    } else { if (o.log) o.log.push(NONE); w.step(NONE); if (o.each) o.each(w); cur = null; }
    if (w.hero.state === 'dead') return { end: 'dead', how: w.hero.how, x: w.hero.x, y: w.hero.y, t: w.t, hurts, w }; if (w.hero.state === 'goal') return { end: 'goal', t: w.t, hurts, w, x: w.hero.x };
    const d = far(w); far.last = d; if (d < best - 0.4 || king(w)) { best = Math.min(best, d); stuckT = w.t; } else if (w.t - stuckT > (o.patience || 22)) return { end: 'stuck', x: w.hero.x, y: w.hero.y, t: w.t, hurts, w };
  }
  return { end: 'slow', x: w.hero.x, y: w.hero.y, t: w.t, hurts, w };
}
