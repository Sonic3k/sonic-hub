// Two surfaces that lie open to the sky at one height in two colours fight for every point of the picture: it flickers as he moves. This finds them, on the triangles the page draws (engine/world/tilework.js),
// at one point a square metre over a whole world.
//   node tools/flicker.mjs [place]        from the module's folder: how many square metres, between what, and where most
import fs from 'fs';
const T = 500, NEAR = 0.0028, AX = 0.5291, AZ = 0.4637, NAMES = ['plain', 'road', 'conc', 'marks'];   // (NEAR: what the card still tells apart a hundred metres off; the point in each square metre lies on no outline)
/** → { count: { 'road+road at -0.02': m², … }, spots: [[m², what, x, z], …] }. dir: the world's folder (a URL), build: builderOfText().build */
export function flicker(dir, build) {
  const files = fs.readdirSync(new URL('tiles/', dir)).map(f => f.match(/^(-?\d+)_(-?\d+)\.json$/)).filter(Boolean).map(m => ({ i: +m[1], j: +m[2], f: m[0] })).sort((a, b) => a.j - b.j || a.i - b.i);
  const blocks = new Map(), count = {}, spots = [];
  const block = (i, j) => { const k = i + ':' + j; let b = blocks.get(k); if (!b) blocks.set(k, b = { i, j, y: new Float32Array(2 * T * T).fill(-9), c: new Uint32Array(2 * T * T), m: new Uint8Array(2 * T * T) }); return b; };
  const put = (X, Z, y, c, m) => {                                                    // the two highest at a point; what is the same thing twice counts once
    const i = Math.floor(X / T), j = Math.floor(Z / T), b = block(i, j), k = 2 * ((Z - j * T) * T + (X - i * T));
    if (y > b.y[k] + 1e-6) { b.y[k + 1] = b.y[k]; b.c[k + 1] = b.c[k]; b.m[k + 1] = b.m[k]; b.y[k] = y; b.c[k] = c; b.m[k] = m; }
    else if (y > b.y[k + 1] && !(Math.abs(y - b.y[k]) < NEAR && b.c[k] === c && b.m[k] === m)) { b.y[k + 1] = y; b.c[k + 1] = c; b.m[k + 1] = m; }
  };
  const done = j => {                                                                 // the rows of squares nothing can reach any more
    for (const [k, b] of blocks) if (b.j < j) {
      const per = {};
      for (let q = 0; q < T * T; q++) {
        const a = 2 * q; if (b.y[a] < -8 || b.y[a] - b.y[a + 1] > NEAR) continue;
        const c = b.c[a], d = b.c[a + 1], f = s => Math.abs((c >> s & 1023) - (d >> s & 1023)); if (Math.max(f(0), f(10), f(20)) < 8) continue;      // (a colour is told in 250ths: under 3 in a hundred does not show)
        const n = [NAMES[b.m[a]], NAMES[b.m[a + 1]]].sort().join('+') + (b.y[a] > 0.3 ? ' up' : ' at ' + b.y[a].toFixed(2)), g = n + '|' + (q % T >> 4) + '|' + (Math.floor(q / T) >> 4); count[n] = (count[n] || 0) + 1; per[g] = (per[g] || 0) + 1;
      }
      for (const [g, v] of Object.entries(per)) { const [n, u, w] = g.split('|'); spots.push([v, n, b.i * T + 16 * +u + 8, b.j * T + 16 * +w + 8]); } blocks.delete(k);
    }
  };
  let row = null;
  for (const q of files) {
    if (q.j !== row) { if (row !== null) done(q.j - 1); row = q.j; }
    const { tile: t } = build(JSON.parse(fs.readFileSync(new URL('tiles/' + q.f, dir)))), ox = q.i * T, oz = q.j * T;
    NAMES.forEach((name, m) => {
      const g = t[name]; if (!g || !g.n) return; const P = g.pos, C = g.col, N = g.nor;
      for (let v = 0; v < g.n; v += 3) {
        if (N[3 * v + 1] < 100) continue;                                             // (what lies, not what stands)
        const x0 = P[3 * v], y0 = P[3 * v + 1], z0 = P[3 * v + 2], x1 = P[3 * v + 3], y1 = P[3 * v + 4], z1 = P[3 * v + 5], x2 = P[3 * v + 6], y2 = P[3 * v + 7], z2 = P[3 * v + 8], d = (x1 - x0) * (z2 - z0) - (x2 - x0) * (z1 - z0); if (Math.abs(d) < 1e-6) continue;
        const c = [0, 1, 2].reduce((s, k) => s | (Math.min(1023, C[3 * v + k] * 250) | 0) << 10 * k, 0);
        for (let z = Math.ceil(Math.min(z0, z1, z2) - AZ); z + AZ <= Math.max(z0, z1, z2); z++) for (let x = Math.ceil(Math.min(x0, x1, x2) - AX); x + AX <= Math.max(x0, x1, x2); x++) {
          const px = x + AX - x0, pz = z + AZ - z0, a = (px * (z2 - z0) - (x2 - x0) * pz) / d, b = ((x1 - x0) * pz - px * (z1 - z0)) / d; if (a >= 0 && b >= 0 && a + b <= 1) put(x + ox, z + oz, y0 + a * (y1 - y0) + b * (y2 - y0), c, m);
        }
      }
    });
  }
  done(1e9); return { count, spots: spots.sort((a, b) => b[0] - a[0]) };
}
if (process.argv[1] && import.meta.url.endsWith(process.argv[1].split('/').pop())) {
  const { builderOfText } = await import('../engine/world/tilework.js'), r = flicker(new URL(`../places/${process.argv[2] || 'south-bay'}/world/`, import.meta.url), builderOfText().build), n = {};
  for (const [k, v] of Object.entries(r.count).sort((a, b) => b[1] - a[1])) console.log(String(v).padStart(7), 'm²', k); for (const s of r.spots) if ((n[s[1]] = (n[s[1]] || 0) + 1) <= 3) console.log(s.join(' '));
}
