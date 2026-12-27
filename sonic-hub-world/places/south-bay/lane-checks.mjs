// The freeways' lanes, read off the tiles alone (no page): how wide they are and where they lie (data/freeway.json `mainlines` → world.py → a deck's flags), and whether the other cars keep to them (data/traffic.py):
//   - along a freeway whose lanes were measured, each direction's first lane begins as far from the barrier between them as was seen, and its lanes are as wide
//   - the other cars' lanes on a freeway run along the middle of a lane its deck draws, not astride a line
//   - where one goes in and out of a carpool lane its double line is a broken one, there and nowhere else
// Run from the module's folder: node places/south-bay/lane-checks.mjs
import fs from 'fs';

const results = [], ok = (name, cond, extra = '') => { results.push(!!cond); console.log(cond ? 'PASS' : 'FAIL', '·', name, extra ? '— ' + extra : ''); };
const here = f => JSON.parse(fs.readFileSync(new URL(f, import.meta.url))), T = 500, FT12 = 3.66;
const tiles = fs.readdirSync(new URL('./world/tiles/', import.meta.url)).map(f => here('./world/tiles/' + f));

/* the decks' pieces, segment by segment, by squares of 40 m: its two points, its lanes' edges at each (metres right of its line), how wide a lane is, how high */
const G = new Map(), cell = (x, z) => Math.floor(x / 40) + ',' + Math.floor(z / 40), S = [];
for (const t of tiles) (t.f || []).forEach((q, fi) => {
  if (q[0] !== 0) return; const n = (q.length - 6) >> 2, lw = q[1] >> 8 ? (q[1] >> 8) / 100 : FT12, tw = q[4] * lw, big = k => BigInt(q[9 + 4 * k]), P = [...Array(n).keys()].map(k => ({ x: t.i * T + q[6 + 4 * k] / 10, z: t.j * T + q[7 + 4 * k] / 10, h: q[8 + 4 * k] / 100, l: -tw / 2 + Number((big(k) >> 32n) & 255n) / 10, r: tw / 2 - Number((big(k) >> 40n) & 255n) / 10, hid: (big(k) & 8n) !== 0n }));
  for (let k = 0; k + 1 < n; k++) { const s = { a: P[k], b: P[k + 1], lw, tw, lanes: q[4], t, fi, k, flags: q[1] & 255 }; S.push(s); const x0 = Math.min(s.a.x, s.b.x) - 25, x1 = Math.max(s.a.x, s.b.x) + 25, z0 = Math.min(s.a.z, s.b.z) - 25, z1 = Math.max(s.a.z, s.b.z) + 25; for (let u = Math.floor(x0 / 40); u <= Math.floor(x1 / 40); u++) for (let v = Math.floor(z0 / 40); v <= Math.floor(z1 / 40); v++) { const c = u + ',' + v; if (!G.has(c)) G.set(c, []); G.get(c).push(s); } }
});
/** the segments a point lies abreast of that run its way: [segment, metres right of its line, how far along (0–1)] */
const abreast = (x, z, ux, uz) => (G.get(cell(x, z)) || []).flatMap(s => { const dx = s.b.x - s.a.x, dz = s.b.z - s.a.z, l = Math.hypot(dx, dz); if (l < 0.05 || (dx * ux + dz * uz) / l < 0.95) return []; const u = ((x - s.a.x) * dx + (z - s.a.z) * dz) / l / l; return u < -0.02 || u > 1.02 ? [] : [[s, ((z - s.a.z) * dx - (x - s.a.x) * dz) / l, u]]; });

/* ── the measured freeways ── */
for (const m of here('./data/freeway.json').mainlines.rows) {
  const B = m.barrier, off = [[], []], wide = new Set(); let none = 0, at = 0;
  for (let k = 0; k + 1 < B.length; k++) { const [ax, az] = B[k], [bx, bz] = B[k + 1], l = Math.hypot(bx - ax, bz - az), ux = (bx - ax) / l, uz = (bz - az) / l; for (let d = (20 - at % 20) % 20; d < l; d += 20) { const x = ax + ux * d, z = az + uz * d; if (k < 6 || k > B.length - 8) continue;
    for (const sg of [1, -1]) { const L = abreast(x - uz * sg * 9, z + ux * sg * 9, ux * sg, uz * sg).filter(([s, o]) => s.lanes >= 4 && Math.abs(o) < 14 && !(s.a.hid && s.b.hid)); if (!L.length) { none++; continue; } const [s, o, u] = L.sort((p, q) => q[0].lanes - p[0].lanes)[0]; off[sg > 0 ? 0 : 1].push([9 - (o - (s.a.l + (s.b.l - s.a.l) * u)), x, z]); wide.add(s.lw); } } at += l; }
  const far = off.flat().filter(([d]) => Math.abs(d - m.inner) > 0.35), all = off.flat().length, mean = L => L.reduce((a, q) => a + q[0], 0) / L.length;
  ok(`${m.ref}: along ${(at / 1000).toFixed(1)} km of it the first lane begins ${m.inner} m from the barrier, each way, and a lane is ${m.w} m wide`, all > 400 && far.length <= all * 0.03 && [...wide].every(w => Math.abs(w - m.w) < 0.006), `${all} places, ${none} with no deck; the means ${mean(off[0]).toFixed(2)} and ${mean(off[1]).toFixed(2)} m; ${far.length} more than 35 cm off${far.length ? ': ' + far.slice(0, 4).map(([d, x, z]) => `${d.toFixed(1)} at (${Math.round(x)}, ${Math.round(z)})`).join(' · ') : ''}; lanes ${[...wide].join(', ')} m`);
  /* where one goes in and out of the carpool lane */
  const bad = []; let len = 0; for (const s of S) { if ((s.lw !== m.w)) continue; const o = s.t.fo || [], on = []; for (let k = 0; k + 2 < o.length; k += 3) if (o[k] === s.fi && s.k >= o[k + 1] && s.k < o[k + 2]) on.push(1); const z = (s.a.z + s.b.z) / 2, way = s.b.z > s.a.z ? 'S' : 'N', want = (m.openings || []).some(([w, a, b]) => w === way && z >= a && z <= b) && (s.t.fh || []).includes(s.fi); if (on.length) len += Math.hypot(s.b.x - s.a.x, s.b.z - s.a.z); if (want !== on.length > 0 && (s.t.fh || []).includes(s.fi)) bad.push([Math.round(s.a.x), Math.round(z), way]); }
  ok(`${m.ref}: the carpool lane's double line is a broken one where one goes in and out of it, and only there`, !bad.length && len > 800, bad.length ? JSON.stringify(bad.slice(0, 6)) : `${Math.round(len)} m of it`);
}

/* ── the other cars ── */
{
  let on = 0, off = 0, away = 0; const where = [];
  for (const t of tiles) for (const r of t.tr || []) { if (r[1] !== 4) continue; const a = 10 + 2 * r[9], N = r.slice(a + 1), n = r[a] ? N.length / 3 : N.length / 2; let x = t.i * T + N[0] / 100, z = t.j * T + N[1] / 100, y = r[a] ? N[2 * n] / 100 : 0; const P = [[x, z, y]]; for (let k = 1; k < n; k++) { x += N[2 * k] / 100; z += N[2 * k + 1] / 100; if (r[a]) y += N[2 * n + k] / 100; P.push([x, z, y]); }
    for (let k = 0; k + 1 < n; k++) { const [ax, az, ay] = P[k], [bx, bz, by] = P[k + 1], l = Math.hypot(bx - ax, bz - az); if (l < 0.5) continue; const ux = (bx - ax) / l, uz = (bz - az) / l; for (let d = 5; d < l; d += 10) { const px = ax + ux * d, pz = az + uz * d, py = ay + (by - ay) * d / l; let best = null; for (const [s, o, u] of abreast(px, pz, ux, uz)) { if (Math.abs(s.a.h + (s.b.h - s.a.h) * u - py) > 1.5 || o < -s.tw / 2 - 0.6 || o > s.tw / 2 + 0.6) continue; const e = ((o + s.tw / 2) / s.lw - 0.5), q = Math.abs(e - Math.max(0, Math.min(s.lanes - 1, Math.round(e)))) * s.lw; if (best === null || q < best) best = q; }
      if (best === null) away++; else if (best <= 0.45) on++; else { off++; if (where.length < 400) where.push([px, pz, best]); } } } }
  const all = on + off; ok('the other cars keep to the middle of a freeway\'s lanes, as its deck draws them, not astride a line', all > 4000 && off <= all * 0.04, `${Math.round(all / 100)} km of their lanes, ${(100 * off / all).toFixed(1)} % more than 45 cm off a lane's middle${where.length ? ' (' + where.filter((_, i) => i % Math.ceil(where.length / 5) === 0).map(([x, z, q]) => `${q.toFixed(1)} m at (${Math.round(x)}, ${Math.round(z)})`).join(' · ') + ')' : ''}; ${Math.round(away / 100)} km beside no deck of theirs`);
}
const bad = results.filter(r => !r).length; console.log(bad ? `${bad} of ${results.length} checks FAILED` : `lanes: all ${results.length} passed`); process.exit(bad ? 1 : 0);
