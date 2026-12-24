/* node atlas_feet.mjs [../data/atlas_hn.json] [../cityfull] : every spot of the list against the squares' walk net (engine/city/work.js: `walk`), written back.
   A spot stands well where its cell and the eight round it are open, where it is no roadway (a walk, a square, a median, green; or a lane of its own kind)
   and where one can go on from it over 500 m² at least. One that does not is moved to the nearest cell of a walk (or of a lane, for a spot in one) within 45 m that does
   and has 2 m free before it, and turned to what it looks at (its `src`: "looking at x, z"). Prints every move; ends with 1 when a spot found no such place. */
import fs from 'fs'; import path from 'path';
const here = path.dirname(new URL(import.meta.url).pathname), file = path.resolve(process.argv[2] || here + '/../data/atlas_hn.json'), dir = path.resolve(process.argv[3] || here + '/../cityfull') + '/', web = here + '/../web2/';
const { cityWork } = await import(web + 'work.js'), { ears } = await import(web + 'ears.js'), { RULES, resolve } = await import(web + 'rules.js'), { HOURS } = await import(web + 'hours.js');
globalThis.fetch = async u => { const f = dir + u; return fs.existsSync(f) ? { ok: true, arrayBuffer: async () => { const b = fs.readFileSync(f); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); } } : { ok: false, status: 404 }; };
const read = f => JSON.parse(fs.readFileSync(f, 'utf8')), kit = read(dir + 'kit.json'), W = cityWork(ears()); await W.init({ base: '', kit, rules: resolve({ ...RULES, rows: {} }, kit), suns: ['sang', 'chieu'].map(h => HOURS[h].sun.dir), index: { blocks: read(dir + 'index.json').blocks } });
const TS = 200, N = 400, sq = new Map();
/** a square's net and its streets' middle lines, or null where the city has none */
async function net(i, j) { const k = i + '_' + j; if (!sq.has(k)) { const q = await W.square({ i, j }); sq.set(k, q && { walk: q.ground.walk, ways: q.ways.map(([kind, half, , p]) => [kind & 3, half, p]) }); } return sq.get(k); }
/** the cell of half a metre at column c, row r of the whole city: 0 closed, 1 roadway, 2 walk, 3 green, 4 lane; -1 no square */
async function cell(c, r) {
  const i = Math.floor(c / N), j = Math.floor(r / N), q = await net(i, j); if (!q) return -1;
  const v = q.walk[(r - j * N) * N + c - i * N]; if (v !== 1) return v;
  const x = (c + 0.5) / 2 - i * TS, z = (r + 0.5) / 2 - j * TS; let best = 1e9, lane = false;
  for (const [kind, half, p] of q.ways) for (let a = 0; a + 3 < p.length; a += 2) { const dx = p[a + 2] - p[a], dz = p[a + 3] - p[a + 1], t = Math.max(0, Math.min(1, ((x - p[a]) * dx + (z - p[a + 1]) * dz) / (dx * dx + dz * dz || 1))), d = Math.hypot(p[a] + dx * t - x, p[a + 1] + dz * t - z) - half; if (d < best) { best = d; lane = kind === 3; } }
  return lane ? 4 : 1;
}
const SAY = { '-1': 'no square there', 0: 'closed', 1: 'in the roadway' };
/** what is wrong with a place (nothing: null) */
async function wrong(c, r) {
  const v = await cell(c, r); if (v < 2) return SAY[v];
  for (let b = -1; b < 2; b++) for (let a = -1; a < 2; a++) if (await cell(c + a, r + b) < 1) return 'against a wall or a trunk';
  const seen = new Set([c + ',' + r]), todo = [[c, r]]; while (todo.length && seen.size < 2000) { const [x, y] = todo.pop(); for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const k = (x + a) + ',' + (y + b); if (!seen.has(k) && await cell(x + a, y + b) > 0) { seen.add(k); todo.push([x + a, y + b]); } } }
  return seen.size < 2000 ? `shut in (${seen.size / 4 | 0} m²)` : null;
}
const list = read(file); let moved = 0, lost = 0, n = 0;
for (const e of list) for (const s of e.spots) {
  n++; const [x, z, head, y] = s.foot, c = Math.floor(x * 2), r = Math.floor(z * 2), why = await wrong(c, r); if (!why) continue;
  const at = /looking at (-?[\d.]+), (-?[\d.]+)/.exec(s.src), turn = (a, b) => at ? Math.round((Math.atan2(at[1] - a, -(at[2] - b)) * 180 / Math.PI + 360) % 360) : head, near = []; let to = null;
  for (let b = -90; b <= 90; b++) for (let a = -90; a <= 90; a++) { const d = Math.hypot(a, b); if (d <= 90) near.push([d, a, b]); } near.sort((p, q) => p[0] - q[0]);
  let side = null;                                                                      // (the nearest good place in a lane: taken where no walk is within 10 m of being as near)
  for (const [d, a, b] of near) {
    if (side && d > side[0] + 20) break; const v = await cell(c + a, r + b); if (v !== 2 && (v !== 4 || side)) continue;
    const X = (c + a + 0.5) / 2, Z = (r + b + 0.5) / 2, h = turn(X, Z), q = h * Math.PI / 180; let free = true; for (let m = 0.5; m <= 2 && free; m += 0.5) free = await cell(Math.floor((X + Math.sin(q) * m) * 2), Math.floor((Z - Math.cos(q) * m) * 2)) > 0;
    if (!free || await wrong(c + a, r + b)) continue; const p = [Math.round(X * 100) / 100, Math.round(Z * 100) / 100, h, y]; if (v === 4) side = [d, p]; else { to = p; break; }
  }
  to ||= side && side[1];
  if (to) { console.log(`moved ${e.id} / ${s.id}: ${why}; ${x}, ${z} (${head}°) -> ${to[0]}, ${to[1]} (${to[2]}°), ${Math.hypot(to[0] - x, to[1] - z).toFixed(1)} m`); s.foot = to; moved++; } else { console.log(`NO PLACE ${e.id} / ${s.id}: ${why}; ${x}, ${z}: nothing open within 45 m, left as it is`); lost++; }
}
const js = v => Array.isArray(v) ? '[' + v.map(js).join(', ') + ']' : v && typeof v === 'object' ? '{' + Object.entries(v).map(([k, w]) => JSON.stringify(k) + ': ' + js(w)).join(', ') + '}' : JSON.stringify(v);
if (moved) fs.writeFileSync(file, '[\n' + list.map(js).join(',\n') + '\n]\n');
console.log(`${n} spots of ${list.length} places, ${n - moved - lost} stand well, ${moved} moved, ${lost} without a place; ${sq.size} squares read in ${dir}`); process.exit(lost ? 1 : 0);
