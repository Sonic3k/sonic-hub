/* The courier: how he runs, jumps, swims, climbs, goes through pipes and doors, and what happens to him.
   size 0 small, 1 grown · gear '' | 'mail' (paper planes) | 'leaf' (glides) · shield, star, inv (cannot be hurt, seconds)
   state: intro (coming in) · play · pipe · door · goal (the level is over) · dead */

import { DT, T, SOLID, HERO as H, BELOW } from './const.js';

export function newHero(w, o) {
  const L = w.L, c = o.check >= 0 ? L.checks[o.check] : null, s = c || L.start;
  const h = {
    x: s.x, y: s.y, vx: 0, vy: 0, hw: H.hw, h: o.size ? H.bigH : H.smallH, dir: 1, ground: false, plat: -1, gx: 0, gy: 0, wall: 0, head: 0, hx: 0, hy: 0, drop: 0,
    size: o.size || 0, gear: o.gear || '', shield: !!o.shield, star: 0, inv: 0, state: 'play', st: 0, how: '', crouch: false, skid: false, climb: false, swim: L.swim,
    jb: 0, co: 0, sprung: false, glide: false, stroke: 0, throwT: 9, landT: 9, air: 0, combo: 0, ft: 0, pj: true, pa: true, pu: true, pd: true, a: null, phase: 0,
  };
  if (!c) { h.state = 'intro'; h.how = s.how; const q = h; if (s.how === 'walk') { q.x = s.x - 4; q.vx = 4.5; } else if (s.how === 'ladderup') q.y = s.y - 5; else if (s.how === 'ladderdown') q.y = s.y + 8; else if (s.how === 'pipe') q.y = s.y - 1.9; else if (s.how === 'fall' || s.how === 'swim') q.y = s.y + 9; q.tx = s.x; q.ty = s.y; }
  return h;
}

export function stepHero(w, inp) {
  const h = w.hero, j = inp.jump && !h.pj, a = inp.act && !h.pa, u = inp.u && !h.pu, d = inp.d && !h.pd;
  h.pj = inp.jump; h.pa = inp.act; h.pu = inp.u; h.pd = inp.d;
  h.st += DT; h.throwT += DT; h.landT += DT; if (h.drop > 0) h.drop -= DT;
  if (h.inv > 0) h.inv -= DT;
  if (h.missT > 0 && (h.missT -= DT) <= 0) h.miss = -1;
  if (h.star > 0) { h.star -= DT; if (h.star <= 0) { h.star = 0; h.inv = Math.max(h.inv, 0.6); w.say('staroff', h.x, h.y); } }
  switch (h.state) {
    case 'intro': return intro(w, h);
    case 'pipe': return inPipe(w, h);
    case 'door': return inDoor(w, h);
    case 'goal': return goal(w, h);
    case 'dead': return dead(w, h);
  }
  if (h.climb) climb(w, h, inp, j); else if (h.swim) swim(w, h, inp, j); else walk(w, h, inp, j, d);
  if (a && h.gear === 'mail' && w.planes.length < 2 && !h.climb) { h.throwT = 0; const v = 12.5 + Math.max(0, h.vx * h.dir) * 0.5; w.planes.push({ x: h.x + h.dir * 0.45, y: h.y + h.h * 0.62, vx: v * h.dir, vy: 1.1, t: 0 }); w.say('throw', h.x, h.y + 1); }
  gather(w, h); if (h.state !== 'play') return;
  if (u) for (const D of w.L.doors) if (D.to && h.ground && Math.abs(h.y - D.y) < 0.2 && Math.abs(h.x - D.x - 0.75) < 0.75) { h.state = 'door'; h.st = 0; h.phase = 0; h.a = D; h.vx = h.vy = 0; w.say('door', D.x + 0.75, D.y); return; }
  if (!h.climb && !h.swim && w.code(Math.floor(h.x), Math.floor(h.y + 0.5)) === T.LADDER && (inp.u || (inp.d && !h.ground))) { h.climb = true; h.vx = h.vy = 0; }
  // the way down (or along) a pipe
  for (const p of w.L.pipes) {
    if (!p.to || p.shut) continue;
    const into = p.dir === 'u' ? h.ground && inp.d && Math.abs(h.y - p.y) < 0.15 && Math.abs(h.x - p.x - 1) < 0.62
      : p.dir === 'd' ? inp.u && Math.abs(h.x - p.x - 1) < 0.55 && h.y + h.h > p.y - 0.35 && h.y + h.h < p.y + 0.05
      : p.dir === 'l' ? inp.r && h.wall === 1 && h.wx === p.x && h.y > p.y - 0.3 && h.y < p.y + 1 : inp.l && h.wall === -1 && h.wx === p.x + p.len - 1 && h.y > p.y - 0.3 && h.y < p.y + 1;
    if (into) { h.state = 'pipe'; h.st = 0; h.phase = 0; h.a = p; h.vx = h.vy = 0; h.crouch = false; w.say('pipe', p.x + 1, p.y); return; }
  }
  const L = w.L, floor = L.swim ? -99 : L.fluidY - 0.45;
  if (h.y < Math.max(floor, -BELOW - 0.5)) { if (L.exit === 'sea' && L.box && h.x > L.box.x) w.finish(); else killHero(w, L.fluid); }
  if (h.x < h.hw) { h.x = h.hw; h.vx = Math.max(0, h.vx); }
  // the edges of a room
  const z = zoneAt(w, h.x); if (z) { if (h.x > z.x1 - h.hw && z.x1 < w.w) { h.x = z.x1 - h.hw; h.vx = Math.min(0, h.vx); } if (h.x < z.x0 + h.hw) { h.x = z.x0 + h.hw; h.vx = Math.max(0, h.vx); } }
}
export function zoneAt(w, x) { for (const z of w.L.zones) if (x >= z.x0 && x < z.x1) return z; return null; }

/** he goes where the thing under him goes, but not into a ceiling: a block or a pulley waits with him, a lift goes on without him */
function ride(w, h) {
  if (!h.ground || h.plat < 0) return; const p = w.plats[h.plat]; if (!p || p.off || p.jump) return; const dx = p.x - p.px; if (dx) w.moveX(h, dx);
  const most = p.y > h.y ? w.under(h, p.y) : p.y; if (most >= p.y) { h.y = p.y; return; }
  if (p.k === 'up' || p.k === 'pair') { h.y = p.y = Math.max(p.py, most); if (p.k === 'pair') { const q = w.plats[p.mate]; p.v = q.v = 0; q.y = p.sum - p.y; } } else { h.y = most; h.ground = false; h.miss = h.plat; h.missT = 0.5; h.plat = -1; }
}
function roomToStand(w, h) { const y1 = Math.floor(h.y + H.bigH - 0.02); for (let y = Math.floor(h.y + 0.13); y <= y1; y++) for (let x = Math.floor(h.x - h.hw + 0.02); x <= Math.floor(h.x + h.hw - 0.02); x++) if (SOLID[w.code(x, y)]) return false; return true; }

function walk(w, h, inp, j, d) {
  ride(w, h);
  const on = h.ground, way = (inp.r ? 1 : 0) - (inp.l ? 1 : 0), slope = on ? w.slopeAt(h.x) : 0;
  if (h.size > 0) { if (on) h.crouch = inp.d || (h.crouch && !roomToStand(w, h)); else if (h.crouch && !inp.d && roomToStand(w, h)) h.crouch = false; } else h.crouch = false;
  h.h = h.size === 0 ? H.smallH : h.crouch ? H.crouchH : H.bigH;
  let top = inp.act ? H.run : H.walk; if (slope * h.vx > 0) top *= Math.max(0.55, 1 - Math.abs(slope) * 0.22); else if (slope * h.vx < 0) top *= 1 + Math.min(0.12, Math.abs(slope) * 0.08);
  h.skid = false; const v = Math.abs(h.vx), s = Math.sign(h.vx);
  if (on) {
    if (way && !h.crouch) {
      h.dir = way;
      if (h.vx * way < 0) { h.vx += way * H.skid * DT; h.skid = v > 2.6; }
      else if (v < top) h.vx = way * Math.min(top, v + (v < H.walk ? H.accWalk : H.accRun) * DT);
      else h.vx = way * Math.max(top, v - H.stop * DT);
    } else h.vx = s * Math.max(0, v - (h.crouch ? 11 : H.stop) * DT);
  } else if (way) {
    if (!h.crouch && h.throwT > 0.2) h.dir = way; const lim = Math.max(H.walk, Math.min(H.run, inp.act ? H.run : v));
    if (h.vx * way < 0) h.vx += way * H.airAcc * 1.6 * DT; else if (v < lim) h.vx = way * Math.min(lim, v + H.airAcc * DT);
  } else h.vx = s * Math.max(0, v - H.airStop * DT);
  // jumping: a press just before landing counts, and so does one just after running off an edge
  h.jb = j ? H.buffer : h.jb - DT; h.co = on ? H.coyote : h.co - DT;
  if (h.jb > 0 && h.co > 0) {
    if (inp.d && on && !h.vx && w.code(Math.floor(h.x), Math.floor(h.y - 0.1)) === T.SEMI) { h.drop = 0.22; h.jb = 0; h.ground = false; }
    else { const f = Math.min(1, Math.max(0, (Math.abs(h.vx) - H.walk) / (H.run - H.walk))); h.vy = H.jump + (H.jumpRun - H.jump) * f; const p = h.plat >= 0 && w.plats[h.plat]; if (p && !p.off && !p.jump) h.vy += Math.max(0, (p.y - p.py) / DT) * 0.5; h.ground = false; h.plat = -1; h.jb = h.co = 0; h.sprung = false; w.say('jump', h.x, h.y); }
  }
  h.glide = false;
  if (h.vy > 0) h.vy -= (inp.jump || h.sprung ? H.rise : H.cut) * DT;
  else { h.sprung = false; h.vy = Math.max(-H.maxFall, h.vy - H.fall * DT); if (h.gear === 'leaf' && inp.jump && !on && h.air > 0.12 && h.vy < -H.glide) { h.vy = Math.min(-H.glide, h.vy + 95 * DT); h.glide = true; } }
  w.moveX(h, h.vx * DT); if (h.wall && h.wall === Math.sign(h.vx)) h.vx = 0;
  land(w, h, inp);
}

function land(w, h, inp) {
  const fell = h.vy, was = h.ground, on = w.moveY(h, h.vy * DT, { nudge: h.vy > 0 });
  if (h.head) { h.vy = Math.min(h.vy, -1.2); w.bump(h.hx, h.hy, 'hero'); }
  if (h.ground) {
    h.air = 0; h.vy = 0; h.combo = 0; if (!was) { h.landT = 0; if (fell < -7) w.say('land', h.x, h.y, { v: -fell }); }
    if (on > 0) {
      const x0 = Math.floor(h.x - h.hw + 0.05), x1 = Math.floor(h.x + h.hw - 0.05);
      for (let x = x0; x <= x1; x++) if (w.code(x, h.gy) === T.FRAGILE) w.tread(x, h.gy);
      if (on === T.BOUNCE) { const high = inp.jump || h.jb > 0; h.vy = high ? H.bounceHigh : H.bounce; h.sprung = true; h.ground = false; h.co = 0; h.jb = 0; w.say('bounce', h.gx, h.gy, { high }); }
      if (on === T.BUTTON) { w.set(h.gx, h.gy, T.USED); h.vy = 9; h.sprung = true; h.ground = false; w.press(); }
    }
  } else h.air += DT;
}

function swim(w, h, inp, j) {
  ride(w, h); const way = (inp.r ? 1 : 0) - (inp.l ? 1 : 0), max = inp.act ? H.swimMax * 1.35 : H.swimMax; if (way) h.dir = way;
  h.h = h.size ? 1.25 : H.smallH; h.crouch = false; h.stroke -= DT;
  const v = Math.abs(h.vx), s = Math.sign(h.vx);
  if (way) { if (h.vx * way < 0 || v < max) h.vx += way * H.swimAcc * DT * (h.vx * way < 0 ? 1.6 : 1); else h.vx = way * Math.max(max, v - 6 * DT); } else h.vx = s * Math.max(0, v - (h.ground ? 16 : 5) * DT);
  if (j || (inp.jump && h.stroke <= -0.12)) { h.vy = Math.max(h.vy, 0) * 0.4 + H.swimUp; h.stroke = 0.26; h.ground = false; w.say('stroke', h.x, h.y); }
  if (inp.u && !inp.jump) h.vy += 15 * DT;
  h.vy -= (inp.d ? 21 : H.swimGrav) * DT; h.vy = Math.max(inp.d ? -5 : -H.swimSink, Math.min(H.swimUp, h.vy));
  w.moveX(h, h.vx * DT); if (h.wall) h.vx = 0;
  const top = w.top - 1.2; if (h.y + h.h > top && h.vy > 0) h.vy = 0;
  const on = w.moveY(h, h.vy * DT); if (h.head) { h.vy = 0; w.bump(h.hx, h.hy, 'hero'); } if (h.ground) { h.vy = 0; if (on === T.FRAGILE) w.tread(h.gx, h.gy); }
}

function climb(w, h, inp, j) {
  h.x += (Math.floor(h.x) + 0.5 - h.x) * 0.3; h.vx = 0; h.ground = false; h.vy = ((inp.u ? 1 : 0) - (inp.d ? 1 : 0)) * H.climb;
  if (j) { h.climb = false; h.vy = H.jump * 0.8; const way = (inp.r ? 1 : 0) - (inp.l ? 1 : 0); h.vx = way * H.walk; if (way) h.dir = way; w.say('jump', h.x, h.y); return; }
  w.moveY(h, h.vy * DT); if (h.ground && h.vy < 0) h.climb = false; if (w.code(Math.floor(h.x), Math.floor(h.y + 0.45)) !== T.LADDER) h.climb = false;
}

/** coins, spikes, letters, posts */
function gather(w, h) {
  const x0 = Math.floor(h.x - h.hw), x1 = Math.floor(h.x + h.hw), y0 = Math.floor(h.y + 0.05), y1 = Math.floor(h.y + h.h - 0.05);
  for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++) {
    const c = w.code(x, y);
    if (c === T.COIN) { w.set(x, y, T.NONE); w.addCoin(1); w.say('coin', x + 0.5, y + 0.5); }
    else if (c === T.SPIKE && h.y < y + 0.62 && h.x + h.hw > x + 0.14 && h.x - h.hw < x + 0.86) hurtHero(w, 'spike');
    else if (c === T.SPIKE_DOWN && h.y + h.h > y + 0.38 && h.x + h.hw > x + 0.14 && h.x - h.hw < x + 0.86) hurtHero(w, 'spike');
  }
  for (const p of w.plats) if (p.spike && Math.abs(p.x + p.w / 2 - h.x) < p.w / 2 + h.hw - 0.12) { if (p.spike === 'u' ? h.y < p.y + 0.55 && h.y + h.h > p.y - 0.2 : h.y + h.h > p.y - 1.05 && h.y < p.y - 0.4) hurtHero(w, 'spike'); }
  if (h.shield && (w.tick & 1)) { const cx = Math.floor(h.x), cy = Math.floor(h.y + 0.6); for (let y = cy - 3; y <= cy + 3; y++) for (let x = cx - 3; x <= cx + 3; x++) if (w.code(x, y) === T.COIN) { w.set(x, y, T.NONE); w.items.push({ k: 'coin', x: x + 0.5, y: y + 0.5, hw: 0.3, h: 0.6, t: 0, rise: 0 }); } }
  w.L.letters.forEach((l, i) => { if (!w.got[i] && Math.abs(l.x - h.x) < 0.5 + h.hw && l.y < h.y + h.h && l.y + 1 > h.y) { w.got[i] = true; w.say('letter', l.x, l.y + 0.5, { i }); } });
  w.L.checks.forEach((c, i) => { if (i > w.check && h.x > c.x - 0.4 && h.x < c.x + 6 && Math.abs(h.y - c.y) < 7) { w.check = i; w.say('check', c.x, c.y, { i }); if (h.size === 0) givePower(w, 'bun', h.x, h.y, true); } });
  const b = w.L.box; if (b && Math.abs(b.x + 0.5 - h.x) < 0.52 + h.hw && h.y < b.y + 1.02 && h.y + h.h > b.y - 0.06 && !w.locked()) w.finish();
}

export function givePower(w, k, x, y, quiet) {
  const h = w.hero;
  if (k === 'up') { w.say('life', x, y); return; }
  if (k === 'star') { h.star = 10; w.say('star', x, y); return; }
  if (k === 'shield') { h.shield = true; w.say('shield', x, y); return; }
  const same = (k === 'bun' && h.size > 0) || (k === h.gear);
  if (same) { w.addCoin(5); w.say('extra', x, y); return; }
  if (h.size === 0) { h.size = 1; h.h = h.swim ? 1.25 : H.bigH; if (!roomToStand(w, h) && !h.swim) { h.crouch = true; h.h = H.crouchH; } }
  if (k === 'mail' || k === 'leaf') h.gear = k;
  w.say('power', x, y, { k }); if (!quiet) { w.freeze = 0.42; h.ft = 0; }
}

export function hurtHero(w, how) {
  const h = w.hero; if (h.state !== 'play' || h.inv > 0 || h.star > 0) return false;
  if (h.shield) { h.shield = false; h.inv = 1.3; w.say('shieldoff', h.x, h.y); return true; }
  if (h.size > 0) { if (h.gear) h.gear = ''; else { h.size = 0; h.h = H.smallH; h.crouch = false; } h.inv = 2.1; w.freeze = 0.34; h.ft = 0; w.say('hurt', h.x, h.y, { how }); return true; }
  killHero(w, how); return true;
}
export function killHero(w, how) {
  const h = w.hero; if (h.state === 'dead') return;
  h.state = 'dead'; h.st = 0; h.how = how; h.vx = h.vy = 0; h.climb = false; h.star = 0; h.shield = false; w.say('die', h.x, h.y, { how });
}
function dead(w, h) {
  if (h.how === 'water' || h.how === 'lava') { if (h.st > 0.1) h.y -= 1.2 * DT; return; }
  if (h.how === 'void') { h.vy = Math.max(-H.maxFall, h.vy - 40 * DT); h.y += h.vy * DT; return; }
  if (h.st < 0.42) return; if (!h.phase) { h.phase = 1; h.vy = 15; } h.vy = Math.max(-H.maxFall, h.vy - 42 * DT); h.y += h.vy * DT;
}

function intro(w, h) {
  const t = h.st;
  switch (h.how) {
    case 'walk': h.vx = 4.5; w.moveX(h, h.vx * DT); h.vy -= 40 * DT; w.moveY(h, h.vy * DT); if (h.ground) h.vy = 0; if (h.x >= h.tx) h.state = 'play'; break;
    case 'ladderup': h.climb = true; h.vy = 3.6; h.y += h.vy * DT; if (h.y >= h.ty) { h.y = h.ty; h.climb = false; h.vy = 0; h.state = 'play'; } break;
    case 'ladderdown': h.climb = true; h.vy = -4.2; h.y += h.vy * DT; if (h.y <= h.ty) { h.y = h.ty; h.climb = false; h.vy = 0; h.state = 'play'; } break;
    case 'pipe': if (t > 0.35) h.y = Math.min(h.ty, h.y + 2.6 * DT); if (h.y >= h.ty) h.state = 'play'; break;
    case 'door': if (t > 0.9) h.state = 'play'; break;
    case 'swim': if (!h.phase) h.vy = Math.max(-9, h.vy - 30 * DT); else h.vy += (-2.2 - h.vy) * 0.05; if (h.y + h.h < w.top - 1.2 && !h.phase) { h.phase = 1; w.say('splash', h.x, w.top - 1.2); } h.y += h.vy * DT; if (h.phase && h.vy > -2.6) h.state = 'play'; break;
    case 'fall': h.vy = Math.max(-H.maxFall, h.vy - 40 * DT); w.moveY(h, h.vy * DT); if (h.ground) { h.vy = 0; w.say('land', h.x, h.y, { v: 12 }); h.state = 'play'; } break;
    default: h.state = 'play';
  }
  if (h.state === 'play') h.st = 0;
}

function inPipe(w, h) {
  const p = h.a, q = w.L.pipes.find(z => z.id === p.to), out = { u: [0, 1], d: [0, -1], l: [-1, 0], r: [1, 0] };
  if (h.phase === 0) { const o = out[p.dir]; if (o[1]) h.x += (p.x + 1 - h.x) * 0.25; h.x -= o[0] * 2.2 * DT; h.y -= o[1] * (h.h + 0.4) / 0.6 * DT; if (h.st > 0.62) { h.phase = 1; h.st = 0; w.say('dark', h.x, h.y); } }
  else if (h.phase === 1) { if (h.st > 0.34) { h.phase = 2; h.st = 0; const o = out[q.dir]; h.x = o[0] ? (o[0] > 0 ? q.x + q.len - 0.6 : q.x + 0.6) : q.x + 1; h.y = q.dir === 'u' ? q.y - h.h - 0.1 : q.y; if (o[0]) h.dir = o[0]; w.say('warp', h.x, q.y); w.say('pipe', h.x, q.y); } }
  else { const o = out[q.dir]; h.x += o[0] * 2.4 * DT; h.y += o[1] * (h.h + 0.1) / 0.55 * DT; if (h.st > 0.55) { if (q.dir === 'u') h.y = q.y; if (q.dir === 'd') h.y = q.y - h.h - 0.02; h.state = 'play'; h.st = 0; h.ground = q.dir === 'u'; h.plat = -1; } }
}
function inDoor(w, h) {
  const D = h.a, E = w.L.doors.find(z => z.id === D.to);
  if (h.phase === 0) { h.x += (D.x + 0.75 - h.x) * 0.2; if (h.st > 0.5) { h.phase = 1; h.st = 0; w.say('dark', h.x, h.y); } }
  else if (h.phase === 1) { if (h.st > 0.34) { h.phase = 2; h.st = 0; h.x = E.x + 0.75; h.y = E.y; w.say('warp', h.x, h.y); w.say('door', h.x, h.y); } }
  else if (h.st > 0.4) { h.state = 'play'; h.st = 0; h.ground = true; h.plat = -1; }
}

function goal(w, h) {
  const L = w.L, to = L.exitTo; h.climb = false;
  if (h.swim) {                                              // to the mouth of the pipe, and in
    if (h.st < 1) { h.vx *= 0.9; h.vy *= 0.9; h.x += h.vx * DT; h.y += h.vy * DT; return; }
    const gx = to - 0.9, gy = L.exitY + 0.35; h.dir = 1; if (h.phase < 7) { const dx = gx - h.x, dy = gy - h.y, d = Math.hypot(dx, dy); h.vx += (dx / (d || 1) * Math.min(5, d * 4) - h.vx) * 0.14; h.vy += (dy / (d || 1) * Math.min(5, d * 4) - h.vy) * 0.14; h.x += h.vx * DT; h.y += h.vy * DT; if (d < 0.2) { h.phase = 7; h.ft = 0; w.say('pipe', to, gy); } }
    else { h.ft += DT; h.x += 2.6 * DT; if (h.ft > 0.9) end(w, h); } return;
  }
  if (h.phase !== 9) {
    const go = h.st > 1.15, near = to != null && Math.abs(h.x - to) < 0.12; ride(w, h);
    if (go && L.exit !== 'hold' && !near) { h.dir = to != null && to < h.x ? -1 : 1; h.vx += (5 * h.dir - h.vx) * 0.12; } else h.vx *= 0.8;
    w.moveX(h, h.vx * DT); if (h.wall && h.ground && go) { h.vy = 14; h.ground = false; h.sprung = true; }
    h.vy = Math.max(-H.maxFall, h.vy - (h.vy > 0 ? H.rise : H.fall) * DT); w.moveY(h, h.vy * DT); if (h.ground) h.vy = 0;
    const rungs = L.exit === 'ladder' || L.exit === 'ladderdown'; if (go && near && (h.ground || rungs)) { h.x = to; if (rungs) { h.phase = 9; h.st = 0; } else if (L.exit === 'door') { h.phase = 8; h.vx = 0; if (!h.a) { h.a = { x: to - 0.75, y: h.y }; h.st = 1.2; w.say('door', to, h.y); } if (h.st > 1.8) end(w, h); } else if (h.st > 2) end(w, h); }
    if (h.st > 4.6 || h.x > w.w + 1 || (L.exit === 'sea' && h.y < L.fluidY - 0.6)) { if (L.exit === 'sea') w.say('splash', h.x, h.y); end(w, h); }
  } else { h.climb = true; h.vy = L.exit === 'ladder' ? 4.2 : -4.2; h.y += h.vy * DT; if (h.st > 1.9) end(w, h); }
}
function end(w, h) { if (!w.done) { w.done = true; w.say('done', h.x, h.y); } h.vx = h.vy = 0; }
