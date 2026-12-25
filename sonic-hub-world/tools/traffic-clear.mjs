// After a bake has written the other cars' lanes (places/<place>/data/traffic.py): what lies on something drawn is struck out, so that no
// car drives there — a way over a crossing that cuts a walk's corner or a median, a lane the map draws through a building, a line of
// parked cars; and a turning lane his own drives' lines cut over the other way. Then the lanes that lead nowhere any more, back to the last crossing with another way on. Said, not silent: the counts.
//   node tools/traffic-clear.mjs <world dir>
import fs from 'fs';
import path from 'path';
const dir = path.resolve(process.argv[2]); process.env.TRAFFIC_WORLD = dir;
const { world, lines, against, laps, over, round } = await import('./traffic-bench.mjs');
const said = {}, HEAD = ['v', 'i', 'j', 'g'], bodyOf = t => JSON.stringify(Object.fromEntries([...HEAD, ...Object.keys(t).filter(c => !HEAD.includes(c)).sort()].map(c => [c, t[c]])));
/* first of all: a lane that runs on past the last square of the world ends where the ground does, a metre short of it (a car drove on over nothing, and stood there in the air, 90 m past the edge) */
{ const I = JSON.parse(fs.readFileSync(path.join(dir, 'index.json'))), T = I.tile * 100, have = new Set(I.tiles.map(t => t[0] + '_' + t[1]));
  for (const k of have) {
    const f = path.join(dir, 'tiles', k + '.json'), t = JSON.parse(fs.readFileSync(f)); if (!t.tr) continue; let n = 0;
    t.tr = t.tr.flatMap(r => {
      let q = 10 + 2 * r[9]; const up = r[q++], m = (r.length - q) / (up ? 3 : 2), P = []; let x = 0, z = 0, y = 0; for (let i = 0; i < m; i++) { x += r[q++]; z += r[q++]; P.push([x, z, 0]); } if (up) for (let i = 0; i < m; i++) { y += r[q++]; P[i][2] = y; }
      const off = (x, z) => !have.has((t.i + Math.floor(x / T)) + '_' + (t.j + Math.floor(z / T))); let end = null;
      for (let i = 0; i + 1 < m && !end; i++) { const [a, b] = [P[i], P[i + 1]], L = Math.hypot(b[0] - a[0], b[1] - a[1]), steps = Math.max(1, Math.ceil(L / 50)); for (let c = 0; c <= steps; c++) { const u = c / steps; if (off(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)) { end = [i, Math.max(0, u - 100 / Math.max(L, 1))]; break; } } }
      if (!end) return [r]; const [i, u] = end, a = P[i], b = P[i + 1]; P.length = i + 1; if (u > 0) P.push(a.map((v, c) => Math.round(v + (b[c] - v) * u))); let len = 0; for (let c = 1; c < P.length; c++) len += Math.hypot(P[c][0] - P[c - 1][0], P[c][1] - P[c - 1][1]); n++;
      if (P.length < 2 || len < 1400) { said['lanes struck: no ground under them'] = (said['lanes struck: no ground under them'] || 0) + 1; return []; } said['lanes ended at the edge of the ground'] = (said['lanes ended at the edge of the ground'] || 0) + 1;
      const step = c => P.map((p, e) => p[c] - (e ? P[e - 1][c] : 0)), sx = step(0), sz = step(1); return [[...r.slice(0, 5), 0, 0, 0, 0, 0, up, ...sx.flatMap((v, e) => [v, sz[e]]), ...(up ? step(2) : [])]];
    });
    if (n) fs.writeFileSync(f, bodyOf(t));
  } }
const W = world(), R = new Map(); let ix = JSON.parse(fs.readFileSync(path.join(dir, 'index.json')));
for (const k of W.have) { const t = W.tile(k); for (const r of t.tr || []) R.set(r[0], { r, k }); }
const next = r => { const o = []; for (let q = 0; q < r[9]; q++) o.push([r[10 + 2 * q], r[11 + 2 * q]]); return o; }, setNext = (e, n) => { e.r = [...e.r.slice(0, 9), n.length, ...n.flat(), ...e.r.slice(10 + 2 * e.r[9])]; };
const count = (k, n = 1) => { said[k] = (said[k] || 0) + n; };
const led = new Set(); for (const e of R.values()) for (const n of next(e.r)) led.add(n[0]);
const L = lines(W), bad = new Set(), gone = new Set(), cut = new Set();
/** a lane nothing leads into (a freeway that begins out of a street) begun d metres further on, if that leaves most of it */
function begin(id, d) {
  const e = R.get(id); if (led.has(id)) return false; const r = e.r; let k = 10 + 2 * r[9]; const up = r[k++], n = (r.length - k) / (up ? 3 : 2), P = []; let x = 0, z = 0, y = 0; for (let q = 0; q < n; q++) { x += r[k++]; z += r[k++]; P.push([x, z, 0]); } if (up) for (let q = 0; q < n; q++) { y += r[k++]; P[q][2] = y; }
  let at = 0, q = 0; const cm = d * 100; for (; q < n - 1; q++) { const l = Math.hypot(P[q + 1][0] - P[q][0], P[q + 1][1] - P[q][1]); if (at + l > cm) { const t = (cm - at) / l; P.splice(0, q + 1, P[q].map((v, i) => Math.round(v + (P[q + 1][i] - v) * t))); break; } at += l; } if (q >= n - 1 || P.length < 2) return false;
  const T = W.T * 100, [i, j] = e.k.split('_').map(Number); if (Math.floor(P[0][0] / T) || Math.floor(P[0][1] / T)) { const di = Math.floor(P[0][0] / T), dj = Math.floor(P[0][1] / T), k2 = (i + di) + '_' + (j + dj); if (!W.have.has(k2)) return false; for (const p of P) { p[0] -= di * T; p[1] -= dj * T; } e.k = k2; }
  const step = c => P.map((p, m) => p[c] - (m ? P[m - 1][c] : 0)), sx = step(0), sz = step(1); e.r = [...r.slice(0, 10 + 2 * r[9] + 1), ...sx.flatMap((v, m) => [v, sz[m]]), ...(up ? step(2) : [])]; return true;
}
for (const what of ['walk', 'median', 'building', 'parked']) for (const q of L[what]) { if (q[2] === 'lane') { if (q[5] === 4 && begin(q[3], q[6] + 3)) { if (!cut.has(q[3])) count('freeway lanes begun past a ' + what); cut.add(q[3]); } else { if (!gone.has(q[3])) count('lanes struck: over a ' + what); gone.add(q[3]); } } else { if (!bad.has(q[3])) count('ways struck: over a ' + what); bad.add(q[3]); } }
for (const [id] of against(W)) if (!gone.has(id)) { gone.add(id); count('lanes struck: his own drive cuts over them the other way'); }
for (const [a, b] of over(W)) if (!bad.has(a + '>' + b)) { bad.add(a + '>' + b); count('ways struck: a ramp over a freeway\'s lanes it does not lead into'); }
for (const [a, b] of round(W)) if (!bad.has(a + '>' + b)) { bad.add(a + '>' + b); count('ways struck: right round on the spot'); }
const alive = new Map(); for (const [id, e] of R) alive.set(id, next(e.r).filter(n => R.has(n[0])).length > 0);
// a street's blind end: a car that went in could not come out, and would stand there with others behind it (at the edge of the world they go on, out of it)
const last = e => { const r = e.r; let k = 10 + 2 * r[9]; const up = r[k++], n = (r.length - k) / (up ? 3 : 2), [i, j] = e.k.split('_').map(Number); let x = i * W.T, z = j * W.T; for (let q = 0; q < n; q++) { x += r[k++] / 100; z += r[k++] / 100; } return [x, z]; };
for (const [id, e] of R) if (!alive.get(id) && !gone.has(id) && e.r[1] < 4) { const [x, z] = last(e); if ([-60, 60].every(a => [-60, 60].every(b => W.have.has(Math.floor((x + a) / W.T) + '_' + Math.floor((z + b) / W.T))))) { gone.add(id); count('lanes struck: a blind end'); } }
for (const id of gone) R.delete(id);
for (const [id, e] of R) setNext(e, next(e.r).filter(n => !gone.has(n[0]) && !bad.has(id + '>' + n[0])));
for (let more = true; more;) { more = false; for (const [id, e] of R) if (alive.get(id) && !next(e.r).some(n => R.has(n[0]))) { R.delete(id); more = true; count('lanes that led only there'); } }
for (let more = true; more;) { more = false; const into = new Set(); for (const e of R.values()) for (const n of next(e.r)) into.add(n[0]); for (const [id, e] of R) if (!into.has(id) && e.r[1] < 4 && e.r[9] === 0) { R.delete(id); more = true; count('lanes nothing leads into or out of'); } }
let kept = 0, was = 0; const by = new Map(); for (const [id, e] of R) { setNext(e, next(e.r).filter(n => R.has(n[0]))); if (!by.has(e.k)) by.set(e.k, []); by.get(e.k).push(e.r); kept++; }
for (const q of ix.tiles) { const k = q[0] + '_' + q[1], t = W.tile(k); was += (t.tr || []).length; const rows = by.get(k); if (rows) t.tr = rows.sort((a, b) => a[0] - b[0]); else delete t.tr; const h = ['v', 'i', 'j', 'g'], body = JSON.stringify(Object.fromEntries([...h, ...Object.keys(t).filter(c => !h.includes(c)).sort()].map(c => [c, t[c]]))), f = path.join(dir, 'tiles', k + '.json'); if (body !== fs.readFileSync(f, 'utf8')) fs.writeFileSync(f, body); q[2] = Buffer.byteLength(body); }
let text = fs.readFileSync(path.join(dir, 'index.json'), 'utf8'); for (const q of ix.tiles) text = text.replace(new RegExp(`\\[${q[0]},${q[1]},\\d+,${q[3]}\\]`), JSON.stringify(q)); fs.writeFileSync(path.join(dir, 'index.json'), text);   // (the sizes alone: the rest as the bake wrote it)
// and what is left that lies on one another, for the page to keep two cars off it at once (traffic.js: laps)
{ const W2 = world(), X = laps(W2); let n = 0, text = fs.readFileSync(path.join(dir, 'index.json'), 'utf8'); for (const q of ix.tiles) { const k = q[0] + '_' + q[1], t = W2.tile(k), f = path.join(dir, 'tiles', k + '.json'), was = JSON.stringify(t); delete t.tx; if (X[k]) { t.tx = X[k]; n += X[k].length; } const h = ['v', 'i', 'j', 'g'], body = JSON.stringify(Object.fromEntries([...h, ...Object.keys(t).filter(c => !h.includes(c)).sort()].map(c => [c, t[c]]))); if (body !== was) fs.writeFileSync(f, body); const size = Buffer.byteLength(body); text = text.replace(new RegExp(`\\[${q[0]},${q[1]},\\d+,${q[3]}\\]`), JSON.stringify([q[0], q[1], size, q[3]])); } fs.writeFileSync(path.join(dir, 'index.json'), text); said['pairs that lie on one another'] = n; }
console.log(`the other cars' lanes: ${was} → ${kept}`, JSON.stringify(said));
