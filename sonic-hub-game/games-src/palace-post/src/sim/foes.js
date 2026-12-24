/* Everybody who is in the way. A level names them (e kind x y …), this file says how each one goes about it.

     pot      a flowerpot on two feet: walks on, over any edge            tort / tortp   tortoise; the plain one turns at an edge
     helm     a tin helmet: paper planes bounce off it                    wtort hops along, wtortp hovers up and down
     thorn    a crown of thorns: not to be jumped on                      jelly          swims after you in beats
     cannon   shoots darts to whichever side you are on (darts can be jumped on)
     crow     a scarecrow with two boomerangs                             ember          leaps out of the lava
     slime (hops) and wslime, snail and snailp: the palace's own          wick           a candle: jump on it and it is out for a while
     orb      a spiked ball, still or on a rail                           beam           a light gate, on and off
     king     the last one (boss.js)                                                                                       */

import { DT, T, SOLID, HERO, GRAV, FOE_FALL, BELOW } from './const.js';
import { hurtHero } from './hero.js';
import { newKing, stepKing, hitKing } from './boss.js';

const TAU = Math.PI * 2;
const KIND = {
  pot: { hw: 0.42, h: 0.85, sp: 1.9 }, tort: { hw: 0.42, h: 1.0, sp: 1.7, shell: 5.4 }, tortp: { hw: 0.42, h: 1.0, sp: 1.6, turn: true, shell: 5.4 },
  helm: { hw: 0.42, h: 0.78, sp: 1.45, turn: true, shell: 3.6, tough: true }, thorn: { hw: 0.4, h: 0.8, sp: 1.35, turn: true, sharp: true },
  wtort: { hw: 0.42, h: 1.0, sp: 2.2 }, wtortp: { hw: 0.42, h: 1.0, sp: 0 }, slime: { hw: 0.44, h: 0.72, sp: 1.7 }, wslime: { hw: 0.44, h: 0.72, sp: 2 },
  snail: { hw: 0.45, h: 0.82, sp: 0.95, shell: 4.4 }, snailp: { hw: 0.45, h: 0.82, sp: 1.15, turn: true, shell: 4.4 }, wick: { hw: 0.34, h: 1.12, sp: 1.1, turn: true },
  jelly: { hw: 0.44, h: 0.9 }, cannon: { hw: 0.5, h: 1 }, dart: { hw: 0.46, h: 0.62 }, crow: { hw: 0.36, h: 1.55 }, ember: { hw: 0.34, h: 0.7 }, orb: { hw: 0.42, h: 0.84 }, beam: { hw: 0.12, h: 1 },
};
const PLAIN = { wtort: 'tort', wtortp: 'tortp', wslime: 'slime' };

export function newFoe(w, d, id) {
  if (d.k === 'king') return newKing(w, d, id);
  const K = KIND[d.k]; if (!K) throw new Error(`${w.L.name}: nobody is called "${d.k}"`);
  const f = { id, k: d.k, x: d.x, y: d.y, x0: d.x, y0: d.y, vx: 0, vy: 0, hw: K.hw, h: K.h, dir: d.dir ?? -1, st: 'walk', t: 0, ph: (id * 0.37) % 1, ground: false, plat: -1, wall: 0, head: 0, gx: 0, gy: 0, awake: false, dead: false, gone: false, safe: 0, sp: (d.sp ?? K.sp ?? 0) * (0.6 + w.L.pace * 0.4) };
  if (d.turn !== undefined) f.turn = !!d.turn; else f.turn = !!K.turn;
  if (d.k === 'orb') { f.x2 = d.x2 + 0.5; f.y2 = d.y2; f.T = d.T / Math.sqrt(w.L.pace); f.at = d.at; f.touch = false; f.stay = true; if (f.x2 === f.x && f.y2 === f.y) f.still = true; f.y0 = d.y; }
  if (d.k === 'beam') { f.y2 = d.y2; f.on = d.on; f.off = d.off; f.at = d.at; f.touch = false; f.stay = true; f.h = d.y2 - d.y; }
  if (d.k === 'cannon') { f.touch = false; f.stay = true; f.every = (d.t ?? 3.2) / w.L.pace; f.t = f.every * (d.at ?? 0.55); f.only = d.only || 0; }
  if (d.k === 'ember') { f.touch = false; f.stay = true; f.top = d.y; f.T = (d.t ?? 2.9) / w.L.pace; f.t = (d.at ?? 0) * f.T; f.y = w.L.fluidY - 1.6; f.st = 'wait'; }
  if (d.k === 'wtortp') { f.a = d.a ?? 1.9; f.T = (d.t ?? 3.6) / Math.sqrt(w.L.pace); f.ax = d.ax ?? 0; f.at = d.at ?? 0; }
  if (d.k === 'wslime') { f.a = d.r ?? 3.2; f.T = d.t ?? 5.4; }
  if (d.k === 'crow') { f.t = 0.9; f.n = 0; f.reach = d.r ?? 6.6; f.far = 0; }
  return f;
}

function walk(w, f, sp) {
  if (f.ground && f.plat >= 0) { const p = w.plats[f.plat]; if (p && !p.off && !p.jump) { f.x += p.x - p.px; f.y = p.y; } }
  f.vy = Math.max(-FOE_FALL, f.vy - GRAV * DT); w.moveX(f, f.dir * sp * DT); if (f.wall === f.dir) f.dir = -f.dir;
  w.moveY(f, f.vy * DT); if (f.ground) f.vy = 0;
  if (f.turn && f.ground && !w.footing(f.x + f.dir * (f.hw + 0.05), f.y)) f.dir = -f.dir;
  sink(w, f);
}
function sink(w, f) { const y = w.L.swim ? -BELOW : w.L.fluidY - 0.8; if (f.y < y) { f.gone = true; if (y > -BELOW) w.say('plop', f.x, w.L.fluidY); } }
function apart(w, f) { for (const g of w.foes) if (g !== f && g.awake && !g.dead && g.st === 'walk' && g.ground && f.ground && Math.abs(g.x - f.x) < f.hw + g.hw && Math.abs(g.y - f.y) < 0.6) { const s = f.x < g.x || (f.x === g.x && f.id < g.id) ? -1 : 1; f.dir = s; if (g.k !== 'crow') g.dir = -s; } }

export function stepFoe(w, f) {
  f.t += DT; if (f.safe > 0) f.safe -= DT; const h = w.hero;
  if (f.k === 'king') return stepKing(w, f);
  if (f.dead) { if (f.st === 'flat') { if (f.t > 0.55) f.gone = true; } else { f.vy -= 40 * DT; f.x += f.vx * DT; f.y += f.vy * DT; if (f.y < -BELOW - 4 || f.t > 3) f.gone = true; } return; }
  const K = KIND[f.k];
  switch (f.k) {
    case 'pot': case 'tort': case 'tortp': case 'helm': case 'thorn': case 'snail': case 'snailp': case 'wick': case 'slime':
      if (f.st === 'shell') { walk(w, f, 0); if (f.t > K.shell) { f.st = 'walk'; f.t = 0; f.dir = h.x < f.x ? -1 : 1; } }
      else if (f.st === 'slide') {
        f.vy = Math.max(-FOE_FALL, f.vy - GRAV * DT); w.moveX(f, f.dir * (f.k === 'helm' ? 12.6 : 11.4) * DT);
        if (f.wall) { const c = w.code(f.wx, f.wy); if (c === T.BRICK || c === T.PRIZE || c === T.BUTTON) w.bump(f.wx, f.wy, 'shell'); else w.say('knock', f.x, f.y); f.dir = -f.dir; }
        w.moveY(f, f.vy * DT); if (f.ground) f.vy = 0; sink(w, f);
        for (const g of w.foes) if (g !== f && g.awake && !g.dead && g.touch !== false && g.k !== 'king' && Math.abs(g.x - f.x) < f.hw + g.hw && g.y < f.y + f.h && g.y + g.h > f.y) { if (g.st === 'slide') hitFoe(w, f, 'shell', -f.dir); hitFoe(w, g, 'shell', f.dir); }
        if (Math.abs(f.x - h.x) > 30) f.gone = true;
      } else if (f.st === 'out') { walk(w, f, 0.6); if (f.t > 4.6) { f.st = 'walk'; f.t = 0; w.say('light', f.x, f.y + 1); } }
      else { if (f.k === 'slime' && f.ground && f.t > (1.9 + f.ph) / w.L.pace) { f.t = 0; f.vy = 9.2; f.ground = false; } walk(w, f, f.k === 'slime' && !f.ground ? f.sp * 1.5 : f.sp); apart(w, f); }
      break;
    case 'wtort': f.vy = Math.max(-9, f.vy - 25 * DT); w.moveX(f, f.dir * f.sp * DT); if (f.wall) f.dir = -f.dir; w.moveY(f, f.vy * DT); if (f.ground) { f.vy = 10.2; f.ground = false; } sink(w, f); break;
    case 'wtortp': { const u = (w.t / f.T + f.at) * TAU; f.y = f.y0 + f.a * Math.sin(u); f.x = f.x0 + f.ax * Math.cos(u); f.dir = f.ax ? (Math.sin(u) > 0 ? -1 : 1) : h.x < f.x ? -1 : 1; break; }
    case 'wslime': { const u = (w.t / f.T + f.ph) * TAU; f.x = f.x0 + f.a * Math.sin(u); f.y = f.y0 + 0.75 * Math.sin(u * 2.3 + f.ph * 9); f.dir = Math.cos(u) > 0 ? 1 : -1; break; }
    case 'jelly': {
      const dx = h.x - f.x, dy = h.y + 0.4 - f.y; if (f.t > 1.25 + f.ph * 0.3 && Math.abs(dx) < 13) { f.t = 0; f.vx = Math.sign(dx) * Math.min(3.1, 0.9 + Math.abs(dx) * 0.6); f.vy = dy > -0.6 ? 3.6 : 0.9; }
      f.vx *= 0.972; f.vy += (-1.05 - f.vy) * 0.045; w.moveX(f, f.vx * DT); if (f.wall) f.vx = -f.vx * 0.5; w.moveY(f, f.vy * DT); if (f.y + f.h > w.top - 1.3) f.y = w.top - 1.3 - f.h; break;
    }
    case 'cannon': {
      const dx = h.x - f.x, s = Math.sign(dx) || -1; if (Math.abs(dx) > 20 || h.state !== 'play' || (f.only && f.only !== s)) { f.t = Math.min(f.t, f.every * 0.7); break; }
      if (f.t > f.every && Math.abs(dx) > 2.2) { f.t = 0; f.dir = s; const q = newFoe(w, { k: 'dart', x: f.x + s * 0.7, y: f.y + 0.2, dir: s }, 1000 + w.tick); q.awake = true; q.vx = s * 5.1 * (0.7 + w.L.pace * 0.3); w.foes.push(q); w.say('shoot', f.x + s * 0.6, f.y + 0.5, { s, id: f.id }); }
      return;
    }
    case 'dart': f.x += f.vx * DT; if (Math.abs(f.x - h.x) > 25) f.gone = true; break;
    case 'crow': {
      f.dir = h.x < f.x ? -1 : 1; f.vy = Math.max(-FOE_FALL, f.vy - GRAV * DT); const sway = Math.sin(w.t * 1.1 + f.ph * 6) * 0.9; const gx = f.x0 + sway; w.moveX(f, Math.max(-1.6, Math.min(1.6, (gx - f.x) * 4)) * DT);
      w.moveY(f, f.vy * DT); if (f.ground) f.vy = 0; if (f.ground && (f.hop = (f.hop ?? 1.5) - DT) < 0) { f.vy = 13; f.ground = false; f.hop = 2.4 + w.rnd() * 1.6; } sink(w, f);
      if (Math.abs(h.x - f.x) < 13 && f.t > (f.n % 2 ? 0.42 : 2.15 / w.L.pace)) { f.t = 0; f.n++; w.shots.push({ k: 'boom', x: f.x, y: f.y + 1.1, x0: f.x + f.dir * 0.5, y0: f.y + (f.n % 2 ? 1.15 : 0.65), dir: f.dir, t: 0, R: f.reach, T: 2.05, hw: 0.3, h: 0.5, up: f.n % 2 ? 1.5 : 0.75, own: f.id }); w.say('whirl', f.x, f.y + 1); }
      break;
    }
    case 'ember': {
      if (f.st === 'wait') { if (f.t > f.T - 1.2) { f.st = 'up'; f.vy = Math.sqrt(2 * 24 * (f.top - w.L.fluidY + 1.6)); f.t = 0; w.say('ember', f.x, w.L.fluidY); } return; }
      f.vy -= 24 * DT; f.y += f.vy * DT; if (f.y < w.L.fluidY - 1.6 && f.vy < 0) { f.y = w.L.fluidY - 1.6; f.st = 'wait'; f.t = 0; w.say('sizzle', f.x, w.L.fluidY); } break;
    }
    case 'orb': if (!f.still) { const u = 0.5 - 0.5 * Math.cos((w.t / f.T + f.at) * TAU); f.x = f.x0 + (f.x2 - f.x0) * u; f.y = f.y0 + (f.y2 - f.y0) * u; } break;
    case 'beam': { const c = f.on + f.off, u = (w.t + f.at * c) % c; const was = f.st; f.st = u < f.on ? 'on' : u > c - 0.5 ? 'warn' : 'off'; if (f.st === 'on' && was !== 'on') w.say('zap', f.x, f.y, { id: f.id }); if (f.st === 'on' && Math.abs(h.x - f.x) < h.hw + 0.12 && h.y < f.y2 && h.y + h.h > f.y) hurtHero(w, 'beam'); return; }
  }
  touch(w, f, K);
}
function touch(w, f, K) {
  const h = w.hero; if (h.state !== 'play' || Math.abs(h.x - f.x) > h.hw + f.hw - 0.07 || h.y > f.y + f.h - 0.02 || h.y + h.h < f.y + 0.06) return;
  const sharp = K.sharp || f.k === 'ember' || f.k === 'orb' || f.k === 'jelly' || h.swim;
  if (h.star > 0 && f.k !== 'orb' && f.k !== 'ember') { hitFoe(w, f, 'star', Math.sign(f.x - h.x) || h.dir); return; }
  if (f.st === 'shell') { if (f.safe > 0) return; f.st = 'slide'; f.dir = h.x < f.x ? 1 : -1; f.safe = 0.3; f.t = 0; w.say('kick', f.x, f.y); if (h.vy < 0 && h.y > f.y + 0.4) { h.vy = HERO.stomp * 0.8; } return; }
  if (f.st === 'slide' && f.safe > 0) return;
  if (!sharp && h.vy < 1 && !h.ground && h.y > f.y + f.h * 0.38) { bounce(w, h, f); hitFoe(w, f, 'stomp', h.dir); return; }
  if (f.st === 'out') return;
  if (hurtHero(w, f.k) && f.st === 'walk' && f.k !== 'wtortp' && f.k !== 'wslime' && f.k !== 'dart') f.dir = h.x < f.x ? 1 : -1;
}
function bounce(w, h, f) {
  h.vy = h.pj ? HERO.stompHigh : HERO.stomp; h.sprung = !!h.pj; h.y = Math.max(h.y, f.y + f.h - 0.1); h.ground = false; h.combo++; w.say('stomp', f.x, f.y + f.h, { n: h.combo, k: f.k }); if (h.combo >= 7) w.say('life', f.x, f.y + 1.4);
}
export { bounce };

export function hitFoe(w, f, how, dir) {
  if (f.dead) return; const K = KIND[f.k];
  if (f.k === 'king') return hitKing(w, f, how, dir);
  if (how === 'stomp') {
    if (PLAIN[f.k]) { f.k = PLAIN[f.k]; f.turn = !!KIND[f.k].turn; f.st = 'walk'; f.t = 0; f.vy = 0; f.sp = KIND[f.k].sp * (0.6 + w.L.pace * 0.4); f.dir = w.hero.x < f.x ? -1 : 1; w.say('wings', f.x, f.y + 0.7); return; }
    if (K.shell) { f.st = 'shell'; f.t = 0; f.vx = 0; f.safe = 0.28; return; }
    if (f.k === 'wick' && f.st !== 'out') { f.st = 'out'; f.t = 0; f.safe = 0.2; w.say('puff', f.x, f.y + 1.2); return; }
    if (f.k === 'dart') { f.dead = true; f.st = 'flip'; f.t = 0; f.vx *= 0.3; f.vy = 0; return; }
    if (f.k === 'crow') { f.dead = true; f.st = 'flip'; f.t = 0; f.vx = 0; f.vy = 2; w.say('straw', f.x, f.y + 1); return; }
    f.dead = true; f.st = 'flat'; f.t = 0; return;
  }
  if (how === 'plane' && K.tough) { w.say('clang', f.x, f.y + 0.6); return; }
  f.dead = true; f.st = 'flip'; f.t = 0; f.vx = dir * (how === 'plane' ? 2.5 : 4); f.vy = how === 'end' ? 5 : 9.5; if (how !== 'end') w.say('knockout', f.x, f.y + 0.5, { k: f.k });
}

/** boomerangs, hammers, quills */
export function stepShot(w, s) {
  s.t += DT; const h = w.hero;
  if (s.k === 'boom') { const u = s.t / s.T; if (u >= 1) { s.gone = true; return; } s.x = s.x0 + s.dir * s.R * Math.sin(Math.PI * u); s.y = s.y0 + s.up * Math.sin(TAU * u) - 0.2; }
  else { s.vy -= (s.g ?? 26) * DT; s.x += s.vx * DT; s.y += s.vy * DT; if (s.k === 'quill' && s.y <= s.floor) { s.y = s.floor; s.vy = 0; s.g = 0; if (!s.stuck) { s.stuck = true; s.t = 0; w.say('stick', s.x, s.y); } if (s.t > 0.8) s.gone = true; } if (s.y < -BELOW - 2 || s.t > 7) s.gone = true; }
  if (h.state === 'play' && Math.abs(s.x - h.x) < s.hw + h.hw - 0.06 && s.y < h.y + h.h - 0.05 && s.y + s.h > h.y + 0.08 && !(s.stuck && s.t > 0.25)) { if (h.star <= 0) hurtHero(w, s.k); }
}
