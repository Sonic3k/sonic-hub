// Walks from one point of a walk zone to another as a person would: the way is found on the ground he can step on (engine/nav.js:
// reach), by the drawn walks and the painted crosswalks where there are any — a roadway counts eight times its length, a lot or
// a lawn three times —, and then he walks it, the key held, on foot or on the scooter, the tiles streaming round him as he goes.
// Run from the module's folder after a build: node tools/walkroute.mjs <zone> <x,z> <x,z> [foot|ride] [out.json] [x,z;x,z;…: by these points, in turn]
// (checks.mjs walks his ways of 2015 with it)
import fs from 'fs';

/** in the page → { found, m, s, still, said, on: { walk, crossing, road, other } (metres), pts, end } */
export const ROUTE = async ({ zone, from, to, via = [], ride = false, C = 0.25, go = true }) => {
  const W = window.__world, T = 500, wait = ms => new Promise(f => setTimeout(f, ms)), settle = async () => { for (let k = 0; k < 1200 && !W.settled(1); k++) { W.step(1e-6); await wait(15); } };
  await W.loadZones(zone);
  const pad = 90, stopsAt = [from, ...via, to], xs = stopsAt.map(p => p[0]), zs = stopsAt.map(p => p[1]), x0 = Math.min(...xs) - pad, z0 = Math.min(...zs) - pad, nx = Math.ceil((Math.max(...xs) + pad - x0) / C), nz = Math.ceil((Math.max(...zs) + pad - z0) / C), X = i => x0 + (i + 0.5) * C, Z = j => z0 + (j + 0.5) * C;
  /* what each cell is drawn as: 1 a walk, a corner, an apron · 2 a painted crossing · 3 a roadway · 0 the rest */
  const kind = new Uint8Array(nx * nz), COST = [3, 1, 1.1, 8];
  const inP = (P, x, z) => { let c = false; for (let i = 0, n = P.length, j = n - 2; i < n; j = i, i += 2) if ((P[i + 1] > z) !== (P[j + 1] > z) && x < P[i] + (z - P[i + 1]) / (P[j + 1] - P[i + 1]) * (P[j] - P[i])) c = !c; return c; };
  const lay = (v, P) => { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (let i = 0; i < P.length; i += 2) { a = Math.min(a, P[i]); c = Math.max(c, P[i]); b = Math.min(b, P[i + 1]); d = Math.max(d, P[i + 1]); } for (let i = Math.max(0, Math.floor((a - x0) / C)); i < Math.min(nx, (c - x0) / C); i++) for (let j = Math.max(0, Math.floor((b - z0) / C)); j < Math.min(nz, (d - z0) / C); j++) if (inP(P, X(i), Z(j))) kind[i * nz + j] = v; };
  const list = (await fetch(new URL('../world/' + W.place + '/zones.json', location.href)).then(r => r.json())).find(z => z.id === zone).tile_list, late = [];
  for (const f of list) {
    const [ti, tj] = f.slice(0, -5).split('_').map(Number), ox = ti * T, oz = tj * T; if (ox > x0 + nx * C || ox + T < x0 || oz > z0 + nz * C || oz + T < z0) continue;
    const t = await fetch(new URL('../world/' + W.place + '/tiles/' + f, location.href)).then(r => r.json());
    for (const k of t.k || []) { const v = k[0] < 2 ? 3 : k[0] === 3 || k[0] === 5 ? 1 : 0; if (!v) continue; let x = 0, z = 0, pa = null; for (let i = 1; i + 3 < k.length; i += 4) { x += k[i]; z += k[i + 1]; const q = [ox + x / 100, oz + z / 100, ox + (x + k[i + 2]) / 100, oz + (z + k[i + 3]) / 100]; if (pa) { const P = [pa[0], pa[1], q[0], q[1], q[2], q[3], pa[2], pa[3]]; if (v === 3) lay(3, P); else late.push([v, P]); } pa = q; } }
    for (const o of t.o || []) lay(3, o.slice(1).map((v, i) => (i % 2 ? oz : ox) + v / 10));
    for (const c of t.c || []) { let x = 0, z = 0; const P = []; for (let q = 1; q + 1 < c.length; q += 2) { x += c[q]; z += c[q + 1]; P.push(ox + x / 100, oz + z / 100); } late.push([1, P]); }
    for (const c of t.w || []) { if (c[0] !== 3 && c[0] !== 5) continue; let x = 0, z = 0; const P = []; for (let q = 2 + 2 * c[1]; q + 1 < c.length; q += 2) { x += c[q]; z += c[q + 1]; P.push(ox + x / 100, oz + z / 100); } late.push([1, P]); }
    for (const m of t.m || []) if (m[0] === 3) for (let i = 2; i + 3 < m.length; i += 2) { const ax = ox + m[i] / 100, az = oz + m[i + 1] / 100, bx = ox + m[i + 2] / 100, bz = oz + m[i + 3] / 100, l = Math.hypot(bx - ax, bz - az) || 1, u = -(bz - az) / l * m[1] / 200, v = (bx - ax) / l * m[1] / 200; late.unshift([2, [ax + u, az + v, bx + u, bz + v, bx - u, bz - v, ax - u, az - v]]); }
  }
  for (const [v, P] of late) lay(v, P);
  /* the way: A* over the ground he can step on, his height going with him */
  const mid = [(from[0] + to[0]) / 2, (from[1] + to[1]) / 2]; W.footTo(mid[0], mid[1], 0, 0); for (let k = 0; k < 1500 && !W.settled(2); k++) { W.step(1e-6); await wait(20); } W.footTo(from[0], from[1], 0, 0); await settle();
  const cell = p => Math.floor((p[0] - x0) / C) * nz + Math.floor((p[1] - z0) / C), path = [], pathG = [], pathH = [];
  const G = new Float32Array(nx * nz).fill(1e9), H = new Float32Array(nx * nz), V = new Int32Array(nx * nz).fill(-1), shut = new Uint8Array(nx * nz), heap = [], F = [];
  const push = (k, f) => { let i = heap.length; heap.push(k); F.push(f); while (i > 0) { const p = (i - 1) >> 1; if (F[p] <= f) break; heap[i] = heap[p]; F[i] = F[p]; i = p; } heap[i] = k; F[i] = f; };
  const pop = () => { const k = heap[0], n = heap.length - 1, k1 = heap.pop(), f1 = F.pop(); if (n > 0) { let i = 0; for (;;) { let c = 2 * i + 1; if (c >= n) break; if (c + 1 < n && F[c + 1] < F[c]) c++; if (F[c] >= f1) break; heap[i] = heap[c]; F[i] = F[c]; i = c; } heap[i] = k1; F[i] = f1; } return k; };
  let found = true, base = 0;
  for (let leg = 0; leg + 1 < stopsAt.length && found; leg++) {                      // (from one point to the next, in turn: `via` says which way he goes)
  const S = cell(stopsAt[leg]), E = cell(stopsAt[leg + 1]), ei = (E / nz) | 0, ej = E % nz, y0 = leg ? pathH[pathH.length - 1] : W.foot().feet;
  G.fill(1e9); V.fill(-1); shut.fill(0); heap.length = F.length = 0; G[S] = 0; H[S] = y0; push(S, 0); found = false;
  while (heap.length) {
    const k = pop(); if (shut[k]) continue; shut[k] = 1; if (k === E) { found = true; break; } const i = (k / nz) | 0, j = k % nz;
    for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) {
      if (!a && !b) continue; const u = i + a, v = j + b; if (u < 0 || v < 0 || u >= nx || v >= nz) continue; const m = u * nz + v; if (shut[m]) continue;
      const g = G[k] + Math.hypot(a, b) * C * (COST[kind[m]] + COST[kind[k]]) / 2; if (g >= G[m]) continue; const f = W.reach(X(u), Z(v), H[k]); if (f === null) continue;
      G[m] = g; H[m] = f; V[m] = k; push(m, g + Math.hypot(u - ei, v - ej) * C);
    }
  }
  if (!found) return { found, leg };
  const part = []; for (let k = E; k !== -1; k = V[k]) part.push(k); part.reverse(); for (const k of leg ? part.slice(1) : part) { path.push(k); pathG.push(base + G[k]); pathH.push(H[k]); } base += G[E];
  }
  /* straightened: a stretch is one leg while the straight line is no dearer than the way it replaces, and he can step all along it */
  const legs = [0]; for (let a = 0; a < path.length - 1;) { let b = a + 1; for (let c = Math.min(path.length - 1, a + 240); c > a + 1; c = a + Math.floor((c - a) * 0.8)) { const p = path[a], q = path[c], px = X((p / nz) | 0), pz = Z(p % nz), qx = X((q / nz) | 0), qz = Z(q % nz), L = Math.hypot(qx - px, qz - pz), n = Math.ceil(L / 0.2); let cost = 0, y = pathH[a], ok = true; for (let s = 1; s <= n && ok; s++) { const x = px + (qx - px) * s / n, z = pz + (qz - pz) * s / n, f = W.reach(x, z, y); if (f === null) { ok = false; break; } y = f; cost += L / n * COST[kind[cell([x, z])]]; } if (ok && cost <= (pathG[c] - pathG[a]) * 1.03 + 0.3) { b = c; break; } } legs.push(b); a = b; }
  const pts = legs.map(i => path[i]).map(k => [+X((k / nz) | 0).toFixed(2), +Z(k % nz).toFixed(2)]), len = pts.slice(1).reduce((s, p, i) => s + Math.hypot(p[0] - pts[i][0], p[1] - pts[i][1]), 0);
  const out = { found, way: Math.round(len), pts }; if (!go) return out;
  /* he goes */
  const key = (code, on) => dispatchEvent(new KeyboardEvent(on ? 'keydown' : 'keyup', { code, key: code.slice(-1).toLowerCase(), bubbles: true })), dt = 1 / 60, on = [0, 0, 0, 0], NM = ['other', 'walk', 'crossing', 'road'], trace = [], said = [], hear = () => { const t = document.getElementById('street').textContent; if (!said.length || said[said.length - 1][0] !== t) { const a = W.walker().at(); said.push([t, +a[0].toFixed(1), +a[2].toFixed(1)]); } };   // (said: the line above the picture, each time it changes, and where)
  W.footTo(pts[0][0], pts[0][1], 0, -4); W.step(dt); const button = document.getElementById('f-ride'); let s = 0, m = 0, still = 0, most = 0, where = null, off = 0, last = null, stops = 0;
  const seat = () => { if (ride && !W.foot().riding && !button.hidden) { button.click(); W.step(1e-6); } };
  for (let k = 1; k < pts.length; k++) {
    const p = pts[k], nx_ = pts[k + 1]; let best = 1e9, stale = 0;
    /* (1/1/2027) on the scooter he turns into the next stretch 0.8 m short of the corner and keeps to that stretch from there: he looks four metres ahead on it, not to its far end sixty metres off (half a metre beside it all the way, he went round the wrong end of a bus shelter's wall on N Nash Street and stood in the corner behind it) */
    const q0 = pts[k - 1], el = Math.hypot(p[0] - q0[0], p[1] - q0[1]) || 1, aim = a => { if (!ride || el < 6) return p; const t = Math.min(el, ((a[0] - q0[0]) * (p[0] - q0[0]) + (a[2] - q0[1]) * (p[1] - q0[1])) / el + 4); return [q0[0] + (p[0] - q0[0]) / el * t, q0[1] + (p[1] - q0[1]) / el * t]; };
    for (let n = 0; n < 60 * 400; n++) {
      const a = W.walker().at(), d = Math.hypot(p[0] - a[0], p[1] - a[2]), h = Math.atan2(aim(a)[0] - a[0], -(aim(a)[1] - a[2])) * 180 / Math.PI, v = (W.foot().riding || {}).v || 0; if (d < (ride ? 0.8 : 0.3)) break;
      if (d < best - 0.02) { best = d; stale = 0; } else if (++stale > 60 * 8) break;
      if (n === 0) { const r = v; W.walker().setPose(a[0], a[1], a[2], h, -4); void r; } else if (Math.abs(((h - a[3]) % 360 + 540) % 360 - 180) > 1.5) W.walker().setPose(a[0], a[1], a[2], h, -4);
      seat(); const turn = nx_ ? Math.abs(((Math.atan2(nx_[0] - p[0], -(nx_[1] - p[1])) * 180 / Math.PI - h) % 360 + 540) % 360 - 180) : 180, vEnd = turn > 60 ? 1.5 : turn > 25 ? 3 : 8, slow = ride && v > vEnd && d < (v * v - vEnd * vEnd) / 12 + 0.6;
      key('KeyW', !slow); key('KeyS', slow); W.step(dt); hear(); s += dt; const b = W.walker().at(), L = Math.hypot(b[0] - a[0], b[2] - a[2]); m += L; on[kind[cell([b[0], b[2]])]] += L;
      if (L < 0.2 * 1.75 * dt) { still += dt; if (still > most) { most = still; where = [+b[0].toFixed(1), +b[2].toFixed(1)]; } if (Math.abs(still - 1) < dt / 2) stops++; } else still = 0;
      if (!last || Math.hypot(b[0] - last[0], b[2] - last[1]) > 25) { last = [b[0], b[2]]; trace.push([+b[0].toFixed(1), +b[2].toFixed(1), Math.round(b[3])]); key('KeyW', false); key('KeyS', false); await settle(); }
    }
    { const a = W.walker().at(), d = Math.hypot(p[0] - a[0], p[1] - a[2]); if (d > 1.5) { off++; } }
  }
  key('KeyW', false); key('KeyS', false); W.step(dt); if (ride && W.foot().riding) { button.click(); W.step(1e-6); }
  for (let k = 0; k < 20; k++) W.step(dt); hear();
  const e = W.walker().at(); return { ...out, said, m: Math.round(m), s: Math.round(s), still: +most.toFixed(2), where, stops, missed: off, on: Object.fromEntries(on.map((v, i) => [NM[i], Math.round(v)])), end: +Math.hypot(e[0] - to[0], e[2] - to[1]).toFixed(2), trace };
};

if (import.meta.url === 'file://' + process.argv[1]) {
  const { launch, open } = await import('./lib.mjs'), { ZONES_AT } = await import('./walkflood.mjs'), [zone, a, b, how = 'foot', out, by] = process.argv.slice(2), browser = await launch(), P = s => s.split(',').map(Number);
  const { page, logs } = await open(browser, { width: 320, height: 240, mobile: false, place: 'south-bay', query: ZONES_AT[zone] }); page.setDefaultTimeout(0);
  const r = await page.evaluate(ROUTE, { zone, from: P(a), to: P(b), via: by ? by.split(';').map(P) : [], ride: how === 'ride' }); if (out) fs.writeFileSync(out, JSON.stringify(r)); const { pts, trace, ...q } = r; console.log(how, JSON.stringify(q), `${(pts || []).length} legs; errors ${logs.length}`); if (r.found) console.log(JSON.stringify(pts)); await browser.close();
}
