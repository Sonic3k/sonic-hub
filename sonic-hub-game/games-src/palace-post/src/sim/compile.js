/* Reads a level as it is written in src/levels (one instruction a line, distances in squares, y counted from the ground
   line up) and lays it out: the grid, who stands where, what moves. A level is a row of strips, left to right.
   Its pace says how quick everybody in it is: 0.85 on the coast, 1.45 on the last floor.

     g x0 x1 [h]               ground from x0 to x1, its top at h (0 when left out)
     w x0 x1 y0 y1 [style]     a solid piece of wall, floor or ceiling between two heights
     t x0 x1 y [style]         a thin floor that can be jumped up through, its top at y
     b x y ROW[/ROW…]          blocks, the top row first when there are several; the letters are in BLOCKS below
     st x n [dir] [base]       a flight of n stone steps going up to the right (dir 1) or down (dir -1)
     o x y n [dx] [dy]         n coins, one square apart unless dx, dy say otherwise
     e kind x y [k=v …]        somebody (see foes.js)
     pipe id x y [k=v …]       a pipe two squares wide with its mouth at height y. to=id: where it leads; dir=d hangs
                               from above, r / l lies on its side; base=y: what it stands on; shut=1 only lets out
     door id x y [to=id]       a door standing on y
     lift x y0 y1 v=2 n=2      platforms going round between two heights, up (v > 0) or down; spike=u|d, w=2
     rail x y x2 y2 [t=4]      a platform sliding between two points and back
     pair x y x2 y2 top        two platforms on one rope over two wheels
     hover x y [dx] [dy] [t=4] a small flying platform
     swing x y len [t=3]       a platform on a rope hung from x, y
     orb x y [x2 y2] [t=4]     a spiked ball, still or sliding
     beam x y0 y1 [on] [off] [at]
     spk x0 x1 y [d]           spikes standing on y (or, d, hanging under y)
     lad x y0 y1               a ladder
     hill x0 y0 x1 y1 …        a line of smooth ground through these points
     box n x y                 the numbered box the level ends with
     start x y [how] · exit how [x] [y] · chk x y · letter x y
     zone theme x0 x1 y0 y1    a room with its own light and its own frame for the camera
     anything else             is for the eye only (palm, tree, mt, cloud, win …) and goes to deco                  */

import { T, SOLID, BELOW } from './const.js';

export const BLOCKS = {
  B: [T.BRICK], '#': [T.STONE], H: [T.CRATE], N: [T.BOUNCE], O: [T.BOUNCE], '!': [T.FRAGILE, 'coin'], P: [T.BUTTON], x: [T.USED],
  '?': [T.PRIZE, 'coin'], M: [T.PRIZE, 'power'], C: [T.PRIZE, 'coins'], U: [T.PRIZE, 'up'], '*': [T.PRIZE, 'star'],
  L: [T.PRIZE, 'leaf'], S: [T.PRIZE, 'shield'], b: [T.BRICK, 'power'], c: [T.BRICK, 'coins'], s: [T.BRICK, 'star'], u: [T.BRICK, 'up'],
  o: [T.COIN],
};

const num = s => (s !== undefined && s !== '' && !isNaN(+s) ? +s : s);

export function compile(src) {
  const strips = src.strips.map(t => t.trim().split('\n').map(l => l.replace(/\/\/.*$/, '').trim()).filter(Boolean));
  const widths = strips.map(ls => { const m = ls.find(l => /^width\s/.test(l)); if (!m) throw new Error(`${src.name}: a strip has no width`); return +m.split(/\s+/)[1]; });
  const w = widths.reduce((a, b) => a + b, 0), top = src.top || 18, h = top + BELOW;
  const tiles = new Uint8Array(w * h);
  const L = {
    n: src.n, name: src.name, theme: src.theme, w, h, top, tiles, fluid: src.fluid || 'water', fluidY: src.fluidY ?? -0.9,
    content: new Map(), rects: [], hills: [], ents: [], plats: [], pipes: [], doors: [], decos: [], zones: [], checks: [], letters: [],
    lads: [], start: { x: 2, y: 0, how: 'walk' }, exit: 'walk', box: null, swim: !!src.swim, dark: src.dark || 0, pace: src.pace || 1,
    strips: widths, src,
  };
  L.code = (x, y) => (x < 0 || x >= w || y < -BELOW || y >= top ? 0 : tiles[(y + BELOW) * w + x]);
  const at = (x, y) => (y + BELOW) * w + x;
  const put = (x, y, c) => { if (x < 0 || x >= w || y < -BELOW || y >= top) return; tiles[at(x, y)] = c; };
  const fill = (x0, x1, y0, y1, c) => { for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) put(x, y, c); };
  let ox = 0, order = 0;
  strips.forEach((lines, si) => {
    for (const line of lines) {
      const a = line.split(/\s+/), cmd = a[0], kv = {}, v = [];
      for (const s of a.slice(1)) { const m = /^([a-z]\w*)=(.*)$/i.exec(s); if (m) kv[m[1]] = num(m[2]); else v.push(num(s)); }
      const X = n => ox + n;
      switch (cmd) {
        case 'width': break;
        case 'g': { const y = v[2] ?? 0, st = v[3] || src.ground || 'ground'; fill(X(v[0]), X(v[1]), -BELOW, y, T.GROUND); L.rects.push({ x0: X(v[0]), x1: X(v[1]), y0: -BELOW, y1: y, st, order: order++, g: true }); break; }
        case 'w': { const st = v[4] || src.wall || 'wall'; fill(X(v[0]), X(v[1]), v[2], Math.min(v[3], top), T.GROUND); L.rects.push({ x0: X(v[0]), x1: X(v[1]), y0: v[2], y1: v[3], st, order: order++, ...kv }); break; }
        case 't': { const st = v[3] || src.thin || 'plank'; fill(X(v[0]), X(v[1]), v[2] - 1, v[2], T.SEMI); L.rects.push({ x0: X(v[0]), x1: X(v[1]), y0: v[2] - 1, y1: v[2], st, thin: true, order: order++, stem: kv.stem !== undefined ? X(kv.stem) : undefined }); break; }
        case 'b': String(a.slice(3).join(' ')).split('/').forEach((row, r, all) => [...row].forEach((ch, i) => {
          if (ch === '.' || ch === ' ') return; const d = BLOCKS[ch]; if (!d) throw new Error(`${src.name}: no block "${ch}" in "${line}"`);
          const x = X(+a[1]) + i, y = +a[2] + (all.length - 1 - r); put(x, y, d[0]); if (d[1]) L.content.set(at(x, y), d[1]);
        })); break;
        case 'st': { const [x, n, dir = 1, base = 0] = v; for (let i = 0; i < n; i++) fill(X(x + i), X(x + i + 1), base, base + (dir > 0 ? i + 1 : n - i), T.STONE); break; }
        case 'o': for (let i = 0; i < (v[2] || 1); i++) put(X(v[0] + i * (v[3] ?? 1)), v[1] + i * (v[4] ?? 0), T.COIN); break;
        case 'e': if (v[0] === 'cannon') { const b = v[2] ?? 0, hgt = kv.h ?? 2; for (let i = 0; i < hgt; i++) put(X(v[1]), b + i, i === hgt - 1 ? T.GUN : (i === hgt - 2 ? T.CRATE : T.STONE)); L.ents.push({ k: 'cannon', x: X(v[1]) + 0.5, y: b + hgt - 1, ...kv }); } else L.ents.push({ k: v[0], x: X(v[1]) + 0.5, y: v[2] ?? 0, ...kv }); break;
        case 'pipe': { const [id, x, y] = v, d = kv.dir || 'u', base = kv.base ?? (d === 'd' ? top : 0), p = { id: String(id), x: X(x), y, dir: d, to: kv.to !== undefined ? String(kv.to) : null, shut: !!kv.shut, base, len: kv.len || 2, col: kv.col || 0 };
          if (d === 'u') fill(p.x, p.x + 2, base, y, T.PIPE); else if (d === 'd') fill(p.x, p.x + 2, y, base, T.PIPE); else if (d === 'r') fill(p.x, p.x + p.len, y, y + 2, T.PIPE); else fill(p.x, p.x + p.len, y, y + 2, T.PIPE);
          L.pipes.push(p); break; }
        case 'door': L.doors.push({ id: String(v[0]), x: X(v[1]), y: v[2], to: kv.to !== undefined ? String(kv.to) : null, big: kv.big || 0 }); break;
        case 'lift': L.plats.push({ k: 'lift', x: X(v[0]), y0: v[1], y1: v[2], v: kv.v ?? 2, n: kv.n ?? 2, w: kv.w ?? 2, spike: kv.spike || '', at: kv.at ?? 0 }); break;
        case 'rail': L.plats.push({ k: 'rail', x: X(v[0]), y: v[1], x2: X(v[2]), y2: v[3], T: kv.t ?? 4, w: kv.w ?? 2, at: kv.at ?? 0 }); break;
        case 'pair': L.plats.push({ k: 'pair', x: X(v[0]), y: v[1], x2: X(v[2]), y2: v[3], top: v[4], w: kv.w ?? 2 }); break;
        case 'hover': L.plats.push({ k: 'hover', x: X(v[0]), y: v[1], dx: v[2] || 0, dy: v[3] || 0, T: kv.t ?? 4.4, w: kv.w ?? 2.6, at: kv.at ?? 0 }); break;
        case 'swing': L.plats.push({ k: 'swing', x: X(v[0]), y: v[1], len: v[2], T: kv.t ?? 3.4, a: kv.a ?? 0.75, w: kv.w ?? 2.6, at: kv.at ?? 0 }); break;
        case 'up': case 'down': for (let i = 0; i < (v[2] || 1); i++) L.plats.push({ k: cmd, x: X(v[0]) + i, y: v[1] + 1, w: 1, go: kv.go ?? 4 }); break;
        case 'orb': L.ents.push({ k: 'orb', x: X(v[0]), y: v[1], x2: v[2] !== undefined ? X(v[2]) : X(v[0]), y2: v[3] ?? v[1], T: kv.t ?? 4, at: kv.at ?? 0 }); break;
        case 'beam': L.ents.push({ k: 'beam', x: X(v[0]) + 0.5, y: v[1], y2: v[2], on: v[3] ?? 1.5, off: v[4] ?? 1.7, at: v[5] ?? 0 }); break;
        case 'spk': for (let x = v[0]; x < v[1]; x++) put(X(x), v[3] === 'd' ? v[2] - 1 : v[2], v[3] === 'd' ? T.SPIKE_DOWN : T.SPIKE); break;
        case 'lad': fill(X(v[0]), X(v[0]) + 1, v[1], v[2], T.LADDER); L.lads.push({ x: X(v[0]), y0: v[1], y1: v[2] }); break;
        case 'hill': { const p = []; for (let i = 0; i < v.length; i += 2) p.push([Math.max(X(v[i]), i ? p[p.length - 1][0] + 0.15 : -1e9), v[i + 1]]); /* a cliff is a very steep line */ L.hills.push(layHill({ pts: p, st: kv.st || 'hill', x0: p[0][0], x1: p[p.length - 1][0] })); break; }
        case 'box': L.box = { n: v[0], x: X(v[1]), y: v[2] }; put(X(v[1]), v[2], T.STONE); break;
        case 'start': L.start = { x: X(v[0]) + 0.5, y: v[1] ?? 0, how: v[2] || 'walk' }; break;
        case 'exit': L.exit = v[0]; L.exitTo = v[1] !== undefined ? X(v[1]) : null; L.exitY = v[2]; break;
        case 'chk': L.checks.push({ x: X(v[0]) + 0.5, y: v[1] ?? 0, i: L.checks.length }); break;
        case 'letter': L.letters.push({ x: X(v[0]) + 0.5, y: v[1] + 0.05, i: L.letters.length }); break;
        case 'zone': L.zones.push({ theme: v[0], x0: X(v[1]), x1: X(v[2]), y0: v[3], y1: v[4], ...kv }); break;
        default: L.decos.push({ k: cmd, a: v.map((n, i) => (typeof n === 'number' && (i === 0 || (cmd === 'mt' && i > 1)) ? X(n) : n)), ...kv });
      }
    }
    ox += widths[si];
  });
  for (const p of L.plats) if (p.k === 'down') for (let y = p.y - 2; y >= p.y - p.go - 1; y--) if (SOLID[L.tiles[at(p.x, y)]]) { p.go = p.y - y - 2; break; }   // what sinks comes to rest on the floor
  const lie = q => { let y = q.y; for (const h of L.hills) if (q.x >= h.x0 && q.x <= h.x1) y = Math.max(y, h.hs[Math.round((q.x - h.x0) / h.step)]); q.y = y; }; L.checks.forEach(lie);
  if (!L.zones.length || L.zones[0].x0 !== 0) L.zones.unshift({ theme: L.theme, x0: 0, x1: src.main ?? w, y0: src.y0 ?? -3, y1: src.y1 ?? top });
  L.at = at;
  return L;
}

/** smooth ground: the points of a hill joined by an even curve, read off every quarter of a square */
export function layHill(h, step = 0.25) {
  const p = h.pts, n = Math.round((h.x1 - h.x0) / step), hs = new Float32Array(n + 1), m = [];
  for (let i = 0; i < p.length; i++) {                       // slopes that never overshoot a point
    const a = p[i - 1], b = p[i], c = p[i + 1]; if (!a || !c) { const q = a ? [a, b] : [b, c]; m.push((q[1][1] - q[0][1]) / (q[1][0] - q[0][0])); continue; }
    const s0 = (b[1] - a[1]) / (b[0] - a[0]), s1 = (c[1] - b[1]) / (c[0] - b[0]); m.push(s0 * s1 <= 0 ? 0 : 2 * s0 * s1 / (s0 + s1));
  }
  for (let i = 0, k = 0; i <= n; i++) {
    const x = h.x0 + i * step; while (k < p.length - 2 && x > p[k + 1][0]) k++;
    const w = p[k + 1][0] - p[k][0], u = Math.min(1, (x - p[k][0]) / w), u2 = u * u, u3 = u2 * u;
    hs[i] = (2 * u3 - 3 * u2 + 1) * p[k][1] + (u3 - 2 * u2 + u) * w * m[k] + (-2 * u3 + 3 * u2) * p[k + 1][1] + (u3 - u2) * w * m[k + 1];
  }
  h.hs = hs; h.step = step; return h;
}
