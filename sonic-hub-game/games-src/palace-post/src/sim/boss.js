/* The last one: a porcupine as tall as a door, in the room behind which box 22 hangs. He walks and throws hammers,
   then curls up and rolls; a roll that ends at a wall leaves him sitting there with his head down, and that is the
   moment to jump on it. Three times. After the second he shakes his quills loose and they come down like rain. */

import { DT, HERO, GRAV } from './const.js';
import { hurtHero } from './hero.js';
import { bounce } from './foes.js';

export function newKing(w, d, id) {
  return { id, k: 'king', x: d.x, y: d.y, x0: d.from !== undefined ? d.x + d.from : d.x - 9, x1: d.to !== undefined ? d.x + d.to : d.x + 9, vx: 0, vy: 0, hw: 0.8, h: 2.7, dir: -1, st: 'wait', t: 0, n: 0, hp: 3, hurt: 0, chip: 0, rolls: 0, ground: true, plat: -1, awake: false, dead: false, gone: false, stay: true, wall: 0, head: 0, gx: 0, gy: 0, safe: 0, ph: 0 };
}
const hammer = (w, f, vx, vy) => w.shots.push({ k: 'hammer', x: f.x + f.dir * 0.6, y: f.y + 2.1, vx, vy, g: 24, t: 0, hw: 0.32, h: 0.6 });

export function stepKing(w, f) {
  const h = w.hero, near = Math.abs(h.x - f.x); f.hurt = Math.max(0, f.hurt - DT); const rage = 3 - f.hp;
  if (f.dead) { f.vy -= 30 * DT; w.moveY(f, f.vy * DT); if (f.ground) f.vy = 0; return; }
  if (f.st === 'wait') { f.dir = h.x < f.x ? -1 : 1; if (near < 11 && h.x > f.x0 - 1.5) { f.st = 'roar'; f.t = 0; w.say('roar', f.x, f.y + 2); } return; }
  f.vy = Math.max(-18, f.vy - GRAV * DT);
  const go = (st) => { f.st = st; f.t = 0; f.n = 0; };
  switch (f.st) {
    case 'roar': if (f.t > 1.3) go('walk'); break;
    case 'walk': {
      f.dir = h.x < f.x ? -1 : 1; const want = near > 6.5 ? f.dir * 1.7 : near < 4 ? -f.dir * 1.5 : Math.sin(w.t * 1.7) * 1.2; f.vx += (want - f.vx) * 0.08; w.moveX(f, f.vx * DT);
      const gap = 0.52 - rage * 0.07, many = 3 + rage; if (f.t > 0.7 + f.n * gap && f.n < many) { f.n++; hammer(w, f, f.dir * (2.6 + (f.n % 3) * 1.7 + Math.min(4, near * 0.28)), 11.5 + (f.n % 2) * 2.2); w.say('hurl', f.x, f.y + 2); }
      if (f.ground && f.n === many && f.t > 0.7 + many * gap + 0.35) { f.rolls++; go(rage >= 2 && f.rolls % 2 === 0 ? 'shake' : 'curl'); w.say('curl', f.x, f.y); }
      break;
    }
    case 'curl': f.vx *= 0.8; if (f.t > 0.85 - rage * 0.12) { f.dir = h.x < f.x ? -1 : 1; go('roll'); f.legs = 1 + (rage > 0 ? 1 : 0); w.say('roll', f.x, f.y); } break;
    case 'roll': {
      f.h = 1.7; f.hw = 0.82; f.vx = f.dir * Math.min(10.5 + rage, f.t * 22); w.moveX(f, f.vx * DT); const edge = f.dir > 0 ? f.x > f.x1 : f.x < f.x0;
      if (f.wall || edge) { w.say('crash', f.x + f.dir, f.y + 1); f.legs--; if (f.legs > 0) { f.dir = -f.dir; f.t = 0.2; f.vy = 7; } else { f.vy = 6; go('dizzy'); f.h = 1.9; f.hw = 0.8; w.say('dizzy', f.x, f.y + 2); } }
      break;
    }
    case 'dizzy': f.vx *= 0.9; w.moveX(f, -f.dir * Math.max(0, 1.6 - f.t * 3) * DT); if (f.t > 3.1 - rage * 0.35) { f.h = 2.7; go('walk'); } break;
    case 'shake': { f.vx *= 0.8; if (f.t > 0.7 && f.n < 9) { const k = Math.floor((f.t - 0.7) / 0.16); if (k > f.n - 1 && f.n < 9) { f.n++; const span = f.x1 - f.x0, x = f.x0 + span * (((f.n * 0.382) % 1) * 0.94 + 0.03); w.shots.push({ k: 'quill', x, y: f.y + 11, vx: 0, vy: -1.5, g: 15, t: 0, hw: 0.16, h: 1, floor: f.y }); if (f.n === 1) w.say('shake2', f.x, f.y); } } if (f.t > 3.2) go('walk'); break; }
    case 'ouch': if (f.t > 0.9) { f.h = 2.7; go(f.hp === 1 ? 'shake' : 'walk'); } break;
  }
  w.moveY(f, f.vy * DT); if (f.ground) f.vy = 0;
  if (h.state !== 'play' || Math.abs(h.x - f.x) > h.hw + f.hw - 0.12 || h.y > f.y + f.h - 0.05 || h.y + h.h < f.y + 0.1 || f.hurt > 0) return;
  if (f.st === 'dizzy' && !h.ground && h.vy < 1 && h.y > f.y + f.h * 0.4) { bounce(w, h, f); hitKing(w, f, 'stomp', h.dir); return; }
  if (f.st === 'dizzy' || f.st === 'ouch') { h.vx = Math.sign(h.x - f.x) * 4; return; }
  hurtHero(w, 'king');
}
export function hitKing(w, f, how) {
  if (f.dead || how === 'bump' || how === 'shell' || how === 'star') return;
  if (how === 'plane') { if (f.st === 'roll' || f.st === 'curl') { w.say('clang', f.x, f.y + 1); return; } f.chip += f.st === 'dizzy' ? 0.34 : 0.17; w.say('chip', f.x, f.y + 1.6); if (f.chip < 1) return; f.chip = 0; }
  f.hp--; f.hurt = 1.1; f.chip = 0; f.vx = 0; w.shots.length = 0;
  if (f.hp <= 0) { f.dead = true; f.st = 'down'; f.t = 0; f.vy = 8; f.h = 1.6; w.say('kingdown', f.x, f.y + 1.4); w.open = true; }
  else { f.st = 'ouch'; f.t = 0; f.h = 1.9; w.say('kinghurt', f.x, f.y + 1.6, { hp: f.hp }); }
}
export { HERO };
