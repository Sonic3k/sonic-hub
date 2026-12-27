/* What the tiles DRAW between a walker's shin and shoulder, as solids he cannot go through (walk zone, A1): the same
   numbers the picture is made of — the tile's builder notes every box it stands there, every piece of a wall or fence
   (tilework.js: `solid`), and tiles.js adds the trunks, the palms and the parked cars from the lists it draws them from.
   One shape for all: a box along its own way, its corners rounded by `rad` (a trunk is a box of no size, rounded).
   Ten numbers each, local to the tile: kind, x, z, cos, sin (of its long way), half length, half width, rad, foot, top.
   A tile's are filed in cells of 4 m the first time a walker comes near them: a world that is only driven files none. */
const W = 10, CELL = 4, T = 500, OVER = 60, NC = (T + 2 * OVER) / CELL, REACH = 0.4;   // (OVER: how far past its tile's edge a solid is still felt: a fence is filed with the tile its line begins in and may run 57 m on)
export const SOLID_KINDS = ['', 'wall or fence', 'post or sign', 'cabinet or hydrant', "a building's part", 'power pole', 'parked car', 'tree trunk', 'palm', 'open roof\'s post', 'pier or cushion', "a site's", 'gate'];
const BAND = [0.3, 1.45];
/** a small thing's shape as boxes, cut across its longer side into pieces of half a metre or so, each as wide as it is there
    between shin and shoulder: a car's mirrors stand out where they are, not all along it → [[cx, cz, half x, half z, foot, top], …] */
function slices(g, up) {                                                           // (up: how high its own zero stands)
  g.computeBoundingBox(); const B = g.boundingBox, alongX = B.max.x - B.min.x > B.max.z - B.min.z, lo = alongX ? B.min.x : B.min.z, len = (alongX ? B.max.x - B.min.x : B.max.z - B.min.z) || 1e-6, n = Math.max(1, Math.round(len / 0.5)), out = Array.from({ length: n }, () => [1e9, -1e9, 1e9, -1e9]);
  const p = g.attributes.position.array, ix = g.index ? g.index.array : null, N = ix ? ix.length : p.length / 3;
  for (let k = 0; k + 2 < N; k += 3) for (let q = 0; q < 3; q++) {
    const a = 3 * (ix ? ix[k + q] : k + q), b = 3 * (ix ? ix[k + (q + 1) % 3] : k + (q + 1) % 3);
    for (let u = 0; u <= 8; u++) { const x = p[a] + (p[b] - p[a]) * u / 8, y = p[a + 1] + (p[b + 1] - p[a + 1]) * u / 8, z = p[a + 2] + (p[b + 2] - p[a + 2]) * u / 8; if (y + up < BAND[0] - 0.05 || y + up > BAND[1] + 0.05) continue; const o = out[Math.min(n - 1, Math.max(0, Math.floor(((alongX ? x : z) - lo) / len * n)))], v = alongX ? z : x; o[0] = Math.min(o[0], v); o[1] = Math.max(o[1], v); o[2] = Math.min(o[2], y); o[3] = Math.max(o[3], y); }
  }
  return out.map((o, i) => { const m = lo + (i + 0.5) / n * len, h = len / n / 2, c = (o[0] + o[1]) / 2, w = (o[1] - o[0]) / 2; return alongX ? [m, c, h, w, o[2], o[3]] : [c, m, w, h, o[2], o[3]]; }).filter(o => o[2] > 0 && o[3] > 0);
}
export function makeSolids() {
  let skipped = 0;                                                               // (a kind left out, for the flood: skip())
  const slopes = [], tiles = new Map(), sites = new Map(), bySite = new Map(), LAYERS = [tiles, sites], key = (i, j) => (i + 4096) * 8192 + (j + 4096);
  function grid(t) {
    const a = t.a, n = a.length / W, at = new Uint32Array(NC * NC + 1), span = k => {
      const o = k * W, c = Math.abs(a[o + 3]), s = Math.abs(a[o + 4]), ex = c * a[o + 5] + s * a[o + 6] + a[o + 7] + REACH, ez = s * a[o + 5] + c * a[o + 6] + a[o + 7] + REACH, q = v => Math.max(0, Math.min(NC - 1, Math.floor((v + OVER) / CELL)));
      return [q(a[o + 1] - ex), q(a[o + 1] + ex), q(a[o + 2] - ez), q(a[o + 2] + ez)];
    };
    for (let k = 0; k < n; k++) { const [i0, i1, j0, j1] = span(k); for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) at[i * NC + j + 1]++; }
    for (let k = 0; k < NC * NC; k++) at[k + 1] += at[k];
    const fill = at.slice(), list = new Uint16Array(at[NC * NC]);
    for (let k = 0; k < n; k++) { const [i0, i1, j0, j1] = span(k); for (let i = i0; i <= i1; i++) for (let j = j0; j <= j1; j++) list[fill[i * NC + j]++] = k; }
    t.at = at; t.list = list;
  }
  /** each solid whose cell (x, z) lies in, that stands between shin and shoulder of a walker whose feet are at `feet`:
      fn(array, offset, dx, dz), the point from its middle */
  function each(x, z, feet, fn) {
    for (let i = Math.floor((x - OVER) / T); i <= Math.floor((x + OVER) / T); i++) for (let j = Math.floor((z - OVER) / T); j <= Math.floor((z + OVER) / T); j++) {
      for (const layer of LAYERS) {
      const t = layer.get(key(i, j)); if (!t || !t.a.length) continue; if (!t.at) grid(t);
      const u = x - i * T, v = z - j * T, a = t.a, c = Math.min(NC - 1, Math.floor((u + OVER) / CELL)) * NC + Math.min(NC - 1, Math.floor((v + OVER) / CELL));
      for (let q = t.at[c]; q < t.at[c + 1]; q++) { const o = t.list[q] * W; if (a[o] !== skipped && a[o + 8] < feet + 1.45 && a[o + 9] > feet + 0.3) fn(a, o, u - a[o + 1], v - a[o + 2], i * T, j * T); }
      }
    }
  }
  return {
    set(i, j, a) { tiles.set(key(i, j), { a, at: null, list: null }); }, drop(i, j) { tiles.delete(key(i, j)); },
    /** what a place built by hand (a site) DRAWS outside its own walk area — inside it the site's own solids are the rule —
        stops him as the tiles' things do: its faces between shin and shoulder, as thin walls where they stand. A lawn's gentle
        slope (under 18°) is ground, not a wall: he goes up it (`rise` gives its height).
        group: the site's; inside(x, z): in its walk area. Read once, off the meshes as they are (leaves pass him by).
        id: of a site that has other things on other days (its groups of a date, hidden below its own nearest children — those the world shows and hides by how near he is): only what stands there now, and read again
        when the day has moved: it takes the place of what the same site had before */
    addSite(group, inside, id = null) {
      const there = m => { for (let q = m; q && q.parent && q.parent !== group; q = q.parent) if (!q.visible) return false; return true; };
      const per = new Map(), seen = new Set(), H = 0.02, P = new Float64Array(16);
      const put = (ax, az, bx, bz, y0, y1, all) => {                                              // a face's foot line, cut where it runs into the walk area
        const L = Math.hypot(bx - ax, bz - az), n = Math.max(1, Math.ceil(L / 0.5)), c = L > 1e-6 ? (bx - ax) / L : 1, s = L > 1e-6 ? (bz - az) / L : 0; let from = null;
        for (let k = 0; k <= n; k++) {
          const out = k < n && (all || !inside(ax + (bx - ax) * (k + 0.5) / n, az + (bz - az) * (k + 0.5) / n));
          if (out && from === null) from = k; if (out || from === null) continue;
          const a = L * from / n, b = L * k / n, x = ax + c * (a + b) / 2, z = az + s * (a + b) / 2; from = null;
          const i = Math.floor(x / T), j = Math.floor(z / T), q = key(i, j); if (!per.has(q)) per.set(q, []); per.get(q).push(11, x - i * T, z - j * T, c, s, (b - a) / 2, H, 0, y0, y1);
        }
      };
      group.traverse(m => {
        const mt = [].concat(m.material || [])[0]; if (!m.isMesh || !mt || (id && !there(m))) return; const plants = !!(mt.userData && mt.userData.plants); if (mt.alphaTest > 0 && !plants) return;
        if (m.isInstancedMesh) {                                                      // (A2) its parked cars: each a box as long and wide as its shape, on its own way — wherever it stands
          if (plants) return; m.updateWorldMatrix(true, false); const M = m.matrixWorld.clone(), at = new Map();
          for (let k = 0; k < m.count; k++) {
            m.getMatrixAt(k, M); M.premultiply(m.matrixWorld); const e = M.elements, s = Math.hypot(e[0], e[2]) || 1, up = Math.round(e[13] * 20) / 20; if (!at.has(up)) at.set(up, slices(m.geometry, up));
            for (const [cx, cz, hx, hz, a0, a1] of at.get(up)) { const x = e[0] * cx + e[8] * cz + e[12], z = e[2] * cx + e[10] * cz + e[14], y0 = e[13] + a0, y1 = e[13] + a1, i = Math.floor(x / T), j = Math.floor(z / T), q = key(i, j); if (y0 > 1.6 || y1 < 0.28) continue; if (!per.has(q)) per.set(q, []); per.get(q).push(a1 - a0 > 1 ? 6 : 11, x - i * T, z - j * T, e[0] / s, e[2] / s, hx, hz, 0, y0, y1); }
          }
          return;
        }
        const uv = plants ? m.geometry.attributes.uv.array : null;                      // (A2: of the plants only a hedge's body — the faces that wear the leaves' solid picture —, on its walk area as well)
        m.updateWorldMatrix(true, false); const e = m.matrixWorld.elements, v = m.geometry.attributes.position.array, ix = m.geometry.index ? m.geometry.index.array : null, n = ix ? ix.length : v.length / 3, t = new Float64Array(9);
        for (let k = 0; k + 2 < n; k += 3) {
          if (uv) { let all = true; for (let q = 0; q < 3; q++) { const o = 2 * (ix ? ix[k + q] : k + q); if (!(uv[o] > 0.249 && uv[o] < 0.501 && uv[o + 1] > 0.499)) all = false; } if (!all) continue; }
          let lo = 1e9, hi = -1e9; for (let q = 0; q < 3; q++) { const o = 3 * (ix ? ix[k + q] : k + q), x = v[o], y = v[o + 1], z = v[o + 2], Y = e[1] * x + e[5] * y + e[9] * z + e[13]; t[3 * q] = e[0] * x + e[4] * y + e[8] * z + e[12]; t[3 * q + 1] = Y; t[3 * q + 2] = e[2] * x + e[6] * y + e[10] * z + e[14]; lo = Math.min(lo, Y); hi = Math.max(hi, Y); }
          if (hi < BAND[0] + 0.02 || lo > BAND[1] - 0.02 || hi - lo < 0.01) continue;
          let c = 0; const add = (x, z) => { P[2 * c] = x; P[2 * c + 1] = z; c++; };
          for (let q = 0; q < 3; q++) { const a = 3 * q, b = 3 * ((q + 1) % 3), ya = t[a + 1], yb = t[b + 1]; if (ya >= BAND[0] && ya <= BAND[1]) add(t[a], t[a + 2]); const cut = []; for (const Lv of BAND) if ((ya < Lv) !== (yb < Lv)) cut.push((Lv - ya) / (yb - ya)); if (cut.length > 1 && cut[0] > cut[1]) cut.reverse(); for (const f of cut) add(t[a] + (t[b] - t[a]) * f, t[a + 2] + (t[b + 2] - t[a + 2]) * f); }
          if (!c) continue;
          { const nx = (t[4] - t[1]) * (t[8] - t[2]) - (t[5] - t[2]) * (t[7] - t[1]), ny = (t[5] - t[2]) * (t[6] - t[0]) - (t[3] - t[0]) * (t[8] - t[2]), nz = (t[3] - t[0]) * (t[7] - t[1]) - (t[4] - t[1]) * (t[6] - t[0]);
            if (hi - lo > 0.1 && Math.abs(ny) > 0.95 * Math.hypot(nx, ny, nz)) { if (!id && !inside((t[0] + t[3] + t[6]) / 3, (t[2] + t[5] + t[8]) / 3)) slopes.push(Float64Array.from(t)); continue; } }
          let A = 0, B = 0, far = -1; for (let i = 0; i < c; i++) for (let j = i + 1; j < c; j++) { const d = Math.hypot(P[2 * i] - P[2 * j], P[2 * i + 1] - P[2 * j + 1]); if (d > far) { far = d; A = i; B = j; } }
          const ux = far > 1e-6 ? (P[2 * B] - P[2 * A]) / far : 1, uz = far > 1e-6 ? (P[2 * B + 1] - P[2 * A + 1]) / far : 0; let wide = 0; for (let i = 0; i < c; i++) wide = Math.max(wide, Math.abs(-(P[2 * i] - P[2 * A]) * uz + (P[2 * i + 1] - P[2 * A + 1]) * ux));
          const edges = wide < 0.05 ? [[A, B]] : Array.from({ length: c }, (_, i) => [i, (i + 1) % c]);                                   // (upright: one line; a bank: round what of it is in the band)
          for (const [i, j] of edges) { const r = [P[2 * i], P[2 * i + 1], P[2 * j], P[2 * j + 1]].map(q => Math.round(q * 20)); if (r[0] > r[2] || (r[0] === r[2] && r[1] > r[3])) r.push(...r.splice(0, 2)); r.push(Math.round(lo * 10), Math.round(hi * 10)); const id = r.join(); if (seen.has(id)) continue; seen.add(id); put(P[2 * i], P[2 * i + 1], P[2 * j], P[2 * j + 1], lo, hi, plants); }
        }
      });
      const key0 = id || group, old = bySite.get(key0); bySite.set(key0, per);
      for (const q of new Set([...per.keys(), ...(old ? old.keys() : [])])) { const l = [...bySite.values()].flatMap(p => p.get(q) || []); if (l.length) sites.set(q, { a: Float32Array.from(l), at: null, list: null }); else sites.delete(q); }
    },
    /** the height of a site's sloping ground at (x, z), or null */
    rise(x, z) {
      for (const t of slopes) {
        const ax = t[3] - t[0], az = t[5] - t[2], bx = t[6] - t[0], bz = t[8] - t[2], D = ax * bz - bx * az; if (Math.abs(D) < 1e-9) continue;
        const u = ((x - t[0]) * bz - bx * (z - t[2])) / D, w = (ax * (z - t[2]) - (x - t[0]) * az) / D; if (u >= 0 && w >= 0 && u + w <= 1) return t[1] + u * (t[4] - t[1]) + w * (t[7] - t[1]);
      }
      return null;
    },
    /** moves p out of what it stands in, to R from each */
    push(p, feet, R) {
      each(p.x, p.z, feet, (a, o, _u, _v, ox, oz) => {                                 // (p moves as it goes: its place from this solid's middle afresh)
        const dx = p.x - ox - a[o + 1], dz = p.z - oz - a[o + 2];
        const c = a[o + 3], s = a[o + 4], hl = a[o + 5], hw = a[o + 6], r = a[o + 7] + R, u = dx * c + dz * s, v = -dx * s + dz * c, qu = u - Math.max(-hl, Math.min(hl, u)), qv = v - Math.max(-hw, Math.min(hw, v)), d2 = qu * qu + qv * qv;
        if (d2 >= r * r) return; let mu, mv;
        if (d2 > 1e-10) { const d = Math.sqrt(d2), k = (r - d) / d; mu = qu * k; mv = qv * k; }
        else if (hl - Math.abs(u) < hw - Math.abs(v)) { mu = (u < 0 ? -1 : 1) * (hl - Math.abs(u) + r); mv = 0; } else { mu = 0; mv = (v < 0 ? -1 : 1) * (hw - Math.abs(v) + r); }
        p.x += mu * c - mv * s; p.z += mu * s + mv * c;
      });
    },
    /** how deep a body of radius R at (x, z) stands in the one it stands deepest in (0: in none) */
    depth(x, z, feet, R) {
      let m = 0;
      each(x, z, feet, (a, o, dx, dz) => { const c = a[o + 3], s = a[o + 4], u = Math.abs(dx * c + dz * s) - a[o + 5], v = Math.abs(-dx * s + dz * c) - a[o + 6], d = u > 0 || v > 0 ? Math.hypot(Math.max(0, u), Math.max(0, v)) : Math.max(u, v); m = Math.max(m, a[o + 7] + R - d); });
      return m;
    },
    /** for the checks: the walker feels every kind but this one (0: all again) */
    skip(kind) { skipped = kind; },
    /** for the checks: the solids that lie within r of (x, z): [{ kind, x, z, way (rad), hl, hw, rad, y0, y1 }] */
    near(x, z, r) { const out = []; for (const layer of LAYERS) for (const [k, t] of layer) { const i = Math.floor(k / 8192) - 4096, j = k % 8192 - 4096, a = t.a; for (let o = 0; o < a.length; o += W) { const X = i * T + a[o + 1], Z = j * T + a[o + 2]; if (Math.hypot(X - x, Z - z) < r) out.push({ kind: SOLID_KINDS[a[o]], x: X, z: Z, way: Math.atan2(a[o + 4], a[o + 3]), hl: a[o + 5], hw: a[o + 6], rad: a[o + 7], y0: a[o + 8], y1: a[o + 9] }); } } return out; },
    stats() { let n = 0, bytes = 0, filed = 0; const by = {}; for (const layer of LAYERS) for (const t of layer.values()) { n += t.a.length / W; bytes += t.a.byteLength; if (t.at) { filed++; bytes += t.at.byteLength + t.list.byteLength; } for (let o = 0; o < t.a.length; o += W) by[SOLID_KINDS[t.a[o]]] = (by[SOLID_KINDS[t.a[o]]] || 0) + 1; } return { n, kb: Math.round(bytes / 1024), tiles: tiles.size, filed, by }; },
  };
}
