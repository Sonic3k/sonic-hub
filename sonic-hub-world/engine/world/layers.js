/* THE YEARS' LAYERS of a world's ground: what stood somewhere on some dates and not on others (a field before the offices
   on it, a building site before its building, a tower's old name). The tiles are baked from today's map, one for all
   dates; a layer is a row of DATA beside them (places/<world>/layers.js): from when to when it holds, what of the tiles is
   not there then (`off`) and what is (`add`), in the tiles' own words, metres of the world. A tile a layer touches is altered
   as it is read, before it is built (tiles.js), so what is drawn, what stops a walker and what a frame costs all follow; on
   dates no layer holds, nothing is read or changed. Data only: no three.js here, so the checks and the build may ask it.

   A row: { id, from, to, src, guess?,
     off: { b: [[x, z], …]                       the buildings these points lie in (or nearest, within 3 m)
            box: [[x0, z0, x1, z1, 'p', …], …] } the things of those kinds whose point (a line: every point of it) lies in the box
     add: { a: [{ kind, at: [[x, z], …] }]       ground: 1 green 2 concrete 3 bare earth 0 asphalt
            bl: [{ kind, h, at: [[x, z], …], near? }]      a wall, fence or hedge (frontage.py CLOSE_KIND's numbers; colour: CLOSE_COL's)
            p: [{ kind, at: [x, z], a?, s, … }] tree 0, palm 1 as the tile's own `p` rows after their point
            sk: [{ kind, at: [x, z], facing, h, w, text?, colour? }] } }   a small thing, h and w in metres (tilework.js `sk`)          */
import { holds } from '../atlas.js';

const T = 500, dm = v => Math.round(v * 10), keyOf = (x, z) => Math.floor(x / T) + '_' + Math.floor(z / T);
const inside = (x, z, P) => { let c = false; for (let i = 0, n = P.length, j = n - 2; i < n; j = i, i += 2) if ((P[i + 1] > z) !== (P[j + 1] > z) && x < (P[j] - P[i]) * (z - P[i + 1]) / (P[j + 1] - P[i + 1]) + P[i]) c = !c; return c; };
const off2 = (x, z, P) => { let b = 1e18; for (let i = 0, n = P.length, j = n - 2; i < n; j = i, i += 2) { const dx = P[i] - P[j], dz = P[i + 1] - P[j + 1], t = Math.max(0, Math.min(1, ((x - P[j]) * dx + (z - P[j + 1]) * dz) / (dx * dx + dz * dz || 1e-9))); b = Math.min(b, (P[j] + dx * t - x) ** 2 + (P[j + 1] + dz * t - z) ** 2); } return b; };
/** the points of a tile's row of a kind, its first number at `o` (decimetres, local) */
const POINT = { p: 1, sk: 1, pw: 1, bl: 2, pl: 2, r: 2, a: 1, u: 1, sl: null };

export function makeLayers(rows) {
  const per = new Map();                                                        // the rows that touch each tile
  const touch = (x, z, r) => { const k = keyOf(x, z); if (!per.has(k)) per.set(k, new Set()); per.get(k).add(r); };
  for (const r of rows || []) {
    for (const [x, z] of (r.off && r.off.b) || []) touch(x, z, r);
    for (const [x0, z0, x1, z1] of (r.off && r.off.box) || []) for (let i = Math.floor(x0 / T); i <= Math.floor(x1 / T); i++) for (let j = Math.floor(z0 / T); j <= Math.floor(z1 / T); j++) touch(i * T + 1, j * T + 1, r);
    for (const list of Object.values(r.add || {})) for (const q of list) touch(...(Array.isArray(q.at[0]) ? q.at[0] : q.at), r);
  }
  const gone = new Map();                                                       // the outlines of the buildings a row takes away (metres of the world), as their tiles are read
  const of = (key, when) => [...(per.get(key) || [])].filter(r => holds(r, when));
  return {
    rows: rows || [], keys: new Set(per.keys()),
    /** which layers hold on a tile on that date, in a word ('': none) */
    say: (key, when) => of(key, when).map(r => r.id).join('|'),
    /** did a building stand here that was not there on that date? (a walk zone's ground is baked with today's buildings closed, grown by the walker's radius: zone.js) */
    gone: (x, z, when) => { for (const { r, P } of gone.values()) if (holds(r, when) && (inside(x, z, P) || off2(x, z, P) < 0.0625)) return true; return false; },
    /** the tile as it was on that date (the one handed in is altered and handed back). told: what each row took out and put in, for the checks */
    alter(key, t, when, told) {
      const ox = t.i * T, oz = t.j * T, L = v => [dm(v[0] - ox), dm(v[1] - oz)];
      for (const r of of(key, when)) {
        const n = { id: r.id, b: 0, box: {}, add: {} };
        for (const [x, z] of (r.off && r.off.b) || []) {
          if (keyOf(x, z) !== key) continue; const [u, v] = L([x, z]); let best = -1, bd = 900;    // (30 dm, squared)
          (t.b || []).forEach((b, i) => { const P = b.slice(2), d = inside(u, v, P) ? 0 : off2(u, v, P); if (d < bd) { bd = d; best = i; } });
          if (best >= 0) { gone.set(r.id + '|' + x + ',' + z, { r, P: t.b[best].slice(2).map((q, i) => (i % 2 ? oz : ox) + q / 10) }); t.b.splice(best, 1); if (t.bx) t.bx.splice(best, 1); n.b++; }
        }
        for (const [x0, z0, x1, z1, ...kinds] of (r.off && r.off.box) || []) {
          const a = L([x0, z0]), c = L([x1, z1]), has = (u, v) => u >= a[0] && u <= c[0] && v >= a[1] && v <= c[1];
          for (const k of kinds) {
            const rowsOf = t[k] || [], out = k === 'sl' ? q => has(q[0] / 10, q[1] / 10) : k === 'p' || k === 'sk' || k === 'pw' ? q => has(q[1], q[2]) : q => { for (let i = POINT[k]; i + 1 < q.length; i += 2) if (!has(q[i], q[i + 1])) return false; return true; };
            const kept = rowsOf.filter(q => !out(q)); n.box[k] = (n.box[k] || 0) + rowsOf.length - kept.length; if (t[k]) t[k] = kept;
          }
        }
        for (const [k, list] of Object.entries(r.add || {})) for (const q of list) {
          const first = Array.isArray(q.at[0]) ? q.at[0] : q.at; if (keyOf(...first) !== key) continue;
          (t[k] = t[k] || []).push(
            k === 'a' ? [q.kind, ...q.at.flatMap(L)]
            : k === 'bl' ? [q.kind + (q.near === false ? 0 : 16) + 32 * (q.colour || 0), dm(q.h), ...q.at.flatMap(L)]
            : k === 'p' ? [q.kind, ...L(q.at), q.a || 0, ...(Array.isArray(q.s) ? q.s : [q.s])]
            : [q.kind, ...L(q.at), q.facing || 0, Math.round((q.h || 0) * 100), Math.round((q.w || 0) * 100), q.text || '', q.colour || 0]);
          n.add[k] = (n.add[k] || 0) + 1;
        }
        if (told) told.push(n);
      }
      return t;
    },
  };
}
