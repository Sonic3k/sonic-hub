// Floods a world's walk zone from one point of its streets, as the walker himself steps (engine/nav.js: reach — the ground's
// height goes with him, up a kerb or a step, never off a drop), in cells of 0.25 m, and says what of it he cannot get to:
//   · every point where the page PUTS him (a site's ways out, a place's spots, a door's `out`): in the main region?
//   · every cell the tile itself lays as roadway, walk, corner or drive's apron, on which he could stand: in the main region,
//     or behind a gate drawn shut (then it joins the main region when the gates are taken away)?
//   · the pockets, the ground a person was free to stand on and is cut off from: how big, where, and behind which gate if any
// Run from the module's folder after a build: node tools/walkflood.mjs [out.json] [zone] [seed x,z]      (checks.mjs runs the same, held to it)
import fs from 'fs';

/** in the page → { main, points, ways, pockets, gates, cuts } ; seed: a point of a street */
export const FLOOD = async ({ seed, zone = 'anza', C = 0.25 }) => {
  const W = window.__world, T = 500, wait = ms => new Promise(f => setTimeout(f, ms)), S = W.tileSolids(), t0 = performance.now();
  await W.loadZones(zone); const ring = W.zone(zone).ring, bx = W.zones().find(z => z.id === zone).box, mine = (x, z) => x > bx[0] && x < bx[2] && z > bx[1] && z < bx[3] && W.zoneHas(x, z), xs = ring.filter((_, i) => i % 2 === 0), zs = ring.filter((_, i) => i % 2), x0 = Math.floor(Math.min(...xs)), z0 = Math.floor(Math.min(...zs)), nx = Math.ceil((Math.max(...xs) - x0) / C), nz = Math.ceil((Math.max(...zs) - z0) / C);
  const mid = [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...zs) + Math.max(...zs)) / 2]; W.footTo(mid[0], mid[1], 0, 0);
  for (let k = 0; k < 1500 && !W.settled(2); k++) { W.step(1e-6); await wait(30); }
  W.footTo(seed[0], seed[1], 0, 0); if (!W.foot().zone) throw new Error('the seed is not in the zone');
  const X = i => x0 + (i + 0.5) * C, Z = j => z0 + (j + 0.5) * C, cell = (x, z) => Math.floor((x - x0) / C) * nz + Math.floor((z - z0) / C), areas = W.walks().flatMap(w => w.area.filter(Array.isArray)), inArea = (x, z) => areas.some(a => x >= a[0] && x <= a[2] && z >= a[1] && z <= a[3]);
  const N = nx * nz, up = new Map(), lay = y => (y < 1.5 ? 0 : Math.floor((y + 1) / 2.5));   // (A2: floors one over another — a parking structure's —: what lies higher than 1.5 m is kept apart, storey by storey: up, cell + N × storey → its height, cm)
  const L = new Uint8Array(N), H = new Int16Array(N), Q = new Int32Array(Math.round(N * 1.1) + 1e6);   // (its region: 1 main, 2 only with the gates away, 3 … pockets, by turns; the height he stands at, cm)
  /** from the cells already in Q[0 … t) on */
  const flood = (lab, t) => { let h = 0; while (h < t) { const K = Q[h++], k = K % N, i = (k / nz) | 0, j = k % nz, y = (K < N ? H[k] : up.get(K)) / 100; for (let d = 0; d < 4; d++) { const u = i + (d === 0) - (d === 1), v = j + (d === 2) - (d === 3); if (u < 0 || v < 0 || u >= nx || v >= nz) continue; const m = u * nz + v; if (L[m] && y < 1) continue; const f = W.reach(X(u), Z(v), y); if (f === null) continue; const s = lay(f); if (s) { const M = m + s * N; if (!up.has(M)) { up.set(M, Math.round(f * 100)); Q[t++] = M; } continue; } if (L[m]) continue; L[m] = lab; H[m] = Math.round(f * 100); Q[t++] = m; } } return t; };
  const s = cell(...seed); L[s] = 1; H[s] = Math.round(W.foot().feet * 100); Q[0] = s; const main = flood(1, 1), above = up.size, upMain = new Set(up.keys());
  // the gates taken away: what is reached then and was not before
  const gates = W.gates().filter(g => mine((g.x0 + g.x1) / 2, (g.z0 + g.z1) / 2)).map(g => ({ ...g, m2: 0 })), GATE = 12;
  S.skip(GATE);
  for (const g of gates) {                                                          // from the cells of the main region beside each gate
    let t = 0; for (let x = Math.min(g.x0, g.x1) - 1; x <= Math.max(g.x0, g.x1) + 1; x += C) for (let z = Math.min(g.z0, g.z1) - 1; z <= Math.max(g.z0, g.z1) + 1; z += C) { const k = cell(x, z); if (L[k] === 1) Q[t++] = k; }
    const n0 = t; t = flood(2, t); let sx = 0, sz = 0; for (let k = n0; k < t; k++) { sx += X((Q[k] / nz) | 0); sz += Z(Q[k] % nz); } g.m2 = +((t - n0) * C * C).toFixed(1); g.at = t > n0 ? [+(sx / (t - n0)).toFixed(1), +(sz / (t - n0)).toFixed(1)] : null;
  }
  S.skip(0);
  // the pockets: what is left that he could stand on
  const pockets = []; let dust = 0;
  for (let k = 0; k < L.length; k++) { if (L[k]) continue; const x = X((k / nz) | 0), z = Z(k % nz); if (!W.zoneFree(x, z) || inArea(x, z)) continue; const y = W.zoneFloor(x, z), f = W.reach(x, z, y); if (f === null) continue; L[k] = 3; H[k] = Math.round(f * 100); Q[0] = k; const t = flood(3, 1); if (t * C * C < 4) { dust += t * C * C; continue; } let sx = 0, sz = 0; for (let q = 0; q < t; q++) { sx += X((Q[q] / nz) | 0); sz += Z(Q[q] % nz); } pockets.push({ m2: +(t * C * C).toFixed(1), x: +(sx / t).toFixed(1), z: +(sz / t).toFixed(1), at: [+x.toFixed(2), +z.toFixed(2)] }); }
  pockets.sort((a, b) => b.m2 - a.m2);
  // where the page puts him
  const points = [], put = (what, x, z, h = 0) => { if (!mine(x, z)) return; W.footTo(x, z, 0, 0, h); const p = W.walker().at(); let lab = 0; const y = W.walker().feet, s = lay(y); for (let r = 0; r <= 1 && lab !== 1; r++) for (let i = -r; i <= r; i++) for (let j = -r; j <= r; j++) { const c = cell(p[0] + i * C, p[2] + j * C), l = s ? (upMain.has(c + s * N) && Math.abs(up.get(c + s * N) / 100 - y) < 0.6 ? 1 : 0) : L[c]; if (l === 1 || !lab) lab = l; } points.push({ what, x: +p[0].toFixed(2), z: +p[2].toFixed(2), y: +y.toFixed(2), main: lab === 1, region: lab }); };
  for (const p of W.atlas().places) for (const q of p.spots) put(`${p.id} · ${q.id}`, q.foot[0], q.foot[1], q.car && q.car[3]);
  for (const w of W.walks()) for (const o of w.outs || []) put(`${w.id} · ${o.id}`, o.from[0], o.from[1]);
  for (const d of W.doors()) if (d.out) put(`door ${d.id}`, d.out[0], d.out[1]);
  // what the tiles lay for feet and wheels
  const LAID = { 0: 'roadway', 1: 'roadway', 3: 'walk', 5: 'apron' }, ways = {}, lost = [], got = new Uint8Array(nx * nz);
  const inP = (P, x, z) => { let c = false; for (let i = 0, n = P.length, j = n - 2; i < n; j = i, i += 2) if ((P[i + 1] > z) !== (P[j + 1] > z) && x < P[i] + (z - P[i + 1]) / (P[j + 1] - P[i + 1]) * (P[j] - P[i])) c = !c; return c; };
  const over = (kind, P) => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i < P.length; i += 2) { a = Math.min(a, P[i]); c = Math.max(c, P[i]); b = Math.min(b, P[i + 1]); d = Math.max(d, P[i + 1]); } const w = ways[kind] = ways[kind] || { m2: 0, main: 0, gate: 0, held: 0, lost: 0 };
    for (let i = Math.max(0, Math.floor((a - x0) / C)); i < Math.min(nx, (c - x0) / C); i++) for (let j = Math.max(0, Math.floor((b - z0) / C)); j < Math.min(nz, (d - z0) / C); j++) { const k = i * nz + j, x = X(i), z = Z(j); if (got[k] || !inP(P, x, z) || !W.zoneHas(x, z)) continue; got[k] = 1; w.m2 += C * C; const l = L[k];
      if (l === 1) w.main += C * C; else if (l === 2) w.gate += C * C; else if (l === 3) { w.lost += C * C; if (lost.length < 200) lost.push([kind, +x.toFixed(2), +z.toFixed(2)]); } else w.held += C * C; } };   // (held: something stands there — a pole, a car, a wall by the walk)
  const list = await fetch(new URL('../world/' + W.place + '/zones.json', location.href)).then(r => r.json()).then(l => l.find(z => z.id === zone).tile_list), svc = [];
  for (const f of list) { const [ti, tj] = f.slice(0, -5).split('_').map(Number), ox = ti * T, oz = tj * T, t = await fetch(new URL('../world/' + W.place + '/tiles/' + f, location.href)).then(r => r.json());
    for (const k of t.k || []) { if (!LAID[k[0]]) continue; let x = 0, z = 0, pa = null; for (let i = 1; i + 3 < k.length; i += 4) { x += k[i]; z += k[i + 1]; const q = [ox + x / 100, oz + z / 100, ox + (x + k[i + 2]) / 100, oz + (z + k[i + 3]) / 100]; if (pa) over(LAID[k[0]], [pa[0], pa[1], q[0], q[1], q[2], q[3], pa[2], pa[3]]); pa = q; } }
    for (const c of t.c || []) { let x = 0, z = 0; const P = []; for (let q = 1; q + 1 < c.length; q += 2) { x += c[q]; z += c[q + 1]; P.push(ox + x / 100, oz + z / 100); } if (P.length > 5) over('corner', P); }
    for (const r of t.r || []) { const hw = r[0] / 10; for (let i = 2; i + 3 < r.length; i += 2) { const ax = ox + r[i] / 10, az = oz + r[i + 1] / 10, bx = ox + r[i + 2] / 10, bz = oz + r[i + 3] / 10, l = Math.hypot(bx - ax, bz - az) || 1, u = -(bz - az) / l * hw, v = (bx - ax) / l * hw; svc.push([ax + u, az + v, bx + u, bz + v, bx - u, bz - v, ax - u, az - v]); } } }
  for (const P of svc) over('drive', P);                                            // (after the rest: a drive over a walk is the walk)
  for (const w of Object.values(ways)) for (const k in w) w[k] = Math.round(w[k]);
  return { main: Math.round((main - above) * C * C), above: Math.round(above * C * C), points, ways, lost, pockets, dust: Math.round(dust), gates, cuts: W.cuts().filter(c => mine(c.x, c.z)), s: Math.round((performance.now() - t0) / 1000) };
};
/** the page opened standing in each zone, and a point of a street to flood it from */
export const ZONES_AT = { anza: '?to=amie-20710&at=2019-06-15T09:00', 'el-segundo': '?to=extended-stay&by=foot&at=2015-09-10T09:00' }, SEEDS = { anza: '3725,9012', 'el-segundo': '600,-79' };
/** the row of frontage_seen.json's `closes` a gate was laid from */
export const rowOf = (g, closes) => { const x = (g.x0 + g.x1) / 2, z = (g.z0 + g.z1) / 2; for (const q of closes) for (const [a, b] of q.lines || [q.line || [q.from, q.to]]) if (Math.abs((a[0] + b[0]) / 2 - x) < 1 && Math.abs((a[1] + b[1]) / 2 - z) < 1) return q.src; return null; };

if (import.meta.url === 'file://' + process.argv[1]) {
  const { launch, open } = await import('./lib.mjs'), browser = await launch();
  const { page } = await open(browser, { width: 320, height: 240, mobile: false, place: 'south-bay', query: ZONES_AT[process.argv[3] || 'anza'] }); page.setDefaultTimeout(0);
  const r = await page.evaluate(FLOOD, { zone: process.argv[3] || 'anza', seed: (process.argv[4] || SEEDS[process.argv[3] || 'anza']).split(',').map(Number) }), closes = JSON.parse(fs.readFileSync('places/south-bay/data/frontage_seen.json')).closes; for (const g of r.gates) g.row = rowOf(g, closes);
  if (process.argv[2]) fs.writeFileSync(process.argv[2], JSON.stringify(r, null, 1));
  console.log(`main region ${r.main} m², ${r.s} s`); for (const p of r.points) console.log(p.main ? 'in ' : 'OUT', p.what, p.x, p.z, p.main ? '' : 'region ' + p.region);
  console.log(JSON.stringify(r.ways)); console.log('lost', JSON.stringify(r.lost.slice(0, 40))); for (const p of r.pockets) console.log('pocket', JSON.stringify(p)); console.log('smaller than 4 m² together', r.dust); for (const g of r.gates) console.log('gate', JSON.stringify(g)); for (const c of r.cuts) console.log('cut', JSON.stringify(c)); await browser.close();
}
