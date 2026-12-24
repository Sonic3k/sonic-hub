/* One level being played: the grid as it is now, everybody in it, and what happened in the last tick (ev), which is
   what the picture and the sound go by. step(input) moves it on by one sixtieth of a second. */

import { DT, T, SOLID, BELOW, HERO, GRAV, FOE_FALL, WAKE, SLEEP } from './const.js';
import { newHero, stepHero, hurtHero, killHero, givePower } from './hero.js';
import { newFoe, stepFoe, hitFoe, stepShot } from './foes.js';

const TAU = Math.PI * 2;

export class World {
  constructor(L, o = {}) {
    this.L = L; this.w = L.w; this.top = L.top;
    this.tiles = L.tiles; this.content = L.content; this.cow = true;
    this.t = 0; this.tick = 0; this.ev = []; this.freeze = 0;
    this.button = 0; this.swap = null; this.timers = []; this.multi = null;
    this.coins = 0; this.got = o.letters ? o.letters.slice() : L.letters.map(() => false);
    this.check = o.check ?? -1; this.done = false; this.begun = false; this.seed = 7 + L.n * 13;
    this.plats = []; L.plats.forEach((d, i) => this.addPlat(d, i));
    this.foes = []; L.ents.forEach((d, i) => { const f = newFoe(this, d, i); if (f) this.foes.push(f); });
    this.items = []; this.shots = []; this.planes = [];
    this.hero = newHero(this, o);
    for (const p of this.plats) this.movePlat(p, 0);
    for (const p of this.plats) { p.px = p.x; p.py = p.y; }
  }

  /** a copy to look ahead with; both sides copy the grid only when they come to change it */
  clone() {
    const c = Object.create(World.prototype); Object.assign(c, this); this.cow = c.cow = true;
    c.ev = []; c.hero = { ...this.hero }; c.got = this.got.slice(); c.timers = this.timers.map(t => ({ ...t }));
    c.plats = this.plats.map(p => ({ ...p })); c.foes = this.foes.map(f => (f.awake ? { ...f } : f));
    c.items = this.items.map(f => ({ ...f })); c.shots = this.shots.map(f => ({ ...f })); c.planes = this.planes.map(f => ({ ...f }));
    if (this.multi) c.multi = new Map(this.multi);
    return c;
  }

  rnd() { this.seed = (this.seed * 1103515245 + 12345) & 0x7fffffff; return this.seed / 0x7fffffff; }
  say(t, x, y, more) { this.ev.push(more ? { t, x, y, ...more } : { t, x, y }); }

  /* ── the grid ── */
  /** past either end the ground goes on as it is at the end */
  code(x, y) { if (x < 0) x = 0; else if (x >= this.w) x = this.w - 1; if (y < -BELOW || y >= this.top) return T.NONE; return this.tiles[(y + BELOW) * this.w + x]; }
  at(x, y) { return (y + BELOW) * this.w + x; }
  set(x, y, c, quiet) {
    if (x < 0 || x >= this.w || y < -BELOW || y >= this.top) return;
    if (this.cow) { this.tiles = this.tiles.slice(); this.content = new Map(this.content); this.cow = false; }
    this.tiles[this.at(x, y)] = c; if (!quiet) this.say('tile', x, y, { c });
  }

  /** the height of smooth ground at x, or -Infinity where there is none */
  hillY(x) {
    let y = -Infinity;
    for (const h of this.L.hills) if (x >= h.x0 && x <= h.x1) { const f = (x - h.x0) / h.step, i = Math.min(h.hs.length - 2, Math.floor(f)), v = h.hs[i] + (h.hs[i + 1] - h.hs[i]) * (f - i); if (v > y) y = v; }
    return y;
  }
  slopeAt(x) { const a = this.hillY(x - 0.2), b = this.hillY(x + 0.2); return a > -99 && b > -99 ? (b - a) / 0.4 : 0; }

  /* ── bodies: { x, y: the middle of the feet, hw, h, vx, vy } ── */
  moveX(b, dx) {
    b.wall = 0; if (!dx) return; b.x += dx;
    const y0 = Math.floor(b.y + 0.13), y1 = Math.floor(b.y + b.h - 0.02);
    if (dx > 0) { const tx = Math.floor(b.x + b.hw); for (let ty = y0; ty <= y1; ty++) if (SOLID[this.code(tx, ty)]) { b.x = tx - b.hw - 1e-4; b.wall = 1; b.wx = tx; b.wy = ty; return; } }
    else { const tx = Math.floor(b.x - b.hw); for (let ty = y0; ty <= y1; ty++) if (SOLID[this.code(tx, ty)]) { b.x = tx + 1 + b.hw + 1e-4; b.wall = -1; b.wx = tx; b.wy = ty; return; } }
  }
  /** returns the code of what was landed on, or -1 for a platform, -2 for smooth ground, 0 for nothing */
  moveY(b, dy, o) {
    const was = b.ground, py = b.y, semi = !(b.drop > 0); b.y += dy; b.ground = false; b.head = 0; b.plat = -1; let on = 0;
    const x0 = Math.floor(b.x - b.hw + 0.03), x1 = Math.floor(b.x + b.hw - 0.03);
    if (dy <= 0) {
      const ty = Math.floor(b.y), topY = ty + 1; let best = 9;
      if (py >= topY - 0.13) for (let tx = x0; tx <= x1; tx++) { const c = this.code(tx, ty); if (SOLID[c] || (c === T.SEMI && semi)) { const d = Math.abs(tx + 0.5 - b.x); if (d < best) { best = d; on = c; b.gx = tx; b.gy = ty; } } }
      if (on) { b.y = topY; b.ground = true; }
      for (let i = 0; i < this.plats.length; i++) { const p = this.plats[i]; if (p.off || i === b.miss || b.x + b.hw * 0.8 < p.x || b.x - b.hw * 0.8 > p.x + p.w) continue; if (py >= p.py - 0.16 && b.y <= p.y + 0.001 && b.y > p.y - 1 && p.y >= b.y - 0.001 && (!b.ground || p.y > b.y)) { b.y = p.y; b.ground = true; b.plat = i; on = -1; } }
    } else {
      const ty = Math.floor(b.y + b.h); let best = 9;
      for (let tx = x0; tx <= x1; tx++) if (SOLID[this.code(tx, ty)]) { const d = Math.abs(tx + 0.5 - b.x); if (d < best) { best = d; b.head = 1; b.hx = tx; b.hy = ty; } }
      if (b.head) {
        // a corner caught by a hair's breadth lets go: slide round it
        if (o && o.nudge && best > 0.5 + b.hw - 0.24) { const side = b.x > b.hx + 0.5 ? 1 : -1, nx = side > 0 ? b.hx + 1 + b.hw + 1e-3 : b.hx - b.hw - 1e-3; if (!SOLID[this.code(Math.floor(nx + side * b.hw * 0.98), ty)] && !SOLID[this.code(Math.floor(nx), Math.floor(b.y + b.h * 0.5))]) { b.x = nx; b.head = 0; return 0; } }
        b.y = ty - b.h - 1e-4;
      }
    }
    if (dy <= 0.12) { const hy = this.hillY(b.x); if (hy > -99 && b.y <= hy + (was && dy <= 0 ? 0.34 : 0.0) && py >= hy - 0.55 && hy >= b.y - 1) { if (!b.ground || hy > b.y) { b.y = hy; b.ground = true; b.plat = -1; on = -2; } } }
    return on;
  }
  /** how high these feet can be lifted, up to y, before the head is in a ceiling */
  under(b, y) {
    const x0 = Math.floor(b.x - b.hw + 0.03), x1 = Math.floor(b.x + b.hw - 0.03);
    for (let ty = Math.floor(b.y + b.h - 0.02) + 1; ty <= Math.floor(y + b.h); ty++) for (let tx = x0; tx <= x1; tx++) if (SOLID[this.code(tx, ty)]) return ty - b.h - 1e-4;
    return y;
  }
  /** is there something to stand on just ahead of these feet? */
  footing(x, y) {
    const c = this.code(Math.floor(x), Math.floor(y - 0.1)); if (SOLID[c] || c === T.SEMI) return true;
    const h = this.hillY(x); if (h > -99 && Math.abs(h - y) < 0.7) return true;
    for (const p of this.plats) if (!p.off && x > p.x && x < p.x + p.w && Math.abs(p.y - y) < 0.15) return true;
    return false;
  }

  /* ── platforms: x their left edge, y the top they are stood on ── */
  addPlat(d, i) {
    const a = this.plats;
    if (d.k === 'lift') for (let j = 0; j < d.n; j++) a.push({ k: 'lift', x: d.x, w: d.w, y: 0, u: j / d.n + d.at, y0: d.y0, y1: d.y1, v: d.v, spike: d.spike });
    else if (d.k === 'rail') a.push({ k: 'rail', x: d.x, y: d.y, x0: d.x, y0: d.y, x1: d.x2, y1: d.y2, T: d.T, at: d.at, w: d.w });
    else if (d.k === 'pair') { const n = a.length; a.push({ k: 'pair', x: d.x, y: d.y, w: d.w, top: d.top, mate: n + 1, v: 0, lead: 1, sum: d.y + d.y2 }, { k: 'pair', x: d.x2, y: d.y2, w: d.w, top: d.top, mate: n, v: 0, lead: 0, sum: d.y + d.y2 }); }
    else if (d.k === 'hover') a.push({ k: 'hover', x: d.x, y: d.y, x0: d.x, y0: d.y, ax: d.dx, ay: d.dy, T: d.T, at: d.at, w: d.w, sag: 0 });
    else if (d.k === 'swing') a.push({ k: 'swing', x: d.x, y: d.y, x0: d.x, y0: d.y, len: d.len, T: d.T, a: d.a, at: d.at, w: d.w });
    else if (d.k === 'up' || d.k === 'down') a.push({ k: d.k, x: d.x, y: d.y, w: 1, y0: d.y, go: d.go });
    a[a.length - 1].d = i;
  }
  movePlat(p, dt) {
    p.px = p.x; p.py = p.y;
    const ridden = this.hero && this.hero.plat >= 0 && this.plats[this.hero.plat] === p && this.hero.ground;
    switch (p.k) {
      case 'lift': { const H = p.y1 - p.y0; let u = (p.u + this.t * p.v / H) % 1; if (u < 0) u += 1; const y = p.y0 + u * H; p.jump = Math.abs(y - p.y) > H / 2; p.y = y; if (p.jump) p.py = y; break; }
      case 'rail': { const u = 0.5 - 0.5 * Math.cos((this.t / p.T + p.at) * TAU); p.x = p.x0 + (p.x1 - p.x0) * u; p.y = p.y0 + (p.y1 - p.y0) * u; break; }
      case 'pair': {
        if (!p.lead) break; const q = this.plats[p.mate], h = this.hero, on = h && h.ground && h.plat >= 0 ? this.plats[h.plat] : null, f = on === p ? -1 : on === q ? 1 : 0;
        p.v += (f * 5.5 - p.v * 1.1) * dt; if (!f) p.v *= 1 - 1.6 * dt; p.v = Math.max(-3.4, Math.min(3.4, p.v)); let y = p.y + p.v * dt; const hi = p.top - 0.9, lo = p.sum - hi;
        if (y > hi) { y = hi; p.v = 0; } if (y < lo) { y = lo; p.v = 0; } p.y = y; q.py = q.y; q.y = p.sum - y; break;
      }
      case 'hover': { const s = Math.sin((this.t / p.T + p.at) * TAU); p.sag += ((ridden ? 0.45 : 0) - p.sag) * Math.min(1, dt * 5); p.x = p.x0 + p.ax * s; p.y = p.y0 + p.ay * s - p.sag; break; }
      case 'swing': { const a = p.a * Math.sin((this.t / p.T + p.at) * TAU); p.ang = a; p.x = p.x0 + Math.sin(a) * p.len - p.w / 2; p.y = p.y0 - Math.cos(a) * p.len; break; }
      case 'up': case 'down': { const s = p.k === 'up' ? 1 : -1, goal = ridden ? p.y0 + s * p.go : p.y0, v = ridden ? (p.k === 'up' ? 2.4 : 1.7) : 3.4, d = goal - p.y; p.y += Math.sign(d) * Math.min(Math.abs(d), v * dt); break; }
      case 'fall': { p.v = Math.max(-13, p.v - 26 * dt); p.y += p.v * dt; if (p.y < -8) p.off = true; break; }
    }
  }

  /* ── blocks ── */
  /** struck from below (or from the side by a sliding shell) */
  bump(x, y, by) {
    const c = this.code(x, y), L = this.L, big = by === 'hero' ? this.hero.size > 0 : true;
    if (L.box && x === L.box.x && y === L.box.y) { if (this.locked()) this.say('thud', x, y, { c }); else this.finish(); return; }
    const what = this.content.get(this.at(x, y));
    if (c === T.FRAGILE && what) { this.say('bump', x, y, { c }); this.set(x, y, c, true); this.content.delete(this.at(x, y)); this.popCoin(x, y); }
    else if (c === T.PRIZE || (c === T.BRICK && what)) {
      this.say('bump', x, y, { c });
      if (what === 'coins') {
        if (!this.multi) this.multi = new Map(); const k = this.at(x, y), m = this.multi.get(k) || { until: this.t + 3.6, n: 0 }; this.popCoin(x, y); m.n++;
        if (this.t > m.until || m.n >= 10) { this.set(x, y, T.USED); } this.multi.set(k, m);
      } else { this.set(x, y, T.USED); if (what === 'coin' || !what) this.popCoin(x, y); else this.spawnItem(what, x, y); }
    } else if (c === T.BRICK) { if (big) { this.set(x, y, T.NONE); this.say('break', x, y); } else this.say('bump', x, y, { c }); }
    else if (c === T.BUTTON) { this.set(x, y, T.USED); this.say('bump', x, y, { c }); this.press(); }
    else if (SOLID[c]) this.say(c === T.FRAGILE || c === T.BOUNCE || c === T.CRATE ? 'bump' : 'thud', x, y, { c });
    if (this.code(x, y + 1) === T.COIN) { this.set(x, y + 1, T.NONE); this.popCoin(x, y); }
    for (const f of this.foes) if (f.awake && !f.dead && f.ground && Math.abs(f.y - (y + 1)) < 0.2 && Math.abs(f.x - x - 0.5) < 0.5 + f.hw) hitFoe(this, f, 'bump', f.x < x + 0.5 ? -1 : 1);
    for (const i of this.items) if (i.vx && i.ground && Math.abs(i.y - (y + 1)) < 0.2 && Math.abs(i.x - x - 0.5) < 0.5 + i.hw) { i.vy = 9; i.vx = Math.abs(i.vx) * (i.x < x + 0.5 ? -1 : 1); }
  }
  popCoin(x, y) { this.addCoin(1); this.say('coinpop', x + 0.5, y + 1); }
  addCoin(n) { this.coins += n; }
  /** the button: for ten seconds bricks are coins and coins are bricks */
  press() {
    this.say('button', 0, 0); if (this.button > 0) { this.button = 10; return; } this.button = 10; this.flip();
  }
  flip() {
    const back = this.swap, h = this.hero, list = []; if (this.cow) this.set(0, -BELOW, this.code(0, -BELOW), true);
    const clear = (x, y) => Math.abs(x + 0.5 - h.x) > 0.5 + h.hw || y + 1 <= h.y || y >= h.y + h.h;
    if (back) { for (const [i, was] of back) { const c = this.tiles[i], x = i % this.w, y = Math.floor(i / this.w) - BELOW; if (was === T.BRICK && c === T.COIN) { if (clear(x, y)) this.tiles[i] = T.BRICK; else this.tiles[i] = T.NONE; } else if (was === T.COIN && c === T.BRICK) this.tiles[i] = T.COIN; } this.swap = null; }
    else { for (let i = 0; i < this.tiles.length; i++) { const c = this.tiles[i], x = i % this.w, y = Math.floor(i / this.w) - BELOW; if (Math.abs(x - h.x) > 60) continue; if (c === T.BRICK && !this.content.has(i)) { this.tiles[i] = T.COIN; list.push([i, c]); } else if (c === T.COIN && clear(x, y)) { this.tiles[i] = T.BRICK; list.push([i, c]); } } this.swap = list; }
    this.say('retile', 0, 0);
  }
  /** a loose block feels a weight on it, shakes, and goes */
  tread(x, y) {
    const k = this.at(x, y); for (const t of this.timers) if (t.k === k) return;
    this.timers.push({ k, x, y, w: 'drop', t: 0.62 / Math.sqrt(this.L.pace) }); this.say('shake', x, y);
  }
  runTimers() {
    for (const t of this.timers) {
      t.t -= DT; if (t.t > 0) continue;
      if (t.w === 'drop') { this.set(t.x, t.y, T.NONE); this.plats.push({ k: 'fall', x: t.x, y: t.y + 1, px: t.x, py: t.y + 1, w: 1, v: 0 }); this.say('drop', t.x, t.y); t.w = 'back'; t.t = 3.6; const h = this.hero; if (h.ground && h.gx === t.x && h.gy === t.y) h.plat = this.plats.length - 1; }
      else { const h = this.hero; if (Math.abs(h.x - t.x - 0.5) < 0.5 + h.hw && h.y < t.y + 1 && h.y + h.h > t.y) { t.t = 0.3; continue; } this.set(t.x, t.y, T.FRAGILE); this.say('grow', t.x, t.y); t.gone = true; }
    }
    if (this.timers.some(t => t.gone)) this.timers = this.timers.filter(t => !t.gone);
  }

  /* ── things that come out of blocks ── */
  spawnItem(what, x, y) {
    const h = this.hero; let k = what; if (what === 'power') k = h.size === 0 ? 'bun' : 'mail';
    this.items.push({ k, x: x + 0.5, y: y + 0.05, hw: 0.36, h: 0.8, vx: 0, vy: 0, ground: false, rise: 0.55, t: 0, dir: h.x < x + 0.7 ? 1 : -1, by: y + 1 });
    this.say('item', x + 0.5, y + 1, { k });
  }
  stepItem(i) {
    i.t += DT; const h = this.hero;
    if (i.k === 'coin') { const dx = h.x - i.x, dy = h.y + h.h * 0.5 - i.y, d = Math.hypot(dx, dy) || 1, v = 9 + i.t * 16; i.x += dx / d * v * DT; i.y += dy / d * v * DT; if (d < 0.5) { i.gone = true; this.addCoin(1); this.say('coin', i.x, i.y); } return; }
    if (i.rise > 0) { i.rise -= DT; i.y = i.by - 1 + 1.02 * Math.min(1, 1 - i.rise / 0.55); if (i.rise <= 0) { i.y = i.by; if (i.k === 'bun' || i.k === 'up') i.vx = 3.1 * i.dir; if (i.k === 'star') { i.vx = 3.4 * i.dir; i.vy = 9.5; } if (i.k === 'leaf') { i.lx = i.x; i.ly = i.y + 1.6; i.y += 0.4; i.t = 0; } } }
    else if (i.k === 'leaf') { i.x = i.lx + Math.sin(i.t * 2.6) * 1.5; if (i.t < 0.5) i.y += 2.4 * DT; else i.y -= (0.65 + 0.75 * Math.abs(Math.cos(i.t * 2.6))) * DT; }
    else if (i.vx || i.k === 'star') {
      i.vy = Math.max(-FOE_FALL, i.vy - (i.k === 'star' ? 30 : GRAV) * DT); const v = i.vx; this.moveX(i, i.vx * DT); if (i.wall) i.vx = -v;
      const on = this.moveY(i, i.vy * DT); if (on || i.ground) i.vy = i.k === 'star' ? 10.5 : 0; else if (i.head) i.vy = 0;
    }
    if (i.y < -BELOW - 1 || i.t > 24) i.gone = true;
    if (!i.gone && i.rise <= 0.2 && h.state === 'play' && Math.abs(i.x - h.x) < i.hw + h.hw && i.y < h.y + h.h && i.y + i.h > h.y) { i.gone = true; givePower(this, i.k, i.x, i.y); }
  }

  /* ── the hero's paper planes ── */
  stepPlane(p) {
    p.t += DT; p.vy -= (p.t > 0.45 ? 11 : 3.2) * DT; p.x += p.vx * DT; p.y += p.vy * DT;
    const c = this.code(Math.floor(p.x), Math.floor(p.y)), hy = this.hillY(p.x);
    if (SOLID[c] || p.y < hy || p.t > 1.6 || p.y < -BELOW) { p.gone = true; this.say('crumple', p.x, p.y); return; }
    for (const f of this.foes) if (f.awake && !f.dead && f.touch !== false && Math.abs(f.x - p.x) < f.hw + 0.25 && p.y > f.y - 0.1 && p.y < f.y + f.h + 0.15) { p.gone = true; hitFoe(this, f, 'plane', Math.sign(p.vx)); this.say('crumple', p.x, p.y); return; }
  }

  /** box 22 opens only when its keeper has been dealt with */
  locked() { return !this.open && this.foes.some(f => f.k === 'king' && !f.dead); }
  finish() {
    const h = this.hero; if (h.state !== 'play') return; h.state = 'goal'; h.st = 0; this.say('goal', this.L.box.x + 0.5, this.L.box.y + 0.5);
    for (const f of this.foes) if (f.awake && !f.dead && f.k !== 'orb' && f.k !== 'beam' && f.k !== 'cannon') hitFoe(this, f, 'end', 1); this.shots.length = 0;
  }

  step(inp) {
    this.ev = []; this.tick++;
    const h = this.hero;
    if (this.freeze > 0) { this.freeze -= DT; h.ft += DT; return; }
    this.t += DT;
    for (const p of this.plats) if (!p.off && !(p.k === 'pair' && !p.lead)) this.movePlat(p, DT);
    stepHero(this, inp);
    if (h.state === 'dead') { if (h.st > 0.5) for (const f of this.foes) if (f.dead && f.awake) stepFoe(this, f); return; }
    const hx = h.x, F = this.foes; for (let i = 0; i < F.length; i++) if (!F[i].awake && Math.abs(F[i].x - hx) < WAKE + (F[i].far || 0)) F[i] = { ...F[i], awake: true };
    // nobody stirs before he does
    if (!this.begun) { if (h.state !== 'play' || !(inp.l || inp.r || inp.u || inp.d || inp.jump)) return; this.begun = true; }
    for (const f of F) { if (!f.awake) continue; if (!f.stay && f.x < hx - SLEEP) { f.gone = true; continue; } stepFoe(this, f); }
    for (const s of this.shots) stepShot(this, s);
    for (const i of this.items) this.stepItem(i);
    for (const p of this.planes) this.stepPlane(p);
    if (this.timers.length) this.runTimers();
    if (this.button > 0) { this.button -= DT; if (this.button <= 0) { this.button = 0; this.flip(); this.say('buttonoff', 0, 0); } }
    if (this.foes.some(f => f.gone)) this.foes = this.foes.filter(f => !f.gone);
    if (this.items.some(f => f.gone)) this.items = this.items.filter(f => !f.gone);
    if (this.shots.some(f => f.gone)) this.shots = this.shots.filter(f => !f.gone);
    if (this.planes.some(f => f.gone)) this.planes = this.planes.filter(f => !f.gone);
  }
}
export { hurtHero, killHero, HERO };
