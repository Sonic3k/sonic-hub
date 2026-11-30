/* Turns one square of a Hanoi world (the data places/<id>/data/city.py writes: 160 m of streets, lanes, walks and
   houses) into the buffers its meshes are made of. NO IMPORTS AND NO OUTER NAMES: the page turns this function's
   source into a Worker, so that a square is built off the frame's own time; where a Worker cannot be had it is called
   directly.

   Metres; x east, z south, y up; everything local to the square's north-west corner. What lies on the ground takes its
   picture from where it is (u = x / 4, v = z / 4 and the like), not from along its own line: where two roads or two
   walks overlap they then show the same thing, and nothing flickers.

   The houses: a front is a wall that looks onto a street (its outward side within 4.5 m of a roadway's edge, worked out
   here from the square's own roads); it wears the façade sheet — a picture per storey, chosen by the house's seed —
   and its ground floor a shop front. The other walls are party walls, plain render streaked by the rain — except on blocks
   of flats, towers and schools, which have windows all round. */
export function makeCityBuilder() {
  const TILE = 160, MC = 0.5, MN = TILE / MC;   // MC: the cell of the walk mask (walkMask)
  const Y = { ground: -0.03, area: 0.004, lane: 0.008, road: 0.014, mark: 0.03, walk: 0.15, median: 0.2 };
  /* the façade sheet (engine/cells/city.js draws it): 8 columns of styles × 8 rows; rows 0–3 storeys of tube houses,
     4 shop fronts, 5 estate blocks, 6 schools and offices, 7 towers */
  const SH = { cols: 8, rows: 8 };
  /* Everything that is not a front or paint is one mesh a square, under one material: its picture is one of the 4 × 4
     repeating pictures of the ground sheet (city.js: GROUND_CELLS), chosen per vertex (the `cell` attribute), its
     colour a tint per kind times the shade the builder gave. So a square costs three draws, not eighteen. */
  const CELL = { road: 0, lane: 1, walk: 2, path: 3, kerb: 1, median: 8, grass: 8, yard: 9, water: 10, ground: 12, side: 4, temple: 4, roof: 5, tiles: 6, tilesG: 6, tilesB: 6, tin: 7, raw: 11, plain: 13, paint: 13, rail: 14, bars: 15, floor: 2 };
  const TINT = { road: [1, 1, 1], lane: [1, 1, 1], walk: [1, 1, 1], path: [1, 1, 1], kerb: [0.92, 0.92, 0.9], median: [0.9, 1, 0.9], grass: [1, 1, 1], yard: [1, 1, 1], water: [1, 1, 1], ground: [1, 1, 1],
    side: [1, 1, 1], temple: [1.0, 0.86, 0.52], roof: [1, 1, 1], tiles: [0.86, 0.42, 0.3], tilesG: [0.36, 0.56, 0.4], tilesB: [0.3, 0.46, 0.68], tin: [1, 1, 1], plain: [0.92, 0.9, 0.86],
    raw: [1, 1, 1], paint: [1, 1, 1], rail: [1, 1, 1], bars: [1, 1, 1], floor: [1, 1, 1] };   // tiles: terracotta, and the glazed green and blue of the pavilions
  /* the walls of the houses' sides take a colour of the street (paint fades to the same few) */
  const SIDE_TINTS = [[0.96, 0.92, 0.82], [0.93, 0.86, 0.66], [0.88, 0.88, 0.84], [0.95, 0.83, 0.74], [0.84, 0.88, 0.8], [0.8, 0.8, 0.78]];
  const cellUV = (col, row) => [col / SH.cols, 1 - (row + 1) / SH.rows, (col + 1) / SH.cols, 1 - row / SH.rows];

  function Acc() {
    const P = [], N = [], U = [], C = [], I = [];
    return {
      P, N, U, C, I,
      tint: null,
      vert(x, y, z, nx, ny, nz, u, v, c = 1) { P.push(x, y, z); N.push(nx, ny, nz); U.push(u, v); const t = this.tint; if (t) C.push(c * t[0], c * t[1], c * t[2]); else C.push(c, c, c); return P.length / 3 - 1; },
      quad(a, b, c, d) { I.push(a, b, c, a, c, d); },
      tri(a, b, c) { I.push(a, b, c); },
      out() { return { pos: new Float32Array(P), nor: new Float32Array(N), uv: new Float32Array(U), col: new Float32Array(C), idx: new Uint32Array(I) }; },
      get n() { return P.length / 3; },
    };
  }
  const pts = (a, from) => { const o = []; for (let i = from; i + 1 < a.length; i += 2) o.push([a[i] / 10, a[i + 1] / 10]); return o; };
  const hash = s => { let h = s * 374761393 | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };

  /** a ribbon along a line, flat at height y; u, v planar (metres / scale) */
  function ribbon(A, line, hw, y, scale = 4, shade = 1) {
    if (line.length < 2) return;
    const L = [], R = [];
    for (let i = 0; i < line.length; i++) {
      let dx, dz;
      if (i === 0) { dx = line[1][0] - line[0][0]; dz = line[1][1] - line[0][1]; }
      else if (i === line.length - 1) { dx = line[i][0] - line[i - 1][0]; dz = line[i][1] - line[i - 1][1]; }
      else { const ax = line[i][0] - line[i - 1][0], az = line[i][1] - line[i - 1][1], bx = line[i + 1][0] - line[i][0], bz = line[i + 1][1] - line[i][1], la = Math.hypot(ax, az) || 1, lb = Math.hypot(bx, bz) || 1; dx = ax / la + bx / lb; dz = az / la + bz / lb; }
      const l = Math.hypot(dx, dz) || 1; let nx = -dz / l, nz = dx / l, k = 1;
      if (i > 0 && i < line.length - 1) { const ax = line[i][0] - line[i - 1][0], az = line[i][1] - line[i - 1][1], la = Math.hypot(ax, az) || 1; k = 1 / Math.max(0.4, nx * -az / la + nz * ax / la); }
      L.push([line[i][0] - nx * hw * k, line[i][1] - nz * hw * k]); R.push([line[i][0] + nx * hw * k, line[i][1] + nz * hw * k]);
    }
    let prev = null;
    for (let i = 0; i < line.length; i++) {
      const a = A.vert(L[i][0], y, L[i][1], 0, 1, 0, L[i][0] / scale, L[i][1] / scale, shade), b = A.vert(R[i][0], y, R[i][1], 0, 1, 0, R[i][0] / scale, R[i][1] / scale, shade);
      if (prev) A.quad(prev[0], prev[1], b, a);
      prev = [a, b];
    }
    return [L, R];
  }
  /** a vertical strip along a polyline: a kerb's face or a wall */
  function curtain(A, line, y0, y1, out, scale = 1) {
    let s = 0;
    for (let i = 0; i + 1 < line.length; i++) {
      const [ax, az] = line[i], [bx, bz] = line[i + 1], l = Math.hypot(bx - ax, bz - az); if (l < 1e-4) continue;
      let nx = -(bz - az) / l, nz = (bx - ax) / l; if (out < 0) { nx = -nx; nz = -nz; }
      const a = A.vert(ax, y0, az, nx, 0, nz, s / scale, y0 / scale), b = A.vert(bx, y0, bz, nx, 0, nz, (s + l) / scale, y0 / scale), c = A.vert(bx, y1, bz, nx, 0, nz, (s + l) / scale, y1 / scale), d = A.vert(ax, y1, az, nx, 0, nz, s / scale, y1 / scale);
      if (out > 0) A.quad(a, b, c, d); else A.quad(a, d, c, b);
      s += l;
    }
  }
  /** ear clipping for a simple polygon (x, z), counter-clockwise seen from above (negative shoelace in x, z) */
  function earcut(poly) {
    const n = poly.length, idx = [...Array(n).keys()], out = [];
    const area2 = (a, b, c) => (poly[b][0] - poly[a][0]) * (poly[c][1] - poly[a][1]) - (poly[b][1] - poly[a][1]) * (poly[c][0] - poly[a][0]);
    let sign = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n; sign += poly[i][0] * poly[j][1] - poly[j][0] * poly[i][1]; }
    const s = sign < 0 ? -1 : 1;
    const inTri = (p, a, b, c) => { const d1 = area2(a, b, p), d2 = area2(b, c, p), d3 = area2(c, a, p); return s * d1 >= 0 && s * d2 >= 0 && s * d3 >= 0; };
    let guard = 0;
    while (idx.length > 3 && guard++ < 4 * n) {
      let cut = false;
      for (let k = 0; k < idx.length; k++) {
        const a = idx[(k + idx.length - 1) % idx.length], b = idx[k], c = idx[(k + 1) % idx.length];
        if (s * area2(a, b, c) <= 1e-9) continue;
        let ok = true; for (const q of idx) { if (q === a || q === b || q === c) continue; if (inTri(q, a, b, c)) { ok = false; break; } }
        if (!ok) continue;
        out.push(a, b, c); idx.splice(k, 1); cut = true; break;
      }
      if (!cut) break;
    }
    if (idx.length === 3) out.push(idx[0], idx[1], idx[2]);
    return { tris: out, flip: s > 0 };
  }
  function flat(A, poly, y, scale = 4, shade = 1, up = 1) {
    const { tris, flip } = earcut(poly); const base = A.n;
    for (const p of poly) A.vert(p[0], y, p[1], 0, up, 0, p[0] / scale, p[1] / scale, shade);
    for (let i = 0; i < tris.length; i += 3) { const a = base + tris[i], b = base + tris[i + 1], c = base + tris[i + 2]; if (flip !== (up > 0)) A.tri(a, b, c); else A.tri(a, c, b); }
  }
  const segDist = (p, a, b) => { const dx = b[0] - a[0], dz = b[1] - a[1], L = dx * dx + dz * dz; let t = L ? ((p[0] - a[0]) * dx + (p[1] - a[1]) * dz) / L : 0; t = Math.max(0, Math.min(1, t)); return Math.hypot(p[0] - a[0] - dx * t, p[1] - a[1] - dz * t); };

  /* ── a building ──
     The houses of a Hanoi quarter as they stand in his photographs and clips (Vạn Bảo 2010–2013, Kim Mã 2012, ngõ 294
     Đội Cấn 2014): tube houses three to seven storeys high, each painted its own colour, every storey above the shop
     with its balcony and balustrade of turned balusters, or its windows, or its cage of iron bars; air conditioners hung
     on the fronts and stood on the balconies; the side walls left as raw grey concrete where they stand over the next
     house; on the roof a terrace, the stair's hut under a little pyramid of tiles (red, or glazed green or blue), a
     pavilion on posts, the steel water tank, or the bars of the next storey left sticking up. The estate blocks of the
     1970s–80s: grey or blue-grey render, the cages and closed rooms the families built out over the street (cơi nới).
     A house the place knows (data/city.py, KNOWN: read off his photographs) comes with its spec — floors, paint, each
     storey, the roof; every other house draws the same choices from its seed, as often as the photographs show them. */
  const PAINTS = { cream: [0.95, 0.9, 0.77], yellow: [0.95, 0.8, 0.44], white: [0.96, 0.95, 0.92], blue: [0.76, 0.85, 0.9], pink: [0.94, 0.79, 0.74], ochre: [0.88, 0.67, 0.38], green: [0.82, 0.89, 0.77], grey: [0.8, 0.79, 0.76], salmon: [0.96, 0.75, 0.58], bluegrey: [0.7, 0.77, 0.82], concrete: [0.7, 0.69, 0.66], ktgrey: [0.72, 0.73, 0.72] };
  const PAINT_W = [['cream', 3], ['yellow', 3], ['white', 2.5], ['blue', 1.3], ['pink', 1], ['ochre', 1], ['green', 0.7], ['grey', 1], ['salmon', 0.5]];
  const BLOCK_W = [['grey', 3], ['bluegrey', 2], ['cream', 1.5], ['ochre', 1]];
  const AWNINGS = [[0.22, 0.42, 0.72], [0.72, 0.2, 0.17], [0.24, 0.52, 0.32], [0.9, 0.72, 0.2]];
  const WHITE = [0.96, 0.95, 0.92], STEEL = [0.86, 0.87, 0.86], IRON = [0.42, 0.42, 0.4], RUST = [0.62, 0.5, 0.42];
  const CAGES = [[0.95, 0.95, 0.92], [0.82, 0.83, 0.8], [0.72, 0.82, 0.9], [0.7, 0.84, 0.74], [0.5, 0.5, 0.48]];   // the paint of the cages on the estate blocks (MVI_3109 0:06)
  const pick = (w, r) => { let t = w.reduce((a, b) => a + b[1], 0) * r; for (const [k, v] of w) { if ((t -= v) <= 0) return k; } return w[0][0]; };
  const paintOf = (c, r, w = PAINT_W) => (Array.isArray(c) ? c : PAINTS[c] || PAINTS[pick(w, r)]);
  const lerp3 = (a, b, t) => a.map((v, i) => v + (b[i] - v) * t);

  /** a vertical quad on the line p→q from y0 to y1, facing the right of p→q (outward for an outline counter-clockwise
      seen from above); u along it in metres / su, v up in metres / sv (from v0 metres, or from y0's own height) */
  function wall(A, p, q, y0, y1, su = 4, sv = 3.3, c = 1, u0 = 0, v0 = null) {
    const l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 1e-4 || y1 <= y0) return;
    const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
    const ua = u0 / su, ub = (u0 + l) / su, va = (v0 ?? y0) / sv, vb = (v0 == null ? y1 : v0 + (y1 - y0)) / sv;
    const a = A.vert(p[0], y0, p[1], nx, 0, nz, ua, va, c), b = A.vert(q[0], y0, q[1], nx, 0, nz, ub, va, c), cc = A.vert(q[0], y1, q[1], nx, 0, nz, ub, vb, c), d = A.vert(p[0], y1, p[1], nx, 0, nz, ua, vb, c);
    A.quad(a, b, cc, d);
  }
  /** a flat quad or polygon (convex), facing up or down */
  function lid(A, poly, y, up = 1, s = 4, c = 1) {
    let ar = 0; for (let i = 0; i < poly.length; i++) { const p = poly[i], q = poly[(i + 1) % poly.length]; ar += p[0] * q[1] - q[0] * p[1]; }
    const P = (ar > 0) === (up > 0) ? poly.slice().reverse() : poly;
    const ids = P.map(p => A.vert(p[0], y, p[1], 0, up, 0, p[0] / s, p[1] / s, c));
    for (let i = 1; i + 1 < ids.length; i++) A.tri(ids[0], ids[i], ids[i + 1]);
  }
  /** a box against the line p→q (its back), d deep to the right of p→q, from y0 to y1. faces: f front, e ends, t top,
      b bottom, k back */
  function slab(A, p, q, d, y0, y1, faces = 'fetb', s = 2, c = 1) {
    const l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 1e-3) return;
    const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
    const P = [p[0] + nx * d, p[1] + nz * d], Q = [q[0] + nx * d, q[1] + nz * d];
    if (faces.includes('f')) wall(A, P, Q, y0, y1, s, s, c);
    if (faces.includes('e')) { wall(A, p, P, y0, y1, s, s, c * 0.88); wall(A, Q, q, y0, y1, s, s, c * 0.88); }
    if (faces.includes('t')) lid(A, [p, q, Q, P], y1, 1, s, c);
    if (faces.includes('b')) lid(A, [p, q, Q, P], y0, -1, s, c * 0.55);
    if (faces.includes('k')) wall(A, q, p, y0, y1, s, s, c);
  }
  /** a point along p→q (t in metres from p), moved out by o metres */
  const at = (p, q, t, o = 0) => { const l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, ux = (q[0] - p[0]) / l, uz = (q[1] - p[1]) / l; return [p[0] + ux * t - uz * o, p[1] + uz * t + ux * o]; };
  /** a hip roof over a quad (four corners), its eaves `e` out, rising `rh` from y; the ridge along the longer side */
  function hipRoof(A, quad4, y, rh, e, under) {
    const cx = quad4.reduce((a, p) => a + p[0], 0) / 4, cz = quad4.reduce((a, p) => a + p[1], 0) / 4;
    const out = quad4.map(p => { const dx = p[0] - cx, dz = p[1] - cz, l = Math.hypot(dx, dz) || 1; return [p[0] + dx / l * e, p[1] + dz / l * e]; });
    const l01 = Math.hypot(quad4[1][0] - quad4[0][0], quad4[1][1] - quad4[0][1]), l12 = Math.hypot(quad4[2][0] - quad4[1][0], quad4[2][1] - quad4[1][1]);
    const along = l01 > l12 ? [(quad4[1][0] - quad4[0][0]) / l01, (quad4[1][1] - quad4[0][1]) / l01] : [(quad4[2][0] - quad4[1][0]) / l12, (quad4[2][1] - quad4[1][1]) / l12];
    const half = Math.max(0, (Math.max(l01, l12) - Math.min(l01, l12)) / 2);
    const r0 = [cx - along[0] * half, y + rh, cz - along[1] * half], r1 = [cx + along[0] * half, y + rh, cz + along[1] * half];
    let ar = 0; for (let i = 0; i < 4; i++) { const p = out[i], q = out[(i + 1) % 4]; ar += p[0] * q[1] - q[0] * p[1]; }
    const O = ar > 0 ? out.slice().reverse() : out;          // counter-clockwise seen from above: the right of each eave is out
    for (let i = 0; i < 4; i++) {
      const a = O[i], b = O[(i + 1) % 4], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      const ra = Math.hypot(a[0] - r0[0], a[1] - r0[2]) < Math.hypot(a[0] - r1[0], a[1] - r1[2]) ? r0 : r1, rb = Math.hypot(b[0] - r0[0], b[1] - r0[2]) < Math.hypot(b[0] - r1[0], b[1] - r1[2]) ? r0 : r1;
      const ex = m[0] - cx, ez = m[1] - cz, el = Math.hypot(ex, ez) || 1;
      const va = A.vert(a[0], y, a[1], ex / el * 0.6, 0.8, ez / el * 0.6, a[0] / 2, a[1] / 2), vb = A.vert(b[0], y, b[1], ex / el * 0.6, 0.8, ez / el * 0.6, b[0] / 2, b[1] / 2);
      const vr1 = A.vert(rb[0], rb[1], rb[2], ex / el * 0.6, 0.8, ez / el * 0.6, rb[0] / 2, rb[2] / 2 + 0.4), vr0 = A.vert(ra[0], ra[1], ra[2], ex / el * 0.6, 0.8, ez / el * 0.6, ra[0] / 2, ra[2] / 2 + 0.4);
      if (ra === rb) A.tri(va, vb, vr0); else A.quad(va, vb, vr1, vr0);
      if (under) { const T = under, ua = T.vert(a[0], y, a[1], 0, -1, 0, 0, 0, 0.6), ub = T.vert(b[0], y, b[1], 0, -1, 0, 0, 0, 0.6), uc = T.vert(cx, y, cz, 0, -1, 0, 0, 0, 0.6); T.tri(ua, uc, ub); }
    }
  }
  const tileAcc = (G, col) => (col === 'green' ? G.tilesG : col === 'blue' ? G.tilesB : G.tiles);
  /** an air conditioner's outdoor box, against the line a→b at height y (its back to the wall) */
  function aircon(G, a, b, y) { G.paint.tint = [0.9, 0.9, 0.88]; slab(G.paint, a, b, 0.3, y, y + 0.55, 'fetb', 1, 1); }

  /** the storeys of a house the place does not know: one way of building for the whole front, as his photographs show
      them — balconies on every storey (the houses of the 1990s–2000s), louvred doors and cages (older), plain windows */
  function drawStoreys(n, R) {
    const r = R(23); let s = '';
    for (let f = 1; f < n; f++) {
      const q = R(60 + f);
      s += r < 0.5 ? (q < 0.75 ? 'B' : q < 0.88 ? 'W' : 'I') : r < 0.75 ? (q < 0.45 ? 'L' : q < 0.75 ? 'C' : 'W') : (q < 0.7 ? 'W' : 'I');
    }
    return s;
  }
  function drawRoof(R) { const r = R(24), c = R(25) < 0.72 ? 'red' : R(26) < 0.6 ? 'green' : 'blue'; return r < 0.36 ? 'Y' + c : r < 0.6 ? 'H' : r < 0.7 ? 'P' + c : r < 0.78 ? 'X' : 'T'; }

  function building(G, b, roads, spec) {
    const h = b[0] / 10, kind = b[1], seed = b[2], era = b[3], poly = pts(b, 4);
    if (poly.length < 3) return;
    spec = spec || {};
    const R = k => hash(seed * 7 + k);
    G.side.tint = SIDE_TINTS[Math.floor(hash(seed * 3 + 1) * SIDE_TINTS.length)];
    // which edges look onto a road (or the spec says)
    const front = spec.fd != null ? poly.map((p, i) => {
      const q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 2) return false;
      const b = (Math.atan2(-(q[1] - p[1]) / l, -(q[0] - p[0]) / l) * 180 / Math.PI + 360) % 360;   // the compass bearing its outside looks to
      return Math.abs(((b - spec.fd) % 360 + 540) % 360 - 180) < 45;
    }) : poly.map((p, i) => {
      const q = poly[(i + 1) % poly.length], m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], l = Math.hypot(q[0] - p[0], q[1] - p[1]);
      if (l < 2.2) return false;
      if ((kind === 1 || kind === 2 || kind === 5) && l >= 4) return true;   // a block of flats, a tower, a school: windows all round, not party walls
      const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
      const probe = [m[0] + nx * 2.5, m[1] + nz * 2.5];
      for (const r of roads) { const line = r.line; for (let k = 0; k + 1 < line.length; k++) if (segDist(probe, line[k], line[k + 1]) < r.hw + r.walk + 2.2) return true; }
      return false;
    });
    if (!front.some(Boolean) && (kind === 0 || kind === 4)) { let best = 0, bl = 0; poly.forEach((p, i) => { const q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l > bl && l < 9) { bl = l; best = i; } }); front[best] = true; }
    const xs = poly.map(p => p[0]), zs = poly.map(p => p[1]), cx = xs.reduce((a, b) => a + b) / xs.length, cz = zs.reduce((a, b) => a + b) / zs.length;
    if (kind === 0 || kind === 4) return house(G, poly, front, h, kind, seed, spec, R, cx, cz);
    if (kind === 1) return block(G, poly, front, h, seed, spec, R, cx, cz);
    // towers, offices, schools, temples, sheds, low buildings: as before
    const FL = kind === 2 ? 3.4 : kind === 3 ? 3.5 : 3.3;
    const floors = Math.max(1, Math.round((h - 0.6) / FL));
    const style = Math.floor(R(1) * 8), shopStyle = Math.floor(R(2) * 8);
    const row = kind === 5 || kind === 3 ? 6 : kind === 2 ? 7 : null;
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 0.05) continue;
      const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
      if (front[i] && kind !== 6 && kind !== 7 && kind !== 8) {
        const A = G.facade; A.tint = null;
        const bays = Math.max(1, Math.round(l / (kind === 2 ? 3.0 : 3.6)));
        for (let f = 0; f < floors; f++) {
          const y0 = f * FL + (f ? 0.6 : 0), y1 = (f + 1) * FL + 0.6, rr = f === 0 && kind === 3 ? 4 : row ?? 3;
          let col = f === 0 ? shopStyle : style % 8;
          if (kind === 5) col %= 4; else if (kind === 3 && rr === 6) col = 4 + (col % 4);
          for (let k = 0; k < bays; k++) {
            const t0 = k / bays, t1 = (k + 1) / bays;
            const ax = p[0] + (q[0] - p[0]) * t0, az = p[1] + (q[1] - p[1]) * t0, bx = p[0] + (q[0] - p[0]) * t1, bz = p[1] + (q[1] - p[1]) * t1;
            const [u0, v0, u1, v1] = cellUV(col, rr), sh = 0.92 + R(10 + f) * 0.16;
            const a = A.vert(ax, y0, az, nx, 0, nz, u0, v0, sh), bb = A.vert(bx, y0, bz, nx, 0, nz, u1, v0, sh), c = A.vert(bx, y1, bz, nx, 0, nz, u1, v1, sh), d = A.vert(ax, y1, az, nx, 0, nz, u0, v1, sh);
            A.quad(a, bb, c, d);
          }
        }
      } else {
        const A = kind === 6 ? G.temple : G.side, top = kind === 7 ? 0.3 : h;
        if (kind === 7) continue;
        wall(A, p, q, 0, top, 4, 3.3, 0.85 + R(40 + i) * 0.2);
      }
    }
    if (kind === 6 && poly.length === 4) { hipRoof(G.tiles, poly, h - 0.2, 2.6, 0.5, G.side); return; }
    if (kind === 7) {
      flat(G.tin, poly, 3.4, 3, 0.9); flat(G.tin, poly, 3.34, 3, 0.55, -1);
      for (const p of poly) { const A = G.plain, s = 0.07; curtain(A, [[p[0] - s, p[1] - s], [p[0] + s, p[1] - s], [p[0] + s, p[1] + s], [p[0] - s, p[1] + s], [p[0] - s, p[1] - s]], 0, 3.4, -1); }
      return;
    }
    flat(kind === 8 ? G.tin : G.roof, poly, h, 4, 0.9 + R(6) * 0.15);
    if (kind === 5 || kind === 3) { const ring = [...poly, poly[0]]; curtain(G.side, ring, h, h + 0.7, -1, 3.3); curtain(G.side, ring, h, h + 0.7, 1, 3.3); }
  }

  /** a tube house (kind 0), or a villa (kind 4: two or three storeys under a hip roof of tiles) */
  function house(G, poly, front, h, kind, seed, spec, R, cx, cz) {
    const FLH = 3.3, floors = spec.f || Math.max(1, Math.round((h - 0.6) / FLH)), top = floors * FLH + 0.6;
    const yOf = f => (f ? f * FLH + 0.6 : 0);
    const paint = paintOf(spec.c, R(20)), rail = spec.rc ? paintOf(spec.rc, 0) : R(27) < 0.8 ? WHITE : lerp3(paint, WHITE, 0.5);
    const raw = kind === 0 && (spec.s ? spec.s === 'raw' : R(21) < 0.62);
    const storeys = spec.st || drawStoreys(floors, R);
    const roof = kind === 4 ? 'V' : spec.r || drawRoof(R);
    const shopStyle = spec.g != null ? spec.g : Math.floor(R(2) * 8);
    const terrace = roof !== 'V' && (spec.t != null ? spec.t : R(28) < 0.6);
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 0.05) continue;
      const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
      if (!front[i]) {
        // a side or the back: raw concrete where a tube house stands over its neighbours, else its paint
        if (raw) { G.raw.tint = null; wall(G.raw, p, q, 0, top, 4, 3.3, 0.85 + R(40 + i) * 0.2); }
        else { G.side.tint = lerp3(paint, [0.86, 0.84, 0.8], 0.25); wall(G.side, p, q, 0, top, 4, 3.3, 0.85 + R(40 + i) * 0.2); }
        continue;
      }
      // the front, storey by storey
      const A = G.facade;
      for (let f = 0; f < floors; f++) {
        const y0 = yOf(f), y1 = yOf(f + 1), letter = f ? storeys[f - 1] || 'W' : 'S';
        let rr, col;
        if (f === 0 && kind === 0) { rr = 4; col = shopStyle % 8; A.tint = null; }
        else { const type = { B: 0, I: 0, L: 2, W: 1, C: 3, S: 1 }[letter] ?? 1; rr = (f + 3) % 4; col = (((type - rr) % 4) + 4) % 4 + (R(30 + f) < 0.5 ? 0 : 4); A.tint = paint; }
        const sh = 0.93 + R(10 + f) * 0.12;
        const [u0, v0, u1, v1] = cellUV(col, rr);
        const a = A.vert(p[0], y0, p[1], nx, 0, nz, u0, v0, sh), bb = A.vert(q[0], y0, q[1], nx, 0, nz, u1, v0, sh), c = A.vert(q[0], y1, q[1], nx, 0, nz, u1, v1, sh), d = A.vert(p[0], y1, p[1], nx, 0, nz, u0, v1, sh);
        A.quad(a, bb, c, d);
        if (f === 0) {
          // the shop's awning, rolled out on some
          if (kind === 0 && l > 2.5 && (spec.aw != null ? spec.aw : R(29) < 0.35)) {
            const ac = spec.awc ? paintOf(spec.awc, 0) : AWNINGS[Math.floor(R(31) * AWNINGS.length)], P0 = at(p, q, 0.2), Q0 = at(p, q, l - 0.2), P1 = at(p, q, 0.2, 1.3), Q1 = at(p, q, l - 0.2, 1.3);
            G.paint.tint = ac;
            const V = (pt, y, ny, c) => G.paint.vert(pt[0], y, pt[1], 0, ny, 0, 0, 0, c);   // its top lit, its underside in its own shade
            G.paint.quad(V(P0, 3.25, 1, 1), V(P1, 2.75, 1, 1), V(Q1, 2.75, 1, 1), V(Q0, 3.25, 1, 1));
            G.paint.quad(V(P0, 3.25, -1, 0.7), V(Q0, 3.25, -1, 0.7), V(Q1, 2.75, -1, 0.7), V(P1, 2.75, -1, 0.7));
          }
          continue;
        }
        if (l < 2.0) continue;
        if (letter === 'B' || letter === 'I' || letter === 'L') {
          // the balcony: its slab out over the street, the balustrade along its edge and down its ends
          const pr = spec.pr || 0.7 + R(40 + f) * 0.45, a0 = at(p, q, 0.05), b0 = at(p, q, l - 0.05), A1 = at(p, q, 0.05, pr), B1 = at(p, q, l - 0.05, pr);
          G.paint.tint = lerp3(paint, WHITE, 0.3); slab(G.paint, a0, b0, pr, y0 - 0.16, y0, 'fetb', 1, 0.95);
          if (letter === 'I') { G.bars.tint = IRON; wall(G.bars, A1, B1, y0, y0 + 1.05, 1.2, 1.05, 1, 0, 0); wall(G.bars, a0, A1, y0, y0 + 1.05, 1.2, 1.05, 0.9, 0, 0); wall(G.bars, B1, b0, y0, y0 + 1.05, 1.2, 1.05, 0.9, 0, 0); }
          else { G.rail.tint = rail; wall(G.rail, A1, B1, y0, y0 + 1.05, 1, 1.05, 1, 0, 0); wall(G.rail, a0, A1, y0, y0 + 1.05, 1, 1.05, 0.9, 0, 0); wall(G.rail, B1, b0, y0, y0 + 1.05, 1, 1.05, 0.9, 0, 0);
            G.paint.tint = rail; lid(G.paint, [A1, B1, at(p, q, l - 0.05, pr - 0.12), at(p, q, 0.05, pr - 0.12)], y0 + 1.07, 1, 1, 1); }
          if (spec.ac != null ? f <= spec.ac : R(50 + f) < 0.4) aircon(G, at(p, q, l - 1.0), at(p, q, l - 0.15), y0 + 0.02);
        } else if (letter === 'C') {
          // the cage over the window, its top of tin
          const a0 = at(p, q, l * 0.18), b0 = at(p, q, l * 0.82); G.bars.tint = R(33) < 0.5 ? IRON : CAGES[Math.floor(R(34) * CAGES.length)];
          slab(G.bars, a0, b0, 0.45, y0 + 0.4, y0 + 2.6, 'fe', 1.2, 1);
          lid(G.tin, [a0, b0, at(p, q, l * 0.82, 0.5), at(p, q, l * 0.18, 0.5)], y0 + 2.62, 1, 3, 0.8);
        } else {
          // a plain storey: a ledge under the window, an air conditioner hung on some
          G.paint.tint = lerp3(paint, WHITE, 0.3); slab(G.paint, at(p, q, 0.05), at(p, q, l - 0.05), 0.22, y0 - 0.12, y0, 'fetb', 1, 0.9);
          if (spec.ac != null ? f <= spec.ac : R(50 + f) < 0.35) aircon(G, at(p, q, l - 1.15), at(p, q, l - 0.35), y0 + 1.3);
        }
      }
    }
    if (roof === 'V') {
      if (poly.length === 4) { G.tiles.tint = null; hipRoof(G.tiles, poly, top, 1.6 + R(5) * 0.8, 0.5, G.side); } else flat(G.roof, poly, top, 4, 0.95);
      return;
    }
    // the roof: its terrace, the parapet (a balustrade along the fronts), then what stands on it
    if (terrace && spec.t) { G.floor.tint = [0.86, 0.8, 0.72]; flat(G.floor, poly, top, 1.2, 1); } else flat(G.roof, poly, top, 4, 0.9 + R(6) * 0.15);
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length];
      if (front[i] && terrace) { G.rail.tint = rail; wall(G.rail, p, q, top, top + 1.0, 1, 1.0, 1, 0, 0); wall(G.rail, q, p, top, top + 1.0, 1, 1.0, 0.8, 0, 0); }
      else { const A = raw ? G.raw : G.side; A.tint = raw ? null : paint; wall(A, p, q, top, top + 0.9, 4, 3.3, 0.9); wall(A, q, p, top, top + 0.9, 4, 3.3, 0.75); }
    }
    if (poly.length !== 4) return;
    const fi = Math.max(0, front.findIndex(Boolean)), fp = poly[fi], fq = poly[(fi + 1) % 4];
    const fl = Math.hypot(fq[0] - fp[0], fq[1] - fp[1]) || 1, inw = [(fq[1] - fp[1]) / fl, -(fq[0] - fp[0]) / fl];   // into the house from its front
    const depth = (() => { let d = 0; for (const p of poly) d = Math.max(d, (p[0] - fp[0]) * inw[0] + (p[1] - fp[1]) * inw[1]); return d; })();
    const along = [(fq[0] - fp[0]) / fl, (fq[1] - fp[1]) / fl];
    // a point on the roof: t across the front from its left end (seen from the street), s in from the front, both 0…1
    const P = (t, s) => [fp[0] + along[0] * t * fl + inw[0] * s * depth, fp[1] + along[1] * t * fl + inw[1] * s * depth];
    const box = (t0, t1, s0, s1) => [P(t0, s0), P(t1, s0), P(t1, s1), P(t0, s1)];   // front-left, front-right, back-right, back-left
    const items = spec.ri || defaultRoof(roof, depth, R);
    for (const it of items) {
      const [what, t0, t1, s0, s1, shape, col, post, ph, rise] = it;
      if (what === 'hut') {
        // the stair's hut: walls 2.7 m, under a pyramid of tiles or a flat lid (a tank on it)
        const q = box(t0, t1, s0, s1), A = raw ? G.raw : G.side; A.tint = raw ? null : paint;
        for (let k = 0; k < 4; k++) wall(A, q[k], q[(k + 1) % 4], top, top + 2.7, 4, 3.3, 0.92);
        if (shape === 'pyr') { const T = tileAcc(G, col); T.tint = null; hipRoof(T, q, top + 2.7, rise || 1.3, 0.45, G.side); }
        else { lid(G.roof, q, top + 2.7, 1, 4, 0.85); if (post !== 'none') G.tanks.push([(q[0][0] + q[2][0]) / 2, top + 2.7, (q[0][1] + q[2][1]) / 2, Math.atan2(along[1], along[0]), 0.85 + R(9) * 0.3]); }
      } else if (what === 'pav' || what === 'canopy') {
        // a pavilion on posts: white columns, square white posts or thin steel ones; its roof hipped, a pyramid, a gable
        // with its pediment to the street, or (a canopy) a flat sheet
        const q = box(t0, t1, s0, s1), h1 = top + (ph || 2.7), r = post === 'col' ? 0.17 : post === 'steel' ? 0.05 : 0.12;
        const PA = post === 'steel' ? G.bars : G.paint; PA.tint = post === 'steel' ? IRON : WHITE;
        for (const c of q) { const a0 = [c[0] - along[0] * r, c[1] - along[1] * r], b0 = [c[0] + along[0] * r, c[1] + along[1] * r]; slab(G.paint === PA ? G.paint : PA, a0, b0, 2 * r, top, h1, 'fek', 1, 1); }
        if (what === 'canopy') { G.tin.tint = paintOf(col, 0); lid(G.tin, q, h1, 1, 3, 0.9); lid(G.tin, q, h1 - 0.05, -1, 3, 0.6); G.tin.tint = null; continue; }
        const T = tileAcc(G, col); T.tint = Array.isArray(col) ? col : null;
        if (shape === 'gable') { G.side.tint = paintOf(it[10] || 'cream', 0); gableRoof(T, q, h1, rise || 1.3, 0.35, G.side); }
        else hipRoof(T, q, h1, rise || (shape === 'pyr' ? 1.6 : 1.1), 0.4, G.side);
        T.tint = null;
      } else if (what === 'rebar') {
        // the next storey begun and left: the bars of its pillars sticking up at the corners and between
        G.bars.tint = RUST;
        for (const [t, s] of (Array.isArray(t0) ? t0 : [[0.03, 0.03], [0.97, 0.03], [0.03, 0.97], [0.97, 0.97], [0.5, 0.03], [0.5, 0.97]])) {
          const c = P(t, s), hgt = 1.2 + R(Math.round(t * 50 + s * 70)) * 1.4;
          for (const [dx, dz] of [[0.06, 0], [-0.06, 0], [0, 0.06], [0, -0.06]]) { const a0 = [c[0] + dx - dz * 0.02, c[1] + dz + dx * 0.02], b0 = [c[0] + dx + dz * 0.02, c[1] + dz - dx * 0.02]; wall(G.bars, a0, b0, top + 0.9, top + 0.9 + hgt, 0.3, 1, 0.7); wall(G.bars, b0, a0, top + 0.9, top + 0.9 + hgt, 0.3, 1, 0.7); }
        }
      } else if (what === 'tank') { const c = P(t0, t1); G.tanks.push([c[0], top, c[1], Math.atan2(along[1], along[0]), 0.85 + R(9) * 0.3]); }
    }
  }
  /** what stands on a roof the place does not know, by its letter (drawRoof) */
  function defaultRoof(roof, depth, R) {
    const s0 = Math.max(0.55, 1 - 4.5 / Math.max(depth, 1)), col = roof.slice(1) || 'red', out = [];
    if (roof[0] === 'Y') out.push(['hut', 0.06, 0.94, s0, 0.97, 'pyr', col]);
    if (roof[0] === 'H' || roof[0] === 'P') out.push(['hut', 0.06, 0.94, s0, 0.97, 'flat']);
    if (roof[0] === 'P') out.push(['pav', 0.05, 0.95, 0.06, Math.min(s0 - 0.06, 0.55), 'hip', col]);
    if (roof[0] === 'X') out.push(['rebar']);
    if ('TXY'.includes(roof[0]) && R(32) < 0.75) out.push(['tank', 0.5, 0.3]);
    return out;
  }
  /** a gable roof over q (front-left, front-right, back-right, back-left): its ridge from front to back, the eaves `e`
      out all round, the pediments (W: their wall) under the ends */
  function gableRoof(T, q, y, rise, e, W) {
    const sub = (a, b) => [a[0] - b[0], a[1] - b[1]], add = (a, b, k) => [a[0] + b[0] * k, a[1] + b[1] * k], nrm = v => { const l = Math.hypot(v[0], v[1]) || 1; return [v[0] / l, v[1] / l]; };
    const side = nrm(sub(q[1], q[0])), dir = nrm(sub(q[3], q[0]));
    const fm = [(q[0][0] + q[1][0]) / 2, (q[0][1] + q[1][1]) / 2], bm = [(q[3][0] + q[2][0]) / 2, (q[3][1] + q[2][1]) / 2];
    const FL = add(add(q[0], side, -e), dir, -e), FR = add(add(q[1], side, e), dir, -e), BR = add(add(q[2], side, e), dir, e), BL = add(add(q[3], side, -e), dir, e);
    const half = Math.hypot(q[1][0] - q[0][0], q[1][1] - q[0][1]) / 2 + e, drop = rise * e / Math.max(half - e, 0.5);
    const RF = add(fm, dir, -e), RB = add(bm, dir, e), ye = y - drop;
    const V = (p, yy, n) => T.vert(p[0], yy, p[1], n[0], n[1], n[2], p[0] / 2 + yy / 3, p[1] / 2, 1);
    const nl = [-side[0] * 0.6, 0.8, -side[1] * 0.6], nr = [side[0] * 0.6, 0.8, side[1] * 0.6];
    T.quad(V(BL, ye, nl), V(FL, ye, nl), V(RF, y + rise, nl), V(RB, y + rise, nl));
    T.quad(V(FR, ye, nr), V(BR, ye, nr), V(RB, y + rise, nr), V(RF, y + rise, nr));
    // under the eaves
    const nd = [0, -1, 0]; T.quad(V(FL, ye, nd), V(BL, ye, nd), V(RB, y + rise - 0.06, nd), V(RF, y + rise - 0.06, nd)); T.quad(V(BR, ye, nd), V(FR, ye, nd), V(RF, y + rise - 0.06, nd), V(RB, y + rise - 0.06, nd));
    // the pediments: the front one faces out of the front, the back one out of the back
    const nf = [-dir[0], 0, -dir[1]], nb = [dir[0], 0, dir[1]];
    const W3 = (p, yy, n, u) => W.vert(p[0], yy, p[1], n[0], n[1], n[2], u, yy / 3.3, 0.95);
    W.tri(W3(q[0], y, nf, 0), W3(q[1], y, nf, 1), W3(fm, y + rise * (half - e) / half, nf, 0.5));
    W.tri(W3(q[2], y, nb, 0), W3(q[3], y, nb, 1), W3(bm, y + rise * (half - e) / half, nb, 0.5));
  }

  /** an estate block of the 1970s–80s (kind 1): its bays all round, the cages and rooms built out from the flats */
  function block(G, poly, front, h, seed, spec, R, cx, cz) {
    const FL = spec.fh || 3.2, floors = spec.f || Math.max(1, Math.round((h - 0.6) / FL)), top = floors * FL + 0.6;
    const paint = paintOf(spec.c, R(20), BLOCK_W), cage = spec.cg != null ? spec.cg : 0.32, room = spec.ex != null ? spec.ex : 0.08;
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 0.05) continue;
      const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
      if (!front[i]) { G.side.tint = paint; wall(G.side, p, q, 0, top, 4, 3.3, 0.85); continue; }
      const bays = Math.max(1, Math.round(l / 3.6)), A = G.facade; A.tint = paint;
      for (let f = 0; f < floors; f++) {
        const y0 = f * FL + (f ? 0.6 : 0), y1 = (f + 1) * FL + 0.6;
        for (let k = 0; k < bays; k++) {
          const t0 = k / bays * l, t1 = (k + 1) / bays * l, a0 = at(p, q, t0), b0 = at(p, q, t1);
          const [u0, v0, u1, v1] = cellUV(Math.floor(R(70 + k * 7 + f) * 8), 5), sh = 0.88 + R(90 + f + k) * 0.18;
          const a = A.vert(a0[0], y0, a0[1], nx, 0, nz, u0, v0, sh), bb = A.vert(b0[0], y0, b0[1], nx, 0, nz, u1, v0, sh), c = A.vert(b0[0], y1, b0[1], nx, 0, nz, u1, v1, sh), d = A.vert(a0[0], y1, a0[1], nx, 0, nz, u0, v1, sh);
          A.quad(a, bb, c, d);
          if (f === 0) continue;
          const r = hash(seed * 31 + k * 13 + f * 7);
          if (r < cage) {
            // a cage of iron bars out over the street, its roof of tin rusting
            const c0 = at(p, q, t0 + 0.35), c1 = at(p, q, t1 - 0.35); G.bars.tint = CAGES[Math.floor(hash(seed * 37 + k * 11 + f) * CAGES.length)];
            slab(G.bars, c0, c1, 0.85, y0 + 0.05, y0 + 2.7, 'fe', 1.2, 1);
            lid(G.tin, [c0, c1, at(p, q, t1 - 0.35, 0.92), at(p, q, t0 + 0.35, 0.92)], y0 + 2.72, 1, 3, 0.75);
            G.paint.tint = lerp3(paint, WHITE, 0.2); slab(G.paint, c0, c1, 0.85, y0 - 0.1, y0 + 0.05, 'fetb', 1, 0.85);
          } else if (r < cage + room) {
            // a room built out: walls of its own colour, a window
            const c0 = at(p, q, t0 + 0.2), c1 = at(p, q, t1 - 0.2); G.side.tint = paintOf(null, R(85 + k + f), PAINT_W);
            slab(G.side, c0, c1, 1.15, y0 - 0.1, y0 + 2.9, 'fetb', 3.3, 0.95);
            G.paint.tint = [0.2, 0.24, 0.27]; const w0 = at(p, q, t0 + 1.0, 1.17), w1 = at(p, q, t1 - 1.0, 1.17); wall(G.paint, w0, w1, y0 + 1.0, y0 + 2.2, 1, 1, 1);
          }
        }
      }
    }
    flat(G.roof, poly, top, 4, 0.85 + R(6) * 0.15);
    G.side.tint = paint; const ring = [...poly, poly[0]]; curtain(G.side, ring, top, top + 0.8, -1, 3.3); curtain(G.side, ring, top, top + 0.8, 1, 3.3);
    const n = Math.min(14, Math.round(Math.abs(poly.reduce((a, p, i) => { const q = poly[(i + 1) % poly.length]; return a + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2 / 25));
    for (let k = 0; k < n; k++) { const t = hash(seed * 13 + k), u = hash(seed * 17 + k); const p = poly[Math.floor(t * poly.length)], q = poly[(Math.floor(t * poly.length) + 1) % poly.length]; G.tanks.push([cx + ((p[0] + q[0]) / 2 - cx) * (0.3 + u * 0.5), top, cz + ((p[1] + q[1]) / 2 - cz) * (0.3 + u * 0.5), t * 6.28, 0.9 + u * 0.3]); }
  }

  /** builds one square. d: its data; k: [i, j]. Returns the buffers and the things to stand. */
  return function build(d, k) {
    const t0 = Date.now();
    const G = {}; for (const m of ['ground', 'road', 'lane', 'path', 'walk', 'kerb', 'median', 'grass', 'yard', 'water', 'facade', 'side', 'roof', 'tiles', 'tilesG', 'tilesB', 'tin', 'temple', 'plain', 'mark', 'raw', 'paint', 'rail', 'bars', 'floor']) G[m] = Acc();
    G.tanks = [];
    // the ground under everything
    G.ground.vert(0, Y.ground, 0, 0, 1, 0, 0, 0); G.ground.vert(TILE, Y.ground, 0, 0, 1, 0, TILE / 4, 0); G.ground.vert(TILE, Y.ground, TILE, 0, 1, 0, TILE / 4, TILE / 4); G.ground.vert(0, Y.ground, TILE, 0, 1, 0, 0, TILE / 4); G.ground.quad(0, 3, 2, 1);
    for (const a of d.a || []) { const kind = a[0], poly = pts(a, 1); if (poly.length < 3) continue; flat(kind === 0 ? G.grass : kind === 3 ? G.water : G.yard, poly, Y.area + (kind === 3 ? -0.2 : 0), kind === 0 ? 3 : 4, kind === 2 ? 1.05 : 1); }
    const roads = [];
    for (const r of d.r || []) {
      const hw = r[0] / 10, kind = r[1], line = pts(r, 2);
      roads.push({ hw, walk: 0, line });
      if (kind === 0) ribbon(G.road, line, hw, Y.road, 6);
      else if (kind === 1) ribbon(G.lane, line, hw, Y.lane, 3);
      else ribbon(G.path, line, hw, Y.lane + 0.004, 2);
    }
    for (const w of d.w || []) {
      const hw = w[0] / 10, line = pts(w, 1); const LR = ribbon(G.walk, line, hw, Y.walk, 1.2);
      if (LR) { curtain(G.kerb, LR[0], Y.road - 0.02, Y.walk, -1, 0.5); curtain(G.kerb, LR[1], Y.road - 0.02, Y.walk, 1, 0.5); }
      roads.push({ hw: 0, walk: hw * 2, line });
    }
    for (const m of d.d || []) {
      const hw = m[0] / 10, line = pts(m, 1); const LR = ribbon(G.median, line, hw, Y.median, 3);
      if (LR) { curtain(G.kerb, LR[0], Y.road - 0.02, Y.median, -1, 0.5); curtain(G.kerb, LR[1], Y.road - 0.02, Y.median, 1, 0.5); }
    }
    // painted lines: broken white (3 m in 6), solid, and the bars of a zebra
    for (const m of d.m || []) {
      const type = m[0], line = pts(m, 1), A = G.mark;
      if (type === 2) {
        const [a, b] = line, dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz) || 1, ux = dx / l, uz = dz / l, along = [uz, -ux];
        for (let s = 0.3; s < l - 0.3; s += 1.0) {
          const cx = a[0] + ux * s, cz = a[1] + uz * s;
          const c = [[cx - ux * 0.25 - along[0] * 1.5, cz - uz * 0.25 - along[1] * 1.5], [cx + ux * 0.25 - along[0] * 1.5, cz + uz * 0.25 - along[1] * 1.5], [cx + ux * 0.25 + along[0] * 1.5, cz + uz * 0.25 + along[1] * 1.5], [cx - ux * 0.25 + along[0] * 1.5, cz - uz * 0.25 + along[1] * 1.5]];
          const v = c.map(p => A.vert(p[0], Y.mark, p[1], 0, 1, 0, 0, 0)); A.quad(v[0], v[3], v[2], v[1]);
        }
        continue;
      }
      let s = 0;
      for (let i = 0; i + 1 < line.length; i++) {
        const a = line[i], b = line[i + 1], dx = b[0] - a[0], dz = b[1] - a[1], l = Math.hypot(dx, dz); if (l < 0.01) continue;
        const ux = dx / l, uz = dz / l, nx = -uz * 0.075, nz = ux * 0.075;
        for (let t = 0; t < l;) {
          const ph = (s + t) % 9, on = type === 1 || ph < 3, step = type === 1 ? l - t : on ? Math.min(3 - ph, l - t) : Math.min(9 - ph, l - t);
          if (on && step > 0.05) {
            const x0 = a[0] + ux * t, z0 = a[1] + uz * t, x1 = a[0] + ux * (t + step), z1 = a[1] + uz * (t + step);
            const v = [A.vert(x0 - nx, Y.mark, z0 - nz, 0, 1, 0, 0, 0), A.vert(x1 - nx, Y.mark, z1 - nz, 0, 1, 0, 0, 0), A.vert(x1 + nx, Y.mark, z1 + nz, 0, 1, 0, 0, 0), A.vert(x0 + nx, Y.mark, z0 + nz, 0, 1, 0, 0, 0)];
            A.quad(v[0], v[3], v[2], v[1]);
          }
          t += Math.max(0.05, step);
        }
        s += l;
      }
    }
    (d.b || []).forEach((b, i) => { if (b[3] !== 2) building(G, b, roads, d.bs && d.bs[i]); });
    for (const m of Object.keys(G)) if (G[m] && 'tint' in G[m]) G[m].tint = null;
    // one mesh for all the ground and walls that repeat a picture; the fronts and the paint keep their own
    const atlas = merge(Object.keys(CELL).filter(m => G[m].P.length).map(m => [G[m], CELL[m], TINT[m]]));
    const out = { k, ms: 0, atlas, facade: G.facade.P.length ? G.facade.out() : null, mark: G.mark.P.length ? G.mark.out() : null,
      tanks: new Float32Array(G.tanks.flat()), trees: new Float32Array((d.t || []).flatMap(t => [t[0] / 10, t[1] / 10, t[2] / 10, t[3]])),
      poles: (d.p || []).map(p => new Float32Array(pts(p, 0).flat())), walk: walkMask(d) };
    out.ms = Date.now() - t0;
    return out;
  };

  /** the accumulators' buffers as one, each vertex told which picture of the ground sheet it wears */
  function merge(list) {
    let n = 0, ni = 0; for (const [A] of list) { n += A.P.length / 3; ni += A.I.length; }
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), uv = new Float32Array(n * 2), col = new Float32Array(n * 3), cell = new Float32Array(n * 2), idx = new Uint32Array(ni);
    let v = 0, i = 0;
    for (const [A, c, t] of list) {
      const m = A.P.length / 3;
      pos.set(A.P, v * 3); nor.set(A.N, v * 3); uv.set(A.U, v * 2);
      for (let k = 0; k < m; k++) { col[(v + k) * 3] = A.C[k * 3] * t[0]; col[(v + k) * 3 + 1] = A.C[k * 3 + 1] * t[1]; col[(v + k) * 3 + 2] = A.C[k * 3 + 2] * t[2]; cell[(v + k) * 2] = c % 4; cell[(v + k) * 2 + 1] = Math.floor(c / 4); }
      for (let k = 0; k < A.I.length; k++) idx[i + k] = A.I[k] + v;
      v += m; i += A.I.length;
    }
    return { pos, nor, uv, col, cell, idx };
  }

  /* Where a walker can be: the square in cells of half a metre — 0 the ground, 1 a house or water (and a fifth of a metre
     round a house, so that the eye never stands in a wall), 2 a raised walk. city.js reads it for the walker's floor. */
  function walkMask(d) {
    const m = new Uint8Array(MN * MN);
    const fillPoly = (poly, val, grow) => {
      let x0 = Infinity, x1 = -Infinity, z0 = Infinity, z1 = -Infinity;
      for (const p of poly) { x0 = Math.min(x0, p[0]); x1 = Math.max(x1, p[0]); z0 = Math.min(z0, p[1]); z1 = Math.max(z1, p[1]); }
      const i0 = Math.max(0, Math.floor((x0 - grow) / MC)), i1 = Math.min(MN - 1, Math.floor((x1 + grow) / MC)), j0 = Math.max(0, Math.floor((z0 - grow) / MC)), j1 = Math.min(MN - 1, Math.floor((z1 + grow) / MC));
      for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
        const x = (i + 0.5) * MC, z = (j + 0.5) * MC;
        let inside = false;
        for (let a = 0, b = poly.length - 1; a < poly.length; b = a++) { const pa = poly[a], pb = poly[b]; if ((pa[1] > z) !== (pb[1] > z) && x < (pb[0] - pa[0]) * (z - pa[1]) / (pb[1] - pa[1]) + pa[0]) inside = !inside; }
        if (!inside && grow > 0) for (let a = 0, b = poly.length - 1; a < poly.length; b = a++) if (segDist([x, z], poly[b], poly[a]) < grow) { inside = true; break; }
        if (inside) m[j * MN + i] = val;
      }
    };
    const fillLine = (line, hw, val) => {
      for (let k = 0; k + 1 < line.length; k++) {
        const a = line[k], b = line[k + 1];
        const i0 = Math.max(0, Math.floor((Math.min(a[0], b[0]) - hw) / MC)), i1 = Math.min(MN - 1, Math.floor((Math.max(a[0], b[0]) + hw) / MC)), j0 = Math.max(0, Math.floor((Math.min(a[1], b[1]) - hw) / MC)), j1 = Math.min(MN - 1, Math.floor((Math.max(a[1], b[1]) + hw) / MC));
        for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) if (m[j * MN + i] === 0 && segDist([(i + 0.5) * MC, (j + 0.5) * MC], a, b) <= hw) m[j * MN + i] = val;
      }
    };
    for (const a of d.a || []) if (a[0] === 3) fillPoly(pts(a, 1), 1, 0);
    for (const b of d.b || []) fillPoly(pts(b, 4), 1, b[1] === 7 ? 0 : 0.2);
    for (const w of d.w || []) fillLine(pts(w, 1), w[0] / 10, 2);
    for (const md of d.d || []) fillLine(pts(md, 1), md[0] / 10, 3);           // a median: kerbed and 20 cm up, as drawn
    return m;
  }
}
