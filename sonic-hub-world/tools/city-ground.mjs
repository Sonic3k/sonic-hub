// What lies on the ground of a city and what stands on it, without a browser: the city's own Worker (engine/city/work.js) run in Node gives each square's numbers for any day exactly as the page gets them, with the plots of the buildings and
// quarters that bring ground of their own; then the ground is looked at from straight above. For places/ha-noi/checks-ground.mjs, and for whoever wants to know what lies at a spot:
//   node tools/city-ground.mjs 2011-06-09 x,z [x,z …]        (metres of the region) → sort of ground, how high
// DRAWN=<file>: another drawn.json in place of the repo's (a trial of data/city/make/drawn.py)
import fs from 'fs'; import path from 'path'; import zlib from 'zlib'; import { fileURLToPath, pathToFileURL } from 'url';
import { footing } from '../engine/city/foot.js'; import { shorn } from '../engine/city/quarter.js';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), GROUND = -13.4, TS = 200, U5 = 0.05;      // (GROUND: the city's street level in the region's heights, as the Worker lays it)
export const SORT = { none: 0, road: 1, lane: 2, walk: 3, belt: 4, green: 5, square: 6, kerb: 7, water: 8, yard: 9, rails: 10, own: 11, house: 12, houseOnRoad: 13, houseOnLane: 14 };
/** which sort of ground: by how high it lies and which picture it wears (work.js: RISE, LAWN, groundOf). yard: the earth under all */
const sortOf = (y, lay) => (lay === 17 ? 'kerb' : y < -0.02 ? (y < -0.5 ? 'water' : 'yard') : y < 0.0145 ? 'road' : y < 0.03 ? 'lane' : lay === 5 || lay === 38 ? 'green' : y < 0.07 ? (lay === 7 ? 'rails' : 'green') : y < 0.115 ? 'square' : y < 0.15 ? 'walk' : 'belt');
const yearly = s => { const [y, m, d] = String(s).split('-').map(Number); return y + ((m || 7) - 1) / 12 + ((d || 15) - 1) / 372; };
const unstep = r => { const o = new Array(r.length); let x = 0, z = 0; for (let i = 0; i < r.length; i += 2) { o[i] = x += r[i]; o[i + 1] = z += r[i + 1]; } return o; };

/** the city of a place: { W the Worker's own functions, when(day), square(i, j): one with the ways as its buildings and quarters have them that day, setOut(): what its quarters set out that day, squares: [[i, j], …], drawn: drawn.json, kit, base,
    lift(relief): from here on the ground has these heights (engine/city/heights.js: unpackRelief) — before the first square is asked for; without it all lies flat } */
export async function cityOf(place = 'ha-noi') {
  const at = f => import(pathToFileURL(path.join(ROOT, f)).href), P = `places/${place}/`;
  const [{ cityWork }, { ears }, { RULES, resolve }, { ROWS }, { FRONTS, LAID, DIVIDED }, { PHO }, { FILL }, { HOURS }, B_, K_] = await Promise.all(['engine/city/work.js', 'engine/city/ears.js', ...['rules.js', 'rows.js', 'fronts.js', 'khu/pho.js', 'fill.js', 'hours.js', 'buildings/index.js', 'khu/index.js'].map(f => P + f)].map(at));
  const base = path.join(ROOT, P, 'world/city/'), buf = f => { const b = fs.readFileSync(f); return b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength); };
  globalThis.fetch = async u => (fs.existsSync(u) ? { ok: true, status: 200, arrayBuffer: async () => buf(u), json: async () => JSON.parse(fs.readFileSync(u)) } : { ok: false, status: 404 });
  const file = f => (f === 'drawn.json' && process.env.DRAWN ? process.env.DRAWN : base + f), json = f => JSON.parse(fs.readFileSync(file(f))), index = json('index.json'), kit = json('kit.json'), R = resolve({ ...RULES, rows: ROWS, fronts: [...FRONTS, ...PHO], more: FILL, laid: LAID, divided: DIVIDED, keep: [], most: 170 }, kit);
  const src = cityWork.toString(), at_ = '  return {\n    async init(m) {'; if (!src.includes(at_)) throw new Error('tools/city-ground.mjs: the Worker (engine/city/work.js) hands out its functions otherwise than this knows');
  const W = (0, eval)('(' + src.replace(at_, '  return {\n    numbers, high, known, lay, roadsOf, taken: (cx, cz, X, Z, t) => plots.length > 0 && taken(cx, cz, X, Z, t),\n    async init(m) {') + ')')(ears()), suns = ['sang', 'chieu'].map(h => (HOURS[h] && HOURS[h].sun ? HOURS[h].sun.dir : [0, -1, 0]));
  const again = { do: 'init', base, kit, rules: R, suns, index: { blocks: index.blocks } }; await W.init({ ...again, lamps: [], ghost: json('ghost.json'), soft: [], fronts: json('fronts.json'), drawn: buf(file('drawn.json')), relief: null, near: buf(file('kit.bin')) }); await W.grounds({ n: 46 });
  const QS = K_.QUARTERS || K_.KHU || K_.default || [], quarters = (Array.isArray(QS) ? QS : Object.values(QS)).filter(q => q && q.file).map(Q => {
    const f = path.join(ROOT, P, 'world', Q.file); if (!fs.existsSync(f)) return null; const D = JSON.parse(fs.readFileSync(f));
    for (const runs of Object.values(D.squares)) for (const r of runs) for (const l of r[2]) for (let i = l[0] === 9 && l.length === 7 && l[3] > 1 ? 6 : 5; i < l.length; i++) l[i] = unstep(l[i]); return { Q, D };
  }).filter(Boolean);
  let bent = [], now = 0;
  /** another day: what the page tells the Worker then (engine/city/city.js: give); gives back the plots of that day's buildings */
  async function when(day) {
    const y = +day.slice(0, 4), w = now = yearly(day), plots = [], add = (id, ring, more) => (Array.isArray(ring[0]) ? ring : [ring]).forEach((r, i) => { const { solid, lamps, shut, tall, cut, ...rest } = more || {}; plots.push({ id, ring: r, ...rest, ...(i ? null : { solid, lamps, shut, tall, cut }) }); }); await W.when({ day, n: 0, shut: false }); bent = [];
    for (const B of B_.BUILDINGS) {
      if (B.states) { const a = B.asIn ? B.asIn(y, day) : y, s = B.states.find(q => a >= q.from && a <= q.to), r = s && (s.ring || B.ring); if (r) add(B.id, r, { own: s.own ?? B.own, dark: s.dark, shut: s.shut, cut: s.cut || B.cut }); continue; }
      if (!B.ring || (B.from && day < B.from) || (B.to && day > B.to + '~') || (B.on && !B.on(day, 'sang'))) continue; const m = B.stage ? (B.plot ? B.plot(B.stage(day)) : null) : { ground: !!B.ground, bare: !!B.bare, ...(B.shut && { shut: B.shut }), ...(B.solid && { solid: B.solid(day) }) }; add(B.id, B.ring, m); if ((m && m.ways) || B.ways) bent.push((m && m.ways) || B.ways);
    }
    for (const { Q, D } of quarters) {
      const squares = {}; for (const [k, runs] of Object.entries(D.squares)) squares[k] = runs[Math.max(0, runs.findIndex(r => w >= r[0] && w < r[1]))][2]; const more = Q.lay ? Q.lay(D, w, {}) : {}, trees = []; if (more.noWay) bent.push((q, T) => shorn(q, T, more.noWay)); for (let i = 0; i < D.trees.length; i += 7) if (w >= D.trees[i + 5] && w < D.trees[i + 6]) trees.push(...D.trees.slice(i, i + 5));
      for (const r of D.rings) plots.push({ id: Q.id, ring: r, open: true }); for (const r of more.plots || []) plots.push({ id: Q.id, ring: r }); await W.ground({ do: 'ground', id: Q.id, rings: D.rings, plots: more.plots || [], squares, trees, lamps: more.lamps || [], net: more.net || [], masses: more.masses || [] });
    }
    W.works = B_.BUILDINGS.filter(B => B.feet && !(B.from && day < B.from) && !(B.to && day > B.to + '~')).flatMap(B => B.feet().map(r => { const X = r.filter((_, q) => !(q % 2)), Z = r.filter((_, q) => q % 2); return [Math.min(...X), Math.min(...Z), Math.max(...X), Math.max(...Z), r]; }));      // (what stands on the streets that day without a plot of its own: a flood wall, columns, the foot of a stair)
    await W.plots({ do: 'plots', plots }); return plots;
  }
  const square = async (i, j) => { const r = await W.square({ i, j }); if (r) for (const f of bent) r.ways = r.ways.map(q => { const o = f(q, { i, j }); return o === false ? [q[0] | 8, q[1], '', q[3]] : o || q; }); return r; };      // (city.js: mended)
  /** what the quarters set out on that day, on their own ground and at its edges: [what, x, z], the region's metres */
  const setOut = () => quarters.flatMap(({ D }) => [[D.rows, 7, 1, 3], [D.stalls, 5, 1, 2], [D.folk, 6, 1, 2]].flatMap(([l, t, x, z]) => (l || []).filter(r => now >= r[t] && now < r[t + 1]).map(r => [typeof r[0] === 'string' ? r[0] : 'parked', r[x], r[z]])));
  /** the spots of what a square's houses have before their walls, as they are built near by, between a hand's breadth over the walk and a man's breast: [x, z], a hand's breadth apart (a stool, the foot of a stair, a lean-to) */
  const fronted = async (i, j) => { const r = await W.near({ i, j, cells: Array.from({ length: 100 }, (_, k) => k) }), S = new Map(); if (!r) return []; const { pos: P, idx: I } = r, G = -13.4; for (let k = 0; k < I.length; k += 3) { const a = 3 * I[k], b = 3 * I[k + 1], c = 3 * I[k + 2]; if (a === b || Math.min(P[a + 1], P[b + 1], P[c + 1]) > G + 1.3 || Math.max(P[a + 1], P[b + 1], P[c + 1]) < G + 0.2) continue;
    for (const [u, v] of [[a, b], [b, c], [c, a]]) for (const f of [0, 0.5]) { const y = P[u + 1] + (P[v + 1] - P[u + 1]) * f; if (y > G + 1.3) continue; const x = P[u] + (P[v] - P[u]) * f, z = P[u + 2] + (P[v + 2] - P[u + 2]) * f; S.set(Math.round(x * 10) * 4096 + Math.round(z * 10), [x, z]); } } return [...S.values()]; };
  /** which part of a front (its name in the kit) comes to a spot of a square, or none */
  const whose = async (i, j, x, z) => { const q = await W.lay(i, j); let best = 9, n = ''; for (const f of q ? q.pl.F : []) { if (f.flat || f.y0 > 1) continue; const a = (x - f.x) * f.ux + (z - f.z) * f.uz, b = Math.abs((x - f.x) * f.nx + (z - f.z) * f.nz); if (a > -0.4 && a < f.w + 0.4 && b < Math.min(best, 3)) { best = b; n = kit.mods[f.m].n; } } return n; };
  return { W, when, setOut, fronted, whose, square, squares: [...index.squares.map(q => q.slice(0, 2)), ...(R.open ? [R.open.water, R.open.fields].flatMap(l => l.flatMap(([j, a, b]) => Array.from({ length: b - a + 1 }, (_, k) => [a + k, j]))) : [])], drawn: json('drawn.json'), kit, base, lift: relief => W.init({ ...again, relief }) };
}
/** the ground of a square from above: (x, z) → [sort, how high] of what lies uppermost there; 'own': a building's own ground, which is not the city's */
export function groundAt(g) {
  const { pos, nor, idx, hole } = g, B = Array.from({ length: 1600 }, () => []);
  for (let k = 0; k < idx.length; k += 3) { const a = idx[k], b = idx[k + 1], c = idx[k + 2]; if (nor[4 * a + 1] < 80) continue; const x0 = Math.min(pos[3 * a], pos[3 * b], pos[3 * c]), x1 = Math.max(pos[3 * a], pos[3 * b], pos[3 * c]), z0 = Math.min(pos[3 * a + 2], pos[3 * b + 2], pos[3 * c + 2]), z1 = Math.max(pos[3 * a + 2], pos[3 * b + 2], pos[3 * c + 2]);
    for (let r = Math.max(0, Math.floor(z0 / 5)); r <= Math.min(39, Math.floor(z1 / 5)); r++) for (let q = Math.max(0, Math.floor(x0 / 5)); q <= Math.min(39, Math.floor(x1 / 5)); q++) B[r * 40 + q].push(k); }
  return (x, z) => {
    if (x < 0 || z < 0 || x >= TS || z >= TS) return null; if (hole && hole[Math.floor(z * 2) * 400 + Math.floor(x * 2)]) return ['own', 0]; let y = -9, lay = -1;
    for (const k of B[Math.floor(z / 5) * 40 + Math.floor(x / 5)]) { const a = idx[k], b = idx[k + 1], c = idx[k + 2], ax = pos[3 * a], az = pos[3 * a + 2], bx = pos[3 * b] - ax, bz = pos[3 * b + 2] - az, cx = pos[3 * c] - ax, cz = pos[3 * c + 2] - az, d = bx * cz - bz * cx; if (Math.abs(d) < 1e-9) continue; const px = x - ax, pz = z - az, u = (px * cz - pz * cx) / d, v = (bx * pz - bz * px) / d; if (u < -1e-6 || v < -1e-6 || u + v > 1 + 1e-6) continue; const h = pos[3 * a + 1] * (1 - u - v) + pos[3 * b + 1] * u + pos[3 * c + 1] * v - GROUND; if (h > y) { y = h; lay = nor[4 * a + 3]; } }
    return lay < 0 ? null : [sortOf(y, lay), y];
  };
}
/** how deep a spot lies within the breadth that people and traffic take of a way, metres; less than nothing: beside it. driven: of ways for wheels only, no alleys and paths */
export const inWay = (r, x, z, driven) => { let m = -9; for (const [kd, hw, , w] of r.ways) { if (kd & 24 || (driven && (kd & 3) === 3)) continue; for (let k = 0; k + 3 < w.length; k += 2) { const ax = w[k], az = w[k + 1], ux = w[k + 2] - ax, uz = w[k + 3] - az, f = Math.max(0, Math.min(1, ((x - ax) * ux + (z - az) * uz) / (ux * ux + uz * uz || 1e-9))); m = Math.max(m, hw - Math.hypot(x - ax - ux * f, z - az - uz * f)); } } return m; };
/** how a motorbike or a car may be left standing on a square's ground: parked(x, z, a, car): '' or what is wrong with it (all its wheels on one level, no part of it in a house, no motorbike on a roadway, a car on one only hard by its side);
    a: the way its nose points, as traffic.js has it (cos east, sin south). level(x, z): 0 on a roadway, a lane or bare ground, 1 on what lies a kerb higher, 2 on a building's own ground, 3 in water, 4 in the next square.
    indoors(x, z): whether a trunk or a post stands within a house though there is a dry spot with room for it beside it, less than a man's length and a half off (a tree in the middle of a block may stand there: a crown over the roofs is what one sees). aside(x, z): whether one stands in an alley's mouth though there is a walk within a step beside it */
/** small things of a street that hang over it, or belong to a front */
export const HUNG = new Set(['tuft', 'skirt', 'arcade', 'thicket', 'archway', 'bangron', 'stonegate', 'brickgate', 'hotelarch', 'barriers', 'horns', 'dove1', 'dove2', 'dove3', 'shelter', 'pitc']);
const ROUND = Array.from({ length: 16 }, (_, k) => [Math.cos(k / 8 * Math.PI), Math.sin(k / 8 * Math.PI)]), RAISED = new Set(['walk', 'belt', 'kerb', 'square', 'green']), WHEELS = { bike: [[-0.62, 0], [0, 0], [0.62, 0]], car: [[-1.3, -0.72], [-1.3, 0.72], [1.3, -0.72], [1.3, 0.72], [0, 0]] }, BODY = { bike: [0.92, 0.3], car: [2.05, 0.84] };
export const YARD = -2.5;                                                            // (asphalt so far beside the breadth of any way is a yard, where they stand as they like)
export function standing(r, houses) {
  const g = groundAt(r.ground), H = houses.map(h => { let a = 1e9, b = -1e9, c = 1e9, d = -1e9; for (let k = 0; k < h.length; k += 2) { a = Math.min(a, h[k]); b = Math.max(b, h[k]); c = Math.min(c, h[k + 1]); d = Math.max(d, h[k + 1]); } return [a, b, c, d, h]; });
  const sort = (x, z) => (x < 0 || z < 0 || x >= TS || z >= TS ? 'beyond' : (g(x, z) || ['none'])[0]), level = (x, z, s = sort(x, z)) => (RAISED.has(s) ? 1 : s === 'own' ? 2 : s === 'water' ? 3 : s === 'beyond' ? 4 : 0), house = (x, z) => H.find(([a, b, c, d, h]) => x > a && x < b && z > c && z < d && inRing(h, x, z));
  const clear = (x, z, m) => !house(x, z) && ROUND.every(([a, b]) => !house(x + a * m, z + b * m)) && !['road', 'water', 'own', 'beyond'].includes(sort(x, z)) && ROUND.every(([a, b]) => sort(x + a * m, z + b * m) !== 'road') && !(sort(x, z) === 'lane' && inWay(r, x, z) > 0.3);
  const indoors = (x, z, far = 2.2, m = 0.5) => { if (!house(x, z)) return false; for (let d = 0.2; d <= far; d += 0.15) for (const [a, b] of ROUND) if (clear(x + a * d, z + b * d, m)) return true; return false; };
  const parked = (x, z, a, car) => {
    const c = Math.cos(a), s = Math.sin(a), at = (u, v) => [x + c * u - s * v, z + s * u + c * v], [L, B] = BODY[car ? 'car' : 'bike'], on = WHEELS[car ? 'car' : 'bike'].map(q => level(...at(...q))).filter(l => l < 4); if (on.includes(2)) return ''; if (on.includes(3)) return 'in water';
    for (const u of [-1, -0.5, 0, 0.5, 1]) for (const v of [-1, 0, 1]) if (house(...at(u * L, v * B))) return 'in a house'; if (on.some(l => l !== on[0])) return 'astride a kerb'; if (on[0] || sort(x, z) !== 'road' || inWay(r, x, z, true) < YARD) return ''; if (!car) return 'on the roadway';
    for (const e of [0.15, 0.35, 0.6]) { for (const u of [-1, 0, 1]) for (const v of [-B - e, B + e]) if (level(...at(u * L, v)) === 1) return ''; for (const u of [-L - e, L + e]) for (const v of [-B, 0, B]) if (level(...at(u, v)) === 1) return ''; } return 'out in the roadway';
  };
  const aside = (x, z, far = 1, m = 0.35) => { if (sort(x, z) !== 'lane') return false; for (let d = 0.2; d <= far; d += 0.15) for (const [a, b] of ROUND) { const p = x + a * d, q = z + b * d; if (level(p, q) === 1 && !house(p, q) && ROUND.every(([a, b]) => level(p + a * m, q + b * m) === 1 && !house(p + a * m, q + b * m))) return true; } return false; };
  return { sort, level, house: (x, z) => !!house(x, z), indoors, aside, parked };
}
/** how far round its middle what stands there takes up the ground, metres: a trunk by its height, posts, bins, cabinets. What is not named here is small and light, or stands under something on purpose (a tea stall by a tree, a parasol) */
const FEET = { pole: 0.13, light: 0.12, mast0: 0.15, signal0: 0.12, bin: 0.24, binor: 0.24, cab1: 0.42, cab2: 0.3, adbox: 0.4, adcab: 0.4, adcol: 0.5, adpole: 0.12, hydrant: 0.15, bollard: 0.1, post: 0.05, busstop: 0.06, stop10: 0.06, xing: 0.05, noentry: 0.05, noentry1: 0.05, nopark: 0.05, noturn: 0.05, rules: 0.08, wayboard: 0.08, wayboard0: 0.08, wayboard2: 0.08 };
export const foot = (what, h) => (what === 'tree' ? Math.max(0.08, Math.min(0.5, h * 0.02)) : FEET[what] || 0);
/** how far a trunk reaches from its middle at breast height, as a share of the tree's height, sort by sort: the widest of each sort's shapes as they are drawn (trees.bin, between 0.7 and 1.3 m; one that leans reaches farther). make/apart.py has the same numbers */
export const TRUNK = [0.039, 0.05, 0.026, 0.03, 0.06, 0.028, 0.02, 0.088, 0.096, 0.023, 0.039, 0.066, 0.083, 0.052, 0.015, 0.055, 0.087, 0.175, 0.023, 0.02, 0.063], ROUND16 = Array.from({ length: 16 }, (_, k) => [Math.cos(k / 8 * Math.PI), Math.sin(k / 8 * Math.PI)]);
/** by how much a trunk comes out over a roadway, metres (0: not at all); g: groundAt */
export const overKerb = (g, x, z, kind, h) => { const b = TRUNK[kind & 31] * h, road = (u, v) => (g(u, v) || [''])[0] === 'road'; if (!ROUND16.some(([a, c]) => road(x + a * b, z + c * b))) return 0; for (let s = 0; s < b; s += 0.05) if (ROUND16.some(([a, c]) => road(x + a * s, z + c * s))) return b - s; return 0.05; };
/** of all that stands on a square ([what, x, z, foot(what)] each), the pairs that stand one in the other: [i, j, how far apart]; two trunks: nearer than eighty centimetres (one tree told twice) */
export function crowd(L) {
  const G = new Map(), R = [], of = (x, z) => Math.floor(x / 2) * 4096 + Math.floor(z / 2); L.forEach((q, k) => { if (!q[3]) return; const c = of(q[1], q[2]); if (!G.has(c)) G.set(c, []); G.get(c).push(k); });
  L.forEach((q, k) => { if (q[3]) for (let u = -2; u <= 2; u += 2) for (let v = -2; v <= 2; v += 2) for (const m of G.get(of(q[1] + u, q[2] + v)) || []) { if (m <= k) continue; const p = L[m], d = Math.hypot(p[1] - q[1], p[2] - q[2]); if (d < p[3] + q[3] || (p[0] === 'tree' && q[0] === 'tree' && d < 0.8)) R.push([k, m, d]); } }); return R;
}
/** where an alley or a street goes out over a walk to its roadway: [x, z, x, z, half its breadth] each stretch. (A path that runs along a walk or through a green is none: it does not come to a roadway within fourteen metres) */
export function mouths(r, g = groundAt(r.ground)) {
  const M = [], up = s => s === 'walk' || s === 'kerb' || s === 'belt'; for (const [kd, hw, , w] of r.ways) { if (kd & 24) continue; const P = []; for (let k = 0; k + 3 < w.length; k += 2) { const dx = w[k + 2] - w[k], dz = w[k + 3] - w[k + 1], n = Math.max(1, Math.round(Math.hypot(dx, dz) / 0.25)); for (let q = k ? 1 : 0; q <= n; q++) P.push([w[k] + dx * q / n, w[k + 1] + dz * q / n]); }
    const S = P.map(([x, z]) => (g(x, z) || ['none'])[0]); for (let a = 0; a < P.length; a++) { if (!up(S[a])) continue; let b = a; while (b + 1 < P.length && up(S[b + 1])) b++; if (b - a < 56 && S.slice(a, b + 1).filter(s => s !== 'kerb').length * 2 > b - a && (S[a - 1] === 'road') !== (S[b + 1] === 'road')) M.push([...P[a], ...P[b], hw]); a = b; } } return M;
}
/** how deep a spot lies in one of them, metres: less than nothing, it is beside */
export const inMouth = (M, x, z) => M.reduce((m, [a, b, c, d, hw]) => { const ux = c - a, uz = d - b, f = Math.max(0, Math.min(1, ((x - a) * ux + (z - b) * uz) / (ux * ux + uz * uz || 1e-9))); return Math.max(m, hw - Math.hypot(x - a - ux * f, z - b - uz * f)); }, -9);
/** is a spot in the way of whoever goes in or out there? */
export const blocks = (M, x, z) => M.some(m => m[4] - inMouth([m], x, z) < Math.min(0.7, m[4] * 0.6));
/** a steel lamp of the city's (its sort, how it is turned): how far out its arm reaches; does the head hang over a roadway? 0: it does, or there is none within four metres; else how far off the roadway is */
export const REACH = { 1: 2.4, 2: 2.2, 8: 2.4, 13: 2.5 };
export function unlit(g, sort, x, z, a) {
  const l = REACH[sort], over = f => ['road', 'lane', 'own'].includes((g(x + Math.sin(a) * l * f, z - Math.cos(a) * l * f) || ['road'])[0]); if (!l || over(1) || over(0.7)) return 0;
  for (let d = 0.3; d <= 4.2; d += 0.15) if (ROUND.some(([u, v]) => (g(x + u * d, z + v * d) || [''])[0] === 'road')) return d; return 0;
}
/** the houses that stand in a square on the day shown, each its corners in the square's metres: those that the page draws (one that lies where a building or a quarter brings its own is left out there, and so it is here) */
export async function housesIn(W, i, j) {
  const t = await W.numbers(i, j), R = []; if (!t) return R; const one = W.known(t); let a = 0;
  for (let k = 0; k < t.hn.length; k++) { const n = t.hn[k], r = Array.from(t.hp.subarray(2 * a, 2 * (a + n)), v => v / 100), X = r.filter((_, q) => !(q % 2)), Z = r.filter((_, q) => q % 2), mid = l => l.reduce((u, v) => u + v, 0) / n; if ((one ? one.H[k] : W.high(t, k, a)) && ((t.cut && t.cut[k]) || !W.taken(mid(X) + i * TS, mid(Z) + j * TS, X, Z, t))) R.push(r); a += n; }
  for (const [x0, z0, x1, z1, r] of W.works || []) if (x1 > i * TS && x0 < (i + 1) * TS && z1 > j * TS && z0 < (j + 1) * TS) R.push(r.map((v, q) => v - (q % 2 ? j : i) * TS)); return R;
}
/** its walls and fences: [what (a shape of the kit; 'map': one the city guessed), points in the square's metres] */
export async function wallsIn(W, i, j, kit) { const t = await W.numbers(i, j), R = []; if (!t) return R; let a = 0; for (let k = 0; k < t.fn.length; k++) { const n = t.fn[k], w = t.fx && t.fx[k] >= 0 ? t.wy[t.fx[k]] : null; R.push([w ? (kit.mods[w.m] || {}).n || 'wall' : 'map', Array.from(t.fp.subarray(2 * a, 2 * (a + n)), v => v / 100)]); a += n; } return R; }
export const inRing = (r, x, z) => { let c = false; for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) if ((r[2 * i + 1] > z) !== (r[2 * j + 1] > z) && x < r[2 * i] + (z - r[2 * i + 1]) / (r[2 * j + 1] - r[2 * i + 1]) * (r[2 * j] - r[2 * i])) c = !c; return c; };
/** the whole square as N x N cells (SORT), triangle by triangle, the houses over it: quick enough for all of a city */
export function cells(g, houses, N) {
  const { pos, nor, idx, hole } = g, k = N / TS, B = new Uint8Array(N * N), Y = new Float32Array(N * N).fill(-99);
  for (let t = 0; t < idx.length; t += 3) {
    const a = idx[t], b = idx[t + 1], c = idx[t + 2]; if (nor[4 * a + 1] < 80) continue; const ax = pos[3 * a] * k, az = pos[3 * a + 2] * k, bx = pos[3 * b] * k, bz = pos[3 * b + 2] * k, cx = pos[3 * c] * k, cz = pos[3 * c + 2] * k, d = (bx - ax) * (cz - az) - (bz - az) * (cx - ax); if (Math.abs(d) < 1e-9) continue;
    const ha = pos[3 * a + 1] - GROUND, hb = pos[3 * b + 1] - GROUND, hc = pos[3 * c + 1] - GROUND, lay = nor[4 * a + 3], E = [[ax, az, bx, bz], [bx, bz, cx, cz], [cx, cz, ax, az]];
    for (let r = Math.max(0, Math.ceil(Math.min(az, bz, cz) - 0.5)), r1 = Math.min(N - 1, Math.floor(Math.max(az, bz, cz) - 0.5)); r <= r1; r++) { const z = r + 0.5; let lo = 1e9, hi = -1e9; for (const [px, pz, qx, qz] of E) if ((pz <= z) !== (qz <= z)) { const x = px + (z - pz) / (qz - pz) * (qx - px); if (x < lo) lo = x; if (x > hi) hi = x; }
      for (let q = Math.max(0, Math.ceil(lo - 0.5)), q1 = Math.min(N - 1, Math.floor(hi - 0.5)); q <= q1; q++) { const px = q + 0.5 - ax, pz = z - az, u = (px * (cz - az) - pz * (cx - ax)) / d, v = ((bx - ax) * pz - (bz - az) * px) / d, y = ha * (1 - u - v) + hb * u + hc * v, i = r * N + q; if (y > Y[i]) { Y[i] = y; B[i] = SORT[sortOf(y, lay)]; } } }
  }
  if (hole) for (let r = 0; r < N; r++) for (let q = 0, a = Math.floor((r + 0.5) / k * 2) * 400; q < N; q++) if (hole[a + Math.floor((q + 0.5) / k * 2)]) B[r * N + q] = SORT.own;
  for (const h of houses) { let z0 = 1e9, z1 = -1e9; for (let i = 1; i < h.length; i += 2) { z0 = Math.min(z0, h[i]); z1 = Math.max(z1, h[i]); }
    for (let r = Math.max(0, Math.ceil(z0 * k - 0.5)), r1 = Math.min(N - 1, Math.floor(z1 * k - 0.5)); r <= r1; r++) { const z = (r + 0.5) / k, X = []; for (let i = 0, n = h.length >> 1, j = n - 1; i < n; j = i++) if ((h[2 * i + 1] > z) !== (h[2 * j + 1] > z)) X.push(h[2 * i] + (z - h[2 * i + 1]) / (h[2 * j + 1] - h[2 * i + 1]) * (h[2 * j] - h[2 * i])); X.sort((a, b) => a - b);
      for (let i = 0; i + 1 < X.length; i += 2) for (let q = Math.max(0, Math.ceil(X[i] * k - 0.5)), q1 = Math.min(N - 1, Math.floor(X[i + 1] * k - 0.5)); q <= q1; q++) { const c = B[r * N + q]; if (c !== SORT.own) B[r * N + q] = c === SORT.road ? SORT.houseOnRoad : c === SORT.lane ? SORT.houseOnLane : SORT.house; } } }
  return B;
}
/** what street.js sets out of street.bin on a square: [what, x, z, …] by its own rule for a dry foot: the posts with the streets' names, traffic lights, bus stops and their roofs, railings and hedges between roadways */
export function signsOf(base) {
  const b0 = zlib.gunzipSync(fs.readFileSync(base + 'street.bin')), b = b0.buffer.slice(b0.byteOffset, b0.byteOffset + b0.byteLength), n0 = new DataView(b).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 8, n0)));
  const row = k => { const [at, n, c, wide, step] = h.at[k], B = new Uint8Array(b, 8 + n0 + at), a = new Int32Array(n * c); for (let q = 0; q < c; q++) { const p = q * n * (wide ? 2 : 1); let v = 0; for (let i = 0; i < n; i++) { let u = B[p + i]; if (wide) u |= B[p + n + i] << 8; if (step) u = v = (v + ((u >>> 1) ^ -(u & 1))) & 65535; a[i * c + q] = u; } } return a; };
  const D = Object.fromEntries(Object.keys(h.at).map(k => [k, row(k)])), where = new Map(), o = Array(10).fill(0), within = (R, x, z) => !!R && R.some(q => inRing(q, x, z)); for (const [i, j, ...n] of h.sq) { where.set(i + '_' + j, { o: o.slice(), n }); n.forEach((v, q) => { o[q] += v; }); }
  return (i, j, T) => {
    const rec = where.get(i + '_' + j), out = []; if (!rec) return out; const { ashore, planted, apart, cornered } = footing(T.ground.walk), lit = (T.lights || []).map(q => [q[7], q[8]]), [oP, , , , oH, oB, oM] = rec.o, [nP, , , , nH, nB, nM] = rec.n;
    for (let k = oH; k < oH + nH; k++) { const x = D.H[2 * k] * U5, z = D.H[2 * k + 1] * U5, a = within(T.still, x, z) ? null : ashore(x, z); if (a) { out.push(['light', ...a]); lit.push(a); } }
    for (let k = oP; k < oP + nP; k++) { const a = ashore(D.P[2 * k] * U5, D.P[2 * k + 1] * U5); if (a && !(T.posted && T.posted.some(p => Math.hypot(p[0] - a[0], p[1] - a[1]) < 42))) out.push(['post', ...apart(cornered(a, T.ways), lit)]); }
    for (let k = oB; k < oB + nB; k++) { const x = D.B[2 * k] * U5, z = D.B[2 * k + 1] * U5, a = within(T.still, x, z) ? null : ashore(x, z); if (a) out.push([D.Bk[k] ? 'shelter' : 'busstop', ...a]); }
    for (let k = oM; k < oM + nM; k++) { const x = D.M[2 * k] * U5, z = D.M[2 * k + 1] * U5, a = D.Mk[k] === 1 && !within(T.quiet, x, z) ? planted(x, z) : null; if (a) out.push(['hedge', ...a]); }
    return out;
  };
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const [day, ...P] = process.argv.slice(2), C = await cityOf(); await C.when(day);
  for (const p of P) { const [x, z] = p.split(',').map(Number), i = Math.floor(x / TS), j = Math.floor(z / TS), r = await C.W.square({ i, j }), q = r && groundAt(r.ground)(x - i * TS, z - j * TS); console.log(p, q ? q[0] + ' ' + (q[1] * 100).toFixed(0) + ' cm' : 'nothing', (await housesIn(C.W, i, j)).some(h => inRing(h, x - i * TS, z - j * TS)) ? 'in a house' : ''); }
}
