/* Finds a way through a level by playing it: the game's own rules, looked ahead a few ticks at a time (weighted A*).
   What it returns is a list of [ticks, input], which tools/solve.mjs plays back from the start to be sure. */
import { World } from '../src/sim/world.js';
import { T, SOLID, BELOW } from '../src/sim/const.js';

const I = (r, l, jump, act, d = 0, u = 0) => ({ r, l, jump, act, d, u });
const MOVES = [I(1, 0, 0, 1), I(1, 0, 1, 1), I(1, 0, 1, 0), I(1, 0, 0, 0), I(0, 0, 1, 0), I(0, 1, 1, 0), I(0, 1, 0, 0), I(0, 0, 0, 0)];
const DOWN = I(0, 0, 0, 0, 1, 0), UP = I(0, 0, 0, 0, 0, 1), RUNL = I(0, 1, 1, 1);

class Heap { constructor() { this.a = []; } push(n) { const a = this.a; let i = a.length; a.push(n); while (i > 0) { const p = (i - 1) >> 1; if (a[p].f <= a[i].f) break; [a[p], a[i]] = [a[i], a[p]]; i = p; } } pop() { const a = this.a, t = a[0], e = a.pop(); if (a.length) { a[0] = e; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= a.length) break; if (c + 1 < a.length && a[c + 1].f < a[c].f) c++; if (a[i].f <= a[c].f) break; [a[i], a[c]] = [a[c], a[i]]; i = c; } } return t; } get size() { return this.a.length; } }

/** how far every square is from the end, for somebody who could fly but not go through walls: round corners, through pipes
 *  and doors. The players here do not know the key that lets him down through a plank; without planks they need not. The search is drawn along it. */
export function field(L, goal, speed, far = 1e9, planks = true) {
  const W = L.w, H = L.top + BELOW, D = new Float64Array(W * H).fill(1e9), hill = new Float32Array(W).fill(-99); for (const h of L.hills) for (let x = Math.max(0, Math.floor(h.x0)); x < Math.min(W, h.x1); x++) hill[x] = Math.max(hill[x], h.hs[Math.max(0, Math.min(h.hs.length - 1, Math.round((x + 0.5 - h.x0) / h.step)))]);
  const floor = new Uint8Array(W * H); for (let x = 0; x < W; x++) { let f = 0; for (let y = 0; y < H; y++) { const i = y * W + x; if (SOLID[L.tiles[i]]) f = 1; floor[i] = f; } }   // is there anything under this square to fall on?
  const pay = i => { const c = L.tiles[i], x = i % W, y = Math.floor(i / W) - BELOW; if (y + 0.9 < hill[x]) return 99; if (c === T.BRICK || c === T.FRAGILE) return 0.8; if (SOLID[c]) return 99; if (c === T.SPIKE || c === T.SPIKE_DOWN) return 0.5; return y < 0 && !floor[i] && !L.swim && L.fluid !== 'none' ? 0.4 : 0; };
  const link = new Map(), mouth = p => (p.dir === 'u' ? [[p.x, p.y], [p.x + 1, p.y]] : p.dir === 'd' ? [[p.x, p.y - 1], [p.x + 1, p.y - 1]] : p.dir === 'l' ? [[p.x - 1, p.y], [p.x - 1, p.y + 1]] : [[p.x + p.len, p.y], [p.x + p.len, p.y + 1]]), join = (a, b) => { for (const [x, y] of mouth2(b)) { const k = L.at(x, y); if (!link.has(k)) link.set(k, []); link.get(k).push(...mouth2(a).map(([u, v]) => L.at(u, v))); } }, mouth2 = o => (o.dir ? mouth(o) : [[o.x, o.y], [o.x + 1, o.y]]);
  const room = p => p.x >= L.zones[0].x1, near = (p, q) => far > 1e8 || room(p) || (!room(q) && Math.abs(q.x - p.x) < far);   // far: leaves long short cuts and side rooms alone
  for (const p of L.pipes) if (p.to && !p.shut) { const q = L.pipes.find(z => z.id === p.to); if (q && near(p, q)) join(p, q); else if (!q) throw new Error(`${L.name}: pipe ${p.id} leads to ${p.to}, which is not there`); } for (const p of L.doors) if (p.to) { const q = L.doors.find(z => z.id === p.to); if (q && near(p, q)) join(p, q); else if (!q) throw new Error(`${L.name}: door ${p.id} leads to ${p.to}, which is not there`); }
  const heap = new Heap(), add = (i, d) => { if (d < D[i]) { D[i] = d; heap.push({ f: d, i }); } }; add(L.at(Math.floor(goal.x), Math.floor(goal.y)), 0);
  while (heap.size) { const { f, i } = heap.pop(); if (f > D[i]) continue; const x = i % W, y = Math.floor(i / W); for (const [dx, dy, c] of [[1, 0, 1], [-1, 0, 1], [0, 1, 0.62], [0, -1, 0.8], [1, 1, 1.12], [-1, 1, 1.12], [1, -1, 1.2], [-1, -1, 1.2]]) { const u = x + dx, v = y + dy; if (u < 0 || v < 0 || u >= W || v >= H) continue; const k = v * W + u, p = pay(k); if (planks && dy > 0 && L.tiles[i] === T.SEMI) continue; if (p > 90 || (dx && dy && (pay(v * W + x) > 90 || pay(y * W + u) > 90))) continue; add(k, f + c / speed + p); } if (link.has(i)) for (const k of link.get(i)) add(k, f + 1.7); }
  return D;
}

export function solve(L, o = {}) {
  const goal = o.goal || (L.box ? { x: L.box.x + 0.5, y: L.box.y - 0.5 } : { x: L.w - 2, y: 0 }), speed = 8.6, W = o.weight || 1.9, limit = o.limit || 90000, span = o.span || 7;
  const start = new World(L, { size: o.size || 0, check: o.check ?? -1, gear: o.gear || '' }); let lead = [];
  while (start.hero.state === 'intro') { start.step(MOVES[7]); lead.push(1); }
  const F = field(L, goal, speed, o.far), h = o.plain ? w => { const dx = goal.x - w.hero.x; return (Math.abs(dx) + (Math.abs(dx) < 12 ? Math.abs(goal.y - w.hero.y) * 0.8 : 0) + (dx < -2 ? 10 : 0)) / speed; } : w => { const p = w.hero; if (p.state === 'pipe' || p.state === 'door') { const a = p.a, q = p.phase < 2 ? a : (p.state === 'pipe' ? L.pipes : L.doors).find(z => z.id === a.to), m = !q.dir ? [q.x, q.y] : q.dir === 'u' ? [q.x, q.y] : q.dir === 'd' ? [q.x, q.y - 1] : q.dir === 'l' ? [q.x - 1, q.y] : [q.x + q.len, q.y]; return F[L.at(m[0], m[1])]; } const x = Math.max(0, Math.min(L.w - 1, Math.floor(p.x))), y = Math.max(-BELOW, Math.min(L.top - 1, Math.floor(p.y + 0.3))), v = F[L.at(x, y)]; return v < 1e8 ? v : 200; };
  const heap = new Heap(), seen = new Map(); let best = Infinity, bestNode = null, n = 0, deaths = 0;
  heap.push({ f: h(start) * W, w: start, up: null, m: null, k: start.tick, g: 0 });
  const timed = o.timed ?? (L.plats.length > 0 || L.ents.some(e => e.k === 'orb' || e.k === 'beam')), key = (p, t) => `${timed && p.ground && Math.abs(p.vx) < 3 ? Math.floor(t * 2.5) : ''}|${Math.round(p.x * 2)}|${Math.round(p.y * 2)}|${Math.round(p.vx / 2.6)}|${Math.round(p.vy / 6)}|${p.ground ? 1 : 0}${p.size}${p.gear}${p.inv > 0 ? 1 : 0}${p.state === 'play' ? '' : p.state + p.phase + Math.floor(p.st * 10)}`;
  while (heap.size && n < limit) {
    const q = heap.pop(), w = q.w; q.w = null; if (!w) continue; n++;
    const p = w.hero; const moves = w.L.swim ? [MOVES[0], MOVES[1], MOVES[3], MOVES[4], MOVES[7], I(1, 0, 0, 1, 1), I(0, 0, 0, 0, 1), I(0, 1, 1, 0), I(0, 1, 0, 0), I(0, 1, 0, 0, 1)] : MOVES.slice();
    if (p.state !== 'play') moves.length = 0, moves.push(MOVES[7]);
    else { if (p.ground) { for (const P of L.pipes) if (P.to && P.dir === 'u' && Math.abs(P.y - p.y) < 0.2 && Math.abs(P.x + 1 - p.x) < 0.62) moves.push(DOWN); for (const D of L.doors) if (D.to && Math.abs(D.y - p.y) < 0.2 && Math.abs(D.x + 0.75 - p.x) < 0.7) moves.push(UP); } if (Math.abs(p.vx) > 5) moves.push(RUNL); if (p.size && p.ground) moves.push(I(1, 0, 0, 0, 1)); }
    for (const m of moves) {
      const c = w.clone(); let dead = false, ticks = p.state === 'play' ? span : 12;
      for (let i = 0; i < ticks || ((c.hero.state === 'pipe' || c.hero.state === 'door') && i < 140); i++) { c.step(c.hero.state === 'play' || i === 0 ? m : MOVES[7]); if (c.hero.state === 'dead') { dead = true; break; } if (c.hero.state === 'goal' || (o.goal && Math.abs(c.hero.x - goal.x) < 0.7 && Math.abs(c.hero.y - goal.y) < 1)) break; }
      if (dead) { deaths++; continue; }
      const node = { f: 0, w: c, up: q, m, k: c.tick, g: q.g + (c.tick - q.k) / 60 };
      if (c.hero.state === 'goal' || (o.goal && Math.abs(c.hero.x - goal.x) < 0.7 && Math.abs(c.hero.y - goal.y) < 1)) { const path = []; for (let z = node; z.up; z = z.up) path.push([z.k - z.up.k, z.m]); path.reverse(); return { ok: true, path, lead: lead.length, time: c.t, n, deaths, world: c }; }
      const kk = key(c.hero, c.t), v = seen.get(kk) || 0; if (v >= (o.revisit || 3)) continue; seen.set(kk, v + 1);
      const hh = h(c); node.f = node.g + hh * W + (c.hero.size < p.size ? 2 : 0); if (hh < best) { best = hh; bestNode = { x: c.hero.x, y: c.hero.y, t: c.t }; } heap.push(node);
    }
  }
  return { ok: false, n, deaths, best: bestNode, left: heap.size };
}
/** plays a path back; the same world comes out, or something is wrong */
export function replay(L, path, o = {}, each) { const w = new World(L, { size: o.size || 0, check: o.check ?? -1, gear: o.gear || '' }); while (w.hero.state === 'intro') { w.step(MOVES[7]); if (each) each(w, MOVES[7]); } for (const [n, m] of path) for (let i = 0; i < n; i++) { const q = w.hero.state === 'play' || i === 0 ? m : MOVES[7]; w.step(q); if (each) each(w, q); } return w; }
export { MOVES };
