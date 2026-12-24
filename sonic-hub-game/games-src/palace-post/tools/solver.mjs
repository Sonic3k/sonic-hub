/* Finds a way through a level by playing it: the game's own rules, looked ahead a few ticks at a time (weighted A*).
   What it returns is a list of [ticks, input], which tools/solve.mjs plays back from the start to be sure. */
import { World } from '../src/sim/world.js';
import { zoneAt } from '../src/sim/hero.js';

const I = (r, l, jump, act, d = 0, u = 0) => ({ r, l, jump, act, d, u });
const MOVES = [I(1, 0, 0, 1), I(1, 0, 1, 1), I(1, 0, 1, 0), I(1, 0, 0, 0), I(0, 0, 1, 0), I(0, 1, 1, 0), I(0, 1, 0, 0), I(0, 0, 0, 0)];
const DOWN = I(0, 0, 0, 0, 1, 0), UP = I(0, 0, 0, 0, 0, 1), RUNL = I(0, 1, 1, 1);

class Heap { constructor() { this.a = []; } push(n) { const a = this.a; let i = a.length; a.push(n); while (i > 0) { const p = (i - 1) >> 1; if (a[p].f <= a[i].f) break; [a[p], a[i]] = [a[i], a[p]]; i = p; } } pop() { const a = this.a, t = a[0], e = a.pop(); if (a.length) { a[0] = e; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= a.length) break; if (c + 1 < a.length && a[c + 1].f < a[c].f) c++; if (a[i].f <= a[c].f) break; [a[i], a[c]] = [a[c], a[i]]; i = c; } } return t; } get size() { return this.a.length; } }

export function solve(L, o = {}) {
  const goal = o.goal || (L.box ? { x: L.box.x + 0.5, y: L.box.y - 0.5 } : { x: L.w - 2, y: 0 }), speed = 8.6, W = o.weight || 1.9, limit = o.limit || 90000, span = o.span || 7;
  const start = new World(L, { size: o.size || 0, check: o.check ?? -1, gear: o.gear || '' }); let lead = [];
  while (start.hero.state === 'intro') { start.step(MOVES[7]); lead.push(1); }
  // how far it still is; inside a side room, from where the way out leads
  const outs = L.zones.map((z, i) => { if (!i) return null; let best = null; for (const p of L.pipes) if (p.to && p.x >= z.x0 && p.x < z.x1) { const q = L.pipes.find(k => k.id === p.to); if (q && !(q.x >= z.x0 && q.x < z.x1)) best = Math.max(best ?? -1, q.x); } for (const p of L.doors) if (p.to && p.x >= z.x0 && p.x < z.x1) { const q = L.doors.find(k => k.id === p.to); if (q && !(q.x >= z.x0 && q.x < z.x1)) best = Math.max(best ?? -1, q.x); } return best; });
  const h = w => { const p = w.hero, z = zoneAt(w, p.x), i = L.zones.indexOf(z); if (i > 0) return ((outs[i] === null ? 400 : Math.abs(goal.x - outs[i])) + 14) / speed; const dx = goal.x - p.x; return (Math.abs(dx) + (Math.abs(dx) < 12 ? Math.abs(goal.y - p.y) * 0.8 : 0) + (dx < -2 ? 10 : 0)) / speed; };
  const heap = new Heap(), seen = new Map(); let best = Infinity, bestNode = null, n = 0, deaths = 0;
  heap.push({ f: h(start) * W, w: start, up: null, m: null, k: 0, g: 0 });
  const key = p => `${Math.round(p.x * 2)}|${Math.round(p.y * 2)}|${Math.round(p.vx / 2.6)}|${Math.round(p.vy / 6)}|${p.ground ? 1 : 0}${p.size}${p.gear}${p.inv > 0 ? 1 : 0}${p.state[0]}`;
  while (heap.size && n < limit) {
    const q = heap.pop(), w = q.w; q.w = null; if (!w) continue; n++;
    const p = w.hero; const moves = w.L.swim ? [MOVES[0], MOVES[1], MOVES[3], MOVES[4], MOVES[7], I(1, 0, 0, 1, 1), I(0, 0, 0, 0, 1), I(0, 1, 1, 0), I(0, 1, 0, 0), I(0, 1, 0, 0, 1)] : MOVES.slice();
    if (p.state !== 'play') moves.length = 0, moves.push(MOVES[7]);
    else { if (p.ground) { for (const P of L.pipes) if (P.to && P.dir === 'u' && Math.abs(P.y - p.y) < 0.2 && Math.abs(P.x + 1 - p.x) < 0.62) moves.push(DOWN); for (const D of L.doors) if (D.to && Math.abs(D.y - p.y) < 0.2 && Math.abs(D.x + 0.75 - p.x) < 0.7) moves.push(UP); } if (Math.abs(p.vx) > 5) moves.push(RUNL); if (p.size && p.ground) moves.push(I(1, 0, 0, 0, 1)); }
    for (const m of moves) {
      const c = w.clone(); let dead = false, ticks = p.state === 'play' ? span : 12;
      for (let i = 0; i < ticks; i++) { c.step(m); if (c.hero.state === 'dead') { dead = true; break; } if (c.hero.state === 'goal' || (o.goal && Math.abs(c.hero.x - goal.x) < 0.7 && Math.abs(c.hero.y - goal.y) < 1)) break; }
      if (dead) { deaths++; continue; }
      const node = { f: 0, w: c, up: q, m, k: c.tick, g: q.g + ticks / 60 };
      if (c.hero.state === 'goal' || (o.goal && Math.abs(c.hero.x - goal.x) < 0.7 && Math.abs(c.hero.y - goal.y) < 1)) { const path = []; for (let z = node; z.up; z = z.up) path.push([z.k - z.up.k || z.k, z.m]); path[path.length - 1][0] -= lead.length; path.reverse(); return { ok: true, path, lead: lead.length, time: c.t, n, deaths, world: c }; }
      const kk = key(c.hero), v = seen.get(kk) || 0; if (v >= (o.revisit || 3)) continue; seen.set(kk, v + 1);
      const hh = h(c); node.f = node.g + hh * W + (c.hero.size < p.size ? 2 : 0); if (hh < best) { best = hh; bestNode = { x: c.hero.x, y: c.hero.y, t: c.t }; } heap.push(node);
    }
  }
  return { ok: false, n, deaths, best: bestNode, left: heap.size };
}
export { MOVES };
