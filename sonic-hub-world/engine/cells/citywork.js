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
  const CELL = { road: 0, lane: 1, walk: 2, path: 3, kerb: 1, median: 8, grass: 8, yard: 9, water: 10, ground: 12, side: 4, temple: 4, roof: 5, tiles: 6, tin: 7, plain: 13 };
  const TINT = { road: [1, 1, 1], lane: [1, 1, 1], walk: [1, 1, 1], path: [1, 1, 1], kerb: [0.92, 0.92, 0.9], median: [0.9, 1, 0.9], grass: [1, 1, 1], yard: [1, 1, 1], water: [1, 1, 1], ground: [1, 1, 1],
    side: [1, 1, 1], temple: [1.0, 0.86, 0.52], roof: [1, 1, 1], tiles: [1, 1, 1], tin: [1, 1, 1], plain: [0.92, 0.9, 0.86] };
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

  /* ── a building ── */
  function building(G, b, roads) {
    const h = b[0] / 10, kind = b[1], seed = b[2], era = b[3], poly = pts(b, 4);
    if (poly.length < 3) return;
    const R = k => hash(seed * 7 + k);
    G.side.tint = SIDE_TINTS[Math.floor(hash(seed * 3 + 1) * SIDE_TINTS.length)];
    // which edges look onto a road
    const front = poly.map((p, i) => {
      const q = poly[(i + 1) % poly.length], m = [(p[0] + q[0]) / 2, (p[1] + q[1]) / 2], l = Math.hypot(q[0] - p[0], q[1] - p[1]);
      if (l < 2.2) return false;
      if ((kind === 1 || kind === 2 || kind === 5) && l >= 4) return true;   // a block of flats, a tower, a school: windows all round, not party walls
      const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;            // outward: the right of p→q, for an outline counter-clockwise seen from above
      const probe = [m[0] + nx * 2.5, m[1] + nz * 2.5];
      for (const r of roads) { const line = r.line; for (let k = 0; k + 1 < line.length; k++) if (segDist(probe, line[k], line[k + 1]) < r.hw + r.walk + 2.2) return true; }
      return false;
    });
    if (!front.some(Boolean) && kind === 0) { let best = 0, bl = 0; poly.forEach((p, i) => { const q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l > bl && l < 9) { bl = l; best = i; } }); front[best] = true; }
    const FL = kind === 2 ? 3.4 : kind === 3 ? 3.5 : 3.3;
    const floors = Math.max(1, Math.round((h - 0.6) / FL));
    const style = Math.floor(R(1) * 8), shopStyle = Math.floor(R(2) * 8);
    const row = kind === 1 ? 5 : kind === 5 || kind === 3 ? 6 : kind === 2 ? 7 : null;
    for (let i = 0; i < poly.length; i++) {
      const p = poly[i], q = poly[(i + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]); if (l < 0.05) continue;
      const nx = -(q[1] - p[1]) / l, nz = (q[0] - p[0]) / l;
      if (front[i] && kind !== 6 && kind !== 7 && kind !== 8) {
        const A = G.facade;
        // storeys: tube houses one bay across the whole front (a narrow front is one window wide); blocks: bays of 3.6 m
        const bays = kind === 0 || kind === 4 ? 1 : Math.max(1, Math.round(l / (kind === 2 ? 3.0 : 3.6)));
        for (let f = 0; f < floors; f++) {
          const y0 = f * FL + (f ? 0.6 : 0), y1 = (f + 1) * FL + 0.6, rr = f === 0 && (kind === 0 || kind === 4 || kind === 3) ? 4 : row ?? (f % 4 === 3 ? 3 : (style + f) % 3);
          let col = f === 0 ? shopStyle : (style + (kind === 0 ? f * 3 : 0)) % 8;
          if (kind === 5) col %= 4; else if (kind === 3 && rr === 6) col = 4 + (col % 4);   // the sheet's school row: yellow schools left, offices right
          for (let k = 0; k < bays; k++) {
            const t0 = k / bays, t1 = (k + 1) / bays;
            const ax = p[0] + (q[0] - p[0]) * t0, az = p[1] + (q[1] - p[1]) * t0, bx = p[0] + (q[0] - p[0]) * t1, bz = p[1] + (q[1] - p[1]) * t1;
            const [u0, v0, u1, v1] = cellUV(col, rr), sh = 0.92 + R(10 + f) * 0.16;
            const a = A.vert(ax, y0, az, nx, 0, nz, u0, v0, sh), bb = A.vert(bx, y0, bz, nx, 0, nz, u1, v0, sh), c = A.vert(bx, y1, bz, nx, 0, nz, u1, v1, sh), d = A.vert(ax, y1, az, nx, 0, nz, u0, v1, sh);
            A.quad(a, bb, c, d);
          }
        }
        // a ledge over the shop, and the slab of each balcony sticking out a little
        if (kind === 0 || kind === 4) {
          const L = G.plain; const o = 0.55;
          for (let f = 1; f < floors; f++) {
            const y = f * FL + 0.6, ax = p[0] + nx * o, az = p[1] + nz * o, bx = q[0] + nx * o, bz = q[1] + nz * o;
            const c = 0.62 + R(30 + f) * 0.2;
            const v = [L.vert(p[0], y, p[1], 0, 1, 0, 0, 0, c), L.vert(q[0], y, q[1], 0, 1, 0, 0, 0, c), L.vert(bx, y, bz, 0, 1, 0, 0, 0, c), L.vert(ax, y, az, 0, 1, 0, 0, 0, c)];
            L.quad(v[0], v[3], v[2], v[1]);
            const w = [L.vert(ax, y - 0.16, az, nx, 0, nz, 0, 0, c * 0.8), L.vert(bx, y - 0.16, bz, nx, 0, nz, 0, 0, c * 0.8), L.vert(bx, y, bz, nx, 0, nz, 0, 0, c * 0.8), L.vert(ax, y, az, nx, 0, nz, 0, 0, c * 0.8)];
            L.quad(w[0], w[1], w[2], w[3]);
          }
        }
      } else {
        // a party wall, or the plain sides of a temple, shed or low building
        const A = kind === 6 ? G.temple : G.side, top = kind === 7 ? 0.3 : h, bot = kind === 7 ? 0 : 0;
        if (kind === 7) continue;
        const sh = 0.85 + R(40 + i) * 0.2;
        const a = A.vert(p[0], bot, p[1], nx, 0, nz, 0, bot / 3.3, sh), bb = A.vert(q[0], bot, q[1], nx, 0, nz, l / 4, bot / 3.3, sh), c = A.vert(q[0], top, q[1], nx, 0, nz, l / 4, top / 3.3, sh), d = A.vert(p[0], top, p[1], nx, 0, nz, 0, top / 3.3, sh);
        A.quad(a, bb, c, d);
      }
    }
    // the top
    const xs = poly.map(p => p[0]), zs = poly.map(p => p[1]), cx = xs.reduce((a, b) => a + b) / xs.length, cz = zs.reduce((a, b) => a + b) / zs.length;
    if ((kind === 4 || kind === 6) && poly.length === 4) {
      // a hip roof of red tiles, its eaves 0.5 m out
      const A = G.tiles, rh = kind === 6 ? 2.6 : 1.6 + R(5) * 0.8, e = 0.5, top = kind === 6 ? 0.2 : 0;
      const out = poly.map(p => { const dx = p[0] - cx, dz = p[1] - cz, l = Math.hypot(dx, dz) || 1; return [p[0] + dx / l * e, p[1] + dz / l * e]; });
      const l01 = Math.hypot(poly[1][0] - poly[0][0], poly[1][1] - poly[0][1]), l12 = Math.hypot(poly[2][0] - poly[1][0], poly[2][1] - poly[1][1]);
      const along = l01 > l12 ? [(poly[1][0] - poly[0][0]) / l01, (poly[1][1] - poly[0][1]) / l01] : [(poly[2][0] - poly[1][0]) / l12, (poly[2][1] - poly[1][1]) / l12];
      const half = Math.max(0, (Math.max(l01, l12) - Math.min(l01, l12)) / 2);
      const r0 = [cx - along[0] * half, h + rh, cz - along[1] * half], r1 = [cx + along[0] * half, h + rh, cz + along[1] * half];
      for (let i = 0; i < 4; i++) {
        const a = out[i], b = out[(i + 1) % 4], m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
        const ra = Math.hypot(a[0] - r0[0], a[1] - r0[2]) < Math.hypot(a[0] - r1[0], a[1] - r1[2]) ? r0 : r1, rb = Math.hypot(b[0] - r0[0], b[1] - r0[2]) < Math.hypot(b[0] - r1[0], b[1] - r1[2]) ? r0 : r1;
        const ex = m[0] - cx, ez = m[1] - cz, el = Math.hypot(ex, ez) || 1, ny = 0.8;
        const va = A.vert(a[0], h - top, a[1], ex / el * 0.6, ny, ez / el * 0.6, a[0] / 2, a[1] / 2), vb = A.vert(b[0], h - top, b[1], ex / el * 0.6, ny, ez / el * 0.6, b[0] / 2, b[1] / 2);
        const vr1 = A.vert(rb[0], rb[1], rb[2], ex / el * 0.6, ny, ez / el * 0.6, rb[0] / 2, rb[2] / 2 + 0.4), vr0 = A.vert(ra[0], ra[1], ra[2], ex / el * 0.6, ny, ez / el * 0.6, ra[0] / 2, ra[2] / 2 + 0.4);
        if (ra === rb) A.tri(va, vb, vr0); else A.quad(va, vb, vr1, vr0);
        // and underneath
        const T = G.side, ua = T.vert(a[0], h - top, a[1], 0, -1, 0, 0, 0, 0.6), ub = T.vert(b[0], h - top, b[1], 0, -1, 0, 0, 0, 0.6), uc = T.vert(cx, h - top, cz, 0, -1, 0, 0, 0, 0.6);
        T.tri(ua, uc, ub);                                                     // seen from below
      }
      return;
    }
    if (kind === 7) {
      // an open roof on posts
      flat(G.tin, poly, 3.4, 3, 0.9); flat(G.tin, poly, 3.34, 3, 0.55, -1);
      for (const p of poly) { const A = G.plain, s = 0.07; curtain(A, [[p[0] - s, p[1] - s], [p[0] + s, p[1] - s], [p[0] + s, p[1] + s], [p[0] - s, p[1] + s], [p[0] - s, p[1] - s]], 0, 3.4, -1); }
      return;
    }
    flat(kind === 8 ? G.tin : G.roof, poly, h, 4, 0.9 + R(6) * 0.15);
    // a parapet round the roof of a house, a stair hut on many, a pavilion of red tiles on some, water tanks (city.js stands them)
    if (kind === 0 || kind === 1 || kind === 5 || kind === 3) {
      const ring = [...poly, poly[0]]; curtain(G.side, ring, h, h + 0.7, -1, 3.3); curtain(G.side, ring, h, h + 0.7, 1, 3.3);
      if (kind === 0 && poly.length === 4 && R(7) < 0.7) {
        // the stair hut at the back half, under a flat lid or a little hip roof
        const back = poly.map(p => [cx + (p[0] - cx) * 0.45, cz + (p[1] - cz) * 0.45]);
        const fi = front.findIndex(Boolean), off = fi >= 0 ? (() => { const p = poly[fi], q = poly[(fi + 1) % poly.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; return [-(q[1] - p[1]) / l, (q[0] - p[0]) / l]; })() : [0, 0];
        const hut = back.map(p => [p[0] + off[0] * 1.2, p[1] + off[1] * 1.2]);
        curtain(G.side, [...hut, hut[0]], h, h + 2.6, 1, 3.3);
        if (R(8) < 0.45) {
          const A = G.tiles, ph = 1.3, cxx = hut.reduce((a, p) => a + p[0], 0) / 4, czz = hut.reduce((a, p) => a + p[1], 0) / 4;
          const out = hut.map(p => { const dx = p[0] - cxx, dz = p[1] - czz, l = Math.hypot(dx, dz) || 1; return [p[0] + dx / l * 0.6, p[1] + dz / l * 0.6]; });
          const tip = A.vert(cxx, h + 2.6 + ph, czz, 0, 1, 0, cxx / 2, czz / 2);
          for (let i = 0; i < 4; i++) { const a = out[i], b = out[(i + 1) % 4]; A.tri(A.vert(a[0], h + 2.6, a[1], 0, 0.8, 0, a[0] / 2, a[1] / 2), A.vert(b[0], h + 2.6, b[1], 0, 0.8, 0, b[0] / 2, b[1] / 2), tip); }
        } else flat(G.roof, hut, h + 2.6, 4, 0.8);
        G.tanks.push([cx + off[0] * 2.6, h, cz + off[1] * 2.6, Math.atan2(off[1], off[0]), 0.9 + R(9) * 0.3]);
      } else if (kind === 1 || kind === 0) {
        const n = kind === 1 ? Math.min(14, Math.round(Math.abs(poly.reduce((a, p, i) => { const q = poly[(i + 1) % poly.length]; return a + p[0] * q[1] - q[0] * p[1]; }, 0)) / 2 / 25)) : 1;
        for (let k = 0; k < n; k++) { const t = hash(seed * 13 + k), u = hash(seed * 17 + k); const p = poly[Math.floor(t * poly.length)], q = poly[(Math.floor(t * poly.length) + 1) % poly.length]; G.tanks.push([cx + ((p[0] + q[0]) / 2 - cx) * (0.3 + u * 0.5), h, cz + ((p[1] + q[1]) / 2 - cz) * (0.3 + u * 0.5), t * 6.28, 1]); }
      }
    }
  }

  /** builds one square. d: its data; k: [i, j]. Returns the buffers and the things to stand. */
  return function build(d, k) {
    const t0 = Date.now();
    const G = {}; for (const m of ['ground', 'road', 'lane', 'path', 'walk', 'kerb', 'median', 'grass', 'yard', 'water', 'facade', 'side', 'roof', 'tiles', 'tin', 'temple', 'plain', 'mark']) G[m] = Acc();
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
    for (const b of d.b || []) { if (b[3] === 2) continue; building(G, b, roads); }
    G.side.tint = null;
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
