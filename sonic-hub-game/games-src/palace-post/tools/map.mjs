#!/usr/bin/env node
/* Prints a level as letters, to read its lie of the land in a terminal: node tools/map.mjs 4 [from] [to] */
import { LEVELS } from '../src/levels/index.js';
import { compile } from '../src/sim/compile.js';
import { BELOW } from '../src/sim/const.js';
import { World } from '../src/sim/world.js';
export function draw(L, a = 0, b = L.w, wide = 100) {
  const G = { 0: ' ', 1: '█', 2: '#', 3: 'B', 4: '?', 5: 'x', 6: '!', 7: 'N', 8: 'H', 9: '=', 10: '^', 11: 'v', 13: '|', 14: 'P', 15: '@', 16: 'O', 20: '·' }, w = new World(L), out = [];
  for (let s = a; s < b; s += wide) { const e = Math.min(b, s + wide), rows = []; for (let y = L.top - 1; y >= -2; y--) { let r = ''; for (let x = s; x < e; x++) { let c = G[L.tiles[(y + BELOW) * L.w + x]]; const h = w.hillY(x + 0.5); if (c === ' ' && h > -99 && y < h) c = y + 1 > h ? '~' : '░'; r += c; } rows.push(r); }
    const put = (x, y, c) => { const i = L.top - 1 - Math.floor(y), j = Math.floor(x) - s; if (rows[i] !== undefined && j >= 0 && j < e - s) rows[i] = rows[i].slice(0, j) + c + rows[i].slice(j + 1); };
    for (const d of L.ents) if (d.k !== 'cannon') put(d.x, d.y, ({ pot: 'p', tort: 't', tortp: 'T', helm: 'h', thorn: 'w', wtort: 'y', wtortp: 'Y', slime: 's', wslime: 'S', snail: 'n', snailp: 'm', wick: 'i', jelly: 'j', crow: 'c', ember: 'e', orb: 'o', beam: 'Z', king: 'K' })[d.k] || 'q'); for (const p of L.plats) { const c = { lift: 'l', rail: 'r', pair: 'u', hover: 'f', swing: 'g', up: 'A', down: 'V' }[p.k]; if (p.k === 'lift') for (let y = Math.max(0, p.y0); y < Math.min(L.top, p.y1); y += 3) put(p.x, y, c); else { put(p.x, p.y - 1, c); if (p.x2 !== undefined) put(p.x2, p.y2 - 1, c); if (p.k === 'hover') { put(p.x - p.dx, p.y - p.dy - 1, c); put(p.x + p.dx, p.y + p.dy - 1, c); } } }
    for (const l of L.letters) put(l.x, l.y, '✉'); for (const c of L.checks) put(c.x, c.y, '⚑'); for (const d of L.doors) put(d.x, d.y, d.to ? 'D' : 'd'); if (L.box) put(L.box.x, L.box.y, '*'); put(L.start.x, L.start.y, 'S');
    let ru = ''; for (let x = s; x < e; x++) ru += x % 10 === 0 ? String(x / 10 % 10 | 0) : x % 5 === 0 ? '+' : '.'; out.push(ru + `   from ${s}`); rows.forEach((r, i) => { if (r.trim() || L.top - 1 - i < 1) out.push(r.trimEnd().padEnd(e - s) + ' ' + (L.top - 1 - i)); }); }
  return out.join('\n');
}
if (process.argv[1].endsWith('tools/map.mjs')) { const [n, a, b] = process.argv.slice(2).map(Number); console.log(draw(compile(LEVELS.find(l => l.n === n)), a || 0, b || undefined)); }
