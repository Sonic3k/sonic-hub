/* Builds the city's squares out of their numbers (places/ha-noi/data/city/tiles.py), away from the page: a function that
   names nothing outside itself, for it runs in a Worker (city.js makes one of it, with ears.js beside it as `earcut`).

   It is told: { do: 'init', base, kit, rows } · { do: 'square', i, j } · { do: 'near', i, j, cells } · { do: 'when', day } · { do: 'era', era, year } · { do: 'age', year } · { do: 'plots', plots } · { do: 'ground', id, … },
   each with the question's number (`no`), and answers { no, r } with typed arrays that are handed over, not copied. A square comes as
     far     the houses as sides with their parts' pictures on them, roofs, what stands on the roofs
     ground  roadway, walks, alleys, water, green, the lines on the road
     walk    a net of half metres: 0 closed, 1 the roadway's height, 2 the walk's
     items   trees, poles, lamps, bikes: where, which, with what light
   and `near` gives the same fronts of some of its 20 m cells as they are built (the kit's shapes).

   Light: four numbers a corner, 0..255 — how much of the sky it sees (against an open wall), how squarely and whether the
   morning's sun reaches it, the evening's, and the lamps of the street by night. The hour's colours are the page's. */
export function cityWork(earcut) {
  const TS = 200, BLOCK = 4, M = 150, CS = 2, N = (TS + 2 * M) / CS, GROUND = -13.4, CELL = 20, CN = TS / CELL, cellOf = (x, z) => Math.max(0, Math.min(CN - 1, Math.floor(x / CELL))) + CN * Math.max(0, Math.min(CN - 1, Math.floor(z / CELL)));
  const HID = 0, SIDE = 1, STREET = 2, LANE = 3;
  const RISE = [0, 0.13, 0.02, 0.16, -0.75, 0.12, 0.1, 0.05, -0.03], LAWN = 0.17;              // how high the ground of each sort lies: roadway, walk, alley, median, water, green, square, rails; what lies under all. LAWN: grass that meets a roadway: behind kerbstones of its own, a little higher than a walk
  const CANAL = -1.25, FOUL = 100, SILT = 98;                                                  // (SILT: the picture of the great river's water, where the rules say it is that (S.river). A canal of the town, own ground 63 of the water's sort: how low it lies, and the picture its sheet wears: city.js draws it, dark and nearly still)
  let base = '', K = null, S = null, NEAR = null, suns = [], index = null; const blocks = new Map(), raw = new Map(), plans = new Map(), nets = new Map();

  /* ── reading ── */
  /* the ground's own heights where they were measured (relief.js): what is made here is lifted by them, corner by corner */
  let relief = null;
  /** one of its nets at (x, z), the world's metres: UP the ground on the upper side of a wall, DOWN on its lower side, FROM how far beyond the wall's face the spot lies (where no wall is: far on the upper side) */
  const UP = 0, DOWN = 1, FROM = 2, PIECE = 33, netAt = (k, x, z) => {
    const { x0, z0, s, w, h, B, pg, pw, ph, T, F, q } = relief, X = (x - x0) / pg, Z = (z - z0) / pg; if (!(X >= 0 && Z >= 0 && X < pw && Z < ph)) return k === FROM ? 9 : 0; const i = X | 0, j = Z | 0, t = 3 * (j * pw + i); let m = T[t + k]; if (!m) { if (k === FROM) return 9; m = T[t]; }
    let N = B, at = 0, n = w, a = (x - x0) / s, b = Math.min(h - 1.001, (z - z0) / s); if (m) { N = F; at = (m - 1) * PIECE * PIECE; n = PIECE; a = (X - i) * (PIECE - 1); b = (Z - j) * (PIECE - 1); }
    const c = Math.min(n - 2, a | 0), r = b | 0, u = a - c, v = b - r, e = at + r * n + c; return ((N[e] * (1 - u) + N[e + 1] * u) * (1 - v) + (N[e + n] * (1 - u) + N[e + n + 1] * u) * v) * q;
  };
  /** how much higher than the flat it lies there; side: 1 above the wall, -1 below it, 0 whichever that is */
  const rise = (x, z, side = 0) => (relief ? netAt((side || netAt(FROM, x, z)) > 0 ? UP : DOWN, x, z) : 0);
  /** does a wall run through a square, from one level of the ground to another */
  const walled = t => { const { x0, z0, pg, pw, ph, T } = relief; for (let j = Math.max(0, Math.floor((t.j * TS - z0) / pg)); j < Math.min(ph, ((t.j + 1) * TS - z0) / pg); j++) for (let i = Math.max(0, Math.floor((t.i * TS - x0) / pg)); i < Math.min(pw, ((t.i + 1) * TS - x0) / pg); i++) if (T[3 * (j * pw + i) + 1]) return true; return false; };
  /** has a square any ground that is not flat */
  const rough = new Map(), uneven = t => {
    if (!relief) return false; const k = key(t.i, t.j); let on = rough.get(k); if (on !== undefined) return on; on = false; for (let z = 0; z <= TS && !on; z += 8) for (let x = 0; x <= TS; x += 8) if (Math.abs(rise(t.i * TS + x, t.j * TS + z)) > 0.012) { on = true; break; } rough.set(k, on); return on;
  };
  const gunzip = async b => new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  async function bytes(url) { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); return r.arrayBuffer(); }
  const key = (i, j) => i + '_' + j, zig = v => (v >>> 1) ^ -(v & 1), dice = (x, z) => (Math.imul(x + 40000, 73856093) ^ Math.imul(z + 40000, 19349663)) >>> 0;
  /** the squares of one file (data/city/make/pack.py): every kind of number lies by itself, corners as steps, low bytes apart from high ones → { i_j: a square's numbers, corners in centimetres } */
  function unpack(buf) {
    const n = new DataView(buf).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), B = new Uint8Array(buf, 8 + n), N = Array.from({ length: 11 }, (_, k) => h.sq.reduce((a, s) => a + s.n[k], 0)), out = new Map();
    const wide = (k, m, c) => { const o = h.at[k], a = new Uint16Array(m * c); for (let q = 0; q < c; q++) for (let i = 0; i < m; i++) a[i * c + q] = B[o + 2 * q * m + i] | B[o + (2 * q + 1) * m + i] << 8; return a; }, raw = (k, m) => B.subarray(h.at[k], h.at[k] + m);
    const [Ngt, Ngn, Ngp, Nh, Nhp, Nw, Nwp, Nt, Ns, Nf, Nfp] = N, fn = raw('fn', Nf), fk = raw('fk', Nf), fp = wide('fp', Nfp, 2), gt = raw('gt', Ngt), gn = wide('gn', Ngn, 1), gp = wide('gp', Ngp, 2), hn = raw('hn', Nh), hk = raw('hk', Nh), hw = raw('hw', Nh), hh = wide('hh', Nh, 1), hr = raw('hr', Nhp), hy = raw('hy', Nhp), hp = wide('hp', Nhp, 2), wn = raw('wn', Nw), wk = raw('wk', Nw), ww = raw('ww', Nw), wi = raw('wi', Nw), wp = wide('wp', Nwp, 2), tk = raw('tk', Nt * 2), tp = wide('tp', Nt, 2), sk = raw('sk', Ns * 3), sp = wide('sp', Ns, 2), at = Array(11).fill(0);
    /** rings: each one's first corner from the last ring's first, the others from the one before */
    const rings = (d, o, m, cn, c0, c1, unit) => { const a = new Int16Array(m * 2); let x = 0, z = 0, fx = 0, fz = 0, p = 0; for (let r = c0; r < c1; r++) for (let i = 0; i < cn[r]; i++, p++) { const u = zig(d[2 * (o + p)]), v = zig(d[2 * (o + p) + 1]); if (i) { x += u; z += v; } else { x = fx += u; z = fz += v; } a[2 * p] = x * unit; a[2 * p + 1] = z * unit; } return a; };
    const spots = (d, o, m, unit) => { const a = new Int16Array(m * 2); let x = 0, z = 0; for (let i = 0; i < m; i++) { x += zig(d[2 * (o + i)]); z += zig(d[2 * (o + i) + 1]); a[2 * i] = x * unit; a[2 * i + 1] = z * unit; } return a; };
    /** A lake lies over several squares, and thinning its outline left some corners a few hands' breadth within the square's edge: a sliver of land straight across the water. Such corners go back to the edge, the water's and those of the ground round it */
    const seams = t => {
      const E = TS * 100, lost = new Map(), kinds = f => { let r = 0, p = 0; for (let k = 0; k < t.gt.length; k += 2) { let n = 0; for (let q = 0; q < t.gt[k + 1]; q++) n += t.gn[r++]; f(t.gt[k] & 15, p, p + n); p += n; } }, to = v => (v < 40 ? 0 : v > E - 40 ? E : v);
      kinds((ty, a, b) => { if (ty === 4) for (let i = a; i < b; i++) { const x = t.gp[2 * i], z = t.gp[2 * i + 1], X = to(x), Z = to(z); if (X !== x || Z !== z) lost.set(x * 40000 + z, [X, Z]); } });
      if (lost.size) kinds((ty, a, b) => { if (ty === 4 || ty === 8) for (let i = a; i < b; i++) { const q = lost.get(t.gp[2 * i] * 40000 + t.gp[2 * i + 1]); if (q) { t.gp[2 * i] = q[0]; t.gp[2 * i + 1] = q[1]; } } });
      for (let i = 0; i < t.gp.length; i++) { const v = t.gp[i]; if (v > 0 && v < 10) t.gp[i] = 0; else if (v < E && v > E - 10) t.gp[i] = E; }      // (all other ground: rounded to five centimetres its edge came to lie that much within the square's, and a thread of bare earth ran across the walks)
    };
    for (const s of h.sq) {
      const [ngt, ngn, ngp, nh, nhp, nw, nwp, nt, ns, nf, nfp] = s.n, o = at.slice(), sub = (a, k, m) => a.slice(o[k], o[k] + m), t = { i: s.i, j: s.j, names: s.names, streets: s.streets };
      t.gt = sub(gt, 0, ngt); t.gn = sub(gn, 1, ngn); t.gp = rings(gp, o[2], ngp, gn, o[1], o[1] + ngn, 5); seams(t); t.hn = sub(hn, 3, nh); t.hk = sub(hk, 3, nh); t.hw = sub(hw, 3, nh); t.hh = Uint16Array.from(sub(hh, 3, nh), v => v * 10); t.hr = sub(hr, 4, nhp); t.hy = sub(hy, 4, nhp);
      { // the houses: each guessed from the one before it
        const a = new Int16Array(nhp * 2), hs = new Uint16Array(nh); let p = 0, ax = 0, az = 0, ux = 0, uz = 0, vx = 0, vz = 0; const X = [], Z = [];
        for (let k = 0; k < nh; k++) { const m = t.hn[k]; for (let i = 0; i < m; i++) { const dx = zig(hp[2 * (o[4] + p + i)]), dz = zig(hp[2 * (o[4] + p + i) + 1]); if (i === 0) { X[0] = ax + dx; Z[0] = az + dz; } else if (i === 1) { X[1] = X[0] + ux + dx; Z[1] = Z[0] + uz + dz; } else if (i === 2) { X[2] = X[1] + vx + dx; Z[2] = Z[1] + vz + dz; } else if (i === 3) { X[3] = X[0] + X[2] - X[1] + dx; Z[3] = Z[0] + Z[2] - Z[1] + dz; } else { X[i] = X[i - 1] + dx; Z[i] = Z[i - 1] + dz; } a[2 * (p + i)] = X[i] * 10; a[2 * (p + i) + 1] = Z[i] * 10; } ax = X[1]; az = Z[1]; ux = X[1] - X[0]; uz = Z[1] - Z[0]; vx = X[2] - X[1]; vz = Z[2] - Z[1]; hs[k] = dice(X[0], Z[0]) >>> 16; p += m; }
        t.hp = a; t.hs = hs;
      }
      t.wn = sub(wn, 5, nw); t.wk = sub(wk, 5, nw); t.ww = sub(ww, 5, nw); t.wi = sub(wi, 5, nw); t.wp = rings(wp, o[6], nwp, wn, o[5], o[5] + nw, 10); t.tp = spots(tp, o[7], nt, 10); t.sp = spots(sp, o[8], ns, 10);
      t.fn = sub(fn, 9, nf); t.fk = sub(fk, 9, nf); t.fp = rings(fp, o[10], nfp, fn, o[9], o[9] + nf, 10);
      t.tk = new Uint16Array(nt * 3);      // (the height in tenths of a metre: a tree of more than 25.5 m does not fit a byte and stood there as a bush)
       for (let i = 0; i < nt; i++) { t.tk[3 * i] = tk[o[7] + i]; t.tk[3 * i + 1] = tk[Nt + o[7] + i]; t.tk[3 * i + 2] = dice(t.tp[2 * i], t.tp[2 * i + 1]) >>> 24; }
      t.sk = new Uint8Array(ns * 3); for (let i = 0; i < ns; i++) for (let q = 0; q < 3; q++) t.sk[3 * i + q] = sk[q * Ns + o[8] + i];
      out.set(key(s.i, s.j), t); s.n.forEach((v, k) => { at[k] += v; });
    }
    return out;
  }
  /* houses in other years (city.js: give(…, own.age)): the numbers are those of the middle of 2013. Before it a house here and there had not yet been built up to its height: which ones, and how low they stood, is thrown like dice, the
     same throw every time; of the narrow houses two in three had their storeys put on between 1988 and 2015, of the towers one in ten stood by 1998, the others came from 2002 on (`born`: by where a tower stands, so that the belt
     beyond, belt.js, says the same). Nobody measured them: it is how the city grew, not which house did. It holds while a quarter stands near; elsewhere the plainer rule of an earlier year (`high`) */
  let grown_ = 0; const tri = v => 1 - Math.abs(2 * (v - Math.floor(v)) - 1), born = (x, z) => (tri(x / 173 - z / 311 + 0.37) < 0.1 ? 1996 : 2002 + 10.5 * tri(x / 263 + z / 419));
  function grew(t, y) {
    if (!y || y >= 2013.3) { t.hh = t.h0; return; } const o = Uint16Array.from(t.h0); let a = 0;
    for (let k = 0; k < o.length; k++) {
      const n = t.hn[k], H = o[k] / 100, kd = t.hk[k], r = rnd(t.hs[k] * 7 + k * 53 + (t.i + 500) * 6151 + (t.j + 500) * 3079), b = r(), c = r();
      if (kd === 6 || H > 32) { let x = 0, z = 0; for (let q = 0; q < n; q++) { x += t.hp[2 * (a + q)] / 100 / n; z += t.hp[2 * (a + q) + 1] / 100 / n; } if (y < born(x + t.i * TS, z + t.j * TS)) o[k] = 620 + 420 * c; }
      else if (kd === 2) { if (y < 1992 + 20 * b && H > 12) o[k] = 760 + 500 * c; } else if (kd === 0 && H > 7.4 && y < 1988 + 27 * b) o[k] = 100 * Math.min(H, 3.7 + 3.3 * (c < 0.28 ? 0 : c < 0.78 ? 1 : 2)); a += n;
    } t.hh = o;
  }
  /** houses the map has not (S.more, by square: [x, z of the middle, width, depth, the way its front looks in degrees, storeys]): put behind a square's own, their fronts on a lane; `own`: how many the map has */
  function grown(t) {
    const L = t && S.more && S.more[key(t.i, t.j)]; if (!L || t.own != null) return t; const n = t.hn.length, c = t.hr.length, m = L.length, to = (a, l) => { const b = new a.constructor(l); b.set(a); return b; };
    t.own = n; for (const k of ['hn', 'hk', 'hw', 'hh', 'hs']) t[k] = to(t[k], n + m); t.hr = to(t.hr, c + 4 * m); t.hy = to(t.hy, c + 4 * m); t.hp = to(t.hp, 2 * c + 8 * m);
    L.forEach(([x, z, w, d, a, f], k) => {
      const nx = Math.sin(a * Math.PI / 180), nz = -Math.cos(a * Math.PI / 180), q = [[1, 1], [1, -1], [-1, -1], [-1, 1]];                                                   // (from its right front corner round by the left one)
      q.forEach(([p, r], i) => { t.hp[2 * (c + 4 * k + i)] = Math.round((x + nx * d / 2 * p + nz * w / 2 * r - t.i * TS) * 100); t.hp[2 * (c + 4 * k + i) + 1] = Math.round((z + nz * d / 2 * p - nx * w / 2 * r - t.j * TS) * 100); t.hr[c + 4 * k + i] = i ? SIDE : LANE; });
      t.hn[n + k] = 4; t.hk[n + k] = 0; t.hw[n + k] = 255; t.hh[n + k] = Math.round(tallOf(S.kinds[0], f) * 100); t.hs[n + k] = dice(Math.round(x * 10), Math.round(z * 10)) >>> 16;
    });
    return t;
  }
  /* A plot's edge may run through one of the city's houses: what is left of it is said with the plot, `cut`: [[x, z of its first corner, [x, z, …] what is left ([]: nothing), [a face each]], …] */
  let cuts = new Map(), seenCut = new WeakMap(); const dm = (x, z) => Math.round(x * 10) + '_' + Math.round(z * 10);
  function trimmed(t) {
    if (!cuts.size || !t) return t; if (seenCut.has(t)) return seenCut.get(t); let a = 0, any = false; const hn = [], hp = [], hr = [], hy = [], hh = t.hh.slice(), cut = new Uint8Array(t.hn.length);
    for (let k = 0; k < t.hn.length; k++) {
      const n = t.hn[k], c = cuts.get(dm(t.hp[2 * a] / 100 + t.i * TS, t.hp[2 * a + 1] / 100 + t.j * TS)), whole = !c || !c[2].length; if (c) { any = true; cut[k] = 1; if (whole) hh[k] = 0; }
      if (whole) for (let i = a; i < a + n; i++) { hp.push(t.hp[2 * i], t.hp[2 * i + 1]); hr.push(t.hr[i]); hy.push(t.hy[i]); } else for (let i = 0; i < c[2].length / 2; i++) { hp.push(Math.round((c[2][2 * i] - t.i * TS) * 100), Math.round((c[2][2 * i + 1] - t.j * TS) * 100)); hr.push(c[3][i]); hy.push(0); }
      hn.push(whole ? n : c[2].length / 2); a += n;
    }
    const q = any ? { ...t, hn: Uint8Array.from(hn), hp: Int16Array.from(hp), hr: Uint8Array.from(hr), hy: Uint8Array.from(hy), hh, cut } : t; seenCut.set(t, q); return q;
  }
  /** a square's houses, streets and trees as they are to be drawn just now */
  const square = async (i, j) => trimmed(await numbers(i, j));
  /** the squares that the map was not fetched for and whose ground the rules tell (S.open): one sheet of water from corner to corner, or nothing but what lies under all; no houses, no streets, nothing that stands there */
  const opened = new Map(), bareSquare = (i, j, wet) => { const E = TS * 100, L = (S.open.shores || {})[key(i, j)] || (wet ? [[4, [0, 0, E, 0, E, E, 0, E]]] : []), B = () => new Uint8Array(0), I = () => new Int16Array(0), U = () => new Uint16Array(0); return { i, j, names: [], streets: [], gt: Uint8Array.from(L.flatMap(([ty]) => [ty, 1])), gn: Uint16Array.from(L.map(([, r]) => r.length / 2)), gp: Int16Array.from(L.flatMap(([, r]) => r)), hn: B(), hk: B(), hw: B(), hh: U(), h0: U(), hr: B(), hy: B(), hp: I(), hs: U(), wn: B(), wk: B(), ww: B(), wi: B(), wp: I(), tp: I(), tk: U(), sp: I(), sk: B(), fn: B(), fk: B(), fp: I() }; };
  /** a square's numbers (or null: nothing there): out of the file of its block of 4 × 4 */
  function read(i, j) {
    const k = key(i, j); if (raw.has(k)) return raw.get(k); if (opened.has(k)) { const p = Promise.resolve(bareSquare(i, j, opened.get(k))); raw.set(k, p); return p; }
    const b = key(Math.floor(i / BLOCK), Math.floor(j / BLOCK)); if (!index.blocks.has(b)) { const p = Promise.resolve(null); raw.set(k, p); return p; }
    if (!blocks.has(b)) { const q = bytes(`${base}sq/${b}.bin`).then(async f => unpack(await gunzip(new Uint8Array(f)))); blocks.set(b, q); q.catch(() => blocks.delete(b)); if (blocks.size > 14) blocks.delete(blocks.keys().next().value); }
    const p = blocks.get(b).then(m => { const t = grown(m.get(k) || null); if (t) { t.h0 = t.h0 || t.hh; grew(t, grown_); } return t; }); raw.set(k, p); p.catch(() => raw.delete(k)); if (raw.size > 260) raw.delete(raw.keys().next().value); return p;
  }

  /* ── fronts that were read off photographs (places/ha-noi/data/city/drawn): in some streets each house and each wall is written down as it was, with the years it stood. There the city leaves out what it had guessed ── */
  let drawn = null, year = 2013; const stood = new Map(), then = a => a.from <= year && year <= a.to;
  /** drawn.json's rows, by name: what is a number there is a part of the kit here (one the kit has not: left out) */
  function drawing(d) {
    const no = new Map(K.mods.map((m, i) => [m.n, i])), P = d.parts.map(n => no.get(n) ?? -1), g = l => l.map(q => P[q]).filter(q => q >= 0), sq = {};
    for (const [k, q] of Object.entries(d.sq)) sq[k] = { ...q,
      h: q.h.map(([from, to, side, s0, s1, v0, v1, H, fl, c, roof, around, b, foot, up, top, ring, ends, back]) => ({ from, to, side, s0, s1, v0, v1, H, fl, c: d.colours[c], roof: d.roofs[roof], around: !!(around & 1), look: around >> 1, row: b < 0 ? null : { boards: [d.boards[b]] }, foot: g(foot), up: up.map(g).filter(l => l.length), top: top < 0 ? -1 : P[top], ring, ends: ends && ends.length ? g(ends) : null, back: back && back.length ? g(back) : null })),
      w: q.w.map(([from, to, H, c, m, gate, line]) => ({ from, to, H, c: d.colours[c], m: P[m], gate: !!(gate & 1), y: (gate >> 1) / 100, line })) };      // (gate: 1 a gate; twice how many cm over the ground it begins)
    return { ...d, sq };
  }
  /** the corners' posts that were written down, in a square and close round it, in its own metres: near one the map has none of its own, whichever square that would stand in */
  function posted(i, j) { const l = []; if (drawn) for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (const q of (drawn.sq[key(i + a, j + b)] || {}).posts || []) { const x = q[0] / 100 + a * TS, z = q[1] / 100 + b * TS; if (x > -50 && z > -50 && x < TS + 50 && z < TS + 50) l.push([x, z]); } return l; }
  /** the numbers of a square in the year it is shown in */
  function numbers(i, j) {
    const k = key(i, j), d = drawn && drawn.sq[k]; if (!d) return read(i, j); if (stood.has(k)) return stood.get(k);
    const p = read(i, j).then(t => (t ? redrawn(t, d) : null)); stood.set(k, p); p.catch(() => stood.delete(k)); if (stood.size > 90) stood.delete(stood.keys().next().value); return p;
  }
  /** another year (before the first or after the last that was read: that one): the squares in which something written down is not what it was before, and those its shade reaches */
  function aged(y) {
    if (!drawn) return []; y = Math.max(drawn.years[0], Math.min(drawn.years[1], y)); const was = year, out = new Set(), on = (a, y) => a.from <= y && y <= a.to; if (was === y) return []; year = y;
    for (const [k, d] of Object.entries(drawn.sq)) {
      const [i, j] = k.split('_').map(Number), moved = [...d.h.map(h => [h, h.ring]), ...d.w.map(w => [w, w.line]), ...d.trees.map(([x, z, , , from, to]) => [{ from, to }, [x, z]]), ...(d.rails || []).filter(q => q.length > 6).map(q => [{ from: q[5], to: q[6] }, q.slice(1, 3)])].filter(([a]) => on(a, was) !== on(a, year)), turn = (l, a, n = 0) => (l || []).some(q => q.length > n && (q[a] <= was && was <= q[a + 1]) !== (q[a] <= year && year <= q[a + 1]));
      if (!moved.length && ![d.over, d.dl, d.ds, d.gos, d.halt, d.lights, d.stops].some(l => turn(l, 0)) && !turn(d.things, 4, 5) && !turn(d.cars, 4, 5) && !turn(d.poles, 5, 6)) continue; stood.delete(k); out.add(k); plans.delete(k);      // (what lies on the ground or stands on it by itself changes its own square only)
      for (const [, p] of moved) for (let q = 0; q < p.length; q += 2) for (const a of [-30, 30]) for (const b of [-30, 30]) { const n = key(i + Math.floor((p[q] / 100 + a) / TS), j + Math.floor((p[q + 1] / 100 + b) / TS)); out.add(n); plans.delete(n); }
    }
    return [...out];
  }
  function redrawn(t, d) {
    const [nh, nf, nt, ns] = d.n; if (nh !== (t.own ?? t.hn.length) || nf !== t.fn.length || nt !== t.tp.length / 2 || ns !== t.sp.length / 2) { console.warn(`city: drawn.json was made for other squares (${key(t.i, t.j)}): data/city/make/drawn.py again`); return t; }
    const hs = d.h.filter(then), ws = d.w.filter(then), out = new Set(d.out), wout = new Set(d.wout), tout = new Set(d.tout), sout = new Set(d.sout), o = { ...t, by: hs, wy: ws }, L = { hn: [], hk: [], hw: [], hh: [], h0: [], hr: [], hp: [], hy: [], hs: [], hx: [], fn: [], fk: [], fp: [], fx: [], tp: [], tk: [], sp: [], sk: [] }; if (d.pave.length) { o.gt = Uint16Array.from(t.gt); for (const [k, own, ty] of d.pave) o.gt[2 * k] = (ty ?? (o.gt[2 * k] & 15)) | own << 4; }
    if ((d.land && d.land.length) || d.bed) {                                                                                                                  // (walks as far as the fronts; and where a street's ground was measured, `bed`: that in place of the map's, `gout`)
      const gt = [], gn = [], gp = [], no = new Set(d.gout || []); let a = 0, r = 0; for (let k = 0; k < o.gt.length; k += 2) { const m = o.gt[k + 1]; let n = 0; for (let q = 0; q < m; q++) n += t.gn[r + q]; if (!no.has(k / 2)) { gt.push(o.gt[k], m); for (let q = 0; q < m; q++) gn.push(t.gn[r + q]); for (let q = 2 * a; q < 2 * (a + n); q++) gp.push(t.gp[q]); } r += m; a += n; }
      const add = (kind, R) => { gt.push(kind, R.length); for (const q of R) { gn.push(q.length / 2); for (const v of q) gp.push(v); } }; for (const [own, ...R] of d.land || []) add(1 | own << 4, R); for (const [kind, ...R] of d.bed || []) add(kind, R); for (const [from, to, kind, ...R] of d.over || []) if (from <= year && year <= to) add(kind, R); o.gt = Uint16Array.from(gt); o.gn = t.gn.constructor.from(gn); o.gp = t.gp.constructor.from(gp);
    }
    if (d.ways || d.halt) { const halt = new Set((d.halt || []).filter(q => q[0] <= year && year <= q[1]).map(q => q[2])), by = new Map((d.ways || []).map(([k, w, ...p]) => [k, [w, p]])), wn = [], ww = [], wp = [], wk = t.wk.slice(); let a = 0; for (let k = 0; k < t.wn.length; k++) { const n = t.wn[k], q = by.get(k), p = q ? q[1] : t.wp.subarray(2 * a, 2 * (a + n)); wn.push(p.length / 2); if (halt.has(k) || (q && !q[0])) wk[k] = (t.wk[k] & ~7) | 3; if (q && q[0] < 0) wk[k] |= 8; ww.push(halt.has(k) ? 10 : q && q[0] >= 0 ? Math.min(255, q[0] || 30) : t.ww[k]);                   // (width 0: no roadway there yet in those years, a path; -1: none at all)
      for (const v of p) wp.push(v); a += n; } o.wn = t.wn.constructor.from(wn); o.ww = t.ww.constructor.from(ww); o.wp = t.wp.constructor.from(wp); o.wk = wk; o.told = new Set(by.keys()); }
    const now = q => q[0] <= year && year <= q[1], also = (l, dated) => (dated ? [...(l || []), ...dated.filter(now).map(q => q.slice(2))] : l), go = also(d.go, d.gos); if (go && go.length) {                                                  // (roadways the map does not know: [sort and whether it goes one way, twice its width in decimetres, its name, corners …])
      const wn = [...o.wn], ww = [...o.ww], wp = [...o.wp], wk = [...o.wk], wi = [...o.wi], names = o.names.slice(); o.told = new Set(o.told || []);
      for (const [kind, w, name, ...p] of go) { let n = names.indexOf(name); if (n < 0) n = names.push(name) - 1; o.told.add(wn.length); wn.push(p.length / 2); ww.push(w); wk.push(kind); if (wi.length) wi.push(n); for (const v of p) wp.push(v); }
      o.wn = t.wn.constructor.from(wn); o.ww = t.ww.constructor.from(ww); o.wp = t.wp.constructor.from(wp); o.wk = t.wk.constructor.from(wk); if (wi.length) o.wi = Uint16Array.from(wi); o.names = names;
    }
    o.lines = also(d.lines, d.dl); o.steps = also(d.steps, d.ds); o.dirs = d.dirs; if (d.lights) o.lights = d.lights.filter(now).map(([, , x, z, a, arm, back, s, g, t, count, mx = x, mz = z]) => [x / 100, z / 100, a * Math.PI / 180, arm / 100, back / 100, (s | g << 8 | t << 16) >>> 0, !!count, mx / 100, mz / 100]); if (d.stops) o.stops = d.stops.filter(now).map(([, , n, x, z, a, long, wait]) => [n, x / 100, z / 100, a * Math.PI / 180, long / 100, wait]); if (d.rails) o.rails = d.rails.filter(q => q.length < 7 || (q[5] <= year && year <= q[6])).map(q => [q[0], q[1] / 100, q[2] / 100, q[3] / 100, q[4] / 100]); if (d.things) o.things = d.things.filter(q => q.length < 6 || (q[4] <= year && year <= q[5])).map(q => [q[0], q[1] / 100, q[2] / 100, q[3] * Math.PI / 180, (q[6] || 100) / 100]); for (const k of ['quiet', 'bare', 'still']) if (d[k]) o[k] = d[k].map(q => q.map(v => v / 100)); if (d.posts) o.posts = d.posts.map(q => [q[0] / 100, q[1] / 100, ...q.slice(2)]); if (d.cars) o.cars = d.cars.filter(q => q.length < 6 || (q[4] <= year && year <= q[5])).map(([x, z, a, u]) => [x / 100, z / 100, a * Math.PI / 180, u / 1000]); if (d.drops) o.drops = d.drops.map(q => q.map(v => v / 100));
    let a = 0; o.own = 0; for (let k = 0; k < t.hn.length; k++) { const n = t.hn[k]; if (!out.has(k)) { if (k < nh) o.own++; L.hn.push(n); L.hk.push(t.hk[k]); L.hw.push(t.hw[k]); L.hh.push(t.hh[k]); L.h0.push(t.h0[k]); L.hs.push(t.hs[k]); L.hx.push(-1); for (let q = a; q < a + n; q++) { L.hr.push(t.hr[q]); L.hy.push(t.hy[q]); L.hp.push(t.hp[2 * q], t.hp[2 * q + 1]); } } a += n; }
    /** what of a house's side its neighbour hides: up to the lower of the two, where that one is as deep */
    const beside = (h, right) => { let y = 0; for (const q of hs) if (q !== h && q.side === h.side && Math.abs(right ? q.s0 - h.s1 : q.s1 - h.s0) < 4 && q.v0 <= h.v0 + 12 && q.v1 >= h.v1 - 25) y = Math.max(y, Math.min(q.H, h.H) / 100); return Math.floor(y * 4); };
    hs.forEach((h, x) => { const n = h.ring.length >> 1, free = n !== 4, lo = free ? 0 : beside(h, false), hi = free ? 0 : beside(h, true), east = h.side > 0; L.hn.push(n); L.hk.push(0); L.hw.push(0); L.hh.push(h.H); L.h0.push(h.H); L.hs.push(dice(h.ring[0], h.ring[1]) >>> 16); L.hx.push(x); for (let k = 0; k < n; k++) { L.hr.push(k ? SIDE : STREET); L.hy.push(k === 1 ? Math.min(255, east ? hi : lo) : k === 3 ? Math.min(255, east ? lo : hi) : 0); } L.hp.push(...h.ring); });      // (its corners: the right one of its front as one faces it, the left, the left behind, the right behind; a round one has more, and stands free)
    a = 0; for (let k = 0; k < t.fn.length; k++) { const n = t.fn[k]; if (!wout.has(k)) { L.fn.push(n); L.fk.push(t.fk[k]); L.fx.push(-1); L.fp.push(...t.fp.subarray(2 * a, 2 * (a + n))); } a += n; }
    for (const [kind, line] of d.kept) { L.fn.push(line.length / 2); L.fk.push(kind); L.fx.push(-1); L.fp.push(...line); }
    ws.forEach((w, x) => { L.fn.push(w.line.length / 2); L.fk.push(0); L.fx.push(x); L.fp.push(...w.line); });
    for (let k = 0; k < nt; k++) if (!tout.has(k)) { L.tp.push(t.tp[2 * k], t.tp[2 * k + 1]); L.tk.push(t.tk[3 * k], t.tk[3 * k + 1], t.tk[3 * k + 2]); }
    o.limes = []; o.flats = []; o.plains = []; for (const [x, z, kind, h, from, to, lime, flat] of d.trees) if (from <= year && year <= to) { L.tp.push(x, z); L.tk.push(kind, h, dice(x, z) >>> 24); if (lime) (year <= lime ? o.limes : o.plains).push(x + '_' + z); if (flat && year <= flat) o.flats.push(x + '_' + z); }
    for (let k = 0; k < ns; k++) if (!sout.has(k)) { L.sp.push(t.sp[2 * k], t.sp[2 * k + 1]); L.sk.push(t.sk[3 * k], t.sk[3 * k + 1], t.sk[3 * k + 2]); }
    for (const [x, z, kind, a, u, y0, y1] of d.poles || []) { if (y0 && !(y0 <= year && year <= y1)) continue; L.sp.push(x, z); L.sk.push(kind, a, u); }
    for (const [k, C] of Object.entries({ hn: Uint8Array, hk: Uint8Array, hw: Uint8Array, hh: Uint16Array, h0: Uint16Array, hr: Uint8Array, hp: Int16Array, hy: Uint8Array, hs: Uint16Array, hx: Int16Array, fn: Uint8Array, fk: Uint8Array, fp: Int16Array, fx: Int16Array, tp: Int16Array, tk: Uint16Array, sp: Int16Array, sk: Uint8Array })) o[k] = C.from(L[k]);
    return o;
  }

  /* ── the heights round a square, on a net of 2 m: what light has to pass ── */
  /** how high a house stands in the year shown, metres; 0: it was not there yet. The numbers are those of June 2013; an earlier year comes as { low: what is left of the height over
      the ground floor, top: what stood higher is one low hall, keep: [[x, z, r], …] where that does not hold, gone: [[x, z, r], …] what was not built } (places/…/eras.js).
      Near a quarter that knows its years each house has been lowered by a throw of its own (`grew`), and only what was not built is left to say */
  let era = null; const lower = () => !!(era && era.low && !grown_);
  function high(t, k, a) {
    const H = t.hh[k] / 100; if (!era || (t.hx && t.hx[k] >= 0)) return H; const x = t.hp[2 * a] / 100 + t.i * TS, z = t.hp[2 * a + 1] / 100 + t.j * TS, by = ([X, Z, r]) => Math.hypot(x - X, z - Z) < r; if ((era.gone || []).some(by)) return 0; if (!lower() || (era.keep || []).some(by)) return H;
    return H > (era.top || 1e9) ? 7 : H < 5 ? H : Math.max(4, 3.6 + (H - 3.6) * era.low);
  }
  async function ruled(e, y) {
    const low = (e, y) => (e && e.low && !y ? JSON.stringify([e.low, e.top, e.keep]) : ''), every = low(era, grown_) !== low(e, y), out = new Set(), gone = q => ((q && q.gone) || []).map(g => g.join()), was = gone(era), now = gone(e); era = e;
    if (y !== grown_) { grown_ = y; for (const [k, p] of [...raw]) { const t = await p; if (!t) continue; const h = t.hh; grew(t, grown_); if (h !== t.hh && h.some((v, i) => v !== t.hh[i])) { out.add(k); stood.delete(k); } } seenCut = new WeakMap(); }
    for (const g of [...was.filter(a => !now.includes(a)), ...now.filter(a => !was.includes(a))]) { const [x, z, r] = g.split(',').map(Number); for (let i = Math.floor((x - r - 30) / TS); i <= Math.floor((x + r + 30) / TS); i++) for (let j = Math.floor((z - r - 30) / TS); j <= Math.floor((z + r + 30) / TS); j++) out.add(key(i, j)); }
    if (every) plans.clear(); else for (const k of out) { const [i, j] = k.split('_').map(Number); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) plans.delete(key(i + a, j + b)); }
    return { every, of: [...out] };
  }
  /** (what stands on a plot given to a building of its own does not count; `less`: one more plot that is about to be given) */
  function heights(t, near, less = null) {
    const g = new Float32Array(N * N), out = less ? [...plots.filter(q => !q.id || q.id !== less.id), less] : plots;
    const raise = (P, H) => { let z0 = 1e9, z1 = -1e9; const n = P.length >> 1; for (let i = 0; i < n; i++) { z0 = Math.min(z0, P[2 * i + 1]); z1 = Math.max(z1, P[2 * i + 1]); } for (let r = Math.max(0, Math.ceil(z0 - 0.5)); r <= Math.min(N - 1, Math.floor(z1 - 0.5)); r++) { const y = r + 0.5, X = []; for (let i = 0, j = n - 1; i < n; j = i++) { const zi = P[2 * i + 1], zj = P[2 * j + 1]; if ((zi > y) !== (zj > y)) X.push(P[2 * i] + (y - zi) / (zj - zi) * (P[2 * j] - P[2 * i])); } X.sort((p, q) => p - q); for (let i = 0; i + 1 < X.length; i += 2) for (let c = Math.max(0, Math.ceil(X[i] - 0.5)); c <= Math.min(N - 1, Math.floor(X[i + 1] - 0.5)); c++) if (g[r * N + c] < H) g[r * N + c] = H; } };
    for (const q of [ghost, ...plots.map(p => p.tall)]) if (q) q.rows.forEach((row, b) => { const r = Math.floor((q.z + (b + 0.5) * q.cell - t.j * TS + M) / CS); if (r >= 0 && r < N) for (let a = 0; a < row.length; a++) { const H = row.charCodeAt(a) - 65, c = Math.floor((q.x + (a + 0.5) * q.cell - t.i * TS + M) / CS); if (H > 2 && c >= 0 && c < N && g[r * N + c] < H) g[r * N + c] = H; } });
    for (const s of near) {
      const ox = (s.i - t.i) * TS + M, oz = (s.j - t.j) * TS + M; let a = 0;
      for (let k = 0; k < s.hn.length; k++) {
        const n = s.hn[k], P = []; let H = high(s, k, a); if (!H) { a += n; continue; }
        if (out.length || fronts) { const X = [], Z = []; let cx = 0, cz = 0; for (let i = 0; i < n; i++) { X.push(s.hp[2 * (a + i)] / 100); Z.push(s.hp[2 * (a + i) + 1] / 100); cx += X[i] / n; cz += Z[i] / n; } if (out.length && !(s.cut && s.cut[k]) && taken(cx + s.i * TS, cz + s.j * TS, X, Z, s, out)) { a += n; continue; } const as = knownAs(cx + s.i * TS, cz + s.j * TS); if (as) H = highAs(S.kinds[s.hk[k]] || S.kinds[0], as); }
        for (let i = 0; i < n; i++) P.push((s.hp[2 * (a + i)] / 100 + ox) / CS, (s.hp[2 * (a + i) + 1] / 100 + oz) / CS); a += n; raise(P, H);
      }
    }
    for (const Q of quarters.values()) for (const [H, r, b] of Q.masses) if (b[2] > t.i * TS - M && b[0] < (t.i + 1) * TS + M && b[3] > t.j * TS - M && b[1] < (t.j + 1) * TS + M) raise(r.map((v, i) => (v - (i % 2 ? t.j : t.i) * TS + M) / CS), H);
    // (and what the ones who stand there now say they are: { ring, h } each)
    for (const q of out) for (const { ring: R, h: H } of q.solid || []) raise(Array.from(R, (v, i) => (v - (i % 2 ? t.j : t.i) * TS + M) / CS), H);
    return g;
  }
  /* ── light: a fan of rays over those heights; the two suns; the lamps ── */
  const A = 12, DIRS = []; for (let k = 0; k < A; k++) { const a = (k + 0.5) / A * 2 * Math.PI; DIRS.push([Math.cos(a), Math.sin(a)]); }
  const STEPS = [2.5, 4, 6, 9, 13, 18, 25, 34, 46, 62, 84, 112, 146];
  function lighter(g, lamps) {
    const at = (x, z) => { const c = Math.floor((x + M) / CS), r = Math.floor((z + M) / CS); return c < 0 || r < 0 || c >= N || r >= N ? 0 : g[r * N + c]; };
    // the lamps by cells of 25 m: each reaches 25 m
    const LC = 25, L = new Map(); for (const l of lamps) { const k = Math.floor(l[0] / LC) + ',' + Math.floor(l[2] / LC); if (!L.has(k)) L.set(k, []); L.get(k).push(l); }
    /** x, z in the square, y over the ground, the way it faces (0, 0: up) → out: sky, sun, sun, lamps (each 0..1) */
    return (x, y, z, nx, nz, out) => {
      let s = 0, w = 0; const up = nx === 0 && nz === 0;
      for (const [dx, dz] of DIRS) {
        const c = up ? 1 : dx * nx + dz * nz; if (c <= 0.02) continue; let t = 0;
        for (const d of STEPS) { const h = at(x + dx * d, z + dz * d) - y; if (h > t * d) t = h / d; }
        const sin = t / Math.sqrt(1 + t * t); s += up ? 1 - sin * sin : c * (1 - sin); w += up ? 1 : c;
      }
      out[0] = w ? s / w : 0;
      for (let k = 0; k < 2; k++) {
        const [sx, sy, sz] = suns[k], hl = Math.hypot(sx, sz); let v = up ? sy : sx * nx + sz * nz;
        if (v > 0 && hl > 1e-3) { const q = sy / hl; let e = 1; for (let d = 2; d < 150; d += d < 30 ? 2 : 5) { const h = at(x + sx / hl * d, z + sz / hl * d) - (y + q * d); if (h > 0) { e = Math.max(0, 1 - h / 1.5); if (e === 0) break; } } v *= e; }
        out[1 + k] = Math.max(0, v);
      }
      let b = 0; const ci = Math.floor(x / LC), cj = Math.floor(z / LC);
      for (let u = -1; u < 2; u++) for (let v = -1; v < 2; v++) { const c = L.get((ci + u) + ',' + (cj + v)); if (!c) continue; for (const l of c) { const dx = l[0] - x, dy = l[1] - y, dz = l[2] - z, d2 = dx * dx + dy * dy + dz * dz + 1; if (d2 > 800) continue; const d = Math.sqrt(d2), cs = up ? dy / d : (dx * nx + dz * nz) / d + 0.12; if (cs > 0 && dy > 0.3) b += l[3] * cs * Math.min(3.6, (d / dy) ** 2) * 0.62 / d2 * (1 - d2 / 800); } }
      out[3] = Math.min(1, b * 14);
      return out;
    };
  }
  const rnd = s => { let x = (s * 2654435761 ^ 0x9e3779b9) >>> 0 || 1; const f = () => { x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; x >>>= 0; return x / 4294967296; }; f(); f(); return f; };
  const pick = (a, r) => { let s = 0; for (const [, w] of a) s += w; let q = r() * s; for (const [v, w] of a) { q -= w; if (q <= 0) return v; } return a[a.length - 1][0]; };

  /* ── buildings of their own: the city leaves out its own house, trees and poles where one stands (the page says which stand just now) ── */
  let plots = [], late = false;
  /* ── quarters: a piece of the city whose ground is its own (quarter.js, README "A quarter of its own"): what lies there square by square, its trees, its lamps, what of it stands in the light's way. By name, as each is just now ── */
  /* (a quarter counts its own pictures from 16 on; they lie behind those of the city's sheet, `first` of them) */
  let first = 16; const quarters = new Map(), ownPicture = k => (k > 15 ? k - 16 + first : k), groundAt = k => { for (const Q of quarters.values()) if (Q.squares[k]) return Q.squares[k]; return null; };
  /** a tree's crown by its sort (stands.py: KIND): how wide it is to its height, where its middle hangs, how much light it keeps back */
  const CROWN = [[0.62, 0.66, 0.92], [0.52, 0.62, 0.95], [0.52, 0.66, 0.85], [0.5, 0.62, 0.7], [0.75, 0.75, 0.7], [0.42, 0.62, 0.85], [0.26, 0.66, 0.8], [0.55, 0.55, 0.6], [0.55, 0.6, 0.85], [0.3, 0.88, 0.5], [0.6, 0.7, 0.6], [0.8, 0.6, 0.95]]; CROWN[15] = [1.1, 0.56, 0.95]; CROWN[19] = [0.60, 0.70, 0.90]; CROWN[20] = [0.72, 0.71, 0.72];      // (19: a khaya grown up tall in a row; 20: a sấu a hundred years old, thin of leaf)
  /** its true crown, by its sort (data/city/make/trees/trees.py): how far out its farthest twigs reach, and from where on it has leaves, both to its height */
  const REACH = [0.49, 0.41, 0.43, 0.39, 0.71, 0.30, 0.24, 0.50, 0.52, 0.26, 0.51, 0.55, 0.24, 0.36, 0.17, 0.58, 0.48, 0.55, 0.21, 0.32, 0.55], BARE = [0.36, 0.34, 0.34, 0.34, 0.50, 0.28, 0.45, 0.25, 0.30, 0.72, 0.50, 0.28, 0.40, 0.55, 0.16, 0.26, 0.40, 0.45, 0.80, 0.42, 0.42];
  /** A tree before a wall grows as wide as it has room, and is lopped where it does not: how many twelfths its crown is narrower toward that wall than one of its sort that stands free, 0 to 5, from the nearest house that is
      higher than where its leaves begin; and which way the wall stands, in 32nds of a turn. The sorts that spread (LEANS) then throw their boughs out over the roadway, the others stay slender all round. A row of `items.trees`
      carries it on top of the sort: sort + 32 × the twelfths + 256 × the way + 8192 if it leans (trees.js: roomy). → (x, z in the square's metres, sort, height, its throw 0..1) */
  const LEANS = new Set([0, 4, 8, 10, 11, 15, 20]);
  function roomFor(t, near) {
    const C = 8, cells = new Map();
    for (const s of near) {
      const ox = (s.i - t.i) * TS, oz = (s.j - t.j) * TS; let a = 0;
      for (let k = 0; k < s.hn.length; k++) {
        const n = s.hn[k], H = s.hh[k] / 100; if (H > 3) for (let i = 0; i < n; i++) {
          const p = 2 * (a + i), q = 2 * (a + (i + 1) % n), x = s.hp[p] / 100 + ox, z = s.hp[p + 1] / 100 + oz, X = s.hp[q] / 100 + ox, Z = s.hp[q + 1] / 100 + oz; if (Math.max(x, X) < -56 || Math.min(x, X) > TS + 56 || Math.max(z, Z) < -56 || Math.min(z, Z) > TS + 56) continue;
          const e = [x, z, X - x, Z - z, H]; for (let u = Math.floor(Math.min(x, X) / C); u <= Math.floor(Math.max(x, X) / C); u++) for (let v = Math.floor(Math.min(z, Z) / C); v <= Math.floor(Math.max(z, Z) / C); v++) { const c = u * 4096 + v; if (cells.has(c)) cells.get(c).push(e); else cells.set(c, [e]); }
        }
        a += n;
      }
    }
    return (x, z, kind, h, u) => {
      const R = (REACH[kind] || 0.4) * h, y = (BARE[kind] || 0.35) * h, X = Math.floor(x / C), Z = Math.floor(z / C); let w = 1, way = 0;
      for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (const [ax, az, bx, bz, H] of cells.get((X + i) * 4096 + Z + j) || []) {
        const o = Math.min(1, ((H - y) / (h - y) - 0.1) * 2.5); if (o <= 0) continue; const f = Math.max(0, Math.min(1, ((x - ax) * bx + (z - az) * bz) / Math.max(1e-6, bx * bx + bz * bz))), px = ax + bx * f - x, pz = az + bz * f - z, d = Math.hypot(px, pz), v = d < R ? 1 - o * (1 - Math.max(0.55, (d + 0.3) / R)) : 1; if (v < w) { w = v; way = Math.atan2(pz, px); }
      }
      const n = Math.round((1 - w) * 12), m = n ? Math.max(0, Math.min(5, n + Math.floor(u * 7.3 % 1 * 3) - 1)) : 0; return m ? 32 * m + 256 * (Math.round(way / Math.PI * 16 + 32) % 32) + (LEANS.has(kind) ? 8192 : 0) : 0;
    };
  }
  /** the shade of the trees over a square, by the metre: what it takes of the sky, and of the morning's sun (the evening's is so low that all lies in it) */
  function shadeOf(t, near) {
    const sky = new Float32Array(TS * TS).fill(1), sun = new Float32Array(TS * TS).fill(1), [sx, sy, sz] = suns[0] || [0, 1, 0], hl = Math.hypot(sx, sz) || 1, dx = sx / hl, dz = sz / hl, k = hl / Math.max(0.2, sy);
    const room = roomFor(t, near), crown = (x, z, kind, h, q = 0) => {
      const c = CROWN[kind] || CROWN[1], less = (q >> 5 & 7) / 12, on = q & 8192 ? less * 0.35 : less, R0 = c[0] * h * 0.5, r = R0 * (1 - (less + on) / 2), out = R0 * (less - on) / 2, way = (q >> 8 & 31) / 16 * Math.PI, y = c[1] * h; x -= Math.cos(way) * out; z -= Math.sin(way) * out; if (x < -40 || z < -40 || x > TS + 40 || z > TS + 40) return;
      for (const [G, X, Z, long, cut] of [[sky, x, z, 1, c[2] * 0.72], [sun, x - dx * k * y, z - dz * k * y, Math.min(2.2, Math.hypot(1, k * 0.8)), c[2]]]) {      // (its shadow by the low sun: drawn out along its way)
        const R = r * long; for (let v = Math.max(0, Math.floor(Z - R)); v <= Math.min(TS - 1, Math.ceil(Z + R)); v++) for (let u = Math.max(0, Math.floor(X - R)); u <= Math.min(TS - 1, Math.ceil(X + R)); u++) { const ex = u + 0.5 - X, ez = v + 0.5 - Z, a = (ex * dx + ez * dz) / long, b = -ex * dz + ez * dx, d = Math.sqrt(a * a + b * b) / r; if (d < 1) G[v * TS + u] *= 1 - cut * Math.min(1, (1 - d) * 1.7); }
      }
    };
    for (const s of near) { const ox = (s.i - t.i) * TS, oz = (s.j - t.j) * TS; for (let i = 0; i < s.tp.length / 2; i++) { const x = s.tp[2 * i] / 100 + ox, z = s.tp[2 * i + 1] / 100 + oz; if (x > -40 && z > -40 && x < TS + 40 && z < TS + 40 && !within(x + t.i * TS, z + t.j * TS)) crown(x, z, s.tk[3 * i], s.tk[3 * i + 1] / 10, room(x, z, s.tk[3 * i], s.tk[3 * i + 1] / 10, s.tk[3 * i + 2] / 255)); } }
    for (const Q of quarters.values()) for (let i = 0; i < Q.trees.length; i += 5) crown(Q.trees[i] - t.i * TS, Q.trees[i + 1] - t.j * TS, Q.trees[i + 2], Q.trees[i + 3]);
    const out = new Uint8Array(TS * TS * 2); for (let i = 0; i < TS * TS; i++) { out[2 * i] = 255 * (0.16 + 0.84 * sky[i]); out[2 * i + 1] = 255 * sun[i]; } return out;
  }
  /** the ground cut away where a plot brings its own (`ground`): each triangle less the ring's own triangles; what is left of it goes back, its height carried along the cuts. over: only what stands higher than this (`bare`: the raised pavements and their kerbs) */
  function carve(P, A_, I, rings, over = -1e9) {
    const cut = []; for (const r of rings) { const T = earcut(r, null, 2); for (let i = 0; i < T.length; i += 3) { const q = [0, 1, 2].map(k => [r[2 * T[i + k]], r[2 * T[i + k] + 1]]); if ((q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0]) < 0) q.reverse(); const xs = q.map(v => v[0]), zs = q.map(v => v[1]); cut.push({ q, box: [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)] }); } }
    const all = boxOf(rings.flat()), p = P.a, n0 = I.n, out = []; let v = P.n / 3;
    const split = (poly, a, b) => { const side = q => (b[0] - a[0]) * (q[2] - a[1]) - (b[1] - a[1]) * (q[0] - a[0]), inn = [], off = []; for (let i = 0; i < poly.length; i++) { const c = poly[i], d = poly[(i + 1) % poly.length], sc = side(c), sd = side(d); (sc >= 0 ? inn : off).push(c); if ((sc >= 0) !== (sd >= 0)) { const f = sc / (sc - sd), m = [c[0] + (d[0] - c[0]) * f, c[1] + (d[1] - c[1]) * f, c[2] + (d[2] - c[2]) * f]; inn.push(m); off.push(m); } } return [inn, off]; };
    for (let k = 0; k < n0; k += 3) {
      const ia = I.a[k], ib = I.a[k + 1], ic = I.a[k + 2], T = [ia, ib, ic].map(i => [p[3 * i], p[3 * i + 1], p[3 * i + 2]]), x0 = Math.min(T[0][0], T[1][0], T[2][0]), x1 = Math.max(T[0][0], T[1][0], T[2][0]), z0 = Math.min(T[0][2], T[1][2], T[2][2]), z1 = Math.max(T[0][2], T[1][2], T[2][2]);
      if (x1 < all[0] || x0 > all[2] || z1 < all[1] || z0 > all[3] || Math.max(T[0][1], T[1][1], T[2][1]) <= over) { out.push(ia, ib, ic); continue; }
      let left = [T], hit = false; for (const c of cut) { if (x1 <= c.box[0] || x0 >= c.box[2] || z1 <= c.box[1] || z0 >= c.box[3]) continue; const next = []; for (const poly of left) { let rest = poly; const keep = []; for (let e = 0; e < 3 && rest.length > 2; e++) { const [i, o] = split(rest, c.q[e], c.q[(e + 1) % 3]); if (o.length > 2) keep.push(o); rest = i; } if (rest.length > 2) { hit = true; next.push(...keep); } else next.push(poly); } left = next; }
      if (!hit) { out.push(ia, ib, ic); continue; }
      for (const poly of left) { const b = v; for (const q of poly) { P.need(3); P.a[P.n++] = q[0]; P.a[P.n++] = q[1]; P.a[P.n++] = q[2]; A_.need(4); for (let m = 0; m < 4; m++) A_.a[A_.n++] = A_.a[4 * ia + m]; v++; } for (let i = 1; i + 1 < poly.length; i++) out.push(b, b + i, b + i + 1); }
    }
    I.n = 0; I.need(out.length); for (const i of out) I.a[I.n++] = i;
  }
  const inRing = (r, x, z) => { let c = false; for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) { const zi = r[2 * i + 1], zj = r[2 * j + 1]; if ((zi > z) !== (zj > z) && x < r[2 * i] + (z - zi) / (zj - zi) * (r[2 * j] - r[2 * i])) c = !c; } return c; };
  const boxOf = r => { const xs = r.filter((_, i) => i % 2 === 0), zs = r.filter((_, i) => i % 2); return [Math.min(...xs), Math.min(...zs), Math.max(...xs), Math.max(...zs)]; };
  const within = (x, z, all = plots) => all.some(q => x > q.box[0] && x < q.box[2] && z > q.box[1] && z < q.box[3] && inRing(q.ring, x, z));
  /** does a wall run along the edge of one that brings its own ground (and so its own fence): within 5 m of it */
  const beside = (x, z) => plots.some(q => { if (!q.ground || x < q.box[0] - 5 || x > q.box[2] + 5 || z < q.box[1] - 5 || z > q.box[3] + 5) return false; const r = q.ring; for (let i = 0, n = r.length >> 1, j = n - 1; i < n; j = i++) { const ax = r[2 * j], az = r[2 * j + 1], bx = r[2 * i] - ax, bz = r[2 * i + 1] - az, f = Math.max(0, Math.min(1, ((x - ax) * bx + (z - az) * bz) / Math.max(1e-6, bx * bx + bz * bz))); if (Math.hypot(x - ax - bx * f, z - az - bz * f) < 5) return true; } return false; });
  /** does a wall look out on the open ground of one of them (a lake, a garden) within some twenty-five metres */
  const overlooks = (x, z, nx, nz) => plots.some(q => (q.ground || q.open) && x > q.box[0] - 27 && x < q.box[2] + 27 && z > q.box[1] - 27 && z < q.box[3] + 27 && [2, 6, 10, 15, 20, 26].some(d => inRing(q.ring, x + nx * d, z + nz * d)));
  /** is a spot by a quarter's ground, in it or as good as: there one walks everywhere, and sees the houses from sides no street shows */
  const shownRound = (x, z) => plots.some(q => q.open && x > q.box[0] - 45 && x < q.box[2] + 45 && z > q.box[1] - 45 && z < q.box[3] + 45);
  /** does a house lie in one of them: its middle and the points half way to its corners, two in five of them */
  const cleared = (x, z) => plots.some(q => q.open && x > q.box[0] && x < q.box[2] && z > q.box[1] && z < q.box[3] && inRing(q.ring, x, z));      // (a quarter's own: nothing of the city closes the way there)
  const taken = (cx, cz, X, Z, t, all = plots) => { if (!all.some(q => cx > q.box[0] - 40 && cx < q.box[2] + 40 && cz > q.box[1] - 40 && cz < q.box[3] + 40)) return false; let n = within(cx, cz, all) ? 1 : 0; for (let i = 0; i < X.length; i++) if (within((X[i] + t.i * TS + cx) / 2, (Z[i] + t.j * TS + cz) / 2, all)) n++; return n >= 0.4 * (X.length + 1); };

  /* ── houses known one by one, each by the day (a region's fronts.json; README: "Fronts by the day"). Its plots are found by their middle, to half a metre: a list of
     looks, one a stretch of days (-1: as the rules have it), or 0: a neighbour of such a house, whose walls between may come to show ── */
  let fronts = null, stretch = 0, shut = false; const lookOf = new Map();                         // shut: a holiday, on which hardly a shop is open (fronts.shut: which ground floors then have their shutters down, and as which)
  /** undefined: nothing is known of it; null: it stands beside one that is; else what it wears just now */
  function knownAs(cx, cz) {
    const l = fronts ? fronts.plots[Math.round(cx * 2) + ',' + Math.round(cz * 2)] : undefined; if (l === undefined) return undefined; const k = l ? l[stretch] : -1; if (k < 0) return null; const own = shut ? ~k : k; if (lookOf.has(own)) return lookOf.get(own);
    const [up, top, roof, paint, ground, boards, big] = fronts.looks[k].split('/'), no = n => K.mods.findIndex(m => m.n === n), of = (t, c) => no(t[c]), light = i => { const v = parseInt(paint.slice(i, i + 2), 16) / 255; return Math.round(Math.sqrt(v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4) * 255); };
    const q = { up: [...up].map(c => of(fronts.up, c)), top: top ? of(fronts.top, top) : -1, roof: fronts.roof[roof], c: [light(0), light(2), light(4)], ground: [...ground].map((c, i) => of(fronts.ground, shut && fronts.shut.of.includes(c) && (k * 7 + i * 5) % 11 > 0 ? fronts.shut.as[(k + 2 * i) % fronts.shut.as.length] : c)), boards: boards ? boards.split('.').map(Number) : [], big: big ? +big : -1 };
    lookOf.set(own, q); return q;
  }
  /** another stretch of days: the squares whose houses look otherwise then */
  function turned(m) {
    const turn = !!m.shut !== shut, out = new Set(), was = stretch; if (m.n === stretch && !turn) return out; stretch = m.n; shut = !!m.shut;
    for (const [k, l] of Object.entries(fronts.plots)) if (l && (turn || l[was] !== l[stretch])) { const [x, z] = k.split(',').map(v => v / 2); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) out.add(key(Math.floor((x + a * 12) / TS), Math.floor((z + b * 12) / TS))); }
    return out;
  }
  const highAs = (kind, as) => kind.ground + as.up.length * kind.floor + (as.up.length ? kind.top : 0.5);
  /* ── single houses known by themselves (S.fronts, by square: { x, z, at: [{ from, n, c, up, g, t, b, k, st }, …] }, resolve() of the region's rules), as they were on the moment's day ── */
  let day = '';
  const stateOf = f => { let q = null; for (const s of f.at) if (!s.from || !day || s.from <= day) q = s; return q; };
  /** the sort of a pavement, where one is known to have been laid anew (S.laid: { box, own, as, from }; own 0: the city's common one): by where it begins */
  const laidOn = (t, own, at, ty) => { if ((own || ty === 1) && S.laid) { const x = t.gp[at] / 100 + t.i * TS, z = t.gp[at + 1] / 100 + t.j * TS; for (const q of S.laid) if (q.own === own && (!day || q.from <= day) && x > q.box[0] && z > q.box[1] && x < q.box[2] && z < q.box[3]) return q.as; } return own; };
  const tallOf = (kind, n) => (n ? kind.ground + n * kind.floor + kind.top : kind.ground + 0.6);
  /** a square where houses are not as the map has them: some known by themselves, some put in, some left out for a building of its own, some lower in an earlier year (`grew`). { by: house → its state, H: metres every house stands now, side(k, x, z): how high
      the next house stands before that side of house k (0: none does; null: nothing changed near it, the square's own numbers hold) }; null: all is as the map has it */
  function known(t) {
    const F = (S.fronts && S.fronts[key(t.i, t.j)]) || [], left = plots.some(q => q.box[2] > t.i * TS - 40 && q.box[0] < (t.i + 1) * TS + 40 && q.box[3] > t.j * TS - 40 && q.box[1] < (t.j + 1) * TS + 40); if (!F.length && !left && t.own == null && !t.cut && t.hh === t.h0 && !lower() && !(fronts && fronts.near.has(key(t.i, t.j)))) return null; const by = new Map(), H = [], R = [], moved = []; let a = 0;
    for (let k = 0; k < t.hn.length; k++) {
      const n = t.hn[k], a0 = a, cut = !!(t.cut && t.cut[k]), r = [], X = [], Z = []; let cx = 0, cz = 0; for (let i = 0; i < n; i++) { const x = t.hp[2 * (a + i)] / 100, z = t.hp[2 * (a + i) + 1] / 100; X.push(x); Z.push(z); r.push(x, z); cx += x / n; cz += z / n; } a += n; R.push({ r, box: boxOf(r) }); H.push(high(t, k, a0));
      if (left && !cut && taken(cx + t.i * TS, cz + t.j * TS, X, Z, t)) { H[k] = 0; moved.push(R[k].box); continue; } if (k >= t.own || cut || !H[k] || t.hh[k] !== t.h0[k]) moved.push(R[k].box);
      const as = knownAs(cx + t.i * TS, cz + t.j * TS); if (as) { H[k] = highAs(S.kinds[t.hk[k]] || S.kinds[0], as); moved.push(R[k].box); continue; }
      const f = F.find(q => Math.abs(q.x - t.i * TS - cx) < 0.6 && Math.abs(q.z - t.j * TS - cz) < 0.6), q = f && stateOf(f); if (!q) continue; by.set(k, q); if (q.n != null) { H[k] = tallOf(S.kinds[q.k ?? t.hk[k]] || S.kinds[0], q.n); moved.push(R[k].box); }
    }
    const near = b => lower() || moved.some(m => b[0] < m[2] + 12 && b[2] > m[0] - 12 && b[1] < m[3] + 12 && b[3] > m[1] - 12);      // (some way round: the map itself counts on neighbours here and there that it has not)
    return { by, H, clear(k, x, z) { for (let q = 0; q < R.length; q++) if (q !== k && H[q] > 0 && x > R[q].box[0] && x < R[q].box[2] && z > R[q].box[1] && z < R[q].box[3] && inRing(R[q].r, x, z)) return false; return true; }, side(k, x, z) { if (!near(R[k].box)) return null; for (let q = 0; q < R.length; q++) if (q !== k && x > R[q].box[0] && x < R[q].box[2] && z > R[q].box[1] && z < R[q].box[3] && inRing(R[q].r, x, z)) return H[q]; return x > 0 && z > 0 && x < TS && z < TS ? 0 : null; } };      // (nothing there: down to the ground; over the square's edge: the map's word)
  }

  /** the bare side of a house known by itself, where it shows over a lower one or on a yard (q: the wall as laid): raw cement with a caged window and a cooler here and there; or washed with lime, small barred windows one over the other
      (a stair, a bath) and a pipe down its edge; or tin over its upper floors. Its own dice: the houses after it fall as they did */
  function blind(q, F, walls, t, G, fl, fh) {
    const high = q.y1 - q.y0; if (q.w < 2.4 || high < 2.2) return; const d = rnd(dice(Math.round((q.x + t.i * TS) * 10), Math.round((q.z + t.j * TS) * 10)) & 0xffff), kind = d(), W3 = [255, 255, 255];
    if (kind < 0.12 && high > 4 && S.tins) { Object.assign(q, { lay: S.roofs.tin.lay, tile: 2, c: S.tins[Math.floor(d() * S.tins.length)] }); return; }
    if (kind < 0.6 && S.raw && fl) {
      const m = Math.max(1, Math.round(q.w / 4.2)), bw = q.w / m, c = [214, 210, 202], cells = []; q.c = c; walls.splice(walls.indexOf(q), 1);
      for (let e = 0; e < m; e++) { const x = q.x + q.ux * bw * e, z = q.z + q.uz * bw * e; let from = q.y0; for (let f = 0; f < fl; f++) { const b = G + f * fh, go = d() < 0.62, lit = d() < 0.4, flip = d() < 0.5; if (!go || b < q.y0 - 0.02) continue; if (b > from + 0.05) cells.push([e, from, b]); from = b + fh; F.push({ ...q, m: S.raw, x, z, w: bw, y0: b, y1: b + fh, cut: 0, c: W3, cell: cellOf(x + q.ux * bw / 2, z + q.uz * bw / 2), glow: lit ? 150 : 0, flip }); } if (q.y1 > from + 0.05) cells.push([e, from, q.y1]); }
      for (const [e, y0, y1] of cells) walls.push({ ...q, x: q.x + q.ux * bw * e, z: q.z + q.uz * bw * e, w: bw, y0, y1, u0: q.u0 + e * bw / 8 }); return;
    }
    const lime = S.paints.lime; Object.assign(q, { lay: S.roofs.flat.lay, tile: 4, c: lime[Math.floor(d() * lime.length)] }); const m = Math.max(1, Math.floor((q.w - 1) / 4.5));
    for (let k = 0; k < m; k++) { const at = 0.5 + (q.w - 2.1) * (k + 0.15 + 0.7 * d()) / m, often = k ? 0.5 : 0.88; for (let f = 0; f < fl; f++) { const b = G + f * fh + 1.05, go = d() < often, lit = d() < 0.4; if (!go || b < q.y0 + 0.25 || b + 1.6 > q.y1) continue; F.push({ ...q, m: S.hatch, x: q.x + q.ux * at, z: q.z + q.uz * at, w: 1.1, y0: b, y1: b + 1.2, cut: 0, c: W3, glow: lit ? 120 : 0, flat: 1, off: 0.03 }); } }
    if (d() < 0.7) { const at = d() < 0.5 ? 0.22 : q.w - 0.34; walls.push({ ...q, x: q.x + q.ux * at, z: q.z + q.uz * at, w: 0.12, y1: q.y1 - 0.25, off: 0.06, lay: S.steel, tile: 8, c: W3 }); }
  }
  /* ── which part of the kit goes where ── */
  /** where the ground has heights a house stands level, as high as the ground before its door (the higher end of its front), not leaning with the slope; on what falls away under it its walls go on down. up: that height; what of a square has none (a wall along a street) follows the ground */
  const doorstep = (t, X, Z, i) => { const n = X.length, j = (i + 1) % n, ex = X[i] - X[j], ez = Z[i] - Z[j], l = Math.hypot(ex, ez) || 1, nx = -ez / l * 0.45, nz = ex / l * 0.45, x = t.i * TS, z = t.j * TS; return Math.max(...[0.06, 0.5, 0.94].map(f => rise(x + X[j] + ex * f + nx, z + Z[j] + ez * f + nz))); };
  const settle = (o, n, up) => { for (let k = n; k < o.length; k++) if (o[k].up === undefined) o[k].up = up; };
  function footed(t, X, Z, up, c, L, walls, hid) {
    const n = X.length, x = t.i * TS, z = t.j * TS, l0 = [0, 0, 0, 0]; for (let i = 0; i < n; i++) {
      const j = (i + 1) % n, ex = X[i] - X[j], ez = Z[i] - Z[j], len = Math.hypot(ex, ez); if (len < 0.25) continue; const ux = ex / len, uz = ez / len, nx = -uz, nz = ux, a = rise(x + X[j] + nx * 0.25, z + Z[j] + nz * 0.25) - up, b = rise(x + X[i] + nx * 0.25, z + Z[i] + nz * 0.25) - up, m = Math.min(a, b); if (m > (hid && hid(i) ? -0.3 : -0.045)) continue;
      L(X[j] + ex / 2 + nx * 0.9, 0.5, Z[j] + ez / 2 + nz * 0.9, nx, nz, l0); walls.push({ ux, uz, nx, nz, la: l0.map(v => v * 0.82), lb: [...l0], ya: m, yb: 0.2, c, lay: S.plinth ?? S.plain, tile: S.plinth == null ? 8 : 4, x: X[j], z: Z[j], w: len, y0: m - 0.2, y1: 0.03, u0: (Math.abs(X[j] * 3.1 + Z[j] * 1.7)) % 5, up });
    }
  }
  /** the fronts of a square: { P: [{ m, x, z, ux, uz, nx, nz, w, y0, y1, cut, c, la, lb, ya, yb, glow, cell, b }], walls, roofs } — each side from its left end as one stands before it */
  /** how far behind each ground floor its own house ends, the house with these corners: half of it where it is open on the other side too (a room is no deeper than the house it is in, or it would come out on the street behind). From the n0-th on */
  function inner(F, n0, X, Z) {
    const n = X.length; for (let q = n0; q < F.length; q++) {
      const f = F[q]; if (f.y0 > 0.6 || f.flat) continue; let d = 99;
      for (const e of [0.1, 0.5, 0.9]) { const x = f.x + f.ux * f.w * e - f.nx * 0.2, z = f.z + f.uz * f.w * e - f.nz * 0.2; for (let i = 0; i < n; i++) { const j = (i + 1) % n, ax = X[i] - x, az = Z[i] - z, bx = X[j] - X[i], bz = Z[j] - Z[i], D = f.nx * bz - f.nz * bx; if (Math.abs(D) < 1e-6) continue; const s = (bx * az - bz * ax) / D, u = (f.nz * ax - f.nx * az) / D; if (s > 0.2 && u >= 0 && u <= 1) d = Math.min(d, s + 0.2); } }
      if (d < 11) f.deep = F.slice(n0).some(g => g.y0 < 0.6 && !g.flat && g.nx * f.nx + g.nz * f.nz < -0.8) ? d / 2 : d;
    }
  }
  function plan(t, L, near) {
    const F = [], walls = [], roofs = [], shops = [], l0 = [0, 0, 0, 0], l1 = [0, 0, 0, 0], one_ = known(t), high_ = uneven(t); let a = 0;
    said = -1;
    for (let k = 0; k < t.hn.length; k++) {
      const w_ = (one_ && one_.by.get(k)) || null, n = t.hn[k], kind = S.kinds[(w_ && w_.k) ?? t.hk[k]] || S.kinds[0], H0 = one_ ? one_.H[k] : high(t, k, a), r = rnd(t.hs[k] + k * 131 + (t.i + 500) * 7919 + (t.j + 500) * 104729), X = [], Z = [];
      for (let i = 0; i < n; i++) { X.push(t.hp[2 * (a + i)] / 100); Z.push(t.hp[2 * (a + i) + 1] / 100); } const s0 = a; a += n;
      let cx = 0, cz = 0; for (let i = 0; i < n; i++) { cx += X[i] / n; cz += Z[i] / n; }
      if (!H0 || (plots.length && !(t.cut && t.cut[k]) && taken(cx + t.i * TS, cz + t.j * TS, X, Z, t))) continue;
      const w0 = walls.length, r0 = roofs.length; let lift = 0; if (high_) { let i = 0; if (!(t.hx && t.hx[k] >= 0)) { let q = -1; for (let e = 0; e < n; e++) { const role = t.hr[s0 + e], g = role === STREET ? 2 : role === LANE ? 1 : 0; if (g > q) { q = g; i = e; } } if (q < 1) i = -1; } lift = i < 0 ? X.reduce((v, x_, e) => v + rise(t.i * TS + x_, t.j * TS + Z[e]), 0) / n : doorstep(t, X, Z, i); }
      if (t.hx && t.hx[k] >= 0) { const n0 = F.length, h_ = t.by[t.hx[k]]; asWritten(h_, { X, Z, H: t.hh[k] / 100, s0, cx, cz, r, kind: t.hk[k], lift: high_ ? lift : null }, t, L, { F, walls, roofs, shops }); inner(F, n0, X, Z); if (high_) { footed(t, X, Z, lift, h_.c, L, walls); settle(F, n0, lift); settle(walls, w0, lift); settle(roofs, r0, lift); } continue; }
      const n0 = F.length, as = knownAs(cx + t.i * TS, cz + t.j * TS), loose = as !== undefined, H = as ? highAs(kind, as) : Math.min(H0, kind.most || 999);      // (as, w_: the two ways a house may be known by itself; never both)
      const row = kind.row && t.hw.length ? S.rows[(t.streets || [])[t.hw[k]]] || null : null, tall = Math.round((H - kind.ground - kind.top) / kind.floor), here = kind.here && kind.here.find(({ box: q }) => cx + t.i * TS > q[0] && cz + t.j * TS > q[1] && cx + t.i * TS < q[2] && cz + t.j * TS < q[3]), sty = pick((here && here.styles) || (row && row.styles) || (tall < 2 && kind.low) || (tall > 3 && kind.high) || kind.styles, r), st0 = (w_ && S.styles[w_.st]) || S.styles[sty] || S.styles[kind.styles[0][0]], st = as ? { ...st0, roof: [[as.roof, 1]] } : st0, pal = S.paints[st.paint], c0 = pal[Math.floor(r() * pal.length)], c = as ? as.c : w_ && w_.c ? w_.c[0] : c0; let bay = 0, nth = 0;      // (bay: a front of several parts, each its own: w_; nth: the same of as)
      const up = pick(st.up, r), up2 = r() < (st.mix || 0) ? pick(st.up, r) : up, back = pick(st.back || st.up, r), bd = pick(st.back || st.up, r), first = st.first ? pick(st.first, r) : -1, last = st.last ? pick(st.last, r) : -1, G0 = kind.ground, one = H < G0 + 2.2;
      const G = one ? H - Math.min(0.6, H * 0.12) : G0, fl = as ? as.up.length : one ? 0 : Math.max(1, Math.round((H - G - kind.top) / kind.floor)), fh = fl ? (H - G - kind.top) / fl : 0;
      for (let i = 0; i < n; i++) {
        let role = t.hr[s0 + i], y0 = t.hy[s0 + i] / 4; const j = (i + 1) % n, ex = X[i] - X[j], ez = Z[i] - Z[j], len = Math.hypot(ex, ez); if (len < 0.25) continue;
        const ux = ex / len, uz = ez / len, nx = -uz, nz = ux;                                     // (from its left end, corner j, to its right, corner i; outward)
        if (one_ && role < STREET) { const by = one_.side(k, X[j] + ex / 2 + nx * 0.4, Z[j] + ez / 2 + nz * 0.4); if (by != null || loose) { y0 = by || 0; role = SIDE; } }            // (the house next to it is lower or higher than the map has it; over a square's edge nobody knows, there the whole wall stands)
        const y_ = y0, hid_ = role === HID || y0 >= H - 0.3, role_ = role; if (high_ && y0 > 0) { const d = lift - rise(t.i * TS + X[j] + ex / 2 - ez / len * 3, t.j * TS + Z[j] + ez / 2 + ex / len * 3); y0 = Math.max(0, y0 - Math.max(0, d) - 0.25); if (role === HID && d > 0.5) role = SIDE; }      // (the house next to it stands lower on a slope: so much more of this one shows)
        if (role === HID || y0 >= H - 0.3) continue;
        const parts = Math.max(1, Math.round(len / 13)), opens = (role, y0) => role === STREET || role === LANE || kind.around || (role === SIDE && y0 < 0.6 && len > 2.2 && plots.length > 0 && (overlooks(X[j] + ex / 2 + t.i * TS, Z[j] + ez / 2 + t.j * TS, nx, nz) || (len > 4 && one_ && shownRound(X[j] + ex / 2 + t.i * TS, Z[j] + ez / 2 + t.j * TS) && [2, 4.5, 7].every(d => [0.25, 0.75].every(f => one_.clear(k, X[j] + ex * f + nx * d, Z[j] + ez * f + nz * d)))))), open = opens(role, y0);      // (the back of a house that looks out on a lake, a park or the railway has its windows and balconies there; round a quarter so has every side with nothing before it)
        // what shows of it only because the ground falls away there draws lots of its own: the house keeps the face it had on the flat
        const same = !hid_ && (role === role_ && y0 === y_ || open === opens(role_, y_)), own_ = same && y_ < 0.1 ? r : rnd(t.hs[k] + k * 131 + i * 977 + (t.i + 500) * 7919 + (t.j + 500) * 104729 + 13), r_ = same ? r : own_; if (!hid_ && !same) for (let q = 0; q < parts; q++) r();
        for (let q = 0; q < parts; q++) { const r = r_;
          const p0 = q / parts, p1 = (q + 1) / parts, w = len / parts, x = X[j] + ex * p0, z = Z[j] + ez * p0, mx = x + ux * w / 2 + nx * 0.9, mz = z + uz * w / 2 + nz * 0.9, ya = Math.max(y0, 0) + 1.2, yb = Math.max(ya + 0.5, H - 0.5);
          L(mx, ya, mz, nx, nz, l0); L(mx, yb, mz, nx, nz, l1); const la = [...l0], lb = [...l1], o = { ux, uz, nx, nz, la, lb, ya, yb, c };
          if (!open || w < 1.7) { walls.push({ ...o, ...(H < 8 || dice(Math.round(x * 3) + t.i * 600, Math.round(z * 3) + t.j * 600) % 3 === 0 ? { lay: S.paint ?? S.roofs.flat.lay, tile: 4 } : {}), x, z, w, y0, y1: H, u0: r() * 7 }); if (loose) blind(walls[walls.length - 1], F, walls, t, G, fl, fh); if (y0 < 0.1 && w > 4 && fl) for (let f = 0; f < fl; f++) if (own_() < 0.4) { const q_ = { ...o, m: S.hatch, x: x + ux * (0.3 + own_() * (w - 2)), z: z + uz * (0.3 + own_() * (w - 2)) * 0 + uz * 0.3, w: 1.1, y0: G + f * fh + 1, y1: G + f * fh + 2.2, cut: 0, c: [255, 255, 255], glow: own_() < 0.4 ? 120 : 0, flat: 1, off: 0.03 }; if (!loose) F.push(q_); } continue; }
          const m = Math.max(1, Math.round(w / kind.bay)), bw = w / m, front = role === STREET || role === LANE, up_ = front ? up : back, up2_ = front ? up2 : bd;
          for (let e = 0; e < m; e++) {
            const bx = x + ux * bw * e, bz = z + uz * bw * e, cell = cellOf(bx + ux * bw / 2, bz + uz * bw / 2), of = q_ => (q_ ? q_[bay % q_.length] : null), W_ = w_ && front ? { c: of(w_.c), up: of(w_.up), g: of(w_.g), t: of(w_.t) } : null; if (W_) bay++;
            const put = (md, b0, b1, more) => { if (b1 <= y0 + 0.05 || b1 - b0 < 0.05) return; F.push({ ...o, m: md, x: bx, z: bz, w: bw, y0: b0, y1: b1, cut: Math.max(0, (y0 - b0) / (b1 - b0)), cell, glow: 0, ...(W_ && W_.c ? { c: W_.c } : null), flip: !K.mods[md].t.way && ((Math.round(bx * 10) * 31 + Math.round(bz * 10) * 17 + Math.round(b0)) & 1), ...more }); };
            // the ground floor: a shop, a door, a gate; what a board says goes with the shop
            let g = as && front && as.ground.length ? as.ground[nth % as.ground.length] : role === STREET ? pick((row && row.shops) || st.shops, r) : role === LANE ? pick(st.doors, r) : back; if (W_ && W_.g != null) g = W_.g; const shop = K.mods[g].k === 'ground';
            if (!shop && front && !(W_ && W_.g != null) && !(as && as.ground.length)) g = pick(st.doors, r);
            const lit = shop && K.mods[g].t.shut ? 0 : r() < (K.mods[g].t.late ?? 0.62) ? 190 + Math.floor(r() * 65) : 0, own = g; if (late && shop && front && !lit && !K.mods[g].t.shut) g = S.shutters[Math.floor(Math.abs(bx * 7 + bz * 13)) % S.shutters.length]; put(g, 0, G, { glow: lit, b: !K.mods[own].sign || !front ? -1 : as && as.boards.length ? as.boards[nth % as.boards.length] : board(own, w_ && w_.b ? w_ : row, r, !(w_ && w_.b) && brushed(bx, bz)) }); if (shop && front && lit && y0 < 0.1) shops.push(bx, bz, ux, uz, nx, nz, bw, lit / 255); if (front) nth++;
            for (let f = 0; f < fl; f++) { const md = as && front ? as.up[f] : W_ && W_.up ? W_.up[Math.min(f, W_.up.length - 1)] : before(front && f === 0 && first >= 0 ? first : front && f && f === fl - 1 && last >= 0 ? last : st.each ? pick(front || len > 20 ? st.up : st.back, r) : f % 2 ? up2_ : up_, bx, bz), sg = K.mods[md].sign; put(md, G + f * fh, G + (f + 1) * fh, { glow: r() < (K.mods[md].t.late ?? 0.42) ? 90 + Math.floor(r() * 165) : 0, b: !sg || !front ? -1 : as && as.big >= 0 ? as.big : board(md, w_ && w_.b ? w_ : row, r, !(w_ && w_.b) && brushed(bx, bz)) }); }
            let tp = as ? (front ? as.top : -1) : one ? (front && st.top1 ? pick(st.top1, r) : -1) : front ? pick(st.top, r) : -1; if (W_ && W_.t != null) tp = W_.t; if (tp >= 0) put(tp, one ? G : H - kind.top, one ? G + K.mods[tp].h : H - kind.top + K.mods[tp].h, {}); else walls.push({ ...o, x: bx, z: bz, w: bw, y0: Math.max(y0, one ? G : H - kind.top), y1: H, u0: 0 });
          }
        }
      }
      inner(F, n0, X, Z); L(cx, H + 0.5, cz, 0, 0, l0); roofs.push({ X, Z, H, l: [...l0], c, st, r, kind: t.hk[k], top: kind.top, cx, cz }); if (high_) { footed(t, X, Z, lift, c, L, walls, i => t.hr[s0 + i] === HID); settle(F, n0, lift); settle(walls, w0, lift); settle(roofs, r0, lift); }
    }
    /* walls along the street where no house stands: from the left end of each stretch, the street before it; a gate now and then */
    a = 0;
    for (let k = 0; k < t.fn.length; k++) {
      const wr = t.fx && t.fx[k] >= 0 ? t.wy[t.fx[k]] : null, n = t.fn[k], R = wr ? { paint: 'worn', bay: wr.gate ? 5.6 : K.mods[wr.m].w, every: 1e9 } : S.walls[t.fk[k]] || S.walls[0], r = rnd(dice(t.fp[2 * a], t.fp[2 * a + 1]) & 0xffff), pal = S.paints[R.paint], c = wr ? wr.c : pal[Math.floor(r() * pal.length)]; let since = wr ? 0 : r() * R.every; const same = wr ? wr.m : R.parts && !R.each ? pick(R.parts, r) : -1;
      for (let i = 0; i + 1 < n; i++) {
        const x0 = t.fp[2 * (a + i)] / 100, z0 = t.fp[2 * (a + i) + 1] / 100, dx = t.fp[2 * (a + i) + 2] / 100 - x0, dz = t.fp[2 * (a + i) + 3] / 100 - z0, len = Math.hypot(dx, dz); if (len < 0.3) continue;
        const ux = dx / len, uz = dz / len, nx = -uz, nz = ux, m = Math.max(1, Math.round(len / R.bay)), bw = len / m, h = wr && wr.H ? wr.H / 100 : 2.2, mx = x0 + dx / 2 + nx * 0.9, mz = z0 + dz / 2 + nz * 0.9; if (plots.length && (within(x0 + dx / 2 + t.i * TS, z0 + dz / 2 + t.j * TS) || beside(x0 + dx / 2 + t.i * TS, z0 + dz / 2 + t.j * TS))) continue;
        L(mx, 0.4, mz, nx, nz, l0); L(mx, 2, mz, nx, nz, l1); const o = { ux, uz, nx, nz, la: [...l0], lb: [...l1], ya: 0.4, yb: 2, c }, back = { ux: -ux, uz: -uz, nx: -nx, nz: -nz, la: l0.map(v => v * 0.9), lb: l1.map(v => v * 0.95), ya: 0.4, yb: 2, c };
        for (let e = 0; e < m; e++) {
          const bx = x0 + ux * bw * e, bz = z0 + uz * bw * e; since += bw; const gate = R.gates && bw > 2.2 && since > R.every; if (gate) since = 0; const md = gate ? pick(R.gates, r) : R.each ? pick(R.parts, r) : same;
          if (md < 0) { walls.push({ ...o, x: bx, z: bz, w: bw, y0: 0, y1: h, u0: r() * 4 }); walls.push({ ...back, x: bx + ux * bw - nx * 0.15, z: bz + uz * bw - nz * 0.15, w: bw, y0: 0, y1: h, u0: 0 }); continue; }
          const tall = wr && wr.H ? h : K.mods[md].h, foot = wr ? wr.y : 0; F.push({ ...o, m: md, x: bx, z: bz, w: bw, y0: foot, y1: foot + tall, cut: 0, cell: cellOf(bx + ux * bw / 2, bz + uz * bw / 2), glow: 0, b: -1 });
          if (!K.mods[md].t.open) walls.push({ ...back, x: bx + ux * bw - nx * 0.15, z: bz + uz * bw - nz * 0.15, w: bw, y0: 0, y1: wr ? tall : Math.min(h, tall), u0: 0 });
        }
      } a += n;
    }
    // a lean-to, a flight of steps: where the walk before it is not so deep it would stand out on the roadway, and another part takes its place (rules.js: deep)
    if (S.deep) { let tar = null; for (const f of F) { const d = f.y0 < 0.6 && !f.flat ? S.deep[f.m] : null; if (!d) continue; tar = tar || roadsOf(t, near); if ([0.04, 0.5, 0.96].some(e => tar(f.x + f.ux * f.w * e + f.nx * d[0], f.z + f.uz * f.w * e + f.nz * d[0]))) { f.m = d[1]; if (!K.mods[d[1]].sign) f.b = -1; } } }
    return { F, walls, roofs, shops };
  }
  /** a house read off photographs: every bay and every floor of its front as it is written down; round one that stands free (`around`) the same floors on. What a shop's lamps do and which board it hangs out is thrown for, as elsewhere */
  function asWritten(h, { X, Z, H, s0, cx, cz, r, kind, lift }, t, L, { F, walls, roofs, shops }) {
    const l0 = [0, 0, 0, 0], l1 = [0, 0, 0, 0], c = h.c, fl = h.fl, mod = m => K.mods[m], foot = h.foot.length ? h.foot : h.up[0], hip = h.around && h.top >= 0 && /^t_(villa|hip|tile)$/.test(mod(h.top).n) ? PITCH[h.roof] || 0 : 0, top = hip ? 0.35 : h.top < 0 ? 0 : mod(h.top).n === 't_villa' ? 1.4 : mod(h.top).n === 't_flat' ? 0.6 : mod(h.top).t.khu ? mod(h.top).h : 1, G0 = Math.min(4.2, mod(foot[0]).h), one = !fl;
    const G = one ? H - Math.min(0.6, H * 0.12) : Math.max(2.8, Math.min(G0 + Math.max(0, H - top - G0 - fl * 4.3), H - top - fl * 2.75)), fh = fl ? (H - G - top) / fl : 0, floor = f => h.up[Math.min(f, h.up.length - 1)] || foot, plain = foot.every(m => mod(m).k === 'floor' || mod(m).t.inst || mod(m).t.office || mod(m).t.slab || mod(m).t.hall);
    for (let i = 0, N = X.length; i < N; i++) {
      const j = (i + 1) % N, ex = X[i] - X[j], ez = Z[i] - Z[j], len = Math.hypot(ex, ez), by = t.hy[s0 + i] / 4, y0 = lift === null || !by ? by : Math.max(0, by - Math.max(0, lift - rise(t.i * TS + X[j] + ex / 2 - ez / len * 3, t.j * TS + Z[j] + ez / 2 + ex / len * 3)) - 0.25); if (len < 0.25 || y0 >= H - 0.3) continue;
      const mine = y0 < by ? rnd(dice(Math.round((X[j] + t.i * TS) * 10), Math.round((Z[j] + t.j * TS) * 10)) & 0xffff) : r, r_ = by >= H - 0.3 ? mine : r;      // (what shows only because the ground falls away draws lots of its own: the house keeps the face it had on the flat)
      const ux = ex / len, uz = ez / len, nx = -uz, nz = ux, front = i === 0, flank = !front && !h.around && !plain && (h.look >> i - 1 & 1) === 1, open = front || h.around || flank || (h.look >> i - 1 & 1) === 1, wide = flank ? 3.2 : mod(front ? foot[0] : floor(0)[0]).w, n = Math.max(1, Math.round(len / wide)), m = front && foot.length > 1 ? foot.length * Math.max(1, Math.round(len / foot.length / wide)) : n, bw = len / m, ya = Math.max(y0, 0) + 1.2, yb = Math.max(ya + 0.5, H - 0.5);
      for (let e = 0; e < m; e += open ? 1 : m) { const r = r_;
        const w = open ? bw : len, x = X[j] + ux * bw * e, z = Z[j] + uz * bw * e, mx = x + ux * w / 2 + nx * 0.9, mz = z + uz * w / 2 + nz * 0.9; L(mx, ya, mz, nx, nz, l0); L(mx, yb, mz, nx, nz, l1); const o = { ux, uz, nx, nz, la: [...l0], lb: [...l1], ya, yb, c };
        if (!open) {                                                             // (a side without windows: a low house's is painted as its front is; of the tall ones' every other, the rest is raw cement, streaked by the rain)
          const paint = H < 8 || r() < 0.5 ? { lay: S.paint ?? S.roofs.flat.lay, tile: 4 } : {}; for (let q = 0, p = Math.max(1, Math.round(len / 13)); q < p; q++) walls.push({ ...o, ...paint, x: x + ex * q / p, z: z + ez * q / p, w: len / p, y0, y1: H, u0: r() * 7 }); for (let f = 0; f < fl; f++) { const d = G + f * fh + 1 > by ? r : mine; if (len > 4 && G + f * fh + 1 > y0 && d() < 0.5) { const a = 0.3 + d() * (len - 2); F.push({ ...o, m: S.hatch, x: x + ux * a, z: z + uz * a, w: 1.1, y0: G + f * fh + 1, y1: G + f * fh + 2.2, cut: 0, c: [255, 255, 255], glow: d() < 0.4 ? 120 : 0, flat: 1, off: 0.03 }); } } continue; }
        const cell = cellOf(x + ux * w / 2, z + uz * w / 2), at = front && h.side > 0 ? m - 1 - e : e, b = front ? at * foot.length / m | 0 : e;                                             // (a front is written down as the street runs: on its right side that is from the house's right end)
        const put = (md, b0, b1, more) => { if (b1 <= y0 + 0.05 || b1 - b0 < 0.05) return; F.push({ ...o, m: md, x, z, w, y0: b0, y1: b1, cut: Math.max(0, (y0 - b0) / (b1 - b0)), cell, glow: 0, b: -1, flip: !mod(md).t.way && ((Math.round(x * 10) * 31 + Math.round(z * 10) * 17 + Math.round(b0)) & 1), ...more }); };
        if (flank) {                                                              // (at a corner the side on the other street: next to the front the shop goes round it or a shutter hangs there, farther in now and then a door; above, plain windows between bare bays)
          const blank = (b0, b1) => { if (b1 > y0 + 0.05) walls.push({ ...o, lay: S.paint ?? S.roofs.flat.lay, tile: 4, x, z, w, y0: Math.max(y0, b0), y1: b1, u0: r() * 7 }); }, by = i === 1 ? m - 1 - e : e, g = one ? -1 : by === 0 && r() < 0.55 ? foot[h.side > 0 === (i === 1) ? foot.length - 1 : 0] : r() < 0.34 ? S.shutters[Math.floor(r() * S.shutters.length)] : -1, lit = g >= 0 && !mod(g).t.shut && r() < (mod(g).t.late ?? 0.5) && !late ? 190 + Math.floor(r() * 65) : 0;
          if (g < 0) blank(0, G); else put(late && !lit && !mod(g).t.shut ? S.shutters[0] : g, 0, G, { glow: lit }); for (let f = 0; f < fl; f++) { const a = r(), md = a < 0.32 ? -1 : before(a < 0.45 ? floor(f)[e % floor(f).length] : S.flank[Math.floor(r() * S.flank.length)], x, z); if (md < 0) blank(G + f * fh, G + (f + 1) * fh); else put(md, G + f * fh, G + (f + 1) * fh, { glow: r() < 0.42 ? 90 + Math.floor(r() * 165) : 0 }); }
          if (one) blank(0, H); else if (h.top >= 0 && !hip) put(h.top, H - top, H - top + mod(h.top).h, {}); else blank(H - top, H); continue;
        }
        const own_ = front ? null : i === 2 && h.back || h.ends;                      // (what a block's gables and its back are made of, where that is written down)
        let g = before(own_ ? own_[e % own_.length] : front || plain ? foot[b % foot.length] : floor(0)[e % floor(0).length], x, z); const own = g, shop = front && mod(g).k === 'ground' && !!mod(g).t.trade, lit = mod(g).t.shut ? 0 : r() < (mod(g).t.late ?? 0.5) ? 190 + Math.floor(r() * 65) : 0;
        if (late && shop && !lit && !mod(g).t.shut) g = S.shutters[Math.floor(Math.abs(x * 7 + z * 13)) % S.shutters.length]; put(g, 0, G, { glow: lit, b: front && mod(own).sign ? board(own, h.row, r, brushed(x, z)) : -1 }); if (shop && lit) shops.push(x, z, ux, uz, nx, nz, w, lit / 255);
        for (let f = 0; f < fl; f++) { const l = own_ || floor(f), md = before(l[(front ? at : e + f * (own_ ? 5 : 0)) % l.length], x, z); put(md, G + f * fh, G + (f + 1) * fh, { glow: r() < (mod(md).t.late ?? 0.42) ? 90 + Math.floor(r() * 165) : 0, b: front && mod(md).sign ? board(md, h.row, r, brushed(x, z)) : -1 }); }
        if (h.top >= 0 && !hip) put(h.top, one ? G : H - top, (one ? G : H - top) + mod(h.top).h, {}); else walls.push({ ...o, x, z, w, y0: Math.max(y0, one ? G : H - top), y1: H, u0: 0 });
      }
    }
    L(cx, H + 0.5, cz, 0, 0, l0); roofs.push({ X, Z, H, l: [...l0], c, st: { roof: [[h.roof, 1]] }, r, kind, top, cx, cz, hip });
  }
  /** how steep a roof of its own is that has a slope on every side: metres up for each metre in */
  const PITCH = { steep: 0.95, green: 0.9, clay: 0.62, old: 0.62, tin: 0.4, sheet: 0.24, pale: 0.2 };
  /** such a roof on a house of four corners: its eaves 80 cm out, a board along them, the slopes up to a ridge the longer way; each slope with its own share of the sun */
  function hipped(q, o) {
    const { X, Z, H, l, st, r, cx, cz, hip } = o, R = S.roofs[st.roof[0][0]], c = R.c[Math.floor(r() * R.c.length)], d = (a, b) => Math.hypot(X[a] - X[b], Z[a] - Z[b]), W = (d(0, 1) + d(2, 3)) / 2, D = (d(1, 2) + d(0, 3)) / 2, ux = (X[0] - X[1]) / d(0, 1), uz = (Z[0] - Z[1]) / d(0, 1), vx = uz, vz = -ux, out = Math.min(0.8, 0.09 * Math.min(W, D) + 0.06), a = W / 2 + out, b = D / 2 + out, m = Math.min(a, b), up = Math.min(m * hip, 6.5), y = H - 0.06, k = up / m, at = (p, s, h) => [cx + ux * p + vx * s, h, cz + uz * p + vz * s];
    const long = a > b, r0 = long ? at(-(a - b), 0, y + up) : at(0, -(b - a), y + up), r1 = long ? at(a - b, 0, y + up) : at(0, b - a, y + up), E = [at(-a, -b, y), at(a, -b, y), at(a, b, y), at(-a, b, y)], n = Math.hypot(1, k); q.corner.cell = -1;       // (v runs from the back to the front)
    const seen = [1, 2].map(i => l[i] / Math.max(0.05, suns[i - 1][1])), face = (P, nx, nz, w) => { const N = [nx * k / n, 1 / n, nz * k / n], L_ = [l[0] * (0.62 + 0.38 / n), ...[0, 1].map(i => seen[i] * Math.max(0, N[0] * suns[i][0] + N[1] * suns[i][1] + N[2] * suns[i][2])), l[3]], ex = -nz, ez = nx, V = P.map(p => q.corner(...p, ((p[0] - P[0][0]) * ex + (p[2] - P[0][2]) * ez) / R.tile, (p[1] - y) / k * n / R.tile, L_, c, R.lay, ...N, 0)); const f = (i, j, h) => { const A = P[i], B = P[j], C = P[h], w_ = (B[0] - A[0]) * (C[2] - A[2]) - (C[0] - A[0]) * (B[2] - A[2]); if (w_ > 0) q.tri(V[i], V[h], V[j]); else q.tri(V[i], V[j], V[h]); }; f(0, 1, 2); if (P.length > 3) f(0, 2, 3); };
    face(long ? [E[0], E[1], r1, r0] : [E[0], E[1], r0], -vx, -vz); face(long ? [E[2], E[3], r0, r1] : [E[2], E[3], r1], vx, vz); face(long ? [E[1], E[2], r1] : [E[1], E[2], r1, r0], ux, uz); face(long ? [E[3], E[0], r0] : [E[3], E[0], r0, r1], -ux, -uz);
    const dark = [118, 92, 80], under = l.map(v => v * 0.35); for (let i = 0; i < 4; i++) { const A = E[i], B = E[(i + 1) % 4], w = Math.hypot(B[0] - A[0], B[2] - A[2]), ex = (B[0] - A[0]) / w, ez = (B[2] - A[2]) / w, mx = (A[0] + B[0]) / 2 - cx, mz = (A[2] + B[2]) / 2 - cz, g = -ez * mx + ex * mz > 0, P = g ? A : B, sx = g ? ex : -ex, sz = g ? ez : -ez; q.wall({ ux: sx, uz: sz, nx: -sz, nz: sx, la: l, lb: l, ya: y - 0.2, yb: y }, P[0], P[2], w, y - 0.2, y + 0.02, 0, 0, w / 8, 0.03, S.plain, dark); }
    const V = E.map(p => q.corner(p[0], y - 0.2, p[2], p[0] / 8, p[2] / 8, under, dark, S.plain, 0, -1, 0, 0)); const w = (E[1][0] - E[0][0]) * (E[2][2] - E[0][2]) - (E[2][0] - E[0][0]) * (E[1][2] - E[0][2]); if (w > 0) { q.tri(V[0], V[1], V[2]); q.tri(V[0], V[2], V[3]); } else { q.tri(V[0], V[2], V[1]); q.tri(V[0], V[3], V[2]); }
  }
  /** the light that open shops throw out on the walk before them in the evening, by the metre: what a lit opening 2.5 m high gives the ground at each point (fading at the square's own edge, where the next square's shops are not known) */
  function spillOf(sh) {
    const o = new Float32Array(TS * TS), A = 2.5, f = (x, c) => (Math.atan(x / c) - c / Math.hypot(A, c) * Math.atan(x / Math.hypot(A, c))) / (2 * Math.PI);
    for (let i = 0; i < sh.length; i += 8) { const [x, z, ux, uz, nx, nz, w, s] = sh.slice(i, i + 8), cx = x + ux * w / 2 + nx * 3, cz = z + uz * w / 2 + nz * 3, R = w / 2 + 5; for (let r = Math.max(0, Math.floor(cz - R)); r <= Math.min(TS - 1, Math.ceil(cz + R)); r++) for (let c = Math.max(0, Math.floor(cx - R)); c <= Math.min(TS - 1, Math.ceil(cx + R)); c++) { const px = c + 0.5 - x, pz = r + 0.5 - z, d = px * nx + pz * nz, u = px * ux + pz * uz; if (d < -0.6 || d > 9) continue; const D = Math.max(0.35, d); o[r * TS + c] += s * (f(w - 0.2 - u, D) + f(u - 0.2, D)) * Math.max(0, 1 - D / 9); } }
    const b = new Uint8Array(TS * TS); for (let r = 0; r < TS; r++) for (let c = 0; c < TS; c++) b[r * TS + c] = Math.min(255, Math.max(0, o[r * TS + c]) * Math.min(1, (Math.min(r, c, TS - 1 - r, TS - 1 - c)) / 4) * 400); return b;
  }
  let said = -1;                                                                  // (the last board hung: the next door does not hang the same)
  /* The years before 2008. A shop's board was painted by hand before the wide printed sheets came, and few windows had an air conditioner under them. How many fronts are still so: nearly all to 2003, none from 2008 on, by steps, so that not every
     year more builds the whole city anew; which ones: each bay's own throw. A house known by its day keeps its board. What a part of the kit is that is all printed sheet, or has the grey box beside its window, is an older window then (OLDER) */
  const byHand = y => (y <= 2003 ? 0.85 : y <= 2005 ? 0.6 : y <= 2007 ? 0.3 : 0), OLD = { shop: 'xua-shop', kiosk: 'xua-shop', herb: 'xua-shop', glass: 'xua-glass', kinh: 'xua-glass', state: 'xua-glass', work: 'xua-work', tin: 'xua-work', cafe: 'xua-cafe', pho: 'xua-pho', hotel: 'xua-hotel', silk: 'xua-silk', quarter: 'xua-quarter' };
  const OLDER = { u_win: ['v_win', 'u_shut', 'u_small'], u_bare: ['u_small', 'v_win'], u_inox: ['u_iron', 'u_balus'], u_cage2: ['u_cage'], u_deco: ['u_balus'], u_alu: ['u_shut', 'v_win'], u_tile: ['v_win'], u_hotel: ['u_french', 'u_iron'], i_win: ['i_french'] }, SHEETS = ['u_shut', 'v_win', 'u_iron', 'u_small'];
  let hand = 0, older = null; const thrown = (x, z, a, b) => Math.abs(Math.sin(x * a + z * b) * 43758.5453) % 1, brushed = (x, z) => hand > 0 && thrown(x, z, 12.9898, 78.233) < hand;
  /** the part a floor of that bay shows in such a year */
  const before = (m, x, z) => {
    if (!hand || !K.boards.wide['xua-work']) return m; older = older || K.mods.map(q => (OLDER[q.n] || (/^u_board/.test(q.n) ? SHEETS : [])).map(n => K.mods.findIndex(o => o.n === n)).filter(n => n >= 0));
    const l = older[m]; if (!l.length) return m; const d = thrown(x, z, 39.3467, 11.1351); return (/^u_board/.test(K.mods[m].n) ? brushed(x, z) : d < hand * 0.88) ? l[Math.floor(d * 997) % l.length] : m;
  };
  function board(m, row, r, old = false) { if (row && row.boards && row.boards[0] === 'none') return -1; const own = K.mods[m].t.trade, cats = row && row.boards && !row.boards.includes(own) && (own === 'shop' || own === 'glass' || own === 'work') ? row.boards : null, s = K.mods[m].sign, tall = s[3] - s[1] > (s[2] - s[0]) * 0.8, was = old && !tall ? (cats || [own]).flatMap(c => K.boards.wide[OLD[c]] || []) : [], L = tall ? K.boards.tall : was.length ? was : cats ? cats.flatMap(c => K.boards.wide[c] || []) : (K.boards.wide[K.mods[m].t.trade] || K.boards.any); if (!L.length) return -1; let k = Math.floor(r() * L.length); if (L[k] === said) k = (k + 1) % L.length; return (said = L[k]); }

  /* ── arrays that grow ── */
  class Buf { constructor(C, n) { this.C = C; this.a = new C(n); this.n = 0; } need(k) { if (this.n + k > this.a.length) { const b = new this.C(Math.max(this.a.length * 2, this.n + k)); b.set(this.a.subarray(0, this.n)); this.a = b; } } done() { return this.a.slice(0, this.n); } }
  const u8 = v => Math.max(0, Math.min(255, Math.round(v * 255)));
  /** the skin of many quads: position (2 cm steps), picture's place (1/256), light, paint and layer, facing and cell and glow */
  function skin(n, t) {
    const high = !!t && uneven(t), X0 = t ? t.i * TS : 0, Z0 = t ? t.j * TS : 0;
    const P = new Buf(Int16Array, n * 16), U = new Buf(Int16Array, n * 8), L = new Buf(Uint8Array, n * 16), C = new Buf(Uint8Array, n * 16), G = new Buf(Int8Array, n * 16), I = new Buf(Uint32Array, n * 6), J = new Buf(Uint32Array, n * 2); let v = 0, to = I;
    const corner = (x, y, z, u, w, l, c, lay, nx, ny, nz, gl) => { P.need(4); P.a[P.n] = Math.round(x * 50); P.a[P.n + 1] = Math.round((high ? y + (corner.up ?? rise(X0 + x, Z0 + z)) : y) * 50); P.a[P.n + 2] = Math.round(z * 50); P.a[P.n + 3] = gl; P.n += 4; U.need(2); U.a[U.n] = Math.round(u * 256); U.a[U.n + 1] = Math.round(w * 256); U.n += 2; L.need(4); L.a[L.n] = u8(l[0]); L.a[L.n + 1] = u8(l[1]); L.a[L.n + 2] = u8(l[2]); L.a[L.n + 3] = u8(l[3]); L.n += 4; C.need(4); C.a[C.n] = c[0]; C.a[C.n + 1] = c[1]; C.a[C.n + 2] = c[2]; C.a[C.n + 3] = lay; C.n += 4; G.need(4); G.a[G.n] = Math.round(nx * 127); G.a[G.n + 1] = Math.round(ny * 127); G.a[G.n + 2] = Math.round(nz * 127); G.a[G.n + 3] = corner.cell; G.n += 4; return v++; };
    corner.cell = 0; corner.up = undefined;                                   // (up: how high the house it belongs to stands; undefined: it follows the ground)
    const tri = (a, b, c) => { to.need(3); to.a[to.n++] = a; to.a[to.n++] = b; to.a[to.n++] = c; };
    const mix = (o, y) => { const f = Math.max(0, Math.min(1, (y - o.ya) / Math.max(0.1, o.yb - o.ya))); return o.la.map((q, i) => q + (o.lb[i] - q) * f); };
    /** an upright quad: from (x, z) along (ux, uz) by w, y0 … y1; its picture's part u0 v0 u1 v1 */
    const wall = (o, x, z, w, y0, y1, u0, v0, u1, v1, lay, c, off = 0, gl = 0, cell = -1) => { corner.cell = cell; const lo = mix(o, y0), hi = mix(o, y1), X = x + o.nx * off, Z = z + o.nz * off, a = corner(X, y0, Z, u0, v0, lo, c, lay, o.nx, 0, o.nz, gl), b = corner(X + o.ux * w, y0, Z + o.uz * w, u1, v0, lo, c, lay, o.nx, 0, o.nz, gl), d = corner(X + o.ux * w, y1, Z + o.uz * w, u1, v1, hi, c, lay, o.nx, 0, o.nz, gl), e = corner(X, y1, Z, u0, v1, hi, c, lay, o.nx, 0, o.nz, gl); tri(a, b, d); tri(a, d, e); };
    /** small: what comes now is not drawn from far off (its triangles stand last: `main` says how many corners come before them) */
    return { corner, tri, wall, mix, small(on) { to = on ? J : I; }, done: () => { const idx = new Uint32Array(I.n + J.n); idx.set(I.a.subarray(0, I.n)); idx.set(J.a.subarray(0, J.n), I.n); return { pos: P.done(), uv: U.done(), lit: L.done(), col: C.done(), nor: G.done(), idx, main: I.n }; }, get n() { return v; } };
  }
  const WHITE = [255, 255, 255];
  function farOf(t, pl) {
    const q = skin(pl.F.length + pl.walls.length + pl.roofs.length * 6, t);
    for (const w of pl.walls) { q.corner.up = w.up; const k = w.tile || 8, u0 = w.u0, v0 = u0 * 3.7 + w.y0 / k, u1 = u0 + w.w / k, v1 = u0 * 3.7 + w.y1 / k; q.wall(w, w.x, w.z, w.w, w.y0, w.y1, u0, v0, u1, v1, w.lay ?? S.plain, w.c, w.off || 0); }
    for (const f of pl.F) {
      q.corner.up = f.up; const y0 = f.y0 + (f.y1 - f.y0) * f.cut; q.wall(f, f.x, f.z, f.w, y0, f.y1, f.flip ? 1 : 0, f.cut, f.flip ? 0 : 1, 1, f.m, f.c, f.off || 0, f.glow, f.flat ? -1 : f.cell);
      if (f.b >= 0 && f.cut < 0.05) { const q0 = K.mods[f.m].sign, W = K.mods[f.m].w, s = f.flip ? [W - q0[2], q0[1], W - q0[0], q0[3], q0[4]] : q0, Hh = K.mods[f.m].h, kx = f.w / W, ky = (f.y1 - f.y0) / Hh, B = K.boards.cells[f.b]; q.wall(f, f.x + f.ux * s[0] * kx, f.z + f.uz * s[0] * kx, (s[2] - s[0]) * kx, f.y0 + s[1] * ky, f.y0 + s[3] * ky, B[0], B[1], B[2], B[3], S.board, WHITE, s[4] + 0.012, f.glow ? 255 : 40); }
    }
    for (const r of pl.roofs) { q.corner.up = r.up; roof(q, r); q.small(false); }
    return q.done();
  }
  /** a house's roof and what is up there: a sheet on posts, the head of its stair, a tank */
  function roof(q, o) {
    if (o.hip) { hipped(q, o); return; }
    const { X, Z, H, l, st, r, cx, cz } = o, n = X.length, P = []; for (let i = 0; i < n; i++) P.push(X[i], Z[i]); q.corner.cell = -1;
    const T = earcut(P, null, 2), rf = pick(st.roof, r), R = S.roofs[rf], c = R.c[Math.floor(r() * R.c.length)], y = H - (R.sunk || 0), b = []; for (let i = 0; i < n; i++) b.push(q.corner(X[i], y, Z[i], X[i] / R.tile, Z[i] / R.tile, l, c, R.lay, 0, 1, 0, 0));
    for (let i = 0; i < T.length; i += 3) { const p = T[i], s = T[i + 1], u = T[i + 2], w = (X[s] - X[p]) * (Z[u] - Z[p]) - (X[u] - X[p]) * (Z[s] - Z[p]); if (w > 0) q.tri(b[p], b[u], b[s]); else q.tri(b[p], b[s], b[u]); }
    if (!R.over) return; q.small(true);
    // the longest side gives the house its way to lie
    let m = 0, L = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n, d = Math.hypot(X[j] - X[i], Z[j] - Z[i]); if (d > L) { L = d; m = i; } } const j = (m + 1) % n, ax = (X[j] - X[m]) / L, az = (Z[j] - Z[m]) / L, bx = -az, bz = ax; let u0 = 1e9, u1 = -1e9, v0 = 1e9, v1 = -1e9; for (let i = 0; i < n; i++) { const u = X[i] * ax + Z[i] * az, v = X[i] * bx + Z[i] * bz; u0 = Math.min(u0, u); u1 = Math.max(u1, u); v0 = Math.min(v0, v); v1 = Math.max(v1, v); }
    if (u1 - u0 > 30 || v1 - v0 > 16) return;
    const box = (a0, b0, a1, b1, y0, y1, lay, col, top, tc, under) => { const Q = [[a0, b0], [a1, b0], [a1, b1], [a0, b1]].map(([u, v]) => [u * ax + v * bx, u * az + v * bz]); if (!under) for (let i = 0; i < 4; i++) { const [px, pz] = Q[(i + 1) % 4], [sx, sz] = Q[i], w = Math.hypot(sx - px, sz - pz), ux = (sx - px) / w, uz = (sz - pz) / w, o_ = { ux, uz, nx: -uz, nz: ux, la: l.map(v => v * 0.85), lb: l, ya: y0, yb: y1 }; if (o_.nx * (px - (a0 + a1) / 2 * ax - (b0 + b1) / 2 * bx) + o_.nz * (pz - (a0 + a1) / 2 * az - (b0 + b1) / 2 * bz) < 0) { o_.nx *= -1; o_.nz *= -1; q.wall({ ...o_, ux: -ux, uz: -uz }, sx, sz, w, y0, y1, 0, 0, w / 4, (y1 - y0) / 4, lay, col); } else q.wall(o_, px, pz, w, y0, y1, 0, 0, w / 4, (y1 - y0) / 4, lay, col); }
      const e = Q.map(([x, z], i) => q.corner(x, y1 + (under ? (i < 2 ? 0.35 : 0) : 0), z, (i === 1 || i === 2 ? a1 - a0 : 0) / 2, (i > 1 ? b1 - b0 : 0) / 2, l, tc, top, 0, 1, 0, 0)); const w = (Q[1][0] - Q[0][0]) * (Q[2][1] - Q[0][1]) - (Q[2][0] - Q[0][0]) * (Q[1][1] - Q[0][1]); if (w > 0) { q.tri(e[0], e[2], e[1]); q.tri(e[0], e[3], e[2]); } else { q.tri(e[0], e[1], e[2]); q.tri(e[0], e[2], e[3]); } };
    /** a flat piece of so many corners, turned so that it is seen from where nn points */
    const fan = (v, P, nn) => { const [a, b, c] = P, e = [0, 1, 2].map(k => b[k] - a[k]), f = [0, 1, 2].map(k => c[k] - a[k]), out = nn[0] * (e[1] * f[2] - e[2] * f[1]) + nn[1] * (e[2] * f[0] - e[0] * f[2]) + nn[2] * (e[0] * f[1] - e[1] * f[0]) > 0; for (let k = 1; k + 1 < v.length; k++) out ? q.tri(v[0], v[k], v[k + 1]) : q.tri(v[0], v[k + 1], v[k]); };
    /** a water tank on its stand: a drum of steel lying along the house, now and then a black one upright */
    const tank = (a, b, y) => { const up = r() < 0.2, dim = up ? l : l.map(v => v * 0.6), n = 7, R = up ? 0.5 : 0.48, W = up ? 1.35 : 1.7, c = up ? [38, 40, 44] : WHITE, lay = up ? S.plain : S.steel, at = (t, s) => { const u = up ? a + Math.cos(t) * R : a + (s - 0.5) * W, v = b + (up ? Math.sin(t) : Math.cos(t)) * R, h = up ? y + 0.3 + s * W : y + 0.35 + R + Math.sin(t) * R; return [u * ax + v * bx, h, u * az + v * bz]; };
      const out = t => (up ? [Math.cos(t) * ax + Math.sin(t) * bx, 0, Math.cos(t) * az + Math.sin(t) * bz] : [Math.cos(t) * bx, Math.sin(t), Math.cos(t) * bz]);
      for (let k = 0; k < n; k++) { const T = [k, k, k + 1, k + 1].map(v => v / n * 2 * Math.PI), P = T.map((t, i) => at(t, i % 3 ? 1 : 0)); fan(P.map((p, i) => q.corner(...p, i % 3 ? 0.9 : 0, (k + (i >> 1)) / n * 2, dim, c, lay, ...out(T[i]), 0)), P, out((T[0] + T[2]) / 2)); }
      for (const s of up ? [1] : [0, 1]) { const nn = up ? [0, 1, 0] : [(s ? 1 : -1) * ax, 0, (s ? 1 : -1) * az], P = Array.from({ length: n }, (_, k) => at(k / n * 2 * Math.PI, s)); fan(P.map(p => q.corner(...p, 0.5, 0.5, dim, c, lay, ...nn, 0)), P, nn); } };
    const g = r(), du = u1 - u0, dv = v1 - v0, tin = S.tins[Math.floor(r() * S.tins.length)];
    if (g < 0.55 && du > 5 && dv > 2.4) { const s = r() < 0.5, a0 = s ? u0 + 0.15 : u0 + du * 0.42, a1 = s ? u1 - du * 0.42 : u1 - 0.15; box(a0, v0 + 0.1, a1, v1 - 0.1, H, H + 2.5, S.roofs.tin.lay, tin, S.roofs.tin.lay, tin, r() < 0.6); }
    if (g > 0.35 && du > 6 && dv > 2.6) { const a0 = u0 + du * (0.3 + r() * 0.3); box(a0, v0 + 0.12, a0 + 2.6, v1 - 0.12, H, H + 2.5, S.plain, o.c, S.roofs.flat.lay, [220, 216, 208], false); if (r() < 0.6) tank(a0 + 1.25, v0 + dv * 0.4, H + 2.5); }
    else if (r() < 0.5 && du > 4) { const a0 = u0 + du * r() * 0.6; tank(a0 + 1.0, v0 + dv * 0.35, H); }
  }

  /** is a spot of a square on its roadway (its own corners, to the centimetre); near: the squares round it, for a spot beyond its edge: the walk before a house on that edge is theirs */
  function roadsOf(t, near) {
    const beyond = new Map(), over = (x, z) => { const a = Math.floor(x / TS), b = Math.floor(z / TS), k = a * 3 + b; if (!beyond.has(k)) { const o = near.find(q => q.i === t.i + a && q.j === t.j + b); beyond.set(k, o ? roadsOf(o) : null); } const f = beyond.get(k); return !!f && f(x - a * TS, z - b * TS); };
    const mine = groundAt(key(t.i, t.j)), roads = []; if (mine) for (const [ty, , , , , ...rings] of mine) { if (ty !== 0) continue; const R = rings.map(r => Float32Array.from(r, v => v / 100)); let x0 = 1e9, z0 = 1e9, x1 = -1e9, z1 = -1e9; for (const p of R) for (let i = 0; i < p.length; i += 2) { x0 = Math.min(x0, p[i]); x1 = Math.max(x1, p[i]); z0 = Math.min(z0, p[i + 1]); z1 = Math.max(z1, p[i + 1]); } roads.push({ R, x0, z0, x1, z1 }); }
    else { let a = 0, c = 0; for (let k = 0; k < t.gt.length; k += 2) { const ty = t.gt[k] & 15, R = []; let x0 = 1e9, z0 = 1e9, x1 = -1e9, z1 = -1e9; for (let q = 0; q < t.gt[k + 1]; q++) { const n = t.gn[c++]; if (ty === 0) { const P_ = new Float32Array(2 * n); for (let i = 0; i < n; i++) { const x = t.gp[2 * (a + i)] / 100, z = t.gp[2 * (a + i) + 1] / 100; P_[2 * i] = x; P_[2 * i + 1] = z; x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); } R.push(P_); } a += n; } if (R.length) roads.push({ R, x0, z0, x1, z1 }); } }
    return (x, z) => { if (near && (x < 0 || z < 0 || x >= TS || z >= TS)) return over(x, z); for (const o of roads) { if (x < o.x0 || x > o.x1 || z < o.z0 || z > o.z1) continue; let n = false; for (const p of o.R) for (let i = 0, m = p.length, j = m - 2; i < m; j = i, i += 2) if ((p[i + 1] > z) !== (p[j + 1] > z) && x < (p[j] - p[i]) * (z - p[i + 1]) / (p[j + 1] - p[i + 1]) + p[i]) n = !n; if (n) return true; } return false; };
  }

  /** what stands loose before a ground floor (a table with its stools, flowers in buckets), piece by piece: what of a part hangs together, touches no wall and stands low, and what stands over it → { of: which piece a triangle belongs to (-1: none), P: each one's [x0, z0, x1, z1] }, or null */
  const LOOSE = new Map(), ROOM = new Map(), roomOf = m => { if (!ROOM.has(m)) { const [b, c] = K.mods[m].at; let z = 0; for (let i = b; i < b + c; i++) z = Math.min(z, NEAR.pos[3 * i + 2] / 1000); ROOM.set(m, -z); } return ROOM.get(m); };      // (ROOM: how deep the room behind a part is)
  function looseOf(m) {
    if (LOOSE.has(m)) return LOOSE.get(m); const Q = NEAR, [b, c, s, d] = K.mods[m].at, up = new Int32Array(c), had = new Map(), find = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, B = new Map();
    for (let i = 0; i < c; i++) { up[i] = i; const p = 3 * (b + i), k = ((Q.pos[p] + 32768) * 65536 + Q.pos[p + 1] + 32768) * 65536 + Q.pos[p + 2] + 32768, o = had.get(k); if (o === undefined) had.set(k, i); else up[i] = find(o); }
    for (let k = 0; k < d; k += 3) { const u = find(Q.idx[s + k]); up[find(Q.idx[s + k + 1])] = u; up[find(Q.idx[s + k + 2])] = find(u); }
    for (let i = 0; i < c; i++) { const r = find(i), p = 3 * (b + i), x = Q.pos[p] / 1000, y = Q.pos[p + 1] / 1000, z = Q.pos[p + 2] / 1000, o = B.get(r); if (!o) B.set(r, [x, z, x, z, y, y, r]); else { o[0] = Math.min(o[0], x); o[1] = Math.min(o[1], z); o[2] = Math.max(o[2], x); o[3] = Math.max(o[3], z); o[4] = Math.min(o[4], y); o[5] = Math.max(o[5], y); } }
    const L = [...B.values()].filter(o => o[1] > 0.1 && o[4] < 1 && o[5] < 2.6), of_ = L.map((_, i) => i), top = i => { while (of_[i] !== i) i = of_[i]; return i; }; for (let i = 0; i < L.length; i++) for (let j = 0; j < i; j++) if (L[i][0] < L[j][2] + 0.02 && L[j][0] < L[i][2] + 0.02 && L[i][1] < L[j][3] + 0.02 && L[j][1] < L[i][3] + 0.02) of_[top(i)] = top(j);
    const no = new Map(), P = [], at = new Map(); L.forEach((o, i) => { const g = top(i); if (!at.has(g)) { at.set(g, P.length); P.push([o[0], o[1], o[2], o[3]]); } const k = at.get(g), q = P[k]; q[0] = Math.min(q[0], o[0]); q[1] = Math.min(q[1], o[1]); q[2] = Math.max(q[2], o[2]); q[3] = Math.max(q[3], o[3]); no.set(o[6], k); });
    const l = P.length ? { P, of: Int16Array.from({ length: d / 3 }, (_, k) => no.get(find(Q.idx[s + 3 * k])) ?? -1) } : null; LOOSE.set(m, l); return l;
  }

  /* ── the same fronts as they are built: the kit's shapes set in their places ── */
  function nearOf(t, pl, cells, near) {
    const want = new Set(cells), fs = pl.F.filter(f => !f.flat && want.has(f.cell) && f.cut < 0.95 && K.mods[f.m].at); let nv = 0, ni = 0; for (const f of fs) { const a = K.mods[f.m].at; nv += a[1]; ni += a[3]; }
    const pos = new Float32Array(nv * 3), nor = new Int8Array(nv * 4), uv = new Int16Array(nv * 2), luv = new Uint16Array(nv * 2), col = new Uint8Array(nv * 4), lit = new Uint8Array(nv * 4), own = new Uint8Array(nv * 4), idx = new Uint32Array(ni); let v = 0, e = 0; const Q = NEAR;
    const high = uneven(t), X0 = t.i * TS, Z0 = t.j * TS;
    for (const f of fs) {
      const md = K.mods[f.m], [b, c, s, d] = md.at, kx = f.w / md.w, ky = (f.y1 - f.y0) / md.h, dy = Math.max(0.1, f.yb - f.ya), kz = f.deep ? Math.min(1, Math.max(0.12, (f.deep - 0.14) / Math.max(0.1, roomOf(f.m)))) : 1, c0 = [f.c[0] / 255, f.c[1] / 255, f.c[2] / 255];                 // (every colour here is written as the square root of the light it gives back)
      for (let i = 0; i < c; i++) {
        const p = b + i, x = (f.flip ? md.w - Q.pos[3 * p] / 1000 : Q.pos[3 * p] / 1000) * kx, y = f.y0 + Q.pos[3 * p + 1] / 1000 * ky, z0 = Q.pos[3 * p + 2] / 1000, z = z0 < 0 ? z0 * kz : z0, w = v + i, a = f.flip ? -Q.nor[3 * p] : Q.nor[3 * p], n = Q.nor[3 * p + 1], q = Q.nor[3 * p + 2];
        pos[3 * w] = f.x + f.ux * x + f.nx * z; pos[3 * w + 2] = f.z + f.uz * x + f.nz * z; pos[3 * w + 1] = y + GROUND + (high ? f.up ?? rise(X0 + pos[3 * w], Z0 + pos[3 * w + 2]) : 0); nor[4 * w] = Math.round(f.ux * a + f.nx * q); nor[4 * w + 1] = n; nor[4 * w + 2] = Math.round(f.uz * a + f.nz * q); nor[4 * w + 3] = Math.round((f.nx * 0 + 1) * 0);
        uv[2 * w] = Q.uv[2 * p]; uv[2 * w + 1] = Q.uv[2 * p + 1]; luv[2 * w] = Q.luv[2 * p]; luv[2 * w + 1] = Q.luv[2 * p + 1]; const paint = Q.own[4 * p + 2] === 1; for (let m = 0; m < 3; m++) col[4 * w + m] = paint ? Math.round(Q.col[4 * p + m] * c0[m]) : Q.col[4 * p + m]; col[4 * w + 3] = Q.col[4 * p + 3];
        const h = Math.max(0, Math.min(1, (y - f.ya) / dy)); for (let m = 0; m < 4; m++) lit[4 * w + m] = u8(f.la[m] + (f.lb[m] - f.la[m]) * h);
        own[4 * w] = Q.own[4 * p]; own[4 * w + 1] = Q.own[4 * p + 1]; own[4 * w + 2] = Q.own[4 * p + 2]; own[4 * w + 3] = f.glow;
      }
      // (where the walk is narrower than a shop counts on, what it puts out would stand on the roadway: that is left away)
      const l = f.y0 < 0.6 ? looseOf(f.m) : null; let off = null; if (l) l.P.forEach(([x0, z0, x1, z1], p) => { const tar = pl.tar || (pl.tar = roadsOf(t, near)), on = (a, z) => { const x = (f.flip ? md.w - a : a) * kx; return tar(f.x + f.ux * x + f.nx * z, f.z + f.uz * x + f.nz * z); }; if (on(x0, z1) || on(x1, z1) || on(x0, z0) || on(x1, z0)) (off = off || new Set()).add(p); });
      for (let i = 0; i < d; i++) idx[e + i] = off && off.has(l.of[(i / 3) | 0]) ? v : Q.idx[s + (f.flip && i % 3 ? i - 2 * (i % 3) + 3 : i)] + v; v += c; e += d;      // (mirrored: every triangle the other way round)
    }
    return { pos, nor, uv, luv, col, lit, own, idx };
  }

  /* ── the ground ── */
  function groundOf(t, g, L) {
    const S1 = 51, gl = new Uint8Array(S1 * S1 * 4), l0 = [0, 0, 0, 0], hi = (x, z) => g[Math.min(N - 1, Math.floor((z + M) / CS)) * N + Math.min(N - 1, Math.floor((x + M) / CS))], full = new Uint8Array(S1 * S1);
    for (let r = 0; r < S1; r++) for (let c = 0; c < S1; c++) { const x = c * 4, z = r * 4, o = 4 * (r * S1 + c); if (hi(x, z) > 0) continue; full[r * S1 + c] = 1; L(x, 0.1, z, 0, 0, l0); for (const [x0, x1, z0, way, k] of soft) { const d = (z + t.j * TS - z0) / way, X = x + t.i * TS; if (X < x0 || X > x1 || d < -0.5 || d > 1) continue; const f = k + (1 - k) * Math.max(0, d) * Math.max(0, d) * (3 - 2 * Math.max(0, d)); l0[0] *= f; l0[1] *= f; l0[2] *= f; } for (let m = 0; m < 4; m++) gl[o + m] = u8(l0[m]); }
    for (let pass = 0; pass < 6; pass++) { const w = gl.slice(), f0 = full.slice(); for (let r = 0; r < S1; r++) for (let c = 0; c < S1; c++) if (!f0[r * S1 + c]) { const s = [0, 0, 0, 0]; let q = 0; for (let v = -1; v < 2; v++) for (let u = -1; u < 2; u++) { const e = r + v, f = c + u; if (e >= 0 && f >= 0 && e < S1 && f < S1 && f0[e * S1 + f]) { q++; for (let m = 0; m < 4; m++) s[m] += w[4 * (e * S1 + f) + m]; } } if (q) { for (let m = 0; m < 4; m++) gl[4 * (r * S1 + c) + m] = s[m] / q; full[r * S1 + c] = 1; } } }   // (under a house: what its neighbours have)
    const P = new Buf(Float32Array, 9000), A_ = new Buf(Int8Array, 12000), I = new Buf(Uint32Array, 9000); let v = 0;
    const put = (x, y, z, ly, nx, ny, nz) => { P.need(3); P.a[P.n++] = x; P.a[P.n++] = y + GROUND; P.a[P.n++] = z; A_.need(4); A_.a[A_.n++] = Math.round(nx * 127); A_.a[A_.n++] = Math.round(ny * 127); A_.a[A_.n++] = Math.round(nz * 127); A_.a[A_.n++] = ly; return v++; }, tri = (a, b, c) => { I.need(3); I.a[I.n++] = a; I.a[I.n++] = b; I.a[I.n++] = c; };
    // what lies under all: yards and earth
    const mine = groundAt(key(t.i, t.j)), soil = (x, z) => (S.fields && inRing(S.fields, x + t.i * TS, z + t.j * TS) ? 5 : 8), under = soil(TS / 2, TS / 2); let holed = !!mine; if (!holed) { let wet = false, all = 0, pa = 0, ra = 0; for (let k = 0; k < t.gt.length; k += 2) { const ty = t.gt[k] & 15; if (ty === 8) holed = true; if (ty === 4) wet = true; for (let r = 0; r < t.gt[k + 1]; r++) { const n = t.gn[ra++]; let A = 0; for (let i = 0; i < n; i++) { const a = 2 * (pa + i), b = 2 * (pa + (i + 1) % n); A += (t.gp[a] * t.gp[b + 1] - t.gp[b] * t.gp[a + 1]) / 2e4; } all += r ? -Math.abs(A) : Math.abs(A); pa += n; } } if (wet && all > TS * TS - 30) holed = true; }      // (where there is water the square brings its own, with the hole in it; one that is all water brings none, not even where a text has laid something across it: it lay as a field of bare earth in the West Lake, and under the bridges over the river)
    if (!holed) { const q = [put(0, -0.03, 0, under, 0, 1, 0), put(TS, -0.03, 0, under, 0, 1, 0), put(TS, -0.03, TS, under, 0, 1, 0), put(0, -0.03, TS, under, 0, 1, 0)]; tri(q[0], q[2], q[1]); tri(q[0], q[3], q[2]); }
    const rim = (x, z) => x < 0.03 || z < 0.03 || x > TS - 0.03 || z > TS - 0.03, onRim = (x0, z0, x1, z1) => (x0 < 0.03 && x1 < 0.03) || (z0 < 0.03 && z1 < 0.03) || (x0 > TS - 0.03 && x1 > TS - 0.03) || (z0 > TS - 0.03 && z1 > TS - 0.03);
    /** the sheets of water of this square (no canals): where two of them meet there is no bank between them (under a bridge the river is a text's, beside it the map's) */
    const seas = []; if (!mine) for (let k = 0, pa = 0, ra = 0; k < t.gt.length; k += 2) { const ty = t.gt[k] & 15, wet = ty === 4 && !(laidOn(t, t.gt[k] >> 4, 2 * pa, ty) > 0), R = []; for (let r = 0; r < t.gt[k + 1]; r++) { const n = t.gn[ra++]; if (wet) R.push(Array.from({ length: 2 * n }, (_, i) => t.gp[2 * pa + i] / 100)); pa += n; } if (wet) seas.push(R); }
    const sea = (x, z) => seas.some(([o, ...holes]) => inRing(o, x, z) && !holes.some(h => inRing(h, x, z)));
    /** a bank round a sheet of water: a wall of stone down into it and a coping 45 cm wide on it; round a canal of the town (CANAL) both of old cement, a hand wide on top and deeper down */
    const bank = (Q, s0, e, first, foul) => {
      let A = 0; for (let i = s0; i < e; i++) { const j = i + 1 < e ? i + 1 : s0; A += Q[2 * i] * Q[2 * j + 1] - Q[2 * j] * Q[2 * i + 1]; } const sg = (A > 0 ? 1 : -1) * (first ? 1 : -1), n = e - s0, N = [], hi = foul ? 0.07 : 0.15, W = foul ? 0.24 : 0.45, low = foul ? CANAL : RISE[4], pic = foul ? 37 : 9;
      for (let i = 0; i < n; i++) { const a = s0 + i, b = s0 + (i + 1) % n, dx = Q[2 * b] - Q[2 * a], dz = Q[2 * b + 1] - Q[2 * a + 1], l = Math.hypot(dx, dz) || 1; const u = dz / l * sg, w = -dx / l * sg, dry = [[0, 1]]; if (!foul && seas.length > 1 && l > 0.02) { dry.length = 0; const m = Math.max(1, Math.ceil(l)); for (let q = 0, was = false; q < m; q++) { const f = (q + 0.5) / m, on = !sea(Q[2 * a] + dx * f + u * 0.25, Q[2 * a + 1] + dz * f + w * 0.25); if (on && was) dry[dry.length - 1][1] = (q + 1) / m; else if (on) dry.push([q / m, (q + 1) / m]); was = on; } } N.push([u, w, l, onRim(Q[2 * a], Q[2 * a + 1], Q[2 * b], Q[2 * b + 1]) || !dry.length, dry]); }      // (dry: from where to where land lies beside this edge, in shares of it)
      const out = i => { const p = N[(i + n - 1) % n], q = N[i], u = p[3] ? q : p, v_ = q[3] ? p : q; let x = u[0] + v_[0], z = u[1] + v_[1]; const l = Math.hypot(x, z); if (l < 0.3) return [v_[0] * W, v_[1] * W]; x /= l; z /= l; const c = Math.max(0.5, x * v_[0] + z * v_[1]); return [x * W / c, z * W / c]; };
      for (let i = 0; i < n; i++) { const [nx, nz, l, r_, dry] = N[i]; if (r_ || l < 0.02) continue; for (const [f0, f1] of dry) { const a = s0 + i, b = s0 + (i + 1) % n, X = f => Q[2 * a] + (Q[2 * b] - Q[2 * a]) * f, Z = f => Q[2 * a + 1] + (Q[2 * b + 1] - Q[2 * a + 1]) * f, x0 = X(f0), z0 = Z(f0), x1 = X(f1), z1 = Z(f1), [ax, az] = f0 ? [nx * W, nz * W] : out(i), [bx, bz] = f1 < 1 ? [nx * W, nz * W] : out((i + 1) % n), q = (P4, m) => { const c = P4.map(p => put(p[0], p[1], p[2], pic, ...m)); tri(c[0], c[2], c[1]); tri(c[0], c[3], c[2]); tri(c[0], c[1], c[2]); tri(c[0], c[2], c[3]); };
        q([[x0, low, z0], [x1, low, z1], [x1, hi, z1], [x0, hi, z0]], [-nx, 0, -nz]); q([[x0, hi, z0], [x1, hi, z1], [x1 + bx, hi, z1 + bz], [x0 + ax, hi, z0 + az]], [0, 1, 0]); q([[x0 + ax, -0.03, z0 + az], [x1 + bx, -0.03, z1 + bz], [x1 + bx, hi, z1 + bz], [x0 + ax, hi, z0 + az]], [nx, 0, nz]); } }
    };
    /* what a walk has towards the roadway: kerbstones a hand and a half broad, their edge taken off, the dust that gathers on the roadway at their foot, here and there a ramp for the motorbikes, and along the greater streets
       a white line. Each piece's normal says too which way the kerb runs (city.js: the ground's shader, 17 and 18) */
    const tar = roadsOf(t);
    const great = []; { let a = 0; for (let k = 0; k < t.wn.length; k++) { const n = t.wn[k], w = t.ww[k] / 20; if ((t.wk[k] & 3) <= 1 && !(t.wk[k] & 16) && w > 4.2 && !(t.told && t.told.has(k))) for (let i = 0; i + 1 < n; i++) { const x = t.wp[2 * (a + i)] / 100, z = t.wp[2 * (a + i) + 1] / 100, dx = t.wp[2 * (a + i) + 2] / 100 - x, dz = t.wp[2 * (a + i) + 3] / 100 - z, l = Math.hypot(dx, dz); if (l > 0.3) great.push([x, z, dx / l, dz / l, l, w]); } a += n; } }
    /** does this stretch of kerb run along one of the greater streets */
    const main = (x, z, dx, dz) => great.some(([X, Z, ux, uz, l, w]) => { const a = (x - X) * ux + (z - Z) * uz; return a > -1 && a < l + 1 && Math.abs(dx * uz - dz * ux) < 0.12 && Math.abs(Math.abs((x - X) * uz - (z - Z) * ux) - w) < 1.3; });
    const quad = (A, B, C, D, ly, nx, ny, nz) => { const a = put(...A, ly, nx, ny, nz), b = put(...B, ly, nx, ny, nz), c = put(...C, ly, nx, ny, nz), d = put(...D, ly, nx, ny, nz), ex = B[0] - A[0], ey = B[1] - A[1], ez = B[2] - A[2], fx = D[0] - A[0], fy = D[1] - A[1], fz = D[2] - A[2]; if ((ey * fz - ez * fy) * nx + (ez * fx - ex * fz) * ny + (ex * fy - ey * fx) * nz > 0) { tri(a, b, c); tri(a, c, d); } else { tri(a, c, b); tri(a, d, c); } return [a, b, c, d]; };
    function kerb(x0, z0, x1, z1, nx, nz, m0, m1, y) {
      const at = (e, d, h) => (e ? [x1 + m1[0] * d, h, z1 + m1[1] * d] : [x0 + m0[0] * d, h, z0 + m0[1] * d]), top = y + 0.003;
      quad(at(0, -0.27, top), at(1, -0.27, top), at(1, 0.002, top), at(0, 0.002, top), 17, nx * 0.12, 0.99, nz * 0.12); quad(at(0, 0.002, top), at(1, 0.002, top), at(1, 0.035, y - 0.035), at(0, 0.035, y - 0.035), 17, nx * 0.7, 0.71, nz * 0.7); const f = quad(at(0, 0.035, y - 0.035), at(1, 0.035, y - 0.035), at(1, 0.035, -0.02), at(0, 0.035, -0.02), 17, nx, 0, nz); for (const e of [f[2], f[3]]) A_.a[4 * e + 1] = -44;      // (their foot leans to the ground: that says to the shader how low it is) (the stones stand out before the walk by the breadth of their bevel: within it the walk's own bricks showed as a thin line)
      const q = quad(at(0, 0, 0.007), at(1, 0, 0.007), at(1, 1.05, 0.003), at(0, 1.05, 0.003), 18, nx * 0.33, 0.94, nz * 0.33); for (const e of [q[2], q[3]]) { A_.a[4 * e] = 0; A_.a[4 * e + 1] = 127; A_.a[4 * e + 2] = 0; }
      const l = Math.hypot(x1 - x0, z1 - z0), dx = (x1 - x0) / (l || 1), dz = (z1 - z0) / (l || 1); if (l > 0.8 && main((x0 + x1) / 2, (z0 + z1) / 2, dx, dz)) quad(at(0, 0.36, 0.012), at(1, 0.36, 0.012), at(1, 0.47, 0.012), at(0, 0.47, 0.012), 10, 0, 1, 0);
      if (l > 2.2) for (let s = 1.1; s + 1.1 < l; s += 6.5) { const u = dice(Math.round((x0 + dx * s) * 10 + t.i * 2000), Math.round((z0 + dz * s) * 10 + t.j * 2000)); if ((u >>> 5) % 100 > 26) continue; const w = 0.42 + ((u >>> 13) % 40) / 100, c = [x0 + dx * s, z0 + dz * s], d = 0.34 + ((u >>> 20) % 14) / 100, h = y - 0.012, P4 = (e, f, g) => [c[0] + dx * e + nx * f, g, c[1] + dz * e + nz * f], ly = (u >>> 27) % 3 ? 18 : 19; quad(P4(-w, -0.03, h), P4(w, -0.03, h), P4(w * 1.04, d, 0.012), P4(-w * 1.04, d, 0.012), ly, nx * 0.33, 0.94, nz * 0.33); for (const e of [-1, 1]) { const a = put(...P4(e * w, 0, 0), 9, dx * e, 0, dz * e), b = put(...P4(e * w, 0, h), 9, dx * e, 0, dz * e), g = put(...P4(e * w * 1.04, d, 0.004), 9, dx * e, 0, dz * e); tri(a, b, g); tri(a, g, b); } }
    }
    const W = new Uint8Array(400 * 400), polys = [], inn = v => Math.min(TS - 0.004, Math.max(0.004, v));
    /** a piece of ground: its sort, its picture, how high it lies, with a kerb or a bank round it (or neither), its corners ring by ring */
    const sheet = (ty, lay, y, edge, Q, Hh, ends) => {
      const T = earcut(Q, Hh.length ? Hh : null, 2), b = v; for (let i = 0; i < Q.length; i += 2) put(Q[i], y, Q[i + 1], lay, 0, 1, 0);
      for (let i = 0; i < T.length; i += 3) { const p = T[i], q = T[i + 1], s = T[i + 2], w = (Q[2 * q] - Q[2 * p]) * (Q[2 * s + 1] - Q[2 * p + 1]) - (Q[2 * s] - Q[2 * p]) * (Q[2 * q + 1] - Q[2 * p + 1]); if (w > 0) tri(b + p, b + s, b + q); else tri(b + p, b + q, b + s); }
      if (!edge) return;
      if (ty === 4) { let s0 = 0; ends.forEach((e, q) => { bank(Q, s0, e, q === 0, lay === FOUL); s0 = e; }); }
      else if (Math.abs(y) > 0.06) {
        let s0 = 0, first = true;
        for (const e of ends) {
          const n = e - s0, X = i => Q[2 * (s0 + (i + n) % n)], Z = i => Q[2 * (s0 + (i + n) % n) + 1]; let A = 0; for (let i = 0; i < n; i++) A += X(i) * Z(i + 1) - X(i + 1) * Z(i); const sg = (A > 0 ? 1 : -1) * (first ? 1 : -1), N_ = Array.from({ length: n }, (_, i) => { const dx = X(i + 1) - X(i), dz = Z(i + 1) - Z(i), l = Math.hypot(dx, dz) || 1; return [dz / l * sg, -dx / l * sg, l]; });      // (each edge's normal, away from the walk)
          const edge = i => { const x0 = X(i), z0 = Z(i), x1 = X(i + 1), z1 = Z(i + 1); return (x0 === x1 && (x0 === 0 || x0 === TS)) || (z0 === z1 && (z0 === 0 || z0 === TS)); };
          const corner = i => { const p = N_[(i + n - 1) % n], q = N_[i % n], c = p[0] * q[0] + p[1] * q[1]; if (edge((i + n - 1) % n)) return q; if (edge(i % n)) return p; const k = 1 / Math.max(0.35, 1 + c); return [(p[0] + q[0]) * k, (p[1] + q[1]) * k]; };
          // (where the roadway ends beside a walk the stone ends square: at a corner behind which nothing is driven on it ran on as a spike of asphalt over the bare earth)
          const wet = (i, end) => { const k = (i + n) % n, [nx, nz, l] = N_[k]; if (edge(k) || l < 0.02 || ty === 4 || y <= 0) return true; const m = Math.max(1, Math.ceil(l / 4)), f = end ? 1 - 0.5 / m : 0.5 / m; return tar(inn(X(k) + (X(k + 1) - X(k)) * f + nx * 0.3), inn(Z(k) + (Z(k + 1) - Z(k)) * f + nz * 0.3)); };
          for (let i = 0; i < n; i++) {
            const [nx, nz, l] = N_[i]; if (edge(i) || l < 0.02) continue; const x0 = X(i), z0 = Z(i), x1 = X(i + 1), z1 = Z(i + 1), m = Math.max(1, Math.ceil(l / 4)), on = Array.from({ length: m }, (_, k) => ty !== 4 && y > 0 && tar(inn(x0 + (x1 - x0) * (k + 0.5) / m + nx * 0.3), inn(z0 + (z1 - z0) * (k + 0.5) / m + nz * 0.3)));      // (inn: a walk that ends a hand's breadth before the square's own border has its kerb too, though the roadway goes on in the next square)
            for (let k = 0; k < m;) { let q = k; while (q < m && on[q] === on[k]) q++; const a = k / m, b = q / m, xa = x0 + (x1 - x0) * a, za = z0 + (z1 - z0) * a, xb = x0 + (x1 - x0) * b, zb = z0 + (z1 - z0) * b;
              if (on[k]) kerb(xa, za, xb, zb, nx, nz, k || !wet(i - 1, true) ? [nx, nz] : corner(i), q < m || !wet(i + 1, false) ? [nx, nz] : corner(i + 1), y); else { const lo = Math.min(y, -0.03), h1 = Math.max(y, -0.03), c = [put(xa, lo, za, 9, nx, 0, nz), put(xb, lo, zb, 9, nx, 0, nz), put(xb, h1, zb, 9, nx, 0, nz), put(xa, h1, za, 9, nx, 0, nz)]; if ((xb - xa) * nz > (zb - za) * nx) { tri(c[0], c[1], c[2]); tri(c[0], c[2], c[3]); } else { tri(c[0], c[2], c[1]); tri(c[0], c[3], c[2]); } } k = q; }      // (from outside alone: from within nobody sees it, and it was a seventh of all the ground's triangles)
          }
          s0 = e; first = false;
        }
      }
    };
    /** a stone along a step in the ground, the high side to the left as one goes: its top so wide, its face down to the foot, a hand's breadth of it on the high side */
    const coping = (pic, top, wide, foot, face, p) => {
      const n = p.length / 2, X = i => p[2 * i] / 100, Z = i => p[2 * i + 1] / 100, D = [], shut_ = n > 3 && p[0] === p[2 * n - 2] && p[1] === p[2 * n - 1]; for (let i = 0; i + 1 < n; i++) { const dx = X(i + 1) - X(i), dz = Z(i + 1) - Z(i), l = Math.hypot(dx, dz) || 1; D.push([dz / l, -dx / l]); }
      const off = i => { const a = D[i ? i - 1 : shut_ ? n - 2 : 0], b = D[i < n - 1 ? i : shut_ ? 0 : n - 2]; let x = a[0] + b[0], z = a[1] + b[1]; const l = Math.hypot(x, z); if (l < 0.3) return [b[0] * wide / 100, b[1] * wide / 100]; x /= l; z /= l; const c = Math.max(0.5, x * b[0] + z * b[1]); return [x * wide / 100 / c, z * wide / 100 / c]; }, O = Array.from({ length: n }, (_, i) => off(i)), t1 = top / 100, f0 = foot / 100;
      const q = (P4, m, ly) => { const c = P4.map(e => put(e[0], e[1], e[2], ly, ...m)), [a, b, d] = P4, u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], w = [d[0] - a[0], d[1] - a[1], d[2] - a[2]], s = (u[1] * w[2] - u[2] * w[1]) * m[0] + (u[2] * w[0] - u[0] * w[2]) * m[1] + (u[0] * w[1] - u[1] * w[0]) * m[2]; if (s > 0) { tri(c[0], c[1], c[2]); tri(c[0], c[2], c[3]); } else { tri(c[0], c[2], c[1]); tri(c[0], c[3], c[2]); } };
      for (let i = 0; i + 1 < n; i++) { const x0 = X(i), z0 = Z(i), x1 = X(i + 1), z1 = Z(i + 1), [ax, az] = O[i], [bx, bz] = O[i + 1], h = D[i]; if (Math.hypot(x1 - x0, z1 - z0) < 0.02) continue; q([[x0, t1, z0], [x1, t1, z1], [x1 + bx, t1, z1 + bz], [x0 + ax, t1, z0 + az]], [0, 1, 0], pic); q([[x0, f0, z0], [x1, f0, z1], [x1, t1, z1], [x0, t1, z0]], [-h[0], 0, -h[1]], face); q([[x0 + ax, t1 - 0.09, z0 + az], [x1 + bx, t1 - 0.09, z1 + bz], [x1 + bx, t1, z1 + bz], [x0 + ax, t1, z0 + az]], [h[0], 0, h[1]], pic); }
    };
    /** the middle of a piece, by its first ring of n corners */
    const middle = (Q, n) => { let a = 0, x = 0, z = 0; for (let i = 0; i < n; i++) { const j = (i + 1) % n, c = Q[2 * i] * Q[2 * j + 1] - Q[2 * j] * Q[2 * i + 1]; a += c; x += (Q[2 * i] + Q[2 * j]) * c; z += (Q[2 * i + 1] + Q[2 * j + 1]) * c; } return a ? [x / 3 / a, z / 3 / a] : [Q[0], Q[1]]; };
    /** does a lawn meet a roadway somewhere: what divides two roadways, a strip along a kerb */
    const kerbed = (Q, ends) => { let s0 = 0; for (const e of ends) { for (let i = s0; i < e; i++) { const j = i + 1 < e ? i + 1 : s0, x = Q[2 * i], z = Q[2 * i + 1], dx = Q[2 * j] - x, dz = Q[2 * j + 1] - z, l = Math.hypot(dx, dz); if (l < 0.3 || onRim(x, z, x + dx, z + dz)) continue; const m = Math.ceil(l / 4); for (let k = 0; k < m; k++) for (const o of [0.3, -0.3]) if (tar(inn(x + dx * (k + 0.5) / m - dz / l * o), inn(z + dz * (k + 0.5) / m + dx / l * o))) return true; } s0 = e; } return false; };
    if (mine) for (const l of mine) if (l[0] === 9 && l.length === 7 && l[3] > 1) coping(...l.slice(1));
    if (mine) for (const [ty, lay, y, edge, w, ...rings] of mine) { if (ty === 9 && rings.length === 2 && edge > 1) continue; const Q = [], Hh = [], ends = []; for (const r of rings) { if (Q.length) Hh.push(Q.length / 2); for (const v_ of r) Q.push(v_ / 100); ends.push(Q.length / 2); } polys.push([ty, Q, ends, w]); sheet(ty, lay, y / 100, edge, Q, Hh, ends); }
    else for (let k = 0, pa = 0, ra = 0; k < t.gt.length; k += 2) {
      const ty = t.gt[k] & 15, own = laidOn(t, t.gt[k] >> 4, 2 * pa, ty), foul = ty === 4 && own > 0, lay = foul ? FOUL : own ? (own < 5 ? 11 + own : own === 5 ? 6 : 10 + own) : ty, m = t.gt[k + 1], Q = [], Hh = [], ends = []; for (let r = 0; r < m; r++) { if (r) Hh.push(Q.length / 2); const n = t.gn[ra++]; for (let i = 0; i < n; i++) Q.push(t.gp[2 * (pa + i)] / 100, t.gp[2 * (pa + i) + 1] / 100); pa += n; ends.push(Q.length / 2); } const silt = ty === 4 && !foul && S.river && inRing(S.river, Q[0] + t.i * TS, Q[1] + t.j * TS);
      if (ty === 3 && plots.some(q => q.street && inRing(q.street, Q[0] + t.i * TS, Q[1] + t.j * TS))) continue;                                               // (what divides a street that is somebody's own, he brings himself)
      polys.push([ty, Q, ends, ty === 0 || ty === 2 || ty === 7 ? 1 : ty === 1 || ty === 3 || ty === 6 ? 2 : ty === 5 ? 3 : 0]); sheet(ty, silt ? SILT : ty === 8 ? soil(...middle(Q, ends[0])) : lay, foul ? CANAL : ty === 5 && kerbed(Q, ends) ? LAWN : RISE[ty], true, Q, Hh, ends);
    }
    // the lines on the roadway: broken white ones up the middle of the wider streets; none where another street's roadway crosses or runs into this one, one set where two lie on each other, none hard by a kerb
    const LS = [[]]; { let a = 0; for (let k = 0; k < t.wn.length; k++) { const n = t.wn[k], kd = t.wk[k], w = t.ww[k] / 20; if ((kd & 3) < 3 && !(kd & 24)) for (let i = 0; i + 1 < n; i++) { const x0 = t.wp[2 * (a + i)] / 100, z0 = t.wp[2 * (a + i) + 1] / 100, dx = t.wp[2 * (a + i) + 2] / 100 - x0, dz = t.wp[2 * (a + i) + 3] / 100 - z0, l = Math.hypot(dx, dz); if (l > 0.1) LS[0].push([x0, z0, dx / l, dz / l, l, w, k, Math.min(x0, x0 + dx) - w, Math.min(z0, z0 + dz) - w, Math.max(x0, x0 + dx) + w, Math.max(z0, z0 + dz) + w]); } a += n; } }
    /** is a stroke at (x, z) of the way k, half as wide as w, somebody else's: another way that crosses there, or a broader one (or an earlier of the same breadth) that runs the same way there and lies over it */
    const others = (x, z, dx, dz, k, w) => { for (const [ax, az, ux, uz, l, hw, q, bx, bz, ex, ez] of LS[0]) { if (q === k || x < bx || z < bz || x > ex || z > ez) continue; const s = (x - ax) * ux + (z - az) * uz, v = Math.abs((z - az) * ux - (x - ax) * uz); if (s < 0 || s > l) continue; const bent = Math.abs(dx * uz - dz * ux); if (bent > 0.3 ? v < hw - 0.5 : v < hw - 0.2 && (hw > w + 0.05 || (hw > w - 0.05 && q < k))) return true; } return false; };
    { let a = 0; for (let k = 0; k < t.wn.length; k++) { const n = t.wn[k], kd = t.wk[k], w = t.ww[k] / 20; if ((kd & 3) <= 1 && !(kd & 16) && w > 3.4 && !(t.told && t.told.has(k))) { let s = 0; const rows = []; for (let i = 0; i + 1 < n; i++) { const x0 = t.wp[2 * (a + i)] / 100, z0 = t.wp[2 * (a + i) + 1] / 100, x1 = t.wp[2 * (a + i) + 2] / 100, z1 = t.wp[2 * (a + i) + 3] / 100, l = Math.hypot(x1 - x0, z1 - z0); if (l < 0.1) continue; if (mine && cleared((x0 + x1) / 2 + t.i * TS, (z0 + z1) / 2 + t.j * TS)) { s += l; continue; } const dx = (x1 - x0) / l, dz = (z1 - z0) / l, lanes = kd & 4 ? Math.max(1, Math.round(w * 2 / 3.6)) : 2; for (let u = Math.ceil(s / 6) * 6 - s; u + 2.4 < l; u += 6) for (let q = 1; q < lanes; q++) { const o = (q / lanes - 0.5) * 2 * w, cx = x0 + dx * u - dz * o, cz = z0 + dz * u + dx * o; (rows[q] || (rows[q] = [])).push([cx, cz, dx, dz, ![0, 1.2, 2.4].some(e => others(cx + dx * e, cz + dz * e, dx, dz, k, w)) && [0, 2.4].every(e => [-1.1, 1.1].every(b => tar(cx + dx * e - dz * b, cz + dz * e + dx * b)))]); } s += l; }
        // (one or two strokes left over between two streets that cross are no line: they lay about in the middle of junctions)
        const rim = v => v < 9 || v > TS - 9; for (const L of rows) if (L) for (let i = 0; i < L.length; i++) { if (!L[i][4]) continue; let e = i; while (e + 1 < L.length && L[e + 1][4]) e++; const few = e - i < 2 && !L.slice(i, e + 1).some(q => rim(q[0]) || rim(q[1])); if (!few) for (const [cx, cz, dx, dz] of L.slice(i, e + 1)) { const h = 0.075, c = [put(cx - dz * h, 0.012, cz + dx * h, 10, 0, 1, 0), put(cx + dz * h, 0.012, cz - dx * h, 10, 0, 1, 0), put(cx + dx * 2.4 + dz * h, 0.012, cz + dz * 2.4 - dx * h, 10, 0, 1, 0), put(cx + dx * 2.4 - dz * h, 0.012, cz + dz * 2.4 + dx * h, 10, 0, 1, 0)]; tri(c[0], c[2], c[1]); tri(c[0], c[3], c[2]); tri(c[0], c[1], c[2]); tri(c[0], c[2], c[3]); } i = e; } } a += n; } }
    // (and where they were measured: [broken, how wide, how far along it begins, corners …], centimetres)
    for (const [broken, wide, from, ...p] of t.lines || []) { let s = from / 100; const h = wide / 200, y = broken === 2 ? 0.139 : 0.012, on = broken === 2 ? 21 : 10, tip = broken === 3 ? 0.3 : 0;      // (2: ochre tiles let into a walk; 3: yellow paint, which its normal says by leaning: city.js)
      for (let i = 0; i + 3 < p.length; i += 2) { const x0 = p[i] / 100, z0 = p[i + 1] / 100, dx = p[i + 2] / 100 - x0, dz = p[i + 3] / 100 - z0, l = Math.hypot(dx, dz); if (l < 0.02) continue; const ux = dx / l, uz = dz / l, bar = (a, b) => { if (b - a > 0.03) quad([x0 + ux * a - uz * h, y, z0 + uz * a + ux * h], [x0 + ux * b - uz * h, y, z0 + uz * b + ux * h], [x0 + ux * b + uz * h, y, z0 + uz * b - ux * h], [x0 + ux * a + uz * h, y, z0 + uz * a - ux * h], on, tip, Math.sqrt(1 - tip * tip), 0); }; if (broken !== 1) bar(0, l); else for (let k = Math.floor(s / 6); k * 6 < s + l; k++) bar(Math.max(0, k * 6 - s), Math.min(l, k * 6 + 2 - s)); s += l; } }
    // the roadway mended: darker squares, and long strips where a cable or a pipe was laid
    { let a = 0; for (let k = 0; k < t.wn.length; k++) { const n = t.wn[k], w = t.ww[k] / 20; if ((t.wk[k] & 3) <= 2 && !(t.wk[k] & 16) && w > 2.4 && !(t.wk[k] & 8 && t.told && t.told.has(k))) for (let i = 0; i + 1 < n; i++) { const x0 = t.wp[2 * (a + i)] / 100, z0 = t.wp[2 * (a + i) + 1] / 100, dx = t.wp[2 * (a + i) + 2] / 100 - x0, dz = t.wp[2 * (a + i) + 3] / 100 - z0, l = Math.hypot(dx, dz); if (l < 3) continue; const ux = dx / l, uz = dz / l; for (let s = 2; s < l - 2; s += 9) { const u = dice(Math.round((x0 + ux * s) * 10 + t.i * 2000 + 7), Math.round((z0 + uz * s) * 10 + t.j * 2000 + 3)); if ((u >>> 4) % 100 > 34) continue; const long = (u >>> 11) % 7 === 0, ha = Math.min(l - s, s, long ? 4 + (u >>> 14) % 5 : 0.4 + ((u >>> 14) % 80) / 100), hb = long ? 0.28 : 0.35 + ((u >>> 21) % 50) / 100, v = (((u >>> 7) % 200) / 100 - 1) * (w - hb - 0.7), cx = x0 + ux * s - uz * v, cz = z0 + uz * s + ux * v; if (![-1, 0, 1].every(e => tar(cx + ux * ha * e, cz + uz * ha * e))) continue; const c = (e, f) => [cx + ux * ha * e - uz * hb * f, 0.0045, cz + uz * ha * e + ux * hb * f]; quad(c(-1, -1), c(1, -1), c(1, 1), c(-1, 1), 19, 0, 1, 0); } } a += n; } }
    /* where one may walk: the net of half metres, ground first, then what stands on it */
    const fill = (Q, ends, val, to = W) => { let z0 = 1e9, z1 = -1e9; for (let i = 1; i < Q.length; i += 2) { z0 = Math.min(z0, Q[i]); z1 = Math.max(z1, Q[i]); } for (let r = Math.max(0, Math.floor(z0 * 2)); r <= Math.min(399, Math.ceil(z1 * 2)); r++) { const y = (r + 0.5) / 2, X = []; let s0 = 0; for (const e of ends) { for (let i = s0; i < e; i++) { const j = i + 1 < e ? i + 1 : s0, a = Q[2 * i + 1], b = Q[2 * j + 1]; if ((a > y) !== (b > y)) X.push(Q[2 * i] + (y - a) / (b - a) * (Q[2 * j] - Q[2 * i])); } s0 = e; } X.sort((p, q) => p - q); for (let i = 0; i + 1 < X.length; i += 2) for (let c = Math.max(0, Math.ceil(X[i] * 2 - 0.5)); c <= Math.min(399, Math.floor(X[i + 1] * 2 - 0.5)); c++) to[r * 400 + c] = val; } };
    for (const u of [1, 2, 3]) for (const [, Q, ends, w] of polys) if (w === u) fill(Q, ends, u);
    for (let r = 1; r < 399; r++) for (let c = 1; c < 399; c++) { const k = r * 400 + c; if (!W[k] && ((W[k - 1] === 1 && W[k + 1] === 1) || (W[k - 400] === 1 && W[k + 400] === 1))) W[k] = 1; }      // (a pinhole in the seam of two pieces of roadway is roadway)
    { let a = 0; const B = new Uint8Array(400 * 400), W0 = W.slice(); for (let k = 0; k < t.hn.length; k++) { const n = t.hn[k], Q = []; if (!high(t, k, a)) { a += n; continue; } let cx = 0, cz = 0; for (let i = 0; i < n; i++) { Q.push(t.hp[2 * (a + i)] / 100, t.hp[2 * (a + i) + 1] / 100); cx += Q[2 * i] / n; cz += Q[2 * i + 1] / n; } a += n; if (plots.length && cleared(cx + t.i * TS, cz + t.j * TS)) continue; fill(Q, [n], 9); } for (let i = 0; i < 160000; i++) if (W[i] === 9) { B[i] = 1; W[i] = W0[i]; } for (let r = 0; r < 400; r++) for (let c = 0; c < 400; c++) if (B[r * 400 + c]) { W[r * 400 + c] = 0; if (c) W[r * 400 + c - 1] = 0; if (c < 399) W[r * 400 + c + 1] = 0; if (r) W[r * 400 - 400 + c] = 0; if (r < 399) W[r * 400 + 400 + c] = 0; } }
    const shut = (p, n, d) => { for (let i = 0; i < n; i++) { if (plots.length && cleared(p[2 * i] / 100 + t.i * TS, p[2 * i + 1] / 100 + t.j * TS)) continue; const c = Math.floor(p[2 * i] / 50), r = Math.floor(p[2 * i + 1] / 50); for (let v_ = -d; v_ <= d; v_++) for (let u = -d; u <= d; u++) if (r + v_ >= 0 && c + u >= 0 && r + v_ < 400 && c + u < 400 && Math.abs(u) + Math.abs(v_) <= d) W[(r + v_) * 400 + c + u] = 0; } };
    { let a = 0; for (let k = 0; k < t.fn.length; k++) { const n = t.fn[k]; for (let i = 0; i + 1 < n; i++) { const x0 = t.fp[2 * (a + i)] / 100, z0 = t.fp[2 * (a + i) + 1] / 100, dx = t.fp[2 * (a + i) + 2] / 100 - x0, dz = t.fp[2 * (a + i) + 3] / 100 - z0, m = Math.max(1, Math.ceil(Math.hypot(dx, dz) * 4)); if (plots.length && (within(x0 + dx / 2 + t.i * TS, z0 + dz / 2 + t.j * TS) || beside(x0 + dx / 2 + t.i * TS, z0 + dz / 2 + t.j * TS))) continue; for (let q = 0; q <= m; q++) { const c = Math.floor((x0 + dx * q / m) * 2), r = Math.floor((z0 + dz * q / m) * 2); if (c >= 0 && r >= 0 && c < 400 && r < 400 && !(plots.length && cleared(x0 + dx * q / m + t.i * TS, z0 + dz * q / m + t.j * TS))) W[r * 400 + c] = 0; } } a += n; } }                       // (the walls)
    shut(t.tp, t.tp.length / 2, 1); shut(t.sp, t.sp.length / 2, 0);
    // a quarter's own: a line of so much to either side (a fence), a piece that is closed (a house), one that is open again (a bridge over water), the foot of a tree
    for (const Q of quarters.values()) {
      const ox = t.i * TS, oz = t.j * TS, spot = (x, z, r, u) => { for (let v_ = Math.max(0, Math.ceil((z - r) * 2 - 0.5)); v_ <= Math.min(399, Math.floor((z + r) * 2 - 0.5)); v_++) for (let c = Math.max(0, Math.ceil((x - r) * 2 - 0.5)); c <= Math.min(399, Math.floor((x + r) * 2 - 0.5)); c++) if (Math.hypot((c + 0.5) / 2 - x, (v_ + 0.5) / 2 - z) <= r) W[v_ * 400 + c] = u; };
      for (const u of [1, 2, 0]) for (const [kind, wide, p] of Q.net) {      // (0 a line, 1 a piece closed, 2 a piece open)
        if (kind !== u) continue; if (kind) { const R = p.map((v_, i) => v_ - (i % 2 ? oz : ox)); fill(R, [R.length / 2], kind === 2 ? 2 : 0); continue; }
        for (let i = 0; i + 3 < p.length; i += 2) { const x0 = p[i] - ox, z0 = p[i + 1] - oz, dx = p[i + 2] - p[i], dz = p[i + 3] - p[i + 1]; if (Math.max(x0, x0 + dx) < -2 || Math.max(z0, z0 + dz) < -2 || Math.min(x0, x0 + dx) > TS + 2 || Math.min(z0, z0 + dz) > TS + 2) continue; const m = Math.max(1, Math.ceil(Math.hypot(dx, dz) * 3)); for (let q = 0; q <= m; q++) spot(x0 + dx * q / m, z0 + dz * q / m, Math.max(0.36, wide), 0); }
      }
      for (let i = 0; i < Q.trees.length; i += 5) { const x = Q.trees[i] - ox, z = Q.trees[i + 1] - oz; if (x > -1 && z > -1 && x < TS + 1 && z < TS + 1) spot(x, z, 0.36 + (Q.trees[i + 3] > 12 ? 0.25 : 0), 0); }
    }
    for (const q of plots) for (const R of q.shut || []) fill(R.map((v, i) => v - (i % 2 ? t.j : t.i) * TS), [R.length / 2], 0);                             // (where one of the buildings of their own has closed the city's ground)
    const here = q => q.box[2] > t.i * TS && q.box[0] < (t.i + 1) * TS && q.box[3] > t.j * TS && q.box[1] < (t.j + 1) * TS, of_ = f => plots.filter(q => f(q) && here(q)).map(q => q.ring.map((v_, i) => v_ - (i % 2 ? t.j : t.i) * TS)), all_ = of_(q => q.ground), low_ = of_(q => q.bare && !q.ground), own = [...all_, ...low_];
    // a plot whose streets are its own too, walks and roadway (`own`): none of the city's ground is drawn there, and where one may walk is the plot's to say. road: the net as it was, by which the traffic still goes over it
    let hole = null, road = null; for (const q of plots) if (q.own && here(q)) { road = road || W.slice(); hole = hole || new Uint8Array(400 * 400); fill(q.ring.map((v, i) => v - (i % 2 ? t.j : t.i) * TS), [q.ring.length / 2], q.dark ? 254 : 255, hole); }
    if (hole) for (let i = 0; i < 160000; i++) if (hole[i]) W[i] = 0;
    if (all_.length) carve(P, A_, I, all_); if (low_.length) carve(P, A_, I, low_, GROUND + 0.06);
    if (own.length) { for (let r = 0; r < 400; r++) for (let c = 0; c < 400; c++) if (W[r * 400 + c] && own.some(q => inRing(q, (c + 0.5) / 2, (r + 0.5) / 2))) W[r * 400 + c] = 0; }
    return { ...settled({ pos: P.done(), nor: A_.done(), idx: I.done() }, t), light: gl, S: S1, walk: W, hole, road };
  }
  /* what is laid in a pattern lies the way its street runs: each piece says so by its normal, which leans that way (city.js: the ground's shader) */
  const LAID = new Set([16, 20, 21, 24, 25, 26, 27, 28, 29, 31, 34, 35, 36, 40, 44]), LEAN = 0.5;
  /** a square's ground as it is seen: cut into cells and lifted where the ground has heights of its own, what is laid in a pattern turned the way of its street; and the walls and stairs where it falls from one level to another (t.steps) */
  function settled(o, t) {
    const high = uneven(t), wall = high && walled(t), dirs = t.dirs || []; if (!high && !dirs.length) return o; const X = t.i * TS, Z = t.j * TS, P = new Buf(Float32Array, o.pos.length * 3), A = new Buf(Int8Array, o.nor.length * 3), I = new Buf(Uint32Array, o.idx.length * 3); let v = 0;
    const put = (x, y, z, a, b, c, l) => { const x_ = Math.fround(x), y_ = Math.fround(y), z_ = Math.fround(z); for (let k = v - 1; k >= 0 && k > v - 13; k--) if (P.a[3 * k] === x_ && P.a[3 * k + 2] === z_ && P.a[3 * k + 1] === y_ && A.a[4 * k] === a && A.a[4 * k + 1] === b && A.a[4 * k + 2] === c && A.a[4 * k + 3] === l) return k; P.need(3); P.a[P.n++] = x; P.a[P.n++] = y; P.a[P.n++] = z; A.need(4); A.a[A.n++] = a; A.a[A.n++] = b; A.a[A.n++] = c; A.a[A.n++] = l; return v++; }, tri = (a, b, c) => { I.need(3); I.a[I.n++] = a; I.a[I.n++] = b; I.a[I.n++] = c; };
    /** which way the street runs that is nearest to a spot (degrees) */
    const way = (x, z) => { let best = null, D = 45; for (const [x0, z0, x1, z1, a] of dirs) { const dx = x1 - x0, dz = z1 - z0, f = Math.max(0, Math.min(1, ((x - x0) * dx + (z - z0) * dz) / Math.max(1e-6, dx * dx + dz * dz))), d = Math.hypot(x - x0 - dx * f, z - z0 - dz * f); if (d < D) { D = d; best = a; } } return best; };
    const part = (Q, i, at, over) => { const o_ = []; for (let k = 0, n = Q.length; k < n; k++) { const a = Q[k], b = Q[(k + 1) % n], p = over ? a[i] - at : at - a[i], q = over ? b[i] - at : at - b[i]; if (p >= 0) o_.push(a); if ((p > 0 && q < 0) || (p < 0 && q > 0)) { const f = p / (p - q); o_.push(a.map((v_, m) => v_ + (b[m] - v_) * f)); } } return o_; };
    /** a piece as it lies, all of it on one side of the wall; a: the way its pattern runs */
    const lay = (Q, a, side) => { if (Q.length < 3) return; const c = a === null ? 0 : a * Math.PI / 180, V = Q.map(q => put(q[0], q[1] + (high ? rise(X + q[0], Z + q[2], side) - (deep_(q[1]) ? UNDER : 0) : 0), q[2], ...(a === null ? [q[3], q[4], q[5]] : [Math.round(Math.sin(c) * LEAN * 127), 110, Math.round(-Math.cos(c) * LEAN * 127)]), q[6])); for (let k = 1; k + 1 < V.length; k++) tri(V[0], V[k], V[k + 1]); };
    /* where the ground has heights a piece is halved until none of its edges leaves the ground by more than NICE. Whether an edge is halved is asked of the edge alone, so that the pieces on both its sides meet in the same corners. (UNDER: what lies under all takes twice the triangles of everything over it if it is as nice; it may be less so, if it lies so much deeper that it comes up through nothing. NICE 0.012 took 45 in a hundred more triangles for all the ground of the old quarter; what lies on something else is drawn so much nearer to the eye that two centimetres do not hide it: city.js, over) */
    const NICE = 0.02, UNDER = 0.06, deep_ = y => y < GROUND - 0.02 && y > GROUND - 0.06, nice_ = T => (deep_(T[0][1]) ? UNDER : NICE), at = (q, a) => netAt(q, X + a[0], Z + a[2]), mid = (a, b) => a.map((v_, m) => (v_ + b[m]) / 2), long = (a, b) => Math.hypot(a[0] - b[0], a[2] - b[2]);
    const leaves = (q, a, b, nice) => { const L = long(a, b), n = Math.max(2, Math.ceil(L)); if (L < 0.35) return false; const h0 = at(q, a), h1 = at(q, b); for (let k = 1; k < n; k++) { const f = k / n; if (Math.abs(netAt(q, X + a[0] + (b[0] - a[0]) * f, Z + a[2] + (b[2] - a[2]) * f) - h0 - (h1 - h0) * f) > nice) return true; } return false; };
    /** some points of a piece of three corners: [shares of the corners …] */
    const over = L => { const n = Math.min(24, Math.ceil(L / 3)), o_ = []; for (let i = 0; i <= n; i++) for (let j = 0; j <= n - i; j++) o_.push([i / n, j / n, 1 - (i + j) / n]); return o_; }, spot = (T, [u, v_, w]) => [T[0][0] * u + T[1][0] * v_ + T[2][0] * w, 0, T[0][2] * u + T[1][2] * v_ + T[2][2] * w];
    const halved = (T, e, go) => { const a = T[e], b = T[(e + 1) % 3], c = T[(e + 2) % 3], m = mid(a, b); go([a, m, c]); go([m, b, c]); };
    const longest = E => (E[0] >= E[1] && E[0] >= E[2] ? 0 : E[1] >= E[2] ? 1 : 2), edges = T => [long(T[0], T[1]), long(T[1], T[2]), long(T[2], T[0])];
    const smooth = (T, a, side, deep = 0) => {
      const q = side > 0 ? UP : DOWN, nice = nice_(T), E = edges(T), bad = E.map((L, e) => (deep < 16 && leaves(q, T[e], T[(e + 1) % 3], nice) ? L : 0)); let e = longest(bad);
      if (!bad[e]) { e = longest(E); if (E[e] < 6 || deep > 15) { lay(T, a, side); return; } const [h0, h1, h2] = T.map(c => at(q, c)); if (!over(E[e]).some(s => Math.abs(at(q, spot(T, s)) - h0 * s[0] - h1 * s[1] - h2 * s[2]) > nice * 1.5)) { lay(T, a, side); return; } }
      halved(T, e, S_ => smooth(S_, a, side, deep + 1));
    };
    /** a piece of three corners, parted along the wall if one runs through it */
    const down = (T, a, deep = 0) => {
      const E = edges(T), e = longest(E); let lo = false, hi = false, sum = 0; for (const s of E[e] > 3 ? over(E[e]) : [[1, 0, 0], [0, 1, 0], [0, 0, 1]]) { const p = spot(T, s), d = at(FROM, p); sum += Math.sign(d) * Math.min(1, Math.abs(d)); if (d < 8.9 && Math.abs(at(UP, p) - at(DOWN, p)) > 0.02) { if (d < -0.002) lo = true; else if (d > 0.002) hi = true; } }
      if (!(lo && hi)) { smooth(T, a, lo ? -1 : hi ? 1 : sum > 0 ? 1 : -1); return; }
      if (deep < 14 && E[e] > 1 && (E[e] > 6 || [0, 1, 2].some(k => leaves(FROM, T[k], T[(k + 1) % 3], 0.03)))) { halved(T, e, S_ => down(S_, a, deep + 1)); return; }
      for (const c of T) c[7] = at(FROM, c); for (const s of [1, -1]) { const Q = part(T, 7, 0, s > 0); for (let k = 1; k + 1 < Q.length; k++) smooth([Q[0], Q[k], Q[k + 1]], a, s); }
    };
    const set = (Q, l) => { if (Q.length < 3) return; let a = null; if (l && Q[0][4] > 100) { let x = 0, z = 0; for (const q of Q) { x += q[0] / Q.length; z += q[2] / Q.length; } a = way(x, z); } if (!high) lay(Q, a, 0); else for (let k = 1; k + 1 < Q.length; k++) { const T = [Q[0], Q[k], Q[k + 1]]; if (wall) down(T, a); else smooth(T, a, 1); } };
    for (let k = 0; k < o.idx.length; k += 3) {
      const T = [0, 1, 2].map(e => { const i = o.idx[k + e]; return [o.pos[3 * i], o.pos[3 * i + 1], o.pos[3 * i + 2], o.nor[4 * i], o.nor[4 * i + 1], o.nor[4 * i + 2], o.nor[4 * i + 3], 0]; }), l = LAID.has(T[0][6]), x0 = Math.min(T[0][0], T[1][0], T[2][0]), x1 = Math.max(T[0][0], T[1][0], T[2][0]), z0 = Math.min(T[0][2], T[1][2], T[2][2]), z1 = Math.max(T[0][2], T[1][2], T[2][2]);
      if (!l || (x1 - x0 < 5 && z1 - z0 < 5)) { set(T, l); continue; }                                        // (only a pattern is cut into tens, each to run as the street does there)
      for (let c = Math.max(0, Math.floor(x0 / 10)); c <= Math.min(19, Math.floor(x1 / 10)); c++) { const Qx = part(part(T, 0, c * 10, true), 0, c * 10 + 10, false); if (Qx.length > 2) for (let r = Math.max(0, Math.floor(z0 / 10)); r <= Math.min(19, Math.floor(z1 / 10)); r++) set(part(part(Qx, 2, r * 10, true), 2, r * 10 + 10, false), l); }
    }
    if (high) for (const w of t.steps || []) stepped(w, X, Z, put, tri);
    return { pos: P.done(), nor: A.done(), idx: I.done() };
  }
  /** where the ground falls from one level to the next, the lower to the right as one goes. A wall: [0, how high its stone stands over the upper ground (0: no stone), how wide it is, corners …] (cm): rough stone below, a coping on it; a wall of plain concrete: [2, the same …]. Stairs: [1, how far they reach out, 0, corners …] */
  function stepped([kind, a, b, ...p], X, Z, put, tri) {
    const quad = (Q, n, l) => { const c = Q.map(q => put(q[0], q[1] + GROUND, q[2], Math.round(n[0] * 127), Math.round(n[1] * 127), Math.round(n[2] * 127), l)), u = [0, 1, 2].map(k => Q[1][k] - Q[0][k]), w = [0, 1, 2].map(k => Q[3][k] - Q[0][k]); if ((u[1] * w[2] - u[2] * w[1]) * n[0] + (u[2] * w[0] - u[0] * w[2]) * n[1] + (u[0] * w[1] - u[1] * w[0]) * n[2] > 0) { tri(c[0], c[1], c[2]); tri(c[0], c[2], c[3]); } else { tri(c[0], c[2], c[1]); tri(c[0], c[3], c[2]); } };
    if (kind === 1) {                                                          // a flight of steps of old concrete along the wall: its corners are the foot by the wall, the head by the wall, the head outside, the foot outside
      const [ax, az, bx, bz, cx, cz, dx, dz] = p.map(v => v / 100), y0 = Math.min(rise(X + ax, Z + az, -1), rise(X + dx, Z + dz, -1)) + 0.13, y1 = rise(X + bx, Z + bz, 1) + 0.13, n = Math.max(2, Math.round((y1 - y0) / 0.155)), L = Math.hypot(bx - ax, bz - az), w = Math.hypot(dx - ax, dz - az), ux = (bx - ax) / L, uz = (bz - az) / L, vx = (dx - ax) / w, vz = (dz - az) / w, at = (s, o, y) => [ax + ux * s + vx * o, y, az + uz * s + vz * o], go = L / n;
      for (let k = 0; k < n; k++) { const s0 = k * go, s1 = k === n - 1 ? L + 0.02 : L, y = y0 + (y1 - y0) * (k + 1) / n, yb = y - (y1 - y0) / n; quad([at(s0, 0, yb), at(s0, w, yb), at(s0, w, y), at(s0, 0, y)], [-ux, 0, -uz], 2); quad([at(s0, 0, y), at(s0, w, y), at(k === n - 1 ? L : s0 + go, w, y), at(k === n - 1 ? L : s0 + go, 0, y)], [0, 1, 0], 2); quad([at(s0, w, y0 - 0.5), at(s1, w, y0 - 0.5), at(s1, w, y), at(s0, w, y)], [vx, 0, vz], 32); }
      quad([at(L, 0, y0 - 0.5), at(L, w, y0 - 0.5), at(L, w, y1), at(L, 0, y1)], [ux, 0, uz], 32); return;
    }
    const face = kind === 2 ? 37 : 30, N = []; for (let i = 0; i + 3 < p.length; i += 2) { const x0 = p[i] / 100, z0 = p[i + 1] / 100, dx = p[i + 2] / 100 - x0, dz = p[i + 3] / 100 - z0, l = Math.hypot(dx, dz), m = Math.max(1, Math.round(l / 2)); for (let k = 0; k < m; k++) N.push([x0 + dx * k / m, z0 + dz * k / m, x0 + dx * (k + 1) / m, z0 + dz * (k + 1) / m, dx / l, dz / l]); }
    N.forEach(([x0, z0, x1, z1, ux, uz], e) => {
      const nx = -uz, nz = ux, at = (f, d, y) => [f ? x1 + nx * d : x0 + nx * d, y, f ? z1 + nz * d : z0 + nz * d], up = f => rise(X + (f ? x1 : x0) - nx * 0.1, Z + (f ? z1 : z0) - nz * 0.1, 1), lo = (f, d = 0.12) => rise(X + (f ? x1 : x0) + nx * d, Z + (f ? z1 : z0) + nz * d, -1), u0 = up(0), u1 = up(1), out = [nx, 0, nz], back = [-nx, 0, -nz], top = [0, 1, 0];
      if (!a) { if (Math.max(u0 - lo(0), u1 - lo(1)) > 0.05) quad([at(0, 0, lo(0) - 0.15), at(1, 0, lo(1) - 0.15), at(1, 0, u1 + b / 100), at(0, 0, u0 + b / 100)], out, face); return; }      // (no stone on it: where the ground breaks off, no more; b: how high over it what lies on it)
      const h = a / 100, w = b / 100, t0 = u0 + h, t1 = u1 + h, s = 0.15, d = 0.045;
      quad([at(0, 0, Math.min(t0 - s, lo(0) - 0.15)), at(1, 0, Math.min(t1 - s, lo(1) - 0.15)), at(1, 0, t1 - s), at(0, 0, t0 - s)], out, face);
      quad([at(0, d, t0), at(1, d, t1), at(1, -w, t1), at(0, -w, t0)], top, 2); quad([at(0, d, t0 - s), at(1, d, t1 - s), at(1, d, t1), at(0, d, t0)], out, 32); quad([at(0, 0, t0 - s), at(1, 0, t1 - s), at(1, d, t1 - s), at(0, d, t0 - s)], [0, -1, 0], 32); quad([at(0, -w, u0 - 0.1), at(1, -w, u1 - 0.1), at(1, -w, t1), at(0, -w, t0)], back, 2);
      for (const [f, q] of [[0, -1], [1, 1]]) if (f ? e === N.length - 1 : !e) { const T = f ? t1 : t0; quad([at(f, 0, lo(f) - 0.15), at(f, -w, lo(f) - 0.15), at(f, -w, T - s), at(f, 0, T - s)], [ux * q, 0, uz * q], face); quad([at(f, d, T - s), at(f, -w, T - s), at(f, -w, T), at(f, d, T)], [ux * q, 0, uz * q], 2); }
    });
  }
  /** what stands about: trees and poles with the light where they stand */
  function itemsOf(t, L, near, shade) {
    const nT = t.tp.length / 2, nS = t.sp.length / 2, T = new Float32Array(nT * 8), P = new Float32Array(nS * 8), l = [0, 0, 0, 0], gone = (x, z) => plots.length > 0 && within(x + t.i * TS, z + t.j * TS), room = roomFor(t, near); let a = 0, b = 0;
    for (let i = 0; i < nT; i++) { const x = t.tp[2 * i] / 100, z = t.tp[2 * i + 1] / 100, h = t.tk[3 * i + 1] / 10; if (gone(x, z)) continue; L(x, h * 0.7, z, 0, 0, l); T.set([x, z, t.tk[3 * i] + room(x, z, t.tk[3 * i], h, t.tk[3 * i + 2] / 255), h, t.tk[3 * i + 2] / 255, l[0], Math.max(l[1], l[2]), Math.min(0.98, l[3])], 8 * a++); }
    for (let i = 0; i < nS; i++) { const x = t.sp[2 * i] / 100, z = t.sp[2 * i + 1] / 100; if (gone(x, z)) continue; L(x, 4, z, 0, 0, l); P.set([x, z, t.sk[3 * i], t.sk[3 * i + 1] / 255 * 2 * Math.PI, t.sk[3 * i + 2], l[0], Math.max(l[1], l[2]), l[3]], 8 * b++); }
    const more = []; for (const Q of quarters.values()) for (let i = 0; i < Q.trees.length; i += 5) { const x = Q.trees[i] - t.i * TS, z = Q.trees[i + 1] - t.j * TS, h = Q.trees[i + 3]; if (x < 0 || z < 0 || x >= TS || z >= TS) continue; L(x, h * 0.7, z, 0, 0, l); const o = 2 * (Math.min(TS - 1, Math.floor(z)) * TS + Math.min(TS - 1, Math.floor(x))), deep = shade ? Math.round(7 * Math.max(0, Math.min(1, (0.62 - shade[o] / 255) / 0.42))) : 0; more.push(x, z, Q.trees[i + 2], h, Q.trees[i + 4], l[0] * (1 - 0.05 * deep), Math.max(l[1], l[2]) * (1 - 0.04 * deep), l[3] * 0.98 + deep); }
    // the wires: from each small pole to the next of its own run (never past one that stands between), each stretch drawn by the square of its western end
    const all = [], W = []; for (const s of near) for (let i = 0; i < s.sp.length / 2; i++) if (s.sk[3 * i] === 0 || s.sk[3 * i] === 5) all.push([s.sp[2 * i] / 100 + (s.i - t.i) * TS, s.sp[2 * i + 1] / 100 + (s.j - t.j) * TS, s.sk[3 * i + 2]]);
    for (let i = 0; i < nS; i++) { if (t.sk[3 * i] !== 0 && t.sk[3 * i] !== 5) continue; const x = t.sp[2 * i] / 100, z = t.sp[2 * i + 1] / 100, u = t.sk[3 * i + 2]; if (gone(x, z)) continue; for (const [X, Z, q] of all) { if (q !== u || X * 1e3 + Z <= x * 1e3 + z || gone(X, Z)) continue; const d = Math.hypot(X - x, Z - z); if (d > 0.5 && d < 42 && !all.some(k => k[2] === u && Math.hypot(k[0] - x, k[1] - z) < d - 0.01 && Math.hypot(k[0] - X, k[1] - Z) < d - 0.01)) W.push(x, z, X, Z, (u * 0.37) % 1); } }
    if (more.length) { const q = new Float32Array(8 * a + more.length); q.set(T.subarray(0, 8 * a)); q.set(more, 8 * a); return { trees: q, poles: P.slice(0, 8 * b), wires: new Float32Array(W) }; }
    return { trees: T.slice(0, 8 * a), poles: P.slice(0, 8 * b), wires: new Float32Array(W) };
  }
  /** the street's lamps that light a square: those of its neighbours too. The tall ones of the wide streets, a bulb under the arm of the small ones' poles */
  let ghost = null;                                                               // (and how high what stands there is, by cells of CS metres: { x, z, cell, rows: a letter a cell, A 0, B 1 … })
  let soft = [];                                                                  // (where a street runs on into something made elsewhere whose light is darker: [x0, x1, z0, how far on it is the street's own again, its share at z0])
  let guests = [];                                                                // (lamps that no square has: of what stands in a gap the squares leave)
  function lampsOf(t, near) { const lit = plots.filter(q => q.lamps), o = [...guests, ...lit.flatMap(q => q.lamps), ...[...quarters.values()].flatMap(q => q.lamps)].map(([x, y, z, s]) => [x - t.i * TS, y, z - t.j * TS, s]).filter(l => l[0] > -30 && l[2] > -30 && l[0] < TS + 30 && l[2] < TS + 30); for (const s of near) { const ox = (s.i - t.i) * TS, oz = (s.j - t.j) * TS; for (let i = 0; i < s.sp.length / 2; i++) { const x = s.sp[2 * i] / 100 + ox, z = s.sp[2 * i + 1] / 100 + oz, k = s.sk[3 * i], a = s.sk[3 * i + 1] / 255 * 2 * Math.PI; if (x < -30 || z < -30 || x > TS + 30 || z > TS + 30 || (lit.length && within(x + t.i * TS, z + t.j * TS, lit)) || (quarters.size && cleared(x + t.i * TS, z + t.j * TS))) continue; if (k === 1) o.push([x + Math.sin(a) * 2.2, 9.5, z - Math.cos(a) * 2.2, 5]); else if (k === 2 || k === 3 || k === 8) o.push([x + Math.sin(a) * 2.2, 8.4, z - Math.cos(a) * 2.2, 3.4]); else if (k === 9) o.push([x, 14.2, z, 11]); else if (k === 4) o.push([x, 3.4, z, 1.2]); else if (k === 0) o.push([x + Math.sin(a) * 1.3, 6.2, z - Math.cos(a) * 1.3, 1.9]); } } return o; }

  async function lay(i, j) {
    const k = key(i, j); if (plans.has(k)) return plans.get(k);
    const p = (async () => { const t = await square(i, j); if (!t) return null; const near = (await Promise.all([-1, 0, 1].flatMap(a => [-1, 0, 1].map(b => square(i + a, j + b))))).filter(Boolean), g = heights(t, near), L = lighter(g, lampsOf(t, near)); return { t, g, L, near, pl: plan(t, L, near) }; })();
    plans.set(k, p); if (plans.size > 90) plans.delete(plans.keys().next().value); return p;
  }
  return {
    async init(m) {
      guests = m.lamps || guests; ghost = m.ghost || ghost; soft = m.soft || soft; relief = m.relief || relief; rough.clear();
      fronts = m.fronts || fronts; if (fronts && !fronts.near) fronts.near = new Set(Object.keys(fronts.plots).map(k => key(...k.split(',').map(v => Math.floor(v / 2 / TS))))); base = m.base; K = m.kit; S = m.rules; if (S.open && !opened.size) for (const [wet, l] of [[true, S.open.water], [false, S.open.fields]]) for (const [j, a, b] of l) for (let i = a; i <= b; i++) opened.set(key(i, j), wet); suns = m.suns; index = { blocks: new Set(m.index.blocks) }; first = m.grounds || first;
      if (typeof m.drawn === 'string') { const r = await fetch(base + m.drawn).catch(() => null); if (r && r.ok) drawn = drawing(await r.json()); } else if (m.drawn) drawn = drawing(JSON.parse(new TextDecoder().decode(m.drawn)));
      if (m.near) { const buf = await gunzip(typeof m.near === 'string' ? await bytes(m.near) : m.near), n = new DataView(buf).getUint32(4, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n))), at = 8 + n, q = (k, C) => new C(buf.slice(at + h.at[k][0], at + h.at[k][0] + h.at[k][1] * C.BYTES_PER_ELEMENT)); NEAR = { pos: q('pos', Int16Array), nor: q('nor', Int8Array), uv: q('uv', Int16Array), luv: q('luv', Uint16Array), col: q('col', Uint8Array), own: q('own', Uint8Array), idx: q('idx', Uint16Array) }; }
      return {};
    },
    /** how many pictures the ground has: said once the sheet is read, before the first square is asked for */
    async grounds(m) { first = m.n || first; return {}; },
    async square(m) { const q = await lay(m.i, m.j); if (!q) return null; const far = farOf(q.t, q.pl), ground = Object.assign(groundOf(q.t, q.g, q.L), { spill: spillOf(q.pl.shops), shade: quarters.size && groundAt(key(m.i, m.j)) ? (q.shade || (q.shade = shadeOf(q.t, q.near))).slice() : null }), items = itemsOf(q.t, q.L, q.near, q.shade), W = []; let a = 0; for (let k = 0; k < q.t.wn.length; k++) { W.push([q.t.wk[k], q.t.ww[k] / 20, q.t.wi.length ? q.t.names[q.t.wi[k]] || '' : '', Array.from(q.t.wp.slice(2 * a, 2 * (a + q.t.wn[k])), v => v / 100)]); a += q.t.wn[k]; } return { far, ground, items, ways: W, told: q.t.told, rails: q.t.rails, things: q.t.things, bars: (q.t.lines || []).filter(l => !l[0] && l[1] > 38).map(l => [(l[3] + l[l.length - 2]) / 200, (l[4] + l[l.length - 1]) / 200, Math.hypot(l[l.length - 2] - l[3], l[l.length - 1] - l[4]) / 200]), halts: (q.t.lines || []).filter(l => !l[0] && l[1] > 24 && l[1] <= 38).map(l => [l[3], l[4], l[l.length - 2], l[l.length - 1]].map(v => v / 100)), limes: q.t.limes, flats: q.t.flats, plains: q.t.plains, flights: (q.t.steps || []).filter(w => w[0] === 1).map(w => w.slice(3).map(v => v / 100)), posts: q.t.posts, posted: posted(m.i, m.j), quiet: q.t.quiet, bare: q.t.bare, still: q.t.still, lights: q.t.lights, stops: q.t.stops, cars: q.t.cars, drops: q.t.drops }; },
    /** the buildings of their own that stand just now: { id, ring: [x, z, …], ground: whether they bring their own ground } each, and of those that say more (city.js, give): solid, lamps, shut, street, stage;
        own, dark, tall, cut; open: a quarter's own ground (ground, below), where nothing of the city closes the way. Gives back the squares they change */
    async plots(m) {
      const was = plots; plots = m.plots.map(q => ({ ...q, ground: !!q.ground, open: !!q.open, own: !!q.own, dark: !!q.dark, tall: q.tall || null, box: boxOf(q.ring) })); cuts = new Map(m.plots.flatMap(q => (q.cut || []).map(c => [dm(c[0], c[1]), c]))); seenCut = new WeakMap();
      const said = q => [q.own, q.dark, q.tall && q.tall.rows.join(), q.own && q.shut && q.shut.join()].join('|');
      const same = (a, b) => a.ring.length === b.ring.length && a.stage === b.stage && a.ring.every((v, i) => v === b.ring[i]) && said(a) === said(b), moved = [...was.filter(a => !plots.some(b => same(a, b))), ...plots.filter(a => !was.some(b => same(a, b)))], out = new Set();
      for (const b of moved.flatMap(q => [q.box, ...(q.own ? (q.shut || []).map(boxOf) : [])])) for (let i = Math.floor((b[0] - 30) / TS); i <= Math.floor((b[2] + 30) / TS); i++) for (let j = Math.floor((b[1] - 30) / TS); j <= Math.floor((b[3] + 30) / TS); j++) { out.add(key(i, j)); plans.delete(key(i, j)); } return [...out];
    },
    /** another year for the houses nothing is known of. era: the rule for the whole city (`high`; null: as the numbers have it); year: a quarter stands near, and each has its own throw (`grew`; 0: none does). → { every: all squares are other, of: which ones are } */
    async era(m) { return ruled(m.era || null, m.year ?? grown_); },
    async age(m) { return ruled(era, m.year || 0); },
    /** a quarter's ground and what grows and shines on it, as it is just now: { id, squares: { i_j: [[sort, picture, cm high, edge, net, [x, z, …] a ring, in cm of the square], …] }, trees: rows x, z, sort, height, throw; lamps: [x, y, z, strength]; masses: [height, [x, z, …]]; net: [0 a line | 1 closed | 2 open, half its width, [x, z, …]] }; without squares: the city has it back.
        Gives back the squares it changes */
    async ground(m) {
      for (const l of Object.values(m.squares || {}).flat()) { l[1] = ownPicture(l[1]); if (l[0] === 9 && l.length === 7 && l[3] > 1) l[5] = ownPicture(l[5]); }
      const was = quarters.get(m.id), out = new Set([...Object.keys(was ? was.squares : {}), ...Object.keys(m.squares || {})]); if (m.squares) quarters.set(m.id, { squares: m.squares, trees: m.trees || [], lamps: m.lamps || [], net: m.net || [], masses: (m.masses || []).map(([h, r]) => [h, r, boxOf(r)]) }); else quarters.delete(m.id);
      for (const k of out) { const [i, j] = k.split('_').map(Number); for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) plans.delete(key(i + a, j + b)); } return [...out];
    },
    /** the city's own houses within r of a point: [{ ring: [x, z, …], h, kind, street, faces: ['street' | 'lane' | 'side' | 'hidden' a side], d }], the nearest first (tools/plot.mjs) */
    async houses(m) {
      const out = [], r = m.r || 25; for (let i = Math.floor((m.x - r) / TS); i <= Math.floor((m.x + r) / TS); i++) for (let j = Math.floor((m.z - r) / TS); j <= Math.floor((m.z + r) / TS); j++) {
        const t = await square(i, j); if (!t) continue; let a = 0; for (let k = 0; k < t.hn.length; k++) { const n = t.hn[k], ring = []; let d = 1e9; for (let q = 0; q < n; q++) ring.push(t.hp[2 * (a + q)] / 100 + i * TS, t.hp[2 * (a + q) + 1] / 100 + j * TS);
          for (let q = 0, p = n - 1; q < n; p = q++) { const ax = ring[2 * p], az = ring[2 * p + 1], bx = ring[2 * q] - ax, bz = ring[2 * q + 1] - az, f = Math.max(0, Math.min(1, ((m.x - ax) * bx + (m.z - az) * bz) / Math.max(1e-6, bx * bx + bz * bz))); d = Math.min(d, Math.hypot(m.x - ax - bx * f, m.z - az - bz * f)); } if (inRing(ring, m.x, m.z)) d = 0;
          if (d <= r) out.push({ ring, h: t.hh[k] / 100, kind: t.hk[k], street: t.streets[t.hw[k]] || '', faces: Array.from(t.hr.subarray(a, a + n), v => ['hidden', 'side', 'street', 'lane'][v]), d }); a += n; } }
      return out.sort((p, q) => p.d - q.d);
    },
    /** the light at points of something made by hand: [x, y, z, nx, ny, nz] each, the world's own metres → four numbers each, 0..255; ring: the plot it is to stand on, whose old house is no longer in its way */
    async light(m) {
      const n = m.pts.length / 6, out = new Uint8Array(n * 4), l = [0, 0, 0, 0], by = new Map();
      for (let i = 0; i < n; i++) { const k = key(Math.floor(m.pts[6 * i] / TS), Math.floor(m.pts[6 * i + 2] / TS)); let a = by.get(k); if (!a) by.set(k, a = []); a.push(i); }
      for (const [k, a] of by) {
        const [I, J] = k.split('_').map(Number), at = await lay(I, J), shade = at && groundAt(k) ? at.shade || (at.shade = shadeOf(at.t, at.near)) : null, q = at && m.ring ? { L: lighter(heights(at.t, at.near, { id: m.id, ring: m.ring, box: boxOf(m.ring), solid: m.solid }), lampsOf(at.t, at.near)) } : at;
        for (const i of a) {
          const p = m.pts.subarray(6 * i, 6 * i + 6), h = Math.hypot(p[3], p[5]), up = Math.max(-1, Math.min(1, p[4]));
          if (!q) { l[0] = 0.5 + 0.5 * up; l[1] = l[2] = l[3] = 0; } else if (h < 0.3) { q.L(p[0] - I * TS, Math.max(0.05, p[1] - GROUND), p[2] - J * TS, 0, 0, l); if (up < 0) { l[0] *= 0.12; l[1] = l[2] = 0; } }
          else { q.L(p[0] - I * TS + p[3] / h * 0.4, Math.max(0.3, p[1] - GROUND), p[2] - J * TS + p[5] / h * 0.4, p[3] / h, p[5] / h, l); }
          if (shade) { const o = 2 * (Math.min(TS - 1, Math.floor(p[2] - J * TS)) * TS + Math.min(TS - 1, Math.floor(p[0] - I * TS))), y = p[1] - GROUND, a = Math.max(0, Math.min(1, (y - 3) / 9)), b = Math.max(0, Math.min(1, (y - 1) / 9)); l[0] *= a + (1 - a) * shade[o] / 255; l[1] *= b + (1 - b) * shade[o + 1] / 255; l[2] *= 0.35 + 0.65 * (a + (1 - a) * shade[o] / 255); }      // (under trees: their shade, the less the higher it stands)
          for (let c = 0; c < 4; c++) out[4 * i + c] = u8(l[c]);
        }
      }
      return { lit: out };
    },
    /** the moment's day, '2013-06-09', and which stretch of days of the region's fronts.json it lies in (n), whether it is a holiday (shut): gives back the squares where a house known by itself looks otherwise than on the day before it ({ every } as `era` has it, when the shops' boards are of another time: byHand) */
    async when(m) { const F = S.fronts || {}, old = day, was = Object.entries(F).map(([k, l]) => [k, l.map(stateOf)]); day = m.day || ''; const out = was.filter(([k, l]) => F[k].some((f, i) => stateOf(f) !== l[i])).map(([k]) => k); for (const q of S.laid || []) if ((!old || q.from <= old) !== (!day || q.from <= day)) for (let i = Math.floor(q.box[0] / TS); i <= Math.floor(q.box[2] / TS); i++) for (let j = Math.floor(q.box[1] / TS); j <= Math.floor(q.box[3] / TS); j++) if (!out.includes(key(i, j))) out.push(key(i, j)); if (fronts && m.n != null) for (const k of turned(m)) if (!out.includes(k)) out.push(k); for (const k of out) plans.delete(k); const y = day ? +day.slice(0, 4) : 2013, h = byHand(y); if (h !== hand) { hand = h; aged(y); plans.clear(); return { every: true, of: [] }; } return [...new Set([...out, ...aged(y)])]; },
    /** the evening has come (on) or gone: shops that have no light by then are shut */
    async late(m) { late = m.on; plans.clear(); return {}; },
    async near(m) { const q = await lay(m.i, m.j); return q && NEAR ? nearOf(q.t, q.pl, m.cells, q.near) : null; },
  };
}
