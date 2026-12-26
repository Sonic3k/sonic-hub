// THE CENSUS of a world (B0c): what the bake laid, counted from the tiles themselves — so that nothing he had is lost
// without a word. One measure, used by the bake (world.py writes it), by hand and by places/south-bay/checks.mjs.
//
//   node tools/census.mjs write <world dir> <out.json>            the census of a world's tiles
//   node tools/census.mjs falls [<base.json> <new.json>]          every fall from one to the other, each with its cause if one is written; then every gain, for information
//   node tools/census.mjs accept                                  (once a world is ACCEPTED, before the next work) the census becomes the base, the falls' notes are emptied
//
// In places/south-bay/data/: census.json (the committed world's), census-base.json (the last accepted world's, to which it
// is set), census-falls.json (the notes: each fall's cause and its source), census-streets.json (the named streets' lines,
// written by the bake: what a line, a kerb or a walk lies along).
//
// Three grains: `tiles` (500 m), `streets` (a named street within a tile: what of the street kinds lies within 25 m of its
// line) and `cells` (50 m, in the walk zone, where he goes on foot). A FALL is a kind that lost more than SHARE of what
// was there AND more than its floor; in a cell the nine cells round it must have lost it too (a thing a hand's breadth
// over a cell's edge is not lost), and one tree, lamp or sign gone is a fall, whatever its share. A fall's note holds the figure it was written for: a deeper fall is a new one.
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const DATA = path.join(path.dirname(fileURLToPath(import.meta.url)), '..', 'places', 'south-bay', 'data');
export const FILES = { census: path.join(DATA, 'census.json'), base: path.join(DATA, 'census-base.json'), falls: path.join(DATA, 'census-falls.json'), streets: path.join(DATA, 'census-streets.json'), zone: path.join(DATA, '..', 'world', 'zones', 'anza.json') };
export const SHARE = { tiles: 0.15, streets: 0.15, cells: 0.2 };
// kind → its floor in a tile (and along a street), in a cell of the walk zone (null: not looked at there)
export const KINDS = {
  'centre lines, m': [40, 15], 'white lines, m': [60, 15], 'crosswalks, m': [15, 8], 'arrows and words on the road': [4, 2], 'yellow pads at corners': [4, 2],
  'roadway, m2': [400, 80], 'kerb, m': [60, 12], 'walk, m2': [100, 20], 'drive aprons': [3, 1], 'grass strip, m2': [20, 8], 'paved median, m2': [40, 15], 'planted median, m2': [40, 10],
  'lot fronts': [1, 1], 'lot front ground, m2': [20, 10], 'green, m2': [200, 40], 'bare ground, m2': [60, 10], 'concrete, m2': [60, 15], 'car park, m2': [400, 100], 'service ways, m': [60, 15], 'stalls': [20, 8],
  'buildings': [2, 1], 'building ground, m2': [200, 60], 'names on buildings': [2, 1], 'trees': [5, 1], 'palms': [4, 1], 'street lamps': [2, 1], 'stop signs': [1, 1], 'signals': [1, 1], 'parked cars': [25, 4],
  'walls and fences, m': [30, 8], 'power poles': [2, 1], 'wires, m': [150, 40], 'bus stops': [1, 1], 'small things': [1, 1], 'pylon signs': [1, 1], 'decks, m': [40, null], 'rail, m': [40, null], 'piers': [3, null], 'signs over the freeway': [1, null], 'paint on decks, triangles': [40, null] };
const ONE = new Set(['trees', 'palms', 'street lamps', 'stop signs', 'signals', 'power poles', 'small things', 'lot fronts', 'bus stops', 'buildings']);   // in a cell of the walk zone one of these gone is a fall, whatever its share
const STREET_KINDS = new Set(['centre lines, m', 'white lines, m', 'crosswalks, m', 'arrows and words on the road', 'roadway, m2', 'kerb, m', 'walk, m2', 'grass strip, m2', 'paved median, m2', 'planted median, m2', 'street lamps', 'signals']);

const area = P => { let s = 0; for (let i = 0, j = P.length - 1; i < P.length; j = i++) s += P[j][0] * P[i][1] - P[i][0] * P[j][1]; return Math.abs(s) / 2; };
const mid = P => [P.reduce((s, p) => s + p[0], 0) / P.length, P.reduce((s, p) => s + p[1], 0) / P.length];
const len = (a, b) => Math.hypot(b[0] - a[0], b[1] - a[1]);

/** the nearest named street within 25 m of a point: (x, z) → its name or null */
function finder(streets) {
  const G = new Map(), C = 50, R = 25;
  for (const [name, lines] of Object.entries(streets)) for (const l of lines) for (let i = 0; i + 3 < l.length; i += 2) {
    const s = [name, l[i], l[i + 1], l[i + 2], l[i + 3]];
    for (let cx = Math.floor((Math.min(s[1], s[3]) - R) / C); cx <= Math.floor((Math.max(s[1], s[3]) + R) / C); cx++) for (let cz = Math.floor((Math.min(s[2], s[4]) - R) / C); cz <= Math.floor((Math.max(s[2], s[4]) + R) / C); cz++) { const k = cx + '_' + cz; if (!G.has(k)) G.set(k, []); G.get(k).push(s); }
  }
  return (x, z) => {
    let best = R, name = null;
    for (const [n, ax, az, bx, bz] of G.get(Math.floor(x / C) + '_' + Math.floor(z / C)) || []) {
      const dx = bx - ax, dz = bz - az, t = Math.max(0, Math.min(1, ((x - ax) * dx + (z - az) * dz) / (dx * dx + dz * dz || 1))), d = Math.hypot(ax + dx * t - x, az + dz * t - z);
      if (d < best) { best = d; name = n; }
    }
    return name;
  };
}

/** what a world's tiles hold, by kind: { v, tiles: { '8_17': { kind: n } }, streets: { '8_17 · Amie Avenue': … }, cells: { '84_178': … }, fronts: [[x, z, m2]] } */
export function census(dir, { streets = JSON.parse(fs.readFileSync(FILES.streets)).streets, zone = JSON.parse(fs.readFileSync(FILES.zone)) } = {}) {
  const near = finder(streets), inZone = new Set(Object.keys(zone.cells)), CELL = zone.cell, out = { v: 1, tiles: {}, streets: {}, cells: {}, fronts: [] };
  const all = fs.readdirSync(path.join(dir, 'tiles')).sort().map(f => JSON.parse(fs.readFileSync(path.join(dir, 'tiles', f))));
  const feet = new Map(), fronts = new Map();                                        // the buildings' corners, in the world's decimetres (a lot's ground may lie in the next tile) → the building's middle
  for (const t of all) for (const b of t.b || []) { const P = []; for (let i = 2; i + 1 < b.length; i += 2) P.push([t.i * 500 + b[i] / 10, t.j * 500 + b[i + 1] / 10]); const m = mid(P).map(v => +v.toFixed(1)); for (let i = 2; i + 1 < b.length; i += 2) feet.set((t.i * 5000 + b[i]) + ',' + (t.j * 5000 + b[i + 1]), m); }
  for (const t of all) {
    const id = `${t.i}_${t.j}`, ox = t.i * 500, oz = t.j * 500, T = out.tiles[id] = {};
    const add = (kind, n, x, z) => {
      if (!(kind in KINDS)) throw new Error('census: no such kind: ' + kind);
      T[kind] = (T[kind] || 0) + n;
      const c = Math.floor(x / CELL) + '_' + Math.floor(z / CELL); if (KINDS[kind][1] !== null && inZone.has(c)) { const q = out.cells[c] ||= {}; q[kind] = (q[kind] || 0) + n; }
      if (STREET_KINDS.has(kind)) { const s = near(x, z); if (s) { const q = out.streets[`${id} · ${s}`] ||= {}; q[kind] = (q[kind] || 0) + n; } }
    };
    const run = (kind, P) => { for (let i = 1; i < P.length; i++) { const L = len(P[i - 1], P[i]), n = Math.max(1, Math.ceil(L / 10)); for (let k = 0; k < n; k++) { const u = (k + 0.5) / n; add(kind, L / n, P[i - 1][0] + (P[i][0] - P[i - 1][0]) * u, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * u); } } };
    const poly = (kind, P) => { const m = mid(P); add(kind, area(P), m[0], m[1]); };
    const dm = (q, s) => { const P = []; for (let i = s; i + 1 < q.length; i += 2) P.push([ox + q[i] / 10, oz + q[i + 1] / 10]); return P; };
    const steps = (q, s) => { const P = []; let x = 0, z = 0; for (let i = s; i + 1 < q.length; i += 2) { x += q[i]; z += q[i + 1]; P.push([ox + x / 100, oz + z / 100]); } return P; };
    const strip = k => { const A = [], B = []; let x = 0, z = 0; for (let i = 1; i + 3 < k.length; i += 4) { x += k[i]; z += k[i + 1]; A.push([ox + x / 100, oz + z / 100]); B.push([ox + (x + k[i + 2]) / 100, oz + (z + k[i + 3]) / 100]); } return [A, B]; };
    const band = (kind, A, B) => { for (let i = 1; i < A.length; i++) { const n = Math.max(1, Math.ceil(len(A[i - 1], A[i]) / 10)), at = (E, u) => [E[i - 1][0] + (E[i][0] - E[i - 1][0]) * u, E[i - 1][1] + (E[i][1] - E[i - 1][1]) * u]; for (let k = 0; k < n; k++) poly(kind, [at(A, k / n), at(A, (k + 1) / n), at(B, (k + 1) / n), at(B, k / n)]); } };
    const AREA = { 3: 'walk, m2', 6: 'paved median, m2', 7: 'planted median, m2', 8: 'planted median, m2' };
    for (const k of t.k || []) {
      const [A, B] = strip(k);
      if (k[0] < 2) { band('roadway, m2', A, B); continue; }
      run('kerb, m', A); if (k[0] === 5) { const m = mid([...A, ...B]); add('drive aprons', 1, m[0], m[1]); } else if (AREA[k[0]]) band(AREA[k[0]], A, B);
    }
    for (const k of t.ks || []) band('grass strip, m2', ...strip(k));
    for (const c of t.c || []) { const P = steps(c, 1); run('kerb, m', P.slice(0, c[0])); poly('walk, m2', P); }
    for (const w of t.w || []) { const P = steps(w, 2 + 2 * w[1]); if (P.length < 3) continue; if (AREA[w[0]]) poly(AREA[w[0]], P); for (let r = 0; r < w[1]; r++) { const K = []; for (let k = 0; k <= w[3 + 2 * r]; k++) K.push(P[(w[2 + 2 * r] + k) % P.length]); run('kerb, m', K); } }
    for (const o of t.o || []) poly('roadway, m2', dm(o, 1));
    for (const m of t.m || []) { const P = []; for (let i = 2; i + 1 < m.length; i += 2) P.push([ox + m[i] / 100, oz + m[i + 1] / 100]); run(m[0] === 3 || m[0] === 7 ? 'crosswalks, m' : [0, 4, 6].includes(m[0]) && m[1] < 30 ? 'centre lines, m' : 'white lines, m', P); }   // (w18: a crosswalk painted yellow, by a school, is one still: its bars are 7, its two lines, 30 cm wide, count with the white ones as they did when they were white)
    for (const y of t.y || []) add(y[0] === 8 ? 'yellow pads at corners' : 'arrows and words on the road', 1, ox + y[1] / 100, oz + y[2] / 100);
    const mine = new Map();
    for (const b of t.b || []) { const P = dm(b, 2), m = mid(P); add('buildings', 1, m[0], m[1]); add('building ground, m2', area(P), m[0], m[1]); }
    for (const a of t.a || []) {
      const P = dm(a, 1), k0 = a[0] & 15, kind = { 0: 'car park, m2', 1: 'green, m2', 2: 'concrete, m2', 3: 'bare ground, m2' }[k0]; if (kind) poly(kind, P);
      if (k0 < 1 || k0 > 3) continue;                                             // (a lot's front: ground laid from two corners of a building's outline — frontage.py lot_fronts)
      let n = null; for (let i = 1; i + 1 < a.length; i += 2) n = feet.get((t.i * 5000 + a[i]) + ',' + (t.j * 5000 + a[i + 1])) || n;
      if (n && area(P) < 1500) { const q = mine.get(n) || [0, 0, 0], s = area(P), m = mid(P); mine.set(n, [q[0] + s, q[1] + m[0] * s, q[2] + m[1] * s]); }
    }
    for (const [n, [s, x, z]] of mine) { if (!fronts.has(n)) add('lot fronts', 1, x / s, z / s); add('lot front ground, m2', s, x / s, z / s); fronts.set(n, (fronts.get(n) || 0) + s); }
    for (const r of t.r || []) if (r[1] === 1) run('service ways, m', dm(r, 2));
    for (const s of t.sl || []) add('stalls', s[6], ox + s[0] / 100, oz + s[1] / 100);
    const PK = { 0: 'trees', 1: 'palms', 2: 'street lamps', 4: 'stop signs', 5: 'parked cars' };
    for (const p of t.p || []) if (PK[p[0]]) add(PK[p[0]], 1, ox + p[1] / 10, oz + p[2] / 10);
    for (const s of t.s || []) add('signals', 1, ox + s[0] / 10, oz + s[1] / 10);
    for (const b of t.bl || []) run('walls and fences, m', dm(b, 2));
    for (const p of t.pw || []) add('power poles', 1, ox + p[1] / 10, oz + p[2] / 10);
    for (const l of t.pl || []) run('wires, m', [[ox + l[1] / 10, oz + l[2] / 10], [ox + l[3] / 10, oz + l[4] / 10]]);
    for (const b of t.bs || []) add('bus stops', 1, ox + b[0] / 10, oz + b[1] / 10);
    for (const s of t.sk || []) add('small things', 1, ox + s[1] / 10, oz + s[2] / 10);
    for (const s of t.py || []) add('pylon signs', 1, ox + s[0] / 10, oz + s[1] / 10);
    for (const f of t.f || []) { const P = []; for (let i = 6; i + 3 < f.length; i += 4) P.push([ox + f[i] / 10, oz + f[i + 1] / 10]); run('decks, m', P); }
    for (const e of t.e || []) run('rail, m', dm(e, 3));
    for (const q of t.q || []) add('piers', 1, ox + q[0] / 10, oz + q[1] / 10);
    for (const f of t.fs || []) add('signs over the freeway', 1, ox + f[1] / 100, oz + f[2] / 100);
    for (const f of t.fp || []) add('paint on decks, triangles', (f.length - 1) / 9, ox + f[1] / 100, oz + f[2] / 100);
    (t.bx || []).forEach((b, n) => { if (b[10] > 0) { const m = mid(dm(t.b[n], 2)); add('names on buildings', b[10], m[0], m[1]); } });
  }
  out.fronts = [...fronts].map(([[x, z], s]) => [x, z, Math.round(s)]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  for (const g of ['tiles', 'streets', 'cells']) out[g] = Object.fromEntries(Object.keys(out[g]).sort().map(k => [k, Object.fromEntries(Object.keys(KINDS).filter(q => out[g][k][q] > 0).map(q => [q, Math.round(out[g][k][q])]))]));
  return out;
}

/** every fall from census a to census b: [{ grain, at, kind, was, now, where }] */
export function falls(a, b) {
  const out = [], v = (c, g, k, q) => ((c[g] || {})[k] || {})[q] || 0;
  for (const g of ['tiles', 'streets', 'cells']) for (const at of Object.keys(a[g]).sort()) for (const [kind, was] of Object.entries(a[g][at])) {
    const floor = KINDS[kind][g === 'cells' ? 1 : 0], now = v(b, g, at, kind); if (floor === null || was - now < floor || (was - now <= SHARE[g] * was && !(g === 'cells' && ONE.has(kind)))) continue;
    let where = '';
    if (g === 'cells') {
      const [cx, cz] = at.split('_').map(Number); let round = 0; for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) { const k = (cx + i) + '_' + (cz + j); round += v(a, g, k, kind) - v(b, g, k, kind); }
      if (round < floor) continue; where = `x ${cx * 50}…${cx * 50 + 50}, z ${cz * 50}…${cz * 50 + 50}`;
    } else { const [i, j] = at.split(' ')[0].split('_').map(Number); where = `x ${i * 500}…${i * 500 + 500}, z ${j * 500}…${j * 500 + 500}`; }
    out.push({ grain: g.slice(0, -1), at, kind, was, now, where });
  }
  for (const [x, z, m2] of a.fronts) if (!b.fronts.some(q => Math.hypot(q[0] - x, q[1] - z) < 2)) out.push({ grain: 'lot front', at: `${x}, ${z}`, kind: 'lot front ground, m2', was: m2, now: 0, where: `the building at (${x}, ${z})` });
  return out;
}

/** each fall with its note: { noted: [[fall, note]], bare: [fall], stale: [note] } — a note counts for its grain, place and kind, down to the figure it was written for */
export function judge(F, notes, b = null) {
  const key = q => [q.grain, q.at, q.kind].join(' | '), N = new Map(notes.map(n => [key(n), n])), noted = [], bare = [], used = new Set();
  // (B1) a tile the world no longer builds at all is ONE loss: a note of kind `the whole tile` stands for every kind in it — only while the tile is not there
  const whole = f => f.now === 0 && b && !b.tiles[f.at.split(' ')[0]] && N.get(['tile', f.at.split(' ')[0], 'the whole tile'].join(' | '));
  for (const f of F) { const n = N.get(key(f)) || (f.grain === 'tile' || f.grain === 'street' ? whole(f) : null); if (n && String(n.cause || '').trim() && String(n.source || '').trim() && (n.kind === 'the whole tile' || f.now >= n.now - (f.was >= 50 ? 1 + Math.floor(0.02 * f.was) : 0))) { noted.push([f, n]); used.add(n); } else bare.push({ ...f, note: n ? `its note was written for ${n.was} → ${n.now}, or has no cause or source` : null }); }
  return { noted, bare, stale: notes.filter(n => !used.has(n)) };
}
export const read = f => JSON.parse(fs.readFileSync(f));
/** the name a seen row gives the lot of the building at a point (frontage_table.csv.gz's place is the outline's own) */
export async function lotName(x, z) {
  const { gunzipSync } = await import('zlib'), S = read(path.join(DATA, 'frontage_seen.json')).lots; let best = [3, null];
  for (const l of gunzipSync(fs.readFileSync(path.join(DATA, 'frontage_table.csv.gz'))).toString().split('\n').slice(2)) { const q = l.split(','), id = (q[0] || '').split('#')[0]; if (S[id]) { const d = Math.hypot(q[1] - x, q[2] - z); if (d < Math.min(25, best[0] === 3 ? 25 : best[0])) best = [d, `${S[id].src.split(':')[0]} (${id})`]; } }
  return best[1];
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [cmd, a, b] = process.argv.slice(2), save = (f, o) => fs.writeFileSync(f, '{\n' + Object.entries(o).map(([k, v]) => JSON.stringify(k) + ': ' + (v && typeof v === 'object' && !Array.isArray(v) ? '{\n' + Object.entries(v).map(([q, w]) => JSON.stringify(q) + ': ' + JSON.stringify(w)).join(',\n') + '\n}' : JSON.stringify(v))).join(',\n') + '\n}\n');
  if (cmd === 'write') { const c = census(a); save(b, c); console.log(`census: ${Object.keys(c.tiles).length} tiles, ${Object.keys(c.streets).length} streets by tile, ${Object.keys(c.cells).length} cells of the walk zone, ${c.fronts.length} lot fronts → ${b}`); }
  else if (cmd === 'accept') { fs.copyFileSync(FILES.census, FILES.base); fs.writeFileSync(FILES.falls, JSON.stringify({ ...read(FILES.falls), falls: [] }, null, 1) + '\n'); console.log('the committed census is the base now; the notes are emptied'); }
  else if (cmd === 'falls') {
    const F = falls(read(a || FILES.base), read(b || FILES.census)), J = judge(F, read(FILES.falls).falls, read(b || FILES.census));
    for (const [f, n] of J.noted) console.log(`noted   ${f.grain} ${f.at} · ${f.kind}: ${f.was} → ${f.now} — ${n.cause} [${n.source}]`);
    for (const f of J.bare) console.log(`NO CAUSE ${f.grain} ${f.at} · ${f.kind}: ${f.was} → ${f.now} (${f.where})${f.grain === 'lot front' ? ' — ' + (await lotName(...f.at.split(', ').map(Number)) || 'no seen row') : ''}${f.note ? ' — ' + f.note : ''}`);
    for (const n of J.stale) console.log(`(no such fall any more: ${n.grain} ${n.at} · ${n.kind})`);
    const G = falls(read(b || FILES.census), read(a || FILES.base));                  // (B1) the other way round: what there is MORE of, by the same measure — told, never judged
    for (const g of G) console.log(`more    ${g.grain} ${g.at} · ${g.kind}: ${g.now} → ${g.was} (${g.where})`);
    console.log(`${G.length} gains (no cause asked)`);
    console.log(`${F.length} falls, ${J.noted.length} with a cause, ${J.bare.length} without`); process.exit(J.bare.length ? 1 : 0);
  } else { console.log('node tools/census.mjs write <world dir> <out.json> | falls [<base> <new>] | accept'); process.exit(2); }
}
