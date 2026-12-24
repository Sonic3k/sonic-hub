#!/usr/bin/env node
/* Looks for holes: places somebody can get into and not out of, with nothing in them to end it. node tools/holes.mjs [7 …]
   It is a rough look. He jumps four squares high and flies a few to the side; whatever moves, a ladder, an open pipe or a
   door counts as a way out, and so does falling out of the picture. */
import { LEVELS } from '../src/levels/index.js';
import { compile } from '../src/sim/compile.js';
import { T, SOLID, BELOW } from '../src/sim/const.js';
export function holes(L, up = 4, far = 4) {
  if (L.swim) return [];   // whoever swims gets out of anything
  const W = L.w, H = L.top + BELOW, code = (x, y) => (x < 0 || x >= W ? T.STONE : y < 0 || y >= H ? T.NONE : L.tiles[y * W + x]), hill = new Int32Array(W).fill(-1), ways = [], way = (x0, x1, y0, y1) => ways.push([Math.floor(x0), Math.ceil(x1), Math.floor(y0) + BELOW - 1, Math.ceil(y1) + BELOW + 1]);
  for (const h of L.hills) for (let x = Math.max(0, Math.floor(h.x0)); x < Math.min(W, h.x1); x++) hill[x] = Math.max(hill[x], Math.floor(h.hs[Math.max(0, Math.min(h.hs.length - 1, Math.round((x + 0.5 - h.x0) / h.step)))] + 0.5) + BELOW);
  for (const p of L.plats) { const x2 = p.x2 ?? p.x, y2 = p.y2 ?? p.y; if (p.k === 'lift') way(p.x, p.x + p.w, p.y0, p.y1); else if (p.k === 'rail') way(Math.min(p.x, x2), Math.max(p.x, x2) + p.w, Math.min(p.y, y2), Math.max(p.y, y2)); else if (p.k === 'pair') for (const x of [p.x, x2]) way(x, x + p.w, Math.min(p.y, y2) - 1, p.top); else if (p.k === 'hover') way(p.x - p.dx, p.x + p.dx + p.w, p.y - p.dy, p.y + p.dy); else if (p.k === 'swing') way(p.x - p.len, p.x + p.len, p.y - p.len, p.y); else way(p.x, p.x + 1, p.k === 'up' ? p.y : p.y - p.go, p.k === 'up' ? p.y + p.go : p.y); }
  for (const l of L.lads) way(l.x - 1, l.x + 2, l.y0, l.y1); for (const p of L.pipes) if (p.to && !p.shut) way(p.x - 1, p.x + 3, p.y - 1, p.y + 2); for (const d of L.doors) if (d.to) way(d.x, d.x + 2, d.y, d.y + 1);
  const free = (x, y) => !SOLID[code(x, y)] && y >= hill[x], stands = (x, y) => free(x, y) && (SOLID[code(x, y - 1)] || code(x, y - 1) === T.SEMI || y === hill[x]), id = new Int32Array(W * H).fill(-1), spots = [];
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (id[y * W + x] < 0 && stands(x, y)) { const s = { x0: x, x1: x, y, to: new Set(), out: false }; while (s.x1 < W && stands(s.x1, y)) id[y * W + s.x1++] = spots.length; spots.push(s); }
  spots.forEach((s, i) => {   // everywhere he can be in the air after a jump from there
    const seen = new Set(), q = []; for (let x = s.x0; x < s.x1; x++) { q.push([x, s.y]); seen.add(s.y * W + x); }
    while (q.length) { const [x, y] = q.pop(), j = id[y * W + x]; if (j >= 0 && j !== i) s.to.add(j); if (y <= 0 || code(x, y) === T.SPIKE || ways.some(w => x >= w[0] && x < w[1] && y >= w[2] && y <= w[3])) s.out = true; if (y <= 0) continue; for (const [u, v] of [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]) if (u >= Math.max(0, s.x0 - far) && u < Math.min(W, s.x1 + far) && v <= s.y + up && v >= 0 && v < H && !seen.has(v * W + u) && free(u, v)) { seen.add(v * W + u); q.push([u, v]); } }
    if (Math.abs(Math.max(s.x0, Math.min(s.x1 - 1, L.box.x)) - L.box.x) < 3 && L.box.y + BELOW >= s.y && L.box.y + BELOW - s.y <= 6) s.out = true;
  });
  const spread = (key, f) => { for (let more = true; more;) { more = false; for (const s of spots) if (!s[key] && f(s)) s[key] = more = true; } }, inn = new Set(); spread('out', s => [...s.to].some(j => spots[j].out));
  for (const s of spots) if (s.out) for (const j of s.to) if (!spots[j].out) inn.add(j); return [...inn].map(j => ({ x: spots[j].x0, w: spots[j].x1 - spots[j].x0, y: spots[j].y - BELOW }));
}
if (process.argv[1].endsWith('tools/holes.mjs')) { const want = process.argv.slice(2).map(Number); for (const src of LEVELS) if (!want.length || want.includes(src.n)) { const h = holes(compile(src)); console.log(`${String(src.n).padStart(2)} ${src.name.padEnd(18)} ${h.length ? h.map(q => `no way out of x ${q.x} to ${q.x + q.w}, y ${q.y}`).join(' · ') : 'no holes'}`); if (h.length) process.exitCode = 1; } }
