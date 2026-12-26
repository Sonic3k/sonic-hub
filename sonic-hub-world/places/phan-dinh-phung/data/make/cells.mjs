// node cells.mjs <folder>: every spot one can walk to in each of the times, [x, z, floor], into <folder>/cells-<time>.json: where holes.py looks from. The same flood as in ../../checks.mjs
import fs from 'node:fs'; import * as P from '../../plan.js'; import { SOLIDS } from '../../solids.js'; import { TIMES } from '../../times.js';
const SOUTH = { k05: 'cu', k07: 'cu', k08: 'dang', k10: 'moi' }, out = process.argv[2] || '.', R = 0.19, S = 0.3, B = P.BOUNDS;
for (const phase of ['k07', 'k08', 'k10']) {
  const solids = [...TIMES[phase].flatMap(n => SOLIDS[n]), ...P.WALLS[SOUTH[phase]]], seen = new Map(), q = [];
  const shut = (x, z, y) => x < B.x0 || x > B.x1 || z < B.z0 || z > B.z1 || solids.some(s => x + R > s[0] && x - R < s[3] && z + R > s[2] && z - R < s[5] && y + 1.45 > s[1] && y + 0.3 < s[4]);
  const v = P.VIEWS.cua.pose, start = [Math.round(v[0] / S), Math.round(v[2] / S)]; q.push([...start, 0]); seen.set(start.join(), [0]);
  while (q.length) { const [i, j, y] = q.pop(); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const x = (i + a) * S, z = (j + b) * S, h = P.floorAt(x, z, y, SOUTH[phase]); if (y - h > 0.6 || shut(x, z, h)) continue; const k = (i + a) + ',' + (j + b), got = seen.get(k) || []; if (got.some(g => Math.abs(g - h) < 0.4)) continue; got.push(h); seen.set(k, got); q.push([i + a, j + b, h]); } }
  fs.writeFileSync(`${out}/cells-${phase}.json`, JSON.stringify([...seen].flatMap(([k, h]) => h.map(y => [...k.split(',').map(v => +v * S), y]))));
}
